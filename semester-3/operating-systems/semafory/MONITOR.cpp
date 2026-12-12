#include <cstdlib>
#include <fcntl.h>
#include <iostream>
#include <pthread.h>
#include <stdexcept>
#include <string>
#include <sys/mman.h>
#include <sys/types.h>
#include <unistd.h>
#include <cstring>
#include <semaphore.h>
#include <sys/wait.h>



constexpr int QUEUE_SIZE = 4;
constexpr int PRODUCE_PER_PRODUCER = 8;

struct Element {
  char type;
  int value;

  Element(char type) : type(type), value(rand() % 100) {}
  Element() : type(' '), value(-1) {}
};


struct Queue {
    Queue() : head(0), tail(0) {}

    Element elements[QUEUE_SIZE];
    int head;
    int tail;
};

void printQueue(const Queue &queue, const std::string &info="") {
  std::cout << info << " ### [ ";
  for (int i = 0; i < QUEUE_SIZE-1; i++) {
    std::cout << queue.elements[i].type << queue.elements[i].value << " | ";
  }
  std::cout << queue.elements[QUEUE_SIZE-1].type
            << queue.elements[QUEUE_SIZE-1].value << " ] ###\n";
}


class Semaphore {
public:
    Semaphore(int value)
    {
        if (sem_init(&sem, 1, value) != 0)
            throw "sem_init: failed";
    }

    ~Semaphore()
    {
        sem_destroy(&sem);
    }

    void p()
    {
        if (sem_wait(&sem) != 0)
            throw "sem_wait: failed";
    }

    void v()
    {
        if (sem_post(&sem) != 0)
            throw "sem_post: failed";
    }

private:
    sem_t sem;
};

class Condition
{
  friend class Monitor;

public:
    Condition() : w(0)
    {
        waitingCount = 0;
    }

    void wait()
    {
        w.p();
    }

    bool signal()
    {
        if (waitingCount)
        {
            --waitingCount;
            w.v();
            return true;
        }
        return false;
    }

private:
    Semaphore w;
    int waitingCount; //liczba oczekujacych watkow
};
class Monitor{
public:
    Monitor() : s(1) {}

    void enter() { s.p(); }
    void leave() { s.v(); }


    void wait(Condition &cond) {
        ++cond.waitingCount;
        leave();
        cond.wait();
    }


    void signal(Condition &cond)    {
      if (cond.signal())
        enter();
    }

private:
    Semaphore s;
};


class QueuesBuffor : Monitor {

private:
  Queue queueA;
  Queue queueB;

  Condition queueAFull;
  Condition queueBFull;
  Condition readyToConsume;


  int countA;
  int countB;
  int queueSize;

public:
  const Queue &getQueueA() { return queueA; }
  const Queue &getQueueB() { return queueB; }

  QueuesBuffor()
      : countA(0), countB(0), queueSize(QUEUE_SIZE){}


  void insertA(int insertNum) {
    enter();

    if (countA == queueSize) {
      wait(queueAFull);
    }

    if (queueA.tail >= QUEUE_SIZE) {
      throw std::runtime_error("Cannot add to full queue!\n");
    }
    queueA.elements[queueA.tail] = Element('A');
    queueA.tail++;
    countA++;

    Queue tempQueA = queueA;

    if (countA >= 1 && countB >= 1) {
      signal(readyToConsume);
    }
    leave();

    printQueue(tempQueA, "\033[34mDodano do kolejki A po raz \033[0m" + std::to_string(insertNum));
  }


  void insertB(int insertNum) {
    enter();

    if (countB == queueSize) {
      wait(queueBFull);
    }


    if (queueB.tail >= QUEUE_SIZE) {
      throw std::runtime_error("Cannot add to full queue!\n");
    }
    queueB.elements[queueB.tail] = Element('B');
    queueB.tail++;
    countB++;

    Queue tempQueB = queueB;

    if (countA >= 1 && countB >= 1) {
      signal(readyToConsume);
    }

    leave();
    printQueue(tempQueB, "\033[33mDodano do kolejki B po raz \033[0m" + std::to_string(insertNum));
  }

  void popFromQueues(int popNUm) {
    enter();
    if (countA == 0 || countB == 0) {
      wait(readyToConsume);
    }

    if (queueA.tail == queueA.head || queueB.tail == queueB.head) {
      throw std::runtime_error("Cannot pop from empty queue!\n");
    }
    for (int i = 0; i < queueA.tail - 1; ++i) {
      queueA.elements[i] = queueA.elements[i + 1];
    }
    for (int i = 0; i < queueB.tail - 1; ++i) {
      queueB.elements[i] = queueB.elements[i + 1];
    }
    queueA.tail--;
    queueA.elements[queueA.tail] = Element();
    queueB.tail--;
    queueB.elements[queueB.tail] = Element();

    Queue tempQueA = queueA;
    Queue tempQueB = queueB;

    countA--;
    countB--;

    if (countB <= queueSize - 1) {
      signal(queueBFull);
    }
    if (countA <= queueSize - 1) {
      signal(queueAFull);
    }
    leave();

    printQueue(tempQueA, "\033[31mUsunięto z kolejki A po raz\033[0m " + std::to_string(popNUm));
    printQueue(tempQueB, "\033[31mUsunięto z kolejki B po raz\033[0m " + std::to_string(popNUm));
  }
};




void consumer(QueuesBuffor &monitor) {
  int consumed_num = 0;
  while (consumed_num < PRODUCE_PER_PRODUCER) {
    monitor.popFromQueues(consumed_num+1);
    consumed_num++;
  }
}


void producentA(QueuesBuffor &monitor) {
  srand(time(nullptr) ^ getpid());
  int procuded_num = 0;
  while (procuded_num < PRODUCE_PER_PRODUCER) {
    monitor.insertA(procuded_num + 1);
    procuded_num++;
  }
}


void producentB(QueuesBuffor &monitor) {
  srand(time(nullptr) ^ getpid());
  int procuded_num = 0;
  while (procuded_num < PRODUCE_PER_PRODUCER) {
    monitor.insertB(procuded_num + 1);
    procuded_num++;
  }
}



// clear && g++ monitor.cpp -std=c++23 -o monitor && ./monitor
int main() {
  const int SIZE = sizeof(QueuesBuffor);


  int destriptor = shm_open("buffor", O_CREAT | O_RDWR, 0666);
  ftruncate(destriptor, SIZE);
  void *memPtr = mmap(nullptr, SIZE, PROT_READ | PROT_WRITE, MAP_SHARED,
                   destriptor, 0);


  QueuesBuffor *monitor = static_cast<QueuesBuffor *>(memPtr);
  new (monitor) QueuesBuffor();

  int iterNum = 1;
  for (int i=0; i<iterNum; i++) {
    if (fork() == 0) {
      producentA(*monitor);
      return 0;
    }

    if (fork() == 0) {
      producentB(*monitor);
      return 0;
    }

    if (fork() == 0) {
      consumer(*monitor);
      return 0;
    }
  }

  for (int i = 0; i < 3 * iterNum; i++) {
      waitpid(-1, NULL, 0);
  }


  munmap(memPtr, SIZE);
  close(destriptor);
  shm_unlink("buffor");

  return 0;
}






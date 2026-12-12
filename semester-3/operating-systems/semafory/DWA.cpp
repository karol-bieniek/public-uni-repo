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

    bool isEmpty() const { return head == tail; }

};

void printQueue(const Queue &queue, const std::string &info="") {
  std::cout << info << " ### [ ";
  for (int i = 0; i < QUEUE_SIZE-1; i++) {
    std::cout << queue.elements[i].type << queue.elements[i].value << " | ";
  }
  std::cout << queue.elements[QUEUE_SIZE - 1].type
            << queue.elements[QUEUE_SIZE - 1].value << " ] ###\n";
  // sleep(2);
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
        --cond.waitingCount;
        enter();
    }


    void signal(Condition &cond)    {
      if (cond.waitingCount > 0) {
          cond.w.v();
      }
    }

private:
    Semaphore s;
};

class QueueBuffor : public Monitor {
private:
  Queue queue;

  Condition full;
  Condition empty;

  int count;
  int queueSize;

public:
  QueueBuffor() : queueSize(QUEUE_SIZE), count(0) {}
  const Queue &getQueue() { return queue; }
  Condition &useCondEmpty() { return empty; }
  Condition &useCondFull() {return full;}

  void insert(char queueType) {
    std::string info = "Dodano do kolejki ";
    info += (queueType == 'A') ? "A" : "B";

    enter();
    if (count == queueSize) {
      wait(full);
    }


    if (queue.tail >= QUEUE_SIZE) {
      throw std::runtime_error("Cannot add to full queue!\n");
    }
    queue.elements[queue.tail] = Element(queueType);
    queue.tail++;
    count++;

        printQueue(queue, info);

    if (count >= 1) {
      signal(empty);
    }

    leave();
  }


  void pop(std::string queueType) {
    enter();
    if (count == 0 ) {
      wait(empty);
    }


    if (queue.tail == queue.head) {
      throw std::runtime_error("Cannot pop from empty queue!\n");
    }
    for (int i = 0; i < queue.tail - 1; ++i) {
      queue.elements[i] = queue.elements[i + 1];
    }
    queue.tail--;
    queue.elements[queue.tail] = Element();

    printQueue(queue, "Usunięto z kolejki "+queueType);

    count--;

    signal(full);

    leave();
  }
};


void consumer(QueueBuffor &monitorA, QueueBuffor &monitorB) {
  int consumed_num = 0;
  while (consumed_num < PRODUCE_PER_PRODUCER) {
    monitorA.pop("A");
    monitorB.pop("B");
    consumed_num++;
  }
}


// void consumer(QueueBuffor &monitorA, QueueBuffor &monitorB) {
//   int consumed_num = 0;
//   while (consumed_num < PRODUCE_PER_PRODUCER) {
//     monitorA.enter();
//     monitorB.enter();
//     while (monitorA.getQueue().isEmpty() || monitorB.getQueue().isEmpty()) {
//         monitorA.wait(monitorA.useCondEmpty());
//         monitorB.wait(monitorB.useCondEmpty());
//     }

//     monitorA.pop("A");
//     monitorB.pop("B");


//     monitorA.signal(monitorA.useCondFull());
//     monitorB.signal(monitorB.useCondFull());

//     monitorB.leave();
//     monitorA.leave();

//     consumed_num++;
//   }
// }

void producentA(QueueBuffor &monitor) {
  srand(time(nullptr) ^ getpid());
  int procuded_num = 0;
  while (procuded_num < PRODUCE_PER_PRODUCER) {
    monitor.insert('A');
    procuded_num++;
  }
}


void producentB(QueueBuffor &monitor) {
  srand(time(nullptr) ^ getpid());
  int procuded_num = 0;
  while (procuded_num < PRODUCE_PER_PRODUCER) {
    monitor.insert('B');
    procuded_num++;
  }
}


struct TwoBuffors {
  QueueBuffor q1;
  QueueBuffor q2;
};

// clear && g++ DWA.cpp -std=c++23 -o DWA && ./DWA
int main() {
  const int SIZE = sizeof(TwoBuffors);


  int destriptor = shm_open("buffor", O_CREAT | O_RDWR, 0666);
  ftruncate(destriptor, SIZE);
  void *memPtr = mmap(nullptr, SIZE, PROT_READ | PROT_WRITE, MAP_SHARED,
                   destriptor, 0);


  TwoBuffors *monitors = static_cast<TwoBuffors *>(memPtr);
  new (monitors) TwoBuffors();

  QueueBuffor &monitorA = monitors->q1;
  QueueBuffor &monitorB = monitors->q2;

  int iterNum = 20;
  for (int i=0; i<iterNum; i++) {
    if (fork() == 0) {
      producentA(monitorA);
      return 0;
    }

    if (fork() == 0) {
      producentB(monitorB);
      return 0;
    }

    if (fork() == 0) {
      consumer(monitorA, monitorB);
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






// HadsdassdaasasdMU dsaasW sdaadsdas
// asd asd
//     as
//     dasd
//     asd
//     asd
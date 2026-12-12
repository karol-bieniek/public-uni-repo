#include <cstdlib>
#include <fcntl.h>
#include <iostream>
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

void printQueue(const Queue &queue, const std::string &info="", bool doSleep = true) {
  std::cout << info << " ### [ ";
  for (int i = 0; i < QUEUE_SIZE-1; i++) {
    std::cout << queue.elements[i].type << queue.elements[i].value << " | ";
  }
  std::cout << queue.elements[QUEUE_SIZE-1].type
            << queue.elements[QUEUE_SIZE-1].value << " ] ###\n";
  // if (doSleep) sleep(2);
}


struct TwoQueues {
  Queue queueA;
  Queue queueB;
};


struct SemsSync {
  SemsSync() {
    sem_init(&mutexA, 1, 1);
    sem_init(&mutexB, 1, 1);

    sem_init(&placeLeftA, 1, QUEUE_SIZE);
    sem_init(&placeLeftB, 1, QUEUE_SIZE);

    sem_init(&readyToReadA, 1, 0);
    sem_init(&readyToReadB, 1, 0);
  }

  sem_t mutexA;
  sem_t mutexB;

  sem_t placeLeftA;
  sem_t placeLeftB;

  sem_t readyToReadA;
  sem_t readyToReadB;
};

void destroySemaphores(SemsSync &semaphores) {
  sem_destroy(&semaphores.mutexA);
  sem_destroy(&semaphores.mutexB);
  sem_destroy(&semaphores.placeLeftA);
  sem_destroy(&semaphores.placeLeftB);
  sem_destroy(&semaphores.readyToReadA);
  sem_destroy(&semaphores.readyToReadB);
}


void pop(Queue &queue) {
  if (queue.tail == queue.head) {
    throw std::runtime_error("Cannot pop from empty queue!\n");
  }
  for (int i = 0; i < queue.tail - 1; ++i) {
    queue.elements[i] = queue.elements[i + 1];
  }
  queue.tail--;
  queue.elements[queue.tail] = Element();
}


void consumer(Queue &queueA, Queue &queueB, SemsSync &semaphores) {
  int consumed_num = 0;
  while (consumed_num < PRODUCE_PER_PRODUCER) {
    sem_wait(&semaphores.readyToReadA);
    sem_wait(&semaphores.readyToReadB);

    sem_wait(&semaphores.mutexA);
    sem_wait(&semaphores.mutexB);

    pop(queueA);
    pop(queueB);
    consumed_num++;

        printQueue(queueA,
                  "Usunięto z kolejki A po raz " + std::to_string(consumed_num),
                  false);
        printQueue(queueB,
                  "Usunięto z kolejki B po raz " + std::to_string(consumed_num));


    sem_post(&semaphores.mutexB);
    sem_post(&semaphores.mutexA);


    sem_post(&semaphores.placeLeftA);
    sem_post(&semaphores.placeLeftB);
  }
}


void producentA(Queue &queueA, SemsSync &semaphores) {
  srand(time(nullptr) ^ getpid());
  int procuded_num = 0;
  while (procuded_num < PRODUCE_PER_PRODUCER) {
    // sleep(1);
    sem_wait(&semaphores.placeLeftA);
    sem_wait(&semaphores.mutexA);

    if (queueA.tail >= QUEUE_SIZE) {
      throw std::runtime_error("Cannot add to full queue!\n");
    }
    queueA.elements[queueA.tail] = Element('A');
    procuded_num++;
    queueA.tail++;

      printQueue(queueA, "Dodano do kolejki A po raz " + std::to_string(procuded_num));

    sem_post(&semaphores.mutexA);
    sem_post(&semaphores.readyToReadA);

  }
}



void producentB(Queue &queueB, SemsSync &semaphores) {
  srand(time(nullptr) ^ getpid());
  int procuded_num = 0;
  while (procuded_num < PRODUCE_PER_PRODUCER) {
    // sleep(1);
    sem_wait(&semaphores.placeLeftB);
    sem_wait(&semaphores.mutexB);


    if (queueB.tail >= QUEUE_SIZE) {
      throw std::runtime_error("Cannot add to full queue!\n");
    }
    queueB.elements[queueB.tail] = Element('B');
    procuded_num++;
    queueB.tail++;

      printQueue(queueB, "Dodano do kolejki B po raz " + std::to_string(procuded_num));

    sem_post(&semaphores.mutexB);
    sem_post(&semaphores.readyToReadB);
  }
}



// clear && g++ main.cpp -std=c++23 -o semafory && ./semafory
int main() {
  const int SIZE = sizeof(TwoQueues) + sizeof(SemsSync);


  int destriptor = shm_open("buffor", O_CREAT | O_RDWR, 0666);
  ftruncate(destriptor, SIZE);
  void *memPtr = mmap(nullptr, SIZE, PROT_READ | PROT_WRITE, MAP_SHARED,
                   destriptor, 0);


  TwoQueues *queues = static_cast<TwoQueues *>(memPtr);
  SemsSync *semaphores = reinterpret_cast<SemsSync *>(
      reinterpret_cast<char *>(memPtr) + sizeof(TwoQueues));


  new (queues) TwoQueues();
  new (semaphores) SemsSync();
  Queue &queueA = queues->queueA;
  Queue &queueB = queues->queueB;


  int iterNum = 1;
  for (int i=0; i<iterNum; i++) {
    if (fork() == 0) {
      producentA(queueA, *semaphores);
      return 0;
    }

    if (fork() == 0) {
      producentB(queueB, *semaphores);
      return 0;
    }

    if (fork() == 0) {
      consumer(queueA, queueB, *semaphores);
      return 0;
    }
  }

  for (int i = 0; i < 3 * iterNum; i++) {
      waitpid(-1, NULL, 0);
  }


  destroySemaphores(*semaphores);
  munmap(memPtr, SIZE);
  close(destriptor);
  shm_unlink("buffor");

  return 0;
}






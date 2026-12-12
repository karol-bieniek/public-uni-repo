#include <cstdlib>
#include <iostream>
#include <pthread.h>
#include <string>
#include <semaphore.h>
#include <unistd.h>
#include <ctime>

constexpr int QUEUE_SIZE = 4;
constexpr int PRODUCE_PER_PRODUCER = 8;

struct Element {
    char type;
    int value;
    Element(char t) : type(t), value(rand() % 100) {}
    Element() : type(' '), value(-1) {}
};

struct Queue {
    Element elements[QUEUE_SIZE];
    int head = 0;
    int tail = 0;

    bool isEmpty() const { return head == tail; }
    bool isFull() const { return tail - head >= QUEUE_SIZE; }
};

void printQueue(const Queue &queue, const std::string &info="") {
    std::cout << info << " ### [ ";
    for (int i = 0; i < QUEUE_SIZE - 1; i++)
        std::cout << queue.elements[i].type << queue.elements[i].value << " | ";
    std::cout << queue.elements[QUEUE_SIZE - 1].type << queue.elements[QUEUE_SIZE - 1].value << " ] ###\n";
    sleep(2); // dla czytelności
}

class Semaphore {
public:
    Semaphore(int value) {
        if (sem_init(&sem, 0, value) != 0) throw "sem_init failed";
    }
    ~Semaphore() { sem_destroy(&sem); }
    void p() { if (sem_wait(&sem) != 0) throw "sem_wait failed"; }
    void v() { if (sem_post(&sem) != 0) throw "sem_post failed"; }

private:
    sem_t sem;
};

class Condition {
    friend class Monitor;
public:
    Condition() : w(0), waitingCount(0) {}
private:
    Semaphore w;
    int waitingCount;
};

class Monitor {
public:
    Monitor() : s(1) {}
    void enter() { s.p(); }
    void leave() { s.v(); }

    void wait(Condition &cond) {
        ++cond.waitingCount;
        leave();
        cond.w.p();
        --cond.waitingCount;
        enter();
    }

    void signal(Condition &cond) {
        if (cond.waitingCount > 0) cond.w.v();
    }

private:
    Semaphore s;
};

class TwoQueueMonitor : public Monitor {
private:
    Queue queueA;
    Queue queueB;
    Condition full;
    Condition empty;
public:
    void insert(char type) {
        enter();
        while ((type=='A' && queueA.isFull()) || (type=='B' && queueB.isFull()))
            wait(full);

        if(type=='A') queueA.elements[queueA.tail++] = Element('A');
        else queueB.elements[queueB.tail++] = Element('B');

        printQueue(queueA, "Queue A");
        printQueue(queueB, "Queue B");

        signal(empty);
        leave();
    }

    void popPair() {
        enter();
        while (queueA.isEmpty() || queueB.isEmpty())
            wait(empty);

        // Pobranie jednego elementu z każdej kolejki
        for(int i=0; i<queueA.tail-1; ++i) queueA.elements[i] = queueA.elements[i+1];
        queueA.elements[--queueA.tail] = Element();

        for(int i=0; i<queueB.tail-1; ++i) queueB.elements[i] = queueB.elements[i+1];
        queueB.elements[--queueB.tail] = Element();

        printQueue(queueA, "Queue A after pop");
        printQueue(queueB, "Queue B after pop");

        signal(full);
        leave();
    }
};

// Funkcje dla wątków
void* producerA(void* arg) {
    TwoQueueMonitor* monitor = static_cast<TwoQueueMonitor*>(arg);
    srand(time(nullptr) ^ pthread_self());
    for(int i=0;i<PRODUCE_PER_PRODUCER;i++) monitor->insert('A');
    return nullptr;
}

void* producerB(void* arg) {
    TwoQueueMonitor* monitor = static_cast<TwoQueueMonitor*>(arg);
    srand(time(nullptr) ^ pthread_self());
    for(int i=0;i<PRODUCE_PER_PRODUCER;i++) monitor->insert('B');
    return nullptr;
}

void* consumer(void* arg) {
    TwoQueueMonitor* monitor = static_cast<TwoQueueMonitor*>(arg);
    for(int i=0;i<PRODUCE_PER_PRODUCER;i++) monitor->popPair();
    return nullptr;
}

// clear && g++ odchata.cpp -std=c++23 -o odchata && ./odchata
int main() {
    TwoQueueMonitor monitor;

    const int iterNum = 1;
    pthread_t threads[3*iterNum];

    int idx = 0;
    for(int i=0;i<iterNum;i++) {
        pthread_create(&threads[idx++], nullptr, producerA, &monitor);
        pthread_create(&threads[idx++], nullptr, producerB, &monitor);
        pthread_create(&threads[idx++], nullptr, consumer, &monitor);
    }

    for(int i=0;i<idx;i++) pthread_join(threads[i], nullptr);

    return 0;
}

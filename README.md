# Academic & Engineering Portfolio

[![Language: English](https://img.shields.io/badge/Language-English-blue.svg)](#) [![Język: Polski](https://img.shields.io/badge/Język-Polski-red.svg)](README_PL.md)

Curated engineering projects from my Computer Science curriculum at the **Warsaw University of Technology** (Faculty of Electronics and Information Technology - WEiTI). 

Spans four semesters showing progression from low-level systems programming (Assembly x86, C/C++) and core CS fundamentals (algorithms, operating systems, AI from scratch) to modern production-ready full-stack applications (React, Spring Boot, Flask, PostgreSQL, Docker).

---

## Quick Navigation

| Semester | Directory | Focus & Key Projects | Primary Stack |
|:---:|:---|:---|:---|
| **Sem 1** | [`semester-1/baths_manager/`](semester-1/baths_manager) | Facility booking engine & CLI | Python, Curses |
| **Sem 2** | [`semester-2/algorithms-and-data-structures/`](semester-2/algorithms-and-data-structures) | Trees (AVL/BST), Heaps, Graphs, Sorting, Turing | Python, Matplotlib |
| | [`semester-2/oop-c++/`](semester-2/oop-c++) | 2D Epidemic physics simulation, RAII & OOP labs | C++17/20, CMake, GTest, Pygame |
| | [`semester-2/computer-architecture/`](semester-2/computer-architecture) | Low-level BMP image processor (x86-32 & x86-64) | NASM Assembly, C99 |
| **Sem 3** | [`semester-3/online-courses/`](semester-3/online-courses) | E-learning platform (React + Spring Boot + Oracle DB) | Java, Spring Boot, React, Docker |
| | [`semester-3/intro-into-ai/`](semester-3/intro-into-ai) | 7 AI engines from scratch (MLP, Q-Learning, Trees) | Python, NumPy, Gymnasium |
| | [`semester-3/operating-systems/`](semester-3/operating-systems) | Virtual File System & POSIX multithreading sync | C99, C++, POSIX Semaphores/pthreads |
| **Sem 4** | [`semester-4/courses-v2/`](semester-4/courses-v2) | Full-stack learning SaaS with automated E2E tests | Flask, PostgreSQL, React, Selenium |

---

## Semester 1

### [`semester-1/baths_manager`](semester-1/baths_manager) — Facility Management & Reservation System
* **Course:** Introduction to Programming
* **Summary:** Console-based facility reservation manager handling multiple customer tiers, slot availability, and financial reporting.
* **Key Achievements:**
  - Automated scheduling algorithm suggesting earliest collision-free slots.
  - Interactive terminal UI (TUI) powered by `curses` with keyboard navigation.
  - Dynamic pricing engine calculating revenue across peak/off-peak and weekend rates.
  - JSON file persistence with custom error handling and unit test coverage.
* **Stack:** Python 3, `curses`, `unittest`, JSON.

---

## Semester 2

### [`semester-2/algorithms-and-data-structures`](semester-2/algorithms-and-data-structures) — Algorithms & Data Structures
* **Course:** Algorithms and Data Structures (AiSD)
* **Summary:** Ground-up implementations and empirical complexity analysis of fundamental data structures and algorithms.
* **Key Achievements:**
  - **Sorting (`sortowania/`):** Quick, Merge, Insertion, Selection, and Bubble sort compared on synthetic benchmarks and large Polish literary texts (*Pan Tadeusz*).
  - **Trees (`drzewa/`):** Self-balancing AVL tree (rotations: LL, RR, LR, RL) vs standard Binary Search Tree (BST) with operation timing benchmarks.
  - **Heaps (`kopce/`):** Multi-way $d$-ary heaps (2-ary, 5-ary, 7-ary) evaluating tree depth vs extraction/insertion performance.
  - **Graphs (`grafy/`):** 2D grid pathfinding using Dijkstra’s algorithm with a min-priority queue (`heapq`).
  - **Turing Machine (`turing/`):** Deterministic single-tape Turing machine simulator reading transition tables from CSV.
* **Stack:** Python 3, `matplotlib`, `heapq`, `csv`, `unittest`.

### [`semester-2/oop-c++`](semester-2/oop-c++) — Advanced Object-Oriented Programming
* **Course:** Object-Oriented Programming (PROI)
* **Summary:** High-performance computational modeling and clean C++ software engineering.
* **Key Achievements:**
  - **Epidemic Simulation ([`ball-simulator`](semester-2/oop-c++/ball-simulator)):** Hybrid architecture combining a high-performance 2D physics engine in C++ (elastic collisions, momentum conservation, disease contagion states) with a real-time Python/Pygame visualizer and zero-copy Matplotlib graphs.
  - **OOP & RAII Laboratories ([`lab_classes`](semester-2/oop-c++/lab_classes)):**
    - Safe resource management and exception safety via custom RAII file wrappers (`FileRAII`).
    - Polymorphic financial instrument portfolio (`Portfolio`, bonds, stocks, commodities).
* **Stack:** C++17/20, CMake, Google Test (GTest), Python 3, Pygame, Matplotlib.

### [`semester-2/computer-architecture`](semester-2/computer-architecture) — Low-Level Image Processing
* **Course:** Computer Architecture (AK)
* **Summary:** High-performance 24-bit BMP image filter implemented directly in Assembly and integrated with a C driver.
* **Key Achievements:**
  - Function `shadeexceptring`: preserves an annular region and shades out the rest of the image.
  - **x86-32 (`projekt_x86-32/`):** 32-bit Assembly (`cdecl`), manual stack frame management, fixed-point arithmetic (`*256`) eliminating floating-point latency.
  - **x86-64 (`projekt_x86-64/`):** 64-bit AMD64 System V ABI, hardware register optimization, pixel stride alignment.
* **Stack:** x86 / x86-64 Assembly (NASM), C99, GNU Make, BMP format.

---

## Semester 3

### [`semester-3/online-courses`](semester-3/online-courses) — Full-Stack E-Learning Platform (PAP)
* **Course:** Software Engineering / Applications Programming
* **Summary:** Enterprise-style e-learning web platform developed in an Agile team.
* **Key Achievements:**
  - **Backend:** Spring Boot REST API with JWT security, role permissions, lesson authoring, quizzes, private chat, and file uploads.
  - **Frontend:** SPA in React with modular routing and state management.
  - **Database:** Oracle Database with custom PL/SQL triggers, procedures, and sequences handling automated grade tracking and audit logs.
  - Containerized deployment using Docker Compose.
* **Stack:** Java 17, Spring Boot, React, Oracle DB (PL/SQL), Maven, Docker Compose.

### [`semester-3/intro-into-ai`](semester-3/intro-into-ai) — Artificial Intelligence from Scratch
* **Course:** Introduction to Artificial Intelligence (WSI)
* **Summary:** 7 core AI/ML algorithms implemented without high-level ML libraries.
* **Key Achievements:**
  - **Neural Network (`sieci_neuronowe/`):** Multi-Layer Perceptron (MLP) built in NumPy with forward/backprop, ReLU activation, MSE loss, and momentum optimizer.
  - **Reinforcement Learning (`q_learning/`):** Q-Learning agent solving grid navigation in Gymnasium / MiniGrid with $\varepsilon$-greedy exploration.
  - **Decision Trees & Random Forest (`drzewa_decyzyjne/`):** CART decision tree and ensemble Random Forest trained on cardiovascular patient data.
  - **Naive Bayes (`klasifikator_bayesa/`):** SMS spam classifier with Bag-of-Words and Laplace smoothing.
  - **Adversarial Search (`min_max/`):** Minimax with $\alpha$-$\beta$ pruning and custom board heuristics for *Dots and Boxes*.
  - **Optimization (`przeszukiwanie/`):** Gradient Descent & Momentum on non-convex Ackley benchmarks (1D/2D).
  - **Genetic Algorithm (`algorytm_genetyczny/`):** Evolutionary optimizer with roulette/tournament selection and crossover tuning.
* **Stack:** Python 3, NumPy, Pandas, Scikit-learn (benchmarking), Gymnasium, Matplotlib.

### [`semester-3/operating-systems`](semester-3/operating-systems) — Operating Systems & Concurrency
* **Course:** Operating Systems (SO)
* **Summary:** Low-level storage engineering and POSIX process/thread synchronization.
* **Key Achievements:**
  - **Virtual File System (`system_plików/`):** Complete VFS built on a raw binary disk image. Includes superblock metadata, block allocation table, inode-like directory table, formatting, file read/write, allocation mapping, and disk defragmentation.
  - **Process Synchronization (`semafory/`):** Solved the Producer-Consumer problem using bounded circular buffers in shared memory (`mmap`). Implemented using both POSIX Semaphores (`semaphore.h`) and Monitor condition variables (`pthread_mutex_t`, `pthread_cond_t`).
* **Stack:** C99, C++17, POSIX Threads, Semaphores, Shared Memory, Bash.

---

## Semester 4

### [`semester-4/courses-v2`](semester-4/courses-v2) — Production-Grade SaaS Learning Platform (BD2)
* **Course:** Database Systems 2 (BD2)
* **Summary:** Modern, modular educational SaaS platform emphasizing complex database logic and automated quality assurance.
* **Key Achievements:**
  - **Backend:** Flask REST API with Blueprints, session auth, RBAC (`USER`, `EDITOR`, `ADMIN`), quiz validation, forum threads, and private messaging.
  - **Database:** PostgreSQL with PL/pgSQL stored procedures, integrity triggers, custom views, and indexing strategies.
  - **Frontend:** SPA in React 18, Vite, and Tailwind CSS with interactive authoring dashboards.
  - **Testing:** Automated End-to-End (E2E) testing suite using Selenium WebDriver covering all critical user flows.
  - Full technical documentation in [`docs/`](semester-4/courses-v2/docs) and formal architecture report ([`BD2.pdf`](semester-4/courses-v2/BD2.pdf)).
* **Stack:** Python 3.11, Flask, PostgreSQL, PL/pgSQL, React 18, Vite, Tailwind CSS, Selenium WebDriver.

---

## Technical Skills Matrix

* **Languages:** C, C++ (17/20), Python, Java, x86/x86-64 Assembly (NASM), JavaScript, SQL, Bash
* **Full-Stack & Web:** React, Spring Boot, Flask, Vite, RESTful APIs, Docker
* **Databases:** PostgreSQL, Oracle Database, PL/SQL, PL/pgSQL, Schema Design (ER/Relational)
* **Systems & Low-Level:** POSIX Threads, Semaphores, Shared Memory (`mmap`), VFS, CMake, Make, GCC
* **AI & Data Science:** NumPy, Pandas, Gymnasium, Scikit-learn, Matplotlib, Custom ML Models
* **Testing & Tools:** Google Test (GTest), Selenium WebDriver, `unittest`, Git, Linux

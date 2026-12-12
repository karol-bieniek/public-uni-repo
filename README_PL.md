# Portfolio Projektów Akademickich i Inżynierskich

[![Language: English](https://img.shields.io/badge/Language-English-blue.svg)](README.md) [![Język: Polski](https://img.shields.io/badge/Język-Polski-red.svg)](#)

Zestawienie projektów inżynierskich zrealizowanych na kierunku Informatyka na **Politechnice Warszawskiej** (Wydział Elektroniki i Technik Informacyjnych - WEiTI).

Repozytorium obejmuje 4 semestry studiów, prezentując przekrój umiejętności: od programowania niskopoziomowego (Asembler x86, C/C++) i fundamentów informatyki (algorytmy, systemy operacyjne, sztuczna inteligencja od podstaw), aż po nowoczesne aplikacje full-stack gotowe do wdrożenia (React, Spring Boot, Flask, PostgreSQL, Docker).

---

## Szybka nawigacja

| Semestr | Katalog | Zakres i kluczowe projekty | Główny stos technologiczny |
|:---:|:---|:---|:---|
| **Sem 1** | [`semester-1/baths_manager/`](semester-1/baths_manager) | System obsługi rezerwacji pływalni (TUI) | Python, Curses |
| **Sem 2** | [`semester-2/algorithms-and-data-structures/`](semester-2/algorithms-and-data-structures) | Drzewa (AVL/BST), kopce, grafy, sortowania, Turing | Python, Matplotlib |
| | [`semester-2/oop-c++/`](semester-2/oop-c++) | Symulacja fizyczna epidemii w 2D, idiomy RAII i OOP | C++17/20, CMake, GTest, Pygame |
| | [`semester-2/computer-architecture/`](semester-2/computer-architecture) | Niskopoziomowy filtr obrazu BMP (x86-32 i x86-64) | Asembler NASM, C99 |
| **Sem 3** | [`semester-3/online-courses/`](semester-3/online-courses) | Platforma kursowa (React + Spring Boot + Oracle DB) | Java, Spring Boot, React, Docker |
| | [`semester-3/intro-into-ai/`](semester-3/intro-into-ai) | 7 modeli i algorytmów SI od zera (MLP, Q-Learning, Drzewa) | Python, NumPy, Gymnasium |
| | [`semester-3/operating-systems/`](semester-3/operating-systems) | Wirtualny system plików i synchronizacja wątków POSIX | C99, C++, Semafory/pthreads POSIX |
| **Sem 4** | [`semester-4/courses-v2/`](semester-4/courses-v2) | Platforma edukacyjna SaaS z testami automatycznymi E2E | Flask, PostgreSQL, React, Selenium |

---

## Semestr 1

### [`semester-1/baths_manager`](semester-1/baths_manager) — System Obsługi i Rezerwacji Pływalni
* **Przedmiot:** Podstawy Programowania / Wstęp do Informatyki
* **Opis:** Konsolowy system obsługi obiektu rekreacyjnego z modułem rezerwacji, cennikiem taryfowym i raportowaniem finansowym.
* **Kluczowe osiągnięcia:**
  - Algorytm harmonogramowania proponujący najbliższe wolne okna czasowe bez kolizji.
  - Interaktywny terminalowy interfejs użytkownika (TUI) oparty o `curses` z obsługą klawiatury.
  - Moduł rozliczeniowy kalkulujący przychód wg stawek godzinowych, weekendowych i świątecznych.
  - Trwałość danych w formacie JSON oraz pokrycie logiki testami jednostkowymi.
* **Stos:** Python 3, `curses`, `unittest`, JSON.

---

## Semestr 2

### [`semester-2/algorithms-and-data-structures`](semester-2/algorithms-and-data-structures) — Algorytmy i Struktury Danych
* **Przedmiot:** Algorytmy i Struktury Danych (AiSD)
* **Opis:** Implementacja od podstaw oraz analiza złożoności obliczeniowej fundamentalnych struktur i algorytmów.
* **Kluczowe osiągnięcia:**
  - **Sortowania (`sortowania/`):** Quick, Merge, Insertion, Selection oraz Bubble Sort przetestowane na danych syntetycznych i tekście *„Pana Tadeusza”*.
  - **Drzewa (`drzewa/`):** Samorównoważące się drzewo AVL (rotacje LL, RR, LR, RL) vs BST z analizą czasów operacji.
  - **Kopce (`kopce/`):** Kopce wielodrożne $d$-arne (2-, 5-, 7-arne) z badaniem wpływu stopnia rozgałęzienia na czas budowy i ekstrakcji.
  - **Grafy (`grafy/`):** Wyznaczanie najkrótszej ścieżki na siatce 2D algorytmem Dijkstry z kolejką priorytetową (`heapq`).
  - **Maszyna Turinga (`turing/`):** Deterministyczny symulator jednotaśmowy interpretujący tablice przejść z CSV.
* **Stos:** Python 3, `matplotlib`, `heapq`, `csv`, `unittest`.

### [`semester-2/oop-c++`](semester-2/oop-c++) — Zaawansowane Programowanie Obiektowe w C++
* **Przedmiot:** Programowanie Obiektowe (PROI)
* **Opis:** Wysokowydajne modelowanie obliczeniowe i inżynieria oprogramowania w nowoczesnym C++.
* **Kluczowe osiągnięcia:**
  - **Symulator epidemii ([`ball-simulator`](semester-2/oop-c++/ball-simulator)):** Hybrydowa architektura łącząca silnik fizyczny 2D w C++ (zderzenia sprężyste, zasada zachowania pędu, stany infekcji kul) z dynamiczną wizualizacją w Pythonie/Pygame i bezblokowym generowaniem wykresów.
  - **Laboratoria OOP i RAII ([`lab_classes`](semester-2/oop-c++/lab_classes)):**
    - Bezpieczne zarządzanie zasobami i odporność na wyjątki z użyciem RAII (`FileRAII`).
    - Polimorficzny symulator portfela instrumentów finansowych (`Portfolio`, akcje, obligacje, surowce).
* **Stos:** C++17/20, CMake, Google Test (GTest), Python 3, Pygame, Matplotlib.

### [`semester-2/computer-architecture`](semester-2/computer-architecture) — Niskopoziomowe Przetwarzanie Obrazów
* **Przedmiot:** Architektura Komputerów (AK)
* **Opis:** Zoptymalizowany filtr graficzny dla 24-bitowych plików BMP napisany bezpośrednio w asemblerze x86 i połączony z modułem w C.
* **Kluczowe osiągnięcia:**
  - Funkcja `shadeexceptring`: przyciemnianie tła obrazu z zachowaniem nienaruszonego pierścienia o zadanych parametrach.
  - **x86-32 (`projekt_x86-32/`):** Asembler 32-bitowy (`cdecl`), manualne ramki stosu, arytmetyka stałoprzecinkowa (`*256`) eliminująca narzut liczb zmiennoprzecinkowych.
  - **x86-64 (`projekt_x86-64/`):** 64-bitowy standard ABI System V AMD64, optymalizacja rejestrowa i obsługa wyrównania wierszy (*stride*).
* **Stos:** Asembler x86 / x86-64 (NASM), C99, GNU Make, format BMP.

---

## Semestr 3

### [`semester-3/online-courses`](semester-3/online-courses) — Zespołowa Platforma E-Learningowa (PAP)
* **Przedmiot:** Programowanie Aplikacji Poprawnych / Projekt Zespołowy
* **Opis:** Skalowalna platforma edukacyjna stworzona zespołowo w metodyce zwinnej.
* **Kluczowe osiągnięcia:**
  - **Backend:** Bezpieczne REST API w Spring Boot, uwierzytelnianie, autoryzacja ról, edytor lekcji, testy wiedzy, czat i transfer plików.
  - **Frontend:** Aplikacja SPA w React z modułowym routingiem i zarządzaniem stanem.
  - **Baza danych:** Baza Oracle z triggerami, procedurami i sekwencjami PL/SQL automatyzującymi naliczanie punktów i audyt.
  - Konteneryzacja całego środowiska za pomocą Docker Compose.
* **Stos:** Java 17, Spring Boot, React, Oracle DB (PL/SQL), Maven, Docker Compose.

### [`semester-3/intro-into-ai`](semester-3/intro-into-ai) — Sztuczna Inteligencja od Podstaw
* **Przedmiot:** Wstęp do Sztucznej Inteligencji (WSI)
* **Opis:** Implementacje 7 fundamentalnych algorytmów uczenia maszynowego i przeszukiwania bez użycia gotowych frameworków ML.
* **Kluczowe osiągnięcia:**
  - **Sieć neuronowa (`sieci_neuronowe/`):** Wielowarstwowy perceptron (MLP) w NumPy: propagacja w przód i wstecz (backpropagation), ReLU, strata MSE i optymalizator z pędem.
  - **Uczenie ze wzmocnieniem (`q_learning/`):** Agent Q-Learning rozwiązujący nawigację w środowisku Gymnasium / MiniGrid z polityką $\varepsilon$-chciwą.
  - **Drzewa decyzyjne i Random Forest (`drzewa_decyzyjne/`):** Algorytm CART i las losowy wytrenowane na danych kardiologicznych pacjentów.
  - **Klasyfikator bayesowski (`klasifikator_bayesa/`):** Detekcja spamu z modelem Bag-of-Words i wygładzaniem Laplace'a.
  - **Przeszukiwanie w grach (`min_max/`):** Minimax z odcinaniem $\alpha$-$\beta$ i funkcją heurystyczną dla gry *Kropki i Kreski*.
  - **Optymalizacja ciągła (`przeszukiwanie/`):** Spadek gradientu i metoda pędu (Momentum) na funkcji Ackley (1D i 2D).
  - **Algorytm genetyczny (`algorytm_genetyczny/`):** Optymalizator ewolucyjny z selekcją turniejową/ruletkową i badaniem zbieżności.
* **Stos:** Python 3, NumPy, Pandas, Scikit-learn (walidacja), Gymnasium, Matplotlib.

### [`semester-3/operating-systems`](semester-3/operating-systems) — Systemy Operacyjne i Współbieżność
* **Przedmiot:** Systemy Operacyjne (SO)
* **Opis:** Inżynieria pamięci masowej na poziomie binarnym oraz synchronizacja procesów i wątków w standardzie POSIX.
* **Kluczowe osiągnięcia:**
  - **Wirtualny System Plików (`system_plików/`):** Kompletny VFS na pliku dysku wirtualnego: superblok, tablica alokacji bloków, katalog (i-węzły), formatowanie, transfer plików, podgląd mapy bloków i defragmentacja.
  - **Synchronizacja procesów (`semafory/`):** Rozwiązanie problemu Producenta-Konsumenta w buforze cyklicznym w pamięci dzielonej (`mmap`), zaimplementowane przy użyciu semaforów POSIX (`semaphore.h`) oraz monitorów z muteksami i zmiennymi warunkowymi (`pthread_mutex_t`, `pthread_cond_t`).
* **Stos:** C99, C++17, Wątki POSIX, Semafory, Pamięć dzielona (`mmap`), Bash.

---

## Semestr 4

### [`semester-4/courses-v2`](semester-4/courses-v2) — Edukacyjna Platforma SaaS Courses v2 (BD2)
* **Przedmiot:** Bazy Danych 2 (BD2)
* **Opis:** Zaawansowana, produkcyjna platforma SaaS z naciskiem na złożoną logikę bazodanową i automatyzację testów jakości.
* **Kluczowe osiągnięcia:**
  - **Backend:** Modularne API w Flasku (Blueprints), autoryzacja RBAC (`USER`, `EDITOR`, `ADMIN`), kreator kursów i quizów, forum dyskusyjne oraz komunikator.
  - **Baza danych:** PostgreSQL z procedurami składowanymi PL/pgSQL, triggerami spójnościowymi, indeksami i zaawansowanym schematem.
  - **Frontend:** Aplikacja SPA w React 18, Vite i Tailwind CSS z panelami dla studentów, edytorów i administratorów.
  - **Testy automatyczne:** Pakiet testów akceptacyjnych End-to-End (E2E) w Selenium WebDriver pokrywający kluczowe ścieżki użytkownika.
  - Kompletna dokumentacja w [`docs/`](semester-4/courses-v2/docs) oraz formalny raport architektoniczny ([`BD2.pdf`](semester-4/courses-v2/BD2.pdf)).
* **Stos:** Python 3.11, Flask, PostgreSQL, PL/pgSQL, React 18, Vite, Tailwind CSS, Selenium WebDriver.

---

## Podsumowanie kompetencji technicznych

* **Języki programowania:** C, C++ (17/20), Python, Java, Asembler x86 / x86-64 (NASM), JavaScript, SQL, Bash
* **Full-Stack & Web:** React, Spring Boot, Flask, Vite, Tailwind CSS, RESTful API, Docker Compose
* **Bazy danych:** PostgreSQL, Oracle Database, PL/SQL, PL/pgSQL, projektowanie schematów (ER/Relacyjny)
* **Systemowe & Niskopoziomowe:** Wątki POSIX, Semafory, Pamięć dzielona (`mmap`), VFS, CMake, Make, GCC
* **AI & Data Science:** NumPy, Pandas, Gymnasium, Scikit-learn, Matplotlib, własne modele ML
* **Testowanie & Narzędzia:** Google Test (GTest), Selenium WebDriver, `unittest`, Git, Linux

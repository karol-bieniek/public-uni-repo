# Ball Simulator (PROI Project)

Symulacja rozprzestrzeniania się choroby zakaźnej na przykładzie poruszających się kul w ograniczonej przestrzeni dwuwymiarowej.

---

## Założenia

1. **Stan początkowy**
   - Tylko jedna z N kul jest nosicielem choroby.

2. **Ruch kul**
   - Kule zaczynają poruszać się zgodnie z losowym wektorem prędkości początkowej.

3. **Transmisja choroby**
   - W momencie, gdy kula zarażona zderzy się z kulą niezarażoną, następuje transmisja choroby.

4. **Zderzenia**
   - Zderzenia kul oraz zderzenia kul ze ścianą ograniczającą przestrzeń są elastyczne i podlegają prawom fizyki.

5. **Okres zaraźliwości**
   - Każda z zarażonych kul może zarażać tylko przez określony czas T, po czym przechodzi w stan „chora, ale niezaraźliwa”.

6. **Parametry kul**
   - Masa wszystkich kul jest jednakowa.
   - Rozmiar wszystkich kul jest jednakowy.

7. **Kule nieruchome**
   - Część kul jest nieruchoma (parametr wejściowy programu).

8. **Wizualizacja**
   - Symulacja wizualizuje ruch kul oraz wykres liczby kul:
     - zdrowych,
     - zarażonych i wciąż zaraźliwych,
     - chorych powyżej czasu T.

---

## Krótki opis rozwiązania

Projekt składa się z dwóch części:

1. **Moduł obliczeniowy w C++**
   - Oblicza całą symulację i zapisuje pozycje oraz stany kul do pliku CSV.

2. **Interfejs wizualizacyjny w Pythonie**
   - Pobiera dane wejściowe, uruchamia moduł C++ i wyświetla animację przy użyciu Pygame oraz dynamiczny wykres.

> **Uwaga:** Część C++ działa samodzielnie, a Python jest jednym z możliwych sposobów prezentacji wyników.

---

## Część Pythonowa

1. **`main.py`**
   - Pobiera dane wejściowe.
   - Uruchamia plik wykonywalny `run.exe` (moduł C++).
   - Inicjuje animację oraz wykres.

2. **`InputSaver`**
   - Prosty GUI na start:
     - Użytkownik wpisuje liczbę kul ruchomych i nieruchomych.
     - Po kliknięciu **Start** generowany jest plik `init.txt`.

3. **`Plotter`**
   - Tworzy w pamięci wykres liczby kul w różnych stanach.
   - Robi to zamiast tworzenia pliku PNG co jest kosztowną czasowo operacją.

4. **`Ball`**
   - „Opakowanie” dla danych pojedynczej kuli:
     - Pozycja (x, y), promień, status (zdrowy, zarażony, po zarażeniu).

5. **`BallList`**
   - Przechowuje wszystkie kule aktualnej klatki.
   - Tworzy słownik ze stanami kul dla `Plotter`.

6. **`OptimisedDisplay`**
   - Klasa służaca wyświetlaniu:
     - Wczytuje cały plik `simulator.csv` przed animacją.
     - Rysuje klatki w pętli Pygame.
     - Pozwala na pauzę i pokazuje numer klatki.
     - Aktualizuje wykres co 100 ms w tle, aby nie blokować rysowania sceny.

---

## Moduł w C++

Odpowiada za obliczenia:

### Klasy i nazwy przestrzeni

1. **`Vector`**
   - Reprezentuje wektor w płaszczyźnie.
   - Posiada operacje wektorowe w `namespace vectoroperation`.

2. **`FrameCounter`**
   - Zlicza i przechowuje numer aktualnej klatki.
   - Zatrzymuje działanie po osiągnięci podanej wartości.

3. **`Ball`**
   - Reprezentuje pojedynczą kulę:
     - Pozycja i prędkość jako `Vector`.
     - Obiekt `FrameCounter` do zarządzania czasem zaraźliwości.
     - Metody aktualizacji stanu i pozycji.

4. **`SimulationFileHandler`**
   - Obsługa plików CSV:
     - Zapis stanu klatki.
     - Odczyt pliku konfiguracyjnego.

5. **`randomutils`** (namespace)
   - `generateRandomVector(...)` – losowy wektor.
   - `randomIndex(size)` – losowy indeks.

6. **`constants`** (namespace)
   - Stałe symulacji.

7. **`collisionsutils`** (namespace)
   - `calculateVelocityInCollision(...)` – wektor po zderzeniu sprężystym.
   - `calculateNewPositionOutOfWall(...)` – pozycja po odbiciu od ściany (interpolacja).
   - `solveCollisionTime(a,b,c)` – rozwiązanie równania kwadratowego w zakresie [0, dt].
   - `buildSpatialGrid(...)` – podział przestrzeni na siatkę przyspieszającą detekcję kolizji.

8. **`CollisionHandler`**
   - Obsługuje wszystkie kolizje metodą Continuous Collision Detection.

9. **`BallSimulator`**
   - Główna klasa symulacji:
     - Tworzy `CollisionHandler`.
     - Inicjalizuje pozycje i prędkości kul.
     - Wyznacza zarażoną kulę na starcie.
     - Generuje kolejne klatki dla zadanej prędkości symulacji.

---

## Testy

- Do testowania logiki i poprawności implementacji używamy **GoogleTest**.

---

# **Program do obsługi pływalni**

---

## **Cel projektu**
Projekt ma na celu stworzenie programu umożliwiającego obsługę pływalni poprzez:
- Rezerwację biletów na określoną godzinę z uwzględnieniem rodzaju klienta.
- Proponowanie najbliższego dostępnego terminu w przypadku braku biletów.
- Generowanie raportów finansowych z danego dnia.

---

## **Opis programu**
Program pozwala obsługiwać daną pływalnie poprzez funckjonalności:
- Dodawanie nowych basenów do pliku.
- Wczytywania pływalni z pliku.
- Zarządzanie rezerwacjami dla różnych klientów.
- Wyznaczenie najbliższego wolnego terminu w przypadku braku biletów.
- Generowanie raportów o dochodach z rezerwacji z danego dnia.

Program wykorzystuje interfejs tekstowy z biblioteką `curses` i zapisuje dane w formacie JSON.

---

## **Opis klas z pliku classes.py**
1. **Klasa Baths**:
   - Opisuje pływalnie, zawiera m.in. ściężkę do pliku z rezerwacjami i cennikiem.
   - Pozwala na generowanie raportu o przychodzie z danego dnia.
   - Umożliwia sprawdzenie czy basen jest otwarta w danych godzinach.
   - Rzuca wyjątku w momencia podania nieprawidłowych danych.

2. **Klasa Reservation**:
   - Opisuje rezerwację i umożliwia jej dokonie w zależności od typu klienta.
   - Sprawdza dostepność torów i biletów w danej godzinie.
   - Weryfikuje czy warunki zostały spełnione.
   - Tworzy rezerwacje i zapisuje ją do pliku.
   - W momencie niespełnienia warunków poszukuję najbliższej możliwej rezerwacji.
   - Rzuca wyjątkek w momencie podania złych danych.

3. **Klasa Client**:
   - Opisują klienta, który jest używany jako argument w klasie Reservation.

4. **Klasy wyjątków**:
   - Odpowiadają problemom, które mogą zostać wytworzone w programie.

---

## **Opis plików**
```
.
├── baths.json               # Plik przechowujący dane o basenach.
├── main.py                  # Główny plik programu.
├── classes.py               # Plik zawierający definicje klas i wyjątków oraz dwie funkcje.
├── reservation.json         # Przykładowy plik z danymi rezerwacji.
├── price_list.json          # Przykładowy plik z cennikiem, cenu różnią się w zależności od godziny i dnia tygodnia.
├── README.md                # Dokumentacja projektu.
├── test_classes.py          # Plik z testami dla klas i funkcji z pliku classes.py.
└── test_reservation.json    # Plik służacy jako miejsce testu dla testów.
```

---

## **Sposób użycia**

### Obługa programu:
0. Program należy uruchamiać z katalogu, w którym sie on znajduje.
1. Górny i dolny klawisz strzałki umożliwania poruszanie się po menu.
2. Klawisz Enter pozwala wybrać daną opcję z menu.
3. W razie problemu należy postępować zgodnie z poleceniami programu.
4. Program należy uruchamiać z katalogu w którym znajduą się pliki.

### Przykład użycia:
1. Na początku trzeba wybrać pływalnie poprzez załadowanie z pliku, utworzenie nowej (po utworzeniu nalezy ją wczytać z pliku) lub
   wybranie wbudowanej
   (o tym w informacjach dodatkowych).
2. Po wybraniu pływlnie można wygenerować raport podając dzień lub stworzyć rezerwację podając odpowiednie dane
   za pomocą opcji: `Use your baths`.

---

## **Informacje dodatkowe:**
1. Program posiada wbudowaną pływalnię o nazwie `GŁÓWNA`, która za cennik przyjmuję plik price_list.json, a
   za historię rezerwacji plik reservation.json.

---

## **Przyjęte założenia:**
1. Wyszukiwanie najbliższego terminu odbywa się z zachowanie podanego szuku tzn.,
   jeśli klient chciał zarezerwować się w danym dniu na np. 12 i 15 godzinę to
   najbliższy termin będzie uwzględniał 3 godzinną przerwą.
2. Pływalnia jest otwarta również w weekend oraz święta.

---

## **Część reflesyjna**
   Udało mi się spełnić wszystkie wymagania projektu oraz utworzyc nowe funkcjolaności takie jak:
   utworzenie nowej pływalni i jej zapis do pliku.

   Wstępny plan projektu w większości znajduję odzwierciedlenie w finalniej wersji.
   Jedną ze zmian jest utworzenie klasy rezerwacji, która w planach miała zawierać się w klasie pływalni.

   W trakcie tworzenie programu nie natrafiłem na istotne problemy,
   napotkane trudności udawało mi się mniej lub bardziej sprawie rozwiązać.

---

## **Autor**
- Karol Bieniek


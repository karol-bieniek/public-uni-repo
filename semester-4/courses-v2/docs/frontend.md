# Frontend

## Stack

Frontend jest oparty o React 19 i Vite. Routing realizuje `react-router-dom`, a komunikacja z backendem przebiega przez moduły w `frontend/src/services`.

## Wejście aplikacji

- `frontend/src/main.jsx` - montuje aplikację do `#root`
- `frontend/src/App.jsx` - definiuje trasy
- `frontend/src/pages/index.js` - eksportuje strony
- `frontend/src/components/index.js` - eksportuje komponenty wielokrotnego użycia

## Trasy

| Ścieżka | Widok |
| --- | --- |
| `/` | Home |
| `/login` | Logowanie |
| `/register` | Rejestracja |
| `/user-page` | Panel użytkownika |
| `/user-page/course/:studentCourseId` | Widok kursu |
| `/user-page/course/:id/comments` | Komentarze do kursu |
| `/user-page/course/:courseId/:lessonId/comments` | Komentarze do lekcji |
| `/user-page/forum` | Forum |
| `/user-page/chat` | Czat |
| `/admin-page` | Panel administratora |
| `/create-course/:id` | Tworzenie lub edycja kursu |
| `/statistics` | Statystyki |
| `/achievements` | Osiągnięcia |

## Strony

W katalogu `frontend/src/pages` znajdują się widoki dla:

- strony głównej
- logowania i rejestracji
- panelu użytkownika
- panelu administratora
- tworzenia kursu
- kursu, forum, komentarzy i czatu
- statystyk i osiągnięć

## Komponenty

W katalogu `frontend/src/components` znajdują się m.in.:

- sidebar użytkownika
- kafelki kursów i komentarzy
- modal zapisu do kursu i aplikacji o rolę
- edytory tekstu, obrazów i quizów
- komponenty lekcji i listy lekcji
- komponenty do budowania pytań i odpowiedzi quizu

## Warstwa API

Moduły w `frontend/src/services` grupują wywołania backendu według obszaru domenowego:

- kursy
- użytkownicy
- lekcje
- komentarze
- tematy
- quizy
- statystyki
- aplikacje
- osiągnięcia

## Uwagi implementacyjne

- W `frontend/src/App.jsx` trasy są zapisane bez dodatkowej warstwy layoutu.
- Aplikacja korzysta z `BrowserRouter`.
- Widok logowania w obecnym stanie przekierowuje użytkownika do `/user-page`.

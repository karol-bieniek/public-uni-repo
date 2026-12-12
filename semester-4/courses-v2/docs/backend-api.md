# Backend API

## Informacje ogólne

Backend udostępnia endpointy REST pod Flaskiem. Blueprinty są rejestrowane w `backend/app/__init__.py`. Odpowiedzi są zwracane jako JSON.

Bazowy host w środowisku lokalnym to zwykle `http://127.0.0.1:5000`.

## Konta

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/accounts` | Lista wszystkich kont |
| POST | `/accounts` | Dodanie konta |
| PATCH | `/accounts/promote` | Zmiana roli konta |
| GET | `/accounts/<int:account_id>` | Pobranie konta po ID |
| GET | `/accounts/exclude/<int:account_id>` | Lista kont z pominięciem wskazanego użytkownika |
| DELETE | `/accounts/<account_id>` | Usunięcie konta |
| GET | `/accounts/name/<account_id>` | Pobranie nazwy użytkownika |
| POST | `/accounts/login` | Logowanie |
| PATCH | `/accounts/patch/<account_id>` | Aktualizacja danych profilu |
| PATCH | `/accounts/<int:account_id>/exp` | Dodanie doświadczenia |
| GET | `/accounts/<int:account_id>/exp` | Pobranie doświadczenia i poziomu |

## Kursy

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/courses` | Lista kursów |
| POST | `/courses` | Dodanie kursu |
| GET | `/courses/<course_id>` | Szczegóły kursu |
| GET | `/courses/editor/<editor_id>` | Kursy przypisane do edytora |
| POST | `/courses/<course_id>/subjects` | Powiązanie kursu z tematami |
| DELETE | `/courses/<course_id>` | Usunięcie kursu |
| PATCH | `/courses/rename` | Zmiana nazwy kursu |
| PATCH | `/courses/desc` | Zmiana opisu kursu |
| GET | `/courses/student/<int:student_id>` | Kursy studenta |
| GET | `/courses/avaliable/<int:student_id>` | Dostępne kursy do zapisania |
| PATCH | `/courses/unenroll/<int:course_id>/<int:student_id>` | Wypisanie z kursu |
| POST | `/courses/enroll/<int:course_id>/<int:student_id>` | Zapisanie do kursu |
| GET | `/courses/name/<int:course_id>` | Nazwa kursu |
| GET | `/courses/rating/<int:course_id>` | Średnia ocena kursu |
| POST | `/courses/rating/<int:course_id>/<int:student_id>` | Wysłanie oceny kursu |
| GET | `/courses/is_enrolled/<int:course_id>/<int:student_id>` | Sprawdzenie zapisu |
| GET | `/courses/rating/<int:course_id>/<int:student_id>` | Ocena wystawiona przez konkretnego studenta |

## Tematy

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/subjects` | Lista tematów |
| POST | `/subjects` | Dodanie tematu |

## Lekcje

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/lesson` | Lista lekcji |
| POST | `/lesson` | Dodanie lekcji |
| DELETE | `/lesson/<lesson_id>` | Usunięcie lekcji |
| PATCH | `/lesson/rename` | Zmiana nazwy lekcji |
| PATCH | `/lesson/switch` | Zamiana kolejności dwóch lekcji |
| GET | `/lesson/details/<int:lesson_id>` | Szczegóły komponentów lekcji |
| GET | `/lesson/course/<int:student_course_id>` | Lekcje w kursie studenta |
| GET | `/lesson/name/<int:lesson_id>` | Nazwa lekcji |
| PATCH | `/lesson/toggle/<int:lesson_id>` | Zmiana statusu ukończenia lekcji |

## Komponenty

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/component` | Lista komponentów |
| POST | `/component` | Dodanie komponentu |
| DELETE | `/component/<component_id>` | Usunięcie komponentu |
| PATCH | `/component/switch` | Zmiana kolejności komponentów |
| PATCH | `/component/update` | Aktualizacja komponentu |
| POST | `/upload-image` | Wgranie obrazu do komponentu |

Wgrywanie obrazów zapisuje plik do `backend/app/static/uploads` i zwraca publiczny URL.

## Quizy

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/quiz` | Lista quizów |
| POST | `/quiz` | Dodanie quizu |
| DELETE | `/quiz/<quiz_id>` | Usunięcie quizu |
| GET | `/quiz/<quiz_id>` | Szczegóły quizu |
| GET | `/quiz/user/<user_id>` | Quizy użytkownika |
| POST | `/quiz/question` | Dodanie pytania |
| PATCH | `/quiz/question` | Aktualizacja pytania |
| PATCH | `/quiz/question/type` | Zmiana typu pytania |
| DELETE | `/quiz/question/<question_id>` | Usunięcie pytania |
| GET | `/quiz/question/<question_id>` | Szczegóły pytania |
| POST | `/quiz/answere` | Dodanie odpowiedzi |
| PATCH | `/quiz/answere` | Aktualizacja odpowiedzi |
| PATCH | `/quiz/answere/correct` | Przełączenie poprawności odpowiedzi |
| DELETE | `/quiz/answere/<answere_id>` | Usunięcie odpowiedzi |
| PATCH | `/quiz/rename` | Zmiana tytułu quizu |
| PATCH | `/quiz/desc` | Zmiana opisu quizu |
| PATCH | `/quiz/exp` | Zmiana punktów doświadczenia quizu |
| POST | `/quiz/submit` | Zapis wyniku quizu |

## Forum

Blueprint forum jest zarejestrowany z prefiksem `/forum`.

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/forum/posts` | Lista postów |
| POST | `/forum/posts` | Dodanie postu |
| POST | `/forum/reply` | Dodanie odpowiedzi |
| GET | `/forum/posts/<int:post_id>/replies` | Odpowiedzi do postu |

## Komentarze

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| POST | `/comments` | Dodanie komentarza |
| DELETE | `/comments/<comment_id>` | Usunięcie komentarza |
| GET | `/comments/<lesson_or_course_id>` | Pobranie komentarzy dla kursu lub lekcji |

Parametr `is_lesson` w query string decyduje, czy identyfikator dotyczy lekcji, czy kursu.

## Aplikacje użytkowników

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/application/pending` | Lista oczekujących aplikacji |
| POST | `/application` | Utworzenie aplikacji |
| PATCH | `/application/status` | Zmiana statusu aplikacji |
| GET | `/application/get/<int:account_id>` | Aplikacje użytkownika |

## Osiągnięcia

Blueprint achievements jest zarejestrowany z prefiksem `/achievements`.

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/achievements/` | Lista wszystkich osiągnięć |
| GET | `/achievements/<int:user_id>` | Osiągnięcia użytkownika |
| POST | `/achievements/init/<int:user_id>` | Inicjalizacja stanu osiągnięć użytkownika |
| POST | `/achievements/progress` | Aktualizacja progresu osiągnięcia |

## Chat

Blueprint czatu jest zarejestrowany z prefiksem `/chat`.

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/chat/history` | Historia rozmowy między dwoma użytkownikami |
| POST | `/chat/send` | Wysłanie wiadomości |
| GET | `/chat/active/<int:logged_id>` | Aktywne rozmowy użytkownika |
| GET | `/chat/users/<int:logged_id>` | Lista użytkowników dostępnych do czatu |

## Statystyki

| Metoda | Ścieżka | Opis |
| --- | --- | --- |
| GET | `/statistics/lessons/<int:userId>` | Liczba ukończonych lekcji |
| GET | `/statistics/quizzes/<int:userId>/<int:quizId>` | Wynik quizu dla użytkownika |
| GET | `/statistics/courses/<int:userId>/<int:courseId>` | Postęp kursu użytkownika |

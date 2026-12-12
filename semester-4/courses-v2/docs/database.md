# Baza danych

## Zakres

Katalog `database/` zawiera schemat PostgreSQL oraz funkcje i procedury używane przez backend.

## Główne pliki

| Plik | Zawartość |
| --- | --- |
| `create.sql` | Typy enum, tabele i podstawowy schemat |
| `account.sql` | Funkcje związane z kontami i aplikacjami |
| `courses.sql` | Funkcje dla kursów |
| `lesson.sql` | Funkcje dla lekcji |
| `quiz.sql` | Funkcje dla quizów, pytań i odpowiedzi |
| `statistics.sql` | Funkcje statystyk postępu |
| `comment.sql` | Funkcje komentarzy |
| `achievement.sql` | Tabele i logika osiągnięć |
| `account_achievement.sql` | Stan osiągnięć użytkownika |
| `components.sql` | Logika komponentów lekcji |

## Modele danych

### Konto

Przechowuje dane logowania, rolę, doświadczenie, poziom i avatar użytkownika.

### Kursy i tematy

Kurs ma nazwę, opis, poziom trudności i edytora. Tematy są powiązane z kursami przez tabelę pośrednią `subject_courses`.

### Lekcje i komponenty

Lekcje należą do kursów i mają kolejność. Komponenty lekcji przechowują tekst, obraz albo quiz i również mają kolejność.

### Quizy

Quiz zawiera pytania i odpowiedzi. Pytanie ma typ `SINGLE`, `MULTY` albo `TEXT`.

### Postęp studenta

Tabele `student_courses`, `student_lesson` i `student_quiz` przechowują zapis na kurs, ukończenie lekcji oraz wyniki quizów.

### Forum i czat

Forum korzysta z tabeli `forum_messages`. Czat prywatny korzysta z tabeli `direct_messages`.

### Komentarze

Komentarze mogą dotyczyć kursu albo lekcji. W `create.sql` widoczna jest też wersja partycjonowana po dacie.

### Osiągnięcia

Osiągnięcia są definiowane globalnie w `achievement`, a stan użytkownika przechowuje `account_achievement`.

## Typy enum

- `role_enum` - role użytkowników
- `difficulty_enum` - poziom trudności kursu
- `quiz_enum` - typ pytania quizowego
- `type_enum` - typ komponentu
- `application_status_enum` - status aplikacji
- `achievement_status_enum` - status osiągnięcia

## Relacje

- `courses.editor_id -> account.id`
- `lessons.course_id -> courses.id`
- `components.lesson_id -> lessons.id`
- `components.quiz_id -> quiz.id`
- `quiz_question.quiz_id -> quiz.id`
- `quiz_answer.question_id -> quiz_question.id`
- `student_courses.course_id -> courses.id`
- `student_courses.student_id -> account.id`
- `student_lesson.student_courses_id -> student_courses.id`
- `student_lesson.lesson_id -> lessons.id`
- `student_quiz.student_lesson_id -> student_lesson.id`
- `forum_messages.parent_id -> forum_messages.id`

## Funkcje biznesowe

W SQL znajdują się m.in. funkcje do:

- dodawania kursu i lekcji
- pobierania szczegółów kursu i lekcji
- zapisu i wypisu z kursu
- oceny kursu
- zarządzania pytaniami i odpowiedziami quizów
- podsumowania postępu użytkownika
- obsługi komentarzy i aplikacji

## Uruchomienie schematu

Skrypt `database/create.sql` tworzy typy i tabele. Wymaga aktywnego połączenia z PostgreSQL oraz ustawionego `DATABASE_URL` zgodnego z konfiguracją backendu.

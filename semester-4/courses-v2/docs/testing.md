# Testy

## Charakter testów

Katalog `tests/` zawiera testy end-to-end oparte o Selenium. To nie są klasyczne testy jednostkowe backendu, tylko skrypty uruchamiane przeciwko działającej aplikacji w przeglądarce.

Obok nich znajduje się też `tests/test_database.py`, czyli zestaw integracyjnych testów PostgreSQL. Ten plik nie uruchamia przeglądarki; łączy się bezpośrednio z bazą i sprawdza schemat oraz najważniejsze funkcje SQL.

## Zależności

- uruchomiony frontend na `http://localhost:5173`
- uruchomiony backend Flask
- sterownik przeglądarki zgodny z Selenium

## Pliki

| Plik | Opis |
| --- | --- |
| `driver.py` | Otwiera przeglądarkę i kieruje na stronę startową |
| `test_login.py` | Scenariusz logowania |
| `test_register.py` | Scenariusz rejestracji i ponownego logowania |
| `test_forum.py` | Dodawanie postu na forum |
| `test_admin.py` | Scenariusz administracyjny |
| `test_create_course.py` | Scenariusz tworzenia kursu |
| `test_edit_profile.py` | Edycja profilu użytkownika |
| `test_editor.py` | Scenariusze dla edytora |
| `test_database.py` | Integracyjne testy bazy PostgreSQL |

## Praktyczne uruchomienie

Obecne skrypty są uruchamiane bezpośrednio jako programy Pythona, na przykład:

```bash
python tests/test_login.py
python tests/test_register.py
python tests/test_forum.py
python tests/test_database.py
```

Do testów bazy wymagany jest ustawiony `DATABASE_URL` wskazujący na PostgreSQL z załadowanym schematem i funkcjami z katalogu `database/`.


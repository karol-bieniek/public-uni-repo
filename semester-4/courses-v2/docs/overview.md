# Architektura i przepływ danych

## Cel aplikacji

Aplikacja obsługuje platformę edukacyjną, w której użytkownik może przeglądać kursy, uczestniczyć w lekcjach, rozwiązywać quizy, pisać na forum, wysyłać wiadomości prywatne i śledzić postęp nauki. Konta mogą mieć różne role, co wpływa na zakres dostępnych akcji.

## Warstwy systemu

### Backend

Backend jest zbudowany w Flasku. Punkt wejścia znajduje się w `backend/run.py`, a aplikacja jest tworzona w fabryce `create_app()` zdefiniowanej w `backend/app/__init__.py`.

Backend odpowiada za:

- rejestrację blueprintów REST API
- konfigurację połączenia z PostgreSQL przez SQLAlchemy
- obsługę przesyłania plików do katalogu `static/uploads`
- CORS dla frontendu uruchomionego lokalnie

### Frontend

Frontend jest aplikacją React uruchamianą przez Vite. Routing jest zdefiniowany w `frontend/src/App.jsx`, a start aplikacji w `frontend/src/main.jsx`.

Frontend odpowiada za:

- prezentację stron użytkownika, administratora i edytora kursów
- interakcję z REST API przez warstwę `frontend/src/services`
- komponowanie widoków z komponentów wielokrotnego użytku

### Baza danych

Warstwa danych opiera się na PostgreSQL. Skrypty w `database/` definiują tabele, typy enum, funkcje PL/pgSQL i procedury pomocnicze.

## Główne przepływy

### Logowanie i konto

Frontend wysyła dane do endpointów kont, a backend zwraca dane konta, role i parametry profilu. Na tej podstawie aplikacja kieruje użytkownika do odpowiedniego widoku.

### Kursy i lekcje

Kursy są budowane z lekcji, a lekcje z komponentów. Komponent może reprezentować tekst, obraz albo quiz.

### Quizy

Quiz składa się z pytań i odpowiedzi. Backend zwraca szczegóły quizu wraz z pytaniami i odpowiedziami, a wynik jest zapisywany w tabeli postępu studenta.

### Forum i komentarze

Forum działa jako osobny obszar dyskusji z postami i odpowiedziami. Komentarze mogą być przypięte do kursów albo lekcji.

### Czat

Czat prywatny przechowuje historię wiadomości między dwoma użytkownikami i listę aktywnych rozmów.

## Role użytkowników

- `USER` - podstawowy uczestnik platformy
- `EDITOR` - użytkownik uprawniony do tworzenia i edycji treści edukacyjnych
- `ADMIN` - użytkownik z najszerszym zakresem uprawnień

## Foldery kluczowe

- `backend/app/routes/` - blueprinty REST
- `backend/app/services/` - logika biznesowa i zapytania do bazy
- `frontend/src/pages/` - strony aplikacji
- `frontend/src/components/` - komponenty UI
- `database/` - schemat i funkcje SQL

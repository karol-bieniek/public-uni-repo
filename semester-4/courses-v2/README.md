# bd2-projekt-zespół-14

Platforma edukacyjna zbudowana jako aplikacja full-stack. Backend działa w Flasku z PostgreSQL i udostępnia REST API dla kont, kursów, lekcji, quizów, forum, czatu, komentarzy, aplikacji użytkowników, osiągnięć i statystyk. Frontend to aplikacja React uruchamiana przez Vite.

## Dokumentacja

- [Architektura i przepływ danych](docs/overview.md)
- [Backend API](docs/backend-api.md)
- [Frontend](docs/frontend.md)
- [Baza danych](docs/database.md)
- [Testy](docs/testing.md)

## Szybki start

Wymagania:

- Python 3.11 lub nowszy
- Node.js 18+ oraz npm
- PostgreSQL z ustawionym `DATABASE_URL`

Uruchomienie backendu:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Uruchomienie frontendu:

```bash
cd frontend
npm install
npm run dev
```

Domyślne adresy środowiska deweloperskiego:

- frontend: `http://localhost:5173`
- backend: `http://127.0.0.1:5000`

## Struktura repozytorium

- `backend/` - aplikacja Flask, konfiguracja, blueprinty i logika serwisów
- `frontend/` - aplikacja React z widokami i komponentami UI
- `database/` - skrypty SQL do utworzenia schematu i funkcji bazodanowych
- `tests/` - skrypty Selenium do testów end-to-end

## Zakres funkcji

- logowanie i rejestracja użytkowników
- role użytkowników: `USER`, `EDITOR`, `ADMIN`
- tworzenie i zarządzanie kursami, lekcjami, komponentami i quizami
- zapisywanie się na kursy, oceny i postęp nauki
- komentarze do kursów i lekcji
- forum z postami i odpowiedziami
- czat prywatny między użytkownikami
- aplikacje na role i obsługa osiągnięć
- statystyki ukończenia lekcji, kursów i quizów

## Przykładowe Konta
- ADMIN: test@gmail.com - 1234
- EDITOR: editor@gmail.com - 1234
- USER: x@gmail.com - x

## Uwagi techniczne

- Backend włącza CORS wyłącznie dla `http://localhost:5173`.
- Pliki przesyłane przez edytor komponentów trafiają do `backend/app/static/uploads`.
- Schemat bazy i funkcje pomocnicze są opisane w katalogu `database/`.

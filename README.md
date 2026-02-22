# Best TV Shows in Genre (FastAPI)

Small API that solves the HackerRank challenge:

> Given a genre, return the TV series with the highest `imdb_rating`.  
> If there is a tie, return the alphabetically lower `name`.

It uses the HackerRank mock REST API:

- `GET https://jsonmock.hackerrank.com/api/tvseries`
- Paginated with `?page=<num>`

Core logic is implemented in [`tvseries.bestInGenre`](tvseries.py), with genre token matching in [`tvseries._genre_matches`](tvseries.py).  
FastAPI routes are in [main.py](main.py), mainly [`main.get_best_show`](main.py), [`main.health_check`](main.py), and [`main.root`](main.py).

---

## HackerRank Problem Summary

For each TV series record in `data`, relevant fields include:

- `name` (String)
- `genre` (String, comma-separated)
- `imdb_rating` (Number)

Selection rules:

1. Filter by input genre (case-insensitive exact token match).
2. Pick highest `imdb_rating`.
3. On tie, pick alphabetically smaller `name`.

### Sample

- Input: `Action`  
  Output: `Game of Thrones`

- Input: `Animation`  
  Output: `Avatar: The Last Airbender`  
  (tie with `Rick and Morty`, alphabetical tiebreak)

---

## API Endpoints

Base URL (local): `http://localhost:8000`

- `GET /` → welcome payload
- `GET /health` → health check
- `POST /best-show` → best show by genre
- `GET /docs` → Swagger UI

### `POST /best-show`

Request body:

```json
{
  "genre": "Action"
}
```

Response body:

```json
{
  "genre": "Action",
  "best_show": "Game of Thrones"
}
```

---

## Run Locally (Poetry)

Requirements: Python 3.12+, Poetry

```bash
poetry install
poetry run python main.py
```

Test quickly:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/best-show \
  -H "Content-Type: application/json" \
  -d '{"genre":"Animation"}'
```

---

## Run with Docker

Using [Dockerfile](Dockerfile):

```bash
docker build -t best-tv-shows-api:latest .
docker run -p 8000:8000 best-tv-shows-api:latest
```

Using [docker-compose.yml](docker-compose.yml):

```bash
docker compose up --build
```

---

## Tests

Unit tests are in [tests/test_tvseries.py](tests/test_tvseries.py) and [tests/test_genre_matches.py](tests/test_genre_matches.py).

Run:

```bash
pytest -q
```

---

## Project Structure

- [main.py](main.py): FastAPI app and routes
- [tvseries.py](tvseries.py): HackerRank solution logic
- [tests/test_tvseries.py](tests/test_tvseries.py): selection/tiebreak tests
- [tests/test_genre_matches.py](tests/test_genre_matches.py): genre matching tests
- [Dockerfile](Dockerfile): container build
- [docker-compose.yml](docker-compose.yml): local container orchestration
- [pyproject.toml](pyproject.toml): dependencies and project config

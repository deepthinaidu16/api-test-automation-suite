# API Test Automation Suite — reqres.in

A dual-track automated test suite for the public [reqres.in](https://reqres.in) REST API:
a Python/Pytest suite and an equivalent Postman collection runnable via Newman.

## Tech stack

- **Python 3** + [`requests`](https://docs.python-requests.org/) — HTTP client
- **Pytest** — test runner, fixtures, parametrization
- **pytest-html** — self-contained HTML test reports
- **jsonschema** — JSON Schema validation of API responses
- **Postman** — collection of the same requests with inline test scripts
- **Newman** — CLI runner for the Postman collection (CI-friendly)

## Project layout

```
.
├── tests/
│   ├── test_smoke.py              # 1 basic connectivity check
│   ├── test_users_crud.py         # GET/POST/PUT/DELETE on /users
│   ├── test_schema_validation.py  # JSON Schema checks + negative schema tests
│   ├── test_auth.py               # /login, /register, Bearer token reuse
│   └── test_data_driven.py        # parametrized IDs, payloads, edge cases
├── schemas/
│   ├── user_single_schema.json
│   └── user_list_schema.json
├── utils/
│   ├── config.py                  # BASE_URL + API key
│   └── client.py                  # requests.Session wrapper (get/post/put/delete)
├── postman/
│   └── collection.json            # Postman/Newman equivalent of the CRUD + auth tests
├── pytest.ini
├── requirements.txt
├── .env                           # local only, gitignored — holds REQRES_API_KEY
├── .env.example                   # committed template
├── .gitignore
└── README.md
```

## API key requirement

reqres.in requires an `x-api-key` header on every request. Get a **free key** at
[app.reqres.in/api-keys](https://app.reqres.in/api-keys) and set it as `REQRES_API_KEY`,
either as a shell environment variable or in a `.env` file — see "Setting the API key on
macOS" below.

- The Python client (`utils/config.py`) calls `load_dotenv()` on import, so a `.env` file
  in the project root is picked up automatically; a real shell-exported variable always
  wins if both are set. Falls back to the placeholder `reqres-free-v1` if neither is set
  (which produces `401` responses).
- The Postman collection reads the key from the `apiKey` collection variable (default
  `reqres-free-v1`). Override it with `--env-var apiKey=your-real-key-here` when running
  Newman, or edit the variable in Postman.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

(`requirements.txt` pins: `requests`, `pytest`, `jsonschema`, `pytest-html`, `python-dotenv`.)

For Newman:

```bash
npm install -g newman
```

## Setting the API key on macOS

**Option A — terminal (current session only):**

```bash
export REQRES_API_KEY="your-real-key-here"
```

This only lasts for the current terminal session/tab.

**Option B — terminal (persist across sessions):**

Add the export line to your shell profile (zsh is the default shell on modern macOS):

```bash
echo 'export REQRES_API_KEY="your-real-key-here"' >> ~/.zshrc
source ~/.zshrc
```

**Option C — `.env` file (recommended for this project):**

A `.env` file already exists at the project root with your key and is excluded from git
via `.gitignore`. `utils/config.py` loads it automatically — no `export` needed, just
`source .venv/bin/activate && pytest`. To set it up from scratch (e.g. on a new machine):

```bash
cp .env.example .env
# then edit .env and set REQRES_API_KEY=your-real-key-here
```

Never commit `.env` — it's already in `.gitignore`. Only `.env.example` (a placeholder
template) is meant to be committed.

## Running the Python tests

```bash
# Run everything, generates reports/report.html
pytest

# Run a single file
pytest tests/test_users_crud.py

# Run a single test
pytest tests/test_auth.py::test_login_with_valid_credentials_returns_token

# Verbose output
pytest -v
```

`pytest.ini` already wires up `--html=reports/report.html --self-contained-html`, so every
run produces a standalone HTML report — open `reports/report.html` in a browser afterward.

## Running the Postman collection with Newman

```bash
newman run postman/collection.json

# with a real API key
newman run postman/collection.json --env-var apiKey=your-real-key-here
```

## Coverage

**34 Python test cases** across 5 files, covering:

| Area | Tests |
|---|---|
| Smoke | 1 — basic `GET /users` connectivity |
| CRUD | 6 — list, get, 404, create, update, delete |
| Schema validation | 4 — real response shape checks + 2 tests that assert `jsonschema` catches a missing field / wrong type |
| Auth | 5 — login (valid/missing password), register (valid/missing password), Bearer token reuse on a follow-up request |
| Data-driven / edge cases | 18 — parametrized existing/nonexistent user IDs, multiple create payloads, missing fields, empty body, invalid ID types |

Endpoints exercised: `GET /users`, `GET /users/{id}`, `POST /users`, `PUT /users/{id}`,
`DELETE /users/{id}`, `POST /login`, `POST /register`.

The **Postman collection** mirrors the CRUD and auth requests (11 requests) with inline
`pm.test()` assertions on status codes and key response fields, and chains the `/login`
token into a Bearer-authenticated follow-up request.

## Notes

- With a valid `REQRES_API_KEY` set, all 34 Python tests and all 11 Postman requests
  (20 assertions) pass against the live API. Without a valid key, requests that hit the
  live API return `401` — this is a reqres.in platform requirement, not a suite defect.

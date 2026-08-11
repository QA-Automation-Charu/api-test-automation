# API Test Automation Framework

A Python + pytest API test automation framework built against
[restful-booker](https://restful-booker.herokuapp.com) — a free, public REST API
designed specifically for QA test automation practice (auth, CRUD, no signup required).

## What this covers

- **Authentication** — token generation, valid vs invalid credentials
- **CRUD operations** — create, read, update (full + partial), delete a booking
- **Negative test cases** — invalid IDs, missing auth, malformed payloads
- **Fixtures & cleanup** — bookings created during tests are torn down automatically
- **HTML test report** — generated via `pytest-html`

## Project structure

```
api-test-automation/
├── README.md
├── requirements.txt
├── pytest.ini
├── config.py                  # base URL / constants
├── conftest.py                # shared fixtures (auth token, created booking, cleanup)
├── tests/
│   ├── test_auth.py           # authentication test cases
│   ├── test_booking_crud.py   # create/read/update/delete test cases
│   └── test_negative_cases.py # invalid input / error handling test cases
└── .github/workflows/tests.yml  # CI: runs the suite on every push
```

## Setup (local)

```bash
# 1. Clone your repo (after you've pushed it — see below)
git clone https://github.com/<your-username>/api-test-automation.git
cd api-test-automation

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Running the tests

```bash
# Run the full suite
pytest

# Run with an HTML report
pytest --html=report.html --self-contained-html

# Run a specific file
pytest tests/test_auth.py -v
```

## Pushing this to GitHub from scratch

```bash
cd api-test-automation
git init
git add .
git commit -m "Initial API test automation framework"

# Create a new repo on github.com first (no README/gitignore, so it's empty),
# then link it:
git remote add origin https://github.com/<your-username>/api-test-automation.git
git branch -M main
git push -u origin main
```

Once pushed, the included GitHub Actions workflow (`.github/workflows/tests.yml`)
will automatically run the full test suite on every push — useful to mention in an
interview as "I set up CI so tests run automatically on every commit."

## Notes for interview talking points

- Uses **fixtures** for setup/teardown (a booking created in a test is deleted afterward,
  keeping the API state clean between runs)
- Separates **positive** and **negative** test cases into distinct files, mirroring how
  a real test suite is organized
- `config.py` centralizes the base URL so environment changes (e.g., staging vs prod)
  only need to happen in one place
- CI integration (GitHub Actions) demonstrates automated regression testing on every commit

# PHP Travels - Test Automation

Selenium-based test automation for the PHP Travels demo application.  
Developed as part of the COCUS QA Automation Challenge.

## Prerequisites

- **Python** 3.10 or higher
- **Google Chrome** (latest version recommended)
- **ChromeDriver** – auto-managed by Selenium 4.6+

## Dependencies

All dependencies are listed in `requirements.txt`:

| Package      | Version | Purpose                    |
|--------------|---------|----------------------------|
| selenium     | ≥4.15.0 | Browser automation         |
| pytest       | ≥7.4.0  | Test framework             |
| pytest-order | ≥1.2.0  | Test execution ordering    |

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd PhpTravels
```

### 2. Create virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

> If you get an execution policy error on Windows PowerShell, run:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running Tests

### Run all tests

```bash
pytest
```

or

```bash
python -m pytest tests/ -v
```

### Run specific test file

```bash
pytest tests/test_login.py -v
pytest tests/test_logout.py -v
pytest tests/test_flights.py -v
```

### Run with step-by-step pauses (interactive)

To pause at each action and continue with Enter:

```bash
set STEP_MODE=1
pytest tests/test_flights.py -v -s
```

**Windows PowerShell:**
```powershell
$env:STEP_MODE="1"; pytest tests/test_flights.py -v -s
```

### Run headless (no browser window)

Edit `utils/driver.py` and change `create_driver(headless=True)` in the driver fixture, or add a `--headless` option if needed.

## Test Data

All test data is defined in `utils/config.py`:

| Data              | Value                    | Usage                          |
|-------------------|--------------------------|--------------------------------|
| TEST_EMAIL        | user@phptravels.com      | Valid login                    |
| TEST_PASSWORD     | demouser                 | Valid login                    |
| INVALID_EMAIL     | invalid@example.com      | Invalid email scenario         |
| INVALID_PASSWORD  | wrongpassword            | Invalid password scenario      |
| DEPARTURE_CITY    | LIS (Lisbon, Portugal)   | Flight search - departure      |
| ARRIVAL_CITY      | PAR (Paris, France)      | Flight search - arrival        |

## Test Scenarios

| Test                          | Description                                      |
|-------------------------------|--------------------------------------------------|
| Login success                 | Valid credentials → redirects to Dashboard       |
| Login invalid password        | Valid email + invalid password → error + attempts remaining |
| Login invalid email           | Invalid email → error message only               |
| Logout                        | Logout from Dashboard → success message          |
| Flight search (no results)    | LIS–PAR search with date → "No flights found"    |

## Project Structure

```
PhpTravels/
├── pages/              # Page Object Model
│   ├── base_page.py    # Base class with common actions
│   ├── login_page.py
│   ├── dashboard_page.py
│   └── flights_page.py
├── tests/              # Test cases
│   ├── conftest.py     # Pytest fixtures
│   ├── test_login.py
│   ├── test_logout.py
│   └── test_flights.py
├── utils/              # Utilities
│   ├── config.py       # URLs, credentials, test data
│   └── driver.py       # WebDriver factory
├── requirements.txt
├── pytest.ini
└── README.md
```

## Configuration

- **Base URL:** `https://www.phptravels.net`
- **Timeouts:** Default 10s, element wait 15s (in `utils/config.py`)
- **Test order:** Managed by `pytest-order` for consistent execution

## Notes

- Tests run in a defined order (login → invalid scenarios → logout → flights).
- The invalid-password test uses a teardown fixture to perform a successful login and reset the failed-attempts counter.
- Use an interactive terminal when running with `STEP_MODE=1`; `input()` does not work in non-interactive environments.

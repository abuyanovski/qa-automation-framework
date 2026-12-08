# Selenium QA Automation Framework

![Python 3.9+](https://cdn.jsdelivr.net/gh/abuyanovski/qa-automation-framework@main/docs/badges/python.svg)
![Selenium WebDriver](https://cdn.jsdelivr.net/gh/abuyanovski/qa-automation-framework@main/docs/badges/selenium.svg)
![pytest 9.x](https://cdn.jsdelivr.net/gh/abuyanovski/qa-automation-framework@main/docs/badges/pytest.svg)
![GitHub Actions CI](https://cdn.jsdelivr.net/gh/abuyanovski/qa-automation-framework@main/docs/badges/github-actions.svg)
![Allure reporting](https://cdn.jsdelivr.net/gh/abuyanovski/qa-automation-framework@main/docs/badges/allure.svg)
[![Checkpoint: 13 passed, 1 expected xfail](https://cdn.jsdelivr.net/gh/abuyanovski/qa-automation-framework@main/docs/badges/checkpoint.svg)](#current-checkpoint)

UI and API test automation for the SauceDemo store and the JSONPlaceholder REST API, built with Python, Selenium WebDriver, pytest, and GitHub Actions. The project combines manual test design, reusable page objects, a reusable API client, reporting hooks, and CI execution.

The suite has 14 automated tests: 10 UI tests for login, inventory, cart, and checkout, and 4 API tests for JSONPlaceholder `/posts`. The latest single-browser checkpoint finished with 13 passed and 1 expected failure, which documents SauceDemo's `error_user` checkout behavior. [Current checkpoint](#current-checkpoint)

This is an active portfolio project. It shows the finished test code and the QA thinking behind it: coverage planning, test data choices, validation strategy, and current suite health.

## AI Transparency

This project was built with AI assistance.

AI supported parts of the development process, including implementation, refactoring, debugging, documentation, and iteration. Project direction, framework design, test coverage decisions, review, and final validation were all handled by the repository owner.

Any AI-generated output was reviewed, adjusted, and validated before being accepted. Final responsibility for the code, documentation, and test behavior remains with the repository owner.

## Current Tests

| Suite | Coverage | Automated checks |
| --- | --- | --- |
| Login UI | Standard and locked-out user paths | Redirect validation, inventory load checks, error message checks |
| Inventory UI | Product sorting and product details | Price ordering, item count stability, detail page data consistency |
| Cart UI | Add, remove, and reset state | Badge count, cart contents, removal sync, reset app state behavior |
| Checkout UI | Successful checkout, validation, and `error_user` behavior | Overview item consistency, required-field validation, completion state observation |
| API | JSONPlaceholder `/posts` through the shared API client | `GET /posts`, `GET /posts/1`, `POST /posts`, and `DELETE /posts/1` with response validation |

The API suite uses the reusable client in [api/base_api_client.py](api/base_api_client.py). See [test_artifacts/api_posts_test_cases.md](test_artifacts/api_posts_test_cases.md) for its current scope. Broader API scenarios are planned in the manual workbook and Postman scaffolding but are not implemented in pytest yet.

## Current Checkpoint

Latest verified single-browser full-suite checkpoint:

```bash
HEADLESS=True pytest -m "ui or api" --browser chrome
```

Latest verified result:

```text
13 passed, 1 xfailed
```

The expected `xfail` documents SauceDemo `error_user` checkout behavior. It is tracked on purpose because the abnormal behavior is useful QA evidence, not a hidden failure.

A plain `pytest` run behaves differently from the checkpoint above: `pytest.ini` excludes `api` by default, and the root `conftest.py` runs the 10 UI tests in both Chrome and Firefox.

## Tech Stack

| Layer | Tools |
| --- | --- |
| Language | Python |
| Test runner | pytest |
| UI automation | Selenium WebDriver, Chrome, Firefox, webdriver-manager |
| API automation | requests |
| Reporting | pytest-html, pytest-json-report, allure-pytest |
| Architecture | Page Object Model, shared fixtures, reusable client classes |
| CI | GitHub Actions |

## Project Structure

```text
qa-automation-framework/
├── .github/
│   └── workflows/
│       └── python-test.yml
├── api/
│   └── base_api_client.py
├── config/
│   └── config.py
├── docs/
│   ├── badges/
│   └── saucedemo_manual_test_cases_with_api.xlsx
├── allure-results/
├── pages/
│   ├── base_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── inventory_page.py
│   └── login_page.py
├── reports/
├── test_artifacts/
│   ├── api_posts_test_cases.md
│   ├── saucedemo_manual_test_cases_regenerated.md
│   ├── ui_checkout_test_cases.md
│   └── ui_login_test_cases.md
├── tests/
│   ├── api/
│   │   └── test_posts_api.py
│   └── ui/
│       ├── test_cart.py
│       ├── test_checkout.py
│       ├── test_inventory.py
│       └── test_login.py
├── utils/
│   └── driver_factory.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup

Prerequisites:

- Python 3.9+
- pip
- Chrome or Firefox for UI execution

Installation:

```bash
git clone https://github.com/abuyanovski/qa-automation-framework.git
cd qa-automation-framework
pip install -r requirements.txt
```

## Configuration

The framework reads settings from environment variables in [config/config.py](config/config.py).

| Variable | Purpose | Default |
| --- | --- | --- |
| `BASE_URL` | UI base URL placeholder | `http://www.example.com` |
| `API_BASE_URL` | API base URL | `http://jsonplaceholder.typicode.com` |
| `BROWSER` | Browser selection for UI tests. Supports `chrome`, `firefox`, `all`, or comma-separated values | `chrome,firefox` |
| `HEADLESS` | Run browser headless | `False` |
| `IMPLICIT_WAIT` | Selenium implicit wait seconds | `6` |
| `EXPLICIT_WAIT` | Selenium explicit wait seconds | `10` |
| `SCREENSHOT_PATH` | Screenshot output directory | `screenshots` |
| `LOG_LEVEL` | Logging level placeholder | `INFO` |
| `CHROMEDRIVER_PATH` | Optional ChromeDriver executable path | unset |
| `GECKODRIVER_PATH` | Optional GeckoDriver executable path | unset |

- `BASE_URL` exists in config, but the current SauceDemo page objects still use direct page URLs.
- UI tests select browsers with the pytest `--browser` option or the `BROWSER` environment variable. Supported values are `chrome`, `firefox`, `all`, or comma-separated values such as `chrome,firefox`. The command-line option takes precedence.
- Without `CHROMEDRIVER_PATH`, webdriver-manager reuses or downloads the ChromeDriver that matches the installed Chrome version.
- The GitHub Actions workflow sets `HEADLESS=true` for CI runs.
- The shared API client returns raw responses, so negative REST cases can assert expected error payloads such as `400`, `404`, and later `422` directly in pytest.

## Running the Tests

| Goal | Command |
| --- | --- |
| Default UI run across Chrome and Firefox | `pytest` |
| All UI tests across Chrome and Firefox | `pytest tests/ui` |
| UI tests in Chrome | `pytest tests/ui --browser chrome` |
| UI tests in Firefox | `pytest tests/ui --browser firefox` |
| UI tests in both browsers explicitly | `pytest tests/ui --browser chrome,firefox` |
| Full suite in one browser | `pytest -m "ui or api" --browser chrome` |
| Full suite with the default UI browsers | `pytest -m "ui or api"` |
| API tests only | `pytest -m api` |
| Login tests | `pytest tests/ui/test_login.py` |
| Checkout tests | `pytest tests/ui/test_checkout.py` |
| API posts tests | `pytest tests/api/test_posts_api.py -m api` |

Headless full-suite run in PowerShell:

```powershell
$env:HEADLESS="True"; pytest -m "ui or api"
```

Run a single test:

```bash
pytest tests/ui/test_login.py::TestLogin::test_successful_login_TC_LOGIN_001
pytest tests/ui/test_checkout.py::TestCheckout::test_successful_checkout_with_valid_customer_information_TC_CHECKOUT_001
pytest tests/api/test_posts_api.py::TestPostsApi::test_get_single_post -m api
```

## Reporting

| Report type | Command or behavior |
| --- | --- |
| Console progress | Built into pytest hooks in `conftest.py` |
| HTML report | `pytest tests/ui --html=reports/ui-report.html --self-contained-html` |
| Failure screenshots | Captured automatically for UI failures |
| Allure results | `pytest tests/ui --alluredir=allure-results` |
| Static Allure report | `allure generate allure-results --clean -o allure-report` |

Serve Allure locally after installing the Allure CLI:

```bash
allure serve allure-results
```

Generated output in `reports/`, `allure-results/`, and `screenshots/` is ignored by Git except for placeholder files.

## Continuous Integration

The [GitHub Actions workflow](.github/workflows/python-test.yml) runs on pushes and pull requests to `main`. It:

- Installs the dependencies.
- Runs the UI tests in headless Chrome with JSON and self-contained HTML reports.
- Uploads the `reports/` directory as a build artifact.

The workflow sets `BASE_URL=https://www.saucedemo.com`, `BROWSER=chrome`, and `HEADLESS=true`.

## Test Documentation

The manual workbook, [docs/saucedemo_manual_test_cases_with_api.xlsx](docs/saucedemo_manual_test_cases_with_api.xlsx), documents 18 cases. The UI automation maps to its login, inventory, cart, and checkout case IDs.

| Manual suite | Count | Case IDs |
| --- | ---: | --- |
| SauceDemo UI | 10 | `TC_LOGIN_001`, `TC_LOGIN_002`, `TC_INV_001`, `TC_INV_002`, `TC_CART_001`, `TC_CART_002`, `TC_CART_003`, `TC_CHECKOUT_001`, `TC_CHECKOUT_002`, `TC_CHECKOUT_003` |
| API scenarios | 8 | `TC_API_001` through `TC_API_008` |
| Summary tracker | 1 sheet | Execution status, priority, and automation readiness |

| Asset | Purpose |
| --- | --- |
| [test_artifacts/api_posts_test_cases.md](test_artifacts/api_posts_test_cases.md) | Current automated API scope |
| [test_artifacts/ui_login_test_cases.md](test_artifacts/ui_login_test_cases.md) | Login UI test notes |
| [test_artifacts/ui_checkout_test_cases.md](test_artifacts/ui_checkout_test_cases.md) | Checkout UI test notes |
| [test_artifacts/saucedemo_manual_test_cases_regenerated.md](test_artifacts/saucedemo_manual_test_cases_regenerated.md) | Manual SauceDemo end-to-end scenarios |
| [tests/ui/](tests/ui/) and [pages/](pages/) | UI tests and page objects |
| [tests/api/test_posts_api.py](tests/api/test_posts_api.py) and [api/base_api_client.py](api/base_api_client.py) | API tests and the shared client |
| [.postman/resources.yaml](.postman/resources.yaml) | Postman local workspace registration |
| [postman/environments/New Environment.environment.yaml](postman/environments/New%20Environment.environment.yaml) | Starter Postman environment |
| [postman/globals/workspace.globals.yaml](postman/globals/workspace.globals.yaml) | Starter Postman globals |

## Next Development Steps

- Automate the planned API cases `TC_API_001` through `TC_API_008`. The workbook and Postman scaffolding reserve them, but they are not part of the current pytest API suite.
- Add more UI and API scenarios. Current automation covers representative flows, not the full application.

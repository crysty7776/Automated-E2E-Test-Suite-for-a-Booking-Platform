# Automated E2E Test Suite for a Booking Platform

[![Playwright Hotel Booking QA Suite](https://github.com/crysty7776/Automated-E2E-Test-Suite-for-a-Booking-Platform/actions/workflows/tests.yml/badge.svg)](https://github.com/crysty7776/Automated-E2E-Test-Suite-for-a-Booking-Platform/actions/workflows/tests.yml)

End-to-end UI, API, and BDD test automation framework for [Restful Booker Platform](https://automationintesting.online/), built with **Python**, **Playwright**, and **Pytest**.

## Highlights
* **Architecture:** Page Object Model (`Pages/`, `Tests/`, `features/`) + reusable `admin_page` fixture.
* **Hybrid API + UI Testing:** Fast API authentication (cookie injection bypassing Login UI), API setup, UI verification, and guaranteed `DELETE` API teardown.
* **Network Mocking (`page.route`):** Intercepts room API responses to inject custom UI data and simulates HTTP `500` errors for frontend resilience checks.
* **BDD & Dynamic Data:** Gherkin scenarios with `pytest-bdd` (`features/contact.feature`), realistic data generation with `Faker`, and dynamic future booking dates.
* **Parallel Execution & CI/CD:** Runs concurrently via `pytest-xdist` (`-n auto`) in GitHub Actions with `pytest-rerunfailures`, PR quality gate, and failure trace/screenshot artifacts.
* **API Collection & Manual QA:** Postman collection in `API/` and Qase manual test cases in `Manual_test_cases/`.

## Quick Start
```bash
git clone [https://github.com/crysty7776/Automated-E2E-Test-Suite-for-a-Booking-Platform.git](https://github.com/crysty7776/Automated-E2E-Test-Suite-for-a-Booking-Platform.git)
cd Automated-E2E-Test-Suite-for-a-Booking-Platform
pip install -r requirements.txt
playwright install chromium


pytest -n auto
pytest -m smoke
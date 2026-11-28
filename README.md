### gh auth switch --user GorakhSawant

# QA Automation Platform

A scalable test automation platform built with **Python, Playwright and Pytest** to demonstrate modern Quality Engineering practices across UI, API, integration, CI/CD, infrastructure and reliability testing.

This project is developed incrementally as a hands-on SDET learning and portfolio project.

## Objectives

- Build a maintainable UI automation framework using Playwright and Python.
- Implement reliable tests using Pytest.
- Follow Page Object Model (POM) and reusable framework design principles.
- Develop API and integration testing capabilities.
- Implement CI/CD pipelines for automated execution.
- Learn Docker, Kubernetes and AWS from a Quality Engineering perspective.
- Explore performance, reliability and resilience testing.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Automation programming language |
| Playwright | Browser automation |
| Pytest | Test runner and framework |
| pytest-html | HTML test reporting |
| Git | Version control |
| GitHub | Source code repository |

## Project Structure

```text
qa-automation-platform/
│
├── tests/
│   ├── ui/
│   ├── api/
│   ├── integration/
│   ├── smoke/
│   └── regression/
│
├── framework/
│   ├── pages/
│   ├── api_clients/
│   ├── utilities/
│   └── configuration/
│
├── test_data/
├── schemas/
├── docs/
├── reports/
├── .gitignore
├── pytest.ini
└── README.md
```

## Prerequisites

- Python 3
- Git
- pip
- Playwright-supported browser

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/GorakhSawant/qa-automation-platform.git

cd qa-automation-platform
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install pytest playwright pytest-playwright pytest-html
```

### 5. Install Playwright browsers

```bash
playwright install chromium
```

## Running Tests

### Run all tests

```bash
pytest
```

### Run UI tests

```bash
pytest tests/ui/
```

### Run tests with browser visible

```bash
pytest tests/ui/ --headed
```

### Run tests with HTML reporting

```bash
mkdir -p reports

pytest tests/ui/ --headed --html=reports/report.html --self-contained-html
```

### Open the HTML report

```bash
open reports/report.html
```

### Run a specific test

```bash
pytest tests/ui/test_browser_navigation.py --headed
```

## Current Implementation

- Playwright browser navigation.
- Page title validation.
- UI heading validation.
- Pytest-based test execution.
- HTML reporting.

## Planned Enhancements

- Page Object Model (POM).
- Reusable fixtures and configuration.
- Locator management and reusable page components.
- API automation framework.
- API and UI combined workflows.
- Schema validation.
- Database testing.
- Test data management.
- Logging and reporting enhancements.
- CI/CD integration with GitHub Actions.
- Docker-based test execution.
- Kubernetes deployment validation.
- AWS infrastructure and cloud testing.
- Performance testing using Locust.
- Reliability and resilience testing.

## Learning Roadmap

The project will evolve through the following stages:

1. Python fundamentals and coding practice.
2. Playwright UI automation.
3. Pytest framework architecture.
4. API and database testing.
5. CI/CD and Docker.
6. Kubernetes.
7. AWS and Terraform.
8. Performance, reliability and resilience testing.

## Author

Gorakh Sawant

SDET | Quality Engineering | UI & API Automation | Python | Playwright

# Python API Automation Franework

## Overview
A REST API test automation framework built using Python, Pytest and Requests.

## Technologies
- Python
- Pytest
- Requests
- Pytest HTML

## Test Coverage
- GET requests
- POST requests
- Positive test scenarios
- Negative test scenarios
- HTTP status validation
- JSON response validation
- Parametrized testing

## Installation

```bash 
git clone YOUR_REPOSITORY_URL_HERE
cd qa-api-automation

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
```

## Execution

```bash
python -m pytest -v
```

## Generate HTML Report

```bash
python -m pytest -v \
--html=reports/api-test-report.html \
--self-contained-html 
```
## API Under Test 
JSONPlaceholder:
https://jsonplaceholder.typicode.com/

## Author
Jonel Mariano

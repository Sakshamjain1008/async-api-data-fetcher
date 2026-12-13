# Async API Data Fetcher CLI

A Python command-line application that asynchronously fetches data from REST APIs, validates responses, handles temporary failures with retries, and exports the results into CSV or JSON files.

## Features

- Asynchronous HTTP requests using `httpx` and `asyncio`.
- Data validation using Pydantic.
- Concurrent API requests.
- Retry mechanism with exponential backoff.
- Error handling for network failures, timeouts, and HTTP errors.
- Logging for application events.
- CSV and JSON data export.
- Automated tests using pytest and mocking.

## Tech Stack

- Python
- HTTPX
- asyncio
- Pydantic
- pytest
- pytest-asyncio

## Project Structure

```text
async-api-data-fetcher/
├── app/
│   ├── __init__.py
│   ├── client.py
│   ├── exporter.py
│   ├── logger.py
│   ├── main.py
│   └── models.py
├── tests/
│   ├── test_client.py
│   ├── test_exporter.py
│   └── test_models.py
├── output/
├── .gitignore
├── pytest.ini
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd async-api-data-fetcher
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Fetch posts with JSON export:

```bash
python -m app.main --ids 1 2 3 4 5 --format json
```

Fetch posts with CSV export:

```bash
python -m app.main --ids 1 2 3 4 5 --format csv
```

The application fetches posts from JSONPlaceholder and saves the results in the `output/` directory.

## Running Tests

Execute the test suite:

```bash
python -m pytest -v
```

The tests cover:

- Successful API requests.
- Server error retries.
- Timeout recovery.
- HTTP 404 handling.
- Retry exhaustion.
- Pydantic model validation.
- CSV and JSON exports.

## API Source

This project uses the JSONPlaceholder API:

https://jsonplaceholder.typicode.com/

## Learning Outcomes

This project demonstrates practical Python backend engineering concepts, including asynchronous programming, HTTP communication, data validation, exception handling, logging, retry strategies, and automated testing.

## Author

Created as part of my AI Engineering learning journey.

# Pydantic Job Posting Validator

A Python project built using **Pydantic** to validate and clean messy job posting data collected from web scrapers and forms.

## Project Overview

Job postings often contain inconsistent or invalid data, such as incorrect URLs, negative salary values, extra spaces in job titles, and missing locations.

This project uses Pydantic models and custom validators to ensure that only valid and properly structured job postings are accepted.

## Features

- **Data Validation:** Uses Pydantic `BaseModel` to define structured job posting data.
- **Type Validation:** Validates field types such as strings, floats, booleans, and URLs.
- **Salary Validation:** Ensures salary values cannot be negative using `Field(ge=0)`.
- **Title Cleaning:** Uses `@field_validator` to remove leading/trailing spaces and normalize repeated spaces.
- **Model Validation:** Uses `@model_validator` to ensure on-site jobs have a location.
- **Error Handling:** Captures validation errors and provides clear error messages for invalid records.
- **Data Processing:** Separates valid job postings from invalid ones using `parse_postings()`.

## Tech Stack

- Python
- Pydantic
- Pytest

## Project Structure

```text
pydantic-job-posting-validator/
│
├── job_board.py
├── test_job_board.py
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/mahajanprachii/pydantic-job-posting-validator.git
```

Navigate to the project directory:

```bash
cd pydantic-job-posting-validator
```

Install dependencies:

```bash
pip install pydantic pytest
```

## Run Tests

Execute the test suite:

```bash
python -m pytest -v
```

## Test Results

All 8 test cases passed successfully.

The tests cover:

- Required fields and default values
- Salary type conversion and validation
- URL validation
- Title cleaning
- Empty title rejection
- On-site location validation
- Separation of valid and invalid job postings
- Error message formatting

## Key Concepts Learned

- Pydantic BaseModel
- Field constraints
- Type coercion
- Field validators
- Model validators
- ValidationError handling
- Python type hints
- Unit testing with Pytest

## Author

**Prachi Mahajan**

GitHub: [mahajanprachii](https://github.com/mahajanprachii)

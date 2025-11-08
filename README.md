# Checkout Endpoint Automation

## Overview

This project contains automation scripts for testing the `POST /checkout` endpoint of the RapidPOS mock API.  
It includes tests for successful and declined payments and verifies the database state after transactions.  

---

## Folder Structure

```
checkout_tests/
├── .github/
│   └── workflows/
│       └── ci.yml            # GitHub Actions CI workflow
├── .env                      # Environment variables
├── db_helper.py              # PostgreSQL database helper
├── test_checkout.py          # Automation tests
└── README.md                 # Project documentation
```

---

## Test Plan

### Test Scenarios

**1. Positive Tests (Successful Payments)**
- Single item purchase with a valid card.
- Multiple items purchase with a valid card.
- Minimum and maximum allowed purchases.

**2. Negative Tests (Declined Payments)**
- Invalid card number.
- Expired card.
- Insufficient funds.
- Missing payment fields.
- Empty cart.
- Invalid CVV format.

**3. Database Validation**
- `sales_hdr.payment_status` reflects success/failure.
- `sales_lin` entries match the purchased items.
- Total amounts are correctly calculated.

**4. Boundary / Security Cases**
- High quantities.
- Duplicate requests.
- SQL injection attempts.
- Masking of sensitive data in logs/responses.

---

## Automation Scripts

### Dependencies

Install required Python packages:

```
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the project root with the following content:

```
API_BASE_URL=http://localhost:3000
DB_HOST=localhost
DB_PORT=5432
DB_NAME=rapidpos
DB_USER=postgres
DB_PASSWORD=yourpassword
```

### Running Tests

To run all tests with coverage, use the following command:

```
pytest test_checkout.py -v --cov=. --cov-report=term --cov-report=xml
```

- Generates a **terminal coverage report** and `coverage.xml` for CI pipelines.  
- Tests validate both **API responses** and **database state**.

## CI Pipeline (GitHub Actions)

The CI pipeline is defined in `.github/workflows/ci.yml`.

### Steps
1. Checkout the repository.
2. Setup Python environment.
3. Spin up PostgreSQL using Docker.
4. Install dependencies.
5. Run tests with coverage.
6. Publish **JUnit XML** test results.
7. Fail the pipeline if code coverage < 70%.

### Trigger
- Runs on **push** or **pull request** to the `main` branch.

### Artifacts
- JUnit XML test results are uploaded for CI dashboards.
- Coverage reports are available for review.

## Notes
- Extend `test_checkout.py` for additional test scenarios or **data-driven testing**.
- Ensure PostgreSQL is running locally or in the CI environment before executing tests.
- The CI pipeline mirrors local execution for consistency.
- For large-scale testing, consider using **Docker Compose** to spin up both API and DB together.

## Author
Carl Eslabon  
RapidPOS Software Integration Test Engineer Take-Home

## Submission Info
Full Name: Carl Eslabon  
Method/Job Site: Indeed
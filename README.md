# Phase 2 - Task 15: Trust Layer Integration & Dry Run

## Overview

Task 15 implements the **Trust Layer** for the PlaceMux AI hiring platform. The project demonstrates a complete end-to-end trust workflow by generating offers, digitally signing them using SHA256 hashing, verifying signatures for tamper detection, tracking offer status, generating explainability reports, calculating trust metrics, and producing final reports.

The objective is to ensure that every generated offer is authentic, verifiable, tamper-evident, and fully demoable.

---

# Objectives

* Generate employment offers from candidate and job data.
* Digitally sign every generated offer.
* Verify signatures using SHA256 hash comparison.
* Detect offer tampering.
* Track offer lifecycle status.
* Generate explainability for trust decisions.
* Calculate trust metrics.
* Produce evaluation and trust reports.
* Execute complete Trust Layer pipeline.
* Support Dry Run execution for verification.

---

# Project Structure

```text
Phase2_Task15_Trust_Layer_Integration/

│
├── app.py
├── main.py
├── config.py
├── requirements.txt
├── report.md
├── README.md
├── .gitignore
│
├── data/
│   ├── raw/
│   │   ├── students.csv
│   │   ├── jobs.csv
│   │   └── offers.csv
│   │
│   └── processed/
│       ├── signed_offers.json
│       ├── verification_results.csv
│       ├── status_tracking.csv
│       ├── trust_report.csv
│       └── pipeline_summary.json
│
├── logs/
│   ├── task15.log
│   ├── pipeline.log
│   └── error.log
│
├── reports/
│   ├── evaluation_report.txt
│   ├── edge_case_report.txt
│   ├── api_test_report.txt
│   └── trust_signoff_report.md
│
├── src/
│   ├── __init__.py
│   ├── logger.py
│   ├── exception.py
│   ├── utils.py
│   ├── data_loader.py
│   ├── routes.py
│   ├── offer_generator.py
│   ├── signer.py
│   ├── verifier.py
│   ├── status_tracker.py
│   ├── explainability.py
│   ├── metrics.py
│   ├── report_generator.py
│   └── trust_pipeline.py
│
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_offer_generator.py
    ├── test_trust_edge_cases.py
    ├── test_signer.py
    ├── test_verifier.py
    ├── test_pipeline.py
    └── test_api.py
```

---

# Features

* End-to-end Trust Layer workflow
* Offer generation
* SHA256 digital signature generation
* Signature verification
* Tamper detection
* Status tracking
* Explainability generation
* Trust metrics calculation
* Report generation
* FastAPI REST APIs
* Dry Run support
* Comprehensive logging
* Exception handling
* Edge case handling
* Unit testing

---

# Trust Pipeline Flow

```text
Students + Jobs
        │
        ▼
Offer Generation
        │
        ▼
Digital Signing (SHA256)
        │
        ▼
Signature Verification
        │
        ▼
Status Tracking
        │
        ▼
Explainability
        │
        ▼
Metrics Calculation
        │
        ▼
Report Generation
        │
        ▼
Pipeline Summary
```

---

# Technologies Used

* Python 3.13+
* FastAPI
* Pandas
* NumPy
* Uvicorn
* Pytest
* JSON
* CSV
* SHA256 Hashing

---

# Installation

Clone the repository:

```bash
git clone https://github.com/lalita-codes/Phase2_Task15_Trust_Layer_Integration.git
```

Move into the project:

```bash
cd Phase2_Task15_Trust_Layer_Integration
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Pipeline

Execute the complete Trust Layer pipeline:

```bash
python main.py
```

The pipeline performs:

* Dataset loading
* Offer generation
* Digital signing
* Signature verification
* Status tracking
* Explainability generation
* Metrics calculation
* Report generation

---

# Running the API

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

# Available API Endpoints

| Method | Endpoint          | Description                     |
| ------ | ----------------- | ------------------------------- |
| GET    | /                 | API Health Check                |
| GET    | /health           | Application Health              |
| POST   | /pipeline/run     | Execute Complete Trust Pipeline |
| POST   | /pipeline/dry-run | Execute Dry Run Verification    |
| GET    | /pipeline/status  | Get Pipeline Status             |

---

# Output Files

Generated inside:

```text
data/processed/
```

Files:

* signed_offers.json
* verification_results.csv
* status_tracking.csv
* trust_report.csv
* pipeline_summary.json

Reports generated inside:

```text
reports/
```

Example reports:

* evaluation_report.txt
* edge_case_report.txt
* api_test_report.txt
* trust_signoff_report.md

---

# Metrics Generated

The pipeline calculates:

* Total Offers
* Verified Offers
* Tampered Offers
* Verification Success Rate
* Tamper Detection Rate
* Precision
* Recall
* False Positive Rate
* Average Trust Score
* Maximum Trust Score
* Minimum Trust Score

---

# Testing

Run all unit tests:

```bash
pytest tests/ -v
```

Example:

```text
===================================
54 passed
===================================
```

---

# Edge Cases Handled

* Empty datasets
* Missing input files
* Missing required columns
* Empty offers
* Missing signatures
* Invalid signature format
* Duplicate signatures
* Invalid offer data
* Tampered offers
* Pipeline execution failures
* API validation errors
* Internal server exceptions

---

# Logging

Logs are stored inside:

```text
logs/
```

Includes:

* Pipeline execution logs
* Error logs
* Application logs

---

# Definition of Done

* End-to-end Trust Layer execution completed.
* Offers digitally signed.
* Signatures verified successfully.
* Tampering detected through SHA256 verification.
* Trust metrics generated.
* Reports generated.
* API endpoints operational.
* Unit tests passing.
* Pipeline demo-ready.

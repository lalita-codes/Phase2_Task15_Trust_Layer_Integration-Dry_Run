"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Purpose:
--------
Stores all project paths, constants, pipeline settings,
status values, and evaluation thresholds.

=========================================================
"""

# =========================================================
# Imports
# =========================================================

from pathlib import Path

# =========================================================
# Project Directories
# =========================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

LOG_DIR = BASE_DIR / "logs"
REPORT_DIR = BASE_DIR / "reports"

# =========================================================
# Input Files
# =========================================================

STUDENTS_FILE = RAW_DATA_DIR / "students.csv"
JOBS_FILE = RAW_DATA_DIR / "jobs.csv"
OFFERS_FILE = RAW_DATA_DIR / "offers.csv"

# =========================================================
# Output Files
# =========================================================

SIGNED_OFFERS_FILE = (
    PROCESSED_DATA_DIR / "signed_offers.json"
)

VERIFICATION_RESULTS_FILE = (
    PROCESSED_DATA_DIR / "verification_results.csv"
)

STATUS_TRACKING_FILE = (
    PROCESSED_DATA_DIR / "status_tracking.csv"
)

TRUST_REPORT_FILE = (
    PROCESSED_DATA_DIR / "trust_report.csv"
)

PIPELINE_SUMMARY_FILE = (
    PROCESSED_DATA_DIR / "pipeline_summary.json"
)

# =========================================================
# Report Files
# =========================================================

EVALUATION_REPORT = (
    REPORT_DIR / "evaluation_report.txt"
)

EDGE_CASE_REPORT = (
    REPORT_DIR / "edge_case_report.txt"
)

API_TEST_REPORT = (
    REPORT_DIR / "api_test_report.txt"
)

TRUST_SIGNOFF_REPORT = (
    REPORT_DIR / "trust_signoff_report.md"
)

# =========================================================
# Log Files
# =========================================================

APPLICATION_LOG = LOG_DIR / "task15.log"

PIPELINE_LOG = LOG_DIR / "pipeline.log"

ERROR_LOG = LOG_DIR / "error.log"

# =========================================================
# Company Information
# =========================================================

COMPANY_NAME = "PlaceMux"

DEFAULT_JOINING_DAYS = 30

DEFAULT_SALARY_LPA = 8.00

# =========================================================
# Offer Status
# =========================================================

STATUS_GENERATED = "Generated"

STATUS_SENT = "Sent"

STATUS_VIEWED = "Viewed"

STATUS_SIGNED = "Signed"

STATUS_VERIFIED = "Verified"

STATUS_COMPLETED = "Completed"

VALID_STATUSES = [

    STATUS_GENERATED,
    STATUS_SENT,
    STATUS_VIEWED,
    STATUS_SIGNED,
    STATUS_VERIFIED,
    STATUS_COMPLETED

]

# =========================================================
# Verification Status
# =========================================================

VERIFICATION_PENDING = "Pending"

VERIFICATION_SUCCESS = "Verified"

VERIFICATION_FAILED = "Tampered"

VALID_VERIFICATION_STATUS = [

    VERIFICATION_PENDING,
    VERIFICATION_SUCCESS,
    VERIFICATION_FAILED

]

# =========================================================
# Trust Score
# =========================================================

MAX_TRUST_SCORE = 100

DEFAULT_TRUST_SCORE = 100

# =========================================================
# Evaluation Thresholds
# =========================================================

PRECISION_THRESHOLD = 0.80

RECALL_THRESHOLD = 0.80

FALSE_POSITIVE_THRESHOLD = 0.10

# =========================================================
# Required Columns
# =========================================================

REQUIRED_STUDENT_COLUMNS = [

    "student_id",
    "student_name",
    "degree",
    "branch",
    "cgpa",
    "skills",
    "experience_years",
    "preferred_domain",
    "location"

]

REQUIRED_JOB_COLUMNS = [

    "job_id",
    "company",
    "job_title",
    "required_skills",
    "minimum_cgpa",
    "experience_required",
    "domain",
    "location"

]

REQUIRED_OFFER_COLUMNS = [

    "offer_id",
    "student_id",
    "student_name",
    "job_id",
    "company",
    "job_title",
    "salary_lpa",
    "offer_date",
    "joining_date",
    "offer_status",
    "verification_status"

]

# =========================================================
# Create Required Directories
# =========================================================

DIRECTORIES = [

    DATA_DIR,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    LOG_DIR,
    REPORT_DIR

]

for directory in DIRECTORIES:
    directory.mkdir(
        parents=True,
        exist_ok=True
    )
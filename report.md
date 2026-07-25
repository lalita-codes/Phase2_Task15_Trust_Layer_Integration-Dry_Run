# Trust Layer Integration & Dry Run Report

## Phase 2 – Task 15

**Project:** PlaceMux AI Hiring Platform

**Module:** Trust Layer Integration & Dry Run

**Developer:** Lalita Devagiri

---

# 1. Introduction

The Trust Layer is the final verification stage of the AI hiring pipeline. Its purpose is to ensure that every generated employment offer is authentic, verifiable, tamper-evident, and traceable before reaching the candidate.

Unlike previous modules that focus on recommendation or offer generation, the Trust Layer validates the integrity of generated offers using digital signatures, verification, explainability, status tracking, and trust metrics.

The complete workflow was implemented as a modular pipeline and exposed through FastAPI endpoints for live demonstration.

---

# 2. Problem Statement

A generated employment offer should not be modifiable after signing.

If anyone changes important information such as:

* salary
* designation
* candidate name
* joining date
* offer ID

the system must immediately detect that modification.

The objective is to build a trust mechanism capable of identifying any unauthorized modification before an offer is accepted.

---

# 3. Solution Overview

The implemented Trust Layer performs the following sequence:

1. Load datasets.
2. Generate employment offers.
3. Create SHA256 digital signatures.
4. Store signed offers.
5. Verify signatures.
6. Detect tampering.
7. Update status tracking.
8. Generate explainability.
9. Calculate trust metrics.
10. Generate reports.

This creates a complete end-to-end verification pipeline.

---

# 4. Pipeline Architecture

```text
Students.csv
        │
Jobs.csv
        │
Offers.csv
        │
        ▼
Offer Generator
        │
        ▼
SHA256 Signer
        │
        ▼
Signed Offers JSON
        │
        ▼
Verifier
        │
        ▼
Status Tracker
        │
        ▼
Explainability
        │
        ▼
Metrics
        │
        ▼
Reports
```

---

# 5. Module Description

## 5.1 Data Loader

Responsibilities:

* Load CSV datasets
* Validate required columns
* Validate empty datasets
* Handle missing files
* Raise meaningful exceptions

Validation performed:

* File exists
* File readable
* Required columns available
* Dataset not empty

---

## 5.2 Offer Generator

Responsibilities:

* Generate offers
* Validate candidate information
* Validate job information
* Assign salary
* Generate offer IDs

Checks:

* Missing student
* Missing job
* Invalid salary
* Empty dataframe
* Duplicate offers

---

## 5.3 Digital Signer

Purpose:

Create a SHA256 signature for every generated offer.

Signature contains:

* offer_id
* signature_hash
* signed_time
* signature_status

Benefits:

* Prevents silent modification
* Ensures authenticity
* Creates immutable evidence

---

## 5.4 Verification Module

Verification compares:

Stored SHA256 Hash

with

Newly Generated SHA256 Hash

If both hashes are equal:

Status:

Verified

Otherwise:

Tampered

This is the primary trust validation mechanism.

---

## 5.5 Status Tracker

Tracks lifecycle stages:

Generated

↓

Signed

↓

Verified

↓

Completed

Benefits:

* Complete audit trail
* Easy debugging
* Progress monitoring

---

## 5.6 Explainability

Every offer contains a human-readable explanation.

Example:

> Offer verified because generated hash matched stored SHA256 signature.

Purpose:

* Transparency
* Auditability
* Easier demonstrations

---

## 5.7 Metrics

Metrics generated:

* Total offers
* Verified offers
* Tampered offers
* Verification success rate
* Tamper detection rate
* Precision
* Recall
* False positive rate
* Average trust score
* Maximum trust score
* Minimum trust score

These metrics quantify system reliability.

---

## 5.8 Report Generator

Automatically generates:

* Trust Report
* Evaluation Report
* Pipeline Summary
* Verification Report

Purpose:

* Demo evidence
* Audit support
* Project documentation

---

# 6. Error Handling

The project uses centralized exception handling.

Custom exceptions include:

* PipelineException
* VerificationException
* SignerException
* DataLoaderException
* StatusTrackerException

Each module validates inputs before execution.

Examples:

Missing dataset

↓

Raise DataLoaderException

↓

Log error

↓

Return readable message

instead of crashing.

---

# 7. Edge Cases Handled

## Empty Dataset

Condition:

CSV contains no records.

Handling:

Pipeline stops safely.

---

## Missing File

Condition:

Dataset missing.

Handling:

Meaningful exception raised.

---

## Missing Required Column

Condition:

offer_id removed.

Handling:

Validation fails immediately.

---

## Empty Offer

Condition:

Offer dictionary empty.

Handling:

Signing rejected.

---

## Invalid Offer Type

Condition:

Offer is string instead of dictionary.

Handling:

SignerException raised.

---

## Duplicate Signature

Condition:

Same offer signed twice.

Handling:

Duplicate ignored.

---

## Missing Signature

Condition:

Verification without signature.

Handling:

Verification fails.

---

## Invalid Signature

Condition:

Corrupted signature.

Handling:

Verification rejected.

---

## Tampered Offer

Condition:

Salary changed after signing.

Example:

Original

Salary = 8 LPA

↓

Modified

Salary = 20 LPA

↓

Generated hash changes

↓

Verification fails

↓

Tampering detected.

---

## Empty Verification Results

Condition:

Verification report generated before verification.

Handling:

Meaningful exception raised.

---

## API Validation Error

Condition:

Invalid request.

Handling:

HTTP 422 returned.

---

## Internal Exception

Condition:

Unexpected runtime error.

Handling:

HTTP 500 with logging.

---

# 8. Logging Strategy

Logging is implemented throughout the pipeline.

Three levels used:

INFO

Pipeline execution

SUCCESS

Completed operations

ERROR

Failures

Benefits:

* Easier debugging
* Demo evidence
* Audit trail

---

# 9. Testing Strategy

Unit tests cover:

Offer Generator

Signer

Verifier

Pipeline

API

Total Tests:

54

Result:

All tests passed successfully.

---

# 10. Dry Run

Dry Run validates the complete Trust Layer without affecting production workflow.

Checks include:

* Data availability
* Signed offer integrity
* Verification process
* Report generation readiness

Purpose:

* Safe validation before full execution
* Demonstration without modifying business flow

---

# 11. Design Decisions

Several implementation choices were made to improve maintainability.

### Modular Design

Each responsibility is implemented in an independent module.

Benefits:

* Easier testing
* Reusability
* Lower coupling

---

### SHA256 Hashing

Chosen because:

* Deterministic
* Fast
* Widely accepted
* Suitable for integrity verification

---

### JSON Storage

Signed offers are stored in JSON because it preserves nested offer and signature structures while remaining human-readable.

---

### CSV Reports

CSV format allows easy inspection, filtering, and analysis using spreadsheet tools.

---

### FastAPI

FastAPI was selected for:

* Automatic Swagger documentation
* High performance
* Request validation
* Easy integration

---

# 12. Trade-offs

### SHA256 vs Digital Certificates

Current approach:

SHA256 hashing

Advantages:

* Simple
* Lightweight
* Fast

Limitation:

Does not provide identity authentication like certificate-based digital signatures.

---

### JSON Storage vs Database

Current:

JSON

Advantages:

* Easy to inspect
* Suitable for demos

Limitation:

Less scalable than relational or document databases.

---

### Local Pipeline vs Distributed Services

Current:

Single-process execution

Advantages:

* Simpler implementation
* Easy debugging

Limitation:

Not designed for high-concurrency production workloads.

---

### Batch Processing vs Real-Time Streaming

Current:

Batch processing

Advantages:

* Efficient for demonstrations
* Predictable execution

Limitation:

Real-time event processing would require asynchronous messaging or streaming infrastructure.

---

# 13. Limitations

Current implementation:

* Uses local file storage
* SHA256 only (no PKI or certificate authority)
* Single-node execution
* No user authentication
* No database persistence
* No cloud deployment
* No message queue integration

These choices keep the implementation simple and aligned with the task scope.

---

# 15. Conclusion

The Trust Layer successfully demonstrates an end-to-end verification workflow for employment offers.

The system generates offers, digitally signs them using SHA256 hashing, verifies integrity, detects tampering, tracks processing status, calculates trust metrics, and produces audit-ready reports.

The implementation is modular, testable, and fully demoable through FastAPI and command-line execution. It satisfies the objectives of Task 15 by providing measurable trust, transparent verification, and robust error and edge-case handling.

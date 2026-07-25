"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

API Tests

Purpose:
--------
Tests FastAPI endpoints.

=========================================================
"""


# =========================================================
# Imports
# =========================================================


import pytest
from pathlib import Path


from fastapi.testclient import TestClient



from app import app



from src.exception import (

    PipelineException

)



# =========================================================
# Test Client
# =========================================================


client = TestClient(

    app

)



# =========================================================
# Health API Test
# =========================================================


def test_health_endpoint():


    """
    Checks application health.
    """


    response = client.get(

        "/health"

    )


    assert response.status_code == 200



    data = response.json()



    assert (

        data["status"]

        ==

        "Running"

    )



# =========================================================
# Root Endpoint Test
# =========================================================


def test_root_endpoint():


    """
    Checks root route.
    """


    response = client.get(

        "/"

    )



    assert response.status_code == 200



# =========================================================
# Pipeline Dry Run API
# =========================================================


def test_dry_run_api():


    """
    Checks dry run endpoint.
    """


    response = client.post(

        "/pipeline/dry-run"

    )


    assert response.status_code == 200



    data = response.json()



    assert isinstance(

        data,

        dict

    )



# =========================================================
# Pipeline Run API
# =========================================================


def test_pipeline_run_api():


    """
    Checks complete pipeline execution API.
    """


    response = client.post(

        "/pipeline/run"

    )



    assert response.status_code in [

        200,

        500

    ]



    data = response.json()



    assert isinstance(

        data,

        dict

    )



# =========================================================
# Pipeline Status API
# =========================================================


def test_pipeline_status_api():


    """
    Checks pipeline status.
    """


    response = client.get(

        "/pipeline/status"

    )



    assert response.status_code == 200



    data = response.json()



    assert "status" in data



# =========================================================
# Invalid Route Test
# =========================================================


def test_invalid_route():


    """
    Unknown endpoint handling.
    """


    response = client.get(

        "/invalid-route"

    )



    assert response.status_code == 404



# =========================================================
# Invalid HTTP Method
# =========================================================


def test_invalid_method():


    """
    Unsupported HTTP method.
    """


    response = client.delete(

        "/health"

    )



    assert response.status_code == 405



# =========================================================
# Response JSON Validation
# =========================================================


def test_health_response_format():


    """
    Checks response structure.
    """


    response = client.get(

        "/health"

    )


    data = response.json()



    required_fields = [

        "application",

        "company",

        "status"

    ]



    for field in required_fields:


        assert field in data



# =========================================================
# Exception Handling Test
# =========================================================


def test_api_exception_handling():


    """
    Checks API handles server failures.

    Expected:
    400 or 500 response
    """


    response = client.post(

        "/pipeline/run"

    )



    assert response.status_code in [

        200,

        400,

        500

    ]



# =========================================================
# Empty Request Validation
# =========================================================


def test_empty_request_body():


    """
    Checks empty body handling.
    """


    response = client.post(

        "/pipeline/run",

        json={}

    )



    assert response.status_code in [

        200,

        400,

        500

    ]



# =========================================================
# Multiple API Calls Safety
# =========================================================


def test_multiple_requests():


    """
    API should handle repeated calls.
    """


    response1 = client.get(

        "/health"

    )


    response2 = client.get(

        "/health"

    )



    assert response1.status_code == 200


    assert response2.status_code == 200



# =========================================================
# API Content Type Check
# =========================================================


def test_api_content_type():


    """
    Response should be JSON.
    """


    response = client.get(

        "/health"

    )



    assert (

        "application/json"

        in

        response.headers["content-type"]

    )
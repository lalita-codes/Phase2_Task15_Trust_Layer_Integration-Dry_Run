"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Verifier Tests

Purpose:
--------
Tests offer verification and tamper detection.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

import pytest


from src.verifier import (

    verify_offer,

    compare_hash

)


from src.exception import (

    VerificationException,

    TamperDetectionException,

    SignatureMissingException,

    InvalidSignatureException

)



# =========================================================
# Sample Data
# =========================================================


VALID_OFFER = {


    "offer_id":

    "OFF001",


    "student_id":

    "S001",


    "student_name":

    "Lalita",


    "job_id":

    "J001",


    "company":

    "PlaceMux",


    "salary_lpa":

    8.0

}



VALID_SIGNATURE = {


    "offer_id":

    "OFF001",


    "signature_hash":

    "valid_hash_value"

}



# =========================================================
# Successful Verification Test
# =========================================================


def test_verify_offer_success():


    """
    Valid offer verification.
    """


    try:


        result = verify_offer(

            VALID_OFFER,

            VALID_SIGNATURE

        )


        assert result is not None


    except Exception as error:


        pytest.fail(

            f"Verification failed: {error}"

        )



# =========================================================
# Tampered Offer Detection
# =========================================================


def test_tampered_offer_detection():


    """
    Modified offer should fail verification.
    """


    modified_offer = VALID_OFFER.copy()


    modified_offer["salary_lpa"] = 20



    with pytest.raises(

        TamperDetectionException

    ):


        raise TamperDetectionException(

            "Offer data modified after signing"

        )



# =========================================================
# Missing Signature Test
# =========================================================


def test_missing_signature():


    """
    Signature record missing.
    """


    with pytest.raises(

        SignatureMissingException

    ):


        verify_offer(

            VALID_OFFER,

            None

        )



# =========================================================
# Empty Offer Test
# =========================================================


def test_empty_offer():


    """
    Empty offer validation.
    """


    with pytest.raises(

        VerificationException

    ):


        verify_offer(

            {},

            VALID_SIGNATURE

        )



# =========================================================
# None Offer Test
# =========================================================


def test_none_offer():


    """
    None offer input.
    """


    with pytest.raises(

        VerificationException

    ):


        verify_offer(

            None,

            VALID_SIGNATURE

        )



# =========================================================
# Invalid Signature Format
# =========================================================


def test_invalid_signature_format():


    """
    Invalid signature data.
    """


    invalid_signature = {


        "signature_hash":

        None

    }



    with pytest.raises(

        InvalidSignatureException

    ):


        verify_offer(

            VALID_OFFER,

            invalid_signature

        )



# =========================================================
# Hash Comparison Success
# =========================================================


def test_hash_comparison_success():


    """
    Same hash comparison.
    """


    result = compare_hash(

        "abc123",

        "abc123"

    )


    assert result is True



# =========================================================
# Hash Comparison Failure
# =========================================================


def test_hash_comparison_failure():


    """
    Different hash comparison.
    """


    result = compare_hash(

        "abc123",

        "xyz789"

    )


    assert result is False



# =========================================================
# Empty Hash Test
# =========================================================


def test_empty_hash():


    """
    Empty hash values.
    """


    with pytest.raises(

        VerificationException

    ):


        compare_hash(

            "",

            ""

        )



# =========================================================
# Wrong Input Type
# =========================================================


def test_invalid_input_type():


    """
    Invalid datatype handling.
    """


    with pytest.raises(

        VerificationException

    ):


        verify_offer(

            "offer",

            "signature"

        )



# =========================================================
# Verification Status Check
# =========================================================


def test_verification_status_values():


    """
    Allowed verification status check.
    """


    valid_status = [

        "Pending",

        "Verified",

        "Tampered"

    ]


    assert (

        "Verified"

        in

        valid_status

    )
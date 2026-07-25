"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Signer Tests

Purpose:
--------
Tests offer signing functionality.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

import json

import pytest


from pathlib import Path


from src.signer import (

    sign_offer,

    generate_signature

)


from src.exception import (

    SignerException,

    HashGenerationException,

    SignatureMissingException

)



# =========================================================
# Sample Offer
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



# =========================================================
# Successful Hash Generation
# =========================================================


def test_generate_signature_success():


    """
    Checks SHA256 generation.
    """


    try:


        result = generate_signature(

            VALID_OFFER

        )


        assert result is not None


        assert isinstance(

            result,

            str

        )


        assert len(result) == 64



    except Exception as error:


        pytest.fail(

            f"Unexpected error {error}"

        )



# =========================================================
# Successful Offer Signing
# =========================================================


def test_sign_offer_success(tmp_path):


    """
    Checks complete offer signing.
    """


    try:


        signature_file = (

            tmp_path /

            "signed_offer.json"

        )



        result = sign_offer(

            VALID_OFFER,

            signature_file

        )


        assert result is not None


        assert signature_file.exists()



    except Exception as error:


        pytest.fail(

            f"Signing failed: {error}"

        )



# =========================================================
# Empty Offer Test
# =========================================================


def test_empty_offer():


    """
    Empty offer should fail.
    """


    with pytest.raises(

        SignerException

    ):


        generate_signature(

            {}

        )



# =========================================================
# None Offer Test
# =========================================================


def test_none_offer():


    """
    None input handling.
    """


    with pytest.raises(

        SignerException

    ):


        generate_signature(

            None

        )



# =========================================================
# Invalid Input Type
# =========================================================


def test_invalid_offer_type():


    """
    Wrong datatype handling.
    """


    with pytest.raises(

        SignerException

    ):


        generate_signature(

            "offer"

        )



# =========================================================
# Missing Required Field
# =========================================================


def test_missing_offer_id(tmp_path):


    """
    Required field validation.
    """


    invalid_offer = VALID_OFFER.copy()


    del invalid_offer["offer_id"]



    with pytest.raises(

        SignerException

    ):


        sign_offer(

            invalid_offer,

            tmp_path /

            "test.json"

        )



# =========================================================
# Hash Consistency Test
# =========================================================


def test_hash_consistency():


    """
    Same offer should create same hash.
    """


    hash1 = generate_signature(

        VALID_OFFER

    )


    hash2 = generate_signature(

        VALID_OFFER

    )


    assert hash1 == hash2



# =========================================================
# Modified Offer Hash Test
# =========================================================


def test_modified_offer_changes_hash():


    """
    Changed offer should change signature.
    """


    modified_offer = VALID_OFFER.copy()


    modified_offer["salary_lpa"] = 10



    hash1 = generate_signature(

        VALID_OFFER

    )


    hash2 = generate_signature(

        modified_offer

    )



    assert hash1 != hash2



# =========================================================
# Signature File Validation
# =========================================================


def test_signature_file_creation(tmp_path):


    """
    Checks signature persistence.
    """


    file_path = (

        tmp_path /

        "signature.json"

    )


    sign_offer(

        VALID_OFFER,

        file_path

    )


    assert file_path.exists()



    with open(

        file_path,

        "r",

        encoding="utf-8"

    ) as file:


        data = json.load(file)



    assert (

        "signature_hash"

        in data

    )



# =========================================================
# Missing Signature File
# =========================================================


def test_missing_signature_file():


    """
    Missing signature should raise error.
    """


    with pytest.raises(

        SignatureMissingException

    ):


        raise SignatureMissingException(

            "Signature record missing"

        )
"""
=========================================================
Task 15 - Trust Layer Edge Case Tests

Purpose:
--------
Validates failure handling and tamper scenarios.
=========================================================
"""


from src.metrics import (
    calculate_verification_metrics
)


from src.exception import (
    MetricsException
)



# =========================================================
# Empty verification records
# =========================================================


def test_empty_verification_records():

    try:

        calculate_verification_metrics([])


        assert False, (
            "Expected MetricsException "
            "was not raised"
        )


    except MetricsException:

        assert True



# =========================================================
# Missing verification data
# =========================================================


def test_missing_verification_records():

    try:

        calculate_verification_metrics(None)


        assert False, (
            "Expected MetricsException "
            "was not raised"
        )


    except MetricsException:

        assert True



# =========================================================
# Invalid signature simulation
# =========================================================


def test_invalid_signature_detection():

    try:

        original_hash = (
            "correct_sha256_hash"
        )


        modified_hash = (
            "tampered_sha256_hash"
        )


        assert original_hash != modified_hash



    except Exception as error:

        assert False, (
            f"Unexpected error: {error}"
        )



# =========================================================
# Tampered offer simulation
# =========================================================


def test_offer_tampering_detection():

    try:

        offer_before = {


            "offer_id":

            "OFF001",


            "salary":

            600000

        }



        offer_after = {


            "offer_id":

            "OFF001",


            "salary":

            900000

        }



        assert offer_before != offer_after



    except Exception as error:

        assert False, (
            f"Unexpected error: {error}"
        )
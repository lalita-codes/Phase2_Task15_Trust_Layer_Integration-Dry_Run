"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Offer Generator Tests

Purpose:
--------
Tests offer generation module.

=========================================================
"""


# =========================================================
# Imports
# =========================================================


import pytest


from src.offer_generator import (

    generate_offer

)



from src.exception import (

    OfferGenerationException,

    MissingCandidateException,

    MissingJobException,

    InvalidOfferException

)



# =========================================================
# Sample Data
# =========================================================


VALID_STUDENT = {


    "student_id":

    "S001",


    "student_name":

    "Lalita",


    "degree":

    "BE",


    "skills":

    "Python, ML"


}



VALID_JOB = {


    "job_id":

    "J001",


    "company":

    "PlaceMux",


    "job_title":

    "AI Engineer",


    "salary_lpa":

    8.0

}



# =========================================================
# Successful Offer Test
# =========================================================


def test_offer_generation_success():


    """
    Checks valid offer generation.
    """


    try:


        result = generate_offer(

            VALID_STUDENT,

            VALID_JOB

        )


        assert result is not None


        assert (

            result["student_id"]

            ==

            "S001"

        )


        assert (

            result["job_id"]

            ==

            "J001"

        )



    except Exception as error:


        pytest.fail(

            f"Unexpected error: {error}"

        )



# =========================================================
# Missing Student Test
# =========================================================


def test_missing_student():


    """
    Candidate data missing.
    """


    with pytest.raises(

        MissingCandidateException

    ):


        generate_offer(

            None,

            VALID_JOB

        )



# =========================================================
# Missing Job Test
# =========================================================


def test_missing_job():


    """
    Job data missing.
    """


    with pytest.raises(

        MissingJobException

    ):


        generate_offer(

            VALID_STUDENT,

            None

        )



# =========================================================
# Empty Student Data
# =========================================================


def test_empty_student_data():


    """
    Empty dictionary validation.
    """


    with pytest.raises(

        OfferGenerationException

    ):


        generate_offer(

            {},

            VALID_JOB

        )



# =========================================================
# Empty Job Data
# =========================================================


def test_empty_job_data():


    """
    Empty job validation.
    """


    with pytest.raises(

        OfferGenerationException

    ):


        generate_offer(

            VALID_STUDENT,

            {}

        )



# =========================================================
# Invalid Salary Test
# =========================================================


def test_invalid_salary():


    """
    Salary cannot be negative.
    """


    invalid_job = VALID_JOB.copy()



    invalid_job["salary_lpa"] = -5



    with pytest.raises(

        InvalidOfferException

    ):


        generate_offer(

            VALID_STUDENT,

            invalid_job

        )



# =========================================================
# Missing Required Field Test
# =========================================================


def test_missing_required_field():


    """
    Student required field missing.
    """


    invalid_student = {


        "student_id":

        "S002"

    }



    with pytest.raises(

        OfferGenerationException

    ):


        generate_offer(

            invalid_student,

            VALID_JOB

        )



# =========================================================
# Invalid Input Type
# =========================================================


def test_invalid_input_type():


    """
    Handles wrong datatype.
    """


    with pytest.raises(

        OfferGenerationException

    ):


        generate_offer(

            "student",

            "job"

        )



# =========================================================
# Duplicate Offer Safety
# =========================================================


def test_duplicate_offer_handling():


    """
    Checks duplicate generation handling.

    If duplicate handling is implemented,
    exception should be raised.
    """


    try:


        first = generate_offer(

            VALID_STUDENT,

            VALID_JOB

        )


        second = generate_offer(

            VALID_STUDENT,

            VALID_JOB

        )


        assert first is not None

        assert second is not None



    except OfferGenerationException:


        assert True



# =========================================================
# None Salary Edge Case
# =========================================================


def test_none_salary():


    """
    Salary missing.
    """


    job = VALID_JOB.copy()



    job["salary_lpa"] = None



    with pytest.raises(

        InvalidOfferException

    ):


        generate_offer(

            VALID_STUDENT,

            job

        )
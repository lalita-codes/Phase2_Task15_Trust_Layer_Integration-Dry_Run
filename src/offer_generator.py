"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Offer Generator Module

Purpose:
--------
Generates employment offers from validated
student and job datasets.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

from datetime import datetime, timedelta

import pandas as pd


from config import (
    COMPANY_NAME,
    DEFAULT_JOINING_DAYS,
    DEFAULT_SALARY_LPA
)


from src.logger import (
    log_success,
    log_exception
)


from src.exception import (
    OfferGenerationException,
    MissingCandidateException,
    MissingJobException,
    InvalidOfferException
)



# =========================================================
# Generate Offer ID
# =========================================================


def generate_offer_id(index):

    try:

        return f"OFF{index:04d}"


    except Exception as error:

        log_exception(error)

        raise OfferGenerationException(
            "Offer ID generation failed"
        )



# =========================================================
# Validate Dataset Input
# =========================================================


def validate_input_data(
    students,
    jobs
):

    try:

        if students is None:

            raise OfferGenerationException(
                "Students dataframe missing"
            )


        if jobs is None:

            raise OfferGenerationException(
                "Jobs dataframe missing"
            )


        if students.empty:

            raise OfferGenerationException(
                "Students dataset empty"
            )


        if jobs.empty:

            raise OfferGenerationException(
                "Jobs dataset empty"
            )


        return True


    except Exception as error:

        log_exception(error)

        raise



# =========================================================
# Create Single Offer
# =========================================================


def create_offer(
    student,
    job,
    index
):

    try:


        # -----------------------------------------
        # Validate Student
        # -----------------------------------------


        if student is None:

            raise MissingCandidateException(
                "Student data missing"
            )


        if not isinstance(student, dict):

            raise OfferGenerationException(
                "Invalid student input type"
            )


        if len(student) == 0:

            raise OfferGenerationException(
                "Student data empty"
            )



        # -----------------------------------------
        # Validate Job
        # -----------------------------------------


        if job is None:

            raise MissingJobException(
                "Job data missing"
            )


        if not isinstance(job, dict):

            raise OfferGenerationException(
                "Invalid job input type"
            )


        if len(job) == 0:

            raise OfferGenerationException(
                "Job data empty"
            )



        # -----------------------------------------
        # Required Fields
        # -----------------------------------------


        for field in [
            "student_id",
            "student_name"
        ]:

            if field not in student:

                raise OfferGenerationException(
                    f"Missing student field: {field}"
                )



        for field in [
            "job_id",
            "job_title"
        ]:

            if field not in job:

                raise OfferGenerationException(
                    f"Missing job field: {field}"
                )



        # -----------------------------------------
        # Salary Validation
        # -----------------------------------------


        salary = job.get(
            "salary_lpa",
            DEFAULT_SALARY_LPA
        )


        if salary is None:

            raise InvalidOfferException(
                "Salary cannot be None"
            )


        if salary <= 0:

            raise InvalidOfferException(
                "Salary must be positive"
            )


        salary = float(salary)



        # -----------------------------------------
        # Joining Date
        # -----------------------------------------


        joining_date = (

            datetime.now()

            +

            timedelta(
                days=DEFAULT_JOINING_DAYS
            )

        ).date()



        # -----------------------------------------
        # Offer Creation
        # -----------------------------------------


        offer = {


            "offer_id":
            generate_offer_id(index),


            "student_id":
            student["student_id"],


            "student_name":
            student["student_name"],


            "job_id":
            job["job_id"],


            "company":
            job.get(
                "company",
                COMPANY_NAME
            ),


            "job_title":
            job["job_title"],


            "salary_lpa":
            salary,


            "offer_date":
            str(
                datetime.now().date()
            ),


            "joining_date":
            str(joining_date),


            "offer_status":
            "Generated",


            "verification_status":
            "Pending"

        }


        return offer



    except (
        MissingCandidateException,
        MissingJobException,
        InvalidOfferException
    ):

        raise



    except Exception as error:

        log_exception(error)

        raise OfferGenerationException(
            str(error)
        )



# =========================================================
# Wrapper Function
# =========================================================


def generate_offer(
    student,
    job,
    index=1
):

    try:

        return create_offer(
            student,
            job,
            index
        )


    except (
        MissingCandidateException,
        MissingJobException,
        InvalidOfferException
    ):

        raise


    except Exception as error:

        raise OfferGenerationException(
            f"Single offer generation failed: {error}"
        )



# =========================================================
# Generate Multiple Offers
# =========================================================


def generate_offers(
    students,
    jobs
):

    try:

        validate_input_data(
            students,
            jobs
        )


        offers = []

        index = 1


        for _, student in students.iterrows():

            for _, job in jobs.iterrows():


                offer = create_offer(
                    student.to_dict(),
                    job.to_dict(),
                    index
                )


                offers.append(
                    offer
                )


                index += 1


                break



        if not offers:

            raise OfferGenerationException(
                "No offers generated"
            )


        offers_df = pd.DataFrame(
            offers
        )


        log_success(
            f"{len(offers_df)} offers generated"
        )


        return offers_df



    except Exception as error:

        log_exception(error)

        raise OfferGenerationException(
            f"Offer generation failed: {error}"
        )



# =========================================================
# Save Offers
# =========================================================


def save_offers(
    offers_df
):

    try:

        if offers_df is None:

            raise OfferGenerationException(
                "Offer dataframe is None"
            )


        if offers_df.empty:

            raise OfferGenerationException(
                "Cannot save empty offers"
            )


        from config import OFFERS_FILE


        OFFERS_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )


        offers_df.to_csv(
            OFFERS_FILE,
            index=False
        )


        log_success(
            "Offers saved successfully"
        )


        return True



    except Exception as error:

        log_exception(error)

        raise OfferGenerationException(
            str(error)
        )
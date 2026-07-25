"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Data Loader Module

Purpose:
--------
Loads and validates raw datasets required for
Trust Layer pipeline.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

from pathlib import Path

import pandas as pd


from config import (

    STUDENTS_FILE,
    JOBS_FILE,
    OFFERS_FILE,

    REQUIRED_STUDENT_COLUMNS,
    REQUIRED_JOB_COLUMNS,
    REQUIRED_OFFER_COLUMNS

)


from src.logger import (

    logger,
    log_success,
    log_warning,
    log_exception

)


from src.exception import (

    DataLoaderException,
    MissingColumnException,
    EmptyDataException

)


from src.utils import (

    check_file_exists

)



# =========================================================
# Generic CSV Loader
# =========================================================


def load_csv(file_path: Path):

    """
    Loads CSV file safely.
    """


    try:


        # -----------------------------------------
        # Edge Case 1:
        # File path missing
        # -----------------------------------------

        if file_path is None:


            raise DataLoaderException(

                "CSV file path cannot be None"

            )



        check_file_exists(
            file_path
        )



        df = pd.read_csv(
            file_path
        )



        # -----------------------------------------
        # Edge Case 2:
        # Empty dataframe
        # -----------------------------------------


        if df.empty:


            raise EmptyDataException(

                f"Dataset empty: {file_path.name}"

            )



        log_success(

            f"Loaded {file_path.name}"

        )


        return df



    except FileNotFoundError as error:


        log_exception(error)


        raise DataLoaderException(

            "CSV file not found"

        )



    except pd.errors.EmptyDataError as error:


        log_exception(error)


        raise EmptyDataException(

            f"Empty CSV file: {file_path}"

        )



    except pd.errors.ParserError as error:


        log_exception(error)


        raise DataLoaderException(

            "CSV parsing failed"

        )



    except Exception as error:


        log_exception(error)


        raise DataLoaderException(

            str(error)

        )



# =========================================================
# Validate Columns
# =========================================================


def validate_columns(

    dataframe,

    required_columns,

    dataset_name

):

    """
    Validates required columns.
    """


    try:


        # -----------------------------------------
        # Edge Case 3:
        # Dataframe None
        # -----------------------------------------


        if dataframe is None:


            raise MissingColumnException(

                f"{dataset_name} dataframe is None"

            )



        missing_columns = [

            column

            for column in required_columns

            if column not in dataframe.columns

        ]



        if missing_columns:


            raise MissingColumnException(

                f"{dataset_name} missing columns: "
                f"{missing_columns}"

            )



        log_success(

            f"{dataset_name} column validation passed"

        )


        return True



    except Exception as error:


        log_exception(error)


        raise



# =========================================================
# Load Students
# =========================================================


def load_students():

    """
    Loads students dataset.
    """


    try:


        students = load_csv(

            STUDENTS_FILE

        )


        validate_columns(

            students,

            REQUIRED_STUDENT_COLUMNS,

            "Students"

        )


        return students



    except Exception as error:


        log_exception(error)


        raise DataLoaderException(

            f"Student loading failed: {error}"

        )



# =========================================================
# Load Jobs
# =========================================================


def load_jobs():

    """
    Loads jobs dataset.
    """


    try:


        jobs = load_csv(

            JOBS_FILE

        )


        validate_columns(

            jobs,

            REQUIRED_JOB_COLUMNS,

            "Jobs"

        )


        return jobs



    except Exception as error:


        log_exception(error)


        raise DataLoaderException(

            f"Job loading failed: {error}"

        )



# =========================================================
# Load Offers
# =========================================================


def load_offers():

    """
    Loads offers dataset.
    """


    try:


        offers = load_csv(

            OFFERS_FILE

        )


        validate_columns(

            offers,

            REQUIRED_OFFER_COLUMNS,

            "Offers"

        )


        return offers



    except Exception as error:


        log_exception(error)


        raise DataLoaderException(

            f"Offer loading failed: {error}"

        )



# =========================================================
# Load Complete Dataset
# =========================================================


def load_all_data():

    """
    Loads all Task 15 datasets.
    """


    try:


        logger.info(
            "=" * 60
        )

        logger.info(
            "Loading Task 15 datasets"
        )

        logger.info(
            "=" * 60
        )



        students = load_students()

        jobs = load_jobs()

        offers = load_offers()



        log_success(

            "All datasets loaded successfully"

        )



        return {


            "students":
            students,


            "jobs":
            jobs,


            "offers":
            offers

        }



    except Exception as error:


        log_exception(error)


        raise DataLoaderException(

            f"Complete data loading failed: {error}"

        )
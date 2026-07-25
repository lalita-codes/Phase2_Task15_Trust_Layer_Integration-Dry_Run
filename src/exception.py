"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Exception Module

Purpose:
--------
Centralized custom exception handling.

=========================================================
"""


# =========================================================
# Base Exception
# =========================================================


class Task15Exception(Exception):
    """
    Base exception class for Task 15.

    All custom exceptions inherit from this.
    """


    def __init__(self, message, error_code=None):

        self.message = message

        self.error_code = error_code

        super().__init__(self.message)



    def __str__(self):

        if self.error_code:

            return (
                f"[{self.error_code}] {self.message}"
            )


        return self.message



# =========================================================
# Configuration Exception
# =========================================================


class ConfigurationException(Task15Exception):
    """
    Raised when configuration is invalid.
    """

    pass



# =========================================================
# Data Loader Exceptions
# =========================================================


class DataLoaderException(Task15Exception):
    """
    Dataset loading failures.
    """

    pass



class FileNotFoundException(DataLoaderException):
    """
    Required input file missing.
    """

    pass



class EmptyDataException(DataLoaderException):
    """
    Dataset exists but contains no records.
    """

    pass



class MissingColumnException(DataLoaderException):
    """
    Required CSV columns missing.
    """

    pass



class InvalidDataException(DataLoaderException):
    """
    Dataset contains invalid values.
    """

    pass



# =========================================================
# Offer Generation Exceptions
# =========================================================


class OfferGenerationException(Task15Exception):
    """
    Offer creation failures.
    """

    pass



class MissingCandidateException(
    OfferGenerationException
):
    """
    Candidate information missing.
    """

    pass



class MissingJobException(
    OfferGenerationException
):
    """
    Job information missing.
    """

    pass



class InvalidOfferException(
    OfferGenerationException
):
    """
    Invalid offer data.
    """

    pass



# =========================================================
# Signing Exceptions
# =========================================================


class SignerException(Task15Exception):
    """
    Digital signature failures.
    """

    pass



class HashGenerationException(
    SignerException
):
    """
    Hash creation failure.
    """

    pass



class SignatureMissingException(
    SignerException
):
    """
    Signature record missing.
    """

    pass



# =========================================================
# Verification Exceptions
# =========================================================


class VerificationException(Task15Exception):
    """
    Offer verification failures.
    """

    pass



class TamperDetectionException(
    VerificationException
):
    """
    Offer modified after signing.
    """

    pass



class InvalidSignatureException(
    VerificationException
):
    """
    Signature mismatch.
    """

    pass



# =========================================================
# Status Tracking Exceptions
# =========================================================


class StatusTrackingException(Task15Exception):
    """
    Status update failures.
    """

    pass



class InvalidStatusException(
    StatusTrackingException
):
    """
    Invalid lifecycle status.
    """

    pass



class StatusNotFoundException(
    StatusTrackingException
):
    """
    Offer status record missing.
    """

    pass



# =========================================================
# Explainability Exceptions
# =========================================================


class ExplainabilityException(Task15Exception):
    """
    Explanation generation failures.
    """

    pass



class MissingExplanationDataException(
    ExplainabilityException
):
    """
    Required explanation data missing.
    """

    pass



# =========================================================
# Metrics Exceptions
# =========================================================


class MetricsException(Task15Exception):
    """
    Metrics calculation failures.
    """

    pass



class InvalidMetricInputException(
    MetricsException
):
    """
    Invalid metrics input.
    """

    pass



# =========================================================
# Report Exceptions
# =========================================================


class ReportGenerationException(
    Task15Exception
):
    """
    Report creation failures.
    """

    pass



class ReportSaveException(
    ReportGenerationException
):
    """
    Report file saving failure.
    """

    pass



# =========================================================
# Pipeline Exceptions
# =========================================================


class PipelineException(Task15Exception):
    """
    Complete pipeline execution failure.
    """

    pass



class PipelineStepException(
    PipelineException
):
    """
    Individual pipeline step failure.
    """

    pass



# =========================================================
# API Exceptions
# =========================================================


class APIException(Task15Exception):
    """
    FastAPI related failures.
    """

    pass



class ValidationException(
    APIException
):
    """
    API input validation failures.
    """

    pass



# =========================================================
# Exception Handler Utility
# =========================================================


def handle_exception(error):

    """
    Converts unknown errors into Task15Exception.

    Edge cases handled:
    -------------------
    - None error
    - Unknown Python exceptions
    - Existing Task15 exceptions
    """


    try:


        if error is None:

            return Task15Exception(

                "Unknown error occurred",

                "UNKNOWN_ERROR"

            )



        if isinstance(
            error,
            Task15Exception
        ):

            return error



        return Task15Exception(

            str(error),

            "GENERAL_ERROR"

        )



    except Exception as internal_error:


        return Task15Exception(

            f"Exception handler failed: {internal_error}",

            "HANDLER_ERROR"

        )
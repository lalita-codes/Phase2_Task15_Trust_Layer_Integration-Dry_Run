"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Logger Module

Purpose:
--------
Provides centralized logging system.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

import logging

import sys


from pathlib import Path


from config import (

    APPLICATION_LOG,
    PIPELINE_LOG,
    ERROR_LOG

)



# =========================================================
# Logger Initialization
# =========================================================


try:


    # -----------------------------------------
    # Create log directory
    # -----------------------------------------

    APPLICATION_LOG.parent.mkdir(

        parents=True,

        exist_ok=True

    )


    PIPELINE_LOG.parent.mkdir(

        parents=True,

        exist_ok=True

    )


    ERROR_LOG.parent.mkdir(

        parents=True,

        exist_ok=True

    )



    # -----------------------------------------
    # Create Logger
    # -----------------------------------------


    logger = logging.getLogger(

        "Task15"

    )


    logger.setLevel(

        logging.INFO

    )


    # -----------------------------------------
    # Remove duplicate handlers
    # -----------------------------------------


    if logger.handlers:


        logger.handlers.clear()



    logger.propagate = False



    # -----------------------------------------
    # Formatter
    # -----------------------------------------


    formatter = logging.Formatter(

        fmt=(

            "%(asctime)s | "

            "%(levelname)-8s | "

            "%(module)s | "

            "%(message)s"

        ),

        datefmt="%Y-%m-%d %H:%M:%S"

    )



    # =====================================================
    # Console Handler
    # =====================================================


    console_handler = logging.StreamHandler(

        sys.stdout

    )


    console_handler.setLevel(

        logging.INFO

    )


    console_handler.setFormatter(

        formatter

    )



    # =====================================================
    # Application Handler
    # =====================================================


    application_handler = logging.FileHandler(

        APPLICATION_LOG,

        mode="a",

        encoding="utf-8"

    )


    application_handler.setLevel(

        logging.INFO

    )


    application_handler.setFormatter(

        formatter

    )



    # =====================================================
    # Pipeline Handler
    # =====================================================


    pipeline_handler = logging.FileHandler(

        PIPELINE_LOG,

        mode="a",

        encoding="utf-8"

    )


    pipeline_handler.setLevel(

        logging.INFO

    )


    pipeline_handler.setFormatter(

        formatter

    )



    # =====================================================
    # Error Handler
    # =====================================================


    error_handler = logging.FileHandler(

        ERROR_LOG,

        mode="a",

        encoding="utf-8"

    )


    error_handler.setLevel(

        logging.ERROR

    )


    error_handler.setFormatter(

        formatter

    )



    # =====================================================
    # Register Handlers
    # =====================================================


    logger.addHandler(

        console_handler

    )


    logger.addHandler(

        application_handler

    )


    logger.addHandler(

        pipeline_handler

    )


    logger.addHandler(

        error_handler

    )



    logger.info(

        "=" * 60

    )


    logger.info(

        "Task 15 Logger Initialized Successfully"

    )


    logger.info(

        "=" * 60

    )



except Exception as error:


    print(

        f"Logger initialization failed: {error}"

    )


    raise



# =========================================================
# Safe Logging Functions
# =========================================================


def log_pipeline_step(step: str):

    """
    Logs pipeline execution steps.
    """


    try:


        logger.info(

            "=" * 60

        )


        logger.info(

            step

        )


        logger.info(

            "=" * 60

        )



    except Exception:


        pass




def log_success(message: str):

    """
    Logs successful operations.
    """


    try:


        logger.info(

            f"SUCCESS : {message}"

        )



    except Exception:


        pass




def log_warning(message: str):

    """
    Logs warning messages.
    """


    try:


        logger.warning(

            f"WARNING : {message}"

        )



    except Exception:


        pass




def log_error(message: str):

    """
    Logs error messages.
    """


    try:


        logger.error(

            f"ERROR : {message}"

        )



    except Exception:


        pass




def log_exception(error: Exception):

    """
    Logs complete exception traceback.

    Handles:
    --------
    - Normal exceptions
    - Logging failure
    - None errors
    """


    try:


        if error is None:


            logger.error(

                "Unknown exception occurred"

            )


            return



        logger.exception(

            str(error)

        )



    except Exception as internal_error:


        print(

            f"Logging failed: {internal_error}"

        )



# =========================================================
# Logger Test Function
# =========================================================


def test_logger():

    """
    Checks logger functionality.
    """


    try:


        log_success(

            "Logger test successful"

        )


        return True



    except Exception as error:


        log_exception(error)


        return False
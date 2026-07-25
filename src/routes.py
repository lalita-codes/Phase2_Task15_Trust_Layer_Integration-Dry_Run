"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Routes Module

Purpose:
--------
Provides FastAPI endpoints for Trust Layer execution.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

from fastapi import APIRouter, HTTPException


from src.logger import (

    logger,

    log_success,

    log_exception

)


from src.exception import (

    PipelineException

)


from src.trust_pipeline import (

    run_pipeline,

    dry_run,

    pipeline_result

)



# =========================================================
# Router
# =========================================================


router = APIRouter()



# =========================================================
# Health Check
# =========================================================


@router.get("/")
def health_check():

    """
    API health check.
    """

    try:

        return {

            "task":

            "Task 15 Trust Layer Integration",

            "status":

            "Running"

        }


    except Exception as error:


        log_exception(error)


        raise HTTPException(

            status_code=500,

            detail=str(error)

        )



# =========================================================
# Run Complete Pipeline
# =========================================================


@router.post(
    "/pipeline/run"
)
def execute_pipeline():

    """
    Executes complete trust pipeline.
    """

    try:


        result = run_pipeline()



        log_success(

            "Pipeline API executed"

        )



        return {


            "status":

            "SUCCESS",


            "pipeline_result":

            result

        }



    except PipelineException as error:


        log_exception(error)


        raise HTTPException(

            status_code=500,

            detail=str(error)

        )



    except Exception as error:


        log_exception(error)


        raise HTTPException(

            status_code=500,

            detail="Internal server error"

        )



# =========================================================
# Dry Run Endpoint
# =========================================================


@router.post(
    "/pipeline/dry-run"
)
def execute_dry_run():

    """
    Executes safe pipeline dry run.
    """


    try:


        result = dry_run()



        return result



    except Exception as error:


        log_exception(error)


        raise HTTPException(

            status_code=500,

            detail=str(error)

        )



# =========================================================
# Pipeline Status
# =========================================================


@router.get(
    "/pipeline/status"
)
def pipeline_status():

    """
    Returns pipeline execution status.
    """


    try:


        if not pipeline_result:


            return {


                "status":

                "NOT_STARTED",


                "message":

                "Pipeline has not executed yet"

            }



        return {


            "status":

            "COMPLETED",


            "summary":

            pipeline_result

        }



    except Exception as error:


        log_exception(error)


        raise HTTPException(

            status_code=500,

            detail=str(error)

        )
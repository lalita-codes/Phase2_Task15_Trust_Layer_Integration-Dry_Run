"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

FastAPI Application

Purpose:
--------
Main API entry point for Trust Layer system.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

from contextlib import asynccontextmanager


from fastapi import (
    FastAPI,
    Request,
    HTTPException
)


from fastapi.exceptions import (
    RequestValidationError
)


from fastapi.responses import (
    JSONResponse
)



from src.routes import (
    router
)



from src.logger import (
    logger,
    log_success,
    log_exception,
    log_error
)



from src.exception import (
    Task15Exception
)



from config import (
    COMPANY_NAME
)



# =========================================================
# Lifespan Handler
# =========================================================


@asynccontextmanager
async def lifespan(app: FastAPI):

    """
    Handles application startup
    and shutdown lifecycle.
    """


    # ==========================
    # Startup
    # ==========================

    try:


        logger.info(
            "=" * 60
        )


        logger.info(
            "TASK 15 TRUST LAYER API STARTED"
        )


        logger.info(
            f"Company : {COMPANY_NAME}"
        )


        logger.info(
            "Swagger : /docs"
        )


        logger.info(
            "=" * 60
        )


        log_success(
            "Startup validation completed"
        )


    except Exception as error:


        log_exception(error)

        raise



    # Application runs here

    yield



    # ==========================
    # Shutdown
    # ==========================

    try:


        logger.info(
            "Task 15 API Shutdown Started"
        )


        log_success(
            "Application shutdown completed"
        )


    except Exception as error:


        log_exception(error)




# =========================================================
# Application Creation
# =========================================================


try:


    app = FastAPI(


        title=(
            "Task 15 - Trust Layer Integration"
        ),


        description=(

            "End-to-End Trust Layer Pipeline "
            "for Offer Generation, Signing, "
            "Verification and Tracking"

        ),


        version="1.0.0",


        lifespan=lifespan

    )


    log_success(
        "FastAPI application created"
    )



except Exception as error:


    log_exception(error)

    raise




# =========================================================
# Register Routes
# =========================================================


try:


    app.include_router(
        router
    )


    log_success(
        "API routes registered"
    )



except Exception as error:


    log_exception(error)

    raise

# =========================================================
# Global Task15 Exception Handler
# =========================================================


@app.exception_handler(Task15Exception)
async def task15_exception_handler(

    request: Request,

    exc: Task15Exception

):

    """
    Handles custom Task15 exceptions.
    """


    try:


        log_error(
            str(exc)
        )


        return JSONResponse(


            status_code=400,


            content={


                "status":

                "FAILED",


                "error_type":

                exc.__class__.__name__,


                "message":

                str(exc)

            }

        )



    except Exception as error:


        log_exception(error)


        return JSONResponse(


            status_code=500,


            content={


                "message":

                "Exception handler failure"

            }

        )




# =========================================================
# Validation Error Handler
# =========================================================


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(

    request: Request,

    exc: RequestValidationError

):

    """
    Handles invalid API request data.

    Example:
    --------
    Missing required field
    Wrong datatype
    """


    try:


        log_error(
            "API validation failed"
        )


        return JSONResponse(


            status_code=422,


            content={


                "status":

                "FAILED",


                "error":

                "Validation Error",


                "details":

                exc.errors()

            }

        )



    except Exception as error:


        log_exception(error)



        return JSONResponse(


            status_code=500,


            content={


                "message":

                "Validation handler failed"

            }

        )




# =========================================================
# HTTP Exception Handler
# =========================================================


@app.exception_handler(HTTPException)
async def http_exception_handler(

    request: Request,

    exc: HTTPException

):

    """
    Handles FastAPI HTTP errors.
    """


    try:


        log_error(
            str(exc.detail)
        )


        return JSONResponse(


            status_code=exc.status_code,


            content={


                "status":

                "FAILED",


                "message":

                exc.detail

            }

        )



    except Exception as error:


        log_exception(error)



        return JSONResponse(


            status_code=500,


            content={


                "message":

                "HTTP handler failed"

            }

        )




# =========================================================
# Global Unknown Exception Handler
# =========================================================


@app.exception_handler(Exception)
async def global_exception_handler(

    request: Request,

    exc: Exception

):

    """
    Handles unexpected system failures.
    """


    try:


        log_exception(exc)


        return JSONResponse(


            status_code=500,


            content={


                "status":

                "FAILED",


                "message":

                "Internal server error"

            }

        )



    except Exception as error:


        print(
            f"Critical failure: {error}"
        )


        return JSONResponse(


            status_code=500,


            content={


                "message":

                "Critical server failure"

            }

        )

    # =========================================================
# Root Health Check
# =========================================================


@app.get(
    "/health"
)
async def health_check():

    """
    API health endpoint.
    """


    try:


        return {


            "application":

            "Task 15 Trust Layer",


            "company":

            COMPANY_NAME,


            "status":

            "Running"


        }



    except Exception as error:


        log_exception(error)


        raise HTTPException(

            status_code=500,

            detail="Health check failed"

        )




# =========================================================
# Local Run
# =========================================================


if __name__ == "__main__":


    try:


        import uvicorn



        uvicorn.run(

            "app:app",

            host="127.0.0.1",

            port=8000,

            reload=True

        )



    except Exception as error:


        log_exception(error)
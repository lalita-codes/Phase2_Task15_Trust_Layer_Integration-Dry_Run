"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Main Execution File

Purpose:
--------
Runs complete Trust Layer pipeline step-by-step.

=========================================================
"""


# =========================================================
# Imports
# =========================================================


from src.logger import (

    logger,

    log_pipeline_step,

    log_success,

    log_error,

    log_exception

)


from src.exception import (

    PipelineException

)


from src.trust_pipeline import (

    run_pipeline

)


from src.report_generator import (

    generate_demo_evidence

)



# =========================================================
# Global Execution Summary
# =========================================================


execution_summary = {}



# =========================================================
# Main Execution
# =========================================================


def main():

    """
    Executes Task 15 dry run.
    """


    try:


        # ---------------------------------------------
        # Start Pipeline
        # ---------------------------------------------


        try:

            log_pipeline_step(

                "TASK 15 DRY RUN STARTED"

            )


            result = run_pipeline()



            if result is None:


                raise PipelineException(

                    "Pipeline returned no result"

                )



            execution_summary.update(

                result

            )


            log_success(

                "Pipeline executed successfully"

            )


        except Exception as error:


            log_exception(error)


            raise PipelineException(

                f"Pipeline execution failed: {error}"

            )



        # ---------------------------------------------
        # Execution Summary
        # ---------------------------------------------


        try:


            print("\n")

            print("=" * 60)

            print("TASK 15 EXECUTION SUMMARY")

            print("=" * 60)



            print(

                f"Pipeline        : {result.get('pipeline')}"

            )


            print(

                f"Execution Time  : {result.get('execution_time')}"

            )


            print(

                f"Total Records   : {result.get('total_records')}"

            )


            print(

                f"Status          : {result.get('status')}"

            )


            print("=" * 60)



        except Exception as error:


            log_exception(error)



        # ---------------------------------------------
        # Metrics Summary
        # ---------------------------------------------


        try:


            metrics = result.get(

                "metrics",

                {}

            )



            print("\n")

            print("=" * 60)

            print("TASK 15 METRICS SUMMARY")

            print("=" * 60)



            for key, value in metrics.items():


                print(

                    f"{key}: {value}"

                )



            print("=" * 60)



        except Exception as error:


            log_exception(error)


            metrics = {}


        except Exception as error:


            log_exception(error)


            print(

                "Demo evidence generation failed"

            )


        return True



    except PipelineException as error:


        log_error(

            str(error)

        )


        print(

            "\nPIPELINE FAILED"

        )


        print(error)



        return False



    except Exception as error:


        log_exception(error)


        print(

            "\nUNEXPECTED ERROR"

        )


        print(error)



        return False





# =========================================================
# Entry Point
# =========================================================


if __name__ == "__main__":


    status = main()



    if status:


        print(

            "\nTASK 15 COMPLETED SUCCESSFULLY"

        )


    else:


        print(

            "\nTASK 15 FAILED"

        )
"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Trust Pipeline Module

Purpose:
--------
Executes complete Trust Layer workflow.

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


from src.data_loader import (

    load_all_data

)

from src.status_tracker import status_records

from src.offer_generator import (

    generate_offers

)


from src.signer import (

    sign_offers,

    save_signed_offers

)


from src.verifier import (

    verify_all_offers,

    save_verification_report

)


from src.status_tracker import (

    initialize_offer_status,

    update_status,

    save_status_report,

    reset_status_records

)


from src.explainability import (

    generate_batch_explanations

)


from src.metrics import (

    generate_metrics,

    save_evaluation_report

)


from src.report_generator import (

    generate_all_reports

)


from config import (

    STATUS_SIGNED,

    STATUS_VERIFIED,

    STATUS_COMPLETED,

    SIGNED_OFFERS_FILE,

    VERIFICATION_SUCCESS,

    VERIFICATION_FAILED

)



# =========================================================
# Pipeline Result Store
# =========================================================


pipeline_result = {}



# =========================================================
# Initialize Status
# =========================================================


def initialize_status_tracking(
    offers
):

    """
    Initializes offer statuses.
    """


    try:


        if offers is None:


            raise PipelineException(

                "Offers data missing"

            )

        reset_status_records()


        for _, offer in offers.iterrows():


            initialize_offer_status(

                offer["offer_id"]

            )



        log_success(

            f"Initial status tracking completed for {len(offers)} offers"

        )



    except Exception as error:


        log_exception(error)


        raise PipelineException(

            str(error)

        )



# =========================================================
# Update Signed Status
# =========================================================


def update_signed_status(
    offers
):

    """
    Updates signed status.
    """


    try:


        for _, offer in offers.iterrows():


            update_status(

                offer["offer_id"],

                STATUS_SIGNED

            )

        log_success(

            f"Signed status updated for {len(offers)} offers"

        )



    except Exception as error:


        log_exception(error)


        raise PipelineException(

            str(error)

        )



# =========================================================
# Update Verified Status
# =========================================================


def update_verified_status(
    verification_results
):

    """
    Updates verification status.
    """


    try:


        verified_count = 0


        for result in verification_results:

            if result.get(

                "verification_status"

            ) == "Verified":


                update_status(

                    result["offer_id"],

                    STATUS_VERIFIED

                )

                verified_count += 1



        log_success(

            f"Verified status updated for {verified_count} offers"

        )



    except Exception as error:


        log_exception(error)


        raise PipelineException(

            str(error)

        )


def update_completed_status(
    verification_results
):

    """
    Updates completed status after verification.
    """

    try:

        completed_count = 0


        for result in verification_results:

            if result.get(
                "verification_status"
            ) == "Verified":


                update_status(

                    result["offer_id"],

                    STATUS_COMPLETED

                )

                completed_count += 1



        log_success(

            f"Completed status updated for {completed_count} offers"

        )


    except Exception as error:

        log_exception(error)

        raise PipelineException(

            str(error)

        )



# =========================================================
# Execute Pipeline
# =========================================================


def run_pipeline():

    """
    Executes complete Task 15 pipeline.
    """


    try:


        log_pipeline_step(

            "TASK 15 TRUST PIPELINE STARTED"

        )



        # =================================================
        # STEP 1
        # Load Data
        # =================================================


        log_pipeline_step(

            "Loading datasets"

        )


        data = load_all_data()



        students = data["students"]

        jobs = data["jobs"]



        # =================================================
        # STEP 2
        # Generate Offers
        # =================================================


        log_pipeline_step(

            "Generating offers"

        )


        offers = generate_offers(

            students,

            jobs

        )



        initialize_status_tracking(

            offers

        )



        # =================================================
        # STEP 3
        # Sign Offers
        # =================================================


        log_pipeline_step(

            "Signing offers"

        )


        signed_records = sign_offers(

            offers

        )


        save_signed_offers(

            signed_records

        )



        update_signed_status(

            offers

        )



        # =================================================
        # STEP 4
        # Verify Offers
        # =================================================


        log_pipeline_step(

            "Verifying signatures"

        )


        verification_results = verify_all_offers()



        save_verification_report(

            verification_results

        )



        update_verified_status(

            verification_results

        )

        update_completed_status(

            verification_results

        )


        # =================================================
        # Save Status Tracking Report
        # =================================================

        try:

            save_status_report()

            log_success(
                "Status tracking report generated"
            )


        except Exception as error:

            log_exception(error)

            raise PipelineException(
                f"Status report generation failed: {error}"
            )



        # =================================================
        # STEP 5
        # Explainability
        # =================================================


        log_pipeline_step(

            "Generating explanations"

        )



        trust_records = []



        for result in verification_results:


            trust_records.append(

                {

                    "offer_id":

                    result["offer_id"],


                    "verification_status":

                    result["verification_status"],


                    "status":

                    STATUS_VERIFIED,


                    "trust_score":

                    100

                }

            )



        explanations = generate_batch_explanations(

            trust_records

        )

        log_success(

            f"Generated explanations for {len(explanations)} offers"

        )



        # =================================================
        # STEP 6
        # Metrics
        # =================================================


        log_pipeline_step(

            "Calculating metrics"

        )



        trust_scores = [

            item["trust_score"]

            for item in explanations

        ]



        metrics = generate_metrics(

            verification_results,

            status_records,

            trust_scores

        )



        save_evaluation_report(

            metrics

        )



        # =================================================
        # STEP 7
        # Reports
        # =================================================


        log_pipeline_step(

            "Generating reports"

        )



        summary = generate_all_reports(

            verification_results,

            explanations,

            metrics

        )



        pipeline_result.update(

            summary

        )



        log_pipeline_step(

            "TASK 15 PIPELINE COMPLETED SUCCESSFULLY"

        )



        return pipeline_result



    except Exception as error:


        log_exception(error)


        log_error(

            "Pipeline execution failed"

        )


        raise PipelineException(

            f"Pipeline failed: {error}"

        )



# =========================================================
# Dry Run
# =========================================================


def dry_run():

    """
    Validates existing trust artifacts
    without regenerating offers.
    """

    try:

        log_pipeline_step(
            "TASK 15 DRY RUN VALIDATION STARTED"
        )


        # Step 1:
        # Verify signed file exists

        if not SIGNED_OFFERS_FILE.exists():

            raise PipelineException(
                "Signed offers file missing"
            )


        # Step 2:
        # Verify existing signatures

        results = verify_all_offers()


        total = len(results)

        verified = sum(
            1
            for r in results
            if r["verification_status"]
            == VERIFICATION_SUCCESS
        )


        tampered = sum(
            1
            for r in results
            if r["verification_status"]
            == VERIFICATION_FAILED
        )


        result = {

            "status":
                "DRY_RUN_COMPLETED",


            "message":
                "Trust Layer dry run validation completed successfully",


            "total_offers":
                total,


            "verified_offers":
                verified,


            "tampered_offers":
                tampered,


            "trust_check":
            (
                "PASSED"
                if tampered == 0
                else
                "FAILED"
            )

        }


        log_success(
            "Dry run validation completed"
        )


        return result


    except Exception as error:

        log_exception(error)

        raise PipelineException(
            str(error)
        )
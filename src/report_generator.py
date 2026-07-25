"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Report Generator Module

Purpose:
--------
Generates final Trust Layer reports and summaries.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

import json

import pandas as pd


from config import (

    TRUST_REPORT_FILE,
    PIPELINE_SUMMARY_FILE,
    TRUST_SIGNOFF_REPORT

)


from src.logger import (

    logger,
    log_success,
    log_warning,
    log_exception

)


from src.exception import (

    ReportGenerationException

)


from src.utils import (

    save_json,
    current_timestamp

)



# =========================================================
# Create Trust Report
# =========================================================


def create_trust_report(
    verification_results,
    explanations
):

    """
    Creates trust report dataframe.
    """


    try:


        # -----------------------------------------
        # Edge Case 1:
        # Missing verification data
        # -----------------------------------------


        if verification_results is None:


            raise ReportGenerationException(

                "Verification data missing"

            )



        if explanations is None:


            raise ReportGenerationException(

                "Explanation data missing"

            )



        if len(verification_results) == 0:


            raise ReportGenerationException(

                "No verification records"

            )



        report_records = []



        for verification in verification_results:



            offer_id = verification.get(

                "offer_id"

            )



            explanation = next(

                (

                    item

                    for item in explanations

                    if item.get(
                        "offer_id"
                    )
                    == offer_id

                ),

                {}

            )



            record = {


                "offer_id":

                offer_id,


                "verification_status":

                verification.get(

                    "verification_status"

                ),


                "trust_status":

                explanation.get(

                    "trust_status",

                    "Unknown"

                ),


                "trust_score":

                explanation.get(

                    "trust_score",

                    0

                ),


                "risk":

                str(

                    explanation.get(

                        "risks",

                        []

                    )

                ),


                "generated_time":

                current_timestamp()

            }



            report_records.append(

                record

            )



        df = pd.DataFrame(

            report_records

        )



        return df



    except Exception as error:


        log_exception(error)


        raise ReportGenerationException(

            str(error)

        )



# =========================================================
# Save Trust CSV Report
# =========================================================


def save_trust_report(
    report_df
):

    """
    Saves trust report CSV.
    """


    try:


        if report_df is None:


            raise ReportGenerationException(

                "Report dataframe missing"

            )



        if report_df.empty:


            raise ReportGenerationException(

                "Cannot save empty report"

            )



        TRUST_REPORT_FILE.parent.mkdir(

            parents=True,

            exist_ok=True

        )



        report_df.to_csv(

            TRUST_REPORT_FILE,

            index=False

        )



        log_success(

            "Trust report saved"

        )


        return True



    except Exception as error:


        log_exception(error)


        raise ReportGenerationException(

            str(error)

        )



# =========================================================
# Create Pipeline Summary
# =========================================================


def create_pipeline_summary(
    metrics,
    report_df
):

    """
    Creates pipeline summary JSON.
    """


    try:


        if metrics is None:


            raise ReportGenerationException(

                "Metrics missing"

            )



        if report_df is None:


            raise ReportGenerationException(

                "Trust report missing"

            )



        summary = {


            "pipeline":

            "Task 15 Trust Layer",


            "execution_time":

            current_timestamp(),


            "total_records":

            len(report_df),


            "metrics":

            metrics,


            "status":

            "Completed"

        }



        return summary



    except Exception as error:


        log_exception(error)


        raise ReportGenerationException(

            str(error)

        )



# =========================================================
# Save Pipeline Summary
# =========================================================


def save_pipeline_summary(
    summary
):

    """
    Saves pipeline summary JSON.
    """


    try:


        if summary is None:


            raise ReportGenerationException(

                "Summary missing"

            )



        save_json(

            summary,

            PIPELINE_SUMMARY_FILE

        )


        log_success(

            "Pipeline summary saved"

        )


        return True



    except Exception as error:


        log_exception(error)


        raise ReportGenerationException(

            str(error)

        )



# =========================================================
# Generate Signoff Report
# =========================================================


def generate_signoff_report(
    summary
):

    """
    Creates final markdown sign-off report.
    """


    try:


        if summary is None:


            raise ReportGenerationException(

                "Summary unavailable"

            )



        TRUST_SIGNOFF_REPORT.parent.mkdir(

            parents=True,

            exist_ok=True

        )



        with open(

            TRUST_SIGNOFF_REPORT,

            "w",

            encoding="utf-8"

        ) as file:



            file.write(

                "# Task 15 Trust Layer Sign-Off Report\n\n"

            )


            file.write(

                "## Pipeline Status\n\n"

            )


            file.write(

                "SUCCESS\n\n"

            )


            file.write(

                "## Execution Summary\n\n"

            )



            for key, value in summary.items():


                file.write(

                    f"- **{key}** : {value}\n"

                )



        log_success(

            "Trust signoff report generated"

        )


        return True



    except Exception as error:


        log_exception(error)


        raise ReportGenerationException(

            str(error)

        )


# =========================================================
# Generate Demo Evidence
# =========================================================


def generate_demo_evidence(
    verification_results,
    explanations,
    metrics
):

    """
    Generates Task 15 live demo evidence
    from actual pipeline outputs.
    """

    try:

        if verification_results is None:

            raise ReportGenerationException(
                "Verification results missing"
            )


        if explanations is None:

            raise ReportGenerationException(
                "Explanation data missing"
            )


        if len(verification_results) == 0:

            raise ReportGenerationException(
                "No verification records"
            )


        first_offer = verification_results[0]


        offer_id = first_offer.get(
            "offer_id",
            "UNKNOWN"
        )


        explanation = next(

            (
                item

                for item in explanations

                if item.get("offer_id") == offer_id

            ),

            {}

        )


        demo_evidence = {


            "example_offer_verification": {


                "offer_id":

                offer_id,


                "verification_status":

                first_offer.get(

                    "verification_status",

                    "UNKNOWN"

                ),


                "trust_score":

                explanation.get(

                    "trust_score",

                    0

                )

            },


            "explanation": {


                "trust_status":

                explanation.get(

                    "trust_status",

                    "Unknown"

                ),


                "risks":

                explanation.get(

                    "risks",

                    []

                )

            },


            "metrics": {


                "precision":

                metrics.get(

                    "precision",

                    0

                ),


                "recall":

                metrics.get(

                    "recall",

                    0

                ),


                "false_positive_rate":

                metrics.get(

                    "false_positive_rate",

                    0

                )

            },


            "edge_cases_tested": [

                "Invalid signature detection",

                "Missing verification data",

                "Empty verification records",

                "Tampered offer detection"

            ]

        }


        demo_file = (

            TRUST_REPORT_FILE.parent

            /

            "demo_evidence.json"

        )


        save_json(

            demo_evidence,

            demo_file

        )


        log_success(

            "Demo evidence generated"

        )


        return demo_evidence



    except Exception as error:


        log_exception(error)


        raise ReportGenerationException(

            str(error)

        )


# =========================================================
# Complete Report Generation
# =========================================================


def generate_all_reports(
    verification_results,
    explanations,
    metrics
):

    """
    Generates all Task 15 reports.
    """


    try:


        trust_report = create_trust_report(

            verification_results,

            explanations

        )



        save_trust_report(

            trust_report

        )



        summary = create_pipeline_summary(

            metrics,

            trust_report

        )



        save_pipeline_summary(

            summary

        )



        generate_signoff_report(

            summary

        )

        demo_evidence = generate_demo_evidence(

            verification_results,

            explanations,

            metrics

        )



        log_success(

            "All reports generated successfully"

        )



        return summary



    except Exception as error:


        log_exception(error)


        raise ReportGenerationException(

            f"Report generation failed: {error}"

        )
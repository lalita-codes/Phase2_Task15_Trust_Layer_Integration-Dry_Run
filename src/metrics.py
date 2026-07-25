"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Metrics Module

Purpose:
--------
Calculates evaluation metrics for Trust Layer pipeline.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

from pathlib import Path

from sklearn.metrics import (
    precision_score,
    recall_score,
    confusion_matrix
)


from config import (

    EVALUATION_REPORT,

    VERIFICATION_SUCCESS,
    VERIFICATION_FAILED,

    STATUS_COMPLETED

)


from src.logger import (

    log_success,
    log_exception

)


from src.exception import (

    MetricsException

)



# =========================================================
# Safe Percentage
# =========================================================


def calculate_percentage(
    value,
    total
):

    """
    Calculates percentage safely.
    """

    try:

        if total == 0:

            return 0


        return round(

            (value / total) * 100,

            2

        )


    except Exception as error:

        log_exception(error)

        return 0



# =========================================================
# Verification Metrics
# =========================================================


def calculate_verification_metrics(
    verification_results
):

    """
    Calculates verification statistics
    including Precision, Recall and FPR.
    """

    try:

        if verification_results is None:

            raise MetricsException(
                "Verification results missing"
            )


        if len(verification_results) == 0:

            raise MetricsException(
                "No verification records"
            )


        total = len(
            verification_results
        )


        verified = 0

        tampered = 0


        y_true = []

        y_pred = []



        for result in verification_results:


            if result.get(
                "verification_status"
            ) == VERIFICATION_SUCCESS:


                verified += 1

                y_true.append(1)

                y_pred.append(1)



            elif result.get(
                "verification_status"
            ) == VERIFICATION_FAILED:


                tampered += 1

                y_true.append(0)

                y_pred.append(0)



        precision = precision_score(

            y_true,

            y_pred,

            zero_division=0

        )


        recall = recall_score(

            y_true,

            y_pred,

            zero_division=0

        )


        matrix = confusion_matrix(

            y_true,

            y_pred,

            labels=[0, 1]

        )


        tn, fp, fn, tp = matrix.ravel()



        false_positive_rate = (

            fp / (fp + tn)

            if (fp + tn) > 0

            else 0

        )



        return {


            "total_offers":

            total,


            "verified_offers":

            verified,


            "tampered_offers":

            tampered,


            "verification_success_rate":

            calculate_percentage(

                verified,

                total

            ),



            "tamper_detection_rate":

            calculate_percentage(

                tampered,

                total

            ),



            "precision":

            round(

                float(precision),

                4

            ),



            "recall":

            round(

                float(recall),

                4

            ),



            "false_positive_rate":

            round(

                float(false_positive_rate),

                4

            ),



            "baseline":

            "SHA256 signature verification baseline"

        }



    except Exception as error:

        log_exception(error)

        raise MetricsException(

            str(error)

        )



# =========================================================
# Status Metrics
# =========================================================


def calculate_status_metrics(
    status_records
):

    """
    Calculates offer completion metrics.
    """

    try:

        if status_records is None:

            raise MetricsException(
                "Status records missing"
            )



        if len(status_records) == 0:

            return {


                "completed_offers":

                0,


                "completion_rate":

                0

            }



        completed = 0



        for record in status_records:


            if record.get(

                "current_status"

            ) == STATUS_COMPLETED:


                completed += 1



        return {


            "completed_offers":

            completed,


            "completion_rate":

            calculate_percentage(

                completed,

                len(status_records)

            )

        }



    except Exception as error:

        log_exception(error)

        raise MetricsException(

            str(error)

        )



# =========================================================
# Trust Score Metrics
# =========================================================


def calculate_trust_metrics(
    trust_scores
):

    """
    Calculates trust score statistics.
    """

    try:


        if trust_scores is None:

            raise MetricsException(

                "Trust scores missing"

            )



        if len(trust_scores) == 0:

            return {


                "average_trust_score":

                0

            }



        average_score = round(

            sum(trust_scores)

            /

            len(trust_scores),

            2

        )



        return {


            "average_trust_score":

            average_score,


            "maximum_trust_score":

            max(trust_scores),


            "minimum_trust_score":

            min(trust_scores)

        }



    except Exception as error:

        log_exception(error)

        raise MetricsException(

            str(error)

        )



# =========================================================
# Generate Complete Metrics
# =========================================================


def generate_metrics(
    verification_results,
    status_records,
    trust_scores=None
):

    """
    Generates complete pipeline metrics.
    """

    try:


        metrics = {}



        verification_metrics = calculate_verification_metrics(

            verification_results

        )


        status_metrics = calculate_status_metrics(

            status_records

        )


        trust_metrics = calculate_trust_metrics(

            trust_scores or []

        )



        metrics.update(

            verification_metrics

        )


        metrics.update(

            status_metrics

        )


        metrics.update(

            trust_metrics

        )



        log_success(

            "Metrics generated successfully"

        )


        return metrics



    except Exception as error:


        log_exception(error)


        raise MetricsException(

            str(error)

        )



# =========================================================
# Save Evaluation Report
# =========================================================


def save_evaluation_report(
    metrics
):

    """
    Saves evaluation report text file.
    """

    try:


        if metrics is None:


            raise MetricsException(

                "Metrics data missing"

            )



        EVALUATION_REPORT.parent.mkdir(

            parents=True,

            exist_ok=True

        )



        with open(

            EVALUATION_REPORT,

            "w",

            encoding="utf-8"

        ) as file:


            file.write(

                "TASK 15 TRUST LAYER EVALUATION REPORT\n"

            )


            file.write(

                "=" * 50

            )


            file.write(

                "\n\n"

            )



            for key, value in metrics.items():


                file.write(

                    f"{key}: {value}\n"

                )



        log_success(

            "Evaluation report saved"

        )


        return True



    except Exception as error:


        log_exception(error)


        raise MetricsException(

            str(error)

        )
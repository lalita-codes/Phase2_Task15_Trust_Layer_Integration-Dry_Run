"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Explainability Module

Purpose:
--------
Provides human-readable explanations for
trust decisions.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

from src.logger import (

    logger,
    log_success,
    log_warning,
    log_exception

)


from src.exception import (

    ExplainabilityException

)


from config import (

    VERIFICATION_SUCCESS,
    VERIFICATION_FAILED,

    STATUS_COMPLETED,
    STATUS_VERIFIED,
    STATUS_SIGNED

)



# =========================================================
# Generate Verification Explanation
# =========================================================


def verification_explanation(
    verification_status
):

    """
    Generates explanation based on verification.
    """


    try:


        if verification_status is None:


            return (
                "Verification status unavailable"
            )



        if verification_status == VERIFICATION_SUCCESS:


            return (

                "Digital signature verified "
                "successfully"

            )



        if verification_status == VERIFICATION_FAILED:


            return (

                "Offer integrity check failed. "
                "Possible tampering detected"

            )



        return (

            "Offer verification pending"

        )



    except Exception as error:


        log_exception(error)


        raise ExplainabilityException(

            str(error)

        )



# =========================================================
# Generate Status Explanation
# =========================================================


def status_explanation(
    status
):

    """
    Generates lifecycle explanation.
    """


    try:


        if status is None:


            return (

                "Offer status unavailable"

            )



        status_messages = {


            STATUS_COMPLETED:

            "Offer lifecycle completed successfully",



            STATUS_VERIFIED:

            "Offer has passed verification",



            STATUS_SIGNED:

            "Offer signed by candidate"

        }



        return status_messages.get(

            status,

            f"Current offer status: {status}"

        )



    except Exception as error:


        log_exception(error)


        raise ExplainabilityException(

            str(error)

        )



# =========================================================
# Risk Analysis
# =========================================================


def identify_risk(
    verification_status,
    status
):

    """
    Identifies trust risks.
    """


    try:


        risks = []



        # -----------------------------------------
        # Edge Case 1:
        # Failed verification
        # -----------------------------------------


        if verification_status == VERIFICATION_FAILED:


            risks.append(

                "Signature mismatch detected"

            )



        if verification_status is None:


            risks.append(

                "Verification information missing"

            )



        if status not in [

            STATUS_COMPLETED,

            STATUS_VERIFIED

        ]:


            risks.append(

                "Offer lifecycle incomplete"

            )



        if not risks:


            risks.append(

                "No trust risks detected"

            )



        return risks



    except Exception as error:


        log_exception(error)


        raise ExplainabilityException(

            str(error)

        )



# =========================================================
# Generate Trust Explanation
# =========================================================


def generate_explanation(
    offer_id,
    verification_status,
    status,
    trust_score=None
):

    """
    Creates complete trust explanation.
    """


    try:


        # -----------------------------------------
        # Edge Case 2:
        # Missing offer id
        # -----------------------------------------


        if offer_id is None:


            raise ExplainabilityException(

                "Offer ID missing"

            )



        reasons = [

            verification_explanation(

                verification_status

            ),


            status_explanation(

                status

            )

        ]



        risks = identify_risk(

            verification_status,

            status

        )



        if trust_score is None:


            trust_score = 0



        if trust_score >= 80:


            trust_status = "Trusted"



        elif trust_score >= 50:


            trust_status = "Medium Risk"



        else:


            trust_status = "High Risk"



        explanation = {


            "offer_id":

            offer_id,


            "trust_score":

            trust_score,


            "trust_status":

            trust_status,


            "reasons":

            reasons,


            "risks":

            risks

        }



        explanation = {

            "offer_id": offer_id,

            "trust_score": trust_score,

            "trust_status": trust_status,

            "reasons": reasons,

            "risks": risks

        }


        return explanation


    except Exception as error:


        log_exception(error)


        raise ExplainabilityException(

            str(error)

        )



# =========================================================
# Batch Explanation
# =========================================================


def generate_batch_explanations(
    trust_records
):

    """
    Generates explanations for multiple offers.
    """


    try:


        # -----------------------------------------
        # Edge Case 3:
        # Empty records
        # -----------------------------------------


        if trust_records is None:


            raise ExplainabilityException(

                "Trust records missing"

            )



        if len(trust_records) == 0:


            raise ExplainabilityException(

                "No trust records available"

            )



        explanations = []



        for record in trust_records:


            explanation = generate_explanation(

                record.get(
                    "offer_id"
                ),

                record.get(
                    "verification_status"
                ),

                record.get(
                    "status"
                ),

                record.get(
                    "trust_score"
                )

            )


            explanations.append(
                explanation
            )


        log_success(
            f"Generated explanations for {len(explanations)} offers"
        )


        return explanations



    except Exception as error:


        log_exception(error)


        raise ExplainabilityException(

            str(error)

        )
"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Status Tracker Module

Purpose:
--------
Tracks offer lifecycle status changes.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

import pandas as pd


from datetime import datetime


from config import (

    STATUS_TRACKING_FILE,

    VALID_STATUSES,

    STATUS_GENERATED,
    STATUS_SENT,
    STATUS_VIEWED,
    STATUS_SIGNED,
    STATUS_VERIFIED,
    STATUS_COMPLETED

)


from src.logger import (

    logger,
    log_success,
    log_warning,
    log_exception

)


from src.exception import (

    StatusTrackingException

)


from src.utils import (

    current_timestamp

)



# =========================================================
# Status Store
# =========================================================

status_records = []

# =========================================================
# Reset Status Store
# =========================================================

def reset_status_records():

    """
    Clears previous status history.
    Used before pipeline execution and testing.
    """

    try:

        status_records.clear()


    except Exception as error:

        log_exception(error)

        raise StatusTrackingException(
            str(error)
        )



# =========================================================
# Status Transition Rules
# =========================================================


# =========================================================
# Status Transition Rules
# =========================================================


STATUS_FLOW = {


    STATUS_GENERATED:

    STATUS_SIGNED,


    STATUS_SIGNED:

    STATUS_VERIFIED,


    STATUS_VERIFIED:

    STATUS_COMPLETED

}



# =========================================================
# Validate Status
# =========================================================


def validate_status(status):

    """
    Validates status value.
    """


    try:


        # -----------------------------------------
        # Edge Case 1:
        # Empty status
        # -----------------------------------------


        if status is None or status == "":


            raise StatusTrackingException(

                "Status cannot be empty"

            )



        if status not in VALID_STATUSES:


            raise StatusTrackingException(

                f"Invalid status: {status}"

            )



        return True



    except Exception as error:


        log_exception(error)

        raise



# =========================================================
# Validate Offer ID
# =========================================================


def validate_offer_id(offer_id):

    """
    Validates offer id.
    """


    try:


        if offer_id is None or offer_id == "":


            raise StatusTrackingException(

                "Offer ID missing"

            )


        return True



    except Exception as error:


        log_exception(error)

        raise



# =========================================================
# Get Latest Status
# =========================================================


def get_latest_status(offer_id):

    """
    Returns latest status of offer.
    """


    try:


        records = [

            item

            for item in status_records

            if item["offer_id"] == offer_id

        ]



        if not records:


            return None



        return records[-1]["status"]



    except Exception as error:


        log_exception(error)

        raise



# =========================================================
# Validate Transition
# =========================================================


def validate_transition(
    current_status,
    new_status
):

    """
    Checks valid lifecycle movement.
    """


    try:


        if current_status is None:


            return True



        expected_status = STATUS_FLOW.get(

            current_status

        )



        if expected_status != new_status:


            raise StatusTrackingException(

                f"Invalid transition "
                f"{current_status} -> {new_status}"

            )



        return True



    except Exception as error:


        log_exception(error)

        raise



# =========================================================
# Update Status
# =========================================================


def update_status(
    offer_id,
    new_status
):

    """
    Updates offer lifecycle status.
    """


    try:


        validate_offer_id(

            offer_id

        )


        validate_status(

            new_status

        )


        current_status = get_latest_status(

            offer_id

        )


        validate_transition(

            current_status,

            new_status

        )



        # -----------------------------------------
        # Edge Case 2:
        # Duplicate status
        # -----------------------------------------


        if current_status == new_status:


            log_warning(

                "Duplicate status update ignored"

            )


            return get_latest_status_record(

                offer_id

            )



        record = {


            "offer_id": offer_id,

            "previous_status":  current_status,

            "status":   new_status,

            "current_status":   new_status,

            "updated_time": current_timestamp()

        }


        status_records.append(

            record

        )


        return record



    except Exception as error:


        log_exception(error)


        raise StatusTrackingException(

            str(error)

        )



# =========================================================
# Get Latest Record
# =========================================================


def get_latest_status_record(
    offer_id
):

    """
    Returns latest status record.
    """


    try:


        for record in reversed(status_records):


            if record["offer_id"] == offer_id:


                return record



        return None



    except Exception as error:


        log_exception(error)

        raise



# =========================================================
# Track Initial Offers
# =========================================================


def initialize_offer_status(
    offer_id
):

    """
    Creates initial Generated status.
    """


    try:

        # Allow fresh initialization

        existing = get_latest_status(
            offer_id
        )


        if existing is not None:

            return get_latest_status_record(
                offer_id
            )


        return update_status(

            offer_id,

            STATUS_GENERATED

        )


    except Exception as error:

        log_exception(error)

        raise StatusTrackingException(

            str(error)

        )



# =========================================================
# Get Offer History
# =========================================================


def get_status_history(
    offer_id=None
):

    """
    Returns complete status history.
    """


    try:


        if offer_id is None:


            return status_records



        return [

            record

            for record in status_records

            if record["offer_id"] == offer_id

        ]



    except Exception as error:


        log_exception(error)

        raise



# =========================================================
# Save Status Report
# =========================================================


def save_status_report():

    """
    Saves status tracking CSV.
    """


    try:


        # -----------------------------------------
        # Edge Case 3:
        # No status records
        # -----------------------------------------


        if not status_records:


            raise StatusTrackingException(

                "No status records available"

            )



        df = pd.DataFrame(

            status_records

        )



        STATUS_TRACKING_FILE.parent.mkdir(

            parents=True,

            exist_ok=True

        )



        df.to_csv(

            STATUS_TRACKING_FILE,

            index=False

        )


        log_success(

            "Status tracking report saved"

        )


        return True



    except Exception as error:


        log_exception(error)


        raise StatusTrackingException(

            str(error)

        )



# =========================================================
# Status Summary
# =========================================================


def status_summary():

    """
    Generates status statistics.
    """


    try:


        if not status_records:


            return {


                "total_updates":

                0

            }



        df = pd.DataFrame(

            status_records

        )


        return {


            "total_updates":

            len(df),


            "latest_status":

            df["current_status"].iloc[-1]

        }



    except Exception as error:


        log_exception(error)


        raise StatusTrackingException(

            str(error)

        )
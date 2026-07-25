"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Offer Signer Module

Purpose:
--------
Creates digital signatures for generated offers
and provides tamper evidence.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

import json

from pathlib import Path


from config import (

    SIGNED_OFFERS_FILE

)


from src.logger import (

    logger,
    log_success,
    log_warning,
    log_exception

)


from src.exception import (

    SignerException

)


from src.utils import (

    generate_hash,
    save_json,
    current_timestamp

)



# =========================================================
# Signature Store
# =========================================================


signed_records = []



# =========================================================
# Validate Offer
# =========================================================


def validate_offer(offer):

    """
    Validates offer before signing.
    """


    try:


        # -----------------------------------------
        # Edge Case 1:
        # Empty offer
        # -----------------------------------------


        if offer is None:


            raise SignerException(

                "Offer cannot be None"

            )



        if not isinstance(
            offer,
            dict
        ):


            raise SignerException(

                "Offer must be dictionary"

            )



        if "offer_id" not in offer:


            raise SignerException(

                "Offer ID missing"

            )



        return True



    except Exception as error:


        log_exception(error)

        raise



# =========================================================
# Create Signature
# =========================================================


def create_signature(offer):

    """
    Creates SHA256 signature.
    """


    try:


        validate_offer(

            offer

        )


        signature_hash = generate_signature(offer)



        signature_record = {


            "offer_id":

            offer["offer_id"],



            "signature_hash":

            signature_hash,



            "signed_time":

            current_timestamp(),



            "signature_status":

            "Signed"



        }



        return signature_record



    except Exception as error:


        log_exception(error)


        raise SignerException(

            str(error)

        )



# =========================================================
# Sign Single Offer
# =========================================================


def sign_offer(
    offer,
    output_file=None
):

    """
    Signs one offer.
    """


    try:


        signature = create_signature(

            offer

        )

        if output_file is not None:
            save_json(
            signature,
            output_file
        )


        # -----------------------------------------
        # Edge Case 2:
        # Duplicate signature
        # -----------------------------------------


        for record in signed_records:

            if record["offer"]["offer_id"] == offer["offer_id"]:

                log_warning("Duplicate signature ignored")

                return record



        signed_records.append(

            {

                "offer": offer,

                "signature": signature

            }

        )


        return signed_records[-1]



    except Exception as error:


        log_exception(error)


        raise SignerException(

            str(error)

        )



# =========================================================
# Sign Multiple Offers
# =========================================================


def sign_offers(
    offers_df
):

    """
    Signs all offers.
    """


    try:


        if offers_df is None:


            raise SignerException(

                "Offers dataframe missing"

            )



        if offers_df.empty:


            raise SignerException(

                "Cannot sign empty offers"

            )



        signed_records.clear()



        for _, row in offers_df.iterrows():


            offer = row.to_dict()



            sign_offer(

                offer

            )



        log_success(

            f"{len(signed_records)} offers signed"

        )


        return signed_records



    except Exception as error:


        log_exception(error)


        raise SignerException(

            f"Signing failed: {error}"

        )



# =========================================================
# Save Signed Offers
# =========================================================


def save_signed_offers(
    records=None
):

    """
    Saves signed offers JSON.
    """


    try:


        if records is None:


            records = signed_records



        # -----------------------------------------
        # Edge Case 3:
        # No signatures available
        # -----------------------------------------


        if not records:


            raise SignerException(

                "No signed offers available"

            )



        save_json(

            records,

            SIGNED_OFFERS_FILE

        )


        log_success(

            "Signed offers saved successfully"

        )


        return True



    except Exception as error:


        log_exception(error)


        raise SignerException(

            str(error)

        )



# =========================================================
# Load Signed Offers
# =========================================================


def load_signed_offers():

    """
    Loads signed offers safely.
    """


    try:


        if not SIGNED_OFFERS_FILE.exists():


            raise SignerException(

                "Signed offers file missing"

            )



        with open(

            SIGNED_OFFERS_FILE,

            "r",

            encoding="utf-8"

        ) as file:


            data = json.load(file)



        if not data:


            raise SignerException(

                "Signed offers file empty"

            )



        return data



    except json.JSONDecodeError as error:


        log_exception(error)


        raise SignerException(

            "Invalid signed offers JSON"

        )



    except Exception as error:


        log_exception(error)


        raise SignerException(

            str(error)

        )

# =========================================================
# Generate Signature Wrapper (Test Compatibility)
# =========================================================

def generate_signature(offer):
    """
    Generates SHA256 hash for an offer.
    Used by unit tests.
    """

    validate_offer(offer)

    return generate_hash(offer)
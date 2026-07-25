"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Offer Verification Module

Purpose:
--------
Verifies signed offers and detects tampering.

=========================================================
"""

# =========================================================
# Imports
# =========================================================

import pandas as pd

from config import (

    VERIFICATION_RESULTS_FILE,

    VERIFICATION_SUCCESS,
    VERIFICATION_FAILED

)

from src.logger import (

    logger,
    log_success,
    log_warning,
    log_exception

)

from src.exception import (

    VerificationException,
    SignatureMissingException,
    InvalidSignatureException

)

from src.utils import (

    generate_hash,
    current_timestamp

)

from src.signer import (

    load_signed_offers

)


# =========================================================
# Verification Store
# =========================================================

verification_results = []


# =========================================================
# Compare Hash
# =========================================================

def compare_hash(
    stored_hash,
    generated_hash
):
    """
    Compares stored and generated hashes.
    """

    try:

        if not stored_hash:

            raise VerificationException(

                "Stored hash missing"

            )

        if not generated_hash:

            raise VerificationException(

                "Generated hash missing"

            )

        return stored_hash == generated_hash

    except VerificationException:
        raise

    except Exception as error:

        log_exception(error)

        raise VerificationException(
            str(error)
        )


# =========================================================
# Verify Single Offer
# =========================================================

def verify_offer(
    offer,
    signature
):
    """
    Verifies one signed offer.
    """

    try:

        # -----------------------------------------
        # Edge Case 1:
        # None Offer
        # -----------------------------------------

        if offer is None:

            raise VerificationException(

                "Offer cannot be None"

            )

        # -----------------------------------------
        # Edge Case 2:
        # Invalid Offer Type
        # -----------------------------------------

        if not isinstance(

            offer,

            dict

        ):

            raise VerificationException(

                "Offer must be dictionary"

            )

        # -----------------------------------------
        # Edge Case 3:
        # Empty Offer
        # -----------------------------------------

        if not offer:

            raise VerificationException(

                "Offer cannot be empty"

            )

        # -----------------------------------------
        # Edge Case 4:
        # Missing Signature
        # -----------------------------------------

        if signature is None:

            raise SignatureMissingException(

                "Signature missing"

            )

        # -----------------------------------------
        # Edge Case 5:
        # Invalid Signature Type
        # -----------------------------------------

        if not isinstance(

            signature,

            dict

        ):

            raise VerificationException(

                "Invalid signature format"

            )

        # -----------------------------------------
        # Edge Case 6:
        # Invalid Signature Hash
        # -----------------------------------------

        stored_hash = signature.get(

            "signature_hash"

        )

        if not stored_hash:

            raise InvalidSignatureException(

                "Invalid signature hash"

            )

        # -----------------------------------------
        # Generate Current Hash
        # -----------------------------------------

        generated_hash = generate_hash(

            offer

        )

        # -----------------------------------------
        # Compare Hashes
        # -----------------------------------------

        verified = compare_hash(

            stored_hash,

            generated_hash

        )

        if verified:

            status = VERIFICATION_SUCCESS

            message = (

                "Signature verified successfully"

            )

        else:

            status = VERIFICATION_FAILED

            message = (

                "Offer tampering detected"

            )

            log_warning(

                f"Tampering detected for "

                f"{offer.get('offer_id')}"

            )

        # -----------------------------------------
        # Verification Result
        # -----------------------------------------

        result = {

            "offer_id":

            offer.get(

                "offer_id"

            ),

            "verification_status":

            status,

            "stored_hash":

            stored_hash,

            "generated_hash":

            generated_hash,

            "message":

            message,

            "verified_time":

            current_timestamp()

        }

        return result

    except (
        VerificationException,
        SignatureMissingException,
        InvalidSignatureException
    ):

        raise

    except Exception as error:

        log_exception(error)

        raise VerificationException(
            str(error)
        )

# =========================================================
# Verify All Offers
# =========================================================

def verify_all_offers():

    """
    Verifies all signed offers.
    """

    try:

        signed_offers = load_signed_offers()

        if not signed_offers:

            raise VerificationException(

                "No signed offers available"

            )

        verification_results.clear()

        for record in signed_offers:

            if not isinstance(

                record,

                dict

            ):

                raise VerificationException(

                    "Invalid signed offer record"

                )

            if "offer" not in record:

                raise VerificationException(

                    "Offer data missing"

                )

            if "signature" not in record:

                raise VerificationException(

                    "Signature data missing"

                )

            result = verify_offer(

                record["offer"],

                record["signature"]

            )

            verification_results.append(

                result

            )

        log_success(

            f"{len(verification_results)} offers verified"

        )

        return verification_results

    except Exception as error:

        log_exception(error)

        raise VerificationException(

            f"Verification failed: {error}"

        )


# =========================================================
# Save Verification Report
# =========================================================

def save_verification_report(
    results=None
):

    """
    Saves verification results CSV.
    """

    try:

        if results is None:

            results = verification_results

        # -----------------------------------------
        # Edge Case:
        # Empty verification results
        # -----------------------------------------

        if not results:

            raise VerificationException(

                "No verification results available"

            )

        df = pd.DataFrame(

            results

        )

        VERIFICATION_RESULTS_FILE.parent.mkdir(

            parents=True,

            exist_ok=True

        )

        df.to_csv(

            VERIFICATION_RESULTS_FILE,

            index=False

        )

        log_success(

            "Verification report saved"

        )

        return True

    except Exception as error:

        log_exception(error)

        raise VerificationException(

            str(error)

        )


# =========================================================
# Verification Summary
# =========================================================

def verification_summary():

    """
    Returns verification statistics.
    """

    try:

        if not verification_results:

            return {

                "total": 0,

                "verified": 0,

                "tampered": 0

            }

        df = pd.DataFrame(

            verification_results

        )

        return {

            "total":

            len(df),

            "verified":

            int(

                (

                    df["verification_status"]

                    ==

                    VERIFICATION_SUCCESS

                ).sum()

            ),

            "tampered":

            int(

                (

                    df["verification_status"]

                    ==

                    VERIFICATION_FAILED

                ).sum()

            )

        }

    except Exception as error:

        log_exception(error)

        raise VerificationException(

            str(error)

        )
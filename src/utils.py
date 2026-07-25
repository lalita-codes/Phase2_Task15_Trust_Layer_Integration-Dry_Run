"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Utility Module

Purpose:
--------
Provides common helper functions used
across the Trust Layer pipeline.

=========================================================
"""


# =========================================================
# Imports
# =========================================================

import json

import hashlib


from pathlib import Path

from datetime import datetime



from src.logger import (

    log_exception,

    log_success,

    log_warning

)



from src.exception import (

    Task15Exception,

    FileNotFoundException

)



# =========================================================
# Create Directory
# =========================================================


def create_directory(
    directory_path
):

    """
    Creates directory safely.

    Edge cases:
    -----------
    - None path
    - Existing directory
    - Permission issue
    """


    try:


        if directory_path is None:


            raise Task15Exception(

                "Directory path is missing",

                "DIR_001"

            )



        path = Path(

            directory_path

        )


        path.mkdir(

            parents=True,

            exist_ok=True

        )


        return True



    except Exception as error:


        log_exception(error)


        raise



# =========================================================
# Check File Exists
# =========================================================


def check_file_exists(
    file_path
):

    """
    Validates file existence.
    """


    try:


        if file_path is None:


            raise FileNotFoundException(

                "File path not provided",

                "FILE_001"

            )



        path = Path(

            file_path

        )



        if not path.exists():


            raise FileNotFoundException(

                f"File not found: {file_path}",

                "FILE_002"

            )



        if not path.is_file():


            raise FileNotFoundException(

                f"Path is not a file: {file_path}",

                "FILE_003"

            )



        return True



    except Exception as error:


        log_exception(error)


        raise



# =========================================================
# Generate SHA256 Hash
# =========================================================


def generate_hash(
    data
):

    """
    Generates SHA256 hash.

    Used for:
    ----------
    - Offer signing
    - Tamper verification
    """


    try:


        if data is None:


            raise Task15Exception(

                "Cannot generate hash for empty data",

                "HASH_001"

            )



        if isinstance(data, dict):


            data = json.dumps(

                data,

                sort_keys=True

            )



        encoded_data = str(data).encode(

            "utf-8"

        )



        hash_value = hashlib.sha256(

            encoded_data

        ).hexdigest()



        return hash_value



    except Exception as error:


        log_exception(error)


        raise



# =========================================================
# Save JSON File
# =========================================================


def save_json(
    data,
    file_path
):

    """
    Saves dictionary/list into JSON file.

    Edge cases:
    -----------
    - Empty data
    - Missing path
    - Folder missing
    """


    try:


        if data is None:


            raise Task15Exception(

                "JSON data is empty",

                "JSON_001"

            )



        if file_path is None:


            raise Task15Exception(

                "JSON file path missing",

                "JSON_002"

            )



        path = Path(

            file_path

        )


        path.parent.mkdir(

            parents=True,

            exist_ok=True

        )



        with open(

            path,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                data,

                file,

                indent=4

            )



        log_success(

            f"JSON saved: {path}"

        )


        return True



    except Exception as error:


        log_exception(error)


        raise



# =========================================================
# Load JSON File
# =========================================================


def load_json(
    file_path
):

    """
    Reads JSON file safely.
    """


    try:


        check_file_exists(

            file_path

        )



        with open(

            file_path,

            "r",

            encoding="utf-8"

        ) as file:


            return json.load(file)



    except json.JSONDecodeError as error:


        log_exception(error)


        raise Task15Exception(

            "Invalid JSON format",

            "JSON_003"

        )



    except Exception as error:


        log_exception(error)


        raise



# =========================================================
# Current Timestamp
# =========================================================


def current_timestamp():

    """
    Returns current datetime string.
    """


    try:


        return datetime.now().strftime(

            "%Y-%m-%d %H:%M:%S"

        )



    except Exception as error:


        log_exception(error)


        return "UNKNOWN"



# =========================================================
# Safe String Cleaner
# =========================================================


def clean_text(
    text
):

    """
    Cleans text input.

    Handles:
    --------
    - None values
    - Extra spaces
    """


    try:


        if text is None:


            return ""



        return str(text).strip()



    except Exception as error:


        log_exception(error)


        return ""



# =========================================================
# Validate Required Keys
# =========================================================


def validate_required_keys(
    data,
    required_keys
):

    """
    Checks dictionary required fields.

    Example:
    --------
    Offer validation
    """


    try:


        if data is None:


            raise Task15Exception(

                "Input data missing",

                "VALIDATION_001"

            )



        missing = [

            key

            for key in required_keys

            if key not in data

        ]



        if missing:


            raise Task15Exception(

                f"Missing keys: {missing}",

                "VALIDATION_002"

            )



        return True



    except Exception as error:


        log_exception(error)


        raise

# =========================================================
# Compare Hash Wrapper (Test Compatibility)
# =========================================================

def compare_hash(
    original_hash,
    current_hash
):
    """
    Compares original hash with current hash.

    Returns:
        True  -> No tampering
        False -> Tampering detected
    """

    try:

        if original_hash is None or current_hash is None:

            return False


        return original_hash == current_hash


    except Exception as error:

        log_exception(error)

        return False
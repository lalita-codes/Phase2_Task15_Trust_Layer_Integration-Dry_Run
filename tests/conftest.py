
"""
=========================================================
Task 15 - Trust Layer Integration & Dry Run

Pytest Configuration

Purpose:
--------
Automatically generates test execution evidence reports.

Generated:
-----------
- api_test_report.txt
- edge_case_report.txt

=========================================================
"""


from datetime import datetime


from config import (
    API_TEST_REPORT,
    EDGE_CASE_REPORT
)



# =========================================================
# Test Result Storage
# =========================================================

api_results = []

edge_results = []



# =========================================================
# Capture Test Results
# =========================================================


def pytest_runtest_makereport(item, call):

    try:

        if call.when == "call":

            result = {

                "test_name": item.name,

                "status":
                    "PASSED"
                    if call.excinfo is None
                    else "FAILED",

                "execution_time":
                    datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )

            }


            node_name = item.nodeid.lower()


            if "api" in node_name:

                api_results.append(
                    result
                )


            if "edge" in node_name:

                edge_results.append(
                    result
                )


    except Exception as error:

        print(
            f"Evidence capture failed: {error}"
        )



# =========================================================
# Generate Reports After Pytest Completion
# =========================================================


def pytest_sessionfinish(session, exitstatus):

    try:


        # Ensure reports directory exists

        API_TEST_REPORT.parent.mkdir(
            parents=True,
            exist_ok=True
        )


        # -----------------------------------------
        # API Test Report
        # -----------------------------------------


        with open(
            API_TEST_REPORT,
            "w",
            encoding="utf-8"
        ) as file:


            file.write(
                "====================================================\n"
            )

            file.write(
                "TASK 15 API TEST REPORT\n"
            )

            file.write(
                "====================================================\n\n"
            )


            if api_results:


                for result in api_results:

                    file.write(

                        f"Test Name : {result['test_name']}\n"

                        f"Status    : {result['status']}\n"

                        f"Time      : {result['execution_time']}\n"

                        "\n"

                    )


            else:

                file.write(
                    "No API tests captured\n"
                )



        # -----------------------------------------
        # Edge Case Report
        # -----------------------------------------


        with open(
            EDGE_CASE_REPORT,
            "w",
            encoding="utf-8"
        ) as file:


            file.write(
                "====================================================\n"
            )

            file.write(
                "TASK 15 EDGE CASE REPORT\n"
            )

            file.write(
                "====================================================\n\n"
            )


            if edge_results:


                for result in edge_results:

                    file.write(

                        f"Test Name : {result['test_name']}\n"

                        f"Status    : {result['status']}\n"

                        f"Time      : {result['execution_time']}\n"

                        "\n"

                    )


            else:

                file.write(
                    "No edge case tests captured\n"
                )


    except Exception as error:

        print(
            f"Report generation failed: {error}"
        )
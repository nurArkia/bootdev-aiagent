# Local tester:
# Import os so we can check and clean up test files.
import os

# Local tester:
# Import sys so we can modify Python's import path and exit with code 1 on failure.
import sys

# Local tester:
# Path helps us find the project root from inside local_testers/ch3.
from pathlib import Path

# Local tester:
# SimpleNamespace lets us create a fake Gemini function call object.
from types import SimpleNamespace


# Local tester:
# This file is inside:
# local_testers/ch3/04_lesson_Calling_Functions.py
#
# parents[0] = ch3
# parents[1] = local_testers
# parents[2] = aiagent project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Local tester:
# Add the project root to Python's import path,
# so this import works:
# from call_function import call_function
sys.path.insert(0, str(PROJECT_ROOT))


# Local tester:
# Now Python can find call_function.py in the project root.
from call_function import call_function


# Local tester:
# Use an absolute path so the file check works no matter where we run the test from.
TEST_FILE_PATH = PROJECT_ROOT / "calculator" / "local_test_output.txt"


# Local tester:
# Each test directly checks call_function without calling Gemini.
TESTS = [
    {
        "name": "list calculator root",
        "function_name": "get_files_info",
        "args": {"directory": "."},
        "expected_response_contains": [
            "main.py",
        ],
    },
    {
        "name": "read calculator main.py",
        "function_name": "get_file_content",
        "args": {"file_path": "main.py"},
        "expected_response_contains": [
            "def",
        ],
    },
    {
        "name": "write local test file",
        "function_name": "write_file",
        "args": {
            "file_path": "local_test_output.txt",
            "content": "hello from local lesson test",
        },
        "expected_response_contains": [
            "local_test_output.txt",
        ],
        "check_file": True,
    },
    {
        "name": "run calculator tests.py",
        "function_name": "run_python_file",
        "args": {"file_path": "tests.py"},
        "expected_response_contains": [
            "tests",
        ],
    },
    {
        "name": "unknown function",
        "function_name": "does_not_exist",
        "args": {},
        "expected_response_contains": [
            "Unknown function: does_not_exist",
        ],
    },
]


# Local tester:
# Pull the response dictionary out of the types.Content object.
def get_response_dict(function_call_result):

    # Local tester:
    # Make sure call_function returned parts.
    if not function_call_result.parts:
        raise Exception("No parts returned")

    # Local tester:
    # Get the function_response from the first part.
    function_response = function_call_result.parts[0].function_response

    # Local tester:
    # Make sure function_response exists.
    if function_response is None:
        raise Exception("No function_response returned")

    # Local tester:
    # Make sure the response dictionary exists.
    if function_response.response is None:
        raise Exception("No response returned")

    # Local tester:
    # Return the actual response dictionary.
    return function_response.response


# Local tester:
# Run one test case.
def run_test(test):

    # Local tester:
    # Print which test is running.
    print(f"\n=== Testing: {test['name']} ===")

    # Local tester:
    # Create a fake Gemini function call object.
    fake_function_call = SimpleNamespace(
        name=test["function_name"],
        args=test["args"],
    )

    # Local tester:
    # Show the fake function call.
    print(f"Function call: {fake_function_call.name}({fake_function_call.args})")

    # Local tester:
    # Call the real call_function helper.
    function_call_result = call_function(fake_function_call, verbose=True)

    # Local tester:
    # Extract the response dictionary.
    response_dict = get_response_dict(function_call_result)

    # Local tester:
    # Convert the response to a string so we can search inside it.
    actual = str(response_dict)

    # Local tester:
    # Show what we expect.
    print("\nExpected response to contain:")
    for expected_text in test["expected_response_contains"]:
        print(f"  - {expected_text}")

    # Local tester:
    # Show what we actually got.
    print("\nActual response:")
    print(actual)

    # Local tester:
    # Start by assuming the test passed.
    passed = True

    # Local tester:
    # Check that every expected text appears in the actual response.
    for expected_text in test["expected_response_contains"]:
        if expected_text not in actual:
            passed = False
            print(f"\n❌ Missing expected text: {expected_text}")

    # Local tester:
    # For the write_file test, also check that the file was really created.
    if test.get("check_file"):

        # Local tester:
        # Get the content we expected write_file to save.
        expected_content = test["args"]["content"]

        # Local tester:
        # Check whether the file exists.
        if not os.path.exists(TEST_FILE_PATH):
            passed = False
            print(f"\n❌ File was not created: {TEST_FILE_PATH}")

        # Local tester:
        # If it exists, read it and compare the content.
        else:
            with open(TEST_FILE_PATH, "r") as f:
                actual_file_content = f.read()

            print("\nActual file content:")
            print(actual_file_content)

            if actual_file_content != expected_content:
                passed = False
                print("\n❌ File content mismatch")
                print(f"Expected: {expected_content}")
                print(f"Actual:   {actual_file_content}")

    # Local tester:
    # Print pass/fail for this test.
    if passed:
        print("\n✅ PASS")
    else:
        print("\n❌ FAIL")

    # Local tester:
    # Return whether this test passed.
    return passed


# Local tester:
# Run all tests.
def main():

    # Local tester:
    # Track whether every test passed.
    all_passed = True

    # Local tester:
    # Run each test one by one.
    for test in TESTS:
        if not run_test(test):
            all_passed = False

    # Local tester:
    # Clean up the file created by the write_file test.
    if os.path.exists(TEST_FILE_PATH):
        os.remove(TEST_FILE_PATH)

    # Local tester:
    # If any test failed, exit with error code 1.
    if not all_passed:
        sys.exit(1)

    # Local tester:
    # If everything passed, print success.
    print("\nAll local Calling Functions tests passed ✅")


# Local tester:
# Only run main() when this file is executed directly.
if __name__ == "__main__":
    main()

# https://www.boot.dev/lessons/65d175bf-d169-4234-85d1-e57e0ef93373
# Function Declaration

import subprocess
import sys


TESTS = [
    {
        "name": "root files",
        "cmd": ["uv", "run", "main.py", "what files are in the root?"],
        "expected_exit_code": 0,
        "expected_stdout_contains": [
            "get_files_info",
        ],
    },
    {
        "name": "pkg directory",
        "cmd": ["uv", "run", "main.py", "what files are in the pkg directory?"],
        "expected_exit_code": 0,
        "expected_stdout_contains": [
            "'directory': 'pkg'",
            "get_files_info",
        ],
    },
]


def run_test(test):
    print(f"\n=== Testing: {test['name']} ===")
    print(f"Command: {' '.join(test['cmd'])}")

    result = subprocess.run(
        test["cmd"],
        capture_output=True,
        text=True,
        timeout=30,
    )

    actual_exit_code = result.returncode
    actual_stdout = result.stdout
    actual_stderr = result.stderr

    passed = True

    if actual_exit_code != test["expected_exit_code"]:
        passed = False
        print("\n❌ Exit code mismatch")
        print(f"Expected: {test['expected_exit_code']}")
        print(f"Actual:   {actual_exit_code}")

    missing = []

    for expected_text in test["expected_stdout_contains"]:
        if expected_text not in actual_stdout:
            passed = False
            missing.append(expected_text)

    if missing:
        print("\n❌ Missing expected stdout text:")
        for text in missing:
            print(f"  - {text}")

    print("\n--- Actual stdout ---")
    print(actual_stdout if actual_stdout else "<empty>")

    if actual_stderr:
        print("\n--- Actual stderr ---")
        print(actual_stderr)

    if passed:
        print("✅ PASS")
    else:
        print("❌ FAIL")

    return passed


def main():
    all_passed = True

    for test in TESTS:
        if not run_test(test):
            all_passed = False

    if not all_passed:
        sys.exit(1)

    print("\nAll tests passed ✅")


if __name__ == "__main__":
    main()
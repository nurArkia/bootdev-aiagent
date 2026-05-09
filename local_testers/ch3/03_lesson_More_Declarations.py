import subprocess
import sys


TESTS = [
    {
        "name": "read main.py",
        "cmd": ["uv", "run", "main.py", "read the contents of main.py"],
        "expected_exit_code": 0,
        "expected_stdout_contains": [
            "get_file_content",
            "'file_path': 'main.py'",
        ],
    },
    {
        "name": "write hello to main.txt",
        "cmd": ["uv", "run", "main.py", "write 'hello' to main.txt"],
        "expected_exit_code": 0,
        "expected_stdout_contains": [
            "write_file",
            "'file_path': 'main.txt'",
            "'content': 'hello'",
        ],
    },
    {
        "name": "run main.py",
        "cmd": ["uv", "run", "main.py", "run main.py"],
        "expected_exit_code": 0,
        "expected_stdout_contains": [
            "run_python_file",
            "'file_path': 'main.py'",
        ],
    },
    {
        "name": "list pkg directory",
        "cmd": ["uv", "run", "main.py", "list the contents of the pkg directory"],
        "expected_exit_code": 0,
        "expected_stdout_contains": [
            "get_files_info",
            "'directory': 'pkg'",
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

    actual_stdout = result.stdout
    actual_stderr = result.stderr
    actual_exit_code = result.returncode

    passed = True

    print("\nExpected stdout to contain:")
    for text in test["expected_stdout_contains"]:
        print(f"  - {text}")

    print("\nActual stdout:")
    print(actual_stdout if actual_stdout else "<empty>")

    if actual_stderr:
        print("\nActual stderr:")
        print(actual_stderr)

    if actual_exit_code != test["expected_exit_code"]:
        passed = False
        print("\n❌ Exit code mismatch")
        print(f"Expected: {test['expected_exit_code']}")
        print(f"Actual:   {actual_exit_code}")

    missing = [
        text
        for text in test["expected_stdout_contains"]
        if text not in actual_stdout
    ]

    if missing:
        passed = False
        print("\n❌ Missing expected text:")
        for text in missing:
            print(f"  - {text}")

    if passed:
        print("\n✅ PASS")
    else:
        print("\n❌ FAIL")

    return passed


def main():
    all_passed = True

    for test in TESTS:
        if not run_test(test):
            all_passed = False

    if not all_passed:
        sys.exit(1)

    print("\nAll local lesson tests passed ✅")


if __name__ == "__main__":
    main()
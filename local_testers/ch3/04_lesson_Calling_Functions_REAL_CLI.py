import shutil
import subprocess
import sys
from pathlib import Path


# Local tester:
# This file is inside local_testers/ch3/
# parents[2] is the aiagent project root.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Local tester:
# Boot.dev's write_file test creates calculator/README.md.
README_PATH = PROJECT_ROOT / "calculator" / "README.md"
README_BACKUP_PATH = PROJECT_ROOT / "calculator" / "README.md.local_test_backup"


TESTS = [
    {
        "name": "Boot check 1: run tests.py",
        "cmd": ["uv", "run", "main.py", "run tests.py", "--verbose"],
        "expected_exit_code": 0,
        "expected_stdout_contains": [
            "Ran 9 tests",
        ],
    },
    {
        "name": "Boot check 2: get lorem.txt contents",
        "cmd": [
            "uv",
            "run",
            "main.py",
            "get the contents of lorem.txt",
            "--verbose",
        ],
        "expected_exit_code": 0,
        "expected_stdout_contains": [
            "wait, this isn't lorem ipsum",
        ],
    },
    {
        "name": "Boot check 3: create README.md",
        "cmd": [
            "uv",
            "run",
            "main.py",
            "create a new README.md file with the contents '# calculator'",
            "--verbose",
        ],
        "expected_exit_code": 0,
        "expected_stdout_contains": [],
        "check_readme_content": "# calculator",
    },
    {
        "name": "Boot check 4: list root",
        "cmd": [
            "uv",
            "run",
            "main.py",
            "what files are in the root?",
            "--verbose",
        ],
        "expected_exit_code": 0,
        "expected_stdout_contains": [
            "lorem.txt",
            "README.md",
        ],
    },
]


def backup_readme():
    if README_BACKUP_PATH.exists():
        README_BACKUP_PATH.unlink()

    if README_PATH.exists():
        shutil.copyfile(README_PATH, README_BACKUP_PATH)


def restore_readme():
    if README_BACKUP_PATH.exists():
        shutil.move(README_BACKUP_PATH, README_PATH)
    elif README_PATH.exists():
        README_PATH.unlink()


def run_test(test):
    print(f"\n=== {test['name']} ===")
    print(f"Command: {' '.join(test['cmd'])}")

    result = subprocess.run(
        test["cmd"],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=90,
    )

    passed = True

    print("\nExpected exit code:")
    print(test["expected_exit_code"])

    print("\nActual exit code:")
    print(result.returncode)

    print("\nExpected stdout to contain:")
    if test["expected_stdout_contains"]:
        for expected_text in test["expected_stdout_contains"]:
            print(f"  - {expected_text}")
    else:
        print("  <nothing specific, only exit code 0>")

    print("\nActual stdout:")
    print(result.stdout if result.stdout else "<empty>")

    if result.stderr:
        print("\nActual stderr:")
        print(result.stderr)

    if result.returncode != test["expected_exit_code"]:
        passed = False
        print("\n❌ Exit code mismatch")

    for expected_text in test["expected_stdout_contains"]:
        if expected_text not in result.stdout:
            passed = False
            print(f"\n❌ Missing expected text: {expected_text}")

    if test.get("check_readme_content") is not None:
        expected_content = test["check_readme_content"]

        if not README_PATH.exists():
            passed = False
            print(f"\n❌ README.md was not created at: {README_PATH}")
        else:
            actual_content = README_PATH.read_text()

            print("\nExpected README.md content:")
            print(expected_content)

            print("\nActual README.md content:")
            print(actual_content)

            if actual_content != expected_content:
                passed = False
                print("\n❌ README.md content mismatch")

    if passed:
        print("\n✅ PASS")
    else:
        print("\n❌ FAIL")

    return passed


def main():
    print("Running real Boot.dev-style CLI tests.")
    print("These tests call your real main.py, so they can trigger the Gemini API.\n")

    backup_readme()

    try:
        all_passed = True

        for test in TESTS:
            if not run_test(test):
                all_passed = False

        if not all_passed:
            sys.exit(1)

        print("\nAll real CLI tests passed ✅")

    finally:
        restore_readme()


if __name__ == "__main__":
    main()
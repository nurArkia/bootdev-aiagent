import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


TESTS = [
    {
        "name": "read lorem.txt",
        "cmd": ["uv", "run", "main.py", "get the contents of lorem.txt", "--verbose"],
        "expected": ["wait, this isn't lorem ipsum"],
    },
    {
        "name": "run tests.py",
        "cmd": ["uv", "run", "main.py", "run tests.py", "--verbose"],
        "expected": ["Ran 9 tests"],
    },
    {
        "name": "agent explains console rendering",
        "cmd": [
            "uv",
            "run",
            "main.py",
            "how does the calculator render results to the console?",
            "--verbose",
        ],
        "expected": ["Final response:"],
    },
]


def run_test(test):
    print(f"\n=== {test['name']} ===")
    print("Command:", " ".join(test["cmd"]))

    result = subprocess.run(
        test["cmd"],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=120,
    )

    print("\n--- stdout ---")
    print(result.stdout if result.stdout else "<empty>")

    if result.stderr:
        print("\n--- stderr ---")
        print(result.stderr)

    passed = result.returncode == 0

    for expected_text in test["expected"]:
        if expected_text not in result.stdout:
            passed = False
            print(f"\n❌ Missing expected text: {expected_text}")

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

    print("\nAll Agent Loop tests passed ✅")


if __name__ == "__main__":
    main()
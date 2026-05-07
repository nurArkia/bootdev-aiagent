from functions.run_python import run_python_file


def main():
    print("Test 1: run calculator/main.py")
    print(run_python_file("calculator", "main.py"))

    print("\nTest 2: run calculator/main.py with args")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("\nTest 3: run calculator/tests.py")
    print(run_python_file("calculator", "tests.py"))

    print("\nTest 4: try to run ../main.py")
    print(run_python_file("calculator", "../main.py"))

    print("\nTest 5: try to run nonexistent.py")
    print(run_python_file("calculator", "nonexistent.py"))

    print("\nTest 6: try to run lorem.txt")
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    main()
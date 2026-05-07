from config import MAX_CHARS
from functions.get_file_content import get_file_content


def main():

    # region  truncation-test
    # this will break case of the changes for write test see => `test_write_file.py`
    result = get_file_content("calculator", "lorem.txt")

    truncation_message = (
        f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'
    )

    print("Testing lorem.txt")
    print(f"Length of result: {len(result)}")
    print(f"Expected max content length: {MAX_CHARS}")
    print(f"Ends with truncation message: {result.endswith(truncation_message)}")
    # endregion

    print("Result for main.py:")
    print(get_file_content("calculator", "main.py"))

    print("\nResult for pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py"))

    print("\nResult for /bin/cat:")
    print(get_file_content("calculator", "/bin/cat"))

    print("\nResult for pkg directory:")
    print(get_file_content("calculator", "pkg"))


if __name__ == "__main__":
    main()
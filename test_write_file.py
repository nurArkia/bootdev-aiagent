from functions.write_file import write_file


def main():

    # warning: overwrites big calculator/lorem.txt file from the previous assignment.
    # it means old truncation test will no longer work unless we regenerate it!
    print("Test 1: overwrite calculator/lorem.txt")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

    print("\nTest 2: write calculator/pkg/morelorem.txt")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

    print("\nTest 3: try to write outside calculator")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))


if __name__ == "__main__":
    main()
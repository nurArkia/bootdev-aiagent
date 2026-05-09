import os
from config import MAX_CHARS
from google.genai import types


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the contents of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)

def get_file_content(working_directory: str, file_path: str):
    try:
        # Step 1:
        # Convert working_directory to an absolute path.
        working_dir_abs = os.path.abspath(working_directory)

        # Step 2:
        # Build the full path to the requested file.
        file_path_abs = os.path.abspath(
            os.path.join(working_dir_abs, file_path)
        )

        # Step 3:
        # Make sure the requested file is still inside working_directory.
        if os.path.commonpath([working_dir_abs, file_path_abs]) != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Step 4:
        # Make sure the target is a real file, not a directory or missing path.
        if not os.path.isfile(file_path_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Step 5:
        # Read only up to MAX_CHARS characters.
        with open(file_path_abs, "r") as f:
            file_content = f.read(MAX_CHARS)

            # Step 5.2:
            # If the file is longer than MAX_CHARS, append the truncation message.
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content

    except Exception as e:
        return f"Error: {e}"
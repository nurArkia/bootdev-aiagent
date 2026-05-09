import os
from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file relative to the working directory, creating or overwriting the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)

def write_file(working_directory: str, file_path: str, content):
    try:
        # Step 1:
        # Get the absolute path of the working directory.
        working_dir_abs = os.path.abspath(working_directory)

        # Step 2:
        # Build the absolute path of the file we want to write.
        file_path_abs = os.path.abspath(
            os.path.join(working_dir_abs, file_path)
        )

        # Step 3:
        # Make sure the file path is inside the working directory.
        if os.path.commonpath([working_dir_abs, file_path_abs]) != working_dir_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # Step 4:
        # If the path points to an existing directory, don't write to it.
        if os.path.isdir(file_path_abs):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Step 5:
        # Make sure the parent directory exists.
        parent_dir = os.path.dirname(file_path_abs)
        os.makedirs(parent_dir, exist_ok=True)

        # Step 6:
        # Open the file in write mode and overwrite its contents.
        with open(file_path_abs, "w") as f:
            f.write(content)

        # Step 7:
        # Return success message.
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"
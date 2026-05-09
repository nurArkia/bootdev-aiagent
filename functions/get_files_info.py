import os
from google.genai import types


schema_get_files_info = types.FunctionDeclaration(
        name="get_files_info",
        description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "directory": types.Schema(
                    type=types.Type.STRING,
                    description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
                ),
            },
        ),
    )

def get_files_info(working_directory: str, directory="."):

    # not in th assigment!
    if not isinstance(working_directory, str):
        raise TypeError("working_directory must be a string")

    if not isinstance(directory, str):
        raise TypeError("directory must be a string")

    try:
        # Assignment step 2.1:
        # Convert the working directory into an absolute path.
        working_dir_abs = os.path.abspath(working_directory)

        # Assignment step 2.2:
        # Join the working directory with the requested directory,
        # then normalize it to handle paths like "../".
        target_dir = os.path.normpath(
            os.path.join(working_dir_abs, directory)
        )

        # Assignment step 2.3:
        # Make sure target_dir is still inside working_dir_abs.
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir])
            == working_dir_abs
        )

        # Assignment step 2.4:
        # If the target is outside the working directory, return an error.
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Assignment step 3:
        # Make sure the target is actually a directory.
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # Assignment step 4:
        # List every item in the target directory.
        file_info = []

        for item_name in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item_name)

            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)

            file_info.append(
                f"- {item_name}: file_size={file_size} bytes, is_dir={is_dir}"
            )

        # The assignment wants one string returned, not a list.
        return "\n".join(file_info)

    # Assignment step 5:
    # Any standard library errors should become error strings.
    except Exception as e:
        return f"Error: {e}"
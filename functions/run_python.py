import os
import subprocess
from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file relative to the working directory, with optional command line arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional command line arguments to pass to the Python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="A command line argument",
                ),
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(working_directory: str, file_path, args=None):

    try:
        # 1. Get absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)

        # 2. Get absolute path of the file we want to run
        file_path_abs = os.path.abspath(
            os.path.join(working_dir_abs, file_path)
        )

        # 3. Make sure the file is inside the working directory
        if os.path.commonpath([working_dir_abs, file_path_abs]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # 4. Make sure the file exists
        if not os.path.exists(file_path_abs):
            return f'Error: File "{file_path}" does not exist.'

        # 5. Make sure it is a Python file
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'


        """
        # section 5 - 1st round of implementation!
        # GPT :That means “use the exact Python interpreter running this project.” 
        # It is usually safer than hard-coding "python"
        completed_process = subprocess.run(
            [sys.executable, file_path_abs, *args],
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30,
        )
        """

        # 6. Build the command
        command = ["python", file_path_abs]

        # 7. Add the optional args
        if args:
            command.extend(args)

        # 8. Run the command with subprocess
        completed_process = subprocess.run(
            command,
            cwd=working_dir_abs,
            timeout=30,
            capture_output=True,
            text=True,
        )

        # 9. Format the output
        output = []

        if completed_process.stdout:
            output.append(f"STDOUT:\n{completed_process.stdout}")

        if completed_process.stderr:
            output.append(f"STDERR:\n{completed_process.stderr}")

        if completed_process.returncode != 0:
            output.append(
                f"Process exited with code {completed_process.returncode}"
            )

        if not output:
            return "No output produced."

        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"
from google.genai import types


from functions.get_file_content import schema_get_file_content, get_file_content
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.run_python import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ],
)

# Assignment step 1:
# Create a function that receives Gemini's requested function call.
def call_function(function_call, verbose=False):

    # Assignment step 4:
    # Copy the function name safely. If name is None, use an empty string.
    function_name = function_call.name or ""

    # Assignment step 2:
    # If verbose is enabled, print the full function name and args.
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        # Otherwise, only print the function name.
        print(f" - Calling function: {function_call.name}")

    # Assignment step 3:
    # Map the string function names from Gemini to the real Python functions.
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    # Assignment step 5:
    # If Gemini requested a function that does not exist, return an error response.
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    # Assignment step 6:
    # Make a shallow copy of Gemini's args so we can safely edit them.
    # If args is None, use an empty dictionary.
    args = dict(function_call.args) if function_call.args else {}

    # Assignment step 7:
    # Inject the safe working directory ourselves.
    # Gemini does NOT get to choose this value.
    args["working_directory"] = "./calculator"

    # Assignment step 8:
    # Call the selected real Python function using keyword arguments.
    function_result = function_map[function_name](**args)

    # Assignment step 9:
    # Return the function result wrapped in a Gemini tool response.
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )

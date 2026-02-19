import os

from google import genai
from google.genai import types

def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if valid_target_dir == False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.isfile(target_file) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    with open(target_file, "r") as f:
        file_string = f.read(10000)
    # After reading the first MAX_CHARS...
        if f.read(1):
            file_string += f'[...File "{file_path}" truncated at 10000 characters]'
    return file_string

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the first 10000 characters written in a file given a path to said file within the working directory",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to be read",
            ),
        },
    ),
)
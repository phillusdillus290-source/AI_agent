import os

from google import genai
from google.genai import types

def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if valid_target_dir == False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_file) == True:
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    os.makedirs(os.path.dirname(target_file), exist_ok=True)
    with open(target_file, "w") as f:
        f.write(content)
    with open(target_file, "r") as f:
        if f.read() == content:
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites a file given a path to said file within the working directory",
    parameters=types.Schema(
        required=["file_path", "content"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to be written or overwritten",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The new contents of the target file"
            )
        },
    ),
)
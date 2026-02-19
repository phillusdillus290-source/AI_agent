import os
import subprocess

from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if valid_target_dir == False:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if os.path.isfile(target_file) == False:
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    command = ["python", target_file]
    if args != None:
        command.extend(args)
    complete_process = subprocess.run(command, capture_output=True, text=True, timeout=30)
    complete_msg = ""
    if complete_process.returncode != 0:
        complete_msg = f"Process exited with code {complete_process.returncode}"
        if complete_process.stdout == None or complete_process.stderr == None:
            complete_msg += "No output produced"
            return complete_msg
    else:
        complete_msg = f"STDOUT: {complete_process.stdout} STDERR: {complete_process.stderr}"
        return complete_msg
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file given a path to said file within the working directory, printing its output and any encountered errors",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to be executed",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                        type=types.Type.STRING,
                        description="an optional argument to be supplied to the chosen function"
                    ),
                description="An optional array of arguments for functions that require them"
            ),
        },
    ),
)
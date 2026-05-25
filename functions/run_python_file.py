from os import path
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=['file_path'],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the Python file to be run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="List of arguments to be passed to the subprocess command. Can be a list of strings or None"
            )
        },
    ),
)

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        wdir_abs = path.abspath(working_directory)
        
        target = path.normpath(path.join(wdir_abs, file_path))

        if not path.isfile(target):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        valid_target = path.commonpath([wdir_abs, target]) == wdir_abs
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not target.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target]
        if args:
            command.extend(args)

        process = subprocess.run(args=command, cwd=wdir_abs, capture_output=True, timeout=30, text=True)
        
        output_string = []

        if process.returncode != 0:
            output_string.append(f"Process exited with code {process.returncode}")

        if not process.stdout and not process.stderr:
            output_string.append("No output produced")

        else:
            output_string.append(f"STDOUT: {process.stdout}")
            output_string.append(f"STDERR: {process.stderr}")
        
        return "\n".join(output_string)

    except Exception as e:
        return f"Error: executing Python file: {e}"

from os import path
from google.genai import types

MAX_CHARS = 10000


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Prints content from the specified file path relative to the working directory up to MAX_CHARS characters (usually 10000)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to access content from, relative to the working directory",
            ),
        },
    ),
)

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        wdir_abs = path.abspath(working_directory)
        target = path.normpath(path.join(wdir_abs, file_path))
        valid_target = path.commonpath([wdir_abs, target]) == wdir_abs
        if path.isdir(target):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        if not valid_target:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        else:
            with open(target, 'r') as file:
                content = file.read(MAX_CHARS)
                if file.read(1):
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content

    except Exception as e:
        return f"Error: An exception occurred: {e}"

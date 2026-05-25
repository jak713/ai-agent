from os import path, makedirs
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites (or writes if file does not exist) file at file_path relative to the working directory with specified content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write the content to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write into file.",
            ),
        },
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        wdir_abs = path.abspath(working_directory)
        
        target = path.normpath(path.join(wdir_abs, file_path))
        if path.isdir(target):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        valid_target = path.commonpath([wdir_abs, target]) == wdir_abs
        if not valid_target:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        makedirs(path.dirname(target), exist_ok=True)

        with open(target, 'w') as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: An exception occurred: {e}"

from os import path
from config import MAX_CHARS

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

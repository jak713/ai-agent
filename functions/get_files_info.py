from os import path, listdir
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

def get_files_info(working_directory: str, directory: str = ".") -> str:
    def list_files(directory):
        items = listdir(directory)
        return "\n".join([f"- {item}: file_size={path.getsize(path.join(target_dir, item))} bytes, is_dir={path.isdir(path.join(target_dir, item))}" for item in items])

    try:
        wdir_abs = path.abspath(working_directory)
        target_dir = path.normpath(path.join(wdir_abs, directory))
        valid_target_dir = path.commonpath([wdir_abs, target_dir]) == wdir_abs
        if not path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        else:
            return list_files(target_dir)
    except Exception as e:
            return f'Error: An exception occurred: {e}'

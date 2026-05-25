from os import path, makedirs

def write_file(working_dir: str, file_path: str, content: str) -> str:
    try:
        wdir_abs = path.abspath(working_dir)
        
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

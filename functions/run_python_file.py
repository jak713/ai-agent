from os import path
import subprocess

def run_python_file(working_dir: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        wdir_abs = path.abspath(working_dir)
        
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

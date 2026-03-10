import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    try:
        print(f"Executing code from '{file_path}':")
        working_dir_abs = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ['python', os.path.abspath(os.path.join(working_directory, file_path))]

        if args != None:
            command.extend(args)

        process = subprocess.run(command, capture_output=True, timeout=30, text=True)

        output_string = ''

        if process.returncode != 0:
            output_string += 'Process exited with code ' + process.returncode + '\n'
        
        if process.stdout == None or process.stderr == None:
            output_string += 'No output produced.\n'
        else:
            output_string += 'STDOUT: ' + process.stdout + '\nSTDERR: ' + process.stderr + '\n'

        return output_string
    
    except Exception as e:
        return f"Error: executing Python file: {e}"




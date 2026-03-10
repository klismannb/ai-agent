import os


def write_file(working_directory, file_path, content):
    try:
        print(f"Writting for '{file_path}':")
        working_dir_abs = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir):
            f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(working_dir_abs):
            os.makedirs(working_dir_abs, exists_ok=True)

        with open(target_dir, 'w') as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        print(e)
        return 'Error: something happened during the i/o operations'



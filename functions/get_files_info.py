import os


def get_files_info(working_directory, directory='.'):
    try: 
        print(f"Result for '{directory}':")
        working_dir_abs = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
 
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'\tError: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'\tError: "{directory}" is not a directory'

        items_list = []
    
        for item in os.listdir(target_dir):
            file_path = target_dir + '/' + item 
            items_list.append(f"\t- {item}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}")

        return '\n'.join(items_list)
    except:
        return 'Error: some error occurred on trying to use some of the standard functions'

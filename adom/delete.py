import os

def delete_all_mid_files(directory):
    # Get the list of files in the directory
    file_list = os.listdir(directory)

    # Iterate through the files and delete only those with a .mid extension
    for file_name in file_list:
        if file_name.lower().endswith('.mid'):  # Check if the file has a .mid extension
            file_path = os.path.join(directory, file_name)
            try:
                if os.path.isfile(file_path):
                    os.remove(file_path)
                    print(f"Deleted: {file_path}")
            except Exception as e:
                print(f"Error deleting {file_path}: {e}")

# Replace 'your_directory_path' with the path of the directory you want to clear
directory_path = '/home/kofi532/asedachorale/media'
delete_all_mid_files(directory_path)

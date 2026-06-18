import os

def find_path(file_name: str,folder_name: str):
    try:
        path_to_folder = os.path.abspath(__file__ + "/../..")
        path_to_image = os.path.join(path_to_folder,"assets", folder_name, file_name)
        return path_to_image
    except Exception as error:
        print(error)

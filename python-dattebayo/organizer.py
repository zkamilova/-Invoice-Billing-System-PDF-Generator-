import os
import shutil

DOWNLOADS_FOLDER = os.path.expanduser("~/Downloads")

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"],
    "Others": []
}

def create_folder(path):
    if not os.path.exists(path):
        os.makedirs(path)

def get_category(extension):
    for folder, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return folder
    return "Others"

def organize_files():
    for file in os.listdir(DOWNLOADS_FOLDER):
        file_path = os.path.join(DOWNLOADS_FOLDER, file)

        if os.path.isfile(file_path):
            ext = os.path.splitext(file)[1]
            category = get_category(ext)

            target_folder = os.path.join(DOWNLOADS_FOLDER, category)
            create_folder(target_folder)

            shutil.move(file_path, os.path.join(target_folder, file))

if __name__ == "__main__":
    organize_files()
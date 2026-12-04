import os
import shutil

folder_path = "organize_me"

os.makedirs(folder_path, exist_ok=True)

for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)

    if os.path.isfile(file_path):
        extension = filename.split(".")[-1].lower()

        if "." in filename:
            target_folder = os.path.join(folder_path, extension)
            os.makedirs(target_folder, exist_ok=True)

            shutil.move(
                file_path,
                os.path.join(target_folder, filename)
            )

print("Files organized successfully!")
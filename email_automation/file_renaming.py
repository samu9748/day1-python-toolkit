import os

folder_path = "organize_me/txt"

for filename in os.listdir(folder_path):
    old_path = os.path.join(folder_path, filename)

    if os.path.isfile(old_path):
        new_filename = "renamed_" + filename
        new_path = os.path.join(folder_path, new_filename)

        os.rename(old_path, new_path)

print("Files renamed successfully!")
import shutil
import os

source_folder = "organize_me"
backup_folder = "backup"

shutil.copytree(
    source_folder,
    backup_folder,
    dirs_exist_ok=True
)

print("Backup created successfully!")
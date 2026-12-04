import zipfile

with zipfile.ZipFile("my_files.zip", "r") as zip_file:
    zip_file.extractall("extracted_files")

print("ZIP file extracted successfully!")
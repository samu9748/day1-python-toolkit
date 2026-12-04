import zipfile

with zipfile.ZipFile("my_files.zip", "w") as zip_file:
    zip_file.write("sample.txt")

print("ZIP file created successfully!")
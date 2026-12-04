def check_file(filename):
    try:
        file = open(filename, "r")
        print(file.read())
        file.close()

    except FileNotFoundError:
        print("Error: File not found!")

    except PermissionError:
        print("Error: Permission denied!")

    except Exception as e:
        print("Unknown Error:", e)


check_file("sample.txt")
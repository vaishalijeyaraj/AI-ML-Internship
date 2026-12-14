from tools.file_reader import file_reader

for name in ["notes.txt", "missing.txt", "../.env", "photo.png"]:
    print(f"{name!r:14} -> {file_reader(name)}")

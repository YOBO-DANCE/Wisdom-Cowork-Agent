import os
from pathlib import Path

# print(os.getcwd())
# print(Path.cwd())

# for files in os.listdir():
#     print(files)

# for paths in Path().iterdir():
#     print(paths)

# my_file_os = os.path.abspath("main.py")
# my_file_pathlib = Path("main.py")
# my_dir = Path("Learning")

# print(my_file_os)
# print(my_file_pathlib)


# new_file = my_dir / __file__ / "Hello World.txt"

# print(new_file.parent.resolve())
# print(new_file.parent.absolute())

# user_dic = Path.home() / "OneDrive" / "Desktop"
# for path in Path(user_dic).iterdir():
#     print(user_dic, " | ", path)

# for files in user_dic.rglob("*vscode*", case_sensitive=False):
#     print(files)

# p = Path("tempfile.txt")
# p.unlink()

# with p.open("w") as p:
#     p.write("Hello World")
from pathlib import Path

#Absolute path
# c:\Program files\Microsoft
# /usr/local/bin
#Relative path

path = Path("ecommerce")
print(path.exists())

# # create(make)
path1 = Path("emails")
print(path1.mkdir())

# delete(remove)
path2 = Path("emails")
print(path2.rmdir())

# search files and directories in current path
path3 = Path()
for file in path3.glob('*.py'):
    print(file)
# * - all files, all directories
# *.* - all the files in the current directory
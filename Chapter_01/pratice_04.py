# 4. Write a python program to print the contents of a directory using the os module. Search online for the function which does that.
import os
# Selcting the directory to print the contents of it.
directory_path = "/"
# use the os module to get the contents of the directory.
content = os.listdir(directory_path)
for i in content:
    print(i)
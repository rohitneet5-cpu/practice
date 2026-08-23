# operaing system module

import os

print(os.getcwd())


# for current folder files

import os

files = os.listdir()

print(files)


# To make folder

import os

os.mkdir("project_insights")

print("Folder created!")


# To check folder /files exist or not

import os

if os.path.exist("project_insight"):
    print("Folder exists.")
else:
    print("Folder doses not exist.")
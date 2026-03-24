import os
import subprocess
import sys

directory = r"C:\Users\kenny\OneDrive\Desktop\olditems"

if os.path.exists(directory):
    files = []
    folders = []

    for item in os.listdir(directory):
        full_path = os.path.join(directory, item)

        if os.path.isfile(full_path):
            files.append(full_path)

        elif os.path.isdir(full_path):
            folders.append(full_path)

    print("\nFiles")
    for file in files:
        print(file)

    print("\nFolders:")
    for folder in folders:
        print(folder)
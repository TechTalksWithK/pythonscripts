import os
import sys
import subprocess
from datetime import datetime

directory = r"C:\Users\kenny\OneDrive\Desktop\olditems"

#if the directory exists, then open it. To open it, i need to determine if this exists first. 
if os.path.exists(directory):
    print(f'Open: {directory}')

    files = [
        os.path.join(directory, file)
        for file in os.listdir(directory)
        if os.path.isfile(os.path.join(directory, file))
    ]

    files.sort(key=os.path.getctime)

    print("\nSort the files by creation time:")
    for file in files:
        print(file)

    subprocess.Popen(f'"explorer", {directory}')
else:
    print(f'"Does not exist" {directory}')
    print("Directory does not exist, would you like to create one? Yes/No", end= "")

    response = input().lower().strip()
    if response == "yes":
        os.makedirs(directory)
        print(f'"Making a directory:" {directory}')
        subprocess.Popen(directory)
    else:
        print("Exiting")
        sys.exit()

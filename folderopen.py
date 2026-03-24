

import os
import subprocess
import sys

directory = r"C:\Users\kenny\OneDrive\Desktop\olditems"

if os.path.exists(directory):
    print(f'"Open: {directory}"')

    files = [
        os.path.join()
    ]

    subprocess.Popen(f'explorer "{directory}"')
else:
    print(f'"Directory does not exist"{directory}')
    print("Would you like to create a directory? Yes/No", end="")
    #the next step would be to create a if/else statement. 
    answer = input().strip().lower()
    if answer == "yes":
        #next step would be creating the new directory
        os.makedirs(directory)
        print(f'"Your directory has been made:" {directory}')
        subprocess.Popen(directory)
    else:
        print("Exiting")
        sys.exit()



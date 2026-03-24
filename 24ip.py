import subprocess

emptyvariable = []

iplist = ["192.168.1.1", "192.12.2.1", "01.253.123", "21.2.3.3"]
matchingvariable = "192."

for i in iplist:
    if i.startswith(matchingvariable):
        emptyvariable.append(i)

with open("iplists.txt", "w") as file:
    for ip in emptyvariable:
        file.write(ip + "\n")

subprocess.Popen(["notepad.exe", "iplists.txt"])

print(emptyvariable)
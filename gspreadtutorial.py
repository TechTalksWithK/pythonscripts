import subprocess
import re
import ipaddress
from pathlib import Path

# This command opens PowerShell and runs netstat
subprocess.Popen(["powershell", "-NoExit", "-Command", "netstat -ano"])

#Create a variable that saves the output
captures = subprocess.run(["netstat", "-ano"], capture_output=True, text=True)

result = captures.stdout

#Create a regex to capture all the ipv4 addresses
foundip = re.findall(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b", result)
#foundip = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", result)


#Define the network range 162.168.0.0/24
network = ipaddress.ip_network("192.168.1.0/24")

#Create a list to store the valid IP addresses
matching_ips = []

#Loop through the found IP addresses and check if they are in the network range
for ip in foundip:
    try:
        if ipaddress.ip_address(ip) in network:
            matching_ips.append(ip)
    except ValueError:
        pass

matching_ips = sorted(set(matching_ips))

file_path = Path("matching_ips.txt")

with open(file_path, "w") as file:
    #i want to write all the ip's that are matched to the txt file
    if matching_ips:
        file.write("IPs found in 192.168.1.0/24:\n\n")
        for ip in matching_ips:
            file.write(ip + "\n")
    else:
        file.write("No IPs found in 192.168.1.0/24")

subprocess.Popen(["notepad.exe", str(file_path)])





import subprocess

a = input("Enter MAC Address:")

subprocess.run(["macchanger", "-m", a, "eth0"])
subprocess.run(["macchanger", "-m", a, "eth0"])
subprocess.run(["macchanger", "-m", a, "eth0"])

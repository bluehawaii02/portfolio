import subprocess

profiles = subprocess.check_output("netsh wlan show profiles", shell=True).decode()
lines = profiles.split('\n')

wifi_names = [
    line.split(":")[1].strip()
    for line in lines if "All User Profile" in line
]

for name in wifi_names:
    result = subprocess.check_output(f"netsh wlan show profile {name} key=clear", shell=True).decode()
    for line in result.split('\n'):
        if "Key Content" in line:
            print(f'{name}: {line.split(":")[1].strip()}')
import subprocess
import re

def get_current_wifi_password():
    # Get current wifi name
    wifi_name_output = subprocess.check_output("netsh wlan show interfaces").decode()
    ssid = re.findall(r"SSID\s*:\s(.*)", wifi_name_output)
    
    if not ssid:
        print("Not connected to any WiFi.")
        return
    
    wifi_name = ssid[0].strip()

    # Get password
    cmd = f'netsh wlan show profile name="{wifi_name}" key=clear'
    result = subprocess.check_output(cmd).decode()

    password = re.findall(r"Key Content\s*:\s*(.*)", result)
    password = password[0] if password else "No Password Found"

    print(f"Current WiFi: {wifi_name}")
    print(f"Password: {password}")

get_current_wifi_password()

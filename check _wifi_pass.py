import subprocess
import re

def get_wifi_passwords():
    # Get all WiFi profiles
    profiles_output = subprocess.check_output("netsh wlan show profiles").decode()
    profiles = re.findall(r"All User Profile\s*:\s*(.*)", profiles_output)

    print("Saved WiFi Passwords:\n")

    for profile in profiles:
        profile = profile.strip()
        try:
            # Get password details
            cmd = f'netsh wlan show profile name="{profile}" key=clear'
            result = subprocess.check_output(cmd).decode()

            password = re.findall(r"Key Content\s*:\s*(.*)", result)
            password = password[0] if password else "No Password / Hidden"

            print(f"WiFi Name: {profile}")
            print(f"Password: {password}\n")

        except:
            print(f"WiFi Name: {profile}")
            print("Password: Access Denied\n")

get_wifi_passwords()

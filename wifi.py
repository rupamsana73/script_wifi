import subprocess
import re
import socket
import time

def get_hostname(ip):
    try:
        host = socket.getfqdn(ip)
        if host != ip:
            return host
        else:
            return "Unknown"
    except:
        return "Unknown"

def get_connected_devices():
    print("Scanning network for device names...\n")

    # Ping full subnet to populate ARP table
    for i in range(1, 255):
        ip = f"192.168.0.{i}"
        subprocess.Popen(["ping", "-n", "1", "-w", "150", ip],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Wait a bit for ARP table to update
    time.sleep(2)

    # Get ARP table
    arp_output = subprocess.check_output("arp -a").decode()

    # Extract IP + MAC
    devices = re.findall(r"(\d+\.\d+\.\d+\.\d+)\s+([0-9a-fA-F:-]{17})", arp_output)

    print(f"{'IP Address':<18} {'MAC Address':<20} {'Device Name'}")
    print("-" * 60)

    for ip, mac in devices:
        hostname = get_hostname(ip)
        print(f"{ip:<18} {mac:<20} {hostname}")

get_connected_devices()

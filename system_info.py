# system_info.py

import platform
import socket
import subprocess

def get_ip():
    try:
        return socket.gethostbyname(socket.gethostname())
    except:
        return "N/A"

def get_battery():
    try:
        return subprocess.check_output(
            ["termux-battery-status"]
        ).decode()
    except:
        return "Battery info not available"

def get_system_info():
    return f"""
📱 System Information
--------------------
OS: {platform.system()}
Version: {platform.version()}
Machine: {platform.machine()}
IP Address: {get_ip()}
"""
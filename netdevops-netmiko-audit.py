import os
from netmiko import ConnectHandler

USERNAME = os.getenv("NET_USER", "ccnp")
PASSWORD = os.getenv("NET_PASSWORD", "<LAB_PASSWORD>")

HOSTS = ["10.1.1.21", "10.1.1.11", "10.1.1.12", "10.1.1.13"]
CMDS = ["sh ip int brief", "sh ip route", "sh ip arp"]

for host in HOSTS:
    device = {
        "device_type": "cisco_ios",
        "host": host,
        "username": USERNAME,
        "password": PASSWORD,
    }
    with ConnectHandler(**device) as net_connect:
        print(f"=== {net_connect.find_prompt()} ({host}) ===")
        for cmd in CMDS:
            print(net_connect.send_command(cmd))

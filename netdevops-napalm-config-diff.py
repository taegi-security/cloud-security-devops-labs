import os
from napalm import get_network_driver

USERNAME = os.getenv("NET_USER", "ccnp")
PASSWORD = os.getenv("NET_PASSWORD", "<LAB_PASSWORD>")
DEVICES = ["10.1.1.11", "10.1.1.12", "10.1.1.13"]
CONFIG_FILES = [
    ("netdevops-acl-loopback.cfg", "ACL / Loopback"),
    ("netdevops-ospf.cfg", "OSPF"),
]

driver = get_network_driver("ios")

for ip in DEVICES:
    sw = driver(ip, USERNAME, PASSWORD)
    sw.open()
    print(f"Accessing {ip}")
    for cfg_file, label in CONFIG_FILES:
        sw.load_merge_candidate(filename=cfg_file)
        diffs = sw.compare_config()
        if diffs:
            print(f"[{label}] Applying diff:\n{diffs}")
            sw.commit_config()
        else:
            print(f"[{label}] No change detected; discarding candidate.")
            sw.discard_config()
    sw.close()

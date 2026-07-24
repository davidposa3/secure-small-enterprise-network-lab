from datetime import datetime
from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException
from netmiko.exceptions import NetmikoTimeoutException


DEVICES = {
    "lab-sw-01": {
        "device_type": "cisco_ios",
        "host": "192.168.1.2",
    },
    "lab-ap-01": {
        "device_type": "cisco_ios",
        "host": "192.168.1.3",
    },
}


device_name = input("Device (lab-sw-01 or lab-ap-01): ").strip()

if device_name not in DEVICES:
    raise SystemExit("Unknown device.")

device = {
    **DEVICES[device_name],
    "username": input("SSH username: "),
    "password": getpass("SSH password: "),
}

backup_directory = Path(__file__).resolve().parent.parent / "backups"
backup_directory.mkdir(parents=True, exist_ok=True)
backup_directory.chmod(0o700)

timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup_file = backup_directory / (
    f"{device_name}-{timestamp}-running-config.cfg"
)


try:
    print(f"Collecting configuration from {device_name}...")

    with ConnectHandler(**device) as connection:
        running_config = connection.send_command(
            "show running-config",
            read_timeout=60,
        )

    backup_file.write_text(running_config, encoding="utf-8")
    backup_file.chmod(0o600)

    print(f"Private backup saved to: {backup_file}")

except NetmikoAuthenticationException:
    print("Authentication failed. Check the SSH username and password.")

except NetmikoTimeoutException:
    print("Connection timed out. Check the IP address and network access.")

from getpass import getpass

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


try:
    print(f"Connecting to {device_name}...")

    with ConnectHandler(**device) as connection:
        prompt = connection.find_prompt()
        version = connection.send_command(
            "show version | include Cisco IOS Software"
        )
        model = connection.send_command(
            "show version | include processor"
        )

    print(f"\nConnected successfully. Prompt: {prompt}")
    print(version)
    print(model)

except NetmikoAuthenticationException:
    print("Authentication failed. Check the SSH username and password.")

except NetmikoTimeoutException:
    print("Connection timed out. Check the IP address and network access.")

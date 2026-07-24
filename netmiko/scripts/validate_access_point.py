from getpass import getpass

from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException
from netmiko.exceptions import NetmikoTimeoutException


device = {
    "device_type": "cisco_ios",
    "host": "192.168.1.3",
    "username": input("SSH username: "),
    "password": getpass("SSH password: "),
}


try:
    print("Connecting to lab-ap-01...")

    with ConnectHandler(**device) as connection:
        interfaces = connection.send_command("show ip interface brief")
        ssids = connection.send_command(
            "show running-config | include ^dot11 ssid"
        )
        acl_99 = connection.send_command("show access-lists 99")

    normalized_acl = " ".join(acl_99.lower().split())

    checks = [
        (
            "BVI1 uses management IP 192.168.1.3",
            "BVI1" in interfaces and "192.168.1.3" in interfaces,
        ),
        (
            "VLAN10-WIFI is configured",
            "VLAN10-WIFI" in ssids,
        ),
        (
            "VLAN20-WIFI is configured",
            "VLAN20-WIFI" in ssids,
        ),
        (
            "2.4 GHz radio has VLAN 10 and VLAN 20 subinterfaces",
            all(
                interface in interfaces
                for interface in ["Dot11Radio0.10", "Dot11Radio0.20"]
            ),
        ),
        (
            "5 GHz radio has VLAN 10 and VLAN 20 subinterfaces",
            all(
                interface in interfaces
                for interface in ["Dot11Radio1.10", "Dot11Radio1.20"]
            ),
        ),
        (
            "Ethernet trunk has VLAN 10 and VLAN 20 subinterfaces",
            all(
                interface in interfaces
                for interface in [
                    "GigabitEthernet0.10",
                    "GigabitEthernet0.20",
                ]
            ),
        ),
        (
            "ACL 99 permits the management subnet",
            "192.168.1.0" in acl_99,
        ),
        (
            "ACL 99 permits VLAN 10",
            "192.168.10.0" in acl_99,
        ),
        (
            "ACL 99 ends with a deny-any rule",
            "deny any" in normalized_acl,
        ),
    ]

    passed = 0

    print("\nValidation results:")

    for description, result in checks:
        status = "PASS" if result else "FAIL"
        print(f"[{status}] {description}")

        if result:
            passed += 1

    print(f"\nSummary: {passed}/{len(checks)} checks passed.")

    if passed != len(checks):
        raise SystemExit(1)

except NetmikoAuthenticationException:
    print("Authentication failed. Check the SSH username and password.")
    raise SystemExit(1)

except NetmikoTimeoutException:
    print("Connection timed out. Check the IP address and network access.")
    raise SystemExit(1)

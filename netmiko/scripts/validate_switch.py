from getpass import getpass

from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException
from netmiko.exceptions import NetmikoTimeoutException


device = {
    "device_type": "cisco_ios",
    "host": "192.168.1.2",
    "username": input("SSH username: "),
    "password": getpass("SSH password: "),
}


try:
    print("Connecting to lab-sw-01...")

    with ConnectHandler(**device) as connection:
        vlan_10 = connection.send_command("show vlan id 10")
        vlan_20 = connection.send_command("show vlan id 20")
        trunks = connection.send_command("show interfaces trunk")
        acl_99 = connection.send_command("show access-lists 99")

    normalized_acl = " ".join(acl_99.lower().split())

    checks = [
        (
            "VLAN 10 contains ports Gi0/2, Gi0/3 and Gi0/4",
            all(port in vlan_10 for port in ["Gi0/2", "Gi0/3", "Gi0/4"]),
        ),
        (
            "VLAN 20 contains ports Gi0/5, Gi0/6 and Gi0/7",
            all(port in vlan_20 for port in ["Gi0/5", "Gi0/6", "Gi0/7"]),
        ),
        (
            "Gi0/1 and Gi0/8 are operational trunk ports",
            all(port in trunks for port in ["Gi0/1", "Gi0/8"]),
        ),
        (
            "Trunks carry VLANs 1, 10 and 20",
            "1,10,20" in trunks,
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

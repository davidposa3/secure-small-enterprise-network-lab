# Security Policy

## Device management

- The switch and access point use local administrator accounts.
- SSH version 2 is enabled on both devices.
- The switch accepts only SSH connections on its VTY lines.
- ACL 99 controls remote management access.
- Management access is permitted from `192.168.1.0/24`.
- Management access is permitted from `192.168.10.0/24`.
- Management access from VLAN 20 is denied.
- Telnet is not used for switch management.

## Network segmentation

- VLAN 1 is used for router, switch and access point management.
- VLAN 10 is used for trusted corporate clients.
- VLAN 20 is used for restricted clients.
- VLAN 10 and VLAN 20 are separated at Layer 2.
- The router provides the gateway and routing functions for all three VLANs.
- Only VLANs 1, 10 and 20 are allowed on the switch trunk links.

## Switch protection

- Access ports are assigned to their required VLAN.
- PortFast and BPDU Guard are enabled on the protected VLAN 10 access port.
- Port security is enabled on the protected VLAN 10 access port.
- Unused switch ports remain outside the active client VLAN assignments.

## Wireless security

- `VLAN10-WIFI` is mapped to VLAN 10.
- `VLAN20-WIFI` is mapped to VLAN 20.
- Both wireless networks use WPA2 with AES-CCMP encryption.
- Wireless keys are removed from the public configuration files.

## Router policy

- Router screenshots document the configured VLANs, DHCP service, routing table, NAT status and firewall rules.
- VLAN 20 is configured to be denied access to VLAN 10.
- VLAN 20 is configured to be denied access to VLAN 1.
- NAT is enabled on the WAN interface.
- Not every router-dependent traffic flow has been independently tested.

## Validation

- Successful SSH access from VLAN 10 is documented in `wireshark/ssh-allowed/`.
- Blocked SSH access from VLAN 20 is documented in `wireshark/ssh-denied/`.
- DHCP address assignment is documented in `wireshark/dhcp/`.
- DNS resolution from VLAN 10 is documented in `wireshark/dns/`.
- Router rules are documented in `configs/evidence/router/`.
- Switch and access point state is validated through Netmiko reports.

## Sensitive information

- Passwords, password hashes and wireless keys are removed from public configurations.
- Netmiko requests credentials interactively and does not store them in scripts.
- Private configuration backups are excluded through `.gitignore`.
- Public Wireshark evidence contains screenshots instead of original packet capture files.
- Device and client identifiers are redacted where required.

## Known limitation

The access point currently uses `transport input all` on its VTY lines. ACL 99 restricts the permitted source networks, but changing the transport configuration to SSH-only remains a recommended improvement.

# Implementation Plan

The network was implemented in stages so that each component could be verified before continuing.

## Stage 1 - VLAN configuration

- Create VLAN 10 and VLAN 20.
- Assign Gi0/2 to Gi0/4 to VLAN 10.
- Assign Gi0/5 to Gi0/7 to VLAN 20.
- Configure Gi0/1 as a trunk toward the router.
- Configure Gi0/8 as a trunk toward the access point.
- Allow VLANs 1, 10 and 20 on both trunks.

## Stage 2 - IP addressing and routing

- Configure the router gateways for VLANs 1, 10 and 20.
- Configure the switch management address as `192.168.1.2`.
- Configure the access point management address as `192.168.1.3`.
- Configure DHCP services for the client VLANs.
- Configure the WAN connection and default route.
- Enable NAT on the WAN interface.

## Stage 3 - Wireless connectivity

- Create `VLAN10-WIFI`.
- Map `VLAN10-WIFI` to VLAN 10.
- Create `VLAN20-WIFI`.
- Map `VLAN20-WIFI` to VLAN 20.
- Enable WPA2 with AES encryption on both wireless networks.
- Carry the wireless VLANs through the access point trunk.

## Stage 4 - Management security

- Enable SSH version 2 on the switch and access point.
- Configure local administrator accounts.
- Apply ACL 99 to the VTY lines.
- Permit management access from VLAN 1 and VLAN 10.
- Deny management access from VLAN 20.
- Remove credentials and wireless keys from public configurations.

## Stage 5 - Evidence collection

- Collect VLAN, trunk, interface and MAC table outputs from the switch.
- Collect interface, SSID and connected-client information from the access point.
- Capture router evidence for VLANs, DHCP, routing, NAT, WAN and firewall rules.
- Create the logical topology and traffic-flow diagrams.
- Document verified results and known limitations.

## Stage 6 - Wireshark analysis

- Capture ARP resolution for the VLAN 10 gateway.
- Capture the DHCP address assignment process.
- Capture external DNS resolution.
- Document successful SSH access from VLAN 10.
- Document blocked SSH access from VLAN 20.
- Publish screenshots and short analyses instead of original packet captures.

## Stage 7 - Netmiko automation

- Test SSH connectivity to the switch and access point.
- Collect device information using read-only commands.
- Create private configuration backups.
- Validate the switch VLANs, trunks and management settings.
- Validate the access point SSIDs, VLAN mappings and management settings.
- Store validation results in text reports.
- Keep private backups excluded from Git.

## Validation summary

- Switch validation completed with 7 of 7 checks passing.
- Access point validation completed with 9 of 9 checks passing.
- SSH from VLAN 10 was successfully observed.
- SSH from VLAN 20 was blocked.
- DHCP and DNS operation were observed from a VLAN 10 client.
- Some router-dependent traffic flows remain outside the completed test set.

## Out of scope

- Ansible automation;
- NetBox deployment;
- automatic configuration changes;
- intrusive testing against production systems.

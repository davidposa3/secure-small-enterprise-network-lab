# Secure Small Enterprise Network Lab

## Overview

- This project documents the design, implementation, security, testing, and automation of a small enterprise network built with physical Cisco equipment.
- The lab focuses on network segmentation, secure management access, wireless connectivity, traffic analysis, evidence collection, and read-only automation.
- The network was implemented and tested on real hardware rather than in a simulator.

## Network Devices

- lab-rtr-01 is a Cisco RV260W router.
- lab-sw-01 is a Cisco WS-C2960CG-8TC-L switch running IOS 12.2.
- lab-ap-01 is a Cisco AIR-CAP1702I-E-K9 access point operating in autonomous mode and running IOS 15.3.
- Consistent project names are used even where the configured device hostname is different.

## Network Topology

- The observed WAN configuration is 10.200.50.20/24 with gateway 10.200.50.1.
- The upstream WAN assignment has not been independently verified.
- VLAN 1 uses 192.168.1.0/24 for device management.
- The router management address is 192.168.1.1.
- The switch management address is 192.168.1.2.
- The access point management address is 192.168.1.3.
- VLAN 10 uses 192.168.10.0/24 for corporate clients.
- VLAN 20 uses 192.168.20.0/24 for guest clients.
- Switch port 1 is a trunk toward the router.
- Switch ports 2 through 4 are assigned to VLAN 10.
- Switch ports 5 through 7 are assigned to VLAN 20.
- Switch port 8 is a trunk toward the access point.
- VLAN10-WIFI provides wireless access to VLAN 10.
- VLAN20-WIFI provides wireless access to VLAN 20.

## Implemented Technologies

- IPv4 addressing and subnetting
- IEEE 802.1Q VLAN tagging
- Access and trunk switch ports
- Inter-VLAN routing
- DHCP
- NAT
- Firewall access rules
- SSH version 2
- Standard management ACLs
- WPA2 wireless networks
- Wireshark packet analysis
- Python network automation
- Netmiko SSH automation

## Security Controls

- SSH is used for remote management of the switch and access point.
- ACL 99 permits SSH management access from VLAN 1 and VLAN 10.
- ACL 99 denies SSH management access from VLAN 20 and other unauthorized networks.
- PortFast, BPDU Guard, and port security are enabled on the protected switch access port documented in the configuration.
- Passwords and wireless keys are not stored in the public repository.
- Published configurations are sanitized.
- Original packet captures and configuration backups remain private.
- Screenshots selected for publication must not expose passwords, MAC addresses, serial numbers, or personal hostnames.

## Testing and Evidence

- Switch CLI evidence documents VLANs, trunks, interfaces, MAC learning, spanning tree, port security, CDP, ACL 99, and SSH access.
- Access point evidence documents interfaces, SSIDs, VLAN mappings, management addressing, connected clients, and SSH access.
- Router screenshots document WAN settings, VLAN settings, DHCP bindings, routing, NAT, and firewall rules.
- Client testing confirms successful SSH management from VLAN 10.
- Client testing confirms denied SSH management attempts from VLAN 20.
- Wireshark analysis documents ARP resolution, DHCP address assignment, DNS resolution, successful SSH, and denied SSH attempts.
- Logical topology and traffic-flow diagrams explain device connections and validated security behavior.

## Wireshark Analysis

- ARP analysis shows the VLAN 10 client resolving the MAC address of its default gateway.
- DHCP analysis shows the address-assignment process for a VLAN 10 client.
- DNS analysis shows a successful query and response for an external domain.
- SSH allowed analysis shows a successful connection from VLAN 10 to the switch.
- SSH denied analysis shows repeated TCP SYN packets from VLAN 20 without a completed SSH connection.
- Original packet captures remain private because they contain link-layer identifiers and capture metadata.
- Public evidence contains only sanitized screenshots and short analysis files.

## Netmiko Automation

- Netmiko connects to the switch and access point through SSH.
- Device credentials are requested interactively and are never stored in the scripts.
- The facts script collects sanitized model and software information.
- The backup script creates private running-configuration backups.
- The switch validation script checks VLAN assignments, trunk ports, allowed VLANs, and ACL 99.
- The access point validation script checks the management IP, SSIDs, VLAN subinterfaces, and ACL 99.
- Validation reports contain public PASS and FAIL results.
- The automation is intentionally read-only and never enters configuration mode.

## Repository Structure

- docs contains the network design, addressing, implementation, and security documentation.
- diagrams contains the logical topology and traffic-flow diagrams.
- configs contains sanitized device configurations.
- configs/evidence contains CLI output and router screenshots.
- wireshark contains packet-analysis notes, filters, and sanitized screenshots.
- netmiko contains Python scripts, documentation, and validation reports.
- netmiko/backups contains private files and is excluded from Git.
- requirements.txt defines the required Python packages.

## Running the Netmiko Scripts

- Create the virtual environment with python3 -m venv venv.
- Activate the virtual environment with source venv/bin/activate.
- Install the dependencies with python -m pip install -r requirements.txt.
- Run device facts with python netmiko/scripts/collect_device_facts.py.
- Run private backups with python netmiko/scripts/backup_configurations.py.
- Run switch validation with python netmiko/scripts/validate_switch.py.
- Run access point validation with python netmiko/scripts/validate_access_point.py.

## Results

- VLAN 10 and VLAN 20 are configured for wired and wireless access.
- DHCP address assignment on VLAN 10 was successfully captured.
- DNS resolution and internet connectivity were observed from VLAN 10.
- SSH management from VLAN 10 was successfully established.
- SSH management attempts from VLAN 20 were denied.
- Netmiko successfully connected to both Cisco IOS devices.
- The switch validation completed with 7 of 7 checks passing.
- The access point validation completed with 9 of 9 checks passing.
- Private configuration backups were created with restricted file permissions.

## Limitations

- The lab uses legacy Cisco equipment and software.
- Paramiko 3.5.1 is required for compatibility with the legacy SSH implementation.
- This legacy compatibility should not be used as a production security standard.
- Router automation is not included.
- Router configuration is documented through sanitized GUI evidence rather than a CLI configuration export.
- Netmiko automation is limited to read-only collection, backup, and validation.
- Some firewall rules are documented from the router configuration but were not tested from every source and destination network.
- NetBox was not implemented because it was outside the scope of this three-device lab.

## Future Improvements

- Add more end-to-end client connectivity tests.
- Add a sanitized router configuration export if the platform provides one.
- Add configuration drift detection.
- Replace legacy hardware with devices supporting modern SSH algorithms.
- Introduce controlled configuration automation only after additional validation and rollback testing.

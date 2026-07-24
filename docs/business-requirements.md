# Business Requirements

## Project purpose

This project represents a secure small enterprise network built with real networking equipment.

The main goals are to separate trusted and restricted clients, provide wired and wireless connectivity, protect device management access and document the network with real evidence.

## Equipment

The lab contains:

- one Cisco RV260W router;
- one Cisco Catalyst 2960CG switch;
- one Cisco autonomous access point;
- wired and wireless clients.

The devices are identified in the project as:

- `lab-rtr-01`;
- `lab-sw-01`;
- `lab-ap-01`.

## Network segmentation

The network uses three VLANs:

- VLAN 1 for device management;
- VLAN 10 for trusted corporate clients;
- VLAN 20 for restricted clients.

Each VLAN uses a separate IPv4 subnet and its own default gateway.

## Wired connectivity

The switch port assignment is:

- Gi0/1 is the trunk toward the router;
- Gi0/2 to Gi0/4 are access ports for VLAN 10;
- Gi0/5 to Gi0/7 are access ports for VLAN 20;
- Gi0/8 is the trunk toward the access point.

The trunk links carry VLANs 1, 10 and 20.

## Wireless connectivity

The access point provides two wireless networks:

- `VLAN10-WIFI` for VLAN 10;
- `VLAN20-WIFI` for VLAN 20.

Both wireless networks use WPA2 with AES encryption.

## IP addressing

The router provides the following gateways:

- VLAN 1: `192.168.1.1/24`;
- VLAN 10: `192.168.10.1/24`;
- VLAN 20: `192.168.20.1/24`.

The switch uses `192.168.1.2`.

The access point uses `192.168.1.3`.

The WAN interface uses `10.200.50.20/24` with gateway `10.200.50.1`.

## Management access

- The switch and access point must support SSH management.
- Management access must be allowed from VLAN 1.
- Management access must be allowed from VLAN 10.
- Management access from VLAN 20 must be denied.
- Public files must not contain passwords, wireless keys or unsanitized configurations.

## Testing and evidence

The project must include:

- sanitized device configurations;
- switch and access point command outputs;
- router GUI evidence;
- logical and traffic-flow diagrams;
- DHCP, DNS, ARP and SSH evidence;
- Netmiko validation reports;
- clear documentation of known limitations.

## Automation

Netmiko is used for read-only network automation.

The scripts collect device information, create private configuration backups and validate the operational state.

Netmiko does not make configuration changes to the devices.

## Project scope

Ansible and NetBox are not part of the current implementation.

Original packet capture files are retained privately. Public Wireshark evidence is provided through screenshots and short analysis files.

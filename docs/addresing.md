# Addressing Plan

The lab uses three IPv4 networks:

- VLAN 1 uses the 192.168.1.0/24 network and is currently used for device management.
- The router address in VLAN 1 is 192.168.1.1.
- The switch management address is 192.168.1.2.
- The access point management address is 192.168.1.3.

- VLAN 10 uses the 192.168.10.0/24 network.
- Its default gateway is 192.168.10.1.
- Clients connected to switch ports Gi0/2 to Gi0/4 or to VLAN10-WIFI receive addresses from this network.

- VLAN 20 uses the 192.168.20.0/24 network.
- Its default gateway is 192.168.20.1.
- Clients connected to switch ports Gi0/5 to Gi0/7 or to VLAN20-WIFI receive addresses from this network.

- The router provides the default gateway for all three networks and handles communication between them

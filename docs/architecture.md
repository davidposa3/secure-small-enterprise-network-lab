The lab uses a router-on-a-stick design.

The router handles inter-VLAN routing and provides the default gateway for each network.

The Cisco Catalyst 2960CG switch handles VLAN segmentation. Port Gi0/1 is used as the trunk toward the router, while Gi0/8 is used as the trunk toward the access point.

Ports Gi0/2 to Gi0/4 are assigned to VLAN 10, and ports Gi0/5 to Gi0/7 are assigned to VLAN 20.

The access point provides two wireless networks. VLAN10-WIFI is mapped to VLAN 10, while VLAN20-WIFI is mapped to VLAN 20.

VLAN 1 is currently used for device management. The switch uses 192.168.1.2, and the access point uses 192.168.1.3.

SSH access to the switch and access point is allowed from VLAN 1 and VLAN 10. Clients from VLAN 20 are not allowed to manage the network devices.

The physical and logical connections are shown separately in the diagrams folder.

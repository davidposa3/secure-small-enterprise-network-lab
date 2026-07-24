# Wireshark Analysis

This section documents packet captures taken from the lab network.

## Captures

- ARP request and reply between a VLAN 10 client and its gateway.
- DHCP address assignment on VLAN 10.
- DNS query and response for example.com.
- Successful SSH connection from VLAN 10 to the switch.
- Denied SSH connection from VLAN 20 to the switch.

## Observations

- The VLAN 10 client successfully resolved its gateway.
- The DHCP Discover, Offer, Request, and ACK messages were observed.
- External DNS resolution worked successfully.
- The VLAN 10 SSH connection completed the TCP and SSH negotiation.
- The VLAN 20 client sent repeated SYN packets but received no response.
- The denied capture does not identify whether the router firewall or switch ACL blocked the connection.

## Privacy

- Original packet captures are stored privately.
- Raw captures are not published because they contain MAC addresses and metadata.
- Only sanitized screenshots and short analysis files are included.
- No passwords or credentials are published.

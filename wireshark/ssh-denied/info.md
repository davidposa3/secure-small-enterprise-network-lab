The VLAN 20 client at 192.168.20.137 attempted to establish an SSH connection to the switch at 192.168.1.2.

The capture shows the initial TCP SYN followed by multiple retransmissions. No SYN-ACK response or SSH negotiation was observed, and the connection timed out.

This confirms that SSH access from VLAN 20 to the switch is denied end to end. The client-side capture does not independently identify whether the router firewall or the switch ACL enforced the denial.

The original capture is retained privately because it contains link-layer identifiers and capture metadata.

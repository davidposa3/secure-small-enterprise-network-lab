# Netmiko Automation

This directory contains read-only Python automation for the Cisco devices used in the lab.

The scripts connect to the devices through SSH and collect operational information without entering configuration mode.

## Scripts

- `collect_device_facts.py` connects to the switch or access point and displays a sanitized device summary.
- `backup_configurations.py` collects the running configuration and stores it in a private local directory.
- `validate_switch.py` verifies VLAN assignments, trunk ports, allowed VLANs, and management ACL 99.
- `validate_access_point.py` verifies the management IP, wireless SSIDs, VLAN subinterfaces, and management ACL 99.

## Usage

Activate the Python virtual environment:

source venv/bin/activate


Install the required packages:

python -m pip install -r requirements.txt


Run a script from the repository root:

python netmiko/scripts/collect_device_facts.py


Security
SSH passwords are requested interactively and are never stored in the scripts.
Raw configuration backups are stored under netmiko/backups/.
The backup directory is excluded from Git.
Published configurations must be sanitized separately.
The scripts use read-only show commands.
Paramiko 3.5.1 is used only for compatibility with the legacy SSH implementation in this isolated lab.

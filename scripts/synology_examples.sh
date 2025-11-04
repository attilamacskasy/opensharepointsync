#!/usr/bin/env bash
# Examples for Synology shared folder creation (SSH mode)
# NOTE: Adjust paths, volume and permissions to your environment.

# List existing shared folders:
synoshare --enum all

# Create a shared folder named 'HR__Shared_Documents' at /volume1/sharepoint/HR__Shared_Documents:
# (Many Synology models create shared folders at /volume1/<shareName> and mount them; adjust if needed.)
# The tool will handle this via 'synoshare', permissions via 'synoacltool', chown/chmod as required.

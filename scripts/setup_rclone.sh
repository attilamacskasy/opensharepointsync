#!/usr/bin/env bash
set -euo pipefail

REMOTE_NAME="${1:-sharepoint}"

echo ">>> Creating rclone remote '$REMOTE_NAME' (onedrive / M365 business)"
echo ">>> This script is a placeholder. Configure interactively:"
echo
echo "    rclone config"
echo "      -> New remote: $REMOTE_NAME"
echo "      -> Storage: onedrive"
echo "      -> Microsoft 365 for business"
echo "      -> Device code flow"
echo
echo ">>> Validate:"
echo "    rclone lsd ${REMOTE_NAME}:"

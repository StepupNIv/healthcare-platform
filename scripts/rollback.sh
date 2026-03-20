#!/bin/bash
set -e

APP_DIR="/opt/healthcare-app"
BACKUP_DIR="/opt/healthcare-app-backups"

LATEST_BACKUP=$(ls -1t "$BACKUP_DIR"/healthcare-app-*.tar.gz | head -1)

if [ -z "$LATEST_BACKUP" ]; then
  echo "No backup found"
  exit 1
fi

sudo systemctl stop healthcare-app
sudo rm -rf "$APP_DIR"
sudo tar -xzf "$LATEST_BACKUP" -C /opt
sudo chown -R healthapp:healthapp "$APP_DIR"
sudo systemctl start healthcare-app

sleep 3
curl -fsS http://127.0.0.1/health
curl -fsS http://127.0.0.1/ready

echo
echo "Rollback successful"

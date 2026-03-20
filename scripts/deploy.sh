#!/bin/bash
set -e

APP_DIR="/opt/healthcare-app"
BACKUP_DIR="/opt/healthcare-app-backups"
TS=$(date +%F-%H%M%S)

sudo mkdir -p "$BACKUP_DIR"

if [ -d "$APP_DIR" ]; then
  sudo tar -czf "$BACKUP_DIR/healthcare-app-$TS.tar.gz" -C /opt healthcare-app
fi

sudo rsync -av --delete ~/healthcare-platform/ "$APP_DIR/"
sudo chown -R healthapp:healthapp "$APP_DIR"
sudo -u healthapp "$APP_DIR/venv/bin/python" -m pip install -r "$APP_DIR/requirements.txt"
sudo systemctl restart healthcare-app

sleep 3
curl -fsS http://127.0.0.1/health
curl -fsS http://127.0.0.1/ready

echo
echo "Deployment successful"

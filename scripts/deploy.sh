#!/bin/bash
set -e

SRC_DIR="${1:-/tmp/healthcare-platform}"
APP_DIR="/opt/healthcare-app"
BACKUP_DIR="/opt/healthcare-app-backups"
TS=$(date +%F-%H%M%S)

echo "Starting deployment..."
sudo mkdir -p "$BACKUP_DIR"

if [ -d "$APP_DIR" ]; then
  echo "Taking backup..."
  sudo tar -czf "$BACKUP_DIR/healthcare-app-$TS.tar.gz" -C /opt healthcare-app
fi

echo "Syncing files from $SRC_DIR to $APP_DIR ..."
sudo rsync -av --delete \
  --exclude '.git' \
  --exclude 'venv' \
  --exclude '__pycache__' \
  --exclude '.env' \
  --exclude '.env.prod' \
  --exclude '.env.qa' \
  --exclude '.env.dev' \
  "$SRC_DIR"/ "$APP_DIR"/
echo "Fixing ownership..."
sudo chown -R healthapp:healthapp "$APP_DIR"

echo "Installing dependencies..."
sudo -u healthapp "$APP_DIR/venv/bin/python" -m pip install -r "$APP_DIR/requirements.txt"

echo "Restarting application..."
sudo systemctl restart healthcare-app

echo "Waiting for app..."
sleep 5

echo "Running health checks..."
curl -fsS http://127.0.0.1/health
echo
curl -fsS http://127.0.0.1/ready
echo

echo "Deployment successful."

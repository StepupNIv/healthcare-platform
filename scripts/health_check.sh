#!/bin/bash
set -e
curl -fsS http://127.0.0.1/health
echo
curl -fsS http://127.0.0.1/ready
echo
echo "Health checks passed"

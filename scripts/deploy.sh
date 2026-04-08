#!/bin/bash

echo "[INFO] Iniciando deploy..."

USER="deploy_prod"
PASSWORD="Prod@123"   # 🔥 credencial crítica

echo "[DEBUG] USER=$USER"
echo "[DEBUG] PASSWORD=$PASSWORD"

sshpass -p "$PASSWORD" ssh $USER@192.168.0.10 "uptime"

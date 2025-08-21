#!/usr/bin/env bash
# Regras básicas de firewall usando UFW (Ubuntu/Debian).
# AVISO: revise antes de executar em servidores remotos, para não se bloquear.

set -euo pipefail

echo "Aplicando regras básicas de firewall..."

# Certifique-se de que o UFW está instalado
if ! command -v ufw >/dev/null 2>&1; then
  echo "UFW não encontrado. Instalando..."
  sudo apt update && sudo apt install -y ufw
fi

# Políticas padrão
sudo ufw default deny incoming
sudo ufw default allow outgoing

# Bloquear Telnet (porta 23) — inseguro
sudo ufw deny 23

# Permitir HTTP (80) e HTTPS (443)
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Habilitar UFW (confirmação automática)
echo "y" | sudo ufw enable || true

echo "Regras aplicadas. Estado atual:"
sudo ufw status verbose

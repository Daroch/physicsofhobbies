#!/usr/bin/env bash
# Instala o actualiza el informe mensual de GSC en el Oracle. Se lanza desde la
# raíz del repo en el portátil, con el túnel WireGuard levantado:
#
#     bash scripts/servidor/instalar-informe-gsc.sh
#
# Copia los dos scripts y las units, crea el venv la primera vez y deja el JSON
# de la service account en /etc/informe-gsc/gsc.json (root, 600). Lo lee de la
# ruta GSC_SERVICE_ACCOUNT_JSON del .env local; el contenido no pasa por la
# terminal. Volver a lanzarlo actualiza los scripts sin tocar nada más.
set -euo pipefail
HOST=oracle-altair
cd "$(git rev-parse --show-toplevel)"

JSON=$(grep -m1 '^GSC_SERVICE_ACCOUNT_JSON=' .env | cut -d= -f2- | sed "s/^['\"]//; s/['\"]$//")
JSON=${JSON/#\~/$HOME}
[ -f "$JSON" ] || { echo "No encuentro el JSON de la service account: $JSON" >&2; exit 1; }

TMP=$(ssh "$HOST" 'mktemp -d')
trap 'ssh "$HOST" "rm -rf $TMP"' EXIT
scp -q scripts/gsc_pull.py scripts/informe_mensual.py scripts/requirements.txt \
    scripts/servidor/informe-gsc.service scripts/servidor/informe-gsc.timer "$HOST:$TMP/"
scp -q "$JSON" "$HOST:$TMP/gsc.json"

ssh "$HOST" "TMP=$TMP bash -s" <<'REMOTO'
set -euo pipefail
sudo install -d -m 755 /opt/informe-gsc/scripts
sudo install -m 644 "$TMP/gsc_pull.py" "$TMP/informe_mensual.py" /opt/informe-gsc/scripts/
if [ ! -x /opt/informe-gsc/venv/bin/python ]; then
  sudo python3 -m venv /opt/informe-gsc/venv
fi
sudo /opt/informe-gsc/venv/bin/pip install -q -r "$TMP/requirements.txt"
sudo install -d -m 700 /etc/informe-gsc
sudo install -m 600 -o root -g root "$TMP/gsc.json" /etc/informe-gsc/gsc.json
sudo install -m 644 "$TMP/informe-gsc.service" "$TMP/informe-gsc.timer" /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now informe-gsc.timer
systemctl list-timers informe-gsc.timer --no-pager
REMOTO

echo
echo "Para probarlo ya (manda el resumen por Telegram):"
echo "    ssh $HOST 'sudo systemctl start informe-gsc && sudo journalctl -u informe-gsc -n 20 --no-pager'"

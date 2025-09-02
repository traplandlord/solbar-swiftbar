#!/bin/bash
set -e
PLUG_DIR="${HOME}/SwiftBarPlugins"
mkdir -p "${PLUG_DIR}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cp "${SCRIPT_DIR}/solbar.1m.py" "${PLUG_DIR}/solbar.1m.py"
chmod +x "${PLUG_DIR}/solbar.1m.py"
open -a "SwiftBar" || true
osascript -e 'display notification "Set SwiftBar → Preferences → Plugins Directory → ~/SwiftBarPlugins" with title "SOLbar installed"' || true
echo "Installed to ${PLUG_DIR}. Open SwiftBar and point it to this folder."

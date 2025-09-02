#!/usr/bin/env bash
set -e
GH_USER="traplordvee626"
GH_REPO="solbar-swiftbar"
RAW="https://raw.githubusercontent.com/${GH_USER}/${GH_REPO}/main"
PLUGIN_FILE="solbar.1m.py"
PLUG_DIR="${HOME}/SwiftBarPlugins"
mkdir -p "${PLUG_DIR}"
if ! command -v swiftbar >/dev/null 2>&1 && ! pgrep -f "SwiftBar.app" >/dev/null 2>&1; then
  if command -v brew >/dev/null 2>&1; then
    echo "Installing SwiftBar via Homebrew..."
    brew install --cask swiftbar
  else
    echo "SwiftBar not found and Homebrew is not installed."
    echo "Install SwiftBar from https://swiftbar.app then re-run this installer."
  fi
fi
echo "Downloading plugin to ${PLUG_DIR}/${PLUGIN_FILE} ..."
curl -fsSL "${RAW}/${PLUGIN_FILE}" -o "${PLUG_DIR}/${PLUGIN_FILE}"
chmod +x "${PLUG_DIR}/${PLUGIN_FILE}"
echo "Done! In SwiftBar → Preferences → set Plugins Directory to: ${PLUG_DIR}"
echo "If SwiftBar is running, select 'Refresh All' from its menu."

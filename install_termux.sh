#!/data/data/com.termux/files/usr/bin/bash
# ELM369 Termux FileForge v0.1.0 - simple installer
# Additive only. Does not modify existing baselines.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${HOME}/fileforge"
BIN_DIR="${HOME}/bin"

echo "[FileForge] Installing to ${TARGET_DIR}"
mkdir -p "${TARGET_DIR}"
cp -r "${SCRIPT_DIR}/"* "${TARGET_DIR}/"

mkdir -p "${BIN_DIR}"
cat > "${BIN_DIR}/fileforge" << EOF
#!/data/data/com.termux/files/usr/bin/bash
exec python3 "${TARGET_DIR}/fileforge.py" "\$@"
EOF
chmod +x "${BIN_DIR}/fileforge"

# Ensure ~/bin is on PATH (Termux often already has this)
if ! echo "$PATH" | grep -q "${BIN_DIR}"; then
  echo "export PATH=\"${BIN_DIR}:\$PATH\"" >> "${HOME}/.bashrc"
  echo "[FileForge] Added ${BIN_DIR} to PATH in ~/.bashrc (restart shell or source it)"
fi

echo "[FileForge] Done. Try: fileforge status"
echo "[FileForge] Workspace defaults to current directory."

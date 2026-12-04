#!/usr/bin/env bash
set -e

VENV_DIR=".venv"

# Ensure python3-venv is installed on Ubuntu 24.04
if ! dpkg -s python3-venv >/dev/null 2>&1; then
    echo "Installing python3-venv..."
    sudo apt-get update && sudo apt-get install -y python3-venv
fi

# Create and activate the virtual environment
python3 -m venv "$VENV_DIR"
source "$VENV_DIR/bin/activate"

# Upgrade pip and install numpy (includes numpy.linalg)
pip install --upgrade pip
pip install numpy

echo "Setup complete. Your virtual environment '$VENV_DIR' is active."

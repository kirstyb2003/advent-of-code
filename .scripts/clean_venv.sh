#!/bin/bash

# Remove existing venv and create a new one
if [ -d "venv" ]; then
    echo "Removing existing virtual environment..."
    rm -rf venv
    echo "Existing virtual environment removed."
fi

echo "Creating a new virtual environment..."
python3 -m venv venv
echo "New virtual environment created."

echo "Activating the virtual environment and installing dependencies..."
. venv/bin/activate

pip install --upgrade uv

uv pip install -e .

echo "Dependencies installed."

echo "Setup complete. To activate the virtual environment, run 'source venv/bin/activate'."

#!/data/data/com.termux/files/usr/bin/bash

echo "Installing matrix-ui..."

# Ensure python is installed
if ! command -v python &> /dev/null; then
    echo "Python not found. Installing python..."
    pkg update -y && pkg install python -y
fi

# Download the script directly into Termux's PATH
curl -sL "https://githubusercontent.com" -o "$PREFIX/bin/matrix-ui"

# Make it executable as a global command
chmod +x "$PREFIX/bin/matrix-ui"

echo "✅ Done! Type 'matrix-ui' anywhere in Termux to launch."

#!/bin/bash

echo "🚀 Installing Autodev..."

# Copy current script again (recreate entry point)
cat << 'EOF' > autodev
#!/bin/bash
python3 ~/autodev/engine/main.py "$@"
EOF

# Move to global bin
sudo cp autodev /usr/local/bin/autodev
sudo chmod +x /usr/local/bin/autodev

echo "✅ Autodev installed successfully!"
echo "👉 Try: autodev \"install git\""

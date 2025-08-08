#!/bin/bash

# MCP Server with Scientific Calculator - Installation Script

echo "🧮 Installing MCP Server with Scientific Calculator..."
echo "=================================================="

# Check if Python 3.13+ is available
python_version=$(python3 --version 2>&1 | grep -oE '[0-9]+\.[0-9]+' | head -1)
required_version="3.13"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Error: Python 3.13 or higher is required. Found: $python_version"
    echo "Please upgrade Python and try again."
    exit 1
fi

echo "✅ Python version check passed: $python_version"

# Check if uv is available
if command -v uv &> /dev/null; then
    echo "📦 Using uv for dependency management..."
    
    # Install dependencies using uv
    echo "Installing dependencies..."
    uv sync
    
    echo "✅ Dependencies installed successfully!"
    
elif command -v pip &> /dev/null; then
    echo "📦 Using pip for dependency management..."
    
    # Create virtual environment if it doesn't exist
    if [ ! -d ".venv" ]; then
        echo "Creating virtual environment..."
        python3 -m venv .venv
    fi
    
    # Activate virtual environment
    source .venv/bin/activate
    
    # Install dependencies
    echo "Installing dependencies..."
    pip install -r requirements.txt
    
    echo "✅ Dependencies installed successfully!"
    
else
    echo "❌ Error: Neither uv nor pip is available."
    echo "Please install uv (recommended) or pip and try again."
    exit 1
fi

echo ""
echo "🎉 Installation completed successfully!"
echo ""
echo "📋 Next steps:"
echo "1. Set up your environment variables in a .env file:"
echo "   TAVILY_API_KEY=your_tavily_api_key_here"
echo ""
echo "2. Run the server:"
echo "   python3 server.py"
echo ""
echo "3. Run tests:"
echo "   python3 test_calculator_standalone.py"
echo ""
echo "4. Try the demo:"
echo "   python3 calculator_demo.py"
echo ""
echo "💡 For development, install dev dependencies:"
echo "   pip install -r requirements-dev.txt"
echo "" 
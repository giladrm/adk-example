#!/bin/bash
# Quick setup script for ADK Python testing using uv

set -e

echo "🚀 Setting up ADK Python environment with uv..."
echo ""

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "❌ uv is not installed"
    echo "   Install it with: curl -LsSf https://astral.sh/uv/install.sh | sh"
    echo "   Or with brew: brew install uv"
    exit 1
fi

echo "✅ uv is installed: $(uv --version)"
echo ""

# Create or check venv
if [ ! -d "adk" ]; then
    echo "📦 Creating virtual environment with uv..."
    uv venv adk
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment 'adk' exists"
fi

# Activate venv
echo "📦 Activating virtual environment..."
source adk/bin/activate

# Install requirements with uv
echo "📥 Installing requirements with uv (fast!)..."
uv pip install -r adk_requirements.txt

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found"
    echo "   Creating from template..."
    cp env.example .env
    echo "   ✅ Created .env file"
    echo "   ⚠️  IMPORTANT: Edit .env and add your OpenAI API key!"
    echo ""
    echo "   Run: nano .env"
    echo "   Or: code .env"
    echo ""
else
    echo "✅ .env file exists"
fi

# Check if API key is set
if grep -q "your-openai-api-key-here" .env 2>/dev/null; then
    echo "⚠️  Warning: .env still contains placeholder API key"
    echo "   Please edit .env with your actual OpenAI API key"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "🎉 Your ADK environment is ready!"
echo ""
echo "📖 Next steps:"
echo "   1. Edit .env with your OpenAI API key:"
echo "      nano .env"
echo ""
echo "   2. Test the setup:"
echo "      python simple_test.py"
echo ""
echo "   3. Or use in Python REPL:"
echo "      python"
echo "      >>> from simple_test import chat"
echo "      >>> chat('Hello!')"
echo ""
echo "📚 Documentation:"
echo "   - ADK_README.md - Complete setup guide"
echo "   - REPL_USAGE.md - REPL examples"
echo "   - UV_CHEATSHEET.md - uv command reference"
echo ""


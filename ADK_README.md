# ADK Python + GPT-4o Test Setup

Quick setup for testing Google's Agent Development Kit (ADK) with OpenAI's GPT-4o model using **uv** for blazing fast package management.

## 📁 Files

- `simple_test.py` - Main test script (script + REPL-friendly)
- `adk_requirements.txt` - Python dependencies
- `env.example` - Template for environment variables
- `.env` - Your actual API keys (create from env.example)
- `setup_adk.sh` - Automated setup script (uses uv)
- `REPL_USAGE.md` - Detailed REPL usage guide
- `UV_CHEATSHEET.md` - Quick reference for uv commands

## ⚡ Prerequisites

### Install uv (if not already installed)

```bash
# macOS/Linux - using official installer
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or with Homebrew
brew install uv

# Verify installation
uv --version
```

## 🚀 Quick Start

### Option 1: Automated Setup with uv (Recommended)

```bash
# Run the setup script
./setup_adk.sh

# Edit .env with your OpenAI API key
nano .env

# Test it!
python simple_test.py
```

### Option 2: Manual Setup with uv

```bash
# 1. Create virtual environment with uv
uv venv adk

# 2. Activate venv
source adk/bin/activate

# 3. Install dependencies with uv (much faster than pip!)
uv pip install -r adk_requirements.txt

# 4. Create .env file
cp env.example .env

# 5. Edit .env and add your OpenAI API key
nano .env
# Add: OPENAI_API_KEY=sk-your-actual-key-here

# 6. Run the test script
python simple_test.py
```

### Why uv?

- ⚡ **10-100x faster** than pip
- 🎯 **Better dependency resolution**
- 🔒 **More reliable** package installations
- 🚀 **Modern tooling** from the Ruff creators

## 💬 Usage Examples

### As a Script

```bash
python simple_test.py
```

This will run predefined test messages including:
- Basic greeting
- Weather query (using tool)
- Calculation (using tool)

### In Python REPL

```python
# Start Python
python

# Import and chat
from simple_test import chat, setup_agent, reset_session

# Simple chat
chat("Hello! What can you do?")

# Use the weather tool
chat("What's the weather in New York?")

# Use the calculator tool
chat("Calculate 123 * 456")

# The agent remembers context
chat("What was that calculation result?")

# Reset conversation history
reset_session()
```

## 🛠️ Features

### Included Tools

1. **get_current_weather(location, unit)** - Mock weather API
2. **calculate(expression)** - Safe math evaluator

### Key Functions

- `setup_agent(model_name, with_tools)` - Initialize the agent
- `chat(message)` - Send a message and get response
- `reset_session()` - Clear conversation history

## 📝 Configuration

Edit your `.env` file:

```bash
# Required
OPENAI_API_KEY=sk-your-key-here

# Optional
OPENAI_API_BASE=https://api.openai.com/v1
DEFAULT_MODEL=openai/gpt-4o
```

## 🔍 Example Session

```python
>>> from simple_test import chat
>>> 
>>> chat("Hi! I need help with some calculations.")
🤖 Processing: Hi! I need help with some calculations.
💬 Response: Hello! I'd be happy to help with calculations...

>>> chat("What's 15% of 2500?")
🤖 Processing: What's 15% of 2500?
💬 Response: Result: 375.0

>>> chat("And what about the weather in Tokyo?")
🤖 Processing: And what about the weather in Tokyo?
💬 Response: The weather in Tokyo is 22°C and sunny.
```

## 🧪 Advanced Usage

See `REPL_USAGE.md` for:
- Custom tool creation
- Multi-agent systems
- Direct runner access
- Debugging tips

## 🔧 Troubleshooting

### "OPENAI_API_KEY not found"
- Check `.env` file exists: `ls -la .env`
- Verify it contains your key: `cat .env`
- Ensure key starts with `sk-`

### Import Errors
- Activate venv: `source adk/bin/activate`
- Install deps: `uv pip install -r adk_requirements.txt`
- Force reinstall: `uv pip install --force-reinstall -r adk_requirements.txt`

### Module Not Found
```python
# In REPL, reload if you modified the script
import importlib
import simple_test
importlib.reload(simple_test)
```

## 📚 Resources

- [ADK Documentation](https://google.github.io/adk-docs/)
- [ADK GitHub](https://github.com/google/adk-python)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [uv Documentation](https://github.com/astral-sh/uv)
- **Local:** `UV_CHEATSHEET.md` - Quick uv command reference

## 🎯 Next Steps

1. ✅ Setup and test basic functionality
2. 📝 Create your own custom tools
3. 🤖 Build multi-agent systems
4. 🚀 Deploy to production (Cloud Run, Vertex AI)

Happy coding! 🎉


# ADK + GPT-4o Quick Start ⚡

Get up and running in 60 seconds with uv!

**✅ Status: WORKING - All issues resolved!**

## One-Line Setup

```bash
./setup_adk.sh && nano .env && python simple_test.py
```

## Step-by-Step (if you prefer)

```bash
# 1. Install uv (if needed)
brew install uv  # or: curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Run setup
./setup_adk.sh

# 3. Add your OpenAI API key to .env
echo "OPENAI_API_KEY=sk-your-actual-key" > .env

# 4. Test it!
python simple_test.py
```

## REPL Mode (Interactive Testing)

```bash
# Activate venv
source adk/bin/activate

# Start Python
python
```

```python
# Import and chat
from simple_test import chat

# Try it!
chat("Hello!")
chat("What's 123 * 456?")
chat("What's the weather in Paris?")
```

## That's It! 🎉

**Next Steps:**
- 📖 Read `ADK_README.md` for full documentation
- 🐍 Check `REPL_USAGE.md` for advanced examples
- ⚡ See `UV_CHEATSHEET.md` for uv commands

## Common Commands

```bash
# Activate venv
source adk/bin/activate

# Run script
python simple_test.py

# Install new packages with uv
uv pip install package-name

# Deactivate venv
deactivate
```

## Troubleshooting

**Problem:** uv not found  
**Solution:** `brew install uv` or `curl -LsSf https://astral.sh/uv/install.sh | sh`

**Problem:** Import errors  
**Solution:** `source adk/bin/activate` then `uv pip install -r adk_requirements.txt`

**Problem:** API key error  
**Solution:** Check `.env` file has `OPENAI_API_KEY=sk-...`

---

**That's all you need! Happy coding! 🚀**


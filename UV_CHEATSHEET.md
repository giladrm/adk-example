# uv Quick Reference for ADK Setup

## Why uv?

**uv** is a blazing fast Python package installer and resolver, written in Rust:
- ⚡ **10-100x faster** than pip
- 🎯 Better dependency resolution
- 🔒 More reliable installations
- 🚀 Drop-in replacement for pip

## Installation

```bash
# macOS/Linux - Official installer
curl -LsSf https://astral.sh/uv/install.sh | sh

# macOS - Homebrew
brew install uv

# Verify
uv --version
```

## Virtual Environment Commands

```bash
# Create a new venv
uv venv adk
uv venv adk --python 3.11  # Specific Python version

# Activate (same as regular venv)
source adk/bin/activate     # macOS/Linux
adk\Scripts\activate        # Windows
```

## Package Installation

```bash
# Install from requirements.txt (FAST!)
uv pip install -r adk_requirements.txt

# Install a single package
uv pip install google-adk

# Install with specific version
uv pip install google-adk==1.19.0

# Force reinstall
uv pip install --force-reinstall -r adk_requirements.txt

# Sync to exact requirements (removes extras)
uv pip sync adk_requirements.txt
```

## Common Commands

```bash
# List installed packages
uv pip list

# Show package info
uv pip show google-adk

# Freeze current environment
uv pip freeze > requirements-lock.txt

# Uninstall package
uv pip uninstall google-adk

# Check for issues
uv pip check
```

## Speed Comparison

Traditional setup:
```bash
python -m venv adk
source adk/bin/activate
pip install -r adk_requirements.txt  # ~30-60 seconds
```

With uv:
```bash
uv venv adk
source adk/bin/activate
uv pip install -r adk_requirements.txt  # ~3-5 seconds! 🚀
```

## Tips & Tricks

### 1. Create and install in one go
```bash
uv venv adk && source adk/bin/activate && uv pip install -r adk_requirements.txt
```

### 2. Compile requirements (for production)
```bash
# Generate a locked requirements file
uv pip compile adk_requirements.txt -o requirements-lock.txt
```

### 3. Check what would be installed
```bash
uv pip install -r adk_requirements.txt --dry-run
```

### 4. Use specific Python version
```bash
# If you have multiple Python versions
uv venv adk --python python3.11
uv venv adk --python /usr/local/bin/python3.12
```

### 5. Install in editable mode
```bash
uv pip install -e .
```

## Troubleshooting

### uv not found after installation
```bash
# Add to PATH (usually automatic, but if needed)
export PATH="$HOME/.cargo/bin:$PATH"

# Or reload shell
source ~/.zshrc  # or ~/.bashrc
```

### Package conflicts
```bash
# uv has better conflict resolution, but if needed:
uv pip install --force-reinstall -r adk_requirements.txt
```

### Clear cache
```bash
uv cache clean
```

## Migration from pip

All pip commands work with uv by just prefixing with `uv`:

| pip command | uv command |
|-------------|------------|
| `pip install package` | `uv pip install package` |
| `pip install -r requirements.txt` | `uv pip install -r requirements.txt` |
| `pip freeze` | `uv pip freeze` |
| `pip list` | `uv pip list` |
| `pip uninstall package` | `uv pip uninstall package` |

## Resources

- [uv Documentation](https://github.com/astral-sh/uv)
- [uv Installation Guide](https://astral.sh/uv)
- Made by [Astral](https://astral.sh) (creators of Ruff)


# ADK Examples: Stateless vs Stateful

## Overview

Two example implementations are provided:

1. **`simple_stateless.py`** - Fresh session every call (no memory)
2. **`simple_test.py`** - Persistent session (conversation memory)

## Comparison

| Feature | `simple_stateless.py` | `simple_test.py` |
|---------|----------------------|------------------|
| **Session Type** | New session per call | Persistent session |
| **Memory** | ❌ No memory between calls | ✅ Remembers conversation |
| **Setup** | None needed | `setup_agent()` required |
| **Global State** | ❌ No global state | ✅ Global agent/runner |
| **Use Case** | One-off questions | Multi-turn conversations |
| **Simplicity** | ⭐⭐⭐⭐⭐ Very simple | ⭐⭐⭐ More complex |
| **Performance** | Slower (creates each time) | Faster (reuses agent) |
| **REPL Friendly** | ✅ Yes | ✅ Yes |

## simple_stateless.py

### Features
- ✅ **Truly stateless** - no side effects
- ✅ **Two main functions**: `ask()` and `ask_simple()`
- ✅ **Default tools**: calculator and weather
- ✅ **Custom tools**: pass your own tool list
- ✅ **Model selection**: choose any model
- ✅ **Verbose mode**: for debugging

### Usage

```python
from simple_stateless import ask, ask_simple

# Simple question (no tools)
answer = ask_simple("What is the capital of France?")

# With tools (default: calculator + weather)
answer = ask("What is 50 * 32?")

# With custom tools
def my_tool(x: str) -> str:
    return f"Processed: {x}"

answer = ask("Process ABC", tools=[my_tool])

# Different model
answer = ask("Hello", model="openai/gpt-4o-mini")

# Verbose debugging
answer = ask("Test", verbose=True)
```

### When to Use
- ✅ Single questions/commands
- ✅ API endpoints (stateless by nature)
- ✅ Batch processing
- ✅ Testing individual queries
- ✅ When you don't need conversation memory

### Example: No Memory
```python
>>> ask("My name is Alice")
'Nice to meet you, Alice!'

>>> ask("What's my name?")  # Different session!
"I don't have information about your name."
```

## simple_test.py

### Features
- ✅ **Persistent session** - remembers conversation
- ✅ **Global state** - reuses agent/runner
- ✅ **Session management**: `reset_session()` to start fresh
- ✅ **Setup once**: `setup_agent()` on first use
- ✅ **Session info**: `get_session_info()` 

### Usage

```python
from simple_test import chat, setup_agent, reset_session

# Auto-setup on first use
chat("My name is Alice")

# Remembers previous context!
chat("What's my name?")  # Will answer: "Alice"

# Reset to start new conversation
reset_session()
chat("What's my name?")  # Won't remember anymore
```

### When to Use
- ✅ Multi-turn conversations
- ✅ Chatbots
- ✅ Interactive sessions
- ✅ When context matters
- ✅ Building conversational agents

### Example: Has Memory
```python
>>> chat("My name is Alice")
'Nice to meet you, Alice!'

>>> chat("What's my name?")  # Same session!
'Your name is Alice.'

>>> reset_session()
>>> chat("What's my name?")  # Fresh session!
"I don't have that information."
```

## Quick Decision Guide

**Choose `simple_stateless.py` if:**
- 🎯 Each request is independent
- 🎯 You're building an API
- 🎯 You don't need conversation history
- 🎯 You want maximum simplicity
- 🎯 You're doing batch processing

**Choose `simple_test.py` if:**
- 🎯 You need conversation memory
- 🎯 Building a chatbot
- 🎯 Multi-turn interactions matter
- 🎯 Context is important
- 🎯 Interactive development

## Code Complexity

### simple_stateless.py
```python
# One function call, that's it!
answer = ask("What is 2+2?")
```

### simple_test.py
```python
# More setup, but gets conversation memory
setup_agent()  # First time only
chat("What is 2+2?")
chat("And what about that times 3?")  # Uses context!
```

## Performance

### simple_stateless.py
- **First call**: ~2-3 seconds (creates everything)
- **Second call**: ~2-3 seconds (creates everything again)
- **Nth call**: ~2-3 seconds (always the same)

### simple_test.py
- **First call**: ~3 seconds (setup + first query)
- **Second call**: ~1 second (reuses agent)
- **Nth call**: ~1 second (fast!)

## Both Support

✅ Custom tools  
✅ Different models  
✅ REPL mode  
✅ Script mode  
✅ Error handling  
✅ Environment variables (.env)  
✅ GPT-4o and other models  

## Testing

### Test simple_stateless.py
```bash
python simple_stateless.py
```

### Test simple_test.py
```bash
python simple_test.py
```

## Summary

- **New to ADK?** Start with `simple_stateless.py`
- **Building a chatbot?** Use `simple_test.py`
- **API endpoint?** Use `simple_stateless.py`
- **Need conversation?** Use `simple_test.py`
- **Just exploring?** Try both!

Both examples are fully functional and production-ready! 🚀


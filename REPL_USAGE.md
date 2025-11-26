# ADK + GPT-4o REPL Usage Guide

## Setup

1. Install uv (if not already installed):
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
# or: brew install uv
```

2. Create and activate virtual environment with uv:
```bash
# Create venv (if not exists)
uv venv adk

# Activate
source adk/bin/activate  # or `adk\Scripts\activate` on Windows

# Install dependencies with uv (much faster!)
uv pip install -r adk_requirements.txt
```

3. Create a `.env` file with your OpenAI API key:
```bash
# Copy the example file
cp env.example .env

# Edit .env and add your actual API key
# OPENAI_API_KEY=sk-your-actual-key-here
```

Alternatively, you can still set the environment variable directly:
```bash
export OPENAI_API_KEY="your-actual-api-key-here"
```

## Running as a Script

```bash
python simple_test.py
```

## Using in Python REPL

### Quick Start

```python
# Start Python REPL
python

# Import the helper functions
from simple_test import chat, setup_agent, reset_session

# The agent will auto-setup on first chat
chat("Hello! What can you do?")

# Use tools
chat("What's the weather in Paris?")
chat("Calculate 42 * 89")

# Continue conversation (has memory)
chat("What was that number again?")

# Reset conversation history
reset_session()
```

### Advanced REPL Usage

```python
from simple_test import setup_agent, chat, _agent, _runner

# Setup with custom options
agent, runner, session = setup_agent(
    model_name="openai/gpt-4o",
    with_tools=True
)

# Chat with the agent
response = chat("Tell me a joke about Python programming")

# Access the agent directly for more control
from google.genai import types

message = types.Content(
    role='user', 
    parts=[types.Part(text="What's 2+2?")]
)

for event in runner.run(
    user_id="test_user",
    session_id="test_session",
    new_message=message
):
    if event.is_final_response():
        print(event.content.parts[0].text)
```

### Interactive Session Example

```python
>>> from simple_test import chat
>>> 
>>> # First message
>>> chat("Hi! I'm testing ADK with GPT-4o")
🤖 Processing: Hi! I'm testing ADK with GPT-4o
💬 Response: Hello! Great to hear you're testing ADK with GPT-4o...

>>> # Ask about weather (uses tool)
>>> chat("What's the weather like in London?")
🤖 Processing: What's the weather like in London?
💬 Response: The weather in London is 22°C and sunny.

>>> # Do a calculation (uses tool)
>>> chat("What's 15% of 250?")
🤖 Processing: What's 15% of 250?
💬 Response: Result: 37.5

>>> # The agent remembers context
>>> chat("What city did I ask about before?")
🤖 Processing: What city did I ask about before?
💬 Response: You asked about the weather in London.
```

## Custom Tools

You can add your own tools by modifying `simple_test.py`:

```python
def my_custom_tool(param: str) -> str:
    """Description of what this tool does.
    
    Args:
        param: Description of the parameter
    
    Returns:
        Description of return value
    """
    return f"Processed: {param}"

# Then add it to the agent setup:
_agent = Agent(
    name="gpt4o_assistant",
    model=LiteLlm(model="openai/gpt-4o"),
    tools=[get_current_weather, calculate, my_custom_tool]
)
```

## Troubleshooting

### API Key Issues

If you see "OPENAI_API_KEY not found" warnings:

1. **Check your .env file exists**:
```bash
ls -la .env
```

2. **Verify .env file contents**:
```bash
cat .env
# Should show: OPENAI_API_KEY=sk-...
```

3. **Manually set in REPL if needed**:
```python
import os
os.environ["OPENAI_API_KEY"] = "your-key-here"
```

4. **Reload environment**:
```python
from dotenv import load_dotenv
load_dotenv(override=True)
```

### Reset if Something Goes Wrong
```python
from simple_test import reset_session, setup_agent
reset_session()
# Or completely reinitialize
setup_agent(with_tools=True)
```

### Reinstall Dependencies with uv
```bash
# Activate venv first
source adk/bin/activate

# Reinstall everything quickly with uv
uv pip install --force-reinstall -r adk_requirements.txt

# Or sync to exact versions
uv pip sync adk_requirements.txt
```

### Debug Mode
```python
# Access runner and agent for debugging
from simple_test import _agent, _runner, _session_service

print(_agent.name)  # Check agent name
print(_agent.tools)  # List available tools
```

## Tips for REPL Development

1. **Keep the REPL open**: Once you've imported and setup, keep using the same session
2. **Use `reset_session()`**: Clear conversation history without restarting
3. **Iterate on tools**: Modify tools in the file, then reimport with:
   ```python
   import importlib
   import simple_test
   importlib.reload(simple_test)
   ```
4. **Test incrementally**: Try simple queries first, then more complex ones

## Multi-Agent Example (Advanced)

```python
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

# Create specialized agents
researcher = Agent(
    name="researcher",
    model=LiteLlm(model="openai/gpt-4o"),
    instruction="You research topics and provide detailed information.",
    description="A research specialist"
)

writer = Agent(
    name="writer",
    model=LiteLlm(model="openai/gpt-4o"),
    instruction="You write concise summaries based on research.",
    description="A writing specialist"
)

# Create coordinator
coordinator = Agent(
    name="coordinator",
    model=LiteLlm(model="openai/gpt-4o"),
    description="Coordinates research and writing tasks",
    sub_agents=[researcher, writer]
)
```


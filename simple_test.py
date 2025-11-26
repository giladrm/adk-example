#!/usr/bin/env python3
"""
Simple ADK test script for GPT-4o
Can be used as a standalone script or imported into Python REPL
"""
import os
import asyncio
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# Load environment variables from .env file
env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)

# Verify API key is loaded
if not os.getenv("OPENAI_API_KEY"):
    print("⚠️  Warning: OPENAI_API_KEY not found in .env file")
    print(f"   Expected .env file at: {env_path}")
    print("   Please create a .env file with your OpenAI API key")


# Define some simple tools for the agent
def get_current_weather(location: str, unit: str = "celsius") -> str:
    """Get the current weather for a location.
    
    Args:
        location: The city and state/country, e.g. 'San Francisco, CA'
        unit: Temperature unit, either 'celsius' or 'fahrenheit'
    
    Returns:
        Weather information as a string
    """
    # Mock implementation
    return f"The weather in {location} is 22°{unit[0].upper()} and sunny."


def calculate(expression: str) -> str:
    """Calculate a mathematical expression.
    
    Args:
        expression: A mathematical expression to evaluate, e.g. '2 + 2'
    
    Returns:
        The result of the calculation
    """
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return f"Result: {result}"
    except Exception as e:
        return f"Error calculating: {str(e)}"


# Global instances for REPL usage
_agent: Optional[Agent] = None
_runner: Optional[Runner] = None
_session_service: Optional[InMemorySessionService] = None
_app_name: str = "adk_test"
_session_id: str = "default_session"
_user_id: str = "test_user"


def setup_agent(model_name: str = "openai/gpt-4o", with_tools: bool = True):
    """Set up the ADK agent with GPT-4o.
    
    Args:
        model_name: The model to use (default: openai/gpt-4o)
        with_tools: Whether to include tools (default: True)
    
    Returns:
        Tuple of (agent, runner, session_service)
    """
    global _agent, _runner, _session_service, _app_name, _user_id, _session_id
    
    # Define tools if requested
    tools = [get_current_weather, calculate] if with_tools else []
    
    # Create agent
    _agent = Agent(
        name="gpt4o_assistant",
        model=LiteLlm(model=model_name),
        instruction="""You are a helpful AI assistant with access to tools.
        When asked about weather, use the get_current_weather tool.
        When asked to do calculations, use the calculate tool.
        Be concise and friendly in your responses.""",
        description="A GPT-4o powered assistant with tools",
        tools=tools
    )
    
    # Create session service
    _session_service = InMemorySessionService()
    
    # Create session (async operation)
    asyncio.run(_session_service.create_session(
        app_name=_app_name,
        user_id=_user_id,
        session_id=_session_id
    ))
    
    # Create runner with app_name
    _runner = Runner(
        app_name=_app_name,
        agent=_agent,
        session_service=_session_service
    )
    
    print(f"✓ Agent setup complete with model: {model_name}")
    print(f"✓ Tools enabled: {with_tools}")
    
    return _agent, _runner, _session_service


def chat(message: str, verbose: bool = False) -> str:
    """Send a message to the agent and get a response.
    
    Args:
        message: The message to send
        verbose: Print all events (default: False)
    
    Returns:
        The agent's response
    """
    global _runner, _session_id, _user_id
    
    if _runner is None:
        print("Setting up agent first...")
        setup_agent()
    
    # Get response
    print(f"\n🤖 Processing: {message}\n")
    
    try:
        response_text = ""
        
        # Create proper message object
        user_message = types.Content(
            role='user',
            parts=[types.Part(text=message)]
        )
        
        # Use Runner's run method
        for event in _runner.run(
            user_id=_user_id,
            session_id=_session_id,
            new_message=user_message
        ):
            if verbose:
                print(f"Event: {type(event).__name__}")
            
            # Collect response text from events
            if hasattr(event, 'content') and event.content:
                if hasattr(event.content, 'parts') and event.content.parts:
                    for part in event.content.parts:
                        if hasattr(part, 'text') and part.text:
                            # Accumulate text (for streaming responses)
                            if event.content.role == 'model':
                                response_text = part.text
        
        print(f"💬 Response: {response_text}\n")
        return response_text
    except Exception as e:
        import traceback
        error_msg = f"Error: {str(e)}"
        if verbose:
            traceback.print_exc()
        print(f"❌ {error_msg}\n")
        return error_msg


def reset_session():
    """Reset the conversation session by creating a new session ID."""
    global _session_id, _session_service, _app_name, _user_id
    import uuid
    _session_id = f"session_{uuid.uuid4().hex[:8]}"
    
    # Create new session
    if _session_service:
        asyncio.run(_session_service.create_session(
            app_name=_app_name,
            user_id=_user_id,
            session_id=_session_id
        ))
    
    print(f"✓ Session reset (new ID: {_session_id})")


def get_session_info():
    """Get current session information."""
    global _session_id, _user_id, _app_name
    return {
        "app_name": _app_name,
        "user_id": _user_id,
        "session_id": _session_id
    }


# Main execution for standalone script
if __name__ == "__main__":
    print("=" * 60)
    print("ADK + GPT-4o Test Script")
    print("=" * 60)
    
    # Setup agent
    setup_agent()
    
    # Test examples
    test_messages = [
        "Hello! What can you help me with?",
        "What's the weather in Tokyo?",
        "Calculate 123 * 456 for me",
    ]
    
    for msg in test_messages:
        chat(msg)
        print("-" * 60)
    
    print("\n✓ Test complete!")
    print("\nREPL Usage Examples:")
    print("  >>> from simple_test import chat, setup_agent, reset_session")
    print("  >>> chat('Hello!')")
    print("  >>> chat('What is 50 * 32?')")
    print("  >>> reset_session()  # Clear conversation history")
#!/usr/bin/env python3
"""
Simple Stateless ADK Example - Option 4: With Tools
Each call creates a fresh session - no memory between calls
"""
import os
import asyncio
import uuid
from pathlib import Path
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# Load environment variables
load_dotenv(Path(__file__).parent / '.env')


# Define tools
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


def get_weather(location: str, unit: str = "celsius") -> str:
    """Get the current weather for a location.
    
    Args:
        location: The city and state/country, e.g. 'San Francisco, CA'
        unit: Temperature unit, either 'celsius' or 'fahrenheit'
    
    Returns:
        Weather information as a string
    """
    # Mock implementation
    return f"The weather in {location} is 22°{unit[0].upper()} and sunny."


def ask(message: str, tools: list = None, model: str = "openai/gpt-4o", verbose: bool = False) -> str:
    """Ask a question with optional tools. Creates new session each time.
    
    Args:
        message: The question/message to send
        tools: List of tool functions to provide (default: [calculate, get_weather])
        model: Model to use (default: openai/gpt-4o)
        verbose: Print debug information (default: False)
    
    Returns:
        The agent's response
    
    Example:
        >>> ask("What is 50 * 32?")
        'Result: 1600'
        
        >>> ask("What's the weather in Tokyo?")
        'The weather in Tokyo is 22°C and sunny.'
    """
    # Use default tools if none provided
    if tools is None:
        tools = [calculate, get_weather]
    
    if verbose:
        print(f"Creating agent with {len(tools)} tools...")
    
    # Create agent
    agent = Agent(
        name="assistant",
        model=LiteLlm(model=model),
        instruction="You are a helpful assistant. Use the provided tools when appropriate.",
        description="A helpful assistant with tools",
        tools=tools
    )
    
    # Create session service and unique session ID
    session_service = InMemorySessionService()
    session_id = f"sess_{uuid.uuid4().hex[:8]}"
    
    if verbose:
        print(f"Session ID: {session_id}")
    
    # Create session (async)
    asyncio.run(session_service.create_session(
        app_name="stateless_app",
        user_id="user",
        session_id=session_id
    ))
    
    # Create runner
    runner = Runner(
        app_name="stateless_app",
        agent=agent,
        session_service=session_service
    )
    
    # Create message object
    user_message = types.Content(
        role='user',
        parts=[types.Part(text=message)]
    )
    
    # Run and collect response
    response = ""
    try:
        for event in runner.run(
            user_id="user",
            session_id=session_id,
            new_message=user_message
        ):
            if verbose:
                print(f"Event: {type(event).__name__}")
            
            # Extract response from events
            if hasattr(event, 'content') and event.content:
                if hasattr(event.content, 'parts') and event.content.parts:
                    for part in event.content.parts:
                        if hasattr(part, 'text') and part.text:
                            if event.content.role == 'model':
                                response = part.text
        
        return response
    
    except Exception as e:
        error_msg = f"Error: {str(e)}"
        if verbose:
            import traceback
            traceback.print_exc()
        return error_msg


# Convenience wrapper without tools for simple questions
def ask_simple(message: str, model: str = "openai/gpt-4o") -> str:
    """Ask a simple question without tools.
    
    Args:
        message: The question to ask
        model: Model to use (default: openai/gpt-4o)
    
    Returns:
        The agent's response
    
    Example:
        >>> ask_simple("What is the capital of France?")
        'The capital of France is Paris.'
    """
    return ask(message, tools=[], model=model)


# Main execution for testing
if __name__ == "__main__":
    print("=" * 60)
    print("Stateless ADK Example - Each call creates new session")
    print("=" * 60)
    print()
    
    # Test 1: Simple question without tools
    print("Test 1: Simple question")
    print("-" * 60)
    response = ask_simple("Say hello in one sentence.")
    print(f"Q: Say hello in one sentence.")
    print(f"A: {response}")
    print()
    
    # Test 2: Calculator tool
    print("Test 2: Calculator tool")
    print("-" * 60)
    response = ask("What is 123 * 456?")
    print(f"Q: What is 123 * 456?")
    print(f"A: {response}")
    print()
    
    # Test 3: Weather tool
    print("Test 3: Weather tool")
    print("-" * 60)
    response = ask("What's the weather in London?")
    print(f"Q: What's the weather in London?")
    print(f"A: {response}")
    print()
    
    # Test 4: Custom tools
    print("Test 4: Custom tool")
    print("-" * 60)
    
    def greet(name: str) -> str:
        """Greet someone by name."""
        return f"Hello, {name}! Nice to meet you!"
    
    response = ask("Greet Alice", tools=[greet])
    print(f"Q: Greet Alice")
    print(f"A: {response}")
    print()
    
    print("=" * 60)
    print("All tests complete!")
    print()
    print("REPL Usage:")
    print("  >>> from simple_stateless import ask, ask_simple")
    print("  >>> ask('What is 50 * 32?')")
    print("  >>> ask_simple('Tell me a joke')")
    print()


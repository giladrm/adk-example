# adk usage example | manual-session

**Started:** Monday, November 24, 2025

---

## Session Notes


## Progress Snapshot - November 24, 2025

### Executive Summary

This session successfully established a fully functional ADK (Agent Development Kit) Python environment for testing with OpenAI's GPT-4o model. The project began with setting up a virtual environment and creating an example script utilizing the ADK framework with custom tools. The implementation was enhanced to use environment variables via .env files for secure API key management and upgraded to use uv for blazing-fast package management (10-100x faster than pip). During testing, multiple critical issues were discovered including Runner initialization errors, session management problems, and message formatting issues. Through systematic debugging, all issues were identified and resolved, requiring proper async session creation, correct message object formatting, and proper Runner parameter configuration. The final implementation includes two working tools (weather lookup and calculator), supports both standalone script execution and Python REPL mode, and includes comprehensive documentation. All test cases now pass successfully with GPT-4o responding correctly to queries and properly utilizing the provided tools.

### Prompt History

#### Prompt 1: Initial ADK Setup Request
**Progress:** User requested a simple test script for Google's ADK Python framework (https://github.com/google/adk-python) that utilizes GPT-4o model via OpenAI API token. Requirements included REPL-mode compatibility for interactive testing. Created an enhanced `simple_test.py` with two example tools (get_current_weather and calculate), REPL-friendly helper functions (chat, setup_agent, reset_session), and conversation memory. The script was designed to work both as a standalone executable and as an importable module.
**Outcome:** Delivered a feature-rich implementation with automatic agent initialization, global state management for REPL usage, and comprehensive inline documentation. Created companion files including REPL_USAGE.md with examples, adk_requirements.txt for dependencies, and env.example for configuration.
**Status:** Completed

#### Prompt 2: Environment Variable Configuration
**Progress:** Modified the script to use .env file for API key management instead of hardcoded values. Integrated python-dotenv library to load environment variables from a .env file in the script's directory. Added helpful warnings when API key is not found with clear instructions on creating the .env file. Updated all documentation to reflect the new configuration approach.
**Outcome:** Created env.example template file with configuration options, updated adk_requirements.txt to include python-dotenv dependency, and revised REPL_USAGE.md with .env setup instructions. The implementation now follows Python best practices for secrets management.
**Status:** Completed

#### Prompt 3: UV Package Manager Integration
**Progress:** Updated entire setup to use uv (modern Rust-based Python package manager) instead of traditional pip. Modified setup_adk.sh to check for uv installation, create venv with uv, and install packages using uv pip commands. Updated all documentation (ADK_README.md, REPL_USAGE.md) to include uv installation instructions and usage examples.
**Outcome:** Created UV_CHEATSHEET.md with comprehensive uv command reference including installation, virtual environment management, package operations, and migration guide from pip. Created QUICKSTART.md for rapid setup. The new setup provides 10-100x faster package installation compared to pip while maintaining full compatibility.
**Status:** Completed

#### Prompt 4: Testing and Critical Bug Discovery
**Progress:** User requested testing of simple_test.py using the adk virtual environment to identify failures. Executed the script and immediately discovered multiple critical errors: RuntimeWarning about unawaited coroutine for create_session, TypeError in Runner.__init__() indicating incorrect positional arguments, session creation async issues, and message format errors where strings were being passed instead of proper message objects.
**Outcome:** Identified four major categories of issues requiring fixes: Runner initialization parameters, session service configuration, message object formatting, and async/await session management. These findings became the foundation for systematic debugging in subsequent prompts.
**Status:** Completed

#### Prompt 5: Systematic Debugging and Fixes
**Progress:** Conducted extensive debugging using multiple approaches including web search for ADK documentation, inspection of existing simple.py file for working patterns, Python introspection of Agent and Runner classes to discover available methods, and creation of test_debug.py to isolate and understand issues. Discovered that Runner requires both app_name and agent parameters, sessions must be created asynchronously before use, and messages must be typed.Content objects with types.Part components.
**Outcome:** Successfully fixed all issues by adding asyncio.run() for session creation in setup_agent(), creating proper message objects using types.Content and types.Part in the chat() function, adding app_name parameter to Runner initialization, and updating response extraction logic to properly parse event streams. Added error handling and optional verbose mode for debugging.
**Status:** Completed

#### Prompt 6: Validation and Documentation
**Progress:** Tested the fully fixed simple_test.py in both script mode and REPL mode. Script mode successfully processed all three test messages: greeting response listing capabilities, weather tool returning mock data for Tokyo, and calculator tool correctly computing 123 × 456 = 56,088. REPL mode test confirmed auto-setup on first use and proper tool execution.
**Outcome:** Created FIXES_APPLIED.md documenting all issues found and solutions applied with code examples. Updated QUICKSTART.md to show "WORKING" status. Cleaned up temporary test files. All functionality verified working including tool calling, conversation memory, session management, and both execution modes.
**Status:** Completed

---



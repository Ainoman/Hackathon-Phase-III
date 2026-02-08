#!/usr/bin/env python3
"""
Example script to demonstrate the MCP Todo Tools server.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from server_fixed import register_mcp_tools

def main():
    print("Initializing MCP Todo Tools Server...")

    # Register all tools with the server
    mcp_server = register_mcp_tools()

    print("MCP Todo Tools Server initialized successfully!")
    print("\nAvailable tools:")
    print("- add_task: Create a new task for the user")
    print("- list_tasks: Retrieve tasks for the user, optionally filtered by completion status")
    print("- complete_task: Mark a specific task as complete")
    print("- delete_task: Remove a task from the user's list")
    print("- update_task: Modify a task's title and/or description")

    print("\nThe server is ready to handle MCP requests.")

if __name__ == "__main__":
    main()
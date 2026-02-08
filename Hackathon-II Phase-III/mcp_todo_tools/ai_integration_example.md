# AI Agent Integration Example

This document demonstrates how an AI agent can integrate with the MCP task management tools to provide natural language task management capabilities.

## Intent Recognition and Tool Mapping

The AI agent would map natural language commands to MCP tools:

### Add Task Commands
- "Add buy groceries" → `add_task(user_id="user123", title="buy groceries")`
- "Create a task to call mom" → `add_task(user_id="user123", title="call mom")`
- "Remember to pay bills" → `add_task(user_id="user123", title="pay bills")`

### List Tasks Commands
- "Show me my tasks" → `list_tasks(user_id="user123", status="all")`
- "What's pending?" → `list_tasks(user_id="user123", status="pending")`
- "Show completed tasks" → `list_tasks(user_id="user123", status="completed")`

### Complete Task Commands
- "Mark task 3 as done" → `complete_task(user_id="user123", task_id=3)`
- "Complete task 5" → `complete_task(user_id="user123", task_id=5)`

### Delete Task Commands
- "Delete task 2" → `delete_task(user_id="user123", task_id=2)`
- "Remove the meeting task" → Would require first listing tasks to find the meeting task, then calling delete_task

### Update Task Commands
- "Change task 1 to call mom tonight" → `update_task(user_id="user123", task_id=1, title="call mom tonight")`

## Sample AI Agent Implementation

```python
import asyncio
from mcp_todo_tools.server import register_mcp_tools

class TaskManagementAgent:
    def __init__(self):
        self.server = register_mcp_tools()
        # In a real implementation, the tools would be available to call

    async def process_command(self, user_id: str, command: str):
        """Process a natural language command and return a response."""
        command_lower = command.lower().strip()

        # Simple pattern matching for demo purposes
        if any(word in command_lower for word in ["add", "create", "remember", "don't forget"]):
            # Extract task title from command
            title = self.extract_title(command)
            # In a real implementation, this would call the add_task MCP tool
            return f"I've added '{title}' to your tasks!"

        elif any(word in command_lower for word in ["show", "list", "what are", "what's", "my tasks"]):
            # In a real implementation, this would call the list_tasks MCP tool
            return "Here are your tasks..."

        elif any(word in command_lower for word in ["complete", "done", "finish", "mark as"]):
            # Extract task ID from command
            task_id = self.extract_task_id(command)
            # In a real implementation, this would call the complete_task MCP tool
            return f"I've marked task {task_id} as complete!"

        else:
            return "I'm not sure what you'd like to do. You can add, list, complete, update, or delete tasks."

    def extract_title(self, command: str) -> str:
        """Extract task title from command."""
        # Simplified extraction - in reality, this would use NLP
        parts = command.split()
        if len(parts) > 1:
            # Skip common prefixes like "add", "create", etc.
            if parts[0].lower() in ["add", "create", "remember"]:
                return " ".join(parts[1:])
        return command

    def extract_task_id(self, command: str) -> int:
        """Extract task ID from command."""
        # Simplified extraction
        import re
        numbers = re.findall(r'\d+', command)
        return int(numbers[0]) if numbers else 1

# Example usage
async def main():
    agent = TaskManagementAgent()

    # Simulate user interactions
    response = await agent.process_command("user123", "Add buy groceries")
    print(response)  # Output: I've added 'buy groceries' to your tasks!

    response = await agent.process_command("user123", "Show my tasks")
    print(response)  # Output: Here are your tasks...

    response = await agent.process_command("user123", "Mark task 1 as done")
    print(response)  # Output: I've marked task 1 as complete!

if __name__ == "__main__":
    asyncio.run(main())
```

## Security Considerations

The MCP tools implementation includes important security features:

1. **User Ownership Verification**: Each operation verifies that the user owns the task being operated on
2. **Input Validation**: All inputs are validated for length and format
3. **Error Handling**: Proper HTTP exceptions for various error conditions
4. **SQL Injection Prevention**: Using SQLModel ORM prevents SQL injection

## Next Steps

To fully integrate with an AI agent:

1. Implement the intent recognition and parameter extraction logic
2. Connect the agent to the MCP tools server
3. Add conversation context management
4. Implement error handling and user-friendly responses
5. Add logging and monitoring
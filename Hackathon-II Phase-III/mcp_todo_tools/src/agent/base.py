from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from src.models.conversation import SessionEntity


class BaseAgent(ABC):
    """
    Abstract base class for the AI Task Agent
    Defines the core interface and common functionality
    """

    def __init__(self):
        """Initialize the agent with required dependencies"""
        self.name = "BaseTaskAgent"
        self.version = "1.0.0"

    @abstractmethod
    async def process_command(self, user_id: str, message: str, session_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Process a natural language command and return a response

        Args:
            user_id: Unique identifier for the user
            message: Natural language command from user
            session_id: Optional session identifier for context

        Returns:
            Dictionary containing the response and action details
        """
        pass

    @abstractmethod
    async def initialize_session(self, user_id: str) -> str:
        """
        Initialize a new conversation session for the user

        Args:
            user_id: Unique identifier for the user

        Returns:
            Session ID for the new session
        """
        pass

    @abstractmethod
    async def get_session_context(self, session_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve the context for a specific session

        Args:
            session_id: ID of the session to retrieve

        Returns:
            Session context data or None if not found
        """
        pass

    @abstractmethod
    async def update_session_context(self, session_id: str, context_data: Dict[str, Any]) -> bool:
        """
        Update the context for a specific session

        Args:
            session_id: ID of the session to update
            context_data: New context data to store

        Returns:
            True if update was successful, False otherwise
        """
        pass

    @abstractmethod
    async def cleanup_session(self, session_id: str) -> bool:
        """
        Clean up a session when it's no longer needed

        Args:
            session_id: ID of the session to clean up

        Returns:
            True if cleanup was successful, False otherwise
        """
        pass

    def get_agent_info(self) -> Dict[str, Any]:
        """
        Get information about the agent

        Returns:
            Dictionary with agent metadata
        """
        return {
            "name": self.name,
            "version": self.version,
            "capabilities": self.get_supported_intents()
        }

    @abstractmethod
    def get_supported_intents(self) -> list:
        """
        Get a list of supported intent types

        Returns:
            List of supported intent strings
        """
        pass


class AgentResponse:
    """
    Container for agent responses with standardized structure
    """
    def __init__(self,
                 response: str,
                 action_taken: str = None,
                 task_details: Dict[str, Any] = None,
                 success: bool = True,
                 error_message: str = None,
                 session_id: str = None):
        self.response = response
        self.action_taken = action_taken
        self.task_details = task_details or {}
        self.success = success
        self.error_message = error_message
        self.session_id = session_id

    def to_dict(self) -> Dict[str, Any]:
        """Convert the response to a dictionary"""
        return {
            "response": self.response,
            "action_taken": self.action_taken,
            "task_details": self.task_details,
            "success": self.success,
            "error_message": self.error_message,
            "session_id": self.session_id
        }

    @classmethod
    def error(cls, error_message: str, response: str = "An error occurred while processing your request."):
        """Create an error response"""
        return cls(
            response=response,
            success=False,
            error_message=error_message
        )

    @classmethod
    def success(cls, response: str, action_taken: str = None, task_details: Dict[str, Any] = None):
        """Create a success response"""
        return cls(
            response=response,
            action_taken=action_taken,
            task_details=task_details,
            success=True
        )
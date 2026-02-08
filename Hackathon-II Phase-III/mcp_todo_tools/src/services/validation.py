"""
Validation service for the AI Task Agent
Handles validation of extracted parameters and other data
"""
from typing import Dict, Any, List
from ..exceptions import ValidationError
from ..logging_config import app_logger


class ValidationService:
    """
    Service class for validating various types of data in the AI Task Agent
    """
    def __init__(self):
        self.name = "ValidationService"

    def validate_task_title(self, title: str) -> List[str]:
        """
        Validate a task title

        Args:
            title: The task title to validate

        Returns:
            List of validation errors (empty if valid)
        """
        errors = []

        if not title or len(title.strip()) == 0:
            errors.append("Task title cannot be empty")
        elif len(title) > 200:
            errors.append("Task title must be 200 characters or less")
        elif len(title) < 1:
            errors.append("Task title must be at least 1 character long")

        return errors

    def validate_task_description(self, description: str) -> List[str]:
        """
        Validate a task description

        Args:
            description: The task description to validate

        Returns:
            List of validation errors (empty if valid)
        """
        errors = []

        if description and len(description) > 1000:
            errors.append("Task description must be 1000 characters or less")

        return errors

    def validate_task_id(self, task_id: Any) -> List[str]:
        """
        Validate a task ID

        Args:
            task_id: The task ID to validate

        Returns:
            List of validation errors (empty if valid)
        """
        errors = []

        try:
            id_num = int(task_id)
            if id_num <= 0:
                errors.append("Task ID must be a positive integer")
        except (ValueError, TypeError):
            errors.append("Task ID must be a valid integer")

        return errors

    def validate_user_id(self, user_id: str) -> List[str]:
        """
        Validate a user ID

        Args:
            user_id: The user ID to validate

        Returns:
            List of validation errors (empty if valid)
        """
        errors = []

        if not user_id or len(user_id.strip()) == 0:
            errors.append("User ID cannot be empty")

        if len(user_id) > 100:
            errors.append("User ID must be 100 characters or less")

        # Additional validation could include checking for allowed characters
        import re
        if not re.match(r'^[a-zA-Z0-9_-]+$', user_id):
            errors.append("User ID can only contain alphanumeric characters, hyphens, and underscores")

        return errors

    def validate_session_id(self, session_id: str) -> List[str]:
        """
        Validate a session ID

        Args:
            session_id: The session ID to validate

        Returns:
            List of validation errors (empty if valid)
        """
        errors = []

        if not session_id or len(session_id.strip()) == 0:
            errors.append("Session ID cannot be empty")

        if len(session_id) > 100:
            errors.append("Session ID must be 100 characters or less")

        return errors

    def validate_status(self, status: str) -> List[str]:
        """
        Validate a task status

        Args:
            status: The status to validate

        Returns:
            List of validation errors (empty if valid)
        """
        errors = []

        valid_statuses = ['all', 'pending', 'completed']
        if status not in valid_statuses:
            errors.append(f"Status must be one of {valid_statuses}")

        return errors

    def validate_extracted_parameters(self, params: Dict[str, Any], intent: str) -> Dict[str, List[str]]:
        """
        Validate extracted parameters based on the intent

        Args:
            params: Dictionary of extracted parameters
            intent: The recognized intent type

        Returns:
            Dictionary with validation results (errors, warnings)
        """
        errors = {}
        warnings = {}

        # Validate based on intent type
        if intent in ['add_task', 'update_task']:
            if 'title' in params:
                title_errors = self.validate_task_title(params['title'])
                if title_errors:
                    errors['title'] = title_errors
            elif intent == 'add_task':
                errors['title'] = ["Task title is required for add_task intent"]

        if intent in ['complete_task', 'delete_task', 'update_task']:
            if 'task_id' in params:
                id_errors = self.validate_task_id(params['task_id'])
                if id_errors:
                    errors['task_id'] = id_errors
            else:
                errors['task_id'] = [f"Task ID is required for {intent} intent"]

        if intent == 'list_tasks':
            if 'status' in params:
                status_errors = self.validate_status(params['status'])
                if status_errors:
                    errors['status'] = status_errors

        # Validate description if present
        if 'description' in params:
            desc_errors = self.validate_task_description(params['description'])
            if desc_errors:
                errors['description'] = desc_errors

        # Validate user_id if present
        if 'user_id' in params:
            user_errors = self.validate_user_id(params['user_id'])
            if user_errors:
                errors['user_id'] = user_errors

        # Validate session_id if present
        if 'session_id' in params:
            session_errors = self.validate_session_id(params['session_id'])
            if session_errors:
                errors['session_id'] = session_errors

        return {
            'errors': errors,
            'warnings': warnings,
            'is_valid': len(errors) == 0
        }

    def validate_input_format(self, user_input: str) -> List[str]:
        """
        Validate the format of user input

        Args:
            user_input: The raw user input to validate

        Returns:
            List of validation errors (empty if valid)
        """
        errors = []

        if not user_input or len(user_input.strip()) == 0:
            errors.append("User input cannot be empty")

        if len(user_input) > 1000:
            errors.append("User input must be 1000 characters or less")

        return errors

    def validate_json_payload(self, payload: Dict[str, Any], required_fields: List[str]) -> List[str]:
        """
        Validate a JSON payload has required fields

        Args:
            payload: The JSON payload to validate
            required_fields: List of required field names

        Returns:
            List of validation errors (empty if valid)
        """
        errors = []

        for field in required_fields:
            if field not in payload:
                errors.append(f"Missing required field: {field}")
            elif payload[field] is None:
                errors.append(f"Field {field} cannot be null")

        return errors


# Global instance
validation_service = ValidationService()


def get_validation_service() -> ValidationService:
    """Get the global validation service instance"""
    return validation_service


def validate_extracted_parameters(params: Dict[str, Any], intent: str) -> Dict[str, List[str]]:
    """Convenience function to validate extracted parameters"""
    return validation_service.validate_extracted_parameters(params, intent)


def validate_task_title(title: str) -> List[str]:
    """Convenience function to validate task title"""
    return validation_service.validate_task_title(title)


def validate_task_description(description: str) -> List[str]:
    """Convenience function to validate task description"""
    return validation_service.validate_task_description(description)


def validate_task_id(task_id: Any) -> List[str]:
    """Convenience function to validate task ID"""
    return validation_service.validate_task_id(task_id)


def validate_user_id(user_id: str) -> List[str]:
    """Convenience function to validate user ID"""
    return validation_service.validate_user_id(user_id)


def validate_status(status: str) -> List[str]:
    """Convenience function to validate status"""
    return validation_service.validate_status(status)
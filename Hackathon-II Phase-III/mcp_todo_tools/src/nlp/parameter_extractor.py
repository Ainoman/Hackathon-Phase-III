"""
Parameter extraction module for the AI Task Agent
"""
import re
from typing import Dict, Any, Optional
from enum import Enum


class ParameterType(Enum):
    TASK_TITLE = "task_title"
    TASK_ID = "task_id"
    TASK_DESCRIPTION = "task_description"
    STATUS = "status"


class ParameterExtractor:
    """
    Extracts parameters from natural language input based on the detected intent
    """
    def __init__(self):
        # Task title extraction patterns
        self.title_patterns = [
            re.compile(r'(?:add|create|remember|need to|don\'?t forget|make a note to|put|add to my tasks?)\s+(.+?)(?:\s+to\s+my\s+list|$)', re.IGNORECASE),
            re.compile(r'(?:change|update|modify|rename|edit)\s+task\s+\d+\s+(?:to|as)\s+(.+)', re.IGNORECASE),
            re.compile(r'(?:change|update|modify|rename|edit)\s+task\s+\d+\s+(.+)', re.IGNORECASE),
        ]

        # Task ID extraction patterns
        self.id_patterns = [
            re.compile(r'(?:task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'#(\d+)', re.IGNORECASE),
        ]

        # Status extraction patterns
        self.status_patterns = [
            re.compile(r'(pending|current|active|incomplete)', re.IGNORECASE),
            re.compile(r'(completed|done|finished)', re.IGNORECASE),
            re.compile(r'(all|everything)', re.IGNORECASE),
        ]

    def extract_parameters(self, text: str, intent: str) -> Dict[str, Any]:
        """
        Extract parameters based on the detected intent

        Args:
            text: The original user input text
            intent: The recognized intent type

        Returns:
            Dictionary containing extracted parameters
        """
        params = {}

        if intent in ['add_task', 'update_task']:
            params.update(self._extract_task_details(text))
        elif intent in ['complete_task', 'delete_task', 'update_task']:
            params.update(self._extract_task_id(text))
        elif intent == 'list_tasks':
            params.update(self._extract_list_filters(text))

        return params

    def _extract_task_details(self, text: str) -> Dict[str, Any]:
        """
        Extract task title and description from text
        """
        params = {}

        # Look for task title using various patterns
        for pattern in self.title_patterns:
            match = pattern.search(text)
            if match:
                title = match.group(1).strip()
                # Clean up the title by removing trailing punctuation
                title = re.sub(r'[.!?]+$', '', title)
                params['title'] = title
                break

        # If no title found with patterns, try to extract from the end of the command
        if 'title' not in params:
            # Common prefixes that indicate the start of a task description
            prefixes = [
                r'add\s+', r'create\s+', r'remember\s+to\s+', r'i\s+need\s+to\s+',
                r'don\'?t\s+forget\s+to\s+', r'make\s+a\s+note\s+to\s+',
                r'put\s+', r'add\s+to\s+my\s+tasks?\s+', r'change\s+task\s+\d+\s+to\s+',
                r'update\s+task\s+\d+\s+to\s+', r'modify\s+task\s+\d+\s+to\s+',
                r'rename\s+task\s+\d+\s+to\s+', r'edit\s+task\s+\d+\s+to\s+'
            ]

            for prefix in prefixes:
                pattern = re.compile(prefix, re.IGNORECASE)
                match = pattern.search(text)
                if match:
                    # Extract everything after the prefix
                    title = text[match.end():].strip()
                    # Remove common trailing phrases
                    title = re.sub(r'\s+to\s+my\s+list$', '', title, flags=re.IGNORECASE)
                    title = re.sub(r'\s+on\s+my\s+list$', '', title, flags=re.IGNORECASE)
                    title = re.sub(r'\s+to\s+the\s+list$', '', title, flags=re.IGNORECASE)

                    if title:
                        params['title'] = title
                        break

        # Validate and clean the title
        if 'title' in params:
            params['title'] = self._clean_task_title(params['title'])

        return params

    def _extract_task_id(self, text: str) -> Dict[str, Any]:
        """
        Extract task ID from text
        """
        params = {}

        # Try to find task ID using patterns
        for pattern in self.id_patterns:
            match = pattern.search(text)
            if match:
                try:
                    task_id = int(match.group(1))
                    params['task_id'] = task_id
                    break
                except ValueError:
                    continue

        # If no ID found with patterns, look for numbers in the text
        if 'task_id' not in params:
            # Find all numbers in the text
            numbers = re.findall(r'\d+', text)
            for num_str in numbers:
                try:
                    num = int(num_str)
                    # Heuristic: if the number is reasonable for a task ID (not a year or random number)
                    if 1 <= num <= 10000:  # Reasonable upper bound for task IDs
                        params['task_id'] = num
                        break
                except ValueError:
                    continue

        return params

    def _extract_list_filters(self, text: str) -> Dict[str, Any]:
        """
        Extract filters for list tasks command
        """
        params = {'status': 'all'}  # Default to showing all tasks

        # Check for status-specific terms
        text_lower = text.lower()

        if any(term in text_lower for term in ['pending', 'current', 'active', 'incomplete', 'todo', 'to-do']):
            params['status'] = 'pending'
        elif any(term in text_lower for term in ['completed', 'done', 'finished', 'completed tasks']):
            params['status'] = 'completed'
        elif any(term in text_lower for term in ['all', 'everything', 'every', 'both']):
            params['status'] = 'all'

        return params

    def _clean_task_title(self, title: str) -> str:
        """
        Clean and normalize a task title
        """
        # Remove extra whitespace
        title = ' '.join(title.split())
        # Remove leading/trailing quotes
        title = title.strip('\'"')
        # Capitalize the first letter if it's a simple phrase
        if title and title[0].isalpha():
            title = title[0].upper() + title[1:] if len(title) > 1 else title.upper()
        return title

    def validate_parameters(self, params: Dict[str, Any], intent: str) -> Dict[str, list]:
        """
        Validate extracted parameters based on the intent

        Args:
            params: Dictionary of extracted parameters
            intent: The recognized intent type

        Returns:
            Dictionary with validation results (errors, warnings)
        """
        errors = []
        warnings = []

        if intent in ['add_task', 'update_task']:
            if 'title' in params:
                title = params['title']
                if not title or len(title.strip()) == 0:
                    errors.append("Task title cannot be empty")
                elif len(title) > 200:
                    errors.append("Task title must be 200 characters or less")
            else:
                if intent == 'add_task':
                    errors.append("Task title is required for add_task intent")

        if intent in ['complete_task', 'delete_task', 'update_task']:
            if 'task_id' not in params:
                errors.append(f"Task ID is required for {intent} intent")
            else:
                task_id = params['task_id']
                if not isinstance(task_id, int) or task_id <= 0:
                    errors.append("Task ID must be a positive integer")

        if intent == 'list_tasks':
            if 'status' in params:
                valid_statuses = ['all', 'pending', 'completed']
                if params['status'] not in valid_statuses:
                    errors.append(f"Status must be one of {valid_statuses}")

        return {
            'errors': errors,
            'warnings': warnings,
            'is_valid': len(errors) == 0
        }


# Global instance
parameter_extractor = ParameterExtractor()


def get_parameter_extractor() -> ParameterExtractor:
    """Get the global parameter extractor instance"""
    return parameter_extractor


def extract_parameters(text: str, intent: str) -> Dict[str, Any]:
    """Convenience function to extract parameters from text based on intent"""
    return parameter_extractor.extract_parameters(text, intent)


def validate_parameters(params: Dict[str, Any], intent: str) -> Dict[str, list]:
    """Convenience function to validate parameters"""
    return parameter_extractor.validate_parameters(params, intent)
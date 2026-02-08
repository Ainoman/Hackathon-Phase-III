"""
Regex patterns for intent recognition in the AI Task Agent
"""
import re
from enum import Enum
from typing import List, Dict, Pattern


class IntentType(Enum):
    ADD_TASK = "add_task"
    LIST_TASKS = "list_tasks"
    COMPLETE_TASK = "complete_task"
    DELETE_TASK = "delete_task"
    UPDATE_TASK = "update_task"
    UNKNOWN = "unknown"


class IntentPatterns:
    """
    Collection of regex patterns for recognizing different intents
    """
    def __init__(self):
        # Add Task Patterns
        self.add_task_patterns: List[Pattern] = [
            re.compile(r'add\s+(.+)', re.IGNORECASE),
            re.compile(r'create\s+(.+)', re.IGNORECASE),
            re.compile(r'remember\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'i\s+need\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'don\'?t\s+forget\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'make\s+a\s+note?\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'put\s+(.+)\s+on\s+my\s+list', re.IGNORECASE),
            re.compile(r'add\s+(.+)\s+to\s+my\s+tasks?', re.IGNORECASE),
        ]

        # List Tasks Patterns
        self.list_tasks_patterns: List[Pattern] = [
            re.compile(r'(show|what(\'?s|s?)|list|display|tell\s+me|get)\s+(my\s+)?(tasks?|todo|to-do|things|stuff)', re.IGNORECASE),
            re.compile(r'(show|what(\'?s|s?)|list|display|tell\s+me|get)\s+(my\s+)?(pending|current|active|incomplete)\s+(tasks?|todo|to-do)', re.IGNORECASE),
            re.compile(r'(show|what(\'?s|s?)|list|display|tell\s+me|get)\s+(my\s+)?(completed|done|finished)\s+(tasks?|todo|to-do)', re.IGNORECASE),
            re.compile(r'what\s+do\s+i\s+have\s+(to\s+do|left|still\s+to\s+do)', re.IGNORECASE),
            re.compile(r'do\s+i\s+have\s+anything\s+(to\s+do|left|still\s+to\s+do)', re.IGNORECASE),
            re.compile(r'view\s+(my\s+)?(tasks?|todo|to-do)', re.IGNORECASE),
        ]

        # Complete Task Patterns
        self.complete_task_patterns: List[Pattern] = [
            re.compile(r'mark\s+(task\s+)?(\d+)\s+(as\s+)?(done|complete|finished)', re.IGNORECASE),
            re.compile(r'complete\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'done\s+with\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'finish\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'check\s+off\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'cross\s+off\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'i\s+finished\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'task\s+(\d+)\s+(is\s+)?(done|complete|finished)', re.IGNORECASE),
        ]

        # Delete Task Patterns
        self.delete_task_patterns: List[Pattern] = [
            re.compile(r'delete\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'remove\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'cancel\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'get\s+rid\s+of\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'discard\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'eliminate\s+(task\s+)?(\d+)', re.IGNORECASE),
            re.compile(r'erase\s+(task\s+)?(\d+)', re.IGNORECASE),
        ]

        # Update Task Patterns
        self.update_task_patterns: List[Pattern] = [
            re.compile(r'change\s+(task\s+)?(\d+)\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'update\s+(task\s+)?(\d+)\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'modify\s+(task\s+)?(\d+)\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'rename\s+(task\s+)?(\d+)\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'edit\s+(task\s+)?(\d+)\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'change\s+(task\s+)?(\d+)(\s+.+)?\s+to\s+(.+)', re.IGNORECASE),
            re.compile(r'update\s+(task\s+)?(\d+)(\s+.+)?\s+to\s+(.+)', re.IGNORECASE),
        ]

        # Combined patterns dictionary
        self.patterns: Dict[IntentType, List[Pattern]] = {
            IntentType.ADD_TASK: self.add_task_patterns,
            IntentType.LIST_TASKS: self.list_tasks_patterns,
            IntentType.COMPLETE_TASK: self.complete_task_patterns,
            IntentType.DELETE_TASK: self.delete_task_patterns,
            IntentType.UPDATE_TASK: self.update_task_patterns,
        }

    def get_patterns_for_intent(self, intent_type: IntentType) -> List[Pattern]:
        """Get all patterns for a specific intent type"""
        return self.patterns.get(intent_type, [])

    def get_all_patterns(self) -> Dict[IntentType, List[Pattern]]:
        """Get all patterns organized by intent type"""
        return self.patterns


# Singleton instance
intent_patterns = IntentPatterns()


def get_intent_patterns() -> IntentPatterns:
    """Get the singleton instance of IntentPatterns"""
    return intent_patterns


def get_patterns_for_intent(intent_type: IntentType) -> List[Pattern]:
    """Helper function to get patterns for a specific intent type"""
    return intent_patterns.get_patterns_for_intent(intent_type)


def get_all_patterns() -> Dict[IntentType, List[Pattern]:
    """Helper function to get all patterns"""
    return intent_patterns.get_all_patterns()
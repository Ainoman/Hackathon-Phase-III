"""
Intent recognition engine for the AI Task Agent
"""
import re
from typing import Tuple, Optional
from enum import Enum
from .intent_patterns import IntentPatterns, IntentType, get_intent_patterns


class IntentRecognizer:
    """
    Pattern matching engine for identifying user intentions
    """
    def __init__(self):
        self.patterns: IntentPatterns = get_intent_patterns()

    def recognize_intent(self, text: str) -> Tuple[IntentType, Optional[dict]]:
        """
        Recognize the intent from the given text and extract relevant parameters

        Args:
            text: The user input text to analyze

        Returns:
            Tuple of (IntentType, extracted_parameters_dict)
        """
        # Clean the input text
        cleaned_text = self._clean_text(text)

        # Try each intent type in priority order
        for intent_type in [IntentType.ADD_TASK, IntentType.LIST_TASKS,
                           IntentType.COMPLETE_TASK, IntentType.DELETE_TASK,
                           IntentType.UPDATE_TASK]:

            result = self._match_intent(cleaned_text, intent_type)
            if result[0] != IntentType.UNKNOWN:
                return result

        # If no intent matched, return unknown
        return IntentType.UNKNOWN, {}

    def _clean_text(self, text: str) -> str:
        """
        Clean the input text for better matching
        """
        # Remove extra whitespace
        text = ' '.join(text.split())
        # Normalize common contractions and abbreviations
        text = text.replace("don't", "do not").replace("won't", "will not")
        text = text.replace("can't", "cannot").replace("n't", " not")
        return text.strip()

    def _match_intent(self, text: str, intent_type: IntentType) -> Tuple[IntentType, Optional[dict]]:
        """
        Try to match text against patterns for a specific intent type
        """
        patterns = self.patterns.get_patterns_for_intent(intent_type)

        for pattern in patterns:
            match = pattern.search(text)
            if match:
                # Extract parameters based on the intent type
                params = self._extract_parameters(match, intent_type)
                return intent_type, params

        # No match found for this intent type
        return IntentType.UNKNOWN, {}

    def _extract_parameters(self, match, intent_type: IntentType) -> dict:
        """
        Extract relevant parameters based on the intent type and regex match
        """
        groups = match.groups()

        if intent_type == IntentType.ADD_TASK:
            # Groups: (task_title,)
            if len(groups) >= 1 and groups[0]:
                return {"title": groups[0].strip()}

        elif intent_type == IntentType.LIST_TASKS:
            # Groups: (prefix, task_type) or (prefix, status, task_type)
            params = {}
            if len(groups) >= 2:
                # Check if second group is a status like "pending", "completed", etc.
                status_group = groups[1] if len(groups) > 1 else None
                if status_group and any(s in status_group.lower() for s in ['pending', 'current', 'active', 'incomplete']):
                    params['status'] = 'pending'
                elif status_group and any(s in status_group.lower() for s in ['completed', 'done', 'finished']):
                    params['status'] = 'completed'
                else:
                    params['status'] = 'all'
            else:
                params['status'] = 'all'
            return params

        elif intent_type == IntentType.COMPLETE_TASK:
            # Groups: (optional_task_prefix, task_id)
            if len(groups) >= 2 and groups[1]:
                try:
                    task_id = int(groups[1])
                    return {"task_id": task_id}
                except ValueError:
                    pass  # Not a valid task ID

        elif intent_type == IntentType.DELETE_TASK:
            # Groups: (optional_task_prefix, task_id)
            if len(groups) >= 2 and groups[1]:
                try:
                    task_id = int(groups[1])
                    return {"task_id": task_id}
                except ValueError:
                    pass  # Not a valid task ID

        elif intent_type == IntentType.UPDATE_TASK:
            # Groups: (optional_task_prefix, task_id, optional_middle, new_title)
            # We need to determine which group contains the new title
            if len(groups) >= 3:
                # Look for the last non-empty group which should be the new title
                for i in range(len(groups)-1, -1, -1):
                    if groups[i] and not groups[i].isdigit():
                        try:
                            # Try to extract task_id from other groups
                            task_id = None
                            for j, group in enumerate(groups):
                                if group and group.isdigit():
                                    task_id = int(group)
                                    break

                            if task_id is not None:
                                return {"task_id": task_id, "title": groups[i].strip()}
                        except ValueError:
                            pass

        return {}

    def get_confidence_score(self, text: str, intent_type: IntentType) -> float:
        """
        Calculate a confidence score for how well the text matches the intent type
        This is a simple heuristic based on pattern matching
        """
        patterns = self.patterns.get_patterns_for_intent(intent_type)
        max_score = 0

        for pattern in patterns:
            match = pattern.search(text)
            if match:
                # Score based on how much of the text was matched
                match_ratio = len(match.group(0)) / len(text) if text else 0
                # Also consider the specificity of the match
                pattern_complexity = len(pattern.pattern) / 10  # Normalize
                score = min(match_ratio + 0.1 * pattern_complexity, 1.0)
                max_score = max(max_score, score)

        return max_score


# Global instance
intent_recognizer = IntentRecognizer()


def get_intent_recognizer() -> IntentRecognizer:
    """Get the global intent recognizer instance"""
    return intent_recognizer


def recognize_intent(text: str) -> Tuple[IntentType, Optional[dict]]:
    """Convenience function to recognize intent from text"""
    return intent_recognizer.recognize_intent(text)


def get_confidence_score(text: str, intent_type: IntentType) -> float:
    """Get confidence score for a specific intent"""
    return intent_recognizer.get_confidence_score(text, intent_type)
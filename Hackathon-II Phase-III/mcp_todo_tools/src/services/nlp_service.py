"""
NLP Service for the AI Task Agent
Coordinates intent recognition and parameter extraction
"""
from typing import Tuple, Dict, Any, Optional
from enum import Enum
from ..nlp.intent_recognizer import IntentType, recognize_intent
from ..nlp.parameter_extractor import extract_parameters, validate_parameters
from ..logging_config import nlp_logger, log_nlp_processing
from ..exceptions import IntentRecognitionError, ParameterExtractionError


class NLPService:
    """
    Service class that coordinates intent recognition and parameter extraction
    """
    def __init__(self):
        self.name = "NLPService"

    async def process_text(self, text: str) -> Tuple[IntentType, Dict[str, Any]]:
        """
        Process text input to identify intent and extract parameters

        Args:
            text: The user input text to process

        Returns:
            Tuple of (IntentType, extracted_parameters_dict)

        Raises:
            IntentRecognitionError: If intent recognition fails
            ParameterExtractionError: If parameter extraction fails
        """
        try:
            # Recognize the intent
            intent_type, raw_params = recognize_intent(text)

            # If intent is unknown, try to extract parameters based on text structure
            if intent_type == IntentType.UNKNOWN:
                # Even for unknown intents, try to extract what we can
                params = self._extract_fallback_params(text)
            else:
                # Extract parameters based on recognized intent
                params = extract_parameters(text, intent_type.value)

                # Combine with any parameters from intent recognition
                params.update(raw_params)

            # Log the NLP processing
            log_nlp_processing(text, intent_type.value, params)

            # Validate the extracted parameters based on the intent
            validation_result = validate_parameters(params, intent_type.value)

            if not validation_result['is_valid']:
                # Log validation errors but don't necessarily fail - some parameters might be optional
                for error in validation_result['errors']:
                    nlp_logger.warning(f"Parameter validation error: {error}", extra={
                        "user_input": text,
                        "intent": intent_type.value,
                        "parameters": params
                    })

            return intent_type, params

        except Exception as e:
            nlp_logger.error(f"NLP processing failed: {str(e)}", extra={
                "user_input": text,
                "error": str(e)
            })
            raise IntentRecognitionError(f"Failed to process text: {str(e)}")

    def _extract_fallback_params(self, text: str) -> Dict[str, Any]:
        """
        Extract parameters as a fallback when intent is unknown
        """
        params = {}

        # Try to extract any numbers that might be task IDs
        import re
        numbers = re.findall(r'\d+', text)
        for num_str in numbers:
            try:
                num = int(num_str)
                if 1 <= num <= 10000:  # Reasonable upper bound for task IDs
                    params['task_id'] = num
                    break
            except ValueError:
                continue

        # If there's something that looks like a task title, add it
        if len(text.strip()) > 0 and 'task_id' not in params:
            # Clean up the text as a potential title
            title = text.strip()
            if len(title) <= 200:  # Reasonable title length
                params['title'] = title

        return params

    async def classify_intent_with_confidence(self, text: str) -> Tuple[IntentType, float, Dict[str, Any]]:
        """
        Classify intent and return confidence score along with parameters

        Args:
            text: The user input text to classify

        Returns:
            Tuple of (IntentType, confidence_score, extracted_parameters_dict)
        """
        from ..nlp.intent_recognizer import get_confidence_score

        # First, get the intent and parameters
        intent_type, params = await self.process_text(text)

        # Calculate confidence score for the recognized intent
        confidence = get_confidence_score(text, intent_type)

        return intent_type, confidence, params

    async def validate_extraction(self, text: str, expected_intent: IntentType) -> Dict[str, Any]:
        """
        Validate that the extraction matches expected intent (for testing purposes)

        Args:
            text: The user input text to validate
            expected_intent: The expected intent type

        Returns:
            Dictionary with validation results
        """
        intent_type, params = await self.process_text(text)

        return {
            "matched_expected": intent_type == expected_intent,
            "actual_intent": intent_type,
            "expected_intent": expected_intent,
            "extracted_params": params,
            "confidence": self._calculate_match_confidence(text, intent_type)
        }

    def _calculate_match_confidence(self, text: str, intent_type: IntentType) -> float:
        """
        Calculate confidence based on how well the text matches the intent
        """
        from ..nlp.intent_recognizer import get_confidence_score
        return get_confidence_score(text, intent_type)

    def get_supported_intents(self) -> list:
        """
        Get list of supported intent types
        """
        return [intent_type.value for intent_type in IntentType if intent_type != IntentType.UNKNOWN]


# Global instance
nlp_service = NLPService()


def get_nlp_service() -> NLPService:
    """Get the global NLP service instance"""
    return nlp_service


async def process_text(text: str) -> Tuple[IntentType, Dict[str, Any]]:
    """Convenience function to process text using the NLP service"""
    return await nlp_service.process_text(text)


async def classify_intent_with_confidence(text: str) -> Tuple[IntentType, float, Dict[str, Any]]:
    """Convenience function to classify intent with confidence score"""
    return await nlp_service.classify_intent_with_confidence(text)
"""
Input validation module for Number-to-Words Calculator
Validates and sanitizes user inputs before processing
"""

import re
import config


class InputValidator:
    """
    Validator class for input validation and type detection
    Ensures data integrity and prevents errors
    """
    
    def __init__(self):
        """Initialize validator with configuration settings"""
        self.max_number = config.MAX_NUMBER
        self.min_number = config.MIN_NUMBER
    
    def is_valid_number(self, input_value):
        """
        Check if input is a valid number
        
        Args:
            input_value: The input to validate
            
        Returns:
            bool: True if valid number, False otherwise
            
        Example:
            >>> validator.is_valid_number("123.45")
            True
        """
        try:
            num = float(input_value)
            return self.min_number <= num <= self.max_number
        except (ValueError, TypeError):
            return False
    
    def is_valid_text(self, input_value):
        """
        Check if input is valid text (contains letter characters)
        
        Args:
            input_value (str): The input to validate
            
        Returns:
            bool: True if valid text, False otherwise
            
        Example:
            >>> validator.is_valid_text("one hundred")
            True
        """
        if not isinstance(input_value, str):
            return False
        
        # Check if contains at least one letter
        if not re.search(r'[a-zA-Z]', input_value):
            return False
        
        # Check if input is not empty after stripping
        if not input_value.strip():
            return False
        
        return True
    
    def detect_input_type(self, input_value):
        """
        Automatically detect whether input is a number or text
        
        Args:
            input_value: The input to analyze
            
        Returns:
            str: 'number', 'text', or 'invalid'
            
        Example:
            >>> validator.detect_input_type("123")
            'number'
            >>> validator.detect_input_type("one hundred")
            'text'
        """
        # Empty input
        if not input_value or (isinstance(input_value, str) and not input_value.strip()):
            return 'invalid'
        
        # Try to parse as number
        if self.is_valid_number(input_value):
            return 'number'
        
        # Check if it's valid text
        if self.is_valid_text(input_value):
            return 'text'
        
        return 'invalid'
    
    def sanitize_input(self, input_value):
        """
        Clean and sanitize user input
        
        Args:
            input_value: The input to sanitize
            
        Returns:
            str: Cleaned input string
            
        Example:
            >>> validator.sanitize_input("  ONE hundred  ")
            'one hundred'
        """
        if not isinstance(input_value, str):
            return str(input_value)
        
        # Remove extra whitespace
        cleaned = ' '.join(input_value.strip().split())
        
        # Convert to lowercase for text processing
        cleaned = cleaned.lower()
        
        return cleaned
    
    def validate_and_prepare(self, input_value):
        """
        Complete validation and preparation pipeline
        Returns validated, sanitized input with type information
        
        Args:
            input_value: The input to process
            
        Returns:
            dict: Contains 'valid', 'type', 'cleaned_input', and 'error_message'
            
        Example:
            >>> validator.validate_and_prepare("123")
            {'valid': True, 'type': 'number', 'cleaned_input': '123', 'error_message': None}
        """
        result = {
            'valid': False,
            'type': None,
            'cleaned_input': None,
            'error_message': None
        }
        
        # Check for empty input
        if not input_value or (isinstance(input_value, str) and not input_value.strip()):
            result['error_message'] = 'Input cannot be empty'
            return result
        
        # Sanitize input
        cleaned = self.sanitize_input(input_value)
        result['cleaned_input'] = cleaned
        
        # Detect type
        input_type = self.detect_input_type(cleaned)
        result['type'] = input_type
        
        # Validate based on type
        if input_type == 'number':
            if self.is_valid_number(cleaned):
                result['valid'] = True
            else:
                result['error_message'] = f'Number must be between {self.min_number} and {self.max_number}'
        
        elif input_type == 'text':
            if self.is_valid_text(cleaned):
                result['valid'] = True
            else:
                result['error_message'] = 'Invalid text format'
        
        else:
            result['error_message'] = 'Unable to detect input type. Please enter a valid number or number words'
        
        return result
    
    def is_arithmetic_expression(self, input_value):
        """
        Check if input is an arithmetic expression
        
        Args:
            input_value (str): The input to validate
            
        Returns:
            bool: True if arithmetic expression, False otherwise
        """
        if not isinstance(input_value, str):
            return False
        
        # Check for math operators
        math_operators = ['+', '-', '*', '/', '×', '÷', '%', '^', 'plus', 'minus', 
                         'times', 'multiply', 'divide', 'add', 'subtract']
        
        input_lower = input_value.lower()
        
        # Check for operators
        has_operator = False
        for op in math_operators:
            if op in input_lower:
                has_operator = True
                break
        
        if not has_operator:
            return False
        
        # Check if it has at least two operands
        # Split by operators and count valid parts
        import re
        parts = re.split(r'[\+\-\*/]', input_lower)
        valid_parts = [p.strip() for p in parts if p.strip()]
        
        return len(valid_parts) >= 2


# Create a singleton instance for easy import
validator = InputValidator()

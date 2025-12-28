"""
Core conversion logic for Number-to-Words Calculator
Handles bidirectional conversion between numbers and words
Supports Nigerian currency (Naira and Kobo)
"""

from num2words import num2words
from word2number import w2n
import config


class NumberConverter:
    """
    Main converter class implementing bidirectional number/word conversion
    Uses Object-Oriented Programming for modularity and reusability
    """
    
    def __init__(self):
        """Initialize the converter with default settings"""
        self.max_number = config.MAX_NUMBER
        self.min_number = config.MIN_NUMBER
    
    def number_to_words(self, number, lang='en'):
        """
        Convert a number to its word representation
        
        Args:
            number (int/float): The number to convert
            lang (str): Language code (default: 'en')
            
        Returns:
            str: Word representation of the number
            
        Example:
            >>> converter.number_to_words(123)
            'one hundred twenty-three'
        """
        try:
            # Convert to float to handle both int and float inputs
            num = float(number)
            
            # Check if number is within acceptable range
            if num > self.max_number or num < self.min_number:
                return f"Error: Number must be between {self.min_number} and {self.max_number}"
            
            # Handle decimal numbers separately
            if '.' in str(number):
                return self._handle_decimal_to_words(num)
            
            # Convert integer to words
            result = num2words(int(num), lang=lang)
            return result
            
        except Exception as e:
            return f"Error converting number to words: {str(e)}"
    
    def words_to_number(self, text):
        """
        Convert words to their numeric representation
        
        Args:
            text (str): The text containing number words
            
        Returns:
            float/int: Numeric representation
            
        Example:
            >>> converter.words_to_number("one hundred twenty-three")
            123
        """
        try:
            # Clean the input text
            text = text.strip().lower()
            
            # Handle special cases for "point" in decimals
            if 'point' in text:
                return self._handle_decimal_words_to_number(text)
            
            # Use word2number library for conversion
            result = w2n.word_to_num(text)
            return result
            
        except Exception as e:
            return f"Error converting words to number: {str(e)}"
    
    def format_currency(self, number, currency='NGN'):
        """
        Format a number as Nigerian currency (Naira and Kobo)
        
        Args:
            number (float): The amount to format
            currency (str): Currency code (default: 'NGN' for Nigerian Naira)
            
        Returns:
            str: Currency representation in words
            
        Example:
            >>> converter.format_currency(1500.75)
            'one thousand five hundred naira and seventy-five kobo'
        """
        try:
            num = float(number)
            
            # Check if negative
            is_negative = num < 0
            num = abs(num)
            
            # Split into naira and kobo
            naira = int(num)
            kobo = round((num - naira) * 100)
            
            # Convert naira to words
            result = ""
            if is_negative:
                result = "minus "
            
            if naira > 0:
                result += num2words(naira, lang='en') + " " + config.CURRENCY_NAME
            else:
                result += "zero " + config.CURRENCY_NAME
            
            # Add kobo if present
            if kobo > 0:
                result += " and " + num2words(kobo, lang='en') + " " + config.CURRENCY_SUBUNIT
            
            return result
            
        except Exception as e:
            return f"Error formatting currency: {str(e)}"
    
    def _handle_decimal_to_words(self, number):
        """
        Handle decimal numbers by converting integer and fractional parts separately
        
        Args:
            number (float): Decimal number to convert
            
        Returns:
            str: Word representation with "point"
            
        Example:
            123.45 -> "one hundred twenty-three point four five"
        """
        try:
            # Split into integer and decimal parts
            parts = str(number).split('.')
            integer_part = int(parts[0])
            decimal_part = parts[1] if len(parts) > 1 else ""
            
            # Convert integer part
            result = num2words(integer_part, lang='en')
            
            # Add decimal part (digit by digit)
            if decimal_part:
                result += " point"
                for digit in decimal_part:
                    result += " " + num2words(int(digit), lang='en')
            
            return result
            
        except Exception as e:
            return f"Error handling decimal: {str(e)}"
    
    def _handle_decimal_words_to_number(self, text):
        """
        Handle conversion of decimal words to numbers
        
        Args:
            text (str): Text containing "point" for decimals
            
        Returns:
            float: Numeric representation
            
        Example:
            "one hundred twenty-three point four five" -> 123.45
        """
        try:
            # Split by "point"
            parts = text.split('point')
            
            # Convert integer part
            integer_part = w2n.word_to_num(parts[0].strip())
            
            # Convert decimal part (digit by digit)
            if len(parts) > 1:
                decimal_words = parts[1].strip().split()
                decimal_str = ""
                for word in decimal_words:
                    try:
                        digit = w2n.word_to_num(word)
                        decimal_str += str(digit)
                    except:
                        pass
                
                if decimal_str:
                    result = float(f"{integer_part}.{decimal_str}")
                    return result
            
            return integer_part
            
        except Exception as e:
            return f"Error handling decimal words: {str(e)}"
    
    def get_both_representations(self, input_value, input_type='auto'):
        """
        Get both number and word representations of input
        Useful for real-time dual display
        
        Args:
            input_value: The value to convert (number or text)
            input_type (str): 'number', 'text', or 'auto' for automatic detection
            
        Returns:
            dict: Contains 'number' and 'words' keys with representations
            
        Example:
            >>> converter.get_both_representations(123)
            {'number': 123, 'words': 'one hundred twenty-three'}
        """
        try:
            result = {
                'number': None,
                'words': None,
                'currency': None,
                'input_type': input_type
            }
            
            # Auto-detect input type
            if input_type == 'auto':
                try:
                    float(input_value)
                    input_type = 'number'
                except:
                    input_type = 'text'
            
            # Process based on type
            if input_type == 'number':
                result['number'] = float(input_value)
                result['words'] = self.number_to_words(input_value)
                result['currency'] = self.format_currency(input_value)
            else:
                result['words'] = input_value
                result['number'] = self.words_to_number(input_value)
                # Try to format as currency if successful conversion
                if isinstance(result['number'], (int, float)):
                    result['currency'] = self.format_currency(result['number'])
            
            return result
            
        except Exception as e:
            return {'error': str(e)}


# Create a singleton instance for easy import
converter = NumberConverter()

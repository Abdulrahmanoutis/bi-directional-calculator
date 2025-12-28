"""
Arithmetic calculator module for handling mathematical operations
Supports mixed input with numbers and words
"""

from services.converter import converter
import re


class ArithmeticCalculator:
    """
    Calculator class for performing arithmetic operations
    Supports mixed input: numbers, words, and combinations
    """
    
    def __init__(self):
        """Initialize the calculator"""
        self.operators = {
            'plus': '+',
            'add': '+',
            'sum': '+',
            'and': '+',
            'minus': '-',
            'subtract': '-',
            'difference': '-',
            'less': '-',
            'times': '*',
            'multiply': '*',
            'product': '*',
            'multiplied by': '*',
            'divide': '/',
            'divided by': '/',
            'over': '/',
            'mod': '%',
            'modulus': '%',
            'power': '**',
            'to the power of': '**',
            'raised to': '**'
        }
        
        self.operator_patterns = {
            r'\bplus\b|\badd\b|\bsum\b|\band\b': '+',
            r'\bminus\b|\bsubtract\b|\bdifference\b|\bless\b': '-',
            r'\btimes\b|\bmultiply\b|\bproduct\b|\bmultiplied by\b': '*',
            r'\bdivide\b|\bdivided by\b|\bover\b': '/',
            r'\bmod\b|\bmodulus\b': '%',
            r'\bpower\b|\bto the power of\b|\braised to\b': '**'
        }
    
    def has_arithmetic_operation(self, text):
        """
        Check if text contains arithmetic operations
        
        Args:
            text (str): Input text
            
        Returns:
            bool: True if contains arithmetic operations
        """
        if not isinstance(text, str):
            return False
        
        text_lower = text.lower()
        
        # Check for operator words
        for operator_word in self.operators.keys():
            if operator_word in text_lower:
                return True
        
        # Check for math symbols (+, -, *, /, %, ^)
        math_symbols = r'[\+\-\*/%\^]'
        if re.search(math_symbols, text):
            return True
        
        return False
    
    def extract_math_expression(self, text):
        """
        Extract mathematical expression from text
        
        Args:
            text (str): Input text
            
        Returns:
            tuple: (expression_string, original_parts)
        """
        # If text contains direct math symbols AND no letters (pure math expression), use it as-is
        math_symbols = r'[\+\-\*/%\^\(\)]'
        has_math_symbols = re.search(math_symbols, text)
        has_letters = re.search(r'[a-zA-Z]', text)
        
        if has_math_symbols and not has_letters:
            return text, [text]
        
        # Convert text to lowercase for processing
        text_lower = text.lower()
        
        # Replace word operators with symbols
        expression = text_lower
        
        # Handle multi-word operators first (longest first)
        multi_word_ops = [
            ('to the power of', '**'),
            ('divided by', '/'),
            ('multiplied by', '*'),
        ]
        
        for phrase, symbol in multi_word_ops:
            expression = expression.replace(phrase, symbol)
        
        # Then single word operators
        for word, symbol in self.operators.items():
            if ' ' in word:  # Skip multi-word operators already handled
                continue
            expression = re.sub(r'\b' + re.escape(word) + r'\b', symbol, expression)
        
        # Now convert number words to digits
        # We need to handle this carefully to convert multi-word numbers
        words = expression.split()
        result_parts = []
        i = 0
        while i < len(words):
            # Check if this word is an operator
            if words[i] in ['+', '-', '*', '/', '%', '**', '(', ')']:
                result_parts.append(words[i])
                i += 1
                continue
            
            # Try to find the longest sequence of words that forms a number
            found = False
            for j in range(min(3, len(words) - i), 0, -1):
                candidate = ' '.join(words[i:i+j])
                # Skip if candidate contains operators
                if any(op in candidate for op in ['+', '-', '*', '/', '%', '**', '(', ')']):
                    continue
                try:
                    num = converter.words_to_number(candidate)
                    if isinstance(num, (int, float)) and not isinstance(num, bool):
                        result_parts.append(str(num))
                        i += j
                        found = True
                        break
                except:
                    pass
            
            if not found:
                # If not a number word, keep as-is (might be part of expression)
                result_parts.append(words[i])
                i += 1
        
        expression_str = ' '.join(result_parts)
        
        return expression_str, [text]
    
    def evaluate_expression(self, expression):
        """
        Safely evaluate a mathematical expression
        
        Args:
            expression (str): Mathematical expression
            
        Returns:
            tuple: (result, error_message)
        """
        try:
            # Clean the expression
            expr = expression.strip()
            
            # Replace 'x' with '*' for multiplication
            expr = expr.replace('x', '*').replace('×', '*')
            
            # Replace '÷' with '/'
            expr = expr.replace('÷', '/')
            
            # Replace '^' with '**' for exponentiation
            expr = expr.replace('^', '**')
            
            # Validate expression for safety
            allowed_chars = set('0123456789.+-*/%() ')
            if not all(c in allowed_chars for c in expr.replace('**', '')):
                return None, "Expression contains invalid characters"
            
            # Check for division by zero
            if '/0' in expr or '/ 0' in expr:
                return None, "Cannot divide by zero"
            
            # Evaluate using Python's eval (with safety checks)
            # Note: In production, use a safer evaluation method
            result = eval(expr, {"__builtins__": {}}, {})
            
            # Round to reasonable precision
            if isinstance(result, float):
                result = round(result, 10)
                
                # Remove trailing zeros
                if result == int(result):
                    result = int(result)
            
            return result, None
            
        except ZeroDivisionError:
            return None, "Division by zero"
        except SyntaxError:
            return None, "Invalid mathematical expression"
        except Exception as e:
            return None, f"Error evaluating expression: {str(e)}"
    
    def calculate(self, input_text):
        """
        Main calculation method - handles mixed number/word expressions
        
        Args:
            input_text (str): User input (e.g., "200 plus three hundred")
            
        Returns:
            dict: Calculation results
        """
        result = {
            'success': False,
            'expression': '',
            'result': None,
            'result_words': '',
            'error': None,
            'steps': []
        }
        
        try:
            # Check if it's an arithmetic expression
            if not self.has_arithmetic_operation(input_text):
                result['error'] = "No arithmetic operation found"
                return result
            
            # Extract and convert to math expression
            expression, original_parts = self.extract_math_expression(input_text)
            result['expression'] = expression
            result['steps'].append(f"Parsed expression: {expression}")
            
            # Evaluate the expression
            calculation_result, error = self.evaluate_expression(expression)
            
            if error:
                result['error'] = error
                return result
            
            result['result'] = calculation_result
            result['steps'].append(f"Calculation result: {calculation_result}")
            
            # Convert result to words
            try:
                if isinstance(calculation_result, (int, float)):
                    result['result_words'] = converter.number_to_words(calculation_result)
                    result['steps'].append(f"In words: {result['result_words']}")
                else:
                    result['result_words'] = str(calculation_result)
            except Exception as e:
                result['result_words'] = str(calculation_result)
                result['steps'].append(f"Warning: Could not convert to words: {str(e)}")
            
            result['success'] = True
            
        except Exception as e:
            result['error'] = f"Calculation error: {str(e)}"
        
        return result


# Create a singleton instance
calculator = ArithmeticCalculator()
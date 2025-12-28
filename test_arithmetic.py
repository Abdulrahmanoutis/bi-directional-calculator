#!/usr/bin/env python3
"""
Test script for arithmetic functionality
"""

from services.calculator import calculator
from services.converter import converter

def test_arithmetic():
    """Test arithmetic calculations"""
    
    test_cases = [
        # (input, expected_result, description)
        ("200 + 300", 500, "Simple addition with numbers"),
        ("two hundred plus three hundred", 500, "Addition with words"),
        ("500 - 200", 300, "Simple subtraction"),
        ("five hundred minus two hundred", 300, "Subtraction with words"),
        ("100 * 5", 500, "Multiplication"),
        ("one hundred times five", 500, "Multiplication with words"),
        ("1000 / 2", 500, "Division"),
        ("one thousand divided by two", 500, "Division with words"),
        ("200 + three hundred - 100", 400, "Mixed operations"),
        ("ten plus twenty times three", 70, "Mixed with operator precedence"),
        ("(10 + 20) * 3", 90, "With parentheses"),
        ("100 mod 3", 1, "Modulo operation"),
        ("2 power 3", 8, "Exponentiation"),
        ("2 to the power of 3", 8, "Exponentiation with words"),
    ]
    
    print("🧪 Testing Arithmetic Calculator")
    print("=" * 50)
    
    passed = 0
    failed = 0
    
    for input_text, expected, description in test_cases:
        print(f"\nTest: {description}")
        print(f"Input: '{input_text}'")
        
        result = calculator.calculate(input_text)
        
        if result['success']:
            actual = result['result']
            if abs(actual - expected) < 0.0001:  # Handle floating point
                print(f"✅ PASS: Got {actual}")
                passed += 1
            else:
                print(f"❌ FAIL: Expected {expected}, got {actual}")
                failed += 1
        else:
            print(f"❌ FAIL: {result['error']}")
            failed += 1
            
        if result.get('steps'):
            print("Steps:", " → ".join(result['steps']))
    
    print("\n" + "=" * 50)
    print(f"Results: {passed} passed, {failed} failed")
    
    return passed, failed

def test_conversion():
    """Test bidirectional conversion"""
    
    test_cases = [
        ("123", "one hundred twenty-three"),
        ("one hundred twenty-three", 123),
        ("1000.50", "one thousand point five zero"),
        ("two thousand naira", 2000),
    ]
    
    print("\n🔢 Testing Bidirectional Conversion")
    print("=" * 50)
    
    for input_val, expected in test_cases:
        print(f"\nInput: '{input_val}'")
        
        if isinstance(input_val, str) and input_val.replace('.', '').isdigit():
            # Number to words
            result = converter.number_to_words(input_val)
            print(f"Words: {result}")
        else:
            # Words to number
            result = converter.words_to_number(input_val)
            print(f"Number: {result}")
    
    print("\n" + "=" * 50)

if __name__ == "__main__":
    print("🚀 Starting tests for Intelligent Calculator")
    print("=" * 50)
    
    test_arithmetic()
    test_conversion()
    
    print("\n✅ All tests completed!")
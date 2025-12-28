"""
API routes for the Number-to-Words Calculator
Handles all conversion requests and history management
"""

from flask import Blueprint, request, jsonify
import json
from services.converter import converter
from services.validator import validator
from services.spell_checker import spell_checker
from services.calculator import calculator
from models.history import history

# Create a Blueprint for API routes
api = Blueprint('api', __name__, url_prefix='/api')


@api.route('/convert', methods=['POST'])
def convert():
    """
    Main conversion endpoint - handles both number-to-words and words-to-number
    
    Expected JSON payload:
        {
            "input": "123" or "one hundred twenty-three",
            "input_type": "auto" (optional - can be "number", "text", or "auto")
        }
    
    Returns:
        JSON response with conversion results, currency format, and any corrections
    """
    try:
        # Get input from request
        data = request.get_json()
        
        if not data or 'input' not in data:
            return jsonify({
                'success': False,
                'error': 'No input provided'
            }), 400
        
        user_input = data.get('input', '').strip()
        input_type = data.get('input_type', 'auto')
        
        # Validate input is not empty
        if not user_input:
            return jsonify({
                'success': False,
                'error': 'Input cannot be empty'
            }), 400
        
        # Step 1: Check if it's an arithmetic expression
        if validator.is_arithmetic_expression(user_input):
            # Handle arithmetic calculation
            return handle_arithmetic(user_input)
        
        # Step 2: Validate input (for non-arithmetic)
        validation_result = validator.validate_and_prepare(user_input)
        
        if not validation_result['valid']:
            return jsonify({
                'success': False,
                'error': validation_result['error_message']
            }), 400
        
        cleaned_input = validation_result['cleaned_input']
        detected_type = validation_result['type']
        
        # Step 3: Apply spell checking if input is text
        spell_check_result = None
        corrections_made = []
        
        if detected_type == 'text':
            spell_check_result = spell_checker.correct_spelling(cleaned_input)
            if spell_check_result['was_corrected']:
                cleaned_input = spell_check_result['corrected_text']
                corrections_made = spell_check_result['corrections']
        
        # Step 4: Perform conversion
        conversion_result = converter.get_both_representations(cleaned_input, detected_type)
        
        # Check if conversion was successful
        if 'error' in conversion_result:
            return jsonify({
                'success': False,
                'error': conversion_result['error']
            }), 400
        
        # Step 5: Prepare response
        response_data = {
            'success': True,
            'input': user_input,
            'input_type': detected_type,
            'number': conversion_result['number'],
            'words': conversion_result['words'],
            'currency': conversion_result['currency'],
            'was_corrected': spell_check_result['was_corrected'] if spell_check_result else False,
            'corrections': corrections_made
        }
        
        # Step 6: Save to history
        try:
            history.add_conversion(
                input_value=user_input,
                input_type=detected_type,
                output_value=str(conversion_result['number']) if detected_type == 'text' else conversion_result['words'],
                output_type='number' if detected_type == 'text' else 'text',
                currency_format=conversion_result['currency'],
                was_corrected=spell_check_result['was_corrected'] if spell_check_result else False,
                corrections=json.dumps(corrections_made) if corrections_made else None
            )
        except Exception as e:
            # Log error but don't fail the request
            print(f"Error saving to history: {e}")
        
        return jsonify(response_data), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        }), 500


def handle_arithmetic(user_input):
    """
    Handle arithmetic calculation requests
    
    Args:
        user_input (str): Arithmetic expression
    
    Returns:
        JSON response with calculation results
    """
    try:
        # Perform calculation
        calc_result = calculator.calculate(user_input)
        
        if not calc_result['success']:
            return jsonify({
                'success': False,
                'error': calc_result['error']
            }), 400
        
        # Convert result to currency format
        currency_format = None
        if isinstance(calc_result['result'], (int, float)):
            currency_format = converter.format_currency(calc_result['result'])
        
        # Save to history
        try:
            history.add_conversion(
                input_value=user_input,
                input_type='arithmetic',
                output_value=str(calc_result['result']),
                output_type='number',
                currency_format=currency_format,
                was_corrected=False,
                corrections=None
            )
        except Exception as e:
            print(f"Error saving arithmetic to history: {e}")
        
        # Prepare response
        response_data = {
            'success': True,
            'input': user_input,
            'input_type': 'arithmetic',
            'number': calc_result['result'],
            'words': calc_result['result_words'],
            'currency': currency_format,
            'expression': calc_result['expression'],
            'steps': calc_result.get('steps', []),
            'was_corrected': False,
            'corrections': []
        }
        
        return jsonify(response_data), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Arithmetic calculation error: {str(e)}'
        }), 500


@api.route('/history', methods=['GET'])
def get_history():
    """
    Retrieve conversion history
    
    Query parameters:
        - limit: Number of records to retrieve (default: 50)
        - search: Search term (optional)
    
    Returns:
        JSON response with list of conversion records
    """
    try:
        limit = request.args.get('limit', 50, type=int)
        search_term = request.args.get('search', None)
        
        if search_term:
            records = history.search_conversions(search_term, limit)
        else:
            records = history.get_recent_conversions(limit)
        
        return jsonify({
            'success': True,
            'count': len(records),
            'history': records
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error retrieving history: {str(e)}'
        }), 500


@api.route('/history/<int:record_id>', methods=['GET'])
def get_history_record(record_id):
    """
    Retrieve a specific conversion record by ID
    
    Args:
        record_id: ID of the record to retrieve
    
    Returns:
        JSON response with the conversion record
    """
    try:
        record = history.get_conversion_by_id(record_id)
        
        if not record:
            return jsonify({
                'success': False,
                'error': 'Record not found'
            }), 404
        
        return jsonify({
            'success': True,
            'record': record
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error retrieving record: {str(e)}'
        }), 500


@api.route('/history/<int:record_id>', methods=['DELETE'])
def delete_history_record(record_id):
    """
    Delete a specific conversion record
    
    Args:
        record_id: ID of the record to delete
    
    Returns:
        JSON response confirming deletion
    """
    try:
        deleted = history.delete_conversion(record_id)
        
        if not deleted:
            return jsonify({
                'success': False,
                'error': 'Record not found'
            }), 404
        
        return jsonify({
            'success': True,
            'message': 'Record deleted successfully'
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error deleting record: {str(e)}'
        }), 500


@api.route('/history/clear', methods=['DELETE'])
def clear_history():
    """
    Clear all conversion history
    
    Returns:
        JSON response confirming how many records were deleted
    """
    try:
        count = history.clear_all_history()
        
        return jsonify({
            'success': True,
            'message': f'{count} records deleted',
            'count': count
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error clearing history: {str(e)}'
        }), 500


@api.route('/statistics', methods=['GET'])
def get_statistics():
    """
    Get statistics about conversion history
    
    Returns:
        JSON response with statistics
    """
    try:
        stats = history.get_statistics()
        
        return jsonify({
            'success': True,
            'statistics': stats
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error retrieving statistics: {str(e)}'
        }), 500


@api.route('/spell-check', methods=['POST'])
def spell_check():
    """
    Check spelling of number words and suggest corrections
    
    Expected JSON payload:
        {
            "text": "tree hundrd"
        }
    
    Returns:
        JSON response with corrections and suggestions
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'success': False,
                'error': 'No text provided'
            }), 400
        
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({
                'success': False,
                'error': 'Text cannot be empty'
            }), 400
        
        # Perform spell check
        result = spell_checker.correct_spelling(text)
        
        return jsonify({
            'success': True,
            'original': text,
            'corrected': result['corrected_text'],
            'was_corrected': result['was_corrected'],
            'corrections': result['corrections']
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error checking spelling: {str(e)}'
        }), 500


@api.route('/health', methods=['GET'])
def health_check():
    """
    Simple health check endpoint
    
    Returns:
        JSON response indicating service is running
    """
    return jsonify({
        'success': True,
        'status': 'healthy',
        'message': 'Number-to-Words Calculator API is running'
    }), 200

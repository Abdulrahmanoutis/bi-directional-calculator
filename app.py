"""
Main Flask application for Intelligent Bidirectional Number-to-Words Calculator
A final-year Computer Science project implementing rule-based conversion algorithms
"""

from flask import Flask, render_template
from routes.api_routes import api
import config

# Initialize Flask application
app = Flask(__name__)

# Load configuration
app.config['SECRET_KEY'] = config.SECRET_KEY
app.config['DEBUG'] = config.DEBUG

# Register API blueprint
app.register_blueprint(api)


@app.route('/')
def index():
    """
    Main page route - serves the calculator interface
    
    Returns:
        Rendered HTML template for the calculator
    """
    return render_template('index.html', 
                         title='Number-to-Words Calculator',
                         currency_symbol=config.CURRENCY_SYMBOL,
                         currency_name=config.CURRENCY_NAME)


@app.route('/history')
def history_page():
    """
    History page route - displays conversion history
    
    Returns:
        Rendered HTML template for history view
    """
    return render_template('history.html', 
                         title='Conversion History')


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('index.html', 
                         title='Number-to-Words Calculator',
                         error='Page not found'), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('index.html', 
                         title='Number-to-Words Calculator',
                         error='Internal server error'), 500


if __name__ == '__main__':
    # Run the Flask application
    # In production, use a proper WSGI server like Gunicorn
    app.run(host='0.0.0.0', port=5000, debug=config.DEBUG)

"""
Configuration file for the Number-to-Words Calculator
Contains application settings, database configuration, and constants
"""

import os

# Base directory of the application
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Database configuration
DATABASE_PATH = os.path.join(BASE_DIR, 'database', 'conversions.db')

# Flask configuration
SECRET_KEY = 'your-secret-key-change-in-production'
DEBUG = True

# Application settings
MAX_HISTORY_RECORDS = 50  # Maximum number of conversion records to store
SUPPORTED_LANGUAGES = ['en']  # Currently supporting English only

# Nigerian currency settings
CURRENCY_NAME = 'naira'
CURRENCY_SUBUNIT = 'kobo'
CURRENCY_SYMBOL = '₦'

# Number conversion limits
MAX_NUMBER = 999999999999  # Up to trillions
MIN_NUMBER = -999999999999

# Fuzzy matching threshold (0-100, higher = more strict)
FUZZY_MATCH_THRESHOLD = 70

"""
Database model for storing conversion history
Uses SQLite for lightweight, serverless storage
"""

import sqlite3
import os
from datetime import datetime
import config


class ConversionHistory:
    """
    OOP-based model for managing conversion history in SQLite database
    Implements CRUD operations for conversion records
    """
    
    def __init__(self):
        """Initialize database connection and create table if needed"""
        self.db_path = config.DATABASE_PATH
        self._ensure_database_exists()
        self._create_table()
    
    def _ensure_database_exists(self):
        """Ensure the database directory exists"""
        db_dir = os.path.dirname(self.db_path)
        if not os.path.exists(db_dir):
            os.makedirs(db_dir)
    
    def _get_connection(self):
        """
        Get a connection to the SQLite database
        
        Returns:
            sqlite3.Connection: Database connection object
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Access columns by name
        return conn
    
    def _create_table(self):
        """
        Create the conversions table if it doesn't exist
        
        Table schema:
            - id: Primary key (auto-increment)
            - input_value: User's original input
            - input_type: 'number' or 'text'
            - output_value: Converted result
            - output_type: Type of output
            - currency_format: Nigerian currency representation (optional)
            - was_corrected: Boolean indicating if spelling was corrected
            - corrections: JSON string of corrections made
            - timestamp: When the conversion was made
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS conversions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                input_value TEXT NOT NULL,
                input_type TEXT NOT NULL,
                output_value TEXT NOT NULL,
                output_type TEXT,
                currency_format TEXT,
                was_corrected INTEGER DEFAULT 0,
                corrections TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_conversion(self, input_value, input_type, output_value, output_type=None, 
                      currency_format=None, was_corrected=False, corrections=None):
        """
        Add a new conversion record to the database
        
        Args:
            input_value (str): Original user input
            input_type (str): Type of input ('number' or 'text')
            output_value (str): Converted result
            output_type (str): Type of output
            currency_format (str): Currency representation (optional)
            was_corrected (bool): Whether spelling was corrected
            corrections (str): JSON string of corrections made
            
        Returns:
            int: ID of the inserted record
            
        Example:
            >>> history.add_conversion('123', 'number', 'one hundred twenty-three', 'text')
            1
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO conversions 
            (input_value, input_type, output_value, output_type, currency_format, 
             was_corrected, corrections)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (input_value, input_type, output_value, output_type, currency_format,
              1 if was_corrected else 0, corrections))
        
        record_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return record_id
    
    def get_recent_conversions(self, limit=50):
        """
        Retrieve recent conversion records
        
        Args:
            limit (int): Maximum number of records to retrieve
            
        Returns:
            list: List of conversion records as dictionaries
            
        Example:
            >>> history.get_recent_conversions(10)
            [{'id': 1, 'input_value': '123', ...}, ...]
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM conversions 
            ORDER BY timestamp DESC 
            LIMIT ?
        ''', (limit,))
        
        rows = cursor.fetchall()
        conn.close()
        
        # Convert rows to list of dictionaries
        results = [dict(row) for row in rows]
        return results
    
    def get_conversion_by_id(self, record_id):
        """
        Retrieve a specific conversion record by ID
        
        Args:
            record_id (int): ID of the record to retrieve
            
        Returns:
            dict: Conversion record or None if not found
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM conversions WHERE id = ?', (record_id,))
        row = cursor.fetchone()
        conn.close()
        
        return dict(row) if row else None
    
    def delete_conversion(self, record_id):
        """
        Delete a specific conversion record
        
        Args:
            record_id (int): ID of the record to delete
            
        Returns:
            bool: True if deleted, False if not found
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM conversions WHERE id = ?', (record_id,))
        rows_affected = cursor.rowcount
        
        conn.commit()
        conn.close()
        
        return rows_affected > 0
    
    def clear_all_history(self):
        """
        Clear all conversion history
        
        Returns:
            int: Number of records deleted
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) as count FROM conversions')
        count = cursor.fetchone()['count']
        
        cursor.execute('DELETE FROM conversions')
        conn.commit()
        conn.close()
        
        return count
    
    def get_statistics(self):
        """
        Get basic statistics about conversion history
        
        Returns:
            dict: Statistics including total conversions, types breakdown, etc.
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Total conversions
        cursor.execute('SELECT COUNT(*) as total FROM conversions')
        total = cursor.fetchone()['total']
        
        # Count by input type
        cursor.execute('''
            SELECT input_type, COUNT(*) as count 
            FROM conversions 
            GROUP BY input_type
        ''')
        type_counts = {row['input_type']: row['count'] for row in cursor.fetchall()}
        
        # Count of corrected inputs
        cursor.execute('SELECT COUNT(*) as corrected FROM conversions WHERE was_corrected = 1')
        corrected_count = cursor.fetchone()['corrected']
        
        conn.close()
        
        return {
            'total_conversions': total,
            'by_type': type_counts,
            'corrected_count': corrected_count
        }
    
    def search_conversions(self, search_term, limit=20):
        """
        Search for conversions containing a specific term
        
        Args:
            search_term (str): Term to search for
            limit (int): Maximum results to return
            
        Returns:
            list: Matching conversion records
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        search_pattern = f'%{search_term}%'
        cursor.execute('''
            SELECT * FROM conversions 
            WHERE input_value LIKE ? OR output_value LIKE ?
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (search_pattern, search_pattern, limit))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]


# Create a singleton instance for easy import
history = ConversionHistory()

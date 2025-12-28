"""
Spell checking module using fuzzy string matching
Helps correct common misspellings in number words
"""

from fuzzywuzzy import fuzz, process
import config


class SpellChecker:
    """
    Spell checker class using fuzzy matching algorithms
    Corrects common misspellings of number words
    """
    
    def __init__(self):
        """Initialize spell checker with dictionary of valid number words"""
        self.threshold = config.FUZZY_MATCH_THRESHOLD
        
        # Dictionary of valid number words for fuzzy matching
        self.number_words = [
            # Basic numbers
            'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine',
            'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 
            'seventeen', 'eighteen', 'nineteen',
            
            # Tens
            'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety',
            
            # Large numbers
            'hundred', 'thousand', 'million', 'billion', 'trillion',
            
            # Connectors
            'and', 'point',
            
            # Currency related
            'naira', 'kobo'
        ]
    
    def correct_spelling(self, text):
        """
        Attempt to correct spelling errors in number words
        
        Args:
            text (str): Input text that may contain misspellings
            
        Returns:
            dict: Contains 'corrected_text', 'was_corrected', and 'corrections' list
            
        Example:
            >>> checker.correct_spelling("tree hundrd")
            {'corrected_text': 'three hundred', 'was_corrected': True, 
             'corrections': [('tree', 'three'), ('hundrd', 'hundred')]}
        """
        if not isinstance(text, str):
            return {
                'corrected_text': str(text),
                'was_corrected': False,
                'corrections': []
            }
        
        words = text.lower().split()
        corrected_words = []
        corrections = []
        was_corrected = False
        
        for word in words:
            # Clean the word of punctuation
            cleaned_word = word.strip('.,!?;:')
            
            # Skip if it's already a valid number word
            if cleaned_word in self.number_words:
                corrected_words.append(cleaned_word)
                continue
            
            # Try to find best match using fuzzy matching
            match = self._find_best_match(cleaned_word)
            
            if match and match != cleaned_word:
                corrected_words.append(match)
                corrections.append((cleaned_word, match))
                was_corrected = True
            else:
                corrected_words.append(cleaned_word)
        
        result = {
            'corrected_text': ' '.join(corrected_words),
            'was_corrected': was_corrected,
            'corrections': corrections
        }
        
        return result
    
    def _find_best_match(self, word):
        """
        Find the best matching number word using fuzzy string matching
        
        Args:
            word (str): Word to match
            
        Returns:
            str: Best matching word or original if no good match found
        """
        # Use fuzzywuzzy's process.extractOne to find best match
        match = process.extractOne(word, self.number_words, scorer=fuzz.ratio)
        
        if match and match[1] >= self.threshold:
            return match[0]
        
        return word
    
    def suggest_corrections(self, word, num_suggestions=3):
        """
        Suggest multiple possible corrections for a word
        
        Args:
            word (str): Word to get suggestions for
            num_suggestions (int): Number of suggestions to return
            
        Returns:
            list: List of tuples (suggestion, confidence_score)
            
        Example:
            >>> checker.suggest_corrections("fibe", 3)
            [('five', 75), ('nine', 50), ('fire', 40)]
        """
        if not isinstance(word, str):
            return []
        
        word = word.lower().strip()
        
        # Get top N matches
        matches = process.extract(word, self.number_words, limit=num_suggestions, scorer=fuzz.ratio)
        
        # Filter by threshold and return
        filtered_matches = [(match, score) for match, score in matches if score >= self.threshold]
        
        return filtered_matches
    
    def is_likely_misspelled(self, word):
        """
        Check if a word is likely misspelled
        
        Args:
            word (str): Word to check
            
        Returns:
            bool: True if likely misspelled, False otherwise
        """
        if not isinstance(word, str):
            return False
        
        word = word.lower().strip()
        
        # If exact match, not misspelled
        if word in self.number_words:
            return False
        
        # Check if close match exists
        match = process.extractOne(word, self.number_words, scorer=fuzz.ratio)
        
        if match and match[1] >= self.threshold:
            return True
        
        return False


# Create a singleton instance for easy import
spell_checker = SpellChecker()

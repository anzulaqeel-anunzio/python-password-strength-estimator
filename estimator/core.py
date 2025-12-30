# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import math
import re

class PasswordEstimator:
    @staticmethod
    def get_charset_size(password):
        has_lower = bool(re.search(r'[a-z]', password))
        has_upper = bool(re.search(r'[A-Z]', password))
        has_digit = bool(re.search(r'\d', password))
        has_special = bool(re.search(r'[^a-zA-Z0-9]', password))
        
        charset = 0
        if has_lower: charset += 26
        if has_upper: charset += 26
        if has_digit: charset += 10
        if has_special: charset += 32 # Approx special chars
        
        return charset

    @staticmethod
    def calculate_entropy(password):
        if not password:
            return 0
        
        charset_size = PasswordEstimator.get_charset_size(password)
        if charset_size == 0:
            return 0
            
        # Entropy = length * log2(charset_size)
        entropy = len(password) * math.log2(charset_size)
        return entropy

    @staticmethod
    def estimate(password):
        entropy = PasswordEstimator.calculate_entropy(password)
        
        # Rating based on entropy (bits)
        # < 28 bits: Very Weak
        # 28-35: Weak
        # 36-59: Reasonable
        # 60-127: Strong
        # 128+: Very Strong
        
        if entropy < 28:
            rating = "Very Weak"
        elif entropy < 36:
            rating = "Weak"
        elif entropy < 60:
            rating = "Reasonable"
        elif entropy < 128:
            rating = "Strong"
        else:
            rating = "Very Strong"
            
        return {
            'password': '*' * len(password), # Masked
            'length': len(password),
            'entropy': round(entropy, 2),
            'rating': rating
        }

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

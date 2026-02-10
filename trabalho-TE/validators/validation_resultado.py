"""
Encapsula o resultado de uma validação
"""

class ValidationResult:
    
    def __init__(self, is_valid, error_message=None):
        self.is_valid = is_valid
        self.error_message = error_message
    
    @staticmethod
    def success():
        return ValidationResult(True)
    
    @staticmethod
    def failure(message):
        return ValidationResult(False, message)
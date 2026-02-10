"""
Elo base do padrão Chain of Responsibility
"""

from abc import ABC, abstractmethod
from .validation_resultado import ValidationResult


class EloBase(ABC):
    """Classe abstrata para elos da cadeia de validação"""
    
    def __init__(self):
        self._proximo_elo = None
    
    def definir_proximo(self, elo):
        """Encadeia próximo validador"""
        self._proximo_elo = elo
        return elo
    
    def validar(self, model, action):
        """Valida e propaga pela cadeia"""
        resultado = self._verificar(model, action)
        
        if not resultado.is_valid:
            return resultado
        
        if self._proximo_elo:
            return self._proximo_elo.validar(model, action)
        
        return ValidationResult.success()
    
    @abstractmethod
    def _verificar(self, model, action):
        """Implementa validação específica do elo"""
        pass
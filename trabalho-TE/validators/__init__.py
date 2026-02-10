"""
Chain of Responsibility para validações do sistema
"""

from .elo_cadeia import criar_cadeia_validacao, criar_cadeia_customizada
from .validation_resultado import ValidationResult


class ValidationChainAdapter:
    """Adaptador: converte interface validate() para validar()"""
    
    def __init__(self, cadeia_elos):
        self.cadeia_elos = cadeia_elos
    
    def validate(self, model, action):
        return self.cadeia_elos.validar(model, action)


def create_validation_chain():
    """Cria a cadeia completa de validação"""
    cadeia = criar_cadeia_validacao()
    return ValidationChainAdapter(cadeia)


__all__ = [
    'criar_cadeia_validacao',
    'criar_cadeia_customizada', 
    'ValidationResult',
    'create_validation_chain'
]
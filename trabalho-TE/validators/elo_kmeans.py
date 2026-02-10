from .elo_base import EloBase
from .validation_resultado import ValidationResult


class EloModeloTreinado(EloBase):
    """Valida se K-means foi treinado"""
    
    def _verificar(self, model, action):
        if action in ['segment', 'save_cluster']:
            if not model.has_trained_model():
                return ValidationResult.failure("Treine o K-means primeiro!")
        
        return ValidationResult.success()
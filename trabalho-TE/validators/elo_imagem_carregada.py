from .elo_base import EloBase
from .validation_resultado import ValidationResult


class EloImagemCarregada(EloBase):
    """Valida se imagem foi carregada"""
    
    def _verificar(self, model, action):
        if action in ['collect_pixel', 'train', 'segment', 'save_cluster']:
            if not model.has_image():
                return ValidationResult.failure("Carregue uma imagem primeiro!")
        
        return ValidationResult.success()
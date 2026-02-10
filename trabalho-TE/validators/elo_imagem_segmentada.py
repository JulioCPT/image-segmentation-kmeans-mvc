from .elo_base import EloBase
from .validation_resultado import ValidationResult


class EloImagemSegmentada(EloBase):
    """Valida se imagem foi segmentada"""
    
    def _verificar(self, model, action):
        if action == 'save_cluster':
            if not model.has_segmentation():
                return ValidationResult.failure("Segmente a imagem primeiro!")
        
        return ValidationResult.success()
from .elo_base import EloBase
from .validation_resultado import ValidationResult


class EloPixelsMinimos(EloBase):
    """Valida quantidade mínima de pixels para treinar"""
    
    def __init__(self, pixels_minimos=2):
        super().__init__()
        self.pixels_minimos = pixels_minimos
    
    def _verificar(self, model, action):
        if action == 'train':
            quantidade = model.get_pixel_count()
            if quantidade < self.pixels_minimos:
                return ValidationResult.failure(
                    f"Colete pelo menos {self.pixels_minimos} pixels!\n"
                    f"Coletados: {quantidade}"
                )
        
        return ValidationResult.success()
"""
Fábrica da cadeia de validação
"""

from .elo_imagem_carregada import EloImagemCarregada
from .elo_pixels_carregados import EloPixelsMinimos
from .elo_kmeans import EloModeloTreinado
from .elo_imagem_segmentada import EloImagemSegmentada


def criar_cadeia_validacao():
    """
    Monta a cadeia de elos na ordem:
    Imagem → Pixels → Modelo → Segmentação
    """
    elo_imagem = EloImagemCarregada()
    elo_pixels = EloPixelsMinimos(pixels_minimos=2)
    elo_modelo = EloModeloTreinado()
    elo_segmentacao = EloImagemSegmentada()
    
    # Encadeia os elos
    elo_imagem.definir_proximo(elo_pixels) \
              .definir_proximo(elo_modelo) \
              .definir_proximo(elo_segmentacao)
    
    return elo_imagem


def criar_cadeia_customizada(lista_elos):
    """Cria cadeia com elos personalizados"""
    if not lista_elos:
        raise ValueError("Lista de elos vazia")
    
    for i in range(len(lista_elos) - 1):
        lista_elos[i].definir_proximo(lista_elos[i + 1])
    
    return lista_elos[0]
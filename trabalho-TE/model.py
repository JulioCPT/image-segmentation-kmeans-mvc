import numpy as np
from PIL import Image
from sklearn.cluster import KMeans

class ImageSegmentationModel:
    """Model: Responsável apenas pelos dados e lógica de negócio"""
    
    def __init__(self):
        self.original_image = None
        self.image_array = None
        self.collected_pixels = []
        self.kmeans = None
        self.labels_map = None

    def load_image(self, path):
        """Carrega imagem e reseta estado"""
        self.original_image = Image.open(path).convert('RGB')
        self.image_array = np.array(self.original_image)
        self.reset_state()
        return self.original_image
    
    def reset_state(self):
        """Limpa dados de treinamento e segmentação"""
        self.collected_pixels = []
        self.kmeans = None
        self.labels_map = None
    
    def add_pixel(self, x, y):
        """Adiciona pixel às amostras de treinamento"""
        if self.image_array is None:
            raise ValueError("Nenhuma imagem carregada")
        
        h, w = self.image_array.shape[:2]
        if not (0 <= x < w and 0 <= y < h):
            raise ValueError(f"Coordenadas fora da imagem: ({x}, {y})")
        
        color = tuple(self.image_array[y, x][:3])
        pixel_data = {'x': x, 'y': y, 'color': color}
        self.collected_pixels.append(pixel_data)
        
        return pixel_data
    
    def train_kmeans(self, n_clusters=2):
        """Treina K-means com os pixels coletados"""
        if len(self.collected_pixels) < n_clusters:
            raise ValueError(f"Necessário pelo menos {n_clusters} pixels. Coletados: {len(self.collected_pixels)}")
        
        X = np.array([pixel['color'] for pixel in self.collected_pixels])
        
        self.kmeans = KMeans(
            n_clusters=n_clusters,
            random_state=42,
            n_init=10,
            max_iter=300
        )
        self.kmeans.fit(X)
        
        return True
    
    def segment_image(self):
        """Segmenta a imagem usando K-means treinado"""
        if self.kmeans is None:
            raise ValueError("K-means não foi treinado")
        
        if self.image_array is None:
            raise ValueError("Nenhuma imagem carregada")
        
        h, w = self.image_array.shape[:2]
        image_2d = self.image_array.reshape(-1, 3)
        labels = self.kmeans.predict(image_2d)
        self.labels_map = labels.reshape(h, w)
        
        # Retorna imagem visual (0=preto, 255=branco)
        segmented_image = (self.labels_map * 255).astype(np.uint8)
        return segmented_image
    
    def get_cluster_image(self, cluster_id):
        """Retorna array com pixels do cluster específico"""
        if self.labels_map is None:
            raise ValueError("Imagem não foi segmentada")
        
        mask = (self.labels_map == cluster_id)
        result = np.zeros_like(self.image_array)
        result[mask] = self.image_array[mask]
        
        return result
    
    def save_cluster_image(self, path, cluster_id):
        """Salva imagem de um cluster específico"""
        cluster_array = self.get_cluster_image(cluster_id)
        Image.fromarray(cluster_array).save(path)
        return True
    
    # Métodos de consulta (getters)
    def has_image(self):
        return self.original_image is not None
    
    def has_pixels(self):
        return len(self.collected_pixels) > 0
    
    def has_trained_model(self):
        return self.kmeans is not None
    
    def has_segmentation(self):
        return self.labels_map is not None
    
    def get_pixel_count(self):
        return len(self.collected_pixels)
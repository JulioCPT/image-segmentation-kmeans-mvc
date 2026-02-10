from tkinter import filedialog, messagebox
from validators import create_validation_chain
from PIL import Image

class ImageSegmentationController:
    """
    Controller: Coordena Model e View.
    - Recebe eventos da View
    - Valida usando Chain of Responsibility
    - Chama Model para processar
    - Atualiza View com resultados
    """
    
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.validator_chain = create_validation_chain()
        self._register_callbacks()
    
    def _register_callbacks(self):
        self.view.set_load_image_callback(self.load_image)
        self.view.set_canvas_click_callback(self.canvas_clicked)
        self.view.set_train_callback(self.train_kmeans)
        self.view.set_segment_callback(self.segment_image)
        self.view.set_save_cluster_callback(self.save_cluster)
        self.view.set_clear_callback(self.clear_pixels)
    
    def load_image(self):
        file_path = filedialog.askopenfilename(
            title="Selecione uma imagem",
            filetypes=[("Imagens", "*.png *.jpg *.jpeg *.bmp"), ("Todos", "*.*")]
        )
        
        if not file_path:
            return
        
        try:
            image = self.model.load_image(file_path)
            self.view.display_image(image)
            self.view.clear_markers()
            self.view.clear_pixel_list()
            self.view.update_status(0)
            messagebox.showinfo("Sucesso", "Imagem carregada com sucesso!")
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao carregar imagem:\n{str(e)}")
    
    def canvas_clicked(self, event):
        validation = self.validator_chain.validate(self.model, 'collect_pixel')
        if not validation.is_valid:
            messagebox.showwarning("Aviso", validation.error_message)
            return
        
        try:
            x, y = self.view.get_canvas_coordinates(event)
            pixel_data = self.model.add_pixel(x, y)
            self.view.add_marker(x, y)
            self.view.add_pixel_to_list(pixel_data)
            self.view.update_status(self.model.get_pixel_count())
            
        except ValueError as e:
            messagebox.showwarning("Aviso", str(e))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao adicionar pixel:\n{str(e)}")
    
    def train_kmeans(self):
        validation = self.validator_chain.validate(self.model, 'train')
        if not validation.is_valid:
            messagebox.showwarning("Aviso", validation.error_message)
            return
        
        try:
            self.model.train_kmeans()
            messagebox.showinfo(
                "Sucesso",
                f"K-means treinado com sucesso!\n\n"
                f"Pixels usados: {self.model.get_pixel_count()}\n"
                f"Clusters: 2 (objeto e fundo)\n"
                f"Algoritmo: K-means não supervisionado\n\n"
                f"Agora você pode segmentar a imagem."
            )
            
        except ValueError as e:
            messagebox.showerror("Erro", str(e))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao treinar K-means:\n{str(e)}")
    
    def segment_image(self):
        validation = self.validator_chain.validate(self.model, 'segment')
        if not validation.is_valid:
            messagebox.showwarning("Aviso", validation.error_message)
            return
        
        try:
            # ✅ CORREÇÃO: Segmenta e exibe a imagem segmentada
            segmented_array = self.model.segment_image()
            segmented_image = Image.fromarray(segmented_array)
            self.view.display_image(segmented_image)
            
            messagebox.showinfo(
                "Sucesso",
                "Imagem segmentada com sucesso!\n\n"
                "Cluster 0 = Preto\n"
                "Cluster 1 = Branco\n\n"
                "Agora você pode salvar os clusters separadamente."
            )
            
        except ValueError as e:
            messagebox.showerror("Erro", str(e))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao segmentar imagem:\n{str(e)}")
    
    def save_cluster(self, cluster_id):
        validation = self.validator_chain.validate(self.model, 'save_cluster')
        if not validation.is_valid:
            messagebox.showwarning("Aviso", validation.error_message)
            return
        
        cluster_name = "Objeto" if cluster_id == 0 else "Fundo"
        file_path = filedialog.asksaveasfilename(
            title=f"Salvar {cluster_name} (Cluster {cluster_id})",
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("Todos", "*.*")]
        )
        
        if not file_path:
            return
        
        try:
            self.model.save_cluster_image(file_path, cluster_id)
            messagebox.showinfo(
                "Sucesso",
                f"{cluster_name} (Cluster {cluster_id}) salvo com sucesso!\n\n"
                f"Arquivo: {file_path}"
            )
            
        except ValueError as e:
            messagebox.showerror("Erro", str(e))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar cluster:\n{str(e)}")
    
    def clear_pixels(self):
        if not self.model.has_pixels():
            messagebox.showinfo("Informação", "Não há pixels para limpar.")
            return
        
        resposta = messagebox.askyesno(
            "Confirmação",
            f"Deseja realmente limpar todos os {self.model.get_pixel_count()} pixels coletados?\n\n"
            "Esta ação também resetará o treinamento e a segmentação."
        )
        
        if not resposta:
            return
        
        try:
            self.model.reset_state()
            self.view.clear_markers()
            self.view.clear_pixel_list()
            self.view.update_status(0)
            
            if self.model.has_image():
                self.view.display_image(self.model.original_image)
            
            messagebox.showinfo("Sucesso", "Pixels limpos com sucesso!")
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao limpar pixels:\n{str(e)}")
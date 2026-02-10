import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

class ImageSegmentationView:
    """View: Responsável apenas pela interface gráfica"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Segmento de Imagem - K-means")
        self.root.geometry("1200x800")
        
        # Estado visual
        self.canvas_image = None
        self.photo_image = None
        self.current_display_image = None
        self.markers = []
        
        # Callbacks para comunicação com Controller
        self.on_load_image_callback = None
        self.on_canvas_click_callback = None
        self.on_train_callback = None
        self.on_segment_callback = None
        self.on_save_cluster_callback = None
        self.on_clear_callback = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura toda a interface"""
        # Frame de controles
        control_frame = ttk.Frame(self.root, padding="10")
        control_frame.pack(side=tk.TOP, fill=tk.X)
        
        ttk.Button(control_frame, text="Carregar Imagem", 
                   command=self._handle_load_image).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Treinar K-means", 
                   command=self._handle_train).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Segmentar Imagem", 
                   command=self._handle_segment).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Salvar Objeto (Cluster 0)", 
                   command=lambda: self._handle_save_cluster(0)).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Salvar Fundo (Cluster 1)", 
                   command=lambda: self._handle_save_cluster(1)).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Limpar Pixels", 
                   command=self._handle_clear).pack(side=tk.LEFT, padx=5)
        
        # Label de status
        self.status_label = ttk.Label(control_frame, text="Pixels coletados: 0")
        self.status_label.pack(side=tk.LEFT, padx=20)
        
        # Canvas para imagem
        canvas_frame = ttk.Frame(self.root)
        canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.canvas = tk.Canvas(canvas_frame, bg='gray', cursor="crosshair")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self._handle_canvas_click)
        
        # Painel lateral com lista de pixels
        info_frame = ttk.Frame(self.root, padding="10")
        info_frame.pack(side=tk.RIGHT, fill=tk.Y)
        
        ttk.Label(info_frame, text="Pixels Coletados:", 
                  font=('Arial', 12, 'bold')).pack(anchor=tk.W, pady=5)
        
        list_frame = ttk.Frame(info_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        self.pixel_listbox = tk.Listbox(list_frame, width=30, height=25, 
                                        font=('Courier', 9))
        self.pixel_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        list_scroll = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, 
                                    command=self.pixel_listbox.yview)
        list_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.pixel_listbox.configure(yscrollcommand=list_scroll.set)
    
    # SETTERS DE CALLBACKS (Controller usa para registrar handlers)
    
    def set_load_image_callback(self, callback):
        self.on_load_image_callback = callback
    
    def set_canvas_click_callback(self, callback):
        self.on_canvas_click_callback = callback
    
    def set_train_callback(self, callback):
        self.on_train_callback = callback
    
    def set_segment_callback(self, callback):
        self.on_segment_callback = callback
    
    def set_save_cluster_callback(self, callback):
        self.on_save_cluster_callback = callback
    
    def set_clear_callback(self, callback):
        self.on_clear_callback = callback
    
    # HANDLERS INTERNOS (chamam callbacks) 
    
    def _handle_load_image(self):
        if self.on_load_image_callback:
            self.on_load_image_callback()
    
    def _handle_canvas_click(self, event):
        if self.on_canvas_click_callback:
            self.on_canvas_click_callback(event)
    
    def _handle_train(self):
        if self.on_train_callback:
            self.on_train_callback()
    
    def _handle_segment(self):
        if self.on_segment_callback:
            self.on_segment_callback()
    
    def _handle_save_cluster(self, cluster_id):
        if self.on_save_cluster_callback:
            self.on_save_cluster_callback(cluster_id)
    
    def _handle_clear(self):
        if self.on_clear_callback:
            self.on_clear_callback()
    
    # Métodos públicos (Controller usa para atualizar UI)
    
    def display_image(self, image):
        self.current_display_image = image.copy()
        self.photo_image = ImageTk.PhotoImage(self.current_display_image)
        self.canvas.delete("all")
        self.canvas_image = self.canvas.create_image(0, 0, anchor=tk.NW, 
                                                      image=self.photo_image)
        self.canvas.configure(scrollregion=self.canvas.bbox(tk.ALL))
    
    def add_marker(self, x, y):
        r = 5
        marker = self.canvas.create_oval(x-r, y-r, x+r, y+r, 
                                        outline='yellow', width=2, fill='red')
        self.markers.append(marker)
    
    def add_pixel_to_list(self, pixel_data):
        x, y = pixel_data['x'], pixel_data['y']
        r, g, b = pixel_data['color']
        text = f"({x:4d}, {y:4d}) RGB({r:3d}, {g:3d}, {b:3d})"
        self.pixel_listbox.insert(tk.END, text)
        self.pixel_listbox.see(tk.END)
    
    def update_status(self, count):       
        self.status_label.config(text=f"Pixels coletados: {count}")
    
    def clear_markers(self):  
        for marker in self.markers:
            self.canvas.delete(marker)
        self.markers = []
    
    def clear_pixel_list(self):
        
        self.pixel_listbox.delete(0, tk.END)
    
    def get_canvas_coordinates(self, event):
        """Converte coordenadas do evento para coordenadas da imagem"""
        x = int(self.canvas.canvasx(event.x))
        y = int(self.canvas.canvasy(event.y))
        return x, y
import tkinter as tk
from model import ImageSegmentationModel
from view import ImageSegmentationView
from controller import ImageSegmentationController


def main():
    root = tk.Tk()
    
    # MVC
    model = ImageSegmentationModel()
    view = ImageSegmentationView(root)
    controller = ImageSegmentationController(model, view)
    
    root.mainloop()


if __name__ == "__main__":
    main()
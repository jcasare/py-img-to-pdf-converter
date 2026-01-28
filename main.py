import tkinter as tk 
from tkinter import filedialog
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import os


class ImageToPDF:
    def __init__(self, root):
        """
        Initialize an instance of the ImageToPDF class.
        
        Args:
            root: The root of the tkinter application.
        
        Attributes:
            root: The root of the tkinter application.
            image_paths: A list of paths to the selected images.
            pdf_generated_name: A tkinter StringVar to store the name of the generated PDF.
            selected_imgs_list: A tkinter Listbox to display the selected images.
        """
        self.root = root
        self.image_paths = []
        self.pdf_generated_name = tk.StringVar()
        self.selected_imgs_list = tk.Listbox(self.root, selectmode=tk.MULTIPLE)
        
        self.init_ui()
        
     
    def init_ui(self):
        """
        Initialize the UI of the application.
        
        This method creates the following UI components:
        - A title label with the text "IMG to PDF Convert"
        - A button to select image(s)
        - A listbox to display the selected image(s)
        - A label and an entry field to input the PDF name
        - A button to convert the selected image(s) to a PDF
        """
        title = tk.Label(self.root, text="IMG to PDF Convert", font=("Helvetica", 16, "bold"))
        title.pack(pady=10)
        select_imgs_btn = tk.Button(self.root, text="Select Image(s)", command=self.select_imgs)
        select_imgs_btn.pack(pady=(0, 10))
        
        self.selected_imgs_list.pack(pady=(0, 10), padx=20, fill=tk.BOTH, expand=True)
        
        label = tk.Label(self.root, text="PDF Name:")
        label.pack()
        
        pdf_name_input = tk.Entry(self.root, textvariable=self.pdf_generated_name, width=30, justify='center')
        pdf_name_input.pack()
        
        convert_btn = tk.Button(self.root, text="Convert to PDF", command=self.convert_to_pdf)
        convert_btn.pack(pady=(20, 40))
        
    def select_imgs(self):
        """
        Opens a file dialog for the user to select image files.

        This method opens a file dialog with the title "Select Images" and
        file types of "Image files" (with extensions .jpg, .jpeg, and .png) and
        "All files" (with extension .*). The selected image paths are stored
        in the instance variable img_paths and then used to update the selected
        image listbox.

        Args:
            None

        Returns:
            None
        """
        self.img_paths = filedialog.askopenfilenames(title="Select Images", filetypes=(("Image files", "*.jpg *.jpeg *.png"), ("All files", "*.*")))
        self.update_img_list()
        
    def update_img_list(self):
        """
        Updates the selected image listbox with the selected images.

        This method deletes all items in the listbox and then inserts each
        selected image path into the listbox. The image path is split to
        get the file name only.

        Args:
            None

        Returns:
            None
        """
        self.selected_imgs_list.delete(0, tk.END)
        
        for img_path in self.img_paths:
            _, img_path = os.path.split(img_path)
            self.selected_imgs_list.insert(tk.END, img_path)
    
    def convert_to_pdf(self):
        """
        Converts the selected images to a PDF and saves it to a user-specified location.

        This method opens a file dialog for the user to select a save location
        and file name for the PDF. If the user cancels, the method returns
        immediately. The method then creates a PDF using the ReportLab
        library and draws each image on a separate page in the PDF.
        Finally, the method saves the PDF to the specified location and prints
        a message indicating the location of the saved PDF.

        Args:
            None

        Returns:
            None
        """
        if not self.img_paths:
            return
        
        # Let user choose save location
        default_name = self.pdf_generated_name.get() if self.pdf_generated_name.get() else "output"
        pdf_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            initialfile=default_name
        )
        
        if not pdf_path:  # User cancelled
            return
        
        pdf = canvas.Canvas(pdf_path, pagesize=(612, 792))
        
        for img_path in self.img_paths:
            image = Image.open(img_path)
            available_width = 540
            available_height = 720
            scale_factor = min(available_width/ image.width, available_height / image.height)
            new_width = int(image.width * scale_factor)
            new_height = int(image.height * scale_factor)
            x_center = (612 - new_width) / 2
            y_center = (792 - new_height) / 2
            
            pdf.setFillColor(colors.white)
            pdf.rect(0,0,612,792, fill=1)
            
            pdf.drawInlineImage(img_path, x_center, y_center, width=new_width, height=new_height)
            pdf.showPage()
        
        pdf.save()
        print(f"PDF saved to: {pdf_path}")
        
            

def main():
    """
    The main entry point of the application.

    This method creates a tkinter application window, sets its title and
    geometry, creates an instance of the ImageToPDF class, and starts
    the main event loop.

    Args:
        None

    Returns:
        None
    """
    root = tk.Tk()
    root.title("Image to PDF Convert")
    
    # Center the window
    window_width = 400
    window_height = 550
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    convert = ImageToPDF(root)
    root.mainloop()
        
if __name__ == "__main__":
    main()            
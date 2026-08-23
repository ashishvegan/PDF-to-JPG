import os
import tkinter as tk
from tkinter import filedialog, messagebox
from pdf2image import convert_from_path

POPPLER_PATH = r"C:\poppler\Library\bin"  # adjust if different

def convert_pdfs_to_jpg():
    root = tk.Tk()
    root.withdraw()  # Hide main window

    folder_path = filedialog.askdirectory(
        title="Select Folder Containing PDF Files"
    )

    if not folder_path:
        messagebox.showwarning("Cancelled", "No folder selected!")
        return

    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")]

    if not pdf_files:
        messagebox.showinfo("No PDFs", "No PDF files found in selected folder.")
        return

    for pdf in pdf_files:
        pdf_path = os.path.join(folder_path, pdf)
        output_dir = os.path.join(folder_path, os.path.splitext(pdf)[0])
        os.makedirs(output_dir, exist_ok=True)

        try:
            images = convert_from_path(
                pdf_path,
                dpi=300,
                poppler_path=POPPLER_PATH
            )

            for i, image in enumerate(images):
                image.save(
                    os.path.join(output_dir, f"page_{i+1}.jpg"),
                    "JPEG"
                )

        except Exception as e:
            messagebox.showerror("Error", f"Failed to convert {pdf}\n{e}")
            return

    messagebox.showinfo(
        "Success",
        "All PDFs converted to JPG successfully!"
    )

if __name__ == "__main__":
    convert_pdfs_to_jpg()

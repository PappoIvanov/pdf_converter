import tkinter as tk
import subprocess
import os
from tkinterdnd2 import TkinterDnD, DND_FILES

def main():
    root = TkinterDnD.Tk()
    root.title("DOCX to PDF Converter")
    root.geometry("800x600")
    root.resizable(False, False)

    def convert_file(event):
        file_path = event.data.strip().strip("{}")

        if not file_path.endswith(".docx"):
            label.config(text="Error: Only .docx files are convertable in this app!", bg="#E74C3C")
            return
        
        label.config(text="Converting...", bg="#F39C12")
        root.update()

        soffice = r"C:\Program Files\LibreOffice\program\soffice.exe"
        output_dir = os.path.dirname(file_path)

        try:
            subprocess.run([soffice, "--headless", "--convert-to", "pdf", file_path, "--outdir", output_dir], check=True)
            label.config(text="Done! PDF created!", bg="#27AE60")
        except Exception as e:
            label.config(text=f"Error: {e}", bg="#E74C3C")

    label = tk.Label(
        root,
        text="Drop .docx file here",
        bg="#FF0000",
        fg="white",
        font=("Arial", 14, "bold"),
        width=30,
        height=8,
        relief="flat"
    )
    label.pack(expand=True)

    label.drop_target_register(DND_FILES)
    label.dnd_bind("<<Drop>>", convert_file)

    root.mainloop()


main()
import tkinter as tk
import subprocess
import os
import ftfy
import threading
from tkinterdnd2 import TkinterDnD, DND_FILES
from docling.document_converter import DocumentConverter

def main():
    root = TkinterDnD.Tk()
    root.title("PDF to MD or DOCX to PDF Converter")
    root.geometry("800x600")
    root.resizable(False, False)

    mode = tk.StringVar(value="DOCX -> PDF")
    dropdown = tk.OptionMenu(root, mode, "PDF -> MD", "DOCX -> PDF")
    dropdown.config(font=("Arial", 12))
    dropdown.pack(pady=10)

    def convert_file(event):
        file_path = event.data.strip().strip("{}")
        select_mode = mode.get()

        if select_mode == "DOCX -> PDF":
            if not file_path.endswith(".docx"):
                label.config(text="Error: Only .docx files!", bg="#E74C3C")
                return
            label.config(text="Converting...", bg="#F39C12")
            root.update()
            soffice = r"C:\Program Files\LibreOffice\program\soffice.exe"
            output_dir = os.path.dirname(file_path)
            try:
                subprocess.run(
                    [soffice, "--headless", "--convert-to", "pdf:writer_pdf_Export:EmbedStandardFonts=true", file_path, "--outdir", output_dir],
                    check=True,
                    creationflags=subprocess.CREATE_NO_WINDOW
                    )
                label.config(text="Done! PDF created", bg="#27AE60")
            except Exception as e:
                label.config(text=f"Error: {e}", bg="#E74C3C")
        
        if select_mode == "PDF -> MD":
            if not file_path.endswith(".pdf"):
                label.config(text="Error: Only .pdf files!", bg="#E74C3C")
                return
            thread = threading.Thread(target=convert_pdf_to_md, args=(file_path,))
            thread.start()

    def convert_pdf_to_md(file_path):
        label.config(text="Converting...", bg="#F39C12")
        root.update()

        try:
            converter = DocumentConverter()
            result = converter.convert(file_path)
            md_content = result.document.export_to_markdown()
            md_content = ftfy.fix_text(md_content)

            output_path = os.path.splitext(file_path)[0] + ".md"
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(md_content)
            
            label.config(text="Done! MD file created!", bg="#27AE60")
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
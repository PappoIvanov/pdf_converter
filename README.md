# DOCX to PDF and PDF to MD converter

## Description
A simple desktop application that converts .docx files to PDF of PDF files to Markdown (.md).
Built with Python, LibreOffice and Docling.

## How to use
1. Run the application via converter.bat or terminal.
2. Select the conversion mode from the dropdown menu:
    - DOCX -> PDF
    - PDF -> MD
3. Drag and drop the file onto the red area.
3. The converted file will be created in the same folder as the original file.

## Requirements

### Python 3.11 or newer

### Python packages
Install all required packages with:
pip install -r requirements.txt

### Extrenal tools
- [LibreOffice](https://www.libreoffice.org/download/download-libreoffice/) - must be installed at C:\Program Files\LibreOffice\

## Installation
1. Clone the repository
2. Install Python 3.11+
3. Install Python packages: py -3.11 -m pip install -r requirements.txt
4. Install LibreOffice
5. Run: converter.bat or py -3.11 pdf_converter.py

## Notes
- DOCX -> PDF requires LibreOffice
- PDF -> MD uses Docling (downloads AI models on first run, requires internet)
- The converted file is saved in the same folder as the original file
- Teseted on Windows 10 with Python 3.11.9
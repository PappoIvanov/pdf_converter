# DOCX to PDF converter

## Description
A simple desktop application that converts .docx files to PDF.
Built with Python and LibreOffice.

## How to use
1. Run the application.
2. Drag and drop a .docx file onto the blue area
3. The PDF file will be created in the same folder as the original file

## Requirements

### Python packages
Install all required packages with:
pip install -r requirements.txt

### Extrenal tools
- [LibreOffice](https://www.libreoffice.org/download/download-libreoffice/) - must be installed at C:\Program Files\LibreOffice\

## Installation
1. Clone the repository
2. Install Python packages: pip install -r requirements.txt
3. Install LibreOffice
4. Run: py pdf_convert.py in terminal

## Notes
- Only .docx files are supposed
- The PDF is saved in the same folder as the original .docx file
- Teseted on Windows 10 with Python 3.9.7
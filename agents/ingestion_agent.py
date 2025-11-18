import os
from PyPDF2 import PdfReader

def extract_text(path: str) -> str:
    path = os.path.abspath(path)
    ext = os.path.splitext(path)[1].lower()
    if ext == ".txt":
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    if ext == ".pdf":
        try:
            reader = PdfReader(path)
            pages = [p.extract_text() or "" for p in reader.pages]
            return "\n".join(pages)
        except Exception as e:
            return ""
    if ext in [".docx", ".doc"]:
        try:
            import docx2txt
            return docx2txt.process(path) or ""
        except Exception:
            return ""
    
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

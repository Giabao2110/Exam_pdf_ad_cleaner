import fitz
from PIL import Image
from typing import List, Tuple
from pathlib import Path
from .config import CleanerPreset
from .cleaner import clean_pdf_text

def render_pdf_to_images(pdf_path: str | Path, dpi: int = 220, preset: CleanerPreset = None) -> Tuple[List[Image.Image], List[Tuple[float, float]]]:
    """
    Renders a PDF to a list of PIL Images, and returns them along with their original page sizes (width, height) in points.
    If preset is provided, text watermarks will be removed from the PDF objects before rendering.
    """
    doc = fitz.open(str(pdf_path))
    
    if preset:
        clean_pdf_text(doc, preset)
        
    images = []
    page_sizes = []
    
    zoom = dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)
    
    for page in doc:
        rect = page.rect
        page_sizes.append((rect.width, rect.height))
        
        pix = page.get_pixmap(matrix=mat, alpha=False)
        mode = "RGB" if pix.n == 3 else "RGBA"
        
        # In newer PyMuPDF versions, n might be 1, 2, 3, or 4.
        if pix.n == 1:
            mode = "L"
        elif pix.n == 2:
            mode = "LA"
        
        img = Image.frombytes(mode, [pix.width, pix.height], pix.samples)
        if mode != "RGB":
            img = img.convert("RGB")
            
        images.append(img)
        
    doc.close()
    return images, page_sizes

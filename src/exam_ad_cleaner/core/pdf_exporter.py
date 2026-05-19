import fitz
from PIL import Image
from typing import List, Tuple
from pathlib import Path
import io

def export_images_to_pdf(cleaned_images: List[Image.Image], original_page_sizes: List[Tuple[float, float]], output_pdf: str | Path):
    """
    Exports cleaned PIL images to a new PDF, maintaining original page dimensions.
    """
    doc = fitz.open()
    
    for img, (width, height) in zip(cleaned_images, original_page_sizes):
        page = doc.new_page(width=width, height=height)
        
        img_bytes_io = io.BytesIO()
        img.save(img_bytes_io, format="JPEG", quality=95)
        img_bytes = img_bytes_io.getvalue()
        
        rect = fitz.Rect(0, 0, width, height)
        page.insert_image(rect, stream=img_bytes)
        
    doc.save(str(output_pdf), garbage=4, deflate=True)
    doc.close()

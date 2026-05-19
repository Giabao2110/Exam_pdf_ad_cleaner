from docx import Document
from docx.shared import Pt, Inches
from PIL import Image
from typing import List, Tuple
from pathlib import Path
import io

def export_images_to_docx(cleaned_images: List[Image.Image], original_page_sizes: List[Tuple[float, float]], output_docx: str | Path):
    """
    Exports cleaned PIL images to a DOCX file.
    """
    doc = Document()
    
    # Remove default margins for the first section
    section = doc.sections[0]
    section.top_margin = Pt(0)
    section.bottom_margin = Pt(0)
    section.left_margin = Pt(0)
    section.right_margin = Pt(0)
    
    for i, (img, (width, height)) in enumerate(zip(cleaned_images, original_page_sizes)):
        width_in = width / 72.0
        height_in = height / 72.0
        
        section = doc.sections[-1]
        section.page_width = Inches(width_in)
        section.page_height = Inches(height_in)
        
        img_bytes_io = io.BytesIO()
        img.save(img_bytes_io, format="JPEG", quality=95)
        img_bytes_io.seek(0)
        
        p = doc.add_paragraph()
        p.alignment = 1 # Center
        r = p.add_run()
        r.add_picture(img_bytes_io, width=Inches(width_in), height=Inches(height_in))
        
        if i < len(cleaned_images) - 1:
            doc.add_section()
            new_section = doc.sections[-1]
            new_section.top_margin = Pt(0)
            new_section.bottom_margin = Pt(0)
            new_section.left_margin = Pt(0)
            new_section.right_margin = Pt(0)
            
    doc.save(str(output_docx))

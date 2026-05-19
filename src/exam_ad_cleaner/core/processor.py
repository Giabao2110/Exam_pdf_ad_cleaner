import os
from pathlib import Path
from typing import Optional
import time

from .config import CleanerPreset
from .renderer import render_pdf_to_images
from .cleaner import clean_page_image
from .pdf_exporter import export_images_to_pdf
from .docx_exporter import export_images_to_docx
from .path_utils import get_safe_output_path
from .logging_utils import setup_logger

logger = setup_logger()

def process_pdf(pdf_path: str | Path, output_dir: str | Path, preset: CleanerPreset, export_pdf: bool = True, export_docx: bool = True, dpi: int = 220):
    pdf_path = Path(pdf_path)
    output_dir = Path(output_dir)
    
    logger.info(f"Processing: {pdf_path.name} (DPI: {dpi})")
    start_time = time.time()
    
    try:
        logger.info("  Rendering PDF to images...")
        images, page_sizes = render_pdf_to_images(pdf_path, dpi=dpi, preset=preset)
        
        logger.info("  Cleaning pages...")
        cleaned_images = []
        for i, img in enumerate(images):
            page_num = i + 1
            cleaned = clean_page_image(img, preset, page_num)
            cleaned_images.append(cleaned)
            
        if export_pdf:
            pdf_out = get_safe_output_path(pdf_path, output_dir, "_cleaned")
            logger.info(f"  Exporting PDF to {pdf_out.name}...")
            export_images_to_pdf(cleaned_images, page_sizes, pdf_out)
            
        if export_docx:
            docx_path = pdf_path.with_suffix(".docx")
            docx_out = get_safe_output_path(docx_path, output_dir, "_cleaned")
            logger.info(f"  Exporting DOCX to {docx_out.name}...")
            export_images_to_docx(cleaned_images, page_sizes, docx_out)
            
        duration = time.time() - start_time
        logger.info(f"  Done in {duration:.2f}s")
        
    except Exception as e:
        logger.error(f"Failed to process {pdf_path.name}: {str(e)}", exc_info=True)

def process_folder(input_dir: str | Path, output_dir: str | Path, preset: CleanerPreset, export_pdf: bool = True, export_docx: bool = True, dpi: int = 220):
    input_dir = Path(input_dir)
    
    if not input_dir.is_dir():
        logger.error(f"Input directory does not exist: {input_dir}")
        return
        
    pdf_files = list(input_dir.glob("*.pdf"))
    if not pdf_files:
        logger.warning(f"No PDF files found in {input_dir}")
        return
        
    logger.info(f"Found {len(pdf_files)} PDF files in {input_dir}")
    
    for pdf in pdf_files:
        process_pdf(pdf, output_dir, preset, export_pdf, export_docx, dpi)

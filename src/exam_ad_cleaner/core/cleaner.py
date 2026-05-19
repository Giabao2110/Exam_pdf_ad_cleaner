from PIL import Image
import fitz
from .config import CleanerPreset, RectangleZone, PolygonZone, ThresholdZone, ColorMaskZone
from .image_utils import apply_rectangle_zone, apply_polygon_zone, apply_threshold_zone, apply_color_mask_zone

def clean_pdf_text(doc: fitz.Document, preset: CleanerPreset):
    """
    Cleans text objects directly in the PDF before rendering.
    This prevents cutting into main text when watermarks overlap it.
    """
    if not preset.text_patterns or not preset.text_patterns.enabled:
        return
        
    texts_to_remove = preset.text_patterns.remove_if_contains
    
    for page in doc:
        for text in texts_to_remove:
            bboxes = page.search_for(text)
            for rect in bboxes:
                # add_redact_annot with fill=None removes the text object without leaving a visible box
                page.add_redact_annot(rect, fill=None)
                
        page.apply_redactions()

def clean_page_image(image: Image.Image, preset: CleanerPreset, page_num: int = 1, filename: str = "") -> Image.Image:
    """
    Applies the configured cleanup zones to a PIL image.
    Returns the cleaned image (a copy).
    """
    cleaned_img = image.copy()
    
    for zone in preset.cleanup_zones:
        # Check if this zone should be applied to the current page
        if zone.pages is not None and page_num not in zone.pages:
            continue
            
        # Check if this zone should be applied to the current file
        if zone.apply_files_contains is not None and filename:
            if not any(f_str in filename for f_str in zone.apply_files_contains):
                continue
            
        if isinstance(zone, RectangleZone):
            apply_rectangle_zone(cleaned_img, zone)
        elif isinstance(zone, PolygonZone):
            apply_polygon_zone(cleaned_img, zone)
        elif isinstance(zone, ThresholdZone):
            apply_threshold_zone(cleaned_img, zone)
        elif isinstance(zone, ColorMaskZone):
            apply_color_mask_zone(cleaned_img, zone)
            
    return cleaned_img

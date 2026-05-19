from PIL import Image, ImageDraw
from typing import Tuple
from .config import RectangleZone, PolygonZone

def relative_to_absolute(width: int, height: int, x: float, y: float) -> Tuple[int, int]:
    return int(x * width), int(y * height)

def apply_rectangle_zone(image: Image.Image, zone: RectangleZone):
    if not zone.enabled:
        return
    draw = ImageDraw.Draw(image)
    width, height = image.size
    
    x1, y1 = relative_to_absolute(width, height, zone.x1, zone.y1)
    x2, y2 = relative_to_absolute(width, height, zone.x2, zone.y2)
    
    fill_color = (255, 255, 255)
    draw.rectangle([x1, y1, x2, y2], fill=fill_color)

def apply_polygon_zone(image: Image.Image, zone: PolygonZone):
    if not zone.enabled:
        return
    draw = ImageDraw.Draw(image)
    width, height = image.size
    
    abs_points = [relative_to_absolute(width, height, px, py) for px, py in zone.points]
    
    fill_color = (255, 255, 255)
    draw.polygon(abs_points, fill=fill_color)

def apply_threshold_zone(image: Image.Image, zone: 'ThresholdZone'):
    if not zone.enabled:
        return
    width, height = image.size
    x1, y1 = relative_to_absolute(width, height, zone.x1, zone.y1)
    x2, y2 = relative_to_absolute(width, height, zone.x2, zone.y2)
    
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(width, x2), min(height, y2)
    
    pixels = image.load()
    thresh = zone.threshold
    
    for y in range(y1, y2):
        for x in range(x1, x2):
            # Convert pixel to RGB if it's RGBA
            px = pixels[x, y]
            r, g, b = px[0], px[1], px[2]
            
            # If it's a light gray pixel, turn it white
            if r > thresh and g > thresh and b > thresh:
                if len(px) == 4:
                    pixels[x, y] = (255, 255, 255, px[3])
                else:
                    pixels[x, y] = (255, 255, 255)

import math

def apply_color_mask_zone(image: Image.Image, zone: 'ColorMaskZone'):
    if not zone.enabled:
        return
    width, height = image.size
    x1, y1 = relative_to_absolute(width, height, zone.x1, zone.y1)
    x2, y2 = relative_to_absolute(width, height, zone.x2, zone.y2)
    
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(width, x2), min(height, y2)
    
    pixels = image.load()
    
    # Parse target color
    if zone.target_color == "gray":
        tr, tg, tb = (128, 128, 128)
    elif isinstance(zone.target_color, (list, tuple)) and len(zone.target_color) >= 3:
        tr, tg, tb = zone.target_color[:3]
    else:
        tr, tg, tb = (128, 128, 128) # Default fallback
        
    for y in range(y1, y2):
        for x in range(x1, x2):
            px = pixels[x, y]
            r, g, b = px[0], px[1], px[2]
            
            if zone.preserve_dark_text:
                if r < 100 and g < 100 and b < 100:
                    continue
            
            # Simple euclidean distance in RGB space
            dist = math.sqrt((r - tr)**2 + (g - tg)**2 + (b - tb)**2)
            
            if dist <= zone.tolerance:
                if len(px) == 4:
                    pixels[x, y] = (255, 255, 255, px[3])
                else:
                    pixels[x, y] = (255, 255, 255)


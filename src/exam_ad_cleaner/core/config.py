from typing import List, Optional, Union, Tuple
from pydantic import BaseModel, Field
import yaml
from pathlib import Path

class ExportConfig(BaseModel):
    pdf: bool = True
    docx: bool = True

class RectangleZone(BaseModel):
    id: str
    enabled: bool = True
    type: str = "rectangle"
    pages: Optional[List[int]] = None # None means all pages. 1-indexed.
    apply_files_contains: Optional[List[str]] = None
    coordinates: str = "relative"
    x1: float
    y1: float
    x2: float
    y2: float
    fill: str = "white"

class PolygonZone(BaseModel):
    id: str
    enabled: bool = True
    type: str = "polygon"
    pages: Optional[List[int]] = None
    apply_files_contains: Optional[List[str]] = None
    coordinates: str = "relative"
    points: List[Tuple[float, float]]
    fill: str = "white"

class ThresholdZone(BaseModel):
    id: str
    enabled: bool = True
    type: str = "threshold"
    pages: Optional[List[int]] = None
    apply_files_contains: Optional[List[str]] = None
    coordinates: str = "relative"
    x1: float
    y1: float
    x2: float
    y2: float
    threshold: int = 150 # Pixels with RGB > threshold become white

class ColorMaskZone(BaseModel):
    id: str
    enabled: bool = True
    type: str = "color_mask"
    pages: Optional[List[int]] = None
    apply_files_contains: Optional[List[str]] = None
    coordinates: str = "relative"
    x1: float
    y1: float
    x2: float
    y2: float
    target_color: str | Tuple[int, int, int] = "gray"
    tolerance: int = 55
    preserve_dark_text: bool = True
    fill: str = "white"

class TextPatterns(BaseModel):
    enabled: bool = False
    remove_if_contains: List[str] = Field(default_factory=list)
    remove_url_patterns: bool = True
    remove_phone_patterns: bool = True
    bbox_padding_px: int = 8

class CleanerPreset(BaseModel):
    name: str
    description: str = ""
    render_dpi: int = 220
    background_color: Tuple[int, int, int] = (255, 255, 255)
    export: ExportConfig = ExportConfig()
    cleanup_zones: List[Union[RectangleZone, PolygonZone, ThresholdZone, ColorMaskZone]] = Field(default_factory=list)
    text_patterns: Optional[TextPatterns] = None

    @classmethod
    def load_from_yaml(cls, path: str | Path) -> "CleanerPreset":
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
            
        # Parse zones dynamically
        parsed_zones = []
        for zone_data in data.get('cleanup_zones', []):
            z_type = zone_data.get('type')
            if z_type == 'rectangle':
                parsed_zones.append(RectangleZone(**zone_data))
            elif z_type == 'polygon':
                parsed_zones.append(PolygonZone(**zone_data))
            elif z_type == 'threshold':
                parsed_zones.append(ThresholdZone(**zone_data))
            elif z_type == 'color_mask':
                parsed_zones.append(ColorMaskZone(**zone_data))
                
        data['cleanup_zones'] = parsed_zones
        return cls(**data)

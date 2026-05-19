import os
from pathlib import Path

def get_safe_output_path(original_path: str | Path, output_dir: str | Path, suffix: str = "_cleaned") -> Path:
    """
    Returns a safe output path that does not overwrite existing files.
    """
    original = Path(original_path)
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    
    stem = original.stem
    ext = original.suffix
    
    candidate = out_dir / f"{stem}{suffix}{ext}"
    counter = 2
    while candidate.exists():
        candidate = out_dir / f"{stem}{suffix}_{counter}{ext}"
        counter += 1
        
    return candidate

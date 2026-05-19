import argparse
from pathlib import Path
import sys

from .core.config import CleanerPreset
from .core.processor import process_folder, process_pdf
from .core.logging_utils import setup_logger

logger = setup_logger()

def main():
    parser = argparse.ArgumentParser(description="Exam PDF Ad Cleaner")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    clean_parser = subparsers.add_parser("clean", help="Clean PDFs")
    clean_parser.add_argument("--input", required=True, help="Input file or folder")
    clean_parser.add_argument("--output", required=True, help="Output folder")
    clean_parser.add_argument("--preset", required=True, help="Preset name or path to YAML config")
    clean_parser.add_argument("--export-pdf", type=str, default="true", help="Export PDF (true/false)")
    clean_parser.add_argument("--export-docx", type=str, default="true", help="Export DOCX (true/false)")
    clean_parser.add_argument("--dpi", type=int, default=220, help="Render DPI")
    
    args = parser.parse_args()
    
    if args.command == "clean":
        export_pdf = args.export_pdf.lower() == "true"
        export_docx = args.export_docx.lower() == "true"
        
        preset_path = Path(args.preset)
        if not preset_path.exists():
            project_root = Path(__file__).parent.parent.parent
            preset_path = project_root / "config" / "presets" / f"{args.preset}.yaml"
            
        if not preset_path.exists():
            logger.error(f"Preset not found: {args.preset}")
            sys.exit(1)
            
        logger.info(f"Loading preset from {preset_path}")
        try:
            preset = CleanerPreset.load_from_yaml(preset_path)
        except Exception as e:
            logger.error(f"Failed to load preset: {e}")
            sys.exit(1)
            
        input_path = Path(args.input)
        output_dir = Path(args.output)
        
        if input_path.is_file():
            process_pdf(input_path, output_dir, preset, export_pdf, export_docx, args.dpi)
        elif input_path.is_dir():
            process_folder(input_path, output_dir, preset, export_pdf, export_docx, args.dpi)
        else:
            logger.error(f"Input path not found: {input_path}")
            sys.exit(1)

if __name__ == "__main__":
    main()

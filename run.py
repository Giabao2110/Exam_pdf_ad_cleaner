import sys
from pathlib import Path

# Thêm thư mục src vào PYTHONPATH để Python nhận diện được package
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from exam_ad_cleaner.cli import main

if __name__ == "__main__":
    main()

from pathlib import Path
from exam_ad_cleaner.core.path_utils import get_safe_output_path

def test_get_safe_output_path(tmp_path):
    original = tmp_path / "test.pdf"
    original.touch()
    
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    
    res1 = get_safe_output_path(original, out_dir, "_cleaned")
    assert res1.name == "test_cleaned.pdf"
    
    res1.touch()
    
    res2 = get_safe_output_path(original, out_dir, "_cleaned")
    assert res2.name == "test_cleaned_2.pdf"
    res2.touch()
    
    res3 = get_safe_output_path(original, out_dir, "_cleaned")
    assert res3.name == "test_cleaned_3.pdf"

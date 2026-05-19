# Exam PDF Ad Cleaner

Công cụ xử lý hàng loạt các file PDF đề thi, giúp xóa bỏ quảng cáo, watermark, thông tin khóa học mà vẫn giữ nguyên được định dạng, hình ảnh, công thức và cấu trúc trang.

## Cài đặt

Yêu cầu: Python 3.10 trở lên.

```bash
cd exam-pdf-ad-cleaner
python -m venv .venv
# Kích hoạt môi trường (Windows)
.venv\Scripts\activate
# Hoặc trên Linux/Mac: source .venv/bin/activate

pip install -r requirements.txt
pip install -e .
```

## Chạy dưới dạng dòng lệnh (CLI Mode)

Lệnh sau sẽ xử lý toàn bộ PDF trong thư mục `examples/input`, làm sạch theo mẫu `vietnam_exam_default` và xuất file PDF cùng Word ra `examples/output`.

```bash
python run.py clean --input ./examples/input --output ./examples/output --preset vietnam_exam_default --export-pdf true --export-docx true
```

## Các tuỳ chọn của lệnh clean:

- `--input`: File PDF đơn lẻ hoặc một thư mục chứa nhiều file PDF.
- `--output`: Thư mục để xuất kết quả.
- `--preset`: Tên mẫu xóa (ví dụ `vietnam_exam_default`) hoặc đường dẫn tới file YAML tự cấu hình.
- `--export-pdf`: Có xuất file PDF không (true/false, mặc định true).
- `--export-docx`: Có xuất file Word DOCX không (true/false, mặc định true).
- `--dpi`: Độ phân giải khi render PDF sang ảnh (mặc định 220).

## Cấu trúc Preset (YAML)

Các tọa độ được dùng trong Preset là **tọa độ tương đối** (từ 0.0 đến 1.0) để có thể áp dụng linh hoạt cho mọi kích thước file PDF (A4, Letter,...).
Ví dụ x1: 0.0, y1: 0.0 là góc trên cùng bên trái. x2: 1.0, y2: 1.0 là góc dưới cùng bên phải.

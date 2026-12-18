# PyArena — Nền tảng Ôn Thi Python IPPA233277

Web luyện thi Python phong cách **DSA Arena / LeetCode**, mặc định mở ở **Chế độ Luyện tập** và hỗ trợ phòng **Thi thử 90 phút** giống thi thật:

- **Luyện Code OOP (6 đề nhiều ý):** `DeliveryFleet`, `BatDongSan`, `Ward`, `NhanVien & DiaChi`, `GiaoDich`, `MyStack / MyQueue / Vector2D` — kèm sơ đồ UML, gợi ý, lời giải mẫu, khung `Tự chạy thử` và máy chấm tự động bằng AST + subprocess.
- **Đọc Code & Trace Tay (15 bài):** Luyện đoán output chính xác theo từng dòng và chạy thật đối chứng trên Python Sandbox.
- **Luyện Trắc Nghiệm (120 câu):** Phủ đủ 8 chương (`Cơ bản`, `Rẽ nhánh & Vòng lặp`, `List`, `Tuple/Set/Dict`, `Hàm & Lambda`, `Chuỗi`, `OOP`, `NumPy & Pandas`), phản hồi đúng/sai + giải thích ngay tức thì.
- **Thi Thử 90p:** Rút đề ngẫu nhiên cân đối **50 câu trắc nghiệm + 1 bài OOP** (chỉ bắt đầu đếm giờ khi bấm Bắt đầu).

## Chạy trên máy (Local)

```powershell
cd "c:\Users\ASUS\OneDrive\Tài liệu\Pythonn\python-exam-web"
python -B app.py
```

Mở trình duyệt tại `http://localhost:8000`.

## Public miễn phí lên Render

1. Tạo một repository mới trên GitHub và đẩy toàn bộ nội dung thư mục `python-exam-web` lên nhánh `main` (`app.py`, `requirements.txt`, `render.yaml` ở thư mục gốc của repo).
2. Vào [render.com](https://render.com) → **New +** → **Web Service** (hoặc **Blueprint** để dùng thẳng `render.yaml`).
3. Chọn repo vừa tạo với cấu hình:
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 30`
   - **Instance Type:** `Free`
   - **Health Check Path:** `/api/health`
4. Nhấn **Deploy Web Service** để nhận URL công khai `.onrender.com`.

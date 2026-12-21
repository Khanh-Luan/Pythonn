# PyArena v3 — Lý Thuyết Cô Thể & Ôn Thi Python 75p (IPPA233277)

Nền tảng ôn thi **Nhập môn Lập trình Python (IPPA233277)** chia 2 trụ cột rõ ràng, tối ưu tốc độ tức thì (0ms khi làm trắc nghiệm/trace, gzip + ETag cache, lazy-load CodeMirror):

## 1. Bên Lý Thuyết (Đầy đủ Slide GV. Phan Thị Thể `w01 → w14` + Tờ A4)
- **9 Chương kiến thức đầy đủ + Tờ A4 mang vào phòng thi** (có nút In Tờ A4):
  1. Giới thiệu Python, Thuật toán & Lưu đồ (Flowchart)
  2. Biến, Kiểu dữ liệu, Toán tử & Xử lý ngoại lệ
  3. Chuỗi (String), Rẽ nhánh & Vòng lặp
  4. Dữ liệu phức hợp (`list`, `tuple`, `set`, `dict`)
  5. Hàm, Phạm vi biến, Lambda, Đệ quy & Module/Package
  6. Lập trình Hướng đối tượng (Class & OOP)
  7. Phân tích dữ liệu & Thư viện NumPy
  8. Trực quan hóa dữ liệu với Matplotlib
  9. Thư viện Pandas (`Series` & `DataFrame`)
  10. Tờ giấy A4 tổng hợp công thức & bẫy thi
- Kèm **9 sơ đồ SVG vector**, **3 bộ biểu đồ Matplotlib thật**, ví dụ chạy trực tiếp trên Python Sandbox, mục *Bẫy hay ra thi* và câu *Tự kiểm tra nhanh*.

## 2. Bên Luyện Tập & Thi Thử 75 Phút (Chuẩn Đề Thi Thật)
- **Thi Thử 75p:** Đúng **40 câu trắc nghiệm (7.0đ) + 1 câu tự luận OOP (3.0đ)**:
  - 20 câu Lý thuyết (15 khái niệm cơ bản + 5 NumPy/Matplotlib/Pandas)
  - 20 câu Thực hành (6 đọc console/return/lưu đồ + 2 biểu đồ Matplotlib thật + 6 điền code `_____` + 6 tìm dòng báo lỗi)
- **Ngân hàng 220 câu Trắc nghiệm** (lọc theo 6 dạng thi / 11 chuyên đề / độ khó / từ khóa — chấm 0ms tại client).
- **6 Đề Tự luận OOP + Python Sandbox** tự động chấm AST/subprocess.
- **20 Bài Đọc Code & Trace Tay**.

## Deploy tự động lên Render bằng Blueprint (`render.yaml`)

File `render.yaml` đã được đặt ở **thư mục gốc repo** với `rootDir: python-exam-web` và `autoDeploy: true`:
1. Vào [dashboard.render.com](https://dashboard.render.com) → **New +** → **Blueprint**.
2. Chọn repo `Khanh-Luan/Pythonn` (nhánh `main`) → Render tự nhận `render.yaml` gốc và cấu hình `rootDir: python-exam-web`.
3. Mỗi lần `git push` lên `main`, Render sẽ tự động build và cập nhật trang web.

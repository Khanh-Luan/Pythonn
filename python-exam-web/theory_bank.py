# -*- coding: utf-8 -*-
"""Ngân hàng Lý thuyết đầy đủ bám sát 100% slide bài giảng GV. Phan Thị Thể (IPPA233277)."""

THEORY_CHAPTERS = [
    # =========================================================================
    # CHƯƠNG 1: GIỚI THIỆU PYTHON & THUẬT TOÁN / LƯU ĐỒ
    # =========================================================================
    {
        "id": "ch01_intro_algo",
        "code": "C01",
        "title": "Giới thiệu Python, Thuật toán & Lưu đồ",
        "short_title": "Nhập môn & Thuật toán",
        "slide_ref": "w01-c00, w01-c01 · GV. Phan Thị Thể",
        "exam_weight": "2–3 câu lý thuyết + 1–2 câu đọc lưu đồ",
        "practice_topic": "Thuật toán & Nhập môn",
        "summary": (
            "Tổng quan ngôn ngữ lập trình Python (Guido van Rossum, 1991), cơ chế thông dịch bytecode trên PVM, "
            "khác biệt Python 2 vs Python 3, chế độ chạy Interactive/Script, và cách đọc – biểu diễn Thuật toán bằng Lưu đồ (Flowchart)."
        ),
        "diagrams": [
            {
                "type": "svg",
                "id": "svg_interpreter",
                "caption": "Hình 1.1: Quy trình thông dịch chương trình Python (.py → Bytecode .pyc → Python Virtual Machine → Output).",
            },
            {
                "type": "svg",
                "id": "svg_flowchart",
                "caption": "Hình 1.2: 5 ký hiệu chuẩn trong Lưu đồ thuật toán (Flowchart) & ví dụ lưu đồ tính tổng số chẵn.",
            },
        ],
        "sections": [
            {
                "heading": "1. Tổng quan về Python (Slide w01-c01)",
                "bullets": [
                    "Do Guido van Rossum giới thiệu lần đầu năm 1991; quản lý bởi Python Software Foundation (mã nguồn mở).",
                    "Ngôn ngữ bậc cao (high-level), đa nền tảng (Windows, Linux, macOS, Unix), hỗ trợ cả lập trình thủ tục & Hướng đối tượng (OOP), có thu gom rác tự động (Garbage Collection).",
                    "Python là ngôn ngữ thông dịch (interpreted): kiểm tra cú pháp (lexing/parsing) → biên dịch thành mã trung gian bytecode (.pyc) → chạy trên máy ảo Python Virtual Machine (PVM).",
                    "Hai chế độ chạy: Interactive mode (IDLE Shell, python.exe gõ từng lệnh) và Script mode (lưu file *.py rồi chạy `python file.py`).",
                ],
                "table": {
                    "headers": ["Tiêu chí", "Python 2.x", "Python 3.x (học hiện tại)"],
                    "rows": [
                        ["In ra màn hình", "Câu lệnh: print 'Hello'", "Hàm: print('Hello')"],
                        ["Nhập dữ liệu", "raw_input() / input()", "Chỉ dùng input() (luôn trả về str)"],
                        ["Mã hóa chuỗi", "ASCII mặc định", "Unicode (UTF-8) mặc định"],
                        ["Phép chia 5 / 2", "2 (chia nguyên nếu cả 2 là int)", "2.5 (luôn trả về float); chia nguyên dùng //"],
                        ["Hàm tạo dãy", "Có xrange() và range()", "Bỏ xrange(), chỉ dùng range()"],
                    ],
                },
            },
            {
                "heading": "2. Thuật toán & Lưu đồ (Flowchart)",
                "bullets": [
                    "Thuật toán (Algorithm) là dãy hữu hạn các bước rõ ràng, xác định để giải quyết một bài toán từ Đầu vào (Input) cho ra Đầu ra (Output).",
                    "5 tính chất đặc trưng của thuật toán: Tính dừng (hữu hạn bước), Tính xác định (mỗi bước rõ ràng), Có đầu vào (≥ 0), Có đầu ra (≥ 1), Tính hiệu quả & tổng quát.",
                    "3 cách biểu diễn thuật toán phổ biến: Ngôn ngữ tự nhiên, Giả mã (Pseudocode), và Lưu đồ khối (Flowchart).",
                    "Mẹo đọc Lưu đồ khi thi: luôn lần theo mũi tên từ Start, lập bảng theo dõi giá trị từng biến sau mỗi khối hình chữ nhật (xử lý) và kiểm tra nhánh Đúng (True/Yes) – Sai (False/No) ở mỗi hình thoi (điều kiện).",
                ],
                "table": {
                    "headers": ["Hình khối Flowchart", "Tên gọi", "Ý nghĩa trong Python"],
                    "rows": [
                        ["Hình Oval / Bo tròn", "Start / End (Terminal)", "Bắt đầu hoặc kết thúc thuật toán"],
                        ["Hình Bình hành", "Input / Output", "Nhập dữ liệu input() hoặc xuất print()"],
                        ["Hình Chữ nhật", "Process (Xử lý)", "Phép gán biến, tính toán (s = s + i)"],
                        ["Hình Thoi (Diamond)", "Decision (Điều kiện)", "Kiểm tra rẽ nhánh if hoặc điều kiện lặp while"],
                        ["Mũi tên (Arrow)", "Flow line", "Chiều thực thi nối giữa các bước"],
                    ],
                },
            },
        ],
        "examples": [
            {
                "title": "Ví dụ 1.1: Chuyển Lưu đồ tính tổng các số chẵn từ 1 đến n sang Python",
                "code": "n = 8\ns = 0\ni = 1\nwhile i <= n:\n    if i % 2 == 0:\n        s += i\n    i += 1\nprint('Tong chan =', s)",
                "expected_output": "Tong chan = 20",
                "note": "Lưu ý thứ tự cập nhật i += 1 nằm ngoài khối if để không bị vòng lặp vô hạn!",
                "runnable": True,
            }
        ],
        "pitfalls": [
            "Nhầm lẫn Python là ngôn ngữ biên dịch (compiled) — đáp án đúng theo slide cô Thể là ngôn ngữ THÔNG DỊCH (interpreted).",
            "Khi đọc lưu đồ có vòng lặp, hay quên kiểm tra điều kiện lần cuối cùng (ví dụ i <= 5 sẽ chạy đến khi i = 6 mới thoát nhánh Sai).",
            "Trong Python 3, print là HÀM bắt buộc có ngoặc print(...), còn raw_input() và xrange() KHÔNG còn tồn tại.",
        ],
        "quick_check": [
            {
                "q": "Trong Lưu đồ thuật toán (Flowchart), hình thoi (Diamond) biểu diễn thao tác nào?",
                "options": ["Nhập / Xuất dữ liệu", "Khởi tạo biến và tính toán", "Kiểm tra điều kiện rẽ nhánh hoặc lặp", "Bắt đầu / Kết thúc chương trình"],
                "answer": 2,
                "explain": "Hình thoi biểu diễn khối kiểm tra điều kiện (Decision) với 2 nhánh Đúng (True) và Sai (False).",
            },
            {
                "q": "Python được Guido van Rossum giới thiệu lần đầu vào năm nào và thuộc loại ngôn ngữ nào?",
                "options": ["1990 – Biên dịch", "1991 – Thông dịch", "1995 – Thông dịch", "1991 – Biên dịch"],
                "answer": 1,
                "explain": "Slide w01-c01: Python ra mắt năm 1991 bởi Guido van Rossum và là ngôn ngữ thông dịch (interpreted).",
            },
        ],
    },

    # =========================================================================
    # CHƯƠNG 2: BIẾN, KIỂU DỮ LIỆU, TOÁN TỬ & XỬ LÝ LỖI
    # =========================================================================
    {
        "id": "ch02_basics_ops",
        "code": "C02",
        "title": "Biến, Kiểu dữ liệu, Toán tử & Ngoại lệ",
        "short_title": "Biến, Toán tử & Lỗi",
        "slide_ref": "w02.1-c02, w02.2-c02 (cuối) · GV. Phan Thị Thể",
        "exam_weight": "2–3 câu lý thuyết + 2 câu tìm lỗi / điền code",
        "practice_topic": "Cơ bản & Kiểu dữ liệu",
        "summary": (
            "Kiểu dữ liệu cơ bản (int, float, complex, bool, str, None), hệ đếm nhị/bát/thập lục phân, "
            "quy tắc định danh, ghi chú & docstring, 7 nhóm toán tử cùng bảng độ ưu tiên, nhập/xuất format và 3 loại lỗi + try/except/else/finally/raise."
        ),
        "diagrams": [
            {
                "type": "svg",
                "id": "svg_datatypes_ops",
                "caption": "Hình 2.1: Phân loại kiểu dữ liệu cơ bản, thứ tự ưu tiên toán tử và luồng khối try – except – else – finally.",
            }
        ],
        "sections": [
            {
                "heading": "1. Kiểu dữ liệu cơ bản & Hệ đếm (Slide w02.1)",
                "bullets": [
                    "int: số nguyên âm/dương không giới hạn độ dài (218, -1991). Hỗ trợ tiền tố hệ đếm: 0b/0B (nhị phân), 0o/0O (bát phân), 0x/0X (thập lục phân).",
                    "float: số thực dấu chấm động (độ chính xác ~15 chữ số thập phân), hỗ trợ ký hiệu khoa học e (vd: 1.5e2 = 150.0, kiểu float).",
                    "complex: số phức dạng x + yj hoặc complex(x, y); bắt buộc có hệ số trước j (viết 3 + j là lỗi NameError, phải viết 3 + 1j). Truy xuất phần thực z.real, phần ảo z.imag.",
                    "bool: True (giá trị số 1) và False (giá trị số 0). Ví dụ False + 5 == 5, True + True == 2.",
                    "None: hằng số duy nhất kiểu NoneType biểu diễn không có giá trị; None == 0, None == False, None == [] đều là False; chỉ có None == None và None is None là True.",
                    "Biến trong Python không cần khai báo kiểu trước (kiểu động – dynamic typing), kiểm tra kiểu bằng type(x), xóa biến bằng del x.",
                ],
                "table": {
                    "headers": ["Hệ đếm", "Tiền tố", "Ví dụ", "Giá trị hệ 10"],
                    "rows": [
                        ["Nhị phân (Binary)", "0b hoặc 0B", "0b100 / 0b1010", "4 / 10"],
                        ["Bát phân (Octal)", "0o hoặc 0O", "0o100 / 0o10", "64 / 8"],
                        ["Thập lục phân (Hex)", "0x hoặc 0X", "-0x100 / 0x1F", "-256 / 31"],
                    ],
                },
            },
            {
                "heading": "2. Quy tắc đặt tên định danh, Ghi chú & Nhập/Xuất",
                "bullets": [
                    "Định danh hợp lệ: chỉ gồm chữ cái (a–z, A–Z), chữ số (0–9) và dấu gạch dưới (_); KHÔNG bắt đầu bằng chữ số; KHÔNG chứa khoảng trắng hay ký tự đặc biệt (@, -, $, !); KHÔNG trùng từ khóa Python (`import keyword; keyword.kwlist`).",
                    "Python phân biệt chữ HOA và chữ thường (s khác S). Ngoại trừ True, False, None viết hoa chữ đầu, tất cả các từ khóa còn lại đều viết thường.",
                    "Ghi chú 1 dòng dùng `#`; ghi chú nhiều dòng hoặc docstring dùng `'''...'''` hay `\"\"\"...\"\"\"` (truy xuất docstring qua `ten_ham.__doc__`).",
                    "Hàm `input()` LUÔN trả về chuỗi `str`. Muốn tính toán số phải ép kiểu `int(input())` hoặc `float(input())`.",
                    "Xuất định dạng: `print('*' * 15)`, `'{0:>2} {1:>11}'.format(1, 100)` (căn phải độ rộng 2 và 11), hoặc f-string `f'{x:.2f}'`.",
                ],
            },
            {
                "heading": "3. 7 Nhóm Toán tử & Độ ưu tiên (Từ cao → thấp)",
                "table": {
                    "headers": ["Ưu tiên", "Nhóm / Toán tử", "Lưu ý & Ví dụ hay ra thi"],
                    "rows": [
                        ["1 (Cao nhất)", "()", "Ngoặc tròn ưu tiên tính trước"],
                        ["2", "** (Lũy thừa)", "Kết hợp từ PHẢI sang TRÁI: 2 ** 3 ** 2 = 2 ** 9 = 512"],
                        ["3", "*  /  //  %", "9 / 2 = 4.5 (float); 9 // 2 = 4; -7 // 2 = -4; -7 % 2 = 1"],
                        ["4", "+  -", "Cộng, trừ số học (hoặc nối chuỗi/list)"],
                        ["5", "<<  >>  &  ^  |", "Bitwise: a << 2 dịch trái 2 bit (nhân 4); a >> 2 dịch phải 2 bit (chia 4); ~a = -(a+1)"],
                        ["6", "< <= > >= == != in not in is is not", "Toán tử so sánh, khai thác (membership) & xác thực địa chỉ (identity)"],
                        ["7 (Thấp nhất)", "not → and → or", "not ưu tiên hơn and, and ưu tiên hơn or"],
                    ],
                },
            },
            {
                "heading": "4. Phân loại lỗi & Bắt ngoại lệ (try / except / else / finally / raise)",
                "bullets": [
                    "3 loại lỗi theo slide cô Thể: (1) Lỗi cú pháp (SyntaxError / IndentationError — hay gặp nhất ở người mới), (2) Lỗi thực thi (Runtime Exceptions: ZeroDivisionError, ValueError, TypeError, NameError, IndexError, KeyError, AttributeError...), (3) Lỗi nghiệp vụ/logic (Logic Errors — chương trình vẫn chạy nhưng sai kết quả, khó phát hiện nhất).",
                    "`try ... except`: bắt lỗi Runtime để chương trình không dừng đột ngột; có thể bắt nhiều loại lỗi riêng biệt.",
                    "`else`: chỉ chạy khi khối `try` KHÔNG phát sinh bất kỳ ngoại lệ nào.",
                    "`finally`: LUÔN chạy trong mọi trường hợp (kể cả có lỗi hay không), thường dùng đóng file hoặc kết nối CSDL.",
                    "`raise ValueError('...')`: chủ động ném ra ngoại lệ khi dữ liệu vi phạm ràng buộc.",
                ],
            },
        ],
        "examples": [
            {
                "title": "Ví dụ 2.1: Độ ưu tiên toán tử, số phức & phép chia số âm",
                "code": "print('2**3**2 =', 2 ** 3 ** 2)\nprint('-7 // 2 =', -7 // 2, '| -7 % 2 =', -7 % 2)\nprint('9 - 2**3//2 - (1==2) =', 9 - 2**3 // 2 - (1 == 2))\nz = complex(3, 2)\nprint('real:', z.real, 'imag:', z.imag)\nprint('0o100 =', 0o100, '| 0b1010 =', 0b1010)",
                "expected_output": "2**3**2 = 512\n-7 // 2 = -4 | -7 % 2 = 1\n9 - 2**3//2 - (1==2) = 5\nreal: 3.0 imag: 2.0\n0o100 = 64 | 0b1010 = 10",
                "note": "Biểu thức `9 - 2**3//2 - (1==2)` xuất hiện trực tiếp trong câu trắc nghiệm slide w02.1 của cô Thể!",
                "runnable": True,
            },
            {
                "title": "Ví dụ 2.2: Thứ tự thực thi try – except – else – finally",
                "code": "for b in [2, 0]:\n    try:\n        kq = 10 / b\n    except ZeroDivisionError:\n        print('Lỗi chia 0!')\n    else:\n        print('Thành công:', kq)\n    finally:\n        print('--- Kết thúc lượt ---')",
                "expected_output": "Thành công: 5.0\n--- Kết thúc lượt ---\nLỗi chia 0!\n--- Kết thúc lượt ---",
                "note": "Khi b=2 không lỗi → chạy else rồi finally. Khi b=0 có lỗi → chạy except rồi finally (bỏ qua else).",
                "runnable": True,
            },
        ],
        "pitfalls": [
            "Viết `try ... catch` thay vì `try ... except`: trong Python từ khóa bắt lỗi là `except`, KHÔNG có `catch`!",
            "Phép `is` so sánh cùng đối tượng bộ nhớ (identity), còn `==` so sánh giá trị. Với 2 list giống giá trị `a = [1]; b = [1]` thì `a == b` là True nhưng `a is b` là False!",
            "`bool('0')` và `bool('False')` đều là `True` vì đây là chuỗi KHÁC RỖNG! Chỉ các giá trị rỗng/0 (`0, 0.0, '', [], (), {}, set(), None, False`) mới là `False`.",
            "Cẩn thận floor division với số âm: `-7 // 2 = -4` (làm tròn xuống âm vô cực), không phải `-3`.",
        ],
        "quick_check": [
            {
                "q": "Kết quả của biểu thức `9 - 2 ** 3 // 2 - (1 == 2)` là bao nhiêu?",
                "options": ["5", "4", "True", "Lỗi cú pháp"],
                "answer": 0,
                "explain": "2**3 = 8; 8//2 = 4; (1==2) = False = 0; 9 - 4 - 0 = 5.",
            },
            {
                "q": "Khi dùng khối `try / except / else / finally`, nhánh nào LUÔN được thực thi dù có lỗi xảy ra hay không?",
                "options": ["except", "else", "finally", "Cả else và finally"],
                "answer": 2,
                "explain": "Khối finally luôn chạy cuối cùng để giải phóng tài nguyên bất kể try thành công hay ném ngoại lệ.",
            },
        ],
    },

    # =========================================================================
    # CHƯƠNG 3: CHUỖI, CẤU TRÚC RẼ NHÁNH & VÒNG LẶP
    # =========================================================================
    {
        "id": "ch03_str_control",
        "code": "C03",
        "title": "Chuỗi (String), Rẽ nhánh & Vòng lặp",
        "short_title": "Chuỗi, If & Vòng lặp",
        "slide_ref": "w02.2, w02.3, w06-c04 · GV. Phan Thị Thể",
        "exam_weight": "3 câu lý thuyết + 3–4 câu thực hành trace/điền code/lỗi",
        "practice_topic": "Rẽ nhánh & Vòng lặp",
        "summary": (
            "Cấu trúc điều kiện if/elif/else, pass, sai số so sánh số thực (Decimal), toán tử 3 ngôi; "
            "vòng lặp while, for, range, break, continue, while-else, for-else; và toàn bộ kỹ thuật xử lý chuỗi (slicing, methods, format, escape, Unicode)."
        ),
        "diagrams": [
            {
                "type": "svg",
                "id": "svg_loops",
                "caption": "Hình 3.1: Cơ chế hoạt động của break, continue và nhánh else trong vòng lặp while/for.",
            }
        ],
        "sections": [
            {
                "heading": "1. Cấu trúc Rẽ nhánh & So sánh số thực (Slide w02.2)",
                "bullets": [
                    "Cú pháp khối lệnh: kết thúc dòng mở bằng dấu hai chấm `:`, khối bên trong thụt lề thống nhất (khuyến nghị 4 spaces, không trộn Tab và Space).",
                    "Lệnh `pass`: câu lệnh rỗng giữ chỗ để khối `if`/`def`/`class` chưa viết code không bị IndentationError.",
                    "Toán tử 3 ngôi (if-else như phép gán): `ket_qua = expr1 if condition else expr2`.",
                    "BẪY SỐ THỰC: `1.1 + 2.2 == 3.3` trả về `False` (vì `1.1 + 2.2 == 3.3000000000000003` do biểu diễn nhị phân IEEE 754). Cách khắc phục theo slide cô Thể: dùng `decimal.Decimal('1.1') + decimal.Decimal('2.2')` (truyền chuỗi vào Decimal!) và chỉnh độ chính xác bằng `decimal.getcontext().prec = 10`.",
                ],
            },
            {
                "heading": "2. Vòng lặp while, for, range & while-else / for-else (Slide w02.3)",
                "bullets": [
                    "`while condition:` kiểm tra điều kiện trước khi chạy; nếu False ngay từ đầu thì thân lặp chạy 0 lần.",
                    "`range(start, stop, step)`: sinh dãy từ `start` đến trước `stop` (KHÔNG bao gồm `stop`). Mặc định `start=0, step=1`. Hỗ trợ `step` âm: `range(10, 0, -2)` → `10, 8, 6, 4, 2`.",
                    "`break`: thoát ngay khỏi vòng lặp gần nhất chứa nó (không ảnh hưởng vòng lặp ngoài). `continue`: bỏ qua phần còn lại của lượt hiện tại, nhảy thẳng sang lượt kế tiếp.",
                    "`while-else` & `for-else`: khối `else` CHỈ chạy khi vòng lặp kết thúc bình thường (duyệt hết hoặc điều kiện thành False) mà KHÔNG gặp `break`!",
                ],
            },
            {
                "heading": "3. Kiểu dữ liệu Chuỗi (String) — Slide w06-c04",
                "bullets": [
                    "Chuỗi `str` là kiểu BẤT BIẾN (immutable): KHÔNG thể sửa trực tiếp ký tự bằng `s[0] = 'A'` (gây TypeError). Python không có kiểu `char`, 1 ký tự là chuỗi độ dài 1.",
                    "Truy xuất & Cắt chuỗi (Slicing): `s[start:end:step]` lấy từ `start` đến `end - 1`. Chỉ số âm `-1` là ký tự cuối. Đảo ngược chuỗi nhanh: `s[::-1]`.",
                    "Các ký tự thoát (Escape): `\\n` (xuống dòng), `\\t` (tab), `\\r`, `\\\\`, `\\'`, `\\\"`. Chuỗi Unicode: `u'\\u265E'`.",
                    "Định dạng chuỗi: toán tử `%` (`%s, %d, %f, %x, %o, %e`), `.format()` (`'{0} {1}'.format(a, b)`), và f-string (`f'{x:.2f}'`).",
                ],
                "table": {
                    "headers": ["Nhóm phương thức", "Hàm chuẩn & Hành vi", "Ví dụ kết quả"],
                    "rows": [
                        ["Biến đổi chữ", "lower(), upper(), capitalize(), title()", "'hello World'.capitalize() → 'Hello world'"],
                        ["Cắt khoảng trắng", "strip(), lstrip(), rstrip()", "'  Hi  '.strip() → 'Hi'"],
                        ["Tìm & Đếm", "find(sub), rfind(sub), count(sub), startswith(), endswith()", "'Hello'.find('z') → -1 (không báo lỗi!)"],
                        ["Tách & Nối & Thay", "split(sep), sep.join(list), replace(old, new)", "'-'.join(['a','b']) → 'a-b'"],
                        ["Kiểm tra ký tự", "isalpha(), isdigit(), isalnum()", "'FIT-UTE'.isalnum() → False (có dấu '-')"],
                        ["Căn lề", "center(w, ch), ljust(w, ch), rjust(w, ch)", "'UTE'.center(7, '*') → '**UTE**'"],
                    ],
                },
            },
        ],
        "examples": [
            {
                "title": "Ví dụ 3.1: Phân biệt while-else khi có/không có break & Decimal",
                "code": "import decimal\nprint('1.1+2.2 == 3.3:', (1.1 + 2.2) == 3.3)\nprint('Decimal:', decimal.Decimal('1.1') + decimal.Decimal('2.2'))\n\nfor i in range(1, 5):\n    if i == 3:\n        break\n    print(i, end=' ')\nelse:\n    print('Khong chay vi co break!')\nprint('| Xong')",
                "expected_output": "1.1+2.2 == 3.3: False\nDecimal: 3.3\n1 2 | Xong",
                "note": "Vì vòng lặp gặp break ở i = 3 nên khối else KHÔNG chạy.",
                "runnable": True,
            },
            {
                "title": "Ví dụ 3.2: Các hàm chuỗi kinh điển trên slide cô Thể",
                "code": "s = '  Hello World!  '.strip()\nprint('len:', len(s), '| rev[:6]:', s[::-1][:6])\nprint('find hello:', s.find('hello'), '| rfind l:', s.rfind('l'))\nparts = '0912218,Tran A,CNTT'.split(',')\nprint('join:', ' | '.join(parts))\nprint('FIT-UTE'.center(13, '*'))",
                "expected_output": "len: 12 | rev[:6]: !dlroW\nfind hello: -1 | rfind l: 9\njoin: 0912218 | Tran A | CNTT\n***FIT-UTE***",
                "note": "find() phân biệt hoa/thường và trả về -1 nếu không tìm thấy (khác index() sẽ ném ValueError).",
                "runnable": True,
            },
        ],
        "pitfalls": [
            "Các phương thức chuỗi (`upper()`, `strip()`, `replace()`) KHÔNG sửa chuỗi gốc mà trả về chuỗi MỚI (vì str bất biến). Nếu chỉ gọi `s.upper()` mà không gán `s = s.upper()`, `s` vẫn giữ nguyên!",
            "Slide w06 trang 12 có ghi nhầm tên `lright` — trong Python thực tế hàm căn lề trái là `ljust(width, char)`!",
            "`s.split()` (không tham số) tự gộp mọi khoảng trắng liên tiếp và bỏ đầu/cuối; còn `s.split(' ')` giữ cả chuỗi rỗng giữa hai dấu cách liên tiếp.",
            "`range(5, 1)` (step mặc định +1) sinh dãy RỖNG vì 5 > 1; muốn đếm ngược phải ghi rõ `range(5, 1, -1)`.",
        ],
        "quick_check": [
            {
                "q": "Kết quả của `s = 'Python'; s.replace('P', 'J'); print(s)` là gì?",
                "options": ["Jython", "Python", "Lỗi TypeError", "None"],
                "answer": 1,
                "explain": "Chuỗi bất biến: s.replace() trả về chuỗi mới nhưng không được gán lại cho s, nên s vẫn là 'Python'.",
            },
            {
                "q": "Giá trị trả về của `'Hello World!'.find('hello')` là gì?",
                "options": ["0", "False", "-1", "Gây lỗi ValueError"],
                "answer": 2,
                "explain": "find() phân biệt hoa/thường ('hello' ≠ 'Hello') và trả về -1 khi không tìm thấy.",
            },
        ],
    },

    # =========================================================================
    # CHƯƠNG 4: DỮ LIỆU PHỨC HỢP (LIST, TUPLE, SET, DICTIONARY)
    # =========================================================================
    {
        "id": "ch04_collections",
        "code": "C04",
        "title": "Dữ liệu phức hợp: List, Tuple, Set & Dictionary",
        "short_title": "List, Tuple, Set, Dict",
        "slide_ref": "w03-c03, w04.1-c03 · GV. Phan Thị Thể",
        "exam_weight": "3 câu lý thuyết + 3–4 câu thực hành slicing/aliasing/lỗi",
        "practice_topic": "List & Slicing",
        "summary": (
            "Bảng so sánh 4 kiểu Collection của Python; Indexing/Slicing, Aliasing vs Copy, List Comprehension, List 2D; "
            "Tuple bất biến & Unpacking `*`; Set & 4 phép toán tập hợp; Dictionary key:value và các phương thức truy xuất/duyệt/xóa."
        ),
        "diagrams": [
            {
                "type": "svg",
                "id": "svg_slicing_memory",
                "caption": "Hình 4.1: Chỉ số dương/âm trong List/Chuỗi và sự khác biệt bộ nhớ giữa gán tham chiếu (b = a) với bản sao (c = a.copy()).",
            },
            {
                "type": "svg",
                "id": "svg_set_venn",
                "caption": "Hình 4.2: Biểu đồ Venn 4 phép toán tập hợp trên Set (Union |, Intersection &, Difference -, Symmetric Difference ^).",
            },
        ],
        "sections": [
            {
                "heading": "1. Bảng so sánh 4 kiểu Collection (Slide w03 trang 4)",
                "table": {
                    "headers": ["Kiểu dữ liệu", "Cú pháp", "Có thứ tự?", "Thay đổi (Mutable)?", "Trùng lặp?", "Truy xuất"],
                    "rows": [
                        ["List", "[1, 2, 2]", "Có", "Có (Mutable)", "Có", "Theo index [0], [-1], slicing"],
                        ["Tuple", "(1, 2, 2) / (5,)", "Có", "KHÔNG (Immutable)", "Có", "Theo index [0], [-1], slicing"],
                        ["Set", "{1, 2} / set()", "KHÔNG", "Thêm/xóa được; phần tử bất biến", "KHÔNG", "Không có index, chỉ duyệt for / in"],
                        ["Dictionary", "{'a': 1, 'b': 2}", "Có (từ Python 3.7+)", "Có (Mutable)", "Key duy nhất; Value trùng được", "Theo key d['a'] hoặc d.get('a')"],
                    ],
                },
            },
            {
                "heading": "2. List — Thêm, Xóa, Sắp xếp, Aliasing & List 2D (Slide w03)",
                "bullets": [
                    "Thêm phần tử: `append(x)` thêm 1 phần tử (nếu x là list → lồng thành list con!), `extend(iterable)` giải từng phần tử thêm vào cuối, `insert(pos, x)` chèn tại vị trí pos (nếu pos > len thì chèn cuối).",
                    "Xóa phần tử: `remove(val)` xóa giá trị đầu tiên khớp (lỗi ValueError nếu không có); `pop([idx])` xóa và TRẢ VỀ phần tử tại idx (mặc định cuối, lỗi IndexError nếu sai chỉ số); `clear()` làm rỗng thành `[]`; `del lst[idx]` xóa phần tử hoặc `del lst` xóa luôn biến.",
                    "Sắp xếp & Đảo: `lst.sort(key=..., reverse=...)` và `lst.reverse()` sửa TRỰC TIẾP tại chỗ và trả về `None`! Còn `sorted(lst)` trả về list mới không đổi list gốc. Chú ý: `sort()` trên chuỗi mặc định chữ HOA đứng trước chữ thường (`'Kiwi' < 'banana'`); muốn không phân biệt hoa/thường dùng `lst.sort(key=str.lower)`.",
                    "Tham chiếu (Aliasing): `b = a` khiến a và b trỏ chung 1 vùng nhớ! Muốn tạo bản sao độc lập dùng `a.copy()`, `list(a)` hoặc `a[:]`.",
                    "List Comprehension: `[expr for x in iterable if cond]` (nếu có cả if-else: `[a if cond else b for x in iterable]`).",
                    "Bẫy List 2D: `m = [[0]*3]*4` tạo 4 dòng TRỎ CHUNG 1 list con (sửa `m[0][0] = 9` sẽ đổi cả 4 dòng!). Đúng phải viết: `[[0]*3 for _ in range(4)]`.",
                ],
            },
            {
                "heading": "3. Tuple, Set & Dictionary (Slide w04.1)",
                "bullets": [
                    "Tuple 1 phần tử BẮT BUỘC có dấu phẩy cuối: `t = (50,)` (nếu viết `(50)` chỉ là số nguyên `int`!). Muốn sửa tuple: chuyển `list(t)` → sửa → `tuple(...)`. Unpacking với `*`: `a, b, *rest = (1, 2, 3, 4)` thì `rest` là LIST `[3, 4]`. Chỉ có 2 phương thức: `count(x)` và `index(x)`.",
                    "Set rỗng phải khai báo `set()` (vì `{}` là Dictionary rỗng!). Trong Set, `1` và `True` (hoặc `0` và `False`) được coi là TRÙNG nhau. Xóa an toàn không lỗi dùng `discard(x)`, còn `remove(x)` báo KeyError nếu không tồn tại.",
                    "Phép toán Set: Hợp `a | b` (`union`), Giao `a & b` (`intersection`), Hiệu `a - b` (`difference`), Hiệu đối xứng `a ^ b` (`symmetric_difference`). Các hàm `*_update` cập nhật trực tiếp vào set hiện tại.",
                    "Dictionary: `d['k']` gây `KeyError` nếu thiếu key, còn `d.get('k', default)` trả về `None` (hoặc `default`) an toàn. `keys()`, `values()`, `items()` dùng để duyệt. `pop(key)` xóa theo key và trả value; `popitem()` xóa cặp cuối cùng (Python 3.7+); `update({...})` cập nhật/thêm nhiều cặp.",
                ],
            },
        ],
        "examples": [
            {
                "title": "Ví dụ 4.1: Phân biệt append vs extend, aliasing & Tuple unpacking *",
                "code": "a = [1, 2]\nb = a\nc = a.copy()\nb.append([3, 4])\nc.extend([3, 4])\nprint('a:', a)\nprint('c:', c)\n\nfirst, *mid, last = (10, 20, 30, 40)\nprint('unpack:', first, mid, last, '| type((50,)):', type((50,)).__name__)",
                "expected_output": "a: [1, 2, [3, 4]]\nc: [1, 2, 3, 4]\nunpack: 10 [20, 30] 40 | type((50,)): tuple",
                "note": "append([3,4]) lồng cả list thành 1 phần tử; extend([3,4]) nối từng phần tử 3, 4. Toán tử * khi unpacking luôn tạo ra list!",
                "runnable": True,
            },
            {
                "title": "Ví dụ 4.2: Phép toán Set & đếm tần suất bằng Dict.get()",
                "code": "x = {'apple', 'banana', 'cherry'}\ny = {'google', 'apple'}\nprint('Giao (&):', x & y)\nprint('Hieu (x - y):', sorted(x - y))\nprint('Set {1, True, 0, False}:', {1, True, 0, False})\n\nd = {'a': 1, 'b': 2}\nprint('get c:', d.get('c', 0), '| keys:', list(d.keys()))",
                "expected_output": "Giao (&): {'apple'}\nHieu (x - y): ['banana', 'cherry']\nSet {1, True, 0, False}: {0, 1}\nget c: 0 | keys: ['a', 'b']",
                "note": "Trong Set, True == 1 và False == 0 nên {1, True, 0, False} chỉ giữ lại 2 phần tử {0, 1}!",
                "runnable": True,
            },
        ],
        "pitfalls": [
            "`x = {}` tạo ra DICTIONARY rỗng, KHÔNG phải Set rỗng (Set rỗng phải dùng `set()`).",
            "`x = lst.sort()` làm `x` nhận giá trị `None`! Vì `list.sort()` sắp xếp tại chỗ (in-place) và không trả về list.",
            "`s.remove(val)` trên Set báo lỗi `KeyError` nếu không có `val`, còn `s.discard(val)` không báo lỗi.",
            "Cố gán `t[0] = 9` trên Tuple hoặc truy cập `myset[0]` trên Set đều gây `TypeError`!",
            "Slide w04.1 trang 27 có liệt kê `dict.sort()` / `cmp()` (từ Python 2 cũ) — trong Python 3, Dictionary KHÔNG có phương thức `.sort()` mà phải dùng `sorted(d.items())`!",
        ],
        "quick_check": [
            {
                "q": "Kết quả của `len({1, True, 0, False, 2})` trong Python là bao nhiêu?",
                "options": ["5", "4", "3", "2"],
                "answer": 2,
                "explain": "Trong Python, True == 1 và False == 0 có cùng hash, nên set chỉ giữ 3 phần tử phân biệt: {0, 1, 2}.",
            },
            {
                "q": "Cho `a = [1, 2]; a.append([3, 4])`. Giá trị `len(a)` bằng bao nhiêu?",
                "options": ["2", "3", "4", "Lỗi"],
                "answer": 1,
                "explain": "append() thêm nguyên đối tượng [3, 4] làm 1 phần tử duy nhất -> a = [1, 2, [3, 4]] -> len(a) = 3.",
            },
        ],
    },

    # =========================================================================
    # CHƯƠNG 5: HÀM, PHẠM VI BIẾN, LAMBDA, ĐỆ QUY & MODULE / PACKAGE
    # =========================================================================
    {
        "id": "ch05_func_module",
        "code": "C05",
        "title": "Hàm, Phạm vi biến, Đệ quy, Lambda & Module/Package",
        "short_title": "Hàm & Module/Package",
        "slide_ref": "w05-c04 · GV. Phan Thị Thể",
        "exam_weight": "3–4 câu lý thuyết + 2–3 câu thực hành return/scope/lỗi",
        "practice_topic": "Hàm, Phạm vi & Lambda",
        "summary": (
            "Định nghĩa & gọi hàm, cơ chế Call Stack LIFO, phạm vi biến (local, global, nonlocal & UnboundLocalError), "
            "tham số mặc định, `/` và `*`, `*args` (tuple) & `**kwargs` (dict), Lambda, Đệ quy (giới hạn 1000), hàm chuẩn (math, round, datetime, random, eval) và Module / Package."
        ),
        "diagrams": [
            {
                "type": "svg",
                "id": "svg_scope_stack",
                "caption": "Hình 5.1: Cơ chế Call Stack LIFO khi gọi đệ quy factorial(4) và quy tắc tìm biến LEGB (Local → Enclosing/nonlocal → Global → Built-in).",
            }
        ],
        "sections": [
            {
                "heading": "1. Khai báo hàm, Return & Call Stack LIFO (Slide w05)",
                "bullets": [
                    "Cú pháp: `def ten_ham(tham_so):` kèm `\"\"\"docstring\"\"\"` (tùy chọn) và `return`. Hàm phải định nghĩa TRƯỚC khi gọi.",
                    "Nếu hàm KHÔNG có lệnh `return` (hoặc `return` trống), giá trị trả về mặc định là `None`. Hàm có thể trả về nhiều giá trị cùng lúc (tự đóng gói thành Tuple).",
                    "Nguyên tắc thực thi hàm: LIFO (Last-In, First-Out) trên ngăn xếp lời gọi (Call Stack).",
                    "2 loại hàm: Built-in / Thư viện chuẩn và User-defined (người dùng tự định nghĩa). Hàm có thể khai báo trong module, trong class hoặc lồng trong một hàm khác.",
                ],
            },
            {
                "heading": "2. Phạm vi biến (Scope) & Tham số nâng cao",
                "bullets": [
                    "Biến cục bộ (local) chỉ sống bên trong hàm. Nếu trong hàm có phép gán `s = s + '!'` cho biến trùng tên biến ngoài mà KHÔNG khai báo `global s`, Python báo lỗi `UnboundLocalError`!",
                    "`global x`: tham chiếu và sửa biến toàn cục ở cấp module. `nonlocal x`: tham chiếu và sửa biến cục bộ của hàm cha bao ngoài (trong hàm lồng nhau).",
                    "Tham số mặc định phải đặt SAU các tham số bắt buộc (`def f(a, b=2):` hợp lệ; `def f(a=1, b):` gây SyntaxError!).",
                    "Ký hiệu `/` (positional-only: các tham số trước `/` CHỈ truyền theo vị trí) và `*` (keyword-only: các tham số sau `*` CHỈ truyền theo tên `x=3`).",
                    "`*args` gom các đối số vị trí dư thành **Tuple**; `**kwargs` gom các đối số từ khóa dư thành **Dictionary**.",
                ],
            },
            {
                "heading": "3. Lambda, Đệ quy & Hàm thư viện thông dụng",
                "bullets": [
                    "Lambda (hàm ẩn danh): `lambda params: single_expression`. Nhận nhiều tham số nhưng CHỈ chứa 1 biểu thức đơn (không chứa vòng lặp/câu lệnh gán), thường dùng với `sorted(..., key=lambda ...)`, `map()`, `filter()`, hoặc truyền vào hàm bậc cao `handle(f, x)`.",
                    "Đệ quy (Recursion): hàm tự gọi lại chính nó; BẮT BUỘC có điều kiện dừng (base case). Python giới hạn độ sâu đệ quy mặc định là **1000**; vượt quá sẽ ném `RecursionError`.",
                    "Hàm thông dụng trên slide: `math` (`sqrt, pow, log, log10, exp, radians, degrees, fabs`), `round(val, prec)` (hỗ trợ `prec < 0` làm tròn hàng chục/trăm: `round(3666.67, -2) == 3700.0`), `datetime.strftime('%Y-%m-%d %H:%M:%S')`, `random.randrange(start, stop, step)`, `eval('1+2*3')`.",
                ],
            },
            {
                "heading": "4. Module & Package trong Python (Trọng tâm đề thi!)",
                "bullets": [
                    "Module là một tập tin `.py` chứa các hàm, biến, class có thể tái sử dụng giúp chia nhỏ chương trình lớn.",
                    "Package là một thư mục chứa nhiều module con (thường có file `__init__.py` để đánh dấu gói và khởi tạo package).",
                    "Biến đặc biệt `__name__`: khi file chạy trực tiếp thì `__name__ == '__main__'`; khi file được import làm module bởi file khác thì `__name__` bằng tên module.",
                ],
                "table": {
                    "headers": ["Cú pháp Import", "Cách gọi thành phần", "Ghi chú quan trọng"],
                    "rows": [
                        ["import math", "math.sqrt(25), math.pi", "An toàn nhất, không xung đột tên"],
                        ["import numpy as np", "np.array([1, 2])", "Dùng từ khóa `as` tạo bí danh ngắn gọn"],
                        ["from math import pi, sqrt", "sqrt(25), pi", "Chỉ nạp thành phần cụ thể, gọi trực tiếp không cần tiền tố"],
                        ["from math import *", "sqrt(25), sin(0)", "Nạp toàn bộ, dễ gây ghi đè/xung đột tên biến!"],
                    ],
                },
            },
        ],
        "examples": [
            {
                "title": "Ví dụ 5.1: Scope (local / global / nonlocal), *args, **kwargs & Lambda",
                "code": "x = 10\ndef demo_scope():\n    x = 99  # biến local, không đổi x toàn cục\n    return x\n\ndef tong_args(*args, **kwargs):\n    return type(args).__name__, sum(args), kwargs.get('don_vi', '')\n\nprint('demo:', demo_scope(), '| global x:', x)\nprint('args:', tong_args(2, 4, 6, don_vi='đ'))\nprint('round -2:', round(3666.67, -2))\nprint('sorted lambda:', sorted([('B', 10), ('A', 20), ('C', 10)], key=lambda t: (t[1], t[0])))",
                "expected_output": "demo: 99 | global x: 10\nargs: ('tuple', 12, 'đ')\nround -2: 3700.0\nsorted lambda: [('B', 10), ('C', 10), ('A', 20)]",
                "note": "Lưu ý `*args` có kiểu `tuple`, `**kwargs` có kiểu `dict`, và `round(3666.67, -2)` làm tròn đến hàng trăm!",
                "runnable": True,
            }
        ],
        "pitfalls": [
            "Viết `x = 5; def f(): x = x + 1; f()` sẽ gây `UnboundLocalError` (KHÔNG phải ra 6!), vì có phép gán cho `x` nên Python xem `x` là biến cục bộ chưa khởi tạo.",
            "Nhầm giữa `print(a + b)` và `return a + b`: hàm chỉ `print` mà không `return` thì khi gán `k = f()` biến `k` sẽ có giá trị `None`!",
            "Đặt tham số có giá trị mặc định TRƯỚC tham số không có mặc định (`def f(a=1, b):`) là lỗi cú pháp `SyntaxError`.",
            "Truyền độ (30°) trực tiếp vào `math.sin(30)` là sai toán học — các hàm lượng giác trong `math` nhận **radian** (`math.sin(math.radians(30))`).",
        ],
        "quick_check": [
            {
                "q": "Trong định nghĩa `def f(*args, **kwargs):`, kiểu dữ liệu của `args` và `kwargs` lần lượt là gì?",
                "options": ["list và dict", "tuple và dict", "tuple và set", "list và tuple"],
                "answer": 1,
                "explain": "*args đóng gói các đối số vị trí thành tuple; **kwargs đóng gói các đối số từ khóa thành dictionary.",
            },
            {
                "q": "Từ khóa nào dùng để đổi tên (tạo bí danh) khi import một module trong Python?",
                "options": ["alias", "rename", "as", "from"],
                "answer": 2,
                "explain": "Slide w05 trang 34: dùng từ khóa `as` (ví dụ `import math as m`, `import numpy as np`).",
            },
        ],
    },

    # =========================================================================
    # CHƯƠNG 6: LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG (CLASS & OOP)
    # =========================================================================
    {
        "id": "ch06_oop_class",
        "code": "C06",
        "title": "Lập trình Hướng đối tượng (Class & OOP)",
        "short_title": "Class & OOP (Trọng tâm)",
        "slide_ref": "w08-w09-c06, Python_OOP.pdf · GV. Phan Thị Thể",
        "exam_weight": "2–3 câu lý thuyết + 2–3 câu thực hành + 1 câu TỰ LUẬN 3 ĐIỂM!",
        "practice_topic": "OOP & Class",
        "summary": (
            "Trọng tâm cả trắc nghiệm lẫn câu Tự luận 3 điểm: Class & Instance, __init__, Class vs Instance Attribute, "
            "5 vai trò dấu gạch dưới (_) & Name Mangling, @property, Magic Methods (+ - * == __str__), 4 trụ cột OOP (Đóng gói, Kế thừa, Đa hình, Trừu tượng ABC), Aggregation vs Composition và Garbage Collection (__del__)."
        ),
        "diagrams": [
            {
                "type": "svg",
                "id": "svg_oop_pillars",
                "caption": "Hình 6.1: Sơ đồ UML tổng hợp 4 quan hệ OOP (Kế thừa ◁—, Aggregation ◇—, Composition ◆—) và cơ chế Name Mangling (__var → _Class__var).",
            }
        ],
        "sections": [
            {
                "heading": "1. Class, Object, Thuộc tính lớp vs Đối tượng & Built-in Attrs",
                "bullets": [
                    "Class là bản thiết kế (template) định nghĩa thuộc tính (attributes) và phương thức (methods); Object/Instance là thể hiện cụ thể tạo từ class (`c = Circle(5)`).",
                    "Hàm khởi tạo `__init__(self, ...)` tự động chạy khi tạo đối tượng; `self` là tham chiếu tới chính instance hiện tại (bắt buộc là tham số đầu tiên của instance method).",
                    "Thuộc tính lớp (Class Attribute) khai báo ngoài phương thức, dùng chung cho MỌI instance (thường dùng đếm số đối tượng `Xe.dem += 1`). Khi gán `obj.class_attr = val` sẽ tạo thuộc tính RIÊNG che khuất trên `obj` mà không làm đổi thuộc tính lớp!",
                    "5 thuộc tính dựng sẵn của lớp (Slide w08 trang 5): `__dict__` (namespace dạng dict), `__doc__` (docstring), `__name__` (tên lớp), `__module__`, `__bases__` (tuple các lớp cha).",
                    "4 hàm động trên thuộc tính: `getattr(obj, name[, default])`, `hasattr(obj, name)`, `setattr(obj, name, val)`, `delattr(obj, name)`.",
                ],
            },
            {
                "heading": "2. Quy ước Dấu gạch dưới (_), Đóng gói & @property",
                "table": {
                    "headers": ["Ký hiệu", "Ý nghĩa & Cơ chế Python", "Ví dụ"],
                    "rows": [
                        ["name (Public)", "Truy cập tự do mọi nơi", "self.name = 'An'"],
                        ["_name (Protected)", "Quy ước nội bộ lớp & lớp con (vẫn truy cập được từ ngoài)", "self._balance = 100"],
                        ["__name (Private / Mangling)", "Python đổi tên thành `_ClassName__name` để tránh đè khi kế thừa!", "self.__age → obj._Person__age"],
                        ["__name__ (Dunder / Magic)", "Phương thức đặc biệt Python tự gọi", "__init__, __str__, __add__, __del__"],
                        ["name_ / _", "Tránh trùng từ khóa (`class_`) hoặc biến bỏ qua (`for _ in range(5)`)", "a, *_, b = (1,2,3,4)"],
                    ],
                },
                "bullets": [
                    "`@property` biến phương thức getter thành thuộc tính đọc tự nhiên (`obj.age`), kết hợp `@age.setter` để kiểm soát ràng buộc (`if val <= 0: raise ValueError(...)`) ngay cả khi gán trong `__init__`!",
                ],
            },
            {
                "heading": "3. Nạp chồng toán tử (Magic Methods) & 4 Trụ cột OOP",
                "bullets": [
                    "Magic methods thường gặp: `__str__` (khi gọi `print(obj)` / `str(obj)`), `__repr__`, `__add__` (`+`), `__sub__` (`-`), `__mul__` (`*`), `__truediv__` (`/`), `__floordiv__` (`//`), `__neg__` (`-obj`), `__eq__` (`==`), `__lt__` (`<`), `__len__` (`len(obj)`).",
                    "Kế thừa (Inheritance): `class Sub(Base):` tái sử dụng mã lớp cha, gọi hàm lớp cha bằng `super().__init__(...)`. Hỗ trợ đa kế thừa `class C(A, B):`. Kiểm tra bằng `isinstance(obj, Class)` và `issubclass(Sub, Base)`.",
                    "Đa hình (Polymorphism): lớp con ghi đè (override) phương thức cùng tên với lớp cha; khi duyệt danh sách đối tượng đa hình chỉ cần gọi `obj.tinh_phi()` mà KHÔNG dùng `if type(obj) == ...`!",
                    "Trừu tượng (Abstraction): kế thừa `ABC` và gắn `@abstractmethod` (`from abc import ABC, abstractmethod`). KHÔNG thể khởi tạo trực tiếp lớp trừu tượng (gây `TypeError`), lớp con BẮT BUỘC cài đặt mọi phương thức trừu tượng.",
                    "Aggregation (Kết tập `◇—`) vs Composition (Hợp thành `◆—`): cả hai đều là quan hệ `has-a` (chứa đối tượng khác). Aggregation thì đối tượng con tồn tại độc lập (VD: Ward chứa danh sách Person); Composition thì đối tượng con gắn chặt vòng đời / ủy quyền hành vi (VD: DeliveryVehicle sở hữu ServicePolicy).",
                    "Hủy đối tượng: Garbage Collector giải phóng khi số tham chiếu (reference count) về 0; destructor `__del__(self)` được gọi trước khi hủy.",
                ],
            },
        ],
        "examples": [
            {
                "title": "Ví dụ 6.1: @property, ABC, Kế thừa, Đa hình & Name Mangling",
                "code": "from abc import ABC, abstractmethod\n\nclass Shape(ABC):\n    count = 0  # Class attribute\n    def __init__(self, name):\n        self.__name = name\n        Shape.count += 1\n    @property\n    def name(self):\n        return self.__name\n    @abstractmethod\n    def area(self): pass\n\nclass Rect(Shape):\n    def __init__(self, w, h):\n        super().__init__('Rect')\n        self.w, self.h = w, h\n    def area(self):\n        return self.w * self.h\n\nr = Rect(3, 4)\nr.__name = 'Fake'  # chỉ tạo thuộc tính mới, không sửa _Shape__name!\nprint(r.name, '| area:', r.area(), '| count:', Shape.count)\nprint('isinstance Shape:', isinstance(r, Shape))",
                "expected_output": "Rect | area: 12 | count: 1\nisinstance Shape: True",
                "note": "Chú ý bẫy Name Mangling: `r.__name = 'Fake'` KHÔNG thay đổi `self.__name` (vốn được lưu là `_Shape__name`)!",
                "runnable": True,
            }
        ],
        "pitfalls": [
            "Quên tham số `self` khi định nghĩa phương thức trong class → gọi `obj.method()` sẽ ném `TypeError: takes 0 positional arguments but 1 was given`!",
            "Khởi tạo trực tiếp lớp trừu tượng kế thừa `ABC` còn `@abstractmethod` → ném `TypeError: Can't instantiate abstract class`!",
            "Gán `tk.__so_du = 999` từ bên ngoài KHÔNG sửa được biến private `self.__so_du` bên trong lớp (vì Python đổi tên thành `_TaiKhoan__so_du`).",
            "Bẫy bài tự luận OOP: gọi `if type(v) == CargoVan:` trong lớp quản lý sẽ mất điểm đa hình; phải định nghĩa phương thức chung ở lớp cha và override ở lớp con!",
        ],
        "quick_check": [
            {
                "q": "Cho lớp `Person` có thuộc tính `self.__age = 20`. Khi chạy `p = Person(); p.__age = 99; p.showAge()` (trong đó `showAge` in `self.__age`), kết quả in ra là?",
                "options": ["99", "20", "Lỗi AttributeError", "None"],
                "answer": 1,
                "explain": "Slide w08 trang 25: Do Name Mangling, bên trong lớp lưu là `_Person__age = 20`; lệnh `p.__age = 99` bên ngoài chỉ tạo thêm thuộc tính mới nên `showAge()` vẫn in 20.",
            },
            {
                "q": "Hàm `isinstance(sub_obj, BaseClass)` trả về giá trị gì khi `sub_obj` là đối tượng của lớp con kế thừa từ `BaseClass`?",
                "options": ["False", "True", "None", "Lỗi TypeError"],
                "answer": 1,
                "explain": "Slide w08 trang 24: isinstance(obj, cls) trả về True nếu obj là thể hiện của cls hoặc của bất kỳ lớp con (subclass) nào của cls.",
            },
        ],
    },

    # =========================================================================
    # CHƯƠNG 7: PHÂN TÍCH DỮ LIỆU & THƯ VIỆN NUMPY
    # =========================================================================
    {
        "id": "ch07_numpy",
        "code": "C07",
        "title": "Phân tích dữ liệu & Thư viện NumPy",
        "short_title": "Phân tích DL & NumPy",
        "slide_ref": "w10-w11-c07, ND-Array-Numpy · GV. Phan Thị Thể",
        "exam_weight": "2 câu lý thuyết Packages + 2–3 câu thực hành output/điền code",
        "practice_topic": "NumPy & Pandas",
        "summary": (
            "6 bước tiến trình phân tích dữ liệu (ETL vs ELT, Data Warehouse vs Data Lake), 4 loại phân tích dữ liệu; "
            "mảng NumPy ndarray (ndim, shape, dtype, astype), khởi tạo, indexing/slicing, view vs copy, reshape(-1), concatenate/stack/split, đại số tuyến tính & thống kê theo axis."
        ),
        "diagrams": [
            {
                "type": "svg",
                "id": "svg_numpy_axes",
                "caption": "Hình 7.1: Cấu trúc ndarray 1D / 2D / 3D, thuộc tính shape/ndim và quy tắc trục axis=0 (dọc theo cột ↓) vs axis=1 (ngang theo hàng →).",
            }
        ],
        "sections": [
            {
                "heading": "1. Khái niệm Phân tích dữ liệu (Slide w10-w11 trang 4–14)",
                "bullets": [
                    "6 bước tiến trình phân tích dữ liệu: (1) Thu thập dữ liệu (Collection — ETL: biến đổi trước khi nạp; ELT: nạp kho rồi mới biến đổi), (2) Lưu trữ (Storage — Data Warehouse cho dữ liệu quan hệ có cấu trúc vs Data Lake cho cả có cấu trúc & phi cấu trúc), (3) Xử lý (Tập trung / Phân tán / Theo lô Batch / Thời gian thực), (4) Làm sạch (Cleansing — xóa trùng lặp, thiếu, nhiễu; bước BẮT BUỘC trước khi phân tích), (5) Phân tích (Analysis), (6) Trực quan hóa (Visualization).",
                    "4 loại hình phân tích dữ liệu: Mô tả (Descriptive — chuyện gì đã/đang xảy ra?), Chẩn đoán (Diagnostic — tại sao xảy ra?), Dự đoán (Predictive — chuyện gì sẽ xảy ra trong tương lai?), Đề xuất (Prescriptive — nên làm gì tối ưu nhất?).",
                ],
            },
            {
                "heading": "2. Mảng NumPy (ndarray): Tạo mảng & Thuộc tính",
                "bullets": [
                    "Cài đặt `pip install numpy`, khai báo `import numpy as np`. Nhanh và gọn bộ nhớ hơn Python list nhiều lần vì lưu mảng đồng nhất (cùng kiểu `dtype`) liên tiếp trên RAM.",
                    "Thuộc tính quan trọng: `arr.ndim` (số chiều), `arr.shape` (tuple kích thước từng chiều), `arr.size` (tổng số phần tử), `arr.dtype` (kiểu phần tử: `'i'` int, `'f'` float, `'b'` bool, `'S'` byte-string, `'U'` unicode, `'O'` object). Ép kiểu mảng: `arr.astype('i')` hoặc `arr.astype(float)`.",
                    "Tạo mảng: `np.array([1,2,3], ndmin=2)`, `np.zeros((2,3))`, `np.ones((2,3))`, `np.full((2,2), 7)`, `np.arange(start, stop, step)`, `np.linspace(start, stop, num)` (chia đều `num` điểm, CÓ tính cả `stop`!), `np.eye(n)` / `np.identity(n)` (ma trận đơn vị), `np.diag(arr)`, `np.random.seed(42)`, `np.random.randn(...)`.",
                    "Lưu & đọc file: `np.save/load` (`.npy`), `np.savez` (nhiều mảng `.npz`), `np.savetxt/loadtxt` (text).",
                ],
            },
            {
                "heading": "3. Indexing, Slicing, Copy vs View, Biến đổi & Tính toán",
                "table": {
                    "headers": ["Nhóm thao tác", "Cú pháp NumPy chuẩn", "Kết quả / Ghi chú quan trọng"],
                    "rows": [
                        ["Truy xuất 2D", "arr[row, col] hoặc arr[row][col]", "arr[1, 0] lấy hàng 1, cột 0; arr[:, 1] lấy toàn bộ cột 1"],
                        ["Slicing bước nhảy", "arr[::2] / arr[1::2]", "Lấy các phần tử ở vị trí chẵn / lẻ"],
                        ["Copy vs View", "x = arr.copy() vs y = arr.view()", "Slicing tạo VIEW (chung dữ liệu, sửa y sẽ sửa arr!); copy() tạo bản sao độc lập"],
                        ["Đổi kích thước", "arr.reshape(4, 3) / arr.reshape(-1)", "-1 để NumPy tự tính chiều còn lại; reshape(-1) trải phẳng 1D"],
                        ["Ghép & Tách", "np.concatenate((a,b), axis=0), vstack, hstack, split", "vstack ghép dọc (thêm hàng), hstack ghép ngang (thêm cột)"],
                        ["Đại số tuyến tính", "arr.T, A @ B / np.dot(A, B), np.trace(A), np.linalg.det/pinv/norm", "A * B là nhân từng phần tử (element-wise); A @ B là nhân ma trận!"],
                        ["Thống kê & Tìm kiếm", "sum/mean/min/max(axis=...), argmax, argmin, argsort, np.where(arr==4), np.sort(arr)", "axis=0 gom theo cột (↓); axis=1 gom theo hàng (→); keepdims=True giữ nguyên số chiều"],
                    ],
                },
            },
        ],
        "examples": [
            {
                "title": "Ví dụ 7.1: Shape, Axis=0 vs Axis=1, Reshape(-1) & nhân ma trận",
                "code": "# Mô phỏng kết quả chuẩn của NumPy (chạy trực tiếp bằng Python chuẩn)\n# import numpy as np\n# a = np.array([[1, 2, 3], [4, 5, 6]])\n# print(a.shape, a.ndim, a.size) -> (2, 3) 2 6\n# print(a.sum(axis=0))           -> [5 7 9]   (cộng dọc từng cột)\n# print(a.sum(axis=1))           -> [6 15]    (cộng ngang từng hàng)\n# print(a.reshape(3, -1))        -> [[1 2], [3 4], [5 6]]\n# print(a[:, 1:])                -> [[2 3], [5 6]]\n\na = [[1, 2, 3], [4, 5, 6]]\nprint('shape:', (len(a), len(a[0])), 'ndim: 2, size: 6')\nprint('sum axis=0 (theo cot):', [sum(col) for col in zip(*a)])\nprint('sum axis=1 (theo hang):', [sum(row) for row in a])",
                "expected_output": "shape: (2, 3) ndim: 2, size: 6\nsum axis=0 (theo cot): [5, 7, 9]\nsum axis=1 (theo hang): [6, 15]",
                "note": "Ghi nhớ quy tắc vàng: mảng (2, 3) khi `sum(axis=0)` triệt tiêu trục 0 (2 hàng) còn 3 cột `[5, 7, 9]`; `sum(axis=1)` triệt tiêu trục 1 (3 cột) còn 2 hàng `[6, 15]`!",
                "runnable": True,
            }
        ],
        "pitfalls": [
            "Nhầm thuộc tính số chiều `arr.ndim` với tham số khởi tạo `ndmin=2` (slide w10 câu 3 ghi nhầm `ndmin`, thuộc tính đúng trong Python là **`arr.ndim`**!).",
            "Slicing trên NumPy (`b = a[1:3]`) trả về **VIEW** (không phải copy như List Python!). Sửa `b[0] = 99` sẽ làm thay đổi trực tiếp mảng gốc `a`!",
            "Phép nhân `A * B` là nhân từng cặp phần tử tương ứng (element-wise), KHÔNG phải nhân ma trận (phải dùng `A @ B` hoặc `np.dot(A, B)`).",
            "`arr.reshape(4, 3)` chỉ hợp lệ khi tổng số phần tử bằng `4 * 3 = 12`; nếu `arr.size` khác 12 sẽ báo lỗi `ValueError`!",
        ],
        "quick_check": [
            {
                "q": "Cho `a = np.array([[1, 2, 3], [4, 5, 6]])`. Kết quả của `a.sum(axis=0)` là gì?",
                "options": ["array([6, 15])", "array([5, 7, 9])", "21", "array([[5, 7, 9]])"],
                "answer": 1,
                "explain": "axis=0 tính tổng dọc theo từng cột: [1+4, 2+5, 3+6] = [5, 7, 9].",
            },
            {
                "q": "Thuộc tính nào trả về số chiều của một mảng NumPy `arr`?",
                "options": ["arr.shape", "arr.ndim", "arr.size", "arr.dtype"],
                "answer": 1,
                "explain": "arr.ndim trả về số chiều (int); arr.shape trả về tuple kích thước các chiều; arr.size là tổng số phần tử.",
            },
        ],
    },

    # =========================================================================
    # CHƯƠNG 8: TRỰC QUAN HÓA DỮ LIỆU VỚI MATPLOTLIB
    # =========================================================================
    {
        "id": "ch08_matplotlib",
        "code": "C08",
        "title": "Biểu diễn dữ liệu đồ họa với Matplotlib",
        "short_title": "Biểu đồ Matplotlib",
        "slide_ref": "w12-w13-c08 · GV. Phan Thị Thể",
        "exam_weight": "1–2 câu lý thuyết Packages + 2 CÂU HÌNH ẢNH BIỂU ĐỒ!",
        "practice_topic": "Matplotlib & Biểu đồ",
        "summary": (
            "Cấu trúc Figure & Axes, bảng mã định dạng màu/marker/nét vẽ `fmt`, 6+ loại biểu đồ chuẩn slide cô Thể "
            "(plot, bar, barh, hist, scatter, pie, contour, 3D mplot3d), chèn chữ & công thức TeX, legend/grid/axis('equal'), và chia phân vùng subplot / subplots / subplot2grid."
        ),
        "diagrams": [
            {
                "type": "image",
                "src": "/charts/theory_mpl_anatomy.png",
                "width": 940,
                "height": 550,
                "caption": "Hình 8.1: Giải phẫu đầy đủ một biểu đồ Matplotlib (Title, Xlabel, Ylabel, Legend, Grid, Marker, Annotate, TeX math).",
            },
            {
                "type": "image",
                "src": "/charts/theory_mpl_gallery.png",
                "width": 1240,
                "height": 760,
                "caption": "Hình 8.2: 6 loại biểu đồ cốt lõi theo đúng dữ liệu trong Slide w12-w13 của cô Thể.",
            },
            {
                "type": "image",
                "src": "/charts/theory_mpl_subplots.png",
                "width": 1100,
                "height": 610,
                "caption": "Hình 8.3: Minh họa chia phân vùng linh hoạt bằng `plt.subplot2grid((3,3), loc, rowspan, colspan)` (Slide 30 cô Thể).",
            },
        ],
        "sections": [
            {
                "heading": "1. Khai báo, Figure/Axes & Chuỗi định dạng `fmt` (Slide 4–7)",
                "bullets": [
                    "Khai báo chuẩn: `import matplotlib.pyplot as plt` hoặc `from matplotlib import pyplot as plt`.",
                    "2 cách lập trình: (1) Pyplot trực tiếp (`plt.plot`, `plt.title`, `plt.xlabel`, `plt.show`, `plt.savefig('out.png')`), (2) Hướng đối tượng (`fig = plt.figure()`, `ax = fig.add_axes([0,0,1,1])`, `ax.set_title(...)`, `ax.set_xlabel(...)`).",
                    "Hàm ảnh: `imread()` đọc ảnh thành mảng, `imshow()` hiển thị ảnh, `imsave()` lưu mảng thành ảnh.",
                ],
                "table": {
                    "headers": ["Thành phần `fmt`", "Các mã hay ra thi (Slide 7)", "Ví dụ `plt.plot(x, y, 'ro--')`"],
                    "rows": [
                        ["Màu sắc (Color)", "'b' Blue, 'g' Green, 'r' Red, 'c' Cyan, 'm' Magenta, 'y' Yellow, 'k' Black, 'w' White", "'r' = màu đỏ (CHÚ Ý: 'k' là ĐEN, 'b' là XANH DƯƠNG!)"],
                        ["Điểm đánh dấu (Marker)", "'.' điểm, 'o' tròn, 'x' chữ X, 'D' thoi, 's' vuông, '+' cộng, '^' tam giác", "'o' = chấm tròn tại mỗi điểm dữ liệu"],
                        ["Kiểu đường (Linestyle)", "'-' nét liền, '--' nét đứt, '-.' gạch chấm, ':' nét chấm", "'--' = đường nối nét đứt"],
                    ],
                },
            },
            {
                "heading": "2. Chọn đúng loại biểu đồ & Tham số hay gặp (Slide 8–22)",
                "table": {
                    "headers": ["Hàm vẽ", "Mục đích sử dụng", "Tham số quan trọng cần nhớ"],
                    "rows": [
                        ["plt.plot(x, y, fmt)", "Biểu đồ đường / đồ thị hàm số 2D theo xu hướng", "label='...', linewidth, linestyle, marker, color"],
                        ["plt.bar(x, h) / barh()", "So sánh giá trị giữa các nhóm rời rạc (cột đứng / ngang)", "width=0.25 (vẽ cột ghép: X+0.00, X+0.25, X+0.50), bottom (xếp chồng)"],
                        ["plt.hist(a, bins=...)", "Phân bố tần suất dữ liệu số liên tục", "bins=[0,25,50,75,100] chia khoảng đếm số phần tử trong mỗi bin"],
                        ["plt.scatter(x, y)", "Biểu đồ phân tán quan sát tương quan 2 biến x, y", "color, s (kích thước chấm), alpha"],
                        ["plt.pie(vals, labels=...)", "Biểu đồ tròn thể hiện cơ cấu tỷ trọng % (< 6 phần, tổng 100%)", "autopct='%1.2f%%' hiện %, ax.axis('equal') để hình tròn không bị méo elip"],
                        ["contour / contourf / 3D", "Đường đồng mức 2D của bề mặt Z=f(X,Y) & đồ thị 3D", "from mpl_toolkits import mplot3d; projection='3d', plot3D, plot_surface"],
                    ],
                },
            },
            {
                "heading": "3. Văn bản, Công thức TeX & Chia nhiều phân vùng (Slide 23–30)",
                "bullets": [
                    "Văn bản: `title` (tiêu đề Axes), `suptitle` (tiêu đề chung cả Figure), `xlabel`/`ylabel`, `text(x, y, s)` (theo tọa độ Axes), `figtext` (theo Figure), `annotate(text, xy=(...), xytext=(...), arrowprops=...)` (chú thích có mũi tên).",
                    "Công thức toán TeX: dùng raw string bọc trong cặp `$`, ví dụ `r'$\\alpha_i > \\beta_i$'` hoặc `r'$E = mc^2$'`.",
                    "Chia phân vùng: `plt.subplot(nrows, ncols, index)` (index đánh từ **1** trái→phải, trên→dưới; có thể gộp ô `subplot(2,2,(3,4))`), `fig, ax = plt.subplots(2, 2)` (truy cập mảng `ax[0][0]` đánh từ **0**!), `plt.subplot2grid(shape, loc, rowspan, colspan)` (loc đánh từ **0**!), `plt.tight_layout()` chống chồng chữ.",
                ],
            },
        ],
        "examples": [
            {
                "title": "Ví dụ 8.1: Đoạn code chuẩn vẽ 2 đường tròn đồng tâm (Slide 26 cô Thể)",
                "code": "# import numpy as np\n# import matplotlib.pyplot as plt\n# theta = np.arange(0, 2 * np.pi, 0.01)\n# for r in (4, 5):\n#     plt.plot(r * np.cos(theta), r * np.sin(theta))\n# plt.legend(['r1 = 4', 'r2 = 5'])\n# plt.axis('equal')   # giữ tỷ lệ trục x, y bằng nhau để hình tròn không bị dẹt\n# plt.grid(True)\n# plt.savefig('circles.png')\n# plt.show()\nprint('2 đường tròn đồng tâm r=4 và r=5, có legend, lưới grid và axis equal!')",
                "expected_output": "2 đường tròn đồng tâm r=4 và r=5, có legend, lưới grid và axis equal!",
                "note": "Lưu ý: `plt.savefig()` PHẢI gọi TRƯỚC `plt.show()`, vì sau `plt.show()` figure đã bị xóa trắng!",
                "runnable": True,
            }
        ],
        "pitfalls": [
            "Nhầm chữ `'k'` là màu gì: trong Matplotlib `'b'` là Blue (xanh dương), còn `'k'` là **Black** (đen)!",
            "Chỉ số `index` của `plt.subplot(2, 2, index)` bắt đầu từ **1** (1..4), trong khi mảng `ax[r][c]` của `plt.subplots(2, 2)` và `loc=(r, c)` của `subplot2grid` bắt đầu từ **0**!",
            "Phân biệt `plt.subplot(2, 1, 1)` (2 HÀNG x 1 CỘT → xếp dọc trên-dưới) với `plt.subplot(1, 2, 1)` (1 HÀNG x 2 CỘT → xếp ngang trái-phải)!",
            "Gọi `plt.savefig()` SAU `plt.show()` sẽ lưu ra ảnh trắng trơn; luôn gọi `savefig()` trước `show()`.",
        ],
        "quick_check": [
            {
                "q": "Định dạng `'ro--'` trong `plt.plot(x, y, 'ro--')` có ý nghĩa gì?",
                "options": ["Đường màu đỏ nét liền, chấm vuông", "Đường màu đỏ nét đứt, điểm đánh dấu hình tròn", "Đường màu cam nét chấm, điểm hình thoi", "Biểu đồ phân tán màu đỏ"],
                "answer": 1,
                "explain": "'r' = Red (đỏ), 'o' = Circle marker (chấm tròn), '--' = Dashed line (nét đứt).",
            },
            {
                "q": "Phương thức nào dùng để lưu biểu đồ Matplotlib hiện tại ra tệp ảnh?",
                "options": ["plt.saveplot()", "plt.exportfig()", "plt.savefig()", "plt.implot()"],
                "answer": 2,
                "explain": "Slide w12-w13 câu 2: `plt.savefig('ten_file.png')` dùng để lưu figure thành tập tin ảnh.",
            },
        ],
    },

    # =========================================================================
    # CHƯƠNG 9: THƯ VIỆN PANDAS (SERIES & DATAFRAME)
    # =========================================================================
    {
        "id": "ch09_pandas",
        "code": "C09",
        "title": "Thư viện Pandas (Series & DataFrame)",
        "short_title": "Pandas Series & DF",
        "slide_ref": "w14-c09 · GV. Phan Thị Thể",
        "exam_weight": "2 câu lý thuyết Packages + 2–3 câu thực hành loc/iloc/lọc/lỗi",
        "practice_topic": "NumPy & Pandas",
        "summary": (
            "Thư viện Pandas (panel data): Series 1D gắn nhãn, DataFrame 2D bảng tính, đọc/ghi CSV/JSON/Excel, "
            "khám phá dữ liệu (head, tail, info, dtypes, describe, to_string), phân biệt `loc` vs `iloc`, lọc điều kiện `&`/`|`, xử lý thiếu `fillna`/`dropna`, `sort_values`, `cut`/`qcut`, `apply`/`map`, `groupby`, `merge`/`concat` và vẽ biểu đồ."
        ),
        "diagrams": [
            {
                "type": "svg",
                "id": "svg_pandas_anatomy",
                "caption": "Hình 9.1: Cấu trúc DataFrame (Index, Columns, các cột Series) và sự khác biệt cốt lõi giữa `df.loc[a:c]` (LẤY CẢ mốc cuối) vs `df.iloc[0:2]` (KHÔNG lấy mốc cuối).",
            }
        ],
        "sections": [
            {
                "heading": "1. Series (Mảng 1 chiều gắn nhãn) — Slide 5–8",
                "bullets": [
                    "Khai báo: `import pandas as pd`. `Series` giống mảng NumPy 1D nhưng có thêm nhãn chỉ mục (`index`).",
                    "Khởi tạo từ List (`pd.Series([0,1,2], index=['a','b','c'])`), từ Dictionary (nếu truyền `index` có nhãn không có trong dict → giá trị tự điền `NaN`!), hoặc từ Scalar (`pd.Series(5, index=[1,2,3])` → tất cả bằng 5).",
                    "BẪY SLICING SERIES (Slide 6): Cắt theo **nhãn** `ser[:'d']` lấy **BAO GỒM CẢ** `'d'`; cắt theo **vị trí số** `ser[:2]` lấy vị trí 0, 1 (**KHÔNG** gồm 2)! Chuyển sang NumPy array: `np.asarray(ser)` hoặc `ser.to_numpy()`.",
                ],
            },
            {
                "heading": "2. DataFrame (Bảng 2 chiều) — Đọc/Ghi & Khám phá (Slide 9–13)",
                "bullets": [
                    "DataFrame là bảng 2D gồm các hàng (`index`) và các cột (`columns`); mỗi cột là một `Series`.",
                    "Khởi tạo từ Dict các Series/List, từ List, từ NumPy array (`pd.DataFrame(arr, columns=['a','b','c'])`), hoặc đọc file: `pd.read_csv('file.csv')`, `pd.read_json(...)`, `pd.read_excel(...)`. Lưu file: `df.to_csv(...)`, `df.to_excel(...)`, `df.to_json(...)`.",
                    "Khám phá nhanh: `df.head(n)` (n dòng đầu, mặc định 5), `df.tail(n)` (n dòng cuối), `df.info()` (kiểu dữ liệu + số ô non-null), `df.dtypes`, `df.describe()` (thống kê count, mean, std, min, 25%, 50%, 75%, max), `df.to_string()` (trả về toàn bộ bảng dạng chuỗi).",
                ],
                "table": {
                    "headers": ["Cú pháp truy xuất", "Cơ chế", "Ví dụ & Số dòng trả về"],
                    "rows": [
                        ["df['col'] vs df[['c1','c2']]", "1 ngoặc trả Series; 2 ngoặc trả DataFrame", "df[['crim', 'tax']].head()"],
                        ["df.iloc[rows, cols]", "Theo VỊ TRÍ số nguyên (0-based), KHÔNG lấy mốc cuối", "df.iloc[5:10, 2:4] → 5 dòng (5..9), 2 cột (2, 3)"],
                        ["df.loc[row_lbl, col_lbl]", "Theo NHÃN (label), CÓ lấy cả mốc cuối!", "df.loc[10:15] → 6 dòng (nhãn 10,11,12,13,14,15)!"],
                        ["df[(cond1) & (cond2)]", "Lọc nhiều điều kiện: dùng `&` (và), `|` (hoặc), `~` (phủ định)", "BẮT BUỘC bọc mỗi điều kiện trong ngoặc tròn (...); KHÔNG dùng `and`/`or`!"],
                    ],
                },
            },
            {
                "heading": "3. Xử lý, Biến đổi, Thống kê & Vẽ biểu đồ (Slide 14–31)",
                "bullets": [
                    "Xử lý giá trị rỗng (`NaN`): `df.fillna(130)` điền giá trị thay thế ô rỗng; `df.dropna()` xóa dòng chứa ô rỗng.",
                    "Sắp xếp & Lọc kiểu: `df.sort_values('medv', ascending=False)` hoặc nhiều cột `df.sort_values(['medv', 'tax'], ascending=False)`; `df.select_dtypes('float')`.",
                    "Thống kê cột: `df['tax'].min()`, `.max()`, `.mean()`, `.median()`, `.sum()`. Phân nhóm thống kê: `df.groupby('col').sum()`.",
                    "Chia khoảng (Binning): `pd.cut(s, bins=[...], labels=[...])` chia theo ngưỡng cố định tự chỉ định; `pd.qcut(s, q=3, labels=[...])` tự tính ngưỡng sao cho số phần tử mỗi nhóm xấp xỉ ĐỀU nhau!",
                    "Biến đổi: `df['tax'].apply(lambda x: 2*x)` áp dụng hàm lên từng phần tử; `df['lbl'].map({'low':'thap', 'high':'cao'})` ánh xạ qua dictionary.",
                    "Ghép bảng: `pd.merge(df1, df2, on=..., how=...)` (join theo khóa giống SQL), `pd.concat([df1, df2], axis=0/1)` (nối theo dòng/cột).",
                    "Vẽ biểu đồ trực tiếp từ DataFrame: `df.plot()`, `df.plot(kind='scatter', x='...', y='...')`, `df['col'].plot(kind='hist')`, `df.plot.bar()`, `df.plot.pie(autopct='%1.1f%%')`, `df.boxplot()`.",
                ],
            },
        ],
        "examples": [
            {
                "title": "Ví dụ 9.1: So sánh loc vs iloc, Series missing key -> NaN & lọc điều kiện",
                "code": "# Minh họa chuẩn Pandas (tương đương Slide 6, 12, 23 cô Thể):\n# import pandas as pd\n# data = {'a': -1.3, 'b': 11.7, 'd': 2.0}\n# ser = pd.Series(data, index=['a', 'c', 'b', 'd'])\n# -> ser['c'] là NaN; ser[:'b'] lấy 3 phần tử ['a','c','b']; ser[:2] lấy 2 phần tử ['a','c']!\n# df = pd.DataFrame({'ten': ['An','Binh','Chi','Dung'], 'diem': [8.0, 5.5, 9.0, 7.0]})\n# df.iloc[0:2] -> 2 dòng (An, Binh)\n# df.loc[0:2]  -> 3 dòng (An, Binh, Chi) vì loc lấy CẢ mốc cuối!\n# df[(df['diem'] >= 7) & (df['diem'] < 9)] -> An (8.0), Dung (7.0)\nprint('Series ser[:\"b\"] -> 3 phần tử (inclusive) | ser[:2] -> 2 phần tử (exclusive)')\nprint('DataFrame df.loc[0:2] -> 3 dòng | df.iloc[0:2] -> 2 dòng')\nprint('Lọc nhiều điều kiện dùng & và |, KHÔNG dùng and/or!')",
                "expected_output": "Series ser[:\"b\"] -> 3 phần tử (inclusive) | ser[:2] -> 2 phần tử (exclusive)\nDataFrame df.loc[0:2] -> 3 dòng | df.iloc[0:2] -> 2 dòng\nLọc nhiều điều kiện dùng & và |, KHÔNG dùng and/or!",
                "note": "Đây là 3 bẫy kinh điển nhất trong mọi đề thi Pandas!",
                "runnable": True,
            }
        ],
        "pitfalls": [
            "Dùng `and` / `or` khi lọc DataFrame (`df[df['a']>1 and df['b']>2]`) sẽ gây lỗi `ValueError: The truth value of a Series is ambiguous`! Phải dùng `&` / `|` kèm ngoặc tròn: `df[(df['a']>1) & (df['b']>2)]`.",
            "Nhầm số dòng của `df.loc[0:2]` (3 dòng: 0, 1, 2) với `df.iloc[0:2]` (2 dòng: 0, 1).",
            "Gọi `pd.Series(dict_data, index=['a','c'])` khi `'c'` không có trong `dict_data` KHÔNG báo lỗi mà tự điền `NaN` (và ép kiểu sang `float64`)!",
            "Trong Pandas 2.x mới, `df1.append(df2)` đã bị loại bỏ — hãy dùng `pd.concat([df1, df2])`.",
        ],
        "quick_check": [
            {
                "q": "Cho DataFrame `df` có 10 dòng với chỉ mục mặc định 0..9. Biểu thức `len(df.loc[2:5])` và `len(df.iloc[2:5])` lần lượt bằng bao nhiêu?",
                "options": ["3 và 3", "4 và 3", "3 và 4", "4 và 4"],
                "answer": 1,
                "explain": "df.loc[2:5] lấy bao gồm cả nhãn 5 (2, 3, 4, 5 → 4 dòng); df.iloc[2:5] lấy vị trí 2, 3, 4 (3 dòng).",
            },
            {
                "q": "Để thay thế toàn bộ các ô thiếu giá trị (`NaN`) trong DataFrame `df` bằng số `130`, ta dùng lệnh nào?",
                "options": ["df.replace_na(130)", "df.dropna(130)", "df.fillna(130)", "df.isna(130)"],
                "answer": 2,
                "explain": "Slide w14 trang 31 câu 6: `df.fillna(130)` dùng để điền giá trị thay thế vào các ô rỗng NaN.",
            },
        ],
    },

    # =========================================================================
    # CHƯƠNG 10: TỜ GIẤY A4 MANG VÀO PHÒNG THI (CHEAT SHEET IN 1 TRANG A4)
    # =========================================================================
    {
        "id": "ch10_a4_cheatsheet",
        "code": "A4",
        "title": "Tờ A4 Tổng Hợp Mang Vào Phòng Thi (In / Chép Tay)",
        "short_title": "Tờ A4 Phòng Thi",
        "slide_ref": "Quy định thi: Được mang 01 tờ giấy A4 viết tay · 75 phút (40 TN + 1 TL)",
        "exam_weight": "Bản đồ tổng ôn toàn bộ 40 câu trắc nghiệm + 1 câu tự luận OOP",
        "practice_topic": "all",
        "summary": (
            "Đề thi cho phép sử dụng 01 tờ giấy A4 viết tay! Đây là dàn ý chuẩn nhất để bạn chép gọn lên 2 mặt tờ A4: "
            "độ ưu tiên toán tử, bảng bẫy hay sai, cú pháp String/List/Tuple/Set/Dict, Hàm/Module, OOP/ABC/@property, NumPy, Matplotlib và Pandas."
        ),
        "diagrams": [],
        "is_cheatsheet": True,
        "sections": [
            {
                "heading": "MẶT 1 TỜ A4 — Cơ bản, Control Flow, Chuỗi, Collection & Hàm/Module",
                "table": {
                    "headers": ["Chủ đề", "Công thức & Bẫy CẦN CHÉP LÊN TỜ A4"],
                    "rows": [
                        ["Cơ bản & Toán tử", "Python 1991, thông dịch. 0b(2), 0o(8), 0x(16). Ưu tiên: () → ** (phải→trái: 2**3**2=512) → * / // % → + - → << >> & ^ | → so sánh/in/is → not → and → or. -7//2=-4, -7%2=1. None==False là False. 1.1+2.2==3.3 là False (dùng Decimal('1.1'))."],
                        ["Rẽ nhánh & Lặp", "pass giữ chỗ. Ternary: a if cond else b. while-else / for-else: else CHỈ chạy khi KHÔNG break! range(start, stop, step) không lấy stop. try/except/else(ko lỗi)/finally(luôn chạy)/raise."],
                        ["Chuỗi (str)", "Bất biến (s[0]='x' -> TypeError). s[::-1] đảo chuỗi. find()/rfind() trả -1 nếu ko thấy; split()/join()/strip()/replace()/count()/startswith()/endswith()/isalpha()/isdigit()/isalnum()/center()/ljust()/rjust(). %s,%d,%f, .format(), f'{x:.2f}'."],
                        ["List & Tuple", "List mutable; b=a chung RAM, copy()/a[:] bản sao. append(x) lồng 1 ptử vs extend(it) nối từng ptử. remove(val) lỗi nếu thiếu; pop([i]) trả ptử xóa. sort()/reverse() tại chỗ trả None; sorted() trả list mới. List 2D đúng: [[0]*c for _ in range(r)]. Tuple 1 ptử: (5,). Unpack: a, *mid, b = t (mid là list)."],
                        ["Set & Dict", "Set rỗng: set() ({} là dict!). 1==True, 0==False trong Set. remove(x) lỗi KeyError vs discard(x) an toàn. Hợp |, Giao &, Hiệu -, Đối xứng ^. Dict: d.get(k, def) an toàn; keys(), values(), items(), pop(k), popitem(), update({})."],
                        ["Hàm & Module", "Call stack LIFO. Thiếu return -> trả None. Gán biến trùng tên global trong hàm ko có `global` -> UnboundLocalError! `nonlocal` sửa biến hàm cha. Default param đặt sau. *args=tuple, **kwargs=dict. Đệ quy mặc định max 1000 (RecursionError). Import: `import m as a`, `from m import x`, `from m import *`."],
                    ],
                },
            },
            {
                "heading": "MẶT 2 TỜ A4 — OOP (Tự luận 3đ), NumPy, Matplotlib & Pandas",
                "table": {
                    "headers": ["Chủ đề", "Công thức & Bẫy CẦN CHÉP LÊN TỜ A4"],
                    "rows": [
                        ["OOP & Class (3đ)", "Class attr dùng chung; self.x riêng instance. `_x` protected; `__x` name mangling -> `_Class__x`. Built-ins: `__dict__, __doc__, __name__, __bases__`. Dynamic: getattr/hasattr/setattr/delattr. `@property` + `@x.setter` kiểm tra điều kiện (`if isinstance(v,bool) or not isinstance(v,(int,float)): raise TypeError`). Magic: `__str__, __repr__, __add__, __sub__, __mul__, __eq__, __lt__, __del__`. Kế thừa `super().__init__()`, `isinstance(o,C)`, `issubclass(S,B)`. Trừu tượng: `from abc import ABC, abstractmethod`. Đa hình: KHÔNG dùng if/elif type()."],
                        ["NumPy (np)", "ndim (số chiều), shape, size, dtype ('i','f','b','S'), astype(). zeros/ones/full/arange/linspace(có stop)/eye/diag. Slicing trả VIEW (chung RAM), muốn độc lập dùng .copy()! reshape(-1) trải 1D. concatenate/vstack/hstack/split. A*B nhân từng ptử vs A@B / np.dot(A,B) nhân ma trận. axis=0 dọc cột (↓), axis=1 ngang hàng (→). np.where(cond), argmax/argmin/argsort."],
                        ["Matplotlib (plt)", "import matplotlib.pyplot as plt. Màu: b(blue), g, r, c, m, y, k(BLACK!), w. Marker: . o x D s + ^. Line: - -- -. : . Biểu đồ: plot, bar/barh, hist(a, bins), scatter, pie(vals, labels, autopct='%1.1f%%') + axis('equal'). subplot(r,c,idx) idx từ 1! subplots(r,c) -> ax[i][j] từ 0! subplot2grid(shape, loc, rowspan, colspan) loc từ 0! savefig() gọi TRƯỚC show(). TeX: r'$E=mc^2$'."],
                        ["Pandas (pd)", "Series 1D có index; thiếu key -> NaN; ser[:'d'] INCLUSIVE vs ser[:2] EXCLUSIVE! DataFrame 2D: read_csv/read_json/to_string/head/tail/info/dtypes/describe. df.loc[a:b] theo NHÃN (LẤY CẢ b) vs df.iloc[0:2] theo VỊ TRÍ (KHÔNG lấy 2). Lọc nhiều ĐK: df[(c1) & (c2)] (dùng &, |, ~ — KHÔNG dùng and/or!). fillna(v), dropna(), sort_values(by, ascending=False), cut(ngưỡng) vs qcut(chia đều số lượng), apply(lambda), map(dict), groupby(), merge(), concat(). Vẽ: df.plot(kind='scatter'/'hist'), df.plot.bar(), df.plot.pie()."],
                    ],
                },
            },
        ],
        "examples": [],
        "pitfalls": [
            "Cấu trúc đề thi thật 75 phút: 40 câu trắc nghiệm (7.0đ = 0.175đ/câu) + 1 câu tự luận OOP (3.0đ). Hãy dành ~40 phút cho 40 câu TN và ~30 phút viết + tự trace câu Tự luận OOP, 5 phút cuối soát lỗi!",
            "Chiến thuật làm 6 câu 'Tìm dòng báo lỗi': luôn quét 5 lỗi kinh điển trước — (1) Phân biệt hoa/thường tên biến, (2) Sửa Tuple/String bất biến, (3) Sai chỉ số IndexError / KeyError, (4) UnboundLocalError / thiếu self / quên import, (5) Dùng `and/or` thay `&/|` trong Pandas hoặc sai shape NumPy!",
        ],
        "quick_check": [],
    },
]

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_full_document(output_path):
    doc = docx.Document()

    # Configure Margins: Top=1", Bottom=1", Left=1.25", Right=1.25"
    section = doc.sections[0]
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1.25)

    # Base Normal Style
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)

    # Header / Title
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_header.paragraph_format.space_before = Pt(0)
    p_header.paragraph_format.space_after = Pt(2)
    r_uni = p_header.add_run("TRƯỜNG ĐẠI HỌC SƯ PHẠM KỸ THUẬT TP. HỒ CHÍ MINH\nKHOA CÔNG NGHỆ THÔNG TIN - BỘ MÔN HỆ THỐNG THÔNG TIN\n\n")
    r_uni.font.name = 'Times New Roman'
    r_uni.font.size = Pt(11)
    r_uni.font.bold = True
    r_uni.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    r_title = p_header.add_run("BÀI TẬP: CẤU TRÚC RẼ NHÁNH VÀ ĐIỀU KIỆN\n")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(16)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0x00, 0x33, 0x99)

    r_sub = p_header.add_run("Môn học: Nhập môn lập trình Python (IPPA233277)\nGVHD: Phan Thị Thể")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(12)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(0x00, 0x33, 0x99)

    doc.add_paragraph() # Spacing

    # Section 1 Heading
    p_sec1 = doc.add_paragraph()
    p_sec1.paragraph_format.space_before = Pt(12)
    p_sec1.paragraph_format.space_after = Pt(6)
    r_sec1 = p_sec1.add_run("PHẦN I: BÀI TẬP TRẮC NGHIỆM")
    r_sec1.font.name = 'Times New Roman'
    r_sec1.font.size = Pt(14)
    r_sec1.font.bold = True
    r_sec1.font.color.rgb = RGBColor(0x00, 0x33, 0x99)

    # Helper for MCQ
    def add_mcq_standard(q_num, q_text, options, correct_idx):
        p_q = doc.add_paragraph()
        p_q.paragraph_format.space_before = Pt(6)
        p_q.paragraph_format.space_after = Pt(2)
        r_q = p_q.add_run(f"Câu {q_num}: {q_text}")
        r_q.font.name = 'Times New Roman'
        r_q.font.size = Pt(12)
        r_q.font.bold = True

        p_opt = doc.add_paragraph()
        p_opt.paragraph_format.space_before = Pt(0)
        p_opt.paragraph_format.space_after = Pt(4)
        for idx, (label, text) in enumerate(options):
            r_opt = p_opt.add_run(f"{label}. {text}")
            r_opt.font.name = 'Times New Roman'
            r_opt.font.size = Pt(12)
            if idx == correct_idx:
                r_opt.font.bold = True
                r_opt.font.highlight_color = WD_COLOR_INDEX.YELLOW
            if idx < len(options) - 1:
                p_opt.add_run("          ")

    def add_mcq_multiline_opts(q_num, q_text, options, correct_idx, code_snippet=None):
        p_q = doc.add_paragraph()
        p_q.paragraph_format.space_before = Pt(6)
        p_q.paragraph_format.space_after = Pt(2)
        r_q = p_q.add_run(f"Câu {q_num}: {q_text}")
        r_q.font.name = 'Times New Roman'
        r_q.font.size = Pt(12)
        r_q.font.bold = True

        if code_snippet:
            p_code = doc.add_paragraph()
            p_code.paragraph_format.space_before = Pt(0)
            p_code.paragraph_format.space_after = Pt(2)
            p_code.paragraph_format.left_indent = Inches(0.2)
            r_c = p_code.add_run(code_snippet)
            r_c.font.name = 'Consolas'
            r_c.font.size = Pt(10.5)

        for idx, (label, text) in enumerate(options):
            p_opt = doc.add_paragraph()
            p_opt.paragraph_format.space_before = Pt(0)
            p_opt.paragraph_format.space_after = Pt(2)
            r_opt = p_opt.add_run(f"{label}. {text}")
            r_opt.font.name = 'Times New Roman'
            r_opt.font.size = Pt(12)
            if idx == correct_idx:
                r_opt.font.bold = True
                r_opt.font.highlight_color = WD_COLOR_INDEX.YELLOW

    def add_fill_in_question(q_num, q_text, code_template, fill_answer):
        p_q = doc.add_paragraph()
        p_q.paragraph_format.space_before = Pt(6)
        p_q.paragraph_format.space_after = Pt(2)
        r_q = p_q.add_run(f"Câu {q_num}: {q_text}")
        r_q.font.name = 'Times New Roman'
        r_q.font.size = Pt(12)
        r_q.font.bold = True

        p_code = doc.add_paragraph()
        p_code.paragraph_format.space_before = Pt(0)
        p_code.paragraph_format.space_after = Pt(2)
        p_code.paragraph_format.left_indent = Inches(0.2)
        r_c = p_code.add_run(code_template)
        r_c.font.name = 'Consolas'
        r_c.font.size = Pt(10.5)

        p_ans = doc.add_paragraph()
        p_ans.paragraph_format.space_before = Pt(0)
        p_ans.paragraph_format.space_after = Pt(4)
        r_lbl = p_ans.add_run("➔ Đáp án điền vào chỗ trống: ")
        r_lbl.font.name = 'Times New Roman'
        r_lbl.font.size = Pt(12)
        r_ans = p_ans.add_run(fill_answer)
        r_ans.font.name = 'Consolas'
        r_ans.font.size = Pt(11)
        r_ans.font.bold = True
        r_ans.font.highlight_color = WD_COLOR_INDEX.YELLOW

    # Câu 1
    add_mcq_multiline_opts(
        1,
        "Cú pháp nào là biểu thức điều kiện if trong Python?",
        [
            ("A", "if expression:\n     # if-block"),
            ("B", "if (expression):\n     # if-block"),
            ("C", "if expression\n     # if-block"),
            ("D", "if (expression)\n     # if-block")
        ],
        0
    )

    # Câu 2
    add_fill_in_question(
        2,
        "Điền vào … để in ra chuỗi “Python programming” với yêu cầu điều kiện a phải lớn hơn b?",
        "a = 50; b = 10\n… a … b …\n    print(\"Python programming\")",
        "[if] [>] [:]  ➔  if a > b:"
    )

    # Câu 3
    add_fill_in_question(
        3,
        "Điền vào … để in ra chuỗi “Python programming” với yêu cầu điều kiện a không bằng b?",
        "a = 50; b = 10\n… a … b …\n    print(\"Python programming\")",
        "[if] [!=] [:]  ➔  if a != b:"
    )

    # Câu 4
    add_fill_in_question(
        4,
        "Điền vào … với yêu cầu điều kiện a bằng b in Yes, ngược lại in No?",
        "a = 50; b = 10\n… a … b …\n    print(\"Yes\")\n…\n    print(\"No\")",
        "[if] [==] [:] [else:]  ➔  if a == b: ... else:"
    )

    # Câu 5
    add_fill_in_question(
        5,
        "Điền vào … với yêu cầu điều kiện a bằng b in 1, a lớn hơn b in 2, ngược lại in 3?",
        "a = 50; b = 10\n… a … b …\n    print(\"1\")\n… a … b …\n    print(\"2\")\n…\n    print(\"3\")",
        "[if] [==] [:] [elif] [>] [:] [else:]"
    )

    # Câu 6
    add_fill_in_question(
        6,
        "Điền vào … với yêu cầu in “Hello” nếu giá trị a bằng b, giá trị c bằng d?",
        "if a == b … c == d:\n    print(\"Hello\")",
        "[and]  ➔  if a == b and c == d:"
    )

    # Câu 7
    add_fill_in_question(
        7,
        "Điền vào … với yêu cầu in “YES” nếu giá trị a bằng b, ngược lại in “NO”?",
        "a = 2; b = 5\nprint(\"YES\") … print(\"NO\")",
        "[if a == b else]  ➔  print(\"YES\") if a == b else print(\"NO\")"
    )

    # Câu 8
    add_fill_in_question(
        8,
        "Điền vào … với yêu cầu in “YES” nếu tồn tại giá trị a hoặc b bằng c?",
        "a = 2; b = 50; c = 2\n…\n    print(\"YES\")",
        "[if a == c or b == c:]"
    )

    # Câu 9
    add_mcq_standard(
        9,
        "Cho biết giá trị của x sau khi thực hiện đoạn lệnh sau:\nx, a, b = 0, 5, 5\nif a > 0:\n    if b < 0:\n        x = x + 5\n    elif a > 5:\n        x = x + 4\n    else:\n        x = x + 3\nelse:\n    x = x + 2",
        [("A", "3"), ("B", "5"), ("C", "4"), ("D", "2")],
        0
    )

    # Câu 10
    add_mcq_standard(
        10,
        "Cho biết kết quả sau khi thực hiện đoạn lệnh sau:\na, b = 12, 5\nprint('True') if b // a else print('False')",
        [("A", "False"), ("B", "Lỗi"), ("C", "True"), ("D", "Tất cả đều sai")],
        0
    )

    # Câu 11
    add_mcq_standard(
        11,
        "Cho biết kết quả sau khi thực hiện đoạn lệnh sau:\nprint('False') if -3 else print('True')",
        [("A", "False"), ("B", "Lỗi"), ("C", "True"), ("D", "Tất cả đều sai")],
        0
    )

    # Câu 12
    add_mcq_standard(
        12,
        "Cho biết kết quả sau khi thực hiện đoạn lệnh sau:\nprint('False') if None else print('True')",
        [("A", "False"), ("B", "Lỗi"), ("C", "True"), ("D", "Tất cả đều sai")],
        2
    )

    # Câu 13
    add_mcq_multiline_opts(
        13,
        "Đoạn lệnh nào dùng để kiểm tra một số tự nhiên n là chẵn hay lẻ?",
        [
            ("A", "print('Lẻ') if n % 2 != 0 else print('Chẵn')"),
            ("B", "print('Lẻ') if n // 2 != 0 else print('Chẵn')"),
            ("C", "print('Lẻ') if n % 2 == 0 else print('Chẵn')"),
            ("D", "print('Lẻ') if n // 2 == 0 else print('Chẵn')")
        ],
        0
    )

    # Câu 14
    add_mcq_multiline_opts(
        14,
        "Phát biểu nào đúng với lệnh finally trong try/catch?",
        [
            ("A", "Sẽ không được thực hiện nếu không phát sinh lỗi"),
            ("B", "Luôn được thực hiện dù có lỗi hay không"),
            ("C", "Chỉ được thực hiện nếu liên quan đến lỗi nghiệp vụ"),
            ("D", "Tất cả đều sai")
        ],
        1
    )

    # Câu 15
    add_mcq_multiline_opts(
        15,
        "Viết câu lệnh điều kiện với yêu cầu sau: Nếu z nằm trong đoạn [-5; -1] hoặc [1; 5] thì in ra màn hình TRUE?",
        [
            ("A", "if(z >= -5 or z <= -1) and (z >= 1 or z <= 5): print('TRUE')"),
            ("B", "if(z >= -5 or z <= -1) or (z >= 1 or z <= 5): print('TRUE')"),
            ("C", "if(z >= -5 and z <= -1) or (z >= 1 and z <= 5): print('TRUE')"),
            ("D", "if(z >= -5 and z <= -1) and (z >= 1 and z <= 5): print('TRUE')")
        ],
        2
    )

    # Câu 16
    add_mcq_multiline_opts(
        16,
        "Trong Python, cấu trúc try … catch … dùng để làm gì?",
        [
            ("A", "Xử lý các ngoại lệ tránh chương trình dừng đột ngột"),
            ("B", "Kiểm tra đoạn lệnh có đúng với yêu cầu chức năng"),
            ("C", "Để bắt lấy các giá trị đang xử lý trong khối lệnh"),
            ("D", "Tất cả đều sai")
        ],
        0
    )

    # Câu 17
    add_mcq_standard(
        17,
        "Để hiển thị lỗi mà không dùng try/catch ta sử dụng từ khóa nào kết với cấu trúc kiểm tra điều kiện:",
        [("A", "raise"), ("B", "print"), ("C", "pass"), ("D", "Tất cả đều sai")],
        0
    )

    # Câu 18
    add_mcq_standard(
        18,
        "Cho biết kết quả của đoạn chương trình sau?\ntry:\n    print(\"throw\")\nexcept:\n    print(\"except\")\nfinally:\n    print(\"finally\")",
        [("A", "finally – throw"), ("B", "finally – except"), ("C", "except – finally"), ("D", "throw – finally")],
        3
    )

    # Câu 19
    add_mcq_standard(
        19,
        "Cho biết kết quả của đoạn chương trình sau?\nnumber = 5.0\ntry:\n    r = 10/number\n    print(r)\nexcept:\n    print(\"Oops! Error occurred.\")",
        [("A", "Oops! Error occurred"), ("B", "2.0"), ("C", "2.0 Oops! Error occurred"), ("D", "5.0")],
        1
    )

    # Câu 20
    add_mcq_multiline_opts(
        20,
        "Đoạn chương trình sau có mục đích gì?\ntry:\n    # đoạn code có thể gây ra lỗi\n    pass\nexcept (TypeError, ZeroDivisionError):\n    print(\"Python Quiz\")",
        [
            ("A", "In ra ' Python Quiz ' nếu có ngoại lệ xảy ra (không quan trọng là ngoại lệ gì)."),
            ("B", "In ra ' Python Quiz ' nếu không có ngoại lệ xảy ra."),
            ("C", "In ra ' Python Quiz ' nếu một trong hai ngoại lệ TypeError và ZeroDivisionError xảy ra."),
            ("D", "Chỉ in ra ' Python Quiz ' khi cả hai ngoại lệ TypeError và ZeroDivisionError cùng xảy ra")
        ],
        2
    )

    doc.add_paragraph() # Spacing

    # Section 2 Heading
    p_sec2 = doc.add_paragraph()
    p_sec2.paragraph_format.space_before = Pt(14)
    p_sec2.paragraph_format.space_after = Pt(8)
    r_sec2 = p_sec2.add_run("PHẦN II: BÀI TẬP VẬN DỤNG (CODE PYTHON)")
    r_sec2.font.name = 'Times New Roman'
    r_sec2.font.size = Pt(14)
    r_sec2.font.bold = True
    r_sec2.font.color.rgb = RGBColor(0x00, 0x33, 0x99)

    # Helper to add Code/Output tables
    def add_shaded_box(text):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_ALIGN_PARAGRAPH.LEFT
        cell = tbl.cell(0, 0)
        
        # Set cell width = 8640 dxa (6 inches)
        cell.width = Inches(6.0)
        
        # Shading #F5F5F5
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(r'<w:shd {} w:fill="F5F5F5"/>'.format(nsdecls('w')))
        tcPr.append(shd)

        # Padding (margins) inside cell
        tcMar = parse_xml(r'''
            <w:tcMar {} >
                <w:top w:w="120" w:type="dxa"/>
                <w:bottom w:w="120" w:type="dxa"/>
                <w:left w:w="180" w:type="dxa"/>
                <w:right w:w="180" w:type="dxa"/>
            </w:tcMar>
        '''.format(nsdecls('w')))
        tcPr.append(tcMar)

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = Pt(14)

        lines = text.split('\n')
        for i, line in enumerate(lines):
            r = p.add_run(line)
            r.font.name = 'Consolas'
            r.font.size = Pt(10.5)
            r.font.color.rgb = RGBColor(0x1E, 0x1E, 0x1E)
            if i < len(lines) - 1:
                p.add_run().add_break()
        
        # Add slight spacing after table
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    def add_exercise(title, code, output):
        p_title = doc.add_paragraph()
        p_title.paragraph_format.space_before = Pt(8)
        p_title.paragraph_format.space_after = Pt(3)
        r_t = p_title.add_run(title)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(12)
        r_t.font.bold = True

        p_lbl1 = doc.add_paragraph()
        p_lbl1.paragraph_format.space_before = Pt(2)
        p_lbl1.paragraph_format.space_after = Pt(2)
        r_lbl1 = p_lbl1.add_run("Code Python:")
        r_lbl1.font.name = 'Times New Roman'
        r_lbl1.font.size = Pt(11)
        r_lbl1.font.bold = True
        r_lbl1.font.italic = True

        add_shaded_box(code)

        p_lbl2 = doc.add_paragraph()
        p_lbl2.paragraph_format.space_before = Pt(2)
        p_lbl2.paragraph_format.space_after = Pt(2)
        r_lbl2 = p_lbl2.add_run("Kết quả chạy chương trình (Output):")
        r_lbl2.font.name = 'Times New Roman'
        r_lbl2.font.size = Pt(11)
        r_lbl2.font.bold = True
        r_lbl2.font.italic = True

        add_shaded_box(output)

    # 15 Exercises
    # Bài 01
    add_exercise(
        "Bài 01: Viết chương trình đọc một ký tự từ bàn phím. Nếu ký tự được nhập là nguyên âm gồm các điểm chữ thành điểm số như cách tính điểm ở một số trường đại học trên thế giới (A+, A: 4.0; A-: 3.7; B+: 3.3; B: 3.0; B-: 2.7; C+: 2.3; C: 2.0; C-: 1.7; D+: 1.3; D: 1.0; F: 0). Chương trình hiển thị con số điểm tương ứng hoặc đưa ra thông báo \"yêu cầu nhập lại\" nếu không tồn tại.",
        '''Letter = str(input("Nhap diem chu: ")).strip()

if Letter == "A+" or Letter == "A":
    print(4.0)
elif Letter == "A-":
    print(3.7)
elif Letter == "B+":
    print(3.3)
elif Letter == "B":
    print(3.0)
elif Letter == "B-":
    print(2.7)
elif Letter == "C+":
    print(2.3)
elif Letter == "C":
    print(2.0)
elif Letter == "C-":
    print(1.7)
elif Letter == "D+":
    print(1.3)
elif Letter == "D":
    print(1.0)
elif Letter == "F":
    print(0)
else:
    print("Yeu cau nhap lai")''',
        '''Test 1:
Nhap diem chu: A
4.0

Test 2:
Nhap diem chu: B+
3.3

Test 3:
Nhap diem chu: C-
1.7

Test 4:
Nhap diem chu: F
0

Test 5:
Nhap diem chu: G
Yeu cau nhap lai'''
    )

    # Bài 02
    add_exercise(
        "Bài 02: Viết chương trình đánh giá hiệu quả làm việc của nhân viên theo thang đo n (0.0: Unacceptable Performance; 0.4: Acceptable Performance; 0.6 or more: Meritorious Performance). Giá trị giữa 0.0-0.4 hoặc 0.4-0.6 không hợp lệ (yêu cầu nhập lại). Tiền thưởng tính theo công thức $2400*n.",
        '''while True:
    Rating = float(input("Nhap danh gia: "))
    if Rating == 0.0 or Rating == 0.4 or Rating >= 0.6:
        break
    print("vui long nhap lai. ", end='')

if Rating == 0.0:
    print("Unacceptable Performance")
elif Rating == 0.4:
    print("Acceptable Performance")
else:
    print("Meritorious Performance")

tien_thuong = 2400 * Rating
print(f"Tien thuong: ${tien_thuong:.1f}")''',
        '''Test 1 (Đánh giá 0.0):
Nhap danh gia: 0.0
Unacceptable Performance
Tien thuong: $0.0

Test 2 (Đánh giá 0.4):
Nhap danh gia: 0.4
Acceptable Performance
Tien thuong: $960.0

Test 3 (Đánh giá 0.8):
Nhap danh gia: 0.8
Meritorious Performance
Tien thuong: $1920.0

Test 4 (Nhập sai giá trị không hợp lệ):
Nhap danh gia: 0.3
vui long nhap lai. Nhap danh gia: 0.6
Meritorious Performance
Tien thuong: $1440.0'''
    )

    # Bài 03
    add_exercise(
        "Bài 03: Viết chương trình kiểm tra năm nhuận theo quy tắc: Năm chia hết cho 400 là năm nhuận. Các năm còn lại: nếu chia hết cho 100 thì không là năm nhuận, chia hết cho 4 thì là năm nhuận; các trường hợp khác không là năm nhuận.",
        '''year = int(input("Nhap nam: "))

if year % 4 == 0:
    if year % 400 == 0:
        print("Nam nhuan!")
    elif year % 100 == 0:
        print("Ko phai la nam nhuan!")
    else:
        print("Nam nhuan!")
else:
    print("Ko phai la nam nhuan!")''',
        '''Test 1 (Năm 2016):
Nhap nam: 2016
Nam nhuan!

Test 2 (Năm 2019):
Nhap nam: 2019
Ko phai la nam nhuan!

Test 3 (Năm 2000):
Nhap nam: 2000
Nam nhuan!

Test 4 (Năm 1800):
Nhap nam: 1800
Ko phai la nam nhuan!'''
    )

    # Bài 04
    add_exercise(
        "Bài 04: Viết code cho nhập ba số thực (a, b, c). Giải và biện luận nghiệm của phương trình bậc hai: ax^2 + bx + c = 0.",
        '''import math

a = float(input("Nhap so thuc a: "))
b = float(input("Nhap so thuc b: "))
c = float(input("Nhap so thuc c: "))

# Phuong trinh bac hai: a*x^2 + b*x + c = 0
if a == 0:
    # Tro thanh phuong trinh bac nhat: b*x + c = 0
    if b != 0:
        x = -c / b
        print(f"Phuong trinh co mot nghiem duy nhat: x = {x}")
    elif b == 0 and c == 0:
        print("Phuong trinh co vo so nghiem")
    else:
        print("Phuong trinh vo nghiem")
else:
    delta = b**2 - 4 * a * c
    if delta < 0:
        print("Phuong trinh vo nghiem")
    elif delta == 0:
        x = -b / (2 * a)
        print(f"Phuong trinh co hai nghiem kep: x1 = x2 = {x}")
    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"Phuong trinh co hai nghiem phan biet: x1 = {x1}; x2 = {x2}")''',
        '''Test 1 (Phương trình có 2 nghiệm phân biệt: x^2 - 3x + 2 = 0):
Nhap so thuc a: 1
Nhap so thuc b: -3
Nhap so thuc c: 2
Phuong trinh co hai nghiem phan biet: x1 = 2.0; x2 = 1.0

Test 2 (Phương trình có nghiệm kép: x^2 - 2x + 1 = 0):
Nhap so thuc a: 1
Nhap so thuc b: -2
Nhap so thuc c: 1
Phuong trinh co hai nghiem kep: x1 = x2 = 1.0

Test 3 (Phương trình vô nghiệm: x^2 + x + 5 = 0):
Nhap so thuc a: 1
Nhap so thuc b: 1
Nhap so thuc c: 5
Phuong trinh vo nghiem

Test 4 (Trường hợp a = 0 suy biến thành bậc nhất: 2x - 4 = 0):
Nhap so thuc a: 0
Nhap so thuc b: 2
Nhap so thuc c: -4
Phuong trinh co mot nghiem duy nhat: x = 2.0'''
    )

    # Bài 05
    add_exercise(
        "Bài 05: Viết chương trình cho người dùng nhập ba số thực rồi tìm và in ra các số có trị tuyệt đối nhỏ hơn 10.",
        '''a = float(input("Nhap so thuc a: "))
b = float(input("Nhap so thuc b: "))
c = float(input("Nhap so thuc c: "))

print("Cac so co tri tuyet doi nho hon 10 la:")
found = False

if abs(a) < 10:
    print(a)
    found = True
if abs(b) < 10:
    print(b)
    found = True
if abs(c) < 10:
    print(c)
    found = True

if not found:
    print("Khong co so nao co tri tuyet doi nho hon 10")''',
        '''Test 1:
Nhap so thuc a: -5
Nhap so thuc b: 12.5
Nhap so thuc c: 3
Cac so co tri tuyet doi nho hon 10 la:
-5.0
3.0

Test 2:
Nhap so thuc a: 15
Nhap so thuc b: -20
Nhap so thuc c: 10.5
Cac so co tri tuyet doi nho hon 10 la:
Khong co so nao co tri tuyet doi nho hon 10'''
    )

    # Bài 06
    add_exercise(
        "Bài 06: Viết chương trình cho người dùng nhập 05 số thực rồi tìm max/min các số thực này.",
        '''a = float(input("Nhap so thu 1: "))
b = float(input("Nhap so thu 2: "))
c = float(input("Nhap so thu 3: "))
d = float(input("Nhap so thu 4: "))
e = float(input("Nhap so thu 5: "))

# Tim max
max_val = a
if b > max_val:
    max_val = b
if c > max_val:
    max_val = c
if d > max_val:
    max_val = d
if e > max_val:
    max_val = e

# Tim min
min_val = a
if b < min_val:
    min_val = b
if c < min_val:
    min_val = c
if d < min_val:
    min_val = d
if e < min_val:
    min_val = e

print(f"Gia tri lon nhat (max): {max_val}")
print(f"Gia tri nho nhat (min): {min_val}")''',
        '''Test 1:
Nhap so thu 1: 3.5
Nhap so thu 2: 8.2
Nhap so thu 3: -1.5
Nhap so thu 4: 10.0
Nhap so thu 5: 4.2
Gia tri lon nhat (max): 10.0
Gia tri nho nhat (min): -1.5

Test 2:
Nhap so thu 1: -5
Nhap so thu 2: -12
Nhap so thu 3: -3
Nhap so thu 4: -8
Nhap so thu 5: -1
Gia tri lon nhat (max): -1.0
Gia tri nho nhat (min): -12.0'''
    )

    # Bài 07
    add_exercise(
        "Bài 07: Viết chương trình xác định thứ trong tuần của ngày 1 tháng 1 theo công thức: day_of_the_week = (year + floor((year – 1) / 4) – floor((year – 1) / 100) + floor((year – 1) / 400)) % 7. Trong đó 0 là Chủ nhật, 1 là Thứ Hai,..., 6 là Thứ Bảy.",
        '''import math

year = int(input("Nhap nam: "))

# Cong thuc tinh thu cua ngay 1 thang 1
day_of_the_week = (year + math.floor((year - 1) / 4) - math.floor((year - 1) / 100) + math.floor((year - 1) / 400)) % 7

if day_of_the_week == 0:
    thu = "Chu Nhat"
elif day_of_the_week == 1:
    thu = "Thu Hai"
elif day_of_the_week == 2:
    thu = "Thu Ba"
elif day_of_the_week == 3:
    thu = "Thu Tu"
elif day_of_the_week == 4:
    thu = "Thu Nam"
elif day_of_the_week == 5:
    thu = "Thu Sau"
else:
    thu = "Thu Bay"

print(f"Ngay 1 thang 1 nam {year} la: {thu}")''',
        '''Test 1 (Năm 2024):
Nhap nam: 2024
Ngay 1 thang 1 nam 2024 la: Thu Hai

Test 2 (Năm 2023):
Nhap nam: 2023
Ngay 1 thang 1 nam 2023 la: Chu Nhat

Test 3 (Năm 2025):
Nhap nam: 2025
Ngay 1 thang 1 nam 2025 la: Thu Tu'''
    )

    # Bài 08
    add_exercise(
        "Bài 08: Cho phép người dùng nhập vào một giá trị tháng. Hãy cho biết giá trị tháng vừa nhập có hợp lệ hay không? (Quy ước: tháng hợp lệ là tháng ∈ [1, 12]).",
        '''month = int(input("Nhap vao gia tri thang: "))

if 1 <= month <= 12:
    print(f"Thang {month} la hop le.")
else:
    print(f"Thang {month} la KHONG hop le.")''',
        '''Test 1:
Nhap vao gia tri thang: 5
Thang 5 la hop le.

Test 2:
Nhap vao gia tri thang: 13
Thang 13 la KHONG hop le.

Test 3:
Nhap vao gia tri thang: 0
Thang 0 la KHONG hop le.'''
    )

    # Bài 09
    add_exercise(
        "Bài 09: Cho phép người dùng nhập vào số thực x, xuất f(x) theo công thức:\nf(x) = x^2 + 3x + 5 nếu x > 0\nf(x) = -x^2 - 3x - 5 nếu x <= 0",
        '''x = float(input("Nhap so thuc x: "))

if x > 0:
    fx = x**2 + 3 * x + 5
else:
    fx = -(x**2) - 3 * x - 5

print(f"Gia tri f({x}) = {fx}")''',
        '''Test 1 (x = 2 > 0 -> f(2) = 2^2 + 3*2 + 5 = 15):
Nhap so thuc x: 2
Gia tri f(2.0) = 15.0

Test 2 (x = 0 <= 0 -> f(0) = -0^2 - 3*0 - 5 = -5):
Nhap so thuc x: 0
Gia tri f(0.0) = -5.0

Test 3 (x = -1 <= 0 -> f(-1) = -(-1)^2 - 3*(-1) - 5 = -3):
Nhap so thuc x: -1
Gia tri f(-1.0) = -3.0'''
    )

    # Bài 10
    add_exercise(
        "Bài 10: Cho phép người dùng nhập vào 5 số a, b, c, d, e. Hãy cho biết trong 5 số vừa nhập có bao nhiêu số âm, bao nhiêu số dương, bao nhiêu số bằng 0?",
        '''a = float(input("Nhap so a: "))
b = float(input("Nhap so b: "))
c = float(input("Nhap so c: "))
d = float(input("Nhap so d: "))
e = float(input("Nhap so e: "))

so_am = 0
so_duong = 0
so_khong = 0

for num in [a, b, c, d, e]:
    if num > 0:
        so_duong += 1
    elif num < 0:
        so_am += 1
    else:
        so_khong += 1

print(f"So luong so duong: {so_duong}")
print(f"So luong so am: {so_am}")
print(f"So luong so bang 0: {so_khong}")''',
        '''Test 1:
Nhap so a: -2
Nhap so b: 5
Nhap so c: 0
Nhap so d: 7
Nhap so e: -9
So luong so duong: 2
So luong so am: 2
So luong so bang 0: 1

Test 2:
Nhap so a: 1
Nhap so b: 2
Nhap so c: 3
Nhap so d: 4
Nhap so e: 5
So luong so duong: 5
So luong so am: 0
So luong so bang 0: 0'''
    )

    # Bài 11
    add_exercise(
        "Bài 11: Viết chương trình nhập vào 2 số nguyên dương a, b:\n- Nếu cả a và b đều là số chẵn thì xuất: \"a va b la 2 so chan\"\n- Nếu chỉ có một số chẵn thì xuất: \"chi co mot so chan\"\n- Nếu không có số chẵn nào thì xuất: \"a, b la hai so le\"",
        '''a = int(input("Nhap so nguyen duong a: "))
b = int(input("Nhap so nguyen duong b: "))

if a % 2 == 0 and b % 2 == 0:
    print("a va b la 2 so chan")
elif (a % 2 == 0 and b % 2 != 0) or (a % 2 != 0 and b % 2 == 0):
    print("chi co mot so chan")
else:
    print("a, b la hai so le")''',
        '''Test 1:
Nhap so nguyen duong a: 4
Nhap so nguyen duong b: 6
a va b la 2 so chan

Test 2:
Nhap so nguyen duong a: 4
Nhap so nguyen duong b: 7
chi co mot so chan

Test 3:
Nhap so nguyen duong a: 3
Nhap so nguyen duong b: 5
a, b la hai so le'''
    )

    # Bài 12
    add_exercise(
        "Bài 12: Cho phép người dùng nhập vào hai số nguyên a, b. Hãy cho biết số a có phải là bội của số b hay không?",
        '''a = int(input("Nhap so nguyen a: "))
while True:
    b = int(input("Nhap so nguyen b: "))
    if b != 0:
        break
    print("Nhap lai b (b phai khac 0)")

if a % b == 0:
    print(f"{a} la boi so cua {b}")
else:
    print(f"{a} la KHONG boi so cua {b}")''',
        '''Test 1 (Theo bảng mẫu slide):
Nhap so nguyen a: 8
Nhap so nguyen b: 2
8 la boi so cua 2

Test 2 (Theo bảng mẫu slide):
Nhap so nguyen a: 8
Nhap so nguyen b: 3
8 la KHONG boi so cua 3'''
    )

    # Bài 13
    add_exercise(
        "Bài 13: Nhập vào 3 số nguyên a, b, c. Xuất lên màn hình giá trị dương nhỏ nhất trong 3 số trên (nếu có).",
        '''a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))
c = int(input("Nhap so nguyen c: "))

min_duong = None

if a > 0:
    min_duong = a
if b > 0:
    if min_duong is None or b < min_duong:
        min_duong = b
if c > 0:
    if min_duong is None or c < min_duong:
        min_duong = c

if min_duong is not None:
    print(f"Gia tri duong nho nhat: {min_duong}")
else:
    print("Khong co gia tri duong")''',
        '''Test 1 (a=8, b=-24, c=9):
Nhap so nguyen a: 8
Nhap so nguyen b: -24
Nhap so nguyen c: 9
Gia tri duong nho nhat: 8

Test 2 (a=-8, b=30, c=35):
Nhap so nguyen a: -8
Nhap so nguyen b: 30
Nhap so nguyen c: 35
Gia tri duong nho nhat: 30

Test 3 (a=8, b=3, c=9):
Nhap so nguyen a: 8
Nhap so nguyen b: 3
Nhap so nguyen c: 9
Gia tri duong nho nhat: 3

Test 4 (a=3, b=6, c=2):
Nhap so nguyen a: 3
Nhap so nguyen b: 6
Nhap so nguyen c: 2
Gia tri duong nho nhat: 2

Test 5 (a=4, b=0, c=1):
Nhap so nguyen a: 4
Nhap so nguyen b: 0
Nhap so nguyen c: 1
Gia tri duong nho nhat: 1'''
    )

    # Bài 14
    add_exercise(
        "Bài 14: Nhập vào 3 số nguyên tìm số chẵn lớn nhất.",
        '''a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))
c = int(input("Nhap so nguyen c: "))

best = None
if a % 2 == 0:
    best = a
if b % 2 == 0:
    if best is None or b > best:
        best = b
if c % 2 == 0:
    if best is None or c > best:
        best = c

if best is None:
    print("Khong co so chan")
else:
    print(f"So chan lon nhat: {best}")''',
        '''Test 1 (a=8, b=24, c=9):
Nhap so nguyen a: 8
Nhap so nguyen b: 24
Nhap so nguyen c: 9
So chan lon nhat: 24

Test 2 (a=8, b=30, c=35):
Nhap so nguyen a: 8
Nhap so nguyen b: 30
Nhap so nguyen c: 35
So chan lon nhat: 30

Test 3 (a=8, b=3, c=9):
Nhap so nguyen a: 8
Nhap so nguyen b: 3
Nhap so nguyen c: 9
So chan lon nhat: 8

Test 4 (Không có số chẵn: 1, 3, 5):
Nhap so nguyen a: 1
Nhap so nguyen b: 3
Nhap so nguyen c: 5
Khong co so chan'''
    )

    # Bài 15
    add_exercise(
        "Bài 15: Nhập vào 3 số nguyên. Xuất lên màn hình số lớn nhì trong 3 số đó.",
        '''a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))
c = int(input("Nhap so nguyen c: "))

if (b <= a <= c) or (c <= a <= b):
    second = a
elif (a <= b <= c) or (c <= b <= a):
    second = b
else:
    second = c

print(f"So lon nhi la: {second}")''',
        '''Test 1 (a=8, b=24, c=9):
Nhap so nguyen a: 8
Nhap so nguyen b: 24
Nhap so nguyen c: 9
So lon nhi la: 9

Test 2 (a=8, b=30, c=35):
Nhap so nguyen a: 8
Nhap so nguyen b: 30
Nhap so nguyen c: 35
So lon nhi la: 30

Test 3 (a=8, b=3, c=9):
Nhap so nguyen a: 8
Nhap so nguyen b: 3
Nhap so nguyen c: 9
So lon nhi la: 8'''
    )

    # Save document
    doc.save(output_path)
    print(f"Document saved successfully at: {output_path}")

if __name__ == '__main__':
    # Save both in root and in Bài tập c02 - if - else
    out1 = 'w02_2-c02_cau_truc_re_nhanh.docx'
    out2 = os.path.join('Bài tập c02 - if - else', 'w02_2-c02_cau_truc_re_nhanh.docx')
    create_full_document(out1)
    create_full_document(out2)

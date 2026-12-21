// Crisp, zero-dependency, theme-adaptive SVG diagrams for Theory & Flowchart Exam Questions
window.PYARENA_SVGS = {
  svg_interpreter: `<svg viewBox="0 0 760 175" class="diagram-svg" role="img" aria-label="Quy trình thông dịch Python">
    <defs><marker id="arr1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--blue)"/></marker></defs>
    <rect x="12" y="38" width="132" height="84" rx="12" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="2"/>
    <text x="78" y="68" text-anchor="middle" font-weight="700" font-size="13" fill="var(--text-main)">Source Code</text>
    <text x="78" y="88" text-anchor="middle" font-size="12" fill="var(--blue-text)">hello.py</text>
    <text x="78" y="106" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">print('Hi!')</text>
    <line x1="144" y1="80" x2="188" y2="80" stroke="var(--blue)" stroke-width="2.2" marker-end="url(#arr1)"/>
    <rect x="192" y="38" width="150" height="84" rx="12" fill="var(--bg-code)" stroke="var(--border)" stroke-width="2"/>
    <text x="267" y="66" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--text-main)">Check Syntax</text>
    <text x="267" y="86" text-anchor="middle" font-size="11" fill="var(--text-muted)">Lexing &amp; Parsing</text>
    <text x="267" y="104" text-anchor="middle" font-size="10.5" fill="var(--amber)">→ Compile Bytecode</text>
    <line x1="342" y1="80" x2="386" y2="80" stroke="var(--blue)" stroke-width="2.2" marker-end="url(#arr1)"/>
    <rect x="390" y="38" width="136" height="84" rx="12" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="2"/>
    <text x="458" y="68" text-anchor="middle" font-weight="700" font-size="13" fill="var(--text-main)">Bytecode</text>
    <text x="458" y="88" text-anchor="middle" font-size="12" fill="var(--amber)">hello.pyc</text>
    <text x="458" y="106" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">Mã trung gian</text>
    <line x1="526" y1="80" x2="570" y2="80" stroke="var(--blue)" stroke-width="2.2" marker-end="url(#arr1)"/>
    <rect x="574" y="38" width="174" height="84" rx="12" fill="var(--green-soft)" stroke="var(--green)" stroke-width="2"/>
    <text x="661" y="66" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--text-main)">Python Virtual Machine</text>
    <text x="661" y="86" text-anchor="middle" font-size="11" fill="var(--green-text)">PVM + Library Modules</text>
    <text x="661" y="106" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text-main)">→ Output: Hi!</text>
    <text x="380" y="156" text-anchor="middle" font-size="11.5" fill="var(--text-muted)">Python là ngôn ngữ THÔNG DỊCH (Interpreted) · Chạy đa nền tảng nhờ máy ảo PVM</text>
  </svg>`,

  svg_flowchart: `<svg viewBox="0 0 760 215" class="diagram-svg" role="img" aria-label="Ký hiệu chuẩn Lưu đồ thuật toán">
    <defs><marker id="arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--text-muted)"/></marker></defs>
    <rect x="14" y="20" width="124" height="44" rx="22" fill="var(--green-soft)" stroke="var(--green)" stroke-width="2"/>
    <text x="76" y="47" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--text-main)">Start / End</text>
    <text x="76" y="82" text-anchor="middle" font-size="11" fill="var(--text-muted)">Bắt đầu / Kết thúc</text>

    <polygon points="184,20 314,20 296,64 166,64" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="2"/>
    <text x="240" y="47" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--text-main)">Input / Output</text>
    <text x="240" y="82" text-anchor="middle" font-size="11" fill="var(--text-muted)">input() / print()</text>

    <rect x="342" y="20" width="136" height="44" rx="6" fill="var(--bg-code)" stroke="var(--border)" stroke-width="2"/>
    <text x="410" y="47" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--text-main)">Process (Xử lý)</text>
    <text x="410" y="82" text-anchor="middle" font-size="11" fill="var(--text-muted)">Phép gán, tính toán</text>

    <polygon points="576,10 648,42 576,74 504,42" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="2"/>
    <text x="576" y="46" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">Điều kiện?</text>
    <text x="576" y="92" text-anchor="middle" font-size="11" fill="var(--text-muted)">if / while (Đúng / Sai)</text>

    <line x1="670" y1="42" x2="736" y2="42" stroke="var(--blue)" stroke-width="2.5" marker-end="url(#arr2)"/>
    <text x="703" y="82" text-anchor="middle" font-size="11" fill="var(--text-muted)">Luồng chạy</text>

    <rect x="18" y="114" width="724" height="86" rx="12" fill="var(--bg-code)" stroke="var(--border)" stroke-width="1.5"/>
    <text x="36" y="138" font-weight="700" font-size="12" fill="var(--blue-text)">Mẹo đọc Lưu đồ (Flowchart) ăn trọn điểm:</text>
    <text x="36" y="160" font-size="11.5" fill="var(--text-main)">1. Lập bảng nhỏ giá trị các biến (VD: i | S) sau từng bước xử lý.</text>
    <text x="36" y="180" font-size="11.5" fill="var(--text-main)">2. Gặp hình thoi: luôn kiểm tra nhánh True (Đúng) / False (Sai) và chú ý vòng mũi tên quay ngược (vòng lặp while)!</text>
  </svg>`,

  svg_datatypes_ops: `<svg viewBox="0 0 760 205" class="diagram-svg" role="img" aria-label="Phân loại kiểu dữ liệu và try-except-else-finally">
    <defs><marker id="arr3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--blue)"/></marker></defs>
    <text x="16" y="22" font-weight="700" font-size="12.5" fill="var(--blue-text)">Luồng thực thi xử lý ngoại lệ (try – except – else – finally)</text>
    <rect x="16" y="42" width="128" height="54" rx="10" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="2"/>
    <text x="80" y="66" text-anchor="middle" font-weight="700" font-size="13" fill="var(--text-main)">try:</text>
    <text x="80" y="84" text-anchor="middle" font-size="11" fill="var(--text-muted)">Chạy mã dễ lỗi</text>

    <line x1="144" y1="69" x2="188" y2="69" stroke="var(--blue)" stroke-width="2" marker-end="url(#arr3)"/>
    <polygon points="246,35 304,69 246,103 188,69" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="2"/>
    <text x="246" y="73" text-anchor="middle" font-weight="700" font-size="11.5" fill="var(--text-main)">Có lỗi?</text>

    <line x1="304" y1="54" x2="378" y2="44" stroke="var(--red)" stroke-width="2" marker-end="url(#arr3)"/>
    <text x="338" y="42" font-size="10.5" font-weight="700" fill="var(--red)">Có</text>
    <rect x="382" y="22" width="154" height="44" rx="8" fill="var(--red-soft)" stroke="var(--red)" stroke-width="1.8"/>
    <text x="459" y="49" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">except: Xử lý lỗi</text>

    <line x1="304" y1="84" x2="378" y2="96" stroke="var(--green)" stroke-width="2" marker-end="url(#arr3)"/>
    <text x="336" y="104" font-size="10.5" font-weight="700" fill="var(--green-text)">Không</text>
    <rect x="382" y="76" width="154" height="44" rx="8" fill="var(--green-soft)" stroke="var(--green)" stroke-width="1.8"/>
    <text x="459" y="103" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">else: Khi không lỗi</text>

    <line x1="536" y1="44" x2="588" y2="66" stroke="var(--blue)" stroke-width="2" marker-end="url(#arr3)"/>
    <line x1="536" y1="98" x2="588" y2="74" stroke="var(--blue)" stroke-width="2" marker-end="url(#arr3)"/>
    <rect x="592" y="40" width="154" height="58" rx="10" fill="var(--bg-code)" stroke="var(--blue)" stroke-width="2"/>
    <text x="669" y="65" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--text-main)">finally:</text>
    <text x="669" y="84" text-anchor="middle" font-size="11" fill="var(--blue-text)">LUÔN thực thi!</text>

    <rect x="16" y="138" width="730" height="52" rx="10" fill="var(--bg-code)" stroke="var(--border)" stroke-width="1.5"/>
    <text x="32" y="160" font-weight="700" font-size="11.5" fill="var(--text-main)">Ưu tiên toán tử (Cao → Thấp):</text>
    <text x="32" y="179" font-size="11.5" fill="var(--blue-text)">( )  →  ** (phải→trái)  →  *  /  //  %  →  +  -  →  &lt;&lt; &gt;&gt; &amp; ^ |  →  == != &lt; &gt; in is  →  not  →  and  →  or</text>
  </svg>`,

  svg_loops: `<svg viewBox="0 0 760 190" class="diagram-svg" role="img" aria-label="Cơ chế break, continue và while-else / for-else">
    <defs><marker id="arr4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--blue)"/></marker></defs>
    <rect x="18" y="24" width="232" height="142" rx="12" fill="var(--bg-code)" stroke="var(--border)" stroke-width="1.8"/>
    <text x="134" y="50" text-anchor="middle" font-weight="700" font-size="13" fill="var(--blue-text)">break vs continue</text>
    <rect x="34" y="66" width="200" height="36" rx="8" fill="var(--red-soft)" stroke="var(--red)"/>
    <text x="134" y="88" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text-main)">break → Thoát HẲN vòng lặp</text>
    <rect x="34" y="114" width="200" height="36" rx="8" fill="var(--amber-soft)" stroke="var(--amber)"/>
    <text x="134" y="136" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text-main)">continue → Nhảy lượt kế tiếp</text>

    <rect x="274" y="24" width="468" height="142" rx="12" fill="var(--bg-code)" stroke="var(--border)" stroke-width="1.8"/>
    <text x="508" y="48" text-anchor="middle" font-weight="700" font-size="13" fill="var(--blue-text)">Quy tắc vàng cho while-else và for-else (Slide w02.3)</text>

    <rect x="296" y="66" width="124" height="44" rx="8" fill="var(--blue-soft)" stroke="var(--blue)"/>
    <text x="358" y="92" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">Vòng lặp kết thúc</text>

    <line x1="420" y1="78" x2="476" y2="74" stroke="var(--green)" stroke-width="2" marker-end="url(#arr4)"/>
    <rect x="480" y="58" width="244" height="36" rx="8" fill="var(--green-soft)" stroke="var(--green)"/>
    <text x="602" y="80" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text-main)">Hết tự nhiên (KHÔNG break) → CHẠY else</text>

    <line x1="420" y1="98" x2="476" y2="122" stroke="var(--red)" stroke-width="2" marker-end="url(#arr4)"/>
    <rect x="480" y="106" width="244" height="36" rx="8" fill="var(--red-soft)" stroke="var(--red)"/>
    <text x="602" y="128" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text-main)">Thoát bởi lệnh break → BỎ QUA else</text>
  </svg>`,

  svg_slicing_memory: `<svg viewBox="0 0 760 235" class="diagram-svg" role="img" aria-label="Indexing âm dương và Aliasing vs Copy trong List">
    <defs><marker id="arr5" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--blue)"/></marker></defs>
    <text x="20" y="22" font-weight="700" font-size="12.5" fill="var(--blue-text)">1. Chỉ số dương (0 → n-1) &amp; Chỉ số âm (-n → -1) của s = "PYTHON"</text>
    <g font-family="monospace" text-anchor="middle">
      <text x="90" y="44" font-size="11.5" fill="var(--green-text)">0</text><text x="170" y="44" font-size="11.5" fill="var(--green-text)">1</text><text x="250" y="44" font-size="11.5" fill="var(--green-text)">2</text><text x="330" y="44" font-size="11.5" fill="var(--green-text)">3</text><text x="410" y="44" font-size="11.5" fill="var(--green-text)">4</text><text x="490" y="44" font-size="11.5" fill="var(--green-text)">5</text>
      <rect x="52" y="52" width="76" height="40" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="90" y="77" font-weight="700" font-size="15" fill="var(--text-main)">'P'</text>
      <rect x="132" y="52" width="76" height="40" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="170" y="77" font-weight="700" font-size="15" fill="var(--text-main)">'Y'</text>
      <rect x="212" y="52" width="76" height="40" rx="6" fill="var(--amber-soft)" stroke="var(--amber)"/><text x="250" y="77" font-weight="700" font-size="15" fill="var(--text-main)">'T'</text>
      <rect x="292" y="52" width="76" height="40" rx="6" fill="var(--amber-soft)" stroke="var(--amber)"/><text x="330" y="77" font-weight="700" font-size="15" fill="var(--text-main)">'H'</text>
      <rect x="372" y="52" width="76" height="40" rx="6" fill="var(--amber-soft)" stroke="var(--amber)"/><text x="410" y="77" font-weight="700" font-size="15" fill="var(--text-main)">'O'</text>
      <rect x="452" y="52" width="76" height="40" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="490" y="77" font-weight="700" font-size="15" fill="var(--text-main)">'N'</text>
      <text x="90" y="108" font-size="11.5" fill="var(--red)">-6</text><text x="170" y="108" font-size="11.5" fill="var(--red)">-5</text><text x="250" y="108" font-size="11.5" fill="var(--red)">-4</text><text x="330" y="108" font-size="11.5" fill="var(--red)">-3</text><text x="410" y="108" font-size="11.5" fill="var(--red)">-2</text><text x="490" y="108" font-size="11.5" fill="var(--red)">-1</text>
    </g>
    <text x="556" y="70" font-size="11.5" font-weight="700" fill="var(--amber)">s[2:5] = "THO"</text>
    <text x="556" y="90" font-size="11" fill="var(--text-muted)">(lấy từ 2 đến 5-1)</text>

    <text x="20" y="140" font-weight="700" font-size="12.5" fill="var(--blue-text)">2. Bộ nhớ RAM: Tham chiếu chung (b = a) vs Bản sao độc lập (c = a.copy())</text>
    <rect x="24" y="152" width="60" height="28" rx="6" fill="var(--red-soft)" stroke="var(--red)"/><text x="54" y="170" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">a</text>
    <rect x="24" y="188" width="60" height="28" rx="6" fill="var(--red-soft)" stroke="var(--red)"/><text x="54" y="206" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">b = a</text>
    <line x1="84" y1="166" x2="152" y2="180" stroke="var(--red)" stroke-width="2" marker-end="url(#arr5)"/>
    <line x1="84" y1="202" x2="152" y2="188" stroke="var(--red)" stroke-width="2" marker-end="url(#arr5)"/>
    <rect x="156" y="160" width="188" height="48" rx="8" fill="var(--bg-code)" stroke="var(--red)" stroke-width="2"/>
    <text x="250" y="182" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12.5" fill="var(--text-main)">[10, 20, 30]</text>
    <text x="250" y="199" text-anchor="middle" font-size="10.5" fill="var(--red)">Chung vùng nhớ! Sửa b đổi a</text>

    <rect x="404" y="170" width="96" height="30" rx="6" fill="var(--green-soft)" stroke="var(--green)"/><text x="452" y="189" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">c = a.copy()</text>
    <line x1="500" y1="185" x2="546" y2="185" stroke="var(--green)" stroke-width="2" marker-end="url(#arr5)"/>
    <rect x="550" y="160" width="190" height="48" rx="8" fill="var(--bg-code)" stroke="var(--green)" stroke-width="2"/>
    <text x="645" y="182" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12.5" fill="var(--text-main)">[10, 20, 30]</text>
    <text x="645" y="199" text-anchor="middle" font-size="10.5" fill="var(--green-text)">Vùng nhớ riêng (độc lập)</text>
  </svg>`,

  svg_set_venn: `<svg viewBox="0 0 760 155" class="diagram-svg" role="img" aria-label="Biểu đồ Venn 4 phép toán Set">
    <g transform="translate(15,12)">
      <circle cx="56" cy="56" r="38" fill="var(--blue)" fill-opacity="0.32" stroke="var(--blue)" stroke-width="2"/>
      <circle cx="96" cy="56" r="38" fill="var(--blue)" fill-opacity="0.32" stroke="var(--blue)" stroke-width="2"/>
      <text x="42" y="60" font-weight="700" font-size="12" fill="var(--text-main)">A</text><text x="104" y="60" font-weight="700" font-size="12" fill="var(--text-main)">B</text>
      <text x="76" y="116" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">Hợp: A | B</text>
      <text x="76" y="133" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">union() — lấy tất cả</text>
    </g>
    <g transform="translate(200,12)">
      <circle cx="56" cy="56" r="38" fill="none" stroke="var(--border)" stroke-width="2"/>
      <circle cx="96" cy="56" r="38" fill="none" stroke="var(--border)" stroke-width="2"/>
      <path d="M76 23 A38 38 0 0 1 76 89 A38 38 0 0 1 76 23 Z" fill="var(--green)" fill-opacity="0.45" stroke="var(--green)" stroke-width="2"/>
      <text x="40" y="60" font-weight="700" font-size="12" fill="var(--text-muted)">A</text><text x="106" y="60" font-weight="700" font-size="12" fill="var(--text-muted)">B</text>
      <text x="76" y="116" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">Giao: A &amp; B</text>
      <text x="76" y="133" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">intersection() — phần chung</text>
    </g>
    <g transform="translate(385,12)">
      <circle cx="56" cy="56" r="38" fill="var(--amber)" fill-opacity="0.38" stroke="var(--amber)" stroke-width="2"/>
      <circle cx="96" cy="56" r="38" fill="var(--bg-card)" stroke="var(--border)" stroke-width="2"/>
      <text x="38" y="60" font-weight="700" font-size="12" fill="var(--text-main)">A</text><text x="106" y="60" font-weight="700" font-size="12" fill="var(--text-muted)">B</text>
      <text x="76" y="116" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">Hiệu: A - B</text>
      <text x="76" y="133" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">difference() — chỉ thuộc A</text>
    </g>
    <g transform="translate(570,12)">
      <circle cx="56" cy="56" r="38" fill="var(--red)" fill-opacity="0.32" stroke="var(--red)" stroke-width="2"/>
      <circle cx="96" cy="56" r="38" fill="var(--red)" fill-opacity="0.32" stroke="var(--red)" stroke-width="2"/>
      <path d="M76 23 A38 38 0 0 1 76 89 A38 38 0 0 1 76 23 Z" fill="var(--bg-card)" stroke="var(--border)" stroke-width="1.5"/>
      <text x="38" y="60" font-weight="700" font-size="12" fill="var(--text-main)">A</text><text x="106" y="60" font-weight="700" font-size="12" fill="var(--text-main)">B</text>
      <text x="76" y="116" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">Đối xứng: A ^ B</text>
      <text x="76" y="133" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">Bỏ phần chung</text>
    </g>
  </svg>`,

  svg_scope_stack: `<svg viewBox="0 0 760 205" class="diagram-svg" role="img" aria-label="Call Stack LIFO và quy tắc phạm vi LEGB">
    <rect x="16" y="16" width="356" height="174" rx="12" fill="var(--bg-code)" stroke="var(--border)" stroke-width="1.6"/>
    <text x="194" y="38" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--blue-text)">Call Stack (LIFO) — Đệ quy factorial(4)</text>
    <rect x="44" y="48" width="300" height="28" rx="6" fill="var(--green-soft)" stroke="var(--green)"/><text x="194" y="66" text-anchor="middle" font-family="monospace" font-size="11.5" font-weight="700" fill="var(--text-main)">factorial(0) → return 1 (Vào sau, ra trước!)</text>
    <rect x="44" y="82" width="300" height="28" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="194" y="100" text-anchor="middle" font-family="monospace" font-size="11.5" fill="var(--text-main)">factorial(1) → 1 * 1 = 1</text>
    <rect x="44" y="116" width="300" height="28" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="194" y="134" text-anchor="middle" font-family="monospace" font-size="11.5" fill="var(--text-main)">factorial(2) → 2 * 1 = 2  …  factorial(4) = 24</text>
    <text x="194" y="172" text-anchor="middle" font-size="11" fill="var(--amber)">Giới hạn đệ quy mặc định = 1000 (vượt → RecursionError)</text>

    <rect x="392" y="16" width="352" height="174" rx="12" fill="var(--bg-code)" stroke="var(--border)" stroke-width="1.6"/>
    <text x="568" y="38" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--blue-text)">Phạm vi biến (LEGB Scope)</text>
    <rect x="414" y="48" width="308" height="128" rx="10" fill="var(--bg-card)" stroke="var(--border)" stroke-dasharray="4 3"/>
    <text x="426" y="64" font-size="10.5" font-weight="700" fill="var(--text-muted)">B — Built-in (len, print, int...)</text>
    <rect x="430" y="72" width="276" height="94" rx="8" fill="var(--amber-soft)" stroke="var(--amber)"/>
    <text x="442" y="88" font-size="10.5" font-weight="700" fill="var(--amber)">G — Global (dùng từ khóa global x)</text>
    <rect x="446" y="96" width="244" height="62" rx="8" fill="var(--blue-soft)" stroke="var(--blue)"/>
    <text x="458" y="112" font-size="10.5" font-weight="700" fill="var(--blue-text)">E — Enclosing (dùng nonlocal x)</text>
    <rect x="466" y="120" width="204" height="30" rx="6" fill="var(--green-soft)" stroke="var(--green)"/>
    <text x="568" y="139" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text-main)">L — Local (trong hàm hiện tại)</text>
  </svg>`,

  svg_oop_pillars: `<svg viewBox="0 0 760 220" class="diagram-svg" role="img" aria-label="Sơ đồ UML OOP: Kế thừa, Aggregation, Composition và Name Mangling">
    <rect x="20" y="16" width="220" height="82" rx="10" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="2"/>
    <text x="130" y="38" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--text-main)">&lt;&lt;ABC&gt;&gt; DeliveryVehicle</text>
    <line x1="20" y1="46" x2="240" y2="46" stroke="var(--blue)"/>
    <text x="32" y="64" font-family="monospace" font-size="11" fill="var(--text-main)">- __price  (+ @property)</text>
    <text x="32" y="82" font-family="monospace" font-size="11" fill="var(--blue-text)">+ calculateTripCost()* (abstract)</text>

    <line x1="130" y1="142" x2="130" y2="106" stroke="var(--blue)" stroke-width="2"/>
    <polygon points="130,98 122,110 138,110" fill="var(--bg-card)" stroke="var(--blue)" stroke-width="2"/>
    <rect x="20" y="142" width="102" height="54" rx="8" fill="var(--green-soft)" stroke="var(--green)" stroke-width="1.8"/>
    <text x="71" y="166" text-anchor="middle" font-weight="700" font-size="11.5" fill="var(--text-main)">CargoVan</text>
    <text x="71" y="184" text-anchor="middle" font-size="10" fill="var(--green-text)">Override()</text>
    <rect x="138" y="142" width="102" height="54" rx="8" fill="var(--green-soft)" stroke="var(--green)" stroke-width="1.8"/>
    <text x="189" y="166" text-anchor="middle" font-weight="700" font-size="11.5" fill="var(--text-main)">ElectricBike</text>
    <text x="189" y="184" text-anchor="middle" font-size="10" fill="var(--green-text)">Override()</text>
    <line x1="71" y1="142" x2="130" y2="124" stroke="var(--blue)" stroke-width="1.8"/>
    <line x1="189" y1="142" x2="130" y2="124" stroke="var(--blue)" stroke-width="1.8"/>

    <rect x="292" y="16" width="194" height="82" rx="10" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="2"/>
    <text x="389" y="40" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--text-main)">ServicePolicy</text>
    <text x="389" y="60" text-anchor="middle" font-size="11" fill="var(--text-muted)">◆— Composition</text>
    <text x="389" y="78" text-anchor="middle" font-size="10.5" fill="var(--text-main)">Ủy quyền calculateServiceFee()</text>
    <line x1="256" y1="57" x2="292" y2="57" stroke="var(--amber)" stroke-width="2"/>
    <polygon points="240,57 248,51 256,57 248,63" fill="var(--amber)"/>

    <rect x="536" y="16" width="204" height="82" rx="10" fill="var(--bg-code)" stroke="var(--border)" stroke-width="2"/>
    <text x="638" y="40" text-anchor="middle" font-weight="700" font-size="12.5" fill="var(--text-main)">DeliveryFleet / Ward</text>
    <text x="638" y="60" text-anchor="middle" font-size="11" fill="var(--blue-text)">◇— Aggregation (has-a list)</text>
    <text x="638" y="78" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">Quản lý nhiều đối tượng đa hình</text>
    <line x1="486" y1="57" x2="520" y2="57" stroke="var(--text-muted)" stroke-width="1.8" stroke-dasharray="4 3"/>
    <polygon points="536,57 528,51 520,57 528,63" fill="var(--bg-card)" stroke="var(--text-muted)" stroke-width="1.8"/>

    <rect x="292" y="122" width="448" height="78" rx="10" fill="var(--bg-code)" stroke="var(--border)" stroke-width="1.6"/>
    <text x="310" y="146" font-weight="700" font-size="12" fill="var(--red)">Bẫy Name Mangling (__var) hay ra thi nhất:</text>
    <text x="310" y="166" font-family="monospace" font-size="11.5" fill="var(--text-main)">self.__age = 20  →  lưu thành  obj._Person__age = 20</text>
    <text x="310" y="186" font-size="11" fill="var(--text-muted)">Gán obj.__age = 99 bên ngoài chỉ tạo thuộc tính mới, KHÔNG sửa được _Person__age!</text>
  </svg>`,

  svg_numpy_axes: `<svg viewBox="0 0 760 205" class="diagram-svg" role="img" aria-label="NumPy ndarray shape và hướng trục axis=0 vs axis=1">
    <defs><marker id="arr6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--red)"/></marker>
    <marker id="arr7" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--green)"/></marker></defs>
    <text x="20" y="24" font-weight="700" font-size="12.5" fill="var(--blue-text)">Mảng 2D: a = np.array([[1, 2, 3], [4, 5, 6]])  →  shape = (2, 3), ndim = 2, size = 6</text>

    <line x1="56" y1="48" x2="56" y2="136" stroke="var(--red)" stroke-width="2.5" marker-end="url(#arr6)"/>
    <text x="48" y="96" text-anchor="end" font-weight="700" font-size="12" fill="var(--red)">axis=0</text>
    <text x="48" y="112" text-anchor="end" font-size="10" fill="var(--text-muted)">(dọc ↓)</text>

    <line x1="88" y1="42" x2="262" y2="42" stroke="var(--green)" stroke-width="2.5" marker-end="url(#arr7)"/>
    <text x="175" y="36" text-anchor="middle" font-weight="700" font-size="12" fill="var(--green-text)">axis=1 (ngang →)</text>

    <g font-family="monospace" font-weight="700" font-size="14" text-anchor="middle" fill="var(--text-main)">
      <rect x="86" y="54" width="58" height="38" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="115" y="78">1</text>
      <rect x="148" y="54" width="58" height="38" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="177" y="78">2</text>
      <rect x="210" y="54" width="58" height="38" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="239" y="78">3</text>
      <rect x="86" y="96" width="58" height="38" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="115" y="120">4</text>
      <rect x="148" y="96" width="58" height="38" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="177" y="120">5</text>
      <rect x="210" y="96" width="58" height="38" rx="6" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="239" y="120">6</text>
    </g>

    <rect x="86" y="150" width="182" height="34" rx="8" fill="var(--red-soft)" stroke="var(--red)"/>
    <text x="177" y="171" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">sum(axis=0) → [5, 7, 9]</text>

    <rect x="292" y="54" width="160" height="80" rx="8" fill="var(--green-soft)" stroke="var(--green)"/>
    <text x="372" y="80" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">sum(axis=1)</text>
    <text x="372" y="102" text-anchor="middle" font-family="monospace" font-size="12.5" fill="var(--green-text)">→ [6, 15]</text>
    <text x="372" y="122" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">(1+2+3=6, 4+5+6=15)</text>

    <rect x="474" y="48" width="268" height="136" rx="10" fill="var(--bg-code)" stroke="var(--border)" stroke-width="1.6"/>
    <text x="490" y="72" font-weight="700" font-size="12" fill="var(--amber)">Nhớ nhanh 3 quy tắc NumPy:</text>
    <text x="490" y="95" font-size="11.2" fill="var(--text-main)">• a[1:3] trả về VIEW (chung bộ nhớ!)</text>
    <text x="490" y="116" font-size="11.2" fill="var(--text-main)">• a.copy() tạo bản sao độc lập</text>
    <text x="490" y="137" font-size="11.2" fill="var(--text-main)">• A * B nhân từng phần tử (element-wise)</text>
    <text x="490" y="158" font-size="11.2" fill="var(--text-main)">• A @ B hoặc np.dot(A,B) nhân ma trận</text>
  </svg>`,

  svg_pandas_anatomy: `<svg viewBox="0 0 760 205" class="diagram-svg" role="img" aria-label="Cấu trúc Pandas DataFrame và so sánh loc vs iloc">
    <text x="20" y="22" font-weight="700" font-size="12.5" fill="var(--blue-text)">Cấu trúc Pandas DataFrame &amp; So sánh df.loc[] vs df.iloc[]</text>
    <rect x="20" y="40" width="320" height="148" rx="10" fill="var(--bg-code)" stroke="var(--border)" stroke-width="1.6"/>
    <g font-family="monospace" font-size="11.5" text-anchor="middle">
      <rect x="34" y="52" width="58" height="26" fill="var(--bg-elev)" stroke="var(--border)"/><text x="63" y="69" font-weight="700" fill="var(--text-muted)">index</text>
      <rect x="92" y="52" width="110" height="26" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="147" y="69" font-weight="700" fill="var(--blue-text)">'ten' (Series)</text>
      <rect x="202" y="52" width="124" height="26" fill="var(--blue-soft)" stroke="var(--blue)"/><text x="264" y="69" font-weight="700" fill="var(--blue-text)">'diem' (Series)</text>

      <rect x="34" y="78" width="58" height="24" fill="var(--bg-card)" stroke="var(--border)"/><text x="63" y="94" fill="var(--text-main)">0 / r1</text>
      <rect x="92" y="78" width="110" height="24" fill="var(--bg-card)" stroke="var(--border)"/><text x="147" y="94" fill="var(--text-main)">'An'</text>
      <rect x="202" y="78" width="124" height="24" fill="var(--bg-card)" stroke="var(--border)"/><text x="264" y="94" fill="var(--text-main)">8.0</text>

      <rect x="34" y="102" width="58" height="24" fill="var(--green-soft)" stroke="var(--green)"/><text x="63" y="118" font-weight="700" fill="var(--text-main)">1 / r2</text>
      <rect x="92" y="102" width="110" height="24" fill="var(--green-soft)" stroke="var(--green)"/><text x="147" y="118" fill="var(--text-main)">'Binh'</text>
      <rect x="202" y="102" width="124" height="24" fill="var(--green-soft)" stroke="var(--green)"/><text x="264" y="118" fill="var(--text-main)">5.5</text>

      <rect x="34" y="126" width="58" height="24" fill="var(--amber-soft)" stroke="var(--amber)"/><text x="63" y="142" font-weight="700" fill="var(--text-main)">2 / r3</text>
      <rect x="92" y="126" width="110" height="24" fill="var(--amber-soft)" stroke="var(--amber)"/><text x="147" y="142" fill="var(--text-main)">'Chi'</text>
      <rect x="202" y="126" width="124" height="24" fill="var(--amber-soft)" stroke="var(--amber)"/><text x="264" y="142" fill="var(--text-main)">9.0</text>

      <rect x="34" y="150" width="58" height="24" fill="var(--bg-card)" stroke="var(--border)"/><text x="63" y="166" fill="var(--text-main)">3 / r4</text>
      <rect x="92" y="150" width="110" height="24" fill="var(--bg-card)" stroke="var(--border)"/><text x="147" y="166" fill="var(--text-main)">'Dung'</text>
      <rect x="202" y="150" width="124" height="24" fill="var(--bg-card)" stroke="var(--border)"/><text x="264" y="166" fill="var(--text-main)">7.0</text>
    </g>

    <rect x="364" y="40" width="376" height="68" rx="10" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="1.8"/>
    <text x="380" y="64" font-weight="700" font-size="12.5" fill="var(--text-main)">df.loc[1:2]  (Theo NHÃN — LẤY CẢ mốc cuối!)</text>
    <text x="380" y="86" font-size="11.5" fill="var(--text-main)">→ Trả về 2 dòng: r2 ('Binh') VÀ r3 ('Chi')</text>

    <rect x="364" y="120" width="376" height="68" rx="10" fill="var(--green-soft)" stroke="var(--green)" stroke-width="1.8"/>
    <text x="380" y="144" font-weight="700" font-size="12.5" fill="var(--text-main)">df.iloc[1:2]  (Theo VỊ TRÍ — KHÔNG lấy mốc cuối!)</text>
    <text x="380" y="166" font-size="11.5" fill="var(--text-main)">→ Trả về 1 dòng duy nhất: vị trí 1 ('Binh')</text>
  </svg>`,

  // ---- 3 LƯU ĐỒ CHO CÂU HỎI ĐỌC LƯU ĐỒ (ID 128, 129, 130) ----
  svg_q_flow_1: `<svg viewBox="0 0 640 245" class="diagram-svg" role="img" aria-label="Lưu đồ câu hỏi 128: Tổng số lẻ từ 1 đến n">
    <defs><marker id="qf1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--blue)"/></marker></defs>
    <rect x="20" y="96" width="84" height="36" rx="18" fill="var(--green-soft)" stroke="var(--green)" stroke-width="2"/><text x="62" y="119" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">Start</text>
    <line x1="104" y1="114" x2="136" y2="114" stroke="var(--blue)" stroke-width="2" marker-end="url(#qf1)"/>
    <polygon points="150,96 244,96 232,132 138,132" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="2"/><text x="191" y="119" text-anchor="middle" font-weight="700" font-size="11.5" fill="var(--text-main)">Nhập n = 5</text>
    <line x1="238" y1="114" x2="270" y2="114" stroke="var(--blue)" stroke-width="2" marker-end="url(#qf1)"/>
    <rect x="274" y="92" width="110" height="44" rx="6" fill="var(--bg-code)" stroke="var(--border)" stroke-width="2"/><text x="329" y="119" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">S = 0; i = 1</text>
    <line x1="384" y1="114" x2="418" y2="114" stroke="var(--blue)" stroke-width="2" marker-end="url(#qf1)"/>
    <polygon points="482,78 544,114 482,150 420,114" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="2"/><text x="482" y="118" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">i &lt;= n ?</text>

    <line x1="482" y1="150" x2="482" y2="180" stroke="var(--green)" stroke-width="2" marker-end="url(#qf1)"/>
    <text x="514" y="170" font-size="11" font-weight="700" fill="var(--green-text)">Đúng</text>
    <rect x="386" y="184" width="192" height="42" rx="6" fill="var(--bg-code)" stroke="var(--green)" stroke-width="2"/><text x="482" y="210" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">S = S + i;  i = i + 2</text>
    <path d="M386 205 L348 205 L348 164 L406 164 L406 114" fill="none" stroke="var(--green)" stroke-width="1.8" stroke-dasharray="4 3"/>

    <line x1="482" y1="78" x2="482" y2="46" stroke="var(--red)" stroke-width="2" marker-end="url(#qf1)"/>
    <text x="512" y="64" font-size="11" font-weight="700" fill="var(--red)">Sai</text>
    <polygon points="434,12 544,12 532,44 422,44" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="2"/><text x="483" y="33" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">In S → End</text>
  </svg>`,

  svg_q_flow_2: `<svg viewBox="0 0 660 250" class="diagram-svg" role="img" aria-label="Lưu đồ câu hỏi 129: Tìm UCLN bằng phép trừ Euclid">
    <defs><marker id="qf2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--blue)"/></marker></defs>
    <rect x="16" y="22" width="112" height="36" rx="18" fill="var(--green-soft)" stroke="var(--green)" stroke-width="2"/><text x="72" y="45" text-anchor="middle" font-weight="700" font-size="11.5" fill="var(--text-main)">a=12, b=18</text>
    <line x1="128" y1="40" x2="176" y2="40" stroke="var(--blue)" stroke-width="2" marker-end="url(#qf2)"/>
    <polygon points="246,10 314,40 246,70 178,40" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="2"/><text x="246" y="44" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">a != b ?</text>

    <line x1="314" y1="40" x2="438" y2="40" stroke="var(--red)" stroke-width="2" marker-end="url(#qf2)"/>
    <text x="372" y="32" font-size="11" font-weight="700" fill="var(--red)">Sai (a == b)</text>
    <polygon points="454,22 574,22 560,58 440,58" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="2"/><text x="507" y="45" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">In a → End</text>

    <line x1="246" y1="70" x2="246" y2="102" stroke="var(--green)" stroke-width="2" marker-end="url(#qf2)"/>
    <text x="274" y="92" font-size="11" font-weight="700" fill="var(--green-text)">Đúng</text>
    <polygon points="246,104 314,134 246,164 178,134" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="2"/><text x="246" y="138" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">a &gt; b ?</text>

    <line x1="178" y1="134" x2="112" y2="134" stroke="var(--green)" stroke-width="2" marker-end="url(#qf2)"/>
    <text x="148" y="126" font-size="10.5" font-weight="700" fill="var(--green-text)">Đúng</text>
    <rect x="20" y="114" width="88" height="40" rx="6" fill="var(--bg-code)" stroke="var(--border)" stroke-width="2"/><text x="64" y="139" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">a = a - b</text>

    <line x1="314" y1="134" x2="380" y2="134" stroke="var(--red)" stroke-width="2" marker-end="url(#qf2)"/>
    <text x="346" y="126" font-size="10.5" font-weight="700" fill="var(--red)">Sai</text>
    <rect x="384" y="114" width="94" height="40" rx="6" fill="var(--bg-code)" stroke="var(--border)" stroke-width="2"/><text x="431" y="139" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">b = b - a</text>

    <path d="M64 154 L64 218 L431 218 L431 154" fill="none" stroke="var(--blue)" stroke-width="1.8" stroke-dasharray="4 3"/>
    <text x="248" y="238" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--blue-text)">↻ Quay lại kiểm tra điều kiện (a != b ?)</text>
  </svg>`,

  svg_q_flow_3: `<svg viewBox="0 0 640 245" class="diagram-svg" role="img" aria-label="Lưu đồ câu hỏi 130: Tính tích P">
    <defs><marker id="qf3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L8 5 L0 9 z" fill="var(--blue)"/></marker></defs>
    <rect x="20" y="96" width="84" height="36" rx="18" fill="var(--green-soft)" stroke="var(--green)" stroke-width="2"/><text x="62" y="119" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">Start</text>
    <line x1="104" y1="114" x2="136" y2="114" stroke="var(--blue)" stroke-width="2" marker-end="url(#qf3)"/>
    <polygon points="150,96 244,96 232,132 138,132" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="2"/><text x="191" y="119" text-anchor="middle" font-weight="700" font-size="11.5" fill="var(--text-main)">Nhập n = 4</text>
    <line x1="238" y1="114" x2="270" y2="114" stroke="var(--blue)" stroke-width="2" marker-end="url(#qf3)"/>
    <rect x="274" y="92" width="110" height="44" rx="6" fill="var(--bg-code)" stroke="var(--border)" stroke-width="2"/><text x="329" y="119" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">P = 1; i = 1</text>
    <line x1="384" y1="114" x2="418" y2="114" stroke="var(--blue)" stroke-width="2" marker-end="url(#qf3)"/>
    <polygon points="482,78 544,114 482,150 420,114" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="2"/><text x="482" y="118" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">i &lt;= n ?</text>

    <line x1="482" y1="150" x2="482" y2="180" stroke="var(--green)" stroke-width="2" marker-end="url(#qf3)"/>
    <text x="514" y="170" font-size="11" font-weight="700" fill="var(--green-text)">Đúng</text>
    <rect x="386" y="184" width="192" height="42" rx="6" fill="var(--bg-code)" stroke="var(--green)" stroke-width="2"/><text x="482" y="210" text-anchor="middle" font-family="monospace" font-weight="700" font-size="12" fill="var(--text-main)">P = P * i;  i = i + 1</text>
    <path d="M386 205 L348 205 L348 164 L406 164 L406 114" fill="none" stroke="var(--green)" stroke-width="1.8" stroke-dasharray="4 3"/>

    <line x1="482" y1="78" x2="482" y2="46" stroke="var(--red)" stroke-width="2" marker-end="url(#qf3)"/>
    <text x="512" y="64" font-size="11" font-weight="700" fill="var(--red)">Sai</text>
    <polygon points="434,12 544,12 532,44 422,44" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="2"/><text x="483" y="33" text-anchor="middle" font-weight="700" font-size="12" fill="var(--text-main)">In P → End</text>
  </svg>`,
};

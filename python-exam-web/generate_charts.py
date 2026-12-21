# -*- coding: utf-8 -*-
"""Sinh toàn bộ hình ảnh biểu đồ Matplotlib sắc nét cho phần Lý thuyết & Câu hỏi thi."""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "charts")
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "figure.facecolor": "#ffffff",
    "axes.facecolor": "#ffffff",
    "axes.edgecolor": "#334155",
    "axes.labelcolor": "#0f172a",
    "xtick.color": "#334155",
    "ytick.color": "#334155",
    "text.color": "#0f172a",
    "font.size": 10,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "savefig.dpi": 135,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.18,
})


def save(fig, name: str):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, format="png", dpi=135, bbox_inches="tight", facecolor="#ffffff")
    plt.close(fig)


# =========================================================================
# A. HÌNH MINH HỌA LÝ THUYẾT CHƯƠNG 8 (MATPLOTLIB - SLIDE CÔ THỂ)
# =========================================================================
def build_theory_anatomy():
    x = np.linspace(0, 2 * np.pi, 60)
    y1 = np.sin(x)
    y2 = np.cos(x)

    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.plot(x, y1, "b-o", markevery=6, linewidth=2, label="y = sin(x)")
    ax.plot(x, y2, "r--s", markevery=6, linewidth=2, label="y = cos(x)")
    ax.set_title("Title: Giải phẫu biểu đồ Matplotlib (Figure & Axes)", pad=12, color="#1d4ed8")
    ax.set_xlabel("Xlabel: Giá trị góc x (rad)")
    ax.set_ylabel("Ylabel: Biên độ y")
    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-1.35, 1.45)
    ax.grid(True, linestyle=":", alpha=0.65)
    ax.legend(loc="upper right", frameon=True, title="Legend")
    ax.annotate(
        "Annotate: Cực đại sin(pi/2) = 1",
        xy=(np.pi / 2, 1.0),
        xytext=(2.1, 1.22),
        fontsize=9.2,
        fontweight="bold",
        color="#15803d",
        arrowprops=dict(arrowstyle="->", color="#15803d", lw=1.6),
    )
    ax.text(
        0.2,
        -1.18,
        r"TeX math: $\sin^2(x) + \cos^2(x) = 1$",
        fontsize=9.5,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#eff6ff", edgecolor="#93c5fd"),
    )
    save(fig, "theory_mpl_anatomy.png")


def build_theory_gallery():
    fig, axes = plt.subplots(2, 3, figsize=(9.6, 5.8))
    fig.suptitle("6 Loại Biểu Đồ Cốt Lõi Theo Slide Matplotlib (Cô Thể)", fontsize=13, fontweight="bold", y=1.01)

    # 1. Line plot
    x = np.arange(-4, 3.1, 0.2)
    axes[0, 0].plot(x, 3 * x ** 2 + 4 * x + 9, "b-", lw=2)
    axes[0, 0].set_title("1. Line: plt.plot(x, y)")
    axes[0, 0].grid(True, alpha=0.4)

    # 2. Bar plot
    langs = ["C", "C++", "Java", "Py", "PHP"]
    vals = [23, 17, 35, 29, 48]
    axes[0, 1].bar(langs, vals, color="#2563eb", width=0.58)
    axes[0, 1].set_title("2. Bar: ax.bar(x, height)")
    axes[0, 1].grid(axis="y", alpha=0.35)

    # 3. Grouped Bar plot (Slide 14)
    data = [[30, 25, 50, 20], [40, 23, 51, 17], [35, 22, 45, 19]]
    X = np.arange(4)
    axes[0, 2].bar(X + 0.00, data[0], color="#2563eb", width=0.25, label="G1")
    axes[0, 2].bar(X + 0.25, data[1], color="#16a34a", width=0.25, label="G2")
    axes[0, 2].bar(X + 0.50, data[2], color="#dc2626", width=0.25, label="G3")
    axes[0, 2].set_xticks(X + 0.25)
    axes[0, 2].set_xticklabels(["Q1", "Q2", "Q3", "Q4"])
    axes[0, 2].set_title("3. Grouped Bar (width=0.25)")
    axes[0, 2].legend(fontsize=8)

    # 4. Histogram (Slide 16)
    a = np.array([22, 87, 5, 43, 56, 73, 55, 54, 11, 20, 51, 5, 79, 31, 27])
    axes[1, 0].hist(a, bins=[0, 25, 50, 75, 100], color="#0ea5e9", edgecolor="#0f172a")
    axes[1, 0].set_xticks([0, 25, 50, 75, 100])
    axes[1, 0].set_title("4. Histogram: ax.hist(a, bins)")
    axes[1, 0].set_xlabel("marks")

    # 5. Scatter (Slide 17)
    grades_range = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    girls = [89, 90, 70, 89, 100, 80, 90, 100, 80, 34]
    boys = [30, 29, 49, 48, 100, 48, 38, 45, 20, 30]
    axes[1, 1].scatter(grades_range, girls, color="#dc2626", label="Girls")
    axes[1, 1].scatter(grades_range, boys, color="#2563eb", label="Boys")
    axes[1, 1].set_title("5. Scatter: ax.scatter(x, y)")
    axes[1, 1].legend(fontsize=8)
    axes[1, 1].grid(True, alpha=0.35)

    # 6. Pie (Slide 11)
    students = [23, 17, 35, 29, 12]
    axes[1, 2].pie(
        students,
        labels=langs,
        autopct="%1.0f%%",
        colors=["#3b82f6", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6"],
        textprops={"fontsize": 8.5},
    )
    axes[1, 2].set_title("6. Pie: ax.pie(vals, autopct)")

    fig.tight_layout()
    save(fig, "theory_mpl_gallery.png")


def build_theory_subplots():
    fig = plt.figure(figsize=(8.4, 4.6))
    fig.suptitle("Chia Nhiều Phân Vùng: subplot2grid((3, 3), loc, rowspan, colspan)", fontsize=11.5, fontweight="bold")
    a1 = plt.subplot2grid((3, 3), (0, 0), colspan=2)
    a2 = plt.subplot2grid((3, 3), (0, 2), rowspan=3)
    a3 = plt.subplot2grid((3, 3), (1, 0), rowspan=2, colspan=2)
    x = np.arange(1, 10)
    a1.plot(x, np.exp(x), "r-o", ms=4)
    a1.set_title("a1: (0,0) colspan=2 — exp(x)", fontsize=9.5)
    a1.grid(True, alpha=0.35)
    a2.plot(x, x * x, "b-s", ms=4)
    a2.set_title("a2: (0,2) rowspan=3 — x^2", fontsize=9.5)
    a2.grid(True, alpha=0.35)
    a3.plot(x, np.log(x), "g-^", ms=4)
    a3.set_title("a3: (1,0) rowspan=2, colspan=2 — log(x)", fontsize=9.5)
    a3.grid(True, alpha=0.35)
    fig.tight_layout()
    save(fig, "theory_mpl_subplots.png")


# =========================================================================
# B. 10 HÌNH BIỂU ĐỒ CHO CÂU HỎI THỰC HÀNH MATPLOTLIB (2 CÂU / ĐỀ THI 75P)
# =========================================================================
def build_exam_charts():
    # Chart 1: Line plot red dashed with circle markers ('ro--')
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    x = [1, 2, 3, 4, 5]
    y = [1, 4, 9, 16, 25]
    ax.plot(x, y, "ro--", linewidth=2, markersize=7)
    ax.set_title("Biểu đồ y = x^2")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, alpha=0.4)
    save(fig, "q_mpl_01.png")

    # Chart 2: Vertical Bar plot
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    langs = ["C", "Java", "Python", "PHP"]
    students = [20, 35, 45, 15]
    ax.bar(langs, students, color="#2563eb", width=0.55)
    ax.set_title("Số sinh viên theo ngôn ngữ")
    ax.set_ylabel("Số lượng")
    ax.set_ylim(0, 52)
    ax.grid(axis="y", alpha=0.35)
    save(fig, "q_mpl_02.png")

    # Chart 3: Pie chart with autopct='%1.0f%%'
    fig, ax = plt.subplots(figsize=(4.8, 3.5))
    ax.pie(
        [40, 30, 20, 10],
        labels=["Python", "Java", "C++", "JS"],
        autopct="%1.0f%%",
        colors=["#2563eb", "#16a34a", "#f59e0b", "#ef4444"],
        startangle=90,
    )
    ax.axis("equal")
    ax.set_title("Tỷ lệ ngôn ngữ yêu thích")
    save(fig, "q_mpl_03.png")

    # Chart 4: Scatter plot with 2 groups
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    x1 = [1, 2, 3, 4, 5]
    y1 = [8, 9, 7, 9, 10]
    y2 = [3, 4, 5, 4, 6]
    ax.scatter(x1, y1, color="red", s=55, label="Nhóm A")
    ax.scatter(x1, y2, color="blue", s=55, label="Nhóm B")
    ax.set_title("Phân tán điểm 2 nhóm")
    ax.set_xlabel("Bài kiểm tra")
    ax.set_ylabel("Điểm")
    ax.legend()
    ax.grid(True, alpha=0.35)
    save(fig, "q_mpl_04.png")

    # Chart 5: Histogram matching Slide 16 cô Thể
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    a = np.array([22, 87, 5, 43, 56, 73, 55, 54, 11, 20, 51, 5, 79, 31, 27])
    ax.hist(a, bins=[0, 25, 50, 75, 100], color="#0284c7", edgecolor="#0f172a")
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_title("Histogram of result")
    ax.set_xlabel("marks")
    ax.set_ylabel("no. of students")
    ax.grid(axis="y", alpha=0.35)
    save(fig, "q_mpl_05.png")

    # Chart 6: Subplot(2, 1, 1) and Subplot(2, 1, 2)
    fig = plt.figure(figsize=(5.4, 4.0))
    t = np.linspace(0, 2 * np.pi, 100)
    plt.subplot(2, 1, 1)
    plt.plot(t, np.sin(t), "b-")
    plt.title("sin(x)")
    plt.grid(True, alpha=0.35)
    plt.subplot(2, 1, 2)
    plt.plot(t, np.cos(t), "g--")
    plt.title("cos(x)")
    plt.grid(True, alpha=0.35)
    fig.tight_layout()
    save(fig, "q_mpl_06.png")

    # Chart 7: Two lines with legend & grid
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    x = np.arange(0, 6)
    ax.plot(x, x, "g-^", lw=2, label="y = x")
    ax.plot(x, x ** 2, "m:s", lw=2, label="y = x^2")
    ax.legend(loc="upper left")
    ax.grid(True, alpha=0.45)
    ax.set_title("So sánh tuyến tính và bậc hai")
    save(fig, "q_mpl_07.png")

    # Chart 8: Horizontal bar chart (barh)
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    cats = ["Toán", "Lý", "Hóa", "Tin"]
    scores = [8.5, 7.0, 7.5, 9.5]
    ax.barh(cats, scores, color="#16a34a", height=0.55)
    ax.set_xlabel("Điểm TB")
    ax.set_xlim(0, 10.5)
    ax.set_title("Điểm trung bình các môn")
    ax.grid(axis="x", alpha=0.35)
    save(fig, "q_mpl_08.png")

    # Chart 9: Subplot(1, 2, 1) & Subplot(1, 2, 2)
    fig = plt.figure(figsize=(6.2, 3.0))
    x = np.arange(-3, 4)
    plt.subplot(1, 2, 1)
    plt.plot(x, x ** 2, "b-o")
    plt.title("y = x^2")
    plt.grid(True, alpha=0.35)
    plt.subplot(1, 2, 2)
    theta = np.linspace(0, 2 * np.pi, 120)
    plt.plot(4 * np.cos(theta), 4 * np.sin(theta), "r-")
    plt.axis("equal")
    plt.title("Đường tròn r = 4")
    plt.grid(True, alpha=0.35)
    fig.tight_layout()
    save(fig, "q_mpl_09.png")

    # Chart 10: Grouped Bar Chart (Slide 14 cô Thể)
    fig, ax = plt.subplots(figsize=(5.6, 3.3))
    X = np.arange(3)
    ax.bar(X + 0.00, [30, 45, 25], color="#2563eb", width=0.25, label="2024")
    ax.bar(X + 0.25, [40, 35, 50], color="#16a34a", width=0.25, label="2025")
    ax.bar(X + 0.50, [35, 55, 40], color="#dc2626", width=0.25, label="2026")
    ax.set_xticks(X + 0.25)
    ax.set_xticklabels(["Khoa CNTT", "Khoa Điện", "Khoa Cơ khí"])
    ax.legend()
    ax.set_title("Biểu đồ cột ghép 3 nhóm")
    ax.grid(axis="y", alpha=0.35)
    save(fig, "q_mpl_10.png")


if __name__ == "__main__":
    build_theory_anatomy()
    build_theory_gallery()
    build_theory_subplots()
    build_exam_charts()
    files = sorted(os.listdir(OUT_DIR))
    total_kb = sum(os.path.getsize(os.path.join(OUT_DIR, f)) for f in files) / 1024
    print(f"Generated {len(files)} PNG charts ({total_kb:.1f} KB total):")
    for f in files:
        kb = os.path.getsize(os.path.join(OUT_DIR, f)) / 1024
        print(f"  - {f}: {kb:.1f} KB")

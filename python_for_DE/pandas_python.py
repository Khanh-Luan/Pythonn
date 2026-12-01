import pandas as pd
# ==== BÀI 1 ====
df = pd.read_csv("students.csv")

mean_score = df["score"].mean()
print(f"Điểm trung bình của cột score: {mean_score}")

print("Lọc ra các điểm >= 7: ")
df_loc = df[df["score"] >= 7]
print(df_loc)

df["pass"] = df["score"] >= 5

# ==== BÀI 2 ====
# 1. Nhóm theo 'age' và tính điểm trung bình 'score' của mỗi nhóm tuổi
# Sử dụng numeric_only=True để tránh cảnh báo nếu DataFrame có cột dạng chữ
age_group_mean = df.groupby("age")["score"].mean().reset_index()
print("Điểm trung bình theo từng nhóm tuổi:")
print(age_group_mean)
print("-" * 50)

# 2. Sắp xếp DataFrame gốc theo 'score' giảm dần (ascending=False)
df_sorted = df.sort_values(by="score", ascending=False)
print("Danh sách học sinh sau khi sắp xếp điểm giảm dần:")
print(df_sorted)

# ==== BÀI 3 ====
df_subnet = df[df["score"] >= 7] # Tìm và giữ lại toàn bộ thông tin của những học sinh có điểm từ 7 trở lên.
df_subnet.to_csv("students_filtered.csv", index=False, encoding="utf-8-sig")

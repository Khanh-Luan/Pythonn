# ======== List ========
# ===== BÀI 1 =====
nums = [8, 5, 9, 3, 7, 10, 6]
total = 0
average = 0
max = nums[0]
min = nums[0]
count = 0
for num in nums:
    # tổng điểm
    total += num
    # điểm trung bình
    average = total / len(nums)
    # điểm cao nhất, thấp nhất
    if num > max :
        max = num
    if num < min:
        min = num
    # có bao nhiêu điểm > 7
    if num > 7:
        count += 1

print(f"{total} {average} {max} {min} {count}")
# ===== BÀI 2 =====
names = ["An", "Binh", "Chi", "Dung", "An"]
my_set = set(["An", "Binh", "Chi", "Dung", "An"]) # loại bỏ phần tử trùng lặp
count = 0
for name in names:
    if name == "An":
        count += 1

print(f"{my_set}")
print(f"{count}")
# ===== BÀI 3 =====
def so_chan(list_input):
    result = []
    for num in list_input:
        if num % 2 == 0:
            result.append(num)
    return result

nums = [8, 5, 9, 3, 7, 10, 6]
result = so_chan(nums)
print(result)  # [8, 10, 6]


# ======== Dictionary ========
# ===== BÀI 1 =====
sentences = "con meo ngoi tren con meo khac"
result = sentences.split()
print(result)
dic = {}
for word in result:
    dic[word] = dic.get(word, 0) + 1 # {'con': 2, 'meo': 2, 'ngoi': 1, 'tren': 1, 'khac': 1}
print(dic)
# ===== BÀI 2 =====
diem_hs = {"An": 8, "Binh": 5, "Chi": 9, "Dung": 3}
highest_name = None
highest_score = -1
ScoreHigherThan7 = []
for name,score in diem_hs.items():
    if score > highest_score:
        highest_score = score
        highest_name = name
    if score >= 7:
        ScoreHigherThan7.append(name)
print(highest_name, highest_score)
print(ScoreHigherThan7)
# ===== BÀI 3 =====
data = [
    {"name": "An", "age": 20, "city": "HCM"},
    {"name": "Binh", "age": 22, "city": "Hanoi"},
    {"name": "Chi", "age": 19, "city": "HCM"},
]
average_age = 0
total_age = 0
for person in data:
    if person["city"] == "HCM":
        print(person["name"])
    total_age += person["age"]
average_age = total_age / len(data)
print(average_age)


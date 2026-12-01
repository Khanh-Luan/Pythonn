import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
data = response.json()

# print(data[3])  # xem thử 1 phần tử để biết cấu trúc
users = []
for user in data:
    users.append({
        "name": user["name"],
        "email": user["email"],
        "city": user["address"]["city"]
    })

df = pd.DataFrame(users)
print(df)

df.to_csv("user.csv", index=False, encoding="utf-8-sig")
print("Đã lưu user.csv")

df_check = pd.read_csv("user.csv")
print(df_check.head(3)) # lấy 3 phần tử đầu
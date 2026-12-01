# Kiểm tra chuỗi đối xứng
def is_palindrome(s):
    s = s.lower()
    x = s[::-1] # Đảo ngược chuỗi
    if x == s:
        return True
    else:
        return False

for s in ["madam", "Madam", "hello", "a"]:
    print(is_palindrome(s))
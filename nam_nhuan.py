# Kiểm tra năm nhuận 
def is_leap_year(year):
    if year % 4 == 0:
        if year % 400 == 0:
            return True
        elif year % 100 == 0:
            return False
        else:
            return True
    else:
        return False
        
for year in [2000, 2024, 1900, 2023, 2026]:
    print(is_leap_year(year))
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

print("Cau 1 - Chieu dai it_companies:", len(it_companies))

it_companies.add('Twitter')
print("Cau 2 - Sau khi them Twitter:", it_companies)

them_cty = list(map(str.strip, input("Cau 3 - Nhap cac cong ty muon them (cach nhau bang dau phay): ").split(",")))
it_companies.update(them_cty)
print("Cau 3 - Sau khi chen them:", it_companies)

it_companies.remove('Oracle')
print("Cau 4 - Sau khi xoa 'Oracle':", it_companies)

print("Cau 5 - Khac biet giua remove() va discard():")
print("  + remove(x): xoa x khoi set, phat sinh loi (KeyError) neu x khong ton tai.")
print("  + discard(x): xoa x khoi set, khong phat sinh loi neu x khong ton tai.")

print("Cau 6 - Noi A va B:", A.union(B))

print("Cau 7 - Phan tu chung cua A va B:", A.intersection(B))

print("Cau 8 - A la tap hop con cua B:", A.issubset(B))

print("Cau 9 - A va B la tap hop roi rac:", A.isdisjoint(B))

print("Cau 10 - Noi A voi B:", A.union(B))
print("Cau 10 - Noi B voi A:", B.union(A))

print("Cau 11 - Khac biet doi xung giua A va B:", A.symmetric_difference(B))

del A
del B
print("Cau 12 - Da xoa 2 tap hop A va B.")

age_set = set(age)
print("Cau 13 - Tap hop age_set:", age_set)
print("Do dai list age:", len(age), "| Do dai set age_set:", len(age_set))
if len(age) > len(age_set):
    print("Do dai cua list lon hon do dai cua set.")
elif len(age) < len(age_set):
    print("Do dai cua set lon hon do dai cua list.")
else:
    print("Do dai cua list va set bang nhau.")

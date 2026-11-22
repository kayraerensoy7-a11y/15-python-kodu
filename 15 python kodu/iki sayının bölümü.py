print("bölmek istediğiniz sayıları giriniz")
s1=int(input("1. sayıyı giriniz: "))
s2=int(input("2. sayıyı giriniz: "))
if s2==0:
    print("0'a bölünemez")
else:
    s=s1/s2
    print(f"sonuç: {s}")
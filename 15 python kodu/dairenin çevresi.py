pi=3.14
print("(pi sayısı 3.14 olarak alınmıştır)")
r=int(input("çevresini öğrenmek istediğiniz dairenin yarı çapını giriniz: "))
if r>0:
    c=2*pi*r
    print(f"çevresi: {c}")
else:
    print("lüten doğru bir yarıçap giriniz")
pi=3.14
print("(pi sayısı 3.14 olarak alınmıştır)")
r=int(input("alanını öğrenmek istediğiniz dairenin yarı çapını giriniz: "))
if r>0:
    a=pi*r*r
    print(f"alanı: {a}")
else:
    print("lüten doğru bir yarıçap giriniz")
y=int(input("yükseklik: "))
t=int(input("taban: "))
if t>0 and y>0:
    alan=(t*y)/2
    print("alanı: {}".format (alan))
else:
    print("lütfen pozitif bir sayı giriniz")
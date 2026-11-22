s1=1
tt=0
ct=0
t=0
ks = int(input("sayıyı giriniz: "))
while s1<=ks:
    if s1%2==0:
        ct=ct+s1
        print(f"çift sayı: {s1}")
        s1=s1+1
    else:
        tt=tt+s1
        print(f"tek sayı: {s1}")
        s1=s1+1
t=tt+ct
print(f"çift toplam {ct} tek toplam {tt} tam toplam {t}")
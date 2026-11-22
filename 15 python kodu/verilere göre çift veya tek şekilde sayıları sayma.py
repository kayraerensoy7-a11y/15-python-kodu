s1=0
s=int(input("çift sayma işlemi istiyorsanız 0 tek istiyorsanız 1 yazınız: "))
if s<2 and s>-1:
    ks=int(input("hangi sayıya kadar sayılmasını istersiniz: "))
    cift=0
    tek=1
    if s==tek:
        while s1<ks:
            s1=s1+1
            if s1%2==0:
                continue
            print(s1)
    else:
        s==cift
        while s1<ks:
            s1=s1+1
            if s1%2==1:
                continue
            print(s1)
else:
    print("lütfen 0(çift) veya 1(tek) sayısını girerek tekrar deneyiniz")
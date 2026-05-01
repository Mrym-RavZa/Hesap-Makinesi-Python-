#HESAP MAKİNESİ:
while True:
    print("HESAP MAKİNESİ")
    print("1-toplama")
    print("2-çıkarma")
    print("3-çarpma")
    print("4-bölme")
    print("5-ÇIKIŞ")

    seçim = input("istediğiniz sayıları giriniz")
    num1 = int(input("1. sayıyı giriniz"))
    num2 = int(input("2. sayıyı giriniz"))
    if seçim == "1":
        print("sonuç:"+str((num1+num2)))
    elif seçim == "2":
        print("sonuç:"+str((num1-num2)))
    elif seçim == "3":
        print("sonuç:"+str((num1*num2)))
    elif seçim == "4":
        print("sonuç:"+str((num1/num2)))
    elif seçim == "5":
        print("programdan çıkılıyor...")
        break
    else:
        print("hatalı giriş yaptınız")

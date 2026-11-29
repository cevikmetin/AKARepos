print("HelloWorld")

while True:
    n = int(input("1-Toplama,\n2-Çıkarma,\n3-Çarpma,\n4-Bölme,\n5-Üssü Alma,\n6-Çıkış:\n Yapmak istediğiniz işlemi seçiniz:  "))

    if n == 6:
        print("Seçtiğiniz işlem: Çıkış. Çıkış yapılıyor...")
        break

    if n not in (1, 2, 3, 4, 5): ## Yapay zeka ekledi. not in nasıl çalıştığını bilmiyorum.
        print("Lütfen seçeneklerden birini seçtiğinizden emin olunuz.")
        continue

    x = float(input("İşlem yapacağınız ilk sayıyı seçiniz: "))
    y = float(input("İşlem yapacağınız ikinci sayıyı seçiniz: "))

    if n == 1:
        print("Seçtiğiniz işlem: Toplama")
        print(f"Sonuç: {x + y}")
    elif n == 2:
        print("Seçtiğiniz işlem: Çıkarma")
        print(f"Sonuç: {x - y}")
    elif n == 3:
        print("Seçtiğiniz işlem: Çarpma")
        print(f"Sonuç: {x * y}")
    elif n == 4:
        print("Seçtiğiniz işlem: Bölme")
        if y == 0:
            print("Bir sayı sıfıra bölünemez. Tanımsız.")
        else:
            print(f"Sonuç: {x / y}")
    elif n == 5:
        print("Seçtiğiniz işlem: Üssü Alma")
        print(f"Sonuç: {x ** y}")
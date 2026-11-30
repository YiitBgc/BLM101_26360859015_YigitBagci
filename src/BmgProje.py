# BLM101 Dönem Projesi - 4-Bit Full Adder Simülatörü

print("--- 4-Bit Full Adder Simulatoru ---")

# 1. sayiyi alma ve kontrol etme
while True:
    sayi1 = input("1. sayiyi girin (4 bit): ")
    gecerli = True

    if len(sayi1) != 4:
        gecerli = False
    else:
        for bit in sayi1:
            if bit != '0' and bit != '1':
                gecerli = False
                break

    if gecerli:
        break
    print("Hatali giris! Sadece 0 ve 1 iceren 4 haneli sayi giriniz.")

# 2. sayiyi alma ve kontrol etme
while True:
    sayi2 = input("2. sayiyi girin: ")
    gecerli = True

    if len(sayi2) != 4:
        gecerli = False
    else:
        for bit in sayi2:
            if bit != '0' and bit != '1':
                gecerli = False
                break

    if gecerli:
        break
    print("Hatali giris! Sadece 0 ve 1 iceren 4 haneli sayi giriniz.")

elde = 0
sonuc = []

print("\nAdim adim toplama:")
for i in range(3, -1, -1):
    a = int(sayi1[i])
    b = int(sayi2[i])
    cin = elde

    # 1. half adder 
    if a != b:
        t1 = 1
    else:
        t1 = 0

    if a == 1 and b == 1:
        e1 = 1
    else:
        e1 = 0

    # 2. half adder 
    if t1 != cin:
        toplam = 1
    else:
        toplam = 0

    if t1 == 1 and cin == 1:
        e2 = 1
    else:
        e2 = 0

    # OR kapısı
    if e1 == 1 or e2 == 1:
        yeniElde = 1
    else:
        yeniElde = 0

    print(f"Bit {3 - i}: A={a}, B={b}, Cin={cin} -> Toplam={toplam}, Cout={yeniElde}")

    sonuc.append(str(toplam))
    elde = yeniElde

sonuc.reverse()
sonucStr = "".join(sonuc)

print("\n--- Sonuc ---")
print(f"Sayi 1 : {sayi1}")
print(f"Sayi 2 : {sayi2}")
print(f"Toplam : {sonucStr} (Elde: {elde})")

if elde == 1:
    print(f"Tasma var! 5-bit sonuc: 1{sonucStr}")
else:
    print("Tasma yok.")
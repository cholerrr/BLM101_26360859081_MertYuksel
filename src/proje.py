def satranc_tahtasi(genislik, yukseklik, renk1, renk2, kare_boyutu):
    # Bu fonksiyon her (x, y) pikselinin kare indeksini tam sayı bölmesiyle bulur
    # ve (kare_x + kare_y) % 2 koşuluna göre iki renk arasında seçim yapar.
    matris = []
    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            if (x // kare_boyutu + y // kare_boyutu) % 2 == 0:
                satir.append(renk1)
            else:
                satir.append(renk2)
        matris.append(satir)
    return matris


def bayrak_deseni(genislik, yukseklik, renkler):
    # Bu fonksiyon görseli renk sayısına göre eşit yatay şeritlere böler ve
    # her pikseli ait olduğu şeridin RGB rengiyle boyar.
    serit_sayisi = len(renkler)
    matris = []
    for y in range(yukseklik):
        indeks = min((y * serit_sayisi) // yukseklik, serit_sayisi - 1)
        matris.append([renkler[indeks]] * genislik)
    return matris


def gradyan_deseni(genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon soldan sağa 0.0-1.0 arası oran (t) hesaplar ve
    # iki rengin R, G, B kanallarını ayrı ayrı doğrusal olarak karıştırır.
    r1, g1, b1 = renk1
    r2, g2, b2 = renk2
    satir = []
    for x in range(genislik):
        t = x / (genislik - 1) if genislik > 1 else 0.0
        r = round(r1 + (r2 - r1) * t)
        g = round(g1 + (g2 - g1) * t)
        b = round(b1 + (b2 - b1) * t)
        satir.append((r, g, b))
    return [satir for _ in range(yukseklik)]


def ppm_yaz(dosya_adi, pikseller, genislik, yukseklik):
    # Bu fonksiyon P3 başlık satırlarını (P3, genişlik yükseklik, 255) yazar
    # ve ardından her pikselin R G B değerlerini satır satır dosyaya kaydeder.
    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        dosya.write(f"P3\n{genislik} {yukseklik}\n255\n")
        for satir in pikseller:
            dosya.write("  ".join(f"{r} {g} {b}" for r, g, b in satir) + "\n")


def renkler_gecerli_mi(renk_listesi):
    # Bu fonksiyon girilen tüm RGB tuple değerlerinin 3 elemanlı ve 0-255 aralığında olduğunu doğrular.
    return all(len(r) == 3 and all(0 <= c <= 255 for c in r) for r in renk_listesi)


if __name__ == "__main__":
    print("PPM Formatında Görsel Üretici")
    print("1 - Satranç Tahtası Deseni")
    print("2 - Renkli Bayrak / Çizgili Desen")
    print("3 - İki Renk Arası Gradyan Desen")

    try:
        secim = input("Seçiminiz (1-3): ").strip()
        if secim not in ("1", "2", "3"):
            print("Hata: Lütfen 1-3 arasında bir seçim giriniz.")
        else:
            genislik = int(input("Görsel genişliği (piksel): "))
            yukseklik = int(input("Görsel yüksekliği (piksel): "))

            if genislik <= 0 or yukseklik <= 0:
                print("Hata: Lütfen 0'dan büyük genişlik ve yükseklik değerleri giriniz.")
            elif secim == "1":
                renk1 = tuple(map(int, input("1. Kare Rengi (R G B, 0-255): ").replace(",", " ").split()))
                renk2 = tuple(map(int, input("2. Kare Rengi (R G B, 0-255): ").replace(",", " ").split()))
                kare_boyutu = int(input("Kare boyutu (piksel): "))
                if not renkler_gecerli_mi([renk1, renk2]) or kare_boyutu <= 0:
                    print("Hata: Lütfen 0-255 arası 3 tam sayı renk ve 0'dan büyük kare boyutu giriniz.")
                else:
                    pikseller = satranc_tahtasi(genislik, yukseklik, renk1, renk2, kare_boyutu)
                    ppm_yaz("satranc_tahtasi.ppm", pikseller, genislik, yukseklik)
                    print(f"Başarılı! 'satranc_tahtasi.ppm' ({genislik}x{yukseklik}) oluşturuldu.")

            elif secim == "2":
                serit_sayisi = int(input("Şerit (renk) sayısı: "))
                if serit_sayisi <= 0 or serit_sayisi > yukseklik:
                    print("Hata: Lütfen 0'dan büyük ve yükseklikten fazla olmayan bir şerit sayısı giriniz.")
                else:
                    renkler = [
                        tuple(map(int, input(f"{i + 1}. Şerit Rengi (R G B, 0-255): ").replace(",", " ").split()))
                        for i in range(serit_sayisi)
                    ]
                    if not renkler_gecerli_mi(renkler):
                        print("Hata: Lütfen tüm renkler için 0-255 aralığında 3 tam sayı giriniz.")
                    else:
                        pikseller = bayrak_deseni(genislik, yukseklik, renkler)
                        ppm_yaz("bayrak_deseni.ppm", pikseller, genislik, yukseklik)
                        print(f"Başarılı! 'bayrak_deseni.ppm' ({genislik}x{yukseklik}) oluşturuldu.")

            else:
                renk1 = tuple(map(int, input("Başlangıç Rengi (R G B, 0-255): ").replace(",", " ").split()))
                renk2 = tuple(map(int, input("Bitiş Rengi (R G B, 0-255): ").replace(",", " ").split()))
                if not renkler_gecerli_mi([renk1, renk2]):
                    print("Hata: Lütfen renkler için 0-255 aralığında 3 tam sayı giriniz.")
                else:
                    pikseller = gradyan_deseni(genislik, yukseklik, renk1, renk2)
                    ppm_yaz("gradyan_deseni.ppm", pikseller, genislik, yukseklik)
                    print(f"Başarılı! 'gradyan_deseni.ppm' ({genislik}x{yukseklik}) oluşturuldu.")

    except ValueError:
        print("Hata: Lütfen geçerli bir tam sayı giriniz.")

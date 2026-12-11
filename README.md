# BLM101 - Python ile PPM Formatında Görsel Üretici

## Öğrenci Bilgileri

- Ad: Mert
- Soyad: Yüksel
- Öğrenci Numarası: 26360859081

## Proje Konusu

Görsel Veri Temsili ve Piksel Sanatı (RGB & Bitmap) - Python ile PPM Formatında Görsel Üretici (Pixel Art Generator)

## Proje Ne Yapar

Bu program, harici bir görsel kütüphanesi kullanmadan yalnızca Python'ın dosya yazma özelliğiyle P3 formatında renkli .ppm görselleri oluşturur. Çalıştırıldığında kullanıcıdan desen seçimini, görselin genişlik ve yükseklik değerlerini ve 0-255 aralığındaki RGB renk kodlarını ister. Seçime göre aşağıdaki üç desenden birini üretir:

- Satranç tahtası deseni (satranc_tahtasi.ppm)
- Renkli bayrak / yatay çizgili desen (bayrak_deseni.ppm)
- İki renk arası gradyan / geçiş deseni (gradyan_deseni.ppm)

Oluşturulan .ppm dosyaları metin tabanlıdır ve standart resim görüntüleyicilerle açıldığında belirlenen desen renkli bir görsel olarak görünür.

## Kurulum ve Çalıştırma

Program için ek bir kütüphane gerekmez, Python 3.8 veya üzeri yeterlidir. Çalıştırmak için proje ana dizininde terminali açıp aşağıdaki komutu yazmanız yeterlidir:

```bash
python src/proje.py
```

Program çalıştırıldığında sizden desen seçimini, görsel boyutlarını ve RGB değerlerini ister. İşlem bittiğinde seçilen desene göre satranc_tahtasi.ppm, bayrak_deseni.ppm veya gradyan_deseni.ppm dosyası komutu çalıştırdığınız klasörde oluşturulur.

## Proje ve Algoritma Açıklaması

Kodun tamamı src/proje.py dosyasında yer alır. Renkler kullanıcıdan tuple(map(int, ...)) ile (R, G, B) demeti olarak alınır ve program aşağıdaki fonksiyonlardan oluşur:

- renkler_gecerli_mi(renk_listesi): Girilen tüm RGB tuple değerlerinin 3 elemanlı ve 0-255 aralığında olduğunu doğrular.
- satranc_tahtasi(genislik, yukseklik, renk1, renk2, kare_boyutu): Her pikselin hangi kareye düştüğünü x // kare_boyutu ve y // kare_boyutu işlemleriyle bulur. Bu iki değerin toplamının 2'ye bölümünden kalan 0 ise birinci rengi, 1 ise ikinci rengi atar.
- bayrak_deseni(genislik, yukseklik, renkler): Görselin yüksekliğini girilen renk sayısına göre eşit yatay şeritlere böler. Her satır için (y * serit_sayisi) // yukseklik hesabıyla ilgili şeridin rengini belirler.
- gradyan_deseni(genislik, yukseklik, renk1, renk2): Soldan sağa doğru 0.0 ile 1.0 arasında değişen bir t oranı hesaplar. Kırmızı, yeşil ve mavi kanallarını ayrı ayrı r1 + (r2 - r1) * t formülüyle karıştırarak yumuşak geçiş oluşturur.
- ppm_yaz(dosya_adi, pikseller, genislik, yukseklik): Dosyanın başına P3 format belirtecini, genişlik-yükseklik bilgisini ve maksimum renk değeri olan 255 sayısını yazar. Ardından matristeki her pikselin R G B değerlerini satır satır dosyaya kaydeder.

## Dosya Yapısı

- src/proje.py: Python kaynak kodu
- sunum.pdf: Konu anlatım sunumu
- README.md: Proje dokümantasyonu

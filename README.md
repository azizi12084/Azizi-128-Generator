# Azizi-128 Generator

## Amaç
Bu proje, 256-bitlik bir seed değerinden başlayarak, deterministik fakat dışarıdan bakıldığında rastgele görünen bir bit dizisi üreten bir anahtar üretim algoritmasıdır (pseudo-random generator).

Algoritma kriptografideki Kerckhoffs prensibine uygundur: algoritma açıktır, sadece seed gizlidir.

---

## Girdi ve Başlatma

Girdi olarak 256-bitlik bir seed alınır. Seed iki parçaya ayrılır:

- İlk 128 bit: key
- Son 128 bit: nonce

Dahili durum şu şekilde başlatılır:

state[i] = key[i] XOR nonce[i]


Bu sayede başlangıç durumu seed'e bağlıdır.

---

## Algoritmanın Çalışması

Her iterasyonda algoritma:

1. Durumun belirli üç konumunu alır (0, 5, 10).
2. Bu değerleri doğrusal olmayan bir S-Box'tan geçirir.
3. XOR işlemleri ile bir çıktı baytı üretir.
4. Yeni bir durum değeri hesaplar ve durumu sola kaydırarak günceller.

Bu işlem her tekrarlandığında bir bayt pseudo-random çıktı üretir.

---

## İstatistiksel Test

Algoritmanın ürettiği 1.000.000 bit üzerinde basit bir monobit testi uygulanmıştır:

- 0 sayısı ≈ 1 sayısı olacak şekilde dengeli bir dağılım gözlemlenmiştir.
- Bu da algoritmanın belirgin bir bias içermediğini göstermektedir.

---

## Dosyalar

- azizi128_generator.py : Generator implementasyonu
- test_statistics.py : İstatistiksel test
- pseudocode.txt : Algoritmanın sözde kodu
- stats.txt : Test çıktıları (isteğe bağlı)



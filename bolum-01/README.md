# Bölüm 1 — Yapay Zeka Nasıl Düşünür?

Bu klasör, bölümdeki **Halüsinasyon Kalkanı** için kısa bir kopya kağıdıdır.

## Halüsinasyon nedir?
Modelin gerçekte var olmayan bir bilgiyi, kaynağı veya ayrıntıyı doğruymuş gibi üretmesi. Riski azaltmak mümkündür, tamamen ortadan kaldırmak mümkün değildir; kritik bilgiyi her zaman doğrulayın.

Yazılımda en sık görülen biçimler:
- Var olmayan bir fonksiyon, parametre veya komut önermesi
- Var olmayan ya da yanlış yazılmış paket adı
- Kütüphanenin eski sürümüne ait kullanımı güncelmiş gibi sunması
- Görmediği kodu varsayarak hata nedeni uydurması
- Var olmayan bir belge sayfasına atıf yapması

> Önerilen paketi kurmadan önce npm/PyPI gibi kayıtta arayın; yayıncıyı, indirme sayısını ve son güncelleme tarihini inceleyin.

## Altı strateji
1. Modele "bilmiyorum" demesi için izin verin.
2. Uzun belgelerde önce birebir alıntı çıkarttırın.
3. Her iddiayı alıntıyla destekletin.
4. Birden fazla çıktı üretip karşılaştırın.
5. Yanıtı yinelemeli olarak iyileştirin.
6. Bilgi kaynağını verdiğiniz belgelerle sınırlayın.

## Zayıf istem / güçlü istem
**Zayıf:** "Python'da bir PDF dosyasından tabloyu çıkaran en iyi kütüphane hangisi ve nasıl kullanılır?"

**Güçlü:** "Python'da PDF'ten tablo çıkarmak için yaygın kullanılan üç seçeneği karşılaştır. Her biri için ne zaman uygun olduğunu yaz. Bir kütüphanenin güncel sürüm veya özelliğinden emin değilsen bunu açıkça belirt ve resmî belgeye bakmamı söyle."

## Üç adımlı doğrulama kalkanı
```mermaid
flowchart TD
  A[1. Kütüphane adı + sürümü prompt içinde yazılır] --> B[2. Önce mevcut dosyaları analiz ettir]
  B --> C[3. Adım adım öz-denetim: sözdizimi, güvenlik, kenar durumlar]
  C --> D[Doğrulanmış kod]
```

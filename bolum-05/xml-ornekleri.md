# XML etiketli istem örnekleri

## Uzun belgelerle soru sormak
```xml
<belgeler>
  <belge index="1">
    <kaynak>toplanti-notu.txt</kaynak>
    <icerik>
      [uzun metin buraya]
    </icerik>
  </belge>
  <belge index="2">
    <kaynak>karar-listesi.txt</kaynak>
    <icerik>[ikinci metin]</icerik>
  </belge>
</belgeler>

<gorev>
  Her belgeden kararları çıkar ve sorumluları
  yaz. Belgede olmayan bilgiyi ekleme.
</gorev>

Sonucu <answer> etiketleri içinde ver.
```

## Sınıflandırma: geri bildirim etiketleme
```xml
<ornekler>
  <ornek>
    <yorum>Silme düğmesi çalışmıyor</yorum>
    <etiket>hata</etiket>
  </ornek>
  <ornek>
    <yorum>Karanlık mod olsa iyi olur</yorum>
    <etiket>istek</etiket>
  </ornek>
  <ornek>
    <yorum>Veriler cihazlar arası senkron olur mu?</yorum>
    <etiket>soru</etiket>
  </ornek>
</ornekler>

Yorum: "Sayaç bazen donuyor, yenileyince düzeliyor"
Etiketi ve tek cümlelik gerekçeyi ver.
```

## Tekrar kullanılabilir istem iskeleti
```xml
<rol>Kim, kime anlatıyor, hangi tonda</rol>

<baglam>Proje ve hedef; neden önemli</baglam>

<girdi>
  [belge, kod veya hata mesajı]
</girdi>

<ornekler>
  <ornek>girdi → beklenen çıktı</ornek>
</ornekler>

<gorev>Ne yapılacak; belirsizse ne yapılacak</gorev>

<bicim>Liste mi, tablo mu, answer etiketi mi</bicim>
```

## Claude uygulamasında kalıcı talimat (OdakAsistanı)
```
Bu proje bir tek dosyalık web uygulaması olan
OdakAsistanı’dır (HTML + CSS + JS, harici bağımlılık
yok).

Kurallar:
- Cevapları Türkçe ver, kodu İngilizce adlandır.
- Önce kısa bir plan yaz, sonra kod ver.
- Yalnızca istenen kısmı değiştir; dosyanın
  tamamını yeniden yazma.
- Emin olmadığın bir tarayıcı özelliği varsa belirt.
```

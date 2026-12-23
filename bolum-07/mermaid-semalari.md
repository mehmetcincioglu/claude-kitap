# Mermaid şemaları

## Akış şeması
```mermaid
flowchart TD
  A[Kullanıcı] --> B[index.html]
  B --> C[Görev ekle]
  B --> D[Sayaç]
  C --> E[(localStorage)]
  D --> E
```

## Sekans şeması: kullanıcı bir görev ekliyor
```mermaid
sequenceDiagram
  participant K as Kullanıcı
  participant U as Arayüz
  participant D as localStorage
  K->>U: Görev adını yazar, Ekle’ye basar
  U->>U: Girdiyi doğrular
  U->>D: Görev listesini kaydet
  D-->>U: Tamam
  U-->>K: Listeyi yeniden çizer
```

## Durum şeması: sayaç
```mermaid
stateDiagram-v2
  [*] --> Bekliyor
  Bekliyor --> Odak: Başlat
  Odak --> Mola: Süre doldu
  Mola --> Bekliyor: Süre doldu
  Odak --> Bekliyor: Sıfırla
```

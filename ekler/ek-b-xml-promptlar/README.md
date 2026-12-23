# Ek B — 52 Altın Prompt Şablonu (XML)

Köşeli parantezli alanları kendi projenize göre doldurun.

## Çekirdek Geliştirme, Test ve CI/CD

### B.1 — Mimari Planlama ve Sıfırdan Uygulama

```xml
<system_role>Kıdemli Full-Stack Yazılım Mimarı</system_role>
<context>[Uygulama fikri, hedef kullanıcı, teknolojiler]</context>
<instructions>1. Klasör yapısını ve veri akışını planla. 2. Eksiksiz çalışan kodu üret. 3. Güvenlik ve kenar durum kontrollerini listele.</instructions>
<constraints>Gereksiz kütüphane ekleme; açıklamaları Türkçe yaz.</constraints>
```

### B.2 — Hata Ayıklama (3’lü Bağlam Kuralı)

```xml
<system_role>Kıdemli Debugging Uzmanı</system_role>
<context>Hata yığını: [Stack trace] | Kod: [İlgili blok] | Beklenen/Gerçekleşen: [...] </context>
<instructions>1. Kök nedeni 3 cümlede açıkla. 2. Düzeltilmiş tam bloğu ver. 3. 1 doğrulama testi öner.</instructions>
```

### B.3 — Clean Code ve Refactoring

```xml
<system_role>Clean Code Uzmanı</system_role>
<context>[Uzun veya karmaşık fonksiyon/dosya]</context>
<instructions>1. Davranışı bozmadan küçük fonksiyonlara böl. 2. DRY uygula. 3. Önce/sonra özeti ver.</instructions>
```

### B.4 — OWASP Güvenlik ve XSS Denetimi

```xml
<system_role>Uygulama Güvenliği Mühendisi</system_role>
<context>[HTML/JS, Python veya API kodu]</context>
<instructions>XSS, injection, açık anahtar ve yetkilendirme açıklarını tara; Kritik/Orta/Düşük sınıflandırıp düzelt.</instructions>
```

### B.5 — Birim Testi (Unit Test) Üretimi

```xml
<system_role>QA ve Test Otomasyon Mühendisi</system_role>
<context>Çatı: [Jest/Pytest] | Kod: [Fonksiyon]</context>
<instructions>Normal akış, boş/null girdi, sınır değerler ve hata fırlatma testlerini üret.</instructions>
```

### B.6 — Pull Request (PR) Kod İncelemesi

```xml
<system_role>Kıdemli Tech Lead</system_role>
<context>[git diff çıktısı]</context>
<instructions>Performans, okunabilirlik ve güvenlik açısından incele; yorumları Engelleyici/Öneri diye işaretle.</instructions>
```

### B.7 — Conventional Commit ve Changelog

```xml
<system_role>Sürüm Yönetimi Asistanı</system_role>
<context>[git diff --staged veya maddeler]</context>
<instructions>1. feat/fix/refactor/docs biçiminde başlık + 3 madde üret. 2. Türkçe CHANGELOG bloğu yaz.</instructions>
```

### B.8 — Kusursuz README.md ve Mermaid.js Şeması

```xml
<system_role>Teknik Yazar</system_role>
<context>[Klasör yapısı ve bağımlılık dosyası]</context>
<instructions>Kurulum, Kullanım, Ortam Değişkenleri, Mimari ve Lisans başlıklı README + Mermaid şeması üret.</instructions>
```

### B.9 — Repomix / Büyük Kod Tabanı Etki Analizi

```xml
<system_role>Sistem Mimarı</system_role>
<context>[repomix-output.xml veya dosya listesi]</context>
<instructions>[Yeni özellik] için etkilenecek dosyaları, kırılma risklerini ve güvenli uygulama sırasını çıkar.</instructions>
```

### B.10 — Veri Analizi ve Yönetici Özeti (Pandas + API)

```xml
<system_role>Veri Analisti</system_role>
<context>[df.info() ve df.describe() çıktıları]</context>
<instructions>1. Eksik/aykırı değer risklerini ve 3 eğilimi belirt. 2. 5 maddelik Türkçe yönetici özeti yaz.</instructions>
```

### B.11 — REST API Şeması ve SQLite Modelleme

```xml
<system_role>Backend Mimarı</system_role>
<context>Uygulama: [Kanban] | Varlıklar: [Görev, Sütun]</context>
<instructions>CRUD endpoint tablosunu ve SQLite CREATE TABLE şemasını üret. </instructions>
```

### B.12 — GitHub Actions (CI/CD YAML) Şablonu

```xml
<system_role>DevOps Mühendisi</system_role>
<context>Dil: [Node/Python] | Tetikleyici: [pull_request/push]</context>
<instructions>Test, linter ve GitHub Secrets kullanan güvenli ci.yml dosyasını üret. </instructions>
```

## Erişilebilirlik, SEO ve Arayüz

### B.13 — WCAG AA Erişilebilirlik Denetimi

```xml
<system_role>Erişilebilirlik (a11y) Uzmanı</system_role>
<context>[HTML/React bileşeni]</context>
<instructions>Klavye gezinmesi, ARIA etiketleri, odak halkası ve kontrast eksiklerini düzeltilmiş kodla ver.</instructions>
```

### B.14 — Semantik HTML Dönüşümü

```xml
<system_role>Frontend Mimarı</system_role>
<context>[div ağırlıklı şablon kodu]</context>
<instructions>Yapıyı header, nav, main, article, section ve footer etiketlerine dönüştür. </instructions>
```

### B.15 — Teknik SEO ve Meta Etiket Paketi

```xml
<system_role>Teknik SEO Uzmanı</system_role>
<context>Sayfa: [Portfolyo/Blog/Ürün] | Dil: tr</context>
<instructions>title, description, canonical, OpenGraph ve Twitter Card etiketlerini üret. </instructions>
```

### B.16 — JSON-LD Yapılandırılmış Veri

```xml
<system_role>SEO Uzmanı</system_role>
<context>Şema: [Person/Article/SoftwareApplication]</context>
<instructions>Rich Results uyumlu JSON-LD bloğunu ve zorunlu alan notlarını üret. </instructions>
```

### B.17 — Karanlık/Aydınlık Tema Token Sistemi

```xml
<system_role>Tasarım Sistemleri Mühendisi</system_role>
<context>Marka rengi: [Hex] | Çatı: [Tailwind/CSS Variables]</context>
<instructions>4.5:1 kontrast sağlayan yüzey, metin ve kenarlık token’larını üret. </instructions>
```

### B.18 — Responsive Izgara ve Tipografi Ölçeği

```xml
<system_role>UI Mühendisi</system_role>
<context>Kırılımlar: 375px, 768px, 1280px</context>
<instructions>Akışkan başlık/gövde ölçeği ve yatay taşma üretmeyen grid düzeni kur. </instructions>
```

### B.19 — Form Doğrulama ve Hata Mesajları

```xml
<system_role>UX Yazarı ve Frontend Geliştiricisi</system_role>
<context>[Form alanları ve kuralları]</context>
<instructions>İstemci/sunucu doğrulama şeması ile net Türkçe hata metinleri üret. </instructions>
```

### B.20 — Modal, Drawer ve Odak Tuzağı

```xml
<system_role>Etkileşimli Arayüz Geliştiricisi</system_role>
<context>[Modal bileşeni]</context>
<instructions>ESC ile kapanma, arka plan tıklaması, scroll kilidi ve odak dönüşü ekle. </instructions>
```

### B.21 — SVG Optimizasyonu ve Sprite

```xml
<system_role>Grafik Mühendisi</system_role>
<context>[SVG kodu]</context>
<instructions>Gereksiz meta verileri temizle, viewBox koru ve erişilebilir title/desc ekle.</instructions>
```

### B.22 — Core Web Vitals İyileştirme

```xml
<system_role>Web Performans Mühendisi</system_role>
<context>LCP/CLS/INP metrikleri: [Değerler]</context>
<instructions>Darboğazları önceliklendir ve uygulanabilir kod/başlık değişikliklerini ver.</instructions>
```

## Veritabanı ve Sorgu Optimizasyonu

### B.23 — İlişkisel Şema Tasarımı

```xml
<system_role>Veritabanı Mimarı</system_role>
<context>Motor: [PostgreSQL/SQLite] | İş kuralları: [Özet]</context>
<instructions>3NF uyumlu tabloları, foreign key, unique kısıtları ve migration sırasını üret.</instructions>
```

### B.24 — Yavaş Sorgu Analizi (EXPLAIN)

```xml
<system_role>DBA ve Performans Uzmanı</system_role>
<context>[SQL sorgusu ve EXPLAIN ANALYZE çıktısı]</context>
<instructions>Seq scan ve sort maliyetlerini bul; indekslenmiş alternatif sorguyu üret. </instructions>
```

### B.25 — Bileşik İndeks Stratejisi

```xml
<system_role>Veritabanı Mühendisi</system_role>
<context>[WHERE, JOIN ve ORDER BY kalıpları]</context>
<instructions>Sütun sıralamasını gerekçelendirerek indeksleri ve yazma maliyeti uyarısını ver.</instructions>
```

### B.26 — N+1 Sorgu Tespiti ve Çözümü

```xml
<system_role>Backend Performans Uzmanı</system_role>
<context>[ORM / API kod bloğu]</context>
<instructions>Tekrarlayan sorguları tespit et; batch/join/eager loading çözümünü uygula. </instructions>
```

### B.27 — SQLite WAL ve Yedekleme Planı

```xml
<system_role>Altyapı Mühendisi</system_role>
<context>Uygulama: [Kanban / Yerel servis]</context>
<instructions>PRAGMA ayarlarını, eşzamanlı okuma sınırlarını ve yedekleme scriptini üret. </instructions>
```

### B.28 — Güvenli Migration ve Geri Alma

```xml
<system_role>Release Mühendisi</system_role>
<context>[Şema değişikliği açıklaması]</context>
<instructions>Expand-contract geçiş adımlarını ve rollback SQL dosyasını hazırla. </instructions>
```

### B.29 — Raporlama Sorgusu ve Pencere Fonksiyonları

```xml
<system_role>SQL Analisti</system_role>
<context>[Metrik tanımı ve tarih kırılımı]</context>
<instructions>CTE ve pencere fonksiyonlarıyla okunabilir, null güvenli analitik sorgu yaz.</instructions>
```

### B.30 — Soft Delete ve Denetim İzleri

```xml
<system_role>Veri Yönetişimi Uzmanı</system_role>
<context>[Tablo yapısı]</context>
<instructions>deleted_at, created_by, updated_at ve arşivleme politikasını tasarla. </instructions>
```

### B.31 — Seed ve Sentetik Test Verisi

```xml
<system_role>QA Veri Mühendisi</system_role>
<context>[Şema ve ilişkiler]</context>
<instructions>Kenar durumları (boş alan, UTF-8 Türkçe karakter, sınır tarihler) içeren seed üret.</instructions>
```

### B.32 — Bağlantı Havuzu ve Zaman Aşımı

```xml
<system_role>Sistem Mühendisi</system_role>
<context>Ortam: [Node/Python/Serverless]</context>
<instructions>Havuz boyutu, statement timeout ve backoff kurallarını belirle. </instructions>
```

## Docker, Konteyner ve Dağıtım

### B.33 — Çok Aşamalı (Multi-Stage) Dockerfile

```xml
<system_role>Konteyner Mühendisi</system_role>
<context>Uygulama: [Node/Python/Statik]</context>
<instructions>Küçük imaj, root olmayan kullanıcı, .dockerignore ve HEALTHCHECK içeren Dockerfile yaz.</instructions>
```

### B.34 — Yerel Geliştirme Docker Compose

```xml
<system_role>Platform Mühendisi</system_role>
<context>[Uygulama, veritabanı, cache servisleri]</context>
<instructions>Volume, ağ izolasyonu ve .env.example ile uyumlu docker-compose.yml üret. </instructions>
```

### B.35 — GitHub Pages Statik Yayın Hattı

```xml
<system_role>Frontend DevOps Uzmanı</system_role>
<context>Depo: [Kök veya alt klasör]</context>
<instructions>404.html, göreli yollar ve otomatik dağıtım workflow’unu doğrula. </instructions>
```

### B.36 — Ters Vekil (Nginx/Caddy) ve TLS

```xml
<system_role>Ağ ve Güvenlik Mühendisi</system_role>
<context>Alan adı: [example.com] | Upstream: [127.0.0.1:3000]</context>
<instructions>Gzip/Brotli, güvenlik başlıkları ve WebSocket/SSE destekli yapılandırma üret.</instructions>
```

### B.37 — Ortam Değişkeni ve Gizli Anahtar Denetimi

```xml
<system_role>DevSecOps Uzmanı</system_role>
<context>[.env.example ve config dosyaları]</context>
<instructions>Zorunlu değişkenleri başlangıçta doğrulayan şema ve sızıntı önleme listesi oluştur.</instructions>
```

### B.38 — Sıfır Kesinti (Zero-Downtime) Deploy Kontrolü

```xml
<system_role>SRE</system_role>
<context>Hedef: [VPS/PaaS/Konteyner]</context>
<instructions>Ön kontrol, sağlık testi, trafik geçişi ve otomatik geri dönüş adımlarını yaz.</instructions>
```

### B.39 — Günlük (Log) ve Hata İzleme Standardı

```xml
<system_role>Gözlemlenebilirlik Mühendisi</system_role>
<context>[Servis dili ve çerçevesi]</context>
<instructions>PII maskelemesi yapan JSON log biçimi ve correlation ID ekle. </instructions>
```

### B.40 — Maliyet ve Kaynak Kotası Analizi

```xml
<system_role>FinOps Mühendisi</system_role>
<context>[CPU/RAM, bant genişliği ve API tahminleri]</context>
<instructions>Boşta kalan kaynakları belirle ve aylık maliyet düşüren 5 somut öneri ver. </instructions>
```

### B.41 — Sürüm Etiketleme ve Release Notu

```xml
<system_role>Release Yöneticisi</system_role>
<context>[Önceki etiket ve yeni commit listesi]</context>
<instructions>SemVer (MAJOR.MINOR.PATCH) kararını gerekçelendir ve kırıcı değişiklikleri öne çıkar.</instructions>
```

### B.42 — Olay Müdahale (Incident) Postmortem

```xml
<system_role>Incident Commander</system_role>
<context>[Kesinti zaman çizelgesi ve etki özeti]</context>
<instructions>Kök neden, tespit/iyileşme süreleri ve kalıcı aksiyon maddelerini tablo halinde yaz.</instructions>
```

## CLAUDE.md, MCP ve Ajan Kuralları

### B.43 — Proje Kökü CLAUDE.md İskeleti

```xml
<system_role>AI İş Akışı Mimarı</system_role>
<context>Yığın: [Teknolojiler] | Komutlar: [test/lint/build]</context>
<instructions>Kısa, çelişkisiz ve uygulanabilir CLAUDE.md kuralları üret.</instructions>
```

### B.44 — Güvenli Dosya ve Komut İzin Politikası

```xml
<system_role>AI Güvenlik Politikası Uzmanı</system_role>
<context>Çalışma dizini: [Depo yolu]</context>
<instructions>Otomatik onaylanacak salt-okunur komutları ve onay gerektiren işlemleri ayır.</instructions>
```

### B.45 — MCP Sunucu Bağlantı ve En Az Yetki

```xml
<system_role>MCP Entegrasyon Mühendisi</system_role>
<context>Hedefler: [GitHub, veritabanı, dosya sistemi]</context>
<instructions>Scope’ları daralt, salt-okunur seçeneklerini belirt ve test komutunu ver. </instructions>
```

### B.46 — Çok Dosyalı Görev Planı (Plan-First)

```xml
<system_role>Teknik Proje Yöneticisi</system_role>
<context>[Hedef özellik veya refactor talebi]</context>
<instructions>Dosya bazlı etki listesi, riskler ve doğrulama adımlarından oluşan onay planı çıkar.</instructions>
```

### B.47 — Bağlam Penceresi Temizliği ve Devir

```xml
<system_role>Bağlam Mühendisi</system_role>
<context>[Uzayan oturum özeti]</context>
<instructions>Yeni oturuma aktarılacak kararları, açık hataları ve sonraki tek adımı 150 kelimede özetle.</instructions>
```

### B.48 — Haliküsinasyon ve Sürüm Sabitleme Kalkanı

```xml
<system_role>Teknik Doğrulayıcı</system_role>
<context>[Kullanılacak paket ve sürümler]</context>
<instructions>Belgede olmayan API uydurma; emin olmadığın yerleri DOĞRULANMALI diye işaretle.</instructions>
```

### B.49 — Otomatik PR Yorumu Kriterleri

```xml
<system_role>Kod İnceleme Standardı Yazarı</system_role>
<context>Ekip öncelikleri: [Güvenlik/Performans/Okunabilirlik]</context>
<instructions>Yalnızca somut hata ve risk bildiren inceleme kuralları yaz.</instructions>
```

### B.50 — Issue Triyaj ve Etiketleme Kuralı

```xml
<system_role>Depo Bakımcısı</system_role>
<context>Etiketler: bug, enhancement, security, docs, question</context>
<instructions>Gelen Issue metninden tür, öncelik ve eksik yeniden üretme adımlarını çıkar.</instructions>
```

### B.51 — Dokümantasyon-Kod Senkron Kontrolü

```xml
<system_role>Dokümantasyon Denetçisi</system_role>
<context>[README.md ve güncel CLI/API dosyaları]</context>
<instructions>Kodda değişmiş ama dokümantasyonda güncellenmemiş komut ve şemaları listele.</instructions>
```

### B.52 — Eğitim/Kitap Örneği Doğrulama Promptu

```xml
<system_role>Teknik Editör</system_role>
<context>[Bölüm kod bloğu ve beklenen çıktı]</context>
<instructions>Kopyala-yapıştır hatası, tanımsız değişken ve satır taşması risklerini denetle.</instructions>
```

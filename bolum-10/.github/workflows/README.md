# Bölüm 10 iş akışları

Bu klasördeki dosyalar Bölüm 10'daki örnek GitHub Actions iş akışlarıdır:

- `merhaba.yml`: Bir PR açıldığında ya da güncellendiğinde basit bir kontrol çalıştırır.
- `otomatik-inceleme.yml`: Açılan PR'ı Claude'a inceletir.
- `issue-triyaji.yml`: Yeni açılan issue'ları Claude ile sınıflandırır.
- `claude-yardimcisi.yml`: Issue ve PR yorumlarında `@claude` yazıldığında Claude'u çalıştırır.

Bu dosyalar burada dururken çalışmaz. Kendi deponuzun kök dizinindeki `.github/workflows/` klasörüne kopyalayın. `merhaba.yml` dışındakiler için depo ayarlarında `ANTHROPIC_API_KEY` adlı bir gizli anahtar (secret) tanımlamanız gerekir.

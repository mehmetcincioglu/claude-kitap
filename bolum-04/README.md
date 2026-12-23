# Bölüm 4 — Git İş Akışları

- `.gitignore` — örnek dışlama listesi (kendi projenize göre uyarlayın)
- `.env.example` — depoya girebilen, değeri olmayan örnek
- `PULL_REQUEST_TEMPLATE.md` — Pull Request şablonu

Gerçek anahtarı yalnızca `.env` dosyasına yazın; `.env` depoya **girmez**. Zaten takip edilen bir dosya `.gitignore`'dan etkilenmez: `git rm --cached dosya` ile takipten çıkarın (eski commit'lerdeki kopyası silinmez).

Commit mesajıyla issue bağlama örneği:
```
feat: günlük hedef ekle

Günlük hedef girişi ve ilerleme eklendi.

Closes #12
```

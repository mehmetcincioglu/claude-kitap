# Claude AI ve GitHub Başucu Rehberi — Kaynak Kodlar

Bu depo, kitaptaki QR kodlarının gösterdiği örnek dosyaları içerir.

## Klasörler
| Klasör | İçerik |
|---|---|
| `bolum-01` … `bolum-07` | Bölüm notları, şablonlar ve küçük kod örnekleri |
| `bolum-03/odak-asistani` | OdakAsistanı uygulaması (tek dosya) |
| `bolum-08`, `bolum-09` | `.repomixignore`, `CLAUDE.md` örnekleri |
| `bolum-10/.github/workflows` | GitHub Actions **taslakları** (çalıştırılarak test edilmedi) |
| `projeler/proje-01-portfolyo` | Portfolyo sayfası |
| `projeler/proje-02-veri-analizi` | pandas ile veri temizleme ve özetleme |
| `projeler/proje-03-kanban` | Flask + SQLite Kanban uygulaması |
| `ekler` | Ek A (50 Git komutu), Ek B (52 XML prompt), Ek C (QR tablosu) |

## Kurulum
```bash
git clone https://github.com/mehmetcincioglu/claude-kitap.git
cd claude-kitap
```
Python projeleri için kendi klasörlerindeki README'ye bakın (`python -m venv .venv`, `pip install -r requirements.txt`).

## Güvenlik
Bu depoda API anahtarı yoktur. Kendi anahtarınızı yalnızca `.env` dosyasına veya GitHub Secrets'a yazın; asla commit etmeyin.

### Anahtar koruma adımları

1. Anthropic API anahtarını **Settings → API keys** bölümünde oluşturun veya döndürün.
2. Yerel geliştirmede `.env` dosyasına `ANTHROPIC_API_KEY` değeri yazın. `.env` dosyalarını commit etmeyin.
3. GitHub Actions kullanırken anahtarı **Settings → Secrets and variables → Actions** bölümünde depo sırrı olarak ekleyin.
4. Bir anahtarın commit geçmişinde bulunduğundan şüphelendiğinizde eski anahtarı iptal edip yeni anahtar oluşturun. Mevcut anahtarı sildiğinizde yeniden kullanamazsınız.
5. Secret değerlerini issue, PR yorumu, workflow logu veya commit mesajı olarak paylaşmayın.

## Not
Örnekler eğitim amaçlıdır ve olduğu gibi sunulur. Kullanmadan önce kendi ortamınızda deneyin.

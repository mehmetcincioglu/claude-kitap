# Ek A — 50 Git Komutu

| # | Komut | Açıklama |
|---|---|---|
| 1 | `git --version` | Kurulu Git sürümünü gösterir. |
| 2 | `git config --global user.name "Ad Soyad"` | Tüm depolar için yazar adını tanımlar. |
| 3 | `git config --global user.email "eposta@..."` | Tüm depolar için yazar e-postasını tanımlar. |
| 4 | `git config --global init.defaultBranch main` | Varsayılan ana dal adını main yapar. |
| 5 | `git config --list` | Aktif tüm Git yapılandırmalarını listeler. |
| 6 | `git init` | Bulunulan klasörde yerel Git deposu başlatır. |
| 7 | `git clone <url>` | Uzak depoyu yerel bilgisayara kopyalar. |
| 8 | `git clone --depth 1 <url>` | Sadece son commit’i içeren hafif klon oluşturur. |
| 9 | `git status` | Çalışma dizini ve staging durumunu gösterir. |
| 10 | `git status -s` | Durumu kısa ve özet biçimde listeler. |
| 11 | `git add <dosya>` | Belirtilen dosyayı staging alanına ekler. |
| 12 | `git add .` | Değiştirilen ve yeni tüm dosyaları staging alanına ekler. |
| 13 | `git add -p` | Bir dosyadaki değişiklikleri parça parça seçerek ekler. |
| 14 | `git commit -m "feat: mesaj"` | Sahnelenen değişiklikleri mesajıyla kaydeder. |
| 15 | `git commit -am "fix: mesaj"` | İzlenen dosyalardaki değişiklikleri ekleyip commit eder. |
| 16 | `git commit --amend` | Son commit’i veya mesajını günceller. |
| 17 | `git diff` | Kaydedilmemiş çalışma dizini farklarını gösterir. |
| 18 | `git diff --staged` | Commit edilmeye hazır staging farklarını gösterir. |
| 19 | `git log --oneline` | Commit geçmişini tek satırlık özetler halinde listeler. |
| 20 | `git log --oneline --graph --all` | Tüm dalların geçmişini ağaç yapısıyla gösterir. |
| 21 | `git branch` | Yerel dalları listeler; aktif dalı işaretler. |
| 22 | `git branch -a` | Hem yerel hem uzak tüm dalları listeler. |
| 23 | `git switch <dal>` | Mevcut bir dala geçiş yapar. |
| 24 | `git switch -c feature/ad` | Yeni dal oluşturur ve hemen o dala geçer. |
| 25 | `git checkout -b feature/ad` | Klasik sözdizimiyle yeni dal oluşturup geçiş yapar. |
| 26 | `git merge feature/ad` | Belirtilen dalı aktif dala birleştirir. |
| 27 | `git merge --no-ff feature/ad` | Fast-forward yapmadan birleştirme commit’i oluşturur. |
| 28 | `git merge --abort` | Çakışma yaşanan birleştirmeyi iptal edip geri döner. |
| 29 | `git branch -d feature/ad` | Birleştirilmiş yerel dalı güvenli şekilde siler. |
| 30 | `git branch -D feature/ad` | Birleştirilmemiş yerel dalı zorla siler. |
| 31 | `git remote -v` | Tanımlı uzak depo adreslerini listeler. |
| 32 | `git remote add origin <url>` | Yerel depoyu GitHub uzak deposuna bağlar. |
| 33 | `git push -u origin main` | İlk gönderimde main dalını uzak depoyla eşleştirir. |
| 34 | `git push` | Yerel commit’leri eşleşmiş uzak dala gönderir. |
| 35 | `git push --force-with-lease` | Uzaktaki yeni commit’leri ezmeden güvenli gönderim yapar. |
| 36 | `git fetch origin` | Uzak güncellemeleri birleştirmeden indirir. |
| 37 | `git pull origin main` | Uzak daldaki değişiklikleri indirip birleştirir. |
| 38 | `git pull --rebase` | Güncellemeleri birleştirme commit’i açmadan uygular. |
| 39 | `git tag -a v1.0 -m "İlk sürüm"` | Açıklamalı sürüm etiketi oluşturur. |
| 40 | `git push origin --tags` | Yerel tüm sürüm etiketlerini GitHub’a gönderir. |
| 41 | `git restore <dosya>` | Dosyadaki kaydedilmemiş değişiklikleri geri alır. |
| 42 | `git restore --staged <dosya>` | Dosyayı çalışma dizinine dokunmadan staging’den çıkarır. |
| 43 | `git reset --soft HEAD~1` | Son commit’i geri alır; değişiklikleri staging’de bırakır. |
| 44 | `git reset --hard HEAD~1` | Son commit’i ve yerel değişiklikleri kalıcı siler. |
| 45 | `git revert <commit-hash>` | Eski commit’i geçmişi silmeden ters işlemle geri alır. |
| 46 | `git stash` | Yarım kalan değişiklikleri geçici rafa kaldırır. |
| 47 | `git stash list` | Rafta saklanan tüm geçici değişiklikleri listeler. |
| 48 | `git stash pop` | Son saklanan değişikliği geri uygular ve raftan siler. |
| 49 | `git clean -fd` | İzlenmeyen dosya ve klasörleri temizler. |
| 50 | `git reflog` | Silinmiş/kaybolmuş HEAD hareketlerini kurtarmak için listeler. |

> `git reset --hard`, `git clean -fd` ve `git push --force` gibi komutlar geri alınamayan değişiklik yapabilir; önce deneme deposunda çalıştırın.

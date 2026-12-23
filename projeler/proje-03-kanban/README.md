# Proje 3 — Kanban Uygulaması (Bölüm 13)

Flask + SQLite arka ucu ve düz HTML/JavaScript arayüzü olan küçük bir Kanban panosu.

- `app.py` — API ve veritabanı
- `static/` — arayüz (`index.html`, `kanban.js`)
- `test_api.py` — API testleri

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
pytest
```

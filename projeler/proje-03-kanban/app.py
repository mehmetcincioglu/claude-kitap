import sqlite3
from pathlib import Path
from flask import Flask, g, jsonify, request

DB = Path(__file__).resolve().with_name("kanban.db")
DURUMLAR = ("yapilacak", "suruyor", "tamam")
app = Flask(__name__, static_folder="static", static_url_path="")


def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def kapat(_):
    c = g.pop("db", None)
    if c is not None:
        c.close()


def tablo_kur():
    with sqlite3.connect(DB) as c:
        c.execute("""CREATE TABLE IF NOT EXISTS gorev (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            baslik TEXT NOT NULL,
            durum TEXT NOT NULL DEFAULT 'yapilacak')""")


@app.get("/")
def anasayfa():
    return app.send_static_file("index.html")


@app.get("/api/gorevler")
def liste():
    sql = "SELECT * FROM gorev ORDER BY id"
    return jsonify([dict(s) for s in db().execute(sql)])


@app.post("/api/gorevler")
def ekle():
    veri = request.get_json(silent=True)
    if not isinstance(veri, dict):
        return jsonify(hata="json nesnesi gerekli"), 400
    baslik = veri.get("baslik")
    if not isinstance(baslik, str):
        return jsonify(hata="baslik metin olmali"), 400
    baslik = baslik.strip()
    if not baslik or len(baslik) > 200:
        return jsonify(hata="baslik 1-200 karakter olmali"), 400
    sql = "INSERT INTO gorev (baslik) VALUES (?)"
    cur = db().execute(sql, (baslik,))
    db().commit()
    yeni = {"id": cur.lastrowid, "baslik": baslik,
            "durum": "yapilacak"}
    return jsonify(yeni), 201


@app.patch("/api/gorevler/<int:gid>")
def guncelle(gid):
    veri = request.get_json(silent=True)
    if not isinstance(veri, dict):
        return jsonify(hata="json nesnesi gerekli"), 400
    durum = veri.get("durum")
    if durum not in DURUMLAR:
        return jsonify(hata="gecersiz durum"), 400
    sql = "UPDATE gorev SET durum = ? WHERE id = ?"
    cur = db().execute(sql, (durum, gid))
    db().commit()
    if cur.rowcount == 0:
        return jsonify(hata="bulunamadi"), 404
    return jsonify(id=gid, durum=durum)


@app.delete("/api/gorevler/<int:gid>")
def sil(gid):
    sql = "DELETE FROM gorev WHERE id = ?"
    cur = db().execute(sql, (gid,))
    db().commit()
    if cur.rowcount == 0:
        return jsonify(hata="bulunamadi"), 404
    return "", 204


tablo_kur()

if __name__ == "__main__":
    app.run(debug=False)

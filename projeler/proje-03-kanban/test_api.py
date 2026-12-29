from pathlib import Path

import pytest
import app as m


def test_db_path_is_independent_of_working_directory():
    assert m.DB == Path(m.__file__).resolve().with_name("kanban.db")


@pytest.fixture
def istemci(tmp_path):
    m.DB = str(tmp_path / "test.db")
    m.tablo_kur()
    return m.app.test_client()


def test_ekle_ve_listele(istemci):
    r = istemci.post("/api/gorevler", json={"baslik": "Dene"})
    assert r.status_code == 201
    liste = istemci.get("/api/gorevler").get_json()
    assert liste[0]["durum"] == "yapilacak"


def test_bos_baslik_reddedilir(istemci):
    r = istemci.post("/api/gorevler", json={"baslik": "  "})
    assert r.status_code == 400


@pytest.mark.parametrize("veri", [["gorev"], "gorev", 42, None])
def test_json_nesnesi_olmayan_istek_reddedilir(istemci, veri):
    assert istemci.post("/api/gorevler", json=veri).status_code == 400
    assert istemci.patch("/api/gorevler/1", json=veri).status_code == 400


@pytest.mark.parametrize("baslik", [42, None, {"metin": "gorev"}])
def test_metin_olmayan_baslik_reddedilir(istemci, baslik):
    assert istemci.post("/api/gorevler", json={"baslik": baslik}).status_code == 400


def test_gecersiz_durum(istemci):
    istemci.post("/api/gorevler", json={"baslik": "A"})
    r = istemci.patch("/api/gorevler/1", json={"durum": "bitti"})
    assert r.status_code == 400


def test_sql_enjeksiyonu_veri_kalir(istemci):
    kotu = "x'); DROP TABLE gorev;--"
    istemci.post("/api/gorevler", json={"baslik": kotu})
    liste = istemci.get("/api/gorevler").get_json()
    assert liste[0]["baslik"] == kotu

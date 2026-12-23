import pandas as pd

SEHIR = {"istanbul": "İstanbul", "izmir": "İzmir", "ankara": "Ankara"}


def temizle(df):
    df = df.copy()
    anahtar = df["sehir"].str.strip().str.replace("İ", "i").str.lower()
    df["sehir"] = anahtar.map(SEHIR).fillna(df["sehir"])
    df = df.drop_duplicates()
    df = df.dropna(subset=["adet", "fiyat"])
    df["ciro"] = df["adet"] * df["fiyat"]
    return df


def ozetle(df):
    return {
        "satir": len(df),
        "toplam": float(df["ciro"].sum()),
        "sehir": df.groupby("sehir")["ciro"].sum().sort_values(ascending=False).to_dict(),
        "urun": df.groupby("urun")["ciro"].sum().sort_values(ascending=False).to_dict(),
        "ay": {str(k): float(v) for k, v in df.groupby(df["tarih"].dt.to_period("M"))["ciro"].sum().items()},
    }


if __name__ == "__main__":
    ham = pd.read_csv("satis.csv", parse_dates=["tarih"])
    print("ham satır:", len(ham), "| eksik:", int(ham.isna().sum().sum()), "| tekrar:", int(ham.duplicated().sum()))
    temiz = temizle(ham)
    o = ozetle(temiz)
    print("temiz satır:", o["satir"])
    print("toplam ciro:", o["toplam"])
    for k in ("sehir", "urun", "ay"): print(k, o[k])

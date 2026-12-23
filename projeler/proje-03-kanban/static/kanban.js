const SIRA = ["yapilacak", "suruyor", "tamam"];
const JSON_BASLIK = {"Content-Type": "application/json"};

async function api(yol, secenek) {
  const r = await fetch(yol, secenek);
  if (!r.ok) throw new Error("API " + r.status);
  return r.status === 204 ? null : r.json();
}

async function yukle() {
  const liste = await api("/api/gorevler");
  document.querySelectorAll(".kart").forEach(k => k.remove());
  liste.forEach(kartCiz);
}

function dugme(yazi, etiket, tikla) {
  const b = document.createElement("button");
  b.textContent = yazi;
  b.setAttribute("aria-label", etiket);
  b.addEventListener("click", tikla);
  return b;
}

function tasi(id, durum) {
  return api("/api/gorevler/" + id, {
    method: "PATCH", headers: JSON_BASLIK,
    body: JSON.stringify({durum}),
  }).then(yukle);
}

function kartCiz(g) {
  const kart = document.createElement("div");
  kart.className = "kart";
  const metin = document.createElement("span");
  metin.textContent = g.baslik;      // innerHTML değil!
  kart.append(metin, " ");
  const i = SIRA.indexOf(g.durum);
  const geri = () => tasi(g.id, SIRA[i - 1]);
  const ileri = () => tasi(g.id, SIRA[i + 1]);
  const sil = () => api("/api/gorevler/" + g.id,
    {method: "DELETE"}).then(yukle);
  if (i > 0) kart.append(dugme("←", "Geri taşı", geri));
  if (i < 2) kart.append(dugme("→", "İleri taşı", ileri));
  kart.append(dugme("Sil", "Görevi sil", sil));
  document.getElementById(g.durum).append(kart);
}

const form = document.getElementById("form");
form.addEventListener("submit", async e => {
  e.preventDefault();
  const alan = document.getElementById("baslik");
  await api("/api/gorevler", {
    method: "POST", headers: JSON_BASLIK,
    body: JSON.stringify({baslik: alan.value}),
  });
  alan.value = "";
  yukle();
});

yukle();

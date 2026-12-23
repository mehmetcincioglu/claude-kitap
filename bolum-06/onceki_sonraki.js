// ÖNCE: kısa adlar, var, ==, innerHTML ile ekleme
function f(d) {
  var l = document.getElementById("l");
  l.innerHTML = "";
  for (var i = 0; i < d.length; i++) {
    if (d[i].done == false) {
      l.innerHTML += "<li>" + d[i].t + "</li>";
    }
  }
  localStorage.setItem("g", JSON.stringify(d));
  document.getElementById("c").innerText =
    d.filter(x => x.done == false).length;
}

// SONRA: anlamlı adlar, küçük işlevler, güvenli ekleme
const ANAHTAR = "gorevler";

function bekleyenleriSec(gorevler) {
  return gorevler.filter(g => !g.tamamlandi);
}

function listeyiCiz(gorevler) {
  const liste = document.getElementById("liste");
  liste.replaceChildren();
  for (const g of bekleyenleriSec(gorevler)) {
    const li = document.createElement("li");
    li.textContent = g.baslik;
    liste.append(li);
  }
}

function kaydet(gorevler) {
  const veri = JSON.stringify(gorevler);
  localStorage.setItem(ANAHTAR, veri);
}

// Vaka: "Sil" düğmesi görevi seçiyor.
// Sorun: tıklama üst öğeye (li) yayılıyor ve liste işleyicisi görevi seçiyor.
liste.addEventListener("click", (e) => {
  e.target.closest("li").classList.toggle("secili");
});

silDugmesi.addEventListener("click", () => {
  gorevSil(id);
});

// Çözüm: silme işleyicisinde yayılımı durdurun.
// silDugmesi.addEventListener("click", (e) => {
//   e.stopPropagation();
//   gorevSil(id);
// });

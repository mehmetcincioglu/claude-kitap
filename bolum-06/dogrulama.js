function gorevAdiGecerli(metin) {
  if (typeof metin !== "string") return false;
  const temiz = metin.trim();
  return temiz.length > 0 && temiz.length <= 100;
}

module.exports = { gorevAdiGecerli };

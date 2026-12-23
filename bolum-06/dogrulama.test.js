const test = require("node:test");
const assert = require("node:assert");
const { gorevAdiGecerli } = require("./dogrulama");

test("normal metin geçerli", () => assert.equal(gorevAdiGecerli("Rapor yaz"), true));
test("boş ve yalnız boşluk geçersiz", () => {
  assert.equal(gorevAdiGecerli(""), false);
  assert.equal(gorevAdiGecerli("   "), false);
});
test("metin olmayan geçersiz", () => {
  assert.equal(gorevAdiGecerli(null), false);
  assert.equal(gorevAdiGecerli(42), false);
});
test("100 karakter sınırı", () => {
  assert.equal(gorevAdiGecerli("a".repeat(100)), true);
  assert.equal(gorevAdiGecerli("a".repeat(101)), false);
});

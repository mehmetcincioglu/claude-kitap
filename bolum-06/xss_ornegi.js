// Riskli: metin HTML olarak yorumlanır
liste.innerHTML += "<li>" + gorevMetni + "</li>";

// Daha güvenli: metin yalnızca metin olarak eklenir
const li = document.createElement("li");
li.textContent = gorevMetni;
liste.append(li);

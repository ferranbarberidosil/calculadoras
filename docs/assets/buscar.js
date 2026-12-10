// Buscador de la portada: filtra las tarjetas mientras escribes.
(function () {
  var caja = document.getElementById("buscar");
  var quitarTildes = function (t) { return t.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase(); };
  caja.addEventListener("input", function () {
    var q = quitarTildes(caja.value.trim());
    var total = 0;
    document.querySelectorAll(".cat").forEach(function (sec) {
      var visibles = 0;
      sec.querySelectorAll(".tarjeta").forEach(function (t) {
        // busca al principio de cada palabra, para que "iva" no encuentre "relativa"
        var texto = " " + quitarTildes(t.getAttribute("data-buscar")).replace(/[^a-z0-9ñ ]/g, " ");
        var ok = !q || q.split(/\s+/).every(function (p) { return texto.indexOf(" " + p) !== -1; });
        t.hidden = !ok;
        if (ok) visibles++;
      });
      sec.hidden = visibles === 0;
      total += visibles;
    });
    document.getElementById("sin-resultados").hidden = total !== 0;
  });
})();

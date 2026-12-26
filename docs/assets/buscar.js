// Buscador de la portada: la portada solo enseña unas pocas calculadoras por apartado,
// así que al escribir se carga buscar.json (todas) y se muestran los resultados.
(function () {
  var caja = document.getElementById("buscar");
  var res = document.getElementById("resultados");
  var rej = res.querySelector(".rejilla");
  var sin = document.getElementById("sin-resultados");
  var secs = document.querySelectorAll(".cat:not(#resultados)");
  var datos = null, pedido = false;
  var quitarTildes = function (t) { return t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); };
  var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  function cargar() {
    if (pedido) return; pedido = true;
    fetch("buscar.json").then(function (r) { return r.json(); }).then(function (d) {
      datos = d.map(function (x) { return { s: x[0], t: x[1], d: x[2], b: " " + quitarTildes(x[1] + " " + x[2] + " " + x[3]).replace(/[^a-z0-9ñ ]/g, " ") }; });
      buscar();
    }).catch(function () { pedido = false; });
  }
  function buscar() {
    var q = quitarTildes(caja.value.trim()).replace(/[^a-z0-9ñ ]/g, " ").trim();
    secs.forEach(function (s) { s.hidden = !!q; });
    if (!q) { res.hidden = true; sin.hidden = true; return; }
    if (!datos) { cargar(); return; }
    var ps = q.split(/\s+/), n = 0, html = "";
    // busca al principio de cada palabra, para que "iva" no encuentre "relativa"
    datos.forEach(function (c) {
      if (n >= 60) return;
      if (ps.every(function (p) { return c.b.indexOf(" " + p) !== -1; })) {
        n++; html += '<a class="tarjeta" href="' + esc(c.s) + '/"><strong>' + esc(c.t) + "</strong><span>" + esc(c.d) + "</span></a>";
      }
    });
    rej.innerHTML = html;
    res.hidden = n === 0;
    sin.hidden = n !== 0;
  }
  caja.addEventListener("focus", cargar);
  caja.addEventListener("input", buscar);
})();

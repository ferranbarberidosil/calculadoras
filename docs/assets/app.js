// Motor común de todas las calculadoras: lee los campos, llama a CALC.calcular y pinta el resultado.
(function () {
  var nf = function (dec) { return new Intl.NumberFormat("es-ES", { minimumFractionDigits: dec, maximumFractionDigits: dec }); };
  var FORMATOS = {
    eur: function (x) { return nf(2).format(x) + " €"; },
    eur0: function (x) { return nf(0).format(x) + " €"; },
    pct: function (x) { return nf(2).format(x) + " %"; },
    num: function (x) { return nf(2).format(x); },
    int: function (x) { return nf(0).format(Math.round(x)); },
    anios: function (x) { return nf(1).format(x) + " años"; },
    meses: function (x) { return nf(0).format(Math.round(x)) + " meses"; },
    dias: function (x) { return nf(0).format(Math.round(x)) + " días"; },
    horas: function (x) { return nf(2).format(x) + " h"; },
    texto: function (x) { return String(x); }
  };

  function hoyISO() {
    var d = new Date();
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  }

  // Campos cuyo nombre cambia según otra opción (por ejemplo, la figura elegida).
  function etiquetas() {
    document.querySelectorAll("label[data-segun]").forEach(function (lab) {
      var reglas = JSON.parse(lab.getAttribute("data-segun"));
      Object.keys(reglas).forEach(function (campo) {
        var valor = document.getElementById(campo).value;
        var texto = reglas[campo][valor];
        lab.hidden = texto === null;
        if (texto) lab.querySelector(".et").textContent = texto;
      });
    });
  }

  function leer() {
    var v = {};
    CALC.campos.forEach(function (c) {
      var el = document.getElementById(c.id);
      if (el.closest("label").hidden) { v[c.id] = 0; return; }
      if (c.tipo === "numero") {
        var n = parseFloat(String(el.value).replace(",", "."));
        v[c.id] = isFinite(n) ? n : NaN;
      } else if (c.tipo === "opciones") {
        var o = parseFloat(el.value);
        v[c.id] = isFinite(o) && String(o) === el.value ? o : el.value;
      } else {
        v[c.id] = el.value;
      }
    });
    return v;
  }

  function pintar(salida) {
    var caja = document.getElementById("resultados");
    if (typeof salida === "string") {
      caja.innerHTML = '<p class="aviso"></p>';
      caja.firstChild.textContent = salida;
      return;
    }
    var html = "";
    salida.forEach(function (fila, i) {
      html +='<div class="res' + (i === 0 ? " principal" : "") + '"><span></span><strong></strong></div>';
    });
    caja.innerHTML = html;
    var filas = caja.querySelectorAll(".res");
    salida.forEach(function (fila, i) {
      var valor = fila[1], fmt = fila[2] || "num";
      filas[i].firstChild.textContent = fila[0];
      filas[i].lastChild.textContent = (typeof valor === "number")
        ? (isFinite(valor) ? (FORMATOS[fmt] || FORMATOS.num)(valor) : "—")
        : String(valor);
    });
  }

  function recalcular() {
    etiquetas();
    var v = leer();
    var faltan = CALC.campos.some(function (c) { return c.tipo === "numero" && !isFinite(v[c.id]); });
    if (faltan) { pintar("Rellena todos los campos con números para ver el resultado."); return; }
    try {
      pintar(CALC.calcular(v));
    } catch (e) {
      pintar("No se ha podido calcular con estos datos. Revisa los valores.");
    }
  }

  document.querySelectorAll("input[data-hoy='1']").forEach(function (el) { el.value = hoyISO(); });
  document.getElementById("form").addEventListener("input", recalcular);
  document.getElementById("form").addEventListener("change", recalcular);
  recalcular();
})();

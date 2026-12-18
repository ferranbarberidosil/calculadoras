"""
Panel de la fábrica: genera docs/fabrica/index.html con el estado de la fábrica
(calculadoras publicadas, cola, historial). Lo llama fabrica.py en cada tanda.
No sale en Google (noindex y fuera del sitemap).
"""
import datetime
import html
import json
import re

import config


def leer_cola(ruta):
    pendientes, hechas = [], []
    if not ruta.exists():
        return pendientes, hechas
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*-\s*\[( |x|X)\]\s*([^\s—]+)\s*—\s*(.+?)(?:\s*\(([^()]*)\))?\s*$", linea)
        if not m:
            continue
        item = {"slug": m.group(2), "idea": m.group(3).strip(), "cat": (m.group(4) or "").strip()}
        (hechas if m.group(1).lower() == "x" else pendientes).append(item)
    return pendientes, hechas


def leer_registro(ruta):
    filas = []
    if not ruta.exists():
        return filas
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) >= 3 and re.match(r"\d{4}-\d{2}-\d{2}", celdas[0]):
            nuevas = re.match(r"\d+", celdas[1])
            total = re.match(r"\d+", celdas[2])
            filas.append({"fecha": celdas[0], "nuevas": int(nuevas.group()) if nuevas else 0,
                          "nota": re.sub(r"^\d+\s*", "", celdas[1]).strip("() "), "total": int(total.group()) if total else 0})
    return filas


def generar_panel(calcs, raiz, salida, borradores=()):
    pendientes, hechas = leer_cola(raiz / "cola.md")
    ideas, _ = leer_cola(raiz / "ideas-ferran.md")
    hechos = {h["slug"] for h in hechas}
    pendientes = [i for i in ideas if i["slug"] not in hechos] + pendientes  # las ideas de Ferran van primero
    registro = leer_registro(raiz / "registro.md")
    cats = config.CATEGORIAS
    por_cat = [{"nombre": v[0], "n": sum(1 for c in calcs if c["categoria"] == k), "url": f"../categoria/{k}/"} for k, v in cats.items()]
    por_slug = {c["slug"]: c for c in calcs}
    orden = [h["slug"] for h in hechas if h["slug"] in por_slug][::-1]  # las últimas hechas primero
    orden += [c["slug"] for c in calcs[::-1] if c["slug"] not in orden]
    ultimas = [{"titulo": por_slug[s]["titulo"], "url": f"../{s}/", "cat": cats[por_slug[s]["categoria"]][0]} for s in orden]
    datos = {
        "total": len(calcs),
        "cola": pendientes,
        "registro": registro,
        "porCat": por_cat,
        "ultimas": ultimas[:12],
        "tanda": getattr(config, "FABRICA_TANDA", 15),
        "hora": getattr(config, "FABRICA_HORA", "03:17"),
        "web": config.BASE_URL + "/",
        "repo": getattr(config, "REPO_URL", ""),
        "revisar": [{"titulo": c["titulo"], "slug": c["slug"], "url": f"../revision/{c['slug']}/", "cat": cats[c["categoria"]][0]} for c in borradores],
        "actualizado": datetime.datetime.now().strftime("%d/%m/%Y %H:%M"),
    }
    destino = salida / "fabrica" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(PLANTILLA.replace("__DATOS__", json.dumps(datos, ensure_ascii=False).replace("</", "<\\/"))
                       .replace("__NOMBRE__", html.escape(config.SITE_NAME)), encoding="utf-8")


PLANTILLA = r"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Fábrica de Calculadoras · __NOMBRE__</title>
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<style>
:root{--bg:#0e0b10;--panel:#17131a;--panel2:#1d1821;--borde:#2c2530;--texto:#f4eef6;--suave:#a79cab;--rosa:#ff2e7e;--naranja:#ff8a1f;--verde:#3ddc84;--grad:linear-gradient(90deg,var(--rosa),var(--naranja))}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--texto);background:radial-gradient(1200px 500px at 10% -10%,#3a1420 0,transparent 60%),radial-gradient(900px 500px at 100% 0,#2a1030 0,transparent 55%),var(--bg);min-height:100vh}
a{color:inherit}
.cab{display:flex;align-items:center;gap:22px;padding:14px 28px;border-bottom:1px solid var(--borde);flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none}
.logo-ico{width:48px;height:48px;border-radius:12px;background:var(--grad);display:grid;place-items:center;font-size:24px;font-weight:900;color:#fff;box-shadow:0 6px 24px rgba(255,46,126,.35)}
.logo b{font-size:1.25rem;display:block}.logo small{color:var(--suave)}
.pasos{display:flex;align-items:center;gap:12px;margin:0 auto;flex-wrap:wrap}
.paso{display:flex;align-items:center;gap:8px;color:var(--suave);font-size:.95rem}
.paso i{font-style:normal;width:28px;height:28px;border-radius:50%;border:1px solid var(--borde);display:grid;place-items:center;font-size:.85rem}
.paso.on{color:var(--texto)}.paso.on i{background:var(--grad);border:0;color:#fff}
.raya{width:36px;height:2px;background:var(--borde)}
.chips{display:flex;gap:10px;flex-wrap:wrap}
.chip{border:1px solid var(--borde);background:var(--panel);border-radius:999px;padding:8px 14px;font-size:.88rem;color:var(--suave);text-decoration:none;display:flex;align-items:center;gap:8px}
.chip:hover{color:var(--texto);border-color:#4a3f50}
.punto{width:8px;height:8px;border-radius:50%;background:var(--verde);box-shadow:0 0 10px var(--verde)}
main{max-width:1240px;margin:0 auto;padding:28px}
.heroe{text-align:center;padding:12px 0 26px}
.heroe h1{font-size:clamp(1.8rem,4vw,3rem);margin:0 0 10px;letter-spacing:-.02em}
.heroe h1 span{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.heroe p{color:var(--suave);margin:0 auto;max-width:640px;line-height:1.6}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:18px}
.kpi,.caja{background:linear-gradient(180deg,var(--panel2),var(--panel));border:1px solid var(--borde);border-radius:18px;padding:18px 20px}
.kpi small{color:var(--suave);text-transform:uppercase;letter-spacing:.08em;font-size:.75rem;font-weight:700}
.kpi b{display:block;font-size:2.3rem;margin-top:6px;line-height:1.1}
.kpi .grad{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.kpi span{color:var(--suave);font-size:.85rem}
.rej{display:grid;grid-template-columns:1.35fr 1fr;gap:18px}
.col{display:grid;gap:18px;align-content:start}
.caja h2{margin:0 0 14px;font-size:1.1rem;display:flex;align-items:center;justify-content:space-between;gap:10px}
.caja h2 small{color:var(--suave);font-weight:400;font-size:.85rem}
.num{background:#2a2230;border-radius:999px;padding:2px 10px;font-size:.8rem;color:var(--suave)}
.proxima{display:flex;align-items:center;gap:16px;background:linear-gradient(90deg,rgba(255,46,126,.15),rgba(255,138,31,.1));border:1px solid rgba(255,46,126,.35);border-radius:16px;padding:14px 18px;margin-bottom:18px}
.proxima .reloj{font-size:1.8rem}
.proxima b{display:block}.proxima span{color:var(--suave);font-size:.9rem}
.proxima[hidden]{display:none}
.trabajando{border-color:rgba(61,220,132,.5);background:linear-gradient(90deg,rgba(61,220,132,.14),rgba(255,138,31,.08))}
.engranaje{font-size:1.8rem;animation:gira 2.5s linear infinite}@keyframes gira{to{transform:rotate(360deg)}}
.puntos{display:flex;gap:6px}.puntos i{width:10px;height:10px;border-radius:50%;background:var(--verde);animation:late 1.2s infinite}
.puntos i:nth-child(2){animation-delay:.2s}.puntos i:nth-child(3){animation-delay:.4s}@keyframes late{0%,100%{opacity:.2}50%{opacity:1}}
.cuenta{margin-left:auto;font-variant-numeric:tabular-nums;font-size:1.4rem;font-weight:800}
.lista{display:grid;gap:8px;max-height:430px;overflow:auto;padding-right:4px}
.item{display:flex;align-items:center;gap:12px;background:#120f15;border:1px solid var(--borde);border-radius:12px;padding:10px 12px}
.item .n{width:26px;height:26px;flex:none;border-radius:8px;background:#2a2230;display:grid;place-items:center;font-size:.78rem;color:var(--suave)}
.item.prox .n{background:var(--grad);color:#fff}
.item p{margin:0;font-size:.92rem;line-height:1.35}
.item em{font-style:normal;color:var(--suave);font-size:.78rem;display:block}
.etq{margin-left:auto;font-size:.72rem;border:1px solid rgba(255,46,126,.5);color:#ff8fb7;border-radius:999px;padding:2px 8px;white-space:nowrap}
.barras{display:grid;gap:10px}
.barra{display:grid;grid-template-columns:150px 1fr 34px;gap:10px;align-items:center;font-size:.9rem;text-decoration:none}
.barra .t{height:10px;background:#2a2230;border-radius:999px;overflow:hidden}
.barra .t div{height:100%;background:var(--grad);border-radius:999px}
.barra b{text-align:right}
.graf{display:flex;align-items:flex-end;gap:8px;height:150px;padding-top:10px}
.graf .c{flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;min-width:0}
.graf .c div{width:100%;max-width:46px;background:var(--grad);border-radius:8px 8px 3px 3px;min-height:4px}
.graf .c span{font-size:.7rem;color:var(--suave);white-space:nowrap}
.graf .c b{font-size:.8rem}
.ult a{display:flex;justify-content:space-between;gap:10px;padding:9px 0;border-bottom:1px dashed var(--borde);text-decoration:none;font-size:.92rem}
.ult a:last-child{border:0}.ult a span{color:var(--suave);font-size:.8rem;white-space:nowrap}
.ordenes{display:grid;gap:8px}
.orden{display:flex;align-items:center;gap:10px;background:#120f15;border:1px solid var(--borde);border-radius:12px;padding:10px 12px;cursor:pointer;text-align:left;color:var(--texto);font:inherit;font-size:.9rem;width:100%}
.orden:hover{border-color:var(--rosa)}
.orden span{margin-left:auto;color:var(--suave);font-size:.78rem}
.boton{display:inline-flex;align-items:center;gap:8px;background:var(--grad);color:#fff;text-decoration:none;font-weight:700;border-radius:12px;padding:12px 18px;box-shadow:0 8px 26px rgba(255,46,126,.35)}
.rev{border-color:rgba(255,138,31,.5)}.ayuda{color:var(--suave);margin:-6px 0 12px;font-size:.9rem}
.rev .boton{margin-top:12px;border:0;cursor:pointer;font:inherit;font-weight:700}
a.item{text-decoration:none;color:inherit}.item .abrir{margin-left:auto;font-size:.8rem;color:#ffb27a;white-space:nowrap}
.pie{color:var(--suave);font-size:.8rem;text-align:center;padding:24px}
.toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#241d28;border:1px solid var(--borde);padding:10px 16px;border-radius:12px;opacity:0;transition:.2s;pointer-events:none}
.toast.ver{opacity:1}
@media(max-width:900px){.kpis{grid-template-columns:repeat(2,1fr)}.rej{grid-template-columns:1fr}.pasos{display:none}.barra{grid-template-columns:110px 1fr 30px}}
</style>
</head>
<body>
<header class="cab">
  <a class="logo" href="./"><span class="logo-ico">=</span><span><b>Fábrica de Calculadoras</b><small>Calculadoras para Google mientras duermes</small></span></a>
  <div class="pasos">
    <div class="paso on"><i>1</i>Mira datos</div><div class="raya"></div>
    <div class="paso on"><i>2</i>Elige de la cola</div><div class="raya"></div>
    <div class="paso on"><i>3</i>Crea y prueba</div><div class="raya"></div>
    <div class="paso on"><i>4</i>Tú revisas</div><div class="raya"></div>
    <div class="paso on"><i>5</i>Publica</div>
  </div>
  <div class="chips">
    <span class="chip"><span class="punto"></span>Automática</span>
    <a class="chip" id="l-web" target="_blank" rel="noopener">🌐 Ver la web</a>
    <a class="chip" id="l-repo" target="_blank" rel="noopener">⚙️ GitHub</a>
  </div>
</header>
<main>
  <section class="heroe">
    <h1>De una idea a <span>calculadoras en Google</span></h1>
    <p>Cada noche la fábrica mira qué funciona, coge ideas de la cola, crea las calculadoras y las prueba. Tú las revisas y, cuando las apruebas, se publican en tu web.</p>
  </section>

  <div class="proxima trabajando" id="trabajando" hidden>
    <div class="engranaje">⚙️</div>
    <div><b>Trabajando ahora…</b><span id="trab-txt">La fábrica está creando calculadoras nuevas.</span></div>
    <div class="cuenta"><span class="puntos"><i></i><i></i><i></i></span></div>
  </div>
  <div class="proxima" id="proxima">
    <div class="reloj">⏰</div>
    <div><b>Próxima tanda: esta noche a las <span id="hora"></span></b><span id="prox-txt"></span></div>
    <div class="cuenta" id="cuenta">--:--:--</div>
  </div>

  <section class="kpis">
    <div class="kpi"><small>Publicadas</small><b class="grad" id="k-total">0</b><span>calculadoras en tu web</span></div>
    <div class="kpi"><small>En cola</small><b id="k-cola">0</b><span>ideas esperando</span></div>
    <div class="kpi"><small>Tandas hechas</small><b id="k-tandas">0</b><span id="k-ult">—</span></div>
    <div class="kpi"><small>Para revisar</small><b id="k-rev">0</b><span>esperando tu visto bueno</span></div>
  </section>

  <div class="rej">
    <div class="col">
      <section class="caja rev" id="caja-rev">
        <h2>📝 Para revisar <span class="num" id="n-rev"></span></h2>
        <p class="ayuda">Ábrelas, pruébalas y dile a Claude cuáles apruebas. Hasta entonces no salen en tu web ni en Google.</p>
        <div class="lista" id="rev"></div>
        <button class="boton" id="aprobar" type="button">✅ Copiar "apruebo todas"</button>
      </section>
      <section class="caja">
        <h2>Cola de la fábrica <span class="num" id="n-cola"></span></h2>
        <div class="lista" id="cola"></div>
      </section>
      <section class="caja">
        <h2>Crecimiento <small>calculadoras totales por tanda</small></h2>
        <div class="graf" id="graf"></div>
      </section>
    </div>
    <div class="col">
      <section class="caja">
        <h2>Por categoría</h2>
        <div class="barras" id="cats"></div>
      </section>
      <section class="caja">
        <h2>Últimas publicadas</h2>
        <div class="ult" id="ult"></div>
      </section>
      <section class="caja">
        <h2>Dar órdenes <small>toca para copiar y pégalo en Claude</small></h2>
        <div class="ordenes" id="ordenes"></div>
      </section>
    </div>
  </div>
  <p class="pie">Panel actualizado el <span id="act"></span> · Se actualiza solo con cada tanda</p>
</main>
<div class="toast" id="toast">Copiado. Pégalo en un chat con Claude.</div>
<script>
var D = __DATOS__;
var $ = function (id) { return document.getElementById(id); };
var esc = function (t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; };
$("l-web").href = D.web; if (D.repo) $("l-repo").href = D.repo; else $("l-repo").remove();
$("hora").textContent = D.hora; $("act").textContent = D.actualizado;
$("prox-txt").textContent = "Hará " + Math.min(D.tanda, D.cola.length) + " calculadoras nuevas y te las dejará para revisar";
$("k-total").textContent = D.total; $("k-cola").textContent = D.cola.length;
$("k-tandas").textContent = D.registro.length; $("k-rev").textContent = D.revisar.length;
$("n-rev").textContent = D.revisar.length;
$("rev").innerHTML = D.revisar.map(function (c, i) {
  return '<a class="item" href="' + c.url + '" target="_blank"><span class="n">' + (i + 1) + '</span><p>' + esc(c.titulo) + '<em>' + esc(c.cat) + '</em></p><span class="abrir">Abrir y probar ↗</span></a>';
}).join("") || '<p class="ayuda" style="margin:0">No hay nada pendiente. Las nuevas aparecerán aquí después de cada tanda.</p>';
$("aprobar").hidden = !D.revisar.length;
$("aprobar").addEventListener("click", function () {
  var t = "En la fábrica de calculadoras (ferranbarberidosil/calculadoras), apruebo todas las calculadoras pendientes de revisar: publícalas.";
  (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).catch(function () { window.prompt("Copia esta orden:", t); });
  $("toast").classList.add("ver"); setTimeout(function () { $("toast").classList.remove("ver"); }, 1800);
});
if (D.registro.length) { var u = D.registro[D.registro.length - 1]; $("k-ult").textContent = "última: +" + u.nuevas + " el " + u.fecha.split("-").reverse().join("/"); }
$("n-cola").textContent = D.cola.length;
$("cola").innerHTML = D.cola.map(function (c, i) {
  return '<div class="item' + (i < D.tanda ? " prox" : "") + '"><span class="n">' + (i + 1) + '</span><p>' + esc(c.idea) + '<em>' + esc(c.slug) + '</em></p>' + (i < D.tanda ? '<span class="etq">Esta noche</span>' : "") + '</div>';
}).join("") || '<p style="color:var(--suave)">La cola está vacía: la fábrica añadirá ideas en la próxima tanda.</p>';
var max = Math.max.apply(null, D.porCat.map(function (c) { return c.n; }).concat([1]));
$("cats").innerHTML = D.porCat.map(function (c) {
  return '<a class="barra" href="' + c.url + '" target="_blank"><span>' + esc(c.nombre) + '</span><span class="t"><div style="width:' + (c.n / max * 100) + '%"></div></span><b>' + c.n + '</b></a>';
}).join("");
var maxT = Math.max.apply(null, D.registro.map(function (r) { return r.total; }).concat([1]));
$("graf").innerHTML = D.registro.slice(-12).map(function (r) {
  return '<div class="c" title="' + esc(r.nota) + '"><b>' + r.total + '</b><div style="height:' + (r.total / maxT * 110) + 'px"></div><span>' + r.fecha.slice(8) + "/" + r.fecha.slice(5, 7) + '</span></div>';
}).join("");
$("ult").innerHTML = D.ultimas.map(function (c) { return '<a href="' + c.url + '" target="_blank">' + esc(c.titulo) + '<span>' + esc(c.cat) + '</span></a>'; }).join("");
var ordenes = [
  ["✏️ Pedir cambios en una calculadora", "En la fábrica de calculadoras (ferranbarberidosil/calculadoras), en la calculadora pendiente de revisar ___ quiero cambiar: "],
  ["⚡ Hacer una tanda ahora", "Sigue FABRICA.md del repositorio ferranbarberidosil/calculadoras y haz una tanda ahora."],
  ["🎯 Priorizar un tema", "En la fábrica de calculadoras (ferranbarberidosil/calculadoras), sube a lo alto de cola.md calculadoras sobre: "],
  ["🌎 Calculadoras para otro país", "En la fábrica de calculadoras (ferranbarberidosil/calculadoras), añade a la cola versiones para México de las calculadoras que dependen del país, con fuentes oficiales."],
  ["📊 Analizar mis datos de Google", "He subido una exportación de Search Console a la carpeta datos/ de ferranbarberidosil/calculadoras. Analízala y reordena cola.md según lo que funciona."]
];
$("ordenes").innerHTML = ordenes.map(function (o, i) { return '<button class="orden" data-i="' + i + '">' + o[0] + '<span>copiar</span></button>'; }).join("");
$("ordenes").addEventListener("click", function (e) {
  var b = e.target.closest(".orden"); if (!b) return;
  var t = ordenes[+b.dataset.i][1];
  (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).catch(function () { window.prompt("Copia esta orden:", t); });
  $("toast").classList.add("ver"); setTimeout(function () { $("toast").classList.remove("ver"); }, 1800);
});
function tic() {
  var p = D.hora.split(":"), ahora = new Date(), obj = new Date();
  obj.setHours(+p[0], +p[1], 0, 0); if (obj <= ahora) obj.setDate(obj.getDate() + 1);
  var s = Math.floor((obj - ahora) / 1000), h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
  $("cuenta").textContent = [h, m, x].map(function (n) { return String(n).padStart(2, "0"); }).join(":");
}
tic(); setInterval(tic, 1000);
// ¿Está trabajando la fábrica? Se mira estado.json cada 30 s. Si lleva más de 90 min sin señales, se da por parada.
function mirarEstado() {
  fetch("../estado.json?t=" + Date.now(), { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (e) {
    var activa = e && e.trabajando && (Date.now() - new Date(e.latido).getTime()) < 90 * 60 * 1000;
    $("trabajando").hidden = !activa; $("proxima").hidden = !!activa;
    if (activa) {
      var h = new Date(e.inicio).toLocaleTimeString("es-ES", { hour: "2-digit", minute: "2-digit" });
      $("trab-txt").textContent = "Ha empezado a las " + h + ". Las calculadoras irán apareciendo en «Para revisar» de 5 en 5 (recarga la página para verlas).";
    }
  }).catch(function () {});
}
mirarEstado(); setInterval(mirarEstado, 30000);
</script>
</body>
</html>
"""

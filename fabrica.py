#!/usr/bin/env python3
"""
La fábrica: convierte las calculadoras de la carpeta calculadoras/ en la web
estática de la carpeta docs/ (lista para GitHub Pages).

Uso:
    python3 fabrica.py            # genera la web en docs/
    python3 fabrica.py --check    # solo revisa que las calculadoras estén bien
"""
import datetime
import html
import importlib.util
import json
import pathlib
import shutil
import sys

import config
from panel import generar_panel

RAIZ = pathlib.Path(__file__).parent
CARPETA_CALC = RAIZ / "calculadoras"
SALIDA = RAIZ / "docs"
ASSETS = RAIZ / "assets"

CLAVES_OBLIGATORIAS = ["slug", "titulo", "categoria", "descripcion", "intro", "campos", "calculo", "explicacion", "faq"]
TIPOS_CAMPO = {"numero", "fecha", "opciones", "texto"}
HOY = datetime.date.today().isoformat()


# ---------------------------------------------------------------- carga
def cargar_calculadoras():
    calcs = []
    for fichero in sorted(CARPETA_CALC.glob("*.py")):
        spec = importlib.util.spec_from_file_location(fichero.stem, fichero)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for c in getattr(mod, "CALCULADORAS", []):
            c["_fichero"] = fichero.name
            calcs.append(c)
    return calcs


def revisar(calcs):
    errores = []
    vistos = set()
    for c in calcs:
        nombre = c.get("slug", "?") + " (" + c["_fichero"] + ")"
        for k in CLAVES_OBLIGATORIAS:
            if not c.get(k):
                errores.append(f"{nombre}: falta '{k}'")
        if c.get("slug") in vistos:
            errores.append(f"{nombre}: slug repetido")
        vistos.add(c.get("slug"))
        if c.get("categoria") not in config.CATEGORIAS:
            errores.append(f"{nombre}: categoría desconocida '{c.get('categoria')}'")
        if len(c.get("descripcion", "")) > 160:
            errores.append(f"{nombre}: la descripción pasa de 160 caracteres (Google la corta)")
        ids = set()
        for campo in c.get("campos", []):
            if campo.get("tipo", "numero") not in TIPOS_CAMPO:
                errores.append(f"{nombre}: campo '{campo.get('id')}' con tipo desconocido")
            if campo.get("id") in ids:
                errores.append(f"{nombre}: campo '{campo.get('id')}' repetido")
            ids.add(campo.get("id"))
        for rel in c.get("relacionadas", []):
            if rel not in {x.get("slug") for x in calcs}:
                errores.append(f"{nombre}: relacionada '{rel}' no existe")
    return errores


# ---------------------------------------------------------------- plantillas
def esc(t):
    return html.escape(str(t), quote=True)


# Apartados con alguna calculadora publicada: los vacíos no salen en el menú.
CATS_ACTIVAS = None


def cabecera(titulo, descripcion, url, prefijo, extra_head=""):
    codigos = config.GOOGLE_VERIFICATION
    if isinstance(codigos, str):
        codigos = [codigos] if codigos else []
    verif = "".join(f'<meta name="google-site-verification" content="{esc(c)}">' for c in codigos)
    nav = "".join(
        f'<a href="{prefijo}categoria/{k}/">{esc(v[0])}</a>' for k, v in config.CATEGORIAS.items()
        if CATS_ACTIVAS is None or k in CATS_ACTIVAS
    )
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(descripcion)}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(descripcion)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:site_name" content="{esc(config.SITE_NAME)}">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(titulo)}">
<meta name="twitter:description" content="{esc(descripcion)}">
{verif}
<link rel="icon" href="{prefijo}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefijo}assets/estilos.css">
{extra_head}
{config.ANALYTICS_HTML}
</head>
<body>
<header class="cab">
  <div class="cab-in">
    <a class="logo" href="{prefijo}"><span class="logo-ico">=</span>{esc(config.SITE_NAME)}</a>
    <nav class="menu">{nav}</nav>
  </div>
</header>
"""


def pie(prefijo):
    año = datetime.date.today().year
    return f"""<footer class="pie">
  <div class="pie-in">
    <p><strong>{esc(config.SITE_NAME)}</strong> · Calculadoras gratis online.</p>
    <p class="nota">Los resultados son orientativos y no sustituyen el consejo de un profesional. Comprueba siempre los datos importantes con la fuente oficial o con tu entidad.</p>
    <p class="nota"><a href="{prefijo}sobre-la-web/">Sobre la web</a> · <a href="{prefijo}contacto/">Contacto</a> · <a href="{prefijo}politica-de-privacidad/">Política de privacidad y cookies</a></p>
    <p class="nota">© {año} {esc(config.SITE_NAME)}</p>
  </div>
</footer>
</body>
</html>
"""


def campo_html(c):
    tipo = c.get("tipo", "numero")
    cid = esc(c["id"])
    etiqueta = esc(c["etiqueta"])
    ayuda = f'<small>{esc(c["ayuda"])}</small>' if c.get("ayuda") else ""
    if tipo == "opciones":
        ops = "".join(
            f'<option value="{esc(v)}"{" selected" if str(v) == str(c.get("valor")) else ""}>{esc(t)}</option>'
            for v, t in c["opciones"]
        )
        control = f'<select id="{cid}" name="{cid}">{ops}</select>'
    elif tipo == "fecha":
        valor = c.get("valor", "")
        control = f'<input type="date" id="{cid}" name="{cid}" value="{esc(valor if valor != "hoy" else HOY)}" data-hoy="{"1" if valor == "hoy" else ""}">'
    elif tipo == "texto":
        ph = f' placeholder="{esc(c["ejemplo"])}"' if c.get("ejemplo") else ""
        control = f'<input type="text" autocomplete="off" id="{cid}" name="{cid}" value="{esc(c.get("valor", ""))}"{ph}>'
    else:
        attrs = f'type="number" inputmode="decimal" step="{esc(c.get("paso", "any"))}"'
        if "min" in c:
            attrs += f' min="{esc(c["min"])}"'
        if "max" in c:
            attrs += f' max="{esc(c["max"])}"'
        control = f'<input {attrs} id="{cid}" name="{cid}" value="{esc(c.get("valor", ""))}">'
        if c.get("unidad"):
            control = f'<div class="con-unidad">{control}<span>{esc(c["unidad"])}</span></div>'
    # "segun": cambia la etiqueta (o oculta el campo con None) según el valor de otro campo de opciones
    segun = ""
    if c.get("segun"):
        segun = f' data-segun="{esc(json.dumps(c["segun"], ensure_ascii=False))}"'
    return f'<label class="campo" for="{cid}"{segun}><span class="et">{etiqueta}</span>{control}{ayuda}</label>'


def pagina_calculadora(c, todas, borrador=False):
    # todas = calculadoras publicadas (las relacionadas solo enlazan a esas)
    prefijo = "../../" if borrador else "../"
    url = f"{config.BASE_URL}/{c['slug']}/"
    cat_nombre = config.CATEGORIAS[c["categoria"]][0]
    # Google muestra unos 60 caracteres: el "online y gratis" y el nombre de la web
    # solo se añaden si caben, para que el título no quede cortado.
    titulo_seo = c.get("titulo_seo") or c["titulo"]
    if not c.get("titulo_seo") and len(titulo_seo) <= 43:
        titulo_seo += " online y gratis"
    sufijo = f" | {config.SITE_NAME}"
    titulo_pag = titulo_seo + sufijo if len(titulo_seo + sufijo) <= 65 else titulo_seo

    faq_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": c["titulo"],
                "url": url,
                "description": c["descripcion"],
                "applicationCategory": "FinanceApplication" if c["categoria"] != "dia-a-dia" else "UtilitiesApplication",
                "operatingSystem": "Cualquiera",
                "inLanguage": "es",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}}
                    for p, r in c["faq"]
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": config.SITE_NAME, "item": config.BASE_URL + "/"},
                    {"@type": "ListItem", "position": 2, "name": cat_nombre, "item": f"{config.BASE_URL}/categoria/{c['categoria']}/"},
                    {"@type": "ListItem", "position": 3, "name": c["titulo"], "item": url},
                ],
            },
        ],
    }
    extra = f'<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>'
    if borrador:
        extra = '<meta name="robots" content="noindex, nofollow">'

    campos = "".join(campo_html(x) for x in c["campos"])
    faq = "".join(f"<details><summary>{esc(p)}</summary><p>{esc(r)}</p></details>" for p, r in c["faq"])

    por_slug = {x["slug"]: x for x in todas}
    rel_slugs = [s for s in c.get("relacionadas", []) if s in por_slug]
    for x in todas:  # completa con otras de la misma categoría
        if len(rel_slugs) >= 6:
            break
        if x["categoria"] == c["categoria"] and x["slug"] != c["slug"] and x["slug"] not in rel_slugs:
            rel_slugs.append(x["slug"])
    relacionadas = "".join(
        f'<a class="tarjeta" href="{prefijo}{s}/"><strong>{esc(por_slug[s]["titulo"])}</strong><span>{esc(por_slug[s]["descripcion"])}</span></a>'
        for s in rel_slugs[:6]
    )

    definicion = {
        "campos": [{"id": x["id"], "tipo": x.get("tipo", "numero")} for x in c["campos"]],
    }
    script = (
        "<script>window.CALC = " + json.dumps(definicion, ensure_ascii=False)
        + ";\nwindow.CALC.calcular = function (v) {\n" + c["calculo"].strip() + "\n};</script>\n"
        + f'<script src="{prefijo}assets/app.js"></script>'
    )

    aviso_borrador = ('<div class="borrador">📝 <strong>Borrador pendiente de revisar.</strong> '
                      'Esta calculadora todavía no está publicada: no sale en la web ni en Google.</div>') if borrador else ""
    return (
        cabecera(titulo_pag, c["descripcion"], url, prefijo, extra)
        + f"""<main class="contenedor">
  {aviso_borrador}<nav class="migas"><a href="{prefijo}">Inicio</a> › <a href="{prefijo}categoria/{c['categoria']}/">{esc(cat_nombre)}</a> › <span>{esc(c['titulo'])}</span></nav>
  <h1>{esc(c['titulo'])}</h1>
  <p class="intro">{esc(c['intro'])}</p>
  <section class="calc">
    <form class="campos" id="form" onsubmit="return false">{campos}</form>
    <div class="resultados" id="resultados" aria-live="polite"></div>
  </section>
  <article class="texto">
    {c['explicacion']}
    <h2>Preguntas frecuentes</h2>
    <div class="faq">{faq}</div>
  </article>
  <section class="relacionadas">
    <h2>Otras calculadoras que te pueden servir</h2>
    <div class="rejilla">{relacionadas}</div>
  </section>
</main>
{script}
"""
        + pie(prefijo)
    )


def tarjetas(calcs, prefijo):
    return "".join(
        f'<a class="tarjeta" href="{prefijo}{c["slug"]}/" data-buscar="{esc((c["titulo"] + " " + c["descripcion"] + " " + " ".join(c.get("palabras", []))).lower())}">'
        f'<strong>{esc(c["titulo"])}</strong><span>{esc(c["descripcion"])}</span></a>'
        for c in calcs
    )


# La portada solo muestra unas pocas por apartado; el buscador usa buscar.json con todas.
PORTADA_POR_CAT = 12


def indice_busqueda(calcs):
    return json.dumps([[c["slug"], c["titulo"], c["descripcion"], " ".join(c.get("palabras", []))] for c in calcs], ensure_ascii=False, separators=(",", ":"))


def pagina_portada(calcs):
    prefijo = ""
    secciones = ""
    for k, (nombre, desc) in config.CATEGORIAS.items():
        del_cat = [c for c in calcs if c["categoria"] == k]
        if not del_cat:
            continue
        mas = f'<p class="ver-todas"><a href="categoria/{k}/">Ver las {len(del_cat)} calculadoras de {esc(nombre.lower())} →</a></p>' if len(del_cat) > PORTADA_POR_CAT else ""
        secciones += f"""<section class="cat" id="{k}">
  <h2><a href="categoria/{k}/">{esc(nombre)}</a> <small>{len(del_cat)}</small></h2>
  <div class="rejilla">{tarjetas(del_cat[:PORTADA_POR_CAT], prefijo)}</div>
  {mas}
</section>"""
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": config.SITE_NAME, "url": config.BASE_URL + "/", "inLanguage": "es"}
    return (
        cabecera(f"Calculadoras online gratis | {config.SITE_NAME}", config.SITE_DESCRIPTION, config.BASE_URL + "/", prefijo,
                 f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
        + f"""<main class="contenedor">
  <section class="heroe">
    <h1>Calculadoras online gratis</h1>
    <p>{esc(config.SITE_DESCRIPTION)}</p>
    <input id="buscar" type="search" placeholder="Busca una calculadora: hipoteca, IVA, sueldo…" autocomplete="off">
    <p class="contador">{len(calcs)} calculadoras disponibles</p>
  </section>
  <section id="resultados" class="cat" hidden><h2>Resultados</h2><div class="rejilla"></div></section>
  <p id="sin-resultados" class="aviso" hidden>No hay ninguna calculadora con ese nombre todavía.</p>
  {secciones}
</main>
<script src="assets/buscar.js"></script>
"""
        + pie(prefijo)
    )


def pagina_categoria(clave, calcs):
    prefijo = "../../"
    nombre, desc = config.CATEGORIAS[clave]
    url = f"{config.BASE_URL}/categoria/{clave}/"
    return (
        cabecera(f"Calculadoras de {nombre.lower()} | {config.SITE_NAME}", desc, url, prefijo)
        + f"""<main class="contenedor">
  <nav class="migas"><a href="{prefijo}">Inicio</a> › <span>{esc(nombre)}</span></nav>
  <h1>Calculadoras de {esc(nombre.lower())}</h1>
  <p class="intro">{esc(desc)}</p>
  <div class="rejilla">{tarjetas(calcs, prefijo)}</div>
</main>
"""
        + pie(prefijo)
    )


def paginas_info():
    """Páginas de información que pide AdSense: privacidad, contacto y sobre la web."""
    sitio, correo = config.SITE_NAME, getattr(config, "CONTACTO_EMAIL", "")
    enlace = f'<a href="mailto:{esc(correo)}">{esc(correo)}</a>'
    return {
        "politica-de-privacidad": ("Política de privacidad y cookies", f"Cómo trata {sitio} tus datos, qué cookies usa y cómo puedes gestionarlas.", f"""
<p>Última actualización: {HOY}.</p>
<h2>Responsable</h2>
<p>{sitio} ({esc(config.BASE_URL)}) es una web personal de calculadoras gratuitas. Para cualquier cuestión sobre privacidad puedes escribir a {enlace}.</p>
<h2>Qué datos se recogen</h2>
<p>Las calculadoras funcionan en tu navegador: los números que escribes no se envían ni se guardan en ningún servidor. La web no tiene registro de usuarios ni formularios que recojan datos personales.</p>
<p>Si nos escribes por correo electrónico, usaremos tu dirección y tu mensaje solo para responderte, y no los cederemos a nadie.</p>
<h2>Cookies y publicidad</h2>
<p>Esta web muestra anuncios de Google AdSense. Google y sus socios usan cookies y tecnologías parecidas para mostrar anuncios, medir su rendimiento y, si lo aceptas, personalizarlos según tus visitas a esta y otras webs. Puedes ver cómo usa Google estos datos en <a href="https://policies.google.com/technologies/partner-sites?hl=es" rel="noopener">Cómo utiliza Google la información de los sitios que usan sus servicios</a>.</p>
<p>A los visitantes del Espacio Económico Europeo, el Reino Unido y Suiza se les muestra un aviso para aceptar o rechazar las cookies de publicidad antes de usarlas. Puedes cambiar tu elección en cualquier momento desde ese aviso, desactivar la publicidad personalizada en la <a href="https://adssettings.google.com/" rel="noopener">configuración de anuncios de Google</a> o borrar y bloquear las cookies desde la configuración de tu navegador.</p>
<h2>Estadísticas de visitas</h2>
<p>Usamos Google Analytics para saber cuántas personas visitan la web y qué calculadoras se usan más, de forma agregada. Google Analytics usa cookies propias; puedes bloquearlas desde tu navegador o con el <a href="https://tools.google.com/dlpage/gaoptout?hl=es" rel="noopener">complemento de inhabilitación de Google Analytics</a>.</p>
<h2>Tus derechos</h2>
<p>Puedes pedir el acceso, la rectificación o la supresión de los datos que tengamos sobre ti escribiendo a {enlace}. Si crees que no se han respetado tus derechos, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es/" rel="noopener">aepd.es</a>).</p>
"""),
        "contacto": ("Contacto", f"Cómo ponerte en contacto con {sitio} para avisar de un error o proponer una calculadora.", f"""
<p>¿Has encontrado un error en una calculadora, echas en falta alguna o quieres comentar algo? Escribe a {enlace}.</p>
<p>Si avisas de un error, indica qué calculadora es y qué datos pusiste: así es más fácil revisarlo. Intentamos responder a todos los mensajes, aunque a veces tardemos unos días.</p>
"""),
        "sobre-la-web": ("Sobre la web", f"Qué es {sitio}, cómo se hacen sus calculadoras y de dónde salen los datos.", f"""
<p>{sitio} es una colección de calculadoras gratuitas en español para el día a día: dinero, hipotecas, trabajo, compras, cocina, deporte, huerto, ciencia, matemáticas y mucho más. No hace falta registrarse y todo se calcula al momento en tu navegador.</p>
<h2>Quién está detrás</h2>
<p>{sitio} es un proyecto personal de Ferran. Nació para tener en un solo sitio las cuentas que todos hacemos alguna vez, como quitar el IVA a un precio, saber la cuota de una hipoteca, adaptar una receta o calcular el abono del huerto, explicadas con claridad y sin pedir datos a nadie.</p>
<h2>Qué encontrarás en cada calculadora</h2>
<ul>
<li>Un formulario con valores de ejemplo, para ver cómo funciona antes de poner tus números.</li>
<li>La fórmula que se usa y cómo interpretar el resultado.</li>
<li>Ejemplos resueltos y respuestas a las dudas más frecuentes.</li>
<li>Enlaces a calculadoras relacionadas, por si necesitas dar el siguiente paso.</li>
</ul>
<h2>Cómo se hacen las calculadoras</h2>
<p>Cada calculadora explica la fórmula que usa, pone un ejemplo resuelto y responde a las dudas más frecuentes. Antes de publicarla se prueba con sus valores de ejemplo y se comprueba un resultado a mano.</p>
<h2>De dónde salen los datos</h2>
<p>Cuando una calculadora depende de leyes, impuestos o cotizaciones, el texto indica la fuente oficial y el año. Aun así, los resultados son orientativos: para decisiones importantes, compruébalos con la fuente oficial o con un profesional.</p>
<p>Si ves algo que no cuadra, escríbenos a {enlace} y lo revisamos.</p>
"""),
    }


def pagina_info(slug, titulo, desc, cuerpo):
    prefijo = "../"
    return (
        cabecera(f"{titulo} | {config.SITE_NAME}", desc, f"{config.BASE_URL}/{slug}/", prefijo)
        + f"""<main class="contenedor texto-info">
  <nav class="migas"><a href="{prefijo}">Inicio</a> › <span>{esc(titulo)}</span></nav>
  <h1>{esc(titulo)}</h1>
  {cuerpo}
</main>
"""
        + pie(prefijo)
    )


def pagina_404():
    # En GitHub Pages el 404 se sirve desde cualquier ruta: usamos enlaces absolutos a la web.
    base = config.BASE_URL + "/"
    return (
        cabecera(f"Página no encontrada | {config.SITE_NAME}", config.SITE_DESCRIPTION, base, base)
        + f"""<main class="contenedor"><h1>Esta página no existe</h1>
<p class="intro">Puede que la calculadora haya cambiado de nombre. <a href="{base}">Vuelve a la portada</a> y búscala allí.</p></main>"""
        + pie(base)
    )


# ---------------------------------------------------------------- estado (para el panel)
def guardar_estado(trabajando):
    """Guarda si la fábrica está trabajando. El panel lo lee para cambiar la cuenta atrás por "Trabajando ahora"."""
    ahora = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    ruta = RAIZ / "estado.json"
    previo = json.loads(ruta.read_text()) if ruta.exists() else {}
    estado = {
        "trabajando": trabajando,
        "inicio": ahora if trabajando and not previo.get("trabajando") else previo.get("inicio", ahora),
        "latido": ahora,
    }
    ruta.write_text(json.dumps(estado, ensure_ascii=False, indent=1))
    if SALIDA.exists():
        shutil.copy(ruta, SALIDA / "estado.json")


# ---------------------------------------------------------------- generar
def escribir(ruta, contenido):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(contenido, encoding="utf-8")


def generar(todas):
    global CATS_ACTIVAS
    calcs = [c for c in todas if not c.get("revisar")]
    borradores = [c for c in todas if c.get("revisar")]
    CATS_ACTIVAS = {c["categoria"] for c in calcs}
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    SALIDA.mkdir()
    shutil.copytree(ASSETS, SALIDA / "assets")
    (SALIDA / ".nojekyll").write_text("")
    # Estos archivos los regenera siempre la fábrica: no editar docs/ a mano, se borra en cada tanda.
    if getattr(config, "DOMINIO", ""):
        (SALIDA / "CNAME").write_text(config.DOMINIO + "\n")
    if getattr(config, "ADS_TXT", ""):
        (SALIDA / "ads.txt").write_text(config.ADS_TXT.strip() + "\n")

    if (RAIZ / "estado.json").exists():
        shutil.copy(RAIZ / "estado.json", SALIDA / "estado.json")
    escribir(SALIDA / "index.html", pagina_portada(calcs))
    escribir(SALIDA / "buscar.json", indice_busqueda(calcs))
    escribir(SALIDA / "404.html", pagina_404())
    urls = [config.BASE_URL + "/"]
    for k in config.CATEGORIAS:
        del_cat = [c for c in calcs if c["categoria"] == k]
        if del_cat:
            escribir(SALIDA / "categoria" / k / "index.html", pagina_categoria(k, del_cat))
            urls.append(f"{config.BASE_URL}/categoria/{k}/")
    for slug, (tit, desc, cuerpo) in paginas_info().items():
        escribir(SALIDA / slug / "index.html", pagina_info(slug, tit, desc, cuerpo))
        urls.append(f"{config.BASE_URL}/{slug}/")
    for c in calcs:
        escribir(SALIDA / c["slug"] / "index.html", pagina_calculadora(c, calcs))
        urls.append(f"{config.BASE_URL}/{c['slug']}/")

    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += "".join(f"  <url><loc>{esc(u)}</loc><lastmod>{HOY}</lastmod></url>\n" for u in urls)
    sitemap += "</urlset>\n"
    escribir(SALIDA / "sitemap.xml", sitemap)
    for c in borradores:
        escribir(SALIDA / "revision" / c["slug"] / "index.html", pagina_calculadora(c, calcs, borrador=True))
    generar_panel(calcs, RAIZ, SALIDA, borradores)
    escribir(SALIDA / "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {config.BASE_URL}/sitemap.xml\n")
    return len(urls)


def main():
    if "--empezar" in sys.argv or "--terminar" in sys.argv:
        guardar_estado("--empezar" in sys.argv)
        print("Estado: trabajando" if "--empezar" in sys.argv else "Estado: parada")
        return
    calcs = cargar_calculadoras()
    errores = revisar(calcs)
    if errores:
        print("Hay errores en las calculadoras:")
        for e in errores:
            print("  -", e)
        sys.exit(1)
    print(f"OK: {len(calcs)} calculadoras revisadas.")
    if "--check" in sys.argv:
        return
    if (RAIZ / "estado.json").exists() and json.loads((RAIZ / "estado.json").read_text()).get("trabajando"):
        guardar_estado(True)  # sigue trabajando: actualiza el latido
    n = generar(calcs)
    pendientes = [c["slug"] for c in calcs if c.get("revisar")]
    print(f"Web generada en docs/ con {n} páginas publicadas (sitemap incluido).")
    if pendientes:
        print(f"{len(pendientes)} calculadoras esperando revisión en docs/revision/: " + ", ".join(pendientes))


if __name__ == "__main__":
    main()

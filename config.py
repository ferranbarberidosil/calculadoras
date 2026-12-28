# Configuración de la web. Cambia estos valores antes de publicar.

# Nombre que aparece en la cabecera y en los títulos de Google.
SITE_NAME = "TodoCalcula"

# Dirección donde estará publicada la web, SIN barra final.
# En GitHub Pages suele ser: https://TU-USUARIO.github.io/NOMBRE-DEL-REPO
BASE_URL = "https://todocalcula.es"

# Frase corta que describe la web (portada y Google).
SITE_DESCRIPTION = (
    "Calculadoras gratis y fáciles de usar: interés compuesto, hipoteca, "
    "sueldo, IVA, porcentajes y muchas más. Resultados al instante."
)

# Opcional: código de verificación de Google Search Console (solo el valor de content="...").
GOOGLE_VERIFICATION = ["Dv6xvDxVQlCAI9dudIEacAI39-YhVdl2e_jHFaYptcU", "JyV6hObiXQV8N-3PkbTpngsbShdsyUMxR4qOWP5-2Do"]

# Opcional: fragmento HTML de analítica (por ejemplo GoatCounter, que es gratis).
ANALYTICS_HTML = """<!-- Google AdSense -->
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5716834931644496" crossorigin="anonymous"></script>
<!-- Google Tag Manager -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-PST27B33"></script>
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-2L1GVHGWY6"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-2L1GVHGWY6');
</script>"""

# Dominio propio: la fábrica crea el archivo CNAME en docs/ con este valor.
DOMINIO = "todocalcula.es"

# Contenido de ads.txt (AdSense). La fábrica lo copia a docs/ads.txt.
ADS_TXT = "google.com, pub-5716834931644496, DIRECT, f08c47fec0942fa0"

# Categorías: clave -> (nombre visible, descripción)
CATEGORIAS = {
    "ahorro-e-inversion": ("Ahorro e inversión", "Calculadoras gratis de ahorro e inversión: interés compuesto, cuánto ahorrar al mes, rentabilidad, inflación, fondos, dividendos e indicadores de bolsa."),
    "prestamos-e-hipotecas": ("Préstamos e hipotecas", "Calculadoras gratis de hipotecas y préstamos: cuota mensual, intereses, TAE, tabla de amortización, amortizar anticipadamente y tarjetas de crédito."),
    "trabajo-y-sueldo": ("Trabajo y sueldo", "Calculadoras gratis de trabajo y sueldo: sueldo por hora, pagas extra, horas extra, vacaciones, subidas salariales y coste de un empleado."),
    "compras-y-negocio": ("Compras y negocio", "Calculadoras gratis para compras y negocio: IVA, descuentos, porcentajes, márgenes, precio de venta, punto de equilibrio y métricas de clientes."),
    "dia-a-dia": ("Día a día", "Calculadoras gratis para el día a día: gasolina, electricidad, días entre fechas, edad, propinas, alquiler, mudanzas y otras cuentas de casa."),
    "matematicas": ("Matemáticas", "Calculadoras de matemáticas gratis, con la fórmula: regla de tres, porcentajes, fracciones, ecuaciones, áreas, volúmenes, estadística y notas medias."),
    "conversores": ("Conversores", "Conversores de unidades gratis: temperatura, distancia, peso, volumen, velocidad, pulgadas, tamaños de archivo y medidas antiguas, al instante."),
    "ciencia": ("Ciencia", "Calculadoras de física y química gratis: movimiento, fuerzas, energía, gases, disoluciones, calor, ondas y electricidad, con la fórmula explicada."),
    "tecnologia-e-informatica": ("Tecnología e informática", "Calculadoras de tecnología gratis: redes y subredes, almacenamiento, tiempos de descarga, pantallas, consumo de equipos y utilidades para programar."),
    "cocina-y-recetas": ("Cocina y recetas", "Calculadoras de cocina gratis: adapta recetas y moldes, raciones por persona, tiempos de cocción, panadería, conversión de medidas y conservación."),
    "deporte-y-entrenamiento": ("Deporte y entrenamiento", "Calculadoras de deporte gratis: ritmo de carrera, fuerza y 1RM, ciclismo, natación, calorías quemadas, montaña y marcadores deportivos."),
    "jardin-y-campo": ("Jardín y campo", "Calculadoras de jardín y campo gratis: riego, abono, huerto, césped, siembra, leña, animales de granja y trabajos en la finca, con medidas reales."),
}

# Panel de la fábrica (docs/fabrica/)
FABRICA_HORA = "03:17"   # hora a la que se ejecuta la tanda automática
FABRICA_TANDA = 15       # calculadoras por tanda
REPO_URL = "https://github.com/ferranbarberidosil/calculadoras"

# Correo de contacto que sale en las páginas de contacto y privacidad.
CONTACTO_EMAIL = "ferranbarberi@gmail.com"

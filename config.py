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
    "ahorro-e-inversion": ("Ahorro e inversión", "Calcula cuánto crecerá tu dinero, cuánto ahorrar y la rentabilidad de tus inversiones."),
    "prestamos-e-hipotecas": ("Préstamos e hipotecas", "Cuotas, intereses, TAE y amortizaciones de hipotecas, préstamos y tarjetas."),
    "trabajo-y-sueldo": ("Trabajo y sueldo", "Sueldo por hora, pagas, horas extra, vacaciones y subidas salariales."),
    "compras-y-negocio": ("Compras y negocio", "IVA, descuentos, porcentajes, márgenes y punto de equilibrio."),
    "dia-a-dia": ("Día a día", "Gasolina, electricidad, fechas, edad, propinas y otras cuentas cotidianas."),
    "matematicas": ("Matemáticas", "Regla de tres, fracciones, ecuaciones, áreas, volúmenes y notas medias."),
    "conversores": ("Conversores", "Convierte temperaturas, distancias, pesos, pulgadas y tamaños de archivo."),
    "ciencia": ("Ciencia", "Física y química: movimiento, fuerzas, gases, disoluciones, calor y ondas."),
    "tecnologia-e-informatica": ("Tecnología e informática", "Redes, almacenamiento, pantallas, consumo de equipos y herramientas para programadores."),
    "cocina-y-recetas": ("Cocina y recetas", "Adapta recetas, moldes y raciones, tiempos de cocción, panadería y conservación."),
    "deporte-y-entrenamiento": ("Deporte y entrenamiento", "Fuerza, running, ciclismo, natación, montaña y marcadores deportivos."),
    "jardin-y-campo": ("Jardín y campo", "Riego, abono, huerto, césped, leña, animales de granja y trabajos en la finca."),
}

# Panel de la fábrica (docs/fabrica/)
FABRICA_HORA = "03:17"   # hora a la que se ejecuta la tanda automática
FABRICA_TANDA = 15       # calculadoras por tanda
REPO_URL = "https://github.com/ferranbarberidosil/calculadoras"

# Correo de contacto que sale en las páginas de contacto y privacidad.
CONTACTO_EMAIL = "ferranbarberi@gmail.com"

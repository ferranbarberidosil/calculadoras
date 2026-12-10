# Configuración de la web. Cambia estos valores antes de publicar.

# Nombre que aparece en la cabecera y en los títulos de Google.
SITE_NAME = "CalculaYa"

# Dirección donde estará publicada la web, SIN barra final.
# En GitHub Pages suele ser: https://TU-USUARIO.github.io/NOMBRE-DEL-REPO
BASE_URL = "https://ferranbarberidosil.github.io/calculadoras"

# Frase corta que describe la web (portada y Google).
SITE_DESCRIPTION = (
    "Calculadoras gratis y fáciles de usar: interés compuesto, hipoteca, "
    "sueldo, IVA, porcentajes y muchas más. Resultados al instante."
)

# Opcional: código de verificación de Google Search Console (solo el valor de content="...").
GOOGLE_VERIFICATION = "Dv6xvDxVQlCAI9dudIEacAI39-YhVdl2e_jHFaYptcU"

# Opcional: fragmento HTML de analítica (por ejemplo GoatCounter, que es gratis).
ANALYTICS_HTML = ""

# Categorías: clave -> (nombre visible, descripción)
CATEGORIAS = {
    "ahorro-e-inversion": ("Ahorro e inversión", "Calcula cuánto crecerá tu dinero, cuánto ahorrar y la rentabilidad de tus inversiones."),
    "prestamos-e-hipotecas": ("Préstamos e hipotecas", "Cuotas, intereses, TAE y amortizaciones de hipotecas, préstamos y tarjetas."),
    "trabajo-y-sueldo": ("Trabajo y sueldo", "Sueldo por hora, pagas, horas extra, vacaciones y subidas salariales."),
    "compras-y-negocio": ("Compras y negocio", "IVA, descuentos, porcentajes, márgenes y punto de equilibrio."),
    "dia-a-dia": ("Día a día", "Gasolina, electricidad, fechas, edad, propinas y otras cuentas cotidianas."),
    "matematicas": ("Matemáticas", "Regla de tres, fracciones, ecuaciones, áreas, volúmenes y notas medias."),
    "conversores": ("Conversores", "Convierte temperaturas, distancias, pesos, pulgadas y tamaños de archivo."),
}

# Panel de la fábrica (docs/fabrica/)
FABRICA_HORA = "03:17"   # hora a la que se ejecuta la tanda automática
FABRICA_TANDA = 15       # calculadoras por tanda
REPO_URL = "https://github.com/ferranbarberidosil/calculadoras"

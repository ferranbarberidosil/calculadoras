CALCULADORAS = [
    {
        "slug": "celsius-fahrenheit",
        "titulo": "Conversor de grados Celsius a Fahrenheit",
        "titulo_seo": "Convertir grados Celsius a Fahrenheit (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte temperaturas de grados Celsius a Fahrenheit y de Fahrenheit a Celsius, con Kelvin incluido. Al instante.",
        "palabras": ["temperatura", "grados", "fahrenheit", "celsius", "kelvin"],
        "intro": "Escribe la temperatura y elige en qué escala está.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura", "valor": 25, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "c", "opciones": [("c", "Grados Celsius (°C)"), ("f", "Grados Fahrenheit (°F)")]},
        ],
        "calculo": r"""
var c = v.de === "c" ? v.t : (v.t - 32) * 5 / 9;
var f = c * 9 / 5 + 32;
return v.de === "c"
  ? [["En Fahrenheit", f.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " °F", "texto"], ["En Kelvin", (c + 273.15).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " K", "texto"]]
  : [["En Celsius", c.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " °C", "texto"], ["En Kelvin", (c + 273.15).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " K", "texto"]];
""",
        "explicacion": """
<h2>Fórmulas de conversión</h2>
<code class="formula">°F = °C × 9/5 + 32 · °C = (°F − 32) × 5/9 · K = °C + 273,15</code>
<p>Algunas referencias: el agua se congela a 0 °C (32 °F) y hierve a 100 °C (212 °F). La temperatura del cuerpo es de unos 37 °C (98,6 °F).</p>
""",
        "faq": [
            ("¿Cuántos grados Celsius son 100 °F?", "Unos 37,8 °C."),
            ("¿A qué temperatura coinciden las dos escalas?", "A −40: −40 °C son exactamente −40 °F."),
        ],
        "relacionadas": ["km-millas", "kg-libras"],
    },
    {
        "slug": "km-millas",
        "titulo": "Conversor de kilómetros a millas",
        "categoria": "conversores",
        "descripcion": "Convierte kilómetros a millas y millas a kilómetros. También km/h a mph para velocidades.",
        "palabras": ["millas", "kilometros", "mph", "km/h", "distancia"],
        "intro": "Escribe la cantidad y elige si son kilómetros o millas. Sirve igual para velocidades (km/h y mph).",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 10, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "km", "opciones": [("km", "Kilómetros (o km/h)"), ("mi", "Millas (o mph)")]},
        ],
        "calculo": r"""
var K = 1.609344;
return v.de === "km"
  ? [["En millas", v.x / K, "num"], ["En metros", v.x * 1000, "num"]]
  : [["En kilómetros", v.x * K, "num"], ["En metros", v.x * K * 1000, "num"]];
""",
        "explicacion": """
<h2>Equivalencia</h2>
<p>Una milla terrestre equivale exactamente a 1,609344 kilómetros, y un kilómetro son unas 0,621 millas.</p>
<code class="formula">millas = km / 1,609344 · km = millas × 1,609344</code>
""",
        "faq": [
            ("¿Cuántos km son una maratón en millas?", "Una maratón son 42,195 km, es decir, unas 26,2 millas."),
            ("¿Es igual la milla náutica?", "No. La milla náutica mide 1,852 km y se usa en navegación marítima y aérea."),
        ],
        "relacionadas": ["velocidad-media", "celsius-fahrenheit"],
    },
    {
        "slug": "kg-libras",
        "titulo": "Conversor de kilos a libras",
        "categoria": "conversores",
        "descripcion": "Convierte kilogramos a libras y libras a kilogramos, con onzas incluidas. Rápido y exacto.",
        "palabras": ["libras", "kilos", "lb", "onzas", "peso"],
        "intro": "Escribe el peso y elige si está en kilos o en libras.",
        "campos": [
            {"id": "x", "etiqueta": "Peso", "valor": 70, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "kg", "opciones": [("kg", "Kilogramos (kg)"), ("lb", "Libras (lb)")]},
        ],
        "calculo": r"""
var L = 0.45359237;
return v.de === "kg"
  ? [["En libras", v.x / L, "num"], ["En onzas", v.x / L * 16, "num"]]
  : [["En kilos", v.x * L, "num"], ["En gramos", v.x * L * 1000, "num"]];
""",
        "explicacion": """
<h2>Equivalencia</h2>
<p>Una libra equivale exactamente a 0,45359237 kg, y un kilo son unas 2,2046 libras. Una libra tiene 16 onzas.</p>
<code class="formula">libras = kg / 0,45359237</code>
""",
        "faq": [
            ("¿Cuántos kilos son 100 libras?", "Unos 45,36 kg."),
        ],
        "relacionadas": ["km-millas", "cm-pulgadas"],
    },
    {
        "slug": "cm-pulgadas",
        "titulo": "Conversor de centímetros a pulgadas",
        "categoria": "conversores",
        "descripcion": "Convierte centímetros a pulgadas y pulgadas a centímetros. También en pies, útil para alturas y medidas.",
        "palabras": ["pulgadas", "centimetros", "pies", "inch", "altura"],
        "intro": "Escribe la medida y elige la unidad en la que está.",
        "campos": [
            {"id": "x", "etiqueta": "Medida", "valor": 30, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "cm", "opciones": [("cm", "Centímetros"), ("in", "Pulgadas"), ("ft", "Pies")]},
        ],
        "calculo": r"""
var cm = v.de === "cm" ? v.x : v.de === "in" ? v.x * 2.54 : v.x * 30.48;
var pulg = cm / 2.54, pies = Math.floor(pulg / 12), resto = pulg - pies * 12;
return [["En centímetros", cm, "num"], ["En pulgadas", pulg, "num"], ["En pies", cm / 30.48, "num"], ["En pies y pulgadas", pies + " ft " + resto.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " in", "texto"]];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>Una pulgada mide exactamente 2,54 cm, y un pie tiene 12 pulgadas (30,48 cm).</p>
<code class="formula">pulgadas = cm / 2,54 · cm = pulgadas × 2,54</code>
""",
        "faq": [
            ("¿Cuánto mide 5 pies y 10 pulgadas en cm?", "70 pulgadas × 2,54 = 177,8 cm."),
        ],
        "relacionadas": ["pulgadas-pantalla", "kg-libras"],
    },
    {
        "slug": "pulgadas-pantalla",
        "titulo": "Calculadora de pulgadas de pantalla a centímetros",
        "titulo_seo": "Cuántos cm mide una tele de 55 pulgadas: calculadora de pantallas",
        "categoria": "conversores",
        "descripcion": "Calcula el ancho y el alto en centímetros de una tele, monitor o móvil a partir de sus pulgadas y su formato (16:9, 21:9…).",
        "palabras": ["television", "tele", "monitor", "pulgadas pantalla", "medidas tv"],
        "intro": "Las pulgadas de una pantalla miden la diagonal. Pon las pulgadas y el formato para saber cuánto ocupa de ancho y de alto.",
        "campos": [
            {"id": "p", "etiqueta": "Tamaño de la pantalla", "valor": 55, "unidad": "pulgadas", "min": 1, "paso": 1},
            {"id": "f", "etiqueta": "Formato", "tipo": "opciones", "valor": "16:9",
             "opciones": [("16:9", "16:9 (teles y la mayoría de monitores)"), ("21:9", "21:9 (monitores ultrapanorámicos)"), ("16:10", "16:10 (portátiles y monitores)"), ("4:3", "4:3 (tablets y pantallas antiguas)")]},
        ],
        "calculo": r"""
var r = String(v.f).split(":"), w = +r[0], h = +r[1];
var diag = v.p * 2.54, k = diag / Math.sqrt(w * w + h * h);
return [["Ancho de la pantalla", (w * k).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " cm", "texto"], ["Alto de la pantalla", (h * k).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " cm", "texto"], ["Diagonal", diag.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " cm", "texto"], ["Distancia de visión recomendada (aprox.)", (diag * 1.2 / 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " – " + (diag * 1.6 / 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " m", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calculan las medidas</h2>
<p>Las pulgadas indican la diagonal de la parte visible de la pantalla (1 pulgada = 2,54 cm). Con el formato (por ejemplo 16:9) y el teorema de Pitágoras se obtienen el ancho y el alto.</p>
<p>El televisor entero mide algo más por el marco y el pie. Mira la ficha técnica si necesitas la medida exacta para un mueble.</p>
""",
        "faq": [
            ("¿Cuántos cm mide una tele de 55 pulgadas?", "En formato 16:9, la pantalla mide unos 121,8 cm de ancho y 68,5 cm de alto (139,7 cm de diagonal)."),
            ("¿A qué distancia me siento?", "Para 4K, una referencia habitual es entre 1 y 1,5 veces la diagonal. Es orientativo y depende de tu gusto."),
        ],
        "relacionadas": ["cm-pulgadas", "area-figuras"],
    },
    {
        "slug": "mb-gb",
        "titulo": "Conversor de MB, GB y TB",
        "categoria": "conversores",
        "descripcion": "Convierte entre KB, MB, GB y TB al instante, en binario (1.024) y en decimal (1.000), como cuentan los fabricantes.",
        "palabras": ["megas", "gigas", "teras", "almacenamiento", "bytes"],
        "intro": "Escribe la cantidad y elige su unidad. Te la damos en todas las demás.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 1, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": 3, "opciones": [(1, "KB"), (2, "MB"), (3, "GB"), (4, "TB")]},
            {"id": "base", "etiqueta": "Sistema", "tipo": "opciones", "valor": 1024, "opciones": [(1024, "Binario: 1 GB = 1.024 MB (Windows)"), (1000, "Decimal: 1 GB = 1.000 MB (fabricantes, macOS)")]},
        ],
        "calculo": r"""
var bytes = v.x * Math.pow(v.base, v.u);
var f = function (n) { return (bytes / Math.pow(v.base, n)).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
return [["En MB", f(2) + " MB", "texto"], ["En KB", f(1) + " KB", "texto"], ["En GB", f(3) + " GB", "texto"], ["En TB", f(4) + " TB", "texto"]];
""",
        "explicacion": """
<h2>¿1.000 o 1.024?</h2>
<p>Los fabricantes de discos y memorias cuentan en decimal (1 GB = 1.000 MB), mientras que Windows cuenta en binario (1 GB = 1.024 MB). Por eso un disco de 1 TB aparece en Windows como unos 931 GB: no falta espacio, solo cambia la forma de contarlo.</p>
""",
        "faq": [
            ("¿Cuántos MB tiene 1 GB?", "1.024 MB en binario o 1.000 MB en decimal."),
        ],
        "relacionadas": ["cm-pulgadas"],
    },
]

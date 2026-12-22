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
{
        "slug": "tiempo-descarga",
        "titulo": "Calculadora de tiempo de descarga",
        "titulo_seo": "¿Cuánto tarda en descargarse? Calculadora de tiempo de descarga",
        "categoria": "conversores",
        "descripcion": "Calcula cuánto tarda en descargarse un archivo, juego o película según su tamaño y la velocidad de tu fibra o de tus datos móviles.",
        "palabras": ["descarga", "tiempo de descarga", "megas", "mbps", "fibra", "velocidad internet", "cuanto tarda", "gb"],
        "intro": "Escribe el tamaño del archivo y la velocidad de tu conexión (la que pone en tu tarifa o en un test de velocidad).",
        "campos": [
            {"id": "t", "etiqueta": "Tamaño del archivo", "valor": 50, "min": 0, "paso": "any"},
            {"id": "ut", "etiqueta": "Unidad del tamaño", "tipo": "opciones", "valor": "gb", "opciones": [("mb", "MB"), ("gb", "GB"), ("tb", "TB")]},
            {"id": "vel", "etiqueta": "Velocidad de la conexión", "valor": 300, "min": 0, "paso": "any"},
            {"id": "uv", "etiqueta": "Unidad de la velocidad", "tipo": "opciones", "valor": "mbps", "opciones": [("mbps", "Mbps (megabits por segundo, como en las tarifas)"), ("mbs", "MB/s (megabytes por segundo, como en los navegadores)"), ("gbps", "Gbps")]},
        ],
        "calculo": r"""
if (!(v.vel > 0)) return "Escribe una velocidad mayor que cero.";
var mb = v.t * (v.ut === "mb" ? 1 : v.ut === "gb" ? 1000 : 1000000);
var mbs = v.uv === "mbps" ? v.vel / 8 : v.uv === "mbs" ? v.vel : v.vel * 1000 / 8;
var fmt = function (s) {
  s = Math.round(s);
  var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
  return (h ? h + " h " : "") + (h || m ? m + " min " : "") + x + " s";
};
var seg = mb / mbs;
return [["Tiempo de descarga (teórico)", fmt(seg), "texto"], ["Tiempo real aproximado (al 85 % de la velocidad)", fmt(seg / 0.85), "texto"], ["Velocidad en MB/s", mbs, "num"], ["Tamaño en MB", mb, "num"]];
""",
        "explicacion": """
<h2>Megabits y megabytes</h2>
<p>Las tarifas de internet se miden en <strong>megabits por segundo (Mbps)</strong>, pero los archivos se miden en <strong>megabytes (MB)</strong>. Un byte tiene 8 bits, así que una fibra de 300 Mbps descarga como mucho 37,5 MB por segundo.</p>
<code class="formula">tiempo (s) = tamaño en MB / (velocidad en Mbps / 8)</code>
<p>El tiempo teórico supone que la conexión va siempre a tope. En la práctica, el wifi, otros dispositivos conectados y el servidor de descarga la reducen, por eso damos también un tiempo realista al 85 % de la velocidad. Tomamos 1 GB = 1.000 MB, como hacen las tiendas de juegos y los fabricantes.</p>
""",
        "faq": [
            ("¿Cuánto tarda en descargarse 1 GB con fibra de 300 Mb?", "Unos 27 segundos en teoría (1.000 MB / 37,5 MB/s), y algo más de medio minuto en la práctica."),
            ("¿Por qué mi descarga va más lenta que mi tarifa?", "Por el wifi, por otros aparatos conectados o porque el servidor limita la velocidad. Con cable suele ir más cerca de lo contratado."),
            ("¿Qué diferencia hay entre Mbps y MB/s?", "Mbps son megabits y MB/s megabytes. Para pasar de Mbps a MB/s, divide entre 8."),
        ],
        "relacionadas": ["mb-gb", "datos-moviles", "velocidad-media"],
    },
    {
        "slug": "datos-moviles",
        "titulo": "Calculadora de consumo de datos móviles",
        "titulo_seo": "¿Cuántos datos móviles gasto? Calculadora de gigas al mes",
        "categoria": "conversores",
        "descripcion": "Calcula cuántos gigas de datos móviles gastas al mes viendo vídeos, en redes sociales, con música y en videollamadas, y qué tarifa te conviene.",
        "palabras": ["datos moviles", "gigas", "consumo de datos", "tarifa movil", "cuantos gb necesito", "megas", "videollamada"],
        "intro": "Indica cuántos minutos al día usas cada cosa con datos móviles (sin contar el tiempo con wifi).",
        "campos": [
            {"id": "vid", "etiqueta": "Vídeo (YouTube, Netflix…)", "valor": 30, "min": 0, "paso": 5, "unidad": "min/día"},
            {"id": "cal", "etiqueta": "Calidad del vídeo", "tipo": "opciones", "valor": "sd", "opciones": [("bj", "Baja (360p)"), ("sd", "Normal (480p)"), ("hd", "HD (720p)"), ("fhd", "Full HD (1080p)")]},
            {"id": "red", "etiqueta": "Redes sociales con vídeo (Instagram, TikTok…)", "valor": 60, "min": 0, "paso": 5, "unidad": "min/día"},
            {"id": "mus", "etiqueta": "Música o pódcast en streaming", "valor": 30, "min": 0, "paso": 5, "unidad": "min/día"},
            {"id": "vc", "etiqueta": "Videollamadas", "valor": 10, "min": 0, "paso": 5, "unidad": "min/día"},
            {"id": "web", "etiqueta": "Navegar, correo y mensajería", "valor": 60, "min": 0, "paso": 5, "unidad": "min/día"},
        ],
        "calculo": r"""
var q = { bj: 0.3, sd: 0.7, hd: 1.5, fhd: 3 }[v.cal];
var gbDia = (v.vid * q + v.red * 0.7 + v.mus * 0.07 + v.vc * 0.5 + v.web * 0.06) / 60;
var mes = gbDia * 30;
var tarifas = [5, 10, 20, 30, 50, 100], rec = "Datos ilimitados";
for (var i = 0; i < tarifas.length; i++) if (mes * 1.2 <= tarifas[i]) { rec = tarifas[i] + " GB al mes o más"; break; }
return [["Datos al mes", mes.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " GB", "texto"], ["Datos al día", (gbDia * 1000).toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " MB", "texto"], ["Tarifa recomendada (con un 20 % de margen)", rec, "texto"], ["Lo que más gasta", [["vídeo", v.vid * q], ["redes sociales", v.red * 0.7], ["música", v.mus * 0.07], ["videollamadas", v.vc * 0.5], ["navegar y mensajería", v.web * 0.06]].sort(function (a, b) { return b[1] - a[1]; })[0][0], "texto"]];
""",
        "explicacion": """
<h2>Cuántos datos gasta cada cosa</h2>
<p>Usamos estos consumos medios por hora de uso:</p>
<ul>
<li><strong>Vídeo:</strong> 0,3 GB en calidad baja, 0,7 GB en 480p, 1,5 GB en HD y unos 3 GB en Full HD.</li>
<li><strong>Redes sociales con vídeo</strong> (TikTok, Instagram, Reels): unos 0,7 GB.</li>
<li><strong>Videollamadas:</strong> unos 0,5 GB.</li>
<li><strong>Música o pódcast:</strong> unos 70 MB.</li>
<li><strong>Navegar, correo y mensajería:</strong> unos 60 MB.</li>
</ul>
<code class="formula">GB al mes = Σ (minutos al día / 60 × GB por hora) × 30</code>
<p>Son medias: cada app comprime de forma distinta y muchas suben la calidad si la conexión es buena. Para gastar menos, baja la calidad del vídeo en los ajustes de la app, activa el ahorro de datos y descarga series y música con wifi. Tu móvil te dice lo que has gastado en Ajustes → Datos móviles.</p>
""",
        "faq": [
            ("¿Cuántos datos gasta una hora de YouTube?", "En 480p, unos 0,7 GB; en HD (720p), alrededor de 1,5 GB, y en 1080p unos 3 GB."),
            ("¿Cuántos datos gasta TikTok?", "Es de las apps que más gastan: alrededor de 0,7 GB por hora, porque carga vídeos sin parar."),
            ("¿Cuántos gigas necesito al mes?", "Si usas el móvil sobre todo para mensajería y redes con wifi en casa, 10-20 GB suelen bastar. Si ves vídeo a diario fuera de casa, mejor 50 GB o ilimitados."),
        ],
        "relacionadas": ["mb-gb", "tiempo-descarga", "consumo-electrico"],
    },
{
        "slug": "numeros-romanos",
        "titulo": "Conversor de números romanos",
        "titulo_seo": "Convertir números romanos a arábigos (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte números normales a números romanos y números romanos a normales, del 1 al 3.999, con la explicación paso a paso.",
        "palabras": ["numeros romanos", "romanos", "convertir romanos", "siglo", "mmxxvi", "numeracion romana"],
        "intro": "Escribe un número (por ejemplo 2026) o un número romano (por ejemplo MMXXVI) y lo convertimos al otro sistema.",
        "campos": [
            {"id": "t", "etiqueta": "Número o número romano", "tipo": "texto", "valor": "2026", "ejemplo": "2026 o MMXXVI"},
        ],
        "calculo": r"""
var s = String(v.t).trim().toUpperCase();
if (!s) return "Escribe un número o un número romano.";
var val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1], sim = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"];
var aRom = function (n) { var r = "", p = []; for (var i = 0; i < val.length; i++) while (n >= val[i]) { r += sim[i]; n -= val[i]; p.push(sim[i] + " (" + val[i] + ")"); } return [r, p.join(" + ")]; };
if (/^\d+$/.test(s)) {
  var n = parseInt(s, 10);
  if (n < 1 || n > 3999) return "Los números romanos clásicos van del 1 al 3.999.";
  var r = aRom(n);
  return [["En números romanos", r[0], "texto"], ["Desglose", r[1], "texto"]];
}
if (!/^[MDCLXVI]+$/.test(s)) return "Solo se admiten cifras (0-9) o las letras romanas I, V, X, L, C, D y M.";
var m = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 }, tot = 0;
for (var i = 0; i < s.length; i++) { var a = m[s[i]], b = m[s[i + 1]] || 0; tot += a < b ? -a : a; }
if (tot < 1 || tot > 3999 || aRom(tot)[0] !== s) return "«" + s + "» no es un número romano bien escrito." + (tot >= 1 && tot <= 3999 ? " Quizá quisiste escribir " + aRom(tot)[0] + " (" + tot + ")." : "");
return [["En números arábigos", tot, "int"], ["Desglose", aRom(tot)[1], "texto"]];
""",
        "explicacion": """
<h2>Cómo se escriben los números romanos</h2>
<p>Se usan siete letras: <strong>I</strong> (1), <strong>V</strong> (5), <strong>X</strong> (10), <strong>L</strong> (50), <strong>C</strong> (100), <strong>D</strong> (500) y <strong>M</strong> (1.000).</p>
<ul>
<li>Los símbolos se suman de izquierda a derecha, de mayor a menor: XVI = 10 + 5 + 1 = 16.</li>
<li>Si un símbolo menor va delante de uno mayor, se resta: IV = 4, IX = 9, XL = 40, XC = 90, CD = 400 y CM = 900.</li>
<li>I, X, C y M se pueden repetir hasta tres veces seguidas; V, L y D nunca se repiten.</li>
</ul>
<p>Con estas reglas se llega hasta el 3.999 (MMMCMXCIX). Para números mayores se usaba una raya encima que multiplica por mil, pero hoy apenas se usa. La calculadora comprueba además que el número romano esté bien escrito: por ejemplo, IIII o VX no son correctos.</p>
""",
        "faq": [
            ("¿Cómo se escribe 2026 en números romanos?", "MMXXVI: MM (2.000) + XX (20) + VI (6)."),
            ("¿Qué siglo es el XXI?", "El siglo 21, que va del año 2001 al 2100."),
            ("¿Por qué no existe el cero en números romanos?", "Los romanos no tenían un símbolo para el cero: su sistema servía para contar y no lo necesitaban."),
        ],
        "relacionadas": ["mb-gb", "potencias", "dia-de-la-semana"],
    },
    {
        "slug": "metros-pies",
        "titulo": "Conversor de metros a pies",
        "titulo_seo": "Convertir metros a pies y pies a metros",
        "categoria": "conversores",
        "descripcion": "Convierte metros a pies y pies a metros al instante, con pies y pulgadas, yardas y metros cuadrados a pies cuadrados.",
        "palabras": ["metros a pies", "pies a metros", "feet", "ft", "yardas", "altura en pies", "pies cuadrados"],
        "intro": "Escribe la medida y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Medida", "valor": 10, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "m", "opciones": [("m", "Metros"), ("ft", "Pies"), ("yd", "Yardas"), ("m2", "Metros cuadrados"), ("ft2", "Pies cuadrados")]},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d === undefined ? 3 : d }); };
if (v.de === "m2") return [["En pies cuadrados", f(v.x / 0.09290304, 2) + " ft²", "texto"], ["En yardas cuadradas", f(v.x / 0.83612736, 2) + " yd²", "texto"]];
if (v.de === "ft2") return [["En metros cuadrados", f(v.x * 0.09290304, 2) + " m²", "texto"], ["En yardas cuadradas", f(v.x / 9, 2) + " yd²", "texto"]];
var m = v.de === "m" ? v.x : v.de === "ft" ? v.x * 0.3048 : v.x * 0.9144;
var pies = m / 0.3048, ent = Math.floor(pies), pulg = (pies - ent) * 12;
if (pulg >= 11.95) { ent++; pulg = 0; }
return [["En metros", f(m) + " m", "texto"], ["En pies", f(pies) + " ft", "texto"], ["En pies y pulgadas", ent + " ft " + f(pulg, 1) + " in", "texto"], ["En yardas", f(m / 0.9144) + " yd", "texto"]];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>Desde el acuerdo internacional de 1959, un pie mide exactamente <strong>0,3048 metros</strong> (30,48 cm). Un pie tiene 12 pulgadas y una yarda, 3 pies (0,9144 m).</p>
<code class="formula">pies = metros / 0,3048 · metros = pies × 0,3048</code>
<p>Para superficies, un pie cuadrado son 0,09290304 m², así que 1 m² equivale a unos 10,76 ft². Es útil para entender anuncios de pisos en Estados Unidos o las alturas de vuelo de los aviones, que se dan en pies.</p>
""",
        "faq": [
            ("¿Cuántos pies son 1 metro?", "Unos 3,281 pies (3 pies y 3,4 pulgadas)."),
            ("¿Cuánto es 6 pies en metros?", "1,8288 m, es decir, casi 1,83 m."),
            ("¿Cuántos metros son 30.000 pies de altura?", "9.144 m. Es una altura de crucero típica de un avión comercial."),
        ],
        "relacionadas": ["cm-pulgadas", "km-millas", "area-figuras"],
    },
    {
        "slug": "litros-galones",
        "titulo": "Conversor de litros a galones",
        "titulo_seo": "Convertir litros a galones (EE. UU. e imperial) y al revés",
        "categoria": "conversores",
        "descripcion": "Convierte litros a galones estadounidenses e imperiales y al revés. También en onzas líquidas y cuartos.",
        "palabras": ["litros a galones", "galones a litros", "galon", "gallon", "onzas liquidas", "galon americano", "galon imperial"],
        "intro": "Escribe la cantidad y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 10, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "l", "opciones": [("l", "Litros"), ("us", "Galones de EE. UU."), ("uk", "Galones imperiales (Reino Unido)"), ("oz", "Onzas líquidas de EE. UU.")]},
        ],
        "calculo": r"""
var US = 3.785411784, UK = 4.54609, OZ = 0.0295735295625;
var l = v.de === "l" ? v.x : v.de === "us" ? v.x * US : v.de === "uk" ? v.x * UK : v.x * OZ;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 3 }); };
return [["En litros", f(l) + " L", "texto"], ["En galones de EE. UU.", f(l / US) + " gal", "texto"], ["En galones imperiales", f(l / UK) + " gal", "texto"], ["En onzas líquidas de EE. UU.", f(l / OZ) + " fl oz", "texto"], ["En cuartos de galón de EE. UU.", f(l / US * 4) + " qt", "texto"]];
""",
        "explicacion": """
<h2>Dos galones distintos</h2>
<p>Hay dos galones y no miden lo mismo:</p>
<ul>
<li><strong>Galón de EE. UU.</strong>: 3,785411784 litros. Es el que se usa en Estados Unidos y en algunos países de Latinoamérica para la gasolina.</li>
<li><strong>Galón imperial</strong>: 4,54609 litros. Se usa en Reino Unido, Canadá y otros países de la Commonwealth.</li>
</ul>
<code class="formula">galones EE. UU. = litros / 3,7854 · litros = galones × 3,7854</code>
<p>Un galón de EE. UU. tiene 4 cuartos y 128 onzas líquidas (cada una, unos 29,57 ml).</p>
""",
        "faq": [
            ("¿Cuántos litros tiene un galón?", "El galón de EE. UU. tiene 3,785 litros y el imperial, 4,546 litros."),
            ("¿Cuántos galones son 20 litros?", "Unos 5,28 galones de EE. UU. o 4,4 galones imperiales."),
            ("¿Cuántos litros son 5 galones?", "18,93 litros si son galones de EE. UU. y 22,73 litros si son imperiales."),
        ],
        "relacionadas": ["consumo-combustible", "kg-libras", "km-millas"],
    },
{
        "slug": "gramos-tazas-cocina",
        "titulo": "Conversor de gramos a tazas y cucharadas",
        "titulo_seo": "Gramos a tazas y cucharadas: conversor para recetas",
        "categoria": "conversores",
        "descripcion": "Convierte gramos a tazas, cucharadas y cucharaditas (y al revés) para harina, azúcar, mantequilla, arroz, leche y otros ingredientes.",
        "palabras": ["gramos a tazas", "tazas a gramos", "cucharadas", "cucharadita", "receta", "harina", "azucar", "medidas cocina", "cup"],
        "intro": "Elige el ingrediente, escribe la cantidad y la unidad en la que está. Cada ingrediente pesa distinto, por eso una taza de harina no pesa lo mismo que una de azúcar.",
        "campos": [
            {"id": "ing", "etiqueta": "Ingrediente", "tipo": "opciones", "valor": "harina", "opciones": [("harina", "Harina de trigo"), ("azucar", "Azúcar blanco"), ("glas", "Azúcar glas"), ("moreno", "Azúcar moreno"), ("mantequilla", "Mantequilla"), ("arroz", "Arroz crudo"), ("cacao", "Cacao en polvo"), ("avena", "Copos de avena"), ("almendra", "Almendra molida"), ("miel", "Miel"), ("aceite", "Aceite"), ("leche", "Leche o agua")]},
            {"id": "x", "etiqueta": "Cantidad", "valor": 250, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "g", "opciones": [("g", "Gramos"), ("taza", "Tazas"), ("cs", "Cucharadas soperas"), ("cc", "Cucharaditas"), ("ml", "Mililitros")]},
        ],
        "calculo": r"""
var gTaza = { harina: 125, azucar: 200, glas: 120, moreno: 220, mantequilla: 227, arroz: 185, cacao: 100, avena: 90, almendra: 100, miel: 340, aceite: 216, leche: 240 }[v.ing];
var tazas = v.u === "g" ? v.x / gTaza : v.u === "taza" ? v.x : v.u === "cs" ? v.x / 16 : v.u === "cc" ? v.x / 48 : v.x / 240;
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var frac = function (t) {
  var e = Math.floor(t), r = t - e, fr = [[0, ""], [0.25, "¼"], [1 / 3, "⅓"], [0.5, "½"], [2 / 3, "⅔"], [0.75, "¾"], [1, ""]], b = fr[0];
  fr.forEach(function (p) { if (Math.abs(p[0] - r) < Math.abs(b[0] - r)) b = p; });
  if (b[0] === 1) { e++; b = fr[0]; }
  return (e || !b[1] ? e + " " : "") + b[1] + (Math.abs(b[0] - r) > 0.04 ? " (aprox.)" : "");
};
return [["En gramos", f(tazas * gTaza, 0) + " g", "texto"], ["En tazas", f(tazas, 2) + " tazas (≈ " + frac(tazas).trim() + ")", "texto"], ["En cucharadas soperas", f(tazas * 16, 1), "texto"], ["En cucharaditas", f(tazas * 48, 1), "texto"], ["En mililitros (volumen)", f(tazas * 240, 0) + " ml", "texto"]];
""",
        "explicacion": """
<h2>Cómo se convierte</h2>
<p>Las tazas y las cucharas miden <strong>volumen</strong>, y los gramos miden <strong>peso</strong>. Para pasar de uno a otro hay que saber cuánto pesa una taza de cada ingrediente. Usamos la taza americana de recetas (240 ml), la cucharada sopera de 15 ml (16 por taza) y la cucharadita de 5 ml (48 por taza).</p>
<p>Pesos aproximados de una taza: harina 125 g, azúcar blanco 200 g, azúcar glas 120 g, azúcar moreno (prensado) 220 g, mantequilla 227 g, arroz 185 g, cacao 100 g, avena 90 g, almendra molida 100 g, miel 340 g, aceite 216 g y leche o agua 240 g.</p>
<code class="formula">tazas = gramos / gramos por taza</code>
<p>Son valores medios: la harina pesa más si se aprieta en la taza y menos si se tamiza. Para repostería, donde la precisión importa, lo más fiable es pesar con una báscula de cocina.</p>
""",
        "faq": [
            ("¿Cuántos gramos de harina tiene una taza?", "Unos 125 g si se echa con cuchara y se enrasa sin apretar."),
            ("¿Cuántos gramos son una taza de azúcar?", "Unos 200 g de azúcar blanco, 220 g de azúcar moreno y 120 g de azúcar glas."),
            ("¿Cuántos gramos tiene una cucharada?", "Depende del ingrediente: una cucharada sopera rasa de azúcar pesa unos 12-13 g y una de harina, unos 8 g."),
        ],
        "relacionadas": ["kg-libras", "litros-galones", "regla-de-tres"],
    },
    {
        "slug": "km-h-a-nudos",
        "titulo": "Conversor de velocidad: km/h, nudos, m/s y mph",
        "titulo_seo": "Convertir km/h a nudos, m/s y millas por hora",
        "categoria": "conversores",
        "descripcion": "Convierte velocidades entre kilómetros por hora, nudos, metros por segundo y millas por hora. Útil para el viento, barcos y aviones.",
        "palabras": ["nudos", "km/h", "m/s", "mph", "velocidad del viento", "nudos a km/h", "metros por segundo"],
        "intro": "Escribe la velocidad y elige la unidad en la que está.",
        "campos": [
            {"id": "x", "etiqueta": "Velocidad", "valor": 100, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "kmh", "opciones": [("kmh", "Kilómetros por hora (km/h)"), ("kn", "Nudos (kn)"), ("ms", "Metros por segundo (m/s)"), ("mph", "Millas por hora (mph)")]},
        ],
        "calculo": r"""
var k = { kmh: 1, kn: 1.852, ms: 3.6, mph: 1.609344 }[v.de], kmh = v.x * k;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
var bf = [1, 6, 12, 20, 29, 39, 50, 62, 75, 89, 103, 118], b = 0;
while (b < bf.length && kmh >= bf[b]) b++;
return [["En km/h", f(kmh) + " km/h", "texto"], ["En nudos", f(kmh / 1.852) + " kn", "texto"], ["En m/s", f(kmh / 3.6) + " m/s", "texto"], ["En mph", f(kmh / 1.609344) + " mph", "texto"], ["Si es viento: escala Beaufort", "Fuerza " + b, "texto"]];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>Un <strong>nudo</strong> es una milla náutica por hora, y una milla náutica mide exactamente 1.852 m. Por eso 1 nudo = 1,852 km/h. Se usa en navegación, aviación y en los partes de viento.</p>
<ul>
<li>1 m/s = 3,6 km/h</li>
<li>1 mph (milla terrestre por hora) = 1,609344 km/h</li>
<li>1 nudo = 1,852 km/h ≈ 0,514 m/s</li>
</ul>
<code class="formula">nudos = km/h / 1,852 · m/s = km/h / 3,6</code>
<p>Si la velocidad es la del viento, te indicamos también su fuerza en la escala de Beaufort (de 0, calma, a 12, huracán, a partir de 118 km/h).</p>
""",
        "faq": [
            ("¿Cuántos km/h es un nudo?", "1,852 km/h."),
            ("¿Cuántos km/h son 20 nudos?", "37,04 km/h, que en la escala Beaufort es fuerza 5 (brisa fresca)."),
            ("¿Por qué se usan nudos en el mar?", "Porque la milla náutica equivale a un minuto de arco de latitud, lo que facilita los cálculos de navegación con cartas."),
        ],
        "relacionadas": ["velocidad-media", "km-millas", "ritmo-carrera"],
    },
    {
        "slug": "hectareas-metros",
        "titulo": "Conversor de hectáreas a metros cuadrados",
        "titulo_seo": "Convertir hectáreas a metros cuadrados, áreas, acres y fanegas",
        "categoria": "conversores",
        "descripcion": "Convierte hectáreas a metros cuadrados, áreas, kilómetros cuadrados, acres y fanegas, y al revés. Para fincas, parcelas y terrenos.",
        "palabras": ["hectareas", "metros cuadrados", "fanegas", "acres", "areas", "superficie terreno", "parcela", "finca"],
        "intro": "Escribe la superficie y elige su unidad. Te la damos en todas las demás.",
        "campos": [
            {"id": "x", "etiqueta": "Superficie", "valor": 1, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "ha", "opciones": [("ha", "Hectáreas"), ("m2", "Metros cuadrados"), ("a", "Áreas"), ("km2", "Kilómetros cuadrados"), ("ac", "Acres"), ("fan", "Fanegas (de Castilla)")]},
        ],
        "calculo": r"""
var m = { ha: 10000, m2: 1, a: 100, km2: 1000000, ac: 4046.8564224, fan: 6439.56 }, m2 = v.x * m[v.u];
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
return [["En metros cuadrados", f(m2, 2) + " m²", "texto"], ["En hectáreas", f(m2 / 10000, 4) + " ha", "texto"], ["En áreas", f(m2 / 100, 2) + " a", "texto"], ["En kilómetros cuadrados", f(m2 / 1e6, 6) + " km²", "texto"], ["En acres", f(m2 / 4046.8564224, 4) + " acres", "texto"], ["En fanegas de Castilla", f(m2 / 6439.56, 4) + " fanegas", "texto"], ["En campos de fútbol (105 × 68 m)", f(m2 / 7140, 2), "texto"]];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<ul>
<li>1 hectárea (ha) = 100 áreas = <strong>10.000 m²</strong> (un cuadrado de 100 × 100 m).</li>
<li>1 área (a) = 100 m².</li>
<li>1 km² = 100 hectáreas.</li>
<li>1 acre = 4.046,86 m² (unas 0,405 ha).</li>
<li>1 fanega de Castilla (marco real) = 6.439,56 m².</li>
</ul>
<code class="formula">m² = hectáreas × 10.000</code>
<p><strong>Ojo con la fanega:</strong> es una medida tradicional que cambia de una comarca a otra. En muchos sitios mide entre unos 3.000 y 7.000 m², así que si tu escritura o tu catastro usan fanegas locales, consulta cuánto mide en tu zona. Las medidas oficiales (catastro y registro) se expresan en metros cuadrados o hectáreas.</p>
""",
        "faq": [
            ("¿Cuántos metros cuadrados tiene una hectárea?", "10.000 m²."),
            ("¿Cuántas hectáreas son 1.000 m²?", "0,1 hectáreas."),
            ("¿Cuántos metros tiene una fanega?", "La fanega de Castilla tiene 6.439,56 m², pero varía mucho según la región."),
        ],
        "relacionadas": ["area-figuras", "metros-pies", "rentabilidad-alquiler"],
    },
{
        "slug": "kw-a-cv",
        "titulo": "Conversor de kW a CV (y de CV a kW)",
        "titulo_seo": "Convertir kW a CV, caballos de vapor y hp",
        "categoria": "conversores",
        "descripcion": "Convierte la potencia de un coche o un motor entre kilovatios (kW), caballos de vapor (CV) y caballos ingleses (hp). Con la fórmula exacta.",
        "palabras": ["kw a cv", "cv a kw", "caballos de vapor", "hp", "potencia coche", "kilovatios", "caballos"],
        "intro": "Escribe la potencia y elige la unidad en la que está.",
        "campos": [
            {"id": "x", "etiqueta": "Potencia", "valor": 100, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "kw", "opciones": [("kw", "Kilovatios (kW)"), ("cv", "Caballos de vapor (CV)"), ("hp", "Caballos ingleses (hp)")]},
        ],
        "calculo": r"""
var w = v.x * { kw: 1000, cv: 735.49875, hp: 745.69987 }[v.de];
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
return [["En kW", f(w / 1000) + " kW", "texto"], ["En CV", f(w / 735.49875) + " CV", "texto"], ["En hp", f(w / 745.69987) + " hp", "texto"], ["En vatios", f(w) + " W", "texto"]];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<ul>
<li><strong>1 CV</strong> (caballo de vapor métrico, el que se usa en España y Europa) = 735,49875 W, es decir, 0,7355 kW.</li>
<li><strong>1 kW</strong> = 1,35962 CV.</li>
<li><strong>1 hp</strong> (horsepower, el caballo inglés de las fichas de EE. UU. y Reino Unido) = 745,7 W, algo más que un CV.</li>
</ul>
<code class="formula">CV = kW × 1,35962 · kW = CV × 0,73550</code>
<p>En la ficha técnica y en el permiso de circulación la potencia oficial aparece en kW. Por ejemplo, un coche de 100 kW tiene unos 136 CV.</p>
<p>Ojo: los <strong>caballos fiscales</strong> (CVF), que se usan para el impuesto de circulación, no son lo mismo. Se calculan con la cilindrada y el número de cilindros, no con la potencia real.</p>
""",
        "faq": [
            ("¿Cuántos CV son 100 kW?", "Unos 135,96 CV, que se suelen redondear a 136 CV."),
            ("¿Cuántos kW son 150 CV?", "110,32 kW."),
            ("¿Es lo mismo CV que hp?", "No exactamente: 1 hp equivale a 1,0139 CV. Un motor de 300 hp tiene unos 304 CV."),
        ],
        "relacionadas": ["consumo-electrico", "coste-coche-electrico-vs-gasolina", "km-h-a-nudos"],
    },
{
        "slug": "bar-psi",
        "titulo": "Conversor de presión de neumáticos: bar, psi y kPa",
        "titulo_seo": "Convertir bar a psi y kPa: presión de neumáticos",
        "categoria": "conversores",
        "descripcion": "Convierte la presión de los neumáticos o de un compresor entre bar, psi, kPa, atmósferas y kg/cm². Útil en la gasolinera y para la bici.",
        "palabras": ["bar a psi", "psi a bar", "presion neumaticos", "kpa", "presion ruedas", "kg/cm2", "atmosferas"],
        "intro": "Escribe la presión y elige la unidad en la que está.",
        "campos": [
            {"id": "x", "etiqueta": "Presión", "valor": 2.2, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "bar", "opciones": [("bar", "Bar"), ("psi", "Psi (libras por pulgada cuadrada)"), ("kpa", "Kilopascales (kPa)"), ("atm", "Atmósferas (atm)"), ("kg", "Kilos por centímetro cuadrado (kg/cm²)")]},
        ],
        "calculo": r"""
var bar = v.x * { bar: 1, psi: 1 / 14.5037738, kpa: 0.01, atm: 1.01325, kg: 0.980665 }[v.de];
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
return [["En bar", f(bar, 2) + " bar", "texto"], ["En psi", f(bar * 14.5037738, 1) + " psi", "texto"], ["En kPa", f(bar * 100, 0) + " kPa", "texto"], ["En atmósferas", f(bar / 1.01325, 2) + " atm", "texto"], ["En kg/cm²", f(bar / 0.980665, 2) + " kg/cm²", "texto"]];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<ul>
<li><strong>1 bar</strong> = 100 kPa = 14,504 psi.</li>
<li><strong>1 psi</strong> = 0,0689 bar = 6,895 kPa.</li>
<li><strong>1 atm</strong> = 1,01325 bar. <strong>1 kg/cm²</strong> = 0,98067 bar.</li>
</ul>
<code class="formula">psi = bar × 14,504 · bar = psi / 14,504</code>
<p>Los manómetros de las gasolineras en España marcan en bar, pero muchos coches americanos, bicis y compresores usan psi. La presión recomendada para tu coche viene en una pegatina en el marco de la puerta del conductor, en la tapa del depósito o en el manual, y se mide con los neumáticos en frío.</p>
""",
        "faq": [
            ("¿Cuántos psi son 2,2 bar?", "Unos 31,9 psi, que se suelen redondear a 32 psi."),
            ("¿Cuántos bar son 35 psi?", "2,41 bar."),
            ("¿Es lo mismo bar que kg/cm²?", "Casi: 1 kg/cm² son 0,98 bar, así que en la práctica se usan como equivalentes en los neumáticos."),
        ],
        "relacionadas": ["kw-a-cv", "consumo-combustible", "km-millas"],
    },
    {
        "slug": "talla-zapatos",
        "titulo": "Conversor de tallas de zapatos: EU, UK, US y cm",
        "titulo_seo": "Equivalencia de tallas de zapatos EU, US, UK y centímetros",
        "categoria": "conversores",
        "descripcion": "Convierte tu talla de zapatos entre la europea (EU), la británica (UK) y la estadounidense (US) de hombre y de mujer, o calcúlala midiendo tu pie en cm.",
        "palabras": ["talla zapatos", "talla us", "talla uk", "talla europea", "conversion tallas", "largo del pie", "zapatillas"],
        "intro": "Escribe tu talla o el largo de tu pie y elige en qué sistema está.",
        "campos": [
            {"id": "x", "etiqueta": "Talla o medida", "valor": 42, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "eu", "opciones": [("eu", "Talla europea (EU)"), ("uk", "Talla británica (UK)"), ("usm", "Talla de EE. UU. de hombre"), ("usw", "Talla de EE. UU. de mujer"), ("cm", "Largo del pie en cm")]},
        ],
        "calculo": r"""
// largo de la horma en cm
var h = { eu: v.x / 1.5, cm: v.x + 1.5, uk: (v.x + 25) / 3 * 2.54, usm: (v.x + 24) / 3 * 2.54, usw: (v.x + 22.5) / 3 * 2.54 }[v.de];
if (!(h > 10 && h < 40)) return "Esa talla no parece correcta: revisa el número y el sistema.";
var med = function (x) { return (Math.round(x * 2) / 2).toLocaleString("es-ES"); };
var uk = 3 * h / 2.54 - 25, r = [["Talla europea (EU)", med(h * 1.5), "texto"], ["Largo del pie", (h - 1.5).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " cm", "texto"]];
if (uk >= 1) r.push(["Talla UK", med(uk), "texto"], ["Talla US de hombre", med(uk + 1), "texto"], ["Talla US de mujer", med(uk + 2.5), "texto"]);
else r.push(["Tallas UK y US", "Es una talla infantil: en UK y EE. UU. usan otra escala para niños", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se relacionan las tallas</h2>
<p>Todas las tallas se basan en el largo de la horma del zapato, que es aproximadamente el largo del pie más 1,5 cm de holgura:</p>
<ul>
<li><strong>Europea (EU)</strong>: se mide en puntos de París (2/3 de cm). Talla EU = largo de la horma en cm × 1,5.</li>
<li><strong>Británica (UK)</strong>: se mide en tercios de pulgada. Talla UK = largo de la horma en pulgadas × 3 − 25.</li>
<li><strong>EE. UU.</strong>: la de hombre suele ser la UK + 1, y la de mujer, la UK + 2,5 (o la de hombre + 1,5).</li>
</ul>
<code class="formula">EU = (pie en cm + 1,5) × 1,5</code>
<p>Ejemplo: un pie de 26,5 cm corresponde a una talla EU 42, UK 8, US 9 de hombre y US 10,5 de mujer.</p>
<p>Las equivalencias son aproximadas: cada marca tiene su propia tabla y puede variar media talla. Para acertar, mide tu pie de pie sobre un papel, desde el talón hasta el dedo más largo, y compara con la tabla de la marca.</p>
""",
        "faq": [
            ("¿Qué talla US es un 42 europeo?", "Un 9 de hombre o un 10,5 de mujer, aproximadamente."),
            ("¿Qué talla europea es un 7 de EE. UU. de mujer?", "Más o menos un 37,5 o un 38, según la marca."),
            ("¿Cómo mido mi pie?", "Ponte de pie sobre un folio con la pared detrás del talón, marca la punta del dedo más largo y mide en cm. Hazlo por la tarde, cuando el pie está algo más hinchado."),
        ],
        "relacionadas": ["cm-pulgadas", "metros-pies", "kg-libras"],
    },
{
        "slug": "pies-cuadrados-metros",
        "titulo": "Conversor de pies cuadrados a metros cuadrados",
        "titulo_seo": "Convertir pies cuadrados (sq ft) a metros cuadrados y al revés",
        "categoria": "conversores",
        "descripcion": "Convierte pies cuadrados (sq ft) a metros cuadrados y al revés, también yardas y pulgadas cuadradas. Para pisos, planos y anuncios de EE. UU.",
        "palabras": ["pies cuadrados", "metros cuadrados", "sq ft", "ft2", "square feet", "yardas cuadradas", "superficie", "m2"],
        "intro": "Escribe la superficie y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Superficie", "valor": 1000, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "ft2", "opciones": [("ft2", "Pies cuadrados (sq ft)"), ("m2", "Metros cuadrados (m²)"), ("yd2", "Yardas cuadradas (sq yd)"), ("in2", "Pulgadas cuadradas (sq in)")]},
        ],
        "calculo": r"""
var k = { ft2: 0.09290304, m2: 1, yd2: 0.83612736, in2: 0.00064516 }, m2 = v.x * k[v.u];
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
return [["En metros cuadrados", f(m2, 2) + " m²", "texto"], ["En pies cuadrados", f(m2 / 0.09290304, 2) + " ft²", "texto"], ["En yardas cuadradas", f(m2 / 0.83612736, 2) + " yd²", "texto"], ["En pulgadas cuadradas", f(m2 / 0.00064516, 0) + " in²", "texto"]];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<ul>
<li>1 pie = 0,3048 m exactos, así que <strong>1 pie cuadrado = 0,09290304 m²</strong>.</li>
<li>1 m² = 10,7639 pies cuadrados.</li>
<li>1 yarda cuadrada = 9 pies cuadrados = 0,8361 m².</li>
<li>1 pulgada cuadrada = 6,4516 cm².</li>
</ul>
<code class="formula">m² = pies² × 0,0929 · pies² = m² × 10,7639</code>
<p>Ejemplo: un apartamento de 1.000 sq ft en un anuncio de EE. UU. tiene unos 92,9 m². Un truco para calcularlo de cabeza: divide los pies cuadrados entre 10 y quita un 7 %.</p>
""",
        "faq": [
            ("¿Cuántos metros cuadrados son 1.000 pies cuadrados?", "92,90 m²."),
            ("¿Cuántos pies cuadrados tiene un metro cuadrado?", "10,76 pies cuadrados."),
            ("¿Por qué no basta con multiplicar por 0,3048?", "Porque 0,3048 es la equivalencia de longitud. En una superficie hay que elevarla al cuadrado: 0,3048 × 0,3048 = 0,0929."),
        ],
        "relacionadas": ["metros-pies", "hectareas-metros", "area-figuras", "cm-pulgadas"],
    },
    {
        "slug": "onzas-gramos",
        "titulo": "Conversor de onzas a gramos (y onzas líquidas a ml)",
        "titulo_seo": "Convertir onzas a gramos, onzas troy y onzas líquidas a ml",
        "categoria": "conversores",
        "descripcion": "Convierte onzas a gramos y al revés: onza común, onza troy (oro y plata) y onzas líquidas de EE. UU. y Reino Unido a mililitros.",
        "palabras": ["onzas", "gramos", "oz", "onza troy", "onzas liquidas", "fl oz", "ml", "libras"],
        "intro": "Escribe la cantidad y elige su unidad. Las de peso se convierten entre sí, y las de volumen, entre sí.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 8, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "oz", "opciones": [("oz", "Onzas (oz, peso)"), ("ozt", "Onzas troy (oz t, metales preciosos)"), ("g", "Gramos"), ("lb", "Libras"), ("floz", "Onzas líquidas de EE. UU. (fl oz)"), ("flozuk", "Onzas líquidas del Reino Unido"), ("ml", "Mililitros")]},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var peso = { oz: 28.349523125, ozt: 31.1034768, g: 1, lb: 453.59237 }, vol = { floz: 29.5735295625, flozuk: 28.4130625, ml: 1 };
if (peso[v.u]) { var g = v.x * peso[v.u]; return [["En gramos", f(g, 2) + " g", "texto"], ["En onzas", f(g / 28.349523125, 3) + " oz", "texto"], ["En onzas troy", f(g / 31.1034768, 3) + " oz t", "texto"], ["En libras", f(g / 453.59237, 4) + " lb", "texto"], ["En kilos", f(g / 1000, 4) + " kg", "texto"]]; }
var ml = v.x * vol[v.u];
return [["En mililitros", f(ml, 2) + " ml", "texto"], ["En onzas líquidas de EE. UU.", f(ml / 29.5735295625, 3) + " fl oz", "texto"], ["En onzas líquidas del Reino Unido", f(ml / 28.4130625, 3) + " fl oz (UK)", "texto"], ["En tazas de EE. UU. (8 fl oz)", f(ml / 236.5882365, 3), "texto"], ["En litros", f(ml / 1000, 4) + " l", "texto"]];
""",
        "explicacion": """
<h2>Las distintas onzas</h2>
<ul>
<li><strong>Onza común (oz)</strong>, la de las recetas y los envases: 28,3495 g. Una libra tiene 16 onzas (453,59 g).</li>
<li><strong>Onza troy (oz t)</strong>, la del precio del oro y la plata: 31,1035 g, un 10 % más que la común.</li>
<li><strong>Onza líquida de EE. UU. (fl oz)</strong>, una medida de volumen: 29,5735 ml. Una taza estadounidense son 8 fl oz (236,6 ml).</li>
<li><strong>Onza líquida del Reino Unido</strong>: 28,4131 ml.</li>
</ul>
<code class="formula">gramos = onzas × 28,3495 · ml = fl oz × 29,5735</code>
<p>Las onzas de peso y las de volumen no se pueden convertir entre sí sin saber la densidad. Solo en el agua coinciden casi: una onza líquida de agua pesa unos 29,6 g.</p>
""",
        "faq": [
            ("¿Cuántos gramos tiene una onza?", "28,35 gramos la onza común; 31,10 gramos la onza troy que se usa para el oro."),
            ("¿Cuántos ml son 8 onzas líquidas?", "236,6 ml con la onza de EE. UU., que es una taza."),
            ("¿Cuántas onzas tiene un kilo?", "35,27 onzas comunes."),
        ],
        "relacionadas": ["kg-libras", "gramos-tazas-cocina", "litros-galones", "precio-por-kilo"],
    },
    {
        "slug": "millas-nauticas-km",
        "titulo": "Conversor de millas náuticas a kilómetros",
        "titulo_seo": "Millas náuticas a kilómetros y millas terrestres (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte millas náuticas a kilómetros, metros y millas terrestres, y al revés. Una milla náutica son exactamente 1.852 metros.",
        "palabras": ["millas nauticas", "km", "kilometros", "milla nautica", "nm", "millas terrestres", "navegacion", "aviacion"],
        "intro": "Escribe la distancia y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Distancia", "valor": 10, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "nm", "opciones": [("nm", "Millas náuticas (NM)"), ("km", "Kilómetros"), ("mi", "Millas terrestres"), ("m", "Metros")]},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var m = v.x * { nm: 1852, km: 1000, mi: 1609.344, m: 1 }[v.u];
return [["En millas náuticas", f(m / 1852, 3) + " NM", "texto"], ["En kilómetros", f(m / 1000, 3) + " km", "texto"], ["En millas terrestres", f(m / 1609.344, 3) + " mi", "texto"], ["En metros", f(m, 1) + " m", "texto"]];
""",
        "explicacion": """
<h2>Cuánto mide una milla náutica</h2>
<p>La milla náutica es la unidad de distancia que se usa en navegación marítima y aérea. Desde 1929 mide por convenio internacional <strong>exactamente 1.852 metros</strong>. Viene de la longitud de un minuto de arco de latitud sobre la Tierra, por eso es tan cómoda con las cartas náuticas: un grado de latitud son 60 millas.</p>
<code class="formula">km = millas náuticas × 1,852 · millas náuticas = km / 1,852</code>
<p>No hay que confundirla con la milla terrestre (la de las carreteras de EE. UU. y el Reino Unido), que mide 1.609,344 m. Una milla náutica equivale a 1,151 millas terrestres.</p>
<p>La velocidad en millas náuticas por hora es el <strong>nudo</strong>: un barco a 10 nudos recorre 10 millas náuticas (18,52 km) en una hora.</p>
""",
        "faq": [
            ("¿Cuántos kilómetros son una milla náutica?", "1,852 km, es decir, 1.852 metros exactos."),
            ("¿Cuántas millas náuticas son 100 km?", "53,996 millas náuticas, casi 54."),
            ("¿Qué diferencia hay entre milla náutica y milla terrestre?", "La náutica mide 1.852 m y la terrestre, 1.609,344 m. La náutica es un 15 % más larga."),
        ],
        "relacionadas": ["km-h-a-nudos", "km-millas", "metros-pies", "velocidad-media"],
    },
    {
        "slug": "pasos-a-kilometros",
        "titulo": "Conversor de pasos a kilómetros",
        "titulo_seo": "Pasos a kilómetros: cuántos km son 10.000 pasos según tu altura",
        "categoria": "conversores",
        "descripcion": "Convierte pasos a kilómetros (y kilómetros a pasos) según tu altura o la longitud de tu paso. ¿Cuántos km son 10.000 pasos?",
        "palabras": ["pasos a km", "10000 pasos", "cuantos km son", "km a pasos", "zancada", "longitud del paso", "podometro", "caminar"],
        "intro": "Escribe la cantidad, elige si son pasos o kilómetros y pon tu altura. Si conoces la longitud de tu paso, puedes usarla directamente.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 10000, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "pasos", "opciones": [("pasos", "Pasos (quiero kilómetros)"), ("km", "Kilómetros (quiero pasos)")]},
            {"id": "met", "etiqueta": "Longitud del paso", "tipo": "opciones", "valor": "h", "opciones": [("h", "Calcularla con mi altura (hombre)"), ("m", "Calcularla con mi altura (mujer)"), ("manual", "La sé: la escribo yo")]},
            {"id": "alt", "etiqueta": "Altura", "valor": 175, "min": 50, "paso": "any", "unidad": "cm", "segun": {"met": {"h": "Altura", "m": "Altura", "manual": None}}},
            {"id": "zan", "etiqueta": "Longitud de tu paso", "valor": 72, "min": 10, "paso": "any", "unidad": "cm", "segun": {"met": {"h": None, "m": None, "manual": "Longitud de tu paso"}}},
        ],
        "calculo": r"""
var paso = v.met === "manual" ? v.zan : v.alt * (v.met === "h" ? 0.415 : 0.413);
if (!(paso > 0)) return "Escribe una altura o una longitud de paso mayor que cero.";
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (v.de === "pasos") {
  var km = v.x * paso / 100000;
  return [["Distancia", f(km, 2) + " km", "texto"], ["En metros", f(km * 1000, 0) + " m", "texto"], ["En millas", f(km / 1.609344, 2) + " mi", "texto"], ["Longitud de tu paso", f(paso, 1) + " cm", "texto"], ["Tiempo aproximado andando (5 km/h)", f(km / 5 * 60, 0) + " min", "texto"]];
}
var pasos = v.x * 100000 / paso;
return [["Pasos", f(pasos, 0) + " pasos", "texto"], ["Longitud de tu paso", f(paso, 1) + " cm", "texto"], ["Pasos por kilómetro", f(100000 / paso, 0) + " pasos", "texto"], ["Tiempo aproximado andando (5 km/h)", f(v.x / 5 * 60, 0) + " min", "texto"]];
""",
        "explicacion": """
<h2>Cómo se pasan los pasos a kilómetros</h2>
<p>La distancia es el número de pasos por la longitud de cada paso. Como casi nadie sabe cuánto mide su paso, se estima a partir de la altura con una regla muy usada en podómetros y relojes deportivos: al andar, el paso mide aproximadamente un <strong>41,5 % de la altura</strong> en los hombres y un <strong>41,3 %</strong> en las mujeres.</p>
<code class="formula">longitud del paso = altura × 0,415 (hombre) o × 0,413 (mujer) · km = pasos × longitud del paso / 100.000</code>
<p>Ejemplo: con 175 cm, el paso mide unos 72,6 cm y 10.000 pasos son unos 7,3 km. Para una medida más fiel, cuenta los pasos que das en una distancia conocida (por ejemplo, 20 metros), divide los metros entre los pasos y escribe ese valor en "La sé: la escribo yo".</p>
<p>Al correr el paso es mucho más largo, así que esta estimación solo sirve para caminar.</p>
""",
        "faq": [
            ("¿Cuántos kilómetros son 10.000 pasos?", "Entre 6,5 y 8 km según la altura. Para una persona de 1,75 m, unos 7,3 km."),
            ("¿Cuántos pasos hay en un kilómetro?", "Unos 1.300 a 1.500 pasos andando, según la longitud del paso."),
            ("¿Cómo mido la longitud de mi paso?", "Camina una distancia conocida a tu ritmo normal, cuenta los pasos y divide la distancia entre el número de pasos."),
        ],
        "relacionadas": ["km-millas", "calorias-quemadas", "ritmo-carrera", "velocidad-media"],
    },
    {
        "slug": "litros-a-kilos",
        "titulo": "Conversor de litros a kilos",
        "titulo_seo": "Litros a kilos: convertir según la densidad (agua, aceite, leche, gasolina…)",
        "categoria": "conversores",
        "descripcion": "Convierte litros a kilos y kilos a litros según la densidad: agua, aceite, leche, gasolina, gasóleo, miel, alcohol o cualquier otro líquido.",
        "palabras": ["litros a kilos", "kilos a litros", "densidad", "cuanto pesa un litro", "aceite", "gasolina", "leche", "kg a l"],
        "intro": "Escribe la cantidad, elige si son litros o kilos y el líquido. Si no está en la lista, escribe su densidad.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 10, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "l", "opciones": [("l", "Litros (quiero kilos)"), ("kg", "Kilos (quiero litros)")]},
            {"id": "liq", "etiqueta": "Líquido", "tipo": "opciones", "valor": "agua", "opciones": [("agua", "Agua (1,00 kg/L)"), ("leche", "Leche entera (1,03 kg/L)"), ("aceite", "Aceite de oliva o girasol (0,92 kg/L)"), ("gasolina", "Gasolina (0,75 kg/L)"), ("diesel", "Gasóleo o diésel (0,83 kg/L)"), ("alcohol", "Alcohol etílico (0,79 kg/L)"), ("miel", "Miel (1,42 kg/L)"), ("otro", "Otro: escribo la densidad")]},
            {"id": "d", "etiqueta": "Densidad", "valor": 1, "min": 0, "paso": "any", "unidad": "kg/L", "segun": {"liq": {"agua": None, "leche": None, "aceite": None, "gasolina": None, "diesel": None, "alcohol": None, "miel": None, "otro": "Densidad"}}},
        ],
        "calculo": r"""
var D = { agua: 1, leche: 1.03, aceite: 0.92, gasolina: 0.75, diesel: 0.83, alcohol: 0.79, miel: 1.42 };
var d = v.liq === "otro" ? v.d : D[v.liq];
if (!(d > 0)) return "Escribe una densidad mayor que cero.";
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 3 }); };
if (v.de === "l") return [["Peso", f(v.x * d) + " kg", "texto"], ["En gramos", f(v.x * d * 1000) + " g", "texto"], ["Densidad usada", f(d) + " kg/L", "texto"]];
return [["Volumen", f(v.x / d) + " L", "texto"], ["En mililitros", f(v.x / d * 1000) + " ml", "texto"], ["Densidad usada", f(d) + " kg/L", "texto"]];
""",
        "explicacion": """
<h2>Litros y kilos no son lo mismo</h2>
<p>El litro mide volumen y el kilo, masa. Para pasar de uno a otro hace falta la <strong>densidad</strong> del líquido, es decir, cuántos kilos pesa un litro.</p>
<code class="formula">kilos = litros × densidad · litros = kilos / densidad</code>
<p>Solo en el agua coinciden (1 litro ≈ 1 kilo). Un litro de aceite pesa unos 0,92 kg, porque el aceite es menos denso que el agua y por eso flota; uno de miel, unos 1,42 kg. Ejemplo: 50 litros de gasóleo pesan unos 50 × 0,83 = 41,5 kg.</p>
<p>Las densidades de la lista son valores típicos a temperatura ambiente. Cambian un poco con la temperatura y con la composición (una leche desnatada o una gasolina concreta pueden variar en el segundo decimal). Si necesitas precisión, usa la densidad que indique el envase o la ficha técnica.</p>
""",
        "faq": [
            ("¿Cuánto pesa un litro de aceite?", "Unos 920 gramos."),
            ("¿Cuántos kilos son 1.000 litros de agua?", "1.000 kg, es decir, una tonelada."),
            ("¿Cuánto pesa un litro de gasolina?", "Unos 750 gramos; el gasóleo, unos 830 gramos."),
        ],
        "relacionadas": ["litros-galones", "kg-libras", "gramos-tazas-cocina", "metros-cubicos-litros"],
    },
    {
        "slug": "metros-cubicos-litros",
        "titulo": "Conversor de metros cúbicos a litros",
        "titulo_seo": "Metros cúbicos a litros (m³ a L) y a dm³, cm³ y ml",
        "categoria": "conversores",
        "descripcion": "Convierte metros cúbicos a litros y al revés, y también a decímetros cúbicos, centímetros cúbicos, mililitros y hectolitros.",
        "palabras": ["m3 a litros", "metros cubicos a litros", "litros a m3", "dm3", "cm3", "ml", "hectolitros", "volumen"],
        "intro": "Escribe la cantidad y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 1, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "m3", "opciones": [("m3", "Metros cúbicos (m³)"), ("hl", "Hectolitros (hl)"), ("l", "Litros (L) o decímetros cúbicos (dm³)"), ("ml", "Mililitros (ml) o centímetros cúbicos (cm³)")]},
        ],
        "calculo": r"""
var F = { m3: 1000, hl: 100, l: 1, ml: 0.001 };
var l = v.x * F[v.de];
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
return [["En litros", f(l) + " L", "texto"], ["En metros cúbicos", f(l / 1000) + " m³", "texto"], ["En hectolitros", f(l / 100) + " hl", "texto"], ["En decímetros cúbicos", f(l) + " dm³", "texto"], ["En centímetros cúbicos o mililitros", f(l * 1000) + " cm³", "texto"]];
""",
        "explicacion": """
<h2>Equivalencias de volumen</h2>
<p>Un <strong>metro cúbico</strong> es un cubo de un metro de lado. Dentro caben exactamente <strong>1.000 litros</strong>, porque un litro es un decímetro cúbico (un cubo de 10 cm de lado) y en un metro hay 10 decímetros: 10 × 10 × 10 = 1.000.</p>
<code class="formula">1 m³ = 10 hl = 1.000 L = 1.000 dm³ = 1.000.000 cm³ · 1 L = 1 dm³ · 1 ml = 1 cm³</code>
<p>Ejemplos: un consumo de agua de 12 m³ en la factura son 12.000 litros; un depósito de 500 litros son 0,5 m³; un motor de 1.600 cm³ tiene 1,6 litros de cilindrada.</p>
""",
        "faq": [
            ("¿Cuántos litros hay en un metro cúbico?", "1.000 litros."),
            ("¿Cuántos metros cúbicos son 1.000 litros?", "1 m³."),
            ("¿Un litro es lo mismo que un decímetro cúbico?", "Sí: 1 L = 1 dm³, y 1 ml = 1 cm³."),
        ],
        "relacionadas": ["litros-galones", "litros-piscina", "volumen", "litros-a-kilos"],
    },
    {
        "slug": "minutos-a-horas",
        "titulo": "Conversor de minutos a horas (y horas decimales)",
        "titulo_seo": "Minutos a horas: pasar minutos a horas y minutos o a horas decimales",
        "categoria": "conversores",
        "descripcion": "Convierte minutos a horas y minutos, a horas decimales (para nóminas y facturas) y a segundos, o pasa horas decimales a horas y minutos.",
        "palabras": ["minutos a horas", "horas decimales", "horas a minutos", "convertir minutos", "1,5 horas", "nomina", "fichaje", "segundos"],
        "intro": "Escribe la cantidad y elige en qué unidad está. Sirve, por ejemplo, para pasar 90 minutos a 1,5 horas o 7,75 horas a 7 h 45 min.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 135, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "min", "opciones": [("min", "Minutos"), ("h", "Horas decimales (por ejemplo, 2,25)"), ("s", "Segundos")]},
        ],
        "calculo": r"""
var min = v.de === "min" ? v.x : v.de === "h" ? v.x * 60 : v.x / 60;
var s = Math.round(min * 60), hh = Math.floor(s / 3600), mm = Math.floor((s % 3600) / 60), ss = s % 60;
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
return [["Horas y minutos", hh + " h " + mm + " min" + (ss ? " " + ss + " s" : ""), "texto"], ["Horas decimales", f(min / 60, 4) + " h", "texto"], ["Minutos", f(min, 2) + " min", "texto"], ["Segundos", f(min * 60, 0) + " s", "texto"], ["Días", f(min / 1440, 4) + " días", "texto"]];
""",
        "explicacion": """
<h2>Minutos, horas y horas decimales</h2>
<p>Una hora tiene 60 minutos, así que para pasar minutos a horas se divide entre 60. El resultado se puede expresar de dos formas:</p>
<ul>
<li><strong>Horas y minutos</strong>: 135 minutos son 2 h 15 min.</li>
<li><strong>Horas decimales</strong>: 135 / 60 = 2,25 h. Es el formato que se usa en nóminas, partes de horas y facturas por horas, porque se puede multiplicar directamente por el precio de la hora.</li>
</ul>
<code class="formula">horas decimales = minutos / 60 · minutos = horas decimales × 60</code>
<p>Cuidado con un error frecuente: 2,25 horas no son 2 h 25 min, sino 2 h 15 min (0,25 × 60 = 15). Del mismo modo, 7 h 45 min son 7,75 horas, y media hora es 0,5.</p>
""",
        "faq": [
            ("¿Cuántas horas son 90 minutos?", "1,5 horas, es decir, 1 h 30 min."),
            ("¿Cómo paso 1,75 horas a minutos?", "Multiplica por 60: 105 minutos, que son 1 h 45 min."),
            ("¿Cuánto es 0,1 horas en minutos?", "6 minutos."),
        ],
        "relacionadas": ["calculadora-horas", "horas-trabajadas-semana", "sueldo-por-hora", "horas-extra"],
    },
]

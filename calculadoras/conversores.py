CALCULADORAS = [
    {
        "slug": "celsius-fahrenheit",
        "titulo": "Conversor de grados Celsius a Fahrenheit",
        "titulo_seo": "Convertir grados Celsius a Fahrenheit (y al revés)",
        "categoria": "conversores",
        "descripcion": "Pasa grados Celsius a Fahrenheit y Fahrenheit a Celsius al instante, con la fórmula (°F = °C × 1,8 + 32), Kelvin incluido y ejemplos de temperaturas.",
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
<h2>Tabla de equivalencias</h2>
<table><tr><th>Celsius</th><th>Fahrenheit</th><th>Referencia</th></tr>
<tr><td>−18 °C</td><td>−0,4 °F</td><td>Congelador</td></tr>
<tr><td>0 °C</td><td>32 °F</td><td>El agua se congela</td></tr>
<tr><td>20 °C</td><td>68 °F</td><td>Temperatura ambiente</td></tr>
<tr><td>25 °C</td><td>77 °F</td><td>Día templado</td></tr>
<tr><td>30 °C</td><td>86 °F</td><td>Día caluroso</td></tr>
<tr><td>37 °C</td><td>98,6 °F</td><td>Temperatura corporal</td></tr>
<tr><td>40 °C</td><td>104 °F</td><td>Ola de calor</td></tr>
<tr><td>100 °C</td><td>212 °F</td><td>El agua hierve (a nivel del mar)</td></tr>
<tr><td>180 °C</td><td>356 °F</td><td>Horno para bizcochos</td></tr>
<tr><td>200 °C</td><td>392 °F</td><td>Horno para asados</td></tr>
</table>
<h2>Ejemplos resueltos</h2>
<p><strong>25 °C a Fahrenheit:</strong> 25 × 9/5 = 45, y 45 + 32 = 77 °F.</p>
<p><strong>350 °F a Celsius</strong> (una temperatura de horno muy común en recetas de Estados Unidos): 350 − 32 = 318, y 318 × 5/9 = 176,67 °C, así que equivale a poner el horno a unos 175-180 °C.</p>
<p><strong>Truco mental:</strong> para una cifra aproximada, dobla los grados Celsius y suma 30. 20 °C dan 70 °F (el valor exacto es 68 °F). Funciona bien con temperaturas del tiempo, pero se desvía con las del horno.</p>
""",
        "faq": [
            ("¿Cuántos grados Celsius son 100 °F?", "Unos 37,8 °C."),
            ("¿A qué temperatura coinciden las dos escalas?", "A −40: −40 °C son exactamente −40 °F."),
            ("¿A cuántos grados Celsius pongo el horno si la receta dice 400 °F?", "400 °F son 204,44 °C, así que unos 200-205 °C. 450 °F son unos 232 °C."),
            ("¿Qué países usan grados Fahrenheit?", "Sobre todo Estados Unidos y unos pocos países y territorios pequeños, como Belice, Bahamas o las Islas Caimán. Casi todo el resto del mundo usa grados Celsius."),
        ],
        "relacionadas": ["km-millas", "kg-libras"],
    },
    {
        "slug": "km-millas",
        "titulo": "Conversor de kilómetros a millas",
        "titulo_seo": "Kilómetros a millas (km a mi) y millas a km",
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
<h2>Tabla de equivalencias</h2>
<table><tr><th>Kilómetros</th><th>Millas</th><th></th><th>Millas (o mph)</th><th>Kilómetros (o km/h)</th></tr>
<tr><td>5 km</td><td>3,11 mi</td><td></td><td>1 mi</td><td>1,61 km</td></tr>
<tr><td>10 km</td><td>6,21 mi</td><td></td><td>50 mph</td><td>80,47 km/h</td></tr>
<tr><td>21,0975 km (media maratón)</td><td>13,11 mi</td><td></td><td>60 mph</td><td>96,56 km/h</td></tr>
<tr><td>42,195 km (maratón)</td><td>26,22 mi</td><td></td><td>65 mph</td><td>104,61 km/h</td></tr>
<tr><td>100 km</td><td>62,14 mi</td><td></td><td>70 mph</td><td>112,65 km/h</td></tr>
<tr><td>120 km/h</td><td>74,56 mph</td><td></td><td></td><td></td></tr>
</table>
<p>Para hacerlo de cabeza: de millas a kilómetros, multiplica por 1,6 (60 mph ≈ 96 km/h); de kilómetros a millas, multiplica por 0,6 o divide entre 1,6 (10 km ≈ 6,2 millas).</p>
""",
        "faq": [
            ("¿Cuántos km son una maratón en millas?", "Una maratón son 42,195 km, es decir, unas 26,2 millas."),
            ("¿Es igual la milla náutica?", "No. La milla náutica mide 1,852 km y se usa en navegación marítima y aérea."),
            ("¿A cuántos km/h equivalen 70 mph?", "70 × 1,609344 = 112,65 km/h. Es el límite habitual de las autopistas del Reino Unido."),
        ],
        "relacionadas": ["velocidad-media", "celsius-fahrenheit"],
    },
    {
        "slug": "kg-libras",
        "titulo": "Conversor de kilos a libras",
        "titulo_seo": "Kilos a libras (kg a lb) y libras a kilos",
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
<h2>Tabla de equivalencias</h2>
<table><tr><th>Kilos</th><th>Libras</th><th></th><th>Libras</th><th>Kilos</th></tr>
<tr><td>1 kg</td><td>2,20 lb</td><td></td><td>1 lb</td><td>0,45 kg</td></tr>
<tr><td>5 kg</td><td>11,02 lb</td><td></td><td>10 lb</td><td>4,54 kg</td></tr>
<tr><td>60 kg</td><td>132,28 lb</td><td></td><td>50 lb</td><td>22,68 kg</td></tr>
<tr><td>70 kg</td><td>154,32 lb</td><td></td><td>150 lb</td><td>68,04 kg</td></tr>
<tr><td>80 kg</td><td>176,37 lb</td><td></td><td>200 lb</td><td>90,72 kg</td></tr>
<tr><td>100 kg</td><td>220,46 lb</td><td></td><td></td><td></td></tr>
</table>
<p>Truco para calcularlo de cabeza: para pasar de kilos a libras, multiplica por 2 y súmale un 10 % (70 kg → 140 + 14 = 154 lb). Para pasar de libras a kilos, divide entre 2 y réstale un 10 % (150 lb → 75 − 7,5 = 67,5 kg; el valor exacto es 68,04 kg).</p>
""",
        "faq": [
            ("¿Cuántos kilos son 100 libras?", "Unos 45,36 kg."),
            ("¿Cuántas libras pesa una persona de 70 kilos?", "70 / 0,45359237 = 154,32 libras."),
            ("¿Qué significa lb?", "Es la abreviatura de la libra, del latín «libra pondo». Se usa en Estados Unidos y en Reino Unido junto con la onza (oz): una libra tiene 16 onzas."),
        ],
        "relacionadas": ["km-millas", "cm-pulgadas"],
    },
    {
        "slug": "cm-pulgadas",
        "titulo": "Conversor de centímetros a pulgadas",
        "titulo_seo": "Centímetros a pulgadas (cm a in) y pulgadas a cm",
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
<h2>Tabla de equivalencias</h2>
<table><tr><th>Centímetros</th><th>Pulgadas</th><th>Pies y pulgadas</th></tr>
<tr><td>10 cm</td><td>3,94 in</td><td>0 ft 3,9 in</td></tr>
<tr><td>30 cm</td><td>11,81 in</td><td>0 ft 11,8 in</td></tr>
<tr><td>100 cm</td><td>39,37 in</td><td>3 ft 3,4 in</td></tr>
<tr><td>170 cm</td><td>66,93 in</td><td>5 ft 6,9 in</td></tr>
<tr><td>180 cm</td><td>70,87 in</td><td>5 ft 10,9 in</td></tr>
</table>
<h2>Ejemplos resueltos</h2>
<ul>
<li>Un móvil de 6,1 pulgadas: 6,1 × 2,54 = 15,49 cm de diagonal.</li>
<li>Un portátil de 15,6 pulgadas: 15,6 × 2,54 = 39,62 cm de diagonal.</li>
<li>Una altura de 5 pies y 7 pulgadas: (5 × 12 + 7) × 2,54 = 67 × 2,54 = 170,18 cm.</li>
<li>Una altura de 180 cm: 180 / 2,54 = 70,87 pulgadas, es decir, 5 pies y 10,9 pulgadas.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto mide 5 pies y 10 pulgadas en cm?", "70 pulgadas × 2,54 = 177,8 cm."),
            ("¿Cuántos centímetros son 6 pies?", "6 pies son 72 pulgadas: 72 × 2,54 = 182,88 cm."),
            ("¿Las pulgadas de una pantalla son el ancho?", "No: son la diagonal, de una esquina a la opuesta. Un televisor de 55 pulgadas mide 139,7 cm en diagonal; el ancho depende de la proporción de la pantalla."),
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
<h2>Tabla de alturas en pies y metros</h2>
<table><tr><th>Metros</th><th>Pies</th><th>Pies y pulgadas</th></tr>
<tr><td>1,70 m</td><td>5,577 ft</td><td>5 ft 6,9 in</td></tr>
<tr><td>1,75 m</td><td>5,741 ft</td><td>5 ft 8,9 in</td></tr>
<tr><td>1,80 m</td><td>5,906 ft</td><td>5 ft 10,9 in</td></tr>
<tr><td>2 m</td><td>6,562 ft</td><td>6 ft 6,7 in</td></tr>
<tr><td>3 m</td><td>9,843 ft</td><td>9 ft 10,1 in</td></tr>
<tr><td>10 m</td><td>32,808 ft</td><td>32 ft 9,7 in</td></tr>
</table>
<h2>Ejemplos resueltos</h2>
<p><strong>Una altura de 5 pies y 10 pulgadas en metros:</strong> 5 × 0,3048 = 1,524 m y 10 × 0,0254 = 0,254 m. En total, 1,778 m, es decir, unos 1,78 m.</p>
<p><strong>1,75 m en pies y pulgadas:</strong> 1,75 / 0,3048 = 5,741 pies. Son 5 pies enteros, y los 0,741 pies restantes por 12 dan 8,9 pulgadas: 5 ft 8,9 in.</p>
<p><strong>Un piso de 80 m² en pies cuadrados:</strong> 80 / 0,09290304 = 861,11 ft². Y al revés, un apartamento anunciado con 1.000 ft² tiene 92,9 m².</p>
""",
        "faq": [
            ("¿Cuántos pies son 1 metro?", "Unos 3,281 pies (3 pies y 3,4 pulgadas)."),
            ("¿Cuánto es 6 pies en metros?", "1,8288 m, es decir, casi 1,83 m."),
            ("¿Cuántos metros son 30.000 pies de altura?", "9.144 m. Es una altura de crucero típica de un avión comercial."),
            ("¿Hay un truco para pasar pies a metros de cabeza?", "Multiplica los pies por 0,3 (o divide entre 3,3). Por ejemplo, 20 pies son unos 6 m; el valor exacto es 6,096 m. El error es de menos del 2 %."),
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
        "titulo_seo": "Minutos a horas y horas decimales: conversor con tabla",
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
<h2>Tabla de minutos a horas decimales</h2>
<table><tr><th>Minutos</th><th>Horas y minutos</th><th>Horas decimales</th></tr>
<tr><td>15</td><td>0 h 15 min</td><td>0,25 h</td></tr>
<tr><td>20</td><td>0 h 20 min</td><td>0,33 h</td></tr>
<tr><td>30</td><td>0 h 30 min</td><td>0,5 h</td></tr>
<tr><td>40</td><td>0 h 40 min</td><td>0,67 h</td></tr>
<tr><td>45</td><td>0 h 45 min</td><td>0,75 h</td></tr>
<tr><td>50</td><td>0 h 50 min</td><td>0,83 h</td></tr>
<tr><td>75</td><td>1 h 15 min</td><td>1,25 h</td></tr>
<tr><td>90</td><td>1 h 30 min</td><td>1,5 h</td></tr>
<tr><td>100</td><td>1 h 40 min</td><td>1,67 h</td></tr>
<tr><td>150</td><td>2 h 30 min</td><td>2,5 h</td></tr>
<tr><td>200</td><td>3 h 20 min</td><td>3,33 h</td></tr>
<tr><td>480</td><td>8 h 00 min</td><td>8 h</td></tr>
</table>
<h2>Ejemplo resuelto: cobrar por horas</h2>
<p>Si has trabajado 3 h 20 min a 18 € la hora, no multipliques 3,20 × 18. Primero pasa los minutos a horas decimales: 20 / 60 = 0,333, así que son 3,333 horas. 3,333 × 18 = 60 €. Con el error de poner 3,20 horas saldrían 57,60 €.</p>
""",
        "faq": [
            ("¿Cuántas horas son 90 minutos?", "1,5 horas, es decir, 1 h 30 min."),
            ("¿Cómo paso 1,75 horas a minutos?", "Multiplica por 60: 105 minutos, que son 1 h 45 min."),
            ("¿Cuánto es 0,1 horas en minutos?", "6 minutos."),
            ("¿Cuántos minutos tiene un día?", "1.440 minutos (24 × 60), que son 86.400 segundos."),
        ],
        "relacionadas": ["calculadora-horas", "horas-trabajadas-semana", "sueldo-por-hora", "horas-extra"],
    },
    {
        "slug": "metros-lineales-a-cuadrados",
        "titulo": "Calculadora de metros lineales a metros cuadrados",
        "titulo_seo": "Metros lineales a metros cuadrados (ml a m²) según el ancho",
        "categoria": "conversores",
        "descripcion": "Pasa metros lineales a metros cuadrados, y al revés, según el ancho del rollo o la pieza: telas, moquetas, vinilos, césped o lonas.",
        "palabras": ["metros lineales a metros cuadrados", "ml a m2", "m2 a metros lineales", "metro lineal", "ancho del rollo", "tela", "moqueta", "cesped artificial"],
        "intro": "Elige qué quieres convertir, escribe la cantidad y el ancho del material (el del rollo, la tela o la pieza).",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "ml", "opciones": [("ml", "Metros cuadrados a partir de metros lineales"), ("m2", "Metros lineales a partir de metros cuadrados")]},
            {"id": "x", "etiqueta": "Metros lineales", "valor": 10, "min": 0, "paso": "any", "segun": {"modo": {"ml": "Metros lineales", "m2": "Metros cuadrados"}}},
            {"id": "ancho", "etiqueta": "Ancho del material", "valor": 140, "unidad": "cm", "min": 0, "paso": "any", "ayuda": "Una tela suele medir 140 o 150 cm de ancho; un rollo de moqueta o de césped, 200 o 400 cm."},
        ],
        "calculo": r"""
if (!(v.ancho > 0)) return "Escribe el ancho del material.";
if (!(v.x >= 0)) return "Escribe una cantidad válida.";
var a = v.ancho / 100;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 3 }); };
if (v.modo === "ml") return [["Metros cuadrados", f(v.x * a) + " m²", "texto"], ["Metros lineales", f(v.x) + " m", "texto"], ["Ancho", f(a) + " m", "texto"]];
return [["Metros lineales necesarios", f(v.x / a) + " m", "texto"], ["Metros cuadrados", f(v.x) + " m²", "texto"], ["Ancho", f(a) + " m", "texto"]];
""",
        "explicacion": """
<h2>Qué es un metro lineal</h2>
<p>Un <strong>metro lineal</strong> es un metro de largo de un material que tiene un ancho fijo, como un rollo de tela, de moqueta, de vinilo o de césped artificial. Por eso, para saber cuántos <strong>metros cuadrados</strong> son, hay que multiplicar por el ancho en metros:</p>
<code class="formula">m² = metros lineales × ancho (m) · metros lineales = m² / ancho (m)</code>
<p>Ejemplo: 10 metros lineales de una tela de 140 cm de ancho son 10 × 1,4 = 14 m². Al revés, para cubrir 20 m² con un rollo de 4 m de ancho necesitas 20 / 4 = 5 metros lineales.</p>
<p>El resultado no incluye recortes ni uniones: si el espacio no es un múltiplo exacto del ancho, compra algo más para los cortes.</p>
""",
        "faq": [
            ("¿Cuántos metros cuadrados es un metro lineal?", "Depende del ancho: un metro lineal de un rollo de 2 m de ancho son 2 m²; de una tela de 1,5 m, 1,5 m²."),
            ("¿Un metro lineal es lo mismo que un metro?", "Sí, mide un metro de largo; se dice «lineal» para dejar claro que no se cuenta la superficie."),
            ("¿Cuántos metros lineales necesito para 30 m² con un rollo de 4 m?", "30 / 4 = 7,5 metros lineales, más un margen para los cortes."),
        ],
        "relacionadas": ["baldosas-suelo", "rollos-papel-pintado", "pies-cuadrados-metros", "area-figuras"],
    },
    {
        "slug": "pulgadas-a-milimetros",
        "titulo": "Conversor de pulgadas a milímetros (con fracciones)",
        "titulo_seo": "Pulgadas a milímetros: 1/4, 3/8, 1/2 y otras fracciones a mm",
        "categoria": "conversores",
        "descripcion": "Convierte pulgadas a milímetros, también con fracciones como 3/8 o 1 1/4, y milímetros a pulgadas con la fracción más cercana.",
        "palabras": ["pulgadas a milimetros", "pulgadas a mm", "mm a pulgadas", "3/8 pulgada", "1/4 pulgada", "1/2 pulgada", "fracciones de pulgada", "tuberia", "llave"],
        "intro": "Escribe la medida en pulgadas (puede ser con fracción: 3/8, 1 1/4, 2,5) o en milímetros.",
        "campos": [
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "in", "opciones": [("in", "Pulgadas"), ("mm", "Milímetros")]},
            {"id": "t", "etiqueta": "Medida", "tipo": "texto", "valor": "1 1/4", "ejemplo": "Por ejemplo: 3/8, 1 1/4 o 2,5"},
        ],
        "calculo": r"""
var s = String(v.t).trim().replace(/["”″]|pulgadas?|mm/gi, "").replace(",", ".").trim();
var x = NaN, m;
if ((m = s.match(/^(\d+(?:\.\d+)?)$/))) x = parseFloat(m[1]);
else if ((m = s.match(/^(\d+)\s*\/\s*(\d+)$/))) x = parseInt(m[1], 10) / parseInt(m[2], 10);
else if ((m = s.match(/^(\d+)[\s-]+(\d+)\s*\/\s*(\d+)$/))) x = parseInt(m[1], 10) + parseInt(m[2], 10) / parseInt(m[3], 10);
if (!isFinite(x) || x < 0) return "Escribe la medida como 2,5, 3/8 o 1 1/4.";
var pulg = v.de === "in" ? x : x / 25.4, mm = pulg * 25.4;
var ent = Math.floor(pulg), n = Math.round((pulg - ent) * 64), d = 64;
if (n === 64) { ent++; n = 0; }
while (n > 0 && n % 2 === 0) { n /= 2; d /= 2; }
var frac = n === 0 ? ent + '"' : (ent ? ent + " " : "") + n + "/" + d + '"';
var f = function (x, k) { return x.toLocaleString("es-ES", { maximumFractionDigits: k }); };
return [["En milímetros", f(mm, 3) + " mm", "texto"], ["En pulgadas (decimal)", f(pulg, 4) + '"', "texto"], ["Fracción más cercana (1/64)", frac, "texto"], ["En centímetros", f(mm / 10, 4) + " cm", "texto"]];
""",
        "explicacion": """
<h2>Cuántos milímetros tiene una pulgada</h2>
<p>Una <strong>pulgada</strong> mide exactamente <strong>25,4 mm</strong>. Para pasar pulgadas a milímetros se multiplica por 25,4, y para pasar milímetros a pulgadas se divide.</p>
<code class="formula">mm = pulgadas × 25,4 · pulgadas = mm / 25,4</code>
<p>En bricolaje, fontanería y herramientas las pulgadas se escriben con fracciones. La calculadora las entiende: 3/8" = 0,375 × 25,4 = 9,525 mm, y 1 1/4" = 1,25 × 25,4 = 31,75 mm. Al pasar de milímetros a pulgadas, también da la fracción más cercana en sesenta y cuatroavos, simplificada.</p>
<p>Algunas equivalencias habituales: 1/8" = 3,175 mm; 1/4" = 6,35 mm; 1/2" = 12,7 mm; 3/4" = 19,05 mm; 1" = 25,4 mm.</p>
<p>Ojo con las tuberías: la medida en pulgadas de una rosca de gas (BSP) es un nombre comercial y no coincide con el diámetro exterior real del tubo.</p>
""",
        "faq": [
            ("¿Cuántos mm son 3/8 de pulgada?", "9,525 mm."),
            ("¿Cuántos mm son media pulgada?", "12,7 mm."),
            ("¿Cuántas pulgadas son 10 mm?", "0,3937 pulgadas, muy cerca de 25/64\"."),
        ],
        "relacionadas": ["cm-pulgadas", "pulgadas-pantalla", "metros-pies", "fracciones"],
    },
    {
        "slug": "velocidad-a-ritmo",
        "titulo": "Conversor de velocidad a ritmo (km/h a min/km)",
        "titulo_seo": "km/h a minutos por kilómetro: pasar velocidad a ritmo para correr",
        "categoria": "conversores",
        "descripcion": "Pasa la velocidad de la cinta en km/h a ritmo en minutos por kilómetro y por milla, o el ritmo a km/h, para correr o caminar.",
        "palabras": ["km/h a min/km", "velocidad a ritmo", "ritmo a velocidad", "cinta de correr", "minutos por kilometro", "min/milla", "pace", "running"],
        "intro": "Elige qué dato tienes. Por ejemplo, la cinta marca 10 km/h y quieres saber a qué ritmo vas.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué dato tienes", "tipo": "opciones", "valor": "v", "opciones": [("v", "Velocidad en km/h"), ("r", "Ritmo en minutos por kilómetro")]},
            {"id": "kmh", "etiqueta": "Velocidad", "valor": 10, "unidad": "km/h", "min": 0, "paso": "any", "segun": {"modo": {"v": "Velocidad", "r": None}}},
            {"id": "min", "etiqueta": "Minutos por kilómetro", "valor": 5, "unidad": "min", "min": 0, "paso": 1, "segun": {"modo": {"v": None, "r": "Minutos por kilómetro"}}},
            {"id": "seg", "etiqueta": "Segundos", "valor": 30, "unidad": "s", "min": 0, "max": 59, "paso": 1, "segun": {"modo": {"v": None, "r": "Segundos"}}},
        ],
        "calculo": r"""
var kmh;
if (v.modo === "v") kmh = v.kmh; else { var sk = v.min * 60 + v.seg; if (!(sk > 0)) return "Escribe el ritmo."; kmh = 3600 / sk; }
if (!(kmh > 0)) return "Escribe una velocidad mayor que 0.";
var mmss = function (s) { s = Math.round(s); return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); };
var hms = function (s) { s = Math.round(s); var h = Math.floor(s / 3600); return (h ? h + " h " : "") + Math.floor((s % 3600) / 60) + " min " + String(s % 60).padStart(2, "0") + " s"; };
var spk = 3600 / kmh;
return [["Ritmo", mmss(spk) + " min/km", "texto"], ["Velocidad", kmh.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " km/h", "texto"], ["Ritmo por milla", mmss(spk * 1.609344) + " min/milla", "texto"], ["Velocidad en millas por hora", (kmh / 1.609344).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " mph", "texto"], ["Tiempo en 5 km", hms(spk * 5), "texto"], ["Tiempo en 10 km", hms(spk * 10), "texto"], ["Tiempo en media maratón", hms(spk * 21.0975), "texto"], ["Tiempo en maratón", hms(spk * 42.195), "texto"]];
""",
        "explicacion": """
<h2>De km/h a minutos por kilómetro</h2>
<p>La cinta de correr muestra la <strong>velocidad</strong> (kilómetros por hora), pero los corredores suelen hablar de <strong>ritmo</strong> (minutos que tardan en hacer un kilómetro). Una cosa es la inversa de la otra:</p>
<code class="formula">ritmo (min/km) = 60 / velocidad (km/h) · velocidad (km/h) = 60 / ritmo (min/km)</code>
<p>Ejemplo: a 10 km/h, 60 / 10 = 6 minutos por kilómetro. Un ritmo de 5:30 min/km son 5,5 minutos, así que la velocidad es 60 / 5,5 = 10,91 km/h.</p>
<p>La calculadora también da el ritmo por milla (1 milla = 1,609344 km) y el tiempo que tardarías en 5 km, 10 km, media maratón y maratón si mantuvieras ese ritmo todo el rato.</p>
<p>Si quieres calcular el ritmo a partir de una distancia y un tiempo concretos, usa la calculadora de ritmo de carrera.</p>
""",
        "faq": [
            ("¿Qué ritmo es 12 km/h?", "5:00 minutos por kilómetro."),
            ("¿A cuántos km/h corro a 5 min/km?", "A 12 km/h."),
            ("¿Qué velocidad pongo en la cinta para correr 10 km en 50 minutos?", "Ritmo de 5:00 min/km, es decir, 12 km/h."),
        ],
        "relacionadas": ["ritmo-carrera", "velocidad-media", "km-millas", "calorias-quemadas"],
    },
    {
        "slug": "nudos-a-beaufort",
        "titulo": "Escala de Beaufort: velocidad del viento en km/h y nudos",
        "titulo_seo": "Escala de Beaufort: pasar km/h, nudos o m/s a fuerza del viento",
        "categoria": "conversores",
        "descripcion": "Convierte la velocidad del viento en km/h, nudos o m/s a la escala de Beaufort, con su nombre y cómo se nota en tierra y en el mar.",
        "palabras": ["escala de beaufort", "fuerza del viento", "nudos a beaufort", "km/h a beaufort", "viento", "temporal", "vela", "m/s"],
        "intro": "Escribe la velocidad del viento y elige la unidad.",
        "campos": [
            {"id": "x", "etiqueta": "Velocidad del viento", "valor": 25, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "kn", "opciones": [("kn", "Nudos"), ("kmh", "km/h"), ("ms", "m/s")]},
        ],
        "calculo": r"""
if (!(v.x >= 0)) return "Escribe una velocidad válida.";
var ms = v.u === "kn" ? v.x * 1852 / 3600 : v.u === "kmh" ? v.x / 3.6 : v.x;
var L = { kn: [1, 4, 7, 11, 17, 22, 28, 34, 41, 48, 56, 64], kmh: [2, 6, 12, 20, 29, 39, 50, 62, 75, 89, 103, 118], ms: [0.5, 1.6, 3.4, 5.5, 8.0, 10.8, 13.9, 17.2, 20.8, 24.5, 28.5, 32.7] };
var lim = L[v.u];
var nom = ["Calma", "Ventolina", "Flojito (brisa muy débil)", "Flojo (brisa débil)", "Bonancible (brisa moderada)", "Fresquito (brisa fresca)", "Fresco (brisa fuerte)", "Frescachón (viento fuerte)", "Temporal (duro)", "Temporal fuerte (muy duro)", "Temporal duro (temporal)", "Temporal muy duro (borrasca)", "Temporal huracanado (huracán)"];
var tierra = ["El humo sube vertical.", "El humo se inclina; las veletas no se mueven.", "Se nota el viento en la cara; se mueven las hojas.", "Hojas y ramitas en movimiento constante; ondean las banderas.", "Se levanta polvo y papeles; se mueven las ramas pequeñas.", "Se mueven los árboles pequeños.", "Se mueven las ramas grandes; silban los cables; cuesta usar el paraguas.", "Se mueven los árboles enteros; cuesta andar contra el viento.", "Se rompen ramas; es muy difícil andar.", "Daños leves en tejados y chimeneas.", "Árboles arrancados; daños importantes en edificios.", "Destrozos extensos.", "Destrucción generalizada."];
var mar = ["Mar como un espejo.", "Rizos sin espuma.", "Olas pequeñas que no rompen.", "Olas cortas; empiezan a romper algunas crestas.", "Olas más largas con muchos borregos.", "Olas moderadas y alargadas; muchos borregos.", "Olas grandes con crestas de espuma; algo de rociones.", "Mar gruesa; la espuma se alinea con el viento.", "Olas altas; las crestas se rompen en rociones.", "Olas muy altas; mucha espuma; poca visibilidad.", "Olas muy altas con crestas largas; mar blanca.", "Olas excepcionalmente altas.", "Aire lleno de espuma y rociones; mar completamente blanca."];
var b = 0; while (b < 12 && v.x >= lim[b]) b++;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 1 }); };
return [["Fuerza Beaufort", b, "int"], ["Nombre", nom[b], "texto"], ["En tierra", tierra[b], "texto"], ["En el mar", mar[b], "texto"], ["En nudos", f(ms * 3600 / 1852) + " kn", "texto"], ["En km/h", f(ms * 3.6) + " km/h", "texto"], ["En m/s", f(ms) + " m/s", "texto"]];
""",
        "explicacion": """
<h2>La escala de Beaufort</h2>
<p>La <strong>escala de Beaufort</strong> clasifica la fuerza del viento de 0 (calma) a 12 (huracán) según su velocidad media y sus efectos. La usan los partes meteorológicos marítimos y la Organización Meteorológica Mundial.</p>
<p>La calculadora compara la velocidad con los límites de cada grado en la unidad que elijas (1 nudo = 1,852 km/h; 1 m/s = 3,6 km/h). Como las tablas en nudos y en km/h están redondeadas, un valor justo en el límite puede caer en un grado u otro según la unidad:</p>
<table>
<tr><th>Fuerza</th><th>Nudos</th><th>km/h</th></tr>
<tr><td>0</td><td>menos de 1</td><td>menos de 2</td></tr>
<tr><td>1</td><td>1 a 3</td><td>2 a 5</td></tr>
<tr><td>2</td><td>4 a 6</td><td>6 a 11</td></tr>
<tr><td>3</td><td>7 a 10</td><td>12 a 19</td></tr>
<tr><td>4</td><td>11 a 16</td><td>20 a 28</td></tr>
<tr><td>5</td><td>17 a 21</td><td>29 a 38</td></tr>
<tr><td>6</td><td>22 a 27</td><td>39 a 49</td></tr>
<tr><td>7</td><td>28 a 33</td><td>50 a 61</td></tr>
<tr><td>8</td><td>34 a 40</td><td>62 a 74</td></tr>
<tr><td>9</td><td>41 a 47</td><td>75 a 88</td></tr>
<tr><td>10</td><td>48 a 55</td><td>89 a 102</td></tr>
<tr><td>11</td><td>56 a 63</td><td>103 a 117</td></tr>
<tr><td>12</td><td>64 o más</td><td>118 o más</td></tr>
</table>
<p>Se refiere al viento medio, no a las rachas, que pueden ser bastante más fuertes. Para navegar, consulta siempre el parte oficial de tu zona.</p>
""",
        "faq": [
            ("¿Cuántos nudos es fuerza 4?", "De 11 a 16 nudos, unos 20 a 28 km/h."),
            ("¿Qué fuerza es un viento de 50 km/h?", "Fuerza 7 (frescachón o viento fuerte)."),
            ("¿Desde qué fuerza se habla de temporal?", "Desde fuerza 8, a partir de 34 nudos (62 km/h)."),
        ],
        "relacionadas": ["km-h-a-nudos", "millas-nauticas-km", "km-millas", "velocidad-media"],
    },
    {
        "slug": "calorias-a-kilojulios",
        "titulo": "Conversor de calorías a kilojulios (kcal a kJ)",
        "titulo_seo": "Calorías a kilojulios: pasar kcal a kJ y kJ a kcal",
        "categoria": "conversores",
        "descripcion": "Convierte kilocalorías (kcal) a kilojulios (kJ) y al revés, como aparecen en las etiquetas de los alimentos.",
        "palabras": ["kcal a kj", "kj a kcal", "calorias a kilojulios", "kilojulios a calorias", "etiqueta nutricional", "valor energetico", "julios"],
        "intro": "Escribe el valor energético y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Valor energético", "valor": 250, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "kcal", "opciones": [("kcal", "Kilocalorías (kcal)"), ("kj", "Kilojulios (kJ)")]},
        ],
        "calculo": r"""
if (!(v.x >= 0)) return "Escribe un valor válido.";
var kcal = v.de === "kcal" ? v.x : v.x / 4.184;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 1 }); };
return [["En kilojulios", f(kcal * 4.184) + " kJ", "texto"], ["En kilocalorías", f(kcal) + " kcal", "texto"], ["En julios", Math.round(kcal * 4184).toLocaleString("es-ES") + " J", "texto"]];
""",
        "explicacion": """
<h2>Kilocalorías y kilojulios</h2>
<p>Las etiquetas de los alimentos en la Unión Europea dan el <strong>valor energético</strong> en las dos unidades: kilojulios (kJ) y kilocalorías (kcal). Lo que en el día a día se llama «calorías» son en realidad kilocalorías.</p>
<code class="formula">1 kcal = 4,184 kJ · 1 kJ = 0,239 kcal</code>
<p>Ejemplo: 250 kcal × 4,184 = 1.046 kJ. Al revés, 2.000 kJ / 4,184 = 478 kcal.</p>
<p>Puede que la etiqueta no cuadre exactamente con esta conversión: el reglamento europeo calcula cada unidad por separado a partir de los gramos de grasas, hidratos y proteínas, y redondea.</p>
""",
        "faq": [
            ("¿Cuántos kJ son 100 kcal?", "418,4 kJ."),
            ("¿Cuántas kcal son 1.000 kJ?", "Unas 239 kcal."),
            ("¿Una caloría de la etiqueta es una kilocaloría?", "Sí: cuando se habla de calorías en alimentación se trata de kilocalorías (kcal)."),
        ],
        "relacionadas": ["calorias-diarias", "calorias-quemadas", "kg-libras", "gramos-tazas-cocina"],
    },
    {
        "slug": "mililitros-a-cucharadas",
        "titulo": "Conversor de mililitros a cucharadas y cucharaditas",
        "titulo_seo": "Mililitros a cucharadas: ml a cucharadas, cucharaditas y tazas",
        "categoria": "conversores",
        "descripcion": "Convierte mililitros a cucharadas soperas, de postre y cucharaditas, y al revés, para recetas y medicinas en jarabe.",
        "palabras": ["ml a cucharadas", "cucharadas a ml", "cuantos ml tiene una cucharada", "cucharadita", "cucharada sopera", "cuchara de postre", "receta", "tazas"],
        "intro": "Escribe la cantidad y elige en qué medida está.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 45, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "ml", "opciones": [("ml", "Mililitros (ml)"), ("cs", "Cucharadas soperas"), ("cp", "Cucharadas de postre"), ("cc", "Cucharaditas (de café)"), ("taza", "Tazas (250 ml)")]},
        ],
        "calculo": r"""
if (!(v.x >= 0)) return "Escribe una cantidad válida.";
var F = { ml: 1, cs: 15, cp: 10, cc: 5, taza: 250 };
var ml = v.x * F[v.de];
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
return [["Mililitros", f(ml) + " ml", "texto"], ["Cucharadas soperas (15 ml)", f(ml / 15), "texto"], ["Cucharadas de postre (10 ml)", f(ml / 10), "texto"], ["Cucharaditas (5 ml)", f(ml / 5), "texto"], ["Tazas (250 ml)", f(ml / 250), "texto"]];
""",
        "explicacion": """
<h2>Cuántos mililitros tiene una cucharada</h2>
<p>En cocina se usan unas medidas de referencia redondeadas:</p>
<ul>
<li><strong>Cucharada sopera</strong>: 15 ml.</li>
<li><strong>Cucharada de postre</strong>: 10 ml.</li>
<li><strong>Cucharadita</strong> (de café o de té): 5 ml.</li>
<li><strong>Taza</strong>: 250 ml (en recetas de Estados Unidos, unos 240 ml).</li>
</ul>
<code class="formula">cucharadas = ml / 15 · cucharaditas = ml / 5</code>
<p>Ejemplo: 45 ml son 3 cucharadas soperas o 9 cucharaditas.</p>
<p>Las cucharas de casa no son todas iguales, así que el resultado es aproximado. Para medicinas usa siempre el vasito o la jeringa dosificadora que trae el envase, nunca una cuchara de cocina.</p>
<p>Esta calculadora convierte volúmenes. Si quieres pasar gramos de harina o azúcar a tazas o cucharadas, usa la calculadora de gramos a tazas, que tiene en cuenta la densidad de cada ingrediente.</p>
""",
        "faq": [
            ("¿Cuántos ml son una cucharada?", "Una cucharada sopera son unos 15 ml."),
            ("¿Cuántos ml son una cucharadita?", "Unos 5 ml."),
            ("¿Cuántas cucharadas son 100 ml?", "Unas 6,7 cucharadas soperas."),
        ],
        "relacionadas": ["gramos-tazas-cocina", "litros-a-kilos", "onzas-gramos", "litros-galones"],
    },
    {
        "slug": "binario-decimal-hexadecimal",
        "titulo": "Conversor de binario, decimal y hexadecimal",
        "titulo_seo": "Pasar de binario a decimal, hexadecimal y octal (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte números enteros entre binario, octal, decimal y hexadecimal, en cualquier sentido, con números grandes incluidos.",
        "palabras": ["binario a decimal", "decimal a binario", "hexadecimal", "decimal a hexadecimal", "hexadecimal a decimal", "octal", "sistemas de numeracion", "conversor binario", "base 2", "base 16"],
        "intro": "Escribe un número entero y elige en qué sistema está escrito.",
        "campos": [
            {"id": "x", "etiqueta": "Número", "tipo": "texto", "valor": "255", "ejemplo": "Por ejemplo: 255 · 11111111 · FF"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "10",
             "opciones": [("10", "Decimal (base 10)"), ("2", "Binario (base 2)"), ("16", "Hexadecimal (base 16)"), ("8", "Octal (base 8)")]},
        ],
        "calculo": r"""
var s = String(v.x).replace(/[\s_.]/g, "").toUpperCase(), neg = false;
if (s.charAt(0) === "-") { neg = true; s = s.slice(1); }
s = s.replace(/^0X/, "").replace(/^0B/, "");
if (!s) return "Escribe un número.";
if (s.length > 200) return "El número es demasiado largo.";
var base = parseInt(v.de, 10), dig = "0123456789ABCDEF", n = 0n, B = BigInt(base);
for (var i = 0; i < s.length; i++) {
  var d = dig.indexOf(s.charAt(i));
  if (d < 0 || d >= base) return "«" + s.charAt(i) + "» no es una cifra válida en base " + base + ". En " + (base === 2 ? "binario solo valen 0 y 1" : base === 8 ? "octal valen del 0 al 7" : base === 10 ? "decimal valen del 0 al 9" : "hexadecimal valen del 0 al 9 y de la A a la F") + ".";
  n = n * B + BigInt(d);
}
var sg = neg && n !== 0n ? "-" : "";
var bin = n.toString(2);
var grupos = bin.padStart(Math.ceil(bin.length / 4) * 4, "0").replace(/(.{4})(?=.)/g, "$1 ");
return [["Decimal", sg + n.toString(10).replace(/\B(?=(\d{3})+(?!\d))/g, "."), "texto"], ["Binario", sg + bin, "texto"], ["Binario en grupos de 4", sg + grupos, "texto"], ["Hexadecimal", sg + n.toString(16).toUpperCase(), "texto"], ["Octal", sg + n.toString(8), "texto"], ["Bits necesarios", bin.length, "int"]];
""",
        "explicacion": """
<h2>Cómo funcionan los sistemas de numeración</h2>
<p>En un sistema de base b, cada cifra vale su número multiplicado por una potencia de b según su posición, empezando por b⁰ a la derecha.</p>
<ul>
<li><strong>Binario</strong> (base 2): cifras 0 y 1. Es el que usan los ordenadores.</li>
<li><strong>Octal</strong> (base 8): cifras del 0 al 7. Se usa, por ejemplo, en los permisos de archivos de Linux.</li>
<li><strong>Decimal</strong> (base 10): el que usamos a diario.</li>
<li><strong>Hexadecimal</strong> (base 16): cifras del 0 al 9 y de la A (10) a la F (15). Se usa en colores web (#FF0000) y direcciones de memoria.</li>
</ul>
<p>Ejemplo: el binario 11111111 vale 1·2⁷ + 1·2⁶ + … + 1·2⁰ = 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = <strong>255</strong>, que en hexadecimal es <strong>FF</strong> (15 · 16 + 15).</p>
<p>Para pasar de decimal a binario a mano se divide entre 2 una y otra vez y se leen los restos de abajo arriba. Cada cifra hexadecimal equivale exactamente a 4 cifras binarias, por eso el binario se muestra también en grupos de 4.</p>
""",
        "faq": [
            ("¿Cuánto es 1010 en decimal?", "1·8 + 0·4 + 1·2 + 0·1 = 10."),
            ("¿Qué número es FF en decimal?", "255, el valor máximo de un byte."),
            ("¿Admite números negativos o con decimales?", "Admite negativos con el signo delante, pero solo números enteros."),
        ],
        "relacionadas": ["mb-gb", "numeros-romanos", "potencias", "tiempo-descarga"],
    },
    {
        "slug": "yardas-a-metros",
        "titulo": "Conversor de yardas a metros",
        "titulo_seo": "Yardas a metros y metros a yardas (1 yarda = 0,9144 m)",
        "categoria": "conversores",
        "descripcion": "Convierte yardas a metros y metros a yardas, con la equivalencia en pies y pulgadas. Útil para golf, fútbol americano y telas.",
        "palabras": ["yardas a metros", "metros a yardas", "cuanto mide una yarda", "yarda en metros", "yd a m", "golf yardas", "yardas de tela"],
        "intro": "Escribe la longitud y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Longitud", "valor": 100, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "yd", "opciones": [("yd", "Yardas (yd)"), ("m", "Metros (m)")]},
        ],
        "calculo": r"""
if (!(v.x >= 0)) return "Escribe una longitud válida.";
var m = v.de === "yd" ? v.x * 0.9144 : v.x, yd = m / 0.9144;
var r = v.de === "yd" ? [["Metros", m, "num"], ["Yardas", yd, "num"]] : [["Yardas", yd, "num"], ["Metros", m, "num"]];
r.push(["Pies", yd * 3, "num"]); r.push(["Pulgadas", yd * 36, "num"]); r.push(["Centímetros", m * 100, "num"]);
return r;
""",
        "explicacion": """
<h2>Cuánto mide una yarda</h2>
<p>Una yarda equivale exactamente a <strong>0,9144 metros</strong> desde el acuerdo internacional de 1959. Una yarda tiene 3 pies y cada pie, 12 pulgadas, así que una yarda son 36 pulgadas.</p>
<code class="formula">metros = yardas × 0,9144 · yardas = metros / 0,9144</code>
<p>Ejemplo: un campo de fútbol americano mide 100 yardas entre las dos zonas de anotación: 100 × 0,9144 = <strong>91,44 m</strong>.</p>
<p>La yarda se sigue usando en Estados Unidos y Reino Unido, en el golf (distancias de los hoyos y de los palos), en el fútbol americano y en la venta de telas e hilos.</p>
""",
        "faq": [
            ("¿Cuántas yardas tiene un metro?", "Aproximadamente 1,0936 yardas."),
            ("¿Cuántos metros son 150 yardas de golf?", "150 × 0,9144 = 137,16 m."),
            ("¿Una yarda es lo mismo que una vara?", "No exactamente: la vara castellana medía unos 0,836 m, algo menos que la yarda."),
        ],
        "relacionadas": ["metros-pies", "km-millas", "cm-pulgadas", "pulgadas-a-milimetros"],
    },
    {
        "slug": "acres-a-hectareas",
        "titulo": "Conversor de acres a hectáreas",
        "titulo_seo": "Acres a hectáreas y metros cuadrados (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte acres a hectáreas y metros cuadrados, o hectáreas y m² a acres. 1 acre = 4.046,86 m² = 0,4047 hectáreas.",
        "palabras": ["acres a hectareas", "hectareas a acres", "acre en metros cuadrados", "cuanto es un acre", "acre", "superficie de terreno", "acres a m2"],
        "intro": "Escribe la superficie y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Superficie", "valor": 10, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "ac", "opciones": [("ac", "Acres"), ("ha", "Hectáreas (ha)"), ("m2", "Metros cuadrados (m²)")]},
        ],
        "calculo": r"""
if (!(v.x >= 0)) return "Escribe una superficie válida.";
var A = 4046.8564224, F = { ac: A, ha: 10000, m2: 1 };
var m2 = v.x * F[v.de];
var ac = ["Acres", m2 / A, "num"], ha = ["Hectáreas", m2 / 10000, "num"], mm = ["Metros cuadrados", m2, "num"];
var r = v.de === "ac" ? [ha, mm, ac] : v.de === "ha" ? [ac, mm, ha] : [ac, ha, mm];
r.push(["Kilómetros cuadrados", (m2 / 1e6).toLocaleString("es-ES", { maximumFractionDigits: 6 }), "texto"]);
r.push(["Campos de fútbol de 105 × 68 m (aprox.)", m2 / 7140, "num"]);
return r;
""",
        "explicacion": """
<h2>Cuánto es un acre</h2>
<p>El acre es una unidad de superficie anglosajona. Un acre internacional equivale exactamente a <strong>4.046,8564224 m²</strong>, es decir, unas <strong>0,4047 hectáreas</strong>. Una hectárea son 10.000 m², así que una hectárea son unos 2,471 acres.</p>
<code class="formula">hectáreas = acres × 0,40468564224 · acres = hectáreas × 2,4710538</code>
<p>Ejemplo: una finca de 10 acres mide 10 × 4.046,86 = 40.468,56 m², es decir, <strong>4,05 hectáreas</strong>.</p>
<p>Para hacerte una idea: un acre es algo más de la mitad de un campo de fútbol de 105 × 68 m (7.140 m²). Se usa en Estados Unidos, Reino Unido y en anuncios de fincas y ranchos.</p>
""",
        "faq": [
            ("¿Cuántas hectáreas son 100 acres?", "Unas 40,47 hectáreas."),
            ("¿Cuántos acres tiene una hectárea?", "Aproximadamente 2,47 acres."),
            ("¿Cuántos metros cuadrados tiene un acre?", "4.046,86 m²."),
        ],
        "relacionadas": ["hectareas-metros", "pies-cuadrados-metros", "area-terreno-irregular", "yardas-a-metros"],
    },
    {
        "slug": "autonomia-bateria-mah",
        "titulo": "Calculadora de cargas de una batería externa (mAh)",
        "titulo_seo": "¿Cuántas cargas da una batería externa? Calculadora por mAh",
        "categoria": "conversores",
        "descripcion": "Calcula cuántas veces carga tu móvil una batería externa (power bank) según sus mAh, y su energía en Wh, teniendo en cuenta las pérdidas.",
        "palabras": ["bateria externa", "power bank", "cuantas cargas", "mah", "10000 mah cuantas cargas", "20000 mah", "mah a wh", "powerbank movil"],
        "intro": "Escribe la capacidad de la batería externa y la de tu móvil, las dos en mAh. La eficiencia cubre las pérdidas de la conversión de voltaje y el calor.",
        "campos": [
            {"id": "pb", "etiqueta": "Capacidad de la batería externa", "valor": 10000, "min": 0, "paso": "any", "unidad": "mAh"},
            {"id": "mov", "etiqueta": "Capacidad de la batería del móvil", "valor": 4500, "min": 0, "paso": "any", "unidad": "mAh"},
            {"id": "ef", "etiqueta": "Eficiencia real", "valor": 65, "min": 1, "max": 100, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.pb > 0) || !(v.mov > 0)) return "Escribe las dos capacidades en mAh.";
if (!(v.ef > 0 && v.ef <= 100)) return "La eficiencia tiene que estar entre 1 y 100 %.";
var util = v.pb * v.ef / 100, cargas = util / v.mov;
return [["Cargas completas del móvil", cargas, "num"], ["mAh que llegan de verdad al móvil", util, "int"], ["Energía de la batería externa (a 3,7 V)", (v.pb * 3.7 / 1000).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " Wh", "texto"], ["Porcentaje de batería que recupera el móvil", cargas * 100, "pct"]];
""",
        "explicacion": """
<h2>Por qué una batería de 10.000 mAh no da 10.000 mAh</h2>
<p>Los mAh de una batería externa se miden a la tensión de sus celdas (unos 3,7 V), pero el USB entrega 5 V o más, y el móvil vuelve a bajar la tensión para cargar su batería. En cada conversión se pierde energía en forma de calor. En la práctica llega al móvil entre un <strong>60 % y un 70 %</strong> de lo que indica la batería externa.</p>
<code class="formula">cargas = mAh de la batería externa × eficiencia / mAh del móvil</code>
<p>Ejemplo: una batería de 10.000 mAh con un 65 % de eficiencia entrega unos 6.500 mAh útiles. Con un móvil de 4.500 mAh, son 6.500 / 4.500 = <strong>1,44 cargas</strong> completas.</p>
<p>La energía en vatios hora (Wh) se calcula multiplicando los mAh por la tensión nominal (3,7 V) y dividiendo entre 1000. Es el dato que suelen pedir las aerolíneas para llevarla en el avión; consulta su límite antes de viajar.</p>
""",
        "faq": [
            ("¿Cuántas cargas da una batería de 20.000 mAh?", "Con un móvil de 4.500 mAh y un 65 % de eficiencia, unas 2,9 cargas."),
            ("¿Dónde veo los mAh de mi móvil?", "En la ficha técnica del fabricante o en la caja; suelen estar entre 3.000 y 5.500 mAh."),
            ("¿La carga rápida gasta más batería externa?", "Puede bajar un poco la eficiencia por el calor, pero la diferencia suele ser pequeña."),
        ],
        "relacionadas": ["consumo-electrico", "mb-gb", "datos-moviles", "consumo-electrodomesticos"],
    },
    {
        "slug": "consumo-l100km-a-kml",
        "titulo": "Conversor de consumo: L/100 km a km/l y mpg",
        "titulo_seo": "Pasar consumo de L/100 km a km/l y millas por galón (mpg)",
        "categoria": "conversores",
        "descripcion": "Convierte el consumo de un coche entre litros a los 100 km, kilómetros por litro y millas por galón (mpg) de EE. UU. y del Reino Unido.",
        "palabras": ["l/100km a km/l", "km por litro", "millas por galon", "mpg a l/100km", "consumo coche", "km/l a l/100km", "mpg"],
        "intro": "Escribe el consumo y elige en qué unidad está. En España se usa L/100 km; en América Latina, km/l; en EE. UU. y Reino Unido, mpg.",
        "campos": [
            {"id": "x", "etiqueta": "Consumo", "valor": 6.5, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "l100", "opciones": [("l100", "Litros a los 100 km (L/100 km)"), ("kml", "Kilómetros por litro (km/l)"), ("us", "Millas por galón de EE. UU. (mpg US)"), ("uk", "Millas por galón imperial (mpg UK)")]},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "Escribe un consumo mayor que 0.";
var US = 100 * 3.785411784 / 1.609344, UK = 100 * 4.54609 / 1.609344;
var l = { l100: v.x, kml: 100 / v.x, us: US / v.x, uk: UK / v.x }[v.de];
var t = function (x, u) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " " + u; };
var r = [["Litros a los 100 km", t(l, "L/100 km"), "texto"], ["Kilómetros por litro", t(100 / l, "km/l"), "texto"], ["Millas por galón (EE. UU.)", t(US / l, "mpg"), "texto"], ["Millas por galón (Reino Unido)", t(UK / l, "mpg"), "texto"]];
var i = { l100: 0, kml: 1, us: 2, uk: 3 }[v.de];
r.push(r.splice(i, 1)[0]);
return r;
""",
        "explicacion": """
<h2>Cómo se convierte el consumo</h2>
<p>Los litros a los 100 km miden cuánto combustible gastas para una distancia fija: cuanto <strong>menos</strong>, mejor. Los km/l y las mpg miden lo contrario, cuánta distancia recorres con una cantidad fija de combustible: cuanto <strong>más</strong>, mejor. Por eso la conversión es una división y no una multiplicación.</p>
<code class="formula">km/l = 100 / (L/100 km) · mpg EE. UU. = 235,21 / (L/100 km) · mpg R. U. = 282,48 / (L/100 km)</code>
<p>Las constantes salen de las equivalencias exactas: una milla son 1,609344 km, un galón de EE. UU. son 3,785411784 litros y un galón imperial británico, 4,54609 litros.</p>
<p>Ejemplo: un coche que gasta 6,5 L/100 km recorre 100 / 6,5 = <strong>15,38 km por litro</strong>, que son 36,19 mpg en EE. UU. y 43,46 mpg en el Reino Unido.</p>
""",
        "faq": [
            ("¿Cuántos km/l son 5 L/100 km?", "100 / 5 = 20 km por litro."),
            ("¿Por qué las mpg británicas son más altas que las americanas?", "Porque el galón imperial (4,55 L) es más grande que el de EE. UU. (3,79 L): con más litros se recorren más millas."),
            ("¿Cuántos L/100 km son 30 mpg?", "En EE. UU., 235,21 / 30 = 7,84 L/100 km; en el Reino Unido, 282,48 / 30 = 9,42 L/100 km."),
        ],
        "relacionadas": ["consumo-combustible", "coste-viaje-coche", "litros-galones", "km-millas"],
    },
    {
        "slug": "kelvin-celsius",
        "titulo": "Conversor de Kelvin a Celsius y Fahrenheit",
        "titulo_seo": "Kelvin a Celsius y Fahrenheit (y al revés): conversor de temperatura",
        "categoria": "conversores",
        "descripcion": "Convierte temperaturas entre kelvin (K), grados Celsius, Fahrenheit y Rankine, con la fórmula y aviso si bajas del cero absoluto.",
        "palabras": ["kelvin a celsius", "celsius a kelvin", "kelvin a fahrenheit", "grados kelvin", "cero absoluto", "273,15", "rankine"],
        "intro": "Escribe la temperatura y elige en qué escala está.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura", "valor": 300, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "k", "opciones": [("k", "Kelvin (K)"), ("c", "Grados Celsius (°C)"), ("f", "Grados Fahrenheit (°F)"), ("r", "Grados Rankine (°R)")]},
        ],
        "calculo": r"""
if (typeof v.t !== "number" || isNaN(v.t)) return "Escribe una temperatura.";
var k = { k: v.t, c: v.t + 273.15, f: (v.t + 459.67) * 5 / 9, r: v.t * 5 / 9 }[v.de];
if (k < -1e-9) return "Esa temperatura está por debajo del cero absoluto (0 K = −273,15 °C), que es imposible.";
var t = function (x, u) { return (Math.abs(x) < 1e-9 ? 0 : x).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " " + u; };
var r = [["Kelvin", t(k, "K"), "texto"], ["Celsius", t(k - 273.15, "°C"), "texto"], ["Fahrenheit", t(k * 9 / 5 - 459.67, "°F"), "texto"], ["Rankine", t(k * 9 / 5, "°R"), "texto"]];
var i = { k: 0, c: 1, f: 2, r: 3 }[v.de];
r.push(r.splice(i, 1)[0]);
return r;
""",
        "explicacion": """
<h2>Fórmulas entre kelvin, Celsius y Fahrenheit</h2>
<p>El kelvin es la unidad de temperatura del Sistema Internacional. Empieza en el <strong>cero absoluto</strong> (0 K), la temperatura más baja posible, y sus grados tienen el mismo tamaño que los Celsius. Por eso basta con sumar o restar 273,15. Los kelvin se escriben sin el símbolo de grado: 300 K, no 300 °K.</p>
<code class="formula">K = °C + 273,15 · °C = K − 273,15 · °F = K × 9/5 − 459,67 · °R = K × 9/5</code>
<p>Ejemplo: 300 K son 300 − 273,15 = <strong>26,85 °C</strong> y 300 × 1,8 − 459,67 = 80,33 °F.</p>
<p>Algunas referencias: el agua se congela a 273,15 K y hierve a 373,15 K a nivel del mar. La temperatura ambiente suele tomarse como 293 o 298 K (20 o 25 °C).</p>
""",
        "faq": [
            ("¿Cuántos grados Celsius son 0 K?", "−273,15 °C, el cero absoluto."),
            ("¿Cómo paso de Celsius a kelvin?", "Sumando 273,15. Por ejemplo, 25 °C son 298,15 K."),
            ("¿Puede haber kelvin negativos?", "No: 0 K es el límite inferior de la temperatura."),
        ],
        "relacionadas": ["celsius-fahrenheit", "notacion-cientifica", "calorias-a-kilojulios"],
    },
    {
        "slug": "talla-ropa",
        "titulo": "Conversor de tallas de ropa: Europa, EE. UU., Reino Unido e Italia",
        "titulo_seo": "Equivalencia de tallas de ropa EU, US, UK e IT (mujer y hombre)",
        "categoria": "conversores",
        "descripcion": "Convierte tallas de ropa de mujer y chaquetas de hombre entre la talla española o europea, la de EE. UU., Reino Unido e Italia, y su talla en letras.",
        "palabras": ["talla de ropa", "talla us a española", "talla uk", "talla italiana", "equivalencia tallas", "talla 38 en us", "tallas ropa mujer", "talla xs s m l"],
        "intro": "Elige si es ropa de mujer o una chaqueta, americana o abrigo de hombre, escribe la talla y en qué sistema está. Cada marca tiene su patrón: tómalo como orientación.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de prenda", "tipo": "opciones", "valor": "m", "opciones": [("m", "Ropa de mujer (vestidos, blusas, pantalones)"), ("h", "Hombre: chaquetas, americanas y abrigos")]},
            {"id": "x", "etiqueta": "Talla", "valor": 38, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "eu", "opciones": [("eu", "Talla española o europea (ES / FR / EU)"), ("us", "Talla de EE. UU."), ("uk", "Talla del Reino Unido"), ("it", "Talla italiana")]},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "Escribe la talla.";
var eu, r;
if (v.tipo === "m") {
  eu = { eu: v.x, us: v.x + 32, uk: v.x + 28, it: v.x - 4 }[v.de];
  if (eu < 30 || eu > 56) return "Esa talla no parece de ropa de mujer adulta: revisa el número y el sistema.";
  var le = { 30: "XXS", 32: "XXS", 34: "XS", 36: "S", 38: "M", 40: "L", 42: "XL", 44: "XXL" };
  var L = le[Math.round(eu / 2) * 2] || (eu > 44 ? "3XL o más" : "XXS");
  r = [["Talla española / europea", eu, "num"], ["Talla de EE. UU.", eu - 32, "num"], ["Talla del Reino Unido", eu - 28, "num"], ["Talla italiana", eu + 4, "num"], ["Talla en letras (aproximada)", L, "texto"]];
} else {
  eu = { eu: v.x, us: v.x + 10, uk: v.x + 10, it: v.x }[v.de];
  if (eu < 40 || eu > 66) return "Esa talla no parece de chaqueta de hombre adulto: revisa el número y el sistema.";
  var lh = { 44: "XS", 46: "S", 48: "M", 50: "L", 52: "XL", 54: "XXL", 56: "3XL" };
  var L2 = lh[Math.round(eu / 2) * 2] || (eu > 56 ? "4XL o más" : "XS o menos");
  r = [["Talla española / europea", eu, "num"], ["Talla de EE. UU. y Reino Unido", eu - 10, "num"], ["Talla italiana", eu, "num"], ["Talla en letras (aproximada)", L2, "texto"], ["Contorno de pecho aproximado", Math.round(eu * 2) + " cm", "texto"]];
}
r.forEach(function (x) { if (x[2] === "num") { x[1] = x[1].toLocaleString("es-ES", { maximumFractionDigits: 1 }); x[2] = "texto"; } });
return r;
""",
        "explicacion": """
<h2>Cómo se convierten las tallas de ropa</h2>
<p>Las tallas de ropa no siguen una norma única en todo el mundo, pero las equivalencias más usadas por las tiendas son estas:</p>
<ul>
<li><strong>Mujer</strong>: la talla española o francesa es la del Reino Unido más 28 y la de EE. UU. más 32. La italiana es 4 números mayor que la española. Así, una 38 española es una 10 británica, una 6 americana y una 42 italiana.</li>
<li><strong>Chaquetas y trajes de hombre</strong>: la talla europea es la mitad del contorno de pecho en centímetros, y la de EE. UU. y Reino Unido es el contorno en pulgadas, que coincide con la europea menos 10. Una 50 europea es una 40 americana.</li>
</ul>
<code class="formula">Mujer: EU = UK + 28 = US + 32 · IT = EU + 4 · Hombre (chaquetas): EU = US + 10</code>
<p>Las tallas en letras (S, M, L…) varían mucho entre marcas y países: una M de una marca estadounidense suele ser más grande que una M europea. Siempre que puedas, compara con la tabla de medidas de la marca.</p>
""",
        "faq": [
            ("¿Qué talla de EE. UU. es una 38 española de mujer?", "Una 6 en EE. UU. y una 10 en el Reino Unido."),
            ("¿Una talla 40 italiana es una 40 española?", "No: en mujer, la italiana es 4 números mayor. Una 40 italiana equivale a una 36 española."),
            ("¿Qué talla europea es una chaqueta 42 de EE. UU.?", "Una 52."),
        ],
        "relacionadas": ["talla-zapatos", "cm-pulgadas", "peso-ideal"],
    },
{
        "slug": "vatios-a-amperios",
        "titulo": "Calculadora de vatios a amperios (y amperios a vatios)",
        "titulo_seo": "Pasar vatios a amperios y amperios a vatios: monofásica, trifásica y continua",
        "categoria": "conversores",
        "descripcion": "Convierte vatios a amperios o amperios a vatios en corriente continua, monofásica (230 V) o trifásica (400 V), con el factor de potencia.",
        "palabras": ["vatios a amperios", "amperios a vatios", "watts a amperes", "cuantos amperios son", "trifasica", "monofasica", "factor de potencia", "intensidad electrica"],
        "intro": "Elige qué quieres convertir y el tipo de instalación. En una casa en España la corriente es monofásica a 230 V; en naves y algunos chalés, trifásica a 400 V.",
        "campos": [
            {"id": "modo", "etiqueta": "Quiero pasar", "tipo": "opciones", "valor": "w2a", "opciones": [("w2a", "De vatios a amperios"), ("a2w", "De amperios a vatios")]},
            {"id": "tipo", "etiqueta": "Tipo de corriente", "tipo": "opciones", "valor": "mono", "opciones": [("mono", "Alterna monofásica (enchufes de casa)"), ("tri", "Alterna trifásica"), ("dc", "Continua (baterías, placas solares, coche)")]},
            {"id": "p", "etiqueta": "Potencia", "valor": 2300, "min": 0, "unidad": "W", "segun": {"modo": {"w2a": "Potencia", "a2w": None}}},
            {"id": "i", "etiqueta": "Intensidad", "valor": 10, "min": 0, "unidad": "A", "segun": {"modo": {"w2a": None, "a2w": "Intensidad"}}},
            {"id": "u", "etiqueta": "Tensión", "valor": 230, "min": 0, "unidad": "V", "ayuda": "230 V en monofásica, 400 V entre fases en trifásica, 12 o 24 V en baterías."},
            {"id": "fp", "etiqueta": "Factor de potencia (cos φ)", "valor": 1, "min": 0, "max": 1, "ayuda": "1 para estufas, hornos y bombillas; 0,8 a 0,9 para motores y aparatos con motor.", "segun": {"tipo": {"mono": "Factor de potencia (cos φ)", "tri": "Factor de potencia (cos φ)", "dc": None}}},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.u > 0)) return "Escribe la tensión en voltios.";
var fp = v.tipo === "dc" ? 1 : v.fp;
if (!(fp > 0 && fp <= 1)) return "El factor de potencia tiene que estar entre 0 y 1 (por ejemplo, 0,9).";
var k = v.tipo === "tri" ? Math.sqrt(3) : 1;
var p, i;
if (v.modo === "w2a") { if (!(v.p > 0)) return "Escribe la potencia en vatios."; p = v.p; i = p / (k * v.u * fp); }
else { if (!(v.i > 0)) return "Escribe la intensidad en amperios."; i = v.i; p = k * v.u * i * fp; }
var r = v.modo === "w2a"
  ? [["Intensidad", f(i, 2) + " A", "texto"], ["Potencia", f(p, 0) + " W (" + f(p / 1000, 2) + " kW)", "texto"]]
  : [["Potencia", f(p, 0) + " W (" + f(p / 1000, 2) + " kW)", "texto"], ["Intensidad", f(i, 2) + " A", "texto"]];
if (v.tipo !== "dc") r.push(["Potencia aparente", f(p / fp / 1000, 2) + " kVA", "texto"]);
r.push(["Fórmula usada", v.tipo === "dc" ? "I = P ÷ V" : v.tipo === "mono" ? "I = P ÷ (V × cos φ)" : "I = P ÷ (√3 × V × cos φ)", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo pasar de vatios a amperios</h2>
<p>La potencia eléctrica (en vatios) es la tensión (en voltios) por la intensidad (en amperios). Según el tipo de corriente, la fórmula cambia un poco:</p>
<code class="formula">Continua: I = P ÷ V · Monofásica: I = P ÷ (V × cos φ) · Trifásica: I = P ÷ (√3 × V × cos φ)</code>
<p>El <strong>factor de potencia</strong> (cos φ) indica qué parte de la corriente se convierte en trabajo útil. En aparatos que solo calientan o iluminan (estufas, hornos, hervidores) vale 1; en motores, compresores y aparatos con fuentes de alimentación suele estar entre 0,8 y 0,95.</p>
<p>Ejemplo: un horno de 2.300 W en un enchufe de 230 V consume 2.300 ÷ 230 = <strong>10 A</strong>. Un motor trifásico de 7.500 W a 400 V con cos φ 0,85 consume 7.500 ÷ (1,732 × 400 × 0,85) ≈ 12,7 A.</p>
<p>Para elegir un enchufe, un cable o un interruptor automático, compara la intensidad con la que soporta: un enchufe normal aguanta 16 A, es decir, unos 3.680 W a 230 V.</p>
""",
        "faq": [
            ("¿Cuántos amperios son 1.000 vatios?", "A 230 V y con factor de potencia 1, unos 4,35 A. A 12 V en continua, 83,3 A."),
            ("¿Cuántos vatios aguanta un enchufe de 16 A?", "A 230 V, 16 × 230 = 3.680 W. Para usos continuos conviene quedarse por debajo."),
            ("¿Qué tensión pongo en trifásica?", "La tensión entre fases, que en España es de 400 V. Entre una fase y el neutro hay 230 V."),
        ],
        "relacionadas": ["ley-de-ohm", "potencia-contratada-luz", "consumo-electrico", "kw-a-cv"],
    },
    {
        "slug": "ley-de-ohm",
        "titulo": "Calculadora de la ley de Ohm: tensión, intensidad, resistencia y potencia",
        "titulo_seo": "Calculadora ley de Ohm: voltaje, intensidad, resistencia y potencia",
        "categoria": "conversores",
        "descripcion": "Escribe dos valores conocidos (voltios, amperios, ohmios o vatios) y calcula los otros dos con la ley de Ohm y la fórmula de la potencia.",
        "palabras": ["ley de ohm", "calcular resistencia", "calcular voltaje", "calcular intensidad", "v = i x r", "ohmios", "voltios amperios", "potencia electrica"],
        "intro": "Elige qué dos datos conoces, escríbelos y verás los otros dos al instante.",
        "campos": [
            {"id": "dato", "etiqueta": "Conozco", "tipo": "opciones", "valor": "vr", "opciones": [("vr", "Tensión y resistencia"), ("vi", "Tensión e intensidad"), ("ir", "Intensidad y resistencia"), ("pv", "Potencia y tensión"), ("pi", "Potencia e intensidad"), ("pr", "Potencia y resistencia")]},
            {"id": "u", "etiqueta": "Tensión", "valor": 230, "min": 0, "unidad": "V", "segun": {"dato": {"vr": "Tensión", "vi": "Tensión", "ir": None, "pv": "Tensión", "pi": None, "pr": None}}},
            {"id": "i", "etiqueta": "Intensidad", "valor": 5, "min": 0, "unidad": "A", "segun": {"dato": {"vr": None, "vi": "Intensidad", "ir": "Intensidad", "pv": None, "pi": "Intensidad", "pr": None}}},
            {"id": "r", "etiqueta": "Resistencia", "valor": 46, "min": 0, "unidad": "Ω", "segun": {"dato": {"vr": "Resistencia", "vi": None, "ir": "Resistencia", "pv": None, "pi": None, "pr": "Resistencia"}}},
            {"id": "p", "etiqueta": "Potencia", "valor": 1150, "min": 0, "unidad": "W", "segun": {"dato": {"vr": None, "vi": None, "ir": None, "pv": "Potencia", "pi": "Potencia", "pr": "Potencia"}}},
        ],
        "calculo": r"""
var f = function (x) { return x.toLocaleString("es-ES", { maximumSignificantDigits: 5 }); };
var U, I, R, P, d = v.dato;
var need = { vr: ["u", "r"], vi: ["u", "i"], ir: ["i", "r"], pv: ["p", "u"], pi: ["p", "i"], pr: ["p", "r"] }[d];
if (need.some(function (k) { return !(v[k] > 0); })) return "Escribe los dos valores que conoces (mayores que cero).";
if (d === "vr") { U = v.u; R = v.r; I = U / R; P = U * U / R; }
else if (d === "vi") { U = v.u; I = v.i; R = U / I; P = U * I; }
else if (d === "ir") { I = v.i; R = v.r; U = I * R; P = I * I * R; }
else if (d === "pv") { P = v.p; U = v.u; I = P / U; R = U * U / P; }
else if (d === "pi") { P = v.p; I = v.i; U = P / I; R = P / (I * I); }
else { P = v.p; R = v.r; U = Math.sqrt(P * R); I = Math.sqrt(P / R); }
return [["Tensión (V)", f(U) + " V", "texto"], ["Intensidad (I)", f(I) + " A", "texto"], ["Resistencia (R)", f(R) + " Ω", "texto"], ["Potencia (P)", f(P) + " W", "texto"]];
""",
        "explicacion": """
<h2>La ley de Ohm y la potencia</h2>
<p>La ley de Ohm relaciona la tensión que se aplica a un conductor, la corriente que lo atraviesa y su resistencia. Junto con la fórmula de la potencia, basta conocer dos de las cuatro magnitudes para sacar las otras dos:</p>
<code class="formula">V = I × R · P = V × I = I² × R = V² ÷ R</code>
<ul>
<li><strong>V</strong>: tensión o voltaje, en voltios (V).</li>
<li><strong>I</strong>: intensidad de corriente, en amperios (A).</li>
<li><strong>R</strong>: resistencia, en ohmios (Ω).</li>
<li><strong>P</strong>: potencia, en vatios (W).</li>
</ul>
<p>Ejemplo: una resistencia de 46 Ω conectada a 230 V deja pasar 230 ÷ 46 = <strong>5 A</strong> y disipa 230 × 5 = <strong>1.150 W</strong>.</p>
<p>La ley de Ohm se cumple en resistencias y aparatos que solo calientan. En motores, fluorescentes o electrónica con corriente alterna entran en juego otros efectos (impedancia y factor de potencia) y los resultados son solo orientativos.</p>
""",
        "faq": [
            ("¿Cómo se calcula la resistencia?", "Dividiendo la tensión entre la intensidad: R = V ÷ I. Por ejemplo, 12 V y 2 A dan 6 Ω."),
            ("¿Qué resistencia necesito para un LED?", "La tensión que sobra dividida entre la corriente del LED: (tensión de la fuente − tensión del LED) ÷ corriente. Con 5 V, un LED de 2 V y 20 mA (0,02 A): 3 ÷ 0,02 = 150 Ω."),
            ("¿Qué es el triángulo de la ley de Ohm?", "Un truco para recordarla: V arriba, I y R abajo. Tapando la que buscas ves la operación: V = I × R, I = V ÷ R y R = V ÷ I."),
        ],
        "relacionadas": ["vatios-a-amperios", "consumo-electrico", "potencias"],
    },
    {
        "slug": "pixeles-a-centimetros",
        "titulo": "Conversor de píxeles a centímetros para imprimir",
        "titulo_seo": "Pasar píxeles a centímetros (y cm a píxeles) según los ppp",
        "categoria": "conversores",
        "descripcion": "Calcula a qué tamaño en centímetros y pulgadas se imprime una imagen según sus píxeles y la resolución (ppp o dpi), o cuántos píxeles necesitas.",
        "palabras": ["pixeles a centimetros", "cm a pixeles", "ppp", "dpi", "resolucion imprimir", "300 ppp", "tamaño de impresion", "megapixeles"],
        "intro": "Escribe el ancho y el alto y la resolución de impresión. Para fotos y carteles que se miran de cerca se usan 300 ppp; para pósteres grandes basta con 150.",
        "campos": [
            {"id": "modo", "etiqueta": "Quiero pasar", "tipo": "opciones", "valor": "px", "opciones": [("px", "De píxeles a centímetros"), ("cm", "De centímetros a píxeles")]},
            {"id": "an", "etiqueta": "Ancho", "valor": 3000, "min": 0, "segun": {"modo": {"px": "Ancho en píxeles", "cm": "Ancho en centímetros"}}},
            {"id": "al", "etiqueta": "Alto", "valor": 2000, "min": 0, "segun": {"modo": {"px": "Alto en píxeles", "cm": "Alto en centímetros"}}},
            {"id": "ppp", "etiqueta": "Resolución", "valor": 300, "min": 1, "unidad": "ppp"},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.an > 0 && v.al > 0)) return "Escribe el ancho y el alto.";
if (!(v.ppp > 0)) return "Escribe la resolución en ppp (por ejemplo, 300).";
var pxA, pxB;
if (v.modo === "px") { pxA = v.an; pxB = v.al; } else { pxA = Math.round(v.an / 2.54 * v.ppp); pxB = Math.round(v.al / 2.54 * v.ppp); }
var cmA = pxA / v.ppp * 2.54, cmB = pxB / v.ppp * 2.54;
var r = v.modo === "px"
  ? [["Tamaño de impresión", f(cmA, 2) + " × " + f(cmB, 2) + " cm", "texto"]]
  : [["Píxeles necesarios", f(pxA, 0) + " × " + f(pxB, 0) + " px", "texto"]];
r.push(["En pulgadas", f(cmA / 2.54, 2) + " × " + f(cmB / 2.54, 2) + " in", "texto"]);
r.push(["Megapíxeles", f(pxA * pxB / 1e6, 1) + " MP", "texto"]);
if (v.modo === "px") r.push(["A 150 ppp (póster)", f(pxA / 150 * 2.54, 1) + " × " + f(pxB / 150 * 2.54, 1) + " cm", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo pasar píxeles a centímetros</h2>
<p>Una imagen digital no tiene un tamaño físico fijo: depende de cuántos píxeles se pongan en cada pulgada al imprimirla. Esa densidad son los <strong>ppp</strong> (píxeles por pulgada, en inglés dpi o ppi). Como una pulgada mide 2,54 cm:</p>
<code class="formula">centímetros = píxeles ÷ ppp × 2,54 · píxeles = centímetros ÷ 2,54 × ppp</code>
<p>Ejemplo: una foto de 3.000 × 2.000 píxeles impresa a 300 ppp mide 3.000 ÷ 300 × 2,54 = <strong>25,4 cm</strong> de ancho y 16,93 cm de alto.</p>
<p>Resoluciones habituales: 300 ppp para fotos, libros y folletos; 150 a 200 ppp para carteles y pósteres que se miran a cierta distancia; 72 a 96 ppp es lo que se usaba como referencia en pantallas, pero no sirve para imprimir con calidad.</p>
""",
        "faq": [
            ("¿Cuántos píxeles necesito para un A4?", "Un A4 mide 21 × 29,7 cm. A 300 ppp son 2.480 × 3.508 píxeles, unos 8,7 megapíxeles."),
            ("¿Cuántos centímetros son 1.000 píxeles?", "Depende de la resolución: a 300 ppp son 8,47 cm; a 96 ppp, 26,46 cm."),
            ("¿Es lo mismo ppp que dpi?", "En la práctica se usan como sinónimos. Estrictamente, dpi son los puntos de tinta de la impresora y ppp los píxeles de la imagen."),
        ],
        "relacionadas": ["cm-pulgadas", "relacion-de-aspecto", "pulgadas-pantalla", "mb-gb"],
    },
    {
        "slug": "relacion-de-aspecto",
        "titulo": "Calculadora de relación de aspecto (16:9, 4:3…) y redimensionar",
        "titulo_seo": "Calcular la relación de aspecto de una imagen o pantalla y redimensionar",
        "categoria": "conversores",
        "descripcion": "Calcula la relación de aspecto de una imagen, vídeo o pantalla (16:9, 4:3, 21:9…) y el alto que le corresponde a un nuevo ancho sin deformarla.",
        "palabras": ["relacion de aspecto", "aspect ratio", "16:9", "4:3", "redimensionar imagen", "proporcion imagen", "resolucion", "21:9"],
        "intro": "Escribe el ancho y el alto originales en píxeles (o en cualquier unidad) y el nuevo ancho que quieres. Verás la proporción y el alto que mantiene la imagen sin deformar.",
        "campos": [
            {"id": "an", "etiqueta": "Ancho original", "valor": 1920, "min": 0},
            {"id": "al", "etiqueta": "Alto original", "valor": 1080, "min": 0},
            {"id": "nu", "etiqueta": "Nuevo ancho", "valor": 1280, "min": 0},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.an > 0 && v.al > 0)) return "Escribe el ancho y el alto originales.";
var a = Math.round(v.an), b = Math.round(v.al);
var mcd = function (x, y) { return y ? mcd(y, x % y) : x; };
var g = mcd(a, b);
var q = v.an / v.al;
var comunes = [[1, 1], [5, 4], [4, 3], [3, 2], [16, 10], [16, 9], [1.85, 1], [2, 1], [21, 9], [2.39, 1], [9, 16], [3, 4], [2, 3], [4, 5]];
var cerca = comunes.reduce(function (m, c) { return Math.abs(c[0] / c[1] - q) < Math.abs(m[0] / m[1] - q) ? c : m; });
var r = [["Relación de aspecto", (a / g) + ":" + (b / g), "texto"], ["En decimal", f(q, 3) + ":1", "texto"],
  ["Formato estándar más cercano", String(cerca[0]).replace(".", ",") + ":" + cerca[1], "texto"]];
if (v.nu > 0) r.push(["Nuevo tamaño sin deformar", f(v.nu, 2) + " × " + f(v.nu / q, 2), "texto"]);
return r;
""",
        "explicacion": """
<h2>Qué es la relación de aspecto y cómo se calcula</h2>
<p>La relación de aspecto es la proporción entre el ancho y el alto de una imagen, un vídeo o una pantalla. Se calcula dividiendo los dos números entre su máximo común divisor:</p>
<code class="formula">relación = (ancho ÷ MCD) : (alto ÷ MCD) · nuevo alto = nuevo ancho × alto ÷ ancho</code>
<p>Ejemplo: 1.920 × 1.080 tiene un MCD de 120, así que su relación es <strong>16:9</strong>. Si quieres reducirla a 1.280 píxeles de ancho sin deformarla, el alto debe ser 1.280 × 1.080 ÷ 1.920 = <strong>720</strong>.</p>
<p>Formatos habituales: 16:9 en televisores, monitores y YouTube; 4:3 en fotos de móvil y televisión antigua; 3:2 en cámaras réflex; 21:9 en monitores ultrapanorámicos y cine; 9:16 en vídeos verticales (TikTok, Reels, Stories) y 4:5 en publicaciones de Instagram.</p>
<p>Algunas resoluciones no encajan exactamente en un formato (por ejemplo, 1.366 × 768 es 683:384); en ese caso fíjate en el formato estándar más cercano.</p>
""",
        "faq": [
            ("¿Qué relación de aspecto es 1920 × 1080?", "16:9, el formato panorámico estándar (Full HD)."),
            ("¿Qué tamaño tiene un vídeo 9:16?", "El habitual es 1.080 × 1.920 píxeles, el formato vertical de TikTok, Reels y Shorts."),
            ("¿Qué relación de aspecto es 2560 × 1080?", "64:27, que se comercializa como 21:9 (ultrapanorámico)."),
        ],
        "relacionadas": ["pixeles-a-centimetros", "pulgadas-pantalla", "mcd-mcm", "regla-de-tres"],
    },
    {
        "slug": "metros-por-segundo-a-km-h",
        "titulo": "Conversor de metros por segundo a km/h y millas por hora",
        "titulo_seo": "Pasar m/s a km/h (y km/h a m/s, mph y pies por segundo)",
        "categoria": "conversores",
        "descripcion": "Convierte velocidades entre metros por segundo, kilómetros por hora, millas por hora y pies por segundo. Ideal para física, deporte y viento.",
        "palabras": ["m/s a km/h", "metros por segundo a kilometros por hora", "km/h a m/s", "mph a km/h", "millas por hora", "pies por segundo", "convertir velocidad"],
        "intro": "Escribe la velocidad y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Velocidad", "valor": 10, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "ms", "opciones": [("ms", "Metros por segundo (m/s)"), ("kmh", "Kilómetros por hora (km/h)"), ("mph", "Millas por hora (mph)"), ("fts", "Pies por segundo (ft/s)")]},
        ],
        "calculo": r"""
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 3 }); };
if (!(v.x >= 0)) return "Escribe una velocidad.";
var ms = v.x * { ms: 1, kmh: 1 / 3.6, mph: 0.44704, fts: 0.3048 }[v.de];
var r = [["Metros por segundo", f(ms) + " m/s", "texto", "ms"], ["Kilómetros por hora", f(ms * 3.6) + " km/h", "texto", "kmh"],
  ["Millas por hora", f(ms / 0.44704) + " mph", "texto", "mph"], ["Pies por segundo", f(ms / 0.3048) + " ft/s", "texto", "fts"]];
r = r.filter(function (x) { return x[3] !== v.de; }).map(function (x) { return x.slice(0, 3); });
if (ms > 0) r.push(["Tiempo en recorrer 100 m", f(100 / ms) + " s", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo pasar metros por segundo a km/h</h2>
<p>Una hora tiene 3.600 segundos y un kilómetro, 1.000 metros. Por eso, para pasar de m/s a km/h se multiplica por 3,6, y para ir al revés se divide entre 3,6:</p>
<code class="formula">km/h = m/s × 3,6 · m/s = km/h ÷ 3,6 · 1 mph = 0,44704 m/s · 1 ft/s = 0,3048 m/s</code>
<p>Ejemplo: 10 m/s son 10 × 3,6 = <strong>36 km/h</strong>, que equivalen a 22,37 millas por hora.</p>
<p>Algunas referencias: una persona andando va a unos 1,4 m/s (5 km/h); un velocista de élite supera los 10 m/s; 120 km/h son 33,3 m/s; el sonido en el aire viaja a unos 343 m/s (1.235 km/h).</p>
""",
        "faq": [
            ("¿Cuántos km/h son 1 m/s?", "3,6 km/h."),
            ("¿Cuántos m/s son 100 km/h?", "100 ÷ 3,6 = 27,78 m/s."),
            ("¿Cuántos km/h son 60 mph?", "96,56 km/h."),
        ],
        "relacionadas": ["km-h-a-nudos", "velocidad-media", "km-millas", "velocidad-a-ritmo"],
    },
    {
        "slug": "grados-a-radianes",
        "titulo": "Conversor de grados a radianes (y radianes a grados)",
        "titulo_seo": "Pasar grados a radianes y radianes a grados, con grados, minutos y segundos",
        "categoria": "conversores",
        "descripcion": "Convierte ángulos entre grados, radianes y grados, minutos y segundos (GMS). Muestra el resultado en múltiplos de π.",
        "palabras": ["grados a radianes", "radianes a grados", "convertir angulos", "grados minutos segundos", "gms a decimal", "pi radianes", "sexagesimal"],
        "intro": "Elige en qué formato tienes el ángulo y escríbelo. Verás su valor en radianes, en grados decimales y en grados, minutos y segundos.",
        "campos": [
            {"id": "de", "etiqueta": "El ángulo está en", "tipo": "opciones", "valor": "gr", "opciones": [("gr", "Grados decimales (°)"), ("rad", "Radianes (rad)"), ("gms", "Grados, minutos y segundos")]},
            {"id": "x", "etiqueta": "Ángulo en grados", "valor": 180, "paso": "any", "segun": {"de": {"gr": "Ángulo en grados", "rad": "Ángulo en radianes", "gms": None}}},
            {"id": "g", "etiqueta": "Grados", "valor": 45, "paso": 1, "segun": {"de": {"gr": None, "rad": None, "gms": "Grados"}}},
            {"id": "m", "etiqueta": "Minutos", "valor": 30, "min": 0, "paso": 1, "segun": {"de": {"gr": None, "rad": None, "gms": "Minutos"}}},
            {"id": "s", "etiqueta": "Segundos", "valor": 0, "min": 0, "paso": "any", "segun": {"de": {"gr": None, "rad": None, "gms": "Segundos"}}},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var deg;
if (v.de === "gr") deg = v.x;
else if (v.de === "rad") deg = v.x * 180 / Math.PI;
else { if (!(v.m >= 0 && v.m < 60 && v.s >= 0 && v.s < 60)) return "Los minutos y los segundos tienen que estar entre 0 y 59."; deg = (v.g < 0 ? -1 : 1) * (Math.abs(v.g) + v.m / 60 + v.s / 3600); }
if (!isFinite(deg)) return "Escribe un ángulo.";
var rad = deg * Math.PI / 180;
var a = Math.abs(deg), G = Math.floor(a), resto = (a - G) * 60, M = Math.floor(resto), S = Math.round((resto - M) * 60 * 100) / 100;
if (S >= 60) { S = 0; M++; } if (M >= 60) { M = 0; G++; }
var gms = (deg < 0 ? "−" : "") + G + "° " + M + "′ " + f(S, 2) + "″";
var r = [];
if (v.de !== "rad") r.push(["En radianes", f(rad, 6) + " rad", "texto"]);
r.push(["En múltiplos de π", f(deg / 180, 6) + " π rad", "texto"]);
if (v.de !== "gr") r.push(["En grados decimales", f(deg, 6) + "°", "texto"]);
if (v.de !== "gms") r.push(["En grados, minutos y segundos", gms, "texto"]);
r.push(["Vueltas completas", f(deg / 360, 4), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo pasar grados a radianes</h2>
<p>Una vuelta completa son 360 grados o 2π radianes, así que 180° equivalen a π radianes. De ahí salen las dos fórmulas:</p>
<code class="formula">radianes = grados × π ÷ 180 · grados = radianes × 180 ÷ π</code>
<p>Ejemplo: 90° son 90 × π ÷ 180 = π/2 ≈ <strong>1,5708 rad</strong>. Y 1 radián son 180 ÷ π ≈ <strong>57,2958°</strong>.</p>
<h2>Grados, minutos y segundos</h2>
<p>En el sistema sexagesimal cada grado tiene 60 minutos (′) y cada minuto 60 segundos (″). Para pasarlo a grados decimales se suma: grados + minutos ÷ 60 + segundos ÷ 3.600. Por ejemplo, 45° 30′ 0″ son 45,5°. Este formato es el habitual en coordenadas GPS, topografía y navegación.</p>
<p>Los radianes son la unidad que usan las calculadoras científicas en modo RAD y lenguajes de programación como JavaScript o Python en sus funciones seno y coseno.</p>
""",
        "faq": [
            ("¿Cuántos radianes son 360 grados?", "2π radianes, unos 6,2832 rad."),
            ("¿Cuántos grados es un radián?", "Unos 57,2958°, es decir, 57° 17′ 44,81″."),
            ("¿Cómo paso 30° a radianes?", "30 × π ÷ 180 = π/6 ≈ 0,5236 rad."),
        ],
        "relacionadas": ["seno-coseno-tangente", "pendiente-porcentaje-grados", "resolver-triangulo", "pitagoras"],
    },
    {
        "slug": "hora-12h-a-24h",
        "titulo": "Conversor de hora de 12 horas (a. m. / p. m.) a 24 horas",
        "titulo_seo": "Pasar la hora de formato 12 horas (AM/PM) a 24 horas y al revés",
        "categoria": "conversores",
        "descripcion": "Convierte una hora con a. m. o p. m. al formato de 24 horas, o una hora de 24 horas a 12 horas. Aclara las dudas de las 12 a. m. y 12 p. m.",
        "palabras": ["am pm a 24 horas", "formato 24 horas", "12 horas a 24 horas", "que hora es pm", "12 am", "12 pm", "hora militar", "convertir hora"],
        "intro": "Escribe la hora tal como la tienes: con a. m. o p. m. (por ejemplo, 3:45 p. m.) para pasarla a 24 horas, o sin ellos (por ejemplo, 18:30) para pasarla a 12 horas.",
        "campos": [
            {"id": "h", "etiqueta": "Hora", "tipo": "texto", "valor": "3:45 p. m.", "ejemplo": "Por ejemplo: 3:45 p. m., 11 am o 18:30"},
        ],
        "calculo": r"""
var t = String(v.h || "").toLowerCase().replace(/\s/g, "");
var dos = function (n) { return (n < 10 ? "0" : "") + n; };
var m12 = t.match(/^(\d{1,2})(?:[:h.](\d{2}))?([ap])\.?m?\.?$/);
if (m12) {
  var h = +m12[1], mi = m12[2] ? +m12[2] : 0;
  if (h < 1 || h > 12 || mi > 59) return "En formato de 12 horas la hora va de 1 a 12 y los minutos de 0 a 59.";
  var h24 = (h % 12) + (m12[3] === "p" ? 12 : 0);
  return [["En formato 24 horas", dos(h24) + ":" + dos(mi), "texto"],
    ["Momento del día", h24 < 6 ? "Madrugada" : h24 < 12 ? "Mañana" : h24 < 14 ? "Mediodía" : h24 < 21 ? "Tarde" : "Noche", "texto"]];
}
var m24 = t.match(/^(\d{1,2})(?:[:h.](\d{2}))?h?$/);
if (m24) {
  var H = +m24[1], M = m24[2] ? +m24[2] : 0;
  if (H > 24 || M > 59 || (H === 24 && M > 0)) return "En formato de 24 horas la hora va de 0 a 23 y los minutos de 0 a 59.";
  H = H % 24;
  var h12 = H % 12 === 0 ? 12 : H % 12;
  return [["En formato 12 horas", h12 + ":" + dos(M) + (H < 12 ? " a. m." : " p. m."), "texto"],
    ["Momento del día", H < 6 ? "Madrugada" : H < 12 ? "Mañana" : H < 14 ? "Mediodía" : H < 21 ? "Tarde" : "Noche", "texto"]];
}
return "No entiendo la hora. Escríbela como 3:45 p. m., 11 am o 18:30.";
""",
        "explicacion": """
<h2>Cómo pasar de a. m. / p. m. a 24 horas</h2>
<p>En el formato de 12 horas, <em>a. m.</em> (ante meridiem) son las horas antes del mediodía y <em>p. m.</em> (post meridiem), las de después. La regla es sencilla:</p>
<code class="formula">a. m.: la hora no cambia (salvo 12 a. m. = 00:00) · p. m.: se suman 12 (salvo 12 p. m. = 12:00)</code>
<p>Ejemplos: 9:15 a. m. son las <strong>09:15</strong>; 3:45 p. m. son las <strong>15:45</strong>; 11:30 p. m. son las <strong>23:30</strong>.</p>
<p>Para ir al revés, si la hora es 13 o más se le restan 12 y se añade p. m.; si es menor que 12 se deja igual con a. m. Las 00:00 son las 12 a. m. (medianoche) y las 12:00, las 12 p. m. (mediodía).</p>
<p>En España y en casi toda Hispanoamérica el formato oficial es el de 24 horas, pero en Estados Unidos, México o Colombia se usa mucho el de 12 horas en la vida diaria.</p>
""",
        "faq": [
            ("¿Las 12 a. m. son mediodía o medianoche?", "Medianoche: las 12 a. m. son las 00:00. Las 12 p. m. son las 12:00 del mediodía."),
            ("¿Qué hora es 7 p. m.?", "Las 19:00."),
            ("¿Qué hora es 20:00 en formato a. m. / p. m.?", "Las 8:00 p. m."),
        ],
        "relacionadas": ["calculadora-horas", "minutos-a-horas", "diferencia-horaria"],
    },
    {
        "slug": "newton-a-kilogramos",
        "titulo": "Conversor de newtons a kilogramos-fuerza y peso en otros planetas",
        "titulo_seo": "Pasar newtons a kilos (kgf) y al revés, y cuánto pesarías en otros planetas",
        "categoria": "conversores",
        "descripcion": "Convierte fuerzas entre newtons, kilonewtons, kilogramos-fuerza y libras-fuerza, y calcula cuánto pesa una masa en la Luna, Marte o Júpiter.",
        "palabras": ["newton a kg", "newtons a kilogramos", "kgf a newton", "kilonewton", "peso en otros planetas", "peso en la luna", "peso en marte", "libras fuerza"],
        "intro": "Elige si quieres convertir una fuerza entre unidades o saber cuánto pesaría una masa en otros planetas.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres hacer", "tipo": "opciones", "valor": "fuerza", "opciones": [("fuerza", "Convertir una fuerza"), ("planeta", "Peso en otros planetas")]},
            {"id": "x", "etiqueta": "Fuerza", "valor": 100, "min": 0, "paso": "any", "segun": {"modo": {"fuerza": "Fuerza", "planeta": None}}},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "n", "opciones": [("n", "Newtons (N)"), ("kn", "Kilonewtons (kN)"), ("kgf", "Kilogramos-fuerza (kgf o kp)"), ("lbf", "Libras-fuerza (lbf)")], "segun": {"modo": {"fuerza": "Está en", "planeta": None}}},
            {"id": "masa", "etiqueta": "Masa", "valor": 70, "unidad": "kg", "min": 0, "paso": "any", "segun": {"modo": {"fuerza": None, "planeta": "Masa"}}},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var G0 = 9.80665;
if (v.modo === "fuerza") {
  if (!(v.x >= 0)) return "Escribe una fuerza.";
  var n = v.x * { n: 1, kn: 1000, kgf: G0, lbf: 4.4482216 }[v.de];
  var r = [["Newtons", f(n, 3) + " N", "texto", "n"], ["Kilonewtons", f(n / 1000, 5) + " kN", "texto", "kn"],
    ["Kilogramos-fuerza", f(n / G0, 3) + " kgf", "texto", "kgf"], ["Libras-fuerza", f(n / 4.4482216, 3) + " lbf", "texto", "lbf"]];
  r = r.filter(function (x) { return x[3] !== v.de; }).map(function (x) { return x.slice(0, 3); });
  r.push(["Masa que pesa eso en la Tierra", f(n / G0, 3) + " kg", "texto"]);
  return r;
}
if (!(v.masa > 0)) return "Escribe la masa en kilos.";
var pl = [["Tierra", G0], ["Luna", 1.62], ["Mercurio", 3.7], ["Venus", 8.87], ["Marte", 3.71], ["Júpiter", 24.79], ["Saturno", 10.44], ["Urano", 8.87], ["Neptuno", 11.15]];
return pl.map(function (p) { return ["En " + p[0], f(v.masa * p[1], 1) + " N (lo que en la Tierra marcarían " + f(v.masa * p[1] / G0, 1) + " kg)", "texto"]; });
""",
        "explicacion": """
<h2>Newtons y kilogramos: fuerza y masa</h2>
<p>El kilogramo mide la <strong>masa</strong> (la cantidad de materia) y el newton mide la <strong>fuerza</strong>. El peso es una fuerza: la que ejerce la gravedad sobre una masa. En la Tierra, la gravedad estándar es 9,80665 m/s², así que una masa de 1 kg pesa 9,80665 N. A esa fuerza se le llama kilogramo-fuerza (kgf) o kilopondio (kp):</p>
<code class="formula">1 kgf = 9,80665 N · 1 kN = 1.000 N ≈ 101,97 kgf · 1 lbf = 4,44822 N · peso (N) = masa (kg) × g</code>
<p>Ejemplo: 100 N equivalen a 100 ÷ 9,80665 = <strong>10,2 kgf</strong>, es decir, al peso de unos 10,2 kg en la Tierra.</p>
<h2>Peso en otros planetas</h2>
<p>Tu masa es la misma en cualquier lugar, pero tu peso cambia con la gravedad. Se usan los valores medios de gravedad en superficie publicados por la NASA: Luna 1,62 m/s², Marte 3,71, Júpiter 24,79 (en su caso, a la altura de las nubes, porque no tiene superficie sólida). Una persona de 70 kg en la Luna pesaría lo que en la Tierra pesan unos 11,6 kg.</p>
""",
        "faq": [
            ("¿Cuántos newtons son 1 kg?", "Una masa de 1 kg pesa 9,80665 N en la Tierra (se suele redondear a 9,8 o a 10 N)."),
            ("¿Cuántos kilos son 1 kN?", "1 kN equivale a unos 101,97 kgf, el peso de unos 102 kg."),
            ("¿Cuánto pesaría en Marte?", "Algo más de un tercio que en la Tierra: la gravedad de Marte es 3,71 m/s², un 38 % de la terrestre."),
        ],
        "relacionadas": ["kg-libras", "bar-psi", "kw-a-cv", "notacion-cientifica"],
    },
    {
        "slug": "wh-a-mah",
        "titulo": "Conversor de Wh a mAh (y mAh a Wh) para baterías",
        "titulo_seo": "Pasar vatios hora (Wh) a miliamperios hora (mAh) y saber si tu batería puede ir en el avión",
        "categoria": "conversores",
        "descripcion": "Convierte la capacidad de una batería o powerbank entre Wh y mAh según su voltaje, y comprueba los límites de Wh para llevarla en el avión.",
        "palabras": ["wh a mah", "mah a wh", "vatios hora", "powerbank avion", "bateria avion 100 wh", "capacidad bateria", "miliamperios hora"],
        "intro": "Escribe la capacidad de la batería y su voltaje nominal (en las baterías de litio de móviles y powerbanks suele ser 3,6 o 3,7 V; viene en la etiqueta).",
        "campos": [
            {"id": "de", "etiqueta": "La capacidad está en", "tipo": "opciones", "valor": "mah", "opciones": [("mah", "Miliamperios hora (mAh)"), ("wh", "Vatios hora (Wh)")]},
            {"id": "c", "etiqueta": "Capacidad", "valor": 20000, "min": 0, "paso": "any", "segun": {"de": {"mah": "Capacidad en mAh", "wh": "Capacidad en Wh"}}},
            {"id": "vol", "etiqueta": "Voltaje nominal", "valor": 3.7, "unidad": "V", "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.c > 0 && v.vol > 0)) return "Escribe la capacidad y el voltaje.";
var wh = v.de === "mah" ? v.c * v.vol / 1000 : v.c;
var mah = wh * 1000 / v.vol;
var avion = wh <= 100 ? "Hasta 100 Wh: se puede llevar sin pedir permiso" : wh <= 160 ? "Entre 100 y 160 Wh: necesitas la aprobación de la aerolínea (máximo 2 de repuesto)" : "Más de 160 Wh: no se admite como equipaje de pasajero";
var r = [];
if (v.de === "mah") r.push(["Energía", f(wh, 2) + " Wh", "texto"]); else r.push(["Capacidad", f(mah, 0) + " mAh", "texto"]);
r.push(["En el avión (normas IATA)", avion, "texto"]);
r.push(["Si es un powerbank o batería de repuesto", "Siempre en la cabina, nunca en la maleta facturada", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo pasar mAh a Wh</h2>
<p>Los miliamperios hora (mAh) miden la carga de una batería y los vatios hora (Wh), la energía que guarda. Para pasar de uno a otro hace falta el voltaje nominal:</p>
<code class="formula">Wh = mAh × V ÷ 1.000 · mAh = Wh × 1.000 ÷ V</code>
<p>Ejemplo: un powerbank de 20.000 mAh a 3,7 V guarda 20.000 × 3,7 ÷ 1.000 = <strong>74 Wh</strong>. Usa siempre el voltaje de la propia batería (3,6–3,85 V en celdas de litio): si usas los 5 V del puerto USB, el resultado no coincide con la etiqueta.</p>
<h2>Baterías en el avión</h2>
<p>Según la guía de la IATA para pasajeros que viajan con baterías de litio (Reglamento de Mercancías Peligrosas, edición de 2026), las baterías de iones de litio de hasta 100 Wh se pueden llevar; las de más de 100 Wh y hasta 160 Wh necesitan la aprobación de la aerolínea, con un máximo de dos de repuesto; y las de más de 160 Wh no se admiten. Los powerbanks y las baterías de repuesto van siempre en el equipaje de mano. Cada aerolínea puede poner normas más estrictas (por ejemplo, prohibir cargar el powerbank durante el vuelo), así que consúltala antes de viajar.</p>
<p>Fuente: IATA, <em>Passengers travelling with lithium batteries</em> (iata.org/batteries), 2026.</p>
""",
        "faq": [
            ("¿Cuántos Wh tiene un powerbank de 10.000 mAh?", "Unos 37 Wh a 3,7 V. Se puede llevar en la cabina del avión sin pedir permiso."),
            ("¿Cuántos mAh son 100 Wh?", "Unos 27.000 mAh a 3,7 V. Es el límite para llevar una batería sin aprobación de la aerolínea."),
            ("¿Puedo facturar un powerbank?", "No: los powerbanks y las baterías de litio de repuesto tienen que ir siempre en el equipaje de mano."),
        ],
        "relacionadas": ["autonomia-bateria-mah", "vatios-a-amperios", "ley-de-ohm", "consumo-electrico"],
    },
    {
        "slug": "julios-a-calorias-kwh",
        "titulo": "Conversor de energía: julios, kWh, calorías y BTU",
        "titulo_seo": "Convertir julios a calorías, kWh y BTU (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte energía entre julios, kilojulios, calorías, kilocalorías, vatios hora, kilovatios hora y BTU, al instante.",
        "palabras": ["julios a calorias", "kwh a julios", "julios a kwh", "btu a kwh", "calorias a julios", "conversor energia", "megajulios a kwh"],
        "intro": "Escribe la cantidad de energía y elige su unidad. Te damos el resultado en todas las demás.",
        "campos": [
            {"id": "x", "etiqueta": "Energía", "valor": 1, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "kwh", "opciones": [("j", "Julios (J)"), ("kj", "Kilojulios (kJ)"), ("mj", "Megajulios (MJ)"), ("cal", "Calorías (cal)"), ("kcal", "Kilocalorías (kcal)"), ("wh", "Vatios hora (Wh)"), ("kwh", "Kilovatios hora (kWh)"), ("btu", "BTU")]},
        ],
        "calculo": r"""
var f = function (x) { return Math.abs(x) >= 1e-3 && Math.abs(x) < 1e12 || x === 0 ? x.toLocaleString("es-ES", { maximumSignificantDigits: 7 }) : x.toExponential(4).replace(".", ","); };
if (!(v.x >= 0)) return "Escribe una cantidad de energía.";
var J = { j: 1, kj: 1e3, mj: 1e6, cal: 4.184, kcal: 4184, wh: 3600, kwh: 3.6e6, btu: 1055.05585 };
var nom = { j: "Julios", kj: "Kilojulios", mj: "Megajulios", cal: "Calorías", kcal: "Kilocalorías", wh: "Vatios hora", kwh: "Kilovatios hora", btu: "BTU" };
var sim = { j: "J", kj: "kJ", mj: "MJ", cal: "cal", kcal: "kcal", wh: "Wh", kwh: "kWh", btu: "BTU" };
var e = v.x * J[v.de];
return Object.keys(J).filter(function (k) { return k !== v.de; }).map(function (k) { return [nom[k], f(e / J[k]) + " " + sim[k], "texto"]; });
""",
        "explicacion": """
<h2>Equivalencias de energía</h2>
<p>El julio (J) es la unidad de energía del Sistema Internacional. Las demás se definen a partir de él:</p>
<code class="formula">1 kWh = 3.600.000 J = 3,6 MJ · 1 kcal = 4.184 J · 1 cal = 4,184 J · 1 BTU ≈ 1.055,06 J · 1 Wh = 3.600 J</code>
<p>Ejemplo: 1 kWh equivale a 3.600.000 ÷ 4.184 = <strong>860,4 kcal</strong> y a unas 3.412 BTU.</p>
<h2>Dónde se usa cada unidad</h2>
<ul>
<li><strong>kWh</strong>: la factura de la luz y el gas, las baterías de los coches eléctricos.</li>
<li><strong>kcal</strong>: la energía de los alimentos (en las etiquetas, «calorías» suele querer decir kilocalorías).</li>
<li><strong>BTU</strong>: la potencia de los aires acondicionados (en BTU por hora) en muchos catálogos.</li>
<li><strong>Julios y megajulios</strong>: física, química y algunas etiquetas de combustibles.</li>
</ul>
<p>Se usa la caloría termoquímica (4,184 J), que es la de las etiquetas de alimentos, y la BTU internacional (1.055,05585 J).</p>
""",
        "faq": [
            ("¿Cuántas kilocalorías tiene 1 kWh?", "Unas 860 kcal (3.600.000 J ÷ 4.184 J)."),
            ("¿Cuántos julios son una caloría?", "4,184 julios. Una kilocaloría (la «caloría» de los alimentos) son 4.184 julios."),
            ("¿Cuántos kWh son 1.000 BTU?", "Unos 0,293 kWh. Por eso un aparato de 9.000 BTU/h enfría unos 2,6 kW."),
        ],
        "relacionadas": ["calorias-a-kilojulios", "consumo-electrico", "kw-a-cv", "frigorias-aire-acondicionado"],
    },
    {
        "slug": "pascales-atmosferas",
        "titulo": "Conversor de presión: pascales, atmósferas, mmHg, hPa y bar",
        "titulo_seo": "Convertir pascales a atmósferas, mmHg, hectopascales, bar y metros de columna de agua",
        "categoria": "conversores",
        "descripcion": "Convierte presión entre pascales, kPa, hPa (milibares), bar, atmósferas, mmHg, kg/cm², psi y metros de columna de agua.",
        "palabras": ["pascales a atmosferas", "atm a pa", "mmhg a pascales", "hectopascales a milibares", "presion atmosferica", "metros columna de agua", "kpa a atm", "conversor presion"],
        "intro": "Escribe la presión y elige su unidad. Útil para física, meteorología (hPa), tensión arterial (mmHg) o fontanería (metros de columna de agua).",
        "campos": [
            {"id": "x", "etiqueta": "Presión", "valor": 101325, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "pa", "opciones": [("pa", "Pascales (Pa)"), ("kpa", "Kilopascales (kPa)"), ("hpa", "Hectopascales o milibares (hPa, mbar)"), ("mpa", "Megapascales (MPa)"), ("bar", "Bar"), ("atm", "Atmósferas (atm)"), ("mmhg", "Milímetros de mercurio (mmHg o Torr)"), ("kgcm2", "Kilos por centímetro cuadrado (kg/cm²)"), ("psi", "Psi (lb/in²)"), ("mca", "Metros de columna de agua (m.c.a.)")]},
        ],
        "calculo": r"""
var f = function (x) { return Math.abs(x) >= 1e-3 && Math.abs(x) < 1e12 || x === 0 ? x.toLocaleString("es-ES", { maximumSignificantDigits: 6 }) : x.toExponential(4).replace(".", ","); };
if (!(v.x >= 0)) return "Escribe una presión.";
var P = { pa: 1, kpa: 1e3, hpa: 100, mpa: 1e6, bar: 1e5, atm: 101325, mmhg: 133.322387, kgcm2: 98066.5, psi: 6894.75729, mca: 9806.65 };
var n = { pa: "Pa", kpa: "kPa", hpa: "hPa (mbar)", mpa: "MPa", bar: "bar", atm: "atm", mmhg: "mmHg", kgcm2: "kg/cm²", psi: "psi", mca: "m.c.a." };
var e = v.x * P[v.de];
return Object.keys(P).filter(function (k) { return k !== v.de; }).map(function (k) { return ["En " + n[k], f(e / P[k]) + " " + n[k], "texto"]; });
""",
        "explicacion": """
<h2>Equivalencias de presión</h2>
<p>El pascal (Pa) es la unidad de presión del Sistema Internacional: un newton por metro cuadrado. Es muy pequeño, así que se usan múltiplos:</p>
<code class="formula">1 atm = 101.325 Pa = 1.013,25 hPa = 760 mmHg · 1 bar = 100.000 Pa · 1 kg/cm² = 98.066,5 Pa · 1 m.c.a. = 9.806,65 Pa · 1 psi ≈ 6.894,76 Pa</code>
<p>Ejemplo: 101.325 Pa son exactamente <strong>1 atm</strong>, 1,01325 bar y unos 760 mmHg.</p>
<h2>Dónde se usa cada unidad</h2>
<ul>
<li><strong>Hectopascales o milibares</strong>: en los mapas del tiempo. La presión media a nivel del mar es de 1.013 hPa; por debajo suele haber borrascas y por encima, anticiclones.</li>
<li><strong>mmHg</strong>: la tensión arterial (por ejemplo, 120/80 mmHg) y el vacío.</li>
<li><strong>Bar y kg/cm²</strong>: neumáticos, compresores y calderas; son casi iguales (1 kg/cm² = 0,98 bar).</li>
<li><strong>Metros de columna de agua</strong>: fontanería y bombas. Cada 10 metros de altura de agua son casi 1 bar.</li>
</ul>
""",
        "faq": [
            ("¿Cuántos pascales es una atmósfera?", "101.325 Pa, es decir, 101,325 kPa o 1.013,25 hPa."),
            ("¿Es lo mismo hectopascal que milibar?", "Sí: 1 hPa = 1 mbar = 100 Pa. Por eso en meteorología se usan indistintamente."),
            ("¿Cuántos metros de agua es 1 bar?", "Unos 10,2 metros de columna de agua. Para presión de neumáticos usa el conversor de bar a psi."),
        ],
        "relacionadas": ["bar-psi", "newton-a-kilogramos", "notacion-cientifica"],
    },
    {
        "slug": "litros-por-minuto-caudal",
        "titulo": "Calculadora de caudal: litros por minuto, m³/h y tiempo de llenado",
        "titulo_seo": "Convertir caudal entre litros por minuto, litros por segundo y m³/h, y cuánto tarda en llenarse un depósito",
        "categoria": "conversores",
        "descripcion": "Convierte un caudal entre l/min, l/s, m³/h y galones por minuto, y calcula cuánto tarda en llenarse un depósito, una piscina o un cubo.",
        "palabras": ["litros por minuto", "caudal", "m3/h a l/min", "litros por segundo", "tiempo de llenado", "cuanto tarda en llenarse piscina", "caudal grifo", "medir caudal"],
        "intro": "Escribe el caudal y su unidad. Si quieres saber cuánto tarda en llenarse algo, pon también su capacidad en litros (0 si no lo necesitas).",
        "campos": [
            {"id": "q", "etiqueta": "Caudal", "valor": 12, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "lmin", "opciones": [("lmin", "Litros por minuto (l/min)"), ("ls", "Litros por segundo (l/s)"), ("lh", "Litros por hora (l/h)"), ("m3h", "Metros cúbicos por hora (m³/h)"), ("gpm", "Galones de EE. UU. por minuto (GPM)")]},
            {"id": "cap", "etiqueta": "Capacidad que quieres llenar", "valor": 1000, "unidad": "litros", "min": 0, "paso": "any", "ayuda": "Una bañera, unos 150-200 litros; una piscina de 8 × 4 × 1,5 m, 48.000 litros."},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.q > 0)) return "Escribe un caudal mayor que 0.";
var lmin = v.q * { lmin: 1, ls: 60, lh: 1 / 60, m3h: 1000 / 60, gpm: 3.785411784 }[v.de];
var r = [["Litros por minuto", f(lmin, 3) + " l/min", "texto", "lmin"], ["Litros por segundo", f(lmin / 60, 4) + " l/s", "texto", "ls"], ["Litros por hora", f(lmin * 60, 1) + " l/h", "texto", "lh"],
  ["Metros cúbicos por hora", f(lmin * 60 / 1000, 4) + " m³/h", "texto", "m3h"], ["Galones por minuto (EE. UU.)", f(lmin / 3.785411784, 3) + " GPM", "texto", "gpm"]];
r = r.filter(function (x) { return x[3] !== v.de; }).map(function (x) { return x.slice(0, 3); });
if (v.cap > 0) {
  var min = v.cap / lmin, h = Math.floor(min / 60), m = Math.round(min - h * 60);
  if (m === 60) { h++; m = 0; }
  r.unshift(["Tiempo para llenar " + f(v.cap, 0) + " litros", (h ? h + " h " : "") + (h || m ? m + " min" : f(min * 60, 0) + " s"), "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Conversión de caudal</h2>
<p>El caudal es el volumen de agua (u otro líquido) que pasa en un tiempo. Las equivalencias básicas son:</p>
<code class="formula">1 l/s = 60 l/min = 3,6 m³/h · 1 m³/h = 16,67 l/min · 1 GPM (EE. UU.) = 3,785 l/min</code>
<h2>Tiempo de llenado</h2>
<code class="formula">Tiempo (min) = capacidad (litros) ÷ caudal (l/min)</code>
<p>Ejemplo: una manguera de 12 l/min tarda 1.000 ÷ 12 = 83,3 minutos, es decir, <strong>1 h 23 min</strong>, en llenar un depósito de 1.000 litros. Una piscina de 48.000 litros tardaría unas 67 horas.</p>
<h2>Cómo medir el caudal de un grifo</h2>
<p>Pon un cubo de capacidad conocida (por ejemplo, 10 litros) bajo el grifo abierto del todo y cronometra cuánto tarda en llenarse. Caudal = litros ÷ minutos. Si tarda 50 segundos, el caudal es 10 ÷ (50/60) = 12 l/min. Un grifo de cocina suele dar entre 6 y 12 l/min y una ducha, entre 8 y 15 (las de bajo consumo, menos de 8).</p>
""",
        "faq": [
            ("¿Cuántos litros por minuto son 1 m³/h?", "16,67 litros por minuto (1.000 litros ÷ 60 minutos)."),
            ("¿Cuánto tarda en llenarse una piscina con manguera?", "Depende del caudal: con 15 l/min, una piscina de 30.000 litros tarda unas 33 horas. Mide tu caudal con un cubo y un cronómetro."),
            ("¿Cuál es el caudal normal de una ducha?", "Entre 8 y 15 litros por minuto. Con un reductor o una alcachofa de bajo consumo se puede bajar a 6-8 l/min."),
        ],
        "relacionadas": ["litros-piscina", "capacidad-deposito-litros", "consumo-agua-casa", "metros-cubicos-litros"],
    },
    {
        "slug": "talla-anillo",
        "titulo": "Calculadora de talla de anillo",
        "titulo_seo": "Qué talla de anillo tengo: talla española, europea y de EE. UU. según el diámetro o el contorno",
        "categoria": "conversores",
        "descripcion": "Calcula tu talla de anillo española, europea (ISO) y de EE. UU. a partir del contorno del dedo o del diámetro interior de un anillo que te quede bien.",
        "palabras": ["talla anillo", "medir talla anillo", "talla anillo españa", "talla anillo usa", "diametro anillo", "como saber mi talla de anillo", "tabla tallas anillos"],
        "intro": "Mide el contorno del dedo con una tira de papel o el diámetro interior de un anillo que ya te quede bien, en milímetros.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué has medido", "tipo": "opciones", "valor": "contorno", "opciones": [("contorno", "El contorno del dedo"), ("diam", "El diámetro interior de un anillo")]},
            {"id": "mm", "etiqueta": "Contorno del dedo", "valor": 54, "unidad": "mm", "min": 0, "paso": "any", "segun": {"modo": {"contorno": "Contorno del dedo", "diam": "Diámetro interior del anillo"}}},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.mm > 0)) return "Escribe la medida en milímetros.";
var c = v.modo === "contorno" ? v.mm : v.mm * Math.PI;
var d = c / Math.PI;
if (c < 38 || c > 76) return "La medida no parece la de un dedo: un contorno normal está entre 40 y 75 mm (diámetro de 13 a 24 mm).";
var es = Math.round(c - 40), us = Math.round((d - 11.63) / 0.8128 * 4) / 4;
return [["Talla española", es, "int"], ["Talla europea (ISO 8653)", Math.round(c), "int"], ["Talla de EE. UU. y Canadá", f(us, 2), "texto"],
  ["Contorno interior", f(c, 1) + " mm", "texto"], ["Diámetro interior", f(d, 1) + " mm", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula la talla de anillo</h2>
<p>La norma internacional ISO 8653 define la talla como el <strong>contorno interior del anillo en milímetros</strong>: un anillo de talla 54 mide 54 mm por dentro. En España y en Italia la numeración habitual es ese contorno menos 40:</p>
<code class="formula">Talla europea = contorno (mm) · Talla española ≈ contorno − 40 · Contorno = diámetro × π</code>
<p>La talla de EE. UU. sigue otra escala: cada talla aumenta el diámetro unos 0,81 mm. La talla 7 de EE. UU. tiene un diámetro de unos 17,3 mm.</p>
<p>Ejemplo: un contorno de 54 mm es la talla europea 54, la <strong>talla 14 española</strong> y una talla 7 de EE. UU.</p>
<h2>Cómo medir el dedo en casa</h2>
<ol>
<li>Rodea la base del dedo con una tira de papel o un hilo, sin apretar.</li>
<li>Marca dónde se cruza y mide la longitud con una regla en milímetros.</li>
<li>Comprueba que el anillo pasaría por el nudillo: si es más ancho que la base, mide también ahí y usa la medida mayor.</li>
</ol>
<p>Mide por la tarde y con temperatura normal: los dedos se hinchan con el calor y se encogen con el frío. Las tablas de cada joyería pueden variar media talla, así que, si dudas entre dos, elige la mayor.</p>
""",
        "faq": [
            ("¿Cuál es la talla de anillo más común en mujeres?", "En España suelen estar entre la 12 y la 16 (contorno de 52 a 56 mm). En hombres, entre la 18 y la 24."),
            ("¿Qué hago si estoy entre dos tallas?", "Elige la mayor, sobre todo si el anillo es ancho: cuanto más ancho, más ajustado queda."),
            ("¿Puedo medir con un anillo que ya tengo?", "Sí: mide el diámetro interior de lado a lado en milímetros y elige «el diámetro interior de un anillo»."),
        ],
        "relacionadas": ["talla-ropa", "talla-zapatos", "cm-pulgadas"],
    },
    {
        "slug": "mm-lluvia-a-litros",
        "titulo": "Calculadora de litros de lluvia: mm a litros por metro cuadrado",
        "titulo_seo": "Cuántos litros de lluvia caen: pasar milímetros de lluvia a litros por m² y litros recogidos en un tejado",
        "categoria": "conversores",
        "descripcion": "Convierte milímetros de lluvia en litros por metro cuadrado y calcula cuánta agua cae en un tejado, un jardín o una parcela, y su intensidad por hora.",
        "palabras": ["mm de lluvia a litros", "litros por metro cuadrado", "1 mm de lluvia", "cuantos litros llueve", "agua de lluvia tejado", "recoger agua de lluvia", "intensidad de lluvia mm/h"],
        "intro": "Escribe cuántos milímetros (o litros por m²) ha llovido, la superficie que te interesa y, si quieres, cuánto ha durado la lluvia.",
        "campos": [
            {"id": "mm", "etiqueta": "Lluvia caída", "valor": 25, "unidad": "mm o l/m²", "min": 0, "paso": "any"},
            {"id": "area", "etiqueta": "Superficie", "valor": 100, "unidad": "m²", "min": 0, "paso": "any", "ayuda": "Para un tejado, usa la superficie en planta (vista desde arriba), no la de la pendiente."},
            {"id": "horas", "etiqueta": "Duración de la lluvia", "valor": 2, "unidad": "horas", "min": 0, "paso": "any", "ayuda": "Pon 0 si no la sabes."},
            {"id": "ef", "etiqueta": "Agua que se aprovecha", "valor": 80, "unidad": "%", "min": 0, "max": 100, "paso": 1, "ayuda": "Para recoger agua de un tejado: entre el 75 % y el 90 % según el material. Pon 100 para el total que cae."},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.mm >= 0 && v.area >= 0)) return "Escribe los milímetros de lluvia y la superficie.";
var L = v.mm * v.area, ap = L * Math.min(100, Math.max(0, v.ef)) / 100;
var r = [["Agua que cae en la superficie", f(L, 1) + " litros (" + f(L / 1000, 3) + " m³)", "texto"],
  ["Agua aprovechable (" + f(v.ef, 0) + " %)", f(ap, 1) + " litros", "texto"],
  ["En litros por metro cuadrado", f(v.mm, 2) + " l/m²", "texto"],
  ["En una hectárea", f(v.mm * 10, 1) + " m³ (" + f(v.mm * 10000, 0) + " litros)", "texto"]];
if (v.horas > 0) r.push(["Intensidad media", f(v.mm / v.horas, 2) + " mm/h", "texto"]);
r.push(["Equivale a", f(ap / 150, 1) + " bañeras de 150 litros", "texto"]);
return r;
""",
        "explicacion": """
<h2>1 mm de lluvia = 1 litro por metro cuadrado</h2>
<p>Los pluviómetros miden la altura que alcanzaría el agua si no se escurriera ni se evaporara. Un milímetro de altura sobre un metro cuadrado es un litro:</p>
<code class="formula">1 m² × 0,001 m = 0,001 m³ = 1 litro · Litros = mm × superficie (m²)</code>
<p>Ejemplo: si caen 25 mm sobre un tejado de 100 m², caen 25 × 100 = <strong>2.500 litros</strong>. Si se aprovecha el 80 % (parte se pierde por salpicaduras, evaporación y el primer lavado del tejado), se recogen unos 2.000 litros.</p>
<h2>Intensidad de la lluvia</h2>
<p>La intensidad es la lluvia caída por hora: intensidad = mm ÷ horas. 25 mm en 2 horas son 12,5 mm/h de media. Para saber qué se considera lluvia débil, fuerte o torrencial y si hay avisos en tu zona, consulta la web de tu servicio meteorológico (en España, AEMET).</p>
<h2>Para recoger agua de lluvia</h2>
<p>Multiplica la lluvia media de un mes (en mm) por la superficie en planta del tejado y por el coeficiente de aprovechamiento: así sabrás qué tamaño de depósito tiene sentido. Las tejas y la chapa aprovechan más agua que una cubierta de grava o vegetal.</p>
""",
        "faq": [
            ("¿Cuántos litros son 1 mm de lluvia?", "1 litro por cada metro cuadrado. En una hectárea (10.000 m²), 1 mm son 10.000 litros, es decir, 10 m³."),
            ("¿Es lo mismo l/m² que mm?", "Sí: 10 l/m² y 10 mm de lluvia son exactamente lo mismo."),
            ("¿Cuánta agua puedo recoger de mi tejado?", "Milímetros de lluvia × metros cuadrados del tejado (en planta) × el porcentaje que se aprovecha, entre el 75 % y el 90 %."),
        ],
        "relacionadas": ["metros-cubicos-litros", "capacidad-deposito-litros", "consumo-agua-casa", "litros-por-minuto-caudal"],
    },
    {
        "slug": "resistencias-serie-paralelo",
        "titulo": "Calculadora de resistencias en serie y en paralelo",
        "titulo_seo": "Resistencia equivalente en serie y en paralelo: calculadora online",
        "categoria": "conversores",
        "descripcion": "Calcula la resistencia equivalente de varias resistencias en serie y en paralelo y, si quieres, la corriente con una tensión dada.",
        "palabras": ["resistencia equivalente", "resistencias en paralelo", "resistencias en serie", "circuito", "ohmios", "electronica", "asociacion de resistencias"],
        "intro": "Escribe los valores de las resistencias en ohmios, separados por espacios o por punto y coma. Puedes usar k para kiloohmios (4,7k) y M para megaohmios.",
        "campos": [
            {"id": "rs", "etiqueta": "Resistencias (Ω)", "tipo": "texto", "valor": "100; 220; 470", "ejemplo": "Por ejemplo: 100; 220; 470 o 4,7k 10k"},
            {"id": "u", "etiqueta": "Tensión aplicada (opcional)", "valor": 12, "min": 0, "paso": "any", "unidad": "V"},
        ],
        "calculo": r"""
var fr = function (x) {
  var o = { maximumFractionDigits: 3 };
  if (x >= 1e6) return (x / 1e6).toLocaleString("es-ES", o) + " MΩ";
  if (x >= 1e3) return (x / 1e3).toLocaleString("es-ES", o) + " kΩ";
  return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " Ω";
};
var fi = function (a) { return a >= 1 ? a.toLocaleString("es-ES", { maximumFractionDigits: 3 }) + " A" : (a * 1000).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " mA"; };
var toks = String(v.rs).trim().split(/[;\s]+/).filter(function (s) { return s !== ""; });
var R = [];
for (var i = 0; i < toks.length; i++) {
  var m = toks[i].replace(",", ".").match(/^([0-9]*\.?[0-9]+)\s*([kKM]?)(Ω|ohm|ohmios)?$/);
  if (!m) return "No entiendo «" + toks[i] + "». Escribe números como 220, 4,7k o 1M separados por espacios o punto y coma.";
  var x = parseFloat(m[1]) * (m[2] === "M" ? 1e6 : m[2] ? 1e3 : 1);
  if (!(x > 0)) return "Las resistencias tienen que ser mayores que 0.";
  R.push(x);
}
if (R.length < 2) return "Escribe al menos dos resistencias.";
var serie = 0, inv = 0;
R.forEach(function (x) { serie += x; inv += 1 / x; });
var par = 1 / inv;
var r = [["En serie", fr(serie), "texto"], ["En paralelo", fr(par), "texto"], ["Número de resistencias", R.length, "int"]];
if (v.u > 0) {
  r.push(["Corriente en serie (la misma en todas)", fi(v.u / serie), "texto"]);
  r.push(["Corriente total en paralelo", fi(v.u / par), "texto"]);
  r.push(["Potencia total en serie / en paralelo", (v.u * v.u / serie).toLocaleString("es-ES", { maximumFractionDigits: 3 }) + " W / " + (v.u * v.u / par).toLocaleString("es-ES", { maximumFractionDigits: 3 }) + " W", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Resistencias en serie</h2>
<p>Están una detrás de otra, de modo que por todas pasa la misma corriente. La resistencia equivalente es la suma:</p>
<code class="formula">R = R₁ + R₂ + R₃ + …</code>
<h2>Resistencias en paralelo</h2>
<p>Están conectadas entre los mismos dos puntos, así que todas tienen la misma tensión. La inversa de la equivalente es la suma de las inversas:</p>
<code class="formula">1/R = 1/R₁ + 1/R₂ + 1/R₃ + …</code>
<p>Para dos resistencias hay un atajo: R = R₁·R₂ ÷ (R₁ + R₂). En paralelo, la equivalente siempre es menor que la más pequeña de todas.</p>
<h2>Ejemplo</h2>
<p>Con 100, 220 y 470 Ω: en serie, 790 Ω. En paralelo, 1/R = 0,01 + 0,004545 + 0,002128 = 0,016673, así que R ≈ <strong>59,98 Ω</strong>. Con 12 V, la corriente en serie es 12 ÷ 790 ≈ 15,19 mA (ley de Ohm: I = U ÷ R).</p>
""",
        "faq": [
            ("¿Qué pasa si pongo dos resistencias iguales en paralelo?", "La equivalente es la mitad: dos de 1 kΩ en paralelo dan 500 Ω. Con n resistencias iguales, R ÷ n."),
            ("¿Cómo calculo un circuito mixto?", "Por partes: resuelve primero cada grupo en paralelo, sustitúyelo por su equivalente y súmalo con las que estén en serie."),
            ("¿Qué significa 4k7?", "Es otra forma de escribir 4,7 kΩ (4.700 Ω). Aquí puedes escribirlo como 4,7k."),
        ],
        "relacionadas": ["ley-de-ohm", "codigo-colores-resistencias", "vatios-a-amperios"],
    },
    {
        "slug": "codigo-colores-resistencias",
        "titulo": "Código de colores de resistencias: calculadora",
        "titulo_seo": "Código de colores de resistencias de 4 y 5 bandas: calcular el valor",
        "categoria": "conversores",
        "descripcion": "Calcula el valor en ohmios de una resistencia de 4 o 5 bandas a partir de sus colores, con la tolerancia y el margen mínimo y máximo.",
        "palabras": ["codigo de colores resistencias", "colores resistencia", "valor resistencia", "bandas resistencia", "tolerancia", "resistencia 4 bandas", "resistencia 5 bandas"],
        "intro": "Elige cuántas bandas tiene la resistencia y sus colores, leyendo desde el lado contrario a la banda de tolerancia (normalmente dorada o plateada).",
        "campos": [
            {"id": "nb", "etiqueta": "Número de bandas", "tipo": "opciones", "valor": "4", "opciones": [("4", "4 bandas"), ("5", "5 bandas (precisión)")]},
            {"id": "b1", "etiqueta": "Primera banda (cifra)", "tipo": "opciones", "valor": "4", "opciones": [("0", "Negro (0)"), ("1", "Marrón (1)"), ("2", "Rojo (2)"), ("3", "Naranja (3)"), ("4", "Amarillo (4)"), ("5", "Verde (5)"), ("6", "Azul (6)"), ("7", "Violeta (7)"), ("8", "Gris (8)"), ("9", "Blanco (9)")]},
            {"id": "b2", "etiqueta": "Segunda banda (cifra)", "tipo": "opciones", "valor": "7", "opciones": [("0", "Negro (0)"), ("1", "Marrón (1)"), ("2", "Rojo (2)"), ("3", "Naranja (3)"), ("4", "Amarillo (4)"), ("5", "Verde (5)"), ("6", "Azul (6)"), ("7", "Violeta (7)"), ("8", "Gris (8)"), ("9", "Blanco (9)")]},
            {"id": "b3", "etiqueta": "Tercera banda (cifra)", "tipo": "opciones", "valor": "0", "segun": {"nb": {"4": None, "5": "Tercera banda (cifra)"}}, "opciones": [("0", "Negro (0)"), ("1", "Marrón (1)"), ("2", "Rojo (2)"), ("3", "Naranja (3)"), ("4", "Amarillo (4)"), ("5", "Verde (5)"), ("6", "Azul (6)"), ("7", "Violeta (7)"), ("8", "Gris (8)"), ("9", "Blanco (9)")]},
            {"id": "mul", "etiqueta": "Banda multiplicadora", "tipo": "opciones", "valor": "2", "opciones": [("0", "Negro (×1)"), ("1", "Marrón (×10)"), ("2", "Rojo (×100)"), ("3", "Naranja (×1.000)"), ("4", "Amarillo (×10.000)"), ("5", "Verde (×100.000)"), ("6", "Azul (×1.000.000)"), ("7", "Violeta (×10.000.000)"), ("8", "Gris (×100.000.000)"), ("9", "Blanco (×1.000.000.000)"), ("-1", "Oro (×0,1)"), ("-2", "Plata (×0,01)")]},
            {"id": "tol", "etiqueta": "Banda de tolerancia", "tipo": "opciones", "valor": "5", "opciones": [("1", "Marrón (±1 %)"), ("2", "Rojo (±2 %)"), ("0.5", "Verde (±0,5 %)"), ("0.25", "Azul (±0,25 %)"), ("0.1", "Violeta (±0,1 %)"), ("0.05", "Gris (±0,05 %)"), ("5", "Oro (±5 %)"), ("10", "Plata (±10 %)"), ("20", "Sin banda (±20 %)")]},
        ],
        "calculo": r"""
var fr = function (x) {
  var o = { maximumFractionDigits: 3 };
  if (x >= 1e9) return (x / 1e9).toLocaleString("es-ES", o) + " GΩ";
  if (x >= 1e6) return (x / 1e6).toLocaleString("es-ES", o) + " MΩ";
  if (x >= 1e3) return (x / 1e3).toLocaleString("es-ES", o) + " kΩ";
  return x.toLocaleString("es-ES", o) + " Ω";
};
var cifras = String(v.b1) + String(v.b2) + (String(v.nb) === "5" ? String(v.b3) : "");
var base = parseInt(cifras, 10), e = parseInt(v.mul, 10), t = parseFloat(v.tol);
var R = Math.round(base * Math.pow(10, e) * 1000) / 1000;
if (R === 0) return "Con esos colores el valor es 0 Ω: revisa la primera banda.";
return [
  ["Valor de la resistencia", fr(R), "texto"],
  ["En ohmios", R.toLocaleString("es-ES", { maximumFractionDigits: 3 }) + " Ω", "texto"],
  ["Tolerancia", "±" + t.toLocaleString("es-ES") + " %", "texto"],
  ["Valor real entre", fr(R * (1 - t / 100)) + " y " + fr(R * (1 + t / 100)), "texto"],
];
""",
        "explicacion": """
<h2>Cómo se lee el código de colores</h2>
<p>Cada color vale una cifra: negro 0, marrón 1, rojo 2, naranja 3, amarillo 4, verde 5, azul 6, violeta 7, gris 8 y blanco 9.</p>
<ul>
<li><strong>4 bandas</strong>: las dos primeras son cifras, la tercera es el multiplicador (el número de ceros) y la cuarta, la tolerancia.</li>
<li><strong>5 bandas</strong>: las tres primeras son cifras, la cuarta el multiplicador y la quinta la tolerancia.</li>
</ul>
<code class="formula">Valor = cifras × 10^multiplicador</code>
<p>Ejemplo: amarillo, violeta, rojo y oro = 4 y 7 seguidos de 2 ceros = 4.700 Ω = <strong>4,7 kΩ</strong> con ±5 %, es decir, entre 4.465 y 4.935 Ω.</p>
<p>El multiplicador oro divide entre 10 y el plata entre 100: rojo, rojo, oro = 2,2 Ω.</p>
""",
        "faq": [
            ("¿Por qué lado empiezo a leer?", "Por el contrario a la banda de tolerancia, que suele ser dorada o plateada y está algo separada de las demás. La primera banda suele estar más cerca del extremo."),
            ("¿Cuáles son los colores de una resistencia de 10 kΩ?", "Con 4 bandas: marrón, negro, naranja (1, 0 y tres ceros) y la tolerancia, normalmente oro."),
            ("¿Cuáles son los colores de una resistencia de 220 Ω?", "Rojo, rojo, marrón (2, 2 y un cero) y la tolerancia."),
        ],
        "relacionadas": ["resistencias-serie-paralelo", "ley-de-ohm", "vatios-a-amperios"],
    },
    {
        "slug": "tiempo-carga-movil",
        "titulo": "Cuánto tarda en cargarse el móvil",
        "titulo_seo": "Tiempo de carga del móvil según la batería (mAh) y el cargador (W)",
        "categoria": "conversores",
        "descripcion": "Calcula cuánto tarda en cargarse tu móvil según los mAh de la batería, el porcentaje de carga y la potencia del cargador.",
        "palabras": ["tiempo de carga movil", "cuanto tarda en cargar el movil", "carga rapida", "mah", "cargador", "vatios", "bateria movil"],
        "intro": "Escribe la capacidad de la batería, el porcentaje que tiene ahora y hasta dónde quieres cargar, y la potencia del cargador y del móvil.",
        "campos": [
            {"id": "mah", "etiqueta": "Capacidad de la batería", "valor": 5000, "min": 100, "paso": 1, "unidad": "mAh"},
            {"id": "ini", "etiqueta": "Carga actual", "valor": 20, "min": 0, "max": 100, "paso": 1, "unidad": "%"},
            {"id": "fin", "etiqueta": "Cargar hasta", "valor": 100, "min": 1, "max": 100, "paso": 1, "unidad": "%"},
            {"id": "wc", "etiqueta": "Potencia del cargador", "valor": 25, "min": 1, "paso": "any", "unidad": "W"},
            {"id": "wm", "etiqueta": "Potencia máxima que admite el móvil", "valor": 25, "min": 1, "paso": "any", "unidad": "W"},
        ],
        "calculo": r"""
var fm = function (h) { var m = Math.round(h * 60); return m < 60 ? m + " min" : Math.floor(m / 60) + " h " + (m % 60) + " min"; };
if (!(v.mah > 0 && v.wc > 0 && v.wm > 0)) return "Escribe la capacidad de la batería y la potencia del cargador y del móvil.";
if (!(v.ini >= 0 && v.fin <= 100 && v.fin > v.ini)) return "El porcentaje final tiene que ser mayor que el actual (y como mucho 100 %).";
var wh = v.mah * 3.85 / 1000, p = Math.min(v.wc, v.wm) * 0.85;
var a = Math.max(0, Math.min(v.fin, 80) - v.ini), b = Math.max(0, v.fin - Math.max(v.ini, 80));
var h1 = wh * a / 100 / p, h2 = wh * b / 100 / (p * 0.5);
var r = [["Tiempo de carga estimado", fm(h1 + h2), "texto"], ["Energía de la batería", wh.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " Wh", "texto"], ["Potencia útil (la menor de las dos, con pérdidas)", p.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " W", "texto"]];
if (a > 0 && b > 0) { r.push(["Hasta el 80 %", fm(h1), "texto"]); r.push(["Del 80 % al " + v.fin + " % (más lento)", fm(h2), "texto"]); }
if (v.wc > v.wm) r.push(["Aviso", "El móvil solo admite " + v.wm + " W: un cargador más potente no lo carga más rápido.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se pasa la capacidad de mAh a vatios hora, con la tensión típica de una batería de litio (3,85 V):</p>
<code class="formula">Wh = mAh × 3,85 ÷ 1.000</code>
<p>El móvil carga a la potencia menor entre la del cargador y la que admite, y se pierde alrededor de un 15 % en calor. Hasta el 80 % la carga es rápida; a partir de ahí el móvil reduce la potencia para cuidar la batería, y aquí lo estimamos a la mitad de velocidad.</p>
<p>Ejemplo: 5.000 mAh son 19,25 Wh. Del 20 % al 80 % hacen falta 11,55 Wh, a 25 × 0,85 = 21,25 W: 33 minutos. Del 80 % al 100 % hacen falta 3,85 Wh a 10,6 W: 22 minutos. En total, unos <strong>54 minutos</strong>.</p>
<p>Es una estimación: el tiempo real cambia con la temperatura, con el uso del móvil mientras carga y con el cable.</p>
""",
        "faq": [
            ("¿Un cargador más potente carga más rápido?", "Solo hasta la potencia que admite el móvil. Si el móvil acepta 25 W, un cargador de 65 W no lo cargará más rápido (pero tampoco lo estropea)."),
            ("¿Por qué el último 20 % tarda tanto?", "Porque cerca del 100 % la batería baja la corriente para no calentarse ni degradarse. Muchos móviles también frenan la carga si están calientes."),
            ("¿Es malo cargar el móvil hasta el 100 %?", "No es peligroso, pero mantener la batería siempre al 100 % la desgasta algo más. Por eso muchos móviles ofrecen limitar la carga al 80 % u 85 %."),
        ],
        "relacionadas": ["autonomia-bateria-mah", "wh-a-mah", "vatios-a-amperios", "tiempo-en-el-movil"],
    },
    {
        "slug": "velocidad-angular-rpm",
        "titulo": "Conversor de rpm a rad/s y velocidad lineal de una rueda",
        "titulo_seo": "Pasar rpm a rad/s, Hz y grados por segundo, y calcular la velocidad lineal",
        "categoria": "conversores",
        "descripcion": "Convierte revoluciones por minuto (rpm) a rad/s, hercios y grados por segundo, y calcula la velocidad lineal en el borde de una rueda o polea.",
        "palabras": ["rpm a rad/s", "velocidad angular", "revoluciones por minuto", "rad/s a rpm", "velocidad lineal", "rpm a km/h", "hercios", "polea"],
        "intro": "Escribe la velocidad de giro, elige su unidad y, si quieres la velocidad lineal, el diámetro de la rueda.",
        "campos": [
            {"id": "w", "etiqueta": "Velocidad de giro", "valor": 1000, "min": 0, "paso": "any"},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "rpm", "opciones": [("rpm", "Revoluciones por minuto (rpm)"), ("rad", "Radianes por segundo (rad/s)"), ("hz", "Vueltas por segundo (Hz)"), ("deg", "Grados por segundo (°/s)")]},
            {"id": "d", "etiqueta": "Diámetro de la rueda (opcional)", "valor": 60, "min": 0, "paso": "any", "unidad": "cm"},
        ],
        "calculo": r"""
if (!(v.w >= 0)) return "Escribe una velocidad de giro.";
var k = { rpm: 1 / 60, rad: 1 / (2 * Math.PI), hz: 1, deg: 1 / 360 }[v.de];
var hz = v.w * k, w = hz * 2 * Math.PI;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var r = [
  ["Radianes por segundo", f(w) + " rad/s", "texto"],
  ["Revoluciones por minuto", f(hz * 60) + " rpm", "texto"],
  ["Vueltas por segundo", f(hz) + " Hz", "texto"],
  ["Grados por segundo", f(hz * 360) + " °/s", "texto"],
  ["Tiempo de una vuelta", hz > 0 ? f(1 / hz) + " s" : "—", "texto"],
];
if (v.d > 0) {
  var vl = w * v.d / 200;
  r.push(["Velocidad lineal en el borde", f(vl) + " m/s (" + f(vl * 3.6) + " km/h)", "texto"]);
  r.push(["Distancia por vuelta (circunferencia)", f(Math.PI * v.d / 100) + " m", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p>Una vuelta completa son 2π radianes o 360°. Por eso:</p>
<code class="formula">ω (rad/s) = rpm × 2π ÷ 60 · Hz = rpm ÷ 60 · °/s = rpm × 6</code>
<p>La velocidad lineal en el borde de una rueda de radio r es v = ω · r. Dicho de otra forma: cada vuelta avanza una circunferencia (π × diámetro).</p>
<h2>Ejemplo</h2>
<p>1.000 rpm son 1.000 × 2π ÷ 60 ≈ <strong>104,72 rad/s</strong>, 16,67 vueltas por segundo. Una rueda de 60 cm de diámetro a esa velocidad tiene el borde a 104,72 × 0,30 ≈ 31,42 m/s, es decir, unos <strong>113 km/h</strong>.</p>
""",
        "faq": [
            ("¿Cuántos rad/s son 1 rpm?", "1 rpm = 2π ÷ 60 ≈ 0,1047 rad/s. Y al revés, 1 rad/s ≈ 9,55 rpm."),
            ("¿Cómo paso las rpm de una rueda a km/h?", "Multiplica las rpm por la circunferencia de la rueda (π × diámetro en metros) y por 60 para tener metros por hora; divide entre 1.000 para tener km/h."),
            ("¿Qué son los hercios en una rotación?", "Las vueltas que da por segundo. Un disco duro de 7.200 rpm gira a 120 Hz."),
        ],
        "relacionadas": ["grados-a-radianes", "metros-por-segundo-a-km-h", "velocidad-media", "kw-a-cv"],
    },
    {
        "slug": "megabits-a-megabytes",
        "titulo": "Pasar Mbps a MB/s (megabits a megabytes por segundo)",
        "titulo_seo": "Conversor de Mbps a MB/s: velocidad real de descarga de tu fibra",
        "categoria": "conversores",
        "descripcion": "Convierte la velocidad de tu conexión en Mbps a MB/s de descarga, y al revés. Ve también cuánto tarda en bajar 1 GB.",
        "palabras": ["mbps a mb/s", "megabits a megabytes", "mb/s a mbps", "velocidad de descarga", "600 mbps", "1 gbps", "velocidad fibra", "mbps mbs"],
        "intro": "Escribe la velocidad y elige en qué unidad está. Las operadoras anuncian megabits (Mbps); los navegadores y programas de descarga muestran megabytes (MB/s).",
        "campos": [
            {"id": "x", "etiqueta": "Velocidad", "valor": 600, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "mbps", "opciones": [("mbps", "Megabits por segundo (Mbps)"), ("gbps", "Gigabits por segundo (Gbps)"), ("kbps", "Kilobits por segundo (kbps)"), ("mbs", "Megabytes por segundo (MB/s)"), ("kbs", "Kilobytes por segundo (kB/s)")]},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "Escribe una velocidad mayor que 0.";
var mbps = v.x * { mbps: 1, gbps: 1000, kbps: 0.001, mbs: 8, kbs: 0.008 }[v.u];
var mbs = mbps / 8;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: x < 10 ? 3 : 2 }); };
var ft = function (s) { if (s < 60) return f(s) + " s"; var m = Math.floor(s / 60), r = Math.round(s % 60); if (m < 60) return m + " min " + r + " s"; return Math.floor(m / 60) + " h " + (m % 60) + " min"; };
return [
  ["Megabytes por segundo", f(mbs) + " MB/s", "texto"],
  ["Megabits por segundo", f(mbps) + " Mbps", "texto"],
  ["Mebibytes por segundo (lo que muestran algunos programas)", f(mbps * 1e6 / 8 / 1048576) + " MiB/s", "texto"],
  ["Descarga real aproximada (90 % de la velocidad)", f(mbs * 0.9) + " MB/s", "texto"],
  ["Tiempo teórico para bajar 1 GB", ft(1000 / mbs), "texto"],
];
""",
        "explicacion": """
<h2>Bits y bytes</h2>
<p>Un byte son 8 bits. Las operadoras anuncian la velocidad en <strong>megabits por segundo (Mbps)</strong>, mientras que el navegador o Steam muestran <strong>megabytes por segundo (MB/s)</strong>. Por eso la descarga parece ocho veces más lenta de lo contratado, aunque no lo sea.</p>
<code class="formula">MB/s = Mbps ÷ 8 · Mbps = MB/s × 8</code>
<h2>Ejemplos</h2>
<ul>
<li>100 Mbps = <strong>12,5 MB/s</strong></li>
<li>300 Mbps = <strong>37,5 MB/s</strong></li>
<li>600 Mbps = <strong>75 MB/s</strong></li>
<li>1 Gbps = 1.000 Mbps = <strong>125 MB/s</strong></li>
</ul>
<p>Con 600 Mbps, 1 GB (1.000 MB) tarda en teoría 1.000 ÷ 75 = 13,3 segundos. En la práctica se pierde alrededor de un 10 % por los protocolos de red, y por wifi puede ser bastante menos.</p>
<p>Algunos programas usan mebibytes (MiB, 1.048.576 bytes) en vez de megabytes (1.000.000 bytes), así que muestran una cifra un 5 % menor.</p>
""",
        "faq": [
            ("¿Cuántos MB/s son 1 Gbps?", "125 MB/s en teoría. En la práctica, por cable, se suelen ver entre 110 y 118 MB/s."),
            ("¿Por qué mi descarga va más lenta de lo que pone el contrato?", "Primero, porque el contrato está en megabits y la descarga en megabytes (8 veces menos). Además influyen el wifi, el servidor del que descargas y otros dispositivos que usen la conexión."),
            ("¿Mb y MB son lo mismo?", "No. La b minúscula significa bit y la B mayúscula, byte. 1 MB = 8 Mb."),
        ],
        "relacionadas": ["tiempo-descarga", "mb-gb", "datos-moviles", "binario-decimal-hexadecimal"],
    },
    {
        "slug": "temperatura-horno-gas",
        "titulo": "Temperatura del horno: marcas de gas, °F y °C",
        "titulo_seo": "Conversor de temperatura del horno: Gas Mark, Fahrenheit y Celsius",
        "categoria": "conversores",
        "descripcion": "Pasa la temperatura de una receta de horno de marca de gas (Gas Mark) o grados Fahrenheit a grados Celsius, con el ajuste para horno con ventilador.",
        "palabras": ["gas mark", "marca de gas horno", "350 f a c", "fahrenheit a celsius horno", "temperatura horno", "horno con ventilador", "gas mark 4", "horno convencional"],
        "intro": "Elige en qué viene la temperatura de la receta y escríbela. Verás los grados Celsius, la marca de gas equivalente y cuánto poner si tu horno tiene ventilador.",
        "campos": [
            {"id": "de", "etiqueta": "La receta dice", "tipo": "opciones", "valor": "f", "opciones": [("f", "Grados Fahrenheit (°F)"), ("gas", "Marca de gas (Gas Mark)"), ("c", "Grados Celsius (°C)")]},
            {"id": "t", "etiqueta": "Temperatura en °F", "valor": 350, "min": 0, "paso": "any", "segun": {"de": {"f": "Temperatura en °F", "c": "Temperatura en °C", "gas": None}}},
            {"id": "g", "etiqueta": "Marca de gas", "tipo": "opciones", "valor": "4", "opciones": [("0.25", "1/4"), ("0.5", "1/2"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4"), ("5", "5"), ("6", "6"), ("7", "7"), ("8", "8"), ("9", "9"), ("10", "10")], "segun": {"de": {"f": None, "c": None, "gas": "Marca de gas"}}},
        ],
        "calculo": r"""
var T = [[0.25, 110, 225], [0.5, 120, 250], [1, 140, 275], [2, 150, 300], [3, 170, 325], [4, 180, 350], [5, 190, 375], [6, 200, 400], [7, 220, 425], [8, 230, 450], [9, 240, 475], [10, 260, 500]];
var c;
if (v.de === "gas") { var g = parseFloat(v.g); c = T.filter(function (x) { return x[0] === g; })[0][1]; }
else if (v.de === "f") { if (!(v.t > 0)) return "Escribe la temperatura en °F."; c = (v.t - 32) * 5 / 9; }
else { if (!(v.t > 0)) return "Escribe la temperatura en °C."; c = v.t; }
var gm = T.reduce(function (a, b) { return Math.abs(b[1] - c) < Math.abs(a[1] - c) ? b : a; });
var gs = gm[0] === 0.25 ? "1/4" : gm[0] === 0.5 ? "1/2" : String(gm[0]);
var nivel = c < 130 ? "Muy suave (secar, merengues)" : c < 165 ? "Suave (guisos lentos, bizcochos delicados)" : c < 195 ? "Moderado (bizcochos, galletas, asados)" : c < 225 ? "Fuerte (pan, patatas, gratinar)" : "Muy fuerte (pizza, pan rústico)";
var r = [
  ["Grados Celsius (horno convencional)", Math.round(c) + " °C", "texto"],
  ["Con ventilador (unos 20 °C menos)", Math.round(c - 20) + " °C", "texto"],
  ["Grados Fahrenheit", Math.round(c * 9 / 5 + 32) + " °F", "texto"],
  ["Marca de gas más cercana", "Gas Mark " + gs + " (" + gm[1] + " °C)", "texto"],
  ["Tipo de calor", nivel, "texto"],
];
if (c < 100 || c > 270) r.push(["Aviso", "Esa temperatura queda fuera de la escala de marcas de gas (de 110 a 260 °C).", "texto"]);
return r;
""",
        "explicacion": """
<h2>Tabla de equivalencias</h2>
<p>Las recetas británicas usan la marca de gas (<em>Gas Mark</em>) y las estadounidenses, grados Fahrenheit. Esta es la equivalencia habitual para un horno convencional:</p>
<ul>
<li>Gas 1/4 = 110 °C = 225 °F · Gas 1/2 = 120 °C = 250 °F</li>
<li>Gas 1 = 140 °C = 275 °F · Gas 2 = 150 °C = 300 °F</li>
<li>Gas 3 = 170 °C = 325 °F · Gas 4 = 180 °C = 350 °F</li>
<li>Gas 5 = 190 °C = 375 °F · Gas 6 = 200 °C = 400 °F</li>
<li>Gas 7 = 220 °C = 425 °F · Gas 8 = 230 °C = 450 °F</li>
<li>Gas 9 = 240 °C = 475 °F · Gas 10 = 260 °C = 500 °F</li>
</ul>
<p>De Fahrenheit a Celsius se usa la fórmula de siempre:</p>
<code class="formula">°C = (°F − 32) × 5 ÷ 9</code>
<p>Ejemplo: 350 °F = (350 − 32) × 5 ÷ 9 = 176,7 °C, que en la práctica se redondea a <strong>180 °C</strong> (Gas Mark 4).</p>
<h2>Horno con ventilador</h2>
<p>El aire caliente en movimiento cocina más rápido, así que en un horno con ventilador (convección) se suele bajar unos 20 °C la temperatura de la receta. Si la receta ya está pensada para ventilador (<em>fan</em>), no la bajes.</p>
""",
        "faq": [
            ("¿A cuántos grados es 350 °F?", "A 176,7 °C, que en la cocina se redondea a 180 °C. Es la temperatura típica de bizcochos y galletas."),
            ("¿Qué temperatura es Gas Mark 4?", "180 °C o 350 °F en un horno convencional; unos 160 °C con ventilador."),
            ("¿Siempre hay que bajar 20 grados con ventilador?", "Es la regla general. Si la receta indica 'fan' o 'convección', la temperatura ya está ajustada. Mira el resultado unos minutos antes la primera vez."),
        ],
        "relacionadas": ["celsius-fahrenheit", "gramos-tazas-cocina", "tiempo-coccion-pavo", "mililitros-a-cucharadas"],
    },
    {
        "slug": "distancia-entre-coordenadas",
        "titulo": "Distancia entre dos coordenadas GPS",
        "titulo_seo": "Calcular la distancia en km entre dos coordenadas (latitud y longitud)",
        "categoria": "conversores",
        "descripcion": "Calcula la distancia en línea recta en kilómetros y millas entre dos puntos con su latitud y longitud, y el rumbo inicial.",
        "palabras": ["distancia entre coordenadas", "distancia gps", "latitud longitud distancia", "formula haversine", "distancia en linea recta", "distancia entre dos puntos mapa", "rumbo"],
        "intro": "Escribe la latitud y la longitud de los dos puntos en grados decimales (como las da Google Maps). El sur y el oeste van en negativo.",
        "campos": [
            {"id": "la1", "etiqueta": "Latitud del punto 1", "valor": 40.4168, "min": -90, "max": 90, "paso": "any", "unidad": "°"},
            {"id": "lo1", "etiqueta": "Longitud del punto 1", "valor": -3.7038, "min": -180, "max": 180, "paso": "any", "unidad": "°"},
            {"id": "la2", "etiqueta": "Latitud del punto 2", "valor": 41.3874, "min": -90, "max": 90, "paso": "any", "unidad": "°"},
            {"id": "lo2", "etiqueta": "Longitud del punto 2", "valor": 2.1686, "min": -180, "max": 180, "paso": "any", "unidad": "°"},
        ],
        "calculo": r"""
var p = [v.la1, v.lo1, v.la2, v.lo2].map(Number);
if (!p.every(isFinite)) return "Escribe las cuatro coordenadas.";
if (Math.abs(p[0]) > 90 || Math.abs(p[2]) > 90) return "La latitud tiene que estar entre −90 y 90 grados.";
if (Math.abs(p[1]) > 180 || Math.abs(p[3]) > 180) return "La longitud tiene que estar entre −180 y 180 grados.";
var rad = Math.PI / 180, f1 = p[0] * rad, f2 = p[2] * rad, df = f2 - f1, dl = (p[3] - p[1]) * rad;
var a = Math.sin(df / 2) * Math.sin(df / 2) + Math.cos(f1) * Math.cos(f2) * Math.sin(dl / 2) * Math.sin(dl / 2);
var d = 2 * 6371 * Math.asin(Math.min(1, Math.sqrt(a)));
var y = Math.sin(dl) * Math.cos(f2), x = Math.cos(f1) * Math.sin(f2) - Math.sin(f1) * Math.cos(f2) * Math.cos(dl);
var rb = (Math.atan2(y, x) / rad + 360) % 360;
var dirs = ["norte", "nordeste", "este", "sudeste", "sur", "suroeste", "oeste", "noroeste"];
var g = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
return [
  ["Distancia en línea recta", g(d) + " km", "texto"],
  ["En millas", g(d / 1.609344) + " mi", "texto"],
  ["En millas náuticas", g(d / 1.852) + " NM", "texto"],
  ["Rumbo inicial desde el punto 1", Math.round(rb) + "° (hacia el " + dirs[Math.round(rb / 45) % 8] + ")", "texto"],
];
""",
        "explicacion": """
<h2>La fórmula del semiverseno (haversine)</h2>
<p>La Tierra es (casi) una esfera, así que la distancia más corta entre dos puntos no es una recta en el mapa, sino un arco de círculo máximo. Se calcula con la fórmula del semiverseno, con un radio medio de la Tierra de 6.371 km:</p>
<code class="formula">a = sen²(Δφ/2) + cos φ₁ · cos φ₂ · sen²(Δλ/2) · d = 2 · R · arcsen(√a)</code>
<p>donde φ son las latitudes y λ las longitudes, en radianes.</p>
<h2>Ejemplo</h2>
<p>De la Puerta del Sol de Madrid (40,4168; −3,7038) a la plaza de Cataluña de Barcelona (41,3874; 2,1686) hay unos <strong>505 km</strong> en línea recta, con rumbo inicial hacia el este-nordeste. Por carretera son unos 620 km.</p>
<h2>Precisión</h2>
<p>Como la Tierra está algo achatada, el error es como mucho de alrededor de un 0,5 %. Para distancias de viaje es más que suficiente.</p>
""",
        "faq": [
            ("¿Cómo saco las coordenadas de un sitio?", "En Google Maps, mantén pulsado (o haz clic derecho) sobre el punto: aparecen la latitud y la longitud en grados decimales."),
            ("¿Por qué la distancia es menor que la que da el navegador?", "Porque es en línea recta, a vuelo de pájaro. Por carretera siempre es más, normalmente entre un 20 % y un 40 % más."),
            ("¿Mis coordenadas están en grados, minutos y segundos?", "Pásalas antes a grados decimales con el conversor de coordenadas GMS a decimal."),
        ],
        "relacionadas": ["coordenadas-gms-a-decimal", "km-millas", "millas-nauticas-km", "distancia-entre-dos-puntos"],
    },
    {
        "slug": "coordenadas-gms-a-decimal",
        "titulo": "Coordenadas en grados, minutos y segundos a decimal",
        "titulo_seo": "Conversor de coordenadas GMS a grados decimales y de decimal a GMS",
        "categoria": "conversores",
        "descripcion": "Convierte coordenadas de grados, minutos y segundos (40° 25' 0,5\" N) a grados decimales (40,4168) y al revés, para GPS y Google Maps.",
        "palabras": ["grados minutos segundos a decimal", "coordenadas gms", "convertir coordenadas", "grados decimales", "decimal a grados minutos segundos", "coordenadas gps", "latitud longitud"],
        "intro": "Elige el sentido de la conversión y escribe la coordenada. Sirve igual para latitudes y longitudes.",
        "campos": [
            {"id": "modo", "etiqueta": "Convertir", "tipo": "opciones", "valor": "gms", "opciones": [("gms", "De grados, minutos y segundos a decimal"), ("dec", "De decimal a grados, minutos y segundos")]},
            {"id": "g", "etiqueta": "Grados", "valor": 40, "min": 0, "max": 180, "paso": 1, "unidad": "°", "segun": {"modo": {"gms": "Grados", "dec": None}}},
            {"id": "m", "etiqueta": "Minutos", "valor": 25, "min": 0, "max": 59, "paso": 1, "unidad": "'", "segun": {"modo": {"gms": "Minutos", "dec": None}}},
            {"id": "s", "etiqueta": "Segundos", "valor": 0.48, "min": 0, "max": 60, "paso": "any", "unidad": "\"", "segun": {"modo": {"gms": "Segundos", "dec": None}}},
            {"id": "h", "etiqueta": "Hemisferio", "tipo": "opciones", "valor": "N", "opciones": [("N", "Norte (N)"), ("S", "Sur (S)"), ("E", "Este (E)"), ("O", "Oeste (O / W)")], "segun": {"modo": {"gms": "Hemisferio", "dec": None}}},
            {"id": "d", "etiqueta": "Coordenada en grados decimales", "valor": -3.7038, "min": -180, "max": 180, "paso": "any", "unidad": "°", "segun": {"modo": {"gms": None, "dec": "Coordenada en grados decimales"}}},
            {"id": "t", "etiqueta": "Es una", "tipo": "opciones", "valor": "lon", "opciones": [("lat", "Latitud"), ("lon", "Longitud")], "segun": {"modo": {"gms": None, "dec": "Es una"}}},
        ],
        "calculo": r"""
var f = function (x, n) { return x.toLocaleString("es-ES", { maximumFractionDigits: n }); };
if (v.modo === "gms") {
  var g = Number(v.g), m = Number(v.m), s = Number(v.s);
  if (![g, m, s].every(isFinite) || g < 0 || m < 0 || s < 0) return "Escribe los grados, minutos y segundos sin signo y elige el hemisferio.";
  if (m >= 60 || s >= 60) return "Los minutos y los segundos tienen que ser menores que 60.";
  var dec = g + m / 60 + s / 3600, lat = v.h === "N" || v.h === "S";
  if (lat && dec > 90) return "Una latitud no puede pasar de 90°.";
  if (dec > 180) return "Una longitud no puede pasar de 180°.";
  if (v.h === "S" || v.h === "O") dec = -dec;
  return [
    ["Grados decimales", f(dec, 6) + "°", "texto"],
    ["Para Google Maps", f(dec, 6).replace(/\./g, "").replace(",", ".") + " (" + (lat ? "latitud" : "longitud") + ")", "texto"],
    ["Grados y minutos decimales", g + "° " + f(m + s / 60, 4) + "' " + v.h, "texto"],
  ];
}
var d = Number(v.d), esLat = v.t === "lat";
if (!isFinite(d)) return "Escribe la coordenada en grados decimales.";
if (esLat && Math.abs(d) > 90) return "Una latitud tiene que estar entre −90 y 90.";
if (Math.abs(d) > 180) return "Una longitud tiene que estar entre −180 y 180.";
var a = Math.abs(d), G = Math.floor(a), M = Math.floor((a - G) * 60), S = Math.round(((a - G) * 60 - M) * 60 * 100) / 100;
if (S >= 60) { S = 0; M++; } if (M >= 60) { M = 0; G++; }
var H = esLat ? (d >= 0 ? "N" : "S") : (d >= 0 ? "E" : "O");
return [
  ["Grados, minutos y segundos", G + "° " + M + "' " + f(S, 2) + "\" " + H, "texto"],
  ["Grados y minutos decimales", G + "° " + f((a - G) * 60, 4) + "' " + H, "texto"],
  ["Hemisferio", { N: "Norte", S: "Sur", E: "Este", O: "Oeste" }[H], "texto"],
];
""",
        "explicacion": """
<h2>Cómo se convierte</h2>
<p>Un grado tiene 60 minutos y un minuto, 60 segundos. Para pasar a grados decimales:</p>
<code class="formula">decimal = grados + minutos ÷ 60 + segundos ÷ 3.600</code>
<p>Si la coordenada es sur (S) u oeste (O o W), el decimal se pone en negativo.</p>
<p>Para el camino inverso, la parte entera son los grados; la parte decimal por 60 da los minutos, y lo que sobra de los minutos por 60 da los segundos.</p>
<h2>Ejemplo</h2>
<p>40° 25' 0,48" N = 40 + 25 ÷ 60 + 0,48 ÷ 3.600 = <strong>40,4168°</strong>. Y −3,7038° de longitud: 3°; 0,7038 × 60 = 42,228'; 0,228 × 60 = 13,68". Es decir, <strong>3° 42' 13,68" O</strong>. Son las coordenadas de la Puerta del Sol de Madrid.</p>
""",
        "faq": [
            ("¿Qué formato usa Google Maps?", "Grados decimales con punto, primero la latitud y luego la longitud: 40.4168, -3.7038. También entiende grados, minutos y segundos si los escribes con sus símbolos."),
            ("¿Por qué el oeste va en negativo?", "Por convenio, las longitudes al oeste del meridiano de Greenwich y las latitudes al sur del ecuador son negativas."),
            ("¿Cuántos metros es un segundo de latitud?", "Unos 31 metros. Un minuto son unos 1.852 m (una milla náutica) y un grado, unos 111 km."),
        ],
        "relacionadas": ["distancia-entre-coordenadas", "grados-a-radianes", "millas-nauticas-km", "minutos-a-horas"],
    },
    {
        "slug": "dilucion-concentracion",
        "titulo": "Calculadora de dilución: cuánta agua añadir",
        "titulo_seo": "Calculadora de diluciones C1·V1 = C2·V2: cuánto producto y cuánta agua",
        "categoria": "conversores",
        "descripcion": "Calcula cuánto producto concentrado y cuánta agua necesitas para conseguir la concentración que quieres (C1·V1 = C2·V2), con la proporción 1:X.",
        "palabras": ["dilucion", "c1v1 c2v2", "cuanta agua añadir", "diluir producto", "diluir lejia", "concentracion", "proporcion de dilucion", "1:10"],
        "intro": "Escribe la concentración del producto, la concentración que quieres y la cantidad que vas a preparar (o la cantidad de producto que tienes).",
        "campos": [
            {"id": "c1", "etiqueta": "Concentración del producto", "valor": 5, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "c2", "etiqueta": "Concentración que quieres", "valor": 0.1, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "modo", "etiqueta": "Sé", "tipo": "opciones", "valor": "final", "opciones": [("final", "Cuánta mezcla quiero preparar"), ("tengo", "Cuánto producto tengo")]},
            {"id": "vol", "etiqueta": "Mezcla que quiero preparar", "valor": 1000, "min": 0, "paso": "any", "unidad": "ml", "segun": {"modo": {"final": "Mezcla que quiero preparar", "tengo": "Producto concentrado que tengo"}}},
        ],
        "calculo": r"""
var c1 = Number(v.c1), c2 = Number(v.c2), vol = Number(v.vol);
if (!(c1 > 0 && c2 > 0 && vol > 0)) return "Escribe las dos concentraciones y la cantidad, mayores que 0.";
if (c2 > c1) return "No se puede: la concentración que quieres es mayor que la del producto. Diluir solo la baja.";
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: x < 10 ? 2 : 1 }) + " ml"; };
var V1, V2;
if (v.modo === "final") { V2 = vol; V1 = c2 * V2 / c1; } else { V1 = vol; V2 = c1 * V1 / c2; }
var ag = V2 - V1, rat = ag / V1;
return [
  ["Producto concentrado", f(V1), "texto"],
  ["Agua que hay que añadir", f(ag), "texto"],
  ["Mezcla total", f(V2), "texto"],
  ["Proporción producto : agua", "1 : " + rat.toLocaleString("es-ES", { maximumFractionDigits: 1 }), "texto"],
  ["Factor de dilución", "×" + (c1 / c2).toLocaleString("es-ES", { maximumFractionDigits: 1 }), "texto"],
];
""",
        "explicacion": """
<h2>La fórmula de la dilución</h2>
<p>Al añadir agua, la cantidad de sustancia activa no cambia: solo se reparte en más volumen. Por eso:</p>
<code class="formula">C₁ × V₁ = C₂ × V₂</code>
<p>C₁ y V₁ son la concentración y el volumen del producto; C₂ y V₂, los de la mezcla final. El agua que hay que añadir es V₂ − V₁.</p>
<h2>Ejemplo</h2>
<p>Tienes un producto al 5 % y quieres un litro al 0,1 %: V₁ = 0,1 × 1.000 ÷ 5 = <strong>20 ml</strong> de producto y 980 ml de agua. La proporción es 1 : 49 (una parte de producto por 49 de agua).</p>
<h2>Proporción y factor de dilución</h2>
<p>Ojo con las etiquetas: "1:10" a veces significa 1 parte de producto y 10 de agua (11 partes en total) y otras veces 1 parte en 10 en total. Aquí la proporción es siempre <strong>producto : agua</strong>, y el factor de dilución indica cuántas veces baja la concentración.</p>
<p>Sigue siempre las instrucciones de la etiqueta del fabricante y no mezcles productos de limpieza distintos entre sí.</p>
""",
        "faq": [
            ("¿Sirve para cualquier unidad?", "Sí, mientras uses la misma para las dos concentraciones (%, g/l, ppm…). El volumen sale en la misma unidad que escribas; aquí lo indicamos en ml."),
            ("¿Qué significa diluir 1:4?", "Normalmente, 1 parte de producto y 4 de agua: 5 partes en total, así que la concentración baja a la quinta parte."),
            ("¿Puedo concentrar un producto con esta fórmula?", "No. Añadiendo agua solo se puede bajar la concentración; para subirla habría que añadir producto más concentrado o evaporar agua."),
        ],
        "relacionadas": ["regla-de-tres", "litros-a-kilos", "porcentaje", "mililitros-a-cucharadas"],
    },
    {
        "slug": "energia-cinetica-potencial",
        "titulo": "Energía cinética y potencial de un objeto",
        "titulo_seo": "Calculadora de energía cinética (½mv²) y energía potencial (mgh)",
        "categoria": "conversores",
        "descripcion": "Calcula la energía cinética y la energía potencial gravitatoria de un objeto según su masa, velocidad y altura, en julios, kJ y kWh.",
        "palabras": ["energia cinetica", "energia potencial", "1/2 m v2", "mgh", "energia mecanica", "julios", "calcular energia cinetica", "fisica"],
        "intro": "Escribe la masa del objeto, su velocidad y la altura a la que está. Si solo te interesa una de las dos energías, deja la otra medida a 0.",
        "campos": [
            {"id": "m", "etiqueta": "Masa", "valor": 1200, "min": 0, "paso": "any", "unidad": "kg"},
            {"id": "v", "etiqueta": "Velocidad", "valor": 50, "min": 0, "paso": "any"},
            {"id": "uv", "etiqueta": "Unidad de la velocidad", "tipo": "opciones", "valor": "kmh", "opciones": [("kmh", "km/h"), ("ms", "m/s")]},
            {"id": "h", "etiqueta": "Altura sobre el suelo", "valor": 10, "min": 0, "paso": "any", "unidad": "m"},
        ],
        "calculo": r"""
var m = Number(v.m), vel = Number(v.v), h = Number(v.h);
if (!(m > 0)) return "Escribe una masa mayor que 0.";
if (!(vel >= 0 && h >= 0)) return "La velocidad y la altura no pueden ser negativas.";
var g = 9.81, ms = v.uv === "kmh" ? vel / 3.6 : vel;
var ec = 0.5 * m * ms * ms, ep = m * g * h;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
var j = function (x) { return x >= 1e6 ? f(x / 1e6) + " MJ (" + f(x) + " J)" : x >= 1e3 ? f(x / 1e3) + " kJ (" + f(x) + " J)" : f(x) + " J"; };
return [
  ["Energía cinética", j(ec), "texto"],
  ["Energía potencial", j(ep), "texto"],
  ["Energía mecánica total", j(ec + ep), "texto"],
  ["Total en kWh", (ec + ep) / 3.6e6 < 0.01 ? f((ec + ep) / 3600) + " Wh" : f((ec + ep) / 3.6e6) + " kWh", "texto"],
  ["Esa velocidad equivale a caer desde", f(ms * ms / (2 * g)) + " m de altura", "texto"],
  ["Velocidad al caer desde esa altura (sin rozamiento)", f(Math.sqrt(2 * g * h)) + " m/s (" + f(Math.sqrt(2 * g * h) * 3.6) + " km/h)", "texto"],
];
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p>La <strong>energía cinética</strong> es la que tiene un objeto por moverse; la <strong>potencial gravitatoria</strong>, la que tiene por estar a cierta altura:</p>
<code class="formula">E<sub>c</sub> = ½ · m · v² · E<sub>p</sub> = m · g · h</code>
<p>con la masa en kg, la velocidad en m/s, la altura en metros y g = 9,81 m/s². El resultado sale en julios (J). Para pasar km/h a m/s se divide entre 3,6.</p>
<h2>Ejemplo</h2>
<p>Un coche de 1.200 kg a 50 km/h (13,89 m/s) tiene ½ × 1.200 × 13,89² ≈ <strong>115,7 kJ</strong> de energía cinética. Es casi la misma energía que tendría si cayera desde unos 9,8 metros, un tercer piso. Por eso un choque a 50 km/h es tan violento.</p>
<p>Como la velocidad va al cuadrado, ir al doble de velocidad multiplica la energía por cuatro.</p>
""",
        "faq": [
            ("¿Qué es la energía mecánica?", "La suma de la energía cinética y la potencial. Si no hay rozamiento, se conserva: al caer, la potencial se convierte en cinética."),
            ("¿Cuántos julios tiene un kWh?", "3.600.000 J. Un kWh es la energía de un aparato de 1.000 W funcionando una hora."),
            ("¿Por qué la velocidad influye tanto?", "Porque la energía cinética crece con el cuadrado de la velocidad: a 100 km/h un coche tiene cuatro veces más energía que a 50 km/h."),
        ],
        "relacionadas": ["caida-libre", "julios-a-calorias-kwh", "distancia-de-frenado", "newton-a-kilogramos"],
    },
    {
        "slug": "caida-libre",
        "titulo": "Caída libre: tiempo y velocidad de caída",
        "titulo_seo": "Calculadora de caída libre: cuánto tarda en caer un objeto y a qué velocidad llega",
        "categoria": "conversores",
        "descripcion": "Calcula cuánto tarda un objeto en caer desde una altura y a qué velocidad llega al suelo, o qué distancia recorre en un tiempo, en la Tierra, la Luna o Marte.",
        "palabras": ["caida libre", "tiempo de caida", "velocidad de caida", "cuanto tarda en caer", "formula caida libre", "gravedad", "h = 1/2 g t2"],
        "intro": "Elige si sabes la altura o el tiempo de caída, y dónde cae el objeto. El cálculo no tiene en cuenta el rozamiento del aire.",
        "campos": [
            {"id": "modo", "etiqueta": "Sé", "tipo": "opciones", "valor": "h", "opciones": [("h", "La altura desde la que cae"), ("t", "El tiempo que está cayendo")]},
            {"id": "x", "etiqueta": "Altura", "valor": 20, "min": 0, "paso": "any", "unidad": "m", "segun": {"modo": {"h": "Altura (en metros)", "t": "Tiempo de caída (en segundos)"}}},
            {"id": "g", "etiqueta": "Dónde cae", "tipo": "opciones", "valor": "9.81", "opciones": [("9.81", "Tierra (9,81 m/s²)"), ("1.62", "Luna (1,62 m/s²)"), ("3.71", "Marte (3,71 m/s²)"), ("24.79", "Júpiter (24,79 m/s²)")]},
        ],
        "calculo": r"""
var x = Number(v.x), g = parseFloat(v.g);
if (!(x > 0)) return "Escribe un valor mayor que 0.";
var t, h;
if (v.modo === "h") { h = x; t = Math.sqrt(2 * h / g); } else { t = x; h = 0.5 * g * t * t; }
var vf = g * t;
var f = function (z) { return z.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
return [
  ["Tiempo de caída", f(t) + " s", "texto"],
  ["Altura recorrida", f(h) + " m", "texto"],
  ["Velocidad al llegar", f(vf) + " m/s (" + f(vf * 3.6) + " km/h)", "texto"],
  ["Velocidad media", f(h / t) + " m/s", "texto"],
  ["Distancia en el último segundo", t > 1 ? f(h - 0.5 * g * (t - 1) * (t - 1)) + " m" : f(h) + " m", "texto"],
];
""",
        "explicacion": """
<h2>Fórmulas de la caída libre</h2>
<p>Un objeto que cae sin rozamiento acelera de forma constante con la gravedad g (9,81 m/s² en la Tierra):</p>
<code class="formula">h = ½ · g · t² · t = √(2h ÷ g) · v = g · t = √(2 · g · h)</code>
<h2>Ejemplo</h2>
<p>Desde 20 metros (un sexto o séptimo piso): t = √(2 × 20 ÷ 9,81) ≈ <strong>2,02 s</strong>, y llega a 9,81 × 2,02 ≈ <strong>19,8 m/s</strong>, unos 71 km/h.</p>
<h2>El rozamiento del aire</h2>
<p>En la vida real el aire frena la caída. Para objetos densos y alturas pequeñas (una piedra desde un puente) el resultado es muy aproximado; para una hoja, una pluma o un paracaidista, no. Una persona en caída libre llega como mucho a unos 200 km/h, su velocidad límite.</p>
""",
        "faq": [
            ("¿Caen igual de rápido un objeto pesado y uno ligero?", "Sin aire, sí: la aceleración de la gravedad es la misma para todos. Con aire, el ligero y con mucha superficie cae más despacio."),
            ("¿Cómo calculo la altura de un pozo?", "Deja caer una piedra y mide el tiempo hasta que oigas el golpe. Elige 'el tiempo que está cayendo'. Para pozos profundos, resta el tiempo que tarda el sonido en subir (unos 340 m por segundo)."),
            ("¿Por qué en la Luna se cae más despacio?", "Porque su gravedad es unas seis veces menor que la de la Tierra: un objeto tarda unas 2,5 veces más en caer la misma altura."),
        ],
        "relacionadas": ["energia-cinetica-potencial", "metros-por-segundo-a-km-h", "velocidad-media", "newton-a-kilogramos"],
    },
{
        "slug": "distancia-rayo-trueno",
        "titulo": "¿A qué distancia ha caído el rayo?",
        "titulo_seo": "Distancia de un rayo según los segundos hasta el trueno",
        "categoria": "conversores",
        "descripcion": "Calcula a cuántos kilómetros ha caído un rayo contando los segundos entre el relámpago y el trueno, con la velocidad del sonido según la temperatura.",
        "palabras": ["distancia rayo trueno", "a que distancia cae un rayo", "segundos relampago trueno", "contar segundos tormenta", "distancia tormenta", "velocidad del sonido trueno"],
        "intro": "Cuenta los segundos desde que ves el relámpago hasta que oyes el trueno. Si quieres más precisión, indica la temperatura del aire.",
        "campos": [
            {"id": "s", "etiqueta": "Segundos entre el relámpago y el trueno", "valor": 6, "min": 0, "paso": "any", "unidad": "s"},
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 20, "min": -40, "max": 50, "paso": "any", "unidad": "°C"},
        ],
        "calculo": r"""
var s = Number(v.s), t = Number(v.t);
if (!(s >= 0)) return "Escribe los segundos, 0 o más.";
if (!(t >= -60 && t <= 60)) return "La temperatura tiene que estar entre −60 y 60 °C.";
var c = 331.3 * Math.sqrt(1 + t / 273.15);
var d = s * c;
var aviso = s < 30 ? "Peligro: estás dentro del alcance de los rayos. Busca refugio en un edificio o en un coche cerrado." : s < 60 ? "La tormenta está cerca: prepárate para resguardarte." : "La tormenta está lejos, pero vigila si se acerca (los segundos bajan).";
return [
  ["Distancia del rayo", d / 1000, "num"],
  ["En metros", Math.round(d), "int"],
  ["Velocidad del sonido a esa temperatura", c.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " m/s", "texto"],
  ["Regla rápida (segundos ÷ 3)", (s / 3).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " km", "texto"],
  ["Qué hacer", aviso, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La luz del relámpago llega casi al instante, pero el sonido del trueno viaja a unos 343 metros por segundo. Por eso, cuantos más segundos pasan entre los dos, más lejos ha caído el rayo:</p>
<code class="formula">Distancia = segundos × velocidad del sonido</code>
<p>La velocidad del sonido en el aire depende de la temperatura: unos 331 m/s a 0 °C y 343 m/s a 20 °C. La calculamos con c = 331,3 × √(1 + T/273,15).</p>
<p>La <strong>regla rápida</strong> es dividir los segundos entre 3 para tener los kilómetros (el sonido recorre más o menos 1 km cada 3 segundos).</p>
<h2>Ejemplo</h2>
<p>Si cuentas 6 segundos a 20 °C, el rayo ha caído a 6 × 343 ≈ <strong>2,06 km</strong>.</p>
<h2>La regla del 30-30</h2>
<p>Los rayos pueden caer a más de 10 km de la tormenta. Si pasan menos de 30 segundos entre el relámpago y el trueno, ya estás a su alcance: métete en un edificio o en un coche con el techo de metal y espera 30 minutos desde el último trueno antes de salir. Si oyes truenos, estás lo bastante cerca como para que te alcance un rayo.</p>
""",
        "faq": [
            ("¿Cada cuántos segundos es un kilómetro?", "Unos 3 segundos. Es la regla rápida: divide los segundos entre 3 para tener los kilómetros."),
            ("¿Por qué vemos el rayo antes de oír el trueno?", "Porque la luz viaja a casi 300.000 km por segundo y el sonido, a solo unos 0,34 km por segundo."),
            ("¿Hasta qué distancia se oye un trueno?", "Normalmente hasta unos 15 o 20 km, según el viento, el relieve y el ruido de fondo."),
        ],
        "relacionadas": ["velocidad-media", "metros-por-segundo-a-km-h", "celsius-fahrenheit", "nudos-a-beaufort"],
    },
    {
        "slug": "distancia-ideal-television",
        "titulo": "Distancia ideal para ver la televisión",
        "titulo_seo": "Distancia ideal para ver la tele según las pulgadas y la resolución (4K, Full HD)",
        "categoria": "conversores",
        "descripcion": "Calcula a qué distancia sentarte de la tele según sus pulgadas y su resolución, o cuántas pulgadas necesitas para la distancia de tu sofá.",
        "palabras": ["distancia ideal television", "a que distancia ver la tele", "pulgadas tele distancia", "distancia tv 55 pulgadas", "tamaño tele segun distancia", "distancia 4k", "cuantas pulgadas necesito"],
        "intro": "Escribe las pulgadas de la tele y su resolución. Si pones también la distancia a la que te sientas, te decimos qué tamaño de pantalla te conviene.",
        "campos": [
            {"id": "pul", "etiqueta": "Tamaño de la tele (diagonal)", "valor": 55, "min": 10, "max": 150, "paso": "any", "unidad": "pulgadas"},
            {"id": "res", "etiqueta": "Resolución", "tipo": "opciones", "valor": 2160, "opciones": [(720, "HD (720p)"), (1080, "Full HD (1080p)"), (2160, "4K UHD (2160p)"), (4320, "8K (4320p)")]},
            {"id": "sofa", "etiqueta": "Distancia a la que te sientas (opcional)", "valor": 250, "min": 0, "paso": "any", "unidad": "cm"},
        ],
        "calculo": r"""
var pul = Number(v.pul), res = Number(v.res), sofa = Number(v.sofa) || 0;
if (!(pul > 0)) return "Escribe las pulgadas de la tele.";
var diag = pul * 2.54, ancho = diag * 16 / Math.sqrt(337), alto = diag * 9 / Math.sqrt(337);
var thx = ancho / (2 * Math.tan(20 * Math.PI / 180)), smpte = ancho / (2 * Math.tan(15 * Math.PI / 180));
var pix = alto / res / Math.tan(Math.PI / 10800);
var m = function (x) { return (x / 100).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m"; };
var r = [
  ["Distancia recomendada", m(thx) + " a " + m(smpte), "texto"],
  ["Distancia de cine (40°, recomendación THX)", m(thx), "texto"],
  ["Distancia cómoda (30°, recomendación SMPTE)", m(smpte), "texto"],
  ["A menos de esta distancia empiezas a ver los píxeles", m(pix), "texto"],
  ["Ancho × alto de la pantalla", Math.round(ancho) + " × " + Math.round(alto) + " cm", "texto"],
];
if (sofa > 0) {
  var k = 2.54 * 16 / Math.sqrt(337);
  var pMin = sofa * 2 * Math.tan(15 * Math.PI / 180) / k, pMax = sofa * 2 * Math.tan(20 * Math.PI / 180) / k;
  r.push(["Pulgadas ideales para tu distancia", Math.round(pMin) + " a " + Math.round(pMax) + " pulgadas", "texto"]);
  r.push(["Tu tele a esa distancia", sofa < pix ? "Estás tan cerca que puedes notar los píxeles: mejor más resolución o alejarte" : sofa < thx ? "Muy inmersiva: ocupa más de 40° de tu vista" : sofa <= smpte ? "Distancia ideal" : "Algo pequeña para esa distancia: una tele más grande se vería mejor", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la distancia ideal</h2>
<p>Lo que importa es el <strong>ángulo de visión</strong>: qué parte de tu campo visual ocupa la pantalla. Hay dos recomendaciones de referencia:</p>
<ul>
<li><strong>SMPTE</strong> (Sociedad de Ingenieros de Cine y Televisión): la pantalla debe ocupar unos <strong>30°</strong>. Es una distancia cómoda para ver la tele a diario.</li>
<li><strong>THX</strong>: unos <strong>40°</strong>, más inmersivo, como en un buen cine.</li>
</ul>
<code class="formula">Distancia = ancho de la pantalla ÷ (2 × tan(ángulo ÷ 2))</code>
<p>En una tele 16:9, el ancho es el 87 % de la diagonal. Así, la distancia SMPTE es unas 1,63 veces la diagonal y la THX, unas 1,2 veces.</p>
<h2>La resolución</h2>
<p>El ojo humano distingue detalles de un minuto de arco (1/60 de grado). Si te sientas más cerca de la distancia a la que cada píxel ocupa ese ángulo, empiezas a ver la trama de la imagen. Con 4K, esa distancia es la mitad que con Full HD: por eso permite pantallas más grandes o sentarse más cerca.</p>
<h2>Ejemplo</h2>
<p>Una tele de 55 pulgadas mide 122 × 68 cm. La distancia recomendada va de <strong>1,67 m</strong> (THX) a <strong>2,27 m</strong> (SMPTE). Si es 4K, no verás los píxeles a partir de 1,09 m; si es Full HD, a partir de 2,18 m.</p>
""",
        "faq": [
            ("¿A qué distancia se ve una tele de 65 pulgadas?", "Entre unos 2 y 2,7 metros con las recomendaciones THX y SMPTE. Si es 4K, puedes acercarte hasta 1,3 m sin ver los píxeles."),
            ("¿Cuántas pulgadas necesito si me siento a 3 metros?", "Entre unas 73 y 99 pulgadas para seguir las recomendaciones de 30° a 40°. Muchas casas usan algo menos, y también está bien."),
            ("¿Merece la pena el 8K?", "Solo con pantallas muy grandes o sentándose muy cerca: a las distancias habituales, el ojo no distingue la diferencia con el 4K."),
        ],
        "relacionadas": ["pulgadas-pantalla", "relacion-de-aspecto", "cm-pulgadas", "pixeles-a-centimetros"],
    },
{
        "slug": "sensacion-termica",
        "titulo": "Calculadora de sensación térmica",
        "titulo_seo": "Sensación térmica: frío con el viento e índice de calor con la humedad",
        "categoria": "conversores",
        "descripcion": "Calcula la sensación térmica: cuánto frío se nota con el viento (wind chill) o cuánto calor con la humedad (índice de calor), con su nivel de riesgo.",
        "palabras": ["sensacion termica", "calcular sensacion termica", "indice de calor", "wind chill", "temperatura aparente", "sensacion termica viento", "calor humedad"],
        "intro": "Escribe la temperatura, la velocidad del viento y la humedad relativa. Con frío cuenta sobre todo el viento; con calor, la humedad.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 32, "min": -60, "max": 60, "paso": "any", "unidad": "°C"},
            {"id": "v", "etiqueta": "Velocidad del viento", "valor": 10, "min": 0, "max": 250, "paso": "any", "unidad": "km/h"},
            {"id": "h", "etiqueta": "Humedad relativa", "valor": 60, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var t = Number(v.t), w = Number(v.v), h = Number(v.h);
if (!(t >= -60 && t <= 60)) return "La temperatura tiene que estar entre −60 y 60 °C.";
if (!(w >= 0)) return "El viento no puede ser negativo.";
if (!(h >= 0 && h <= 100)) return "La humedad tiene que estar entre 0 y 100 %.";
var st = t, metodo, riesgo;
if (t <= 10 && w > 4.8) {
  var p = Math.pow(w, 0.16);
  st = 13.12 + 0.6215 * t - 11.37 * p + 0.3965 * t * p;
  metodo = "Enfriamiento por viento (wind chill)";
  riesgo = st > 0 ? "Fresco: abrígate" : st > -10 ? "Frío: riesgo bajo" : st > -28 ? "Mucho frío: riesgo moderado, cubre la piel" : st > -40 ? "Riesgo de congelación de la piel expuesta en 10 a 30 minutos" : st > -48 ? "Riesgo alto: congelación en 5 a 10 minutos" : st > -55 ? "Riesgo muy alto: congelación en 2 a 5 minutos" : "Riesgo extremo: congelación en menos de 2 minutos";
} else if (t >= 26) {
  var F = t * 9 / 5 + 32;
  var HI = 0.5 * (F + 61 + (F - 68) * 1.2 + h * 0.094);
  if ((HI + F) / 2 >= 80) {
    HI = -42.379 + 2.04901523 * F + 10.14333127 * h - 0.22475541 * F * h - 0.00683783 * F * F - 0.05481717 * h * h + 0.00122874 * F * F * h + 0.00085282 * F * h * h - 0.00000199 * F * F * h * h;
    if (h < 13 && F >= 80 && F <= 112) HI -= (13 - h) / 4 * Math.sqrt((17 - Math.abs(F - 95)) / 17);
    if (h > 85 && F >= 80 && F <= 87) HI += (h - 85) / 10 * ((87 - F) / 5);
  }
  st = (HI - 32) * 5 / 9;
  metodo = "Índice de calor (calor y humedad)";
  riesgo = st < 27 ? "Sin riesgo especial por calor" : st < 32 ? "Precaución: posible fatiga con actividad prolongada" : st < 41 ? "Precaución extrema: riesgo de golpe de calor con esfuerzo" : st < 54 ? "Peligro: golpe de calor probable con exposición prolongada" : "Peligro extremo: golpe de calor inminente";
} else {
  metodo = "Sin corrección: a esta temperatura el viento y la humedad cambian poco la sensación";
  riesgo = "Temperatura templada";
}
return [
  ["Sensación térmica", st.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " °C", "texto"],
  ["Diferencia con la temperatura real", (st - t > 0 ? "+" : "") + (st - t).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " °C", "texto"],
  ["Método", metodo, "texto"],
  ["Riesgo", riesgo, "texto"],
];
""",
        "explicacion": """
<h2>Dos fórmulas, según haga frío o calor</h2>
<p><strong>Con frío y viento</strong> (10 °C o menos y viento de más de 4,8 km/h) usamos el índice de enfriamiento por viento que emplean los servicios meteorológicos de Canadá y Estados Unidos desde 2001, con la temperatura T en °C y el viento V en km/h:</p>
<code class="formula">Sensación = 13,12 + 0,6215·T − 11,37·V<sup>0,16</sup> + 0,3965·T·V<sup>0,16</sup></code>
<p>El viento se lleva el calor de la piel y por eso notamos más frío del que hace.</p>
<p><strong>Con calor</strong> (desde unos 26 °C) usamos el <strong>índice de calor</strong> del Servicio Meteorológico de Estados Unidos (fórmula de Rothfusz con sus correcciones). La humedad dificulta que el sudor se evapore y el cuerpo se refresca peor.</p>
<p>Entre medias, la sensación es prácticamente la temperatura real.</p>
<h2>Ejemplos</h2>
<ul>
<li>0 °C con viento de 20 km/h: la sensación es de unos <strong>−5,2 °C</strong>.</li>
<li>32 °C con un 60 % de humedad: la sensación es de unos <strong>37,1 °C</strong>, nivel de precaución extrema.</li>
</ul>
<p>Son valores a la sombra: al sol, la sensación de calor puede subir varios grados más. Sigue siempre los avisos de la Agencia Estatal de Meteorología (AEMET) o del servicio meteorológico de tu país.</p>
""",
        "faq": [
            ("¿Qué es la sensación térmica?", "La temperatura que nota el cuerpo, que no siempre es la que marca el termómetro: el viento la baja cuando hace frío y la humedad la sube cuando hace calor."),
            ("¿Por qué con humedad se pasa más calor?", "Porque el aire húmedo deja que el sudor se evapore menos, y la evaporación del sudor es lo que nos refresca."),
            ("¿El viento enfría cuando hace calor?", "Un poco de brisa ayuda a evaporar el sudor, pero con más de 35 °C el aire caliente puede calentar más que refrescar. El índice de calor no tiene en cuenta el viento."),
        ],
        "relacionadas": ["punto-de-rocio", "celsius-fahrenheit", "nudos-a-beaufort", "kelvin-celsius"],
    },
    {
        "slug": "punto-de-rocio",
        "titulo": "Calculadora del punto de rocío",
        "titulo_seo": "Punto de rocío y humedad absoluta a partir de la temperatura y la humedad relativa",
        "categoria": "conversores",
        "descripcion": "Calcula el punto de rocío y la humedad absoluta con la temperatura y la humedad relativa, y si se formará condensación en una pared o ventana fría.",
        "palabras": ["punto de rocio", "calcular punto de rocio", "temperatura de rocio", "condensacion paredes", "humedad absoluta", "humedad relativa", "condensacion ventanas"],
        "intro": "Escribe la temperatura y la humedad relativa del aire. Si quieres saber si se mojará una ventana o una pared, añade su temperatura.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 25, "min": -40, "max": 60, "paso": "any", "unidad": "°C"},
            {"id": "h", "etiqueta": "Humedad relativa", "valor": 60, "min": 1, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "s", "etiqueta": "Temperatura de la pared o ventana (opcional)", "valor": "", "min": -40, "max": 60, "paso": "any", "unidad": "°C"},
        ],
        "calculo": r"""
var t = Number(v.t), h = Number(v.h);
if (!(t >= -45 && t <= 60)) return "La temperatura tiene que estar entre −45 y 60 °C.";
if (!(h > 0 && h <= 100)) return "La humedad relativa tiene que estar entre 1 y 100 %.";
var a = 17.62, b = 243.12;
var g = Math.log(h / 100) + a * t / (b + t);
var td = b * g / (a - g);
var es = 6.112 * Math.exp(a * t / (b + t));
var ah = es * h / 100 * 100 / (461.5 * (t + 273.15)) * 1000;
var conf = td < 10 ? "Aire seco" : td < 16 ? "Confortable" : td < 18 ? "Algo húmedo" : td < 21 ? "Bochornoso" : td < 24 ? "Muy bochornoso" : "Opresivo";
var r = [
  ["Punto de rocío", td.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " °C", "texto"],
  ["Humedad absoluta", ah.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " g de agua por m³", "texto"],
  ["Sensación de humedad", conf, "texto"],
  ["Diferencia entre temperatura y punto de rocío", (t - td).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " °C", "texto"],
];
if (v.s !== "" && v.s !== null && v.s !== undefined && isFinite(Number(v.s))) {
  var s = Number(v.s);
  r.push(["¿Habrá condensación en esa superficie?", s <= td ? "Sí: a " + s + " °C la superficie está por debajo del punto de rocío y se mojará" : s - td < 3 ? "Por poco no, pero está a menos de 3 °C del punto de rocío: riesgo de condensación" : "No: la superficie está por encima del punto de rocío", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Qué es el punto de rocío</h2>
<p>Es la temperatura a la que hay que enfriar el aire para que se sature de vapor y empiece a condensarse en gotas. Cualquier superficie más fría que el punto de rocío se moja: así se forman el rocío, el vaho en las ventanas y las manchas de humedad en las paredes frías.</p>
<h2>La fórmula</h2>
<p>Usamos la aproximación de Magnus con los coeficientes de Sonntag (a = 17,62 y b = 243,12 °C), precisa entre −45 y 60 °C:</p>
<code class="formula">γ = ln(HR/100) + a·T ÷ (b + T)</code>
<code class="formula">Punto de rocío = b·γ ÷ (a − γ)</code>
<p>La humedad absoluta (gramos de vapor en cada metro cúbico de aire) sale de la presión de vapor y la ley de los gases.</p>
<h2>Ejemplo</h2>
<p>A 25 °C y un 60 % de humedad, el punto de rocío es de unos <strong>16,7 °C</strong> y el aire lleva unos 13,8 g de agua por m³. Una ventana a 15 °C se empañaría.</p>
<p>El punto de rocío dice mejor que la humedad relativa lo bochornoso que es el día: por encima de 18 °C la mayoría de la gente nota el aire pegajoso, y por encima de 24 °C resulta opresivo.</p>
""",
        "faq": [
            ("¿Por qué se empañan las ventanas en invierno?", "Porque el cristal está más frío que el punto de rocío del aire de casa. Ventilar baja la humedad, y con ella el punto de rocío."),
            ("¿Qué diferencia hay entre humedad relativa y absoluta?", "La absoluta son los gramos de agua que hay en el aire; la relativa, el porcentaje de lo máximo que cabe a esa temperatura. El mismo aire tiene más humedad relativa cuando se enfría."),
            ("¿Qué humedad es buena en casa?", "Entre el 40 y el 60 % de humedad relativa. Por encima aparecen condensaciones y moho con facilidad."),
        ],
        "relacionadas": ["sensacion-termica", "celsius-fahrenheit", "nudos-a-beaufort", "kelvin-celsius"],
    },
{
        "slug": "velocidad-internet-necesaria",
        "titulo": "Qué velocidad de fibra necesito en casa",
        "titulo_seo": "Qué velocidad de internet necesito: Mbps según dispositivos y usos",
        "categoria": "conversores",
        "descripcion": "Calcula cuántos megas de fibra necesitas según cuántas personas ven series en 4K o HD, juegan online, teletrabajan o hacen videollamadas a la vez.",
        "palabras": ["que velocidad de internet necesito", "cuantos megas necesito", "velocidad fibra recomendada", "mbps para netflix 4k", "megas para teletrabajar", "300 megas o 600 megas", "fibra 1 gb merece la pena"],
        "intro": "Piensa en el momento del día en que más se usa internet en casa y cuenta cuántas cosas se hacen a la vez.",
        "campos": [
            {"id": "uhd", "etiqueta": "Pantallas viendo vídeo en 4K a la vez", "valor": 1, "min": 0, "paso": 1, "ayuda": "15 Mbps cada una"},
            {"id": "hd", "etiqueta": "Pantallas viendo vídeo en HD a la vez", "valor": 1, "min": 0, "paso": 1, "ayuda": "5 Mbps"},
            {"id": "video", "etiqueta": "Videollamadas o teletrabajo con vídeo", "valor": 1, "min": 0, "paso": 1, "ayuda": "4 Mbps"},
            {"id": "juego", "etiqueta": "Personas jugando online", "valor": 1, "min": 0, "paso": 1, "ayuda": "5 Mbps"},
            {"id": "nav", "etiqueta": "Móviles u ordenadores navegando y con redes sociales", "valor": 3, "min": 0, "paso": 1, "ayuda": "2 Mbps"},
            {"id": "desc", "etiqueta": "¿Descargáis juegos o archivos grandes a menudo?", "tipo": "opciones", "valor": 0, "opciones": [(0, "No"), (1, "Sí")]},
        ],
        "calculo": r"""
var n = function (k) { return Math.max(0, Number(v[k]) || 0); };
var mbps = n("uhd") * 15 + n("hd") * 5 + n("video") * 4 + n("juego") * 5 + n("nav") * 2;
if (mbps <= 0 && Number(v.desc) !== 1) return "Añade al menos un uso.";
var rec = mbps * 2;
if (Number(v.desc) === 1) rec = Math.max(rec, 300);
var planes = [100, 300, 600, 1000];
var plan = planes[planes.length - 1];
for (var i = 0; i < planes.length; i++) { if (rec <= planes[i]) { plan = planes[i]; break; } }
var r = [
  ["Fibra recomendada", plan === 1000 ? "1 Gbps (1.000 Mb)" : plan + " Mb", "texto"],
  ["Velocidad que usáis a la vez (Mbps)", mbps, "num"],
  ["Velocidad con margen para el wifi (Mbps)", rec, "num"],
];
r.push(["Un juego de 50 GB tardaría (min)", 50 * 8000 / (plan * 0.8) / 60, "num"]);
if (mbps * 2 > 1000) r.push(["Aviso", "Usáis muchísimo a la vez: incluso 1 Gbps puede quedarse corto", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Sumamos lo que consume cada uso a la vez y lo multiplicamos por 2, porque por wifi casi nunca llega toda la velocidad contratada y siempre hay picos:</p>
<code class="formula">Velocidad recomendada = (suma de usos simultáneos) × 2</code>
<p>Consumos que usamos (en megabits por segundo): vídeo en 4K 15 Mbps, que es lo que recomiendan plataformas como Netflix; vídeo en HD 5 Mbps; videollamada en HD 4 Mbps; jugar online 5 Mbps (el juego gasta poco, lo importante es la latencia); y navegar o usar redes sociales 2 Mbps. Si descargáis juegos o archivos grandes a menudo, recomendamos al menos 300 Mb para que no tarden horas.</p>
<p>Luego elegimos la tarifa habitual más cercana por encima: 100, 300, 600 Mb o 1 Gbps.</p>
<h2>Ejemplo</h2>
<p>Una tele en 4K, otra en HD, una videollamada, una persona jugando y tres móviles navegando suman 15 + 5 + 4 + 5 + 6 = 35 Mbps. Con el margen, 70 Mbps: una fibra de <strong>100 Mb</strong> es suficiente.</p>
<h2>Lo que más importa a veces no es la velocidad</h2>
<ul>
<li>Si el wifi va mal en algunas habitaciones, una fibra más rápida no lo arregla: necesitas un router mejor, un repetidor o una red mallada.</li>
<li>Para jugar online importa más el ping (que sea bajo y estable) que los megas.</li>
</ul>
""",
        "faq": [
            ("¿Cuántos megas necesito para ver Netflix en 4K?", "Netflix recomienda 15 Mbps por cada pantalla en 4K. Una fibra de 100 Mb da para varias a la vez."),
            ("¿Merece la pena la fibra de 1 Gb?", "Solo si sois muchos en casa, descargáis archivos muy grandes a menudo o tenéis equipos conectados por cable que la aprovechen. Por wifi pocos dispositivos pasan de 300 a 600 Mbps."),
            ("¿Cuántos megas necesito para teletrabajar?", "Para videollamadas y trabajo normal bastan 10 a 20 Mbps por persona. Fíjate también en la subida: con fibra simétrica no tendrás problemas."),
        ],
        "relacionadas": ["tiempo-descarga", "megabits-a-megabytes", "datos-moviles", "mb-gb"],
    },
{
        "slug": "tamano-neumatico",
        "titulo": "Calculadora de medidas de neumáticos",
        "titulo_seo": "Calculadora de neumáticos: diámetro de la rueda y error del velocímetro",
        "categoria": "conversores",
        "descripcion": "Calcula el diámetro de una rueda según su medida (205/55 R16) y cuánto cambia el velocímetro si montas otra medida de neumático.",
        "palabras": ["calculadora neumaticos", "medidas neumaticos equivalentes", "diametro rueda", "205/55 r16 diametro", "cambiar medida neumatico velocimetro", "comparar neumaticos"],
        "intro": "Escribe la medida de tus neumáticos y la de los que quieres montar, tal y como aparece en el flanco (ancho/perfil R llanta).",
        "campos": [
            {"id": "a1", "etiqueta": "Neumático actual: ancho", "valor": 205, "unidad": "mm", "min": 100, "paso": 5},
            {"id": "p1", "etiqueta": "Neumático actual: perfil", "valor": 55, "unidad": "%", "min": 20, "max": 100, "paso": 5},
            {"id": "r1", "etiqueta": "Neumático actual: llanta", "valor": 16, "unidad": "pulgadas", "min": 10, "max": 26, "paso": 1},
            {"id": "a2", "etiqueta": "Neumático nuevo: ancho", "valor": 225, "unidad": "mm", "min": 100, "paso": 5},
            {"id": "p2", "etiqueta": "Neumático nuevo: perfil", "valor": 45, "unidad": "%", "min": 20, "max": 100, "paso": 5},
            {"id": "r2", "etiqueta": "Neumático nuevo: llanta", "valor": 17, "unidad": "pulgadas", "min": 10, "max": 26, "paso": 1},
            {"id": "vel", "etiqueta": "Velocidad que marca el velocímetro", "valor": 100, "unidad": "km/h", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var a1 = Number(v.a1), p1 = Number(v.p1), r1 = Number(v.r1), a2 = Number(v.a2), p2 = Number(v.p2), r2 = Number(v.r2), V = Number(v.vel) || 0;
if (!(a1 > 0 && p1 > 0 && r1 > 0 && a2 > 0 && p2 > 0 && r2 > 0)) return "Escribe las dos medidas completas.";
var d1 = r1 * 25.4 + 2 * a1 * p1 / 100, d2 = r2 * 25.4 + 2 * a2 * p2 / 100, df = (d2 / d1 - 1) * 100;
return [
  ["Diferencia de diámetro", df, "pct"],
  ["Diámetro actual (mm)", d1, "num"],
  ["Diámetro nuevo (mm)", d2, "num"],
  ["Altura del flanco actual (mm)", a1 * p1 / 100, "num"],
  ["Altura del flanco nuevo (mm)", a2 * p2 / 100, "num"],
  ["Velocidad real con la medida nueva (km/h)", V * d2 / d1, "num"],
  ["Vueltas por kilómetro con la medida nueva", 1e6 / (Math.PI * d2), "num"],
  ["Valoración", Math.abs(df) <= 3 ? "Diferencia pequeña (3 % o menos)" : "Diferencia grande: más del 3 %", "texto"],
];
""",
        "explicacion": """
<h2>Cómo se lee la medida de un neumático</h2>
<p>En <strong>205/55 R16</strong>, 205 es el ancho en milímetros, 55 es el perfil (la altura del flanco es el 55 % del ancho) y 16 es el diámetro de la llanta en pulgadas. El diámetro total de la rueda es la llanta más dos veces el flanco:</p>
<code class="formula">Diámetro (mm) = llanta × 25,4 + 2 × ancho × perfil ÷ 100</code>
<p>Si el diámetro cambia, cada vuelta recorre otra distancia y el velocímetro deja de marcar la velocidad real:</p>
<code class="formula">Velocidad real = velocidad marcada × diámetro nuevo ÷ diámetro actual</code>
<h2>Ejemplo</h2>
<p>Un 205/55 R16 mide 631,9 mm de diámetro y un 225/45 R17, 634,3 mm: un 0,38 % más. Cuando el velocímetro marca 100 km/h, vas en realidad a unos 100,4 km/h.</p>
<h2>Antes de cambiar de medida</h2>
<p>Se suele recomendar que la diferencia de diámetro no pase del 3 %. Además, la medida tiene que estar entre las que admite el coche: búscalo en la ficha técnica o pregunta en un taller, porque una medida no homologada puede suponer un rechazo en la ITV. El índice de carga y el de velocidad nunca deben ser inferiores a los originales.</p>
""",
        "faq": [
            ("¿Qué significa la R?", "Que el neumático es radial, la construcción que llevan casi todos los turismos. No tiene que ver con el radio."),
            ("¿Puedo poner neumáticos más anchos?", "Solo si caben sin rozar y la medida está homologada para tu coche. Más ancho suele dar más agarre en seco pero más consumo y ruido."),
            ("¿El velocímetro marca de más o de menos?", "Los velocímetros suelen marcar algo más de la velocidad real de fábrica. Con una rueda más grande, la diferencia se reduce o se invierte."),
        ],
        "relacionadas": ["cambio-neumaticos", "cm-pulgadas", "pulgadas-a-milimetros", "velocidad-media"],
    },
    {
        "slug": "kva-a-kw",
        "titulo": "Convertir kVA a kW y amperios",
        "titulo_seo": "Convertir kVA a kW (y kW a kVA) con el factor de potencia y amperios",
        "categoria": "conversores",
        "descripcion": "Convierte kVA a kW y kW a kVA con el factor de potencia, y calcula los amperios en monofásica (230 V) o trifásica (400 V).",
        "palabras": ["kva a kw", "convertir kva a kw", "kw a kva", "cuantos kw son 10 kva", "factor de potencia", "kva a amperios", "generador kva kw"],
        "intro": "Elige qué quieres convertir, escribe la potencia y el factor de potencia. Verás también la potencia reactiva y la intensidad.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué conviertes", "tipo": "opciones", "valor": "kva", "opciones": [("kva", "De kVA a kW"), ("kw", "De kW a kVA")]},
            {"id": "pot", "etiqueta": "Potencia", "valor": 10, "min": 0, "paso": 0.1, "segun": {"modo": {"kva": "Potencia aparente (kVA)", "kw": "Potencia activa (kW)"}}},
            {"id": "fp", "etiqueta": "Factor de potencia (cos φ)", "valor": 0.8, "min": 0.01, "max": 1, "paso": 0.01},
            {"id": "red", "etiqueta": "Instalación", "tipo": "opciones", "valor": "mono", "opciones": [("mono", "Monofásica (230 V)"), ("tri", "Trifásica (400 V)")]},
        ],
        "calculo": r"""
var P = Number(v.pot), fp = Number(v.fp);
if (!(P > 0)) return "Escribe la potencia.";
if (!(fp > 0 && fp <= 1)) return "El factor de potencia tiene que estar entre 0,01 y 1.";
var S = v.modo === "kw" ? P / fp : P, kw = S * fp, Q = Math.sqrt(Math.max(S * S - kw * kw, 0));
var I = v.red === "tri" ? S * 1000 / (Math.sqrt(3) * 400) : S * 1000 / 230;
var a = ["Potencia activa (kW)", kw, "num"], b = ["Potencia aparente (kVA)", S, "num"];
return (v.modo === "kw" ? [b, a] : [a, b]).concat([
  ["Potencia reactiva (kVAr)", Q, "num"],
  ["Intensidad (amperios)", I, "num"],
]);
""",
        "explicacion": """
<h2>Cómo se convierte</h2>
<p>Los kVA miden la potencia aparente (la que circula por la instalación) y los kW la potencia activa (la que se convierte en trabajo útil). Se relacionan con el factor de potencia:</p>
<code class="formula">kW = kVA × cos φ · kVA = kW ÷ cos φ · kVAr = √(kVA² − kW²)</code>
<p>La intensidad depende de la potencia aparente y de la tensión:</p>
<code class="formula">Monofásica: I = kVA × 1.000 ÷ 230 · Trifásica: I = kVA × 1.000 ÷ (√3 × 400)</code>
<h2>Ejemplo</h2>
<p>Un generador de 10 kVA con un factor de potencia de 0,8 da 8 kW de potencia útil y 6 kVAr de reactiva. En monofásica a 230 V, circulan unos 43,5 A.</p>
<h2>Qué factor de potencia poner</h2>
<p>Los generadores y transformadores suelen indicar sus kVA con un factor de potencia de 0,8. En aparatos que solo calientan (resistencias, hornos, calefactores), el factor de potencia es casi 1 y kW y kVA coinciden. Los motores sin compensar suelen estar entre 0,7 y 0,9.</p>
""",
        "faq": [
            ("¿Cuántos kW son 10 kVA?", "Con un factor de potencia de 0,8, 8 kW. Con 1, serían 10 kW."),
            ("¿Por qué los generadores se venden en kVA?", "Porque el fabricante no sabe qué aparatos conectarás. Lo que limita al generador es la corriente, que depende de los kVA."),
            ("¿La potencia contratada de mi casa es en kW?", "Sí, en España la potencia contratada se expresa en kW. En una vivienda se puede considerar casi igual a los kVA."),
        ],
        "relacionadas": ["vatios-a-amperios", "kw-a-cv", "ley-de-ohm", "potencia-contratada-luz"],
    },
    {
        "slug": "btu-a-frigorias",
        "titulo": "Convertir BTU, frigorías y vatios",
        "titulo_seo": "Convertir BTU/h a frigorías, vatios y kW (aire acondicionado)",
        "categoria": "conversores",
        "descripcion": "Convierte la potencia de un aire acondicionado entre BTU/h, frigorías/h, vatios, kW y toneladas de refrigeración.",
        "palabras": ["btu a frigorias", "frigorias a btu", "btu a kw", "12000 btu cuantas frigorias", "frigorias a vatios", "kw a frigorias", "toneladas de refrigeracion"],
        "intro": "Escribe la potencia y elige la unidad en la que viene. Verás su equivalencia en todas las demás.",
        "campos": [
            {"id": "x", "etiqueta": "Potencia", "valor": 12000, "min": 0, "paso": 100},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "btu",
             "opciones": [("btu", "BTU/h"), ("fg", "Frigorías/h (kcal/h)"), ("w", "Vatios (W)"), ("kw", "Kilovatios (kW)"), ("tr", "Toneladas de refrigeración")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x > 0)) return "Escribe la potencia.";
var aW = { btu: 1 / 3.412142, fg: 1.163, w: 1, kw: 1000, tr: 3516.8525 };
var W = x * aW[v.u];
return [
  ["Frigorías/h", W / 1.163, "num"],
  ["BTU/h", W * 3.412142, "num"],
  ["Vatios", W, "num"],
  ["Kilovatios", W / 1000, "num"],
  ["Toneladas de refrigeración", W / 3516.8525, "num"],
];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>Todas estas unidades miden potencia: cuánto calor puede sacar (o meter) el aparato por hora.</p>
<code class="formula">1 frigoría/h = 1 kcal/h = 1,163 W · 1 W = 3,412 BTU/h · 1 tonelada de refrigeración = 12.000 BTU/h</code>
<p>De ahí sale que 1 frigoría/h equivale a unos 3,97 BTU/h, y 1 BTU/h a unas 0,252 frigorías/h.</p>
<h2>Ejemplo</h2>
<p>Un split de 12.000 BTU/h tiene unas 3.024 frigorías/h, es decir, 3,52 kW de potencia frigorífica. Uno de 9.000 BTU/h tiene unas 2.268 frigorías/h (2,64 kW).</p>
<h2>Potencia frigorífica no es consumo</h2>
<p>Los kW de esta conversión son el frío que produce el aparato, no la electricidad que gasta. Un aire acondicionado con bomba de calor produce entre 3 y 5 veces más frío del que consume: un equipo de 3,5 kW de frío puede consumir alrededor de 1 kW. Para saber qué potencia necesitas, usa la calculadora de frigorías según los metros cuadrados.</p>
""",
        "faq": [
            ("¿Cuántas frigorías son 12.000 BTU?", "Unas 3.024 frigorías/h, que equivalen a 3,52 kW."),
            ("¿Frigorías y kilocalorías son lo mismo?", "Sí: una frigoría es una kilocaloría por hora de frío. Se usa el nombre de frigoría cuando se habla de refrigeración."),
            ("¿Por qué en las etiquetas viene en kW?", "Porque la normativa europea obliga a indicar la potencia en kW. Las frigorías y los BTU se siguen usando por costumbre."),
        ],
        "relacionadas": ["frigorias-aire-acondicionado", "gasto-aire-acondicionado", "julios-a-calorias-kwh", "kw-a-cv"],
    },
    {
        "slug": "seccion-cable-electrico",
        "titulo": "Calculadora de sección de cable eléctrico",
        "titulo_seo": "Sección de cable según la potencia, la distancia y la caída de tensión",
        "categoria": "conversores",
        "descripcion": "Calcula la sección de cable necesaria (mm²) según la potencia, la longitud y la caída de tensión máxima, en monofásica o trifásica, cobre o aluminio.",
        "palabras": ["seccion de cable", "calcular seccion cable", "que cable necesito", "mm2 cable potencia", "caida de tension", "seccion cable metros", "cable 2,5 o 4 mm"],
        "intro": "Escribe la potencia que va a pasar por el cable, su longitud y la caída de tensión que admites. Verás la sección mínima por caída de tensión y la sección comercial recomendada.",
        "campos": [
            {"id": "p", "etiqueta": "Potencia", "valor": 3500, "unidad": "W", "min": 0, "paso": 100},
            {"id": "l", "etiqueta": "Longitud del cable (solo ida)", "valor": 25, "unidad": "m", "min": 0, "paso": 1},
            {"id": "red", "etiqueta": "Instalación", "tipo": "opciones", "valor": "mono", "opciones": [("mono", "Monofásica (230 V)"), ("tri", "Trifásica (400 V)")]},
            {"id": "e", "etiqueta": "Caída de tensión máxima", "tipo": "opciones", "valor": "3", "opciones": [("3", "3 % (vivienda o alumbrado)"), ("5", "5 % (otros usos)"), ("1.5", "1,5 % (derivación individual)"), ("1", "1 %")]},
            {"id": "mat", "etiqueta": "Material", "tipo": "opciones", "valor": "cu", "opciones": [("cu", "Cobre"), ("al", "Aluminio")]},
            {"id": "fp", "etiqueta": "Factor de potencia (cos φ)", "valor": 1, "min": 0.5, "max": 1, "paso": 0.05},
        ],
        "calculo": r"""
var P = Number(v.p), L = Number(v.l), e = Number(v.e) / 100, fp = Number(v.fp) || 1, tri = v.red === "tri";
if (!(P > 0)) return "Escribe la potencia.";
if (!(L > 0)) return "Escribe la longitud del cable.";
if (!(fp > 0 && fp <= 1)) return "El factor de potencia tiene que estar entre 0,5 y 1.";
var U = tri ? 400 : 230, g = v.mat === "al" ? 30 : 48;
var S = (tri ? 1 : 2) * L * P / (g * e * U * U);
var I = tri ? P / (Math.sqrt(3) * U * fp) : P / (U * fp);
var sec = [1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240];
var porI = I <= 10 ? 1.5 : I <= 16 ? 2.5 : I <= 20 ? 4 : I <= 25 ? 6 : 0;
var minS = Math.max(S, porI), com = null;
for (var k = 0; k < sec.length; k++) if (sec[k] >= minS - 1e-9) { com = sec[k]; break; }
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " mm²"; };
var r = [
  ["Sección comercial recomendada", com ? f(com) : "Más de 240 mm²: divide la carga o consulta a un instalador", "texto"],
  ["Sección mínima por caída de tensión", f(S), "texto"],
  ["Intensidad", I, "num"],
];
if (porI) r.push(["Sección mínima por intensidad (circuitos de vivienda)", f(porI), "texto"]);
else r.push(["Aviso", "Más de 25 A: comprueba la intensidad admisible en la tabla de la ITC-BT-19", "texto"]);
if (com) r.push(["Caída de tensión con esa sección", (tri ? 1 : 2) * L * P / (g * com * U * U) * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cuanto más largo y fino es un cable, más tensión se pierde por el camino. La sección mínima para no pasar de una caída de tensión <strong>e</strong> es:</p>
<code class="formula">Monofásica: S = 2 · L · P ÷ (γ · e · U²) · Trifásica: S = L · P ÷ (γ · e · U²)</code>
<p><strong>L</strong> es la longitud en metros (solo ida), <strong>P</strong> la potencia en vatios, <strong>U</strong> la tensión (230 o 400 V) y <strong>γ</strong> la conductividad del material a la temperatura de trabajo (48 para cobre y 30 para aluminio, a 70 °C). Después se elige la sección comercial inmediatamente superior.</p>
<p>Además, el cable tiene que aguantar la intensidad. Para circuitos de vivienda se toma la relación de la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2002-18099" rel="nofollow">ITC-BT-25 del Reglamento Electrotécnico para Baja Tensión</a>: 1,5 mm² hasta 10 A, 2,5 mm² hasta 16 A, 4 mm² hasta 20 A y 6 mm² hasta 25 A.</p>
<h2>Ejemplo</h2>
<p>Un aire acondicionado de 3.500 W a 25 metros en monofásica, con una caída máxima del 3 %: por caída de tensión basta con 2,3 mm², pero la intensidad es de 15,2 A, así que la sección comercial es de 2,5 mm².</p>
<h2>Límites de caída de tensión</h2>
<p>La ITC-BT-19 del mismo reglamento fija una caída máxima del 3 % en los circuitos interiores de las viviendas, y del 3 % para alumbrado y del 5 % para otros usos en el resto de instalaciones. Esta calculadora es orientativa: una instalación nueva o una reforma debe hacerla un instalador autorizado, que tendrá en cuenta el tipo de montaje, la temperatura y los cables agrupados.</p>
""",
        "faq": [
            ("¿La longitud es de ida y vuelta?", "No: escribe solo la distancia de ida. En monofásica la fórmula ya multiplica por 2 para contar la vuelta por el neutro."),
            ("¿Qué cable necesita un horno o una placa de inducción?", "En una vivienda, el circuito de cocina y horno se hace con 6 mm² y un magnetotérmico de 25 A, según la ITC-BT-25."),
            ("¿Puedo usar un cable más grueso?", "Sí, siempre se puede usar una sección mayor: pierde menos tensión y se calienta menos. Lo que no se puede es usar una menor."),
        ],
        "relacionadas": ["vatios-a-amperios", "ley-de-ohm", "kva-a-kw", "potencia-contratada-luz"],
    },
    {
        "slug": "tamanos-papel-din",
        "titulo": "Medidas de los tamaños de papel A4, A3, A5 y demás",
        "titulo_seo": "Medidas del papel A4, A3, A5, B y C en mm, cm, pulgadas y píxeles",
        "categoria": "conversores",
        "descripcion": "Medidas de los tamaños de papel DIN (A0 a A10, B y C) y carta en milímetros, centímetros, pulgadas y píxeles, con el peso de la hoja según el gramaje.",
        "palabras": ["medidas a4", "tamaño a4 en cm", "medidas a3", "tamaño a5", "a4 en pixeles", "tamaños de papel din", "medidas papel carta", "gramaje papel peso"],
        "intro": "Elige el tamaño de papel. Te damos sus medidas en varias unidades, en píxeles para la resolución que quieras y el peso de cada hoja.",
        "campos": [
            {"id": "t", "etiqueta": "Tamaño de papel", "tipo": "opciones", "valor": "A4", "opciones": [("A0", "A0"), ("A1", "A1"), ("A2", "A2"), ("A3", "A3"), ("A4", "A4 (folio de impresora)"), ("A5", "A5 (cuartilla)"), ("A6", "A6 (postal)"), ("A7", "A7"), ("A8", "A8"), ("A9", "A9"), ("A10", "A10"), ("B0", "B0"), ("B1", "B1"), ("B2", "B2"), ("B3", "B3"), ("B4", "B4"), ("B5", "B5"), ("B6", "B6"), ("C4", "C4 (sobre para A4)"), ("C5", "C5 (sobre para A5 o A4 doblado)"), ("C6", "C6 (sobre para A6)"), ("DL", "DL (sobre americano, 110 × 220)"), ("carta", "Carta (Letter, EE. UU. y México)"), ("oficio", "Oficio (Legal, EE. UU.)")]},
            {"id": "ppp", "etiqueta": "Resolución para pasar a píxeles", "valor": 300, "min": 1, "unidad": "ppp"},
            {"id": "g", "etiqueta": "Gramaje del papel", "valor": 80, "min": 0, "unidad": "g/m²"},
        ],
        "calculo": r"""
var T = {A0: [841, 1189], A1: [594, 841], A2: [420, 594], A3: [297, 420], A4: [210, 297], A5: [148, 210], A6: [105, 148], A7: [74, 105], A8: [52, 74], A9: [37, 52], A10: [26, 37],
  B0: [1000, 1414], B1: [707, 1000], B2: [500, 707], B3: [353, 500], B4: [250, 353], B5: [176, 250], B6: [125, 176],
  C4: [229, 324], C5: [162, 229], C6: [114, 162], DL: [110, 220], carta: [215.9, 279.4], oficio: [215.9, 355.6]};
var m = T[v.t];
if (!m) return "Elige un tamaño de papel.";
var ppp = Number(v.ppp), g = Number(v.g);
if (!(ppp > 0)) return "Escribe una resolución mayor que 0.";
var f = function (z, d) { return z.toLocaleString("es-ES", { maximumFractionDigits: d === undefined ? 2 : d }); };
var area = m[0] * m[1] / 1e6;
var r = [
  ["Medidas en milímetros", f(m[0], 1) + " × " + f(m[1], 1) + " mm", "texto"],
  ["Medidas en centímetros", f(m[0] / 10) + " × " + f(m[1] / 10) + " cm", "texto"],
  ["Medidas en pulgadas", f(m[0] / 25.4) + " × " + f(m[1] / 25.4) + " in", "texto"],
  ["En píxeles a " + f(ppp, 0) + " ppp", Math.round(m[0] / 25.4 * ppp).toLocaleString("es-ES") + " × " + Math.round(m[1] / 25.4 * ppp).toLocaleString("es-ES") + " px", "texto"],
  ["Superficie (m²)", area, "num"],
];
if (g > 0) {
  r.push(["Peso de una hoja (g)", area * g, "num"]);
  r.push(["Peso de un paquete de 500 hojas (kg)", area * g * 500 / 1000, "num"]);
}
if (/^A\d+$/.test(v.t)) {
  var k = Number(v.t.slice(1));
  r.push(["Hojas que salen de un A0", Math.pow(2, k), "int"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo funcionan los tamaños DIN</h2>
<p>Los tamaños A, B y C son los de la norma internacional ISO 216 (y la ISO 269 para los sobres), que viene de la norma alemana DIN 476. Todos tienen la misma proporción, 1 : √2 (aproximadamente 1 : 1,414), así que al doblar una hoja por la mitad sale la siguiente con la misma forma: un A3 doblado es un A4, y un A4 doblado, un A5.</p>
<p>El A0 mide 1 m² (841 × 1189 mm). Cada número más es la mitad: el A4 es 1/16 de metro cuadrado. Los tamaños B son intermedios entre dos A, y los C son los sobres en los que cabe el A del mismo número (un A4 entra plano en un sobre C4).</p>
<code class="formula">píxeles = milímetros / 25,4 × ppp · peso de la hoja = superficie (m²) × gramaje (g/m²)</code>
<h2>Ejemplo</h2>
<p>El A4 mide <strong>210 × 297 mm</strong> (21 × 29,7 cm). A 300 ppp son 2480 × 3508 píxeles. Con papel de 80 g/m², cada hoja pesa 0,06237 m² × 80 = 4,99 g, y un paquete de 500 hojas, unos 2,5 kg.</p>
""",
        "faq": [
            ("¿Cuánto mide un folio?", "En España se llama folio, de forma coloquial, a la hoja A4 de impresora (21 × 29,7 cm). El folio tradicional era algo más estrecho y largo, de 21,5 × 31,5 cm, y hoy casi no se usa."),
            ("¿Qué diferencia hay entre A4 y carta?", "La carta (Letter), habitual en EE. UU., México y otros países de América, mide 21,59 × 27,94 cm: es 6 mm más ancha y casi 2 cm más corta que el A4."),
            ("¿Cuántos píxeles tiene un A4 para imprimir bien?", "A 300 ppp, la calidad de impresión habitual, 2480 × 3508 píxeles. A 150 ppp, suficiente para carteles que se miran de lejos, 1240 × 1754."),
        ],
        "relacionadas": ["pixeles-a-centimetros", "cm-pulgadas", "relacion-de-aspecto", "pulgadas-a-milimetros"],
    },
    {
        "slug": "lumenes-a-vatios",
        "titulo": "Conversor de lúmenes a vatios: equivalencia de bombillas LED",
        "titulo_seo": "Lúmenes a vatios: qué bombilla LED equivale a una incandescente de 40, 60 o 100 W",
        "categoria": "conversores",
        "descripcion": "Pasa de vatios de bombilla incandescente a lúmenes y a vatios LED, o al revés, con la tabla oficial de equivalencias de la UE y el ahorro al año.",
        "palabras": ["lumenes a vatios", "equivalencia led incandescente", "bombilla led equivalente 60w", "cuantos lumenes tiene una bombilla de 60w", "vatios a lumenes", "lumenes bombilla"],
        "intro": "Elige qué dato tienes: los vatios de la bombilla antigua o los lúmenes de la nueva. La eficacia de la LED viene en su caja (lúmenes por vatio).",
        "campos": [
            {"id": "modo", "etiqueta": "Dato que tengo", "tipo": "opciones", "valor": "w", "opciones": [("w", "Vatios de la bombilla incandescente antigua"), ("lm", "Lúmenes de la bombilla nueva")]},
            {"id": "x", "etiqueta": "Vatios de la incandescente", "valor": 60, "min": 0, "paso": "any", "segun": {"modo": {"w": "Vatios de la incandescente", "lm": "Lúmenes"}}},
            {"id": "ef", "etiqueta": "Eficacia de la bombilla LED", "valor": 100, "min": 1, "paso": "any", "unidad": "lm/W", "ayuda": "Viene en la caja o se calcula dividiendo lúmenes entre vatios. Las LED normales dan entre 80 y 150 lm/W."},
            {"id": "h", "etiqueta": "Horas encendida al día", "valor": 4, "min": 0, "max": 24, "paso": "any"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "min": 0, "paso": "any", "unidad": "€/kWh"},
        ],
        "calculo": r"""
var W = [15, 25, 40, 60, 75, 100, 150, 200], L = [136, 249, 470, 806, 1055, 1521, 2452, 3452];
var x = Number(v.x), ef = Number(v.ef), h = Number(v.h), p = Number(v.p);
if (!(x > 0)) return "Escribe un valor mayor que 0.";
if (!(ef > 0)) return "Escribe la eficacia de la LED (lúmenes por vatio).";
var interp = function (xs, ys, z) {
  if (z <= xs[0]) return ys[0] * z / xs[0];
  for (var i = 1; i < xs.length; i++) if (z <= xs[i]) return ys[i - 1] + (ys[i] - ys[i - 1]) * (z - xs[i - 1]) / (xs[i] - xs[i - 1]);
  var n = xs.length - 1; return ys[n] + (ys[n] - ys[n - 1]) * (z - xs[n]) / (xs[n] - xs[n - 1]);
};
var lm, wInc;
if (v.modo === "lm") { lm = x; wInc = interp(L, W, x); } else { wInc = x; lm = interp(W, L, x); }
var wLed = lm / ef;
var r = [
  ["Lúmenes", lm, "int"],
  ["Equivale a una incandescente de (W)", wInc, "num"],
  ["Potencia de la LED (W)", wLed, "num"],
];
if (h > 0 && p >= 0) {
  var kwh = (wInc - wLed) * h * 365 / 1000;
  r.push(["Ahorro de energía al año (kWh)", kwh, "num"]);
  r.push(["Ahorro al año", kwh * p, "eur"]);
}
var fuera = (v.modo === "lm" ? x < L[0] || x > L[L.length - 1] : x < W[0] || x > W[W.length - 1]);
r.push(["Nota", fuera ? "Fuera de la tabla oficial (15 a 200 W): valor extrapolado, solo orientativo" : "Según la tabla de equivalencias del Reglamento (CE) 244/2009", "texto"]);
return r;
""",
        "explicacion": """
<h2>Lúmenes, no vatios</h2>
<p>Los <strong>vatios</strong> miden la electricidad que gasta una bombilla y los <strong>lúmenes</strong>, la luz que da. Con las incandescentes, que gastaban casi todo en calor, se compraba por vatios. Con las LED hay que fijarse en los lúmenes: una LED de 8 o 9 W da la misma luz que una incandescente de 60 W.</p>
<h2>Tabla oficial de equivalencias</h2>
<p>El Reglamento (CE) 244/2009 de la Comisión Europea (anexo II, cuadro 6) fija cuántos lúmenes tiene que dar una bombilla LED para anunciar que equivale a una incandescente:</p>
<p>15 W → 136 lm · 25 W → 249 lm · 40 W → 470 lm · 60 W → 806 lm · 75 W → 1055 lm · 100 W → 1521 lm · 150 W → 2452 lm · 200 W → 3452 lm.</p>
<p>Entre dos valores de la tabla interpolamos en línea recta. La potencia de la LED se calcula con su eficacia:</p>
<code class="formula">vatios LED = lúmenes / eficacia (lm/W) · ahorro (kWh/año) = (W incandescente − W LED) × horas al día × 365 / 1000</code>
<h2>Ejemplo</h2>
<p>Para cambiar una bombilla de 60 W necesitas una LED de unos <strong>806 lúmenes</strong>. Con una eficacia de 100 lm/W, la LED gasta 8,06 W. Encendida 4 horas al día, ahorras (60 − 8,06) × 4 × 365 / 1000 = 75,8 kWh al año: unos 11,37 € con la luz a 0,15 €/kWh.</p>
""",
        "faq": [
            ("¿Cuántos lúmenes tiene una bombilla de 60 W?", "Una incandescente de 60 W daba unos 806 lúmenes, que es lo que tiene que dar una LED para anunciarse como equivalente a 60 W."),
            ("¿Cuántos lúmenes necesito para una habitación?", "Como orientación, unos 100 a 150 lúmenes por metro cuadrado en un salón o dormitorio y de 250 a 300 en la cocina o una zona de trabajo."),
            ("¿Las halógenas y las de bajo consumo siguen la misma tabla?", "No: el mismo reglamento tiene columnas propias para las fluorescentes compactas y las halógenas, con valores algo más bajos. Esta calculadora usa la de las LED y demás lámparas."),
        ],
        "relacionadas": ["vatios-a-amperios", "julios-a-calorias-kwh", "kva-a-kw", "ley-de-ohm"],
    },
    {
        "slug": "decibelios-sumar",
        "titulo": "Sumar decibelios: nivel de ruido de varias fuentes",
        "titulo_seo": "Sumar y restar decibelios: cuánto ruido hacen varias fuentes juntas",
        "categoria": "conversores",
        "descripcion": "Suma niveles de ruido en decibelios (dos máquinas no hacen el doble de dB) o resta el ruido de fondo de una medición. Con la fórmula explicada.",
        "palabras": ["sumar decibelios", "suma de decibelios", "restar decibelios", "ruido de fondo", "suma logaritmica db", "dos fuentes de ruido", "db mas db"],
        "intro": "Los decibelios no se suman como números normales. Escribe los niveles de cada fuente separados por punto y coma, o resta el ruido de fondo a una medición.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres hacer", "tipo": "opciones", "valor": "sumar", "opciones": [("sumar", "Sumar varias fuentes de ruido"), ("restar", "Restar el ruido de fondo de una medición")]},
            {"id": "lista", "etiqueta": "Nivel de cada fuente (dB)", "tipo": "texto", "valor": "60; 65; 70", "ejemplo": "Por ejemplo: 60; 65; 70", "segun": {"modo": {"sumar": "Nivel de cada fuente (dB)", "restar": None}}},
            {"id": "total", "etiqueta": "Nivel total medido", "valor": 75, "paso": "any", "unidad": "dB", "segun": {"modo": {"sumar": None, "restar": "Nivel total medido"}}},
            {"id": "fondo", "etiqueta": "Ruido de fondo (con la fuente apagada)", "valor": 70, "paso": "any", "unidad": "dB", "segun": {"modo": {"sumar": None, "restar": "Ruido de fondo (con la fuente apagada)"}}},
        ],
        "calculo": r"""
if (v.modo === "restar") {
  var t = Number(v.total), b = Number(v.fondo);
  if (!isFinite(t) || !isFinite(b)) return "Escribe el nivel total y el ruido de fondo.";
  if (t <= b) return "El nivel total tiene que ser mayor que el ruido de fondo.";
  var s = 10 * Math.log10(Math.pow(10, t / 10) - Math.pow(10, b / 10));
  var r = [["Nivel de la fuente sola (dB)", s, "num"], ["Corrección aplicada (dB)", t - s, "num"]];
  r.push(["Fiabilidad", t - b < 3 ? "Poco fiable: el total supera al fondo en menos de 3 dB" : t - b < 10 ? "Correcta: conviene restar el fondo" : "El fondo casi no influye (diferencia de 10 dB o más)", "texto"]);
  return r;
}
var trozos = String(v.lista).split(/[;\s]+|,\s+/).filter(function (x) { return x !== ""; });
var L = trozos.map(function (x) { return parseFloat(x.replace(",", ".")); });
if (!L.length || L.some(function (x) { return !isFinite(x); })) return "Escribe los niveles en dB separados por punto y coma, por ejemplo: 60; 65; 70.";
var suma = 0, max = -Infinity;
L.forEach(function (x) { suma += Math.pow(10, x / 10); if (x > max) max = x; });
var tot = 10 * Math.log10(suma);
return [
  ["Nivel total (dB)", tot, "num"],
  ["Aumento sobre la fuente más fuerte (dB)", tot - max, "num"],
  ["Nivel medio energético (dB)", 10 * Math.log10(suma / L.length), "num"],
  ["Fuentes sumadas", L.length, "int"],
];
""",
        "explicacion": """
<h2>Por qué 60 dB + 60 dB no son 120 dB</h2>
<p>El decibelio es una escala logarítmica: cada 10 dB más es 10 veces más energía sonora. Para sumar ruidos hay que pasar cada nivel a energía, sumar y volver a decibelios:</p>
<code class="formula">L total = 10 × log₁₀ (10^(L₁/10) + 10^(L₂/10) + … + 10^(Lₙ/10))</code>
<p>Por eso dos fuentes iguales suben el nivel solo 3 dB (60 + 60 = 63 dB), y si una es 10 dB más fuerte que la otra, la más débil apenas cuenta (70 + 60 = 70,4 dB).</p>
<h2>Restar el ruido de fondo</h2>
<p>Si mides una máquina con otro ruido de fondo, el nivel de la máquina sola es:</p>
<code class="formula">L fuente = 10 × log₁₀ (10^(L total/10) − 10^(L fondo/10))</code>
<p>Si la diferencia entre el total y el fondo es menor de 3 dB, el resultado es poco fiable: el fondo tapa casi toda la medición.</p>
<h2>Ejemplo</h2>
<p>Tres fuentes de 60, 65 y 70 dB: 10⁶ + 10⁶·⁵ + 10⁷ = 14.162.278. Su logaritmo en base 10 es 7,151, así que el total es <strong>71,51 dB</strong>, solo 1,5 dB más que la más ruidosa.</p>
""",
        "faq": [
            ("¿Cuánto suben dos ruidos iguales?", "3 dB. Dos aparatos de 50 dB juntos dan 53 dB, y cuatro iguales, 56 dB."),
            ("¿Cuántos decibelios hay que bajar para oír la mitad de ruido?", "El oído percibe como la mitad de fuerte una bajada de unos 10 dB, aunque la energía sonora ya se ha dividido entre 2 con solo 3 dB menos."),
            ("¿Sirve para dB(A)?", "Sí, siempre que todos los niveles estén en la misma ponderación (todos en dB(A) o todos en dB)."),
        ],
        "relacionadas": ["distancia-rayo-trueno", "vatios-a-amperios", "frecuencia-longitud-onda"],
    },
    {
        "slug": "ppm-a-mg-l",
        "titulo": "Conversor de ppm a mg/L, porcentaje y mg/m³",
        "titulo_seo": "Convertir ppm a mg/L, mg/kg, ppb y porcentaje (y ppm de un gas a mg/m³)",
        "categoria": "conversores",
        "descripcion": "Pasa una concentración entre ppm, ppb, mg/L, mg/kg y porcentaje en un líquido, o entre ppm y mg/m³ en un gas como el CO₂.",
        "palabras": ["ppm a mg/l", "mg/l a ppm", "ppm a porcentaje", "ppm a mg/m3", "partes por millon", "ppb a ppm", "mg/kg a ppm", "ppm co2"],
        "intro": "Elige si la sustancia está disuelta en un líquido o mezclada en un gas, escribe la concentración y su unidad.",
        "campos": [
            {"id": "medio", "etiqueta": "Dónde está la sustancia", "tipo": "opciones", "valor": "liq", "opciones": [("liq", "En agua u otro líquido"), ("gas", "En el aire u otro gas")]},
            {"id": "x", "etiqueta": "Concentración", "valor": 250, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "ppm", "opciones": [("ppm", "ppm (partes por millón)"), ("ppb", "ppb (partes por mil millones)"), ("pct", "Porcentaje (%)"), ("mg", "mg/L en un líquido o mg/m³ en un gas")]},
            {"id": "d", "etiqueta": "Densidad del líquido", "valor": 1, "min": 0, "paso": "any", "unidad": "g/mL", "ayuda": "El agua y las disoluciones diluidas tienen 1 g/mL. El agua de mar, unos 1,025.", "segun": {"medio": {"liq": "Densidad del líquido", "gas": None}}},
            {"id": "M", "etiqueta": "Masa molar del gas", "valor": 44.01, "min": 0, "paso": "any", "unidad": "g/mol", "ayuda": "CO₂: 44,01 · CO: 28,01 · NO₂: 46,01 · O₃: 48,00 · NH₃: 17,03 · metano: 16,04", "segun": {"medio": {"liq": None, "gas": "Masa molar del gas"}}},
            {"id": "T", "etiqueta": "Temperatura del gas", "valor": 25, "paso": "any", "unidad": "°C", "segun": {"medio": {"liq": None, "gas": "Temperatura del gas"}}},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x >= 0)) return "Escribe una concentración de 0 o más.";
var f = function (n) { return n.toLocaleString("es-ES", { maximumSignificantDigits: 6 }); };
if (v.medio === "gas") {
  var M = Number(v.M), T = Number(v.T);
  if (!(M > 0)) return "Escribe la masa molar del gas.";
  if (!(T > -273.15)) return "La temperatura no es válida.";
  var Vm = 0.0820574 * (T + 273.15);
  var ppm = v.u === "ppm" ? x : v.u === "ppb" ? x / 1000 : v.u === "pct" ? x * 10000 : x * Vm / M;
  return [
    ["Partes por millón (en volumen)", f(ppm) + " ppm", "texto"],
    ["Miligramos por metro cúbico", f(ppm * M / Vm) + " mg/m³", "texto"],
    ["Microgramos por metro cúbico", f(ppm * M / Vm * 1000) + " µg/m³", "texto"],
    ["Partes por mil millones", f(ppm * 1000) + " ppb", "texto"],
    ["Porcentaje en volumen", f(ppm / 10000) + " %", "texto"],
    ["Volumen molar usado (1 atm)", f(Vm) + " L/mol", "texto"],
  ];
}
var d = Number(v.d);
if (!(d > 0)) return "Escribe la densidad del líquido.";
var p = v.u === "ppm" ? x : v.u === "ppb" ? x / 1000 : v.u === "pct" ? x * 10000 : x / d;
return [
  ["Miligramos por litro", f(p * d) + " mg/L", "texto"],
  ["Partes por millón (en masa)", f(p) + " ppm = " + f(p) + " mg/kg", "texto"],
  ["Gramos por litro", f(p * d / 1000) + " g/L", "texto"],
  ["Partes por mil millones", f(p * 1000) + " ppb = " + f(p * 1000) + " µg/kg", "texto"],
  ["Porcentaje en masa", f(p / 10000) + " %", "texto"],
];
""",
        "explicacion": """
<h2>Qué son las ppm</h2>
<p>Una <strong>parte por millón</strong> (ppm) es una unidad de una sustancia por cada millón de unidades de la mezcla. En líquidos se cuenta en masa: 1 ppm = 1 mg por kilo. Como un litro de agua pesa un kilo, en agua <strong>1 ppm = 1 mg/L</strong>.</p>
<code class="formula">mg/L = ppm × densidad (g/mL) · % = ppm / 10.000 · ppb = ppm × 1.000</code>
<p>Si el líquido es más denso que el agua (salmuera, agua de mar, jarabes), un litro pesa más de un kilo y los mg/L son algo más que las ppm.</p>
<h2>En gases, las ppm son de volumen</h2>
<p>En el aire, las ppm cuentan moléculas (o volumen). Para pasarlas a masa hace falta la masa molar del gas y el volumen que ocupa un mol, que depende de la temperatura (ley de los gases ideales, a 1 atmósfera):</p>
<code class="formula">mg/m³ = ppm × masa molar / volumen molar · volumen molar = 0,082057 × (T + 273,15) L/mol</code>
<h2>Ejemplos</h2>
<p>Agua con 250 ppm de cloruros: 250 mg/L, 0,25 g/L o 0,025 %. Aire con 400 ppm de CO₂ a 25 °C: el volumen molar es 24,47 L/mol, así que hay 400 × 44,01 / 24,47 = <strong>719,5 mg/m³</strong>.</p>
""",
        "faq": [
            ("¿1 ppm es lo mismo que 1 mg/L?", "En agua y disoluciones diluidas, sí, porque un litro pesa un kilo. En líquidos más densos o en gases, no."),
            ("¿Cuántas ppm son un 1 %?", "10.000 ppm. Y 1 ppm es un 0,0001 %."),
            ("¿Qué son las ppm de CO₂ de un medidor?", "Partes por millón en volumen de CO₂ en el aire. Al aire libre hay unas 420 ppm; en interiores, valores por encima de 1.000 ppm indican que hace falta ventilar."),
        ],
        "relacionadas": ["dilucion-concentracion", "densidad-masa-volumen", "litros-a-kilos"],
    },
    {
        "slug": "lux-a-lumenes",
        "titulo": "Lux a lúmenes: cuánta luz necesita una habitación",
        "titulo_seo": "Lux a lúmenes: cuántos lúmenes necesita una habitación según los metros cuadrados",
        "categoria": "conversores",
        "descripcion": "Calcula los lúmenes que necesita una habitación según los lux y los metros cuadrados, cuántas bombillas poner, o los lux que dan tus lámparas.",
        "palabras": ["lux a lumenes", "lumenes a lux", "cuantos lumenes necesito", "lumenes por metro cuadrado", "iluminacion habitacion", "cuantas bombillas necesito", "lux"],
        "intro": "Escribe los metros cuadrados y los lux que quieres. Te decimos cuántos lúmenes hacen falta y cuántas bombillas poner. También al revés.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres saber", "tipo": "opciones", "valor": "lm", "opciones": [("lm", "Los lúmenes que necesito (sé los lux)"), ("lux", "Los lux que tengo (sé los lúmenes)")]},
            {"id": "a", "etiqueta": "Superficie de la habitación", "valor": 12, "min": 0, "paso": "any", "unidad": "m²"},
            {"id": "lux", "etiqueta": "Lux que quieres", "valor": 150, "min": 0, "paso": "any", "unidad": "lx", "ayuda": "Orientativo: pasillo, 100 · salón o dormitorio, 100 a 200 · cocina o baño, 200 a 300 · escritorio, 500.", "segun": {"modo": {"lm": "Lux que quieres", "lux": None}}},
            {"id": "lm", "etiqueta": "Lúmenes de todas las lámparas", "valor": 2400, "min": 0, "paso": "any", "unidad": "lm", "segun": {"modo": {"lm": None, "lux": "Lúmenes de todas las lámparas"}}},
            {"id": "ap", "etiqueta": "Luz que llega a la superficie", "valor": 100, "min": 1, "max": 100, "paso": "any", "unidad": "%", "ayuda": "Pon 100 para el cálculo teórico. En una habitación real llega menos, porque las paredes, el techo y las pantallas absorben parte: con paredes claras, cuenta con un 70 a 80 %."},
            {"id": "b", "etiqueta": "Lúmenes de cada bombilla", "valor": 806, "min": 0, "paso": "any", "unidad": "lm", "ayuda": "Una LED equivalente a 60 W da unos 806 lm. Opcional: pon 0 si no quieres saber cuántas bombillas.", "segun": {"modo": {"lm": "Lúmenes de cada bombilla", "lux": None}}},
        ],
        "calculo": r"""
var a = Number(v.a), ap = Number(v.ap) / 100;
if (!(a > 0)) return "Escribe la superficie en metros cuadrados.";
if (!(ap > 0 && ap <= 1)) return "La luz que llega tiene que estar entre 1 y 100 %.";
if (v.modo === "lux") {
  var lm = Number(v.lm);
  if (!(lm >= 0)) return "Escribe los lúmenes.";
  return [["Iluminación media (lux)", lm * ap / a, "int"], ["Lúmenes por metro cuadrado", lm / a, "int"]];
}
var lux = Number(v.lux), b = Number(v.b);
if (!(lux >= 0)) return "Escribe los lux.";
var nec = lux * a / ap;
var r = [["Lúmenes necesarios", nec, "int"], ["Lúmenes por metro cuadrado", nec / a, "int"]];
if (b > 0) r.push(["Bombillas necesarias", Math.ceil(nec / b - 1e-9), "int"]);
return r;
""",
        "explicacion": """
<h2>Lux y lúmenes</h2>
<p>El <strong>lumen</strong> (lm) mide la luz que da una bombilla. El <strong>lux</strong> (lx) mide la luz que llega a una superficie: un lux es un lumen repartido en un metro cuadrado.</p>
<code class="formula">lúmenes necesarios = lux × m² / (luz que llega / 100) · lux = lúmenes × (luz que llega / 100) / m²</code>
<p>Con la luz que llega al 100 % sale el cálculo teórico. En la realidad, parte de la luz se queda en las paredes, el techo y las pantallas de las lámparas, así que conviene contar con un 70 u 80 % en habitaciones de paredes claras y menos si son oscuras.</p>
<h2>Cuántos lux poner</h2>
<p>Son valores orientativos para una casa: unos 100 lux en pasillos, de 100 a 200 en el salón y los dormitorios, de 200 a 300 en la cocina y el baño, y unos 500 lux en la mesa donde se lee o se trabaja.</p>
<h2>Ejemplo</h2>
<p>Un dormitorio de 12 m² con 150 lux necesita 150 × 12 = <strong>1.800 lúmenes</strong>. Con bombillas LED de 806 lm (las equivalentes a 60 W), hacen falta 1.800 / 806 = 2,2, es decir, <strong>3 bombillas</strong>. Si cuentas con que llega el 80 % de la luz, serían 2.250 lúmenes.</p>
""",
        "faq": [
            ("¿Cuántos lúmenes necesito por metro cuadrado?", "Tantos como lux quieras: para 150 lux, unos 150 lúmenes por metro cuadrado en teoría, y algo más (unos 190 a 215) contando la luz que se pierde."),
            ("¿Cuántos lux necesita un escritorio?", "Unos 500 lux en la superficie de trabajo para leer, escribir o usar el ordenador con comodidad."),
            ("¿Cómo sé los lúmenes de mi bombilla?", "Vienen en la caja y en la etiqueta energética. Si solo sabes los vatios de una incandescente antigua, usa el conversor de lúmenes a vatios."),
        ],
        "relacionadas": ["lumenes-a-vatios", "consumo-electrico", "metros-lineales-a-cuadrados"],
    },
    {
        "slug": "mpg-a-l100km",
        "titulo": "Conversor de millas por galón (mpg) a litros a los 100 km",
        "titulo_seo": "Millas por galón a L/100 km (mpg de EE. UU. y del Reino Unido) y al revés",
        "categoria": "conversores",
        "descripcion": "Convierte el consumo de un coche entre millas por galón (de EE. UU. o del Reino Unido), litros a los 100 km y km por litro, con el coste por 100 km.",
        "palabras": ["mpg a l/100km", "millas por galon a litros", "mpg", "l/100km a mpg", "consumo mpg", "millas por galon a km por litro"],
        "intro": "Elige en qué unidad tienes el consumo y escribe el dato. Ojo: el galón de EE. UU. y el del Reino Unido no son iguales.",
        "campos": [
            {"id": "u", "etiqueta": "El consumo está en", "tipo": "opciones", "valor": "us", "opciones": [("us", "Millas por galón de EE. UU. (mpg US)"), ("uk", "Millas por galón del Reino Unido (mpg UK)"), ("l", "Litros a los 100 km (L/100 km)"), ("kml", "Kilómetros por litro (km/L)")]},
            {"id": "x", "etiqueta": "Consumo", "valor": 30, "min": 0, "paso": "any"},
            {"id": "p", "etiqueta": "Precio del combustible (opcional)", "valor": 1.5, "min": 0, "paso": "any", "unidad": "€/L", "ayuda": "Pon 0 si no quieres el coste."},
        ],
        "calculo": r"""
var x = Number(v.x), p = Number(v.p);
if (!(x > 0)) return "Escribe un consumo mayor que 0.";
var US = 235.2145833, UK = 282.4809363;
var l = v.u === "us" ? US / x : v.u === "uk" ? UK / x : v.u === "l" ? x : 100 / x;
var r = [
  ["Litros a los 100 km", l, "num"],
  ["Kilómetros por litro", 100 / l, "num"],
  ["Millas por galón de EE. UU.", US / l, "num"],
  ["Millas por galón del Reino Unido", UK / l, "num"],
];
if (p > 0) r.push(["Coste cada 100 km", l * p, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se convierte</h2>
<p>En EE. UU. y el Reino Unido el consumo se da al revés que en Europa: en lugar de litros que gasta en 100 km, millas que recorre con un galón. Por eso un número más alto de mpg significa que el coche gasta <em>menos</em>.</p>
<p>Con una milla de 1,609344 km, un galón de EE. UU. de 3,785411784 litros y un galón imperial de 4,54609 litros:</p>
<code class="formula">L/100 km = 235,215 / mpg (EE. UU.) · L/100 km = 282,481 / mpg (Reino Unido) · km/L = 100 / (L/100 km)</code>
<h2>Ejemplo</h2>
<p>Un coche estadounidense que hace 30 mpg gasta 235,215 / 30 = <strong>7,84 L/100 km</strong>, es decir, 12,75 km por litro. Con la gasolina a 1,50 €/L, cada 100 km cuestan 11,76 €. El mismo coche en millas por galón británicas daría 36,03 mpg.</p>
""",
        "faq": [
            ("¿Cuántos litros a los 100 son 40 mpg?", "Con galones de EE. UU., 5,88 L/100 km. Con galones del Reino Unido, 7,06 L/100 km."),
            ("¿Por qué los coches británicos parecen gastar menos en mpg?", "Porque el galón imperial (4,55 L) es un 20 % mayor que el de EE. UU. (3,79 L): con más combustible se recorren más millas."),
            ("¿Qué mpg equivale a 5 L/100 km?", "47 mpg de EE. UU. o 56,5 mpg del Reino Unido."),
        ],
        "relacionadas": ["consumo-l100km-a-kml", "litros-galones", "km-millas", "consumo-combustible"],
    },
    {
        "slug": "frecuencia-longitud-onda",
        "titulo": "Frecuencia y longitud de onda: calculadora de ondas",
        "titulo_seo": "Calcular la longitud de onda a partir de la frecuencia (y al revés): luz, sonido y radio",
        "categoria": "conversores",
        "descripcion": "Pasa de frecuencia a longitud de onda y periodo, o al revés, para la luz, las ondas de radio o el sonido en el aire o el agua. Con la energía del fotón.",
        "palabras": ["longitud de onda", "frecuencia a longitud de onda", "longitud de onda a frecuencia", "lambda", "periodo de una onda", "velocidad de la luz", "energia del foton"],
        "intro": "Escribe la frecuencia, la longitud de onda o el periodo y elige qué tipo de onda es. Te damos los otros dos datos.",
        "campos": [
            {"id": "u", "etiqueta": "Dato que tengo", "tipo": "opciones", "valor": "mhz", "opciones": [("hz", "Frecuencia en Hz"), ("khz", "Frecuencia en kHz"), ("mhz", "Frecuencia en MHz"), ("ghz", "Frecuencia en GHz"), ("thz", "Frecuencia en THz"), ("m", "Longitud de onda en metros"), ("cm", "Longitud de onda en cm"), ("nm", "Longitud de onda en nanómetros"), ("s", "Periodo en segundos"), ("ms", "Periodo en milisegundos")]},
            {"id": "x", "etiqueta": "Valor", "valor": 100, "min": 0, "paso": "any"},
            {"id": "medio", "etiqueta": "Tipo de onda", "tipo": "opciones", "valor": "luz", "opciones": [("luz", "Luz, radio y ondas electromagnéticas (en el vacío o el aire)"), ("aire", "Sonido en el aire a 20 °C (343 m/s)"), ("agua", "Sonido en el agua (1.482 m/s)"), ("otra", "Otra velocidad")]},
            {"id": "vel", "etiqueta": "Velocidad de la onda", "valor": 340, "min": 0, "paso": "any", "unidad": "m/s", "segun": {"medio": {"luz": None, "aire": None, "agua": None, "otra": "Velocidad de la onda"}}},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x > 0)) return "Escribe un valor mayor que 0.";
var c = v.medio === "luz" ? 299792458 : v.medio === "aire" ? 343 : v.medio === "agua" ? 1482 : Number(v.vel);
if (!(c > 0)) return "Escribe la velocidad de la onda.";
var k = { hz: 1, khz: 1e3, mhz: 1e6, ghz: 1e9, thz: 1e12 };
var f;
if (k[v.u]) f = x * k[v.u];
else if (v.u === "m" || v.u === "cm" || v.u === "nm") f = c / (x * (v.u === "m" ? 1 : v.u === "cm" ? 0.01 : 1e-9));
else f = 1 / (x * (v.u === "s" ? 1 : 0.001));
var lam = c / f, T = 1 / f;
var n = function (y) { return y.toLocaleString("es-ES", { maximumSignificantDigits: 5 }); };
var si = function (y, u, pref) {
  for (var i = 0; i < pref.length; i++) if (y >= pref[i][0] * 0.9999999) return n(y / pref[i][0]) + " " + pref[i][1] + u;
  var l = pref[pref.length - 1]; return n(y / l[0]) + " " + l[1] + u;
};
var pf = [[1e12, "T"], [1e9, "G"], [1e6, "M"], [1e3, "k"], [1, ""]];
var pl = [[1e3, "k"], [1, ""], [1e-2, "c"], [1e-3, "m"], [1e-6, "µ"], [1e-9, "n"], [1e-12, "p"]];
var pt = [[1, ""], [1e-3, "m"], [1e-6, "µ"], [1e-9, "n"], [1e-12, "p"], [1e-15, "f"]];
var r = [["Longitud de onda", si(lam, "m", pl), "texto"], ["Frecuencia", si(f, "Hz", pf), "texto"], ["Periodo", si(T, "s", pt), "texto"]];
if (v.medio === "luz") {
  var eV = 6.62607015e-34 * f / 1.602176634e-19;
  r.push(["Energía de cada fotón", (eV >= 0.001 && eV < 1e6 ? n(eV) : eV.toExponential(3).replace(".", ",").replace("e", " × 10^").replace("+", "")) + " eV", "texto"]);
  var nm = lam * 1e9, z;
  if (lam >= 1e-3) z = lam >= 1 ? "Ondas de radio" : "Microondas";
  else if (nm > 750) z = "Infrarrojo";
  else if (nm >= 380) z = "Luz visible (" + (nm >= 620 ? "rojo" : nm >= 590 ? "naranja" : nm >= 570 ? "amarillo" : nm >= 495 ? "verde" : nm >= 450 ? "azul" : "violeta") + ")";
  else if (nm >= 10) z = "Ultravioleta";
  else if (nm >= 0.01) z = "Rayos X";
  else z = "Rayos gamma";
  r.push(["Zona del espectro (aproximada)", z, "texto"]);
} else if (v.medio === "aire") {
  r.push(["¿Lo oye una persona?", f < 20 ? "No: infrasonido (menos de 20 Hz)" : f > 20000 ? "No: ultrasonido (más de 20.000 Hz)" : "Sí, está entre 20 y 20.000 Hz", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>La relación entre frecuencia y longitud de onda</h2>
<p>Una onda avanza una longitud de onda (λ) en cada oscilación, y hace tantas oscilaciones por segundo como su frecuencia (f). Por eso:</p>
<code class="formula">λ = v / f · f = v / λ · periodo T = 1 / f · energía del fotón E = h × f</code>
<p>La velocidad (v) depende de la onda y del medio. La luz y las ondas de radio van en el vacío a 299.792.458 m/s (en el aire, prácticamente igual). El sonido va a unos 343 m/s en el aire a 20 °C y a unos 1.482 m/s en el agua dulce a 20 °C. La constante de Planck es h = 6,62607015 × 10⁻³⁴ J·s.</p>
<p>Los límites entre las zonas del espectro (infrarrojo, visible, ultravioleta…) y entre colores son aproximados: no hay fronteras exactas.</p>
<h2>Ejemplo</h2>
<p>Una emisora de FM en los 100 MHz emite ondas de 299.792.458 / 100.000.000 = <strong>3 metros</strong> de longitud, con un periodo de 10 nanosegundos. Un la musical de 440 Hz en el aire tiene una longitud de onda de 343 / 440 = 0,78 m.</p>
""",
        "faq": [
            ("¿Qué longitud de onda tiene el wifi?", "El wifi de 2,4 GHz tiene ondas de unos 12,5 cm, y el de 5 GHz, de unos 6 cm."),
            ("¿Qué longitud de onda tiene la luz visible?", "De unos 380 nm (violeta) a unos 750 nm (rojo)."),
            ("¿Por qué el sonido tiene longitudes de onda tan largas?", "Porque va mucho más despacio que la luz: a 343 m/s, un sonido grave de 50 Hz mide casi 7 metros de onda."),
        ],
        "relacionadas": ["velocidad-angular-rpm", "distancia-rayo-trueno", "decibelios-sumar"],
    },
    {
        "slug": "grados-brix-densidad",
        "titulo": "Conversor de grados Brix, densidad y grados Baumé",
        "titulo_seo": "Grados Brix a densidad y Baumé (y al revés): mosto, zumo, almíbar y cerveza",
        "categoria": "conversores",
        "descripcion": "Convierte grados Brix, densidad relativa (gravedad específica) y grados Baumé de un mosto, un zumo, un almíbar o la cerveza, con el azúcar por litro.",
        "palabras": ["grados brix", "brix a densidad", "densidad a brix", "grados baume", "brix a baume", "gravedad especifica", "refractometro brix", "azucar mosto"],
        "intro": "Elige qué medida tienes (la del refractómetro, el densímetro o el pesajarabes) y escríbela. Te damos las otras dos y el azúcar aproximado.",
        "campos": [
            {"id": "u", "etiqueta": "Dato que tengo", "tipo": "opciones", "valor": "brix", "opciones": [("brix", "Grados Brix (°Bx)"), ("sg", "Densidad relativa o gravedad específica (por ejemplo, 1,083)"), ("be", "Grados Baumé (°Bé)")]},
            {"id": "x", "etiqueta": "Valor", "valor": 20, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var x = Number(v.x);
var sgDe = function (b) { return 1 + b / (258.6 - (b / 258.2) * 227.1); };
var sg, brix;
if (v.u === "brix") {
  if (!(x >= 0 && x <= 85)) return "Escribe unos grados Brix entre 0 y 85.";
  brix = x; sg = sgDe(x);
} else {
  sg = v.u === "sg" ? x : 145 / (145 - x);
  if (v.u === "be" && !(x >= 0 && x < 50)) return "Escribe unos grados Baumé entre 0 y 50.";
  if (!(sg >= 1 && sg <= sgDe(85))) return "La densidad relativa tiene que estar entre 1 y " + sgDe(85).toLocaleString("es-ES", { maximumFractionDigits: 3 }) + ".";
  var a = 0, b = 85;
  for (var i = 0; i < 60; i++) { var m = (a + b) / 2; if (sgDe(m) < sg) a = m; else b = m; }
  brix = (a + b) / 2;
}
var n = function (y, d) { return y.toLocaleString("es-ES", { minimumFractionDigits: d, maximumFractionDigits: d }); };
return [
  ["Grados Brix", n(brix, 1) + " °Bx", "texto"],
  ["Densidad relativa (a 20 °C)", n(sg, 4), "texto"],
  ["Grados Baumé", n(145 - 145 / sg, 1) + " °Bé", "texto"],
  ["Azúcar disuelto (aproximado)", n(brix * sg * 10, 0) + " g/L", "texto"],
];
""",
        "explicacion": """
<h2>Qué mide cada escala</h2>
<p>Los <strong>grados Brix</strong> son los gramos de azúcar (sacarosa) que hay en 100 gramos de líquido: un zumo de 12 °Bx tiene un 12 % de azúcar en peso. Se miden con un refractómetro. La <strong>densidad relativa</strong> o gravedad específica compara el peso del líquido con el del agua y se mide con un densímetro. Los <strong>grados Baumé</strong> son otra escala de densidad, típica del vino y la industria.</p>
<h2>Fórmulas</h2>
<p>Para pasar de Brix a densidad usamos una aproximación muy usada en enología y cervecería, que se ajusta bien a las tablas de sacarosa a 20 °C. Para el camino contrario resolvemos la misma fórmula. Los Baumé son los de la escala para líquidos más densos que el agua:</p>
<code class="formula">densidad = 1 + Brix / (258,6 − (Brix / 258,2) × 227,1) · Baumé = 145 − 145 / densidad · azúcar (g/L) ≈ Brix × densidad × 10</code>
<p>En mostos y zumos hay otras sustancias disueltas además del azúcar (ácidos, sales), así que los gramos de azúcar son una aproximación.</p>
<h2>Ejemplo</h2>
<p>Un mosto de 20 °Bx tiene una densidad de 1 + 20 / (258,6 − 17,59) = <strong>1,0830</strong>, equivale a 11,1 °Bé y lleva unos 20 × 1,083 × 10 = 217 gramos de azúcar por litro.</p>
""",
        "faq": [
            ("¿Cuántos grados Brix tiene un mosto para vino?", "Las uvas de vino se suelen vendimiar entre 20 y 26 °Bx, según el tipo de vino y la zona."),
            ("¿Cómo paso de densidad de mosto a grados Brix?", "Elige 'densidad relativa' y escribe la lectura del densímetro (por ejemplo, 1,090): salen unos 21,6 °Bx."),
            ("¿Sirve para la cerveza?", "Sí, para el mosto antes de fermentar. Con el alcohol ya formado, el refractómetro marca de menos y hace falta corregir la lectura."),
        ],
        "relacionadas": ["densidad-masa-volumen", "dilucion-concentracion", "litros-a-kilos"],
    },
    {
        "slug": "tamano-archivo-video",
        "titulo": "Cuánto ocupa un vídeo o un audio según el bitrate",
        "titulo_seo": "Calculadora de tamaño de vídeo: cuánto ocupa según el bitrate y la duración",
        "categoria": "conversores",
        "descripcion": "Calcula cuántos MB o GB ocupa un vídeo, una grabación o un audio según el bitrate y la duración, o el bitrate máximo para que quepa en un tamaño.",
        "palabras": ["tamaño de video", "cuanto ocupa un video", "bitrate a mb", "calculadora bitrate", "peso video", "cuanto ocupa una hora de video", "tamaño archivo audio"],
        "intro": "Escribe el bitrate del vídeo y del audio (en kilobits por segundo) y la duración. También puedes calcular el bitrate que necesitas para no pasar de un tamaño.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres saber", "tipo": "opciones", "valor": "tam", "opciones": [("tam", "Cuánto ocupa (sé el bitrate)"), ("bit", "Qué bitrate necesito para que quepa en un tamaño")]},
            {"id": "bv", "etiqueta": "Bitrate del vídeo", "valor": 5000, "min": 0, "paso": "any", "unidad": "kbps", "ayuda": "Pon 0 si es solo audio. Orientativo: 1080p en streaming, 4.000 a 8.000 kbps; 4K, 15.000 a 40.000 kbps.", "segun": {"modo": {"tam": "Bitrate del vídeo", "bit": None}}},
            {"id": "ba", "etiqueta": "Bitrate del audio", "valor": 128, "min": 0, "paso": "any", "unidad": "kbps", "ayuda": "MP3 o AAC: 128 a 320 kbps. Pon 0 si el vídeo no tiene sonido."},
            {"id": "h", "etiqueta": "Horas", "valor": 0, "min": 0, "paso": 1},
            {"id": "m", "etiqueta": "Minutos", "valor": 10, "min": 0, "paso": "any"},
            {"id": "s", "etiqueta": "Segundos", "valor": 0, "min": 0, "paso": "any"},
            {"id": "obj", "etiqueta": "Tamaño máximo del archivo", "valor": 700, "min": 0, "paso": "any", "unidad": "MB", "segun": {"modo": {"tam": None, "bit": "Tamaño máximo del archivo"}}},
        ],
        "calculo": r"""
var ba = Number(v.ba), t = Number(v.h) * 3600 + Number(v.m) * 60 + Number(v.s);
if (!(t > 0)) return "Escribe la duración.";
if (!(ba >= 0)) return "Escribe el bitrate del audio (0 si no tiene).";
if (v.modo === "bit") {
  var obj = Number(v.obj);
  if (!(obj > 0)) return "Escribe el tamaño máximo en MB.";
  var total = obj * 8000 / t;
  if (total <= ba) return "Con ese tamaño no cabe ni el audio: necesitarías un bitrate de audio menor de " + total.toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " kbps.";
  return [["Bitrate máximo del vídeo (kbps)", total - ba, "int"], ["Bitrate total (vídeo + audio, kbps)", total, "int"], ["Bitrate del vídeo (Mbps)", (total - ba) / 1000, "num"]];
}
var bv = Number(v.bv);
if (!(bv >= 0) || bv + ba <= 0) return "Escribe el bitrate del vídeo o del audio.";
var bytes = (bv + ba) * 1000 * t / 8;
return [
  ["Tamaño del archivo (MB)", bytes / 1e6, "num"],
  ["En GB", bytes / 1e9, "num"],
  ["En MiB (como lo cuenta Windows)", bytes / 1048576, "num"],
  ["Por cada minuto (MB)", bytes / 1e6 / (t / 60), "num"],
  ["Por cada hora (GB)", bytes / 1e9 / (t / 3600), "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>bitrate</strong> es la cantidad de datos que usa cada segundo de vídeo o audio, en kilobits por segundo (kbps). Basta con multiplicarlo por la duración y pasar de bits a bytes (8 bits son 1 byte):</p>
<code class="formula">tamaño (MB) = (bitrate vídeo + bitrate audio) en kbps × segundos / 8 / 1.000</code>
<p>Para el cálculo contrario, el bitrate total que cabe es tamaño (MB) × 8.000 / segundos, y al vídeo le queda lo que sobra después del audio.</p>
<p>El tamaño real puede variar un poco: el contenedor (MP4, MKV) añade algo de espacio y muchos vídeos usan bitrate variable, que cambia según la escena. Windows cuenta en MiB (1.048.576 bytes), por eso muestra cifras algo menores.</p>
<h2>Ejemplo</h2>
<p>Un vídeo de 10 minutos a 5.000 kbps con audio de 128 kbps: 5.128 × 1.000 × 600 / 8 = 384.600.000 bytes, es decir, <strong>384,6 MB</strong> (366,8 MiB). Una hora con esa calidad ocupa unos 2,3 GB.</p>
""",
        "faq": [
            ("¿Cuánto ocupa una hora de vídeo en 1080p?", "Depende del bitrate: a 5.000 kbps, unos 2,3 GB; a 8.000 kbps, unos 3,6 GB. Un móvil que graba en 1080p a unos 17.000 kbps llega a unos 7,6 GB por hora."),
            ("¿Cuánto ocupa una canción en MP3?", "A 320 kbps, unos 2,4 MB por minuto; a 128 kbps, menos de 1 MB por minuto."),
            ("¿Dónde veo el bitrate de un vídeo?", "En las propiedades del archivo (Windows: botón derecho, Propiedades, Detalles) o en programas como VLC (Herramientas, Información del códec)."),
        ],
        "relacionadas": ["mb-gb", "megabits-a-megabytes", "tiempo-descarga", "datos-moviles"],
    },
    {
        "slug": "dia-del-ano",
        "titulo": "Qué día del año es hoy (y cuántos días quedan)",
        "titulo_seo": "¿Qué número de día del año es hoy? Días que quedan para acabar el año",
        "categoria": "conversores",
        "descripcion": "Calcula qué número de día del año es una fecha (del 1 al 365 o 366), cuántos días quedan para fin de año y el porcentaje del año que ha pasado.",
        "palabras": ["dia del año", "que dia del año es hoy", "numero de dia del año", "dias que quedan para fin de año", "dia juliano", "porcentaje del año"],
        "intro": "Elige una fecha y te decimos qué número de día del año es. O escribe el número de día y te decimos la fecha.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres saber", "tipo": "opciones", "valor": "num", "opciones": [("num", "El número de día de una fecha"), ("fecha", "La fecha de un número de día")]},
            {"id": "f", "etiqueta": "Fecha", "tipo": "fecha", "valor": "hoy", "segun": {"modo": {"num": "Fecha", "fecha": None}}},
            {"id": "n", "etiqueta": "Número de día del año", "valor": 100, "min": 1, "max": 366, "paso": 1, "segun": {"modo": {"num": None, "fecha": "Número de día del año"}}},
            {"id": "y", "etiqueta": "Año", "valor": 2027, "min": 1, "paso": 1, "segun": {"modo": {"num": None, "fecha": "Año"}}},
        ],
        "calculo": r"""
var bis = function (y) { return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0; };
var meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
var dias = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
if (v.modo === "fecha") {
  var y = Number(v.y), n = Number(v.n);
  if (!(y >= 1 && y === Math.floor(y))) return "Escribe un año válido.";
  var tot = bis(y) ? 366 : 365;
  if (!(n >= 1 && n <= tot && n === Math.floor(n))) return "En " + y + " el número de día va de 1 a " + tot + ".";
  var d = new Date(Date.UTC(2000, 0, 1)); d.setUTCFullYear(y, 0, n);
  return [["Fecha", dias[d.getUTCDay()] + ", " + d.getUTCDate() + " de " + meses[d.getUTCMonth()] + " de " + y, "texto"], ["Días que quedan del año", tot - n, "int"], ["Días del año " + y, tot, "int"]];
}
var p = String(v.f).split("-");
if (p.length !== 3) return "Elige una fecha.";
var Y = +p[0], M = +p[1] - 1, D = +p[2];
var t0 = new Date(Date.UTC(2000, 0, 1)); t0.setUTCFullYear(Y, 0, 1);
var t1 = new Date(Date.UTC(2000, 0, 1)); t1.setUTCFullYear(Y, M, D);
var num = Math.round((t1 - t0) / 86400000) + 1, T = bis(Y) ? 366 : 365;
return [
  ["Día del año", num, "int"],
  ["Días que quedan para acabar el año", T - num, "int"],
  ["Porcentaje del año que ha pasado", num / T * 100, "pct"],
  ["Días del año " + Y, T, "int"],
];
""",
        "explicacion": """
<h2>Cómo se cuenta</h2>
<p>El 1 de enero es el día 1 y el 31 de diciembre es el día 365, o el 366 en los años bisiestos (los divisibles entre 4, salvo los que acaban en 00 y no son divisibles entre 400: 2000 fue bisiesto y 2100 no lo será).</p>
<code class="formula">día del año = días transcurridos desde el 1 de enero + 1 · días que quedan = días del año − día del año</code>
<p>El porcentaje del año que ha pasado cuenta el día elegido como terminado. A este número se le llama a veces «día juliano», aunque en astronomía el día juliano es otra cosa: un recuento continuo de días desde el año 4713 antes de Cristo.</p>
<h2>Ejemplo</h2>
<p>El 1 de marzo es el día 60 en un año normal (31 de enero + 28 de febrero + 1) y el día 61 en un año bisiesto. El día 256 del año, el «día del programador», cae el 13 de septiembre en los años normales y el 12 en los bisiestos.</p>
""",
        "faq": [
            ("¿Qué día del año es el 31 de diciembre?", "El 365 en un año normal y el 366 en un año bisiesto."),
            ("¿Cuál es el día 100 del año?", "El 10 de abril en un año normal y el 9 de abril en un año bisiesto."),
            ("¿Es lo mismo que el número de semana?", "No. Si buscas la semana del año (de la 1 a la 52 o 53), usa la calculadora del número de semana."),
        ],
        "relacionadas": ["numero-de-semana", "dia-de-la-semana", "minutos-a-horas"],
    },
    {
        "slug": "timestamp-unix-a-fecha",
        "titulo": "Conversor de timestamp Unix a fecha y hora",
        "titulo_seo": "Convertir timestamp Unix (epoch) a fecha y hora, y fecha a timestamp",
        "categoria": "conversores",
        "descripcion": "Convierte un timestamp Unix (en segundos o milisegundos) a fecha y hora en UTC y en hora de España, o una fecha y hora a timestamp.",
        "palabras": ["timestamp a fecha", "unix timestamp", "epoch a fecha", "fecha a timestamp", "convertir timestamp", "tiempo unix", "epoch converter"],
        "intro": "Pega el timestamp y te damos la fecha y la hora. O elige una fecha y una hora y te damos su timestamp.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres convertir", "tipo": "opciones", "valor": "ts", "opciones": [("ts", "Timestamp a fecha"), ("fecha", "Fecha y hora a timestamp")]},
            {"id": "ts", "etiqueta": "Timestamp Unix", "valor": 1798761600, "paso": "any", "ayuda": "Si tiene 13 cifras, está en milisegundos.", "segun": {"modo": {"ts": "Timestamp Unix", "fecha": None}}},
            {"id": "u", "etiqueta": "El timestamp está en", "tipo": "opciones", "valor": "auto", "opciones": [("auto", "Detectar (segundos o milisegundos)"), ("s", "Segundos"), ("ms", "Milisegundos")], "segun": {"modo": {"ts": "El timestamp está en", "fecha": None}}},
            {"id": "f", "etiqueta": "Fecha", "tipo": "fecha", "valor": "hoy", "segun": {"modo": {"ts": None, "fecha": "Fecha"}}},
            {"id": "hora", "etiqueta": "Hora", "tipo": "texto", "valor": "12:00:00", "ejemplo": "Por ejemplo: 12:00:00 o 08:30", "segun": {"modo": {"ts": None, "fecha": "Hora"}}},
            {"id": "zona", "etiqueta": "Zona horaria de esa hora", "tipo": "opciones", "valor": "Europe/Madrid", "opciones": [("UTC", "UTC"), ("Europe/Madrid", "España peninsular y Baleares"), ("Atlantic/Canary", "Canarias"), ("America/Mexico_City", "Ciudad de México"), ("America/Bogota", "Bogotá"), ("America/Argentina/Buenos_Aires", "Buenos Aires")], "segun": {"modo": {"ts": None, "fecha": "Zona horaria de esa hora"}}},
        ],
        "calculo": r"""
var fmt = function (ms, zona) {
  return new Date(ms).toLocaleString("es-ES", { timeZone: zona, year: "numeric", month: "long", day: "numeric", weekday: "long", hour: "2-digit", minute: "2-digit", second: "2-digit" });
};
var desfase = function (ms, zona) {
  var p = {};
  new Intl.DateTimeFormat("en-US", { timeZone: zona, hourCycle: "h23", year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric", second: "numeric" }).formatToParts(new Date(ms)).forEach(function (x) { p[x.type] = +x.value; });
  return Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute, p.second) - Math.floor(ms / 1000) * 1000;
};
if (v.modo === "fecha") {
  var d = String(v.f).split("-"), h = String(v.hora).trim().split(":");
  if (d.length !== 3) return "Elige una fecha.";
  if (h.length < 2 || h.length > 3 || h.some(function (x) { return !/^\d{1,2}$/.test(x); })) return "Escribe la hora como 12:00 o 12:00:00.";
  var H = +h[0], Mi = +h[1], Se = h.length === 3 ? +h[2] : 0;
  if (H > 23 || Mi > 59 || Se > 59) return "La hora no es válida.";
  var local = Date.UTC(+d[0], +d[1] - 1, +d[2], H, Mi, Se);
  var ms = local - desfase(local, v.zona);
  ms = local - desfase(ms, v.zona);
  return [["Timestamp Unix (segundos)", String(Math.round(ms / 1000)), "texto"], ["En milisegundos", String(Math.round(ms)), "texto"], ["Fecha y hora en UTC", fmt(ms, "UTC"), "texto"]];
}
var x = Number(v.ts);
if (!isFinite(x)) return "Escribe el timestamp.";
var enMs = v.u === "ms" || (v.u === "auto" && Math.abs(x) >= 1e11);
var t = enMs ? x : x * 1000;
if (Math.abs(t) > 8.64e15) return "El timestamp está fuera del rango de fechas que se puede representar.";
return [
  ["Fecha y hora en UTC", fmt(t, "UTC"), "texto"],
  ["En España peninsular", fmt(t, "Europe/Madrid"), "texto"],
  ["En Canarias", fmt(t, "Atlantic/Canary"), "texto"],
  ["Formato ISO 8601 (UTC)", new Date(t).toISOString(), "texto"],
  ["Leído en", enMs ? "milisegundos" : "segundos", "texto"],
];
""",
        "explicacion": """
<h2>Qué es un timestamp Unix</h2>
<p>El tiempo Unix (o <em>epoch</em>) cuenta los segundos que han pasado desde el <strong>1 de enero de 1970 a las 00:00:00 UTC</strong>, sin contar los segundos intercalares. Lo usan los sistemas operativos, las bases de datos y casi todos los lenguajes de programación. JavaScript y Java lo dan en milisegundos (13 cifras en fechas actuales); Unix, PHP y Python, en segundos (10 cifras).</p>
<code class="formula">fecha = 1/1/1970 00:00:00 UTC + timestamp segundos · timestamp = (fecha en UTC − 1/1/1970) en segundos</code>
<p>El timestamp es el mismo en todo el mundo; lo que cambia es cómo se lee en cada zona horaria. España peninsular está en UTC+1 en invierno y UTC+2 en verano, y Canarias, una hora menos. La conversión tiene en cuenta el horario de verano de cada fecha.</p>
<h2>Ejemplo</h2>
<p>El timestamp 1798761600 son 20.819 días exactos desde 1970: el <strong>1 de enero de 2027 a las 00:00:00 UTC</strong>, que en Madrid es la 01:00 del mismo día.</p>
""",
        "faq": [
            ("¿Cómo sé si el timestamp está en segundos o en milisegundos?", "Por el número de cifras: las fechas actuales tienen 10 cifras en segundos y 13 en milisegundos. Con la opción 'Detectar' lo hacemos solos."),
            ("¿Qué es el problema del año 2038?", "Los sistemas que guardan el timestamp en un entero de 32 bits con signo solo llegan hasta 2147483647: el 19 de enero de 2038 a las 03:14:07 UTC. Después se desbordan."),
            ("¿El timestamp tiene en cuenta la zona horaria?", "No: siempre se cuenta en UTC. La zona solo cambia cómo se muestra la fecha."),
        ],
        "relacionadas": ["hora-12h-a-24h", "binario-decimal-hexadecimal", "minutos-a-horas", "dia-del-ano"],
    },
    {
        "slug": "par-motor-nm-kgm",
        "titulo": "Conversor de par motor: Nm, kgm y lb·ft",
        "titulo_seo": "Convertir par motor de Nm a kgm y lb·ft (y potencia según las rpm)",
        "categoria": "conversores",
        "descripcion": "Convierte el par motor entre newton metro (Nm), kilográmetro (kgm) y libra pie (lb·ft), y calcula la potencia en kW y CV a unas rpm.",
        "palabras": ["par motor", "nm a kgm", "kgm a nm", "newton metro a kilogrametro", "lb ft a nm", "par de apriete", "par y potencia", "torque"],
        "intro": "Escribe el par y su unidad. Si pones las revoluciones, te damos también la potencia del motor a ese régimen.",
        "campos": [
            {"id": "x", "etiqueta": "Par", "valor": 250, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "nm", "opciones": [("nm", "Newton metro (Nm)"), ("kgm", "Kilográmetro (kgm o kgf·m)"), ("lbft", "Libra pie (lb·ft)"), ("lbin", "Libra pulgada (lb·in)")]},
            {"id": "rpm", "etiqueta": "Revoluciones (opcional)", "valor": 1800, "min": 0, "paso": "any", "unidad": "rpm", "ayuda": "Pon 0 si no quieres la potencia."},
        ],
        "calculo": r"""
var x = Number(v.x), rpm = Number(v.rpm);
if (!(x > 0)) return "Escribe un par mayor que 0.";
var k = { nm: 1, kgm: 9.80665, lbft: 1.3558179483314004, lbin: 0.1129848290276167 };
var nm = x * k[v.u];
var f = function (y) { return y.toLocaleString("es-ES", { maximumFractionDigits: 3 }); };
var r = [
  ["En newton metro", f(nm) + " Nm", "texto"],
  ["En kilográmetros", f(nm / k.kgm) + " kgm", "texto"],
  ["En libras pie", f(nm / k.lbft) + " lb·ft", "texto"],
  ["En libras pulgada", f(nm / k.lbin) + " lb·in", "texto"],
];
if (rpm > 0) {
  var kw = nm * rpm * 2 * Math.PI / 60 / 1000;
  r.push(["Potencia a " + f(rpm) + " rpm", f(kw) + " kW = " + f(kw / 0.73549875) + " CV", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>El <strong>par motor</strong> es la fuerza de giro que da un motor (o la que se aplica al apretar un tornillo). En el Sistema Internacional se mide en newton metro (Nm). En fichas antiguas aparece en kilográmetros (kgm), y en coches estadounidenses, en libras pie (lb·ft).</p>
<code class="formula">1 kgm = 9,80665 Nm · 1 lb·ft = 1,355818 Nm · 1 lb·in = 0,112985 Nm</code>
<h2>Par y potencia</h2>
<p>La potencia es el par multiplicado por la velocidad de giro (en radianes por segundo):</p>
<code class="formula">potencia (kW) = par (Nm) × rpm × 2π / 60 / 1.000 ≈ par × rpm / 9.549 · CV = kW / 0,7355</code>
<h2>Ejemplo</h2>
<p>Un motor diésel de 250 Nm da 250 / 9,80665 = <strong>25,49 kgm</strong> o 184,4 lb·ft. Si da ese par a 1.800 rpm, entrega en ese punto 250 × 1.800 × 2π / 60.000 = 47,1 kW, unos 64 CV.</p>
""",
        "faq": [
            ("¿Cuántos Nm es 1 kgm?", "9,80665 Nm, porque un kilogramo-fuerza pesa 9,80665 newtons con la gravedad estándar. Para cuentas rápidas, multiplica por 10."),
            ("¿Por qué la potencia máxima no coincide con el par máximo?", "Porque la potencia depende del par y de las rpm: el par máximo suele llegar a medio régimen y la potencia máxima, más arriba, cuando el par ya baja pero el motor gira mucho más rápido."),
            ("¿Sirve para la llave dinamométrica?", "Sí: los pares de apriete de tornillos y ruedas se dan en Nm, y algunas llaves antiguas o americanas marcan en kgm o lb·ft."),
        ],
        "relacionadas": ["kw-a-cv", "newton-a-kilogramos", "velocidad-angular-rpm"],
    },
    {
        "slug": "densidad-kg-m3-g-cm3",
        "titulo": "Conversor de unidades de densidad: kg/m³, g/cm³, g/mL y lb/ft³",
        "titulo_seo": "Convertir densidad de kg/m³ a g/cm³, g/mL, kg/L y lb/ft³ (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte una densidad entre kg/m³, g/cm³, g/mL, kg/L, g/L, t/m³, lb/ft³, lb/gal y lb/in³. Al instante y con la tabla de equivalencias.",
        "palabras": ["kg/m3 a g/cm3", "g/cm3 a kg/m3", "unidades de densidad", "convertir densidad", "g/ml a kg/m3", "lb/ft3 a kg/m3", "densidad"],
        "intro": "Escribe la densidad y elige su unidad. Te la damos en todas las demás.",
        "campos": [
            {"id": "x", "etiqueta": "Densidad", "valor": 1000, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "kgm3", "opciones": [("kgm3", "kg/m³"), ("gcm3", "g/cm³"), ("gml", "g/mL"), ("kgl", "kg/L"), ("gl", "g/L"), ("tm3", "t/m³"), ("lbft3", "lb/ft³ (libras por pie cúbico)"), ("lbgal", "lb/gal (libras por galón de EE. UU.)"), ("lbin3", "lb/in³ (libras por pulgada cúbica)")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x >= 0)) return "Escribe una densidad de 0 o más.";
var k = { kgm3: 1, gcm3: 1000, gml: 1000, kgl: 1000, gl: 1, tm3: 1000, lbft3: 16.01846337396, lbgal: 119.8264273167, lbin3: 27679.90471020 };
var d = x * k[v.u];
var f = function (y) { return y.toLocaleString("es-ES", { maximumSignificantDigits: 7 }); };
return [
  ["En kg/m³", f(d) + " kg/m³", "texto"],
  ["En g/cm³ (= g/mL = kg/L = t/m³)", f(d / 1000) + " g/cm³", "texto"],
  ["En g/L", f(d) + " g/L", "texto"],
  ["En lb/ft³", f(d / k.lbft3) + " lb/ft³", "texto"],
  ["En lb/gal (EE. UU.)", f(d / k.lbgal) + " lb/gal", "texto"],
  ["En lb/in³", f(d / k.lbin3) + " lb/in³", "texto"],
];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>La densidad es la masa que cabe en un volumen. Muchas unidades valen lo mismo: un gramo por centímetro cúbico es igual que un gramo por mililitro, un kilo por litro o una tonelada por metro cúbico, y todas son 1.000 kg/m³.</p>
<code class="formula">1 g/cm³ = 1 g/mL = 1 kg/L = 1 t/m³ = 1.000 kg/m³ · 1 g/L = 1 kg/m³</code>
<code class="formula">1 lb/ft³ = 16,0185 kg/m³ · 1 lb/gal (EE. UU.) = 119,826 kg/m³ · 1 lb/in³ = 27.679,9 kg/m³</code>
<p>Las unidades anglosajonas salen de la libra (0,45359237 kg), el pie (0,3048 m), la pulgada (2,54 cm) y el galón de EE. UU. (3,785411784 litros).</p>
<h2>Ejemplo</h2>
<p>El agua tiene una densidad de 1.000 kg/m³, que son <strong>1 g/cm³</strong>, 62,43 lb/ft³ o 8,345 lb/gal. El acero, de unos 7.850 kg/m³, tiene 7,85 g/cm³ y 490 lb/ft³.</p>
""",
        "faq": [
            ("¿Cómo paso de kg/m³ a g/cm³?", "Divide entre 1.000: 2.700 kg/m³ (aluminio) son 2,7 g/cm³."),
            ("¿Es lo mismo g/cm³ que g/mL?", "Sí: un mililitro es exactamente un centímetro cúbico."),
            ("¿Qué densidad tiene el aire?", "Unos 1,2 kg/m³ a nivel del mar y 20 °C, es decir, 0,0012 g/cm³."),
        ],
        "relacionadas": ["densidad-masa-volumen", "litros-a-kilos", "metros-cubicos-litros", "grados-brix-densidad"],
    },
    {
        "slug": "awg-a-mm2",
        "titulo": "Conversor de calibre AWG a mm² y diámetro",
        "titulo_seo": "Calibre AWG a milímetros cuadrados (mm²) y diámetro, y mm² a AWG",
        "categoria": "conversores",
        "descripcion": "Pasa el calibre AWG de un cable a sección en mm² y diámetro en mm, o una sección en mm² al calibre AWG equivalente, con la resistencia del cobre.",
        "palabras": ["awg a mm2", "mm2 a awg", "calibre awg", "tabla awg", "calibre de cable", "awg 12 a mm2", "seccion cable awg"],
        "intro": "Elige el calibre AWG para ver su sección en milímetros cuadrados, o escribe la sección en mm² para saber qué AWG le corresponde.",
        "campos": [
            {"id": "modo", "etiqueta": "Dato que tengo", "tipo": "opciones", "valor": "awg", "opciones": [("awg", "El calibre AWG"), ("mm", "La sección en mm²")]},
            {"id": "n", "etiqueta": "Calibre AWG", "tipo": "opciones", "valor": 12, "opciones": [(-3, "4/0 (0000)"), (-2, "3/0 (000)"), (-1, "2/0 (00)"), (0, "1/0 (0)")] + [(i, str(i)) for i in range(1, 41)], "segun": {"modo": {"awg": "Calibre AWG", "mm": None}}},
            {"id": "s", "etiqueta": "Sección del cable", "valor": 2.5, "min": 0, "paso": "any", "unidad": "mm²", "segun": {"modo": {"awg": None, "mm": "Sección del cable"}}},
        ],
        "calculo": r"""
var dia = function (n) { return 0.127 * Math.pow(92, (36 - n) / 39); };
var area = function (n) { var d = dia(n); return Math.PI / 4 * d * d; };
var nom = function (n) { return n <= 0 ? (1 - n) + "/0" : String(n); };
var f = function (y, d) { return y.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var metr = [0.5, 0.75, 1, 1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240];
var n;
if (v.modo === "mm") {
  var s = Number(v.s);
  if (!(s > 0)) return "Escribe la sección en mm².";
  var exacto = 36 - 39 * Math.log(Math.sqrt(4 * s / Math.PI) / 0.127) / Math.log(92);
  if (exacto < -3.5 || exacto > 40.5) return "Esa sección queda fuera de la tabla AWG (de 4/0 a 40).";
  n = Math.min(40, Math.max(-3, Math.floor(exacto + 1e-9)));
  var r = [["Calibre AWG igual o más grueso", "AWG " + nom(n), "texto"], ["Sección de ese AWG", f(area(n), 3) + " mm²", "texto"], ["Diámetro de ese AWG", f(dia(n), 3) + " mm", "texto"], ["Calibre AWG exacto (con decimales)", f(exacto, 2), "texto"]];
  return r;
}
n = Number(v.n);
var a = area(n), mc = null;
for (var i = 0; i < metr.length; i++) if (metr[i] >= a * 0.97) { mc = metr[i]; break; }
return [
  ["Sección", f(a, 3) + " mm²", "texto"],
  ["Diámetro del conductor", f(dia(n), 3) + " mm", "texto"],
  ["Resistencia en cobre a 20 °C", f(17.241 / a, 3) + " Ω/km", "texto"],
  ["Sección métrica comercial igual o mayor", mc ? mc.toLocaleString("es-ES") + " mm²" : "Mayor de 240 mm²", "texto"],
];
""",
        "explicacion": """
<h2>Cómo funciona el calibre AWG</h2>
<p>El AWG (<em>American Wire Gauge</em>) es el sistema de calibres de cable de EE. UU. y de muchos aparatos importados. Cuanto <strong>más alto</strong> es el número, <strong>más fino</strong> es el cable. El calibre 36 mide 0,127 mm de diámetro y el 4/0 (0000), 0,46 pulgadas (11,68 mm); entre los dos hay 39 pasos con la misma proporción:</p>
<code class="formula">diámetro (mm) = 0,127 × 92^((36 − AWG) / 39) · sección (mm²) = π / 4 × diámetro²</code>
<p>Cada 3 calibres menos, la sección se duplica más o menos, y cada 6, el diámetro. Para los calibres 1/0, 2/0, 3/0 y 4/0 se usan los números 0, −1, −2 y −3 en la fórmula.</p>
<p>Al pasar de mm² a AWG damos el calibre de sección igual o mayor, para que el cable no se quede corto. La resistencia es la del cobre recocido a 20 °C (0,017241 Ω·mm²/m).</p>
<h2>Ejemplo</h2>
<p>El AWG 12 mide 0,127 × 92^(24/39) = <strong>2,053 mm</strong> de diámetro y tiene <strong>3,31 mm²</strong> de sección. Un cable de 2,5 mm², el habitual de los enchufes en España, queda entre el AWG 14 (2,08 mm²) y el 13 (2,63 mm²).</p>
""",
        "faq": [
            ("¿Cuántos mm² es un cable AWG 10?", "5,26 mm², con 2,59 mm de diámetro. El más parecido en medidas métricas es el de 6 mm²."),
            ("¿A qué AWG equivale un cable de 1,5 mm²?", "Está entre el AWG 16 (1,31 mm²) y el AWG 15 (1,65 mm²). Si necesitas aguantar la misma corriente, elige el 15 o el 14."),
            ("¿Sirve para saber qué cable poner en una instalación?", "Solo para convertir medidas. La sección que exige una instalación en España se calcula con el Reglamento Electrotécnico de Baja Tensión; para eso usa la calculadora de sección de cable."),
        ],
        "relacionadas": ["seccion-cable-electrico", "vatios-a-amperios", "ley-de-ohm", "pulgadas-a-milimetros"],
    },
    {
        "slug": "anos-luz-a-km",
        "titulo": "Conversor de años luz a kilómetros, UA y pársecs",
        "titulo_seo": "Años luz a kilómetros, unidades astronómicas y pársecs (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte distancias astronómicas entre años luz, kilómetros, unidades astronómicas (UA) y pársecs, y calcula cuánto tarda la luz en recorrerlas.",
        "palabras": ["años luz a km", "cuantos km es un año luz", "parsec a años luz", "unidad astronomica a km", "distancias astronomicas", "año luz"],
        "intro": "Escribe la distancia y elige su unidad. Te la damos en las demás y te decimos cuánto tarda la luz en recorrerla.",
        "campos": [
            {"id": "x", "etiqueta": "Distancia", "valor": 4.24, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "al", "opciones": [("al", "Años luz"), ("pc", "Pársecs"), ("ua", "Unidades astronómicas (UA)"), ("km", "Kilómetros"), ("mkm", "Millones de kilómetros")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x > 0)) return "Escribe una distancia mayor que 0.";
var AL = 9460730472580.8, UA = 149597870.7, PC = UA * 648000 / Math.PI, C = 299792.458;
var km = x * { al: AL, pc: PC, ua: UA, km: 1, mkm: 1e6 }[v.u];
var f = function (y) {
  if (y !== 0 && (y >= 1e15 || y < 1e-4)) return y.toExponential(4).replace(".", ",").replace("e+", " × 10^").replace("e-", " × 10^-");
  return y.toLocaleString("es-ES", { maximumSignificantDigits: 6 });
};
var s = km / C, t;
if (s < 60) t = f(s) + " segundos";
else if (s < 3600) t = f(s / 60) + " minutos";
else if (s < 86400) t = f(s / 3600) + " horas";
else if (s < 86400 * 365.25) t = f(s / 86400) + " días";
else t = f(s / (86400 * 365.25)) + " años";
return [
  ["En kilómetros", f(km) + " km", "texto"],
  ["En años luz", f(km / AL) + " al", "texto"],
  ["En pársecs", f(km / PC) + " pc", "texto"],
  ["En unidades astronómicas", f(km / UA) + " UA", "texto"],
  ["Tiempo que tarda la luz", t, "texto"],
];
""",
        "explicacion": """
<h2>Las unidades</h2>
<ul>
<li><strong>Unidad astronómica (UA)</strong>: más o menos la distancia media de la Tierra al Sol. La Unión Astronómica Internacional la fijó en 2012 en exactamente 149.597.870,7 km.</li>
<li><strong>Año luz (al)</strong>: lo que recorre la luz en un año juliano (365,25 días) a 299.792,458 km/s: 9.460.730.472.580,8 km, unos 9,46 billones de kilómetros.</li>
<li><strong>Pársec (pc)</strong>: la distancia desde la que una UA se ve con un ángulo de un segundo de arco. Son 648.000 / π UA, unos 3,26 años luz o 30,9 billones de km.</li>
</ul>
<code class="formula">1 pc = 206.264,8 UA = 3,2616 al · 1 al = 63.241,1 UA · tiempo de la luz = km / 299.792,458 segundos</code>
<h2>Ejemplo</h2>
<p>Próxima Centauri, la estrella más cercana al Sol, está a unos 4,24 años luz: 4,24 × 9,4607 billones = <strong>40,1 billones de km</strong>, que son 1,3 pársecs o 268.000 UA. El Sol está a 1 UA: su luz tarda unos 8 minutos y 19 segundos en llegar.</p>
""",
        "faq": [
            ("¿Cuántos kilómetros tiene un año luz?", "9.460.730.472.580,8 km, es decir, unos 9,46 billones de kilómetros."),
            ("¿Es mayor un pársec o un año luz?", "El pársec: un pársec son unos 3,26 años luz."),
            ("¿El año luz es una unidad de tiempo?", "No, de distancia: es lo que recorre la luz en un año."),
        ],
        "relacionadas": ["km-millas", "millas-nauticas-km", "distancia-entre-coordenadas", "frecuencia-longitud-onda"],
    },
    {
        "slug": "ph-concentracion",
        "titulo": "Calculadora de pH, pOH y concentración de iones",
        "titulo_seo": "Calcular el pH a partir de la concentración de H⁺ (y pOH y OH⁻)",
        "categoria": "conversores",
        "descripcion": "Calcula el pH, el pOH y las concentraciones de H⁺ (H₃O⁺) y OH⁻ a partir de cualquiera de ellos, a 25 °C, y si la disolución es ácida o básica.",
        "palabras": ["calcular ph", "ph a partir de concentracion", "concentracion de h+", "poh", "ph y poh", "concentracion de oh", "formula del ph"],
        "intro": "Elige el dato que tienes y escríbelo. Las concentraciones van en moles por litro (por ejemplo, 0,001 o 1e-3).",
        "campos": [
            {"id": "u", "etiqueta": "Dato que tengo", "tipo": "opciones", "valor": "ph", "opciones": [("ph", "pH"), ("poh", "pOH"), ("h", "Concentración de H⁺ o H₃O⁺ (mol/L)"), ("oh", "Concentración de OH⁻ (mol/L)")]},
            {"id": "x", "etiqueta": "Valor", "valor": 3, "paso": "any"},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!isFinite(x)) return "Escribe un número.";
if ((v.u === "h" || v.u === "oh") && !(x > 0)) return "La concentración tiene que ser mayor que 0.";
var ph = v.u === "ph" ? x : v.u === "poh" ? 14 - x : v.u === "h" ? -Math.log10(x) : 14 + Math.log10(x);
var e = function (y) {
  var s = y.toExponential(3).split("e");
  return s[0].replace(".", ",") + " × 10^" + Number(s[1]) + " mol/L";
};
var r = [
  ["pH", ph.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }), "texto"],
  ["pOH", (14 - ph).toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }), "texto"],
  ["Concentración de H⁺", e(Math.pow(10, -ph)), "texto"],
  ["Concentración de OH⁻", e(Math.pow(10, ph - 14)), "texto"],
  ["La disolución es", Math.abs(ph - 7) < 0.005 ? "Neutra" : ph < 7 ? "Ácida" : "Básica (alcalina)", "texto"],
];
if (ph < 0 || ph > 14) r.push(["Aviso", "Fuera de 0 a 14: solo es posible en disoluciones muy concentradas, donde estas fórmulas son aproximadas", "texto"]);
return r;
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p>El pH mide la acidez de una disolución a partir de la concentración de iones hidrógeno (H⁺, o más exactamente H₃O⁺), en moles por litro:</p>
<code class="formula">pH = −log₁₀ [H⁺] · pOH = −log₁₀ [OH⁻] · pH + pOH = 14 (a 25 °C) · [H⁺] = 10^(−pH)</code>
<p>La suma de 14 viene del producto iónico del agua, Kw = 10⁻¹⁴ a 25 °C. A otras temperaturas Kw cambia y el pH neutro deja de ser exactamente 7 (a 37 °C es de unos 6,8).</p>
<p>Por debajo de 7 la disolución es <strong>ácida</strong>, a 7 es <strong>neutra</strong> y por encima es <strong>básica</strong> o alcalina. Cada unidad de pH es 10 veces más (o menos) concentración de H⁺. En disoluciones muy concentradas se usaría la actividad en lugar de la concentración, así que el resultado es aproximado.</p>
<h2>Ejemplo</h2>
<p>Una disolución con [H⁺] = 0,001 mol/L (10⁻³) tiene un <strong>pH de 3</strong> y un pOH de 11, con [OH⁻] = 10⁻¹¹ mol/L: es ácida, como el vinagre o un refresco de cola.</p>
""",
        "faq": [
            ("¿Qué pH tiene una disolución con [OH⁻] = 0,01 mol/L?", "pOH = 2, así que el pH es 14 − 2 = 12: básica."),
            ("¿Cuántas veces más ácido es un pH 3 que un pH 5?", "100 veces: cada unidad de pH es un factor 10 en la concentración de H⁺."),
            ("¿Cómo calculo el pH de un ácido fuerte?", "Si se disocia del todo, [H⁺] es igual a la concentración del ácido (o el doble si suelta dos protones, como el sulfúrico en la primera aproximación). HCl 0,01 M tiene pH 2."),
        ],
        "relacionadas": ["dilucion-concentracion", "ppm-a-mg-l", "densidad-masa-volumen"],
    },
    {
        "slug": "talla-guantes",
        "titulo": "Calculadora de talla de guantes",
        "titulo_seo": "Qué talla de guantes uso: talla según el contorno de la mano (6, 7, 8, 9, 10…)",
        "categoria": "conversores",
        "descripcion": "Calcula tu talla de guantes (de la 4 a la 13, y S, M, L, XL orientativas) midiendo el contorno de la mano en centímetros o pulgadas.",
        "palabras": ["talla de guantes", "que talla de guantes uso", "medir mano guantes", "talla guantes trabajo", "guantes talla 8", "tabla tallas guantes"],
        "intro": "Mide el contorno de tu mano dominante con una cinta métrica, por los nudillos y sin contar el pulgar, y escríbelo.",
        "campos": [
            {"id": "x", "etiqueta": "Contorno de la mano", "valor": 20, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "cm", "opciones": [("cm", "Centímetros"), ("in", "Pulgadas")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x > 0)) return "Escribe el contorno de la mano.";
var pulg = v.u === "cm" ? x / 2.54 : x;
var t = Math.round(pulg);
if (t < 4 || t > 13) return "Ese contorno queda fuera de las tallas de guante habituales (de la 4, unos 10 cm, a la 13, unos 33 cm). Revisa la medida.";
var letras = { 4: "XXXS", 5: "XXS", 6: "XS", 7: "S", 8: "M", 9: "L", 10: "XL", 11: "XXL", 12: "3XL", 13: "4XL" };
var media = Math.round(pulg * 2) / 2;
var f = function (y) { return y.toLocaleString("es-ES", { maximumFractionDigits: 1 }); };
return [
  ["Talla de guante", String(t), "texto"],
  ["Equivalencia orientativa en letras", letras[t], "texto"],
  ["Contorno en pulgadas", f(pulg) + " in", "texto"],
  ["Si la marca tiene medias tallas", f(media), "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula la talla</h2>
<p>La talla de un guante es el <strong>contorno de la mano en pulgadas</strong>, medido alrededor de la palma a la altura de los nudillos y sin el pulgar. Es el sistema de la norma de guantes de protección UNE-EN ISO 21420 (antes EN 420), que recoge el Instituto Nacional de Seguridad y Salud en el Trabajo en sus notas técnicas NTP 747 y NTP 1177, y el que usan también muchas marcas de guantes de vestir y de deporte.</p>
<code class="formula">talla = contorno de la mano (cm) / 2,54, redondeado</code>
<p>La norma también tiene en cuenta el largo de la mano (de la muñeca a la punta del dedo corazón), y cada fabricante puede ajustar un poco su tabla. Las letras S, M, L… no están normalizadas: la equivalencia es la más habitual, pero conviene mirar la tabla de cada marca.</p>
<h2>Ejemplo</h2>
<p>Una mano de 20 cm de contorno son 20 / 2,54 = 7,9 pulgadas: <strong>talla 8</strong>, que suele corresponder a la M.</p>
""",
        "faq": [
            ("¿Cómo me mido la mano para los guantes?", "Rodea la palma con una cinta métrica a la altura de los nudillos, sin el pulgar y con la mano abierta y los dedos juntos. Mide la mano con la que escribes, que suele ser algo más grande."),
            ("¿Qué talla de guante es la M?", "Normalmente la 8 (unos 20 cm de contorno). La S suele ser la 7 y la L, la 9."),
            ("¿Y si estoy entre dos tallas?", "Para guantes de trabajo o de abrigo, mejor la mayor. Para guantes finos de látex o nitrilo, que deben quedar ajustados, la menor."),
        ],
        "relacionadas": ["talla-anillo", "talla-ropa", "talla-zapatos", "cm-pulgadas"],
    },
    {
        "slug": "gramos-a-moles",
        "titulo": "Conversor de gramos a moles",
        "titulo_seo": "Pasar de gramos a moles (y de moles a gramos) con la fórmula química",
        "categoria": "conversores",
        "descripcion": "Convierte gramos a moles y moles a gramos. Escribe la fórmula química (H2O, NaCl, CuSO4·5H2O…) y calculamos la masa molar y el número de moléculas.",
        "palabras": ["gramos a moles", "moles a gramos", "masa molar", "calcular moles", "numero de moleculas", "numero de avogadro", "como pasar de gramos a moles"],
        "intro": "Escribe la fórmula química (o la masa molar si ya la sabes), elige qué tienes y escribe la cantidad.",
        "campos": [
            {"id": "formula", "etiqueta": "Fórmula química", "tipo": "texto", "valor": "H2O", "ejemplo": "Por ejemplo: H2O, NaCl, C6H12O6, Ca(OH)2, CuSO4·5H2O"},
            {"id": "mm", "etiqueta": "Masa molar (opcional, si no pones fórmula)", "valor": 0, "min": 0, "paso": "any", "unidad": "g/mol"},
            {"id": "modo", "etiqueta": "Tengo", "tipo": "opciones", "valor": "g", "opciones": [("g", "Gramos y quiero moles"), ("mol", "Moles y quiero gramos")]},
            {"id": "x", "etiqueta": "Cantidad", "valor": 36, "min": 0, "paso": "any", "segun": {"modo": {"g": "Masa en gramos", "mol": "Número de moles"}}},
        ],
        "calculo": r"""
var P = {H:1.008,He:4.0026,Li:6.94,Be:9.0122,B:10.81,C:12.011,N:14.007,O:15.999,F:18.998,Ne:20.180,Na:22.990,Mg:24.305,Al:26.982,Si:28.085,P:30.974,S:32.06,Cl:35.45,Ar:39.948,K:39.098,Ca:40.078,Sc:44.956,Ti:47.867,V:50.942,Cr:51.996,Mn:54.938,Fe:55.845,Co:58.933,Ni:58.693,Cu:63.546,Zn:65.38,Ga:69.723,Ge:72.630,As:74.922,Se:78.971,Br:79.904,Kr:83.798,Rb:85.468,Sr:87.62,Y:88.906,Zr:91.224,Nb:92.906,Mo:95.95,Pd:106.42,Ag:107.87,Cd:112.41,Sn:118.71,Sb:121.76,Te:127.60,I:126.90,Xe:131.29,Cs:132.91,Ba:137.33,La:138.91,Ce:140.12,W:183.84,Pt:195.08,Au:196.97,Hg:200.59,Pb:207.2,Bi:208.98,U:238.03};
var NA = 6.02214076e23;
var f = function (y, d) { return y.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var e = function (y) { var s = y.toExponential(4).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
var masa = function (txt) {
  var total = 0, partes = txt.replace(/\s/g, "").split(/[·*.•]/);
  for (var k = 0; k < partes.length; k++) {
    var p = partes[k], i = 0, coef = 1, m = p.match(/^\d+/);
    if (m) { coef = Number(m[0]); i = m[0].length; }
    var pila = [0];
    while (i < p.length) {
      var ch = p[i];
      if (ch === "(" || ch === "[") { pila.push(0); i++; }
      else if (ch === ")" || ch === "]") {
        if (pila.length < 2) return null;
        i++; var n = ""; while (i < p.length && /\d/.test(p[i])) n += p[i++];
        var sub = pila.pop() * (n ? Number(n) : 1); pila[pila.length - 1] += sub;
      } else if (/[A-Z]/.test(ch)) {
        var el = ch; i++; if (i < p.length && /[a-z]/.test(p[i])) el += p[i++];
        if (!(el in P)) return "?" + el;
        var n2 = ""; while (i < p.length && /\d/.test(p[i])) n2 += p[i++];
        pila[pila.length - 1] += P[el] * (n2 ? Number(n2) : 1);
      } else return null;
    }
    if (pila.length !== 1) return null;
    total += coef * pila[0];
  }
  return total;
};
var mm = Number(v.mm), x = Number(v.x), txt = String(v.formula || "").trim();
if (txt) {
  var r = masa(txt);
  if (r === null) return "No entiendo la fórmula. Escribe los símbolos con mayúscula y minúscula (Na, Cl), los subíndices como números y los paréntesis cerrados: Ca(OH)2.";
  if (typeof r === "string") return "No conozco el elemento " + r.slice(1) + ". Escribe la masa molar a mano y deja la fórmula vacía.";
  mm = r;
}
if (!(mm > 0)) return "Escribe una fórmula química o la masa molar.";
if (!(x > 0)) return "Escribe una cantidad mayor que 0.";
var moles = v.modo === "g" ? x / mm : x, gramos = v.modo === "g" ? x : x * mm;
var res = [];
res.push(v.modo === "g" ? ["Moles", f(moles, 6) + " mol", "texto"] : ["Gramos", f(gramos, 4) + " g", "texto"]);
res.push(["Masa molar", f(mm, 3) + " g/mol", "texto"]);
res.push(["Número de moléculas (o unidades)", e(moles * NA), "texto"]);
res.push(["Milimoles", f(moles * 1000, 4) + " mmol", "texto"]);
return res;
""",
        "explicacion": """
<h2>Fórmula</h2>
<p>Un mol de cualquier sustancia pesa, en gramos, lo que su <strong>masa molar</strong>, que es la suma de las masas atómicas de los átomos de la fórmula. Para pasar de gramos a moles se divide por la masa molar, y para pasar de moles a gramos se multiplica:</p>
<code class="formula">moles = gramos / masa molar · gramos = moles × masa molar · moléculas = moles × 6,02214076 × 10²³</code>
<p>El número de Avogadro (6,02214076 × 10²³) tiene un valor exacto desde la revisión del Sistema Internacional de 2019. Las masas atómicas son los valores estándar abreviados de la IUPAC. La fórmula admite paréntesis, como en Ca(OH)₂, y agua de cristalización separada con un punto, como en CuSO₄·5H₂O.</p>
<h2>Ejemplo</h2>
<p>El agua (H₂O) tiene una masa molar de 2 × 1,008 + 15,999 = <strong>18,015 g/mol</strong>. En 36 g de agua hay 36 / 18,015 = <strong>1,998 mol</strong>, es decir, unos 1,2 × 10²⁴ moléculas.</p>
""",
        "faq": [
            ("¿Cuántos moles hay en 100 g de NaCl?", "La sal tiene una masa molar de 22,990 + 35,45 = 58,44 g/mol, así que 100 g son 100 / 58,44 = 1,711 mol."),
            ("¿Cuánto pesa un mol de glucosa (C6H12O6)?", "6 × 12,011 + 12 × 1,008 + 6 × 15,999 = 180,16 g."),
            ("¿Para un gas sirve igual?", "Sí, la relación entre gramos y moles es la misma. En un gas ideal, además, un mol ocupa unos 22,4 litros a 0 °C y 1 atmósfera."),
        ],
        "relacionadas": ["molaridad-disolucion", "dilucion-concentracion", "ph-concentracion", "notacion-cientifica"],
    },
    {
        "slug": "molaridad-disolucion",
        "titulo": "Calculadora de molaridad de una disolución",
        "titulo_seo": "Calcular la molaridad (mol/L): gramos de soluto, volumen y concentración",
        "categoria": "conversores",
        "descripcion": "Calcula la molaridad de una disolución a partir de los gramos de soluto, o cuántos gramos hay que pesar para preparar un volumen a una concentración dada.",
        "palabras": ["molaridad", "calcular molaridad", "mol/l", "concentracion molar", "preparar disolucion", "gramos de soluto", "formula de la molaridad"],
        "intro": "Elige qué quieres calcular y escribe los datos. Necesitas la masa molar del soluto (si no la sabes, mírala con el conversor de gramos a moles).",
        "campos": [
            {"id": "modo", "etiqueta": "Quiero calcular", "tipo": "opciones", "valor": "M", "opciones": [("M", "La molaridad (tengo los gramos)"), ("g", "Los gramos que hay que pesar"), ("V", "El volumen que hay que preparar")]},
            {"id": "mm", "etiqueta": "Masa molar del soluto", "valor": 58.44, "min": 0, "paso": "any", "unidad": "g/mol"},
            {"id": "g", "etiqueta": "Gramos de soluto", "valor": 5.844, "min": 0, "paso": "any", "unidad": "g", "segun": {"modo": {"M": "Gramos de soluto", "g": None, "V": "Gramos de soluto"}}},
            {"id": "vol", "etiqueta": "Volumen de disolución", "valor": 500, "min": 0, "paso": "any", "unidad": "mL", "segun": {"modo": {"M": "Volumen de disolución", "g": "Volumen de disolución", "V": None}}},
            {"id": "c", "etiqueta": "Molaridad deseada", "valor": 0.2, "min": 0, "paso": "any", "unidad": "mol/L", "segun": {"modo": {"M": None, "g": "Molaridad deseada", "V": "Molaridad deseada"}}},
        ],
        "calculo": r"""
var mm = Number(v.mm), g = Number(v.g), vol = Number(v.vol) / 1000, c = Number(v.c);
if (!(mm > 0)) return "Escribe la masa molar del soluto.";
var f = function (y, d) { return y.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var M, gr, L;
if (v.modo === "M") {
  if (!(g > 0) || !(vol > 0)) return "Escribe los gramos de soluto y el volumen.";
  M = g / mm / vol; gr = g; L = vol;
} else if (v.modo === "g") {
  if (!(c > 0) || !(vol > 0)) return "Escribe la molaridad y el volumen.";
  M = c; L = vol; gr = c * vol * mm;
} else {
  if (!(c > 0) || !(g > 0)) return "Escribe la molaridad y los gramos de soluto.";
  M = c; gr = g; L = g / mm / c;
}
var r = [];
if (v.modo === "M") r.push(["Molaridad", f(M, 4) + " mol/L (M)", "texto"]);
if (v.modo === "g") r.push(["Gramos que hay que pesar", f(gr, 4) + " g", "texto"]);
if (v.modo === "V") r.push(["Volumen de disolución", f(L * 1000, 2) + " mL", "texto"]);
r.push(["Moles de soluto", f(gr / mm, 6) + " mol", "texto"]);
r.push(["Concentración en masa", f(gr / L, 3) + " g/L", "texto"]);
r.push(["Milimolar", f(M * 1000, 3) + " mM", "texto"]);
return r;
""",
        "explicacion": """
<h2>Fórmula</h2>
<p>La <strong>molaridad</strong> (M) es el número de moles de soluto por cada litro de disolución (no de disolvente):</p>
<code class="formula">M = moles / litros = (gramos / masa molar) / litros · gramos = M × litros × masa molar</code>
<p>Para preparar una disolución se pesan los gramos de soluto, se disuelven en menos agua de la necesaria y luego se completa hasta el volumen final (en un matraz aforado, si se quiere precisión). La concentración en g/L es la misma información sin dividir por la masa molar.</p>
<h2>Ejemplo</h2>
<p>5,844 g de cloruro sódico (58,44 g/mol) son 0,1 mol. Disueltos hasta 500 mL (0,5 L) dan una disolución <strong>0,2 M</strong>, es decir, 11,69 g/L.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre molaridad y molalidad?", "La molaridad divide por los litros de disolución y la molalidad por los kilos de disolvente. En disoluciones acuosas diluidas dan casi lo mismo."),
            ("¿Cuántos gramos de NaOH necesito para 1 L de disolución 1 M?", "El NaOH tiene una masa molar de 40,00 g/mol, así que 40 g."),
            ("¿Cómo diluyo una disolución que ya tengo?", "Con C₁ × V₁ = C₂ × V₂. Para eso tienes la calculadora de dilución."),
        ],
        "relacionadas": ["gramos-a-moles", "dilucion-concentracion", "ph-concentracion", "ppm-a-mg-l"],
    },
    {
        "slug": "stone-a-kg",
        "titulo": "Conversor de stones a kilos",
        "titulo_seo": "Stones y libras a kilos (y kilos a stones): peso en el Reino Unido",
        "categoria": "conversores",
        "descripcion": "Convierte el peso en stones y libras (st lb), como se usa en el Reino Unido e Irlanda, a kilos, y de kilos a stones y libras.",
        "palabras": ["stone a kg", "stones a kilos", "kilos a stones", "cuanto es un stone", "st lb a kg", "peso reino unido", "stone libras"],
        "intro": "Elige el sentido de la conversión y escribe el peso.",
        "campos": [
            {"id": "modo", "etiqueta": "Convertir", "tipo": "opciones", "valor": "st", "opciones": [("st", "Stones y libras a kilos"), ("kg", "Kilos a stones y libras")]},
            {"id": "st", "etiqueta": "Stones", "valor": 11, "min": 0, "paso": "any", "unidad": "st", "segun": {"modo": {"st": "Stones", "kg": None}}},
            {"id": "lb", "etiqueta": "Libras", "valor": 4, "min": 0, "paso": "any", "unidad": "lb", "segun": {"modo": {"st": "Libras", "kg": None}}},
            {"id": "kg", "etiqueta": "Kilos", "valor": 70, "min": 0, "paso": "any", "unidad": "kg", "segun": {"modo": {"st": None, "kg": "Kilos"}}},
        ],
        "calculo": r"""
var LB = 0.45359237;
var f = function (y, d) { return y.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var libras;
if (v.modo === "st") {
  var st = Number(v.st) || 0, lb = Number(v.lb) || 0;
  if (st < 0 || lb < 0 || st + lb <= 0) return "Escribe los stones y las libras.";
  libras = st * 14 + lb;
} else {
  var kg = Number(v.kg);
  if (!(kg > 0)) return "Escribe los kilos.";
  libras = kg / LB;
}
var s = Math.floor(libras / 14 + 1e-9), resto = libras - s * 14;
var r = [];
if (v.modo === "st") r.push(["En kilos", f(libras * LB, 2) + " kg", "texto"]);
r.push(["En stones y libras", s + " st " + f(resto, 1) + " lb", "texto"]);
r.push(["En stones con decimales", f(libras / 14, 2) + " st", "texto"]);
r.push(["En libras", f(libras, 1) + " lb", "texto"]);
if (v.modo === "kg") r.push(["En kilos", f(libras * LB, 2) + " kg", "texto"]);
return r;
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>En el Reino Unido e Irlanda el peso de las personas se sigue diciendo en <strong>stones y libras</strong>: «I'm 11 stone 4» quiere decir 11 stones y 4 libras. Un stone son exactamente 14 libras, y la libra internacional vale exactamente 0,45359237 kg:</p>
<code class="formula">1 st = 14 lb = 6,35029318 kg · kilos = (stones × 14 + libras) × 0,45359237</code>
<h2>Ejemplo</h2>
<p>11 st 4 lb son 11 × 14 + 4 = 158 libras, y 158 × 0,45359237 = <strong>71,67 kg</strong>. Al revés, 70 kg son 154,3 libras: 11 stones y 0,3 libras.</p>
""",
        "faq": [
            ("¿Cuántos kilos es un stone?", "6,35 kg (exactamente 6,35029318 kg)."),
            ("¿Se usa el stone en Estados Unidos?", "No. En EE. UU. el peso corporal se da solo en libras: 158 lb en lugar de 11 st 4 lb."),
            ("¿Cuántos stones son 100 kg?", "100 kg son 220,5 libras: 15 stones y 10,5 libras."),
        ],
        "relacionadas": ["kg-libras", "onzas-gramos", "imc", "peso-ideal"],
    },
    {
        "slug": "mmhg-a-kpa",
        "titulo": "Conversor de mmHg a kPa, cmH₂O, mbar y torr",
        "titulo_seo": "Convertir mmHg a kPa, cmH₂O, mbar, torr e inHg (presión arterial y de gases)",
        "categoria": "conversores",
        "descripcion": "Convierte presiones entre milímetros de mercurio (mmHg), kPa, centímetros de agua (cmH₂O), mbar, hPa, torr y pulgadas de mercurio, como la tensión arterial.",
        "palabras": ["mmhg a kpa", "kpa a mmhg", "cmh2o a mmhg", "mbar a mmhg", "torr a mmhg", "presion arterial kpa", "pulgadas de mercurio"],
        "intro": "Escribe la presión y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Presión", "valor": 120, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "mmhg", "opciones": [("mmhg", "mmHg (milímetros de mercurio)"), ("kpa", "kPa (kilopascales)"), ("cmh2o", "cmH₂O (centímetros de agua)"), ("mbar", "mbar o hPa"), ("torr", "Torr"), ("inhg", "inHg (pulgadas de mercurio)"), ("pa", "Pa (pascales)")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!isFinite(x)) return "Escribe una presión.";
var U = { mmhg: 133.322387415, kpa: 1000, cmh2o: 98.0665, mbar: 100, torr: 101325 / 760, inhg: 3386.389, pa: 1 };
var pa = x * U[v.u];
var f = function (y) { return y.toLocaleString("es-ES", { maximumSignificantDigits: 6 }); };
var nombres = [["mmhg", "En mmHg", " mmHg"], ["kpa", "En kPa", " kPa"], ["cmh2o", "En cmH₂O", " cmH₂O"], ["mbar", "En mbar o hPa", " mbar"], ["torr", "En torr", " Torr"], ["inhg", "En pulgadas de mercurio", " inHg"], ["pa", "En pascales", " Pa"]];
var r = [];
for (var i = 0; i < nombres.length; i++) if (nombres[i][0] !== v.u) r.push([nombres[i][1], f(pa / U[nombres[i][0]]) + nombres[i][2], "texto"]);
r.push(["En atmósferas", f(pa / 101325) + " atm", "texto"]);
return r;
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>El <strong>milímetro de mercurio</strong> (mmHg) es la unidad de la tensión arterial; el <strong>centímetro de agua</strong> (cmH₂O), la de los respiradores y las máquinas de CPAP; el <strong>milibar</strong> o hectopascal, la de la presión atmosférica en los mapas del tiempo, y el <strong>kPa</strong> es la unidad del Sistema Internacional que se usa en muchos países para todo lo anterior.</p>
<code class="formula">1 mmHg = 133,322 Pa · 1 Torr = 101.325 / 760 Pa = 133,322 Pa · 1 cmH₂O = 98,0665 Pa · 1 mbar = 1 hPa = 100 Pa · 1 inHg = 3.386,39 Pa</code>
<p>El torr y el mmHg son casi iguales: se diferencian en menos de una parte por millón. 1 kPa son 7,50 mmHg y 1 mmHg son 1,36 cmH₂O.</p>
<h2>Ejemplo</h2>
<p>Una tensión de 120/80 mmHg es <strong>16,0/10,7 kPa</strong>. La presión atmosférica normal, 1.013,25 hPa, son 760 mmHg o 29,92 pulgadas de mercurio.</p>
""",
        "faq": [
            ("¿Cuántos kPa son 120 mmHg?", "16 kPa (120 × 0,1333 = 15,999 kPa)."),
            ("¿Cuántos mmHg es un cmH₂O?", "0,7356 mmHg. Al revés, 1 mmHg son 1,3595 cmH₂O."),
            ("¿Es lo mismo mmHg que torr?", "En la práctica sí: 1 mmHg son 1,00000014 torr."),
        ],
        "relacionadas": ["pascales-atmosferas", "bar-psi", "newton-a-kilogramos", "punto-de-rocio"],
    },
    {
        "slug": "electronvoltios-a-julios",
        "titulo": "Conversor de electronvoltios a julios",
        "titulo_seo": "Electronvoltios (eV, keV, MeV) a julios y kJ/mol (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte energía entre electronvoltios (eV, keV, MeV, GeV), julios y kJ/mol o kcal/mol, y calcula la longitud de onda de un fotón con esa energía.",
        "palabras": ["electronvoltios a julios", "ev a julios", "julios a ev", "mev a julios", "ev a kj/mol", "electronvoltio", "energia del foton"],
        "intro": "Escribe la energía y elige su unidad. Puedes usar notación científica, como 1.6e-19.",
        "campos": [
            {"id": "x", "etiqueta": "Energía", "valor": 1, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "ev", "opciones": [("ev", "Electronvoltios (eV)"), ("kev", "keV"), ("mev", "MeV"), ("gev", "GeV"), ("j", "Julios (J)"), ("kjmol", "kJ/mol"), ("kcalmol", "kcal/mol")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x > 0)) return "Escribe una energía mayor que 0.";
var E = 1.602176634e-19, NA = 6.02214076e23, H = 6.62607015e-34, C = 299792458;
var ev = { ev: x, kev: x * 1e3, mev: x * 1e6, gev: x * 1e9, j: x / E, kjmol: x * 1000 / (E * NA), kcalmol: x * 4184 / (E * NA) }[v.u];
var f = function (y) {
  if (y !== 0 && (y >= 1e9 || y < 1e-3)) { var s = y.toExponential(5).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); }
  return y.toLocaleString("es-ES", { maximumSignificantDigits: 6 });
};
var lam = H * C / (ev * E) * 1e9;
var r = [
  ["En julios", f(ev * E) + " J", "texto"],
  ["En electronvoltios", f(ev) + " eV", "texto"],
  ["En MeV", f(ev / 1e6) + " MeV", "texto"],
  ["Por mol", f(ev * E * NA / 1000) + " kJ/mol (" + f(ev * E * NA / 4184) + " kcal/mol)", "texto"],
  ["Longitud de onda de un fotón con esa energía", f(lam) + " nm", "texto"],
];
return r;
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p>Un <strong>electronvoltio</strong> es la energía que gana un electrón al atravesar una diferencia de potencial de 1 voltio. Como la carga del electrón tiene un valor exacto desde 2019, la equivalencia también lo es:</p>
<code class="formula">1 eV = 1,602176634 × 10⁻¹⁹ J · 1 eV por partícula = 96,485 kJ/mol = 23,061 kcal/mol · λ (nm) = 1.239,84 / E (eV)</code>
<p>El paso a kJ/mol multiplica por el número de Avogadro: sirve para comparar energías de enlace o de ionización con las tablas de química. La longitud de onda es la de un fotón con esa energía (E = h·c / λ).</p>
<h2>Ejemplo</h2>
<p>1 eV son 1,602 × 10⁻¹⁹ J, 96,49 kJ/mol y un fotón infrarrojo de 1.240 nm. Un fotón de luz verde de 550 nm tiene 1.239,84 / 550 = <strong>2,25 eV</strong>.</p>
""",
        "faq": [
            ("¿Cuántos julios es un MeV?", "1,602 × 10⁻¹³ J."),
            ("¿Cuántos eV tiene un julio?", "6,242 × 10¹⁸ eV."),
            ("¿Qué energía tienen los rayos X?", "Del orden de los keV: unos 0,1 a 100 keV, con longitudes de onda de 12 a 0,012 nm."),
        ],
        "relacionadas": ["julios-a-calorias-kwh", "frecuencia-longitud-onda", "energia-cinetica-potencial", "notacion-cientifica"],
    },
    {
        "slug": "gauss-a-tesla",
        "titulo": "Conversor de gauss a tesla",
        "titulo_seo": "Gauss a tesla, militesla y microtesla (y al revés): campo magnético",
        "categoria": "conversores",
        "descripcion": "Convierte la intensidad de un campo magnético entre gauss, miligauss, tesla, militesla, microtesla y nanotesla, con ejemplos para compararla.",
        "palabras": ["gauss a tesla", "tesla a gauss", "militesla", "microtesla a miligauss", "campo magnetico unidades", "fuerza de un iman", "gauss"],
        "intro": "Escribe la intensidad del campo magnético y elige su unidad.",
        "campos": [
            {"id": "x", "etiqueta": "Campo magnético", "valor": 1, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "g", "opciones": [("g", "Gauss (G)"), ("mg", "Miligauss (mG)"), ("t", "Tesla (T)"), ("mt", "Militesla (mT)"), ("ut", "Microtesla (µT)"), ("nt", "Nanotesla (nT)")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x >= 0)) return "Escribe un valor de 0 o más.";
var U = { g: 1e-4, mg: 1e-7, t: 1, mt: 1e-3, ut: 1e-6, nt: 1e-9 };
var t = x * U[v.u];
var f = function (y) {
  if (y !== 0 && (y >= 1e9 || y < 1e-4)) { var s = y.toExponential(4).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); }
  return y.toLocaleString("es-ES", { maximumSignificantDigits: 6 });
};
var cmp;
if (t < 1e-6) cmp = "Más débil que el campo magnético de la Tierra";
else if (t < 1e-4) cmp = "Del orden del campo magnético de la Tierra (25 a 65 µT)";
else if (t < 1e-2) cmp = "Como un imán de nevera (unos 5 mT)";
else if (t < 0.5) cmp = "Como un imán de neodimio pequeño (de 0,1 a 0,5 T en la superficie)";
else if (t < 4) cmp = "Como una resonancia magnética de hospital (1,5 o 3 T)";
else cmp = "Campo muy intenso, propio de imanes de laboratorio";
var nom = [["g", "En gauss", " G"], ["mg", "En miligauss", " mG"], ["t", "En tesla", " T"], ["mt", "En militesla", " mT"], ["ut", "En microtesla", " µT"], ["nt", "En nanotesla", " nT"]];
var r = [];
for (var i = 0; i < nom.length; i++) if (nom[i][0] !== v.u) r.push([nom[i][1], f(t / U[nom[i][0]]) + nom[i][2], "texto"]);
r.push(["Para hacerte una idea", cmp, "texto"]);
return r;
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>El <strong>tesla</strong> (T) es la unidad de densidad de flujo magnético del Sistema Internacional, y el <strong>gauss</strong> (G), la del antiguo sistema cegesimal, que se sigue usando en imanes, sondas y medidores de campos electromagnéticos (en miligauss):</p>
<code class="formula">1 T = 10.000 G · 1 G = 0,1 mT = 100 µT · 1 µT = 10 mG</code>
<h2>Valores de referencia</h2>
<ul>
<li>Campo magnético de la Tierra: de 25 a 65 µT (0,25 a 0,65 G), según el lugar.</li>
<li>Imán de nevera: unos 5 mT (50 G).</li>
<li>Imán de neodimio: de 0,1 a 0,5 T en la superficie, según el tamaño.</li>
<li>Resonancia magnética: 1,5 o 3 T.</li>
</ul>
<h2>Ejemplo</h2>
<p>Un imán de 1 G son 0,0001 T, es decir, <strong>0,1 mT o 100 µT</strong>: unas dos veces el campo de la Tierra en España.</p>
""",
        "faq": [
            ("¿Cuántos gauss es un tesla?", "10.000 gauss."),
            ("¿Cuántos miligauss son un microtesla?", "10 mG. Los medidores de campos electromagnéticos de casa suelen dar el resultado en mG o en µT."),
            ("¿Es lo mismo gauss que oersted?", "No exactamente: el oersted mide la intensidad del campo (H) y el gauss la densidad de flujo (B). En el vacío y en el aire, 1 Oe produce 1 G, por eso a veces se confunden."),
        ],
        "relacionadas": ["frecuencia-longitud-onda", "ley-de-ohm", "notacion-cientifica", "electronvoltios-a-julios"],
    },
    {
        "slug": "talla-casco",
        "titulo": "Calculadora de talla de casco de moto o bici",
        "titulo_seo": "Qué talla de casco necesito: talla según el contorno de la cabeza (moto y bici)",
        "categoria": "conversores",
        "descripcion": "Calcula la talla de casco de moto o de bicicleta (XS, S, M, L, XL…) a partir del contorno de la cabeza en centímetros o pulgadas.",
        "palabras": ["talla casco", "talla casco moto", "talla casco bici", "medir cabeza casco", "tabla tallas cascos", "que talla de casco necesito"],
        "intro": "Mide el contorno de la cabeza con una cinta métrica, justo por encima de las cejas y las orejas, por la parte más ancha de la nuca, y escríbelo.",
        "campos": [
            {"id": "x", "etiqueta": "Contorno de la cabeza", "valor": 57, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "cm", "opciones": [("cm", "Centímetros"), ("in", "Pulgadas")]},
            {"id": "tipo", "etiqueta": "Tipo de casco", "tipo": "opciones", "valor": "moto", "opciones": [("moto", "Moto"), ("bici", "Bicicleta")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x > 0)) return "Escribe el contorno de la cabeza.";
var cm = v.u === "cm" ? x : x * 2.54;
if (cm < 45 || cm > 68) return "Ese contorno queda fuera de las tallas de casco de adulto (de unos 48 a 66 cm). Revisa la medida.";
var c = Math.round(cm), talla, rango, aviso = "";
if (v.tipo === "moto") {
  var T = [[48, 50, "3XS"], [51, 52, "XXS"], [53, 54, "XS"], [55, 56, "S"], [57, 58, "M"], [59, 60, "L"], [61, 62, "XL"], [63, 64, "XXL"], [65, 66, "3XL"]];
  for (var i = 0; i < T.length; i++) if (c <= T[i][1]) { talla = T[i][2]; rango = T[i][0] + " a " + T[i][1] + " cm"; break; }
  if (!talla) { talla = "3XL o mayor"; rango = "65 cm o más"; }
  if (c < 48) { talla = "3XS o casco infantil"; rango = "menos de 48 cm"; }
  if (c % 2 === 0 && c >= 50 && c <= 64) aviso = "Estás en el límite superior de la talla: pruébate también la siguiente";
} else {
  if (cm < 51) { talla = "XS o casco juvenil"; rango = "menos de 51 cm"; }
  else if (cm < 55) { talla = "S"; rango = "51 a 55 cm"; }
  else if (cm < 59) { talla = "M"; rango = "55 a 59 cm"; }
  else if (cm < 62) { talla = "L"; rango = "59 a 62 cm"; }
  else { talla = "XL"; rango = "62 cm o más"; }
  if ([55, 59, 62].some(function (b) { return Math.abs(cm - b) <= 1; })) aviso = "Estás cerca del límite entre dos tallas: el casco de bici se ajusta con la rueda trasera, pero pruébate las dos";
}
var r = [
  ["Talla de casco", talla, "texto"],
  ["Contorno de esa talla (orientativo)", rango, "texto"],
  ["Tu contorno", cm.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " cm (" + (cm / 2.54).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " in)", "texto"],
  ["Talla numérica (muchas marcas la usan)", String(c), "texto"],
];
if (aviso) r.push(["Consejo", aviso, "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se elige la talla</h2>
<p>La talla de un casco depende del <strong>contorno de la cabeza</strong>, medido con una cinta métrica justo por encima de las cejas y de las orejas y por la parte más saliente de la nuca. En los cascos de moto la talla numérica es directamente ese contorno en centímetros (talla 57 = 57 cm), y las letras van de 2 en 2 cm. Esta es la tabla más habitual:</p>
<table><tr><th>Talla</th><th>Moto (cm)</th><th>Bici (cm, orientativo)</th></tr>
<tr><td>XS</td><td>53-54</td><td>menos de 51</td></tr>
<tr><td>S</td><td>55-56</td><td>51-55</td></tr>
<tr><td>M</td><td>57-58</td><td>55-59</td></tr>
<tr><td>L</td><td>59-60</td><td>59-62</td></tr>
<tr><td>XL</td><td>61-62</td><td>62 o más</td></tr>
<tr><td>XXL</td><td>63-64</td><td>-</td></tr></table>
<p>Cada marca tiene su propia tabla y su forma de horma, así que el resultado es orientativo: compara con la tabla del fabricante y pruébatelo. Un casco de moto bien ajustado no se mueve al girar la cabeza con la correa abrochada y no deja dedos entre la frente y el acolchado. Si está flojo, en un golpe protege menos.</p>
<h2>Ejemplo</h2>
<p>Una cabeza de 57 cm es la <strong>talla M</strong> de casco de moto (57-58 cm) y también la M de casco de bici (55-59 cm).</p>
""",
        "faq": [
            ("¿Qué talla de casco es la 58?", "La M en la mayoría de marcas de moto (57-58 cm). Si estás en 58,5, prueba también la L."),
            ("¿Y si estoy entre dos tallas?", "En moto, el casco se ajusta un poco al usarse porque el acolchado cede: suele convenir la talla menor si no aprieta de forma dolorosa. En bici, la rueda de ajuste trasera permite usar cualquiera de las dos."),
            ("¿Cómo me mido la cabeza solo?", "Con una cinta métrica de costura delante de un espejo, sin apretar. Si no tienes cinta, usa una cuerda y mídela después con una regla."),
        ],
        "relacionadas": ["talla-guantes", "talla-bicicleta", "talla-ropa", "cm-pulgadas"],
    },
    {
        "slug": "hex-a-rgb",
        "titulo": "Conversor de colores HEX, RGB, HSL y CMYK",
        "titulo_seo": "Convertir colores de HEX a RGB, HSL y CMYK (y de RGB a HEX)",
        "categoria": "conversores",
        "descripcion": "Convierte un color entre código hexadecimal (#1E90FF), RGB, HSL y CMYK. Escribe el color en cualquiera de esos formatos.",
        "palabras": ["hex a rgb", "rgb a hex", "codigo de color", "convertir color", "rgb a cmyk", "hex a hsl", "codigo hexadecimal color"],
        "intro": "Escribe el color como código hexadecimal (#1E90FF o 1E90FF), como RGB (30, 144, 255) o como HSL (hsl(210, 100%, 56%)).",
        "campos": [
            {"id": "c", "etiqueta": "Color", "tipo": "texto", "valor": "#1E90FF", "ejemplo": "Por ejemplo: #1E90FF, 30, 144, 255 o hsl(210, 100%, 56%)"},
        ],
        "calculo": r"""
var s = String(v.c || "").trim().toLowerCase(), r, g, b;
var n = function (y) { return Math.round(y); };
if (/^hsl/.test(s)) {
  var p = s.replace(/[^\d.,\s]/g, " ").split(/[\s,]+/).filter(Boolean).map(Number);
  if (p.length < 3 || p.some(isNaN)) return "Escribe el HSL así: hsl(210, 100%, 56%).";
  var h = ((p[0] % 360) + 360) % 360 / 360, sa = p[1] / 100, l = p[2] / 100;
  if (sa < 0 || sa > 1 || l < 0 || l > 1) return "La saturación y la luminosidad van de 0 % a 100 %.";
  var q = l < 0.5 ? l * (1 + sa) : l + sa - l * sa, pp = 2 * l - q;
  var hue = function (t) { if (t < 0) t += 1; if (t > 1) t -= 1; if (t < 1 / 6) return pp + (q - pp) * 6 * t; if (t < 1 / 2) return q; if (t < 2 / 3) return pp + (q - pp) * (2 / 3 - t) * 6; return pp; };
  r = n(hue(h + 1 / 3) * 255); g = n(hue(h) * 255); b = n(hue(h - 1 / 3) * 255);
} else if (/^#?[0-9a-f]{3}$|^#?[0-9a-f]{6}$/.test(s)) {
  var hx = s.replace("#", "");
  if (hx.length === 3) hx = hx[0] + hx[0] + hx[1] + hx[1] + hx[2] + hx[2];
  r = parseInt(hx.slice(0, 2), 16); g = parseInt(hx.slice(2, 4), 16); b = parseInt(hx.slice(4, 6), 16);
} else {
  var q2 = s.replace(/^rgba?/, "").replace(/[()]/g, "").split(/[\s,;]+/).filter(Boolean).map(Number);
  if (q2.length < 3 || q2.slice(0, 3).some(function (y) { return isNaN(y) || y < 0 || y > 255; })) return "No reconozco el color. Escribe un código como #1E90FF o tres números de 0 a 255 como 30, 144, 255.";
  r = n(q2[0]); g = n(q2[1]); b = n(q2[2]);
}
var hex = "#" + [r, g, b].map(function (y) { return ("0" + y.toString(16)).slice(-2); }).join("").toUpperCase();
var R = r / 255, G = g / 255, B = b / 255, mx = Math.max(R, G, B), mn = Math.min(R, G, B), L = (mx + mn) / 2, H = 0, S = 0, d = mx - mn;
if (d > 0) {
  S = d / (1 - Math.abs(2 * L - 1));
  if (mx === R) H = 60 * (((G - B) / d) % 6); else if (mx === G) H = 60 * ((B - R) / d + 2); else H = 60 * ((R - G) / d + 4);
  if (H < 0) H += 360;
}
var K = 1 - mx, C = 0, M = 0, Y = 0;
if (K < 1) { C = (1 - R - K) / (1 - K); M = (1 - G - K) / (1 - K); Y = (1 - B - K) / (1 - K); }
var pc = function (y) { return n(y * 100) + " %"; };
var lum = function (y) { return y <= 0.03928 ? y / 12.92 : Math.pow((y + 0.055) / 1.055, 2.4); };
var Lr = 0.2126 * lum(R) + 0.7152 * lum(G) + 0.0722 * lum(B);
return [
  ["HEX", hex, "texto"],
  ["RGB", "rgb(" + r + ", " + g + ", " + b + ")", "texto"],
  ["HSL", "hsl(" + n(H) + ", " + n(S * 100) + "%, " + n(L * 100) + "%)", "texto"],
  ["CMYK (aproximado)", "C " + pc(C) + " · M " + pc(M) + " · Y " + pc(Y) + " · K " + pc(K), "texto"],
  ["Texto que se lee mejor encima", Lr > 0.179 ? "Negro" : "Blanco", "texto"],
];
""",
        "explicacion": """
<h2>Los formatos</h2>
<ul>
<li><strong>RGB</strong>: cantidad de rojo, verde y azul, de 0 a 255 cada uno. Es como se forman los colores en una pantalla.</li>
<li><strong>HEX</strong>: los mismos tres números escritos en hexadecimal (00 a FF) y pegados: rgb(30, 144, 255) es #1E90FF. Es el formato de CSS y de la mayoría de programas de diseño.</li>
<li><strong>HSL</strong>: tono (de 0 a 360°, la vuelta al círculo cromático), saturación y luminosidad en porcentaje. Sirve para sacar variantes más claras u oscuras de un color.</li>
<li><strong>CMYK</strong>: porcentajes de tinta cian, magenta, amarilla y negra para imprimir.</li>
</ul>
<code class="formula">K = 1 − máx(R, G, B) · C = (1 − R − K) / (1 − K), y lo mismo con M y G, Y y B (R, G y B de 0 a 1)</code>
<p>El CMYK que se obtiene así es una conversión matemática sencilla: en imprenta, el resultado real depende del perfil de color (por ejemplo, FOGRA39) y del papel. Para elegir el color del texto comparamos la luminancia relativa del color, como en las pautas de accesibilidad WCAG.</p>
<h2>Ejemplo</h2>
<p>#1E90FF son 1E = 30, 90 = 144 y FF = 255: <strong>rgb(30, 144, 255)</strong>, que en HSL es hsl(210, 100%, 56%) y en CMYK, C 88 % · M 44 % · Y 0 % · K 0 %.</p>
""",
        "faq": [
            ("¿Cómo paso un color de HEX a RGB a mano?", "Separa el código en tres parejas y pasa cada una de hexadecimal a decimal: en #FF8000, FF = 255, 80 = 128 y 00 = 0, así que es rgb(255, 128, 0)."),
            ("¿Qué es un código HEX de 3 cifras?", "Una forma abreviada en la que cada cifra se repite: #F80 es #FF8800."),
            ("¿Por qué el color impreso no se ve igual que en la pantalla?", "La pantalla mezcla luz (RGB) y la impresora mezcla tintas (CMYK), que no llegan a algunos colores muy vivos. Además, cada impresora y papel tienen su perfil de color."),
        ],
        "relacionadas": ["binario-decimal-hexadecimal", "pixeles-a-centimetros", "relacion-de-aspecto"],
    },
    {
        "slug": "texto-a-binario",
        "titulo": "Conversor de texto a binario",
        "titulo_seo": "Traductor de texto a binario, hexadecimal y ASCII (y de binario a texto)",
        "categoria": "conversores",
        "descripcion": "Convierte texto a código binario, hexadecimal y códigos ASCII (UTF-8), y traduce binario o hexadecimal de vuelta a texto, con tildes y eñes.",
        "palabras": ["texto a binario", "binario a texto", "traductor binario", "texto a ascii", "codigo ascii", "texto a hexadecimal", "palabras en binario"],
        "intro": "Elige el sentido y escribe el texto o el código. En binario, separa los bytes con espacios (01001000 01101111).",
        "campos": [
            {"id": "modo", "etiqueta": "Convertir", "tipo": "opciones", "valor": "t", "opciones": [("t", "Texto a binario, hexadecimal y ASCII"), ("b", "Binario a texto"), ("h", "Hexadecimal a texto")]},
            {"id": "x", "etiqueta": "Texto o código", "tipo": "texto", "valor": "Hola", "ejemplo": "Por ejemplo: Hola, o 01001000 01101111 01101100 01100001"},
        ],
        "calculo": r"""
var s = String(v.x || "");
if (!s.trim()) return "Escribe un texto o un código.";
var bytes = [];
if (v.modo === "t") {
  var u = unescape(encodeURIComponent(s));
  for (var i = 0; i < u.length; i++) bytes.push(u.charCodeAt(i));
  if (bytes.length > 2000) return "El texto es demasiado largo: escribe como mucho unos 2.000 caracteres.";
  var bin = bytes.map(function (y) { return ("0000000" + y.toString(2)).slice(-8); }).join(" ");
  var hex = bytes.map(function (y) { return ("0" + y.toString(16)).slice(-2).toUpperCase(); }).join(" ");
  return [
    ["En binario", bin, "texto"],
    ["En hexadecimal", hex, "texto"],
    ["Códigos decimales (ASCII / UTF-8)", bytes.join(" "), "texto"],
    ["Número de bytes", String(bytes.length) + " bytes (" + bytes.length * 8 + " bits)", "texto"],
  ];
}
var limpio = s.replace(/\s+/g, " ").trim(), partes;
if (v.modo === "b") {
  if (/[^01 ]/.test(limpio)) return "El binario solo puede tener ceros, unos y espacios.";
  partes = limpio.indexOf(" ") >= 0 ? limpio.split(" ") : limpio.match(/.{1,8}/g);
  if (partes.some(function (p) { return p.length > 8; })) return "Cada byte tiene como mucho 8 cifras: sepáralos con espacios.";
  bytes = partes.map(function (p) { return parseInt(p, 2); });
} else {
  var h = limpio.replace(/0x/gi, "");
  if (/[^0-9a-fA-F ]/.test(h)) return "El hexadecimal solo puede tener cifras de 0 a 9, letras de la A a la F y espacios.";
  partes = h.indexOf(" ") >= 0 ? h.split(" ") : h.match(/.{1,2}/g);
  if (partes.some(function (p) { return p.length > 2; })) return "Cada byte son dos cifras hexadecimales: sepáralos con espacios.";
  bytes = partes.map(function (p) { return parseInt(p, 16); });
}
var raw = bytes.map(function (y) { return String.fromCharCode(y); }).join(""), texto;
try { texto = decodeURIComponent(escape(raw)); } catch (e) { texto = raw; }
return [
  ["Texto", texto, "texto"],
  ["Códigos decimales", bytes.join(" "), "texto"],
  ["Número de bytes", String(bytes.length), "texto"],
];
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>Un ordenador guarda cada letra como uno o varios <strong>bytes</strong>, y cada byte es un número de 0 a 255 que se puede escribir con 8 cifras binarias (ceros y unos) o con 2 cifras hexadecimales. Qué número corresponde a cada letra lo fija la codificación:</p>
<ul>
<li>Las letras sin tilde, los números y los signos básicos usan el código <strong>ASCII</strong>: A = 65 = 01000001, a = 97 = 01100001, espacio = 32.</li>
<li>Las letras con tilde, la ñ y los emojis usan varios bytes en <strong>UTF-8</strong>, la codificación de casi todas las webs: ñ = C3 B1 (dos bytes), € = E2 82 AC (tres bytes).</li>
</ul>
<code class="formula">byte = b₇×128 + b₆×64 + b₅×32 + b₄×16 + b₃×8 + b₂×4 + b₁×2 + b₀</code>
<h2>Ejemplo</h2>
<p>«Hola» es H = 72, o = 111, l = 108, a = 97: en binario, <strong>01001000 01101111 01101100 01100001</strong>, y en hexadecimal, 48 6F 6C 61.</p>
""",
        "faq": [
            ("¿Cómo se escribe «hola» en binario?", "En minúsculas: 01101000 01101111 01101100 01100001. La H mayúscula cambia el primer byte a 01001000."),
            ("¿Por qué la ñ ocupa dos bytes?", "Porque no está en el ASCII original de 128 caracteres. En UTF-8 se escribe como C3 B1 (11000011 10110001)."),
            ("¿Puedo pegar el binario sin espacios?", "Sí: si no hay espacios lo cortamos en grupos de 8 cifras. Para hexadecimal, en grupos de 2."),
        ],
        "relacionadas": ["binario-decimal-hexadecimal", "codigo-morse", "contador-de-palabras", "megabits-a-megabytes"],
    },
    {
        "slug": "codigo-morse",
        "titulo": "Traductor de código Morse",
        "titulo_seo": "Traductor de código Morse: de texto a Morse y de Morse a texto",
        "categoria": "conversores",
        "descripcion": "Traduce texto a código Morse internacional y código Morse a texto, con letras, números, signos y la ñ, y calcula cuánto tarda en transmitirse.",
        "palabras": ["codigo morse", "traductor morse", "texto a morse", "morse a texto", "alfabeto morse", "sos en morse", "abecedario morse"],
        "intro": "Elige el sentido y escribe el texto o el código. En Morse, separa las letras con un espacio y las palabras con una barra (/).",
        "campos": [
            {"id": "modo", "etiqueta": "Traducir", "tipo": "opciones", "valor": "t", "opciones": [("t", "Texto a Morse"), ("m", "Morse a texto")]},
            {"id": "x", "etiqueta": "Texto o código Morse", "tipo": "texto", "valor": "SOS", "ejemplo": "Por ejemplo: Hola mundo, o .... --- .-.. .- / -- ..- -. -.. ---"},
            {"id": "ppm", "etiqueta": "Velocidad de transmisión", "valor": 15, "min": 1, "paso": "any", "unidad": "palabras/min"},
        ],
        "calculo": r"""
var M = {A:".-",B:"-...",C:"-.-.",D:"-..",E:".",F:"..-.",G:"--.",H:"....",I:"..",J:".---",K:"-.-",L:".-..",M:"--",N:"-.",O:"---",P:".--.",Q:"--.-",R:".-.",S:"...",T:"-",U:"..-",V:"...-",W:".--",X:"-..-",Y:"-.--",Z:"--..","Ñ":"--.--","0":"-----","1":".----","2":"..---","3":"...--","4":"....-","5":".....","6":"-....","7":"--...","8":"---..","9":"----.",".":".-.-.-",",":"--..--","?":"..--..","'":".----.","!":"-.-.--","/":"-..-.","(":"-.--.",")":"-.--.-","&":".-...",":":"---...",";":"-.-.-.","=":"-...-","+":".-.-.","-":"-....-","_":"..--.-","\"":".-..-.","$":"...-..-","@":".--.-."};
var s = String(v.x || "").trim(), ppm = Number(v.ppm);
if (!s) return "Escribe un texto o un código Morse.";
var morse, texto, raros = [];
if (v.modo === "t") {
  var limpio = s.toUpperCase().replace(/Ñ/g, "\u0001").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/\u0001/g, "Ñ");
  var palabras = limpio.split(/\s+/);
  morse = palabras.map(function (p) {
    return p.split("").map(function (ch) { if (M[ch]) return M[ch]; raros.push(ch); return null; }).filter(Boolean).join(" ");
  }).filter(Boolean).join(" / ");
  texto = limpio;
} else {
  var inv = {}; for (var k in M) inv[M[k]] = k;
  var cod = s.replace(/[·•]/g, ".").replace(/[—–_−]/g, "-").replace(/\s*\/\s*|\s*\|\s*|\s{3,}/g, " / ");
  if (/[^.\- \/]/.test(cod)) return "El código Morse solo puede tener puntos (.), rayas (-), espacios y barras (/).";
  morse = cod.trim();
  texto = morse.split(" / ").map(function (p) {
    return p.trim().split(/\s+/).filter(Boolean).map(function (c) { if (inv[c]) return inv[c]; raros.push(c); return "?"; }).join("");
  }).join(" ");
}
if (!morse) return "No hay ningún carácter que se pueda pasar a Morse.";
var u = 0, w = morse.split(" / ");
for (var i = 0; i < w.length; i++) {
  var ls = w[i].split(" ");
  for (var j = 0; j < ls.length; j++) {
    for (var q = 0; q < ls[j].length; q++) u += (ls[j][q] === "." ? 1 : 3) + (q < ls[j].length - 1 ? 1 : 0);
    if (j < ls.length - 1) u += 3;
  }
  if (i < w.length - 1) u += 7;
}
var r = [];
r.push(v.modo === "t" ? ["En código Morse", morse, "texto"] : ["Texto", texto, "texto"]);
if (ppm > 0) {
  var seg = u * 1.2 / ppm;
  r.push(["Tiempo de transmisión a " + ppm.toLocaleString("es-ES") + " palabras/min", seg.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " segundos", "texto"]);
}
r.push(["Duración en unidades (puntos)", String(u), "texto"]);
if (raros.length) r.push(["Aviso", (v.modo === "t" ? "Se han omitido caracteres que no tienen Morse: " : "Códigos que no reconozco: ") + raros.slice(0, 10).join(" "), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo funciona el código Morse</h2>
<p>El código Morse internacional, recogido por la Unión Internacional de Telecomunicaciones en la recomendación UIT-R M.1677, representa cada letra con puntos (señales cortas) y rayas (señales largas). Los tiempos se miden en <strong>unidades</strong>:</p>
<ul>
<li>punto = 1 unidad; raya = 3 unidades;</li>
<li>espacio entre señales de una letra = 1; entre letras = 3; entre palabras = 7.</li>
</ul>
<code class="formula">duración de una unidad (segundos) = 1,2 / palabras por minuto</code>
<p>La fórmula toma como palabra de referencia «PARIS», que dura justo 50 unidades contando la pausa hasta la palabra siguiente. Las tildes se quitan (en Morse internacional no existen) y la ñ se escribe --.--, como es tradición en español.</p>
<h2>Ejemplo</h2>
<p><strong>SOS</strong> es ... --- ...: 3 puntos, 3 rayas y 3 puntos. Ocupa 27 unidades, que a 15 palabras por minuto (0,08 s por unidad) son 2,2 segundos.</p>
""",
        "faq": [
            ("¿Cómo se escribe SOS en Morse?", "... --- ... (tres puntos, tres rayas y tres puntos), y en la práctica se transmite seguido, sin la pausa entre letras."),
            ("¿Cómo separo letras y palabras al escribir Morse?", "Con un espacio entre letras y una barra (/) entre palabras, por ejemplo: .... --- .-.. .- / -- ..- -. -.. ---."),
            ("¿Qué velocidad es normal?", "Unas 5 palabras por minuto para quien empieza, de 15 a 20 para radioaficionados con práctica y más de 30 para los muy expertos."),
        ],
        "relacionadas": ["texto-a-binario", "numeros-romanos", "contador-de-palabras", "binario-decimal-hexadecimal"],
    },
    {
        "slug": "toneladas-cortas-largas",
        "titulo": "Conversor de toneladas métricas, cortas y largas",
        "titulo_seo": "Toneladas métricas, toneladas cortas (EE. UU.) y largas (Reino Unido): conversor",
        "categoria": "conversores",
        "descripcion": "Convierte entre tonelada métrica, tonelada corta de EE. UU. (short ton), tonelada larga británica (long ton), kilos y libras.",
        "palabras": ["tonelada corta", "tonelada larga", "short ton a kg", "long ton a toneladas", "tonelada americana", "tonelada britanica", "toneladas a libras"],
        "intro": "Escribe el peso y elige en qué unidad está.",
        "campos": [
            {"id": "x", "etiqueta": "Peso", "valor": 1, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "st", "opciones": [("st", "Toneladas cortas (EE. UU., short ton)"), ("lt", "Toneladas largas (Reino Unido, long ton)"), ("t", "Toneladas métricas"), ("kg", "Kilos"), ("lb", "Libras")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x >= 0)) return "Escribe un peso de 0 o más.";
var LB = 0.45359237, U = { st: 2000 * LB, lt: 2240 * LB, t: 1000, kg: 1, lb: LB };
var kg = x * U[v.u];
var f = function (y) { return y.toLocaleString("es-ES", { maximumSignificantDigits: 7 }); };
var nom = [["t", "En toneladas métricas", " t"], ["st", "En toneladas cortas", " short tons"], ["lt", "En toneladas largas", " long tons"], ["kg", "En kilos", " kg"], ["lb", "En libras", " lb"]];
var r = [];
for (var i = 0; i < nom.length; i++) if (nom[i][0] !== v.u) r.push([nom[i][1], f(kg / U[nom[i][0]]) + nom[i][2], "texto"]);
return r;
""",
        "explicacion": """
<h2>Tres toneladas distintas</h2>
<ul>
<li><strong>Tonelada métrica</strong> (t): 1.000 kg. Es la de España, Latinoamérica y el comercio internacional.</li>
<li><strong>Tonelada corta</strong> (<em>short ton</em>): 2.000 libras = 907,18474 kg. Es la que se llama simplemente «ton» en Estados Unidos.</li>
<li><strong>Tonelada larga</strong> (<em>long ton</em>): 2.240 libras = 1.016,0469 kg. Es la tonelada imperial británica y se usa todavía en el desplazamiento de barcos.</li>
</ul>
<code class="formula">kilos = toneladas cortas × 907,18474 = toneladas largas × 1.016,0469088 · 1 libra = 0,45359237 kg</code>
<h2>Ejemplo</h2>
<p>Una camioneta estadounidense con «1 ton» de carga útil admite 2.000 libras: <strong>907 kg</strong>, es decir, 0,907 toneladas métricas o 0,893 toneladas largas.</p>
""",
        "faq": [
            ("¿Cuántos kilos tiene una tonelada americana?", "907,18 kg: son 2.000 libras."),
            ("¿Qué pesa más, una tonelada métrica o una larga?", "La larga, por poco: 1.016 kg frente a 1.000 kg. La corta es la más ligera, con 907 kg."),
            ("¿Qué tonelada se usa en los barcos?", "El desplazamiento de muchos buques se da en toneladas largas. El arqueo bruto (GT) no es un peso sino un volumen."),
        ],
        "relacionadas": ["kg-libras", "stone-a-kg", "onzas-gramos", "grava-arena-m3-toneladas"],
    },
    {
        "slug": "onzas-troy-a-gramos",
        "titulo": "Conversor de onzas troy a gramos",
        "titulo_seo": "Onzas troy a gramos (y gramos a onzas troy): oro, plata y metales preciosos",
        "categoria": "conversores",
        "descripcion": "Convierte onzas troy de oro y plata a gramos, kilos y onzas normales, y al revés. Si pones el precio de la onza, calcula el precio del gramo.",
        "palabras": ["onza troy a gramos", "onza troy", "cuantos gramos tiene una onza de oro", "gramos a onzas troy", "onza de plata gramos", "precio gramo oro onza"],
        "intro": "Escribe la cantidad y su unidad. Si quieres pasar el precio de la onza a precio por gramo, escríbelo también.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 1, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "ozt", "opciones": [("ozt", "Onzas troy (oz t)"), ("g", "Gramos"), ("kg", "Kilos"), ("oz", "Onzas normales (avoirdupois)"), ("dwt", "Pennyweights (dwt)")]},
            {"id": "p", "etiqueta": "Precio de la onza troy (opcional)", "valor": 0, "min": 0, "paso": "any", "unidad": "€/oz t"},
        ],
        "calculo": r"""
var x = Number(v.x), p = Number(v.p) || 0;
if (!(x > 0)) return "Escribe una cantidad mayor que 0.";
var OZT = 31.1034768, U = { ozt: OZT, g: 1, kg: 1000, oz: 28.349523125, dwt: OZT / 20 };
var g = x * U[v.u];
var f = function (y, d) { return y.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var r = [];
if (v.u !== "g") r.push(["En gramos", f(g, 3) + " g", "texto"]);
if (v.u !== "ozt") r.push(["En onzas troy", f(g / OZT, 4) + " oz t", "texto"]);
if (v.u !== "oz") r.push(["En onzas normales", f(g / U.oz, 4) + " oz", "texto"]);
if (v.u !== "kg") r.push(["En kilos", f(g / 1000, 6) + " kg", "texto"]);
if (v.u !== "dwt") r.push(["En pennyweights", f(g / U.dwt, 3) + " dwt", "texto"]);
if (p > 0) {
  r.push(["Precio por gramo", p / OZT, "eur"]);
  r.push(["Valor de esta cantidad", p * g / OZT, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>El oro, la plata, el platino y el paladio se cotizan en <strong>onzas troy</strong>, que pesan algo más que la onza normal (avoirdupois) que se usa en la cocina en EE. UU.:</p>
<code class="formula">1 onza troy = 31,1034768 g · 1 onza normal = 28,349523125 g · 1 pennyweight = 1/20 onza troy = 1,555 g</code>
<p>Una onza troy son 1,097 onzas normales. Para pasar el precio de la cotización a euros por gramo, se divide por 31,1035.</p>
<h2>Ejemplo</h2>
<p>Un lingote de 1 kg tiene 1.000 / 31,1035 = <strong>32,15 onzas troy</strong>. Si el oro cotiza a 2.500 € la onza, el gramo de oro puro sale a 2.500 / 31,1035 = 80,38 €.</p>
""",
        "faq": [
            ("¿Cuántos gramos tiene una onza de oro?", "31,1 gramos (31,1034768 g). Una moneda de una onza de oro, como el Krugerrand, contiene esa cantidad de oro puro aunque pese algo más por la aleación."),
            ("¿Por qué la onza troy es distinta de la onza normal?", "Son dos sistemas antiguos ingleses diferentes. El troy se quedó para los metales preciosos y el avoirdupois para todo lo demás."),
            ("¿Cuántas onzas troy tiene un kilo?", "32,15 onzas troy."),
        ],
        "relacionadas": ["valor-oro-gramos", "onzas-gramos", "kg-libras"],
    },
    {
        "slug": "medidas-antiguas-espanolas",
        "titulo": "Conversor de medidas antiguas castellanas",
        "titulo_seo": "Medidas antiguas españolas: vara, pie, palmo, legua y braza castellanos a metros",
        "categoria": "conversores",
        "descripcion": "Convierte las medidas antiguas de longitud de Castilla (vara, pie, palmo, pulgada, codo, paso, braza y legua) a metros y kilómetros, y al revés.",
        "palabras": ["vara castellana en metros", "medidas antiguas", "cuanto mide una vara", "legua en km", "palmo en cm", "pie castellano", "braza en metros"],
        "intro": "Escribe la medida y elige la unidad. Puedes pasar de una medida antigua a metros o de metros a todas las antiguas.",
        "campos": [
            {"id": "x", "etiqueta": "Medida", "valor": 1, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "vara", "opciones": [("vara", "Varas"), ("pie", "Pies"), ("palmo", "Palmos"), ("pulgada", "Pulgadas castellanas"), ("dedo", "Dedos"), ("codo", "Codos"), ("paso", "Pasos"), ("braza", "Brazas"), ("legua", "Leguas (de 20.000 pies)"), ("m", "Metros")]},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x > 0)) return "Escribe una medida mayor que 0.";
var V = 0.835905;
var U = { vara: V, pie: V / 3, palmo: V / 4, pulgada: V / 36, dedo: V / 48, codo: V / 2, paso: V * 5 / 3, braza: V * 2, legua: V * 20000 / 3, m: 1 };
var m = x * U[v.u];
var f = function (y) { return y.toLocaleString("es-ES", { maximumSignificantDigits: 6 }); };
var r = [];
if (v.u !== "m") {
  r.push(["En metros", f(m) + " m", "texto"]);
  if (m >= 1000) r.push(["En kilómetros", f(m / 1000) + " km", "texto"]);
  if (m < 1) r.push(["En centímetros", f(m * 100) + " cm", "texto"]);
}
var nom = [["vara", "varas"], ["pie", "pies"], ["palmo", "palmos"], ["pulgada", "pulgadas"], ["braza", "brazas"], ["legua", "leguas"]];
for (var i = 0; i < nom.length; i++) if (nom[i][0] !== v.u) r.push(["En " + nom[i][1], f(m / U[nom[i][0]]), "texto"]);
return r;
""",
        "explicacion": """
<h2>Las medidas de Castilla</h2>
<p>Antes del sistema métrico, la unidad de longitud de Castilla era la <strong>vara de Burgos</strong>. La Real Orden de 9 de diciembre de 1852, que publicó las tablas de correspondencia con el sistema métrico, le dio un valor de <strong>0,835905 metros</strong>. Las demás medidas son fracciones o múltiplos de la vara:</p>
<table><tr><th>Medida</th><th>En varas</th><th>En metros</th></tr>
<tr><td>Dedo</td><td>1/48</td><td>0,0174</td></tr>
<tr><td>Pulgada</td><td>1/36</td><td>0,0232</td></tr>
<tr><td>Palmo (cuarta)</td><td>1/4</td><td>0,2090</td></tr>
<tr><td>Pie</td><td>1/3</td><td>0,2786</td></tr>
<tr><td>Codo</td><td>1/2</td><td>0,4180</td></tr>
<tr><td>Paso (5 pies)</td><td>5/3</td><td>1,3932</td></tr>
<tr><td>Braza</td><td>2</td><td>1,6718</td></tr>
<tr><td>Legua (20.000 pies)</td><td>6.666,67</td><td>5.572,7</td></tr></table>
<p>Cada provincia tenía sus propias varas (en las tablas de 1852 van de unos 0,77 a más de 0,9 metros) y había leguas de distintas longitudes, así que en documentos antiguos de una zona concreta el valor puede no coincidir. Estas son las medidas castellanas de referencia.</p>
<h2>Ejemplo</h2>
<p>Una finca de 50 varas de frente mide 50 × 0,835905 = <strong>41,8 metros</strong>. Una distancia de 3 leguas son 16,7 km.</p>
""",
        "faq": [
            ("¿Cuánto mide una vara castellana?", "0,835905 metros, unos 83,6 cm."),
            ("¿Cuántos kilómetros es una legua?", "La legua castellana de 20.000 pies mide 5,57 km. Había otras leguas: la legua legal antigua, de 15.000 pies, medía 4,18 km."),
            ("¿Cuánto mide un palmo?", "El palmo castellano es la cuarta parte de la vara: 20,9 cm."),
        ],
        "relacionadas": ["fanegas-a-hectareas", "metros-pies", "pulgadas-a-milimetros", "km-millas"],
    },
    {
        "slug": "fanegas-a-hectareas",
        "titulo": "Conversor de fanegas a hectáreas",
        "titulo_seo": "Fanegas, celemines y aranzadas a hectáreas y metros cuadrados",
        "categoria": "conversores",
        "descripcion": "Convierte fanegas de marco real, celemines, cuartillos, aranzadas y estadales a hectáreas y m², o usa la fanega de tu zona.",
        "palabras": ["fanega a hectareas", "cuanto es una fanega", "fanega en metros cuadrados", "celemin en metros", "aranzada a hectareas", "hectareas a fanegas", "medidas agrarias antiguas"],
        "intro": "Escribe la superficie y su unidad. Si en tu pueblo la fanega mide otra cosa, elige «Fanega de mi zona» y escribe cuántos m² tiene.",
        "campos": [
            {"id": "x", "etiqueta": "Superficie", "valor": 1, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "fan", "opciones": [("fan", "Fanegas de marco real (Castilla)"), ("cel", "Celemines"), ("cua", "Cuartillos"), ("ara", "Aranzadas (de 400 estadales)"), ("est", "Estadales cuadrados"), ("zona", "Fanega de mi zona"), ("ha", "Hectáreas"), ("m2", "Metros cuadrados")]},
            {"id": "fz", "etiqueta": "Metros cuadrados de la fanega de tu zona", "valor": 6440, "min": 0, "paso": "any", "unidad": "m²", "segun": {"u": {"fan": None, "cel": None, "cua": None, "ara": None, "est": None, "zona": "Metros cuadrados de la fanega de tu zona", "ha": None, "m2": None}}},
        ],
        "calculo": r"""
var x = Number(v.x);
if (!(x > 0)) return "Escribe una superficie mayor que 0.";
var V = 0.835905, EST = Math.pow(4 * V, 2), FAN = 576 * EST;
var U = { fan: FAN, cel: FAN / 12, cua: FAN / 48, ara: 400 * EST, est: EST, ha: 10000, m2: 1 };
if (v.u === "zona") { var fz = Number(v.fz); if (!(fz > 0)) return "Escribe los m² de la fanega de tu zona."; U.zona = fz; }
var m2 = x * U[v.u];
var f = function (y) { return y.toLocaleString("es-ES", { maximumSignificantDigits: 6 }); };
var r = [];
if (v.u !== "ha") r.push(["En hectáreas", f(m2 / 10000) + " ha", "texto"]);
if (v.u !== "m2") r.push(["En metros cuadrados", f(m2) + " m²", "texto"]);
var nom = [["fan", "En fanegas de marco real"], ["cel", "En celemines"], ["ara", "En aranzadas"], ["est", "En estadales"]];
for (var i = 0; i < nom.length; i++) if (nom[i][0] !== v.u) r.push([nom[i][1], f(m2 / U[nom[i][0]]), "texto"]);
if (v.u !== "zona" && v.u !== "fan") r.push(["Aviso", "La fanega, la aranzada y el celemín cambiaban de una comarca a otra: comprueba la de tu zona", "texto"]);
return r;
""",
        "explicacion": """
<h2>La fanega de marco real</h2>
<p>La fanega era una medida de capacidad para el grano que pasó a usarse como medida de tierra: la superficie que se sembraba con una fanega de trigo. La de referencia en Castilla es la <strong>fanega de marco real</strong>, de 9.216 varas cuadradas (576 estadales), que según las tablas oficiales de la Real Orden de 9 de diciembre de 1852 equivale a <strong>64 áreas y 39,56 centiáreas: 6.439,56 m²</strong>.</p>
<code class="formula">estadal = 4 varas (3,3436 m) → 11,18 m² · fanega = 576 estadales = 6.439,56 m² · celemín = 1/12 fanega = 536,63 m² · cuartillo = 1/4 celemín = 134,16 m² · aranzada = 400 estadales = 4.471,92 m²</code>
<p>Pero la fanega no era igual en todas partes: según el pueblo y la calidad de la tierra podía medir desde unos 3.000 hasta más de 6.500 m², y lo mismo pasa con la aranzada (en Córdoba, por ejemplo, unos 3.672 m²). Si sabes cuánto mide la fanega de tu zona (el catastro, el registro o el ayuntamiento suelen saberlo), elige «Fanega de mi zona».</p>
<h2>Ejemplo</h2>
<p>Una finca de 10 fanegas de marco real son 10 × 6.439,56 = 64.395,6 m²: <strong>6,44 hectáreas</strong>. Al revés, una hectárea son 1,55 fanegas.</p>
""",
        "faq": [
            ("¿Cuántos metros cuadrados tiene una fanega?", "La fanega de marco real de Castilla, 6.439,56 m². En muchas comarcas la fanega local era distinta, a menudo menor."),
            ("¿Cuántas fanegas tiene una hectárea?", "1,55 fanegas de marco real."),
            ("¿Cuánto es un celemín de tierra?", "La doceava parte de la fanega: 536,6 m² si es de marco real."),
        ],
        "relacionadas": ["hectareas-metros", "acres-a-hectareas", "medidas-antiguas-espanolas", "area-terreno-irregular"],
    },
    {
        "slug": "velocidad-sonido-temperatura",
        "titulo": "Calculadora de la velocidad del sonido según la temperatura",
        "titulo_seo": "Velocidad del sonido en el aire según la temperatura (m/s y km/h)",
        "categoria": "conversores",
        "descripcion": "Calcula la velocidad del sonido en el aire a una temperatura dada, en m/s y km/h, y la distancia que recorre en un tiempo, por ejemplo con un eco.",
        "palabras": ["velocidad del sonido", "velocidad del sonido temperatura", "velocidad del sonido en km/h", "mach 1", "distancia eco", "velocidad sonido 20 grados"],
        "intro": "Escribe la temperatura del aire. Si quieres saber qué distancia recorre el sonido, escribe también el tiempo.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "s", "etiqueta": "Tiempo (opcional)", "valor": 0, "min": 0, "paso": "any", "unidad": "segundos"},
            {"id": "eco", "etiqueta": "Ese tiempo es", "tipo": "opciones", "valor": "ida", "opciones": [("ida", "Solo de ida"), ("eco", "De ida y vuelta (un eco)")]},
        ],
        "calculo": r"""
var t = Number(v.t), s = Number(v.s) || 0;
if (!isFinite(t)) return "Escribe la temperatura.";
if (t <= -273.15) return "La temperatura tiene que estar por encima del cero absoluto (−273,15 °C).";
var c = 331.3 * Math.sqrt(1 + t / 273.15);
var f = function (y, d) { return y.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var r = [
  ["Velocidad del sonido", f(c, 1) + " m/s", "texto"],
  ["En km/h (Mach 1 a esa temperatura)", f(c * 3.6, 0) + " km/h", "texto"],
  ["Tiempo en recorrer 1 km", f(1000 / c, 2) + " segundos", "texto"],
];
if (s > 0) {
  var d = c * s / (v.eco === "eco" ? 2 : 1);
  r.push([v.eco === "eco" ? "Distancia hasta lo que produce el eco" : "Distancia recorrida", d >= 1000 ? f(d / 1000, 2) + " km" : f(d, 1) + " m", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Fórmula</h2>
<p>En el aire, la velocidad del sonido depende casi solo de la <strong>temperatura</strong>: cuanto más caliente, más deprisa se mueven las moléculas y antes se transmite la onda. Usamos la aproximación del gas ideal para el aire seco:</p>
<code class="formula">c = 331,3 × √(1 + T / 273,15) m/s, con T en °C</code>
<p>A 0 °C son 331,3 m/s, y por cada grado más sube unos 0,6 m/s. La presión no influye y la humedad apenas cambia el resultado (menos de un 0,5 % en condiciones normales). En el agua el sonido va unas 4,3 veces más rápido (unos 1.480 m/s) y en el acero, a más de 5.000 m/s.</p>
<p>Para un eco, el sonido va y vuelve, así que la distancia hasta la pared o la montaña es la mitad de lo que recorre.</p>
<h2>Ejemplo</h2>
<p>A 20 °C, c = 331,3 × √(1 + 20 / 273,15) = <strong>343,2 m/s</strong>, que son 1.236 km/h. Si el eco de un grito vuelve a los 2 segundos, la pared está a 343,2 × 2 / 2 = 343 m.</p>
""",
        "faq": [
            ("¿Cuál es la velocidad del sonido a 20 °C?", "343 m/s, unos 1.236 km/h."),
            ("¿Cuántos km/h es Mach 1?", "Depende de la temperatura: unos 1.225 km/h a 15 °C a nivel del mar, y unos 1.063 km/h a −56 °C, la temperatura habitual a 11 km de altura."),
            ("¿Cómo calculo a qué distancia ha caído un rayo?", "Cuenta los segundos entre el relámpago y el trueno y multiplica por la velocidad del sonido: unos 3 segundos por kilómetro. Tienes la calculadora de distancia de un rayo."),
        ],
        "relacionadas": ["distancia-rayo-trueno", "frecuencia-longitud-onda", "metros-por-segundo-a-km-h", "kelvin-celsius"],
    },
    {
        "slug": "viscosidad-cp-cst",
        "titulo": "Conversor de viscosidad: cP, cSt, Pa·s y mm²/s",
        "titulo_seo": "Conversor de viscosidad: centipoise, centistokes, Pa·s, poise y mm²/s",
        "categoria": "conversores",
        "descripcion": "Convierte viscosidad dinámica (cP, mPa·s, Pa·s, poise) y cinemática (cSt, mm²/s, m²/s, stokes), y pasa de una a otra con la densidad.",
        "palabras": ["viscosidad", "centipoise a centistokes", "cp a cst", "cst a cp", "pa s a cp", "mm2/s", "viscosidad dinamica cinematica", "poise stokes"],
        "intro": "Escribe la viscosidad, elige su unidad y pon la densidad del líquido. Te damos el valor en todas las unidades de viscosidad dinámica y cinemática.",
        "campos": [
            {"id": "x", "etiqueta": "Viscosidad", "valor": 100, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "cp",
             "opciones": [("cp", "Centipoise (cP) = mPa·s"), ("pas", "Pascal segundo (Pa·s)"), ("p", "Poise (P)"), ("cst", "Centistokes (cSt) = mm²/s"), ("m2s", "Metro cuadrado por segundo (m²/s)"), ("st", "Stokes (St)")]},
            {"id": "rho", "etiqueta": "Densidad del líquido", "valor": 0.9, "unidad": "g/cm³", "min": 0, "paso": "any", "ayuda": "Agua: 1. Aceites: de 0,85 a 0,92 aproximadamente. Solo hace falta para pasar de dinámica a cinemática o al revés."},
        ],
        "calculo": r"""
if (!(v.x >= 0)) return "Escribe una viscosidad válida.";
var dyn = {cp: 1, pas: 1000, p: 100}, kin = {cst: 1, m2s: 1e6, st: 100};
var cp, cst;
if (dyn[v.u]) {
  cp = v.x * dyn[v.u];
  cst = v.rho > 0 ? cp / v.rho : NaN;
} else {
  cst = v.x * kin[v.u];
  cp = v.rho > 0 ? cst * v.rho : NaN;
}
if (!isFinite(cp) || !isFinite(cst)) return "Pon la densidad del líquido para pasar de viscosidad dinámica a cinemática.";
return [
  ["Centipoise (cP) o mPa·s", cp, "num"],
  ["Centistokes (cSt) o mm²/s", cst, "num"],
  ["Pascal segundo (Pa·s)", cp / 1000, "num"],
  ["Poise (P)", cp / 100, "num"],
  ["Stokes (St)", cst / 100, "num"],
  ["Metro cuadrado por segundo (m²/s)", cst / 1e6, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La viscosidad <strong>dinámica</strong> mide la resistencia de un fluido a fluir y se expresa en Pa·s, poise o centipoise. La <strong>cinemática</strong> es la dinámica dividida entre la densidad y se expresa en m²/s, stokes o centistokes.</p>
<code class="formula">1 Pa·s = 10 P = 1.000 cP · 1 cP = 1 mPa·s</code>
<code class="formula">1 m²/s = 10.000 St = 1.000.000 cSt · 1 cSt = 1 mm²/s</code>
<code class="formula">cSt = cP / densidad (g/cm³)</code>
<h2>Ejemplo</h2>
<p>Un aceite de 100 cP con una densidad de 0,9 g/cm³ tiene una viscosidad cinemática de 100 / 0,9 = <strong>111,11 cSt</strong> (111,11 mm²/s). En Pa·s son 0,1.</p>
<h2>Cómo interpretarlo</h2>
<p>El agua a 20 °C tiene alrededor de 1 cP. Las fichas técnicas de aceites de motor e hidráulicos suelen dar la viscosidad cinemática en cSt a 40 °C y a 100 °C, porque la viscosidad cambia mucho con la temperatura: usa la densidad a la misma temperatura que la viscosidad.</p>
""",
        "faq": [
            ("¿Cuál es la diferencia entre cP y cSt?", "El centipoise mide viscosidad dinámica y el centistoke viscosidad cinemática. Para pasar de uno a otro hay que dividir o multiplicar por la densidad en g/cm³."),
            ("¿Un cSt es lo mismo que un mm²/s?", "Sí: son la misma unidad con dos nombres. Igual que un cP es lo mismo que un mPa·s."),
            ("¿Para el agua cP y cSt coinciden?", "Casi: como su densidad es de unos 1 g/cm³, los dos números son prácticamente iguales."),
        ],
        "relacionadas": ["densidad-kg-m3-g-cm3", "bar-psi", "grados-brix-densidad"],
    },
    {
        "slug": "quilates-a-gramos",
        "titulo": "Conversor de quilates a gramos (piedras preciosas)",
        "titulo_seo": "Quilates a gramos y gramos a quilates: peso de diamantes y piedras preciosas",
        "categoria": "conversores",
        "descripcion": "Convierte quilates métricos a gramos, miligramos y puntos, y al revés, para el peso de diamantes, perlas y otras piedras preciosas.",
        "palabras": ["quilates a gramos", "cuanto pesa un quilate", "gramos a quilates", "quilate diamante peso", "puntos diamante quilate", "1 quilate cuantos gramos"],
        "intro": "Elige qué tienes y pon la cantidad. Este quilate es el de peso de las piedras preciosas (ct); no tiene nada que ver con los quilates de pureza del oro (24k, 18k…).",
        "campos": [
            {"id": "de", "etiqueta": "Lo que tengo", "tipo": "opciones", "valor": "ct",
             "opciones": [("ct", "Quilates (ct)"), ("g", "Gramos"), ("mg", "Miligramos"), ("pt", "Puntos")]},
            {"id": "x", "etiqueta": "Cantidad", "valor": 1.5, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "Pon la cantidad que quieres convertir.";
var f = {ct: 1, g: 5, mg: 0.005, pt: 0.01}[v.de];
if (!f) return "Elige la unidad que tienes.";
var ct = v.x * f;
return [["Quilates (ct)", ct, "num"], ["Gramos", ct * 0.2, "num"], ["Miligramos", ct * 200, "num"], ["Puntos", ct * 100, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El quilate métrico (ct), que se usa en todo el mundo para pesar diamantes y piedras preciosas desde principios del siglo XX, equivale exactamente a 200 miligramos. Cada quilate se divide en 100 puntos:</p>
<code class="formula">1 ct = 0,2 g = 200 mg = 100 puntos<br>gramos = quilates × 0,2 · quilates = gramos × 5</code>
<h2>Ejemplo</h2>
<p>Un diamante de 1,5 ct pesa 1,5 × 0,2 = <strong>0,3 g</strong> (300 mg). Un brillante de «25 puntos» es un cuarto de quilate: 0,25 ct, 50 mg.</p>
<h2>Cómo interpretarlo</h2>
<p>El quilate mide peso, no tamaño: dos piedras del mismo peso pueden verse distintas según su talla y su densidad (un rubí es más denso que un diamante y se ve algo más pequeño con el mismo peso). Los quilates del oro son otra cosa: indican la pureza en veinticuatroavos, y el oro de 18k tiene 18 partes de oro de cada 24.</p>
""",
        "faq": [
            ("¿Cuántos gramos tiene un quilate?", "Un quilate métrico de piedras preciosas pesa 0,2 gramos, es decir, 200 miligramos."),
            ("¿Qué son los puntos de un diamante?", "La centésima parte de un quilate: un diamante de 50 puntos pesa 0,5 ct, 0,1 g."),
            ("¿Es lo mismo el quilate del diamante que el del oro?", "No. En piedras preciosas el quilate es una unidad de peso; en el oro indica la pureza (24k es oro puro)."),
        ],
        "relacionadas": ["valor-oro-gramos", "onzas-troy-a-gramos", "kg-libras", "onzas-gramos"],
    },
    {
        "slug": "pulgadas-cubicas-a-cc",
        "titulo": "Conversor de pulgadas cúbicas a centímetros cúbicos (cilindrada)",
        "titulo_seo": "Pulgadas cúbicas (CID) a cc y litros: cilindrada de motores americanos",
        "categoria": "conversores",
        "descripcion": "Convierte la cilindrada de un motor de pulgadas cúbicas (CID) a centímetros cúbicos y litros, y al revés. Por ejemplo, un V8 de 350 pulgadas cúbicas.",
        "palabras": ["pulgadas cubicas a cc", "cid a litros", "350 pulgadas cubicas a litros", "cilindrada pulgadas cubicas", "cc a pulgadas cubicas", "cubic inches a cc"],
        "intro": "Elige la unidad que tienes y pon la cilindrada. Los motores americanos clásicos se anuncian en pulgadas cúbicas (CID o «cubic inches»), como el V8 «350» o el «427».",
        "campos": [
            {"id": "de", "etiqueta": "Lo que tengo", "tipo": "opciones", "valor": "ci",
             "opciones": [("ci", "Pulgadas cúbicas (CID)"), ("cc", "Centímetros cúbicos (cc)"), ("l", "Litros")]},
            {"id": "x", "etiqueta": "Cilindrada", "valor": 350, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "Pon la cilindrada que quieres convertir.";
var k = 16.387064, cc = v.de == "ci" ? v.x * k : (v.de == "l" ? v.x * 1000 : v.x);
return [["Centímetros cúbicos (cc)", cc, "num"], ["Litros", cc / 1000, "num"], ["Pulgadas cúbicas (CID)", cc / k, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una pulgada mide exactamente 2,54 cm, así que una pulgada cúbica es 2,54³ = 16,387064 cm³. Un centímetro cúbico es un mililitro, y 1.000 cc son un litro:</p>
<code class="formula">cc = pulgadas cúbicas × 16,387064<br>pulgadas cúbicas = cc ÷ 16,387064 · litros = cc ÷ 1.000</code>
<h2>Ejemplo</h2>
<p>El V8 «small block» de 350 pulgadas cúbicas tiene 350 × 16,387 = <strong>5.735,5 cc</strong>, y por eso se conoce como 5.7. Un motor de 2.000 cc son 122 pulgadas cúbicas.</p>
<h2>Cómo interpretarlo</h2>
<p>Los fabricantes redondean: un motor anunciado como 5.7 o 5.0 puede tener algún centímetro cúbico más o menos. Para la ficha técnica o la documentación del vehículo usa siempre la cilindrada exacta en cm³ que figura en ella.</p>
""",
        "faq": [
            ("¿Cuántos cc tiene una pulgada cúbica?", "16,387 centímetros cúbicos exactos (16,387064)."),
            ("¿Cuántos litros son 350 pulgadas cúbicas?", "5,74 litros, que se redondean a 5.7."),
            ("¿Qué significa CID?", "«Cubic Inch Displacement», la cilindrada en pulgadas cúbicas, usada sobre todo por los fabricantes estadounidenses."),
        ],
        "relacionadas": ["kw-a-cv", "par-motor-nm-kgm", "cm-pulgadas", "metros-cubicos-litros"],
    },
    {
        "slug": "m3-gas-a-kwh",
        "titulo": "Conversor de m³ de gas natural a kWh",
        "titulo_seo": "Convertir los m³ de gas natural de la factura a kWh con el factor de conversión",
        "categoria": "conversores",
        "descripcion": "Convierte los metros cúbicos de gas natural del contador a kWh con el factor de conversión de tu factura, y calcula el coste de la energía consumida.",
        "palabras": ["m3 gas a kwh", "metros cubicos de gas a kwh", "factor de conversion gas natural", "como pasar m3 de gas a kwh", "lectura contador gas kwh", "kwh a m3 gas natural"],
        "intro": "Pon las lecturas del contador de gas (o directamente los m³ consumidos) y el factor de conversión que aparece en tu factura, en kWh/m³. Si quieres el coste, pon también el precio del kWh de gas de tu tarifa, sin impuestos ni término fijo.",
        "campos": [
            {"id": "modo", "etiqueta": "Lo que tengo", "tipo": "opciones", "valor": "lect",
             "opciones": [("lect", "Las dos lecturas del contador"), ("m3", "Los m³ consumidos"), ("kwh", "Los kWh (para pasar a m³)")]},
            {"id": "l1", "etiqueta": "Lectura anterior", "valor": 1520, "paso": "any", "min": 0, "unidad": "m³",
             "segun": {"modo": {"m3": None, "kwh": None}}},
            {"id": "l2", "etiqueta": "Lectura actual", "valor": 1585, "paso": "any", "min": 0, "unidad": "m³",
             "segun": {"modo": {"m3": None, "kwh": None}}},
            {"id": "x", "etiqueta": "Cantidad", "valor": 65, "paso": "any", "min": 0,
             "segun": {"modo": {"lect": None, "m3": "Metros cúbicos consumidos", "kwh": "kWh consumidos"}}},
            {"id": "f", "etiqueta": "Factor de conversión de la factura", "valor": 11, "paso": "any", "min": 0, "unidad": "kWh/m³"},
            {"id": "p", "etiqueta": "Precio del kWh de gas (opcional)", "valor": 0.07, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
if (!(v.f > 0)) return "Pon el factor de conversión de tu factura, en kWh/m³.";
var m3;
if (v.modo == "lect") { if (!(v.l2 > v.l1)) return "La lectura actual tiene que ser mayor que la anterior."; m3 = v.l2 - v.l1; }
else { if (!(v.x > 0)) return "Pon la cantidad consumida."; m3 = v.modo == "kwh" ? v.x / v.f : v.x; }
var kwh = m3 * v.f;
var r = [["Energía consumida (kWh)", kwh, "num"], ["Metros cúbicos (m³)", m3, "num"]];
if (v.p > 0) r.push(["Coste de la energía (sin término fijo ni impuestos)", kwh * v.p, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El contador de gas mide volumen, en metros cúbicos, pero el gas se factura por la energía que contiene, en kWh. Para pasar de uno a otro, la distribuidora aplica un factor de conversión que figura en la factura:</p>
<code class="formula">kWh = (lectura actual − lectura anterior) × factor de conversión<br>m³ = kWh ÷ factor de conversión</code>
<p>El factor combina el poder calorífico superior del gas que ha llegado por la red en ese periodo y una corrección por la presión y la altitud de tu zona, porque el mismo metro cúbico contiene menos gas en un pueblo de montaña que a nivel del mar. Por eso cambia un poco de una factura a otra; suele estar entre 10 y 12 kWh/m³.</p>
<h2>Ejemplo</h2>
<p>Si el contador pasa de 1.520 a 1.585 m³, has consumido 65 m³. Con un factor de 11 kWh/m³ son 65 × 11 = <strong>715 kWh</strong>, que a 0,07 €/kWh cuestan unos 50 € de energía, antes del término fijo, el impuesto especial, el alquiler del contador y el IVA.</p>
<h2>Cómo interpretarlo</h2>
<p>Con los kWh puedes comparar tarifas de gas entre compañías, que dan el precio por kWh, o comparar el gas con la calefacción eléctrica. Usa el factor de tu propia factura: un error de un 5 % en el factor es un 5 % de error en el resultado.</p>
""",
        "faq": [
            ("¿Cuántos kWh tiene un m³ de gas natural?", "En torno a 10 a 12 kWh según la composición del gas y la altitud. El valor exacto de cada periodo está en tu factura como factor de conversión."),
            ("¿Dónde encuentro el factor de conversión del gas?", "En el detalle del consumo de la factura, junto a las lecturas del contador, expresado en kWh/m³."),
            ("¿Por qué no me cobran por metros cúbicos?", "Porque lo que pagas es la energía. El gas no tiene siempre la misma energía por metro cúbico y facturar en kWh lo hace comparable."),
        ],
        "relacionadas": ["metros-cubicos-litros", "julios-a-calorias-kwh", "gasto-calefaccion", "coste-cocinar-induccion-gas"],
    },
    {
        "slug": "pies-cubicos-a-litros",
        "titulo": "Pies cúbicos a litros y m³, y CFM a litros por minuto",
        "titulo_seo": "Convertir pies cúbicos (ft³) a litros y m³, y CFM a l/min y m³/h",
        "categoria": "conversores",
        "descripcion": "Convierte pies cúbicos a litros, metros cúbicos y galones, y el caudal en CFM de compresores y extractores a litros por minuto y m³/h.",
        "palabras": ["pies cubicos a litros", "ft3 a litros", "pies cubicos a metros cubicos", "cfm a litros por minuto", "cfm a m3/h", "convertir cfm compresor"],
        "intro": "Escribe la cantidad y elige su unidad. Si es un volumen (pies cúbicos, litros o m³), te lo pasamos a las otras unidades de volumen; si es un caudal (CFM, l/min o m³/h), a las otras de caudal.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 10, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "ft3", "opciones": [("ft3", "Pies cúbicos (ft³)"), ("l", "Litros"), ("m3", "Metros cúbicos (m³)"), ("cfm", "CFM (pies cúbicos por minuto)"), ("lmin", "Litros por minuto"), ("m3h", "Metros cúbicos por hora")]},
        ],
        "calculo": r"""
if (!(v.x >= 0) || v.x === "") return "Escribe una cantidad.";
var F = 28.316846592, x = Number(v.x), l;
if (v.u === "ft3" || v.u === "cfm") l = x * F; else if (v.u === "m3" || v.u === "m3h") l = x * 1000; else l = x;
if (v.u === "ft3" || v.u === "l" || v.u === "m3")
  return [["Litros", l, "num"], ["Pies cúbicos (ft³)", l / F, "num"], ["Metros cúbicos (m³)", l / 1000, "num"], ["Galones de EE. UU.", l / 3.785411784, "num"], ["Pulgadas cúbicas", l / 0.016387064, "num"]];
return [["Litros por minuto", l, "num"], ["CFM (pies cúbicos por minuto)", l / F, "num"], ["Metros cúbicos por hora", l * 60 / 1000, "num"], ["Litros por segundo", l / 60, "num"]];
""",
        "explicacion": """
<h2>Cómo se convierte</h2>
<p>Un pie mide exactamente 0,3048 m, así que un pie cúbico es 0,3048³ m³:</p>
<code class="formula">1 ft³ = 28,316846592 litros = 0,0283168 m³<br>1 CFM = 28,3168 l/min = 1,699 m³/h</code>
<p>Para pasar de litros a pies cúbicos se divide entre 28,3168. Un galón de EE. UU. son 3,785 litros.</p>
<h2>Ejemplo</h2>
<p>Un frigorífico americano de 25 ft³ tiene 25 × 28,32 = <strong>708 litros</strong>. Un compresor que da 10 CFM mueve 283 litros por minuto, unos 17 m³/h.</p>
<h2>Cómo interpretarlo</h2>
<p>En los compresores, el caudal en CFM o en l/min puede ser el aspirado (lo que entra) o el efectivo (lo que sale de verdad, que es menor). Para elegir una herramienta neumática compara siempre el caudal efectivo del compresor con lo que pide la herramienta, con un margen del 20 al 30 %.</p>
""",
        "faq": [
            ("¿Cuántos litros es un pie cúbico?", "28,32 litros, aproximadamente. El valor exacto es 28,316846592 litros."),
            ("¿Qué significa CFM?", "Cubic feet per minute, pies cúbicos por minuto. Es la unidad de caudal de aire habitual en compresores, extractores y campanas de fabricación americana."),
            ("¿Cuántos m³/h son 100 CFM?", "Unos 170 m³/h: 100 × 1,699."),
        ],
        "relacionadas": ["metros-cubicos-litros", "pulgadas-cubicas-a-cc", "litros-por-minuto-caudal", "litros-galones"],
    },
    {
        "slug": "mg-dl-a-mmol-l",
        "titulo": "Conversor de mg/dL a mmol/L (glucosa, colesterol y más)",
        "titulo_seo": "Pasar de mg/dL a mmol/L y al revés: glucosa, colesterol, triglicéridos, urea y creatinina",
        "categoria": "conversores",
        "descripcion": "Convierte resultados de análisis de mg/dL a mmol/L (o µmol/L) y al revés: glucosa, colesterol, triglicéridos, urea, creatinina, ácido úrico y calcio.",
        "palabras": ["mg/dl a mmol/l", "mmol/l a mg/dl", "convertir glucosa mmol a mg", "colesterol mmol/l a mg/dl", "creatinina umol/l a mg/dl", "trigliceridos mmol a mg"],
        "intro": "Elige qué sustancia es, en qué unidad está el valor que tienes y escríbelo. Cada sustancia tiene su propio factor, porque depende de su masa molecular.",
        "campos": [
            {"id": "s", "etiqueta": "Sustancia", "tipo": "opciones", "valor": "glu", "opciones": [("glu", "Glucosa"), ("col", "Colesterol (total, HDL o LDL)"), ("tg", "Triglicéridos"), ("ure", "Urea"), ("bun", "Nitrógeno ureico (BUN)"), ("cre", "Creatinina"), ("uri", "Ácido úrico"), ("ca", "Calcio")]},
            {"id": "dir", "etiqueta": "El valor que tienes está en", "tipo": "opciones", "valor": "mg", "opciones": [("mg", "mg/dL"), ("mol", "mmol/L (µmol/L para creatinina y ácido úrico)")]},
            {"id": "x", "etiqueta": "Valor", "valor": 100, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var F = { glu: [18.016, "Glucosa", "mmol/L"], col: [38.67, "Colesterol", "mmol/L"], tg: [88.57, "Triglicéridos", "mmol/L"], ure: [6.006, "Urea", "mmol/L"], bun: [2.801, "Nitrógeno ureico", "mmol/L"], cre: [0.01131, "Creatinina", "µmol/L"], uri: [0.01681, "Ácido úrico", "µmol/L"], ca: [4.008, "Calcio", "mmol/L"] }[v.s] || [18.016, "Glucosa", "mmol/L"];
var x = +v.x;
if (!(x >= 0) || v.x === "") return "Escribe el valor del análisis.";
var mg = v.dir === "mol" ? x * F[0] : x, mo = v.dir === "mol" ? x : x / F[0];
return [[v.dir === "mol" ? "En mg/dL" : "En " + F[2], v.dir === "mol" ? mg : mo, "num"], [F[1] + " en mg/dL", mg, "num"], [F[1] + " en " + F[2], mo, "num"], ["Factor usado", "1 " + F[2] + " = " + F[0].toLocaleString("es-ES", { maximumFractionDigits: 5 }) + " mg/dL", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los mg/dL miden la masa de una sustancia en cada decilitro de sangre; los mmol/L, el número de moléculas (en milimoles) en cada litro. Para pasar de uno a otro se usa la masa molecular de la sustancia, por eso cada una tiene su factor:</p>
<code class="formula">mmol/L = mg/dL ÷ factor &nbsp;&nbsp; mg/dL = mmol/L × factor</code>
<p>Factores: glucosa 18,016; colesterol 38,67; triglicéridos 88,57; urea 6,006; nitrógeno ureico 2,801; calcio 4,008. La creatinina y el ácido úrico se dan en µmol/L: 1 mg/dL de creatinina son 88,4 µmol/L y 1 mg/dL de ácido úrico, 59,48 µmol/L.</p>
<h2>Ejemplo</h2>
<p>Una glucosa de 100 mg/dL son 100 ÷ 18,016 ≈ <strong>5,55 mmol/L</strong>. Un colesterol total de 5,2 mmol/L son 5,2 × 38,67 ≈ <strong>201 mg/dL</strong>. Una creatinina de 1 mg/dL son unos 88,4 µmol/L.</p>
<h2>Cómo interpretarlo</h2>
<p>Esta herramienta solo cambia de unidad: no interpreta si un valor es normal. Los intervalos de referencia dependen del laboratorio, de la edad y de la situación de cada persona, y vienen en tu informe. Si tienes dudas sobre un resultado, consúltalas con tu médico o tu farmacéutico.</p>
""",
        "faq": [
            ("¿Por qué el factor de la glucosa es 18?", "Porque la masa molecular de la glucosa es de unos 180 g/mol: 1 mmol/L son 180 mg/L, es decir, 18 mg/dL."),
            ("¿Sirve el mismo factor para el HDL y el LDL?", "Sí: todos son colesterol, así que se usa el mismo factor, 38,67."),
            ("¿La hemoglobina glicosilada (HbA1c) se convierte igual?", "No: la HbA1c se expresa en % o en mmol/mol, y la conversión entre ellas es otra fórmula distinta."),
        ],
        "relacionadas": ["molaridad-disolucion", "gramos-a-moles", "ppm-a-mg-l", "dilucion-concentracion"],
    },
    {
        "slug": "dureza-agua-unidades",
        "titulo": "Conversor de unidades de dureza del agua",
        "titulo_seo": "Dureza del agua: pasar entre grados franceses, grados alemanes, ppm de CaCO₃ y mmol/L",
        "categoria": "conversores",
        "descripcion": "Convierte la dureza del agua entre grados franceses (°fH), alemanes (°dH), ingleses, mg/L de CaCO₃ y mmol/L, y dice si el agua es blanda o dura.",
        "palabras": ["dureza del agua", "grados franceses a alemanes", "dureza agua ppm caco3", "°fH a °dH", "agua blanda o dura", "dureza agua mmol/l", "grados hidrotimetricos"],
        "intro": "Escribe la dureza que tienes (de la factura del agua, de un análisis o de unas tiras reactivas) y elige su unidad. Muchos lavavajillas y descalcificadores piden los grados alemanes o franceses.",
        "campos": [
            {"id": "x", "etiqueta": "Dureza", "valor": 25, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "fh", "opciones": [("fh", "Grados franceses (°fH)"), ("dh", "Grados alemanes (°dH)"), ("eh", "Grados ingleses (°e, Clark)"), ("ppm", "mg/L o ppm de CaCO₃"), ("mmol", "mmol/L (de calcio y magnesio)")]},
        ],
        "calculo": r"""
var k = { fh: 10, dh: 17.848, eh: 14.254, ppm: 1, mmol: 100.09 }[v.u] || 10, x = +v.x;
if (!(x >= 0) || v.x === "") return "Escribe la dureza del agua.";
var c = x * k, tipo;
if (c < 60) tipo = "Blanda (menos de 60 mg/L de CaCO₃)";
else if (c < 120) tipo = "Moderadamente dura (60 a 120 mg/L)";
else if (c < 180) tipo = "Dura (120 a 180 mg/L)";
else tipo = "Muy dura (más de 180 mg/L)";
return [["Tipo de agua", tipo, "texto"], ["Grados franceses (°fH)", c / 10, "num"], ["Grados alemanes (°dH)", c / 17.848, "num"], ["Grados ingleses (°e)", c / 14.254, "num"], ["mg/L (ppm) de CaCO₃", c, "num"], ["mmol/L", c / 100.09, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La dureza mide el calcio y el magnesio disueltos en el agua, y todas las unidades la expresan como si fuera carbonato cálcico (CaCO₃). Para convertir, se pasa todo a mg/L de CaCO₃:</p>
<code class="formula">1 °fH = 10 mg/L de CaCO₃<br>1 °dH = 17,848 mg/L de CaCO₃ (10 mg/L de óxido de calcio)<br>1 °e = 14,254 mg/L de CaCO₃<br>1 mmol/L = 100,09 mg/L de CaCO₃</code>
<p>Así, 1 °dH ≈ 1,785 °fH y 1 °fH ≈ 0,56 °dH.</p>
<h2>Ejemplo</h2>
<p>Un agua de 25 °fH tiene 250 mg/L de CaCO₃, que son 250 ÷ 17,848 ≈ <strong>14 °dH</strong>, 17,5 °e o 2,5 mmol/L. Con más de 180 mg/L se considera <strong>muy dura</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>La clasificación (blanda, moderadamente dura, dura y muy dura) sigue la escala más usada en mg/L de CaCO₃. El agua dura no es mala para la salud, pero deja cal en grifos, calderas y electrodomésticos. Ajusta el descalcificador del lavavajillas con la tabla de su manual, en la unidad que pida. Tu compañía de aguas publica la dureza de la red de tu municipio.</p>
""",
        "faq": [
            ("¿Qué son los grados hidrotimétricos?", "Es otro nombre de los grados franceses (°fH o °HF), los más usados en España en las facturas y análisis de agua."),
            ("¿Qué dureza pido en el lavavajillas?", "Mira su manual: suele pedir °dH o °fH y tiene una tabla con el nivel de sal regenerante para cada dureza."),
            ("¿ppm y mg/L son lo mismo?", "En el agua, sí: un litro pesa casi un kilo, así que 1 mg/L es prácticamente 1 parte por millón."),
        ],
        "relacionadas": ["ppm-a-mg-l", "molaridad-disolucion", "dilucion-concentracion", "litros-a-kilos"],
    },
    {
        "slug": "numero-mach-velocidad",
        "titulo": "Conversor de número de Mach a km/h",
        "titulo_seo": "Número de Mach a km/h, m/s y nudos según la temperatura o la altitud",
        "categoria": "conversores",
        "descripcion": "Convierte el número de Mach a km/h, m/s y nudos, o una velocidad a Mach, según la temperatura del aire o la altitud en la atmósfera estándar.",
        "palabras": ["mach a km/h", "numero de mach", "cuanto es mach 1", "velocidad mach", "km/h a mach", "mach 2 en km/h", "velocidad supersonica"],
        "intro": "Elige si quieres pasar de Mach a velocidad o al revés. Como la velocidad del sonido depende de la temperatura, pon la temperatura del aire o la altitud de vuelo.",
        "campos": [
            {"id": "dir", "etiqueta": "Qué quieres convertir", "tipo": "opciones", "valor": "mach", "opciones": [("mach", "Número de Mach a velocidad"), ("vel", "Velocidad en km/h a número de Mach")]},
            {"id": "x", "etiqueta": "Número de Mach", "valor": 1, "paso": "any", "min": 0, "segun": {"dir": {"mach": "Número de Mach", "vel": "Velocidad en km/h"}}},
            {"id": "modo", "etiqueta": "Condiciones del aire", "tipo": "opciones", "valor": "alt", "opciones": [("alt", "Altitud (atmósfera estándar)"), ("temp", "Temperatura del aire")]},
            {"id": "c", "etiqueta": "Altitud en metros", "valor": 0, "paso": "any", "segun": {"modo": {"alt": "Altitud en metros", "temp": "Temperatura del aire en °C"}}},
        ],
        "calculo": r"""
var x = +v.x, c = +v.c || 0, T;
if (!(x >= 0) || v.x === "") return "Escribe el valor que quieres convertir.";
if (v.modo === "temp") { T = c; if (T <= -273.15) return "La temperatura tiene que ser mayor que el cero absoluto (−273,15 °C)."; }
else { if (c < -500 || c > 20000) return "Para la atmósfera estándar, pon una altitud entre −500 y 20.000 m."; T = c <= 11000 ? 15 - 0.0065 * c : -56.5; }
var a = Math.sqrt(1.4 * 287.05 * (T + 273.15)), ms = v.dir === "vel" ? x / 3.6 : x * a, M = ms / a;
var reg = M < 0.8 ? "Subsónico" : (M < 1.2 ? "Transónico" : (M < 5 ? "Supersónico" : "Hipersónico"));
return [[v.dir === "vel" ? "Número de Mach" : "Velocidad (km/h)", v.dir === "vel" ? M : ms * 3.6, "num"], ["Velocidad (m/s)", ms, "num"], ["Velocidad (nudos)", ms * 3.6 / 1.852, "num"], ["Régimen", reg, "texto"], ["Velocidad del sonido en esas condiciones (km/h)", a * 3.6, "num"], ["Temperatura del aire usada (°C)", T, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El número de Mach es la velocidad dividida entre la velocidad del sonido en el aire que rodea al objeto. La velocidad del sonido depende solo de la temperatura del aire:</p>
<code class="formula">a = √(1,4 × 287,05 × T) &nbsp;(en m/s, con T en kelvin)<br>velocidad = Mach × a</code>
<p>Si das la altitud, usamos la atmósfera estándar internacional: 15 °C al nivel del mar, la temperatura baja 6,5 °C por cada 1.000 m hasta los 11.000 m, y por encima se mantiene en −56,5 °C hasta los 20.000 m.</p>
<h2>Ejemplo</h2>
<p>Al nivel del mar (15 °C), el sonido va a unos 340,3 m/s, así que Mach 1 son unos <strong>1.225 km/h</strong>. A 11.000 m, donde un avión de línea vuela a unos −56,5 °C, el sonido va a 295 m/s y Mach 1 son unos <strong>1.062 km/h</strong>: un avión a Mach 0,85 va allí a unos 903 km/h.</p>
<h2>Cómo interpretarlo</h2>
<p>Por debajo de Mach 0,8 el vuelo es subsónico; entre 0,8 y 1,2, transónico; hasta Mach 5, supersónico, y por encima, hipersónico. La atmósfera real cambia con el tiempo que haga: si conoces la temperatura del aire, el resultado es más preciso con esa opción.</p>
""",
        "faq": [
            ("¿Cuántos km/h es Mach 1?", "Unos 1.225 km/h al nivel del mar con 15 °C, pero menos en altura, porque el aire está más frío: a 11.000 m son unos 1.062 km/h."),
            ("¿Por qué el Mach depende de la altura?", "Porque el sonido viaja más despacio en el aire frío, y en la atmósfera la temperatura baja al subir hasta unos 11 km."),
            ("¿Influye la presión del aire?", "Casi nada: en un gas ideal la velocidad del sonido depende de la temperatura, no de la presión."),
        ],
        "relacionadas": ["velocidad-sonido-temperatura", "km-h-a-nudos", "metros-por-segundo-a-km-h", "millas-nauticas-km"],
    },
    {
        "slug": "litros-a-barriles-petroleo",
        "titulo": "Conversor de litros a barriles de petróleo",
        "titulo_seo": "Litros, metros cúbicos y galones a barriles de petróleo (y al revés)",
        "categoria": "conversores",
        "descripcion": "Convierte litros, metros cúbicos y galones a barriles de petróleo (bbl) y barriles a litros. Un barril son 42 galones o unos 159 litros.",
        "palabras": ["barril de petroleo litros", "cuantos litros tiene un barril", "litros a barriles", "barriles a litros", "bbl a m3", "galones a barriles", "barril brent litros"],
        "intro": "Escribe la cantidad y elige en qué unidad está. El barril que se usa para el petróleo y sus precios (Brent, WTI) es siempre el mismo: 42 galones estadounidenses.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 1, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "bbl", "opciones": [("bbl", "Barriles de petróleo (bbl)"), ("l", "Litros"), ("m3", "Metros cúbicos (m³)"), ("gal", "Galones estadounidenses"), ("galuk", "Galones imperiales (británicos)")]},
        ],
        "calculo": r"""
var x = +v.x;
if (v.x === "" || !(x >= 0)) return "Escribe la cantidad que quieres convertir.";
var L = { bbl: 158.987294928, l: 1, m3: 1000, gal: 3.785411784, galuk: 4.54609 }[v.u] || 1, l = x * L;
return [["Barriles (bbl)", l / 158.987294928, "num"], ["Litros", l, "num"], ["Metros cúbicos (m³)", l / 1000, "num"], ["Galones estadounidenses", l / 3.785411784, "num"], ["Galones imperiales", l / 4.54609, "num"]];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>El barril de petróleo se define como 42 galones estadounidenses, y el galón estadounidense mide exactamente 3,785411784 litros. Por eso:</p>
<code class="formula">1 barril = 42 galones US = 158,987 litros ≈ 0,159 m³<br>1 m³ ≈ 6,29 barriles · 1.000 litros ≈ 6,29 barriles</code>
<h2>Ejemplo</h2>
<p>Un depósito de 10.000 litros guarda 10.000 ÷ 158,987 ≈ <strong>62,9 barriles</strong>. Al revés, un millón de barriles diarios son unos 159 millones de litros al día.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una medida de volumen, no de peso: un barril de crudo pesa entre unos 130 y 150 kg según su densidad. El galón británico (imperial) es más grande que el estadounidense, así que no los mezcles. Los bidones metálicos de 200 litros que se ven en talleres no son barriles de petróleo en este sentido.</p>
""",
        "faq": [
            ("¿Cuántos litros tiene un barril de petróleo?", "158,987 litros, que se suelen redondear a 159 litros. Son 42 galones estadounidenses."),
            ("¿Cuántos barriles hay en un metro cúbico?", "Unos 6,29 barriles."),
            ("¿Por qué el barril tiene 42 galones?", "Es una medida que se fijó en los primeros años de la industria petrolera de Estados Unidos, en el siglo XIX, y se sigue usando en los mercados de todo el mundo."),
        ],
        "relacionadas": ["litros-galones", "grados-api-densidad", "litros-a-kilos", "densidad-kg-m3-g-cm3"],
    },
    {
        "slug": "tex-denier-hilo",
        "titulo": "Conversor de tex, decitex y denier",
        "titulo_seo": "Grosor del hilo: convertir entre tex, decitex, denier, número métrico (Nm) e inglés (Ne)",
        "categoria": "conversores",
        "descripcion": "Convierte el grosor (título) de un hilo o fibra entre tex, decitex (dtex), denier, número métrico Nm y número inglés de algodón Ne.",
        "palabras": ["tex a denier", "denier a dtex", "decitex", "numero metrico hilo", "titulo del hilo", "ne algodon a tex", "grosor del hilo"],
        "intro": "Escribe el título del hilo y elige su sistema. Tex, decitex y denier dicen cuántos gramos pesa un largo fijo (a más número, hilo más grueso); Nm y Ne dicen cuántos metros o madejas hay por peso (a más número, hilo más fino).",
        "campos": [
            {"id": "x", "etiqueta": "Título del hilo", "valor": 20, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Sistema", "tipo": "opciones", "valor": "tex", "opciones": [("tex", "Tex (gramos por 1.000 m)"), ("dtex", "Decitex, dtex (gramos por 10.000 m)"), ("den", "Denier (gramos por 9.000 m)"), ("nm", "Número métrico, Nm (metros por gramo)"), ("ne", "Número inglés de algodón, Ne")]},
        ],
        "calculo": r"""
var x = +v.x;
if (!(x > 0)) return "Escribe un título mayor que cero.";
var t;
if (v.u === "dtex") t = x / 10; else if (v.u === "den") t = x / 9; else if (v.u === "nm") t = 1000 / x; else if (v.u === "ne") t = 590.5 / x; else t = x;
return [["Tex", t, "num"], ["Decitex (dtex)", t * 10, "num"], ["Denier", t * 9, "num"], ["Número métrico (Nm)", 1000 / t, "num"], ["Número inglés de algodón (Ne)", 590.5 / t, "num"], ["Metros de hilo por cada 100 g", 100000 / t, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Todos los sistemas relacionan el largo del hilo con su peso. Pasamos todo a tex, que es el sistema internacional:</p>
<code class="formula">tex = gramos por 1.000 m · dtex = tex × 10 · denier = tex × 9<br>Nm = 1.000 ÷ tex · Ne ≈ 590,5 ÷ tex</code>
<p>El número inglés de algodón (Ne) cuenta cuántas madejas de 840 yardas pesan una libra, de ahí el factor 590,5.</p>
<h2>Ejemplo</h2>
<p>Un hilo de 20 tex pesa 20 g cada kilómetro: son 200 dtex, 180 denier, Nm 50 (50 metros por gramo) y Ne 29,5. Con 100 g de ese hilo tienes 5.000 metros.</p>
<h2>Cómo interpretarlo</h2>
<p>Tex, dtex y denier son sistemas directos: un número mayor es un hilo más grueso. Nm y Ne son indirectos: un número mayor es un hilo más fino. En medias, el denier indica lo tupidas que son (15 den, transparentes; 40 den o más, opacas). El grosor real también depende de la fibra, porque a igual peso una fibra más ligera ocupa más.</p>
""",
        "faq": [
            ("¿Cuántos denier es un dtex?", "1 dtex son 0,9 denier, y 1 denier son unos 1,11 dtex."),
            ("¿Qué significa un hilo Nm 2/28?", "Que tiene 2 cabos de Nm 28 retorcidos juntos. El hilo resultante es como un Nm 14: aquí escribe 14."),
            ("¿Qué es más grueso, 30 tex o Nm 30?", "Nm 30, por poco: equivale a unos 33,3 tex, mientras que el de 30 tex tiene unos 33 metros por gramo. Recuerda que en Nm un número mayor es un hilo más fino."),
        ],
        "relacionadas": ["densidad-masa-volumen", "gramos-tazas-cocina", "kg-libras"],
    },
    {
        "slug": "grados-api-densidad",
        "titulo": "Conversor de grados API a densidad",
        "titulo_seo": "Grados API del petróleo a densidad (kg/m³) y gravedad específica, y al revés",
        "categoria": "conversores",
        "descripcion": "Convierte los grados API de un crudo o combustible a densidad en kg/m³ y gravedad específica a 60 °F, y dice si el crudo es ligero, medio o pesado.",
        "palabras": ["grados api", "api a densidad", "densidad a grados api", "gravedad api petroleo", "crudo ligero pesado api", "gravedad especifica petroleo", "formula grados api"],
        "intro": "Elige qué dato tienes: los grados API, la densidad en kg/m³ o la gravedad específica (densidad relativa al agua). Todo se refiere a la temperatura estándar de 60 °F (15,6 °C).",
        "campos": [
            {"id": "u", "etiqueta": "Qué dato tienes", "tipo": "opciones", "valor": "api", "opciones": [("api", "Grados API"), ("rho", "Densidad en kg/m³ a 60 °F"), ("sg", "Gravedad específica (densidad relativa)")]},
            {"id": "x", "etiqueta": "Grados API", "valor": 35, "paso": "any", "segun": {"u": {"api": "Grados API", "rho": "Densidad en kg/m³", "sg": "Gravedad específica"}}},
        ],
        "calculo": r"""
var x = +v.x, sg;
if (v.x === "" || !isFinite(x)) return "Escribe el dato que tienes.";
if (v.u === "rho") sg = x / 999.016; else if (v.u === "sg") sg = x; else { if (x <= -131.5) return "Los grados API tienen que ser mayores que −131,5."; sg = 141.5 / (x + 131.5); }
if (!(sg > 0)) return "La densidad tiene que ser mayor que cero.";
var api = 141.5 / sg - 131.5, tipo;
if (api > 31.1) tipo = "Ligero (más de 31,1 °API)"; else if (api > 22.3) tipo = "Medio (22,3 a 31,1 °API)"; else if (api >= 10) tipo = "Pesado (10 a 22,3 °API)"; else tipo = "Extrapesado (menos de 10 °API, más denso que el agua)";
return [["Grados API", api, "num"], ["Gravedad específica a 60 °F", sg, "num"], ["Densidad (kg/m³)", sg * 999.016, "num"], ["Clasificación del crudo", tipo, "texto"], ["Peso de un barril (kg)", sg * 999.016 * 0.158987, "num"]];
""",
        "explicacion": """
<h2>Fórmula</h2>
<p>Los grados API son una escala inversa de la densidad que creó el Instituto Americano del Petróleo. Se calculan con la gravedad específica (GE), que es la densidad del líquido dividida entre la del agua, las dos a 60 °F:</p>
<code class="formula">°API = 141,5 ÷ GE − 131,5 · GE = 141,5 ÷ (°API + 131,5)<br>densidad (kg/m³) = GE × 999,016</code>
<p>El agua tiene exactamente 10 °API. Un líquido con más de 10 °API flota sobre el agua.</p>
<h2>Ejemplo</h2>
<p>Un crudo de 35 °API tiene una GE de 141,5 ÷ 166,5 = 0,850, es decir, unos <strong>849 kg/m³</strong>. Es un crudo ligero, y un barril pesa unos 135 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Los límites de ligero, medio y pesado son los más usados en la industria, aunque cada país o mercado puede usar otros. Los crudos ligeros dan más gasolina y gasóleo al refinarlos y suelen valer más. Si mides la densidad a otra temperatura, primero hay que corregirla a 60 °F con las tablas de medición del petróleo, porque el líquido se dilata con el calor.</p>
""",
        "faq": [
            ("¿Cuántos grados API tiene el Brent?", "El crudo Brent ronda los 38 °API, por eso se considera un crudo ligero."),
            ("¿Qué densidad tiene el agua en grados API?", "Exactamente 10 °API: la escala se diseñó así."),
            ("¿A más grados API, más denso?", "No, al contrario: cuantos más grados API, más ligero (menos denso) es el líquido."),
        ],
        "relacionadas": ["litros-a-barriles-petroleo", "densidad-kg-m3-g-cm3", "grados-brix-densidad", "litros-a-kilos"],
    },
    {
        "slug": "pulgadas-tuberia-a-milimetros",
        "titulo": "Pulgadas de tubería a milímetros: medida real de un tubo de 1/2, 3/4 o 1 pulgada",
        "titulo_seo": "Medidas de tubería en pulgadas a mm: diámetro exterior, DN y rosca de 1/2\", 3/4\", 1\"…",
        "categoria": "conversores",
        "descripcion": "Convierte la medida en pulgadas de una tubería o una rosca de gas (1/2\", 3/4\", 1\"…) a su diámetro real en milímetros, su DN y los hilos por pulgada.",
        "palabras": ["pulgadas tuberia a mm", "1/2 pulgada tuberia mm", "3/4 pulgada en mm tuberia", "medida rosca gas", "diametro nominal dn pulgadas", "tabla tuberias pulgadas milimetros"],
        "intro": "Elige la medida en pulgadas del tubo o de la rosca. Te dice cuánto mide de verdad por fuera, que no coincide con multiplicar por 25,4.",
        "campos": [
            {"id": "m", "etiqueta": "Medida en pulgadas", "tipo": "opciones", "valor": "12", "opciones": [("18", "1/8\""), ("14", "1/4\""), ("38", "3/8\""), ("12", "1/2\""), ("34", "3/4\""), ("1", "1\""), ("114", "1 1/4\""), ("112", "1 1/2\""), ("2", "2\""), ("212", "2 1/2\""), ("3", "3\""), ("4", "4\"")]},
        ],
        "calculo": r"""
var t = {"18": [0.125, 6, 10.2, 2.0, 9.728, 28], "14": [0.25, 8, 13.5, 2.3, 13.157, 19], "38": [0.375, 10, 17.2, 2.3, 16.662, 19],
         "12": [0.5, 15, 21.3, 2.6, 20.955, 14], "34": [0.75, 20, 26.9, 2.6, 26.441, 14], "1": [1, 25, 33.7, 3.2, 33.249, 11],
         "114": [1.25, 32, 42.4, 3.2, 41.910, 11], "112": [1.5, 40, 48.3, 3.2, 47.803, 11], "2": [2, 50, 60.3, 3.6, 59.614, 11],
         "212": [2.5, 65, 76.1, 3.6, 75.184, 11], "3": [3, 80, 88.9, 4.0, 87.884, 11], "4": [4, 100, 114.3, 4.5, 113.030, 11]}[v.m];
if (!t) return "Elige una medida de la lista.";
return [["Diámetro exterior del tubo de acero (mm)", t[2], "num"], ["Diámetro nominal", "DN " + t[1], "texto"],
        ["Espesor de pared, serie media (mm)", t[3], "num"], ["Diámetro interior aproximado (mm)", t[2] - 2 * t[3], "num"],
        ["Diámetro exterior de la rosca de gas (mm)", t[4], "num"], ["Hilos por pulgada de la rosca", t[5], "int"],
        ["Paso de la rosca (mm)", 25.4 / t[5], "num"], ["Si multiplicaras por 25,4 (mm, no es la medida real)", t[0] * 25.4, "num"]];
""",
        "explicacion": """
<h2>Por qué un tubo de 1/2 pulgada no mide 12,7 mm</h2>
<p>Las pulgadas de las tuberías y de las roscas de gas no son una medida real: son un nombre heredado de los antiguos tubos de hierro, que se designaban por su diámetro interior aproximado. Hoy el diámetro exterior es fijo para cada medida y lo que cambia según la serie es el grosor de la pared. Por eso un tubo de 1/2" mide por fuera unos 21,3 mm.</p>
<p>Las medidas de la tabla son las de los tubos de acero roscables de las normas ISO 65 y EN 10255 (serie media) y las roscas de gas «BSP» de las normas ISO 7 e ISO 228, que son las habituales en España y en Europa.</p>
<code class="formula">diámetro interior ≈ diámetro exterior − 2 × espesor<br>paso de la rosca = 25,4 ÷ hilos por pulgada</code>
<h2>Ejemplo</h2>
<p>Una rosca de 3/4" corresponde a un tubo de acero DN 20 con <strong>26,9 mm</strong> de diámetro exterior y 2,6 mm de pared, unos 21,7 mm por dentro. Su rosca mide 26,44 mm por fuera y tiene 14 hilos por pulgada (paso de 1,81 mm).</p>
<h2>Cómo interpretarlo</h2>
<p>Los tubos de cobre, multicapa, PVC y polietileno se venden por su diámetro exterior en milímetros, no en pulgadas; lo que va en pulgadas son sus racores y roscas. Como referencia aproximada, una toma de 1/2" suele conectarse con cobre de 15 mm o multicapa de 16 a 20 mm. Para medir una rosca, mide el diámetro exterior de la rosca macho y compáralo con la tabla.</p>
""",
        "faq": [
            ("¿Cuántos mm es una tubería de 1/2 pulgada?", "El tubo de acero de 1/2\" (DN 15) mide 21,3 mm de diámetro exterior, y la rosca de gas de 1/2\" unos 20,96 mm por fuera."),
            ("¿Cuántos mm es 3/4 de pulgada en fontanería?", "Unos 26,9 mm de diámetro exterior en el tubo y 26,44 mm en la rosca, no 19 mm."),
            ("¿Qué es el DN de una tubería?", "El diámetro nominal: un número sin unidades que identifica la medida, más o menos el diámetro interior en milímetros. DN 15 equivale a 1/2\" y DN 25 a 1\"."),
        ],
        "relacionadas": ["pulgadas-a-milimetros", "cm-pulgadas", "diametro-tuberia-riego", "velocidad-agua-tuberia-caudal"],
    },
    {
        "slug": "grados-proof-alcohol",
        "titulo": "Grados proof a porcentaje de alcohol y al revés",
        "titulo_seo": "Proof a % vol: convierte los grados proof americanos y británicos a grados de alcohol",
        "categoria": "conversores",
        "descripcion": "Convierte los grados proof de una botella de whisky, ron o vodka (americanos o británicos) a porcentaje de alcohol en volumen (% vol) y al revés.",
        "palabras": ["proof a grados", "proof alcohol", "80 proof cuantos grados", "100 proof porcentaje", "grados proof whisky", "us proof uk proof"],
        "intro": "Elige qué dato tienes y pon el número que aparece en la etiqueta.",
        "campos": [
            {"id": "de", "etiqueta": "Dato que tengo", "tipo": "opciones", "valor": "us", "opciones": [("us", "Grados proof de Estados Unidos"), ("uk", "Grados proof británicos (antiguos)"), ("abv", "Porcentaje de alcohol (% vol)")]},
            {"id": "x", "etiqueta": "Grados proof", "valor": 80, "paso": "any", "min": 0, "segun": {"de": {"us": "Grados proof", "uk": "Grados proof británicos", "abv": "Alcohol en volumen (% vol)"}}},
        ],
        "calculo": r"""
var x = +v.x, abv;
if (!(x >= 0)) return "Pon un número positivo.";
if (v.de === "us") abv = x / 2; else if (v.de === "uk") abv = x * 4 / 7; else abv = x;
if (abv > 100) return "Ese valor supera el 100 % de alcohol: revisa el número.";
return [["Alcohol en volumen (% vol)", abv, "pct"], ["Grados proof de Estados Unidos", abv * 2, "num"], ["Grados proof británicos", abv * 7 / 4, "num"],
        ["Alcohol puro en una botella de 70 cl (ml)", abv * 7, "num"], ["Gramos de alcohol en una copa de 4 cl", 40 * abv / 100 * 0.789, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El proof es una forma antigua de indicar la graduación. En Estados Unidos es simplemente el doble del porcentaje de alcohol en volumen. En el sistema británico, que ya no se usa en las etiquetas pero aparece en libros y botellas antiguas, 100 proof equivalían a unos 57,1 % vol:</p>
<code class="formula">% vol = proof americano ÷ 2<br>% vol = proof británico × 4 ÷ 7</code>
<p>Para los gramos de alcohol se usa la densidad del etanol, 0,789 g/ml.</p>
<h2>Ejemplo</h2>
<p>Un whisky de 80 proof americanos tiene <strong>40 % vol</strong>, que en el sistema británico serían 70 proof. Un ron «overproof» de 151 proof tiene 75,5 % vol.</p>
<h2>Cómo interpretarlo</h2>
<p>En Europa las etiquetas indican el porcentaje en volumen (% vol), que es lo mismo que los «grados» que se usan en España. El proof sigue apareciendo en botellas para el mercado de Estados Unidos. La palabra viene de una antigua prueba: si la pólvora mojada con el licor todavía ardía, el licor estaba «probado».</p>
""",
        "faq": [
            ("¿Cuántos grados tiene un licor de 80 proof?", "40 % vol, que son los 40 grados habituales del whisky, el vodka o la ginebra."),
            ("¿Cuántos grados son 100 proof?", "En Estados Unidos, 50 % vol. En el antiguo sistema británico, unos 57,1 % vol."),
            ("¿Es lo mismo grados que % vol?", "Sí: en España, «40 grados» quiere decir un 40 % de alcohol en volumen."),
        ],
        "relacionadas": ["licor-casero-graduacion", "alcohol-en-sangre", "litros-a-kilos", "dilucion-concentracion"],
    },
    {
        "slug": "puntos-tipograficos-a-milimetros",
        "titulo": "Conversor de puntos tipográficos a milímetros y píxeles",
        "titulo_seo": "Puntos tipográficos (pt) a milímetros, píxeles, picas y cíceros",
        "categoria": "conversores",
        "descripcion": "Convierte puntos tipográficos (pt) a milímetros, centímetros, pulgadas, píxeles, picas y puntos Didot, para saber cuánto mide de verdad un tamaño de letra.",
        "palabras": ["puntos a milimetros", "pt a mm", "cuanto mide una letra de 12 puntos", "puntos tipograficos", "pt a px", "punto didot", "picas a mm"],
        "intro": "Pon una medida y la unidad en la que está. Es útil para saber cuánto mide un cuerpo de letra de 12 pt, ajustar un diseño para imprimir o pasar tamaños de Word a una web.",
        "campos": [
            {"id": "x", "etiqueta": "Medida", "valor": 12, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "pt",
             "opciones": [("pt", "Puntos tipográficos (pt, DTP)"), ("mm", "Milímetros"), ("px", "Píxeles (a 96 ppp, CSS)"), ("pc", "Picas"), ("dd", "Puntos Didot"), ("cc", "Cíceros"), ("in", "Pulgadas")]},
        ],
        "calculo": r"""
var x = +v.x;
if (!(x >= 0)) return "Pon una medida positiva.";
var mm = {pt: 25.4 / 72, mm: 1, px: 25.4 / 96, pc: 25.4 / 6, dd: 0.376, cc: 0.376 * 12, "in": 25.4}[v.u];
if (!mm) return "Elige la unidad.";
var m = x * mm;
return [["Milímetros", m, "num"], ["Puntos tipográficos (pt)", m * 72 / 25.4, "num"], ["Píxeles (96 ppp)", m * 96 / 25.4, "num"],
        ["Centímetros", m / 10, "num"], ["Pulgadas", m / 25.4, "num"], ["Picas", m * 6 / 25.4, "num"],
        ["Puntos Didot", m / 0.376, "num"], ["Cíceros", m / (0.376 * 12), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El punto tipográfico que usan hoy Word, InDesign, los PDF y las webs es el punto DTP o PostScript, que mide exactamente 1/72 de pulgada. Como una pulgada son 25,4 mm:</p>
<code class="formula">1 pt = 25,4 ÷ 72 = 0,3528 mm<br>1 pica = 12 pt = 4,233 mm · 1 px (CSS) = 1/96 de pulgada = 0,75 pt<br>1 punto Didot ≈ 0,376 mm · 1 cícero = 12 puntos Didot ≈ 4,51 mm</code>
<p>El punto Didot es el sistema tradicional de la imprenta europea; aún se ve en libros antiguos de tipografía.</p>
<h2>Ejemplo</h2>
<p>Un cuerpo de 12 pt mide 12 × 0,3528 = <strong>4,23 mm</strong>, que son 16 píxeles en pantalla (a 96 ppp) o 1 pica.</p>
<h2>Cómo interpretarlo</h2>
<p>El tamaño en puntos de una letra no es la altura de sus mayúsculas: es la altura del "cuerpo", el bloque que incluye las partes que suben (como en la h) y las que bajan (como en la p), más un pequeño margen. Por eso, con el mismo tamaño en puntos, unas fuentes parecen más grandes que otras. Las mayúsculas suelen medir entre el 65 y el 75 % del cuerpo: en una letra de 12 pt, unos 3 mm.</p>
""",
        "faq": [
            ("¿Cuánto mide una letra de 12 puntos?", "El cuerpo mide 4,23 mm. Las mayúsculas, según la fuente, unos 3 mm, y las minúsculas como la x, unos 2 mm."),
            ("¿Cuántos píxeles son 12 pt?", "16 píxeles en CSS, que trabaja a 96 píxeles por pulgada: 1 pt son 1,333 px."),
            ("¿Qué es una pica?", "Una unidad de 12 puntos (1/6 de pulgada, 4,233 mm) que se usa en diseño gráfico para medir columnas y márgenes."),
        ],
        "relacionadas": ["pixeles-a-centimetros", "pulgadas-a-milimetros", "cm-pulgadas", "tamanos-papel-din"],
    },
{
        "slug": "bushels-a-kilos",
        "titulo": "Bushels a kilos y toneladas según el cereal",
        "titulo_seo": "Convertir bushels a kilos y toneladas: trigo, maíz, soja, cebada y avena (pesos del USDA)",
        "categoria": "conversores",
        "descripcion": "Convierte bushels a kilos y toneladas, y al revés, para trigo, maíz, soja, cebada, avena, centeno o sorgo con los pesos estándar del USDA.",
        "palabras": ["bushel a kilos", "bushels a toneladas", "cuantos kilos tiene un bushel", "bushel de soja en kg", "bushel de maiz en toneladas", "bushel de trigo kilos", "convertir bushels"],
        "intro": "Elige el cereal, escribe la cantidad y si está en bushels o en toneladas. Útil para leer los precios de la bolsa de Chicago, que van en dólares por bushel.",
        "campos": [
            {"id": "g", "etiqueta": "Cereal o semilla", "tipo": "opciones", "valor": "soja", "opciones": [("trigo", "Trigo (60 lb)"), ("soja", "Soja (60 lb)"), ("maiz", "Maíz en grano (56 lb)"), ("centeno", "Centeno (56 lb)"), ("sorgo", "Sorgo (56 lb)"), ("cebada", "Cebada (48 lb)"), ("avena", "Avena (32 lb)")]},
            {"id": "q", "etiqueta": "Cantidad", "valor": 1000, "paso": "any", "min": 0},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "bu", "opciones": [("bu", "Bushels"), ("t", "Toneladas métricas"), ("kg", "Kilos")]},
            {"id": "p", "etiqueta": "Precio por bushel (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "USD/bu"},
        ],
        "calculo": r"""
var LB = { trigo: 60, soja: 60, maiz: 56, centeno: 56, sorgo: 56, cebada: 48, avena: 32 };
var q = +v.q, p = +v.p, kgbu = LB[v.g] * 0.45359237;
if (!(q > 0)) return "Pon una cantidad mayor que cero.";
var kg = v.de === "bu" ? q * kgbu : v.de === "t" ? q * 1000 : q;
var bu = kg / kgbu;
var r = [["Bushels", bu, "num"], ["Kilos", kg, "num"], ["Toneladas métricas", kg / 1000, "num"], ["Kilos por bushel", kgbu, "num"], ["Bushels por tonelada", 1000 / kgbu, "num"]];
if (p > 0) { r.push(["Precio por tonelada (USD/t)", p * 1000 / kgbu, "num"]); r.push(["Valor total (USD)", p * bu, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El bushel es una medida de volumen (35,24 litros en EE. UU.), pero en el comercio de grano se usa como un peso fijo distinto para cada cereal. El Departamento de Agricultura de EE. UU. (USDA) fija estos pesos estándar en su manual de pesos, medidas y factores de conversión de productos agrícolas:</p>
<table><tr><th>Cereal</th><th>Libras por bushel</th><th>Kilos por bushel</th><th>Bushels por tonelada</th></tr>
<tr><td>Trigo y soja</td><td>60</td><td>27,216</td><td>36,74</td></tr>
<tr><td>Maíz, centeno y sorgo</td><td>56</td><td>25,401</td><td>39,37</td></tr>
<tr><td>Cebada</td><td>48</td><td>21,772</td><td>45,93</td></tr>
<tr><td>Avena</td><td>32</td><td>14,515</td><td>68,89</td></tr></table>
<code class="formula">kilos = bushels × libras por bushel × 0,45359237<br>precio por tonelada = precio por bushel × bushels por tonelada</code>
<h2>Ejemplo</h2>
<p>1.000 bushels de soja son 1.000 × 60 × 0,45359237 = <strong>27.216 kg</strong>, es decir, 27,2 toneladas. Si la soja cotiza a 10 USD por bushel, la tonelada sale a 10 × 36,74 = 367,4 USD.</p>
<h2>Cómo interpretarlo</h2>
<p>Son pesos de referencia para el comercio y las cotizaciones de futuros (como las de Chicago). El peso real de un bushel de grano varía con la humedad y la calidad: por eso las lonjas hablan de «peso específico» o «peso hectolítrico». Para convertir una cotización a euros por tonelada, multiplica además por el tipo de cambio del día.</p>
""",
        "faq": [
            ("¿Cuántos kilos tiene un bushel de soja?", "27,216 kg, porque el USDA fija el bushel de soja en 60 libras. Una tonelada de soja son unos 36,74 bushels."),
            ("¿Cuántos kilos tiene un bushel de maíz?", "25,401 kg (56 libras). Una tonelada de maíz son unos 39,37 bushels."),
            ("¿Por qué cada cereal tiene un bushel distinto?", "Porque el bushel es un volumen y cada grano pesa distinto: un bushel de avena pesa casi la mitad que uno de trigo. Para comerciar se fija un peso estándar por cereal."),
        ],
        "relacionadas": ["kg-libras", "rendimiento-cosecha-hectarea", "toneladas-cortas-largas", "litros-a-barriles-petroleo"],
    },
    {
        "slug": "bpm-a-milisegundos-delay",
        "titulo": "BPM a milisegundos para el delay y la reverb",
        "titulo_seo": "Calculadora de delay: BPM a milisegundos y hercios, con notas con puntillo y tresillos",
        "categoria": "conversores",
        "descripcion": "Convierte el tempo en BPM a milisegundos y hercios para ajustar el delay, la reverb o un LFO: redondas, negras, corcheas, puntillos y tresillos.",
        "palabras": ["bpm a ms", "calculadora delay", "bpm a milisegundos", "delay en ms segun bpm", "tiempo de delay", "bpm a hz", "predelay reverb bpm", "corchea con puntillo ms"],
        "intro": "Escribe el tempo de la canción en BPM (pulsos por minuto, contando negras) y elige la figura. Te damos la duración en milisegundos y en hercios.",
        "campos": [
            {"id": "bpm", "etiqueta": "Tempo", "valor": 120, "paso": "any", "min": 1, "unidad": "BPM"},
            {"id": "fig", "etiqueta": "Figura", "tipo": "opciones", "valor": "8", "opciones": [("1", "Redonda (1/1)"), ("2", "Blanca (1/2)"), ("4", "Negra (1/4)"), ("8", "Corchea (1/8)"), ("16", "Semicorchea (1/16)"), ("32", "Fusa (1/32)")]},
        ],
        "calculo": r"""
var bpm = +v.bpm, d = +v.fig;
if (!(bpm > 0)) return "Pon un tempo mayor que cero.";
var negra = 60000 / bpm, ms = negra * 4 / d;
return [["Normal (ms)", ms, "num"], ["Con puntillo (ms)", ms * 1.5, "num"], ["Tresillo (ms)", ms * 2 / 3, "num"],
        ["Normal (Hz)", 1000 / ms, "num"], ["Con puntillo (Hz)", 1000 / (ms * 1.5), "num"], ["Tresillo (Hz)", 1000 / (ms * 2 / 3), "num"],
        ["Duración de un compás de 4/4 (ms)", negra * 4, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tempo en BPM dice cuántas negras caben en un minuto. Una negra dura 60.000 ms dividido entre los BPM, y el resto de figuras salen multiplicando o dividiendo por dos:</p>
<code class="formula">negra (ms) = 60.000 ÷ BPM<br>figura (ms) = negra × 4 ÷ figura (1 redonda, 2 blanca, 8 corchea…)<br>con puntillo = × 1,5 · tresillo = × 2/3 · hercios = 1.000 ÷ ms</code>
<h2>Ejemplo</h2>
<p>A 120 BPM la negra dura 60.000 ÷ 120 = 500 ms y la corchea, <strong>250 ms</strong>. La corchea con puntillo, el delay típico de muchos guitarristas, dura 375 ms, y la corchea en tresillo, 166,7 ms. Para un LFO sincronizado a corcheas, 1.000 ÷ 250 = 4 Hz.</p>
<h2>Cómo interpretarlo</h2>
<p>Ajustar el delay a una figura del tempo hace que las repeticiones caigan a tiempo y se mezclen con el ritmo en vez de emborronarlo. Para la reverb, muchos técnicos ponen el predelay en una figura pequeña (una fusa o semicorchea) y el tiempo de cola en una blanca o un compás, para que se apague antes del siguiente golpe. Son puntos de partida: luego ajusta de oído.</p>
""",
        "faq": [
            ("¿Cuántos ms es una corchea a 120 BPM?", "250 ms. Con puntillo son 375 ms y en tresillo, unos 167 ms."),
            ("¿Cómo paso de BPM a milisegundos?", "Divide 60.000 entre los BPM y tendrás la duración de una negra. La corchea es la mitad y la blanca, el doble."),
            ("¿Qué delay se usa con puntillo?", "La corchea con puntillo es muy común en guitarra porque las repeticiones caen a contratiempo y crean un ritmo de semicorcheas al tocar corcheas."),
        ],
        "relacionadas": ["frecuencia-notas-musicales", "frecuencia-longitud-onda", "decibelios-sumar", "horas-musica-por-gb"],
    },
{
        "slug": "pintas-a-litros",
        "titulo": "Pintas, cuartos y tazas a mililitros y litros",
        "titulo_seo": "Convertir pintas a litros y mililitros: pinta americana e inglesa, cuartos y tazas",
        "categoria": "conversores",
        "descripcion": "Convierte pintas, cuartos de galón, tazas y onzas líquidas de EE. UU. y del Reino Unido a mililitros y litros, y al revés.",
        "palabras": ["pinta a litros", "cuantos ml tiene una pinta", "pinta inglesa ml", "pinta americana ml", "cuarto de galon a litros", "quart a litros", "pinta de cerveza ml", "pint to ml"],
        "intro": "Escribe la cantidad y elige su unidad. Ojo: la pinta inglesa (568 ml) es más grande que la americana (473 ml).",
        "campos": [
            {"id": "q", "etiqueta": "Cantidad", "valor": 1, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "ptuk", "opciones": [("ptuk", "Pintas del Reino Unido (imperiales)"), ("ptus", "Pintas de EE. UU. (líquidas)"), ("ptdry", "Pintas secas de EE. UU."), ("qtus", "Cuartos de galón de EE. UU."), ("qtuk", "Cuartos de galón del Reino Unido"), ("cup", "Tazas de EE. UU. (cup)"), ("ozus", "Onzas líquidas de EE. UU."), ("ozuk", "Onzas líquidas del Reino Unido"), ("ml", "Mililitros"), ("l", "Litros")]},
        ],
        "calculo": r"""
var ML = { ptuk: 568.26125, ptus: 473.176473, ptdry: 550.6104713575, qtus: 946.352946, qtuk: 1136.5225, cup: 236.5882365, ozus: 29.5735295625, ozuk: 28.4130625, ml: 1, l: 1000 };
var q = +v.q;
if (!(q > 0)) return "Pon una cantidad mayor que cero.";
var ml = q * ML[v.u];
return [["Mililitros", ml, "num"], ["Litros", ml / 1000, "num"], ["Pintas del Reino Unido", ml / ML.ptuk, "num"], ["Pintas de EE. UU.", ml / ML.ptus, "num"],
        ["Cuartos de galón de EE. UU.", ml / ML.qtus, "num"], ["Cuartos de galón del Reino Unido", ml / ML.qtuk, "num"], ["Tazas de EE. UU.", ml / ML.cup, "num"],
        ["Onzas líquidas de EE. UU.", ml / ML.ozus, "num"], ["Onzas líquidas del Reino Unido", ml / ML.ozuk, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las pintas, los cuartos y las tazas son fracciones del galón, pero el galón de EE. UU. (3,785 L) y el imperial del Reino Unido (4,546 L) no miden lo mismo, así que cada unidad tiene dos tamaños. Además, la pinta americana tiene 16 onzas y la inglesa, 20.</p>
<table><tr><th>Unidad</th><th>Mililitros</th></tr>
<tr><td>Pinta del Reino Unido (imperial)</td><td>568,26</td></tr>
<tr><td>Pinta líquida de EE. UU.</td><td>473,18</td></tr>
<tr><td>Pinta seca de EE. UU. (para frutas o grano)</td><td>550,61</td></tr>
<tr><td>Cuarto de galón de EE. UU. (quart)</td><td>946,35</td></tr>
<tr><td>Cuarto de galón del Reino Unido</td><td>1.136,52</td></tr>
<tr><td>Taza de EE. UU. (cup)</td><td>236,59</td></tr>
<tr><td>Onza líquida de EE. UU. / del Reino Unido</td><td>29,57 / 28,41</td></tr></table>
<code class="formula">mililitros = cantidad × mililitros de la unidad</code>
<h2>Ejemplo</h2>
<p>Una pinta de cerveza en un pub británico son <strong>568 ml</strong>, es decir, 1,2 pintas americanas. Medio litro son 0,88 pintas inglesas o 1,06 americanas.</p>
<h2>Cómo interpretarlo</h2>
<p>Si una receta o una etiqueta viene de EE. UU., usa las medidas americanas; si viene del Reino Unido, Irlanda o Australia, las imperiales (aunque en Australia la «taza» de cocina es de 250 ml). En los bares de Estados Unidos una «pint» suele ser un vaso de 16 onzas, unos 473 ml.</p>
""",
        "faq": [
            ("¿Cuántos ml tiene una pinta?", "Depende del país: la pinta inglesa o imperial tiene 568 ml y la americana, 473 ml."),
            ("¿Una pinta es medio litro?", "Casi: la pinta inglesa es algo más (568 ml) y la americana, algo menos (473 ml)."),
            ("¿Cuántos litros es un quart?", "Un cuarto de galón de EE. UU. son 0,946 litros, y el del Reino Unido, 1,137 litros."),
        ],
        "relacionadas": ["litros-galones", "onzas-gramos", "gramos-tazas-cocina", "mililitros-a-cucharadas"],
    },
    {
        "slug": "grados-baume-densidad",
        "titulo": "Grados Baumé a densidad y al revés",
        "titulo_seo": "Convertir grados Baumé (°Bé) a densidad relativa y peso específico, y al revés",
        "categoria": "conversores",
        "descripcion": "Convierte grados Baumé a densidad relativa (peso específico) y al revés, para líquidos más densos que el agua (ácidos, salmueras) o menos densos.",
        "palabras": ["grados baume", "baume a densidad", "densidad a grados baume", "convertir baume", "°be densidad", "escala baume", "baume acido sulfurico", "peso especifico baume"],
        "intro": "Elige si el líquido es más o menos denso que el agua, qué dato tienes y escríbelo. Para la densidad, pon la relativa al agua (por ejemplo, 1,20).",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de líquido", "tipo": "opciones", "valor": "pesado", "opciones": [("pesado", "Más denso que el agua (ácidos, salmueras, jarabes)"), ("ligero", "Menos denso que el agua (amoniaco, alcoholes, aceites)")]},
            {"id": "de", "etiqueta": "Tengo", "tipo": "opciones", "valor": "be", "opciones": [("be", "Grados Baumé (°Bé)"), ("sg", "Densidad relativa")]},
            {"id": "x", "etiqueta": "Valor", "valor": 20, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var x = +v.x, pes = v.t === "pesado", be, sg;
if (!(x >= 0)) return "Pon un valor válido.";
if (v.de === "be") {
  be = x;
  if (pes && be >= 145) return "En esta escala los grados Baumé tienen que ser menores de 145.";
  sg = pes ? 145 / (145 - be) : 140 / (130 + be);
} else {
  sg = x;
  if (!(sg > 0)) return "Pon una densidad mayor que cero.";
  if (pes && sg < 1) return "Esa densidad es menor que la del agua: elige «Menos denso que el agua».";
  if (!pes && sg > 1) return "Esa densidad es mayor que la del agua: elige «Más denso que el agua».";
  be = pes ? 145 - 145 / sg : 140 / sg - 130;
}
return [["Grados Baumé (°Bé)", be, "num"], ["Densidad relativa", sg, "num"], ["Densidad aproximada (kg/m³)", sg * 999.0, "num"], ["Kilos por litro", sg * 0.999, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La escala Baumé, ideada por el farmacéutico Antoine Baumé en el siglo XVIII, mide la densidad de un líquido con un areómetro. Tiene dos versiones, según el líquido sea más o menos denso que el agua. Con la escala americana (a 60 °F, unos 15,6 °C):</p>
<code class="formula">más densos que el agua: densidad relativa = 145 ÷ (145 − °Bé)<br>menos densos que el agua: densidad relativa = 140 ÷ (130 + °Bé)</code>
<p>En la escala para líquidos densos, el agua pura marca 0 °Bé; en la de líquidos ligeros, 10 °Bé. La densidad en kg/m³ se obtiene multiplicando por la del agua a esa temperatura (unos 999 kg/m³).</p>
<h2>Ejemplo</h2>
<p>Una salmuera de 20 °Bé tiene una densidad relativa de 145 ÷ 125 = <strong>1,16</strong>. El ácido sulfúrico concentrado, de 66 °Bé, llega a 145 ÷ 79 = 1,835. Un líquido ligero de 26 °Bé, como el amoniaco comercial, tiene 140 ÷ 156 = 0,897.</p>
<h2>Cómo interpretarlo</h2>
<p>Los grados Baumé siguen usándose en la industria química, en la fabricación de jabones, en conservas y en la elaboración del vino y el aceite. Algunos areómetros europeos antiguos usan un módulo de 144,3 en vez de 145, así que puede haber diferencias pequeñas. La densidad cambia con la temperatura: mide siempre a la temperatura de calibración del areómetro.</p>
""",
        "faq": [
            ("¿Cómo paso de grados Baumé a densidad?", "Para líquidos más densos que el agua, divide 145 entre (145 menos los grados Baumé). Para líquidos más ligeros, divide 140 entre (130 más los grados)."),
            ("¿Cuántos grados Baumé tiene el agua?", "0 °Bé en la escala de líquidos densos y 10 °Bé en la de líquidos ligeros."),
            ("¿Qué densidad tiene el ácido sulfúrico de 66 °Bé?", "Unos 1,835 de densidad relativa, es decir, alrededor de 1,83 kg por litro."),
        ],
        "relacionadas": ["grados-brix-densidad", "densidad-kg-m3-g-cm3", "grados-api-densidad", "litros-a-kilos"],
    },
    {
        "slug": "grados-plato-densidad-cerveza",
        "titulo": "Grados Plato a densidad y alcohol de la cerveza",
        "titulo_seo": "Convertir grados Plato a densidad (OG y FG) y calcular el alcohol de la cerveza casera",
        "categoria": "conversores",
        "descripcion": "Convierte grados Plato a densidad específica y al revés para la densidad inicial y final de la cerveza, y calcula el alcohol y la atenuación.",
        "palabras": ["grados plato", "plato a densidad", "densidad a plato", "og fg cerveza", "calcular alcohol cerveza casera", "atenuacion cerveza", "grados plato a sg", "densidad inicial cerveza"],
        "intro": "Elige en qué unidad mides y pon la densidad inicial (antes de fermentar) y la final. Si solo quieres convertir un valor, deja la final igual que la inicial.",
        "campos": [
            {"id": "u", "etiqueta": "Mis medidas están en", "tipo": "opciones", "valor": "p", "opciones": [("p", "Grados Plato (°P)"), ("sg", "Densidad específica (por ejemplo, 1,048)")]},
            {"id": "og", "etiqueta": "Densidad inicial (OG)", "valor": 12, "paso": "any", "min": 0},
            {"id": "fg", "etiqueta": "Densidad final (FG)", "valor": 2.5, "paso": "any", "min": 0},
        ],
        "calculo": r"""
function aSG(p) { return 1 + p / (258.6 - (p / 258.2) * 227.1); }
function aP(s) { return -616.868 + 1111.14 * s - 630.272 * s * s + 135.997 * s * s * s; }
var og = +v.og, fg = +v.fg, ogS, fgS;
if (v.u === "p") {
  if (!(og >= 0 && og < 40 && fg >= -5 && fg < 40)) return "Pon valores en grados Plato entre 0 y 40.";
  ogS = aSG(og); fgS = aSG(fg);
} else {
  if (!(og >= 0.98 && og < 1.2 && fg >= 0.98 && fg < 1.2)) return "Pon densidades entre 0,980 y 1,200.";
  ogS = og; fgS = fg;
}
if (fgS > ogS) return "La densidad final no puede ser mayor que la inicial.";
var abv = (ogS - fgS) * 131.25, aten = ogS > 1 ? (ogS - fgS) / (ogS - 1) * 100 : 0;
return [["Densidad inicial (SG)", ogS, "num"], ["Densidad inicial (°P)", aP(ogS), "num"], ["Densidad final (SG)", fgS, "num"], ["Densidad final (°P)", aP(fgS), "num"],
        ["Alcohol estimado (% vol)", abv, "num"], ["Atenuación aparente (%)", aten, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los cerveceros miden el azúcar del mosto con la densidad específica (SG, como 1,048) o con grados Plato (°P), que son los gramos de extracto por cada 100 gramos de mosto. Para pasar de una a otra se usan las fórmulas habituales de la ASBC (American Society of Brewing Chemists):</p>
<code class="formula">°P = −616,868 + 1.111,14 × SG − 630,272 × SG² + 135,997 × SG³<br>SG = 1 + °P ÷ (258,6 − 227,1 × °P ÷ 258,2)<br>alcohol (% vol) ≈ (OG − FG) × 131,25<br>atenuación aparente = (OG − FG) ÷ (OG − 1)</code>
<h2>Ejemplo</h2>
<p>Un mosto de 12 °P tiene una densidad de <strong>1,048</strong>. Si al final de la fermentación marca 2,5 °P (1,010), el alcohol estimado es (1,0484 − 1,0098) × 131,25 = 5,1 % vol, con una atenuación aparente del 80 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Como regla rápida, 1 °P equivale a unos 4 puntos de densidad (12 °P ≈ 1,048). La fórmula del alcohol es la más usada en cerveza casera y es fiable hasta un 6-8 %; para cervezas muy fuertes da algo menos de lo real. Si mides con refractómetro, la lectura final está falseada por el alcohol: necesita una corrección propia y no sirve tal cual en esta calculadora.</p>
""",
        "faq": [
            ("¿Cuánto es 12 grados Plato en densidad?", "Una densidad específica de unos 1,048."),
            ("¿Cómo se calcula el alcohol de una cerveza casera?", "Resta la densidad final a la inicial y multiplica por 131,25. Por ejemplo, de 1,050 a 1,010 salen unos 5,25 % vol."),
            ("¿Qué es la atenuación?", "El porcentaje del azúcar del mosto que la levadura ha fermentado. Las levaduras de cerveza suelen dejar una atenuación aparente de entre el 70 y el 85 %."),
        ],
        "relacionadas": ["grados-brix-densidad", "grados-proof-alcohol", "grados-baume-densidad", "densidad-kg-m3-g-cm3"],
    },
    {
        "slug": "consumo-coche-electrico-unidades",
        "titulo": "Consumo del coche eléctrico: kWh/100 km, km/kWh y MPGe",
        "titulo_seo": "Convertir el consumo del coche eléctrico: kWh/100 km, Wh/km, km/kWh, mi/kWh y MPGe",
        "categoria": "conversores",
        "descripcion": "Convierte el consumo de un coche eléctrico entre kWh/100 km, Wh/km, km/kWh, millas por kWh, kWh/100 mi y MPGe, con el coste cada 100 km.",
        "palabras": ["kwh/100km a km/kwh", "consumo coche electrico", "mpge a kwh/100km", "wh/km a kwh/100km", "millas por kwh", "convertir consumo electrico", "mi/kwh a kwh/100km"],
        "intro": "Escribe el consumo en la unidad que te da el coche o la ficha técnica. Si pones el precio de la luz, te decimos también lo que cuesta recorrer 100 km.",
        "campos": [
            {"id": "x", "etiqueta": "Consumo", "valor": 17, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Está en", "tipo": "opciones", "valor": "k100", "opciones": [("k100", "kWh/100 km"), ("whkm", "Wh/km"), ("kmk", "km/kWh"), ("mik", "Millas por kWh (mi/kWh)"), ("k100mi", "kWh/100 millas"), ("mpge", "MPGe (millas por galón equivalente, EE. UU.)")]},
            {"id": "p", "etiqueta": "Precio de la luz (opcional)", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var x = +v.x, p = +v.p, MI = 1.609344, e;
if (!(x > 0)) return "Pon un consumo mayor que cero.";
if (v.u === "k100") e = x / 100; else if (v.u === "whkm") e = x / 1000; else if (v.u === "kmk") e = 1 / x;
else if (v.u === "mik") e = 1 / (x * MI); else if (v.u === "k100mi") e = x / 100 / MI; else e = 33.705 / x / MI;
var r = [["kWh/100 km", e * 100, "num"], ["Wh/km", e * 1000, "num"], ["km/kWh", 1 / e, "num"], ["Millas por kWh", 1 / (e * MI), "num"],
         ["kWh/100 millas", e * MI * 100, "num"], ["MPGe (EE. UU.)", 33.705 / (e * MI), "num"]];
if (p > 0) r.push(["Coste cada 100 km (€)", e * 100 * p, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En Europa el consumo de un coche eléctrico se da en kWh/100 km (o en Wh/km), igual que el de gasolina se da en litros a los 100 km: cuanto más bajo, mejor. Muchos coches muestran en cambio la eficiencia en km/kWh o, en EE. UU., en millas por kWh. La agencia de medio ambiente de EE. UU. (EPA) usa además el MPGe, las millas que haría con la energía de un galón de gasolina, que equivale a 33,705 kWh:</p>
<code class="formula">Wh/km = kWh/100 km × 10 · km/kWh = 100 ÷ kWh/100 km<br>mi/kWh = km/kWh ÷ 1,609344<br>MPGe = 33,705 ÷ kWh por milla</code>
<h2>Ejemplo</h2>
<p>Un coche que gasta 17 kWh/100 km consume 170 Wh/km y recorre <strong>5,88 km por kWh</strong> (3,66 millas por kWh). En unidades americanas son 27,4 kWh/100 millas y 123 MPGe. Con la luz a 0,15 €/kWh, cada 100 km cuestan 2,55 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Un eléctrico compacto suele gastar de 14 a 18 kWh/100 km en uso mixto; los SUV grandes, de 20 a 25. El consumo que marca el coche no incluye las pérdidas de la carga (de un 10 a un 15 % en un enchufe de casa), así que la energía que pagas es algo mayor. El frío, la autopista y la calefacción lo suben bastante.</p>
""",
        "faq": [
            ("¿Cómo paso de kWh/100 km a km/kWh?", "Divide 100 entre el consumo. Por ejemplo, 20 kWh/100 km son 5 km por kWh."),
            ("¿Qué es el MPGe?", "Es la unidad de eficiencia de la EPA de EE. UU.: las millas que recorre un coche eléctrico con 33,705 kWh, la energía de un galón de gasolina."),
            ("¿Cuánto gasta un coche eléctrico a los 100 km?", "Entre 14 y 25 kWh según el tamaño y el uso. Con la luz a 0,15 €/kWh, de 2,1 a 3,75 € cada 100 km."),
        ],
        "relacionadas": ["consumo-l100km-a-kml", "mpg-a-l100km", "wh-a-mah", "kw-a-cv"],
    },
{
        "slug": "pies-tablares-madera",
        "titulo": "Pies tablares de madera a metros cúbicos",
        "titulo_seo": "Pies tablares (board feet) a metros cúbicos y al revés, con el precio de la madera",
        "categoria": "conversores",
        "descripcion": "Calcula los pies tablares (board feet) de unas tablas por sus medidas, pásalos a metros cúbicos o al revés y saca el precio según el €/m³.",
        "palabras": ["pies tablares", "board feet a m3", "pie tablar a metro cubico", "calcular pies tablares", "cuantos pies tablares tiene un metro cubico", "pt madera", "board foot"],
        "intro": "Elige si quieres calcular los pies tablares de unas tablas por sus medidas o convertir una cantidad ya hecha. Si pones el precio por metro cúbico, te sale el coste.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres hacer", "tipo": "opciones", "valor": "med", "opciones": [("med", "Calcular por las medidas de las tablas"), ("bf", "Pasar pies tablares a m³"), ("m3", "Pasar m³ a pies tablares")]},
            {"id": "g", "etiqueta": "Grosor", "valor": 2, "paso": "any", "min": 0, "unidad": "pulgadas", "segun": {"modo": {"med": "Grosor", "bf": None, "m3": None}}},
            {"id": "a", "etiqueta": "Ancho", "valor": 6, "paso": "any", "min": 0, "unidad": "pulgadas", "segun": {"modo": {"med": "Ancho", "bf": None, "m3": None}}},
            {"id": "l", "etiqueta": "Largo", "valor": 10, "paso": "any", "min": 0, "unidad": "pies", "segun": {"modo": {"med": "Largo", "bf": None, "m3": None}}},
            {"id": "n", "etiqueta": "Número de tablas", "valor": 1, "paso": 1, "min": 1, "segun": {"modo": {"med": "Número de tablas", "bf": None, "m3": None}}},
            {"id": "x", "etiqueta": "Cantidad", "valor": 100, "paso": "any", "min": 0, "segun": {"modo": {"med": None, "bf": "Pies tablares", "m3": "Metros cúbicos"}}},
            {"id": "p", "etiqueta": "Precio de la madera (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/m³"},
        ],
        "calculo": r"""
var BF = 0.0023597372, bf;
if (v.modo === "med") {
  var g = +v.g, a = +v.a, l = +v.l, n = +v.n;
  if (!(g > 0 && a > 0 && l > 0 && n >= 1)) return "Pon el grosor, el ancho, el largo y el número de tablas.";
  bf = g * a * l / 12 * n;
} else {
  var x = +v.x;
  if (!(x > 0)) return "Pon una cantidad mayor que cero.";
  bf = v.modo === "bf" ? x : x / BF;
}
var m3 = bf * BF, r = [["Pies tablares", bf, "num"], ["Metros cúbicos", m3, "num"], ["Litros (dm³)", m3 * 1000, "num"]];
if (+v.p > 0) { r.push(["Precio total", m3 * v.p, "eur"]); r.push(["Precio por pie tablar", BF * v.p, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El pie tablar (board foot, «BF» o «pt») es la unidad de volumen con la que se vende la madera en EE. UU., Canadá y buena parte de Latinoamérica. Equivale a una tabla de 1 pulgada de grueso, 12 pulgadas de ancho y 1 pie de largo, es decir, 144 pulgadas cúbicas o 2,36 litros:</p>
<code class="formula">pies tablares = grosor (pulg.) × ancho (pulg.) × largo (pies) ÷ 12 × tablas<br>1 pie tablar = 0,0023597 m³ · 1 m³ = 423,78 pies tablares</code>
<h2>Ejemplo</h2>
<p>Una tabla de 2 × 6 pulgadas y 10 pies de largo tiene 2 × 6 × 10 ÷ 12 = <strong>10 pies tablares</strong>, que son 0,0236 m³ (23,6 litros). Con la madera a 600 €/m³, esa tabla cuesta unos 14,16 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Se usan las medidas nominales con las que se vende la tabla, no las reales tras cepillarla (una «2 × 4» suele medir 1,5 × 3,5 pulgadas). Si comparas precios de un aserradero que vende en pies tablares con otro que vende por metro cúbico, pásalo todo a la misma unidad. Si mides en centímetros, convierte antes: 1 pulgada son 2,54 cm y 1 pie, 30,48 cm.</p>
""",
        "faq": [
            ("¿Cuántos pies tablares tiene un metro cúbico?", "Unos 423,78 pies tablares."),
            ("¿Cómo se calculan los pies tablares de una tabla?", "Multiplica el grosor y el ancho en pulgadas por el largo en pies y divide entre 12."),
            ("¿Cuánto mide un pie tablar?", "Es el volumen de una tabla de 1 pulgada × 12 pulgadas × 1 pie: 144 pulgadas cúbicas, unos 2,36 litros."),
        ],
        "relacionadas": ["metros-cubicos-litros", "pulgadas-a-milimetros", "pies-cubicos-a-litros", "cm-pulgadas"],
    },
    {
        "slug": "grados-oechsle-densidad",
        "titulo": "Grados Oechsle a densidad, Brix y alcohol probable",
        "titulo_seo": "Grados Oechsle del mosto a densidad, grados Brix y alcohol probable del vino",
        "categoria": "conversores",
        "descripcion": "Convierte los grados Oechsle del mosto a densidad y grados Brix, o al revés, y estima el azúcar por litro y el alcohol probable del vino.",
        "palabras": ["grados oechsle", "oechsle a brix", "oechsle a densidad", "alcohol probable mosto", "grado probable vino", "densidad del mosto", "brix a oechsle", "azucar del mosto"],
        "intro": "Elige en qué unidad has medido el mosto (con el mostímetro, el densímetro o el refractómetro) y pon la lectura a 20 °C.",
        "campos": [
            {"id": "u", "etiqueta": "Mi medida está en", "tipo": "opciones", "valor": "oe", "opciones": [("oe", "Grados Oechsle (°Oe)"), ("sg", "Densidad (por ejemplo, 1,080)"), ("bx", "Grados Brix (°Bx)")]},
            {"id": "x", "etiqueta": "Lectura", "valor": 80, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var x = +v.x, sg;
if (v.u === "oe") { if (!(x >= 0 && x <= 200)) return "Pon entre 0 y 200 grados Oechsle."; sg = 1 + x / 1000; }
else if (v.u === "sg") { if (!(x >= 1 && x <= 1.2)) return "Pon una densidad entre 1,000 y 1,200."; sg = x; }
else { if (!(x >= 0 && x <= 45)) return "Pon entre 0 y 45 grados Brix."; sg = 1 + x / (258.6 - (x / 258.2) * 227.1); }
var oe = (sg - 1) * 1000;
var bx = ((182.4601 * sg - 775.6821) * sg + 1262.7794) * sg - 669.5622;
var az = Math.max(0, oe * 2.66 - 30);
return [["Grados Oechsle", oe, "num"], ["Densidad", sg, "num"], ["Grados Brix", Math.max(0, bx), "num"],
        ["Azúcar aproximado (g/L)", az, "num"], ["Alcohol probable (% vol)", az / 16.83, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los grados Oechsle son la forma alemana y suiza de dar la densidad del mosto: los gramos que pesa un litro de mosto por encima de un litro de agua. Un mosto de densidad 1,080 tiene 80 °Oe. Los grados Brix miden el porcentaje de sólidos disueltos, casi todo azúcar. Para estimar el alcohol se calcula primero el azúcar del mosto con la regla práctica alemana y se divide entre 16,83 g/L, el azúcar que hace falta para obtener 1 % vol de alcohol:</p>
<code class="formula">°Oe = (densidad − 1) × 1.000<br>Brix = ((182,4601 × d − 775,6821) × d + 1.262,7794) × d − 669,5622<br>azúcar (g/L) ≈ °Oe × 2,66 − 30<br>alcohol probable (% vol) ≈ azúcar ÷ 16,83</code>
<h2>Ejemplo</h2>
<p>Un mosto de 80 °Oe tiene una densidad de 1,080 y unos 19,3 °Brix. Su azúcar ronda los 80 × 2,66 − 30 = 183 g/L, así que el vino podría llegar a <strong>10,9 % vol</strong> si fermenta todo el azúcar.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: el azúcar real depende de la variedad y de los ácidos y otras sustancias del mosto, y la levadura no siempre lo fermenta todo. La lectura tiene que estar hecha a 20 °C o corregida por temperatura. Si mides con refractómetro, la conversión de Brix a densidad sirve para el mosto, pero no para el vino ya fermentado, porque el alcohol falsea la lectura.</p>
""",
        "faq": [
            ("¿Cuántos grados Brix son 80 grados Oechsle?", "Unos 19,3 °Brix, que equivalen a una densidad de 1,080."),
            ("¿Cómo se pasa de Oechsle a densidad?", "Divide los grados Oechsle entre 1.000 y suma 1: 90 °Oe son una densidad de 1,090."),
            ("¿Cuánto alcohol dará mi mosto?", "Como orientación, un mosto de 80 °Oe puede dar cerca del 11 % vol, y uno de 90 °Oe, unos 12,4 % vol, si fermenta todo el azúcar."),
        ],
        "relacionadas": ["grados-brix-densidad", "grados-baume-densidad", "grados-plato-densidad-cerveza", "densidad-kg-m3-g-cm3"],
    },
    {
        "slug": "galgas-chapa-a-milimetros",
        "titulo": "Galga de chapa a milímetros (acero, galvanizado y aluminio)",
        "titulo_seo": "Galga de chapa a milímetros: tabla de calibres de acero, acero galvanizado y aluminio",
        "categoria": "conversores",
        "descripcion": "Pasa el calibre o galga de una chapa de acero, acero galvanizado o aluminio a milímetros y pulgadas, con el peso por metro cuadrado.",
        "palabras": ["galga a mm", "calibre chapa mm", "calibre 18 en mm", "galga chapa acero", "calibre lamina galvanizada", "gauge a milimetros", "espesor chapa calibre", "calibre aluminio mm"],
        "intro": "Elige el material y el número de galga (calibre). Cuanto más alto es el número, más fina es la chapa.",
        "campos": [
            {"id": "m", "etiqueta": "Material", "tipo": "opciones", "valor": "ac", "opciones": [("ac", "Acero (chapa negra o laminada)"), ("gal", "Acero galvanizado"), ("al", "Aluminio")]},
            {"id": "g", "etiqueta": "Galga o calibre", "valor": 18, "paso": 1, "min": 3, "max": 30},
        ],
        "calculo": r"""
var ac = {3:0.2391,4:0.2242,5:0.2092,6:0.1943,7:0.1793,8:0.1644,9:0.1495,10:0.1345,11:0.1196,12:0.1046,13:0.0897,14:0.0747,15:0.0673,16:0.0598,17:0.0538,18:0.0478,19:0.0418,20:0.0359,21:0.0329,22:0.0299,23:0.0269,24:0.0239,25:0.0209,26:0.0179,27:0.0164,28:0.0149,29:0.0135,30:0.0120};
var gal = {8:0.1681,9:0.1532,10:0.1382,11:0.1233,12:0.1084,13:0.0934,14:0.0785,15:0.0710,16:0.0635,17:0.0575,18:0.0516,19:0.0456,20:0.0396,21:0.0366,22:0.0336,23:0.0306,24:0.0276,25:0.0247,26:0.0217,27:0.0202,28:0.0187,29:0.0172,30:0.0157};
var g = Math.round(+v.g), pul;
if (!(g >= 3 && g <= 30)) return "Pon una galga entre 3 y 30.";
if (v.m === "ac") pul = ac[g];
else if (v.m === "gal") { pul = gal[g]; if (!pul) return "La tabla de chapa galvanizada empieza en la galga 8."; }
else pul = 0.005 * Math.pow(92, (36 - g) / 39);
var mm = pul * 25.4, dens = v.m === "al" ? 2.7 : 7.85;
return [["Espesor (mm)", mm, "num"], ["Espesor (pulgadas)", pul, "num"], ["Peso aproximado por m² (kg)", mm * dens, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La galga (gauge o calibre) es la forma tradicional de dar el espesor de la chapa en EE. UU. y en muchos países de Latinoamérica. No es una medida lineal: cada material tiene su propia tabla. Para el acero se usa la Manufacturers' Standard Gauge; la chapa galvanizada tiene una tabla algo más gruesa porque incluye la capa de zinc, y el aluminio sigue la escala Brown &amp; Sharpe (la misma que el AWG de los cables):</p>
<code class="formula">aluminio: espesor (pulg.) = 0,005 × 92^((36 − galga) ÷ 39)<br>mm = pulgadas × 25,4<br>peso (kg/m²) = mm × densidad (7,85 acero, 2,70 aluminio)</code>
<h2>Ejemplo</h2>
<p>Una chapa de acero de galga 18 mide 0,0478 pulgadas, es decir, <strong>1,21 mm</strong>, y pesa unos 9,5 kg por metro cuadrado. La misma galga en galvanizado son 1,31 mm, y en aluminio, 1,02 mm.</p>
<h2>Cómo interpretarlo</h2>
<p>Los espesores son nominales; cada fabricante tiene sus tolerancias, así que si el espesor es crítico pide la medida en milímetros o mídela con un calibre. El acero inoxidable se suele vender con una tabla muy parecida a la del acero. En Europa la chapa se pide directamente en milímetros (0,8, 1, 1,2, 1,5 mm…).</p>
""",
        "faq": [
            ("¿Cuántos milímetros tiene una chapa calibre 18?", "En acero, unos 1,21 mm; en acero galvanizado, 1,31 mm, y en aluminio, 1,02 mm."),
            ("¿Qué calibre es una chapa de 1 mm?", "En acero, entre la galga 19 (1,06 mm) y la 20 (0,91 mm)."),
            ("¿Por qué un número de galga más alto es más fino?", "Porque la escala viene del número de pasadas por la laminadora o la hilera: cuantas más pasadas, más fina sale la chapa."),
        ],
        "relacionadas": ["pulgadas-a-milimetros", "awg-a-mm2", "cm-pulgadas", "pulgadas-tuberia-a-milimetros"],
    },
{
        "slug": "medidas-antiguas-castellanas",
        "titulo": "Medidas antiguas castellanas a metros: varas, pies, leguas y brazas",
        "titulo_seo": "Conversor de medidas antiguas de longitud: vara castellana, pie, pulgada, palmo, legua y braza a metros",
        "categoria": "conversores",
        "descripcion": "Pasa varas castellanas, pies, pulgadas, palmos, pasos, brazas y leguas a metros y kilómetros, y entre ellas, con las equivalencias oficiales de 1852.",
        "palabras": ["vara castellana en metros", "cuanto mide una vara", "legua en km", "braza en metros", "pie castellano metros", "medidas antiguas españolas", "palmo en cm", "cuantos metros tiene una legua"],
        "intro": "Elige la medida antigua y pon la cantidad. Se usa la vara de Burgos o castellana, la medida oficial en Castilla hasta que llegó el sistema métrico, y sus divisiones. En otras regiones y en América había varas algo distintas.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 1, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Medida", "tipo": "opciones", "valor": "vara",
             "opciones": [("vara", "Vara castellana"), ("pie", "Pie castellano"), ("pulg", "Pulgada castellana"), ("palmo", "Palmo"),
                          ("paso", "Paso (5 pies)"), ("braza", "Braza (2 varas)"), ("legua", "Legua legal (20.000 pies)")]},
        ],
        "calculo": r"""
var x = +v.x;
if (!(x >= 0)) return "Pon una cantidad positiva.";
var vara = 0.835905;
var m = {vara: vara, pie: vara / 3, pulg: vara / 36, palmo: vara / 4, paso: vara * 5 / 3, braza: vara * 2, legua: vara / 3 * 20000};
var f = m[v.u]; if (!f) return "Elige una medida.";
var met = x * f;
return [["Metros", met, "num"], ["Centímetros", met * 100, "num"], ["Kilómetros", met / 1000, "num"],
        ["Varas castellanas", met / vara, "num"], ["Pies castellanos", met / m.pie, "num"],
        ["Brazas", met / m.braza, "num"], ["Leguas", met / m.legua, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La base es la <strong>vara castellana o de Burgos, de 0,835905 metros</strong>, según las tablas oficiales de equivalencias con el sistema métrico publicadas en España en 1852, tras la ley de pesas y medidas de 1849. Las demás medidas son fracciones o múltiplos de la vara:</p>
<code class="formula">1 vara = 3 pies = 4 palmos = 36 pulgadas = 0,835905 m<br>1 pie = 0,278635 m · 1 pulgada = 2,322 cm · 1 palmo = 20,9 cm<br>1 paso = 5 pies = 1,393 m · 1 braza = 2 varas = 1,672 m<br>1 legua = 20.000 pies = 5.572,7 m</code>
<h2>Ejemplo</h2>
<p>Una finca de 100 varas de fondo mide 100 × 0,835905 = <strong>83,59 metros</strong>. Un camino de 3 leguas son unos <strong>16,7 km</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Estas son las medidas de Castilla, que se usan para leer escrituras, planos y textos antiguos. Otros reinos y provincias tenían las suyas: la vara de Aragón (unos 0,772 m), la de Valencia (0,906 m) o la cana catalana (1,555 m), y en América muchas varas locales, como la mexicana, de unos 0,838 m. A lo largo de la historia se usaron otras leguas, más largas o más cortas. Si el documento es de otra región, comprueba qué medida se usaba allí.</p>
""",
        "faq": [
            ("¿Cuánto mide una vara castellana?", "0,835905 metros, unos 83,6 cm."),
            ("¿Cuántos kilómetros tiene una legua?", "La legua legal castellana de 20.000 pies mide 5.572,7 metros, unos 5,6 km."),
            ("¿Cuánto mide una braza?", "Una braza son 2 varas castellanas, unos 1,67 metros. Se usaba sobre todo para medir profundidades en el mar."),
        ],
        "relacionadas": ["fanegas-a-hectareas", "yardas-a-metros", "pulgadas-a-milimetros", "km-millas"],
    },
{
        "slug": "arrobas-a-kilos",
        "titulo": "Arrobas a kilos: arrobas, quintales, libras y onzas castellanas",
        "titulo_seo": "Conversor de arrobas a kilos y de pesos antiguos castellanos: quintal, libra, onza y adarme",
        "categoria": "conversores",
        "descripcion": "Pasa arrobas, quintales, libras, onzas y adarmes castellanos a kilos y gramos, y entre ellos, con las equivalencias oficiales de 1852.",
        "palabras": ["arroba en kilos", "cuantos kilos tiene una arroba", "arrobas a kg", "quintal castellano kilos", "libra castellana gramos", "onza castellana gramos", "pesos antiguos españoles", "arroba de aceitunas"],
        "intro": "Elige la medida antigua de peso y pon la cantidad. Se usa la libra castellana, la oficial en Castilla antes del sistema métrico, y sus múltiplos y divisiones.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 1, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Medida", "tipo": "opciones", "valor": "arroba",
             "opciones": [("arroba", "Arroba (25 libras)"), ("quintal", "Quintal (4 arrobas)"), ("libra", "Libra castellana"),
                          ("onza", "Onza (1/16 de libra)"), ("adarme", "Adarme (1/16 de onza)"), ("kg", "Kilos (de kilos a medidas antiguas)")]},
        ],
        "calculo": r"""
var x = +v.x;
if (!(x >= 0)) return "Pon una cantidad positiva.";
var lb = 0.4600930;
var m = {arroba: lb * 25, quintal: lb * 100, libra: lb, onza: lb / 16, adarme: lb / 256, kg: 1};
var f = m[v.u]; if (!f) return "Elige una medida.";
var kg = x * f;
return [["Kilos", kg, "num"], ["Gramos", kg * 1000, "num"], ["Arrobas", kg / m.arroba, "num"],
        ["Quintales", kg / m.quintal, "num"], ["Libras castellanas", kg / lb, "num"], ["Onzas castellanas", kg / m.onza, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La base es la <strong>libra castellana, de 460,093 gramos</strong>, según las tablas oficiales de equivalencias con el sistema métrico publicadas en España en 1852. Las demás medidas son múltiplos o fracciones de la libra:</p>
<code class="formula">1 quintal = 4 arrobas = 100 libras = 46,009 kg<br>1 arroba = 25 libras = 11,502 kg<br>1 libra = 16 onzas = 460,093 g<br>1 onza = 16 adarmes = 28,756 g · 1 adarme = 1,797 g</code>
<h2>Ejemplo</h2>
<p>Una cosecha de 40 arrobas de aceitunas son 40 × 11,502 = <strong>460 kg</strong>. Y 100 kg son unas 8,7 arrobas.</p>
<h2>Cómo interpretarlo</h2>
<p>En el campo todavía se habla de arrobas, a menudo redondeadas a 11,5 kg (en algunas zonas, a 12,5 kg). Ojo: para los líquidos había arrobas de volumen distintas, que no son de peso: la arroba de vino de unos 16,1 litros y la de aceite de unos 12,6 litros. La onza castellana (28,76 g) tampoco es la onza inglesa (28,35 g) ni la onza troy de los metales preciosos (31,10 g).</p>
""",
        "faq": [
            ("¿Cuántos kilos tiene una arroba?", "La arroba castellana pesa 11,502 kg. En el campo se suele redondear a 11,5 kg."),
            ("¿Cuántos kilos tiene un quintal?", "El quintal castellano son 4 arrobas, unos 46 kg. No es el quintal métrico, que son 100 kg."),
            ("¿Cuántos gramos tiene una libra castellana?", "460,093 gramos, algo más que la libra inglesa actual, de 453,59 gramos."),
        ],
        "relacionadas": ["medidas-antiguas-castellanas", "kg-libras", "onzas-gramos", "fanegas-a-hectareas"],
    },
    {
        "slug": "azumbres-cantaras-a-litros",
        "titulo": "Azumbres, cántaras y cuartillos a litros (vino y aceite)",
        "titulo_seo": "Conversor de medidas antiguas de líquidos: azumbre, cántara, cuartillo y arroba de aceite a litros",
        "categoria": "conversores",
        "descripcion": "Pasa cántaras, azumbres, cuartillos y copas de vino, y arrobas y libras de aceite, a litros, con las equivalencias oficiales castellanas de 1852.",
        "palabras": ["azumbre en litros", "cuantos litros tiene una cantara", "cuartillo de vino litros", "arroba de aceite litros", "cantara de vino", "medidas antiguas de liquidos", "cuanto es un azumbre", "arroba de vino litros"],
        "intro": "Elige la medida antigua y pon la cantidad. El vino y los demás líquidos se medían en cántaras (o arrobas de vino) y sus divisiones; el aceite tenía su propia arroba, más pequeña. Se usan las medidas de Castilla.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 1, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Medida", "tipo": "opciones", "valor": "azumbre",
             "opciones": [("cantara", "Cántara o arroba de vino (8 azumbres)"), ("azumbre", "Azumbre (4 cuartillos)"), ("cuartillo", "Cuartillo de vino"),
                          ("copa", "Copa (1/4 de cuartillo)"), ("arrobaac", "Arroba de aceite (25 libras)"), ("libraac", "Libra de aceite"),
                          ("panilla", "Panilla (1/4 de libra de aceite)"), ("l", "Litros (de litros a medidas antiguas)")]},
        ],
        "calculo": r"""
var x = +v.x;
if (!(x >= 0)) return "Pon una cantidad positiva.";
var c = 16.133, a = 12.563;
var m = {cantara: c, azumbre: c / 8, cuartillo: c / 32, copa: c / 128, arrobaac: a, libraac: a / 25, panilla: a / 100, l: 1};
var f = m[v.u]; if (!f) return "Elige una medida.";
var l = x * f;
return [["Litros", l, "num"], ["Cántaras o arrobas de vino", l / c, "num"], ["Azumbres", l / m.azumbre, "num"],
        ["Cuartillos de vino", l / m.cuartillo, "num"], ["Arrobas de aceite", l / a, "num"], ["Libras de aceite", l / m.libraac, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan las equivalencias de las tablas oficiales publicadas en España en 1852, tras la ley de pesas y medidas de 1849. Para el vino y los líquidos en general la base es la <strong>cántara o arroba de vino, de 16,133 litros</strong>, que se divide en 8 azumbres; para el aceite, la <strong>arroba de aceite, de 12,563 litros</strong>, que se divide en 25 libras:</p>
<code class="formula">1 cántara = 8 azumbres = 32 cuartillos = 128 copas = 16,133 l<br>1 azumbre = 2,017 l · 1 cuartillo = 0,504 l · 1 copa = 0,126 l<br>1 arroba de aceite = 25 libras = 100 panillas = 12,563 l<br>1 libra de aceite = 0,503 l · 1 panilla = 0,126 l</code>
<h2>Ejemplo</h2>
<p>Una tinaja de 40 cántaras de vino tiene 40 × 16,133 = <strong>645 litros</strong>. Un azumbre de vino son algo más de 2 litros, y un cuartillo, medio litro.</p>
<h2>Cómo interpretarlo</h2>
<p>Las arrobas de líquidos son medidas de volumen, no de peso: la arroba de peso (11,5 kg) es otra cosa. Cada región tenía sus medidas: en Cataluña, Aragón, Valencia o Andalucía la cántara y el cántaro podían ser bastante distintos, y en muchos pueblos se usaban cántaros locales. Si lees un documento de otra zona, comprueba qué medida se usaba allí.</p>
""",
        "faq": [
            ("¿Cuántos litros tiene un azumbre?", "Un azumbre castellano son unos 2,02 litros: la octava parte de una cántara de vino."),
            ("¿Cuántos litros tiene una cántara?", "La cántara o arroba de vino castellana tiene 16,133 litros. En otras regiones había cántaras de otros tamaños."),
            ("¿Cuántos litros tiene una arroba de aceite?", "La arroba de aceite castellana tiene 12,563 litros, que pesan unos 11,5 kg, más o menos lo mismo que una arroba de peso."),
        ],
        "relacionadas": ["arrobas-a-kilos", "medidas-antiguas-castellanas", "litros-galones", "pintas-a-litros"],
    },
    {
        "slug": "celemines-fanegas-grano-a-litros",
        "titulo": "Fanegas y celemines de grano a litros y kilos",
        "titulo_seo": "Conversor de fanegas, celemines y cuartillos de grano a litros y kilos de trigo, cebada o avena",
        "categoria": "conversores",
        "descripcion": "Pasa cahíces, fanegas, celemines y cuartillos de grano a litros y a kilos aproximados de trigo, cebada, centeno, avena o maíz.",
        "palabras": ["fanega de trigo kilos", "cuantos kilos tiene una fanega", "celemin en litros", "fanega en litros", "cuartillo de grano", "fanega de cebada kilos", "medidas antiguas de grano", "cahiz en litros"],
        "intro": "Elige la medida y el grano y pon la cantidad. La fanega castellana es una medida de volumen para el grano, así que los kilos cambian según el cereal. Si buscas la fanega como medida de tierra, usa el conversor de fanegas a hectáreas.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 1, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Medida", "tipo": "opciones", "valor": "fanega",
             "opciones": [("cahiz", "Cahíz (12 fanegas)"), ("fanega", "Fanega (12 celemines)"), ("cuartilla", "Cuartilla (1/4 de fanega)"),
                          ("celemin", "Celemín (4 cuartillos)"), ("cuartillo", "Cuartillo de grano"), ("l", "Litros (de litros a medidas antiguas)")]},
            {"id": "g", "etiqueta": "Grano", "tipo": "opciones", "valor": "trigo",
             "opciones": [("trigo", "Trigo"), ("centeno", "Centeno"), ("maiz", "Maíz"), ("cebada", "Cebada"), ("avena", "Avena")]},
        ],
        "calculo": r"""
var x = +v.x;
if (!(x >= 0)) return "Pon una cantidad positiva.";
var fa = 55.501, BU = 35.2391, LB = 0.45359237;
var lb = {trigo: 60, centeno: 56, maiz: 56, cebada: 48, avena: 32}[v.g];
if (!lb) return "Elige el grano.";
var dens = lb * LB / BU;
var m = {cahiz: fa * 12, fanega: fa, cuartilla: fa / 4, celemin: fa / 12, cuartillo: fa / 48, l: 1};
var f = m[v.u]; if (!f) return "Elige una medida.";
var l = x * f;
return [["Litros", l, "num"], ["Kilos aproximados de grano", l * dens, "num"], ["Fanegas", l / fa, "num"],
        ["Celemines", l / m.celemin, "num"], ["Cuartillos de grano", l / m.cuartillo, "num"], ["Kilos por fanega de este grano", fa * dens, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La base es la <strong>fanega castellana de grano, de 55,501 litros</strong>, según las tablas oficiales de equivalencias publicadas en España en 1852. Sus múltiplos y divisiones son:</p>
<code class="formula">1 cahíz = 12 fanegas = 666,01 l<br>1 fanega = 4 cuartillas = 12 celemines = 48 cuartillos = 55,501 l<br>1 celemín = 4,625 l · 1 cuartillo = 1,156 l<br>kilos = litros × densidad del grano</code>
<p>Para pasar a kilos se usa la densidad que sale de los pesos estándar por bushel del USDA: unos 0,77 kg por litro el trigo, 0,72 el centeno y el maíz, 0,62 la cebada y 0,41 la avena.</p>
<h2>Ejemplo</h2>
<p>Una fanega de trigo son 55,5 litros, que pesan unos 55,5 × 0,772 = <strong>42,9 kg</strong>. Una fanega de cebada pesa unos 34 kg, y una de avena, unos 23 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Los kilos son aproximados: el peso real depende de la humedad, la variedad y lo limpio que esté el grano. En el campo se solía contar la fanega de trigo como unos 43-44 kg. Había fanegas locales distintas de la castellana (en Aragón, Cataluña o Galicia) y en América la fanega variaba mucho de un país a otro.</p>
""",
        "faq": [
            ("¿Cuántos kilos tiene una fanega de trigo?", "Unos 43 kg. La fanega castellana es un volumen de 55,5 litros, y el trigo pesa unos 0,77 kg por litro."),
            ("¿Cuántos litros tiene un celemín?", "Un celemín castellano son unos 4,6 litros: la doceava parte de una fanega."),
            ("¿Es lo mismo la fanega de grano que la fanega de tierra?", "No. La fanega de tierra es una superficie: la que se sembraba con una fanega de grano. La de marco real de Castilla son unos 6.440 m²."),
        ],
        "relacionadas": ["fanegas-a-hectareas", "bushels-a-kilos", "arrobas-a-kilos", "azumbres-cantaras-a-litros"],
    },
{
        "slug": "onzas-liquidas-a-mililitros",
        "titulo": "Conversor de onzas líquidas a mililitros",
        "titulo_seo": "Onzas líquidas (fl oz) a mililitros: EE. UU. y Reino Unido",
        "categoria": "conversores",
        "descripcion": "Convierte onzas líquidas de EE. UU. o del Reino Unido (fl oz) a mililitros y al revés. 1 fl oz de EE. UU. son 29,57 ml.",
        "palabras": ["onzas liquidas a ml", "fl oz a ml", "cuantos ml es una onza", "onza liquida mililitros", "oz a ml", "ml a onzas", "fl oz uk"],
        "intro": "Escribe la cantidad y elige en qué unidad está. La onza líquida de Estados Unidos y la del Reino Unido no son iguales: si no sabes cuál es, en etiquetas de EE. UU. y recetas americanas es la primera.",
        "campos": [
            {"id": "x", "etiqueta": "Cantidad", "valor": 12, "paso": "any", "min": 0},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "us", "opciones": [("us", "Onzas líquidas de EE. UU. (US fl oz)"), ("uk", "Onzas líquidas del Reino Unido (UK fl oz)"), ("ml", "Mililitros (ml)")]},
        ],
        "calculo": r"""
var US = 29.5735295625, UK = 28.4130625, x = +v.x;
if (!(x >= 0)) return "Escribe una cantidad.";
var ml = v.de === "us" ? x * US : v.de === "uk" ? x * UK : x;
var r = [];
if (v.de !== "ml") r.push(["En mililitros", ml, "num"], ["En litros", ml / 1000, "num"]);
if (v.de !== "us") r.push(["En onzas líquidas de EE. UU.", ml / US, "num"]);
if (v.de !== "uk") r.push(["En onzas líquidas del Reino Unido", ml / UK, "num"]);
if (v.de === "ml") r.push(["En tazas de EE. UU. (240 ml)", ml / 240, "num"]);
return r;
""",
        "explicacion": """
<h2>Equivalencias</h2>
<code class="formula">1 fl oz de EE. UU. = 29,5735 ml · 1 fl oz del Reino Unido = 28,4131 ml</code>
<p>La onza líquida de Estados Unidos es 1/128 de su galón (3,785 litros) y la del Reino Unido, 1/160 del galón imperial (4,546 litros). Por eso la británica es un 4 % más pequeña.</p>
<h2>Ejemplo</h2>
<p>Una lata americana de 12 fl oz tiene 12 × 29,5735 = <strong>354,9 ml</strong> (en Europa se venden de 330 o 355 ml). Un vaso de 8 fl oz son 236,6 ml, y 100 ml son 3,38 onzas de EE. UU. o 3,52 del Reino Unido.</p>
<h2>Cómo interpretarlo</h2>
<p>No confundas la onza líquida (volumen) con la onza de peso (28,35 gramos). En agua coinciden más o menos, pero en el aceite, la miel o la harina no. En las etiquetas nutricionales de EE. UU. se redondea a 30 ml por onza.</p>
""",
        "faq": [
            ("¿Cuántos ml es una onza?", "Una onza líquida de EE. UU. son 29,57 ml (casi 30) y una del Reino Unido, 28,41 ml."),
            ("¿Cuántas onzas tiene un biberón de 250 ml?", "Unas 8,5 onzas líquidas de EE. UU. Los biberones suelen marcar 8 oz, que son unos 237 ml."),
            ("¿Las 3,4 oz del equipaje de mano cuántos ml son?", "Unos 100 ml: es el límite de los líquidos en el equipaje de mano, que en EE. UU. se expresa como 3,4 onzas."),
        ],
        "relacionadas": ["litros-galones", "onzas-gramos", "mililitros-a-cucharadas", "pintas-a-litros"],
    },
{
        "slug": "pulgadas-mercurio-a-hectopascales",
        "titulo": "Conversor de pulgadas de mercurio a hectopascales",
        "titulo_seo": "Pulgadas de mercurio (inHg) a hectopascales y milibares",
        "categoria": "conversores",
        "descripcion": "Convierte la presión en pulgadas de mercurio (inHg), la de los barómetros y la aviación de EE. UU., a hectopascales o milibares y al revés.",
        "palabras": ["inhg a hpa", "pulgadas de mercurio a milibares", "inhg a mbar", "29.92 inhg hpa", "altimetro inhg hpa", "presion barometrica pulgadas", "hpa a inhg"],
        "intro": "Escribe la presión y elige en qué unidad está. Un hectopascal es lo mismo que un milibar.",
        "campos": [
            {"id": "x", "etiqueta": "Presión", "valor": 29.92, "paso": "any", "min": 0},
            {"id": "de", "etiqueta": "Está en", "tipo": "opciones", "valor": "inhg", "opciones": [("inhg", "Pulgadas de mercurio (inHg)"), ("hpa", "Hectopascales o milibares (hPa, mbar)")]},
        ],
        "calculo": r"""
var K = 33.86388640341, x = +v.x;
if (!(x >= 0)) return "Escribe una presión.";
var hpa = v.de === "inhg" ? x * K : x;
var r = v.de === "inhg" ? [["En hectopascales o milibares", hpa, "num"]] : [["En pulgadas de mercurio", hpa / K, "num"]];
r.push(["En milímetros de mercurio (mmHg)", hpa / K * 25.4, "num"], ["En kilopascales", hpa / 10, "num"], ["En atmósferas", hpa / 1013.25, "num"]);
return r;
""",
        "explicacion": """
<h2>Equivalencia</h2>
<code class="formula">1 inHg = 33,8639 hPa · 1 hPa = 0,02953 inHg</code>
<p>La pulgada de mercurio es la presión de una columna de mercurio de una pulgada (25,4 mm) de alto a 0 °C. Por eso 1 inHg son exactamente 25,4 mmHg.</p>
<h2>Ejemplo</h2>
<p>La presión estándar al nivel del mar que se ajusta en los altímetros de EE. UU. es 29,92 inHg: 29,92 × 33,8639 = <strong>1.013,2 hPa</strong>, la misma que los 1.013 hPa que se usan en Europa.</p>
<h2>Cómo interpretarlo</h2>
<p>En los partes meteorológicos, por debajo de unos 1.000 hPa (29,5 inHg) suele haber borrascas, y por encima de 1.020 hPa (30,1 inHg), anticiclones. En aviación, el ajuste QNH lo dan en hectopascales en Europa y en pulgadas de mercurio en Estados Unidos y Canadá.</p>
""",
        "faq": [
            ("¿Cuántos hPa son 30 inHg?", "Unos 1.015,9 hPa."),
            ("¿Es lo mismo un hectopascal que un milibar?", "Sí: 1 hPa = 1 mbar = 100 pascales."),
            ("¿Por qué mi barómetro marca en pulgadas?", "Porque muchas estaciones meteorológicas y barómetros se fabrican para el mercado de EE. UU., donde la presión se da en pulgadas de mercurio."),
        ],
        "relacionadas": ["mmhg-a-kpa", "pascales-atmosferas", "bar-psi", "presion-atmosferica-altitud"],
    },
    {
        "slug": "micras-a-mils-grosor",
        "titulo": "Micras a mils (milésimas de pulgada)",
        "titulo_seo": "Convertir micras a mils y mils a micras: grosor de plásticos, láminas y pintura",
        "categoria": "conversores",
        "descripcion": "Pasa micras (µm) a mils o milésimas de pulgada y al revés, con milímetros y galgas de plástico, para el grosor de bolsas, láminas, film y pintura.",
        "palabras": ["micras a mils", "mils a micras", "mil a micras", "milesimas de pulgada a micras", "grosor bolsa micras", "galgas plastico micras", "espesor pintura mils", "um a mil"],
        "intro": "Pon el grosor y elige en qué unidad está. Verás el equivalente en micras, mils, milímetros, pulgadas y galgas de plástico.",
        "campos": [
            {"id": "x", "etiqueta": "Grosor", "valor": 100, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad del grosor", "tipo": "opciones", "valor": "um", "opciones": [("um", "Micras (µm)"), ("mil", "Mils (milésimas de pulgada)"), ("mm", "Milímetros"), ("ga", "Galgas de plástico (gauge, EE. UU.)")]},
        ],
        "calculo": r"""
var x = +v.x;
if (!(x > 0)) return "Pon un grosor mayor que 0.";
var um = v.u === "um" ? x : v.u === "mil" ? x * 25.4 : v.u === "mm" ? x * 1000 : x * 0.254;
return [["Micras (µm)", um, "num"], ["Mils (milésimas de pulgada)", um / 25.4, "num"], ["Milímetros", um / 1000, "num"],
  ["Pulgadas", um / 25400, "num"], ["Galgas de plástico (EE. UU.)", um / 0.254, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un mil es una milésima de pulgada (en inglés también se llama <em>thou</em>). Como la pulgada mide exactamente 25,4 mm, la conversión es exacta:</p>
<code class="formula">1 mil = 0,001 pulgadas = 25,4 µm<br>mils = micras ÷ 25,4 · micras = mils × 25,4<br>1 galga de plástico (EE. UU.) = 0,01 mil = 0,254 µm → 100 galgas = 1 mil</code>
<h2>Ejemplo</h2>
<p>Una lámina de 100 micras tiene <strong>3,94 mils</strong>, es decir, 0,1 mm o 394 galgas americanas. Al revés, un recubrimiento de pintura de 2 mils son 50,8 micras.</p>
<h2>Cómo interpretarlo</h2>
<p>En España y Europa los plásticos, el film y las bolsas se venden por micras y la pintura se mide en micras de película seca. En EE. UU. y en muchas fichas técnicas aparecen en mils, y para el film de embalaje, en galgas. Ojo: en España "galga" a veces se usa con otro sentido, y el mil no tiene nada que ver con el milímetro.</p>
""",
        "faq": [
            ("¿Un mil es un milímetro?", "No. Un mil es una milésima de pulgada, 0,0254 mm. Un milímetro son 39,37 mils."),
            ("¿Cuántas micras tiene una galga de plástico?", "En la escala americana, una galga son 0,254 micras: un film de 80 galgas tiene unas 20 micras."),
            ("¿Cuántos mils tiene un plástico de 200 micras?", "200 ÷ 25,4 = 7,87 mils."),
        ],
        "relacionadas": ["pulgadas-a-milimetros", "galgas-chapa-a-milimetros", "cm-pulgadas"],
    },
    {
        "slug": "pies-por-minuto-a-metros-por-segundo",
        "titulo": "Pies por minuto a metros por segundo",
        "titulo_seo": "Convertir pies por minuto (ft/min, FPM) a metros por segundo, m/min y km/h",
        "categoria": "conversores",
        "descripcion": "Pasa pies por minuto (ft/min o FPM) a metros por segundo, metros por minuto y km/h, y al revés. Para ascensores, aire en conductos, cintas y mecanizado.",
        "palabras": ["pies por minuto a metros por segundo", "fpm a m/s", "ft/min a m/s", "pies por minuto", "m/s a fpm", "velocidad del aire fpm", "pies por minuto a metros por minuto", "sfm a m/min"],
        "intro": "Pon la velocidad y elige en qué unidad está. Verás el equivalente en pies por minuto, metros por segundo, metros por minuto y kilómetros por hora.",
        "campos": [
            {"id": "x", "etiqueta": "Velocidad", "valor": 200, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad de la velocidad", "tipo": "opciones", "valor": "fpm", "opciones": [("fpm", "Pies por minuto (ft/min, FPM)"), ("ms", "Metros por segundo (m/s)"), ("mmin", "Metros por minuto (m/min)"), ("kmh", "Kilómetros por hora (km/h)")]},
        ],
        "calculo": r"""
var x = +v.x;
if (!(x >= 0)) return "Pon una velocidad positiva.";
var ms = v.u === "fpm" ? x * 0.3048 / 60 : v.u === "ms" ? x : v.u === "mmin" ? x / 60 : x / 3.6;
return [["Pies por minuto (ft/min)", ms * 60 / 0.3048, "num"], ["Metros por segundo (m/s)", ms, "num"], ["Metros por minuto (m/min)", ms * 60, "num"],
  ["Kilómetros por hora (km/h)", ms * 3.6, "num"], ["Pies por segundo (ft/s)", ms / 0.3048, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un pie mide exactamente 0,3048 metros, así que basta con pasar pies a metros y minutos a segundos:</p>
<code class="formula">1 ft/min = 0,3048 m ÷ 60 s = 0,00508 m/s<br>m/s = ft/min × 0,00508 · ft/min = m/s × 196,85<br>m/min = ft/min × 0,3048 · km/h = m/s × 3,6</code>
<h2>Ejemplo</h2>
<p>Un ascensor que sube a 200 pies por minuto va a <strong>1,016 m/s</strong>, es decir, 60,96 m/min o 3,66 km/h. Al revés, un aire a 2,5 m/s en un conducto son 492 ft/min.</p>
<h2>Cómo interpretarlo</h2>
<p>Los pies por minuto aparecen en fichas técnicas de EE. UU.: velocidad de ascensores y escaleras mecánicas, velocidad del aire en conductos y campanas extractoras (FPM), cintas transportadoras y velocidad de corte en mecanizado (SFM, pies de superficie por minuto). En Europa se usan m/s para el aire y los ascensores y m/min para el corte.</p>
""",
        "faq": [
            ("¿Qué significa FPM?", "Feet per minute, pies por minuto. Es la unidad típica de la velocidad del aire en climatización en EE. UU."),
            ("¿Cuántos m/s son 100 pies por minuto?", "100 × 0,00508 = 0,508 m/s."),
            ("¿Y los SFM del mecanizado?", "Surface feet per minute: también son pies por minuto, medidos en la superficie de la pieza o de la herramienta. 1 SFM = 0,3048 m/min."),
        ],
        "relacionadas": ["metros-por-segundo-a-km-h", "metros-pies", "velocidad-corte-rpm"],
    },
    {
        "slug": "angstrom-a-nanometros",
        "titulo": "Angstroms a nanómetros",
        "titulo_seo": "Convertir angstroms (Å) a nanómetros, picómetros, micras y metros, y al revés",
        "categoria": "conversores",
        "descripcion": "Pasa angstroms (Å) a nanómetros, picómetros, micras y metros, y al revés. Útil para longitudes de onda, radios atómicos y enlaces químicos.",
        "palabras": ["angstrom a nanometro", "angstroms a nm", "nm a angstrom", "angstrom a metros", "convertir angstrom", "angstrom a picometros", "1 angstrom en metros", "a a nm"],
        "intro": "Pon la longitud y elige en qué unidad está. Verás el equivalente en angstroms, nanómetros, picómetros, micras, milímetros y metros.",
        "campos": [
            {"id": "x", "etiqueta": "Longitud", "valor": 5500, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad de la longitud", "tipo": "opciones", "valor": "a",
             "opciones": [("a", "Angstroms (Å)"), ("nm", "Nanómetros (nm)"), ("pm", "Picómetros (pm)"), ("um", "Micras (µm)"), ("m", "Metros (m)")]},
        ],
        "calculo": r"""
function g(x) { if (x === 0) return "0"; var a = Math.abs(x); var s = (a >= 0.001 && a < 1e9) ? String(+x.toPrecision(6)) : (function (z) { var q = z.split("e"); return String(+q[0]) + " × 10^" + (+q[1]); })(x.toExponential(4)); var p = s.split(" "); var e = p[0].split("."); e[0] = e[0].replace(/\B(?=(\d{3})+(?!\d))/g, "."); p[0] = e.join(","); return p.join(" "); }
var x = +v.x;
if (!(x > 0)) return "Pon una longitud mayor que 0.";
var f = {a: 1e-10, nm: 1e-9, pm: 1e-12, um: 1e-6, m: 1}[v.u];
if (!f) return "Elige una unidad.";
var m = x * f;
return [["Angstroms (Å)", g(m / 1e-10), "texto"], ["Nanómetros (nm)", g(m / 1e-9), "texto"], ["Picómetros (pm)", g(m / 1e-12), "texto"],
  ["Micras (µm)", g(m / 1e-6), "texto"], ["Milímetros (mm)", g(m / 1e-3), "texto"], ["Metros (m)", g(m), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El angstrom (Å) es una unidad de longitud muy pequeña, que vale exactamente una diezmilmillonésima de metro. No forma parte del Sistema Internacional, pero se sigue usando mucho en química, cristalografía y espectroscopía:</p>
<code class="formula">1 Å = 10⁻¹⁰ m = 0,1 nm = 100 pm = 0,0001 µm<br>nanómetros = angstroms ÷ 10 · angstroms = nanómetros × 10</code>
<h2>Ejemplo</h2>
<p>La luz verde, de 5.500 Å, mide <strong>550 nm</strong>, es decir, 0,55 micras o 5,5 × 10⁻⁷ m. Un enlace C–H mide unos 1,09 Å, que son 109 picómetros.</p>
<h2>Cómo interpretarlo</h2>
<p>El angstrom tiene el tamaño típico de un átomo: los radios atómicos van de 0,3 a 3 Å, y por eso es cómodo para hablar de enlaces y redes cristalinas. En óptica y en el Sistema Internacional se prefiere el nanómetro: basta con dividir entre 10. Los picómetros se usan cuando hace falta más precisión en distancias de enlace.</p>
""",
        "faq": [
            ("¿Cuántos nanómetros es un angstrom?", "0,1 nm. Diez angstroms forman un nanómetro."),
            ("¿Cuántos metros tiene un angstrom?", "10⁻¹⁰ m, es decir, 0,0000000001 metros."),
            ("¿Cómo se escribe el símbolo del angstrom?", "Con la letra Å (A con un círculo encima). El nombre viene del físico sueco Anders Jonas Ångström."),
        ],
        "relacionadas": ["micras-a-mils-grosor", "energia-foton", "pulgadas-a-milimetros", "metros-pies"],
    },
    {
        "slug": "mils-angulares-a-grados",
        "titulo": "Milésimas angulares (mil, mrad) a grados y MOA",
        "titulo_seo": "Convertir milésimas angulares (mil OTAN, mrad) a grados y MOA, y tamaño a una distancia",
        "categoria": "conversores",
        "descripcion": "Pasa milésimas angulares (mil OTAN de 6.400 y miliradianes) a grados y minutos de ángulo (MOA), y calcula cuánto mide eso a una distancia.",
        "palabras": ["mil a grados", "milesimas a grados", "mrad a moa", "moa a mrad", "miliradian a grados", "mil otan 6400", "milesimas artilleria", "mil dot distancia"],
        "intro": "Pon el ángulo y elige su unidad. Si añades la distancia, verás también cuánto mide ese ángulo a esa distancia, en centímetros.",
        "campos": [
            {"id": "x", "etiqueta": "Ángulo", "valor": 1, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad del ángulo", "tipo": "opciones", "valor": "mrad",
             "opciones": [("mrad", "Miliradianes (mrad)"), ("otan", "Milésimas OTAN (6.400 por vuelta)"), ("grad", "Grados (°)"), ("moa", "Minutos de ángulo (MOA)")]},
            {"id": "d", "etiqueta": "Distancia al objetivo (opcional)", "valor": 100, "paso": "any", "min": 0, "unidad": "metros"},
        ],
        "calculo": r"""
var x = +v.x, d = +v.d;
if (!isFinite(x) || x === 0) return "Pon un ángulo distinto de 0.";
var rad = v.u === "mrad" ? x / 1000 : v.u === "otan" ? x * 2 * Math.PI / 6400 : v.u === "grad" ? x * Math.PI / 180 : x * Math.PI / (180 * 60);
var gr = rad * 180 / Math.PI;
var r = [["Grados (°)", gr, "num"], ["Miliradianes (mrad)", rad * 1000, "num"], ["Milésimas OTAN (6.400)", rad * 6400 / (2 * Math.PI), "num"],
  ["Minutos de ángulo (MOA)", gr * 60, "num"], ["Radianes", rad, "num"]];
if (d > 0) {
  r.push(["Tamaño a esa distancia (cm)", 2 * d * Math.tan(Math.abs(rad) / 2) * 100, "num"], ["Tamaño aproximado con la regla del miliradián (cm)", Math.abs(rad) * d * 100, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las milésimas angulares se usan en miras, prismáticos y artillería porque permiten pasar de ángulo a tamaño con una simple multiplicación. Hay dos que se confunden a menudo:</p>
<code class="formula">1 mrad = 0,001 rad = 0,0573° = 3,438 MOA<br>1 milésima OTAN = 360° ÷ 6.400 = 0,05625° = 0,982 mrad<br>1 MOA = 1/60 de grado = 0,2909 mrad<br>tamaño ≈ ángulo (mrad) × distancia ÷ 1.000</code>
<p>El tamaño exacto es 2 × distancia × tan(ángulo ÷ 2); para ángulos pequeños coincide con la regla del miliradián.</p>
<h2>Ejemplo</h2>
<p>1 mrad son <strong>0,0573°</strong> o <strong>3,44 MOA</strong>. A 100 metros, 1 mrad cubre <strong>10 cm</strong>, y 1 MOA, unos 2,9 cm. Al revés, si un objeto de 1,8 m de alto ocupa 6 mrad en la retícula, está a unos 1,8 × 1.000 ÷ 6 = 300 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Las miras con retícula y torretas en mrad suelen corregir 0,1 mrad por clic (1 cm a 100 m), y las de MOA, 1/4 de MOA por clic (unos 0,73 cm a 100 m). La milésima OTAN de 6.400 es la que usan las brújulas militares y la artillería; algunos países usan otras divisiones (6.000 o 6.300), así que comprueba la de tu equipo.</p>
""",
        "faq": [
            ("¿Un mil es lo mismo que un miliradián?", "Casi. El miliradián exacto divide la vuelta en unas 6.283 partes; la milésima OTAN la divide en 6.400 para que salgan números redondos. La diferencia es de un 1,8 %."),
            ("¿Cuántos centímetros es 1 MOA a 100 metros?", "Unos 2,91 cm. A menudo se redondea a 3 cm, y en yardas se dice que 1 MOA son 1,047 pulgadas a 100 yardas."),
            ("¿Cómo calculo la distancia con la retícula mil-dot?", "Distancia en metros = tamaño del objeto en metros × 1.000 ÷ milésimas que ocupa en la retícula."),
        ],
        "relacionadas": ["grados-a-radianes", "grados-minutos-segundos", "pendiente-porcentaje-grados", "velocidad-angular-rpm"],
    },
    {
        "slug": "parsecs-a-anos-luz",
        "titulo": "Parsecs a años luz",
        "titulo_seo": "Convertir parsecs a años luz, unidades astronómicas y kilómetros, y al revés",
        "categoria": "conversores",
        "descripcion": "Pasa parsecs a años luz, unidades astronómicas, kilómetros y metros, y al revés. Incluye kiloparsecs y megaparsecs para galaxias.",
        "palabras": ["parsec a años luz", "parsecs a años luz", "cuantos años luz es un parsec", "años luz a parsecs", "parsec a km", "megaparsec a años luz", "kiloparsec", "unidad astronomica a parsec"],
        "intro": "Pon la distancia y elige en qué unidad está. Verás el equivalente en parsecs, años luz, unidades astronómicas, kilómetros y metros.",
        "campos": [
            {"id": "x", "etiqueta": "Distancia", "valor": 1.3, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad de la distancia", "tipo": "opciones", "valor": "pc",
             "opciones": [("pc", "Parsecs (pc)"), ("kpc", "Kiloparsecs (kpc)"), ("mpc", "Megaparsecs (Mpc)"), ("al", "Años luz"), ("ua", "Unidades astronómicas (ua)"), ("km", "Kilómetros")]},
        ],
        "calculo": r"""
function g(x) { if (x === 0) return "0"; var a = Math.abs(x); var s = (a >= 0.001 && a < 1e9) ? String(+x.toPrecision(6)) : (function (z) { var q = z.split("e"); return String(+q[0]) + " × 10^" + (+q[1]); })(x.toExponential(4)); var p = s.split(" "); var e = p[0].split("."); e[0] = e[0].replace(/\B(?=(\d{3})+(?!\d))/g, "."); p[0] = e.join(","); return p.join(" "); }
var x = +v.x;
if (!(x > 0)) return "Pon una distancia mayor que 0.";
var UA = 149597870700, PC = UA * 648000 / Math.PI, AL = 9460730472580800;
var f = {pc: PC, kpc: PC * 1e3, mpc: PC * 1e6, al: AL, ua: UA, km: 1000}[v.u];
if (!f) return "Elige una unidad.";
var m = x * f;
return [["Parsecs (pc)", g(m / PC), "texto"], ["Años luz", g(m / AL), "texto"], ["Unidades astronómicas (ua)", g(m / UA), "texto"],
  ["Kilómetros", g(m / 1000), "texto"], ["Metros", g(m), "texto"], ["Kiloparsecs (kpc)", g(m / PC / 1e3), "texto"], ["Megaparsecs (Mpc)", g(m / PC / 1e6), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un parsec es la distancia a la que una unidad astronómica (la distancia media Tierra-Sol) se ve con un ángulo de un segundo de arco. La Unión Astronómica Internacional lo fijó en 2015 como exactamente 648.000 ÷ π unidades astronómicas, y la unidad astronómica vale 149.597.870.700 m desde 2012:</p>
<code class="formula">1 pc = 648.000 ÷ π ua ≈ 206.265 ua ≈ 3,0857 × 10¹³ km ≈ 3,2616 años luz<br>1 año luz = 9.460.730.472.580.800 m (año juliano de 365,25 días a la velocidad de la luz)</code>
<h2>Ejemplo</h2>
<p>Próxima Centauri, la estrella más cercana al Sol, está a unos 1,3 parsecs: <strong>4,24 años luz</strong>, unas 268.000 unidades astronómicas o 4 × 10¹³ km.</p>
<h2>Cómo interpretarlo</h2>
<p>Los astrónomos prefieren el parsec porque sale directamente de medir el paralaje: una estrella con un paralaje de p segundos de arco está a 1 ÷ p parsecs. Las distancias dentro de la Vía Láctea se dan en kiloparsecs (el centro de la galaxia está a unos 8 kpc) y las de otras galaxias, en megaparsecs.</p>
""",
        "faq": [
            ("¿Cuántos años luz tiene un parsec?", "Unos 3,26 años luz. Al revés, un año luz son unos 0,307 parsecs."),
            ("¿El parsec es una unidad de tiempo?", "No, es una unidad de distancia, igual que el año luz, aunque su nombre suene a otra cosa."),
            ("¿Cuántos años luz es un megaparsec?", "Un megaparsec es un millón de parsecs, unos 3,26 millones de años luz."),
        ],
        "relacionadas": ["anos-luz-a-km", "ley-de-hubble-distancia", "distancia-horizonte-altura", "angstrom-a-nanometros"],
    },
]

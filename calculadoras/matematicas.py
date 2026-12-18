CALCULADORAS = [
    {
        "slug": "regla-de-tres",
        "titulo": "Calculadora de regla de tres",
        "titulo_seo": "Calculadora de regla de tres directa e inversa",
        "categoria": "matematicas",
        "descripcion": "Resuelve una regla de tres simple directa o inversa al instante. Pon tres números y obtén el cuarto con la explicación.",
        "palabras": ["regla de tres", "proporcion", "directa", "inversa"],
        "intro": "Si A corresponde a B, ¿a cuánto corresponde C? Pon los tres valores y elige si la proporción es directa o inversa.",
        "campos": [
            {"id": "a", "etiqueta": "A", "valor": 3, "paso": "any"},
            {"id": "b", "etiqueta": "corresponde a B", "valor": 6, "paso": "any"},
            {"id": "c", "etiqueta": "C", "valor": 5, "paso": "any"},
            {"id": "tipo", "etiqueta": "Tipo de proporción", "tipo": "opciones", "valor": "directa",
             "opciones": [("directa", "Directa (si uno sube, el otro también)"), ("inversa", "Inversa (si uno sube, el otro baja)")]},
        ],
        "calculo": r"""
if (v.tipo === "directa") {
  if (v.a === 0) return "A no puede ser 0 en una regla de tres directa.";
  return [["X", v.b * v.c / v.a, "num"], ["Operación", "X = B · C / A", "texto"]];
}
if (v.c === 0) return "C no puede ser 0 en una regla de tres inversa.";
return [["X", v.a * v.b / v.c, "num"], ["Operación", "X = A · B / C", "texto"]];
""",
        "explicacion": """
<h2>Regla de tres directa</h2>
<p>Se usa cuando las dos magnitudes crecen a la vez. Si 3 kg de manzanas cuestan 6 €, 5 kg costarán 5 · 6 / 3 = 10 €.</p>
<code class="formula">X = B · C / A</code>
<h2>Regla de tres inversa</h2>
<p>Se usa cuando una magnitud crece y la otra disminuye. Si 3 pintores tardan 6 días, 5 pintores tardarán 3 · 6 / 5 = 3,6 días.</p>
<code class="formula">X = A · B / C</code>
""",
        "faq": [
            ("¿Cómo sé si es directa o inversa?", "Pregúntate: si duplico un valor, ¿el otro se duplica (directa) o se reduce a la mitad (inversa)?"),
            ("¿Qué es una regla de tres compuesta?", "La que relaciona más de dos magnitudes. Se resuelve encadenando varias reglas de tres simples."),
        ],
        "relacionadas": ["porcentaje", "fracciones"],
    },
    {
        "slug": "fracciones",
        "titulo": "Calculadora de fracciones",
        "categoria": "matematicas",
        "descripcion": "Suma, resta, multiplica y divide fracciones. El resultado sale simplificado, como número mixto y en decimal.",
        "palabras": ["fracciones", "sumar fracciones", "simplificar", "quebrados"],
        "intro": "Escribe las dos fracciones, elige la operación y obtén el resultado simplificado.",
        "campos": [
            {"id": "a", "etiqueta": "Numerador de la 1.ª fracción", "valor": 1, "paso": 1},
            {"id": "b", "etiqueta": "Denominador de la 1.ª fracción", "valor": 2, "paso": 1},
            {"id": "op", "etiqueta": "Operación", "tipo": "opciones", "valor": "sumar",
             "opciones": [("sumar", "+ Sumar"), ("restar", "− Restar"), ("multiplicar", "× Multiplicar"), ("dividir", "÷ Dividir")]},
            {"id": "c", "etiqueta": "Numerador de la 2.ª fracción", "valor": 1, "paso": 1},
            {"id": "d", "etiqueta": "Denominador de la 2.ª fracción", "valor": 3, "paso": 1},
        ],
        "calculo": r"""
var ent = [v.a, v.b, v.c, v.d].every(function (x) { return Math.round(x) === x; });
if (!ent) return "Usa números enteros en numeradores y denominadores.";
if (v.b === 0 || v.d === 0) return "Un denominador no puede ser 0.";
var n, m;
if (v.op === "sumar") { n = v.a * v.d + v.c * v.b; m = v.b * v.d; }
else if (v.op === "restar") { n = v.a * v.d - v.c * v.b; m = v.b * v.d; }
else if (v.op === "multiplicar") { n = v.a * v.c; m = v.b * v.d; }
else { if (v.c === 0) return "No se puede dividir entre una fracción que vale 0."; n = v.a * v.d; m = v.b * v.c; }
var mcd = function (x, y) { x = Math.abs(x); y = Math.abs(y); while (y) { var t = y; y = x % y; x = t; } return x || 1; };
var g = mcd(n, m); n /= g; m /= g; if (m < 0) { n = -n; m = -m; }
var res = m === 1 ? String(n) : n + "/" + m;
var mixto = (Math.abs(n) > m && m !== 1) ? (n < 0 ? "−" : "") + Math.floor(Math.abs(n) / m) + " y " + (Math.abs(n) % m) + "/" + m : "—";
return [["Resultado simplificado", res, "texto"], ["En decimal", n / m, "num"], ["Como número mixto", mixto, "texto"]];
""",
        "explicacion": """
<h2>Cómo operar con fracciones</h2>
<p><strong>Sumar y restar:</strong> se multiplican en cruz para tener el mismo denominador: a/b + c/d = (a·d + c·b) / (b·d).</p>
<p><strong>Multiplicar:</strong> numerador por numerador y denominador por denominador.</p>
<p><strong>Dividir:</strong> se multiplica por la fracción invertida: a/b ÷ c/d = (a·d) / (b·c).</p>
<p>Al final se simplifica dividiendo numerador y denominador entre su máximo común divisor.</p>
""",
        "faq": [
            ("¿Qué es simplificar una fracción?", "Dividir el numerador y el denominador entre el mismo número hasta que no tengan divisores comunes. 6/8 se simplifica a 3/4."),
            ("¿Qué es un número mixto?", "Una forma de escribir una fracción mayor que 1 como entero más fracción: 7/3 es 2 y 1/3."),
        ],
        "relacionadas": ["mcd-mcm", "regla-de-tres"],
    },
    {
        "slug": "ecuacion-segundo-grado",
        "titulo": "Calculadora de ecuaciones de segundo grado",
        "categoria": "matematicas",
        "descripcion": "Resuelve ecuaciones de segundo grado ax² + bx + c = 0 con la fórmula general. Te da las soluciones y el discriminante.",
        "palabras": ["ecuacion cuadratica", "formula general", "discriminante", "segundo grado"],
        "intro": "Introduce los coeficientes a, b y c de la ecuación ax² + bx + c = 0.",
        "campos": [
            {"id": "a", "etiqueta": "a (coeficiente de x²)", "valor": 1, "paso": "any"},
            {"id": "b", "etiqueta": "b (coeficiente de x)", "valor": -3, "paso": "any"},
            {"id": "c", "etiqueta": "c (término independiente)", "valor": 2, "paso": "any"},
        ],
        "calculo": r"""
var f = function (x) { return (Math.round(x * 1e6) / 1e6).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
if (v.a === 0) {
  if (v.b === 0) return "Con a = 0 y b = 0 no hay ecuación que resolver.";
  return [["Solución (ecuación de primer grado)", "x = " + f(-v.c / v.b), "texto"]];
}
var D = v.b * v.b - 4 * v.a * v.c;
if (D > 0) {
  var r = Math.sqrt(D);
  return [["Soluciones", "x₁ = " + f((-v.b + r) / (2 * v.a)) + "   x₂ = " + f((-v.b - r) / (2 * v.a)), "texto"], ["Discriminante", D, "num"], ["Tipo", "Dos soluciones reales distintas", "texto"]];
}
if (D === 0) return [["Solución doble", "x = " + f(-v.b / (2 * v.a)), "texto"], ["Discriminante", 0, "num"], ["Tipo", "Una solución real doble", "texto"]];
var re = -v.b / (2 * v.a), im = Math.sqrt(-D) / (2 * Math.abs(v.a));
return [["Soluciones complejas", "x = " + f(re) + " ± " + f(im) + "i", "texto"], ["Discriminante", D, "num"], ["Tipo", "Sin soluciones reales", "texto"]];
""",
        "explicacion": """
<h2>La fórmula general</h2>
<code class="formula">x = (−b ± √(b² − 4ac)) / 2a</code>
<p>La parte de dentro de la raíz, <strong>b² − 4ac</strong>, se llama discriminante e indica cuántas soluciones hay: si es positivo, dos soluciones reales; si es cero, una solución doble; si es negativo, ninguna solución real (las soluciones son números complejos).</p>
""",
        "faq": [
            ("¿Qué pasa si a = 0?", "Entonces no es de segundo grado sino de primer grado (bx + c = 0), y la solución es x = −c / b."),
        ],
        "relacionadas": ["fracciones", "regla-de-tres"],
    },
    {
        "slug": "mcd-mcm",
        "titulo": "Calculadora de MCD y MCM",
        "categoria": "matematicas",
        "descripcion": "Calcula el máximo común divisor (MCD) y el mínimo común múltiplo (mcm) de dos o tres números enteros.",
        "palabras": ["maximo comun divisor", "minimo comun multiplo", "mcd", "mcm"],
        "intro": "Introduce dos números enteros (y un tercero si lo necesitas; deja 0 si no).",
        "campos": [
            {"id": "a", "etiqueta": "Primer número", "valor": 12, "min": 1, "paso": 1},
            {"id": "b", "etiqueta": "Segundo número", "valor": 18, "min": 1, "paso": 1},
            {"id": "c", "etiqueta": "Tercer número (opcional)", "valor": 0, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var nums = [v.a, v.b, v.c].filter(function (x) { return x !== 0; }).map(Math.abs);
if (nums.some(function (x) { return Math.round(x) !== x; })) return "Usa números enteros.";
if (nums.length < 2) return "Necesito al menos dos números distintos de 0.";
var mcd = function (x, y) { while (y) { var t = y; y = x % y; x = t; } return x; };
var g = nums.reduce(mcd), l = nums.reduce(function (x, y) { return x / mcd(x, y) * y; });
return [["MCD (máximo común divisor)", g, "int"], ["mcm (mínimo común múltiplo)", l, "int"]];
""",
        "explicacion": """
<h2>Qué son el MCD y el mcm</h2>
<p>El <strong>MCD</strong> es el número más grande que divide a todos a la vez; se usa para simplificar fracciones. El <strong>mcm</strong> es el número más pequeño que es múltiplo de todos; se usa para sumar fracciones con distinto denominador.</p>
<p>Calculamos el MCD con el algoritmo de Euclides y el mcm con la relación mcm(a, b) = a · b / MCD(a, b).</p>
""",
        "faq": [
            ("¿Cuál es el MCD y el mcm de 12 y 18?", "El MCD es 6 y el mcm es 36."),
        ],
        "relacionadas": ["fracciones"],
    },
    {
        "slug": "area-figuras",
        "titulo": "Calculadora de áreas y perímetros",
        "categoria": "matematicas",
        "descripcion": "Calcula el área y el perímetro de un círculo, cuadrado, rectángulo o triángulo. Útil también para calcular metros cuadrados.",
        "palabras": ["area", "perimetro", "metros cuadrados", "circulo", "rectangulo", "triangulo"],
        "intro": "Elige la figura e introduce sus medidas. Si mides en metros, el área sale en metros cuadrados.",
        "campos": [
            {"id": "fig", "etiqueta": "¿Qué forma tiene?", "tipo": "opciones", "valor": "rectangulo",
             "opciones": [("rectangulo", "Rectángulo"), ("cuadrado", "Cuadrado"), ("circulo", "Círculo"), ("triangulo", "Triángulo")]},
            {"id": "a", "etiqueta": "Largo", "valor": 5, "min": 0, "paso": "any",
             "segun": {"fig": {"rectangulo": "Largo", "cuadrado": "Lado", "circulo": "Radio (la mitad del diámetro)", "triangulo": "Base"}}},
            {"id": "b", "etiqueta": "Ancho", "valor": 4, "min": 0, "paso": "any",
             "segun": {"fig": {"rectangulo": "Ancho", "cuadrado": None, "circulo": None, "triangulo": "Altura (del vértice a la base, en línea recta)"}}},
        ],
        "calculo": r"""
if (v.fig === "cuadrado") return [["Área", v.a * v.a, "num"], ["Perímetro", 4 * v.a, "num"]];
if (v.fig === "circulo") return [["Área", Math.PI * v.a * v.a, "num"], ["Longitud de la circunferencia", 2 * Math.PI * v.a, "num"], ["Diámetro", 2 * v.a, "num"]];
if (v.fig === "triangulo") return [["Área", v.a * v.b / 2, "num"]];
return [["Área", v.a * v.b, "num"], ["Perímetro", 2 * (v.a + v.b), "num"], ["Diagonal", Math.sqrt(v.a * v.a + v.b * v.b), "num"]];
""",
        "explicacion": """
<h2>Fórmulas de áreas</h2>
<p><strong>Rectángulo:</strong> largo × ancho. <strong>Cuadrado:</strong> lado². <strong>Círculo:</strong> π × radio². <strong>Triángulo:</strong> base × altura / 2.</p>
<p>El resultado está en las mismas unidades que las medidas, pero al cuadrado: si mides en metros, obtienes m²; si mides en centímetros, cm².</p>
""",
        "faq": [
            ("¿Cómo calculo los metros cuadrados de una habitación?", "Mide el largo y el ancho en metros y multiplícalos. Si la habitación tiene forma de L, divídela en dos rectángulos y suma sus áreas."),
        ],
        "relacionadas": ["volumen", "pulgadas-pantalla"],
    },
    {
        "slug": "volumen",
        "titulo": "Calculadora de volumen",
        "categoria": "matematicas",
        "descripcion": "Calcula el volumen de un cubo, prisma, cilindro, esfera o cono, y conviértelo a litros si mides en centímetros.",
        "palabras": ["volumen", "litros", "cilindro", "esfera", "capacidad"],
        "intro": "Elige la forma y pon sus medidas, todas en la misma unidad (por ejemplo, todo en centímetros). Te damos el volumen y cuántos litros caben.",
        "campos": [
            {"id": "fig", "etiqueta": "¿Qué forma tiene?", "tipo": "opciones", "valor": "prisma",
             "opciones": [("prisma", "Caja o prisma rectangular"), ("cubo", "Cubo"), ("cilindro", "Cilindro (lata, depósito, piscina redonda)"), ("esfera", "Esfera (pelota)"), ("cono", "Cono")]},
            {"id": "a", "etiqueta": "Largo", "valor": 40, "min": 0, "paso": "any",
             "segun": {"fig": {"prisma": "Largo", "cubo": "Lado", "cilindro": "Radio (la mitad del diámetro)", "esfera": "Radio (la mitad del diámetro)", "cono": "Radio de la base (la mitad del diámetro)"}}},
            {"id": "b", "etiqueta": "Ancho", "valor": 30, "min": 0, "paso": "any",
             "segun": {"fig": {"prisma": "Ancho", "cubo": None, "cilindro": "Altura", "esfera": None, "cono": "Altura"}}},
            {"id": "c", "etiqueta": "Alto", "valor": 20, "min": 0, "paso": "any",
             "segun": {"fig": {"prisma": "Alto", "cubo": None, "cilindro": None, "esfera": None, "cono": None}}},
            {"id": "u", "etiqueta": "Unidad de las medidas", "tipo": "opciones", "valor": "cm", "opciones": [("cm", "Centímetros"), ("m", "Metros")]},
        ],
        "calculo": r"""
var V;
if (v.fig === "cubo") V = Math.pow(v.a, 3);
else if (v.fig === "cilindro") V = Math.PI * v.a * v.a * v.b;
else if (v.fig === "esfera") V = 4 / 3 * Math.PI * Math.pow(v.a, 3);
else if (v.fig === "cono") V = Math.PI * v.a * v.a * v.b / 3;
else V = v.a * v.b * v.c;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
var litros = v.u === "cm" ? V / 1000 : V * 1000;
return [["Caben", f(litros) + " litros", "texto"], ["Volumen", f(V) + (v.u === "cm" ? " cm³" : " m³"), "texto"], [v.u === "cm" ? "En metros cúbicos" : "En centímetros cúbicos", v.u === "cm" ? f(V / 1e6) + " m³" : f(V * 1e6) + " cm³", "texto"]];
""",
        "explicacion": """
<h2>Fórmulas de volumen</h2>
<p><strong>Prisma:</strong> largo × ancho × alto. <strong>Cubo:</strong> lado³. <strong>Cilindro:</strong> π × r² × altura. <strong>Esfera:</strong> 4/3 × π × r³. <strong>Cono:</strong> π × r² × altura / 3.</p>
<p>1 litro equivale a 1.000 cm³, y 1 m³ son 1.000 litros.</p>
""",
        "faq": [
            ("¿Cuántos litros caben en una caja de 40 × 30 × 20 cm?", "40 × 30 × 20 = 24.000 cm³, es decir, 24 litros."),
        ],
        "relacionadas": ["area-figuras"],
    },
    {
        "slug": "nota-media",
        "titulo": "Calculadora de nota media ponderada",
        "categoria": "matematicas",
        "descripcion": "Calcula tu nota media ponderada a partir de hasta cuatro notas y el peso de cada una (exámenes, trabajos, prácticas).",
        "palabras": ["nota media", "media ponderada", "notas", "examen", "promedio"],
        "intro": "Pon cada nota y su peso en porcentaje. Deja en 0 el peso de las que no uses.",
        "campos": [
            {"id": "n1", "etiqueta": "Nota 1", "valor": 7, "paso": "any"},
            {"id": "p1", "etiqueta": "Peso de la nota 1", "valor": 40, "unidad": "%", "min": 0, "paso": 5},
            {"id": "n2", "etiqueta": "Nota 2", "valor": 5.5, "paso": "any"},
            {"id": "p2", "etiqueta": "Peso de la nota 2", "valor": 40, "unidad": "%", "min": 0, "paso": 5},
            {"id": "n3", "etiqueta": "Nota 3", "valor": 9, "paso": "any"},
            {"id": "p3", "etiqueta": "Peso de la nota 3", "valor": 20, "unidad": "%", "min": 0, "paso": 5},
            {"id": "n4", "etiqueta": "Nota 4", "valor": 0, "paso": "any"},
            {"id": "p4", "etiqueta": "Peso de la nota 4", "valor": 0, "unidad": "%", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var n = [v.n1, v.n2, v.n3, v.n4], p = [v.p1, v.p2, v.p3, v.p4];
var sp = p.reduce(function (s, x) { return s + x; }, 0);
if (sp <= 0) return "Pon el peso de al menos una nota.";
var media = n.reduce(function (s, x, k) { return s + x * p[k]; }, 0) / sp;
return [["Nota media", media, "num"], ["Suma de pesos", sp, "pct"], ["Aviso", sp === 100 ? "Los pesos suman 100 %" : "Los pesos no suman 100 %: la media se ha recalculado en proporción", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula una media ponderada</h2>
<p>Cada nota se multiplica por su peso, se suman los resultados y se divide entre la suma de los pesos.</p>
<code class="formula">Media = (n₁·p₁ + n₂·p₂ + …) / (p₁ + p₂ + …)</code>
<p>Si un examen vale el 40 % y otro el 60 %, el segundo cuenta más en la nota final.</p>
""",
        "faq": [
            ("¿Qué nota necesito en el último examen para aprobar?", "Prueba a cambiar la nota del último examen hasta que la media llegue a 5."),
        ],
        "relacionadas": ["porcentaje", "regla-de-tres"],
    },
    {
        "slug": "media-mediana-moda",
        "titulo": "Calculadora de media, mediana y moda",
        "titulo_seo": "Calcular la media, la mediana y la moda de una lista de números",
        "categoria": "matematicas",
        "descripcion": "Calcula la media, la mediana, la moda, el rango y la desviación típica de una lista de números. Pega los datos y listo.",
        "palabras": ["media aritmetica", "mediana", "moda", "promedio", "desviacion tipica", "estadistica", "rango"],
        "intro": "Escribe o pega los números separados por espacios, punto y coma o saltos de línea. Para los decimales puedes usar coma o punto.",
        "campos": [
            {"id": "datos", "etiqueta": "Lista de números", "tipo": "texto", "valor": "4 8 15 16 23 42 8", "ejemplo": "Por ejemplo: 4 8 15 16 23 42"},
        ],
        "calculo": r"""
var txt = String(v.datos || "").trim();
var trozos = txt.split(/[\s;]+/), xs = [];
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i].replace(/,$/, "");
  if (t === "") continue;
  var partes = (t.match(/,/g) || []).length > 1 ? t.split(",") : [t.replace(",", ".")];
  for (var j = 0; j < partes.length; j++) {
    if (partes[j] === "") continue;
    var n = Number(partes[j].replace(",", "."));
    if (!isFinite(n)) return "No entiendo «" + partes[j] + "». Escribe solo números separados por espacios.";
    xs.push(n);
  }
}
if (xs.length === 0) return "Escribe al menos un número.";
var s = xs.slice().sort(function (a, b) { return a - b; }), N = s.length;
var suma = s.reduce(function (a, b) { return a + b; }, 0), media = suma / N;
var mediana = N % 2 ? s[(N - 1) / 2] : (s[N / 2 - 1] + s[N / 2]) / 2;
var cuenta = {}, max = 0;
s.forEach(function (x) { cuenta[x] = (cuenta[x] || 0) + 1; if (cuenta[x] > max) max = cuenta[x]; });
var modas = Object.keys(cuenta).filter(function (k) { return cuenta[k] === max; }).map(Number).sort(function (a, b) { return a - b; });
var fmt = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var moda = max < 2 ? "No hay moda (ningún valor se repite)" : modas.map(fmt).join(" · ") + " (aparece " + max + " veces)";
var sc = s.reduce(function (a, x) { return a + (x - media) * (x - media); }, 0);
return [["Media", media, "num"], ["Mediana", mediana, "num"], ["Moda", moda, "texto"], ["Cantidad de números", N, "int"], ["Suma", suma, "num"], ["Mínimo y máximo", fmt(s[0]) + " y " + fmt(s[N - 1]), "texto"], ["Rango", s[N - 1] - s[0], "num"], ["Desviación típica (población)", Math.sqrt(sc / N), "num"], ["Desviación típica (muestra)", N > 1 ? fmt(Math.sqrt(sc / (N - 1))) : "Hacen falta al menos 2 números", "texto"], ["Datos ordenados", s.map(fmt).join(" · "), "texto"]];
""",
        "explicacion": """
<h2>Qué es cada medida</h2>
<p>La <strong>media</strong> (o promedio) es la suma de todos los valores dividida entre cuántos hay. La <strong>mediana</strong> es el valor que queda en el centro cuando los ordenas de menor a mayor; si hay un número par de datos, es la media de los dos centrales. La <strong>moda</strong> es el valor que más se repite; puede haber varias o ninguna.</p>
<code class="formula">media = (x₁ + x₂ + … + xₙ) / n · desviación típica = √( Σ(x − media)² / n )</code>
<p>El <strong>rango</strong> es la diferencia entre el valor más alto y el más bajo, y la <strong>desviación típica</strong> mide cuánto se alejan los datos de la media. Usa la de población si tienes todos los datos, y la de muestra (que divide entre n − 1) si son solo una parte.</p>
<p>Cuando hay valores muy extremos, la mediana representa mejor el valor típico que la media. Por ejemplo, en los sueldos de una empresa, uno muy alto sube mucho la media, pero apenas mueve la mediana.</p>
""",
        "faq": [
            ("¿Cuál es la media, la mediana y la moda de 4, 8, 15, 16, 23, 42 y 8?", "La media es 116 / 7 ≈ 16,57. Ordenados (4, 8, 8, 15, 16, 23, 42), la mediana es 15 y la moda es 8, que aparece dos veces."),
            ("¿Cómo escribo los decimales?", "Con coma o con punto (2,5 o 2.5). Separa los números con espacios o punto y coma para que no se confundan con la coma decimal."),
            ("¿Qué pasa si dos valores se repiten lo mismo?", "Entonces hay dos modas (la serie es bimodal) y la calculadora te muestra las dos."),
        ],
        "relacionadas": ["nota-media", "porcentaje", "regla-de-tres"],
        "revisar": True,
    },
]

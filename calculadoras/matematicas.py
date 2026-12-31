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
<h2>Ejemplo de regla de tres compuesta</h2>
<p>Si 2 grifos llenan 400 litros en 4 horas, ¿cuántos litros llenarán 3 grifos en 6 horas? Más grifos y más horas dan más litros (las dos son directas), así que se multiplica por las dos proporciones:</p>
<code class="formula">X = 400 · (3 / 2) · (6 / 4) = 900 litros</code>
""",
        "faq": [
            ("¿Cómo sé si es directa o inversa?", "Pregúntate: si duplico un valor, ¿el otro se duplica (directa) o se reduce a la mitad (inversa)?"),
            ("¿Qué es una regla de tres compuesta?", "La que relaciona más de dos magnitudes. Se resuelve encadenando varias reglas de tres simples."),
            ('¿Cómo hago una regla de tres con porcentajes?', 'Pon el total como 100. Si has acertado 45 preguntas de 60, el porcentaje es 45 · 100 / 60 = 75 %.'),
            ('¿Qué pasa si una de las cantidades es cero?', 'En la directa no se puede dividir entre la primera cantidad si es cero, y en la inversa tampoco entre la tercera. Revisa los datos: normalmente indica que el problema está mal planteado.'),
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
<h2>Ejemplo resuelto</h2>
<p>2/3 + 3/4 = (2·4 + 3·3) / (3·4) = 17/12, que como número mixto es 1 y 5/12 y en decimal 1,4167.</p>
""",
        "faq": [
            ("¿Qué es simplificar una fracción?", "Dividir el numerador y el denominador entre el mismo número hasta que no tengan divisores comunes. 6/8 se simplifica a 3/4."),
            ("¿Qué es un número mixto?", "Una forma de escribir una fracción mayor que 1 como entero más fracción: 7/3 es 2 y 1/3."),
            ('¿Cómo paso una fracción a decimal?', 'Divide el numerador entre el denominador. Por ejemplo, 3/8 = 3 ÷ 8 = 0,375.'),
            ('¿Cómo sé qué fracción es mayor?', 'Multiplica en cruz: para comparar 3/5 y 5/8, calcula 3·8 = 24 y 5·5 = 25. Como 25 es mayor, 5/8 es mayor que 3/5.'),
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
<h2>Ejemplos resueltos</h2>
<table><tr><th>Figura</th><th>Medidas</th><th>Área</th><th>Perímetro</th></tr>
<tr><td>Rectángulo</td><td>5 m × 4 m</td><td>20 m²</td><td>18 m (diagonal: 6,40 m)</td></tr>
<tr><td>Cuadrado</td><td>3 m de lado</td><td>9 m²</td><td>12 m</td></tr>
<tr><td>Círculo</td><td>radio 3 m</td><td>28,27 m²</td><td>18,85 m</td></tr>
<tr><td>Triángulo</td><td>base 8 m, altura 5 m</td><td>20 m²</td><td>—</td></tr>
</table>
<p>Una habitación en forma de L se divide en dos rectángulos: por ejemplo, uno de 4 × 3 m (12 m²) y otro de 2 × 2,5 m (5 m²) suman 17 m². Una mesa redonda de 1,2 m de diámetro tiene un radio de 0,6 m y un área de π × 0,6² = 1,13 m².</p>
""",
        "faq": [
            ("¿Cómo calculo los metros cuadrados de una habitación?", "Mide el largo y el ancho en metros y multiplícalos. Si la habitación tiene forma de L, divídela en dos rectángulos y suma sus áreas."),
            ("¿Cómo saco el área de un círculo si solo sé el diámetro?", "Divide el diámetro entre dos para tener el radio y aplica π × radio². Con un diámetro de 6 m, el radio es 3 m y el área 28,27 m²."),
            ("¿Por qué el triángulo no da el perímetro?", "Porque con la base y la altura no se conocen los otros dos lados, salvo en casos concretos. Si sabes los tres lados, súmalos para tener el perímetro."),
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
        "titulo_seo": "Nota media ponderada: calcula tu media con porcentajes",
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
<h2>Ejemplos resueltos</h2>
<table><tr><th>Notas y pesos</th><th>Cálculo</th><th>Nota media</th></tr>
<tr><td>7 (40 %), 5,5 (40 %), 9 (20 %)</td><td>(7·40 + 5,5·40 + 9·20) / 100</td><td>6,8</td></tr>
<tr><td>6 (30 %), 8 (70 %)</td><td>(6·30 + 8·70) / 100</td><td>7,4</td></tr>
<tr><td>4 (50 %), 7 (30 %), 8 (20 %)</td><td>(4·50 + 7·30 + 8·20) / 100</td><td>5,7</td></tr>
</table>
<h2>Qué nota necesito en el examen que me falta</h2>
<code class="formula">Nota necesaria = (nota objetivo − media actual · peso hecho) / peso que falta</code>
<p>Si llevas un 6 en lo que vale el 60 % y el examen final vale el 40 %, para llegar a un 5 necesitas (5 − 6 · 0,6) / 0,4 = 3,5. Si llevas un 4 en el 70 % y falta un 30 %, necesitas (5 − 4 · 0,7) / 0,3 = 7,33.</p>
""",
        "faq": [
            ("¿Qué nota necesito en el último examen para aprobar?", "Prueba a cambiar la nota del último examen hasta que la media llegue a 5."),
            ("¿Qué pasa si los pesos no suman 100 %?", "La calculadora divide entre la suma de los pesos, así que el resultado sigue siendo una media correcta en proporción. Si te falta alguna nota por saber, la media es la de lo que llevas hecho hasta ahora."),
            ("¿Cuál es la diferencia con la media normal?", "En la media normal (aritmética) todas las notas pesan lo mismo. Es una media ponderada en la que todos los pesos son iguales: 7, 5,5 y 9 dan 7,17, mientras que con pesos 40-40-20 dan 6,8."),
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
    },
    {
        "slug": "nota-selectividad",
        "titulo": "Calculadora de nota de selectividad (PAU): acceso y admisión",
        "titulo_seo": "Calculadora nota PAU (selectividad): nota de acceso y de admisión sobre 14",
        "categoria": "matematicas",
        "descripcion": "Calcula tu nota de acceso a la universidad (sobre 10) y tu nota de admisión con ponderaciones (sobre 14), según el Real Decreto 534/2024.",
        "palabras": ["selectividad", "pau", "nota de corte", "nota de admision", "ponderaciones", "evau", "ebau", "nota sobre 14"],
        "intro": "Pon tu media de bachillerato, las notas de los exámenes de la fase de acceso y, si te has presentado a la fase de admisión, las dos materias que más te ponderan.",
        "campos": [
            {"id": "bach", "etiqueta": "Nota media de bachillerato", "valor": 7.5, "min": 0, "max": 10, "paso": "any"},
            {"id": "e1", "etiqueta": "Lengua Castellana y Literatura II", "valor": 6.5, "min": 0, "max": 10, "paso": "any"},
            {"id": "e2", "etiqueta": "Historia de España o Historia de la Filosofía", "valor": 7, "min": 0, "max": 10, "paso": "any"},
            {"id": "e3", "etiqueta": "Lengua extranjera II", "valor": 8, "min": 0, "max": 10, "paso": "any"},
            {"id": "e4", "etiqueta": "Materia específica de modalidad", "valor": 6, "min": 0, "max": 10, "paso": "any", "ayuda": "Por ejemplo, Matemáticas II, Latín II o Dibujo Artístico II."},
            {"id": "cooficial", "etiqueta": "¿Tienes examen de lengua cooficial?", "tipo": "opciones", "valor": 0, "opciones": [(0, "No"), (1, "Sí (catalán, gallego, euskera, valenciano…)")]},
            {"id": "e5", "etiqueta": "Lengua cooficial y Literatura II", "valor": 7, "min": 0, "max": 10, "paso": "any", "segun": {"cooficial": {"0": None, "1": "Lengua cooficial y Literatura II"}}},
            {"id": "m1", "etiqueta": "Fase de admisión: nota de la 1.ª materia", "valor": 7, "min": 0, "max": 10, "paso": "any", "ayuda": "Pon 0 si no tienes. También vale la materia de modalidad de la fase de acceso si pondera para tu grado."},
            {"id": "p1", "etiqueta": "Ponderación de la 1.ª materia", "tipo": "opciones", "valor": 0.2, "opciones": [(0.2, "0,2"), (0.1, "0,1"), (0, "No pondera")]},
            {"id": "m2", "etiqueta": "Fase de admisión: nota de la 2.ª materia", "valor": 6, "min": 0, "max": 10, "paso": "any"},
            {"id": "p2", "etiqueta": "Ponderación de la 2.ª materia", "tipo": "opciones", "valor": 0.2, "opciones": [(0.2, "0,2"), (0.1, "0,1"), (0, "No pondera")]},
        ],
        "calculo": r"""
var notas = [v.e1, v.e2, v.e3, v.e4];
if (v.cooficial == 1) notas.push(v.e5);
for (var i = 0; i < notas.length; i++) if (!(notas[i] >= 0 && notas[i] <= 10)) return "Las notas tienen que estar entre 0 y 10.";
if (!(v.bach >= 5 && v.bach <= 10)) return "La nota media de bachillerato tiene que estar entre 5 y 10 (hace falta tener el bachillerato aprobado).";
var s = 0;
notas.forEach(function (x) { s += x; });
var cfa = Math.round(s / notas.length * 1000) / 1000;
var f3 = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 3, maximumFractionDigits: 3 }); };
if (cfa < 4) return "La media de la fase de acceso es " + f3(cfa) + ". Necesitas al menos un 4 de media en la fase de acceso para que cuente: con menos, no se supera la prueba.";
var cau = Math.round((0.6 * v.bach + 0.4 * cfa) * 1000) / 1000;
if (cau < 5) return "Tu nota de acceso es " + f3(cau) + ": hace falta al menos un 5 para aprobar la PAU.";
var extra = 0;
if (v.m1 >= 5) extra += v.m1 * v.p1;
if (v.m2 >= 5) extra += v.m2 * v.p2;
var adm = Math.round((cau + extra) * 1000) / 1000;
return [["Nota de admisión (sobre 14)", f3(adm), "texto"], ["Nota de acceso (sobre 10)", f3(cau), "texto"], ["Media de la fase de acceso", f3(cfa), "texto"], ["Puntos que suman las ponderaciones", f3(extra), "texto"], ["Resultado", "Apto: has superado la PAU", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula la nota de la PAU</h2>
<p>Desde 2025, la Prueba de Acceso a la Universidad se rige por el <strong>Real Decreto 534/2024, de 11 de junio</strong> (BOE del 12 de junio de 2024). Tiene dos partes:</p>
<p><strong>1. Nota de acceso (sobre 10).</strong> Es el 60 % de la media de bachillerato más el 40 % de la media de los exámenes de la fase de acceso (cuatro, o cinco si tu comunidad tiene lengua cooficial). Para que cuente, la media de la fase de acceso tiene que ser al menos un 4, y la nota de acceso, al menos un 5.</p>
<code class="formula">nota de acceso = 0,6 × media de bachillerato + 0,4 × media de la fase de acceso</code>
<p><strong>2. Nota de admisión (sobre 14).</strong> Se suman las dos materias aprobadas (con un 5 o más) que más te ponderen para el grado que quieres, multiplicadas por su ponderación, que es 0,1 o 0,2. Cada materia puede sumar como máximo 2 puntos.</p>
<code class="formula">nota de admisión = nota de acceso + a × materia 1 + b × materia 2</code>
<p>Las <strong>ponderaciones cambian según la universidad y el grado</strong>: consúltalas en la web de la universidad donde quieras estudiar. Esa nota de admisión es la que se compara con la nota de corte. Fuente: Real Decreto 534/2024 y guías oficiales de las universidades para la PAU 2026.</p>
""",
        "faq": [
            ("¿Cuál es la nota máxima de la PAU?", "Un 10 de nota de acceso y un 14 de nota de admisión: los 4 puntos extra salen de dos materias con un 10 que ponderen 0,2 cada una."),
            ("¿Qué nota necesito para aprobar la selectividad?", "Una nota de acceso de 5 o más, y además al menos un 4 de media en los exámenes de la fase de acceso."),
            ("¿La materia de modalidad de la fase de acceso puede ponderar?", "Sí. Si la apruebas y pondera para el grado que quieres, puede usarse también en la nota de admisión, aunque no te hayas presentado a la fase de admisión."),
            ("¿Cuánto tiempo valen las notas de la fase de admisión?", "Las materias de la fase de admisión sirven para los dos cursos siguientes a haberlas aprobado. La nota de acceso no caduca."),
        ],
        "relacionadas": ["nota-media", "nota-media-expediente", "nota-examen-final"],
    },
    {
        "slug": "nota-media-expediente",
        "titulo": "Calculadora de nota media del expediente (ponderada por créditos)",
        "titulo_seo": "Nota media del expediente universitario por créditos (para becas)",
        "categoria": "matematicas",
        "descripcion": "Calcula la nota media ponderada por créditos de tu expediente universitario, la que piden las becas, másteres y Erasmus.",
        "palabras": ["nota media expediente", "media ponderada", "creditos ects", "nota media beca", "expediente academico", "media universidad"],
        "intro": "Escribe cada asignatura como «nota créditos», separadas por punto y coma. Para una matrícula de honor, escribe MH.",
        "campos": [
            {"id": "datos", "etiqueta": "Notas y créditos de cada asignatura", "tipo": "texto", "valor": "7,5 6; 8 6; 5,2 4,5; 9 6; MH 3", "ejemplo": "Por ejemplo: 7,5 6; 8 6; MH 3"},
            {"id": "mh", "etiqueta": "Una matrícula de honor cuenta como", "tipo": "opciones", "valor": 10, "opciones": [(10, "10 puntos"), (11, "11 puntos (en algunas universidades)")]},
        ],
        "calculo": r"""
var t = String(v.datos || "").split(/[;\n]+/), sn = 0, sc = 0, simple = 0, n = 0, susp = 0;
for (var i = 0; i < t.length; i++) {
  var p = t[i].trim();
  if (p === "") continue;
  var m = p.split(/\s+/);
  if (m.length !== 2) return "No entiendo «" + p + "». Escribe la nota y los créditos separados por un espacio, por ejemplo: 7,5 6";
  var nota = /^mh$/i.test(m[0]) ? v.mh : parseFloat(m[0].replace(",", "."));
  var cr = parseFloat(m[1].replace(",", "."));
  if (!(nota >= 0 && nota <= 11) || !(cr > 0)) return "Revisa «" + p + "»: la nota va de 0 a 10 y los créditos tienen que ser mayores que 0.";
  sn += nota * cr; sc += cr; simple += nota; n++;
  if (nota < 5) susp++;
}
if (n === 0) return "Escribe al menos una asignatura.";
var media = sn / sc;
var f2 = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var cal = media >= 9 ? "Sobresaliente" : media >= 7 ? "Notable" : media >= 5 ? "Aprobado" : "Suspenso";
return [["Nota media ponderada", f2(media), "texto"], ["Calificación", cal, "texto"], ["Créditos contados", sc, "num"], ["Asignaturas", n, "int"], ["Media simple (sin tener en cuenta los créditos)", f2(simple / n), "texto"], ["Asignaturas suspensas incluidas", susp, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula la media del expediente</h2>
<p>En la universidad, cada asignatura pesa según sus créditos ECTS: una asignatura de 9 créditos cuenta el triple que una de 3. La nota media es una <strong>media ponderada</strong>:</p>
<code class="formula">nota media = Σ (nota × créditos) / Σ créditos</code>
<p>Así es como se calcula la nota media en el Suplemento Europeo al Título y la que se usa, en general, para becas, másteres y programas de movilidad, en una escala de 0 a 10.</p>
<p>Cada convocatoria tiene sus propias reglas: algunas cuentan los suspensos, otras solo las asignaturas aprobadas, y en algunas las matrículas de honor valen más de 10. Las convalidaciones y los reconocimientos de créditos sin nota a veces no cuentan. Comprueba las bases de tu beca y, ante la duda, pide un certificado académico a tu secretaría.</p>
""",
        "faq": [
            ("¿Cuentan los suspensos en la nota media?", "En el expediente oficial, por lo general sí cuentan todas las calificaciones de cada convocatoria. Pero algunas becas y másteres solo cuentan la nota final de cada asignatura. Si quieres calcularla sin suspensos, no los escribas."),
            ("¿Cuánto vale una matrícula de honor?", "Normalmente 10 puntos en la escala de 0 a 10. Algunas universidades y convocatorias la cuentan como 11 o le dan otro valor: elige la opción que corresponda."),
            ("¿Qué diferencia hay con la media simple?", "La media simple suma las notas y divide entre el número de asignaturas, sin tener en cuenta los créditos. Sale distinta si tus mejores notas son en asignaturas con muchos o pocos créditos."),
        ],
        "relacionadas": ["nota-media", "nota-selectividad", "media-mediana-moda"],
    },
    {
        "slug": "nota-examen-final",
        "titulo": "Calculadora de qué nota necesito en el examen final",
        "titulo_seo": "Qué nota necesito en el examen final para aprobar",
        "categoria": "matematicas",
        "descripcion": "Calcula qué nota necesitas sacar en el examen final para aprobar o llegar a la nota que quieres, según lo que pesa el examen.",
        "palabras": ["nota examen final", "que nota necesito", "aprobar", "evaluacion continua", "peso examen", "nota final"],
        "intro": "Pon tu nota media hasta ahora, cuánto pesa el examen final en la nota de la asignatura y la nota que quieres sacar.",
        "campos": [
            {"id": "actual", "etiqueta": "Tu nota media hasta ahora (sin el final)", "valor": 6, "min": 0, "max": 10, "paso": "any", "ayuda": "La media de prácticas, trabajos y parciales."},
            {"id": "peso", "etiqueta": "Lo que pesa el examen final", "valor": 60, "unidad": "%", "min": 1, "max": 100, "paso": "any"},
            {"id": "obj", "etiqueta": "Nota final que quieres", "valor": 5, "min": 0, "max": 10, "paso": "any"},
            {"id": "minimo", "etiqueta": "Nota mínima exigida en el examen", "valor": 0, "min": 0, "max": 10, "paso": "any", "ayuda": "Si tu profesor exige, por ejemplo, un 4 en el final para hacer media. Si no, déjalo en 0."},
        ],
        "calculo": r"""
var p = v.peso / 100;
if (!(p > 0 && p <= 1)) return "El peso del examen tiene que estar entre 1 y 100 %.";
var nec = (v.obj - v.actual * (1 - p)) / p;
var exigida = Math.max(nec, v.minimo, 0);
var f2 = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var res;
if (exigida > 10) res = [["Nota necesaria en el final", "Imposible: harías falta un " + f2(nec), "texto"]];
else res = [["Nota necesaria en el final", f2(exigida), "texto"]];
res.push(["Lo que ya llevas asegurado", f2(v.actual * (1 - p)) + " puntos", "texto"]);
res.push(["Nota final si sacas un 10", f2(v.actual * (1 - p) + 10 * p), "texto"]);
res.push(["Nota final si sacas un 5", f2(v.actual * (1 - p) + 5 * p), "texto"]);
if (v.minimo > 0 && v.minimo > nec) res.push(["Aviso", "Manda la nota mínima del examen (" + f2(v.minimo) + ")", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La nota final es una media ponderada entre lo que llevas (evaluación continua, prácticas, parciales) y el examen final:</p>
<code class="formula">nota final = nota actual × (1 − peso del final) + nota del final × peso del final</code>
<p>Despejando, la nota que necesitas en el examen es:</p>
<code class="formula">nota necesaria = (nota objetivo − nota actual × (1 − peso)) / peso</code>
<p>Si sale más de 10, no puedes llegar a esa nota solo con el examen. Si sale menos de 0, ya la tienes asegurada (salvo que te exijan un mínimo en el final). Muchas asignaturas exigen una nota mínima en el examen, a menudo un 4 o un 5, para hacer media: si es tu caso, ponla y la tendremos en cuenta.</p>
""",
        "faq": [
            ("Tengo un 6 y el final vale el 60 %. ¿Qué necesito para aprobar?", "Un 4,33: 6 × 0,4 = 2,4 puntos asegurados, y te faltan 2,6 puntos, que con un peso del 60 % son 2,6 / 0,6 = 4,33."),
            ("¿Y si el final vale el 100 %?", "Entonces solo cuenta el examen: necesitas sacar directamente la nota que quieres."),
        ],
        "relacionadas": ["nota-media", "nota-media-expediente", "regla-de-tres"],
    },
{
        "slug": "raiz-cuadrada",
        "titulo": "Calculadora de raíz cuadrada, cúbica y enésima",
        "titulo_seo": "Calculadora de raíces: raíz cuadrada, cúbica y enésima",
        "categoria": "matematicas",
        "descripcion": "Calcula la raíz cuadrada, cúbica o de cualquier índice de un número, con decimales, y te dice si es una raíz exacta.",
        "palabras": ["raiz", "raiz cuadrada", "raiz cubica", "raiz enesima", "radical", "cuadrado perfecto"],
        "intro": "Escribe el número y elige el índice de la raíz: 2 para la raíz cuadrada, 3 para la cúbica o cualquier otro.",
        "campos": [
            {"id": "x", "etiqueta": "Número (radicando)", "valor": 50, "paso": "any"},
            {"id": "n", "etiqueta": "Índice de la raíz", "valor": 2, "min": 2, "paso": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n), x = v.x;
if (!(n >= 2)) return "El índice tiene que ser un número entero de 2 o más.";
if (x < 0 && n % 2 === 0) return "Un número negativo no tiene raíz real de índice par.";
var r = (x < 0 ? -1 : 1) * Math.pow(Math.abs(x), 1 / n);
var ent = Math.round(r), exacta = Math.abs(Math.pow(ent, n) - x) < 1e-9 * Math.max(1, Math.abs(x));
if (exacta) r = ent;
var out = [["Raíz de índice " + n, r, "num"], ["Con más decimales", r.toLocaleString("es-ES", { maximumFractionDigits: 8 }), "texto"], ["¿Es exacta?", exacta ? "Sí: " + (ent < 0 ? "(" + ent + ")" : ent) + (n === 2 ? "² = " : n === 3 ? "³ = " : "^" + n + " = ") + x.toLocaleString("es-ES") : "No, es un número irracional (decimales infinitos)", "texto"]];
if (!exacta && Number.isInteger(x) && x > 0) {
  var a = Math.floor(r);
  out.push(["Está entre", a + " y " + (a + 1) + " (porque " + Math.pow(a, n).toLocaleString("es-ES") + " < " + x.toLocaleString("es-ES") + " < " + Math.pow(a + 1, n).toLocaleString("es-ES") + ")", "texto"]);
  if (n === 2) {
    var k = 1;
    for (var i = Math.floor(Math.sqrt(x)); i > 1; i--) if (x % (i * i) === 0) { k = i; break; }
    if (k > 1) out.push(["Simplificada", k + "√" + (x / (k * k)), "texto"]);
  }
}
return out;
""",
        "explicacion": """
<h2>Qué es una raíz</h2>
<p>La raíz de índice <em>n</em> de un número <em>x</em> es el número que, multiplicado por sí mismo <em>n</em> veces, da <em>x</em>. La raíz cuadrada de 49 es 7 porque 7 × 7 = 49, y la raíz cúbica de 27 es 3 porque 3 × 3 × 3 = 27.</p>
<code class="formula">ⁿ√x = x^(1/n)</code>
<p>Si el resultado es un número entero, la raíz es <strong>exacta</strong> (49 es un cuadrado perfecto). Si no, tiene infinitos decimales y te damos una aproximación. En las raíces cuadradas no exactas también te damos la forma simplificada: por ejemplo, √50 = 5√2, porque 50 = 25 × 2.</p>
<p>Los números negativos tienen raíz cúbica (∛−8 = −2), pero no raíz cuadrada real, porque ningún número multiplicado por sí mismo da un resultado negativo.</p>
""",
        "faq": [
            ("¿Cuál es la raíz cuadrada de 2?", "Aproximadamente 1,41421356. Es un número irracional: sus decimales no terminan nunca ni se repiten."),
            ("¿Cómo se simplifica una raíz cuadrada?", "Se busca el mayor cuadrado perfecto que divide al número y se saca fuera: √72 = √(36 × 2) = 6√2."),
            ("¿Tiene raíz cuadrada un número negativo?", "No en los números reales. Su raíz pertenece a los números complejos: √−9 = 3i."),
        ],
        "relacionadas": ["ecuacion-segundo-grado", "area-figuras", "fracciones"],
    },
{
        "slug": "potencias",
        "titulo": "Calculadora de potencias y notación científica",
        "titulo_seo": "Calculadora de potencias y notación científica online",
        "categoria": "matematicas",
        "descripcion": "Calcula cualquier potencia (base y exponente, también negativos o decimales) y pasa el resultado a notación científica.",
        "palabras": ["potencia", "exponente", "elevado a", "notacion cientifica", "al cuadrado", "al cubo", "base"],
        "intro": "Escribe la base y el exponente. Por ejemplo, para calcular 2 elevado a 10, pon 2 y 10.",
        "campos": [
            {"id": "b", "etiqueta": "Base", "valor": 2, "paso": "any"},
            {"id": "e", "etiqueta": "Exponente", "valor": 10, "paso": "any"},
        ],
        "calculo": r"""
var b = v.b, e = v.e;
if (b === 0 && e < 0) return "0 elevado a un exponente negativo no existe (sería dividir entre cero).";
if (b < 0 && !Number.isInteger(e)) return "Una base negativa con exponente decimal no da un número real.";
var r = Math.pow(b, e);
if (!isFinite(r)) return "El resultado es demasiado grande para calcularlo.";
var cien = function (x) {
  if (x === 0) return "0";
  var ex = Math.floor(Math.log10(Math.abs(x))), m = x / Math.pow(10, ex);
  if (Math.abs(m) >= 9.9999999995) { m /= 10; ex++; }
  return m.toLocaleString("es-ES", { maximumFractionDigits: 6 }) + " × 10^" + ex;
};
var out = [["Resultado", Math.abs(r) < 1e15 ? r.toLocaleString("es-ES", { maximumFractionDigits: 10 }) : cien(r), "texto"], ["En notación científica", cien(r), "texto"]];
if (Number.isInteger(e) && e > 1 && e <= 6) out.push(["Desarrollo", Array(e).fill(b < 0 ? "(" + b + ")" : String(b)).join(" × "), "texto"]);
if (e < 0) out.push(["Equivale a", "1 / " + Math.pow(b, -e).toLocaleString("es-ES", { maximumFractionDigits: 10 }), "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo funcionan las potencias</h2>
<p>Una potencia es una multiplicación repetida: la <strong>base</strong> se multiplica por sí misma tantas veces como indica el <strong>exponente</strong>. Así, 2<sup>5</sup> = 2 × 2 × 2 × 2 × 2 = 32.</p>
<ul>
<li>Cualquier número (salvo 0) elevado a 0 da 1.</li>
<li>Un exponente negativo es la inversa: 2<sup>−3</sup> = 1/2<sup>3</sup> = 1/8.</li>
<li>Un exponente fraccionario es una raíz: 9<sup>0,5</sup> = √9 = 3.</li>
<li>Una base negativa da un resultado positivo con exponente par y negativo con exponente impar.</li>
</ul>
<h2>Notación científica</h2>
<p>Sirve para escribir números muy grandes o muy pequeños como un número entre 1 y 10 multiplicado por una potencia de 10. Por ejemplo, 1.024 = 1,024 × 10<sup>3</sup> y 0,00025 = 2,5 × 10<sup>−4</sup>.</p>
""",
        "faq": [
            ("¿Cuánto es 2 elevado a 10?", "1.024. Por eso 1 KB binario son 1.024 bytes."),
            ("¿Por qué un número elevado a 0 da 1?", "Porque al dividir potencias de la misma base se restan los exponentes: 5³ / 5³ = 5⁰, y cualquier número dividido entre sí mismo da 1."),
            ("¿Cómo se escribe 3.000.000 en notación científica?", "3 × 10⁶: se mueve la coma seis posiciones a la izquierda."),
        ],
        "relacionadas": ["raiz-cuadrada", "interes-compuesto", "fracciones"],
    },
    {
        "slug": "pitagoras",
        "titulo": "Calculadora del teorema de Pitágoras",
        "titulo_seo": "Teorema de Pitágoras: calcular la hipotenusa o un cateto",
        "categoria": "matematicas",
        "descripcion": "Calcula la hipotenusa o un cateto de un triángulo rectángulo con el teorema de Pitágoras, además del área, el perímetro y los ángulos.",
        "palabras": ["pitagoras", "hipotenusa", "cateto", "triangulo rectangulo", "teorema"],
        "intro": "Elige qué lado quieres calcular y escribe los otros dos.",
        "campos": [
            {"id": "q", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "h", "opciones": [("h", "La hipotenusa (conozco los dos catetos)"), ("c", "Un cateto (conozco la hipotenusa y el otro cateto)")]},
            {"id": "a", "etiqueta": "Cateto a", "valor": 3, "min": 0, "paso": "any", "segun": {"q": {"h": "Cateto a", "c": "Cateto conocido"}}},
            {"id": "b", "etiqueta": "Cateto b", "valor": 4, "min": 0, "paso": "any", "segun": {"q": {"h": "Cateto b", "c": "Hipotenusa"}}},
        ],
        "calculo": r"""
var a, b, c;
if (!(v.a > 0) || !(v.b > 0)) return "Escribe dos longitudes mayores que cero.";
if (v.q === "h") { a = v.a; b = v.b; c = Math.sqrt(a * a + b * b); }
else { if (v.b <= v.a) return "La hipotenusa tiene que ser más larga que el cateto."; a = v.a; c = v.b; b = Math.sqrt(c * c - a * a); }
var g = function (x) { return (Math.atan(x) * 180 / Math.PI).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + "°"; };
return [[v.q === "h" ? "Hipotenusa" : "Cateto que faltaba", v.q === "h" ? c : b, "num"], ["Área del triángulo", a * b / 2, "num"], ["Perímetro", a + b + c, "num"], ["Ángulos agudos", g(b / a) + " y " + g(a / b) + " (el otro es de 90°)", "texto"]];
""",
        "explicacion": """
<h2>El teorema de Pitágoras</h2>
<p>En un triángulo rectángulo (con un ángulo de 90°), el cuadrado de la <strong>hipotenusa</strong> (el lado más largo, opuesto al ángulo recto) es igual a la suma de los cuadrados de los <strong>catetos</strong> (los dos lados que forman el ángulo recto).</p>
<code class="formula">c² = a² + b² · c = √(a² + b²) · a = √(c² − b²)</code>
<p>Por ejemplo, con catetos de 3 y 4, la hipotenusa mide √(9 + 16) = √25 = 5. Usa siempre la misma unidad en los dos lados: el resultado sale en esa unidad (y el área, en esa unidad al cuadrado).</p>
<p>Es muy útil en el día a día: para saber la diagonal de una habitación o de una pantalla, el largo de una escalera apoyada en la pared o comprobar si una esquina está a escuadra (regla del 3-4-5).</p>
""",
        "faq": [
            ("¿Cómo sé cuál es la hipotenusa?", "Es el lado más largo y está enfrente del ángulo recto."),
            ("¿Sirve para cualquier triángulo?", "No, solo para triángulos rectángulos. Para los demás se usa el teorema del coseno."),
            ("¿Qué largo de escalera necesito para llegar a 4 m si la apoyo a 1 m de la pared?", "√(4² + 1²) = √17 ≈ 4,12 m."),
        ],
        "relacionadas": ["area-figuras", "raiz-cuadrada", "pulgadas-pantalla"],
    },
{
        "slug": "combinaciones-permutaciones",
        "titulo": "Calculadora de combinaciones, variaciones y permutaciones",
        "titulo_seo": "Combinaciones, variaciones y permutaciones con y sin repetición",
        "categoria": "matematicas",
        "descripcion": "Calcula combinaciones, variaciones y permutaciones, con y sin repetición, a partir de n elementos tomados de k en k. Con las fórmulas de combinatoria.",
        "palabras": ["combinaciones", "permutaciones", "variaciones", "combinatoria", "factorial", "n sobre k", "numero combinatorio"],
        "intro": "Escribe cuántos elementos hay en total (n) y cuántos se eligen cada vez (k).",
        "campos": [
            {"id": "n", "etiqueta": "Elementos en total (n)", "valor": 10, "min": 0, "max": 170, "paso": 1},
            {"id": "k", "etiqueta": "Elementos que se eligen (k)", "valor": 3, "min": 0, "max": 170, "paso": 1},
        ],
        "calculo": r"""
var n = Math.round(v.n), k = Math.round(v.k);
if (n < 0 || k < 0 || n > 170 || k > 170) return "Escribe números enteros entre 0 y 170.";
var fact = function (x) { var r = 1; for (var i = 2; i <= x; i++) r *= i; return r; };
var comb = function (a, b) { if (b > a) return 0; b = Math.min(b, a - b); var r = 1; for (var i = 1; i <= b; i++) r = r * (a - b + i) / i; return Math.round(r); };
var vari = function (a, b) { if (b > a) return 0; var r = 1; for (var i = 0; i < b; i++) r *= a - i; return r; };
var f = function (x) { return !isFinite(x) ? "Demasiado grande" : x < 1e15 ? x.toLocaleString("es-ES") : x.toExponential(4).replace(".", ",").replace("e+", " × 10^"); };
return [["Combinaciones C(n, k)", f(comb(n, k)), "texto"], ["Variaciones V(n, k)", f(vari(n, k)), "texto"], ["Permutaciones de n (n!)", f(fact(n)), "texto"], ["Combinaciones con repetición", f(n + k - 1 >= 0 ? comb(n + k - 1, k) : 0), "texto"], ["Variaciones con repetición (n^k)", f(Math.pow(n, k)), "texto"]];
""",
        "explicacion": """
<h2>Cuál usar</h2>
<ul>
<li><strong>Combinaciones</strong>: eliges k elementos de n y <strong>no importa el orden</strong> (por ejemplo, 6 números de la lotería). C(n, k) = n! / (k! · (n − k)!).</li>
<li><strong>Variaciones</strong>: eliges k de n y <strong>sí importa el orden</strong> (el podio de una carrera). V(n, k) = n! / (n − k)!.</li>
<li><strong>Permutaciones</strong>: ordenas todos los n elementos (de cuántas formas se sientan 5 personas). P(n) = n!.</li>
<li><strong>Con repetición</strong>: un elemento puede salir varias veces. Variaciones con repetición = n<sup>k</sup> (los códigos de un candado); combinaciones con repetición = C(n + k − 1, k) (elegir 3 bolas de helado entre 10 sabores, pudiendo repetir).</li>
</ul>
<code class="formula">C(n, k) = n! / (k! · (n − k)!) · V(n, k) = n! / (n − k)!</code>
<p>Ejemplo con n = 10 y k = 3: hay 120 combinaciones, 720 variaciones, 1.000 variaciones con repetición y 220 combinaciones con repetición. El signo «!» es el factorial: 5! = 5 × 4 × 3 × 2 × 1 = 120.</p>
""",
        "faq": [
            ("¿Cuántas combinaciones tiene la Primitiva?", "Elegir 6 números de 49 sin orden: C(49, 6) = 13.983.816 combinaciones."),
            ("¿Cuántos códigos tiene un candado de 4 cifras?", "Variaciones con repetición de 10 dígitos tomados de 4 en 4: 10⁴ = 10.000."),
            ("¿Qué diferencia hay entre combinación y variación?", "En la combinación el orden no importa (ABC es lo mismo que CBA); en la variación, sí."),
        ],
        "relacionadas": ["probabilidad", "potencias", "fracciones"],
    },
    {
        "slug": "probabilidad",
        "titulo": "Calculadora de probabilidad de dos sucesos",
        "titulo_seo": "Calculadora de probabilidad: unión, intersección y condicionada",
        "categoria": "matematicas",
        "descripcion": "Calcula la probabilidad de la unión, la intersección, el contrario y la probabilidad condicionada de dos sucesos A y B, independientes o no.",
        "palabras": ["probabilidad", "union", "interseccion", "probabilidad condicionada", "sucesos independientes", "incompatibles", "p(a y b)"],
        "intro": "Escribe la probabilidad de cada suceso en porcentaje y dinos qué relación hay entre ellos.",
        "campos": [
            {"id": "a", "etiqueta": "Probabilidad de A", "valor": 50, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "b", "etiqueta": "Probabilidad de B", "valor": 30, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "rel", "etiqueta": "Relación entre A y B", "tipo": "opciones", "valor": "ind", "opciones": [("ind", "Independientes (uno no influye en el otro)"), ("exc", "Incompatibles (no pueden pasar a la vez)"), ("dato", "Conozco la probabilidad de que pasen los dos")]},
            {"id": "ab", "etiqueta": "Probabilidad de A y B a la vez", "valor": 10, "min": 0, "max": 100, "paso": "any", "unidad": "%", "segun": {"rel": {"ind": None, "exc": None, "dato": "Probabilidad de A y B a la vez"}}},
        ],
        "calculo": r"""
var a = v.a / 100, b = v.b / 100;
if (a < 0 || a > 1 || b < 0 || b > 1) return "Las probabilidades tienen que estar entre 0 y 100 %.";
var i = v.rel === "ind" ? a * b : v.rel === "exc" ? 0 : v.ab / 100;
if (v.rel === "exc" && a + b > 1) return "Dos sucesos incompatibles no pueden sumar más del 100 %.";
if (i > Math.min(a, b) + 1e-12 || i < a + b - 1 - 1e-12 || i < 0) return "Esa probabilidad conjunta no es posible con los valores de A y B.";
var u = a + b - i, p = function (x) { return x * 100; };
var r = [["P(A y B), los dos", p(i), "pct"], ["P(A o B), al menos uno", p(u), "pct"], ["P(solo uno de los dos)", p(u - i), "pct"], ["P(ninguno)", p(1 - u), "pct"], ["P(no A)", p(1 - a), "pct"], ["P(no B)", p(1 - b), "pct"]];
if (b > 0) r.push(["P(A si ha pasado B)", p(i / b), "pct"]);
if (a > 0) r.push(["P(B si ha pasado A)", p(i / a), "pct"]);
return r;
""",
        "explicacion": """
<h2>Las fórmulas</h2>
<ul>
<li><strong>Intersección</strong> (pasan los dos): si son independientes, P(A ∩ B) = P(A) × P(B). Si son incompatibles, es 0.</li>
<li><strong>Unión</strong> (pasa al menos uno): P(A ∪ B) = P(A) + P(B) − P(A ∩ B).</li>
<li><strong>Contrario</strong>: P(no A) = 1 − P(A).</li>
<li><strong>Condicionada</strong>: P(A | B) = P(A ∩ B) / P(B), la probabilidad de A sabiendo que ha ocurrido B.</li>
</ul>
<code class="formula">P(A ∪ B) = P(A) + P(B) − P(A ∩ B)</code>
<p>Ejemplo: si A tiene un 50 % de probabilidad y B un 30 %, y son independientes, la probabilidad de que pasen los dos es del 15 %, y la de que pase al menos uno, del 65 %.</p>
<p>Si conoces la probabilidad de que pasen los dos, debe estar entre P(A) + P(B) − 100 % y la menor de las dos; si no, los datos son imposibles y te avisamos.</p>
""",
        "faq": [
            ("¿Cómo se calcula la probabilidad de que pasen dos cosas?", "Si son independientes, se multiplican: un 50 % y un 30 % dan un 15 %."),
            ("¿Cuándo se suman las probabilidades?", "Para calcular la de que pase una u otra. Si pueden pasar a la vez, hay que restar la parte común para no contarla dos veces."),
            ("¿Qué son sucesos independientes?", "Aquellos en los que saber que ha ocurrido uno no cambia la probabilidad del otro, como dos lanzamientos de una moneda."),
        ],
        "relacionadas": ["combinaciones-permutaciones", "porcentaje", "fracciones"],
    },
    {
        "slug": "escala-planos",
        "titulo": "Calculadora de escalas de planos y mapas",
        "titulo_seo": "Calcular escala de un plano o mapa: medida real y en el plano",
        "categoria": "matematicas",
        "descripcion": "Calcula la medida real a partir de un plano o mapa a escala (1:100, 1:50.000…) o la medida que tendrá en el plano una distancia real.",
        "palabras": ["escala", "plano", "mapa", "1:100", "1:50000", "medida real", "escala grafica", "escala numerica"],
        "intro": "Escribe el número de la escala (el 100 de 1:100), elige qué quieres calcular y escribe la medida.",
        "campos": [
            {"id": "e", "etiqueta": "Escala 1:", "valor": 50000, "min": 1, "paso": "any", "ayuda": "Si el plano dice 1:200, escribe 200. Si es una ampliación (2:1), escribe 0,5."},
            {"id": "dir", "etiqueta": "Quiero calcular", "tipo": "opciones", "valor": "real", "opciones": [("real", "La medida real (tengo la del plano)"), ("plano", "La medida en el plano (tengo la real)")]},
            {"id": "x", "etiqueta": "Medida en el plano", "valor": 5, "min": 0, "paso": "any", "unidad": "cm", "segun": {"dir": {"real": "Medida en el plano (cm)", "plano": "Medida real (m)"}}},
        ],
        "calculo": r"""
if (v.e <= 0) return "Escribe el número de la escala.";
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (v.dir === "real") {
  var cm = v.x * v.e;
  return [["Medida real", cm >= 100000 ? f(cm / 100000, 3) + " km" : cm >= 100 ? f(cm / 100, 2) + " m" : f(cm, 2) + " cm", "texto"], ["En metros", f(cm / 100, 2) + " m", "texto"], ["1 cm del plano equivale a", v.e >= 100000 ? f(v.e / 100000, 3) + " km" : f(v.e / 100, 2) + " m", "texto"]];
}
var p = v.x * 100 / v.e;
return [["Medida en el plano", p >= 1 ? f(p, 2) + " cm" : f(p * 10, 2) + " mm", "texto"], ["En milímetros", f(p * 10, 1) + " mm", "texto"], ["1 cm del plano equivale a", v.e >= 100000 ? f(v.e / 100000, 3) + " km" : f(v.e / 100, 2) + " m", "texto"]];
""",
        "explicacion": """
<h2>Cómo funciona una escala</h2>
<p>Una escala <strong>1:N</strong> significa que 1 unidad en el plano son N unidades en la realidad. En un plano 1:100, 1 cm del papel son 100 cm (1 m) reales; en un mapa 1:50.000, 1 cm son 50.000 cm, es decir, 500 m.</p>
<code class="formula">medida real = medida en el plano × N · medida en el plano = medida real / N</code>
<p>Ejemplo: en un mapa 1:50.000, 5 cm son 250.000 cm, es decir, 2,5 km. Al revés, una habitación de 4 m en un plano 1:50 mide 8 cm.</p>
<p>Las superficies no escalan igual: en un plano 1:100, 1 cm² del papel son 100 × 100 = 10.000 cm² (1 m²) reales. Para áreas, multiplica por N².</p>
<p>Escalas habituales: 1:50 y 1:100 en planos de viviendas, 1:500 y 1:1.000 en urbanismo, 1:25.000 y 1:50.000 en mapas topográficos y de senderismo.</p>
""",
        "faq": [
            ("¿Cuántos km es 1 cm en un mapa 1:50.000?", "Medio kilómetro (500 m)."),
            ("¿Qué significa escala 1:100?", "Que 1 cm del plano son 100 cm, o sea, 1 metro real."),
            ("¿Cómo saco la escala de un plano?", "Mide en el plano algo cuya medida real conozcas y divide: medida real / medida en el plano, ambas en la misma unidad. Ese número es la N de 1:N."),
        ],
        "relacionadas": ["regla-de-tres", "metros-pies", "area-figuras"],
    },
{
        "slug": "porcentaje-de-un-total",
        "titulo": "Calculadora de porcentajes de un total y repartos proporcionales",
        "titulo_seo": "Qué porcentaje es cada parte de un total y reparto proporcional",
        "categoria": "matematicas",
        "descripcion": "Calcula qué porcentaje del total representa cada cantidad de una lista y reparte un importe de forma proporcional: herencias, beneficios, gastos o votos.",
        "palabras": ["porcentaje del total", "reparto proporcional", "proporcion", "repartir", "porcentaje de cada uno", "beneficios socios", "reparto de gastos", "distribuir"],
        "intro": "Escribe cada parte con su nombre y su cantidad. Si quieres repartir un importe en la misma proporción, escríbelo abajo.",
        "campos": [
            {"id": "datos", "etiqueta": "Partes y cantidades", "tipo": "texto", "valor": "Ana 5000; Luis 3000; Marta 2000", "ejemplo": "Por ejemplo: Ana 5000; Luis 3000; Marta 2000", "ayuda": "Separa cada parte con punto y coma. El nombre es opcional."},
            {"id": "rep", "etiqueta": "Importe a repartir (opcional)", "valor": 1200, "min": 0, "paso": "any", "ayuda": "Pon 0 si solo quieres los porcentajes."},
        ],
        "calculo": r"""
var partes = String(v.datos).split(/[;\n]+/), lista = [], suma = 0;
for (var i = 0; i < partes.length; i++) {
  var t = partes[i].trim(); if (!t) continue;
  var m = t.match(/^(.*?)\s*(-?[\d.]*\d(?:,\d+)?)\s*$/);
  if (!m) return "No entiendo «" + t + "». Escribe un nombre y una cantidad, por ejemplo: Ana 5000.";
  var num = parseFloat(m[2].replace(/\.(?=\d{3}(\D|$))/g, "").replace(",", "."));
  if (!isFinite(num) || num < 0) return "La cantidad de «" + t + "» no es válida.";
  lista.push([m[1] || ("Parte " + (lista.length + 1)), num]); suma += num;
}
if (lista.length < 2) return "Escribe al menos dos partes.";
if (suma <= 0) return "La suma de las cantidades tiene que ser mayor que 0.";
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
var r = [["Total", f(suma), "texto"]];
for (var j = 0; j < lista.length; j++) {
  var pc = lista[j][1] / suma * 100, txt = f(pc) + " %";
  if (v.rep > 0) txt += " → " + f(v.rep * pc / 100);
  r.push([lista[j][0], txt, "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se suman todas las cantidades. El porcentaje de cada parte es su cantidad dividida entre el total y multiplicada por 100. Para repartir un importe de forma proporcional, se multiplica ese importe por el porcentaje de cada parte.</p>
<code class="formula">% de una parte = parte / total × 100 · lo que le toca = importe × parte / total</code>
<p>Ejemplo: tres socios aportan 5.000, 3.000 y 2.000 €. El total es 10.000 €, así que tienen el 50 %, el 30 % y el 20 %. Si hay 1.200 € de beneficios, les tocan 600, 360 y 240 €.</p>
<p>Sirve para repartir beneficios entre socios, gastos según el consumo, una herencia según cuotas, o para saber qué porcentaje de votos o de ventas tiene cada uno.</p>
""",
        "faq": [
            ("¿Cómo sé qué porcentaje es una cantidad de un total?", "Divide la cantidad entre el total y multiplica por 100: 30 de 120 es el 25 %."),
            ("¿Qué es un reparto proporcional directo?", "El que da más a quien tiene una cantidad mayor: cada uno recibe en proporción a lo que aportó, consumió o posee."),
            ("¿Por qué la suma de los porcentajes no da exactamente 100?", "Por el redondeo a dos decimales. Las cantidades repartidas sí suman el total, salvo diferencias de céntimos."),
        ],
        "relacionadas": ["regla-de-tres", "porcentaje", "repartir-gastos-viaje", "gastos-piso-compartido"],
    },
    {
        "slug": "area-terreno-irregular",
        "titulo": "Calculadora del área de un terreno de cuatro lados",
        "titulo_seo": "Calcular el área de un terreno irregular de 4 lados (m² y hectáreas)",
        "categoria": "matematicas",
        "descripcion": "Calcula la superficie de un terreno, una parcela o una habitación con cuatro lados distintos a partir de las medidas de los lados y una diagonal.",
        "palabras": ["area terreno", "terreno irregular", "cuadrilatero", "superficie parcela", "metros cuadrados terreno", "formula de heron", "cuatro lados", "medir finca"],
        "intro": "Mide los cuatro lados del terreno en orden (A-B, B-C, C-D y D-A) y, si puedes, la diagonal de A a C.",
        "campos": [
            {"id": "a", "etiqueta": "Lado A-B", "valor": 40, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "b", "etiqueta": "Lado B-C", "valor": 30, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "c", "etiqueta": "Lado C-D", "valor": 35, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "d", "etiqueta": "Lado D-A", "valor": 32, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "modo", "etiqueta": "¿Tienes la diagonal?", "tipo": "opciones", "valor": "diag", "opciones": [("diag", "Sí, he medido la diagonal A-C (exacto)"), ("no", "No, solo los cuatro lados (aproximado)")]},
            {"id": "p", "etiqueta": "Diagonal A-C", "valor": 48, "min": 0, "paso": "any", "unidad": "m", "segun": {"modo": {"diag": "Diagonal A-C", "no": None}}},
        ],
        "calculo": r"""
var heron = function (x, y, z) { var s = (x + y + z) / 2, q = s * (s - x) * (s - y) * (s - z); return q < 0 ? NaN : Math.sqrt(q); };
var A;
if (v.modo === "diag") {
  var t1 = heron(v.a, v.b, v.p), t2 = heron(v.c, v.d, v.p);
  if (!isFinite(t1) || !isFinite(t2) || t1 === 0 || t2 === 0) return "Con esas medidas no se pueden formar los dos triángulos: revisa los lados y la diagonal.";
  A = t1 + t2;
} else {
  var s = (v.a + v.b + v.c + v.d) / 2, q = (s - v.a) * (s - v.b) * (s - v.c) * (s - v.d);
  if (!(q > 0)) return "Con esas medidas no se puede cerrar un terreno de cuatro lados.";
  A = Math.sqrt(q);
}
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
return [["Superficie", f(A, 2) + " m²", "texto"], ["En hectáreas", f(A / 10000, 4) + " ha", "texto"], ["En áreas", f(A / 100, 2) + " a", "texto"], ["Perímetro", f(v.a + v.b + v.c + v.d, 2) + " m", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un terreno de cuatro lados distintos no queda definido solo con los lados: con las mismas medidas puede estar más o menos "aplastado". Por eso el método exacto es medir también una <strong>diagonal</strong>, que lo divide en dos triángulos. El área de cada triángulo se calcula con la <strong>fórmula de Herón</strong> y se suman:</p>
<code class="formula">área de un triángulo = √(s (s − a)(s − b)(s − c)), con s = (a + b + c) / 2</code>
<p>Ejemplo: lados de 40, 30, 35 y 32 m y una diagonal de 48 m. El primer triángulo (40, 30, 48) mide 598,0 m² y el segundo (35, 32, 48) 559,8 m², en total unos 1.157,8 m².</p>
<p>Si solo tienes los lados, la calculadora usa la fórmula de Brahmagupta, que da el área máxima posible con esas medidas (la de un cuadrilátero cuyos vértices caben en un círculo). En terrenos casi rectangulares se acerca mucho a la real, pero puede quedar por encima. Para escrituras y compraventas, la superficie válida es la del catastro o la de un topógrafo.</p>
""",
        "faq": [
            ("¿Por qué no sirve multiplicar la media de los lados?", "Multiplicar la media de los lados opuestos solo funciona en rectángulos; en terrenos irregulares da áreas mayores que la real."),
            ("¿Qué diagonal tengo que medir?", "La que une el vértice donde empieza el primer lado (A) con el vértice opuesto (C), es decir, la que separa los lados A-B y B-C de los lados C-D y D-A."),
            ("¿Y si el terreno tiene más de cuatro lados?", "Divídelo en triángulos con varias diagonales, calcula cada uno con la fórmula de Herón y suma las áreas."),
        ],
        "relacionadas": ["area-figuras", "hectareas-metros", "pitagoras", "escala-planos"],
    },
    {
        "slug": "media-ponderada",
        "titulo": "Calculadora de media ponderada",
        "titulo_seo": "Media ponderada: calcular la nota o el valor medio con pesos",
        "categoria": "matematicas",
        "descripcion": "Calcula la media ponderada de notas, precios o cualquier valor con sus pesos en porcentaje, créditos o unidades, paso a paso.",
        "palabras": ["media ponderada", "promedio ponderado", "nota ponderada", "pesos", "porcentaje de cada examen", "creditos", "precio medio ponderado"],
        "intro": "Escribe cada valor con su peso, separados por punto y coma. El peso puede ser un porcentaje, créditos o unidades.",
        "campos": [
            {"id": "datos", "etiqueta": "Valores y pesos", "tipo": "texto", "valor": "6,5 30; 8 50; 7 20", "ejemplo": "Valor y peso separados por un espacio: 6,5 30; 8 50; 7 20"},
        ],
        "calculo": r"""
var pares = String(v.datos).split(/[;\n]/).map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
if (!pares.length) return "Escribe al menos un valor con su peso.";
var sx = 0, sp = 0, n = 0, simple = 0;
for (var k = 0; k < pares.length; k++) {
  var t = pares[k].replace(/%/g, "").split(/\s+/);
  if (t.length !== 2) return "Revisa «" + pares[k] + "»: pon el valor y el peso separados por un espacio.";
  var x = parseFloat(t[0].replace(",", ".")), p = parseFloat(t[1].replace(",", "."));
  if (!isFinite(x) || !isFinite(p) || p < 0) return "Revisa «" + pares[k] + "»: el valor y el peso tienen que ser números.";
  sx += x * p; sp += p; n++; simple += x;
}
if (!(sp > 0)) return "La suma de los pesos tiene que ser mayor que 0.";
return [["Media ponderada", sx / sp, "num"], ["Suma de los pesos", sp, "num"], ["Suma de valor × peso", sx, "num"], ["Media simple (sin pesos)", simple / n, "num"], ["Número de valores", n, "int"]];
""",
        "explicacion": """
<h2>Qué es la media ponderada</h2>
<p>En la media simple todos los valores cuentan igual. En la <strong>media ponderada</strong> cada valor tiene un <strong>peso</strong> que indica cuánto cuenta: el porcentaje de un examen en la nota final, los créditos de una asignatura o las unidades compradas a cada precio.</p>
<code class="formula">media ponderada = (x₁·p₁ + x₂·p₂ + … + xₙ·pₙ) / (p₁ + p₂ + … + pₙ)</code>
<p>Ejemplo: un 6,5 que vale un 30 %, un 8 que vale un 50 % y un 7 que vale un 20 %. Suma de valor × peso: 6,5 × 30 + 8 × 50 + 7 × 20 = 195 + 400 + 140 = 735. Suma de pesos: 100. Media: 735 / 100 = <strong>7,35</strong>.</p>
<p>Los pesos no tienen que sumar 100: la fórmula divide entre su suma. Por eso sirve igual con créditos (6, 4,5, 9…) o con cantidades.</p>
""",
        "faq": [
            ("¿Los pesos tienen que sumar 100?", "No. Se divide entre la suma de los pesos, sea la que sea."),
            ("¿Cómo calculo el precio medio de unas acciones compradas a distintos precios?", "Pon cada precio con el número de acciones como peso: 10 50; 12 30."),
            ("¿Qué diferencia hay con la media normal?", "En la media normal todos los pesos son iguales; si das el mismo peso a todos, salen igual."),
        ],
        "relacionadas": ["nota-media", "nota-media-expediente", "media-mediana-moda", "nota-examen-final"],
    },
    {
        "slug": "porcentaje-de-error",
        "titulo": "Calculadora de error absoluto y relativo",
        "titulo_seo": "Porcentaje de error: error absoluto y relativo de una medida",
        "categoria": "matematicas",
        "descripcion": "Calcula el error absoluto, el error relativo y el porcentaje de error entre un valor medido y el valor real o teórico.",
        "palabras": ["porcentaje de error", "error relativo", "error absoluto", "error porcentual", "valor teorico", "valor experimental", "fisica", "laboratorio"],
        "intro": "Escribe el valor que has medido o calculado y el valor real o teórico.",
        "campos": [
            {"id": "med", "etiqueta": "Valor medido o experimental", "valor": 9.6, "paso": "any"},
            {"id": "real", "etiqueta": "Valor real o teórico", "valor": 9.81, "paso": "any"},
        ],
        "calculo": r"""
if (!isFinite(v.med) || !isFinite(v.real)) return "Escribe los dos valores.";
if (v.real === 0) return "El valor real no puede ser 0: el error relativo no se puede calcular.";
var ea = Math.abs(v.med - v.real), er = ea / Math.abs(v.real);
return [["Porcentaje de error", er * 100, "pct"], ["Error absoluto", ea, "num"], ["Error relativo", er.toLocaleString("es-ES", { maximumFractionDigits: 6 }), "texto"], ["Diferencia con signo (medido − real)", v.med - v.real, "num"], ["La medida es", v.med > v.real ? "mayor que el valor real (por exceso)" : v.med < v.real ? "menor que el valor real (por defecto)" : "exacta", "texto"]];
""",
        "explicacion": """
<h2>Error absoluto, relativo y porcentual</h2>
<ul>
<li><strong>Error absoluto</strong>: cuánto se aleja la medida del valor real, en las mismas unidades.</li>
<li><strong>Error relativo</strong>: el error absoluto dividido entre el valor real. No tiene unidades y permite comparar medidas de distinto tamaño.</li>
<li><strong>Porcentaje de error</strong>: el error relativo multiplicado por 100.</li>
</ul>
<code class="formula">Eₐ = |medido − real| · Eᵣ = Eₐ / |real| · % error = Eᵣ × 100</code>
<p>Ejemplo: en el laboratorio mides la gravedad y te sale 9,6 m/s², cuando el valor teórico es 9,81 m/s². Error absoluto: |9,6 − 9,81| = 0,21 m/s². Error relativo: 0,21 / 9,81 = 0,0214. Porcentaje de error: <strong>2,14 %</strong>.</p>
<p>Un error de 1 cm es grande si mides un lápiz y despreciable si mides un campo de fútbol: por eso el error relativo dice más sobre la calidad de una medida.</p>
""",
        "faq": [
            ("¿El porcentaje de error puede ser negativo?", "Normalmente se da en valor absoluto. La diferencia con signo indica si la medida se ha quedado corta o se ha pasado."),
            ("¿Qué porcentaje de error es aceptable?", "Depende del experimento; en prácticas escolares, por debajo del 5 % se suele considerar bueno."),
            ("¿Qué pasa si el valor real es 0?", "El error relativo no se puede calcular, porque habría que dividir entre 0."),
        ],
        "relacionadas": ["variacion-porcentual", "porcentaje", "media-mediana-moda", "regla-de-tres"],
    },
    {
        "slug": "regla-de-tres-inversa",
        "titulo": "Calculadora de regla de tres inversa",
        "titulo_seo": "Regla de tres inversa: más obreros, menos días (con ejemplo)",
        "categoria": "matematicas",
        "descripcion": "Resuelve una regla de tres inversa: si una cantidad aumenta, la otra disminuye. Obreros y días, grifos y horas, velocidad y tiempo.",
        "palabras": ["regla de tres inversa", "proporcionalidad inversa", "obreros y dias", "inversamente proporcional", "regla de tres inversamente proporcional", "grifos y horas"],
        "intro": "Escribe la situación que conoces (por ejemplo, 4 obreros tardan 12 días) y la nueva cantidad (6 obreros). La calculadora te dice cuánto sale ahora.",
        "campos": [
            {"id": "a1", "etiqueta": "Cantidad conocida (por ejemplo, obreros)", "valor": 4, "min": 0, "paso": "any"},
            {"id": "b1", "etiqueta": "Resultado conocido (por ejemplo, días que tardan)", "valor": 12, "min": 0, "paso": "any"},
            {"id": "a2", "etiqueta": "Nueva cantidad (por ejemplo, obreros ahora)", "valor": 6, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
if (!(v.a1 > 0) || !(v.b1 > 0) || !(v.a2 > 0)) return "Escribe tres números mayores que 0.";
var k = v.a1 * v.b1, x = k / v.a2;
var fm = function (n) { return n.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
return [["Nuevo resultado", x, "num"], ["Producto constante (cantidad × resultado)", k, "num"], ["Planteamiento", fm(v.a1) + " × " + fm(v.b1) + " = " + fm(v.a2) + " × x  →  x = " + fm(k) + " / " + fm(v.a2) + " = " + fm(x), "texto"], ["Cambio del resultado", (x / v.b1 - 1) * 100, "pct"]];
""",
        "explicacion": """
<h2>Cuándo es una regla de tres inversa</h2>
<p>Dos magnitudes son <strong>inversamente proporcionales</strong> cuando, si una se multiplica por 2, la otra se divide entre 2. Ocurre con los obreros y los días que tardan en una obra, los grifos y las horas que tarda en llenarse un depósito o la velocidad y el tiempo de un viaje.</p>
<p>En estos casos el producto de las dos cantidades no cambia, así que:</p>
<code class="formula">a₁ × b₁ = a₂ × x  →  x = a₁ × b₁ / a₂</code>
<p>Ejemplo: 4 obreros tardan 12 días en hacer una obra. ¿Cuánto tardarán 6 obreros? 4 × 12 = 48 días de trabajo; 48 / 6 = <strong>8 días</strong>.</p>
<p>Si al aumentar una cantidad la otra también aumenta (más kilos, más precio), la regla de tres es <strong>directa</strong>: usa la calculadora de regla de tres normal.</p>
""",
        "faq": [
            ("¿Cómo sé si es directa o inversa?", "Pregúntate qué pasa si duplicas la primera cantidad: si la segunda también se duplica, es directa; si se reduce a la mitad, es inversa."),
            ("¿A 60 km/h tardo 2 horas, cuánto tardo a 80 km/h?", "60 × 2 = 120; 120 / 80 = 1,5 horas, es decir, 1 hora y media."),
            ("¿Sirve para la regla de tres compuesta?", "No directamente. En la compuesta intervienen tres o más magnitudes; puedes resolverla encadenando varias reglas de tres simples."),
        ],
        "relacionadas": ["regla-de-tres", "porcentaje", "fracciones", "velocidad-media"],
    },
    {
        "slug": "perimetro-figuras",
        "titulo": "Calculadora de perímetro de figuras",
        "titulo_seo": "Perímetro de cuadrado, rectángulo, triángulo, círculo y polígonos",
        "categoria": "matematicas",
        "descripcion": "Calcula el perímetro de un cuadrado, rectángulo, triángulo, círculo (longitud de la circunferencia) o polígono regular.",
        "palabras": ["perimetro", "calcular perimetro", "perimetro del circulo", "longitud de la circunferencia", "perimetro rectangulo", "perimetro triangulo", "poligono regular", "perimetro hexagono"],
        "intro": "Elige la figura y escribe sus medidas, todas en la misma unidad (cm, m…). El perímetro sale en esa unidad.",
        "campos": [
            {"id": "fig", "etiqueta": "¿Qué figura es?", "tipo": "opciones", "valor": "rectangulo",
             "opciones": [("rectangulo", "Rectángulo"), ("cuadrado", "Cuadrado"), ("triangulo", "Triángulo"), ("circulo", "Círculo"), ("poligono", "Polígono regular (pentágono, hexágono…)")]},
            {"id": "a", "etiqueta": "Largo", "valor": 5, "min": 0, "paso": "any",
             "segun": {"fig": {"rectangulo": "Largo", "cuadrado": "Lado", "triangulo": "Lado 1", "circulo": "Radio (la mitad del diámetro)", "poligono": "Lado"}}},
            {"id": "b", "etiqueta": "Ancho", "valor": 4, "min": 0, "paso": "any",
             "segun": {"fig": {"rectangulo": "Ancho", "cuadrado": None, "triangulo": "Lado 2", "circulo": None, "poligono": None}}},
            {"id": "c", "etiqueta": "Lado 3", "valor": 3, "min": 0, "paso": "any",
             "segun": {"fig": {"rectangulo": None, "cuadrado": None, "triangulo": "Lado 3", "circulo": None, "poligono": None}}},
            {"id": "n", "etiqueta": "Número de lados", "valor": 6, "min": 3, "paso": 1,
             "segun": {"fig": {"rectangulo": None, "cuadrado": None, "triangulo": None, "circulo": None, "poligono": "Número de lados"}}},
        ],
        "calculo": r"""
var f = v.fig, p;
if (!(v.a > 0)) return "Escribe una medida mayor que 0.";
if (f === "cuadrado") { p = 4 * v.a; return [["Perímetro", p, "num"], ["Fórmula", "4 × lado", "texto"]]; }
if (f === "rectangulo") { if (!(v.b > 0)) return "Escribe el ancho."; p = 2 * (v.a + v.b); return [["Perímetro", p, "num"], ["Fórmula", "2 × (largo + ancho)", "texto"]]; }
if (f === "circulo") { p = 2 * Math.PI * v.a; return [["Perímetro (longitud de la circunferencia)", p, "num"], ["Diámetro", 2 * v.a, "num"], ["Fórmula", "2 × π × radio", "texto"]]; }
if (f === "triangulo") {
  if (!(v.b > 0) || !(v.c > 0)) return "Escribe los tres lados.";
  var m = Math.max(v.a, v.b, v.c);
  if (m >= v.a + v.b + v.c - m) return "Con esos lados no se puede formar un triángulo: el lado mayor tiene que ser menor que la suma de los otros dos.";
  p = v.a + v.b + v.c; return [["Perímetro", p, "num"], ["Fórmula", "lado 1 + lado 2 + lado 3", "texto"]];
}
var n = Math.round(v.n);
if (!(n >= 3)) return "Un polígono tiene al menos 3 lados.";
p = n * v.a;
return [["Perímetro", p, "num"], ["Fórmula", n + " lados × lado", "texto"], ["Apotema", v.a / (2 * Math.tan(Math.PI / n)), "num"], ["Área", p * (v.a / (2 * Math.tan(Math.PI / n))) / 2, "num"]];
""",
        "explicacion": """
<h2>Qué es el perímetro</h2>
<p>El perímetro es la longitud del borde de una figura: lo que medirías si la rodearas con una cinta. Se expresa en unidades de longitud (cm, m), no en unidades cuadradas como el área.</p>
<ul>
<li><strong>Cuadrado</strong>: P = 4 × lado.</li>
<li><strong>Rectángulo</strong>: P = 2 × (largo + ancho).</li>
<li><strong>Triángulo</strong>: P = suma de los tres lados.</li>
<li><strong>Círculo</strong>: P = 2 × π × radio (o π × diámetro). Se llama longitud de la circunferencia.</li>
<li><strong>Polígono regular</strong>: P = número de lados × lado. Además se calcula la apotema (a = lado / (2 × tan(180° / n))) y el área (perímetro × apotema / 2).</li>
</ul>
<p>Ejemplo: un rectángulo de 5 × 4 m tiene un perímetro de 2 × (5 + 4) = <strong>18 m</strong>. Es lo que necesitarías de rodapié o de valla para rodearlo.</p>
""",
        "faq": [
            ("¿Cuál es el perímetro de un círculo de 10 cm de diámetro?", "π × 10 ≈ 31,42 cm."),
            ("¿El perímetro y el área son lo mismo?", "No. El perímetro mide el borde (m) y el área, la superficie de dentro (m²)."),
            ("¿Para qué sirve en la vida real?", "Para saber cuántos metros de valla, rodapié, cenefa o cable necesitas alrededor de algo."),
        ],
        "relacionadas": ["area-figuras", "volumen", "pitagoras", "area-terreno-irregular"],
    },
    {
        "slug": "notacion-cientifica",
        "titulo": "Calculadora de notación científica",
        "titulo_seo": "Notación científica: convertir números y al revés, paso a paso",
        "categoria": "matematicas",
        "descripcion": "Pasa un número a notación científica (3,45 × 10⁻⁴) o de notación científica a número decimal normal, con la mantisa y el exponente.",
        "palabras": ["notacion cientifica", "pasar a notacion cientifica", "notacion cientifica a decimal", "potencias de 10", "mantisa", "exponente", "numeros muy grandes", "numeros muy pequeños"],
        "intro": "Escribe un número normal (0,000345 o 150000000) o en notación científica (3,45e-4 o 3,45 × 10^-4). Usa la coma para los decimales.",
        "campos": [
            {"id": "x", "etiqueta": "Número", "tipo": "texto", "valor": "0,000345", "ejemplo": "Por ejemplo: 0,000345 · 150000000 · 3,45 × 10^-4 · 6,02e23"},
        ],
        "calculo": r"""
var s = String(v.x).replace(/\s+/g, "").replace(/·/g, "x").replace(/×/g, "x").replace(/X/g, "x");
var m = s.match(/^([+-]?[0-9.,]+)(?:x10\^?\(?([+\-−]?\d+)\)?|[eE]([+\-−]?\d+))?$/);
if (!m) return "Escribe un número como 0,000345 o 3,45 × 10^-4.";
var base = m[1];
if (base.indexOf(",") >= 0) base = base.replace(/\./g, "").replace(",", ".");
else if ((base.match(/\./g) || []).length > 1) base = base.replace(/\./g, "");
var exp = m[2] || m[3] || "0";
var x = parseFloat(base) * Math.pow(10, parseInt(exp.replace("−", "-"), 10));
if (!isFinite(x)) return "El número es demasiado grande o no se entiende.";
if (x === 0) return [["En notación científica", "0 × 10⁰", "texto"], ["Número decimal", "0", "texto"]];
var e = Math.floor(Math.log10(Math.abs(x)));
var man = parseFloat((x / Math.pow(10, e)).toPrecision(12));
if (Math.abs(man) >= 10) { man = man / 10; e += 1; }
var sup = function (n) { var d = "⁰¹²³⁴⁵⁶⁷⁸⁹"; return String(n).replace("-", "⁻").replace(/\d/g, function (c) { return d[+c]; }); };
var manTxt = man.toLocaleString("es-ES", { maximumFractionDigits: 10 });
var dec = x.toLocaleString("es-ES", { maximumSignificantDigits: 15 });
return [["En notación científica", manTxt + " × 10" + sup(e), "texto"], ["Número decimal", dec, "texto"], ["Mantisa", manTxt, "texto"], ["Exponente", e, "int"], ["Formato de calculadora", String(man).replace(".", ",") + "E" + e, "texto"]];
""",
        "explicacion": """
<h2>Cómo se escribe un número en notación científica</h2>
<p>La notación científica expresa un número como una <strong>mantisa</strong> (un número entre 1 y 10, sin llegar a 10) multiplicada por una <strong>potencia de 10</strong>:</p>
<code class="formula">número = m × 10ⁿ, con 1 ≤ |m| &lt; 10</code>
<ul>
<li>Para un número grande, la coma se desplaza a la izquierda y el exponente es positivo: 150 000 000 = 1,5 × 10⁸.</li>
<li>Para un número pequeño, la coma se desplaza a la derecha y el exponente es negativo: 0,000345 = 3,45 × 10⁻⁴ (la coma se ha movido 4 posiciones).</li>
</ul>
<p>Para volver al número decimal, se hace al revés: el exponente dice cuántas posiciones hay que mover la coma. Las calculadoras científicas lo muestran como 3,45E-4.</p>
""",
        "faq": [
            ("¿Cómo se escribe 6,02 × 10²³?", "Escríbelo como 6,02e23 o 6,02 × 10^23 y la calculadora te dará el número completo."),
            ("¿La mantisa puede ser 10?", "No: tiene que ser mayor o igual que 1 y menor que 10. 10 × 10³ se escribe 1 × 10⁴."),
            ("¿Qué significa el exponente negativo?", "Que el número es menor que 1: 10⁻³ es 0,001."),
        ],
        "relacionadas": ["potencias", "raiz-cuadrada", "logaritmos", "fracciones"],
    },
    {
        "slug": "decimal-a-fraccion",
        "titulo": "Calculadora de decimal a fracción",
        "titulo_seo": "Pasar un número decimal a fracción (también periódicos)",
        "categoria": "matematicas",
        "descripcion": "Convierte un número decimal en fracción simplificada, incluidos los decimales periódicos como 0,333… o 0,1666…, con el número mixto.",
        "palabras": ["decimal a fraccion", "pasar decimal a fraccion", "fraccion generatriz", "decimal periodico a fraccion", "0,75 en fraccion", "convertir decimal en fraccion", "periodico puro", "periodico mixto"],
        "intro": "Escribe el número decimal con coma. Si es periódico, pon entre paréntesis las cifras que se repiten: 0,(3) es 0,333… y 0,1(6) es 0,1666…",
        "campos": [
            {"id": "x", "etiqueta": "Número decimal", "tipo": "texto", "valor": "0,75", "ejemplo": "Por ejemplo: 0,75 · 2,125 · 0,(3) · 1,2(45)"},
        ],
        "calculo": r"""
var s = String(v.x).replace(/\s+/g, "").replace(".", ",");
var m = s.match(/^([+-]?)(\d*)(?:,(\d*)(?:\((\d+)\))?)?$/);
if (!m || (m[2] === "" && !m[3] && !m[4])) return "Escribe un número decimal como 0,75 o un periódico como 0,1(6).";
var neg = m[1] === "-", I = m[2] || "0", A = m[3] || "", P = m[4] || "";
if ((I + A + P).length > 18) return "Usa como mucho 18 cifras en total.";
var num, den, diez = function (k) { var r = 1n; for (var i = 0; i < k; i++) r *= 10n; return r; };
if (P) { num = BigInt(I + A + P) - BigInt(I + A); den = diez(A.length) * (diez(P.length) - 1n); }
else { num = BigInt(I + A); den = diez(A.length); }
var a = num, b = den; while (b) { var t = a % b; a = b; b = t; }
if (a === 0n) a = 1n;
num /= a; den /= a;
var sg = neg && num !== 0n ? "−" : "";
var ent = num / den, resto = num % den;
var mixto = den === 1n ? sg + ent : (ent > 0n ? sg + ent + " y " + resto + "/" + den : sg + num + "/" + den);
var tipo = P ? (A ? "periódico mixto" : "periódico puro") : "decimal exacto";
return [["Fracción simplificada", sg + num + "/" + den, "texto"], ["Número mixto", mixto, "texto"], ["Numerador", sg + num, "texto"], ["Denominador", String(den), "texto"], ["Tipo de decimal", tipo, "texto"], ["Valor aproximado", (neg ? -1 : 1) * Number(num) / Number(den), "num"]];
""",
        "explicacion": """
<h2>Cómo pasar un decimal a fracción</h2>
<p><strong>Decimal exacto</strong>: se pone el número sin coma en el numerador y un 1 seguido de tantos ceros como decimales en el denominador, y se simplifica. Ejemplo: 0,75 = 75/100 = <strong>3/4</strong> (dividiendo entre 25).</p>
<p><strong>Decimal periódico</strong>: se usa la fracción generatriz.</p>
<code class="formula">fracción = (número sin coma − parte que no se repite) / (tantos 9 como cifras del periodo, seguidos de tantos 0 como cifras no periódicas tras la coma)</code>
<ul>
<li>0,(3) = 3/9 = 1/3.</li>
<li>0,1(6) = (16 − 1) / 90 = 15/90 = 1/6.</li>
<li>1,2(45) = (1245 − 12) / 990 = 1233/990 = 137/110.</li>
</ul>
<p>La simplificación se hace dividiendo numerador y denominador entre su máximo común divisor.</p>
""",
        "faq": [
            ("¿Cómo escribo 0,666…?", "Pon 0,(6): el resultado es 2/3."),
            ("¿Y 0,999…?", "0,(9) es exactamente 1: la calculadora da 1/1."),
            ("¿Qué es un número mixto?", "Una parte entera y una fracción menor que 1: 2,125 = 17/8 = 2 y 1/8."),
        ],
        "relacionadas": ["fracciones", "mcd-mcm", "porcentaje", "notacion-cientifica"],
    },
    {
        "slug": "logaritmos",
        "titulo": "Calculadora de logaritmos",
        "titulo_seo": "Calculadora de logaritmos: base 10, neperiano (ln) y cualquier base",
        "categoria": "matematicas",
        "descripcion": "Calcula el logaritmo de un número en base 10, en base e (neperiano o ln), en base 2 o en cualquier otra base, con la comprobación.",
        "palabras": ["logaritmo", "calculadora de logaritmos", "logaritmo neperiano", "ln", "logaritmo en base 2", "log10", "logaritmo decimal", "cambio de base"],
        "intro": "Escribe el número y elige la base del logaritmo.",
        "campos": [
            {"id": "x", "etiqueta": "Número", "valor": 1000, "paso": "any"},
            {"id": "b", "etiqueta": "Base", "tipo": "opciones", "valor": "10",
             "opciones": [("10", "Base 10 (logaritmo decimal)"), ("e", "Base e (logaritmo neperiano, ln)"), ("2", "Base 2"), ("otra", "Otra base")]},
            {"id": "ob", "etiqueta": "Base", "valor": 3, "paso": "any", "segun": {"b": {"10": None, "e": None, "2": None, "otra": "Base"}}},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "El logaritmo solo existe para números mayores que 0.";
var b = v.b === "10" ? 10 : v.b === "e" ? Math.E : v.b === "2" ? 2 : v.ob;
if (!(b > 0) || b === 1) return "La base tiene que ser mayor que 0 y distinta de 1.";
var r = Math.log(v.x) / Math.log(b);
if (Math.abs(r - Math.round(r)) < 1e-12) r = Math.round(r);
var fm = function (n) { return n.toLocaleString("es-ES", { maximumFractionDigits: 10 }); };
var bt = v.b === "e" ? "e" : fm(b);
return [["Logaritmo", fm(r), "texto"], ["Comprobación", bt + " elevado a " + fm(r) + " = " + fm(Math.pow(b, r)), "texto"], ["Logaritmo decimal (log₁₀)", fm(Math.log10(v.x)), "texto"], ["Logaritmo neperiano (ln)", fm(Math.log(v.x)), "texto"], ["Logaritmo en base 2", fm(Math.log2(v.x)), "texto"]];
""",
        "explicacion": """
<h2>Qué es un logaritmo</h2>
<p>El logaritmo en base b de un número x es el exponente al que hay que elevar b para obtener x:</p>
<code class="formula">log_b(x) = y  ⇔  bʸ = x</code>
<p>Ejemplo: log₁₀(1000) = 3, porque 10³ = 1000. log₂(8) = 3, porque 2³ = 8.</p>
<ul>
<li><strong>Logaritmo decimal</strong> (log): base 10. Se usa en la escala de decibelios, el pH o la escala de Richter.</li>
<li><strong>Logaritmo neperiano</strong> (ln): base e ≈ 2,71828. Aparece en el interés compuesto continuo y en el crecimiento de poblaciones.</li>
<li><strong>Base 2</strong>: muy usada en informática (bits).</li>
</ul>
<p>Para cualquier otra base se usa el <strong>cambio de base</strong>: log_b(x) = ln(x) / ln(b).</p>
""",
        "faq": [
            ("¿Por qué no existe el logaritmo de 0 o de un número negativo?", "Porque ninguna potencia de una base positiva da 0 ni un número negativo."),
            ("¿Cuánto es el logaritmo de 1?", "0 en cualquier base, porque cualquier número elevado a 0 es 1."),
            ("¿Cómo calculo log₃(81)?", "Elige «Otra base», pon 3 y el número 81: el resultado es 4."),
        ],
        "relacionadas": ["potencias", "raiz-cuadrada", "notacion-cientifica", "interes-compuesto"],
    },
    {
        "slug": "pendiente-porcentaje-grados",
        "titulo": "Calculadora de pendiente en porcentaje y grados",
        "titulo_seo": "Pendiente: pasar de porcentaje a grados y calcularla con el desnivel",
        "categoria": "matematicas",
        "descripcion": "Calcula la pendiente de una rampa, un tejado o una carretera en porcentaje y en grados a partir del desnivel, o convierte entre % y grados.",
        "palabras": ["pendiente", "pendiente en porcentaje", "pendiente en grados", "porcentaje a grados", "grados a porcentaje", "desnivel", "pendiente rampa", "pendiente tejado", "inclinacion"],
        "intro": "Elige qué datos tienes: el desnivel y la distancia horizontal, la pendiente en porcentaje o la pendiente en grados.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué datos tienes?", "tipo": "opciones", "valor": "dist",
             "opciones": [("dist", "Desnivel y distancia horizontal"), ("pct", "Pendiente en porcentaje"), ("grad", "Pendiente en grados")]},
            {"id": "h", "etiqueta": "Desnivel (altura que sube)", "valor": 1, "min": 0, "paso": "any",
             "segun": {"modo": {"dist": "Desnivel (altura que sube)", "pct": None, "grad": None}}},
            {"id": "d", "etiqueta": "Distancia horizontal (en la misma unidad)", "valor": 12, "min": 0, "paso": "any",
             "segun": {"modo": {"dist": "Distancia horizontal (en la misma unidad)", "pct": "Distancia horizontal (opcional, para el desnivel)", "grad": "Distancia horizontal (opcional, para el desnivel)"}}},
            {"id": "p", "etiqueta": "Pendiente", "valor": 10, "min": 0, "paso": "any", "unidad": "%",
             "segun": {"modo": {"dist": None, "pct": "Pendiente", "grad": None}}},
            {"id": "g", "etiqueta": "Ángulo", "valor": 30, "min": 0, "max": 89.99, "paso": "any", "unidad": "°",
             "segun": {"modo": {"dist": None, "pct": None, "grad": "Ángulo"}}},
        ],
        "calculo": r"""
var t;
if (v.modo === "dist") { if (!(v.d > 0) || !(v.h >= 0)) return "Escribe el desnivel y una distancia horizontal mayor que 0."; t = v.h / v.d; }
else if (v.modo === "pct") { if (!(v.p >= 0)) return "Escribe la pendiente en porcentaje."; t = v.p / 100; }
else { if (!(v.g >= 0) || v.g >= 90) return "El ángulo tiene que estar entre 0 y 90 grados."; t = Math.tan(v.g * Math.PI / 180); }
var grados = Math.atan(t) * 180 / Math.PI;
var r = [["Pendiente en porcentaje", t * 100, "pct"], ["Pendiente en grados", grados, "num"]];
r.push(["Proporción", t > 0 ? "1 : " + (1 / t).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " (sube 1 por cada " + (1 / t).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " en horizontal)" : "plano", "texto"]);
if (v.d > 0) { var h = v.modo === "dist" ? v.h : t * v.d; r.push(["Desnivel", h, "num"]); r.push(["Longitud inclinada (de la rampa o el faldón)", Math.sqrt(h * h + v.d * v.d), "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula una pendiente</h2>
<p>La pendiente indica cuánto sube un terreno, una rampa o un tejado por cada unidad que avanza en horizontal.</p>
<code class="formula">pendiente (%) = desnivel / distancia horizontal × 100 · ángulo = arctan(desnivel / distancia horizontal)</code>
<p>Ejemplo: una rampa que sube 1 m en 12 m de distancia horizontal tiene una pendiente de 1 / 12 = 8,33 %, que equivale a <strong>4,76°</strong>. La longitud real de la rampa, medida sobre la inclinación, es √(1² + 12²) = 12,04 m.</p>
<p>Ojo: el porcentaje y los grados <strong>no son proporcionales</strong>. Una pendiente del 100 % no son 90°, sino 45° (sube lo mismo que avanza). Por eso las señales de carretera (en %) y los tejados (a menudo en grados) no se pueden comparar a ojo.</p>
<p>La distancia horizontal es la proyección en el plano, no la que mides sobre la propia rampa. Si solo tienes la longitud inclinada L y el desnivel h, la horizontal es √(L² − h²).</p>
""",
        "faq": [
            ("¿Cuántos grados son un 10 % de pendiente?", "Unos 5,71°."),
            ("¿Una pendiente del 100 % es vertical?", "No: es una inclinación de 45°. Una pared vertical tendría una pendiente infinita."),
            ("¿Cómo mido la pendiente de un tejado?", "Mide la altura entre el alero y la cumbrera y la distancia horizontal entre ambos, y escríbelas en el modo «Desnivel y distancia horizontal»."),
        ],
        "relacionadas": ["pitagoras", "porcentaje", "escala-planos", "area-figuras"],
    },
    {
        "slug": "redondear-numeros",
        "titulo": "Calculadora para redondear números",
        "titulo_seo": "Redondear números: a decimales, decenas, centenas o cifras significativas",
        "categoria": "matematicas",
        "descripcion": "Redondea un número a los decimales que quieras, a la unidad, decena, centena o millar, o a cifras significativas. También redondeo hacia arriba y hacia abajo.",
        "palabras": ["redondear", "redondear decimales", "redondear a la decena", "redondear a la centena", "cifras significativas", "redondeo", "truncar"],
        "intro": "Escribe el número y elige a qué quieres redondearlo.",
        "campos": [
            {"id": "x", "etiqueta": "Número", "valor": 1234.5678, "paso": "any"},
            {"id": "modo", "etiqueta": "Redondear a", "tipo": "opciones", "valor": "dec", "opciones": [("dec", "Decimales"), ("u", "La unidad"), ("d", "La decena"), ("c", "La centena"), ("m", "El millar"), ("sig", "Cifras significativas")]},
            {"id": "n", "etiqueta": "Número de decimales", "valor": 2, "min": 0, "max": 15, "paso": 1,
             "segun": {"modo": {"sig": "Cifras significativas", "u": None, "d": None, "c": None, "m": None}}},
        ],
        "calculo": r"""
if (typeof v.x !== "number" || isNaN(v.x)) return "Escribe un número.";
var n = Math.round(v.n);
var d = { u: 0, d: -1, c: -2, m: -3 }[v.modo];
if (v.modo === "dec") { if (!(n >= 0 && n <= 15)) return "Elige entre 0 y 15 decimales."; d = n; }
if (v.modo === "sig") {
  if (!(n >= 1 && n <= 15)) return "Elige entre 1 y 15 cifras significativas.";
  d = v.x === 0 ? 0 : n - 1 - Math.floor(Math.log10(Math.abs(v.x)));
}
if (d > 15) d = 15;
var sc = function (x) { return Number((x * Math.pow(10, d)).toPrecision(15)); };
var back = function (y) { return Number((y / Math.pow(10, d)).toPrecision(15)); };
var red = function (fn) { var s = v.x < 0 ? -1 : 1; var r = fn === Math.round ? s * back(Math.round(sc(Math.abs(v.x)))) : back(fn(sc(v.x))); return r === 0 ? 0 : r; };
var t = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: Math.max(d, 0), useGrouping: true }); };
return [["Número redondeado", t(red(Math.round)), "texto"], ["Redondeo hacia abajo", t(red(Math.floor)), "texto"], ["Redondeo hacia arriba", t(red(Math.ceil)), "texto"], ["Truncado (cortar sin redondear)", t(red(Math.trunc)), "texto"]];
""",
        "explicacion": """
<h2>Cómo se redondea un número</h2>
<p>Para redondear se mira la primera cifra que se va a quitar:</p>
<ul>
<li>Si es <strong>5 o mayor</strong>, la última cifra que se queda sube una unidad.</li>
<li>Si es <strong>menor que 5</strong>, la última cifra que se queda se deja igual.</li>
</ul>
<p>Ejemplo: 1.234,5678 redondeado a 2 decimales es <strong>1.234,57</strong>, porque la cifra que se quita es un 7. A la centena es 1.200, porque la cifra de las decenas es un 3.</p>
<p>Los <strong>redondeos hacia abajo y hacia arriba</strong> (suelo y techo) van siempre al valor inferior o superior, sin mirar la cifra siguiente. El <strong>truncado</strong> corta las cifras sin redondear, y en los negativos se acerca a cero. En los números negativos, el redondeo normal se hace sobre el valor absoluto: −2,5 se redondea a −3.</p>
<p>Las <strong>cifras significativas</strong> se cuentan desde la primera cifra distinta de cero: 0,004567 con 2 cifras significativas es 0,0046.</p>
""",
        "faq": [
            ("¿Cómo se redondea 2,45 a un decimal?", "A 2,5, porque la cifra que se quita es un 5."),
            ("¿Cuánto es 1.850 redondeado a la centena?", "1.900, porque la cifra de las decenas es un 5."),
            ("¿Qué diferencia hay entre redondear y truncar?", "Truncar corta las cifras sin mirar la siguiente: 3,99 truncado a la unidad es 3, y redondeado es 4."),
        ],
        "relacionadas": ["notacion-cientifica", "decimal-a-fraccion", "porcentaje-de-error", "raiz-cuadrada"],
    },
    {
        "slug": "seno-coseno-tangente",
        "titulo": "Calculadora de seno, coseno y tangente",
        "titulo_seo": "Seno, coseno y tangente de un ángulo (en grados o radianes) y sus inversas",
        "categoria": "matematicas",
        "descripcion": "Calcula el seno, el coseno y la tangente de un ángulo en grados o radianes, o el ángulo a partir de su valor (arcoseno, arcocoseno y arcotangente).",
        "palabras": ["seno", "coseno", "tangente", "calculadora trigonometrica", "arcoseno", "arcotangente", "sen cos tan", "grados a radianes", "trigonometria"],
        "intro": "Elige si quieres las razones trigonométricas de un ángulo o, al revés, el ángulo a partir de un valor.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "dir", "opciones": [("dir", "Seno, coseno y tangente de un ángulo"), ("inv", "El ángulo a partir de un valor (funciones inversas)")]},
            {"id": "a", "etiqueta": "Ángulo", "valor": 30, "paso": "any", "segun": {"modo": {"inv": "Valor del seno, coseno o tangente"}}},
            {"id": "u", "etiqueta": "El ángulo está en", "tipo": "opciones", "valor": "deg", "opciones": [("deg", "Grados (°)"), ("rad", "Radianes")], "segun": {"modo": {"inv": None}}},
        ],
        "calculo": r"""
if (typeof v.a !== "number" || isNaN(v.a)) return "Escribe un número.";
var lim = function (x) { var r = Math.round(x * 1e12) / 1e12; return r === 0 ? 0 : r; };
var t = function (x) { return lim(x).toLocaleString("es-ES", { maximumFractionDigits: 8 }); };
if (v.modo === "inv") {
  var g = function (r) { return t(r * 180 / Math.PI) + "° = " + t(r) + " rad"; };
  var r = [];
  if (v.a >= -1 && v.a <= 1) { r.push(["Arcoseno (ángulo cuyo seno es " + t(v.a) + ")", g(Math.asin(v.a)), "texto"]); r.push(["Arcocoseno (ángulo cuyo coseno es " + t(v.a) + ")", g(Math.acos(v.a)), "texto"]); }
  else r.push(["Arcoseno y arcocoseno", "No existen: el seno y el coseno solo valen entre −1 y 1", "texto"]);
  r.push(["Arcotangente (ángulo cuya tangente es " + t(v.a) + ")", g(Math.atan(v.a)), "texto"]);
  return r;
}
var rad = v.u === "deg" ? v.a * Math.PI / 180 : v.a;
var s = lim(Math.sin(rad)), c = lim(Math.cos(rad));
return [["Seno", t(s), "texto"], ["Coseno", t(c), "texto"], ["Tangente", c === 0 ? "No existe (el coseno es 0)" : t(s / c), "texto"],
  [v.u === "deg" ? "Ángulo en radianes" : "Ángulo en grados", v.u === "deg" ? t(rad) + " rad" : t(v.a * 180 / Math.PI) + "°", "texto"]];
""",
        "explicacion": """
<h2>Qué son el seno, el coseno y la tangente</h2>
<p>En un triángulo rectángulo, para uno de sus ángulos agudos:</p>
<ul>
<li><strong>Seno</strong> = cateto opuesto / hipotenusa.</li>
<li><strong>Coseno</strong> = cateto contiguo / hipotenusa.</li>
<li><strong>Tangente</strong> = cateto opuesto / cateto contiguo = seno / coseno.</li>
</ul>
<code class="formula">radianes = grados × π / 180 · tan α = sen α / cos α</code>
<p>Ejemplo: sen 30° = 0,5, cos 30° ≈ 0,866 y tan 30° ≈ 0,5774. La tangente de 90° no existe, porque el coseno vale 0 y no se puede dividir entre 0.</p>
<p>Las <strong>funciones inversas</strong> hacen el camino contrario: el arcoseno de 0,5 es el ángulo cuyo seno es 0,5, es decir, 30°. El arcoseno devuelve ángulos entre −90° y 90°, el arcocoseno entre 0° y 180° y la arcotangente entre −90° y 90°.</p>
""",
        "faq": [
            ("¿Cuánto vale el seno de 45°?", "√2 / 2 ≈ 0,7071, igual que el coseno de 45°."),
            ("¿Por qué mi calculadora da otro resultado?", "Seguramente está en radianes y tú escribiste grados, o al revés. Comprueba el modo (DEG o RAD)."),
            ("¿Cuántos grados es un radián?", "180 / π ≈ 57,2958°."),
        ],
        "relacionadas": ["pitagoras", "pendiente-porcentaje-grados", "area-figuras", "logaritmos"],
    },
    {
        "slug": "descomposicion-factores-primos",
        "titulo": "Descomposición en factores primos",
        "titulo_seo": "Descomponer un número en factores primos y saber si es primo",
        "categoria": "matematicas",
        "descripcion": "Descompón un número en factores primos, comprueba si es primo y obtén todos sus divisores. Con el método paso a paso explicado.",
        "palabras": ["factores primos", "descomposicion en factores primos", "es primo", "numero primo", "factorizar", "divisores de un numero", "factorizacion"],
        "intro": "Escribe un número entero entre 2 y un billón.",
        "campos": [
            {"id": "n", "etiqueta": "Número", "valor": 360, "min": 2, "paso": 1},
        ],
        "calculo": r"""
var n = v.n;
if (!(n >= 2) || Math.floor(n) !== n) return "Escribe un número entero mayor o igual que 2.";
if (n > 1e12) return "Escribe un número de como mucho un billón (1.000.000.000.000).";
var f = [], m = n, p = 2;
while (p * p <= m) { var e = 0; while (m % p === 0) { m /= p; e++; } if (e) f.push([p, e]); p += p === 2 ? 1 : 2; }
if (m > 1) f.push([m, 1]);
var sup = { 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
var pot = function (e) { return e === 1 ? "" : String(e).split("").map(function (d) { return sup[d]; }).join(""); };
var desc = f.map(function (x) { return x[0].toLocaleString("es-ES") + pot(x[1]); }).join(" · ");
var nd = f.reduce(function (a, x) { return a * (x[1] + 1); }, 1);
var r = [["¿Es primo?", f.length === 1 && f[0][1] === 1 ? "Sí, " + n.toLocaleString("es-ES") + " es un número primo" : "No, es compuesto", "texto"], ["Descomposición en factores primos", desc, "texto"], ["Número de divisores", nd, "int"]];
if (nd <= 100) {
  var d = [1];
  f.forEach(function (x) { var nuevos = []; d.forEach(function (a) { var q = 1; for (var i = 1; i <= x[1]; i++) { q *= x[0]; nuevos.push(a * q); } }); d = d.concat(nuevos); });
  d.sort(function (a, b) { return a - b; });
  r.push(["Divisores", d.map(function (x) { return x.toLocaleString("es-ES"); }).join(", "), "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se descompone un número en factores primos</h2>
<p>Un número <strong>primo</strong> solo se puede dividir entre 1 y entre sí mismo (2, 3, 5, 7, 11, 13…). Todo número mayor que 1 se puede escribir de una única forma como producto de primos.</p>
<p>El método: se divide el número entre el primo más pequeño posible (2) tantas veces como se pueda, luego entre 3, luego entre 5, y así sucesivamente hasta llegar a 1.</p>
<p>Ejemplo con 360: 360 / 2 = 180, / 2 = 90, / 2 = 45, / 3 = 15, / 3 = 5, / 5 = 1. Por tanto, 360 = <strong>2³ · 3² · 5</strong>.</p>
<code class="formula">número de divisores = (a + 1) · (b + 1) · (c + 1) … con a, b, c los exponentes</code>
<p>Para 360: (3 + 1) · (2 + 1) · (1 + 1) = 24 divisores. Para saber si un número es primo basta con probar los primos hasta su raíz cuadrada: si ninguno lo divide, es primo.</p>
""",
        "faq": [
            ("¿El 1 es primo?", "No. Por convenio, los primos tienen exactamente dos divisores distintos, y el 1 solo tiene uno."),
            ("¿Para qué sirve descomponer en factores primos?", "Para calcular el máximo común divisor y el mínimo común múltiplo, simplificar fracciones y raíces."),
            ("¿Cuál es el único primo par?", "El 2. Todos los demás números pares son divisibles entre 2."),
        ],
        "relacionadas": ["mcd-mcm", "fracciones", "raiz-cuadrada", "potencias"],
    },
    {
        "slug": "distancia-entre-dos-puntos",
        "titulo": "Distancia entre dos puntos y punto medio",
        "titulo_seo": "Distancia entre dos puntos del plano, punto medio y pendiente",
        "categoria": "matematicas",
        "descripcion": "Calcula la distancia entre dos puntos del plano, el punto medio del segmento, la pendiente y la ecuación de la recta que pasa por ellos.",
        "palabras": ["distancia entre dos puntos", "punto medio", "pendiente de una recta", "ecuacion de la recta", "coordenadas", "geometria analitica", "segmento"],
        "intro": "Escribe las coordenadas (x, y) de los dos puntos.",
        "campos": [
            {"id": "x1", "etiqueta": "x del punto A", "valor": 1, "paso": "any"},
            {"id": "y1", "etiqueta": "y del punto A", "valor": 2, "paso": "any"},
            {"id": "x2", "etiqueta": "x del punto B", "valor": 4, "paso": "any"},
            {"id": "y2", "etiqueta": "y del punto B", "valor": 6, "paso": "any"},
        ],
        "calculo": r"""
var ok = ["x1", "y1", "x2", "y2"].every(function (k) { return typeof v[k] === "number" && !isNaN(v[k]); });
if (!ok) return "Escribe las cuatro coordenadas.";
var dx = v.x2 - v.x1, dy = v.y2 - v.y1;
var t = function (x) { var r = Math.round(x * 1e10) / 1e10; return (r === 0 ? 0 : r).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var r = [["Distancia entre A y B", Math.sqrt(dx * dx + dy * dy), "num"], ["Punto medio", "(" + t((v.x1 + v.x2) / 2) + " ; " + t((v.y1 + v.y2) / 2) + ")", "texto"]];
if (dx === 0 && dy === 0) return [["Distancia entre A y B", 0, "num"], ["Aviso", "Los dos puntos son el mismo", "texto"]];
if (dx === 0) { r.push(["Pendiente", "No existe: la recta es vertical", "texto"], ["Ecuación de la recta", "x = " + t(v.x1), "texto"]); return r; }
var m = dy / dx, b = v.y1 - m * v.x1;
r.push(["Pendiente (m)", t(m), "texto"]);
var bb = Math.round(b * 1e10) / 1e10;
r.push(["Ecuación de la recta", m === 0 ? "y = " + t(b) : "y = " + t(m) + "x" + (bb > 0 ? " + " + t(b) : bb < 0 ? " − " + t(-b) : ""), "texto"]);
r.push(["Ángulo con el eje x", t(Math.atan(m) * 180 / Math.PI) + "°", "texto"]);
return r;
""",
        "explicacion": """
<h2>Fórmula de la distancia entre dos puntos</h2>
<p>La distancia entre A(x₁, y₁) y B(x₂, y₂) sale del teorema de Pitágoras: la diferencia de las x y la diferencia de las y son los catetos de un triángulo rectángulo, y la distancia es la hipotenusa.</p>
<code class="formula">d = √((x₂ − x₁)² + (y₂ − y₁)²) · punto medio = ((x₁ + x₂) / 2 ; (y₁ + y₂) / 2) · m = (y₂ − y₁) / (x₂ − x₁)</code>
<p>Ejemplo: entre A(1, 2) y B(4, 6), las diferencias son 3 y 4, así que d = √(9 + 16) = <strong>5</strong>. El punto medio es (2,5 ; 4) y la pendiente, 4 / 3 ≈ 1,3333.</p>
<p>La ecuación de la recta que pasa por los dos puntos es y = m·x + b, donde b = y₁ − m·x₁. Si los dos puntos tienen la misma x, la recta es vertical y su pendiente no existe.</p>
""",
        "faq": [
            ("¿La distancia puede ser negativa?", "No. Es una raíz cuadrada de una suma de cuadrados, así que siempre es 0 o positiva."),
            ("¿Importa el orden de los puntos?", "No: la distancia, el punto medio y la pendiente salen iguales si intercambias A y B."),
            ("¿Y en tres dimensiones?", "Se añade el término (z₂ − z₁)² dentro de la raíz."),
        ],
        "relacionadas": ["pitagoras", "pendiente-porcentaje-grados", "seno-coseno-tangente", "perimetro-figuras"],
    },
    {
        "slug": "nota-sobre-10",
        "titulo": "Convertir una nota a escala sobre 10",
        "titulo_seo": "Pasar una nota sobre 20, sobre 7 o sobre 100 a nota sobre 10",
        "categoria": "matematicas",
        "descripcion": "Convierte una nota de cualquier escala (sobre 20, sobre 7, sobre 100…) a nota sobre 10, de forma proporcional o haciendo coincidir el aprobado con el 5.",
        "palabras": ["nota sobre 10", "pasar nota sobre 20 a 10", "convertir nota", "nota sobre 7", "equivalencia de notas", "escala de notas", "nota sobre 100"],
        "intro": "Escribe tu nota, la nota máxima y la mínima de la escala y, si quieres, la nota con la que se aprueba en esa escala.",
        "campos": [
            {"id": "x", "etiqueta": "Tu nota", "valor": 14, "paso": "any"},
            {"id": "max", "etiqueta": "Nota máxima de la escala", "valor": 20, "paso": "any"},
            {"id": "min", "etiqueta": "Nota mínima de la escala", "valor": 0, "paso": "any"},
            {"id": "ap", "etiqueta": "Nota con la que se aprueba en esa escala", "valor": 10, "paso": "any"},
        ],
        "calculo": r"""
if ([v.x, v.max, v.min].some(function (a) { return typeof a !== "number" || isNaN(a); })) return "Escribe tu nota y los límites de la escala.";
if (!(v.max > v.min)) return "La nota máxima tiene que ser mayor que la mínima.";
if (v.x < v.min || v.x > v.max) return "Tu nota tiene que estar entre la mínima y la máxima de la escala.";
var p = (v.x - v.min) / (v.max - v.min) * 10;
var cal = function (n) { return n < 5 ? "Suspenso" : n < 7 ? "Aprobado" : n < 9 ? "Notable" : "Sobresaliente"; };
var r = [["Nota sobre 10 (proporcional)", p, "num"], ["Porcentaje de la nota máxima", p * 10, "pct"]];
if (typeof v.ap === "number" && v.ap > v.min && v.ap < v.max) {
  var q = v.x < v.ap ? 5 * (v.x - v.min) / (v.ap - v.min) : 5 + 5 * (v.x - v.ap) / (v.max - v.ap);
  r.push(["Nota sobre 10 con el aprobado en el 5", q, "num"], ["Calificación equivalente en España", cal(Math.round(q * 10) / 10), "texto"]);
} else r.push(["Calificación equivalente en España", cal(Math.round(p * 10) / 10), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se pasa una nota a escala sobre 10</h2>
<p>La forma más sencilla es una <strong>regla de tres</strong>: se calcula qué parte de la escala has conseguido y se multiplica por 10.</p>
<code class="formula">nota sobre 10 = (nota − mínima) / (máxima − mínima) × 10</code>
<p>Ejemplo: un 14 sobre 20 es (14 − 0) / 20 × 10 = <strong>7</strong>. Un 5,5 en la escala chilena (de 1 a 7) es (5,5 − 1) / 6 × 10 = 7,5.</p>
<p>El problema es que no todas las escalas aprueban a la mitad: en Chile se aprueba con un 4 sobre 7 y en muchos sistemas con un 60 %. Por eso te damos también una segunda nota que hace coincidir el aprobado de la escala original con el 5: lo que está por debajo del aprobado se reparte entre 0 y 5 y lo que está por encima, entre 5 y 10.</p>
<p>La calificación en letras sigue la escala del Real Decreto 1125/2003 para estudios universitarios en España: suspenso (0–4,9), aprobado (5–6,9), notable (7–8,9) y sobresaliente (9–10). Para convalidar un título extranjero, el ministerio competente en universidades aplica sus propias tablas de equivalencia, que son las que cuentan oficialmente.</p>
""",
        "faq": [
            ("¿Cuánto es un 12 sobre 20 en nota sobre 10?", "Un 6 proporcional. Si en esa escala se aprueba con 10, con el aprobado en el 5 sale un 6 igualmente."),
            ("¿Cuánto es un 4 sobre 7 en Chile?", "Proporcionalmente, un 5 sobre 10 (escala de 1 a 7). Como el 4 es el aprobado, también equivale a un 5."),
            ("¿Esta conversión sirve para homologar un título?", "No es oficial: la equivalencia de notas para homologaciones la fija el Ministerio con sus propias tablas por país."),
        ],
        "relacionadas": ["nota-media", "nota-media-expediente", "nota-examen-final", "regla-de-tres"],
    },
{
        "slug": "desviacion-tipica",
        "titulo": "Calculadora de desviación típica y varianza",
        "titulo_seo": "Calcular la desviación típica (estándar) y la varianza paso a paso",
        "categoria": "matematicas",
        "descripcion": "Calcula la desviación típica o estándar y la varianza de una lista de datos, de población y de muestra, con el coeficiente de variación.",
        "palabras": ["desviacion tipica", "desviacion estandar", "varianza", "coeficiente de variacion", "dispersion", "estadistica", "muestra", "poblacion"],
        "intro": "Escribe o pega los datos separados por espacios, punto y coma o saltos de línea. Para los decimales puedes usar coma o punto.",
        "campos": [
            {"id": "datos", "etiqueta": "Lista de datos", "tipo": "texto", "valor": "2 4 4 4 5 5 7 9", "ejemplo": "Por ejemplo: 2 4 4 4 5 5 7 9"},
            {"id": "tipo", "etiqueta": "Los datos son", "tipo": "opciones", "valor": "p", "opciones": [("p", "Toda la población (divide entre n)"), ("m", "Una muestra (divide entre n − 1)")]},
        ],
        "calculo": r"""
var trozos = String(v.datos || "").trim().split(/[\s;]+/), xs = [];
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i].replace(/,$/, "");
  if (t === "") continue;
  var partes = (t.match(/,/g) || []).length > 1 ? t.split(",") : [t];
  for (var j = 0; j < partes.length; j++) {
    if (partes[j] === "") continue;
    var n = Number(partes[j].replace(",", "."));
    if (!isFinite(n)) return "No entiendo «" + partes[j] + "». Escribe solo números separados por espacios.";
    xs.push(n);
  }
}
var N = xs.length;
if (N < 2) return "Escribe al menos dos números.";
var media = xs.reduce(function (a, b) { return a + b; }, 0) / N;
var sc = xs.reduce(function (a, x) { return a + (x - media) * (x - media); }, 0);
var div = v.tipo === "m" ? N - 1 : N;
var va = sc / div, de = Math.sqrt(va);
var fmt = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
return [[v.tipo === "m" ? "Desviación típica (muestra)" : "Desviación típica (población)", fmt(de), "texto"],
  ["Varianza", fmt(va), "texto"], ["Media", fmt(media), "texto"], ["Cantidad de datos (n)", N, "int"],
  ["Suma de cuadrados de las desviaciones", fmt(sc), "texto"],
  ["Coeficiente de variación", media !== 0 ? fmt(de / Math.abs(media) * 100) + " %" : "No se puede calcular (la media es 0)", "texto"],
  [v.tipo === "m" ? "Desviación típica si fuera la población" : "Desviación típica si fuera una muestra", fmt(Math.sqrt(sc / (v.tipo === "m" ? N : N - 1))), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula la desviación típica</h2>
<p>La desviación típica (o desviación estándar) mide cuánto se separan los datos de su media. Se calcula en cuatro pasos:</p>
<ol>
<li>Calcula la media de los datos.</li>
<li>Resta la media a cada dato y eleva el resultado al cuadrado.</li>
<li>Suma esos cuadrados y divide entre n (población) o entre n − 1 (muestra). Eso es la <strong>varianza</strong>.</li>
<li>Haz la raíz cuadrada de la varianza.</li>
</ol>
<code class="formula">σ = √( Σ(x − media)² ÷ n ) · s = √( Σ(x − media)² ÷ (n − 1) )</code>
<p>Ejemplo: con 2, 4, 4, 4, 5, 5, 7 y 9, la media es 5 y la suma de cuadrados es 9 + 1 + 1 + 1 + 0 + 0 + 4 + 16 = 32. La varianza de población es 32 ÷ 8 = 4 y la desviación típica, <strong>2</strong>.</p>
<p>Usa la fórmula de <strong>población</strong> si tienes todos los datos que te interesan (las notas de toda la clase) y la de <strong>muestra</strong> si son solo una parte con la que quieres estimar el total (una encuesta). El <strong>coeficiente de variación</strong> es la desviación típica dividida entre la media: sirve para comparar la dispersión de datos con escalas distintas.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre varianza y desviación típica?", "La desviación típica es la raíz cuadrada de la varianza. Tiene las mismas unidades que los datos, por eso se interpreta mejor."),
            ("¿Por qué en la muestra se divide entre n − 1?", "Porque al usar la media de la muestra en lugar de la real, la dispersión sale algo más pequeña de lo que es. Dividir entre n − 1 corrige ese sesgo."),
            ("¿Qué es una desviación típica alta?", "Que los datos están muy repartidos alrededor de la media. Depende de la escala: por eso se usa el coeficiente de variación para comparar."),
        ],
        "relacionadas": ["media-mediana-moda", "media-ponderada", "tamano-muestra", "nota-media"],
    },
    {
        "slug": "tamano-muestra",
        "titulo": "Calculadora del tamaño de muestra para una encuesta",
        "titulo_seo": "Calcular el tamaño de muestra según el nivel de confianza y el margen de error",
        "categoria": "matematicas",
        "descripcion": "Calcula cuántas personas hay que encuestar según la población, el nivel de confianza (90, 95 o 99 %) y el margen de error que aceptas.",
        "palabras": ["tamaño de muestra", "tamaño muestral", "calcular muestra encuesta", "margen de error", "nivel de confianza", "poblacion finita", "cuantas encuestas"],
        "intro": "Escribe cuántas personas forman la población (0 si es muy grande o no lo sabes), el nivel de confianza y el margen de error. Si no tienes una estimación previa, deja la proporción en el 50 %.",
        "campos": [
            {"id": "pob", "etiqueta": "Tamaño de la población", "valor": 10000, "min": 0, "ayuda": "Pon 0 si es muy grande o desconocida."},
            {"id": "conf", "etiqueta": "Nivel de confianza", "tipo": "opciones", "valor": "95", "opciones": [("90", "90 %"), ("95", "95 % (el más usado)"), ("99", "99 %")]},
            {"id": "e", "etiqueta": "Margen de error", "valor": 5, "min": 0, "unidad": "%"},
            {"id": "p", "etiqueta": "Proporción esperada", "valor": 50, "min": 0, "max": 100, "unidad": "%", "ayuda": "El 50 % da la muestra más grande, la opción más segura."},
        ],
        "calculo": r"""
var z = { 90: 1.645, 95: 1.96, 99: 2.576 }[v.conf];
var e = v.e / 100, p = v.p / 100;
if (!(e > 0 && e < 1)) return "El margen de error tiene que estar entre 0 y 100 % (lo habitual es entre 1 y 10 %).";
if (!(p > 0 && p < 1)) return "La proporción esperada tiene que estar entre 0 y 100 % (sin incluirlos). Si no lo sabes, pon 50.";
if (v.pob < 0) return "El tamaño de la población no puede ser negativo.";
var n0 = z * z * p * (1 - p) / (e * e);
var n = v.pob > 0 ? n0 / (1 + (n0 - 1) / v.pob) : n0;
var r = [["Tamaño de muestra", Math.ceil(n - 1e-9), "int"], ["Muestra para población infinita", Math.ceil(n0 - 1e-9), "int"], ["Valor de z usado", z.toLocaleString("es-ES"), "texto"]];
if (v.pob > 0) r.push(["Porcentaje de la población a encuestar", Math.ceil(n - 1e-9) / v.pob * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula el tamaño de una muestra</h2>
<p>Para estimar una proporción (por ejemplo, qué porcentaje de clientes está satisfecho) con un nivel de confianza y un margen de error, se usa esta fórmula:</p>
<code class="formula">n₀ = z² × p × (1 − p) ÷ e² · con población finita: n = n₀ ÷ (1 + (n₀ − 1) ÷ N)</code>
<ul>
<li><strong>z</strong>: depende del nivel de confianza: 1,645 para el 90 %, 1,96 para el 95 % y 2,576 para el 99 %.</li>
<li><strong>p</strong>: la proporción que esperas encontrar. Si no lo sabes, se usa 0,5 (50 %), que da el tamaño más grande.</li>
<li><strong>e</strong>: el margen de error en tanto por uno (5 % = 0,05).</li>
<li><strong>N</strong>: el tamaño de la población. Si es muy grande, la corrección apenas cambia el resultado.</li>
</ul>
<p>Ejemplo: con 95 % de confianza, 5 % de error y p = 50 %, n₀ = 1,96² × 0,25 ÷ 0,0025 = 384,16. Para una población de 10.000 personas, n = 384,16 ÷ (1 + 383,16 ÷ 10.000) ≈ <strong>370</strong> encuestas.</p>
<p>La fórmula supone que la muestra es aleatoria. Si solo responde quien quiere, el error real puede ser mucho mayor que el calculado.</p>
""",
        "faq": [
            ("¿Cuántas encuestas necesito para una población grande?", "Con 95 % de confianza y 5 % de margen de error, 385 respuestas. Con un 3 % de error, 1.068."),
            ("¿Qué nivel de confianza uso?", "El 95 % es el estándar en estudios de mercado y trabajos académicos. El 99 % exige muestras bastante más grandes."),
            ("¿Por qué se usa una proporción del 50 %?", "Porque p × (1 − p) es máximo con p = 0,5. Así te aseguras de que la muestra sea suficiente sea cual sea el resultado."),
        ],
        "relacionadas": ["desviacion-tipica", "probabilidad", "porcentaje", "media-mediana-moda"],
    },
    {
        "slug": "ecuacion-primer-grado",
        "titulo": "Calculadora de ecuaciones de primer grado paso a paso",
        "titulo_seo": "Resolver ecuaciones de primer grado (ax + b = cx + d) paso a paso",
        "categoria": "matematicas",
        "descripcion": "Resuelve ecuaciones de primer grado del tipo ax + b = cx + d y te muestra los pasos: agrupar términos, despejar la x y comprobar el resultado.",
        "palabras": ["ecuacion de primer grado", "ecuaciones lineales", "despejar x", "resolver ecuacion", "ax + b = c", "paso a paso", "ecuaciones 1 grado"],
        "intro": "Escribe los coeficientes de la ecuación a·x + b = c·x + d. Si no hay x a la derecha, deja c en 0. Por ejemplo, 3x + 5 = 11 es a = 3, b = 5, c = 0 y d = 11.",
        "campos": [
            {"id": "a", "etiqueta": "a (número que multiplica a la x, a la izquierda)", "valor": 3, "paso": "any"},
            {"id": "b", "etiqueta": "b (número suelto, a la izquierda)", "valor": 5, "paso": "any"},
            {"id": "c", "etiqueta": "c (número que multiplica a la x, a la derecha)", "valor": 1, "paso": "any"},
            {"id": "d", "etiqueta": "d (número suelto, a la derecha)", "valor": 11, "paso": "any"},
        ],
        "calculo": r"""
var f = function (x) { return (Math.abs(x) < 1e-12 ? 0 : x).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var term = function (k, s) { return (k < 0 ? "− " : "+ ") + f(Math.abs(k)) + s; };
var ec = f(v.a) + "x " + term(v.b, "") + " = " + f(v.c) + "x " + term(v.d, "");
var A = v.a - v.c, B = v.d - v.b;
var r = [];
if (Math.abs(A) < 1e-12) {
  r.push(["Solución", Math.abs(B) < 1e-12 ? "Infinitas soluciones: la igualdad se cumple para cualquier x" : "No tiene solución: queda " + f(-B) + " = 0, que es falso", "texto"]);
  r.push(["Ecuación", ec, "texto"]);
  return r;
}
var x = B / A;
var frac = "";
if ([v.a, v.b, v.c, v.d].every(function (k) { return Number.isInteger(k); })) {
  var g = function (p, q) { return q ? g(q, p % q) : Math.abs(p); };
  var m = g(B, A), nu = B / m, de = A / m;
  if (de < 0) { nu = -nu; de = -de; }
  if (de !== 1) frac = " = " + nu + "/" + de;
}
r.push(["Solución", "x = " + f(x) + frac, "texto"]);
r.push(["Ecuación", ec, "texto"]);
r.push(["Paso 1: x a un lado y números al otro", f(v.a) + "x − " + (v.c < 0 ? "(" + f(v.c) + ")" : f(v.c)) + "x = " + f(v.d) + " − " + (v.b < 0 ? "(" + f(v.b) + ")" : f(v.b)), "texto"]);
r.push(["Paso 2: agrupar", f(A) + "x = " + f(B), "texto"]);
r.push(["Paso 3: despejar x", "x = " + f(B) + " ÷ " + (A < 0 ? "(" + f(A) + ")" : f(A)) + " = " + f(x), "texto"]);
r.push(["Comprobación", f(v.a * x + v.b) + " = " + f(v.c * x + v.d), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se resuelve una ecuación de primer grado</h2>
<p>Una ecuación de primer grado es una igualdad en la que la incógnita x aparece sin elevar a ninguna potencia. Cualquiera se puede escribir como a·x + b = c·x + d y se resuelve en tres pasos:</p>
<ol>
<li><strong>Transponer términos</strong>: pasa las x a un lado y los números al otro. Lo que suma pasa restando y lo que resta pasa sumando.</li>
<li><strong>Agrupar</strong>: suma los términos semejantes, de modo que quede (a − c)·x = d − b.</li>
<li><strong>Despejar</strong>: divide entre el número que multiplica a la x.</li>
</ol>
<code class="formula">x = (d − b) ÷ (a − c)</code>
<p>Ejemplo: 3x + 5 = x + 11 → 3x − x = 11 − 5 → 2x = 6 → <strong>x = 3</strong>. Comprobación: 3·3 + 5 = 14 y 3 + 11 = 14.</p>
<p>Si al agrupar desaparece la x (a = c), hay dos casos: si también coinciden los números, la ecuación tiene infinitas soluciones; si no, no tiene ninguna.</p>
""",
        "faq": [
            ("¿Cómo resuelvo 2x − 4 = 10?", "Pasa el −4 sumando: 2x = 14. Divide entre 2: x = 7. En la calculadora es a = 2, b = −4, c = 0 y d = 10."),
            ("¿Y si la ecuación tiene paréntesis?", "Quita primero los paréntesis multiplicando: 2(x + 3) = 4x se convierte en 2x + 6 = 4x, que es a = 2, b = 6, c = 4 y d = 0."),
            ("¿Y si tiene fracciones?", "Multiplica todos los términos por el mínimo común múltiplo de los denominadores para quitarlas, o escribe los coeficientes en decimal."),
        ],
        "relacionadas": ["ecuacion-segundo-grado", "sistema-ecuaciones-2x2", "regla-de-tres", "fracciones"],
    },
    {
        "slug": "sistema-ecuaciones-2x2",
        "titulo": "Calculadora de sistemas de dos ecuaciones con dos incógnitas",
        "titulo_seo": "Resolver sistemas de ecuaciones 2x2 paso a paso (regla de Cramer)",
        "categoria": "matematicas",
        "descripcion": "Resuelve un sistema de dos ecuaciones lineales con dos incógnitas (x e y), te dice si es compatible o incompatible y muestra los determinantes.",
        "palabras": ["sistema de ecuaciones", "sistemas 2x2", "dos ecuaciones dos incognitas", "regla de cramer", "metodo de sustitucion", "reduccion", "igualacion", "resolver sistema"],
        "intro": "Escribe los coeficientes de las dos ecuaciones en la forma a·x + b·y = c. Si una incógnita no aparece, su coeficiente es 0; si va restando, escríbelo en negativo.",
        "campos": [
            {"id": "a1", "etiqueta": "Ecuación 1: número que multiplica a la x", "valor": 2, "paso": "any"},
            {"id": "b1", "etiqueta": "Ecuación 1: número que multiplica a la y", "valor": 3, "paso": "any"},
            {"id": "c1", "etiqueta": "Ecuación 1: resultado (después del =)", "valor": 12, "paso": "any"},
            {"id": "a2", "etiqueta": "Ecuación 2: número que multiplica a la x", "valor": 1, "paso": "any"},
            {"id": "b2", "etiqueta": "Ecuación 2: número que multiplica a la y", "valor": -1, "paso": "any"},
            {"id": "c2", "etiqueta": "Ecuación 2: resultado (después del =)", "valor": 1, "paso": "any"},
        ],
        "calculo": r"""
var f = function (x) { return (Math.abs(x) < 1e-12 ? 0 : x).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var ec = function (a, b, c) { return f(a) + "x " + (b < 0 ? "− " : "+ ") + f(Math.abs(b)) + "y = " + f(c); };
var D = v.a1 * v.b2 - v.a2 * v.b1, Dx = v.c1 * v.b2 - v.c2 * v.b1, Dy = v.a1 * v.c2 - v.a2 * v.c1;
var r = [];
if (Math.abs(D) < 1e-12) {
  var nulas = [v.a1, v.b1, v.a2, v.b2].every(function (k) { return k === 0; });
  if (nulas) return "Escribe los coeficientes de las ecuaciones: todos los de x e y son 0.";
  var comp = Math.abs(Dx) < 1e-12 && Math.abs(Dy) < 1e-12;
  r.push(["Solución", comp ? "Sistema compatible indeterminado: infinitas soluciones (las dos ecuaciones son la misma recta)" : "Sistema incompatible: no tiene solución (las rectas son paralelas)", "texto"]);
} else {
  r.push(["Solución", "x = " + f(Dx / D) + " · y = " + f(Dy / D), "texto"]);
  r.push(["Tipo de sistema", "Compatible determinado (una única solución)", "texto"]);
}
r.push(["Ecuación 1", ec(v.a1, v.b1, v.c1), "texto"]);
r.push(["Ecuación 2", ec(v.a2, v.b2, v.c2), "texto"]);
r.push(["Determinante del sistema (D)", f(D), "texto"]);
r.push(["Dx y Dy", f(Dx) + " y " + f(Dy), "texto"]);
if (Math.abs(D) >= 1e-12) r.push(["Comprobación", f(v.a1 * Dx / D + v.b1 * Dy / D) + " = " + f(v.c1) + " · " + f(v.a2 * Dx / D + v.b2 * Dy / D) + " = " + f(v.c2), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se resuelve un sistema de dos ecuaciones</h2>
<p>Un sistema de dos ecuaciones lineales con dos incógnitas tiene la forma:</p>
<code class="formula">a₁x + b₁y = c₁ · a₂x + b₂y = c₂</code>
<p>La calculadora usa la <strong>regla de Cramer</strong>, que da directamente la solución con tres determinantes:</p>
<code class="formula">D = a₁b₂ − a₂b₁ · x = (c₁b₂ − c₂b₁) ÷ D · y = (a₁c₂ − a₂c₁) ÷ D</code>
<p>Ejemplo: 2x + 3y = 12 y x − y = 1. D = 2·(−1) − 1·3 = −5; x = (12·(−1) − 1·3) ÷ (−5) = <strong>3</strong>; y = (2·1 − 1·12) ÷ (−5) = <strong>2</strong>.</p>
<p>Si D = 0, las dos rectas son paralelas: si además Dx y Dy son 0, son la misma recta y hay infinitas soluciones (sistema compatible indeterminado); si no, no hay ninguna (incompatible). El resultado es el mismo que obtendrías por sustitución, igualación o reducción, los métodos que se enseñan en el instituto.</p>
""",
        "faq": [
            ("¿Qué método es mejor: sustitución, igualación o reducción?", "Todos dan el mismo resultado. Sustitución va bien si una incógnita tiene coeficiente 1; reducción, si los coeficientes se anulan fácilmente al sumar o restar."),
            ("¿Cómo escribo x − y = 1?", "Coeficiente de x = 1, coeficiente de y = −1 y resultado = 1."),
            ("¿Qué significa que un sistema sea incompatible?", "Que no hay ningún par de valores que cumpla las dos ecuaciones a la vez: gráficamente, dos rectas paralelas que nunca se cortan."),
        ],
        "relacionadas": ["ecuacion-primer-grado", "ecuacion-segundo-grado", "distancia-entre-dos-puntos"],
    },
    {
        "slug": "resolver-triangulo",
        "titulo": "Calculadora para resolver triángulos: lados, ángulos y área",
        "titulo_seo": "Resolver un triángulo: calcular lados, ángulos, área y perímetro",
        "categoria": "matematicas",
        "descripcion": "Resuelve cualquier triángulo a partir de tres lados, dos lados y el ángulo que forman, o un lado y dos ángulos: lados, ángulos, área y perímetro.",
        "palabras": ["resolver triangulo", "calcular angulos triangulo", "teorema del coseno", "teorema del seno", "area triangulo tres lados", "formula de heron", "triangulo"],
        "intro": "Elige qué datos conoces. Los lados se llaman a, b y c, y cada ángulo (A, B y C) es el opuesto al lado con su misma letra. Los ángulos van en grados.",
        "campos": [
            {"id": "modo", "etiqueta": "Conozco", "tipo": "opciones", "valor": "lll", "opciones": [("lll", "Los tres lados"), ("lal", "Dos lados y el ángulo que forman"), ("ala", "Un lado y los dos ángulos de sus extremos")]},
            {"id": "a", "etiqueta": "Lado a", "valor": 3, "min": 0, "segun": {"modo": {"lll": "Lado a", "lal": None, "ala": "Lado a"}}},
            {"id": "b", "etiqueta": "Lado b", "valor": 4, "min": 0, "segun": {"modo": {"lll": "Lado b", "lal": "Lado b", "ala": None}}},
            {"id": "c", "etiqueta": "Lado c", "valor": 5, "min": 0, "segun": {"modo": {"lll": "Lado c", "lal": "Lado c", "ala": None}}},
            {"id": "ga", "etiqueta": "Ángulo A (entre los lados b y c)", "valor": 60, "min": 0, "unidad": "°", "segun": {"modo": {"lll": None, "lal": "Ángulo A (entre los lados b y c)", "ala": None}}},
            {"id": "gb", "etiqueta": "Ángulo B", "valor": 50, "min": 0, "unidad": "°", "segun": {"modo": {"lll": None, "lal": None, "ala": "Ángulo B"}}},
            {"id": "gc", "etiqueta": "Ángulo C", "valor": 70, "min": 0, "unidad": "°", "segun": {"modo": {"lll": None, "lal": None, "ala": "Ángulo C"}}},
        ],
        "calculo": r"""
var rad = Math.PI / 180, a, b, c, A, B, C;
var acos = function (x) { return Math.acos(Math.max(-1, Math.min(1, x))) / rad; };
if (v.modo === "lll") {
  a = v.a; b = v.b; c = v.c;
  if (!(a > 0 && b > 0 && c > 0)) return "Escribe los tres lados.";
  if (a + b <= c || a + c <= b || b + c <= a) return "Con esos lados no se puede formar un triángulo: cada lado tiene que ser menor que la suma de los otros dos.";
  A = acos((b * b + c * c - a * a) / (2 * b * c)); B = acos((a * a + c * c - b * b) / (2 * a * c)); C = 180 - A - B;
} else if (v.modo === "lal") {
  b = v.b; c = v.c; A = v.ga;
  if (!(b > 0 && c > 0)) return "Escribe los lados b y c.";
  if (!(A > 0 && A < 180)) return "El ángulo A tiene que estar entre 0 y 180 grados.";
  a = Math.sqrt(b * b + c * c - 2 * b * c * Math.cos(A * rad));
  B = acos((a * a + c * c - b * b) / (2 * a * c)); C = 180 - A - B;
} else {
  a = v.a; B = v.gb; C = v.gc;
  if (!(a > 0)) return "Escribe el lado a.";
  if (!(B > 0 && C > 0 && B + C < 180)) return "Los ángulos B y C tienen que ser positivos y sumar menos de 180 grados.";
  A = 180 - B - C;
  b = a * Math.sin(B * rad) / Math.sin(A * rad); c = a * Math.sin(C * rad) / Math.sin(A * rad);
}
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var g = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + "°"; };
var s = (a + b + c) / 2, area = Math.sqrt(Math.max(0, s * (s - a) * (s - b) * (s - c)));
var eps = 1e-9 * Math.max(a, b, c);
var lados = Math.abs(a - b) < eps && Math.abs(b - c) < eps ? "equilátero" : (Math.abs(a - b) < eps || Math.abs(b - c) < eps || Math.abs(a - c) < eps) ? "isósceles" : "escaleno";
var mx = Math.max(A, B, C);
var ang = Math.abs(mx - 90) < 1e-6 ? "rectángulo" : mx > 90 ? "obtusángulo" : "acutángulo";
return [["Área", f(area), "texto"], ["Lados a, b y c", f(a) + " · " + f(b) + " · " + f(c), "texto"],
  ["Ángulos A, B y C", g(A) + " · " + g(B) + " · " + g(C), "texto"], ["Perímetro", f(a + b + c), "texto"],
  ["Tipo de triángulo", lados + " y " + ang, "texto"]];
""",
        "explicacion": """
<h2>Cómo se resuelve un triángulo</h2>
<p>Resolver un triángulo es calcular sus tres lados y sus tres ángulos a partir de tres datos (al menos uno de ellos, un lado). La calculadora usa tres herramientas:</p>
<code class="formula">Teorema del coseno: a² = b² + c² − 2bc·cos A · Teorema del seno: a ÷ sen A = b ÷ sen B = c ÷ sen C · A + B + C = 180°</code>
<ul>
<li><strong>Tres lados</strong>: el teorema del coseno da los ángulos.</li>
<li><strong>Dos lados y el ángulo que forman</strong>: el teorema del coseno da el tercer lado y luego los ángulos.</li>
<li><strong>Un lado y los dos ángulos contiguos</strong>: el tercer ángulo es lo que falta hasta 180° y el teorema del seno da los otros lados.</li>
</ul>
<p>El área se calcula con la <strong>fórmula de Herón</strong>: con s = (a + b + c) ÷ 2, área = √(s(s − a)(s − b)(s − c)).</p>
<p>Ejemplo: un triángulo de lados 3, 4 y 5 tiene ángulos de 36,87°, 53,13° y 90° (es rectángulo), un perímetro de 12 y un área de 6.</p>
""",
        "faq": [
            ("¿Cómo calculo los ángulos de un triángulo sabiendo los tres lados?", "Con el teorema del coseno: cos A = (b² + c² − a²) ÷ (2bc), y lo mismo para los otros dos."),
            ("¿Cómo sé si tres medidas forman un triángulo?", "Cada lado tiene que ser menor que la suma de los otros dos. Por ejemplo, 2, 3 y 6 no forman triángulo porque 2 + 3 < 6."),
            ("¿Y si es un triángulo rectángulo?", "También sirve, pero si solo necesitas un lado, la calculadora del teorema de Pitágoras es más directa."),
        ],
        "relacionadas": ["pitagoras", "seno-coseno-tangente", "area-figuras", "perimetro-figuras"],
    },
{
        "slug": "media-geometrica",
        "titulo": "Calculadora de media geométrica y media armónica",
        "titulo_seo": "Calcular la media geométrica y la media armónica de una lista de números",
        "categoria": "matematicas",
        "descripcion": "Calcula la media geométrica, la armónica y la aritmética de una lista de números, o la tasa media de crecimiento a partir de porcentajes.",
        "palabras": ["media geometrica", "media armonica", "tasa media de crecimiento", "promedio de porcentajes", "media de rentabilidades", "estadistica"],
        "intro": "Escribe los números separados por espacios, punto y coma o saltos de línea. Si son variaciones en porcentaje (rentabilidades anuales, subidas de precio), elige la segunda opción.",
        "campos": [
            {"id": "datos", "etiqueta": "Lista de números", "tipo": "texto", "valor": "2 8 4", "ejemplo": "Por ejemplo: 2 8 4 o 10; -5; 20"},
            {"id": "tipo", "etiqueta": "Los números son", "tipo": "opciones", "valor": "num", "opciones": [("num", "Valores positivos"), ("pct", "Variaciones en % (por ejemplo, +10 %, −5 %)")]},
        ],
        "calculo": r"""
var trozos = String(v.datos || "").replace(/%/g, " ").trim().split(/[\s;]+/), xs = [];
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i].replace(/,$/, "");
  if (t === "") continue;
  var partes = (t.match(/,/g) || []).length > 1 ? t.split(",") : [t];
  for (var j = 0; j < partes.length; j++) {
    if (partes[j] === "") continue;
    var n = Number(partes[j].replace(",", ".").replace(/^\+/, ""));
    if (!isFinite(n)) return "No entiendo «" + partes[j] + "». Escribe solo números separados por espacios.";
    xs.push(n);
  }
}
var N = xs.length;
if (N === 0) return "Escribe al menos un número.";
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
if (v.tipo === "pct") {
  if (xs.some(function (x) { return x <= -100; })) return "Una variación no puede ser del −100 % o menos.";
  var prod = xs.reduce(function (a, x) { return a * (1 + x / 100); }, 1);
  var g = (Math.pow(prod, 1 / N) - 1) * 100;
  var ar = xs.reduce(function (a, b) { return a + b; }, 0) / N;
  return [["Tasa media (media geométrica)", f(g) + " %", "texto"], ["Variación total acumulada", f((prod - 1) * 100) + " %", "texto"],
    ["Media aritmética (engañosa para porcentajes)", f(ar) + " %", "texto"], ["Número de periodos", N, "int"]];
}
if (xs.some(function (x) { return x <= 0; })) return "La media geométrica y la armónica solo se calculan con números positivos. Si son porcentajes de variación, elige la segunda opción.";
var lg = xs.reduce(function (a, x) { return a + Math.log(x); }, 0) / N;
var h = N / xs.reduce(function (a, x) { return a + 1 / x; }, 0);
var m = xs.reduce(function (a, b) { return a + b; }, 0) / N;
return [["Media geométrica", f(Math.exp(lg)), "texto"], ["Media armónica", f(h), "texto"], ["Media aritmética", f(m), "texto"], ["Cantidad de números", N, "int"]];
""",
        "explicacion": """
<h2>Media geométrica, armónica y aritmética</h2>
<p>Las tres son formas de resumir una lista de números en un valor central, pero cada una sirve para un tipo de datos:</p>
<code class="formula">Geométrica = ⁿ√(x₁ × x₂ × … × xₙ) · Armónica = n ÷ (1/x₁ + 1/x₂ + … + 1/xₙ) · Aritmética = (x₁ + … + xₙ) ÷ n</code>
<ul>
<li><strong>Geométrica</strong>: para cantidades que se multiplican, como rentabilidades, tasas de crecimiento o índices. Ejemplo: la de 2, 8 y 4 es ∛64 = <strong>4</strong>.</li>
<li><strong>Armónica</strong>: para promedios de velocidades o de precios con el mismo gasto. Si vas a 60 km/h y vuelves a 40 km/h la misma distancia, la velocidad media es la armónica: 48 km/h, no 50.</li>
<li><strong>Aritmética</strong>: la media de toda la vida, para cantidades que se suman.</li>
</ul>
<p>Con números positivos siempre se cumple armónica ≤ geométrica ≤ aritmética.</p>
<p>Para <strong>porcentajes de variación</strong>, la tasa media correcta es la geométrica de los factores (1 + r): si una inversión sube un 50 % y luego baja un 50 %, la media aritmética dice 0 %, pero en realidad has perdido un 25 %, y la tasa media es −13,4 % al año.</p>
""",
        "faq": [
            ("¿Cuándo se usa la media geométrica?", "Cuando los datos se multiplican entre sí: crecimiento de ventas, rentabilidades anuales, inflación o cualquier tasa que se acumula."),
            ("¿Cómo calculo la rentabilidad media de varios años?", "Elige la opción de variaciones en % y escribe la rentabilidad de cada año. El resultado es la tasa media anual equivalente."),
            ("¿Se puede calcular con números negativos o cero?", "No con valores sueltos: la media geométrica y la armónica necesitan números positivos. Los porcentajes negativos sí valen si eliges la opción de variaciones."),
        ],
        "relacionadas": ["media-mediana-moda", "media-ponderada", "crecimiento-anual-cagr", "desviacion-tipica"],
    },
    {
        "slug": "tabla-de-multiplicar",
        "titulo": "Tabla de multiplicar de cualquier número",
        "titulo_seo": "Tabla de multiplicar de cualquier número (del 1 al 10 o hasta donde quieras)",
        "categoria": "matematicas",
        "descripcion": "Genera la tabla de multiplicar de cualquier número, entero o decimal, del 1 al 10 o hasta el número que quieras. Ideal para practicar y repasar.",
        "palabras": ["tabla de multiplicar", "tablas de multiplicar", "tabla del 7", "tabla del 8", "tabla del 9", "multiplicaciones", "practicar tablas"],
        "intro": "Escribe el número y hasta dónde quieres la tabla.",
        "campos": [
            {"id": "n", "etiqueta": "Tabla del número", "valor": 7, "paso": "any"},
            {"id": "desde", "etiqueta": "Desde", "valor": 1, "paso": 1},
            {"id": "hasta", "etiqueta": "Hasta", "valor": 10, "paso": 1},
        ],
        "calculo": r"""
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var a = Math.round(v.desde), b = Math.round(v.hasta);
if (!isFinite(v.n) || !isFinite(a) || !isFinite(b)) return "Escribe el número y los límites de la tabla.";
if (b < a) return "El número final tiene que ser mayor o igual que el inicial.";
if (b - a > 99) return "Como máximo se muestran 100 filas.";
var r = [];
for (var k = a; k <= b; k++) r.push([f(v.n) + " × " + k, f(Math.round(v.n * k * 1e9) / 1e9), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo funciona la tabla de multiplicar</h2>
<p>La tabla de multiplicar de un número es la lista de los resultados de multiplicarlo por 1, 2, 3… Cada resultado es el anterior más el propio número:</p>
<code class="formula">n × k = n × (k − 1) + n</code>
<p>Ejemplo: en la tabla del 7, 7 × 6 = 42 y 7 × 7 = 42 + 7 = <strong>49</strong>.</p>
<h2>Trucos para aprenderlas</h2>
<ul>
<li><strong>Tabla del 9</strong>: las cifras del resultado siempre suman 9 (9 × 4 = 36 → 3 + 6 = 9) y las decenas son el número menos uno.</li>
<li><strong>Tabla del 5</strong>: los resultados acaban siempre en 0 o en 5.</li>
<li><strong>Propiedad conmutativa</strong>: 6 × 8 es lo mismo que 8 × 6; si te sabes una, te sabes la otra.</li>
<li><strong>Doblar</strong>: la tabla del 4 es el doble de la del 2 y la del 8, el doble de la del 4.</li>
</ul>
""",
        "faq": [
            ("¿Cuál es la tabla de multiplicar más difícil?", "Suelen costar más la del 7 y la del 8, porque tienen menos trucos. Practica primero los resultados que no salen de otras tablas: 7 × 7, 7 × 8 y 8 × 8."),
            ("¿Hasta qué número hay que saberse las tablas?", "En primaria se aprenden del 1 al 10. Saberse también la del 11 y la del 12 ayuda con el cálculo mental."),
        ],
        "relacionadas": ["potencias", "descomposicion-factores-primos", "mcd-mcm", "raiz-cuadrada"],
    },
    {
        "slug": "numero-aleatorio-sorteo",
        "titulo": "Generador de números aleatorios para sorteos",
        "titulo_seo": "Número aleatorio entre dos valores para sorteos (con o sin repetir)",
        "categoria": "matematicas",
        "descripcion": "Saca uno o varios números al azar entre dos valores, con o sin repetición. Útil para sorteos, rifas, juegos y elegir ganadores.",
        "palabras": ["numero aleatorio", "generador numeros aleatorios", "sorteo", "numero al azar", "rifa", "elegir ganador", "random", "numeros sin repetir"],
        "intro": "Escribe el número mínimo y el máximo, cuántos números quieres sacar y si se pueden repetir. Cada vez que pulses Calcular sale un sorteo nuevo.",
        "campos": [
            {"id": "a", "etiqueta": "Número mínimo", "valor": 1, "paso": 1},
            {"id": "b", "etiqueta": "Número máximo", "valor": 100, "paso": 1},
            {"id": "n", "etiqueta": "Cuántos números", "valor": 1, "min": 1, "paso": 1},
            {"id": "rep", "etiqueta": "¿Se pueden repetir?", "tipo": "opciones", "valor": "no", "opciones": [("no", "No, sin repetir"), ("si", "Sí, pueden repetirse")]},
        ],
        "calculo": r"""
var a = Math.ceil(Math.min(v.a, v.b)), b = Math.floor(Math.max(v.a, v.b)), n = Math.round(v.n);
if (!isFinite(a) || !isFinite(b) || b < a) return "Escribe un mínimo y un máximo con algún número entero entre ellos.";
if (!(n >= 1)) return "Escribe cuántos números quieres sacar.";
if (n > 1000) return "Como máximo se pueden sacar 1.000 números a la vez.";
var total = b - a + 1;
if (v.rep === "no" && n > total) return "Sin repetir solo se pueden sacar " + total + " números entre " + a + " y " + b + ".";
var azar = function (m) {
  if (typeof crypto !== "undefined" && crypto.getRandomValues) { var u = new Uint32Array(1), lim = Math.floor(4294967296 / m) * m, x; do { crypto.getRandomValues(u); x = u[0]; } while (x >= lim); return x % m; }
  return Math.floor(Math.random() * m);
};
var res = [];
if (v.rep === "si") { for (var i = 0; i < n; i++) res.push(a + azar(total)); }
else if (total <= 100000) { var p = []; for (var k = a; k <= b; k++) p.push(k); for (var j = 0; j < n; j++) { var r = j + azar(total - j); var t = p[j]; p[j] = p[r]; p[r] = t; res.push(p[j]); } }
else { var vistos = {}; while (res.length < n) { var x = a + azar(total); if (!vistos[x]) { vistos[x] = 1; res.push(x); } } }
var out = [[n === 1 ? "Número elegido" : "Números elegidos (en orden de salida)", res.join(", "), "texto"]];
if (n > 1) out.push(["Ordenados de menor a mayor", res.slice().sort(function (x, y) { return x - y; }).join(", "), "texto"]);
out.push(["Probabilidad de cada número en una extracción", 100 / total, "pct"]);
return out;
""",
        "explicacion": """
<h2>Cómo se elige el número al azar</h2>
<p>La calculadora usa el generador de números aleatorios criptográfico del navegador, de modo que todos los números enteros entre el mínimo y el máximo (ambos incluidos) tienen la misma probabilidad de salir:</p>
<code class="formula">probabilidad de cada número = 1 ÷ (máximo − mínimo + 1)</code>
<p>Ejemplo: entre 1 y 100 cada número tiene una probabilidad de 1 entre 100, es decir, del <strong>1 %</strong>.</p>
<p><strong>Sin repetir</strong>, funciona como sacar bolas de un bombo: cada número que sale se retira, así que no puede volver a salir. Es lo que necesitas para elegir varios ganadores distintos. <strong>Con repetición</strong>, cada extracción es independiente, como tirar un dado varias veces.</p>
<p>Para un sorteo entre participantes, numera la lista (1, 2, 3…) y saca tantos números como premios haya. Si el sorteo tiene valor económico o es público, guarda una captura del resultado.</p>
""",
        "faq": [
            ("¿Es realmente aleatorio?", "Usa el generador criptográfico del navegador, que se considera impredecible en la práctica. Cada vez que pulses Calcular sale un resultado nuevo."),
            ("¿Cómo hago un sorteo entre los comentarios de Instagram?", "Numera los participantes en una lista, saca un número entre 1 y el total y busca a quién le corresponde."),
            ("¿Puedo sacar números para la lotería?", "Sí: para la Primitiva, saca 6 números entre 1 y 49 sin repetir. Ninguna combinación tiene más probabilidades que otra."),
        ],
        "relacionadas": ["probabilidad", "combinaciones-permutaciones", "dividir-cuenta"],
    },
    {
        "slug": "fraccion-a-porcentaje",
        "titulo": "Conversor de fracción a porcentaje y decimal",
        "titulo_seo": "Pasar una fracción a porcentaje y a número decimal",
        "categoria": "matematicas",
        "descripcion": "Convierte cualquier fracción en porcentaje y en número decimal, y la simplifica. Por ejemplo, 3/8 = 37,5 % = 0,375.",
        "palabras": ["fraccion a porcentaje", "fraccion a decimal", "pasar fraccion a porcentaje", "3/4 en porcentaje", "1/3 en porcentaje", "simplificar fraccion"],
        "intro": "Escribe el numerador (arriba) y el denominador (abajo) de la fracción.",
        "campos": [
            {"id": "a", "etiqueta": "Numerador (número de arriba)", "valor": 3, "paso": "any"},
            {"id": "b", "etiqueta": "Denominador (número de abajo)", "valor": 8, "paso": "any"},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!isFinite(v.a) || !isFinite(v.b)) return "Escribe el numerador y el denominador.";
if (v.b === 0) return "El denominador no puede ser cero.";
var d = v.a / v.b;
var r = [["En porcentaje", d * 100, "pct"], ["En decimal", f(d, 10), "texto"]];
if (Number.isInteger(v.a) && Number.isInteger(v.b)) {
  var mcd = function (x, y) { return y ? mcd(y, x % y) : Math.abs(x); };
  var g = mcd(v.a, v.b), n = v.a / g, m = v.b / g;
  if (m < 0) { n = -n; m = -m; }
  r.push(["Fracción simplificada", m === 1 ? String(n) : n + "/" + m, "texto"]);
  var q = m, dos = 0, cinco = 0;
  while (q % 2 === 0) { q /= 2; dos++; } while (q % 5 === 0) { q /= 5; cinco++; }
  r.push(["Tipo de decimal", q === 1 ? "Exacto (tiene fin)" : "Periódico (los decimales se repiten sin fin)", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo pasar una fracción a porcentaje</h2>
<p>Una fracción es una división: el numerador entre el denominador. Al hacerla sale el número decimal, y al multiplicarlo por 100, el porcentaje:</p>
<code class="formula">decimal = numerador ÷ denominador · porcentaje = decimal × 100</code>
<p>Ejemplo: 3/8 = 3 ÷ 8 = 0,375, que es el <strong>37,5 %</strong>.</p>
<p>Algunas equivalencias que conviene saber: 1/2 = 50 %; 1/4 = 25 %; 3/4 = 75 %; 1/5 = 20 %; 1/8 = 12,5 %; 1/3 ≈ 33,33 %; 2/3 ≈ 66,67 %.</p>
<p>Una fracción simplificada da un decimal exacto solo si su denominador no tiene más factores primos que 2 y 5 (como 8 = 2 × 2 × 2); si tiene otros, como el 3 o el 7, el decimal es periódico (1/3 = 0,333…).</p>
""",
        "faq": [
            ("¿Cuánto es 1/3 en porcentaje?", "Un 33,33 % aproximadamente (el 3 se repite sin fin)."),
            ("¿Cómo paso un porcentaje a fracción?", "Pon el porcentaje sobre 100 y simplifica: 40 % = 40/100 = 2/5."),
            ("¿Cuánto es 7/20 en decimal?", "0,35, es decir, el 35 %."),
        ],
        "relacionadas": ["fracciones", "decimal-a-fraccion", "porcentaje", "porcentaje-de-un-total"],
    },
    {
        "slug": "calculadora-basica",
        "titulo": "Calculadora básica online: sumar, restar, multiplicar y dividir",
        "titulo_seo": "Calculadora online para sumar, restar, multiplicar y dividir (con paréntesis)",
        "categoria": "matematicas",
        "descripcion": "Calculadora online sencilla: escribe la operación (sumas, restas, multiplicaciones, divisiones, paréntesis y porcentajes) y obtén el resultado al instante.",
        "palabras": ["calculadora", "calculadora online", "calculadora basica", "sumar", "restar", "multiplicar", "dividir", "calculadora sencilla", "operaciones"],
        "intro": "Escribe la operación como la dirías: puedes usar + − × ÷ (o * y /), paréntesis, decimales con coma o con punto y porcentajes (por ejemplo, 200 − 15 %).",
        "campos": [
            {"id": "op", "etiqueta": "Operación", "tipo": "texto", "valor": "12 + 7 × 3", "ejemplo": "Por ejemplo: (125 + 75) × 3 ÷ 4"},
        ],
        "calculo": r"""
var s = String(v.op || "").replace(/\s+/g, "").replace(/[×xX·]/g, "*").replace(/[÷:]/g, "/").replace(/[−–—]/g, "-");
if (!s) return "Escribe una operación, por ejemplo 12 + 7 × 3.";
if (/,/.test(s)) s = s.replace(/\.(?=\d{3})/g, "").replace(/,/g, ".");
var i = 0;
var num = function () { var m = s.slice(i).match(/^\d*\.?\d+(e[+-]?\d+)?/i); if (!m) throw 0; i += m[0].length; return parseFloat(m[0]); };
var factor = function () {
  if (s[i] === "-") { i++; return -factor(); }
  if (s[i] === "+") { i++; return factor(); }
  var x;
  if (s[i] === "(") { i++; x = expr(); if (s[i] !== ")") throw 0; i++; }
  else x = num();
  if (s[i] === "^") { i++; x = Math.pow(x, factor()); }
  return x;
};
var termino = function () {
  var x = factor();
  while (s[i] === "*" || s[i] === "/" || s[i] === "%") {
    if (s[i] === "%") { i++; x = x / 100; continue; }
    var o = s[i++], y = factor();
    if (s[i] === "%") { i++; y = y / 100; }
    x = o === "*" ? x * y : x / y;
  }
  return x;
};
var expr = function () {
  var x = termino();
  while (s[i] === "+" || s[i] === "-") { var o = s[i++], ini = i, y = termino(); if (/^\d*\.?\d+%$/.test(s.slice(ini, i))) y = x * y; x = o === "+" ? x + y : x - y; }
  return x;
};
var calcula = function (str) { s = str; i = 0; var x = expr(); if (i !== s.length) throw 0; return x; };
var res;
try { res = calcula(s); } catch (e) { return "No entiendo la operación. Revisa los signos y los paréntesis."; }
if (!isFinite(res)) return "El resultado no existe: no se puede dividir entre cero.";
var redondo = Math.round(res * 1e10) / 1e10;
var bonito = String(v.op).trim();
return [
  ["Resultado", redondo, "num"],
  ["Operación", bonito + " = " + redondo.toLocaleString("es-ES", { maximumFractionDigits: 10 }), "texto"],
  ["Redondeado a 2 decimales", Math.round(res * 100) / 100, "num"]
];
""",
        "explicacion": """
<h2>Cómo usar la calculadora</h2>
<p>Escribe la operación completa y el resultado aparece al momento. Puedes usar:</p>
<ul>
<li><strong>+</strong> para sumar y <strong>−</strong> (o el guion) para restar.</li>
<li><strong>×</strong>, <strong>x</strong> o <strong>*</strong> para multiplicar, y <strong>÷</strong>, <strong>:</strong> o <strong>/</strong> para dividir.</li>
<li><strong>Paréntesis</strong> para agrupar, y <strong>^</strong> para potencias (2^3 = 8).</li>
<li><strong>%</strong> para porcentajes: 200 − 15 % resta el 15 % de 200 (170) y 50 × 20 % calcula el 20 % de 50 (10).</li>
<li>Decimales con coma o con punto (3,5 o 3.5).</li>
</ul>
<h2>El orden de las operaciones</h2>
<p>Como en cualquier calculadora científica, primero se resuelven los paréntesis, después las potencias, luego las multiplicaciones y divisiones (de izquierda a derecha) y, al final, las sumas y restas:</p>
<code class="formula">paréntesis → potencias → × y ÷ → + y −</code>
<p>Ejemplo: 12 + 7 × 3 = 12 + 21 = <strong>33</strong> (no 57). Si quieres sumar primero, usa paréntesis: (12 + 7) × 3 = 57.</p>
""",
        "faq": [
            ("¿Cuánto es 12 + 7 × 3?", "33: primero se multiplica (7 × 3 = 21) y después se suma (12 + 21)."),
            ("¿Cómo resto un porcentaje?", "Escribe el número, el signo menos y el porcentaje: 80 − 25 % = 60."),
            ("¿Se puede dividir entre cero?", "No: la división entre cero no tiene resultado, y la calculadora te avisa."),
        ],
        "relacionadas": ["porcentaje", "fracciones", "potencias", "raiz-cuadrada"],
    },
    {
        "slug": "volumen-cono-esfera",
        "titulo": "Volumen y área de un cono, una esfera, una pirámide o un tronco de cono",
        "titulo_seo": "Calcular el volumen y el área de un cono, una esfera, una pirámide y un tronco de cono",
        "categoria": "matematicas",
        "descripcion": "Calcula el volumen, el área lateral y el área total de una esfera, un cono, una pirámide de base rectangular o un tronco de cono.",
        "palabras": ["volumen cono", "volumen esfera", "area esfera", "volumen piramide", "tronco de cono", "area lateral cono", "generatriz", "apotema piramide"],
        "intro": "Elige la figura y escribe sus medidas, todas en la misma unidad (cm o m). Te damos el volumen, las áreas y el resultado en litros.",
        "campos": [
            {"id": "fig", "etiqueta": "Figura", "tipo": "opciones", "valor": "cono", "opciones": [("esfera", "Esfera"), ("cono", "Cono"), ("piramide", "Pirámide de base rectangular"), ("tronco", "Tronco de cono (cubo, maceta, vaso)")]},
            {"id": "u", "etiqueta": "Unidad de las medidas", "tipo": "opciones", "valor": "cm", "opciones": [("cm", "Centímetros"), ("m", "Metros")]},
            {"id": "r", "etiqueta": "Radio de la base", "valor": 5, "min": 0, "paso": "any", "segun": {"fig": {"esfera": "Radio", "cono": "Radio de la base", "piramide": None, "tronco": "Radio de la base mayor"}}},
            {"id": "r2", "etiqueta": "Radio de la base menor", "valor": 3, "min": 0, "paso": "any", "segun": {"fig": {"esfera": None, "cono": None, "piramide": None, "tronco": "Radio de la base menor"}}},
            {"id": "a", "etiqueta": "Largo de la base", "valor": 6, "min": 0, "paso": "any", "segun": {"fig": {"esfera": None, "cono": None, "piramide": "Largo de la base", "tronco": None}}},
            {"id": "b", "etiqueta": "Ancho de la base", "valor": 6, "min": 0, "paso": "any", "segun": {"fig": {"esfera": None, "cono": None, "piramide": "Ancho de la base", "tronco": None}}},
            {"id": "h", "etiqueta": "Altura", "valor": 12, "min": 0, "paso": "any", "segun": {"fig": {"esfera": None, "cono": "Altura", "piramide": "Altura", "tronco": "Altura"}}},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var u = v.u, PI = Math.PI, V, AL, AT, extra = [];
if (v.fig === "esfera") {
  if (!(v.r > 0)) return "Escribe el radio.";
  V = 4 / 3 * PI * Math.pow(v.r, 3); AT = 4 * PI * v.r * v.r; AL = null;
  extra.push(["Diámetro", f(2 * v.r, 3) + " " + u, "texto"]);
} else if (v.fig === "cono") {
  if (!(v.r > 0 && v.h > 0)) return "Escribe el radio y la altura.";
  var g = Math.sqrt(v.r * v.r + v.h * v.h);
  V = PI * v.r * v.r * v.h / 3; AL = PI * v.r * g; AT = AL + PI * v.r * v.r;
  extra.push(["Generatriz", f(g, 3) + " " + u, "texto"]);
} else if (v.fig === "piramide") {
  if (!(v.a > 0 && v.b > 0 && v.h > 0)) return "Escribe el largo y el ancho de la base y la altura.";
  var ha = Math.sqrt(v.h * v.h + v.b * v.b / 4), hb = Math.sqrt(v.h * v.h + v.a * v.a / 4);
  V = v.a * v.b * v.h / 3; AL = v.a * ha + v.b * hb; AT = AL + v.a * v.b;
  extra.push(["Apotema de las caras", v.a === v.b ? f(ha, 3) + " " + u : f(ha, 3) + " y " + f(hb, 3) + " " + u, "texto"]);
  extra.push(["Arista lateral", f(Math.sqrt(v.h * v.h + v.a * v.a / 4 + v.b * v.b / 4), 3) + " " + u, "texto"]);
} else {
  if (!(v.r > 0 && v.r2 >= 0 && v.h > 0)) return "Escribe los dos radios y la altura.";
  var R = Math.max(v.r, v.r2), r = Math.min(v.r, v.r2), gt = Math.sqrt(v.h * v.h + (R - r) * (R - r));
  V = PI * v.h / 3 * (R * R + r * r + R * r); AL = PI * (R + r) * gt; AT = AL + PI * (R * R + r * r);
  extra.push(["Generatriz", f(gt, 3) + " " + u, "texto"]);
}
var litros = u === "cm" ? V / 1000 : V * 1000;
var res = [["Volumen", f(V, 3) + " " + u + "³", "texto"], ["Capacidad", f(litros, 3) + " litros", "texto"]];
if (AL !== null) res.push(["Área lateral", f(AL, 3) + " " + u + "²", "texto"]);
res.push([v.fig === "esfera" ? "Área de la superficie" : "Área total", f(AT, 3) + " " + u + "²", "texto"]);
return res.concat(extra);
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p><strong>Esfera</strong> de radio r:</p>
<code class="formula">V = 4/3 · π · r³ · A = 4 · π · r²</code>
<p><strong>Cono</strong> de radio r y altura h, con generatriz g = √(r² + h²):</p>
<code class="formula">V = π · r² · h ÷ 3 · A lateral = π · r · g · A total = π · r · g + π · r²</code>
<p><strong>Pirámide</strong> de base a × b y altura h. Cada cara es un triángulo cuya altura (apotema) es √(h² + (lado opuesto/2)²):</p>
<code class="formula">V = a · b · h ÷ 3 · A total = área de las 4 caras + a · b</code>
<p><strong>Tronco de cono</strong> de radios R y r y altura h, con generatriz g = √(h² + (R − r)²):</p>
<code class="formula">V = π · h ÷ 3 · (R² + r² + R · r) · A lateral = π · (R + r) · g</code>
<h2>Ejemplo</h2>
<p>Un cono de 5 cm de radio y 12 cm de altura tiene una generatriz de √(25 + 144) = 13 cm, un volumen de π × 25 × 12 ÷ 3 = <strong>314,16 cm³</strong> (0,314 litros) y un área total de π × 5 × 13 + π × 25 = 282,74 cm².</p>
<p>Para pasar a litros: 1.000 cm³ = 1 litro y 1 m³ = 1.000 litros. El tronco de cono sirve para calcular la capacidad de cubos, macetas y vasos.</p>
""",
        "faq": [
            ("¿Qué relación hay entre el volumen de un cono y el de un cilindro?", "Un cono tiene exactamente un tercio del volumen del cilindro con la misma base y la misma altura. Lo mismo pasa entre una pirámide y un prisma."),
            ("¿Cuántos litros caben en una maceta?", "Elige el tronco de cono, escribe el radio de arriba, el de abajo y la altura por dentro en centímetros. El resultado en litros es su capacidad."),
            ("¿Qué es la generatriz de un cono?", "Es la distancia desde el borde de la base hasta el vértice, medida por la superficie. Se calcula con el teorema de Pitágoras: √(radio² + altura²)."),
        ],
        "relacionadas": ["volumen", "area-figuras", "metros-cubicos-litros", "pitagoras"],
    },
    {
        "slug": "angulo-agujas-reloj",
        "titulo": "Calculadora del ángulo entre las agujas del reloj",
        "titulo_seo": "Qué ángulo forman las agujas del reloj a una hora concreta",
        "categoria": "matematicas",
        "descripcion": "Calcula el ángulo que forman la aguja de las horas y la de los minutos a cualquier hora, y cuándo vuelven a superponerse.",
        "palabras": ["angulo agujas reloj", "angulo entre manecillas", "problema del reloj", "angulo horas minutos", "cuando se superponen las agujas"],
        "intro": "Escribe la hora y los minutos. Sirve para resolver los típicos problemas de ángulos del reloj.",
        "campos": [
            {"id": "h", "etiqueta": "Hora", "valor": 3, "min": 0, "max": 23, "paso": 1},
            {"id": "m", "etiqueta": "Minutos", "valor": 15, "min": 0, "max": 59, "paso": 1},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.h >= 0 && v.h <= 23 && v.m >= 0 && v.m < 60)) return "Escribe una hora entre 0 y 23 y unos minutos entre 0 y 59.";
var h = Math.floor(v.h) % 12, m = v.m;
var ah = 30 * h + 0.5 * m, am = 6 * m;
var d = Math.abs(ah - am); if (d > 180) d = 360 - d;
var tipo = d === 0 ? "Las agujas están superpuestas" : d === 180 ? "Ángulo llano (agujas opuestas)" : d === 90 ? "Ángulo recto" : d < 90 ? "Ángulo agudo" : "Ángulo obtuso";
// próxima superposición: t minutos desde las 12 = 720k/11
var actual = h * 60 + m, k = Math.ceil(actual * 11 / 720 + 1e-9), t = (720 * k / 11) % 720;
var hh = Math.floor(t / 60), mm = t - hh * 60, ss = Math.round((mm - Math.floor(mm)) * 60);
var mmi = Math.floor(mm); if (ss === 60) { ss = 0; mmi++; }
return [["Ángulo menor entre las agujas", f(d, 2) + "°", "texto"], ["Ángulo mayor (el otro lado)", f(360 - d, 2) + "°", "texto"], ["Tipo de ángulo", tipo, "texto"],
  ["Aguja de las horas (desde las 12)", f(ah, 2) + "°", "texto"], ["Aguja de los minutos (desde las 12)", f(am, 2) + "°", "texto"],
  ["Próxima vez que se superponen", (hh === 0 ? 12 : hh) + ":" + String(mmi).padStart(2, "0") + " y " + ss + " s", "texto"]];
""",
        "explicacion": """
<h2>La fórmula del ángulo del reloj</h2>
<p>La aguja de los minutos recorre 360° en 60 minutos: 6° por minuto. La de las horas recorre 360° en 12 horas: 30° por hora y 0,5° por minuto. El ángulo entre ellas es la diferencia:</p>
<code class="formula">Ángulo = |30 · H − 5,5 · M| (si sale más de 180°, se resta de 360°)</code>
<p>H es la hora en formato de 12 horas y M los minutos.</p>
<h2>Ejemplos</h2>
<ul>
<li>A las 3:15 la aguja de las horas no está justo en el 3, sino un poco más allá: 90° + 7,5° = 97,5°. La de los minutos está en 90°. El ángulo es <strong>7,5°</strong>, no 0°.</li>
<li>A las 9:00 el ángulo es |270 − 0| = 270°, que por el otro lado son <strong>90°</strong>.</li>
</ul>
<h2>¿Cuándo se superponen las agujas?</h2>
<p>Las agujas coinciden 11 veces cada 12 horas, cada 720/11 minutos (1 hora, 5 minutos y unos 27 segundos): a las 12:00, hacia la 1:05:27, las 2:10:55, etc.</p>
""",
        "faq": [
            ("¿Qué ángulo forman las agujas a las 3:00?", "Exactamente 90°: la aguja de las horas está en el 3 y la de los minutos en el 12."),
            ("¿Por qué a las 3:15 no forman 0°?", "Porque en 15 minutos la aguja de las horas avanza 7,5° hacia el 4. El ángulo es de 7,5°."),
            ("¿Cuántas veces al día se superponen las agujas?", "22 veces en 24 horas: 11 cada 12 horas. Entre las 11 y la 1 solo coinciden una vez, a las 12."),
        ],
        "relacionadas": ["grados-a-radianes", "seno-coseno-tangente", "hora-12h-a-24h"],
    },
    {
        "slug": "regla-de-tres-compuesta",
        "titulo": "Calculadora de regla de tres compuesta",
        "titulo_seo": "Regla de tres compuesta con magnitudes directas e inversas, paso a paso",
        "categoria": "matematicas",
        "descripcion": "Resuelve problemas de regla de tres compuesta con dos o tres magnitudes, cada una directa o inversamente proporcional, con el paso a paso.",
        "palabras": ["regla de tres compuesta", "regla de tres compuesta directa", "regla de tres compuesta inversa", "proporcionalidad compuesta", "obreros dias horas", "problemas regla de tres"],
        "intro": "Ejemplo: si 6 obreros tardan 10 días trabajando 8 horas al día, ¿cuántos días tardarán 4 obreros trabajando 6 horas? Escribe primero la magnitud que buscas y después las demás, con su valor conocido y el nuevo.",
        "campos": [
            {"id": "x1", "etiqueta": "Valor conocido de lo que buscas", "valor": 10, "paso": "any", "ayuda": "En el ejemplo, los 10 días."},
            {"id": "a1", "etiqueta": "Magnitud 1: valor conocido", "valor": 6, "paso": "any", "ayuda": "En el ejemplo, 6 obreros."},
            {"id": "a2", "etiqueta": "Magnitud 1: valor nuevo", "valor": 4, "paso": "any"},
            {"id": "ta", "etiqueta": "Magnitud 1 respecto a lo que buscas", "tipo": "opciones", "valor": "inv", "opciones": [("dir", "Directa (si una sube, la otra sube)"), ("inv", "Inversa (si una sube, la otra baja)")]},
            {"id": "b1", "etiqueta": "Magnitud 2: valor conocido", "valor": 8, "paso": "any", "ayuda": "En el ejemplo, 8 horas al día."},
            {"id": "b2", "etiqueta": "Magnitud 2: valor nuevo", "valor": 6, "paso": "any"},
            {"id": "tb", "etiqueta": "Magnitud 2 respecto a lo que buscas", "tipo": "opciones", "valor": "inv", "opciones": [("dir", "Directa (si una sube, la otra sube)"), ("inv", "Inversa (si una sube, la otra baja)")]},
            {"id": "tres", "etiqueta": "¿Hay una tercera magnitud?", "tipo": "opciones", "valor": "no", "opciones": [("no", "No"), ("si", "Sí")]},
            {"id": "c1", "etiqueta": "Magnitud 3: valor conocido", "valor": 1, "paso": "any", "segun": {"tres": {"no": None, "si": "Magnitud 3: valor conocido"}}},
            {"id": "c2", "etiqueta": "Magnitud 3: valor nuevo", "valor": 1, "paso": "any", "segun": {"tres": {"no": None, "si": "Magnitud 3: valor nuevo"}}},
            {"id": "tc", "etiqueta": "Magnitud 3 respecto a lo que buscas", "tipo": "opciones", "valor": "dir", "opciones": [("dir", "Directa (si una sube, la otra sube)"), ("inv", "Inversa (si una sube, la otra baja)")], "segun": {"tres": {"no": None, "si": "Magnitud 3 respecto a lo que buscas"}}},
        ],
        "calculo": r"""
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var m = [[v.a1, v.a2, v.ta], [v.b1, v.b2, v.tb]];
if (v.tres === "si") m.push([v.c1, v.c2, v.tc]);
if (!isFinite(v.x1)) return "Escribe el valor conocido de lo que buscas.";
for (var i = 0; i < m.length; i++) if (!(m[i][0] > 0 && m[i][1] > 0)) return "Los valores de cada magnitud tienen que ser mayores que 0.";
var x = v.x1, pasos = [];
m.forEach(function (q, i) {
  var fac = q[2] === "dir" ? q[1] / q[0] : q[0] / q[1];
  x *= fac;
  pasos.push(["Magnitud " + (i + 1) + " (" + (q[2] === "dir" ? "directa" : "inversa") + ")", "× " + (q[2] === "dir" ? f(q[1]) + "/" + f(q[0]) : f(q[0]) + "/" + f(q[1])) + " = × " + f(fac), "texto"]);
});
return [["Resultado", x, "num"]].concat(pasos).concat([["Operación completa", f(v.x1) + " " + pasos.map(function (p) { return p[1].split(" = ")[0]; }).join(" ") + " = " + f(x), "texto"]]);
""",
        "explicacion": """
<h2>Qué es la regla de tres compuesta</h2>
<p>Se usa cuando lo que buscas depende de dos o más magnitudes a la vez. Cada magnitud puede ser:</p>
<ul>
<li><strong>Directa</strong>: si una aumenta, la otra también (más kilos, más precio).</li>
<li><strong>Inversa</strong>: si una aumenta, la otra disminuye (más obreros, menos días).</li>
</ul>
<h2>El método</h2>
<p>Se multiplica el valor conocido por un factor por cada magnitud: <strong>nuevo/conocido</strong> si es directa y <strong>conocido/nuevo</strong> si es inversa.</p>
<code class="formula">x = x₁ × (factor de la magnitud 1) × (factor de la magnitud 2) × …</code>
<h2>Ejemplo</h2>
<p>6 obreros tardan 10 días trabajando 8 horas al día. ¿Cuántos días tardarán 4 obreros trabajando 6 horas al día?</p>
<ul>
<li>Obreros y días: inversa (menos obreros, más días) → × 6/4.</li>
<li>Horas al día y días: inversa (menos horas, más días) → × 8/6.</li>
</ul>
<p>x = 10 × 6/4 × 8/6 = 10 × 1,5 × 1,333 = <strong>20 días</strong>.</p>
<p>Para saber si una magnitud es directa o inversa, piensa en ella sola, dejando las demás fijas: «si hubiera más obreros, ¿harían falta más días o menos?».</p>
""",
        "faq": [
            ("¿Cómo sé si una magnitud es directa o inversa?", "Compárala solo con lo que buscas, imaginando que lo demás no cambia. Si al aumentar una aumenta la otra, es directa; si disminuye, es inversa."),
            ("¿Se puede resolver con más de tres magnitudes?", "Sí, el método es el mismo: un factor más por cada magnitud. Aquí puedes usar hasta tres."),
            ("¿Y si solo hay dos magnitudes?", "Entonces es una regla de tres simple. Usa la calculadora de regla de tres directa o la de regla de tres inversa."),
        ],
        "relacionadas": ["regla-de-tres", "regla-de-tres-inversa", "porcentaje", "fracciones"],
    },
    {
        "slug": "densidad-masa-volumen",
        "titulo": "Calculadora de densidad, masa y volumen",
        "titulo_seo": "Calcular la densidad, la masa o el volumen (d = m / V) con unidades",
        "categoria": "matematicas",
        "descripcion": "Calcula la densidad a partir de la masa y el volumen, o la masa o el volumen a partir de la densidad, en kg/m³ y g/cm³.",
        "palabras": ["densidad", "calcular densidad", "formula densidad", "masa volumen densidad", "kg/m3 a g/cm3", "densidad del agua", "calcular masa con densidad"],
        "intro": "Elige qué quieres calcular y escribe los otros dos datos con sus unidades.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "d", "opciones": [("d", "La densidad"), ("m", "La masa"), ("vol", "El volumen")]},
            {"id": "m", "etiqueta": "Masa", "valor": 500, "min": 0, "paso": "any", "segun": {"modo": {"d": "Masa", "m": None, "vol": "Masa"}}},
            {"id": "um", "etiqueta": "Unidad de masa", "tipo": "opciones", "valor": "g", "opciones": [("g", "Gramos (g)"), ("kg", "Kilogramos (kg)"), ("t", "Toneladas (t)")]},
            {"id": "V", "etiqueta": "Volumen", "valor": 250, "min": 0, "paso": "any", "segun": {"modo": {"d": "Volumen", "m": "Volumen", "vol": None}}},
            {"id": "uv", "etiqueta": "Unidad de volumen", "tipo": "opciones", "valor": "cm3", "opciones": [("cm3", "Centímetros cúbicos o mililitros (cm³, ml)"), ("l", "Litros (l, dm³)"), ("m3", "Metros cúbicos (m³)")]},
            {"id": "d", "etiqueta": "Densidad", "valor": 1, "min": 0, "paso": "any", "segun": {"modo": {"d": None, "m": "Densidad", "vol": "Densidad"}}},
            {"id": "ud", "etiqueta": "Unidad de densidad", "tipo": "opciones", "valor": "gcm3", "opciones": [("gcm3", "g/cm³ (igual que kg/l)"), ("kgm3", "kg/m³")], "segun": {"modo": {"d": None, "m": "Unidad de densidad", "vol": "Unidad de densidad"}}},
        ],
        "calculo": r"""
var f = function (x) { return x.toLocaleString("es-ES", { maximumSignificantDigits: 6 }); };
var KM = { g: 0.001, kg: 1, t: 1000 }, KV = { cm3: 1e-6, l: 1e-3, m3: 1 }, KD = { gcm3: 1000, kgm3: 1 };
var nm = { g: "g", kg: "kg", t: "t" }, nv = { cm3: "cm³", l: "litros", m3: "m³" };
if (v.modo === "d") {
  if (!(v.m >= 0 && v.V > 0)) return "Escribe la masa y un volumen mayor que 0.";
  var d = v.m * KM[v.um] / (v.V * KV[v.uv]);
  var ref = d < 1000 ? "Menor que la del agua: flotaría en agua" : d > 1000 ? "Mayor que la del agua: se hundiría en agua" : "Igual que la del agua";
  return [["Densidad", f(d / 1000) + " g/cm³", "texto"], ["En kg/m³", f(d) + " kg/m³", "texto"], ["Comparada con el agua (1 g/cm³)", ref, "texto"]];
}
if (!(v.d > 0)) return "Escribe una densidad mayor que 0.";
var D = v.d * KD[v.ud];
if (v.modo === "m") {
  if (!(v.V >= 0)) return "Escribe el volumen.";
  var kg = D * v.V * KV[v.uv];
  return [["Masa", f(kg / KM[v.um]) + " " + nm[v.um], "texto"], ["En kilogramos", f(kg) + " kg", "texto"]];
}
if (!(v.m >= 0)) return "Escribe la masa.";
var m3 = v.m * KM[v.um] / D;
return [["Volumen", f(m3 / KV[v.uv]) + " " + nv[v.uv], "texto"], ["En litros", f(m3 * 1000) + " litros", "texto"]];
""",
        "explicacion": """
<h2>La fórmula de la densidad</h2>
<p>La densidad es la masa que hay en cada unidad de volumen. De la misma fórmula salen las otras dos:</p>
<code class="formula">densidad = masa ÷ volumen · masa = densidad × volumen · volumen = masa ÷ densidad</code>
<p>Ejemplo: 500 g que ocupan 250 cm³ tienen una densidad de 500 ÷ 250 = <strong>2 g/cm³</strong>, es decir, 2.000 kg/m³.</p>
<h2>Unidades</h2>
<p>1 g/cm³ = 1 kg/l = 1.000 kg/m³ = 1 t/m³. El agua tiene una densidad de casi 1 g/cm³ (0,998 a 20 °C), por eso 1 litro de agua pesa más o menos 1 kg.</p>
<h2>Densidades aproximadas de materiales habituales</h2>
<ul>
<li>Aceite de oliva: unos 0,92 g/cm³ · Hielo: 0,92 · Madera de pino: 0,5</li>
<li>Agua de mar: 1,03 · Hormigón: 2,3–2,4 · Aluminio: 2,7</li>
<li>Hierro y acero: 7,8–7,9 · Cobre: 8,96 · Plomo: 11,3 · Oro: 19,3</li>
</ul>
<p>Si un objeto tiene menos densidad que un líquido, flota en él; si tiene más, se hunde.</p>
""",
        "faq": [
            ("¿Cuál es la fórmula de la densidad?", "Densidad = masa ÷ volumen. Se suele expresar en g/cm³ o en kg/m³."),
            ("¿Cómo paso de g/cm³ a kg/m³?", "Multiplica por 1.000: 2,7 g/cm³ son 2.700 kg/m³."),
            ("¿Cuánto pesa un litro de aceite?", "Unos 920 g, porque el aceite tiene una densidad de unos 0,92 g/cm³. Puedes calcularlo eligiendo «la masa»."),
        ],
        "relacionadas": ["litros-a-kilos", "metros-cubicos-litros", "volumen", "regla-de-tres"],
    },
    {
        "slug": "progresion-aritmetica-geometrica",
        "titulo": "Calculadora de progresiones aritméticas y geométricas",
        "titulo_seo": "Término general, término enésimo y suma de una progresión aritmética o geométrica",
        "categoria": "matematicas",
        "descripcion": "Calcula el término enésimo, el término general y la suma de los n primeros términos de una progresión aritmética o geométrica.",
        "palabras": ["progresion aritmetica", "progresion geometrica", "termino general", "suma de una progresion", "termino enesimo", "diferencia", "razon", "sucesiones"],
        "intro": "Elige el tipo de progresión y escribe el primer término, la diferencia (o la razón) y el número de términos.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de progresión", "tipo": "opciones", "valor": "ar", "opciones": [("ar", "Aritmética (se suma siempre lo mismo)"), ("geo", "Geométrica (se multiplica siempre por lo mismo)")]},
            {"id": "a1", "etiqueta": "Primer término (a₁)", "valor": 3, "paso": "any"},
            {"id": "d", "etiqueta": "Diferencia (d)", "valor": 4, "paso": "any", "segun": {"tipo": {"ar": "Diferencia (d)", "geo": "Razón (r)"}}},
            {"id": "n", "etiqueta": "Número de términos (n)", "valor": 10, "min": 1, "max": 100000, "paso": 1},
        ],
        "calculo": r"""
var f = function (x) { return Math.abs(x) < 1e15 ? x.toLocaleString("es-ES", { maximumFractionDigits: 6 }) : x.toExponential(6).replace(".", ","); };
var n = Math.floor(v.n);
if (!(n >= 1 && n <= 100000) || !isFinite(v.a1) || !isFinite(v.d)) return "Escribe el primer término, la diferencia o razón y un número de términos entre 1 y 100.000.";
var a1 = v.a1, d = v.d, an, S, gen, prim = [];
if (v.tipo === "ar") {
  an = a1 + (n - 1) * d; S = n * (a1 + an) / 2;
  gen = "aₙ = " + f(a1) + " + (n − 1) · " + f(d) + " = " + f(d) + "n " + (a1 - d < 0 ? "− " + f(d - a1) : "+ " + f(a1 - d));
  for (var i = 0; i < Math.min(n, 8); i++) prim.push(f(a1 + i * d));
} else {
  an = a1 * Math.pow(d, n - 1); S = d === 1 ? a1 * n : a1 * (Math.pow(d, n) - 1) / (d - 1);
  gen = "aₙ = " + f(a1) + " · " + f(d) + "^(n − 1)";
  for (var j = 0; j < Math.min(n, 8); j++) prim.push(f(a1 * Math.pow(d, j)));
}
if (!isFinite(an) || !isFinite(S)) return "Los números son demasiado grandes. Prueba con menos términos.";
var r = [["Término " + n + " (aₙ)", f(an), "texto"], ["Suma de los " + n + " primeros términos", f(S), "texto"], ["Término general", gen, "texto"], ["Primeros términos", prim.join("; ") + (n > 8 ? "; …" : ""), "texto"]];
if (v.tipo === "geo" && Math.abs(d) < 1) r.push(["Suma de infinitos términos", f(a1 / (1 - d)), "texto"]);
return r;
""",
        "explicacion": """
<h2>Progresión aritmética</h2>
<p>Cada término se obtiene sumando al anterior una cantidad fija, la <strong>diferencia</strong> d. Por ejemplo, 3, 7, 11, 15… (d = 4).</p>
<code class="formula">aₙ = a₁ + (n − 1) · d · Sₙ = n · (a₁ + aₙ) ÷ 2</code>
<p>Ejemplo: con a₁ = 3 y d = 4, el término 10 es 3 + 9 × 4 = 39 y la suma de los 10 primeros es 10 × (3 + 39) ÷ 2 = <strong>210</strong>.</p>
<h2>Progresión geométrica</h2>
<p>Cada término se obtiene multiplicando el anterior por una cantidad fija, la <strong>razón</strong> r. Por ejemplo, 2, 6, 18, 54… (r = 3).</p>
<code class="formula">aₙ = a₁ · rⁿ⁻¹ · Sₙ = a₁ · (rⁿ − 1) ÷ (r − 1) (si r ≠ 1)</code>
<p>Si la razón está entre −1 y 1, los términos se hacen cada vez más pequeños y la suma de infinitos términos tiende a S = a₁ ÷ (1 − r). Por ejemplo, 1 + 1/2 + 1/4 + … = 2.</p>
""",
        "faq": [
            ("¿Cómo sé si una sucesión es aritmética o geométrica?", "Si la diferencia entre dos términos seguidos es siempre la misma, es aritmética. Si lo que se mantiene es el cociente (un término dividido entre el anterior), es geométrica."),
            ("¿Cuánto suman los números del 1 al 100?", "5.050: es una progresión aritmética con a₁ = 1, d = 1 y n = 100, y su suma es 100 × (1 + 100) ÷ 2."),
            ("¿Para qué sirven las progresiones geométricas?", "Para todo lo que crece en porcentaje: el interés compuesto, el crecimiento de una población o la depreciación de un coche."),
        ],
        "relacionadas": ["potencias", "interes-compuesto", "logaritmos", "media-geometrica"],
    },
    {
        "slug": "determinante-matriz",
        "titulo": "Calculadora de determinante e inversa de una matriz 2x2 o 3x3",
        "titulo_seo": "Calcular el determinante y la matriz inversa de una matriz 2x2 o 3x3",
        "categoria": "matematicas",
        "descripcion": "Calcula el determinante de una matriz 2x2 o 3x3 (regla de Sarrus) y su matriz inversa, si existe.",
        "palabras": ["determinante", "determinante 3x3", "regla de sarrus", "matriz inversa", "determinante 2x2", "calculadora de matrices", "inversa 3x3"],
        "intro": "Escribe la matriz fila a fila: los números de cada fila separados por espacios y las filas separadas por punto y coma.",
        "campos": [
            {"id": "mat", "etiqueta": "Matriz (filas separadas por ;)", "tipo": "texto", "valor": "2 1 3; 0 -1 4; 1 2 1", "ejemplo": "Por ejemplo: 2 1 3; 0 -1 4; 1 2 1 (3x3) o 4 7; 2 6 (2x2)"},
        ],
        "calculo": r"""
var f = function (x) { var y = Math.abs(x) < 1e-12 ? 0 : x; return y.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var filas = String(v.mat).split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; })
  .map(function (s) { return s.split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); }); });
var n = filas.length;
if (!(n === 2 || n === 3) || filas.some(function (r) { return r.length !== n || r.some(function (x) { return !isFinite(x); }); }))
  return "Escribe una matriz cuadrada de 2x2 o 3x3: por ejemplo 2 1 3; 0 -1 4; 1 2 1.";
var A = filas, det, inv;
if (n === 2) {
  det = A[0][0] * A[1][1] - A[0][1] * A[1][0];
  inv = [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]];
} else {
  var c = function (i, j) {
    var r = [0, 1, 2].filter(function (x) { return x !== i; }), k = [0, 1, 2].filter(function (x) { return x !== j; });
    return ((i + j) % 2 ? -1 : 1) * (A[r[0]][k[0]] * A[r[1]][k[1]] - A[r[0]][k[1]] * A[r[1]][k[0]]);
  };
  det = A[0][0] * c(0, 0) + A[0][1] * c(0, 1) + A[0][2] * c(0, 2);
  inv = [0, 1, 2].map(function (i) { return [0, 1, 2].map(function (j) { return c(j, i); }); });
}
var res = [["Determinante", f(det), "texto"]];
if (Math.abs(det) < 1e-12) {
  res.push(["Matriz inversa", "No existe: el determinante es 0 (la matriz es singular)", "texto"]);
} else {
  inv.forEach(function (fila, i) { res.push(["Inversa, fila " + (i + 1), fila.map(function (x) { return f(x / det); }).join("   "), "texto"]); });
  res.push(["Inversa = (1/" + f(det) + ") × adjunta traspuesta", inv.map(function (r) { return r.map(f).join(" "); }).join("; "), "texto"]);
}
return res;
""",
        "explicacion": """
<h2>Determinante de una matriz 2x2</h2>
<code class="formula">|a b; c d| = a·d − b·c</code>
<p>Ejemplo: |4 7; 2 6| = 4 × 6 − 7 × 2 = 10.</p>
<h2>Determinante de una matriz 3x3 (regla de Sarrus)</h2>
<p>Para la matriz con filas (a b c), (d e f), (g h i):</p>
<code class="formula">det = a·e·i + b·f·g + c·d·h − c·e·g − b·d·i − a·f·h</code>
<p>Ejemplo: para 2 1 3; 0 −1 4; 1 2 1, det = 2·(−1)·1 + 1·4·1 + 3·0·2 − 3·(−1)·1 − 1·0·1 − 2·4·2 = −2 + 4 + 0 + 3 − 0 − 16 = <strong>−11</strong>.</p>
<h2>Matriz inversa</h2>
<p>Una matriz tiene inversa solo si su determinante no es 0. Se calcula dividiendo la matriz adjunta traspuesta (la de los cofactores, cambiada de filas a columnas) entre el determinante:</p>
<code class="formula">A⁻¹ = (1 / det A) · (Adj A)ᵗ</code>
<p>Para una 2x2: la inversa de (a b; c d) es (1/det) · (d −b; −c a). Al multiplicar una matriz por su inversa se obtiene la matriz identidad.</p>
""",
        "faq": [
            ("¿Qué significa que el determinante sea 0?", "Que la matriz no tiene inversa: sus filas (o columnas) son dependientes, y el sistema de ecuaciones asociado no tiene solución única."),
            ("¿La regla de Sarrus sirve para matrices 4x4?", "No: Sarrus solo vale para 3x3. Para 4x4 o mayores se desarrolla por una fila (Laplace) o se triangula la matriz."),
            ("¿Cómo escribo los decimales?", "Con coma o con punto (1,5 o 1.5), separando los números de cada fila con espacios."),
        ],
        "relacionadas": ["sistema-ecuaciones-2x2", "ecuacion-primer-grado", "potencias"],
    },
    {
        "slug": "ecuacion-de-la-recta",
        "titulo": "Ecuación de la recta que pasa por dos puntos",
        "titulo_seo": "Calcular la ecuación de la recta que pasa por dos puntos: pendiente y ordenada",
        "categoria": "matematicas",
        "descripcion": "Calcula la ecuación de la recta que pasa por dos puntos: pendiente, ordenada en el origen, forma explícita y general, y ángulo.",
        "palabras": ["ecuacion de la recta", "recta que pasa por dos puntos", "pendiente", "ordenada en el origen", "ecuacion explicita", "ecuacion general de la recta", "y = mx + n"],
        "intro": "Escribe las coordenadas de dos puntos distintos y obtén la recta que pasa por ellos.",
        "campos": [
            {"id": "x1", "etiqueta": "Punto A: x₁", "valor": 1, "paso": "any"},
            {"id": "y1", "etiqueta": "Punto A: y₁", "valor": 2, "paso": "any"},
            {"id": "x2", "etiqueta": "Punto B: x₂", "valor": 3, "paso": "any"},
            {"id": "y2", "etiqueta": "Punto B: y₂", "valor": 8, "paso": "any"},
        ],
        "calculo": r"""
var f = function (x) { var y = Math.abs(x) < 1e-12 ? 0 : x; return y.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var x1 = v.x1, y1 = v.y1, x2 = v.x2, y2 = v.y2;
if (![x1, y1, x2, y2].every(isFinite)) return "Escribe las coordenadas de los dos puntos.";
if (x1 === x2 && y1 === y2) return "Los dos puntos son iguales: por un solo punto pasan infinitas rectas.";
var dx = x2 - x1, dy = y2 - y1;
var A = dy, B = -dx, C = -(A * x1 + B * y1);
var ent = [A, B, C].every(function (z) { return Math.abs(z - Math.round(z)) < 1e-9; });
if (ent) {
  var g = function (a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a; };
  var k = g(g(Math.round(A), Math.round(B)), Math.round(C)) || 1;
  if (A < 0 || (A === 0 && B < 0)) k = -k;
  A = Math.round(A) / k; B = Math.round(B) / k; C = Math.round(C) / k;
}
var term = function (c, s, first) {
  if (Math.abs(c) < 1e-12) return "";
  var sg = c < 0 ? (first ? "−" : " − ") : (first ? "" : " + ");
  var a = Math.abs(c);
  return sg + (s && a === 1 ? "" : f(a)) + s;
};
var gen = (term(A, "x", true) + term(B, "y", A === 0) + term(C, "", false)).trim() + " = 0";
var dist = Math.sqrt(dx * dx + dy * dy);
var r = [];
if (dx === 0) {
  r.push(["Ecuación de la recta", "x = " + f(x1) + " (recta vertical)", "texto"]);
  r.push(["Pendiente", "No tiene: la recta es vertical", "texto"]);
} else {
  var m = dy / dx, n = y1 - m * x1;
  r.push(["Ecuación explícita", "y = " + (m === 0 ? f(n) : (term(m, "x", true) + term(n, "", false))), "texto"]);
  var mtxt = f(m);
  if (ent && Number.isInteger(dx) && Number.isInteger(dy) && !Number.isInteger(m)) {
    var gg = function (a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a; };
    var q = gg(dy, dx), nu = dy / q, de = dx / q; if (de < 0) { nu = -nu; de = -de; }
    mtxt = nu + "/" + de + " ≈ " + f(m);
  }
  r.push(["Pendiente (m)", mtxt, "texto"]);
  r.push(["Ordenada en el origen (n)", f(n), "texto"]);
  r.push(["Ángulo con el eje X", f(Math.atan(m) * 180 / Math.PI) + "°", "texto"]);
}
r.push(["Ecuación general", gen, "texto"]);
if (dx !== 0) { var ps = function (c) { return c < 0 ? " + " + f(-c) : " − " + f(c); }; r.push(["Ecuación punto-pendiente", "y" + ps(y1) + " = " + f(dy / dx) + " · (x" + ps(x1) + ")", "texto"]); }
r.push(["Punto medio de A y B", "(" + f((x1 + x2) / 2) + ", " + f((y1 + y2) / 2) + ")", "texto"]);
r.push(["Distancia entre A y B", f(dist), "texto"]);
return r;
""",
        "explicacion": """
<h2>La pendiente</h2>
<p>La pendiente m mide cuánto sube (o baja) la recta por cada unidad que avanza en horizontal:</p>
<code class="formula">m = (y₂ − y₁) ÷ (x₂ − x₁)</code>
<h2>La ecuación explícita y = mx + n</h2>
<p>Con la pendiente y un punto se despeja la ordenada en el origen: n = y₁ − m · x₁. Es el valor de y donde la recta corta el eje vertical.</p>
<h2>Ejemplo</h2>
<p>Con A(1, 2) y B(3, 8): m = (8 − 2) ÷ (3 − 1) = 3 y n = 2 − 3 · 1 = −1. La recta es <strong>y = 3x − 1</strong>, y en forma general, 3x − y − 1 = 0.</p>
<h2>Casos especiales</h2>
<ul>
<li>Si y₁ = y₂, la recta es horizontal (pendiente 0): y = y₁.</li>
<li>Si x₁ = x₂, es vertical y no tiene pendiente: x = x₁.</li>
<li>Una pendiente positiva indica que la recta sube; una negativa, que baja.</li>
</ul>
""",
        "faq": [
            ("¿Qué diferencia hay entre la ecuación explícita y la general?", "Son la misma recta escrita de dos formas: la explícita despeja la y (y = mx + n) y la general deja todo a un lado (Ax + By + C = 0). La general también sirve para rectas verticales."),
            ("¿Cómo sé si un punto está en la recta?", "Sustituye sus coordenadas en la ecuación: si se cumple la igualdad, el punto está en la recta."),
            ("¿Cuándo son paralelas o perpendiculares dos rectas?", "Son paralelas si tienen la misma pendiente, y perpendiculares si el producto de sus pendientes es −1."),
        ],
        "relacionadas": ["distancia-entre-dos-puntos", "pendiente-porcentaje-grados", "sistema-ecuaciones-2x2", "ecuacion-primer-grado"],
    },
    {
        "slug": "percentiles-cuartiles",
        "titulo": "Calculadora de percentiles y cuartiles",
        "titulo_seo": "Calcular percentiles, cuartiles y rango intercuartílico de una lista de datos",
        "categoria": "matematicas",
        "descripcion": "Calcula los cuartiles (Q1, Q2 y Q3), el rango intercuartílico, los valores atípicos y cualquier percentil de una lista de números.",
        "palabras": ["percentiles", "cuartiles", "rango intercuartilico", "percentil 90", "q1 q3", "diagrama de caja", "valores atipicos", "estadistica"],
        "intro": "Escribe los datos separados por espacios o punto y coma y el percentil que quieres calcular.",
        "campos": [
            {"id": "datos", "etiqueta": "Lista de números", "tipo": "texto", "valor": "3 7 8 5 12 14 21 13 18", "ejemplo": "Por ejemplo: 3 7 8 5 12 14 21 13 18"},
            {"id": "p", "etiqueta": "Percentil que quieres calcular", "valor": 90, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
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
if (xs.length < 2) return "Escribe al menos dos números.";
if (!(v.p >= 0 && v.p <= 100)) return "El percentil tiene que estar entre 0 y 100.";
xs.sort(function (a, b) { return a - b; });
var N = xs.length;
var P = function (p) { var h = (N - 1) * p / 100, lo = Math.floor(h), hi = Math.ceil(h); return xs[lo] + (h - lo) * (xs[hi] - xs[lo]); };
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var q1 = P(25), q2 = P(50), q3 = P(75), iqr = q3 - q1, li = q1 - 1.5 * iqr, ls = q3 + 1.5 * iqr;
var at = xs.filter(function (x) { return x < li || x > ls; });
return [
  ["Percentil " + f(v.p), f(P(v.p)), "texto"],
  ["Primer cuartil (Q1, percentil 25)", f(q1), "texto"],
  ["Mediana (Q2, percentil 50)", f(q2), "texto"],
  ["Tercer cuartil (Q3, percentil 75)", f(q3), "texto"],
  ["Rango intercuartílico (Q3 − Q1)", f(iqr), "texto"],
  ["Mínimo y máximo", f(xs[0]) + " y " + f(xs[N - 1]), "texto"],
  ["Valores atípicos (fuera de " + f(li) + " a " + f(ls) + ")", at.length ? at.map(f).join("; ") : "Ninguno", "texto"],
  ["Datos ordenados (" + N + ")", xs.slice(0, 40).map(f).join("; ") + (N > 40 ? "; …" : ""), "texto"],
];
""",
        "explicacion": """
<h2>Qué es un percentil</h2>
<p>El percentil p es el valor que deja por debajo el p % de los datos. Los <strong>cuartiles</strong> son tres percentiles concretos: Q1 (25 %), Q2 o mediana (50 %) y Q3 (75 %).</p>
<h2>Cómo se calcula</h2>
<p>Se ordenan los datos y se busca la posición h = (n − 1) · p ÷ 100, contando desde 0. Si h no es un número entero, se interpola entre los dos datos vecinos. Es el mismo método que usan Excel (PERCENTIL.INC) y Google Sheets.</p>
<p>Ejemplo con 3, 5, 7, 8, 12, 13, 14, 18, 21 (n = 9): Q1 está en la posición 2 → <strong>7</strong>; la mediana en la 4 → 12; Q3 en la 6 → 14. El percentil 90 está en la posición 7,2 → 18 + 0,2 × (21 − 18) = 18,6.</p>
<h2>Rango intercuartílico y valores atípicos</h2>
<p>El rango intercuartílico (RIC = Q3 − Q1) mide la dispersión del 50 % central de los datos. Se suele considerar atípico todo valor por debajo de Q1 − 1,5 · RIC o por encima de Q3 + 1,5 · RIC. Son los puntos sueltos de un diagrama de caja.</p>
<p>Hay otros métodos para calcular cuartiles (por ejemplo, el de las medianas de cada mitad), así que tu libro puede dar valores algo distintos con pocos datos.</p>
""",
        "faq": [
            ("¿Qué significa estar en el percentil 90?", "Que el 90 % de los datos está por debajo de tu valor y solo el 10 % por encima. Por ejemplo, un niño en el percentil 90 de altura es más alto que 9 de cada 10 de su edad."),
            ("¿La mediana es lo mismo que el percentil 50?", "Sí: la mediana es el segundo cuartil (Q2) y el percentil 50."),
            ("¿Por qué mi calculadora da otros cuartiles?", "Porque hay varios métodos. Aquí se usa la interpolación lineal de Excel (PERCENTIL.INC). Con muchos datos, todos los métodos dan casi lo mismo."),
        ],
        "relacionadas": ["media-mediana-moda", "desviacion-tipica", "media-ponderada", "tamano-muestra"],
    },
    {
        "slug": "nota-test-penalizacion",
        "titulo": "Nota de un examen tipo test con penalización",
        "titulo_seo": "Calcular la nota de un examen tipo test con fallos que restan",
        "categoria": "matematicas",
        "descripcion": "Calcula la nota de un examen tipo test en el que los fallos restan: con la fórmula aciertos − fallos/(opciones − 1) o con la penalización que elijas.",
        "palabras": ["nota examen tipo test", "fallos restan", "penalizacion test", "examen tipo test", "nota oposiciones", "aciertos menos fallos", "test penalizacion"],
        "intro": "Escribe cuántas preguntas tiene el examen, cuántas has acertado y cuántas has fallado (las que dejas en blanco no cuentan) y cómo penalizan los fallos.",
        "campos": [
            {"id": "tot", "etiqueta": "Número de preguntas", "valor": 40, "min": 1, "paso": 1},
            {"id": "ac", "etiqueta": "Aciertos", "valor": 28, "min": 0, "paso": 1},
            {"id": "fa", "etiqueta": "Fallos", "valor": 8, "min": 0, "paso": 1},
            {"id": "pen", "etiqueta": "Cuánto resta cada fallo", "tipo": "opciones", "valor": "auto", "opciones": [("auto", "Según las opciones: 1/(opciones − 1)"), ("0.25", "0,25 de un acierto"), ("0.333333333333", "1/3 de un acierto"), ("0.5", "Medio acierto"), ("1", "Un acierto entero"), ("0", "No restan")]},
            {"id": "op", "etiqueta": "Opciones de respuesta por pregunta", "valor": 4, "min": 2, "max": 10, "paso": 1, "segun": {"pen": {"auto": "Opciones de respuesta por pregunta", "0.25": None, "0.333333333333": None, "0.5": None, "1": None, "0": None}}},
            {"id": "max", "etiqueta": "Nota máxima", "valor": 10, "min": 1, "paso": "any"},
        ],
        "calculo": r"""
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 3 }); };
var tot = Math.floor(v.tot), ac = Math.floor(v.ac), fa = Math.floor(v.fa);
if (!(tot >= 1) || !(ac >= 0) || !(fa >= 0)) return "Escribe el número de preguntas, de aciertos y de fallos.";
if (ac + fa > tot) return "Los aciertos y los fallos suman más que el número de preguntas.";
var pen = v.pen === "auto" ? (v.op >= 2 ? 1 / (Math.floor(v.op) - 1) : NaN) : parseFloat(v.pen);
if (!isFinite(pen)) return "Las preguntas tienen que tener al menos 2 opciones.";
var netos = ac - fa * pen, nota = Math.max(0, netos) / tot * v.max;
return [
  ["Nota", f(nota) + " sobre " + f(v.max), "texto"],
  ["Aciertos netos", f(netos), "texto"],
  ["Puntos que restan los fallos", f(fa * pen * v.max / tot), "texto"],
  ["Nota sin penalización", f(ac / tot * v.max), "texto"],
  ["Preguntas en blanco", tot - ac - fa, "int"],
  ["Cada fallo resta", f(pen) + " aciertos (" + f(pen * v.max / tot) + " puntos)", "texto"],
  ["Aciertos netos para el aprobado (la mitad)", f(tot / 2), "texto"],
];
""",
        "explicacion": """
<h2>La fórmula habitual</h2>
<p>En muchos exámenes tipo test (oposiciones, carnet, universidad) cada fallo resta una parte de un acierto para que contestar al azar no compense. Lo más común es restar 1/(k − 1), siendo k el número de opciones:</p>
<code class="formula">Nota = (aciertos − fallos ÷ (k − 1)) ÷ preguntas × nota máxima</code>
<p>Con 4 opciones cada fallo resta 1/3 de acierto; con 3 opciones, 1/2; con 5 opciones, 1/4. Las preguntas en blanco no suman ni restan.</p>
<h2>Ejemplo</h2>
<p>Examen de 40 preguntas con 4 opciones: 28 aciertos y 8 fallos. Aciertos netos = 28 − 8 ÷ 3 = 25,33. Nota = 25,33 ÷ 40 × 10 = <strong>6,33</strong>. Sin penalización habría sido un 7.</p>
<h2>¿Conviene arriesgar?</h2>
<p>Con la penalización 1/(k − 1), contestar completamente al azar da, de media, 0 puntos. Pero si puedes descartar al menos una opción, arriesgar sale a cuenta de media.</p>
<p>Comprueba siempre en las bases del examen cómo se penaliza: algunos usan 0,25 o 0,33 fijos, o no penalizan.</p>
""",
        "faq": [
            ("¿Cuánto resta un fallo con 4 opciones?", "Normalmente un tercio de un acierto. En un test de 100 preguntas sobre 10, cada acierto vale 0,1 y cada fallo resta 0,033."),
            ("¿Las preguntas en blanco restan?", "Casi nunca: en la mayoría de exámenes las preguntas sin contestar valen 0, ni suman ni restan."),
            ("¿Puede salir una nota negativa?", "Con la fórmula sí, si fallas mucho más de lo que aciertas, pero lo normal es que la nota mínima sea 0. Esta calculadora no baja de 0."),
        ],
        "relacionadas": ["nota-sobre-10", "nota-examen-final", "nota-media", "probabilidad"],
    },
    {
        "slug": "numeros-primos",
        "titulo": "¿Es primo? Calculadora de números primos",
        "titulo_seo": "Saber si un número es primo y lista de números primos hasta N",
        "categoria": "matematicas",
        "descripcion": "Comprueba si un número es primo, encuentra sus divisores y el primo anterior y siguiente, y obtén la lista de números primos hasta el número que quieras.",
        "palabras": ["numeros primos", "es primo", "lista de numeros primos", "primos hasta 100", "comprobar si un numero es primo", "numero compuesto", "criba de eratostenes"],
        "intro": "Escribe un número para saber si es primo y hasta dónde quieres la lista de primos.",
        "campos": [
            {"id": "n", "etiqueta": "Número que quieres comprobar", "valor": 97, "min": 0, "paso": 1},
            {"id": "lim", "etiqueta": "Lista de primos hasta", "valor": 100, "min": 2, "max": 100000, "paso": 1},
        ],
        "calculo": r"""
var n = Math.floor(v.n), lim = Math.floor(v.lim);
if (!(n >= 0 && n <= 1e14)) return "Escribe un número entero entre 0 y 100 billones.";
if (!(lim >= 2 && lim <= 100000)) return "La lista puede llegar hasta 100.000 como máximo.";
var menorDiv = function (x) { if (x % 2 === 0) return 2; if (x % 3 === 0) return 3; for (var d = 5; d * d <= x; d += 6) { if (x % d === 0) return d; if (x % (d + 2) === 0) return d + 2; } return x; };
var esPrimo = function (x) { return x >= 2 && (x < 4 || menorDiv(x) === x); };
var fn = function (x) { return x.toLocaleString("es-ES"); };
var r = [];
if (n < 2) r.push(["¿Es primo?", "No: el 0 y el 1 no son primos ni compuestos", "texto"]);
else if (esPrimo(n)) r.push(["¿Es primo?", "Sí, " + fn(n) + " es primo: solo se divide entre 1 y entre sí mismo", "texto"]);
else {
  var d = menorDiv(n), fac = [], x = n;
  while (x > 1) { var q = menorDiv(x); fac.push(q); x = x / q; }
  r.push(["¿Es primo?", "No, es compuesto: " + fn(n) + " = " + fn(d) + " × " + fn(n / d), "texto"]);
  var gr = [];
  fac.forEach(function (q) { var u = gr[gr.length - 1]; if (u && u[0] === q) u[1]++; else gr.push([q, 1]); });
  r.push(["Factores primos", gr.map(function (g) { return fn(g[0]) + (g[1] > 1 ? "^" + g[1] : ""); }).join(" × "), "texto"]);
}
if (n >= 3) { var a = n - 1; while (a >= 2 && !esPrimo(a)) a--; r.push(["Primo anterior", a >= 2 ? fn(a) : "—", "texto"]); }
var b = n + 1; while (!esPrimo(b)) b++; r.push(["Primo siguiente", fn(b), "texto"]);
var cr = new Uint8Array(lim + 1), pr = [];
for (var i = 2; i <= lim; i++) { if (!cr[i]) { pr.push(i); for (var j = i * i; j <= lim; j += i) cr[j] = 1; } }
r.push(["Cantidad de primos hasta " + fn(lim), pr.length, "int"]);
r.push(["Primos hasta " + fn(lim), pr.length <= 200 ? pr.join(", ") : pr.slice(0, 100).join(", ") + ", … , " + pr.slice(-20).join(", "), "texto"]);
return r;
""",
        "explicacion": """
<h2>Qué es un número primo</h2>
<p>Un número primo es un número natural mayor que 1 que solo se puede dividir exactamente entre 1 y entre sí mismo: 2, 3, 5, 7, 11, 13… Los demás (salvo el 0 y el 1) son <strong>compuestos</strong>, porque tienen más divisores. El 2 es el único primo par.</p>
<h2>Cómo se comprueba</h2>
<p>Basta con probar a dividir entre los números hasta la raíz cuadrada. Si ninguno lo divide, es primo. Por ejemplo, para el 97 se prueba con 2, 3, 5 y 7 (√97 ≈ 9,8): ninguno lo divide, así que <strong>97 es primo</strong>. En cambio, 91 = 7 × 13 no lo es.</p>
<h2>La criba de Eratóstenes</h2>
<p>Para hacer la lista de primos hasta N se escriben todos los números y se van tachando los múltiplos de 2, de 3, de 5… El que queda sin tachar es primo. Hasta 100 hay 25 primos: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89 y 97.</p>
""",
        "faq": [
            ("¿El 1 es primo?", "No. Por definición, un primo tiene exactamente dos divisores distintos, y el 1 solo tiene uno."),
            ("¿Cuántos números primos hay?", "Infinitos, como ya demostró Euclides. Cada vez son menos frecuentes, pero nunca se acaban."),
            ("¿Para qué sirven los números primos?", "Son la base de la descomposición en factores, del mcd y el mcm y de la criptografía que protege las compras por internet."),
        ],
        "relacionadas": ["descomposicion-factores-primos", "mcd-mcm", "raiz-cuadrada", "tabla-de-multiplicar"],
    },
    {
        "slug": "poligono-regular-area",
        "titulo": "Área, perímetro y ángulos de un polígono regular",
        "titulo_seo": "Calcular el área, el perímetro, la apotema y los ángulos de un polígono regular",
        "categoria": "matematicas",
        "descripcion": "Calcula el área, el perímetro, la apotema, el radio y los ángulos de un polígono regular (pentágono, hexágono…) a partir del lado, la apotema o el radio.",
        "palabras": ["area poligono regular", "apotema", "area hexagono", "area pentagono", "angulo interior", "perimetro poligono", "octogono", "poligono regular"],
        "intro": "Elige el número de lados, qué medida conoces y escríbela.",
        "campos": [
            {"id": "n", "etiqueta": "Número de lados", "valor": 6, "min": 3, "max": 1000, "paso": 1},
            {"id": "dato", "etiqueta": "Medida que conoces", "tipo": "opciones", "valor": "l", "opciones": [("l", "El lado"), ("a", "La apotema"), ("R", "El radio (centro a un vértice)")]},
            {"id": "x", "etiqueta": "Lado", "valor": 4, "min": 0, "paso": "any", "segun": {"dato": {"l": "Lado", "a": "Apotema", "R": "Radio"}}},
        ],
        "calculo": r"""
var n = Math.floor(v.n);
if (!(n >= 3 && n <= 1000)) return "El polígono tiene que tener entre 3 y 1.000 lados.";
if (!(v.x > 0)) return "Escribe una medida mayor que 0.";
var t = Math.PI / n, l;
if (v.dato === "l") l = v.x; else if (v.dato === "a") l = 2 * v.x * Math.tan(t); else l = 2 * v.x * Math.sin(t);
var a = l / (2 * Math.tan(t)), R = l / (2 * Math.sin(t)), P = n * l, A = P * a / 2;
var nom = { 3: "Triángulo equilátero", 4: "Cuadrado", 5: "Pentágono", 6: "Hexágono", 7: "Heptágono", 8: "Octógono", 9: "Eneágono", 10: "Decágono", 11: "Endecágono", 12: "Dodecágono", 15: "Pentadecágono", 20: "Icoságono" }[n] || ("Polígono de " + n + " lados");
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
return [
  ["Área", f(A), "texto"],
  ["Perímetro", f(P), "texto"],
  ["Lado", f(l), "texto"],
  ["Apotema", f(a), "texto"],
  ["Radio", f(R), "texto"],
  ["Ángulo interior", f((n - 2) * 180 / n) + "°", "texto"],
  ["Ángulo central", f(360 / n) + "°", "texto"],
  ["Suma de los ángulos interiores", f((n - 2) * 180) + "°", "texto"],
  ["Número de diagonales", n * (n - 3) / 2, "int"],
  ["Figura", nom, "texto"],
];
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p>En un polígono regular de n lados todos los lados y ángulos son iguales. La <strong>apotema</strong> es la distancia del centro al punto medio de un lado, y el <strong>radio</strong>, la distancia del centro a un vértice.</p>
<code class="formula">Área = perímetro × apotema ÷ 2 · apotema = lado ÷ (2 · tan(180°/n)) · radio = lado ÷ (2 · sen(180°/n))</code>
<code class="formula">Ángulo interior = (n − 2) × 180° ÷ n · ángulo central = 360° ÷ n · diagonales = n · (n − 3) ÷ 2</code>
<h2>Ejemplo: hexágono de lado 4</h2>
<p>Perímetro = 6 × 4 = 24. Apotema = 4 ÷ (2 · tan 30°) ≈ 3,4641. Área = 24 × 3,4641 ÷ 2 ≈ <strong>41,57</strong>. En el hexágono el radio es igual al lado (4) y cada ángulo interior mide 120°.</p>
<p>Las unidades del resultado son las de la medida que escribas: si el lado está en cm, el área sale en cm².</p>
""",
        "faq": [
            ("¿Cómo se calcula la apotema de un hexágono?", "Con el teorema de Pitágoras o con la fórmula: apotema = lado × √3 ÷ 2. Para un lado de 4, unos 3,46."),
            ("¿Cuánto suman los ángulos de un pentágono?", "540°: (5 − 2) × 180°. Si es regular, cada ángulo interior mide 108°."),
            ("¿Qué pasa si el polígono tiene muchos lados?", "Se parece cada vez más a un círculo: su área se acerca a π · R² y su perímetro a 2 · π · R."),
        ],
        "relacionadas": ["area-figuras", "perimetro-figuras", "seno-coseno-tangente", "resolver-triangulo"],
    },
    {
        "slug": "division-con-resto",
        "titulo": "División con resto: cociente y resto",
        "titulo_seo": "Calculadora de división entera con resto y comprobación",
        "categoria": "matematicas",
        "descripcion": "Divide dos números enteros y obtén el cociente y el resto, con la prueba de la división (divisor × cociente + resto = dividendo).",
        "palabras": ["division con resto", "cociente y resto", "division entera", "prueba de la division", "resto de una division", "dividir", "modulo"],
        "intro": "Escribe el dividendo (el número que se reparte) y el divisor (entre cuántos se reparte).",
        "campos": [
            {"id": "a", "etiqueta": "Dividendo", "valor": 47, "paso": 1},
            {"id": "b", "etiqueta": "Divisor", "valor": 5, "paso": 1},
        ],
        "calculo": r"""
var a = Number(v.a), b = Number(v.b);
if (!isFinite(a) || !isFinite(b) || Math.floor(a) !== a || Math.floor(b) !== b) return "Escribe dos números enteros (sin decimales).";
if (b === 0) return "No se puede dividir entre 0.";
var r = ((a % b) + Math.abs(b)) % Math.abs(b), q = (a - r) / b;
var f = function (x) { return x.toLocaleString("es-ES"); };
return [
  ["Cociente", q, "int"],
  ["Resto", r, "int"],
  ["Comprobación", f(b) + " × " + f(q) + " + " + f(r) + " = " + f(b * q + r), "texto"],
  ["Resultado con decimales", (a / b).toLocaleString("es-ES", { maximumFractionDigits: 6 }), "texto"],
  ["¿Es exacta?", r === 0 ? "Sí: " + f(b) + " es divisor de " + f(a) : "No: sobran " + f(r), "texto"],
];
""",
        "explicacion": """
<h2>Las partes de una división</h2>
<p>En una división entera, el <strong>dividendo</strong> (D) se reparte entre el <strong>divisor</strong> (d). El <strong>cociente</strong> (c) es cuántas veces cabe entero, y el <strong>resto</strong> (r) lo que sobra. El resto siempre es menor que el divisor.</p>
<code class="formula">D = d × c + r, con 0 ≤ r &lt; d</code>
<p>Esta igualdad es la <strong>prueba de la división</strong>: si al multiplicar el divisor por el cociente y sumar el resto obtienes el dividendo, la división está bien hecha.</p>
<h2>Ejemplo</h2>
<p>47 ÷ 5: el 5 cabe 9 veces en 47 (5 × 9 = 45) y sobran 2. Cociente 9, resto 2. Prueba: 5 × 9 + 2 = 47.</p>
<h2>Con números negativos</h2>
<p>Usamos la división euclídea, en la que el resto nunca es negativo. Así, −7 ÷ 2 da cociente −4 y resto 1, porque 2 × (−4) + 1 = −7. Algunos lenguajes de programación dan cociente −3 y resto −1; las dos cuentas cumplen la igualdad, pero en matemáticas se prefiere el resto positivo.</p>
""",
        "faq": [
            ("¿El resto puede ser mayor que el divisor?", "No. Si el resto es igual o mayor que el divisor, es que el divisor cabe al menos una vez más y el cociente está mal."),
            ("¿Qué es el módulo?", "Es otro nombre del resto de la división entera. En programación se escribe a % b o a mod b."),
            ("¿Cómo sé si un número es divisible entre otro?", "Si el resto de la división es 0. Por ejemplo, 45 ÷ 5 da resto 0, así que 45 es divisible entre 5."),
        ],
        "relacionadas": ["calculadora-basica", "mcd-mcm", "descomposicion-factores-primos", "numeros-primos"],
    },
    {
        "slug": "interpolacion-lineal",
        "titulo": "Interpolación lineal entre dos puntos",
        "titulo_seo": "Calculadora de interpolación lineal (y extrapolación) entre dos valores",
        "categoria": "matematicas",
        "descripcion": "Calcula un valor intermedio entre dos puntos de una tabla con interpolación lineal. También extrapola fuera del intervalo y da la pendiente.",
        "palabras": ["interpolacion lineal", "interpolar", "valor intermedio tabla", "extrapolacion", "interpolar entre dos valores", "formula interpolacion"],
        "intro": "Escribe los dos puntos conocidos de la tabla (x₁, y₁) y (x₂, y₂) y el valor de x para el que quieres saber y.",
        "campos": [
            {"id": "x1", "etiqueta": "x₁ (primer valor conocido)", "valor": 10, "paso": "any"},
            {"id": "y1", "etiqueta": "y₁ (resultado para x₁)", "valor": 2.5, "paso": "any"},
            {"id": "x2", "etiqueta": "x₂ (segundo valor conocido)", "valor": 20, "paso": "any"},
            {"id": "y2", "etiqueta": "y₂ (resultado para x₂)", "valor": 4.5, "paso": "any"},
            {"id": "x", "etiqueta": "x (valor que buscas)", "valor": 13, "paso": "any"},
        ],
        "calculo": r"""
var n = [v.x1, v.y1, v.x2, v.y2, v.x].map(Number);
if (n.some(function (z) { return !isFinite(z); })) return "Rellena los cinco valores.";
if (n[0] === n[2]) return "x₁ y x₂ tienen que ser distintos.";
var m = (n[3] - n[1]) / (n[2] - n[0]), y = n[1] + (n[4] - n[0]) * m;
var f = function (z) { return z.toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var dentro = n[4] >= Math.min(n[0], n[2]) && n[4] <= Math.max(n[0], n[2]);
return [
  ["Valor de y", f(y), "texto"],
  ["Pendiente (cuánto cambia y por cada unidad de x)", f(m), "texto"],
  ["Tipo", dentro ? "Interpolación (x está entre x₁ y x₂)" : "Extrapolación (x está fuera del intervalo: el resultado es menos fiable)", "texto"],
  ["Recta que pasa por los dos puntos", "y = " + f(m) + "·x " + (n[1] - m * n[0] < 0 ? "− " : "+ ") + f(Math.abs(n[1] - m * n[0])), "texto"],
];
""",
        "explicacion": """
<h2>Qué es interpolar</h2>
<p>Interpolar es estimar un valor que no aparece en una tabla a partir de los dos valores conocidos que lo rodean. La interpolación lineal supone que entre esos dos puntos los datos siguen una línea recta.</p>
<code class="formula">y = y₁ + (x − x₁) × (y₂ − y₁) ÷ (x₂ − x₁)</code>
<h2>Ejemplo</h2>
<p>Una tabla da 2,5 para x = 10 y 4,5 para x = 20. Para x = 13: la pendiente es (4,5 − 2,5) ÷ (20 − 10) = 0,2, y y = 2,5 + (13 − 10) × 0,2 = <strong>3,1</strong>.</p>
<h2>Cuándo funciona bien</h2>
<p>Es muy precisa cuando los puntos están cerca y los datos cambian de forma suave: tablas de vapor, de densidades, de impuestos por tramos o de tipos de interés. Si x queda fuera del intervalo se habla de <strong>extrapolación</strong>, que es más arriesgada porque nada garantiza que la tendencia siga igual.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre interpolar y extrapolar?", "Interpolar es estimar un valor entre dos puntos conocidos. Extrapolar es estimarlo fuera de ellos, prolongando la recta; es menos fiable."),
            ("¿Cómo se interpola en Excel?", "Con la fórmula =PRONOSTICO.LINEAL(x; {y1;y2}; {x1;x2}) o escribiendo directamente y1 + (x − x1) * (y2 − y1) / (x2 − x1)."),
            ("¿Y si los datos no siguen una recta?", "Entonces la interpolación lineal da una aproximación. Cuanto más cerca estén los dos puntos, menor será el error."),
        ],
        "relacionadas": ["ecuacion-de-la-recta", "regla-de-tres", "pendiente-porcentaje-grados", "distancia-entre-dos-puntos"],
    },
    {
        "slug": "vertice-parabola",
        "titulo": "Vértice de una parábola y cortes con los ejes",
        "titulo_seo": "Calculadora del vértice de una parábola: eje de simetría, máximo o mínimo y cortes",
        "categoria": "matematicas",
        "descripcion": "Calcula el vértice, el eje de simetría, el máximo o mínimo y los puntos de corte con los ejes de la función cuadrática y = ax² + bx + c.",
        "palabras": ["vertice parabola", "funcion cuadratica", "eje de simetria", "cortes con los ejes", "maximo minimo parabola", "y = ax2 + bx + c", "representar parabola"],
        "intro": "Escribe los coeficientes a, b y c de la función y = ax² + bx + c.",
        "campos": [
            {"id": "a", "etiqueta": "Coeficiente a (el que va con x²)", "valor": 1, "paso": "any"},
            {"id": "b", "etiqueta": "Coeficiente b (el que va con x)", "valor": -4, "paso": "any"},
            {"id": "c", "etiqueta": "Término independiente c", "valor": 3, "paso": "any"},
        ],
        "calculo": r"""
var a = Number(v.a), b = Number(v.b), c = Number(v.c);
if (![a, b, c].every(isFinite)) return "Escribe los tres coeficientes.";
if (a === 0) return "Si a = 0 no es una parábola, sino una recta. Usa la calculadora de ecuaciones de primer grado.";
var f = function (x) { x = Math.round(x * 1e6) / 1e6; return (x === 0 ? 0 : x).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var h = -b / (2 * a), k = c - b * b / (4 * a), D = b * b - 4 * a * c;
var cx;
if (D > 1e-12) { var r1 = (-b - Math.sqrt(D)) / (2 * a), r2 = (-b + Math.sqrt(D)) / (2 * a); cx = "(" + f(Math.min(r1, r2)) + ", 0) y (" + f(Math.max(r1, r2)) + ", 0)"; }
else if (Math.abs(D) <= 1e-12) cx = "Solo uno, en el vértice: (" + f(h) + ", 0)";
else cx = "No corta al eje X (no tiene raíces reales)";
return [
  ["Vértice", "(" + f(h) + ", " + f(k) + ")", "texto"],
  ["Eje de simetría", "x = " + f(h), "texto"],
  [a > 0 ? "Valor mínimo (abre hacia arriba)" : "Valor máximo (abre hacia abajo)", "y = " + f(k), "texto"],
  ["Cortes con el eje X", cx, "texto"],
  ["Corte con el eje Y", "(0, " + f(c) + ")", "texto"],
  ["Forma canónica", "y = " + f(a) + "·(x " + (h < 0 ? "+ " : "− ") + f(Math.abs(h)) + ")² " + (k < 0 ? "− " : "+ ") + f(Math.abs(k)), "texto"],
];
""",
        "explicacion": """
<h2>El vértice</h2>
<p>La gráfica de y = ax² + bx + c es una parábola. Su punto más bajo (si a &gt; 0) o más alto (si a &lt; 0) es el <strong>vértice</strong>:</p>
<code class="formula">x<sub>v</sub> = −b ÷ (2a) · y<sub>v</sub> = c − b² ÷ (4a)</code>
<p>La recta vertical x = x<sub>v</sub> es el <strong>eje de simetría</strong>: la parábola es igual a un lado y a otro.</p>
<h2>Cortes con los ejes</h2>
<ul>
<li><strong>Eje Y</strong>: siempre en (0, c).</li>
<li><strong>Eje X</strong>: son las soluciones de ax² + bx + c = 0. Si el discriminante b² − 4ac es positivo hay dos, si es cero hay uno (el vértice toca el eje) y si es negativo no hay ninguno.</li>
</ul>
<h2>Ejemplo</h2>
<p>y = x² − 4x + 3: el vértice está en x = 4 ÷ 2 = 2, y = 3 − 16 ÷ 4 = −1, es decir, en <strong>(2, −1)</strong>, que es el mínimo. Corta al eje X en x = 1 y x = 3, y al eje Y en (0, 3). En forma canónica: y = (x − 2)² − 1.</p>
""",
        "faq": [
            ("¿Cómo sé si la parábola tiene máximo o mínimo?", "Por el signo de a. Si a es positivo abre hacia arriba y el vértice es un mínimo; si es negativo abre hacia abajo y el vértice es un máximo."),
            ("¿Para qué sirve la forma canónica?", "Para leer el vértice de un vistazo: en y = a(x − h)² + k el vértice es (h, k)."),
            ("¿Qué pasa si a vale 0?", "Que desaparece el término x² y la función es una recta, no una parábola."),
        ],
        "relacionadas": ["ecuacion-segundo-grado", "ecuacion-de-la-recta", "sistema-ecuaciones-2x2", "interpolacion-lineal"],
    },
    {
        "slug": "producto-escalar-vectores",
        "titulo": "Producto escalar, módulo y ángulo entre dos vectores",
        "titulo_seo": "Calculadora de vectores: producto escalar, módulo, ángulo y producto vectorial",
        "categoria": "matematicas",
        "descripcion": "Calcula el producto escalar de dos vectores en 2D o 3D, sus módulos, el ángulo que forman y el producto vectorial, y si son perpendiculares o paralelos.",
        "palabras": ["producto escalar", "angulo entre vectores", "modulo de un vector", "producto vectorial", "vectores perpendiculares", "vectores paralelos", "vectores 3d"],
        "intro": "Elige si los vectores son del plano (2D) o del espacio (3D) y escribe sus componentes.",
        "campos": [
            {"id": "dim", "etiqueta": "Dimensión", "tipo": "opciones", "valor": "2", "opciones": [("2", "Plano (x, y)"), ("3", "Espacio (x, y, z)")]},
            {"id": "ux", "etiqueta": "Vector u: componente x", "valor": 3, "paso": "any"},
            {"id": "uy", "etiqueta": "Vector u: componente y", "valor": 4, "paso": "any"},
            {"id": "uz", "etiqueta": "Vector u: componente z", "valor": 0, "paso": "any", "segun": {"dim": {"2": None, "3": "Vector u: componente z"}}},
            {"id": "vx", "etiqueta": "Vector v: componente x", "valor": 4, "paso": "any"},
            {"id": "vy", "etiqueta": "Vector v: componente y", "valor": 3, "paso": "any"},
            {"id": "vz", "etiqueta": "Vector v: componente z", "valor": 0, "paso": "any", "segun": {"dim": {"2": None, "3": "Vector v: componente z"}}},
        ],
        "calculo": r"""
var tres = String(v.dim) === "3";
var u = [Number(v.ux), Number(v.uy), tres ? Number(v.uz) : 0], w = [Number(v.vx), Number(v.vy), tres ? Number(v.vz) : 0];
if (!u.concat(w).every(isFinite)) return "Escribe todas las componentes.";
var f = function (x) { x = Math.round(x * 1e6) / 1e6; return (x === 0 ? 0 : x).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var dot = u[0] * w[0] + u[1] * w[1] + u[2] * w[2];
var mu = Math.hypot(u[0], u[1], u[2]), mw = Math.hypot(w[0], w[1], w[2]);
var cr = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
var r = [["Producto escalar u · v", f(dot), "texto"], ["Módulo de u", f(mu), "texto"], ["Módulo de v", f(mw), "texto"]];
if (mu === 0 || mw === 0) { r.push(["Ángulo", "No se define: uno de los vectores es el vector cero", "texto"]); return r; }
var cs = Math.max(-1, Math.min(1, dot / (mu * mw))), ang = Math.acos(cs) * 180 / Math.PI;
r.push(["Ángulo entre los vectores", f(ang) + "° (" + f(Math.acos(cs)) + " rad)", "texto"]);
var mc = Math.hypot(cr[0], cr[1], cr[2]);
r.push(["Relación", Math.abs(dot) < 1e-9 ? "Son perpendiculares (producto escalar 0)" : mc < 1e-9 * mu * mw ? "Son paralelos (" + (dot > 0 ? "mismo sentido" : "sentido contrario") + ")" : "Ni perpendiculares ni paralelos", "texto"]);
if (tres) r.push(["Producto vectorial u × v", "(" + f(cr[0]) + ", " + f(cr[1]) + ", " + f(cr[2]) + ")", "texto"]);
r.push(["Área del paralelogramo que forman", f(mc), "texto"]);
return r;
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p>Para u = (u₁, u₂, u₃) y v = (v₁, v₂, v₃):</p>
<code class="formula">u · v = u₁v₁ + u₂v₂ + u₃v₃ · |u| = √(u₁² + u₂² + u₃²)</code>
<p>El ángulo entre ellos sale de despejar el coseno:</p>
<code class="formula">cos α = (u · v) ÷ (|u| · |v|)</code>
<p>Si el producto escalar es 0, los vectores son <strong>perpendiculares</strong>. Si el ángulo es 0° o 180°, son <strong>paralelos</strong>. En el espacio, el producto vectorial u × v es otro vector perpendicular a los dos, y su módulo es el área del paralelogramo que forman.</p>
<h2>Ejemplo</h2>
<p>u = (3, 4) y v = (4, 3): u · v = 12 + 12 = 24. Los dos miden 5. cos α = 24 ÷ 25 = 0,96, así que α ≈ <strong>16,26°</strong>. El área del paralelogramo es |3·3 − 4·4| = 7.</p>
""",
        "faq": [
            ("¿Qué significa que el producto escalar sea negativo?", "Que el ángulo entre los vectores es mayor de 90°: apuntan en sentidos más bien opuestos."),
            ("¿Cuándo dos vectores son perpendiculares?", "Cuando su producto escalar es exactamente 0."),
            ("¿El producto vectorial existe en el plano?", "No como vector del plano, pero su módulo (|u₁v₂ − u₂v₁|) sigue dando el área del paralelogramo, que es lo que mostramos en 2D."),
        ],
        "relacionadas": ["distancia-entre-dos-puntos", "seno-coseno-tangente", "determinante-matriz", "pitagoras"],
    },
{
        "slug": "numero-en-letras",
        "titulo": "Convertir números a letras",
        "titulo_seo": "Número en letras: escribir cantidades en letra para cheques y facturas",
        "categoria": "matematicas",
        "descripcion": "Escribe cualquier número o cantidad en euros con letras, para cheques, facturas, recibos y contratos, en minúsculas y en mayúsculas.",
        "palabras": ["numero en letras", "convertir numeros a letras", "cantidad en letra", "como se escribe", "numeros en letras cheque", "importe en letras factura", "escribir numeros con letras"],
        "intro": "Escribe el número con coma para los decimales (por ejemplo 1.234,56) y elige si es una cantidad en euros o un número sin más.",
        "campos": [
            {"id": "x", "etiqueta": "Número o cantidad", "tipo": "texto", "valor": "1234,56", "ejemplo": "Por ejemplo: 1234,56 o 2.500.000"},
            {"id": "modo", "etiqueta": "Escribirlo como", "tipo": "opciones", "valor": "eur", "opciones": [("eur", "Cantidad en euros"), ("num", "Número")]},
        ],
        "calculo": r"""
var s = String(v.x).trim().replace(/\s/g, "").replace(/€/g, "");
if (!s) return "Escribe un número.";
var neg = s[0] === "-";
if (neg) s = s.slice(1);
if (s.indexOf(",") >= 0) s = s.replace(/\./g, "").replace(",", ".");
else if (/^\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, "");
if (!/^\d+(\.\d+)?$/.test(s)) return "Escribe un número válido, con coma para los decimales (por ejemplo 1.234,56).";
var ent = s.split(".")[0].replace(/^0+(?=\d)/, ""), dec = s.split(".")[1] || "";
if (ent.length > 12) return "El número es demasiado grande: como máximo, 999.999.999.999.";
var U = ["", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve", "veinte", "veintiuno", "veintidós", "veintitrés", "veinticuatro", "veinticinco", "veintiséis", "veintisiete", "veintiocho", "veintinueve"];
var D = ["", "", "", "treinta", "cuarenta", "cincuenta", "sesenta", "setenta", "ochenta", "noventa"];
var C = ["", "ciento", "doscientos", "trescientos", "cuatrocientos", "quinientos", "seiscientos", "setecientos", "ochocientos", "novecientos"];
function tres(n, ap) {
  if (n === 100) return "cien";
  var c = Math.floor(n / 100), r = n % 100, t = [];
  if (c) t.push(C[c]);
  if (r) {
    var w = r < 30 ? U[r] : D[Math.floor(r / 10)] + (r % 10 ? " y " + U[r % 10] : "");
    if (ap) w = w.replace(/veintiuno$/, "veintiún").replace(/uno$/, "un");
    t.push(w);
  }
  return t.join(" ");
}
function miles(n, ap) {
  var m = Math.floor(n / 1000), r = n % 1000, t = [];
  if (m === 1) t.push("mil"); else if (m > 1) t.push(tres(m, true) + " mil");
  if (r) t.push(tres(r, ap));
  return t.join(" ");
}
function letras(n, ap) {
  if (n === 0) return "cero";
  var mm = Math.floor(n / 1e6), r = n % 1e6, t = [];
  if (mm === 1) t.push("un millón"); else if (mm > 1) t.push(miles(mm, true) + " millones");
  if (r) t.push(miles(r, ap));
  return t.join(" ");
}
var n = Number(ent), txt;
if (v.modo === "eur") {
  var cent = Math.round(Number("0." + (dec || "0")) * 100);
  if (cent === 100) { n += 1; cent = 0; }
  txt = letras(n, true) + (n >= 1e6 && n % 1e6 === 0 ? " de" : "") + (n === 1 ? " euro" : " euros");
  if (cent) txt += " con " + letras(cent, true) + (cent === 1 ? " céntimo" : " céntimos");
} else {
  txt = letras(n, false);
  if (dec && /[1-9]/.test(dec)) {
    var ceros = dec.match(/^0*/)[0].length, resto = dec.slice(ceros);
    txt += " con " + "cero ".repeat(ceros) + (resto.length <= 12 ? letras(Number(resto), false) : resto.split("").map(function (d) { return d === "0" ? "cero" : U[d]; }).join(" "));
  }
}
if (neg) txt = "menos " + txt;
return [
  ["En letras", txt, "texto"],
  ["En mayúsculas (para cheques)", txt.toUpperCase(), "texto"],
  ["Con la primera letra en mayúscula", txt[0].toUpperCase() + txt.slice(1), "texto"],
];
""",
        "explicacion": """
<h2>Reglas para escribir los números en letra</h2>
<ul>
<li>Del 0 al 30 se escriben en una sola palabra: dieciséis, veintidós, veintiséis.</li>
<li>Desde el 31 se usan tres palabras con «y»: treinta y uno, cuarenta y cinco. La «y» solo va entre decenas y unidades: ciento tres, no «ciento y tres».</li>
<li>100 es <strong>cien</strong>, pero 101 es <strong>ciento uno</strong>.</li>
<li>Delante de un nombre masculino, «uno» pasa a <strong>un</strong>: un euro, veintiún euros, ciento un euros, treinta y un mil.</li>
<li>Los millones llevan «de» cuando el número es exacto: un millón <strong>de</strong> euros, pero un millón doscientos mil euros.</li>
<li>«Mil» no se pone en plural ni lleva «un» delante: mil euros, dos mil euros.</li>
</ul>
<h2>Ejemplos</h2>
<p>1.234,56 € se escribe <strong>mil doscientos treinta y cuatro euros con cincuenta y seis céntimos</strong>. 21 € son veintiún euros, y 2.500.000 €, dos millones quinientos mil euros.</p>
<p>Como número sin unidades, 3,05 se lee «tres con cero cinco». Seguimos las normas de la Real Academia Española y la Ortografía de 2010.</p>
""",
        "faq": [
            ("¿Se escribe veintiún euros o veintiuno euros?", "Veintiún euros: delante de un sustantivo masculino, «uno» y sus compuestos pierden la -o (un, veintiún, treinta y un)."),
            ("¿Cómo se escriben los céntimos en un cheque?", "Lo habitual es «con» y los céntimos en letra («… euros con cincuenta céntimos») o en fracción («… euros con 50/100»). Usa mayúsculas y no dejes huecos para que no se pueda añadir nada."),
            ("¿Dieciséis lleva tilde?", "Sí. También veintidós, veintitrés y veintiséis, porque son palabras agudas acabadas en -s."),
        ],
        "relacionadas": ["numeros-romanos", "redondear-numeros", "calculadora-basica", "notacion-cientifica"],
    },
{
        "slug": "probabilidad-loteria",
        "titulo": "Probabilidad de ganar la lotería: Primitiva, Bonoloto, Euromillones",
        "titulo_seo": "Probabilidad de ganar la Primitiva, la Bonoloto, el Euromillones o el Gordo",
        "categoria": "matematicas",
        "descripcion": "Calcula la probabilidad de acertar el primer premio de la Primitiva, Bonoloto, Euromillones, El Gordo o la Lotería de Navidad según tus apuestas y sorteos.",
        "palabras": ["probabilidad ganar loteria", "probabilidad primitiva", "probabilidad euromillones", "probabilidad bonoloto", "probabilidad gordo navidad", "cuantas combinaciones primitiva", "posibilidades de ganar la loteria"],
        "intro": "Elige el juego, cuántas apuestas haces en cada sorteo y en cuántos sorteos juegas al año. Te decimos tus posibilidades de llevarte el primer premio.",
        "campos": [
            {"id": "juego", "etiqueta": "Juego", "tipo": "opciones", "valor": "primitiva", "opciones": [
                ("primitiva", "La Primitiva o Bonoloto (6 de 49)"),
                ("primitivare", "Primitiva con reintegro: categoría especial (6 + reintegro)"),
                ("euro", "Euromillones (5 de 50 + 2 estrellas de 12)"),
                ("gordo", "El Gordo de la Primitiva (5 de 54 + clave)"),
                ("nacional", "Lotería Nacional o de Navidad (un décimo, 100.000 números)")]},
            {"id": "ap", "etiqueta": "Apuestas (o décimos de números distintos) por sorteo", "valor": 1, "min": 1, "paso": 1},
            {"id": "sorteos", "etiqueta": "Sorteos en los que juegas al año", "valor": 52, "min": 1, "paso": 1},
            {"id": "precio", "etiqueta": "Precio de cada apuesta o décimo", "valor": 1, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var C = function (n, k) { var r = 1; for (var i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; };
var tot = { primitiva: C(49, 6), primitivare: C(49, 6) * 10, euro: C(50, 5) * C(12, 2), gordo: C(54, 5) * 10, nacional: 100000 }[v.juego];
var a = Math.floor(Number(v.ap)), s = Math.floor(Number(v.sorteos)), pr = Number(v.precio) || 0;
if (!(a >= 1 && s >= 1)) return "Pon al menos 1 apuesta y 1 sorteo.";
if (a > tot) return "No puedes hacer más apuestas distintas que combinaciones posibles (" + Math.round(tot) + ").";
var p = a / tot;
var pAnio = 1 - Math.pow(1 - p, s);
var anios = 1 / pAnio;
return [
  ["Combinaciones posibles", tot, "int"],
  ["Probabilidad en un sorteo: 1 entre", tot / a, "int"],
  ["Probabilidad en un año: 1 entre", Math.round(1 / pAnio), "int"],
  ["Años que tardarías de media en ganarlo", anios, "num"],
  ["Gasto al año", a * s * pr, "eur"],
  ["Gasto medio hasta que te toque", a * pr * tot / a, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La probabilidad de acertar con una apuesta es 1 entre el número de combinaciones posibles. Las combinaciones se cuentan con el número combinatorio: de cuántas formas se pueden elegir k números de n sin importar el orden.</p>
<code class="formula">C(n, k) = n! ÷ (k! × (n − k)!)</code>
<ul>
<li><strong>Primitiva y Bonoloto:</strong> C(49, 6) = 13.983.816 combinaciones. Si además quieres acertar el reintegro (de 0 a 9), son 10 veces más.</li>
<li><strong>Euromillones:</strong> C(50, 5) × C(12, 2) = 2.118.760 × 66 = 139.838.160.</li>
<li><strong>El Gordo de la Primitiva:</strong> C(54, 5) × 10 = 31.625.100.</li>
<li><strong>Lotería de Navidad:</strong> hay 100.000 números, así que un décimo tiene 1 posibilidad entre 100.000 de llevarse el Gordo.</li>
</ul>
<p>Con varias apuestas distintas la probabilidad se multiplica por su número. Para un año entero usamos la probabilidad de no ganar en ningún sorteo: 1 − (1 − p)<sup>sorteos</sup>.</p>
<h2>Ejemplo</h2>
<p>Una apuesta de Primitiva cada semana (52 sorteos) da una probabilidad de 1 entre unos 268.920 al año: de media tardarías casi 269.000 años en acertar los seis números.</p>
""",
        "faq": [
            ("¿Qué es más fácil, la Primitiva o el Euromillones?", "La Primitiva: 1 entre 13.983.816 frente a 1 entre 139.838.160 del Euromillones, que es 10 veces más difícil (aunque sus botes suelen ser mayores)."),
            ("¿Jugar siempre el mismo número aumenta las posibilidades?", "No. Cada sorteo es independiente: todas las combinaciones tienen la misma probabilidad, salgan o no en sorteos anteriores."),
            ("¿Es más fácil que toque el Gordo de Navidad?", "Sí: 1 entre 100.000 por décimo, mucho más fácil que la Primitiva. Además, alrededor del 15 % de los números tienen algún premio, aunque la mayoría solo recupera el dinero."),
        ],
        "relacionadas": ["probabilidad", "combinaciones-permutaciones", "premio-loteria-navidad-neto", "numero-aleatorio-sorteo"],
    },
{
        "slug": "porcentaje-de-faltas-asistencia",
        "titulo": "Porcentaje de faltas de asistencia: cuántas me quedan",
        "titulo_seo": "Porcentaje de faltas de asistencia y cuántas faltas puedo tener todavía",
        "categoria": "matematicas",
        "descripcion": "Calcula tu porcentaje de faltas de asistencia en clase, en la FP o en un curso, y cuántas horas puedes faltar todavía sin pasar del límite.",
        "palabras": ["porcentaje de faltas", "calcular faltas de asistencia", "cuantas faltas puedo tener", "porcentaje faltas fp", "perdida evaluacion continua faltas", "faltas asistencia 15 por ciento", "horas que puedo faltar"],
        "intro": "Escribe las horas (o sesiones) totales de la asignatura o del curso, las que ya has faltado y el porcentaje máximo que permite tu centro.",
        "campos": [
            {"id": "total", "etiqueta": "Horas o sesiones totales del curso o la asignatura", "valor": 160, "min": 0, "paso": "any"},
            {"id": "faltas", "etiqueta": "Horas o sesiones que has faltado", "valor": 12, "min": 0, "paso": "any"},
            {"id": "lim", "etiqueta": "Porcentaje máximo de faltas permitido", "valor": 15, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "hechas", "etiqueta": "Horas o sesiones que ya se han dado hasta hoy (opcional)", "valor": 0, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var t = Number(v.total), f = Number(v.faltas), l = Number(v.lim) / 100, h = Number(v.hechas) || 0;
if (!(t > 0)) return "Escribe las horas totales del curso.";
if (!(f >= 0)) return "Las faltas no pueden ser negativas.";
if (f > t) return "No puedes haber faltado más horas de las que tiene el curso.";
if (!(l >= 0 && l <= 1)) return "El porcentaje máximo tiene que estar entre 0 y 100.";
var max = t * l;
var quedan = max - f;
var r = [
  ["Porcentaje de faltas sobre el total", f / t * 100, "pct"],
  ["Faltas máximas permitidas", max, "num"],
  [quedan >= 0 ? "Puedes faltar todavía" : "Te has pasado del límite en", Math.abs(quedan), "num"],
  ["Situación", quedan < 0 ? "Has superado el límite: consulta con tu centro" : quedan < max * 0.25 ? "Cuidado: estás cerca del límite" : "Vas bien", "texto"],
];
if (h > 0 && h <= t) r.push(["Porcentaje de faltas en lo que llevas de curso", f / h * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Porcentaje de faltas = horas faltadas ÷ horas totales × 100</code>
<code class="formula">Faltas que te quedan = horas totales × límite − horas faltadas</code>
<p>El límite lo fija cada centro o comunidad autónoma en sus normas: en muchos ciclos de FP se pierde la evaluación continua al pasar del 15 % o el 20 % de faltas, y en bachillerato o en la universidad depende del reglamento de cada centro. Mira el tuyo para saber qué límite poner y si cuentan las faltas justificadas.</p>
<h2>Ejemplo</h2>
<p>Una asignatura de 160 horas con un límite del 15 % permite faltar 24 horas. Si llevas 12 faltas, tu porcentaje es del 7,5 % y puedes faltar <strong>12 horas más</strong>.</p>
<p>Si rellenas las horas que ya se han dado, también te decimos qué porcentaje llevas en lo que va de curso: es útil para ver si vas a un ritmo que te llevaría a pasarte.</p>
""",
        "faq": [
            ("¿Las faltas justificadas cuentan?", "Depende del centro. En muchos reglamentos las justificadas no cuentan para perder la evaluación continua, pero en otros sí cuentan todas. Consulta las normas de tu centro."),
            ("¿Qué pasa si paso del límite de faltas?", "Normalmente pierdes el derecho a la evaluación continua y tienes que presentarte a un examen final o extraordinario de toda la materia. No suele suponer la expulsión."),
            ("¿Cuento en horas o en sesiones?", "Como lo cuente tu centro. Si una clase dura 2 horas y faltas a ella, son 2 horas de falta; si cuentan por sesiones, es 1 falta."),
        ],
        "relacionadas": ["porcentaje", "porcentaje-de-un-total", "nota-examen-final", "planificador-de-estudio"],
    },
{
        "slug": "multiplicar-matrices",
        "titulo": "Calculadora de matrices: multiplicar, sumar y restar",
        "titulo_seo": "Multiplicar matrices online: producto, suma y resta de matrices",
        "categoria": "matematicas",
        "descripcion": "Multiplica, suma o resta dos matrices de cualquier tamaño y ve el resultado fila a fila, con la operación de cada elemento.",
        "palabras": ["multiplicar matrices", "producto de matrices", "suma de matrices", "resta de matrices", "calculadora de matrices", "matriz 3x3 por 3x3", "multiplicacion de matrices paso a paso"],
        "intro": "Escribe las dos matrices fila a fila: los números de cada fila separados por espacios y las filas separadas por punto y coma. Elige la operación.",
        "campos": [
            {"id": "a", "etiqueta": "Matriz A (filas separadas por ;)", "tipo": "texto", "valor": "1 2; 3 4", "ejemplo": "Por ejemplo: 1 2 3; 4 5 6"},
            {"id": "b", "etiqueta": "Matriz B (filas separadas por ;)", "tipo": "texto", "valor": "5 6; 7 8", "ejemplo": "Por ejemplo: 7 8; 9 10; 11 12"},
            {"id": "op", "etiqueta": "Operación", "tipo": "opciones", "valor": "mul", "opciones": [("mul", "A × B (producto)"), ("sum", "A + B (suma)"), ("res", "A − B (resta)")]},
        ],
        "calculo": r"""
var leer = function (s) {
  var f = String(s).split(";").map(function (x) { return x.trim(); }).filter(function (x) { return x !== ""; })
    .map(function (x) { return x.split(/[\s,]+/).filter(function (y) { return y !== ""; }).map(function (y) { return parseFloat(y); }); });
  if (!f.length || f.some(function (r) { return r.length !== f[0].length || r.some(function (y) { return !isFinite(y); }); })) return null;
  return f;
};
var A = leer(v.a), B = leer(v.b);
if (!A || !B) return "Escribe las matrices con todas las filas del mismo tamaño, por ejemplo: 1 2; 3 4.";
var fa = A.length, ca = A[0].length, fb = B.length, cb = B[0].length, C = [], det = "";
if (fa > 10 || ca > 10 || fb > 10 || cb > 10) return "Usa matrices de 10x10 como máximo.";
var f = function (x) { var y = Math.abs(x) < 1e-12 ? 0 : x; return y.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
if (v.op === "mul") {
  if (ca !== fb) return "Para multiplicar A × B, las columnas de A (" + ca + ") tienen que ser tantas como las filas de B (" + fb + ").";
  for (var i = 0; i < fa; i++) { C.push([]); for (var j = 0; j < cb; j++) { var s = 0; for (var k = 0; k < ca; k++) s += A[i][k] * B[k][j]; C[i].push(s); } }
  det = A[0].map(function (x, k) { return f(x) + "·" + f(B[k][0]); }).join(" + ") + " = " + f(C[0][0]);
} else {
  if (fa !== fb || ca !== cb) return "Para sumar o restar, las dos matrices tienen que tener el mismo tamaño.";
  var sg = v.op === "sum" ? 1 : -1;
  C = A.map(function (r, i) { return r.map(function (x, j) { return x + sg * B[i][j]; }); });
  det = f(A[0][0]) + (sg > 0 ? " + " : " − ") + f(B[0][0]) + " = " + f(C[0][0]);
}
var res = [["Tamaño del resultado", C.length + " × " + C[0].length, "texto"]];
C.forEach(function (r, i) { res.push(["Fila " + (i + 1), r.map(f).join("   "), "texto"]); });
res.push(["Cómo sale el primer elemento", det, "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se multiplican dos matrices</h2>
<p>Solo se pueden multiplicar si las columnas de A son tantas como las filas de B. El resultado tiene las filas de A y las columnas de B. Cada elemento es la suma de los productos de una fila de A por una columna de B:</p>
<code class="formula">C<sub>ij</sub> = A<sub>i1</sub>·B<sub>1j</sub> + A<sub>i2</sub>·B<sub>2j</sub> + … + A<sub>in</sub>·B<sub>nj</sub></code>
<h2>Ejemplo</h2>
<p>Con A = [1 2; 3 4] y B = [5 6; 7 8], el primer elemento es 1·5 + 2·7 = 19. El resultado completo es [19 22; 43 50].</p>
<h2>Suma y resta</h2>
<p>Para sumar o restar, las dos matrices tienen que tener el mismo tamaño, y se opera elemento a elemento: C<sub>ij</sub> = A<sub>ij</sub> ± B<sub>ij</sub>. A diferencia del producto, la suma es conmutativa: A + B = B + A, pero en general A × B no es igual que B × A.</p>
""",
        "faq": [
            ("¿Por qué A × B no es igual que B × A?", "Porque el producto combina filas de la primera con columnas de la segunda; al cambiar el orden se combinan otras filas y columnas. A veces ni siquiera se puede hacer en el otro orden."),
            ("¿Puedo escribir decimales?", "Sí, con punto: 1.5 2.25; 3 4. La coma también sirve para separar números dentro de una fila."),
            ("¿Cómo calculo el determinante o la inversa?", "Con la calculadora de determinante e inversa de una matriz 2x2 o 3x3."),
        ],
        "relacionadas": ["determinante-matriz", "sistema-ecuaciones-2x2", "producto-escalar-vectores", "calculadora-basica"],
    },
    {
        "slug": "regresion-lineal",
        "titulo": "Calculadora de regresión lineal",
        "titulo_seo": "Calculadora de regresión lineal simple: recta de mínimos cuadrados, r y R²",
        "categoria": "matematicas",
        "descripcion": "Calcula la recta de regresión lineal por mínimos cuadrados de dos listas de datos, con la pendiente, la ordenada, la correlación r, R² y una predicción.",
        "palabras": ["regresion lineal", "recta de regresion", "minimos cuadrados", "coeficiente de correlacion", "r cuadrado", "pendiente y ordenada en el origen", "ajuste lineal"],
        "intro": "Escribe los valores de X y los de Y en el mismo orden, separados por espacios o punto y coma. Te damos la recta que mejor se ajusta y lo bien que se ajusta.",
        "campos": [
            {"id": "xs", "etiqueta": "Valores de X", "tipo": "texto", "valor": "1 2 3 4 5", "ejemplo": "Por ejemplo: 1 2 3 4 5"},
            {"id": "ys", "etiqueta": "Valores de Y", "tipo": "texto", "valor": "2 4 5 4 5", "ejemplo": "Por ejemplo: 2 4 5 4 5"},
            {"id": "x0", "etiqueta": "X para la que quieres predecir Y", "valor": 6, "paso": 0.1},
        ],
        "calculo": r"""
function leer(s) {
  var tr = String(s || "").trim().split(/[\s;]+/), out = [];
  for (var i = 0; i < tr.length; i++) {
    var t = tr[i];
    if (t === "") continue;
    var n = Number(t.replace(",", "."));
    if (!isFinite(n)) return "No entiendo «" + t + "». Escribe solo números separados por espacios o punto y coma.";
    out.push(n);
  }
  return out;
}
var x = leer(v.xs), y = leer(v.ys);
if (typeof x === "string") return x;
if (typeof y === "string") return y;
if (x.length !== y.length) return "Hay " + x.length + " valores de X y " + y.length + " de Y: tienen que ser los mismos.";
var n = x.length;
if (n < 2) return "Escribe al menos dos pares de datos.";
var mx = 0, my = 0;
for (var i = 0; i < n; i++) { mx += x[i] / n; my += y[i] / n; }
var sxy = 0, sxx = 0, syy = 0;
for (var j = 0; j < n; j++) { sxy += (x[j] - mx) * (y[j] - my); sxx += (x[j] - mx) * (x[j] - mx); syy += (y[j] - my) * (y[j] - my); }
if (sxx === 0) return "Todos los valores de X son iguales: no se puede ajustar una recta.";
var b = sxy / sxx, a = my - b * mx;
var f = function (z) { return (Math.round(z * 10000) / 10000).toString().replace(".", ","); };
var r = [
  ["Recta de regresión", "y = " + f(a) + (b < 0 ? " − " : " + ") + f(Math.abs(b)) + "·x", "texto"],
  ["Pendiente (b)", b, "num"],
  ["Ordenada en el origen (a)", a, "num"],
];
if (syy > 0) {
  var rr = sxy / Math.sqrt(sxx * syy);
  r.push(["Coeficiente de correlación (r)", rr, "num"]);
  r.push(["Coeficiente de determinación (R²)", rr * rr, "num"]);
}
r.push(["Predicción de Y para X = " + String(v.x0).replace(".", ","), a + b * v.x0, "num"]);
r.push(["Número de pares", n, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">pendiente b = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)²</code>
<code class="formula">ordenada a = ȳ − b · x̄</code>
<code class="formula">r = Σ(x − x̄)(y − ȳ) / √(Σ(x − x̄)² · Σ(y − ȳ)²)</code>
<h2>Ejemplo</h2>
<p>Con X = 1, 2, 3, 4, 5 e Y = 2, 4, 5, 4, 5, las medias son 3 y 4. Σ(x − x̄)(y − ȳ) = 6 y Σ(x − x̄)² = 10, así que la pendiente es 0,6 y la ordenada 4 − 0,6 · 3 = 2,2. La recta es <strong>y = 2,2 + 0,6·x</strong>, con r = 0,775 y R² = 0,6. Para x = 6 predice y = 5,8.</p>
<h2>Cómo interpretarlo</h2>
<p>La pendiente dice cuánto cambia Y, de media, cuando X sube una unidad. R² indica qué parte de la variación de Y explica la recta: 0,6 significa el 60 %. Un r cercano a 1 o a −1 indica una relación lineal fuerte; cercano a 0, débil. Una buena correlación no demuestra que X cause Y, y las predicciones lejos de los datos son poco fiables.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre r y R²?", "r va de −1 a 1 y dice si la relación es creciente o decreciente y lo fuerte que es. R² es r al cuadrado, va de 0 a 1 y se lee como el porcentaje de la variación de Y que explica la recta."),
            ("¿Cuántos datos necesito?", "Con dos puntos siempre sale una recta perfecta, así que no dice nada. Para sacar conclusiones conviene tener bastantes más, al menos diez o veinte pares."),
            ("¿Por qué se llama de mínimos cuadrados?", "Porque es la recta que hace más pequeña la suma de los cuadrados de las distancias verticales entre cada punto y la recta."),
        ],
        "relacionadas": ["ecuacion-de-la-recta", "desviacion-tipica", "interpolacion-lineal", "media-mediana-moda"],
    },
    {
        "slug": "factorial",
        "titulo": "Calculadora de factorial",
        "titulo_seo": "Calculadora de factorial (n!) y doble factorial (n!!) con todas las cifras",
        "categoria": "matematicas",
        "descripcion": "Calcula el factorial n! y el doble factorial n!! de un número entero con todas sus cifras, el número de dígitos y los ceros en que termina.",
        "palabras": ["factorial", "factorial de un numero", "n factorial", "doble factorial", "calcular factorial", "100 factorial", "cifras del factorial"],
        "intro": "Escribe un número entero entre 0 y 1000. Te damos su factorial exacto, su doble factorial y cuántas cifras tiene.",
        "campos": [
            {"id": "n", "etiqueta": "Número entero (n)", "valor": 10, "min": 0, "max": 1000, "paso": 1},
        ],
        "calculo": r"""
var n = Number(v.n);
if (!isFinite(n) || n < 0 || Math.floor(n) !== n) return "Escribe un número entero igual o mayor que 0.";
if (n > 1000) return "Para no colgar el navegador, el máximo es 1000.";
var f = BigInt(1), d = BigInt(1);
for (var i = 2; i <= n; i++) f *= BigInt(i);
for (var j = n; j > 1; j -= 2) d *= BigInt(j);
var corto = function (s) {
  if (s.length <= 40) return s.replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  return s[0] + "," + s.slice(1, 6) + " × 10^" + (s.length - 1);
};
var fs = f.toString(), ds = d.toString();
var ceros = 0;
for (var p = 5; p <= n; p *= 5) ceros += Math.floor(n / p);
var r = [
  [n + "!", corto(fs), "texto"],
  ["Número de cifras de " + n + "!", fs.length, "int"],
  ["Ceros al final de " + n + "!", ceros, "int"],
  [n + "!! (doble factorial)", corto(ds), "texto"],
];
if (fs.length > 40) r.push(["Todas las cifras de " + n + "!", fs, "texto"]);
return r;
""",
        "explicacion": """
<h2>Qué es el factorial</h2>
<code class="formula">n! = n × (n − 1) × (n − 2) × … × 2 × 1</code>
<p>Por convenio, 0! = 1. El factorial cuenta de cuántas formas distintas se pueden ordenar n objetos: 3 libros se pueden colocar en una estantería de 3! = 6 maneras.</p>
<h2>Doble factorial</h2>
<code class="formula">n!! = n × (n − 2) × (n − 4) × …</code>
<p>Multiplica solo los números de la misma paridad que n: 9!! = 9 × 7 × 5 × 3 × 1 = 945 y 10!! = 10 × 8 × 6 × 4 × 2 = 3.840. No es lo mismo que (n!)!.</p>
<h2>Ejemplo</h2>
<p>10! = 10 × 9 × 8 × 7 × 6 × 5 × 4 × 3 × 2 × 1 = <strong>3.628.800</strong>, que tiene 7 cifras y acaba en 2 ceros.</p>
<h2>Cuántos ceros tiene al final</h2>
<p>Cada cero final sale de multiplicar un 2 por un 5, y siempre sobran doses. Por eso basta con contar los cincos: ⌊n/5⌋ + ⌊n/25⌋ + ⌊n/125⌋ + … Por ejemplo, 100! termina en 20 + 4 = 24 ceros.</p>
<p>Los números grandes se muestran en notación científica, pero debajo tienes todas las cifras exactas: la calculadora trabaja con enteros de precisión ilimitada.</p>
""",
        "faq": [
            ("¿Por qué 0! es igual a 1?", "Porque hay exactamente una forma de ordenar cero objetos (no hacer nada), y porque así siguen funcionando fórmulas como n! = n × (n − 1)! para n = 1 o la de las combinaciones."),
            ("¿Existe el factorial de un número negativo o decimal?", "El factorial clásico solo está definido para enteros no negativos. Para decimales se usa la función gamma, Γ(n + 1) = n!, que esta calculadora no incluye."),
            ("¿Para qué sirve el factorial?", "Para contar ordenaciones, combinaciones y permutaciones, en probabilidad (por ejemplo, la distribución binomial) y en series como la del número e."),
        ],
        "relacionadas": ["combinaciones-permutaciones", "probabilidad", "potencias", "notacion-cientifica"],
    },
    {
        "slug": "ecuacion-tercer-grado",
        "titulo": "Calculadora de ecuaciones de tercer grado",
        "titulo_seo": "Resolver ecuaciones de tercer grado (cúbicas) online con raíces reales y complejas",
        "categoria": "matematicas",
        "descripcion": "Resuelve ecuaciones cúbicas ax³ + bx² + cx + d = 0 y te da sus tres raíces, reales o complejas, con el discriminante y el método de Cardano.",
        "palabras": ["ecuacion de tercer grado", "ecuacion cubica", "resolver ecuacion cubica", "formula de cardano", "raices de un polinomio de grado 3", "ecuaciones de grado 3"],
        "intro": "Escribe los coeficientes de la ecuación ax³ + bx² + cx + d = 0. Si falta un término, pon 0. Te damos las tres soluciones.",
        "campos": [
            {"id": "a", "etiqueta": "Coeficiente de x³ (a)", "valor": 1, "paso": "any"},
            {"id": "b", "etiqueta": "Coeficiente de x² (b)", "valor": -6, "paso": "any"},
            {"id": "c", "etiqueta": "Coeficiente de x (c)", "valor": 11, "paso": "any"},
            {"id": "d", "etiqueta": "Término independiente (d)", "valor": -6, "paso": "any"},
        ],
        "calculo": r"""
var a = Number(v.a), b = Number(v.b), c = Number(v.c), d = Number(v.d);
if (a === 0) return "Si a es 0 no es una ecuación de tercer grado: usa la calculadora de ecuaciones de segundo grado.";
var f = function (z) { if (Math.abs(z) < 1e-10) z = 0; return (Math.round(z * 1e6) / 1e6).toString().replace(".", ","); };
var s = b / (3 * a);
var p = (3 * a * c - b * b) / (3 * a * a);
var q = (2 * b * b * b - 9 * a * b * c + 27 * a * a * d) / (27 * a * a * a);
var D = q * q / 4 + p * p * p / 27;
var esc = Math.max(1, Math.abs(p * p * p / 27), q * q / 4);
var raices = [], tipo;
if (Math.abs(D) <= 1e-12 * esc) {
  if (Math.abs(p) < 1e-12 * Math.max(1, Math.abs(s))) { raices = [-s, -s, -s]; tipo = "Una raíz real triple"; }
  else { var u = Math.cbrt(-q / 2); raices = [2 * u - s, -u - s, -u - s]; tipo = "Tres raíces reales, una de ellas doble"; }
  raices.sort(function (x, y) { return x - y; });
  var r0 = [["Tipo de soluciones", tipo, "texto"]];
  for (var k0 = 0; k0 < 3; k0++) r0.push(["x" + (k0 + 1), f(raices[k0]), "texto"]);
  r0.push(["Discriminante (q²/4 + p³/27)", 0, "num"]);
  return r0;
}
if (D > 0) {
  var sq = Math.sqrt(D), u1 = Math.cbrt(-q / 2 + sq), v1 = Math.cbrt(-q / 2 - sq);
  var re = -(u1 + v1) / 2 - s, im = Math.sqrt(3) / 2 * Math.abs(u1 - v1);
  return [
    ["Tipo de soluciones", "Una raíz real y dos complejas conjugadas", "texto"],
    ["x1 (real)", f(u1 + v1 - s), "texto"],
    ["x2", f(re) + " + " + f(im) + "i", "texto"],
    ["x3", f(re) + " − " + f(im) + "i", "texto"],
    ["Discriminante (q²/4 + p³/27)", D, "num"],
  ];
}
var m = 2 * Math.sqrt(-p / 3);
var arg = Math.max(-1, Math.min(1, 3 * q / (2 * p) * Math.sqrt(-3 / p)));
var th = Math.acos(arg) / 3;
for (var k = 0; k < 3; k++) raices.push(m * Math.cos(th - 2 * Math.PI * k / 3) - s);
raices.sort(function (x, y) { return x - y; });
var r = [["Tipo de soluciones", "Tres raíces reales distintas", "texto"]];
for (var j = 0; j < 3; j++) r.push(["x" + (j + 1), f(raices[j]), "texto"]);
r.push(["Discriminante (q²/4 + p³/27)", D, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se resuelve</h2>
<p>Primero se elimina el término en x² con el cambio x = t − b/(3a), y queda la ecuación reducida t³ + p·t + q = 0, con:</p>
<code class="formula">p = (3ac − b²) / (3a²)    q = (2b³ − 9abc + 27a²d) / (27a³)</code>
<p>El discriminante Δ = q²/4 + p³/27 decide el tipo de soluciones:</p>
<ul>
<li><strong>Δ &gt; 0:</strong> una raíz real y dos complejas conjugadas. Se usa la fórmula de Cardano: t = ∛(−q/2 + √Δ) + ∛(−q/2 − √Δ).</li>
<li><strong>Δ = 0:</strong> todas las raíces son reales y al menos dos coinciden.</li>
<li><strong>Δ &lt; 0:</strong> tres raíces reales distintas. Se calculan con la fórmula trigonométrica t = 2√(−p/3) · cos(θ − 2πk/3), para k = 0, 1, 2.</li>
</ul>
<h2>Ejemplo</h2>
<p>En x³ − 6x² + 11x − 6 = 0 sale p = −1 y q = 0, así que Δ = −1/27 &lt; 0: tres raíces reales, que son <strong>1, 2 y 3</strong>. Puedes comprobarlo: (x − 1)(x − 2)(x − 3) = x³ − 6x² + 11x − 6.</p>
<p>Los resultados se redondean a 6 decimales. Si una raíz es entera, puedes usarla para factorizar el polinomio con la regla de Ruffini.</p>
""",
        "faq": [
            ("¿Una ecuación de tercer grado siempre tiene solución real?", "Sí. Un polinomio de grado impar siempre corta el eje X al menos una vez, así que tiene al menos una raíz real. Las otras dos pueden ser reales o complejas conjugadas."),
            ("¿Qué pongo si falta un término?", "Un 0 en su coeficiente. Por ejemplo, para x³ − 8 = 0 escribe a = 1, b = 0, c = 0 y d = −8."),
            ("¿Qué significa la i de las soluciones complejas?", "Es la unidad imaginaria, el número que cumple i² = −1. Esas raíces no cortan el eje X en la gráfica."),
        ],
        "relacionadas": ["ecuacion-segundo-grado", "ecuacion-primer-grado", "vertice-parabola", "raiz-cuadrada"],
    },
    {
        "slug": "media-armonica",
        "titulo": "Calculadora de media armónica",
        "titulo_seo": "Calcular la media armónica online, con la media aritmética y la geométrica",
        "categoria": "matematicas",
        "descripcion": "Calcula la media armónica de una lista de números positivos y compárala con la media aritmética y la geométrica. Ideal para velocidades medias.",
        "palabras": ["media armonica", "calcular media armonica", "formula media armonica", "media armonica velocidades", "media aritmetica geometrica y armonica"],
        "intro": "Escribe los números separados por espacios o punto y coma. Todos tienen que ser mayores que cero.",
        "campos": [
            {"id": "lista", "etiqueta": "Números", "tipo": "texto", "valor": "60 40", "ejemplo": "Por ejemplo: 60 40"},
        ],
        "calculo": r"""
var tr = String(v.lista || "").trim().split(/[\s;]+/), x = [];
for (var i = 0; i < tr.length; i++) {
  if (tr[i] === "") continue;
  var n = Number(tr[i].replace(",", "."));
  if (!isFinite(n)) return "No entiendo «" + tr[i] + "». Escribe solo números separados por espacios o punto y coma.";
  if (n <= 0) return "La media armónica solo tiene sentido con números mayores que cero.";
  x.push(n);
}
if (x.length < 1) return "Escribe al menos un número.";
var inv = 0, sum = 0, logs = 0;
for (var j = 0; j < x.length; j++) { inv += 1 / x[j]; sum += x[j]; logs += Math.log(x[j]); }
return [
  ["Media armónica", x.length / inv, "num"],
  ["Media aritmética", sum / x.length, "num"],
  ["Media geométrica", Math.exp(logs / x.length), "num"],
  ["Cantidad de números", x.length, "int"],
];
""",
        "explicacion": """
<h2>Fórmula</h2>
<code class="formula">H = n / (1/x₁ + 1/x₂ + … + 1/xₙ)</code>
<p>Es el número de datos dividido entre la suma de sus inversos. Dicho de otra forma, es la inversa de la media de los inversos.</p>
<h2>Ejemplo: la velocidad media</h2>
<p>Vas a un sitio a 60 km/h y vuelves por el mismo camino a 40 km/h. La velocidad media no es 50 km/h, sino la media armónica: 2 / (1/60 + 1/40) = <strong>48 km/h</strong>. Como vas más despacio a la vuelta, pasas más tiempo a 40 km/h y eso pesa más.</p>
<h2>Cuándo usar cada media</h2>
<ul>
<li><strong>Aritmética:</strong> para sumar y repartir cantidades (notas, gastos).</li>
<li><strong>Geométrica:</strong> para crecimientos y porcentajes encadenados.</li>
<li><strong>Armónica:</strong> para medias de ritmos o razones con el mismo numerador, como velocidades en tramos de igual distancia o precios medios al invertir la misma cantidad cada mes.</li>
</ul>
<p>Con números positivos siempre se cumple armónica ≤ geométrica ≤ aritmética, y las tres coinciden solo si todos los números son iguales.</p>
""",
        "faq": [
            ("¿Por qué no puede haber ceros ni negativos?", "Porque habría que dividir entre cero o la suma de inversos podría anularse, y la media dejaría de tener sentido."),
            ("¿Y si los tramos tienen distinta distancia?", "Entonces la velocidad media es la distancia total entre el tiempo total, que equivale a una media armónica ponderada por las distancias."),
            ("¿Dónde más se usa?", "En finanzas (precio medio de compra invirtiendo siempre la misma cantidad), en física (resistencias en paralelo) y en estadística, como en la medida F1 de los modelos de clasificación."),
        ],
        "relacionadas": ["media-geometrica", "media-mediana-moda", "media-ponderada", "velocidad-media"],
    },
    {
        "slug": "distribucion-normal",
        "titulo": "Calculadora de distribución normal",
        "titulo_seo": "Calculadora de distribución normal: probabilidad entre dos valores, mayor o menor",
        "categoria": "matematicas",
        "descripcion": "Calcula la probabilidad de que una variable con distribución normal caiga entre dos valores, por debajo o por encima, a partir de la media y la desviación.",
        "palabras": ["distribucion normal", "calculadora distribucion normal", "campana de gauss", "probabilidad normal", "tabla normal", "probabilidad entre dos valores"],
        "intro": "Escribe la media y la desviación típica de la distribución y los dos valores del intervalo. Te damos la probabilidad de cada zona.",
        "campos": [
            {"id": "mu", "etiqueta": "Media (μ)", "valor": 100, "paso": "any"},
            {"id": "sd", "etiqueta": "Desviación típica (σ)", "valor": 15, "min": 0, "paso": "any"},
            {"id": "a", "etiqueta": "Valor inferior (a)", "valor": 85, "paso": "any"},
            {"id": "b", "etiqueta": "Valor superior (b)", "valor": 115, "paso": "any"},
        ],
        "calculo": r"""
var mu = Number(v.mu), sd = Number(v.sd), a = Number(v.a), b = Number(v.b);
if (!(sd > 0)) return "La desviación típica tiene que ser mayor que cero.";
if (a > b) { var t = a; a = b; b = t; }
function erf(x) {
  var s = x < 0 ? -1 : 1; x = Math.abs(x);
  var t = 1 / (1 + 0.3275911 * x);
  var y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
  return s * y;
}
var phi = function (z) { return 0.5 * (1 + erf(z / Math.SQRT2)); };
var za = (a - mu) / sd, zb = (b - mu) / sd;
var pa = phi(za), pb = phi(zb);
var f4 = function (p) { return (Math.round(p * 10000) / 10000).toFixed(4).replace(".", ","); };
return [
  ["Probabilidad entre a y b", (pb - pa) * 100, "pct"],
  ["Probabilidad por debajo de a", pa * 100, "pct"],
  ["Probabilidad por encima de b", (1 - pb) * 100, "pct"],
  ["P(a ≤ X ≤ b) en tanto por uno", f4(pb - pa), "texto"],
  ["Puntuación z de a", za, "num"],
  ["Puntuación z de b", zb, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada valor se tipifica, es decir, se convierte en su puntuación z, y luego se mira el área bajo la campana de Gauss estándar:</p>
<code class="formula">z = (x − μ) / σ</code>
<code class="formula">P(a ≤ X ≤ b) = Φ(z_b) − Φ(z_a)</code>
<p>Φ es la función de distribución de la normal estándar, la que viene en las tablas. Aquí se calcula con una aproximación de la función error con un fallo menor que una diezmilésima de punto porcentual.</p>
<h2>Ejemplo</h2>
<p>El cociente intelectual sigue una normal de media 100 y desviación 15. La probabilidad de estar entre 85 y 115 es Φ(1) − Φ(−1) = 0,8413 − 0,1587 = <strong>68,27 %</strong>. Un 15,87 % queda por debajo de 85 y otro 15,87 % por encima de 115.</p>
<h2>La regla 68-95-99,7</h2>
<p>En cualquier normal, el 68,27 % de los datos queda a menos de una desviación de la media, el 95,45 % a menos de dos y el 99,73 % a menos de tres.</p>
""",
        "faq": [
            ("¿Cómo calculo la probabilidad de ser menor que un valor?", "Mira el resultado «por debajo de a». Si solo te interesa un lado, pon el otro valor muy lejos, por ejemplo b igual a la media más diez desviaciones."),
            ("¿Da igual usar < o ≤?", "Sí. En una distribución continua la probabilidad de un valor exacto es cero, así que P(X < a) y P(X ≤ a) son iguales."),
            ("¿Cómo sé si mis datos siguen una normal?", "Muchas medidas naturales (alturas, errores de medida, notas de exámenes grandes) se parecen a una normal. Para comprobarlo se usan histogramas, gráficos Q-Q o pruebas como la de Shapiro-Wilk."),
        ],
        "relacionadas": ["puntuacion-z", "desviacion-tipica", "percentiles-cuartiles", "probabilidad"],
    },
    {
        "slug": "puntuacion-z",
        "titulo": "Calculadora de puntuación z",
        "titulo_seo": "Calcular la puntuación z (tipificada) y el percentil de un dato",
        "categoria": "matematicas",
        "descripcion": "Calcula la puntuación z de un dato a partir de la media y la desviación típica, y en qué percentil queda dentro de una distribución normal.",
        "palabras": ["puntuacion z", "puntuacion tipica", "valor z", "z score", "tipificar", "calcular percentil con media y desviacion", "estandarizar un dato"],
        "intro": "Escribe el dato, la media y la desviación típica del grupo. Te decimos cuántas desviaciones se aleja de la media y en qué percentil queda.",
        "campos": [
            {"id": "x", "etiqueta": "Dato (x)", "valor": 130, "paso": "any"},
            {"id": "mu", "etiqueta": "Media del grupo (μ)", "valor": 100, "paso": "any"},
            {"id": "sd", "etiqueta": "Desviación típica del grupo (σ)", "valor": 15, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var x = Number(v.x), mu = Number(v.mu), sd = Number(v.sd);
if (!(sd > 0)) return "La desviación típica tiene que ser mayor que cero.";
function erf(t0) {
  var s = t0 < 0 ? -1 : 1, x1 = Math.abs(t0);
  var t = 1 / (1 + 0.3275911 * x1);
  var y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x1 * x1);
  return s * y;
}
var z = (x - mu) / sd;
var p = 0.5 * (1 + erf(z / Math.SQRT2));
var az = Math.abs(z);
var lectura = az < 1 ? "Normal: dentro de una desviación de la media" : az < 2 ? "Algo alejado: entre una y dos desviaciones" : az < 3 ? "Poco habitual: entre dos y tres desviaciones" : "Muy raro: a más de tres desviaciones";
return [
  ["Puntuación z", z, "num"],
  ["Percentil (por debajo del dato)", p * 100, "pct"],
  ["Por encima del dato", (1 - p) * 100, "pct"],
  ["Cómo de alejado está", lectura, "texto"],
];
""",
        "explicacion": """
<h2>Fórmula</h2>
<code class="formula">z = (x − μ) / σ</code>
<p>La puntuación z dice a cuántas desviaciones típicas está un dato de la media. Si es positiva, está por encima; si es negativa, por debajo. Sirve para comparar datos de escalas distintas, como una nota de matemáticas con una de lengua.</p>
<h2>Ejemplo</h2>
<p>Un cociente intelectual de 130, con media 100 y desviación 15, tiene z = (130 − 100) / 15 = <strong>2</strong>. Si la distribución es normal, el percentil es Φ(2) = 97,72 %: supera al 97,72 % de la población y solo un 2,28 % queda por encima.</p>
<h2>Cómo interpretarla</h2>
<ul>
<li>|z| &lt; 1: el 68 % de los datos están aquí, es lo normal.</li>
<li>1 ≤ |z| &lt; 2: algo alejado de la media.</li>
<li>2 ≤ |z| &lt; 3: poco habitual, solo un 4,3 % de los datos.</li>
<li>|z| ≥ 3: muy raro (un 0,27 %); a menudo se considera un valor atípico.</li>
</ul>
<p>El percentil solo es exacto si los datos siguen una distribución normal. La puntuación z, en cambio, se puede calcular siempre.</p>
""",
        "faq": [
            ("¿Uso la desviación de la población o de la muestra?", "La que tengas del grupo con el que comparas. Con muchos datos la diferencia es mínima; con pocos, la de la muestra (dividiendo entre n − 1) es la habitual."),
            ("¿Para qué sirve comparar con z?", "Para saber qué resultado es mejor en pruebas con escalas distintas. Un 7 en un examen con media 5 y desviación 1 (z = 2) es mejor que un 8 en otro con media 7 y desviación 2 (z = 0,5)."),
            ("¿Qué es una puntuación z negativa?", "Que el dato está por debajo de la media. Por ejemplo, z = −1,5 significa una desviación y media por debajo."),
        ],
        "relacionadas": ["distribucion-normal", "desviacion-tipica", "percentiles-cuartiles", "media-mediana-moda"],
    },
    {
        "slug": "distribucion-binomial",
        "titulo": "Calculadora de distribución binomial",
        "titulo_seo": "Calculadora de distribución binomial: probabilidad de k éxitos en n intentos",
        "categoria": "matematicas",
        "descripcion": "Calcula la probabilidad de obtener exactamente k éxitos en n intentos, como máximo k o al menos k, con la distribución binomial. Incluye media y desviación.",
        "palabras": ["distribucion binomial", "calculadora binomial", "probabilidad binomial", "k exitos en n intentos", "probabilidad de acertar", "bernoulli"],
        "intro": "Escribe cuántos intentos hay, la probabilidad de éxito en cada uno y cuántos éxitos te interesan. Los intentos tienen que ser independientes.",
        "campos": [
            {"id": "n", "etiqueta": "Número de intentos (n)", "valor": 10, "min": 1, "paso": 1},
            {"id": "p", "etiqueta": "Probabilidad de éxito en cada intento", "valor": 50, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "k", "etiqueta": "Número de éxitos (k)", "valor": 5, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var n = Number(v.n), p = Number(v.p) / 100, k = Number(v.k);
if (!(n >= 1) || Math.floor(n) !== n) return "El número de intentos tiene que ser un entero mayor que 0.";
if (n > 100000) return "El máximo es 100.000 intentos.";
if (!(p >= 0 && p <= 1)) return "La probabilidad tiene que estar entre 0 y 100 %.";
if (!(k >= 0) || Math.floor(k) !== k || k > n) return "Los éxitos tienen que ser un entero entre 0 y el número de intentos.";
var lf = [0];
for (var i = 1; i <= n; i++) lf.push(lf[i - 1] + Math.log(i));
var pmf = function (j) {
  if (p === 0) return j === 0 ? 1 : 0;
  if (p === 1) return j === n ? 1 : 0;
  return Math.exp(lf[n] - lf[j] - lf[n - j] + j * Math.log(p) + (n - j) * Math.log(1 - p));
};
var exacta = pmf(k), menos = 0, mas = 0;
for (var j = 0; j <= n; j++) { var q = pmf(j); if (j <= k) menos += q; if (j >= k) mas += q; }
menos = Math.min(1, menos); mas = Math.min(1, mas);
var f6 = function (x) { return x === 0 ? "0" : x < 0.0001 ? x.toExponential(4).replace(".", ",") : (Math.round(x * 1e6) / 1e6).toString().replace(".", ","); };
return [
  ["P(X = " + k + "), exactamente " + k + (k === 1 ? " éxito" : " éxitos"), exacta * 100, "pct"],
  ["P(X ≤ " + k + "), como máximo " + k, menos * 100, "pct"],
  ["P(X ≥ " + k + "), al menos " + k, mas * 100, "pct"],
  ["P(X = " + k + ") en tanto por uno", f6(exacta), "texto"],
  ["Media (n · p)", n * p, "num"],
  ["Desviación típica", Math.sqrt(n * p * (1 - p)), "num"],
];
""",
        "explicacion": """
<h2>Fórmula</h2>
<code class="formula">P(X = k) = C(n, k) · p^k · (1 − p)^(n − k)</code>
<p>C(n, k) = n! / (k! (n − k)!) es el número de formas de elegir en qué k intentos llegan los éxitos. Para «como máximo k» se suman las probabilidades de 0, 1, …, k éxitos, y para «al menos k», las de k, k + 1, …, n.</p>
<h2>Ejemplo</h2>
<p>Lanzas una moneda 10 veces. La probabilidad de sacar exactamente 5 caras es C(10, 5) · 0,5^10 = 252 / 1.024 = <strong>24,61 %</strong>. La de sacar como máximo 5 caras es 638 / 1.024 = 62,30 %. La media es 10 · 0,5 = 5 caras, con una desviación de 1,58.</p>
<h2>Cuándo se puede usar</h2>
<ul>
<li>Hay un número fijo de intentos.</li>
<li>Cada intento solo tiene dos resultados: éxito o fracaso.</li>
<li>La probabilidad de éxito es la misma en todos.</li>
<li>Los intentos son independientes: uno no influye en otro.</li>
</ul>
<p>Si sacas sin devolver de un grupo pequeño (cartas de una baraja, por ejemplo), la probabilidad cambia en cada intento y lo correcto es la distribución hipergeométrica.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre «exactamente», «como máximo» y «al menos»?", "Exactamente k es solo ese número de éxitos. Como máximo k incluye de 0 a k. Al menos k incluye de k a n. Por eso las dos últimas siempre suman 100 % más la probabilidad exacta de k."),
            ("¿Cuál es la probabilidad de al menos un éxito?", "Pon k = 1 y mira «al menos». También se calcula como 1 − (1 − p)^n: con 10 intentos al 10 % es 1 − 0,9^10 = 65,13 %."),
            ("¿Cuándo se parece a una normal?", "Cuando n · p y n · (1 − p) son ambos mayores que 5 o 10. Entonces se puede aproximar por una normal de media n · p y desviación √(n · p · (1 − p))."),
        ],
        "relacionadas": ["probabilidad", "combinaciones-permutaciones", "distribucion-normal", "factorial"],
    },
    {
        "slug": "intervalo-confianza-media",
        "titulo": "Calculadora de intervalo de confianza",
        "titulo_seo": "Calcular el intervalo de confianza de una media o una proporción (90, 95 y 99 %)",
        "categoria": "matematicas",
        "descripcion": "Calcula el intervalo de confianza al 90, 95 o 99 % de una media (con la t de Student) o de una proporción, con el margen de error.",
        "palabras": ["intervalo de confianza", "intervalo de confianza para la media", "intervalo de confianza proporcion", "margen de error", "t de student", "nivel de confianza 95"],
        "intro": "Elige si quieres estimar una media o una proporción y escribe los datos de tu muestra. Te damos entre qué valores está, probablemente, el valor real.",
        "campos": [
            {"id": "tipo", "etiqueta": "¿Qué quieres estimar?", "tipo": "opciones", "valor": "media",
             "opciones": [("media", "Una media (por ejemplo, la altura media)"), ("prop", "Una proporción (por ejemplo, el % que votará sí)")]},
            {"id": "m", "etiqueta": "Media de la muestra", "valor": 50, "paso": "any",
             "segun": {"tipo": {"media": "Media de la muestra", "prop": "Casos con la característica (éxitos)"}}},
            {"id": "s", "etiqueta": "Desviación típica de la muestra", "valor": 10, "min": 0, "paso": "any",
             "segun": {"tipo": {"media": "Desviación típica de la muestra", "prop": None}}},
            {"id": "n", "etiqueta": "Tamaño de la muestra (n)", "valor": 25, "min": 2, "paso": 1},
            {"id": "nivel", "etiqueta": "Nivel de confianza", "tipo": "opciones", "valor": "95",
             "opciones": [("90", "90 %"), ("95", "95 %"), ("99", "99 %")]},
        ],
        "calculo": r"""
var n = Number(v.n), m = Number(v.m), s = Number(v.s);
var zt = { "90": 1.6448536, "95": 1.9599640, "99": 2.5758293 };
var conf = Number(v.nivel) / 100, z = zt[v.nivel];
if (!(n >= 2) || Math.floor(n) !== n) return "El tamaño de la muestra tiene que ser un entero de 2 o más.";
if (v.tipo === "prop") {
  if (!(m >= 0 && m <= n)) return "Los éxitos tienen que estar entre 0 y el tamaño de la muestra.";
  var ph = m / n, e = z * Math.sqrt(ph * (1 - ph) / n);
  var r = [
    ["Intervalo de confianza", (Math.max(0, ph - e) * 100).toFixed(2).replace(".", ",") + " % a " + (Math.min(1, ph + e) * 100).toFixed(2).replace(".", ",") + " %", "texto"],
    ["Proporción de la muestra", ph * 100, "pct"],
    ["Margen de error (±)", e * 100, "pct"],
    ["Valor crítico z", z, "num"],
  ];
  if (m < 5 || n - m < 5) r.push(["Aviso", "Con menos de 5 éxitos o 5 fracasos este método es poco fiable", "texto"]);
  return r;
}
if (!(s >= 0)) return "La desviación típica no puede ser negativa.";
var g = n - 1, t, a = 1 - (1 - conf) / 2;
if (g === 1) t = Math.tan(Math.PI * (a - 0.5));
else if (g === 2) t = (2 * a - 1) / Math.sqrt(2 * a * (1 - a));
else {
  var z2 = z * z;
  t = z + (z2 * z + z) / (4 * g) + (5 * z2 * z2 * z + 16 * z2 * z + 3 * z) / (96 * g * g)
    + (3 * Math.pow(z, 7) + 19 * Math.pow(z, 5) + 17 * z2 * z - 15 * z) / (384 * g * g * g)
    + (79 * Math.pow(z, 9) + 776 * Math.pow(z, 7) + 1482 * Math.pow(z, 5) - 1920 * z2 * z - 945 * z) / (92160 * g * g * g * g);
}
var err = t * s / Math.sqrt(n);
var f = function (x) { return (Math.round(x * 10000) / 10000).toString().replace(".", ","); };
return [
  ["Intervalo de confianza", f(m - err) + " a " + f(m + err), "texto"],
  ["Margen de error (±)", err, "num"],
  ["Error típico (s / √n)", s / Math.sqrt(n), "num"],
  ["Valor crítico t (" + g + " grados de libertad)", t, "num"],
];
""",
        "explicacion": """
<h2>Para una media</h2>
<code class="formula">x̄ ± t · s / √n</code>
<p>x̄ es la media de la muestra, s su desviación típica y n el número de datos. t es el valor crítico de la t de Student con n − 1 grados de libertad: con muestras grandes se parece mucho al de la normal (1,96 al 95 %), pero con muestras pequeñas es mayor para compensar la incertidumbre.</p>
<h2>Para una proporción</h2>
<code class="formula">p̂ ± z · √(p̂ (1 − p̂) / n)</code>
<p>p̂ es la proporción observada (éxitos / n) y z el valor crítico de la normal: 1,645 al 90 %, 1,96 al 95 % y 2,576 al 99 %.</p>
<h2>Ejemplos</h2>
<p><strong>Media:</strong> 25 personas con una media de 50 y desviación 10. Al 95 %, t con 24 grados de libertad es 2,064, el margen es 2,064 · 10 / 5 = 4,13 y el intervalo va de <strong>45,87 a 54,13</strong>.</p>
<p><strong>Proporción:</strong> 40 de 100 encuestados dicen que sí. p̂ = 0,4 y el margen al 95 % es 1,96 · √(0,4 · 0,6 / 100) = 9,6 puntos: el intervalo va del <strong>30,4 % al 49,6 %</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Un intervalo al 95 % significa que, si repitieras el muestreo muchas veces, el 95 % de los intervalos calculados así contendrían el valor real. Para reducir el margen a la mitad hace falta una muestra cuatro veces mayor. El cálculo supone una muestra aleatoria; si la muestra está sesgada, el intervalo no lo corrige.</p>
""",
        "faq": [
            ("¿Por qué se usa la t de Student y no la normal?", "Porque la desviación típica se estima con la propia muestra. La t tiene en cuenta esa incertidumbre extra; con más de 100 datos la diferencia con la normal es casi nula."),
            ("¿Qué nivel de confianza elijo?", "El 95 % es el habitual. El 99 % da más seguridad, pero un intervalo más ancho; el 90 %, uno más estrecho pero menos seguro."),
            ("¿Cuántos datos necesito para un margen concreto?", "Usa la calculadora del tamaño de muestra: le dices el margen de error y el nivel de confianza y te dice cuántas personas encuestar."),
        ],
        "relacionadas": ["tamano-muestra", "desviacion-tipica", "distribucion-normal", "puntuacion-z"],
    },
    {
        "slug": "numeros-complejos",
        "titulo": "Calculadora de números complejos",
        "titulo_seo": "Calculadora de números complejos: suma, resta, multiplicación, división y forma polar",
        "categoria": "matematicas",
        "descripcion": "Suma, resta, multiplica y divide números complejos en forma binómica, con el resultado en forma polar, su módulo, su argumento y su conjugado.",
        "palabras": ["numeros complejos", "calculadora numeros complejos", "dividir numeros complejos", "multiplicar complejos", "modulo y argumento", "forma polar", "forma binomica"],
        "intro": "Escribe la parte real y la imaginaria de los dos números complejos (a + bi y c + di) y elige la operación.",
        "campos": [
            {"id": "a", "etiqueta": "Parte real del primero (a)", "valor": 3, "paso": "any"},
            {"id": "b", "etiqueta": "Parte imaginaria del primero (b)", "valor": 4, "paso": "any"},
            {"id": "op", "etiqueta": "Operación", "tipo": "opciones", "valor": "mul",
             "opciones": [("sum", "Sumar (+)"), ("res", "Restar (−)"), ("mul", "Multiplicar (×)"), ("div", "Dividir (÷)")]},
            {"id": "c", "etiqueta": "Parte real del segundo (c)", "valor": 1, "paso": "any"},
            {"id": "d", "etiqueta": "Parte imaginaria del segundo (d)", "valor": -2, "paso": "any"},
        ],
        "calculo": r"""
var a = Number(v.a), b = Number(v.b), c = Number(v.c), d = Number(v.d), x, y;
if (v.op === "sum") { x = a + c; y = b + d; }
else if (v.op === "res") { x = a - c; y = b - d; }
else if (v.op === "mul") { x = a * c - b * d; y = a * d + b * c; }
else {
  var den = c * c + d * d;
  if (den === 0) return "No se puede dividir entre 0 + 0i.";
  x = (a * c + b * d) / den; y = (b * c - a * d) / den;
}
var f = function (z) { if (Math.abs(z) < 1e-12) z = 0; return (Math.round(z * 1e6) / 1e6).toString().replace(".", ",").replace("-", "−"); };
var bin = function (re, im) { return f(re) + (im < 0 && Math.abs(im) >= 1e-12 ? " − " : " + ") + f(Math.abs(im)) + "i"; };
var mod = Math.hypot(x, y), arg = Math.atan2(y, x) * 180 / Math.PI;
if (Math.abs(arg) < 1e-12) arg = 0;
return [
  ["Resultado", bin(x, y), "texto"],
  ["Módulo |z|", mod, "num"],
  ["Argumento (grados)", arg, "num"],
  ["Argumento (radianes)", Math.atan2(y, x), "num"],
  ["Forma polar", f(mod) + " ∠ " + f(arg) + "°", "texto"],
  ["Conjugado", bin(x, -y), "texto"],
];
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p>Con z₁ = a + bi y z₂ = c + di, y recordando que i² = −1:</p>
<code class="formula">Suma: (a + c) + (b + d)i    Resta: (a − c) + (b − d)i</code>
<code class="formula">Producto: (ac − bd) + (ad + bc)i</code>
<code class="formula">División: [(ac + bd) + (bc − ad)i] / (c² + d²)</code>
<p>Para dividir se multiplican el numerador y el denominador por el conjugado del denominador (c − di), y así desaparece la i de abajo.</p>
<h2>Forma polar</h2>
<code class="formula">|z| = √(x² + y²)    θ = atan2(y, x)</code>
<p>El módulo es la distancia al origen en el plano complejo y el argumento, el ángulo con el eje real positivo, entre −180° y 180°.</p>
<h2>Ejemplo</h2>
<p>(3 + 4i) × (1 − 2i) = 3 − 6i + 4i − 8i² = 3 + 8 − 2i = <strong>11 − 2i</strong>. Su módulo es √(121 + 4) = 11,18 y su argumento, atan2(−2, 11) = −10,30°.</p>
""",
        "faq": [
            ("¿Cómo escribo un número real o uno imaginario puro?", "Un real tiene parte imaginaria 0 (5 = 5 + 0i) y un imaginario puro tiene parte real 0 (3i = 0 + 3i)."),
            ("¿Qué es el conjugado?", "El mismo número con la parte imaginaria cambiada de signo: el conjugado de 11 − 2i es 11 + 2i. Un número por su conjugado da siempre un real: el módulo al cuadrado."),
            ("¿Cómo se multiplican en forma polar?", "Se multiplican los módulos y se suman los argumentos. Para dividir, se dividen los módulos y se restan los argumentos."),
        ],
        "relacionadas": ["ecuacion-segundo-grado", "ecuacion-tercer-grado", "seno-coseno-tangente", "raiz-cuadrada"],
    },
    {
        "slug": "derivada-polinomio",
        "titulo": "Calculadora de derivadas de polinomios",
        "titulo_seo": "Derivar un polinomio online: derivada, segunda derivada y recta tangente en un punto",
        "categoria": "matematicas",
        "descripcion": "Calcula la derivada y la segunda derivada de un polinomio, su valor en un punto y la ecuación de la recta tangente en ese punto.",
        "palabras": ["derivada de un polinomio", "calculadora de derivadas", "derivar online", "recta tangente", "segunda derivada", "derivada en un punto", "pendiente de la tangente"],
        "intro": "Escribe el polinomio usando x y ^ para las potencias, por ejemplo 3x^3 - 2x^2 + 5, y el punto en el que quieres evaluarlo.",
        "campos": [
            {"id": "pol", "etiqueta": "Polinomio f(x)", "tipo": "texto", "valor": "3x^3 - 2x^2 + 5", "ejemplo": "Por ejemplo: 3x^3 - 2x^2 + 5"},
            {"id": "x0", "etiqueta": "Punto x", "valor": 2, "paso": "any"},
        ],
        "calculo": r"""
function leerPol(s) {
  var t = String(s || "").replace(/\s+/g, "").replace(/−/g, "-").replace(/\*/g, "").replace(/,/g, ".").toLowerCase();
  if (t === "") return "Escribe un polinomio.";
  var partes = t.match(/[+-]?[^+-]+/g), co = {};
  if (!partes || partes.join("") !== t) return "No entiendo el polinomio. Escríbelo como 3x^3 - 2x^2 + 5.";
  for (var i = 0; i < partes.length; i++) {
    var m = partes[i].match(/^([+-]?)(\d*\.?\d*)(x(\^(\d+))?)?$/);
    if (!m || (m[2] === "" && !m[3]) || m[2] === ".") return "No entiendo «" + partes[i] + "». Usa x y ^ para las potencias, por ejemplo 4x^2.";
    var c = m[2] === "" ? 1 : Number(m[2]);
    if (m[1] === "-") c = -c;
    var e = m[3] ? (m[5] ? Number(m[5]) : 1) : 0;
    if (e > 50) return "El exponente máximo es 50.";
    co[e] = (co[e] || 0) + c;
  }
  return co;
}
var sup = "⁰¹²³⁴⁵⁶⁷⁸⁹";
function texto(co) {
  var es = Object.keys(co).map(Number).filter(function (e) { return Math.abs(co[e]) > 1e-12; }).sort(function (x, y) { return y - x; });
  if (!es.length) return "0";
  var out = "";
  es.forEach(function (e, i) {
    var c = co[e], ab = Math.abs(c);
    var num = (Math.round(ab * 1e6) / 1e6).toString().replace(".", ",");
    var pot = e === 0 ? "" : "x" + (e === 1 ? "" : String(e).split("").map(function (d) { return sup[d]; }).join(""));
    var cuerpo = (ab === 1 && e > 0) ? pot : num + pot;
    out += (i === 0 ? (c < 0 ? "−" : "") : (c < 0 ? " − " : " + ")) + cuerpo;
  });
  return out;
}
function deriv(co) { var d = {}; for (var e in co) { e = Number(e); if (e > 0) d[e - 1] = (d[e - 1] || 0) + co[e] * e; } return d; }
function val(co, x) { var s = 0; for (var e in co) s += co[e] * Math.pow(x, Number(e)); return s; }
var p = leerPol(v.pol);
if (typeof p === "string") return p;
var x0 = Number(v.x0), d1 = deriv(p), d2 = deriv(d1);
var y0 = val(p, x0), m = val(d1, x0), n0 = y0 - m * x0;
var f = function (z) { if (Math.abs(z) < 1e-12) z = 0; return (Math.round(z * 1e6) / 1e6).toString().replace(".", ","); };
var tang = "y = " + (m === 0 ? f(n0) : f(m) + "x" + (n0 < 0 ? " − " + f(-n0) : n0 > 0 ? " + " + f(n0) : ""));
return [
  ["Derivada f′(x)", texto(d1), "texto"],
  ["f′(" + f(x0) + "), pendiente de la tangente", m, "num"],
  ["f(" + f(x0) + ")", y0, "num"],
  ["Segunda derivada f″(x)", texto(d2), "texto"],
  ["f″(" + f(x0) + ")", val(d2, x0), "num"],
  ["Recta tangente en x = " + f(x0), tang, "texto"],
];
""",
        "explicacion": """
<h2>La regla de la potencia</h2>
<code class="formula">(a·xⁿ)′ = n·a·xⁿ⁻¹</code>
<p>Para derivar un polinomio se deriva cada término por separado: se baja el exponente multiplicando al coeficiente y se le resta 1. La derivada de un número suelto es 0 y la de a·x es a.</p>
<h2>Ejemplo</h2>
<p>f(x) = 3x³ − 2x² + 5. Su derivada es f′(x) = 9x² − 4x y la segunda derivada, f″(x) = 18x − 4. En x = 2: f(2) = 24 − 8 + 5 = 21, f′(2) = 36 − 8 = 28 y f″(2) = 32.</p>
<h2>Recta tangente</h2>
<code class="formula">y = f(x₀) + f′(x₀) · (x − x₀)</code>
<p>En el ejemplo, y = 21 + 28 (x − 2), es decir, <strong>y = 28x − 35</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>f′(x₀) es la pendiente de la curva en ese punto: si es positiva, la función crece; si es negativa, decrece; si es 0, puede haber un máximo o un mínimo. La segunda derivada dice la curvatura: positiva, la curva es cóncava hacia arriba (un mínimo si f′ = 0); negativa, hacia abajo (un máximo).</p>
""",
        "faq": [
            ("¿Cómo escribo el polinomio?", "Con x como variable y ^ para los exponentes: 4x^3 - x + 7. Puedes usar decimales con punto o coma (0.5x^2) y repetir potencias, que se suman."),
            ("¿Sirve para otras funciones, como seno o logaritmos?", "No, solo para polinomios con exponentes enteros positivos. Para fracciones de polinomios o raíces hace falta la regla del cociente o de la cadena."),
            ("¿Cómo encuentro los máximos y mínimos?", "Igualando la derivada a 0 y resolviendo la ecuación. Si la derivada es de grado 2, puedes usar la calculadora de ecuaciones de segundo grado."),
        ],
        "relacionadas": ["integral-definida-polinomio", "ecuacion-de-la-recta", "vertice-parabola", "ecuacion-segundo-grado"],
    },
    {
        "slug": "integral-definida-polinomio",
        "titulo": "Calculadora de integrales definidas de polinomios",
        "titulo_seo": "Calcular la integral definida de un polinomio y el área bajo la curva",
        "categoria": "matematicas",
        "descripcion": "Calcula la integral definida de un polinomio entre dos límites, su primitiva y el área entre la curva y el eje X, contando las zonas negativas.",
        "palabras": ["integral definida", "calculadora de integrales", "area bajo la curva", "integral de un polinomio", "primitiva", "regla de barrow", "integrar online"],
        "intro": "Escribe el polinomio usando x y ^ para las potencias, por ejemplo 3x^2 - 2x + 1, y los dos límites de integración.",
        "campos": [
            {"id": "pol", "etiqueta": "Polinomio f(x)", "tipo": "texto", "valor": "3x^2 - 2x + 1", "ejemplo": "Por ejemplo: 3x^2 - 2x + 1"},
            {"id": "a", "etiqueta": "Límite inferior (a)", "valor": 0, "paso": "any"},
            {"id": "b", "etiqueta": "Límite superior (b)", "valor": 2, "paso": "any"},
        ],
        "calculo": r"""
function leerPol(s) {
  var t = String(s || "").replace(/\s+/g, "").replace(/−/g, "-").replace(/\*/g, "").replace(/,/g, ".").toLowerCase();
  if (t === "") return "Escribe un polinomio.";
  var partes = t.match(/[+-]?[^+-]+/g), co = {};
  if (!partes || partes.join("") !== t) return "No entiendo el polinomio. Escríbelo como 3x^2 - 2x + 1.";
  for (var i = 0; i < partes.length; i++) {
    var m = partes[i].match(/^([+-]?)(\d*\.?\d*)(x(\^(\d+))?)?$/);
    if (!m || (m[2] === "" && !m[3]) || m[2] === ".") return "No entiendo «" + partes[i] + "». Usa x y ^ para las potencias, por ejemplo 4x^2.";
    var c = m[2] === "" ? 1 : Number(m[2]);
    if (m[1] === "-") c = -c;
    var e = m[3] ? (m[5] ? Number(m[5]) : 1) : 0;
    if (e > 50) return "El exponente máximo es 50.";
    co[e] = (co[e] || 0) + c;
  }
  return co;
}
var sup = "⁰¹²³⁴⁵⁶⁷⁸⁹";
function mcd(x, y) { while (y) { var t = y; y = x % y; x = t; } return x; }
function coefTxt(c, den) {
  if (Math.floor(c) === c && Math.abs(c) < 1e9) {
    var g = mcd(Math.abs(c), den), nu = Math.abs(c) / g, de = den / g;
    return de === 1 ? (nu === 1 ? "" : String(nu)) : "(" + nu + "/" + de + ")";
  }
  return (Math.round(Math.abs(c) / den * 1e6) / 1e6).toString().replace(".", ",");
}
var p = leerPol(v.pol);
if (typeof p === "string") return p;
var es = Object.keys(p).map(Number).filter(function (e) { return p[e] !== 0; }).sort(function (x, y) { return y - x; });
var prim = "";
es.forEach(function (e, i) {
  var c = p[e], n1 = e + 1;
  var pot = "x" + (n1 === 1 ? "" : String(n1).split("").map(function (d) { return sup[d]; }).join(""));
  prim += (i === 0 ? (c < 0 ? "−" : "") : (c < 0 ? " − " : " + ")) + coefTxt(c, n1) + pot;
});
prim = (prim || "0") + " + C";
var F = function (x) { var s = 0; for (var e in p) s += p[e] * Math.pow(x, Number(e) + 1) / (Number(e) + 1); return s; };
var f = function (x) { var s = 0; for (var e in p) s += p[e] * Math.pow(x, Number(e)); return s; };
var a = Number(v.a), b = Number(v.b);
var I = F(b) - F(a);
var lo = Math.min(a, b), hi = Math.max(a, b), N = 4000, h = (hi - lo) / N, pts = [lo];
for (var k = 0; k < N; k++) {
  var x0 = lo + k * h, x1 = x0 + h;
  if (f(x0) * f(x1) <= 0) {
    for (var it = 0; it < 60; it++) { var mm = (x0 + x1) / 2; if (f(x0) * f(mm) <= 0) x1 = mm; else x0 = mm; }
    pts.push((x0 + x1) / 2);
  }
}
pts.push(hi);
var area = 0;
for (var q = 0; q + 1 < pts.length; q++) area += Math.abs(F(pts[q + 1]) - F(pts[q]));
var r = [
  ["Integral definida de " + String(a).replace(".", ",") + " a " + String(b).replace(".", ","), I, "num"],
  ["Primitiva F(x)", prim, "texto"],
  ["F(b) − F(a)", (function () { var g = function (z) { z = Math.round(z * 1e4) / 1e4; var t = String(Math.abs(z)).replace(".", ","); return z < 0 ? "(−" + t + ")" : t; }; return g(F(b)) + " − " + g(F(a)); })(), "texto"],
  ["Área entre la curva y el eje X", area, "num"],
];
if (Math.abs(area - Math.abs(I)) > 1e-6 * Math.max(1, area)) r.push(["Ojo", "La curva cruza el eje X: las zonas por debajo restan en la integral pero suman en el área", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se busca una primitiva F(x) de cada término con la regla de la potencia, y luego se aplica la regla de Barrow:</p>
<code class="formula">∫ a·xⁿ dx = a·xⁿ⁺¹ / (n + 1) + C</code>
<code class="formula">∫ₐᵇ f(x) dx = F(b) − F(a)</code>
<h2>Ejemplo</h2>
<p>Para f(x) = 3x² − 2x + 1 entre 0 y 2, la primitiva es F(x) = x³ − x² + x. Entonces F(2) − F(0) = (8 − 4 + 2) − 0 = <strong>6</strong>. Como la parábola está siempre por encima del eje X, el área también es 6.</p>
<h2>Integral y área no siempre coinciden</h2>
<p>Donde la curva está por debajo del eje X, la integral cuenta en negativo. Por eso la integral de x entre −1 y 1 es 0, aunque el área encerrada sea 1. La calculadora da las dos cosas: la integral exacta con Barrow y el área total, sumando en positivo las zonas de debajo del eje (calculada numéricamente con mucha precisión).</p>
""",
        "faq": [
            ("¿Qué es la constante C?", "Al derivar, cualquier número suelto desaparece, así que una función tiene infinitas primitivas que se diferencian en una constante. En la integral definida C se anula al restar F(b) − F(a)."),
            ("¿Qué pasa si pongo el límite inferior mayor que el superior?", "La integral cambia de signo: ∫ₐᵇ f = −∫ᵦₐ f. El área sigue siendo positiva."),
            ("¿Cómo escribo el polinomio?", "Con x y ^ para los exponentes: x^4 - 3x + 2. Los decimales pueden ir con punto o coma."),
        ],
        "relacionadas": ["derivada-polinomio", "area-figuras", "area-terreno-irregular", "vertice-parabola"],
    },
    {
        "slug": "producto-vectorial",
        "titulo": "Calculadora de producto vectorial",
        "titulo_seo": "Calcular el producto vectorial de dos vectores en 3D y el área del paralelogramo",
        "categoria": "matematicas",
        "descripcion": "Calcula el producto vectorial u × v de dos vectores en el espacio, su módulo, el área del paralelogramo y del triángulo que forman y el ángulo entre ellos.",
        "palabras": ["producto vectorial", "producto cruz", "calculadora producto vectorial", "area paralelogramo vectores", "area triangulo vectores", "vector perpendicular"],
        "intro": "Escribe las tres componentes (x, y, z) de cada vector. Si trabajas en el plano, pon 0 en la z.",
        "campos": [
            {"id": "u1", "etiqueta": "Primer vector u: componente x", "valor": 1, "paso": "any"},
            {"id": "u2", "etiqueta": "Primer vector u: componente y", "valor": 2, "paso": "any"},
            {"id": "u3", "etiqueta": "Primer vector u: componente z", "valor": 3, "paso": "any"},
            {"id": "v1", "etiqueta": "Segundo vector v: componente x", "valor": 4, "paso": "any"},
            {"id": "v2", "etiqueta": "Segundo vector v: componente y", "valor": 5, "paso": "any"},
            {"id": "v3", "etiqueta": "Segundo vector v: componente z", "valor": 6, "paso": "any"},
        ],
        "calculo": r"""
var a = [Number(v.u1), Number(v.u2), Number(v.u3)], b = [Number(v.v1), Number(v.v2), Number(v.v3)];
var c = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
var f = function (z) { if (Math.abs(z) < 1e-12) z = 0; return (Math.round(z * 1e6) / 1e6).toString().replace(".", ",").replace("-", "−"); };
var mod = Math.hypot(c[0], c[1], c[2]);
var na = Math.hypot(a[0], a[1], a[2]), nb = Math.hypot(b[0], b[1], b[2]);
var r = [
  ["u × v", "(" + f(c[0]) + "; " + f(c[1]) + "; " + f(c[2]) + ")", "texto"],
  ["Módulo |u × v| = área del paralelogramo", mod, "num"],
  ["Área del triángulo", mod / 2, "num"],
];
if (na > 0 && nb > 0) {
  var dot = a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  r.push(["Ángulo entre u y v", Math.atan2(mod, dot) * 180 / Math.PI, "num"]);
}
if (mod === 0) r.push(["Ojo", "El resultado es el vector nulo: los vectores son paralelos o alguno es cero", "texto"]);
return r;
""",
        "explicacion": """
<h2>Fórmula</h2>
<code class="formula">u × v = (u₂v₃ − u₃v₂ ; u₃v₁ − u₁v₃ ; u₁v₂ − u₂v₁)</code>
<p>Es el desarrollo del determinante con los vectores i, j, k en la primera fila y las componentes de u y v en las otras dos. El resultado es un vector perpendicular a u y a v, con el sentido que marca la regla de la mano derecha.</p>
<h2>Módulo y áreas</h2>
<code class="formula">|u × v| = |u| · |v| · sen θ</code>
<p>El módulo es el área del paralelogramo que forman los dos vectores, y la mitad es el área del triángulo. El ángulo θ se calcula con atan2(|u × v|, u · v), que es preciso incluso con ángulos muy pequeños.</p>
<h2>Ejemplo</h2>
<p>Con u = (1, 2, 3) y v = (4, 5, 6): u × v = (2·6 − 3·5 ; 3·4 − 1·6 ; 1·5 − 2·4) = <strong>(−3, 6, −3)</strong>. Su módulo es √54 = 7,35, así que el paralelogramo mide 7,35 y el triángulo 3,67 unidades cuadradas. El ángulo entre ellos es de 12,93°.</p>
""",
        "faq": [
            ("¿Es lo mismo u × v que v × u?", "No: tienen el mismo módulo pero sentido contrario. v × u = −(u × v)."),
            ("¿Qué diferencia hay con el producto escalar?", "El producto escalar da un número (u · v = |u||v| cos θ) y sirve para ángulos y proyecciones. El vectorial da un vector perpendicular y sirve para áreas, normales a un plano y momentos de fuerza."),
            ("¿Qué significa que salga (0, 0, 0)?", "Que los vectores son paralelos (o alguno es nulo): no encierran ningún área."),
        ],
        "relacionadas": ["producto-escalar-vectores", "determinante-matriz", "distancia-entre-dos-puntos", "resolver-triangulo"],
    },
    {
        "slug": "arco-sector-circular",
        "titulo": "Calculadora de arco y sector circular",
        "titulo_seo": "Longitud de arco, área del sector circular, cuerda y segmento circular",
        "categoria": "matematicas",
        "descripcion": "Calcula la longitud de un arco, el área del sector circular, la cuerda y el área del segmento circular a partir del radio y el ángulo.",
        "palabras": ["longitud de arco", "area sector circular", "sector circular", "segmento circular", "cuerda circunferencia", "arco de circunferencia", "porcion de circulo"],
        "intro": "Escribe el radio de la circunferencia y el ángulo central del arco, en grados o en radianes.",
        "campos": [
            {"id": "r", "etiqueta": "Radio", "valor": 10, "min": 0, "paso": "any"},
            {"id": "ang", "etiqueta": "Ángulo central", "valor": 60, "min": 0, "paso": "any"},
            {"id": "uni", "etiqueta": "El ángulo está en", "tipo": "opciones", "valor": "g", "opciones": [("g", "Grados (°)"), ("rad", "Radianes")]},
        ],
        "calculo": r"""
var r = Number(v.r), a = Number(v.ang);
if (!(r > 0)) return "El radio tiene que ser mayor que cero.";
var t = v.uni === "rad" ? a : a * Math.PI / 180;
if (!(t > 0) || t > 2 * Math.PI + 1e-12) return "El ángulo tiene que estar entre 0 y 360° (2π radianes).";
return [
  ["Longitud del arco", r * t, "num"],
  ["Área del sector circular", r * r * t / 2, "num"],
  ["Longitud de la cuerda", 2 * r * Math.sin(t / 2), "num"],
  ["Área del segmento circular", r * r / 2 * (t - Math.sin(t)), "num"],
  ["Perímetro del sector (arco + 2 radios)", r * t + 2 * r, "num"],
  ["Ángulo en " + (v.uni === "rad" ? "grados" : "radianes"), v.uni === "rad" ? t * 180 / Math.PI : t, "num"],
];
""",
        "explicacion": """
<h2>Fórmulas (con el ángulo θ en radianes)</h2>
<code class="formula">Arco = r · θ    Sector = r² · θ / 2</code>
<code class="formula">Cuerda = 2r · sen(θ/2)    Segmento = r²/2 · (θ − sen θ)</code>
<p>Si el ángulo está en grados, se pasa a radianes multiplicando por π/180. Con grados, las fórmulas equivalentes son arco = 2πr · θ/360 y sector = πr² · θ/360: la parte proporcional de la circunferencia y del círculo.</p>
<h2>Ejemplo</h2>
<p>Con radio 10 y un ángulo de 60° (π/3 radianes): el arco mide 10 · π/3 = <strong>10,47</strong>, el sector 100 · π/6 = 52,36, la cuerda 2 · 10 · sen 30° = 10 y el segmento 52,36 − 43,30 = 9,06.</p>
<h2>Sector y segmento, ¿qué diferencia hay?</h2>
<p>El sector es la «porción de pizza»: la zona entre los dos radios y el arco. El segmento es solo la parte entre la cuerda y el arco, es decir, el sector menos el triángulo que forman los dos radios con la cuerda.</p>
""",
        "faq": [
            ("¿Cómo calculo el ángulo si sé el arco y el radio?", "Divide el arco entre el radio y tendrás el ángulo en radianes; multiplícalo por 180/π para pasarlo a grados."),
            ("¿Qué es un radián?", "El ángulo cuyo arco mide lo mismo que el radio. Una vuelta completa son 2π radianes, unos 6,28, y un radián son unos 57,3°."),
            ("¿Sirve para calcular la superficie de una porción de tarta?", "Sí: el área del sector es la superficie de la porción. Con una tarta de 24 cm de diámetro (radio 12) y una porción de 45°, salen 56,5 cm²."),
        ],
        "relacionadas": ["area-figuras", "perimetro-figuras", "seno-coseno-tangente", "poligono-regular-area"],
    },
    {
        "slug": "grados-minutos-segundos",
        "titulo": "Calculadora de grados, minutos y segundos",
        "titulo_seo": "Sumar y restar ángulos en grados, minutos y segundos (sistema sexagesimal)",
        "categoria": "matematicas",
        "descripcion": "Suma y resta ángulos en grados, minutos y segundos con el resultado bien ajustado, en grados decimales y reducido entre 0° y 360°.",
        "palabras": ["grados minutos y segundos", "sumar angulos", "restar angulos", "sistema sexagesimal", "operaciones con angulos", "suma de angulos sexagesimales"],
        "intro": "Escribe los dos ángulos en grados, minutos y segundos y elige si quieres sumarlos o restarlos. Los segundos admiten decimales.",
        "campos": [
            {"id": "g1", "etiqueta": "Primer ángulo: grados", "valor": 25, "min": 0, "paso": 1},
            {"id": "m1", "etiqueta": "Primer ángulo: minutos", "valor": 40, "min": 0, "paso": 1},
            {"id": "s1", "etiqueta": "Primer ángulo: segundos", "valor": 50, "min": 0, "paso": "any"},
            {"id": "op", "etiqueta": "Operación", "tipo": "opciones", "valor": "sum", "opciones": [("sum", "Sumar (+)"), ("res", "Restar (−)")]},
            {"id": "g2", "etiqueta": "Segundo ángulo: grados", "valor": 30, "min": 0, "paso": 1},
            {"id": "m2", "etiqueta": "Segundo ángulo: minutos", "valor": 35, "min": 0, "paso": 1},
            {"id": "s2", "etiqueta": "Segundo ángulo: segundos", "valor": 20, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var vals = [v.g1, v.m1, v.s1, v.g2, v.m2, v.s2].map(Number);
for (var i = 0; i < 6; i++) if (!(vals[i] >= 0)) return "Escribe grados, minutos y segundos positivos (pon 0 si no hay).";
var seg1 = vals[0] * 3600 + vals[1] * 60 + vals[2], seg2 = vals[3] * 3600 + vals[4] * 60 + vals[5];
var tot = v.op === "res" ? seg1 - seg2 : seg1 + seg2;
tot = Math.round(tot * 1000) / 1000;
function gms(s) {
  var neg = s < 0; s = Math.abs(s);
  var g = Math.floor(s / 3600 + 1e-9), m = Math.floor((s - g * 3600) / 60 + 1e-9), x = Math.round((s - g * 3600 - m * 60) * 100) / 100;
  if (x >= 60) { x = 0; m++; } if (m >= 60) { m = 0; g++; }
  return (neg ? "−" : "") + g + "° " + m + "′ " + String(x).replace(".", ",") + "″";
}
var red = ((tot % 1296000) + 1296000) % 1296000;
return [
  ["Resultado", gms(tot), "texto"],
  ["En grados decimales", tot / 3600, "num"],
  ["Reducido entre 0° y 360°", gms(red), "texto"],
  ["Primer ángulo ajustado", gms(seg1), "texto"],
  ["Segundo ángulo ajustado", gms(seg2), "texto"],
];
""",
        "explicacion": """
<h2>Cómo se suma</h2>
<p>Se suman por separado los grados, los minutos y los segundos, y luego se ajusta: cada 60 segundos se convierten en 1 minuto y cada 60 minutos en 1 grado.</p>
<p>25° 40′ 50″ + 30° 35′ 20″ = 55° 75′ 70″. Como 70″ = 1′ 10″, quedan 55° 76′ 10″; y como 76′ = 1° 16′, el resultado es <strong>56° 16′ 10″</strong>.</p>
<h2>Cómo se resta</h2>
<p>Si en el primer ángulo no hay bastantes segundos o minutos, se «pide prestado»: 1° se convierte en 60′ y 1′ en 60″. Por ejemplo, 30° 10′ 05″ − 12° 40′ 30″: se pasan a 29° 69′ 65″ − 12° 40′ 30″ = 17° 29′ 35″.</p>
<p>La calculadora lo hace pasando todo a segundos (1° = 3.600″ y 1′ = 60″), operando y volviendo a separarlo, así que también ajusta entradas como 90 minutos o 75 segundos.</p>
<h2>Grados decimales</h2>
<code class="formula">grados decimales = g + m/60 + s/3600</code>
<p>Es el formato que usan las calculadoras científicas y los mapas digitales. 56° 16′ 10″ son 56,2694°.</p>
""",
        "faq": [
            ("¿Para qué sirve reducir entre 0° y 360°?", "Para orientaciones y rumbos: un ángulo de 370° apunta igual que uno de 10°. Si la resta sale negativa, la reducción te da el ángulo positivo equivalente."),
            ("¿Cómo convierto grados decimales a grados, minutos y segundos?", "La parte entera son los grados; los decimales por 60 son los minutos, y los decimales de los minutos por 60, los segundos. También puedes usar el conversor de grados a radianes, que incluye este formato."),
            ("¿Se suman igual las horas, minutos y segundos?", "Sí, el sistema es el mismo (sexagesimal). Para horas tienes la calculadora de horas."),
        ],
        "relacionadas": ["grados-a-radianes", "seno-coseno-tangente", "calculadora-horas", "resolver-triangulo"],
    },
    {
        "slug": "prueba-chi-cuadrado",
        "titulo": "Calculadora de chi cuadrado para una tabla 2x2",
        "titulo_seo": "Prueba chi cuadrado de independencia en una tabla 2x2, con valor p y corrección de Yates",
        "categoria": "matematicas",
        "descripcion": "Haz la prueba chi cuadrado de independencia en una tabla de contingencia 2x2: estadístico χ², valor p, corrección de Yates y frecuencias esperadas.",
        "palabras": ["chi cuadrado", "prueba chi cuadrado", "tabla de contingencia 2x2", "test de independencia", "valor p chi cuadrado", "correccion de yates", "ji cuadrado"],
        "intro": "Escribe los recuentos de cada casilla de la tabla: dos grupos (filas) y dos resultados (columnas). Te decimos si la diferencia entre grupos es significativa.",
        "campos": [
            {"id": "a", "etiqueta": "Grupo 1 con el resultado A", "valor": 20, "min": 0, "paso": 1},
            {"id": "b", "etiqueta": "Grupo 1 con el resultado B", "valor": 30, "min": 0, "paso": 1},
            {"id": "c", "etiqueta": "Grupo 2 con el resultado A", "valor": 30, "min": 0, "paso": 1},
            {"id": "d", "etiqueta": "Grupo 2 con el resultado B", "valor": 20, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var o = [Number(v.a), Number(v.b), Number(v.c), Number(v.d)];
for (var i = 0; i < 4; i++) if (!(o[i] >= 0)) return "Los recuentos no pueden ser negativos.";
var f1 = o[0] + o[1], f2 = o[2] + o[3], c1 = o[0] + o[2], c2 = o[1] + o[3], n = f1 + f2;
if (f1 === 0 || f2 === 0 || c1 === 0 || c2 === 0) return "Cada fila y cada columna tiene que tener al menos un caso.";
var e = [f1 * c1 / n, f1 * c2 / n, f2 * c1 / n, f2 * c2 / n];
var chi = 0, yat = 0, minE = Infinity;
for (var j = 0; j < 4; j++) {
  chi += Math.pow(o[j] - e[j], 2) / e[j];
  yat += Math.pow(Math.max(0, Math.abs(o[j] - e[j]) - 0.5), 2) / e[j];
  minE = Math.min(minE, e[j]);
}
function erfc(x) {
  var t = 1 / (1 + 0.5 * x);
  return t * Math.exp(-x * x - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 + t * (-0.18628806 + t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277)))))))));
}
var pv = function (x) { return erfc(Math.sqrt(x / 2)); };
var p = pv(chi), py = pv(yat);
var fp = function (x) { return x < 0.0001 ? "< 0,0001" : x.toFixed(4).replace(".", ","); };
var fe = function (x) { return (Math.round(x * 100) / 100).toString().replace(".", ","); };
var r = [
  ["Chi cuadrado (χ²)", chi, "num"],
  ["Valor p", fp(p), "texto"],
  ["Conclusión (nivel del 5 %)", p < 0.05 ? "Diferencia significativa: las variables no parecen independientes" : "No significativa: no hay pruebas de relación", "texto"],
  ["χ² con corrección de Yates", yat, "num"],
  ["Valor p con Yates", fp(py), "texto"],
  ["Frecuencias esperadas", fe(e[0]) + " · " + fe(e[1]) + " / " + fe(e[2]) + " · " + fe(e[3]), "texto"],
  ["% de A en el grupo 1 y en el grupo 2", fe(o[0] / f1 * 100) + " % y " + fe(o[2] / f2 * 100) + " %", "texto"],
];
if (minE < 5) r.push(["Aviso", "Alguna frecuencia esperada es menor que 5: mejor usar la prueba exacta de Fisher", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula lo que se esperaría en cada casilla si las dos variables fueran independientes:</p>
<code class="formula">esperada = total de la fila × total de la columna / total general</code>
<code class="formula">χ² = Σ (observada − esperada)² / esperada</code>
<p>Con una tabla 2x2 hay 1 grado de libertad, y el valor p es la probabilidad de obtener un χ² igual o mayor por puro azar. La corrección de Yates resta 0,5 a cada diferencia antes de elevarla al cuadrado y es más conservadora con muestras pequeñas.</p>
<h2>Ejemplo</h2>
<p>De 50 personas que probaron el producto A, 20 repiten; de 50 que probaron el B, 30 repiten. Todas las esperadas son 25, así que χ² = 4 · (5² / 25) = <strong>4</strong> y el valor p es 0,0455. Como es menor que 0,05, la diferencia es significativa al 5 %. Con Yates, χ² = 3,24 y p = 0,0719, que ya no lo es: es un caso límite.</p>
<h2>Cómo interpretarlo</h2>
<p>Un valor p menor que 0,05 indica que es poco probable que una diferencia así se deba al azar. No dice que la diferencia sea grande ni que una variable cause la otra. La prueba necesita recuentos (no porcentajes) de casos independientes, y que las frecuencias esperadas sean al menos 5.</p>
""",
        "faq": [
            ("¿Puedo meter porcentajes en vez de recuentos?", "No. La prueba usa el número de casos; con porcentajes el resultado cambia por completo y no es válido."),
            ("¿Uso el resultado con o sin corrección de Yates?", "Sin corrección es lo más habitual con muestras grandes. Con muestras pequeñas o resultados al límite, la de Yates es más prudente; si las esperadas bajan de 5, lo correcto es la prueba exacta de Fisher."),
            ("¿Qué valor de χ² es significativo?", "Con 1 grado de libertad, χ² mayor que 3,841 es significativo al 5 % y mayor que 6,635 al 1 %."),
        ],
        "relacionadas": ["probabilidad", "intervalo-confianza-media", "tamano-muestra", "distribucion-normal"],
    },
    {
        "slug": "sucesion-fibonacci",
        "titulo": "Calculadora de la sucesión de Fibonacci",
        "titulo_seo": "Término n de la sucesión de Fibonacci, lista de términos y número áureo",
        "categoria": "matematicas",
        "descripcion": "Calcula el término n de la sucesión de Fibonacci con todas sus cifras, la lista de términos, la suma y lo cerca que está el cociente del número áureo.",
        "palabras": ["sucesion de fibonacci", "fibonacci", "termino n fibonacci", "numeros de fibonacci", "serie de fibonacci", "numero aureo fibonacci"],
        "intro": "Escribe qué término quieres (n). Empezamos con F(0) = 0 y F(1) = 1, y cada término es la suma de los dos anteriores.",
        "campos": [
            {"id": "n", "etiqueta": "Posición del término (n)", "valor": 10, "min": 0, "max": 5000, "paso": 1},
        ],
        "calculo": r"""
var n = Number(v.n);
if (!(n >= 0) || Math.floor(n) !== n) return "Escribe un número entero igual o mayor que 0.";
if (n > 5000) return "El máximo es el término 5000.";
var a = BigInt(0), b = BigInt(1), lista = [];
for (var i = 0; i < n; i++) { if (i < 30) lista.push(a.toString()); var t = a + b; a = b; b = t; }
var fn = a, fn1 = b;
var suma = fn1 + fn - BigInt(1);
var corto = function (s) {
  if (s.length <= 30) return s.replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  return s[0] + "," + s.slice(1, 6) + " × 10^" + (s.length - 1);
};
var fs = fn.toString();
if (n < 30) lista.push(fs);
var r = [
  ["F(" + n + ")", corto(fs), "texto"],
  ["Número de cifras", fs.length, "int"],
  ["Suma de F(0) a F(" + n + ")", corto(suma.toString()), "texto"],
  [n <= 29 ? "Términos de F(0) a F(" + n + ")" : "Primeros 30 términos", lista.join(", "), "texto"],
];
if (n >= 2) {
  var prev = fn1 - fn, cociente;
  if (fs.length < 300) cociente = Number(fn) / Number(prev);
  else cociente = (1 + Math.sqrt(5)) / 2;
  r.push(["F(" + n + ") / F(" + (n - 1) + ")", cociente.toFixed(10).replace(".", ","), "texto"]);
}
if (fs.length > 30) r.push(["Todas las cifras de F(" + n + ")", fs, "texto"]);
return r;
""",
        "explicacion": """
<h2>La sucesión</h2>
<code class="formula">F(0) = 0, F(1) = 1, F(n) = F(n − 1) + F(n − 2)</code>
<p>Los primeros términos son 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89… Cada uno es la suma de los dos anteriores. Algunos libros empiezan en F(1) = F(2) = 1; el valor de cada posición es el mismo.</p>
<h2>Ejemplo</h2>
<p>F(10) = <strong>55</strong>. La suma de F(0) a F(10) es 143, que es F(12) − 1: la suma de los primeros términos siempre es el término dos posiciones más allá menos uno.</p>
<h2>El número áureo</h2>
<p>El cociente entre un término y el anterior se acerca cada vez más al número áureo, φ = (1 + √5) / 2 ≈ 1,6180339887. Ya F(10) / F(9) = 55 / 34 = 1,6176. Por eso también existe la fórmula de Binet: F(n) ≈ φⁿ / √5, redondeado al entero más cercano.</p>
<p>La calculadora trabaja con enteros de precisión ilimitada, así que da todas las cifras exactas incluso para términos con cientos de dígitos.</p>
""",
        "faq": [
            ("¿Dónde aparece la sucesión de Fibonacci?", "En la naturaleza (espirales de girasoles y piñas, ramificación de algunas plantas), en informática (algoritmos y estructuras de datos) y en el análisis técnico de bolsa, con los niveles de retroceso de Fibonacci."),
            ("¿Por qué F(0) es 0?", "Es el convenio más usado en matemáticas porque hace que muchas propiedades queden más limpias. Si tu libro empieza en F(1) = 1, F(2) = 1, los valores coinciden posición a posición desde F(1)."),
            ("¿Cuál es el término 100?", "F(100) = 354.224.848.179.261.915.075, un número de 21 cifras."),
        ],
        "relacionadas": ["progresion-aritmetica-geometrica", "numeros-primos", "potencias", "factorial"],
    },
    {
        "slug": "distribucion-poisson",
        "titulo": "Calculadora de la distribución de Poisson",
        "titulo_seo": "Distribución de Poisson: probabilidad de k sucesos, acumulada y al menos k",
        "categoria": "matematicas",
        "descripcion": "Calcula con la distribución de Poisson la probabilidad de que ocurran exactamente k sucesos, como máximo k o al menos k, sabiendo la media λ.",
        "palabras": ["distribucion de poisson", "poisson", "probabilidad poisson", "poisson acumulada", "lambda poisson", "sucesos raros", "calculadora poisson"],
        "intro": "Escribe cuántos sucesos ocurren de media en el intervalo (λ) y cuántos quieres comprobar (k). Por ejemplo: llegan 3 clientes por hora de media, ¿qué probabilidad hay de que lleguen 5?",
        "campos": [
            {"id": "l", "etiqueta": "Media de sucesos en el intervalo (λ)", "valor": 3, "min": 0, "paso": "any"},
            {"id": "k", "etiqueta": "Número de sucesos (k)", "valor": 2, "min": 0, "max": 10000, "paso": 1},
        ],
        "calculo": r"""
var l = Number(v.l), k = Number(v.k);
if (!(l > 0)) return "La media λ tiene que ser mayor que 0.";
if (l > 100000) return "La media máxima es 100.000.";
if (!(k >= 0) || Math.floor(k) !== k) return "El número de sucesos tiene que ser un entero igual o mayor que 0.";
if (k > 10000) return "El máximo es k = 10.000.";
var lf = 0, menos = 0, exacta = 0;
for (var i = 0; i <= k; i++) {
  if (i > 0) lf += Math.log(i);
  var q = Math.exp(-l + i * Math.log(l) - lf);
  menos += q;
  if (i === k) exacta = q;
}
menos = Math.min(1, menos);
var antes = Math.max(0, menos - exacta);
var f6 = function (x) { return x === 0 ? "0" : x < 0.0001 ? x.toExponential(4).replace(".", ",") : (Math.round(x * 1e6) / 1e6).toString().replace(".", ","); };
return [
  ["P(X = " + k + "), exactamente " + k, exacta * 100, "pct"],
  ["P(X ≤ " + k + "), como máximo " + k, menos * 100, "pct"],
  ["P(X ≥ " + k + "), al menos " + k, Math.max(0, 1 - antes) * 100, "pct"],
  ["P(X < " + k + "), menos de " + k, antes * 100, "pct"],
  ["P(X > " + k + "), más de " + k, Math.max(0, 1 - menos) * 100, "pct"],
  ["P(X = " + k + ") en tanto por uno", f6(exacta), "texto"],
  ["Media y varianza (λ)", l, "num"],
  ["Desviación típica (√λ)", Math.sqrt(l), "num"],
];
""",
        "explicacion": """
<h2>Fórmula</h2>
<code class="formula">P(X = k) = e^(−λ) · λ^k / k!</code>
<p>λ es el número medio de sucesos en el intervalo (una hora, un día, un kilómetro, una página…) y k el número de sucesos cuya probabilidad quieres saber. Para «como máximo k» se suman las probabilidades de 0, 1, …, k; «al menos k» es 1 menos la probabilidad de que haya menos de k.</p>
<h2>Ejemplo</h2>
<p>A una tienda llegan de media 3 clientes por hora. La probabilidad de que en una hora lleguen exactamente 2 es e^(−3) · 3² / 2! = 0,0498 · 4,5 = <strong>22,40 %</strong>. La de que lleguen como máximo 2 es e^(−3) · (1 + 3 + 4,5) = 42,32 %, así que la de que lleguen 3 o más es 57,68 %.</p>
<h2>Cuándo se puede usar</h2>
<p>La distribución de Poisson describe sucesos que ocurren de uno en uno, de forma independiente y a un ritmo medio constante: llamadas a una centralita, averías, accidentes, erratas en un libro. En la distribución de Poisson la media y la varianza son iguales a λ. Si el intervalo cambia, λ cambia en proporción: 3 clientes por hora son 1,5 por media hora.</p>
""",
        "faq": [
            ("¿Qué diferencia hay con la distribución binomial?", "La binomial cuenta éxitos en un número fijo de intentos. La de Poisson cuenta sucesos en un intervalo sin un máximo de intentos. Cuando n es grande y p pequeña, la binomial se parece mucho a una Poisson con λ = n · p."),
            ("¿Puede λ tener decimales?", "Sí: λ es una media y puede ser 2,7. Lo que tiene que ser entero es k, el número de sucesos."),
            ("¿Cómo calculo λ para otro intervalo?", "Multiplica o divide en proporción. Si hay 12 llamadas al día de media (8 horas), en una hora hay λ = 1,5."),
        ],
        "relacionadas": ["distribucion-binomial", "distribucion-normal", "probabilidad", "factorial"],
    },
    {
        "slug": "teorema-bayes",
        "titulo": "Calculadora del teorema de Bayes",
        "titulo_seo": "Teorema de Bayes: probabilidad real de un positivo, falsos positivos y valor predictivo",
        "categoria": "matematicas",
        "descripcion": "Aplica el teorema de Bayes a una prueba: probabilidad de tener algo si da positivo, falsos positivos y valores predictivos según la prevalencia.",
        "palabras": ["teorema de bayes", "probabilidad condicionada", "falsos positivos", "valor predictivo positivo", "sensibilidad especificidad", "bayes calculadora", "probabilidad a posteriori"],
        "intro": "Escribe cuántas personas tienen de verdad la condición (prevalencia) y lo fiable que es la prueba. Te decimos qué probabilidad hay de tenerla si das positivo y si das negativo.",
        "campos": [
            {"id": "prev", "etiqueta": "Prevalencia o probabilidad previa", "valor": 1, "min": 0, "max": 100, "paso": "any", "unidad": "%", "ayuda": "Qué parte de la población tiene la condición antes de hacer la prueba."},
            {"id": "sens", "etiqueta": "Sensibilidad de la prueba", "valor": 99, "min": 0, "max": 100, "paso": "any", "unidad": "%", "ayuda": "De los que la tienen, cuántos dan positivo."},
            {"id": "esp", "etiqueta": "Especificidad de la prueba", "valor": 95, "min": 0, "max": 100, "paso": "any", "unidad": "%", "ayuda": "De los que no la tienen, cuántos dan negativo."},
        ],
        "calculo": r"""
var p = Number(v.prev) / 100, s = Number(v.sens) / 100, e = Number(v.esp) / 100;
if (!(p >= 0 && p <= 1) || !(s >= 0 && s <= 1) || !(e >= 0 && e <= 1)) return "Los tres porcentajes tienen que estar entre 0 y 100 %.";
var vp = p * s, fp = (1 - p) * (1 - e), fn = p * (1 - s), vn = (1 - p) * e;
var pos = vp + fp, neg = fn + vn;
var n = 10000, r0 = function (x) { return Math.round(x * n).toLocaleString("es-ES"); };
var r = [];
r.push(["Probabilidad de tenerla si das positivo", pos > 0 ? vp / pos * 100 : 0, "pct"]);
r.push(["Probabilidad de no tenerla si das negativo", neg > 0 ? vn / neg * 100 : 0, "pct"]);
r.push(["Probabilidad de tenerla aunque des negativo", neg > 0 ? fn / neg * 100 : 0, "pct"]);
r.push(["Personas que dan positivo", pos * 100, "pct"]);
r.push(["De cada 10.000 personas", r0(pos) + " dan positivo: " + r0(vp) + " la tienen y " + r0(fp) + " son falsos positivos", "texto"]);
r.push(["Falsos negativos por cada 10.000", r0(fn), "texto"]);
if (pos > 0 && fp > vp) r.push(["Ojo", "Hay más falsos positivos que positivos verdaderos: un positivo no basta para confirmarlo", "texto"]);
return r;
""",
        "explicacion": """
<h2>Fórmula</h2>
<code class="formula">P(A | +) = P(+ | A) · P(A) / [ P(+ | A) · P(A) + P(+ | no A) · P(no A) ]</code>
<p>P(A) es la prevalencia, P(+ | A) la sensibilidad y P(+ | no A) = 1 − especificidad, la tasa de falsos positivos. El resultado, P(A | +), es el <strong>valor predictivo positivo</strong>: la probabilidad real de tener la condición cuando la prueba sale positiva.</p>
<h2>Ejemplo</h2>
<p>Una enfermedad la tiene el 1 % de la población y la prueba tiene una sensibilidad del 99 % y una especificidad del 95 %. De cada 10.000 personas, 100 la tienen y 99 dan positivo; de las 9.900 sanas, el 5 % (495) también dan positivo. Así que de 594 positivos solo 99 están enfermos: <strong>16,67 %</strong>.</p>
<h2>Por qué sorprende</h2>
<p>Cuando la condición es rara, incluso una prueba muy buena da más falsos positivos que verdaderos, porque se aplica a muchísimas personas sanas. Por eso en medicina un positivo de cribado se confirma con una segunda prueba. Si la probabilidad previa es alta (por ejemplo, ya hay síntomas), el mismo positivo es mucho más fiable.</p>
""",
        "faq": [
            ("¿Qué es la sensibilidad y la especificidad?", "La sensibilidad es el porcentaje de personas con la condición que la prueba detecta. La especificidad es el porcentaje de personas sin la condición que dan negativo. Una prueba con 95 % de especificidad da un 5 % de falsos positivos."),
            ("¿Sirve para algo que no sea medicina?", "Sí: filtros de spam, detección de fraude, controles de calidad o cualquier situación en la que una señal imperfecta te hace cambiar la probabilidad de algo."),
            ("¿Qué pasa si repito la prueba y vuelve a dar positivo?", "Usa como nueva prevalencia el resultado del primer positivo (16,67 % en el ejemplo) y vuelve a calcular: con un segundo positivo independiente sube al 79,8 %."),
        ],
        "relacionadas": ["probabilidad", "distribucion-binomial", "porcentaje-de-un-total", "prueba-chi-cuadrado"],
    },
    {
        "slug": "coeficiente-variacion",
        "titulo": "Calculadora del coeficiente de variación",
        "titulo_seo": "Coeficiente de variación de una lista de datos y comparación de dos grupos",
        "categoria": "matematicas",
        "descripcion": "Calcula el coeficiente de variación (CV) de una lista de datos, con la media y la desviación típica, y compara la dispersión de dos grupos.",
        "palabras": ["coeficiente de variacion", "cv estadistica", "coeficiente de variacion de pearson", "dispersion relativa", "comparar dispersion", "desviacion entre media"],
        "intro": "Pega los datos separados por espacios o punto y coma. Si quieres comparar con otro grupo, escribe también la segunda lista.",
        "campos": [
            {"id": "datos", "etiqueta": "Datos del grupo 1", "tipo": "texto", "valor": "2 4 4 4 5 5 7 9", "ejemplo": "Por ejemplo: 2 4 4 4 5 5 7 9"},
            {"id": "datos2", "etiqueta": "Datos del grupo 2 (opcional)", "tipo": "texto", "valor": "", "ejemplo": "Por ejemplo: 150 162 158 171 165"},
            {"id": "t", "etiqueta": "Los datos son", "tipo": "opciones", "valor": "muestra", "opciones": [("muestra", "Una muestra (divide entre n − 1)"), ("poblacion", "Toda la población (divide entre n)")]},
        ],
        "calculo": r"""
function leer(txt) {
  var trozos = String(txt || "").trim().split(/[\s;]+/), xs = [];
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
  return xs;
}
function cv(xs) {
  var n = xs.length, m = xs.reduce(function (a, b) { return a + b; }, 0) / n;
  var sc = xs.reduce(function (a, x) { return a + (x - m) * (x - m); }, 0);
  var sd = Math.sqrt(sc / (v.t === "poblacion" ? n : n - 1));
  return { n: n, m: m, sd: sd, cv: m !== 0 ? sd / Math.abs(m) * 100 : NaN };
}
var a = leer(v.datos);
if (typeof a === "string") return a;
if (a.length < 2) return "Escribe al menos 2 datos en el grupo 1.";
var A = cv(a);
if (A.m === 0) return "La media del grupo 1 es 0: el coeficiente de variación no se puede calcular.";
var nivel = function (c) { return c < 15 ? "Dispersión baja: datos homogéneos" : c < 30 ? "Dispersión moderada" : "Dispersión alta: datos heterogéneos"; };
var r = [
  ["Coeficiente de variación del grupo 1", A.cv, "pct"],
  ["Interpretación", nivel(A.cv), "texto"],
  ["Media del grupo 1", A.m, "num"],
  ["Desviación típica del grupo 1", A.sd, "num"],
  ["Número de datos del grupo 1", A.n, "int"],
];
var b = leer(v.datos2);
if (typeof b === "string") return b;
if (b.length >= 2) {
  var B = cv(b);
  if (B.m === 0) return "La media del grupo 2 es 0: el coeficiente de variación no se puede calcular.";
  r.push(["Coeficiente de variación del grupo 2", B.cv, "pct"]);
  r.push(["Media y desviación del grupo 2", B.m.toLocaleString("es-ES", { maximumFractionDigits: 4 }) + " y " + B.sd.toLocaleString("es-ES", { maximumFractionDigits: 4 }), "texto"]);
  r.push(["¿Cuál es más disperso?", Math.abs(A.cv - B.cv) < 1e-9 ? "Los dos tienen la misma dispersión relativa" : (A.cv > B.cv ? "El grupo 1" : "El grupo 2") + " (en proporción a su media)", "texto"]);
} else if (b.length === 1) {
  r.push(["Grupo 2", "Escribe al menos 2 datos para compararlo", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Fórmula</h2>
<code class="formula">CV = desviación típica / |media| × 100</code>
<p>El coeficiente de variación mide la dispersión en relación con la media, así que no tiene unidades. Sirve para comparar la variabilidad de datos con escalas o unidades distintas: pesos y alturas, precios en euros y en dólares, o un producto barato con uno caro.</p>
<h2>Ejemplo</h2>
<p>Los datos 2, 4, 4, 4, 5, 5, 7 y 9 tienen media 5. La suma de los cuadrados de las desviaciones es 32. Como población, la desviación típica es √(32 / 8) = 2 y el CV es 2 / 5 = <strong>40 %</strong>. Como muestra, la desviación es √(32 / 7) = 2,14 y el CV, 42,76 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Como orientación, un CV por debajo del 15 % indica datos bastante homogéneos, entre el 15 y el 30 % una dispersión moderada, y por encima del 30 % datos muy dispersos, en los que la media representa peor al conjunto. Estos umbrales son orientativos y cambian según el campo. El CV solo tiene sentido con datos de escala de razón (con un cero real, todos positivos): no lo uses con temperaturas en grados o con datos que tienen media cercana a cero.</p>
""",
        "faq": [
            ("¿Uso muestra o población?", "Si tus datos son todos los casos que te interesan, población. Si son una parte con la que quieres sacar conclusiones de un grupo mayor, muestra: es lo más habitual."),
            ("¿Por qué no comparar directamente las desviaciones típicas?", "Porque dependen de la escala: una desviación de 5 kg es mucha en recién nacidos y poca en adultos. El CV divide entre la media y permite comparar."),
            ("¿Puede el coeficiente de variación ser mayor que 100 %?", "Sí, cuando la desviación típica es mayor que la media. Pasa con datos muy dispersos, como ingresos o ventas con algunos valores enormes."),
        ],
        "relacionadas": ["desviacion-tipica", "media-mediana-moda", "percentiles-cuartiles", "puntuacion-z"],
    },
    {
        "slug": "sistema-ecuaciones-3x3",
        "titulo": "Resolver un sistema de 3 ecuaciones con 3 incógnitas",
        "titulo_seo": "Calculadora de sistemas de ecuaciones 3x3 por la regla de Cramer",
        "categoria": "matematicas",
        "descripcion": "Resuelve un sistema de tres ecuaciones lineales con tres incógnitas (x, y, z) por Cramer, con los determinantes y el tipo de sistema.",
        "palabras": ["sistema de ecuaciones 3x3", "sistema 3 ecuaciones 3 incognitas", "regla de cramer 3x3", "resolver sistema lineal", "ecuaciones con x y z", "metodo de gauss"],
        "intro": "Escribe los coeficientes de cada ecuación de la forma a·x + b·y + c·z = d. Si una incógnita no aparece, su coeficiente es 0.",
        "campos": [
            {"id": "a1", "etiqueta": "Ecuación 1: coeficiente de x", "valor": 2, "paso": "any"},
            {"id": "b1", "etiqueta": "Ecuación 1: coeficiente de y", "valor": 1, "paso": "any"},
            {"id": "c1", "etiqueta": "Ecuación 1: coeficiente de z", "valor": -1, "paso": "any"},
            {"id": "d1", "etiqueta": "Ecuación 1: término independiente", "valor": 8, "paso": "any"},
            {"id": "a2", "etiqueta": "Ecuación 2: coeficiente de x", "valor": -3, "paso": "any"},
            {"id": "b2", "etiqueta": "Ecuación 2: coeficiente de y", "valor": -1, "paso": "any"},
            {"id": "c2", "etiqueta": "Ecuación 2: coeficiente de z", "valor": 2, "paso": "any"},
            {"id": "d2", "etiqueta": "Ecuación 2: término independiente", "valor": -11, "paso": "any"},
            {"id": "a3", "etiqueta": "Ecuación 3: coeficiente de x", "valor": -2, "paso": "any"},
            {"id": "b3", "etiqueta": "Ecuación 3: coeficiente de y", "valor": 1, "paso": "any"},
            {"id": "c3", "etiqueta": "Ecuación 3: coeficiente de z", "valor": 2, "paso": "any"},
            {"id": "d3", "etiqueta": "Ecuación 3: término independiente", "valor": -3, "paso": "any"},
        ],
        "calculo": r"""
var M = [[+v.a1, +v.b1, +v.c1, +v.d1], [+v.a2, +v.b2, +v.c2, +v.d2], [+v.a3, +v.b3, +v.c3, +v.d3]];
for (var i = 0; i < 3; i++) for (var j = 0; j < 4; j++) if (!isFinite(M[i][j])) return "Rellena todos los coeficientes (pon 0 si una incógnita no aparece).";
function det(c0, c1, c2) {
  var m = M.map(function (f) { return [f[c0], f[c1], f[c2]]; });
  return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
}
function rango(cols) {
  var m = M.map(function (f) { return cols.map(function (c) { return f[c]; }); }), r = 0;
  var esc = Math.max.apply(null, m.map(function (f) { return Math.max.apply(null, f.map(Math.abs)); })) || 1;
  for (var c = 0; c < cols.length && r < 3; c++) {
    var p = r;
    for (var k = r + 1; k < 3; k++) if (Math.abs(m[k][c]) > Math.abs(m[p][c])) p = k;
    if (Math.abs(m[p][c]) < 1e-10 * esc) continue;
    var t = m[p]; m[p] = m[r]; m[r] = t;
    for (var k2 = 0; k2 < 3; k2++) if (k2 !== r) { var f = m[k2][c] / m[r][c]; for (var q = 0; q < cols.length; q++) m[k2][q] -= f * m[r][q]; }
    r++;
  }
  return r;
}
var D = det(0, 1, 2), Dx = det(3, 1, 2), Dy = det(0, 3, 2), Dz = det(0, 1, 3);
var esc = Math.max.apply(null, M.map(function (f) { return Math.max.apply(null, f.slice(0, 3).map(Math.abs)); })) || 1;
if (Math.abs(D) > 1e-10 * Math.pow(esc, 3)) {
  return [
    ["x", Dx / D, "num"],
    ["y", Dy / D, "num"],
    ["z", Dz / D, "num"],
    ["Tipo de sistema", "Compatible determinado: una única solución", "texto"],
    ["Determinante del sistema (Δ)", D, "num"],
    ["Δx, Δy y Δz", [Dx, Dy, Dz].map(function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); }).join(" · "), "texto"],
  ];
}
var rA = rango([0, 1, 2]), rB = rango([0, 1, 2, 3]);
if (rA === 0 && rB === 0) return [["Tipo de sistema", "Todos los coeficientes son 0: cualquier x, y, z vale", "texto"]];
return [
  ["Tipo de sistema", rA === rB ? "Compatible indeterminado: infinitas soluciones" : "Incompatible: no tiene solución", "texto"],
  ["Determinante del sistema (Δ)", 0, "num"],
  ["Rango de la matriz de coeficientes", rA, "int"],
  ["Rango de la matriz ampliada", rB, "int"],
];
""",
        "explicacion": """
<h2>Regla de Cramer</h2>
<p>Con el sistema escrito como a·x + b·y + c·z = d, se calcula el determinante Δ de la matriz de coeficientes y los determinantes Δx, Δy y Δz, que se obtienen cambiando la columna de x, de y o de z por la de los términos independientes:</p>
<code class="formula">x = Δx / Δ · y = Δy / Δ · z = Δz / Δ</code>
<h2>Ejemplo</h2>
<p>2x + y − z = 8; −3x − y + 2z = −11; −2x + y + 2z = −3. El determinante es Δ = −1, y Δx = −2, Δy = −3, Δz = 1. Así que <strong>x = 2, y = 3, z = −1</strong>. Puedes comprobarlo: 2·2 + 3 − (−1) = 8.</p>
<h2>Si el determinante es 0</h2>
<p>Entonces no hay una solución única. Se comparan los rangos de la matriz de coeficientes y de la matriz ampliada (con la columna de términos independientes), según el teorema de Rouché-Frobenius: si son iguales, el sistema tiene infinitas soluciones; si son distintos, no tiene ninguna.</p>
""",
        "faq": [
            ("¿Y si una ecuación no tiene alguna incógnita?", "Pon 0 en su coeficiente. Por ejemplo, x + 2z = 5 tiene coeficiente de y igual a 0."),
            ("¿Da lo mismo que el método de Gauss?", "Sí: la solución es la misma por Cramer, Gauss, sustitución o reducción. Cramer es cómodo con 3 incógnitas; con muchas más, Gauss es más rápido."),
            ("¿Qué significa sistema compatible indeterminado?", "Que las ecuaciones no son independientes (una se obtiene combinando las otras) y hay infinitas soluciones, que dependen de un parámetro."),
        ],
        "relacionadas": ["sistema-ecuaciones-2x2", "determinante-matriz", "multiplicar-matrices", "ecuacion-primer-grado"],
    },
    {
        "slug": "regla-de-ruffini",
        "titulo": "Calculadora de la regla de Ruffini",
        "titulo_seo": "Regla de Ruffini: dividir un polinomio entre (x − a), cociente, resto y raíces enteras",
        "categoria": "matematicas",
        "descripcion": "Divide un polinomio entre (x − a) con la regla de Ruffini: cociente, resto, valor del polinomio en a y raíces enteras del polinomio.",
        "palabras": ["regla de ruffini", "ruffini", "dividir polinomios", "division de polinomios x-a", "teorema del resto", "raices enteras polinomio", "factorizar polinomio"],
        "intro": "Escribe los coeficientes del polinomio de mayor a menor grado, con 0 en los términos que falten. Por ejemplo, x³ − 6x² + 11x − 6 se escribe 1 -6 11 -6.",
        "campos": [
            {"id": "p", "etiqueta": "Coeficientes del polinomio", "tipo": "texto", "valor": "1 -6 11 -6", "ejemplo": "Por ejemplo: 1 -6 11 -6", "ayuda": "Separados por espacios. Para x³ + 2 escribe 1 0 0 2."},
            {"id": "a", "etiqueta": "Valor de a en (x − a)", "valor": 1, "paso": "any", "ayuda": "Para dividir entre (x + 2), a = −2."},
        ],
        "calculo": r"""
var tr = String(v.p || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; });
var c = tr.map(function (t) { return Number(t.replace(",", ".")); });
for (var i = 0; i < c.length; i++) if (!isFinite(c[i])) return "No entiendo «" + tr[i] + "». Escribe solo los coeficientes separados por espacios.";
while (c.length && c[0] === 0) c.shift();
if (c.length < 2) return "El polinomio tiene que ser al menos de grado 1 (dos coeficientes).";
if (c.length > 21) return "El grado máximo es 20.";
var a = Number(v.a);
if (!isFinite(a)) return "Escribe el valor de a.";
var sup = function (n) { return String(n).split("").map(function (d) { return "⁰¹²³⁴⁵⁶⁷⁸⁹"[+d]; }).join(""); };
var fx = function (x) { return (Math.round(x * 1e6) / 1e6).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
function poli(k) {
  var g = k.length - 1, s = "";
  for (var i = 0; i <= g; i++) {
    var q = k[i], e = g - i;
    if (Math.abs(q) < 1e-12) continue;
    var abs = Math.abs(q), num = (abs === 1 && e > 0) ? "" : fx(abs);
    var term = num + (e > 0 ? "x" + (e > 1 ? sup(e) : "") : "");
    s += s === "" ? (q < 0 ? "−" : "") + term : (q < 0 ? " − " : " + ") + term;
  }
  return s || "0";
}
var fila = [c[0]];
for (var j = 1; j < c.length; j++) fila.push(c[j] + fila[j - 1] * a);
var resto = fila.pop();
var r = [
  ["Cociente", poli(fila), "texto"],
  ["Resto", Math.abs(resto) < 1e-9 ? 0 : resto, "num"],
  ["P(" + fx(a) + ") (teorema del resto)", Math.abs(resto) < 1e-9 ? 0 : resto, "num"],
  ["¿Es (x − a) un factor?", Math.abs(resto) < 1e-9 ? "Sí: a = " + fx(a) + " es raíz del polinomio" : "No: el resto no es 0", "texto"],
  ["Polinomio", poli(c), "texto"],
  ["Fila de Ruffini", fila.concat([resto]).map(fx).join(" | "), "texto"],
];
var enteros = c.every(function (x) { return Math.floor(x) === x && Math.abs(x) < 1e12; });
if (enteros) {
  var d = c.slice(), raices = [];
  while (d.length > 1 && d[d.length - 1] === 0) { raices.push(0); d.pop(); }
  var t = Math.abs(d[d.length - 1]);
  if (d.length > 1 && t <= 1e7) {
    var cand = [];
    for (var q = 1; q * q <= t; q++) if (t % q === 0) { cand.push(q); if (q * q !== t) cand.push(t / q); }
    cand.sort(function (x, y) { return x - y; });
    cand.forEach(function (q) {
      [q, -q].forEach(function (z) {
        var h = d.slice();
        while (h.length > 1) {
          var f = [h[0]];
          for (var u = 1; u < h.length; u++) f.push(h[u] + f[u - 1] * z);
          if (f.pop() !== 0) break;
          raices.push(z); h = f;
        }
        d = h;
      });
    });
  }
  raices.sort(function (x, y) { return x - y; });
  r.push(["Raíces enteras (con su multiplicidad)", raices.length ? raices.join(", ") : "No tiene raíces enteras", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>Se bajan los coeficientes en fila. El primero se copia tal cual; después, cada número de abajo se multiplica por a y se suma al siguiente coeficiente. Los números que quedan abajo son los coeficientes del cociente (un grado menos que el polinomio) y el último es el resto.</p>
<h2>Ejemplo</h2>
<p>Dividir x³ − 6x² + 11x − 6 entre (x − 1). Coeficientes 1, −6, 11, −6. Se baja el 1; 1·1 − 6 = −5; −5·1 + 11 = 6; 6·1 − 6 = 0. El cociente es <strong>x² − 5x + 6</strong> y el resto 0, así que x = 1 es raíz y x³ − 6x² + 11x − 6 = (x − 1)(x² − 5x + 6) = (x − 1)(x − 2)(x − 3).</p>
<h2>Teorema del resto y raíces enteras</h2>
<p>El resto de dividir P(x) entre (x − a) es siempre P(a). Si sale 0, (x − a) es un factor. Cuando los coeficientes son enteros, las raíces enteras tienen que ser divisores del término independiente: la calculadora los prueba todos con Ruffini y te da las que funcionan, repetidas si la raíz es doble o triple.</p>
""",
        "faq": [
            ("¿Cómo divido entre (x + 3)?", "Escribe a = −3, porque x + 3 = x − (−3)."),
            ("¿Qué hago si falta algún término?", "Pon un 0 en su lugar. x⁴ − 16 se escribe 1 0 0 0 -16; si no, la división sale mal."),
            ("¿Sirve para dividir entre (2x − 1)?", "Divide entre (x − 1/2), es decir, a = 0,5, y luego divide el cociente entre 2. El resto es el mismo."),
        ],
        "relacionadas": ["ecuacion-tercer-grado", "ecuacion-segundo-grado", "derivada-polinomio", "descomposicion-factores-primos"],
    },
    {
        "slug": "simplificar-radicales",
        "titulo": "Calculadora para simplificar raíces (radicales)",
        "titulo_seo": "Simplificar radicales: sacar factores fuera de la raíz cuadrada, cúbica o de cualquier índice",
        "categoria": "matematicas",
        "descripcion": "Simplifica una raíz sacando factores fuera del radical (√72 = 6√2), con raíz cuadrada, cúbica o de cualquier índice, y la descomposición.",
        "palabras": ["simplificar radicales", "simplificar raices", "sacar factores de una raiz", "raiz cuadrada simplificada", "extraer factores radical", "radicales", "raiz cubica simplificada"],
        "intro": "Escribe el número de dentro de la raíz y el índice (2 para la cuadrada, 3 para la cúbica). Te damos la raíz simplificada y los pasos.",
        "campos": [
            {"id": "n", "etiqueta": "Número dentro de la raíz (radicando)", "valor": 72, "min": 1, "paso": 1},
            {"id": "k", "etiqueta": "Índice de la raíz", "valor": 2, "min": 2, "max": 20, "paso": 1, "ayuda": "2 = raíz cuadrada, 3 = raíz cúbica."},
            {"id": "c", "etiqueta": "Número que multiplica a la raíz", "valor": 1, "paso": "any", "ayuda": "Déjalo en 1 si la raíz va sola. Para 3√50 escribe 3."},
        ],
        "calculo": r"""
var n = Number(v.n), k = Number(v.k), c = Number(v.c);
if (!(n >= 1) || Math.floor(n) !== n) return "El radicando tiene que ser un número entero positivo.";
if (n > 1e12) return "El radicando máximo es 1.000.000.000.000.";
if (!(k >= 2) || Math.floor(k) !== k || k > 20) return "El índice tiene que ser un entero entre 2 y 20.";
if (!isFinite(c) || c === 0) c = 1;
var x = n, f = [], fuera = 1, dentro = 1;
for (var p = 2; p * p <= x; p++) {
  if (x % p) continue;
  var e = 0;
  while (x % p === 0) { x /= p; e++; }
  f.push([p, e]);
}
if (x > 1) f.push([x, 1]);
var sup = function (m) { return String(m).split("").map(function (d) { return "⁰¹²³⁴⁵⁶⁷⁸⁹"[+d]; }).join(""); };
f.forEach(function (q) { fuera *= Math.pow(q[0], Math.floor(q[1] / k)); dentro *= Math.pow(q[0], q[1] % k); });
var raiz = k === 2 ? "√" : k === 3 ? "∛" : k === 4 ? "∜" : sup(k) + "√";
var fn = function (z) { return z.toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var coef = c * fuera;
var res = dentro === 1 ? fn(coef) : (coef === 1 ? "" : coef === -1 ? "−" : fn(coef)) + raiz + dentro;
var orig = (c === 1 ? "" : fn(c)) + raiz + n;
var desc = f.length ? f.map(function (q) { return q[0] + (q[1] > 1 ? sup(q[1]) : ""); }).join(" · ") : "1";
return [
  ["Raíz simplificada", orig + " = " + res, "texto"],
  ["Factor que sale fuera", fuera, "int"],
  ["Número que queda dentro", dentro, "int"],
  ["Valor decimal", c * Math.pow(n, 1 / k), "num"],
  ["Descomposición en factores primos", n + " = " + desc, "texto"],
  ["¿Es exacta?", dentro === 1 ? "Sí: " + n + " es una potencia " + (k === 2 ? "cuadrada" : k === 3 ? "cúbica" : "de exponente " + k) + " perfecta" : "No: queda " + raiz + dentro + " dentro", "texto"],
];
""",
        "explicacion": """
<h2>Cómo se simplifica una raíz</h2>
<p>Se descompone el radicando en factores primos y se agrupan de k en k, siendo k el índice. Cada grupo completo sale fuera de la raíz como un solo factor; lo que no completa un grupo se queda dentro.</p>
<code class="formula">ᵏ√(aᵏ · b) = a · ᵏ√b</code>
<h2>Ejemplos</h2>
<p><strong>√72</strong>: 72 = 2³ · 3². Con índice 2, de 2³ sale un 2 y queda un 2 dentro; el 3² sale entero. Resultado: 2 · 3 · √2 = <strong>6√2</strong> ≈ 8,4853.</p>
<p><strong>∛54</strong>: 54 = 2 · 3³. Sale el 3 y queda el 2: 3∛2. Si la raíz ya iba multiplicada, como 3√50 = 3 · 5√2, el factor que sale se multiplica por el que había: 15√2.</p>
<h2>Para qué sirve</h2>
<p>Simplificar radicales es necesario para sumar raíces (solo se pueden sumar si queda el mismo radicando: √8 + √18 = 2√2 + 3√2 = 5√2), para racionalizar y para dar resultados exactos en geometría y trigonometría.</p>
""",
        "faq": [
            ("¿Cómo sé si una raíz se puede simplificar?", "Si el radicando tiene algún factor primo repetido tantas veces como el índice (en la cuadrada, un cuadrado como 4, 9, 25…), se puede simplificar. Si no, como √30, ya está en su forma más simple."),
            ("¿Por qué no da directamente el decimal?", "Porque la forma simplificada es exacta y el decimal es una aproximación. También te damos el decimal por si lo necesitas."),
            ("¿Cómo se sacan factores de una raíz cúbica?", "Igual, pero agrupando los factores de 3 en 3: 2⁴ = 2³ · 2, así que ∛16 = 2∛2."),
        ],
        "relacionadas": ["raiz-cuadrada", "descomposicion-factores-primos", "potencias", "fracciones"],
    },
    {
        "slug": "divisores-de-un-numero",
        "titulo": "Calculadora de divisores de un número",
        "titulo_seo": "Todos los divisores de un número, cuántos tiene, su suma y si es perfecto",
        "categoria": "matematicas",
        "descripcion": "Lista todos los divisores de un número, cuántos tiene, cuánto suman y si es primo, perfecto, abundante o deficiente.",
        "palabras": ["divisores de un numero", "calcular divisores", "cuantos divisores tiene", "lista de divisores", "numero perfecto", "numero abundante", "suma de divisores"],
        "intro": "Escribe un número entero positivo y te damos la lista completa de sus divisores, ordenada de menor a mayor.",
        "campos": [
            {"id": "n", "etiqueta": "Número", "valor": 36, "min": 1, "paso": 1},
        ],
        "calculo": r"""
var n = Number(v.n);
if (!(n >= 1) || Math.floor(n) !== n) return "Escribe un número entero positivo.";
if (n > 1e12) return "El máximo es 1.000.000.000.000.";
var pe = [], gr = [];
for (var d = 1; d * d <= n; d++) if (n % d === 0) { pe.push(d); if (d * d !== n) gr.push(n / d); }
var divs = pe.concat(gr.reverse());
var suma = divs.reduce(function (a, b) { return a + b; }, 0), propios = suma - n;
var x = n, f = [];
for (var p = 2; p * p <= x; p++) { if (x % p) continue; var e = 0; while (x % p === 0) { x /= p; e++; } f.push([p, e]); }
if (x > 1) f.push([x, 1]);
var sup = function (m) { return String(m).split("").map(function (c) { return "⁰¹²³⁴⁵⁶⁷⁸⁹"[+c]; }).join(""); };
var fmt = function (z) { return z.toLocaleString("es-ES"); };
var tipo = n === 1 ? "El 1 no es primo ni compuesto" : divs.length === 2 ? "Primo: solo es divisible entre 1 y él mismo" : "Compuesto";
var clase = n === 1 ? "Deficiente" : propios === n ? "Perfecto: la suma de sus divisores propios es igual al número" : propios > n ? "Abundante: sus divisores propios suman más que él (" + fmt(propios) + ")" : "Deficiente: sus divisores propios suman menos que él (" + fmt(propios) + ")";
return [
  ["Número de divisores", divs.length, "int"],
  ["Divisores", divs.length > 2000 ? divs.slice(0, 2000).map(fmt).join(", ") + "…" : divs.map(fmt).join(", "), "texto"],
  ["Suma de todos los divisores", fmt(suma), "texto"],
  ["¿Primo o compuesto?", tipo, "texto"],
  ["Perfecto, abundante o deficiente", clase, "texto"],
  ["Descomposición en factores primos", n === 1 ? "1" : f.map(function (q) { return fmt(q[0]) + (q[1] > 1 ? sup(q[1]) : ""); }).join(" · "), "texto"],
  ["Parejas de divisores", pe.slice(0, 60).map(function (a) { return fmt(a) + " × " + fmt(n / a); }).join(" · ") + (pe.length > 60 ? "…" : ""), "texto"],
];
""",
        "explicacion": """
<h2>Cómo se buscan los divisores</h2>
<p>Un divisor de n es un número que lo divide sin dejar resto. Basta con probar desde 1 hasta √n: cada vez que d divide a n, también lo hace n / d, así que los divisores salen por parejas. Para 36: 1 × 36, 2 × 18, 3 × 12, 4 × 9 y 6 × 6.</p>
<h2>Cuántos divisores tiene</h2>
<p>Si la descomposición en factores primos es n = p<sup>a</sup> · q<sup>b</sup> · r<sup>c</sup>…, el número de divisores es:</p>
<code class="formula">(a + 1) · (b + 1) · (c + 1) · …</code>
<p>36 = 2² · 3², así que tiene (2 + 1) · (2 + 1) = <strong>9 divisores</strong>: 1, 2, 3, 4, 6, 9, 12, 18 y 36. Suman 91.</p>
<h2>Perfectos, abundantes y deficientes</h2>
<p>Se comparan los divisores propios (todos menos el propio número) con el número. Si suman exactamente lo mismo, el número es perfecto, como 6 = 1 + 2 + 3 o 28. Si suman más, es abundante (los de 36 suman 55); si suman menos, deficiente, como todos los primos.</p>
""",
        "faq": [
            ("¿El 1 y el propio número son divisores?", "Sí, todo número es divisible entre 1 y entre sí mismo. Los demás se llaman divisores propios o no triviales, según el libro."),
            ("¿Qué número de menos de 100 tiene más divisores?", "60, 72, 84, 90 y 96 empatan con 12 divisores cada uno."),
            ("¿Cuáles son los números perfectos?", "Los primeros son 6, 28, 496 y 8.128. Son muy escasos: solo se conocen unas pocas decenas."),
        ],
        "relacionadas": ["descomposicion-factores-primos", "mcd-mcm", "numeros-primos", "division-con-resto"],
    },
    {
        "slug": "binomio-newton",
        "titulo": "Calculadora del binomio de Newton",
        "titulo_seo": "Binomio de Newton: desarrollo de (a + b)^n con el triángulo de Pascal y el término k",
        "categoria": "matematicas",
        "descripcion": "Desarrolla (a + b)^n o (p·x + q)^n con el binomio de Newton: todos los términos, coeficientes del triángulo de Pascal y el término que pidas.",
        "palabras": ["binomio de newton", "desarrollo binomio", "triangulo de pascal", "coeficientes binomiales", "termino general binomio", "(a+b)^n", "potencia de un binomio"],
        "intro": "Elige si quieres el desarrollo con letras, (a + b)ⁿ, o con números, como (2x + 3)ⁿ, y escribe el exponente.",
        "campos": [
            {"id": "modo", "etiqueta": "Tipo de binomio", "tipo": "opciones", "valor": "num", "opciones": [("num", "Con números: (p·x + q)ⁿ"), ("sim", "Con letras: (a + b)ⁿ")]},
            {"id": "p", "etiqueta": "Coeficiente de x (p)", "valor": 2, "paso": "any", "segun": {"modo": {"num": "Coeficiente de x (p)", "sim": None}}},
            {"id": "q", "etiqueta": "Término sin x (q)", "valor": 3, "paso": "any", "ayuda": "Para (2x − 3) escribe −3.", "segun": {"modo": {"num": "Término sin x (q)", "sim": None}}},
            {"id": "n", "etiqueta": "Exponente (n)", "valor": 3, "min": 0, "max": 40, "paso": 1},
            {"id": "k", "etiqueta": "Término que quieres ver (posición)", "valor": 2, "min": 1, "paso": 1, "ayuda": "El primer término es la posición 1."},
        ],
        "calculo": r"""
var n = Number(v.n), k = Number(v.k);
if (!(n >= 0) || Math.floor(n) !== n || n > 40) return "El exponente tiene que ser un entero entre 0 y 40.";
var C = [BigInt(1)];
for (var i = 1; i <= n; i++) C.push(C[i - 1] * BigInt(n - i + 1) / BigInt(i));
var sup = function (m) { return String(m).split("").map(function (d) { return "⁰¹²³⁴⁵⁶⁷⁸⁹"[+d]; }).join(""); };
var pot = function (l, e) { return e === 0 ? "" : e === 1 ? l : l + sup(e); };
var gr = function (s) { return s.replace(/\B(?=(\d{3})+(?!\d))/g, "."); };
var terms = [], r = [];
if (v.modo === "sim") {
  for (var j = 0; j <= n; j++) {
    var cs = C[j] === BigInt(1) ? "" : gr(C[j].toString());
    var t = cs + pot("a", n - j) + pot("b", j);
    terms.push(t === "" ? "1" : t);
  }
  r.push(["(a + b)" + sup(n), terms.join(" + "), "texto"]);
} else {
  var p = Number(v.p), q = Number(v.q);
  if (!isFinite(p) || !isFinite(q)) return "Escribe los dos números del binomio.";
  var ent = Math.floor(p) === p && Math.floor(q) === q && Math.abs(p) < 1e6 && Math.abs(q) < 1e6;
  var co = [];
  for (var j2 = 0; j2 <= n; j2++) {
    if (ent) { var bp = BigInt(p), bq = BigInt(q), x = C[j2]; for (var u = 0; u < n - j2; u++) x *= bp; for (var w = 0; w < j2; w++) x *= bq; co.push(x); }
    else co.push(Number(C[j2]) * Math.pow(p, n - j2) * Math.pow(q, j2));
  }
  var txt = function (z) { return ent ? gr((z < 0 ? -z : z).toString()) : Math.abs(z).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
  var neg = function (z) { return ent ? z < BigInt(0) : z < 0; };
  var cero = function (z) { return ent ? z === BigInt(0) : Math.abs(z) < 1e-15; };
  var s = "";
  for (var j3 = 0; j3 <= n; j3++) {
    var z = co[j3], e = n - j3;
    if (cero(z)) continue;
    var num = txt(z), uno = num === "1" && e > 0;
    var term = (uno ? "" : num) + pot("x", e);
    s += s === "" ? (neg(z) ? "−" : "") + term : (neg(z) ? " − " : " + ") + term;
  }
  var fp = function (z) { return z.toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
  r.push(["(" + (p === 1 ? "" : p === -1 ? "−" : fp(p)) + "x " + (q < 0 ? "− " : "+ ") + fp(Math.abs(q)) + ")" + sup(n), s || "0", "texto"]);
  r.push(["Suma de los coeficientes (valor en x = 1)", ent ? gr(co.reduce(function (a, b) { return a + b; }, BigInt(0)).toString()).replace(/^-/, "−") : fp(Math.pow(p + q, n)), "texto"]);
}
r.push(["Fila " + n + " del triángulo de Pascal", C.map(function (c) { return gr(c.toString()); }).join(" "), "texto"]);
r.push(["Número de términos", n + 1, "int"]);
if (k >= 1 && k <= n + 1 && Math.floor(k) === k) {
  var j4 = k - 1;
  var gen = "C(" + n + ", " + j4 + ") = " + gr(C[j4].toString());
  if (v.modo === "sim") r.push(["Término " + k, terms[j4] + "  (" + gen + ")", "texto"]);
  else { var z4 = co[j4]; r.push(["Término " + k, (neg(z4) ? "−" : "") + (txt(z4) === "1" && n - j4 > 0 ? "" : txt(z4)) + pot("x", n - j4) + "  (" + gen + ")", "texto"]); }
} else r.push(["Término " + k, "La posición tiene que estar entre 1 y " + (n + 1), "texto"]);
return r;
""",
        "explicacion": """
<h2>Fórmula del binomio de Newton</h2>
<code class="formula">(a + b)ⁿ = Σ C(n, k) · aⁿ⁻ᵏ · bᵏ, con k de 0 a n</code>
<p>C(n, k) = n! / (k! (n − k)!) son los coeficientes binomiales, que forman la fila n del triángulo de Pascal. El término que ocupa la posición k + 1 es C(n, k) · aⁿ⁻ᵏ · bᵏ: el exponente de a baja de uno en uno y el de b sube.</p>
<h2>Ejemplos</h2>
<p>(a + b)³ = a³ + 3a²b + 3ab² + b³, con los coeficientes 1 3 3 1 de la fila 3 del triángulo.</p>
<p>(2x + 3)³ = (2x)³ + 3 · (2x)² · 3 + 3 · 2x · 3² + 3³ = <strong>8x³ + 36x² + 54x + 27</strong>. La suma de los coeficientes es 125 = (2 + 3)³.</p>
<h2>Con una resta</h2>
<p>Para (a − b)ⁿ, los signos se alternan: (x − 1)⁴ = x⁴ − 4x³ + 6x² − 4x + 1. En la calculadora, escribe el término sin x en negativo.</p>
""",
        "faq": [
            ("¿Cómo se construye el triángulo de Pascal?", "Cada fila empieza y acaba en 1, y cada número del interior es la suma de los dos que tiene encima. Fila 4: 1 4 6 4 1."),
            ("¿Cuántos términos tiene el desarrollo?", "Siempre n + 1. (a + b)⁵ tiene 6 términos."),
            ("¿Cómo calculo un término sin desarrollarlo entero?", "Con el término general: el que ocupa la posición k + 1 es C(n, k) · aⁿ⁻ᵏ · bᵏ. Escribe la posición en la calculadora y te lo da directamente."),
        ],
        "relacionadas": ["combinaciones-permutaciones", "factorial", "potencias", "distribucion-binomial"],
    },
    {
        "slug": "esperanza-matematica",
        "titulo": "Calculadora de esperanza matemática",
        "titulo_seo": "Esperanza matemática, varianza y desviación típica de una variable aleatoria discreta",
        "categoria": "matematicas",
        "descripcion": "Calcula la esperanza (valor esperado), la varianza y la desviación típica de una variable aleatoria discreta a partir de sus valores y probabilidades.",
        "palabras": ["esperanza matematica", "valor esperado", "variable aleatoria discreta", "varianza variable aleatoria", "media de una distribucion", "esperanza de un juego", "funcion de probabilidad"],
        "intro": "Escribe cada valor y su probabilidad separados por un espacio, y cada pareja separada por punto y coma. Las probabilidades pueden ir en tanto por uno o en porcentaje.",
        "campos": [
            {"id": "datos", "etiqueta": "Valores y probabilidades", "tipo": "texto", "valor": "0 0,1; 1 0,3; 2 0,4; 3 0,2", "ejemplo": "Por ejemplo: 0 0,1; 1 0,3; 2 0,4; 3 0,2", "ayuda": "Para un juego en el que ganas 10 con probabilidad 0,25 y pierdes 5 con 0,75: 10 0,25; -5 0,75."},
        ],
        "calculo": r"""
var pares = String(v.datos || "").split(/[;\n]+/), xs = [], ps = [];
for (var i = 0; i < pares.length; i++) {
  var t = pares[i].trim();
  if (t === "") continue;
  var tr = t.split(/\s+/);
  if (tr.length !== 2) return "En «" + t + "» tiene que haber un valor y una probabilidad separados por un espacio.";
  var x = Number(tr[0].replace(",", ".")), p = Number(tr[1].replace(",", ".").replace("%", ""));
  if (!isFinite(x) || !isFinite(p)) return "No entiendo «" + t + "».";
  if (p < 0) return "Las probabilidades no pueden ser negativas.";
  xs.push(x); ps.push(p);
}
if (xs.length === 0) return "Escribe al menos un valor con su probabilidad.";
var s = ps.reduce(function (a, b) { return a + b; }, 0);
var esc = Math.abs(s - 1) < 1e-6 ? 1 : Math.abs(s - 100) < 1e-4 ? 100 : 0;
if (!esc) return "Las probabilidades suman " + s.toLocaleString("es-ES", { maximumFractionDigits: 6 }) + ": tienen que sumar 1 (o 100 si las escribes en %).";
ps = ps.map(function (p) { return p / esc; });
var E = 0, E2 = 0;
for (var j = 0; j < xs.length; j++) { E += xs[j] * ps[j]; E2 += xs[j] * xs[j] * ps[j]; }
var V = Math.max(0, E2 - E * E);
var imax = 0;
for (var k = 1; k < ps.length; k++) if (ps[k] > ps[imax]) imax = k;
var f = function (z) { return z.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
return [
  ["Esperanza matemática E(X)", E, "num"],
  ["Varianza", V, "num"],
  ["Desviación típica", Math.sqrt(V), "num"],
  ["E(X²)", E2, "num"],
  ["Valor más probable", f(xs[imax]) + " (" + f(ps[imax] * 100) + " %)", "texto"],
  ["Si es un juego", Math.abs(E) < 1e-12 ? "Juego justo: a la larga ni ganas ni pierdes" : E > 0 ? "Favorable: a la larga ganas " + f(E) + " de media por partida" : "Desfavorable: a la larga pierdes " + f(-E) + " de media por partida", "texto"],
];
""",
        "explicacion": """
<h2>Fórmulas</h2>
<code class="formula">E(X) = Σ xᵢ · pᵢ · Var(X) = Σ xᵢ² · pᵢ − E(X)²</code>
<p>La esperanza es la media ponderada de los valores, usando las probabilidades como pesos: lo que obtendrías de media si repitieras el experimento muchísimas veces. La varianza mide cuánto se alejan los resultados de esa media, y la desviación típica es su raíz cuadrada.</p>
<h2>Ejemplo</h2>
<p>Una variable toma los valores 0, 1, 2 y 3 con probabilidades 0,1, 0,3, 0,4 y 0,2. E(X) = 0 · 0,1 + 1 · 0,3 + 2 · 0,4 + 3 · 0,2 = <strong>1,7</strong>. E(X²) = 0 + 0,3 + 1,6 + 1,8 = 3,7, así que la varianza es 3,7 − 1,7² = 0,81 y la desviación típica, 0,9.</p>
<h2>Juegos y apuestas</h2>
<p>Si los valores son lo que ganas (en positivo) o pierdes (en negativo), la esperanza dice si el juego te conviene a la larga. Una ruleta europea que paga 35 a 1 a un número tiene esperanza 35 · 1/37 − 1 · 36/37 = −0,027: pierdes de media 2,7 céntimos por cada euro apostado.</p>
""",
        "faq": [
            ("¿La esperanza tiene que ser uno de los valores posibles?", "No. Si lanzas un dado, la esperanza es 3,5, aunque nunca saldrá ese número: es la media a largo plazo."),
            ("¿Qué hago si las probabilidades no suman 1?", "Revisa que no falte ningún valor. Si las tienes en porcentaje, tienen que sumar 100. La calculadora acepta las dos formas."),
            ("¿Y para una variable continua?", "Se usa una integral en lugar de la suma. Para la normal, la esperanza es su media μ; tienes la calculadora de la distribución normal."),
        ],
        "relacionadas": ["probabilidad", "media-ponderada", "distribucion-binomial", "desviacion-tipica"],
    },
    {
        "slug": "tabla-frecuencias-agrupados",
        "titulo": "Media, mediana y moda de datos agrupados en intervalos",
        "titulo_seo": "Calculadora de datos agrupados: media, mediana, moda, cuartiles y desviación típica por intervalos",
        "categoria": "matematicas",
        "descripcion": "Calcula la media, la mediana, la moda, los cuartiles y la desviación típica de datos agrupados en intervalos, con la tabla de frecuencias.",
        "palabras": ["datos agrupados", "media datos agrupados", "mediana datos agrupados", "moda datos agrupados", "tabla de frecuencias intervalos", "marca de clase", "frecuencia acumulada"],
        "intro": "Escribe cada intervalo con su límite inferior, su límite superior y su frecuencia (cuántos datos hay), separados por espacios. Separa los intervalos con punto y coma.",
        "campos": [
            {"id": "datos", "etiqueta": "Intervalos y frecuencias", "tipo": "texto", "valor": "0 10 5; 10 20 8; 20 30 12; 30 40 4; 40 50 1", "ejemplo": "Por ejemplo: 0 10 5; 10 20 8; 20 30 12", "ayuda": "Ordenados de menor a mayor. «0 10 5» significa: 5 datos entre 0 y 10."},
        ],
        "calculo": r"""
var filas = String(v.datos || "").split(/[;\n]+/), I = [];
for (var i = 0; i < filas.length; i++) {
  var t = filas[i].trim();
  if (t === "") continue;
  var tr = t.split(/\s+/).map(function (z) { return Number(z.replace(",", ".")); });
  if (tr.length !== 3 || !tr.every(isFinite)) return "En «" + t + "» tiene que haber tres números: límite inferior, límite superior y frecuencia.";
  if (!(tr[1] > tr[0])) return "En «" + t + "» el límite superior tiene que ser mayor que el inferior.";
  if (tr[2] < 0) return "Las frecuencias no pueden ser negativas.";
  I.push({ a: tr[0], b: tr[1], f: tr[2], x: (tr[0] + tr[1]) / 2 });
}
if (I.length < 2) return "Escribe al menos dos intervalos.";
for (var j = 1; j < I.length; j++) if (I[j].a < I[j - 1].b - 1e-9) return "Los intervalos tienen que ir ordenados y sin solaparse.";
var N = I.reduce(function (s, c) { return s + c.f; }, 0);
if (!(N > 0)) return "La suma de las frecuencias tiene que ser mayor que 0.";
var media = I.reduce(function (s, c) { return s + c.x * c.f; }, 0) / N;
var sc = I.reduce(function (s, c) { return s + c.f * (c.x - media) * (c.x - media); }, 0);
var acum = 0;
I.forEach(function (c) { c.F0 = acum; acum += c.f; c.F = acum; });
function cuantil(q) {
  var pos = q * N;
  for (var k = 0; k < I.length; k++) if (I[k].F >= pos && I[k].f > 0) return I[k].a + (pos - I[k].F0) / I[k].f * (I[k].b - I[k].a);
  return I[I.length - 1].b;
}
var m = 0;
for (var k2 = 1; k2 < I.length; k2++) if (I[k2].f > I[m].f) m = k2;
var d1 = I[m].f - (m > 0 ? I[m - 1].f : 0), d2 = I[m].f - (m < I.length - 1 ? I[m + 1].f : 0);
var moda = d1 + d2 > 0 ? I[m].a + d1 / (d1 + d2) * (I[m].b - I[m].a) : I[m].x;
var f = function (z) { return z.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
return [
  ["Media", media, "num"],
  ["Mediana", cuantil(0.5), "num"],
  ["Moda", moda, "num"],
  ["Intervalo modal", "[" + f(I[m].a) + ", " + f(I[m].b) + ")", "texto"],
  ["Primer y tercer cuartil (Q1 y Q3)", f(cuantil(0.25)) + " y " + f(cuantil(0.75)), "texto"],
  ["Desviación típica (población)", Math.sqrt(sc / N), "num"],
  ["Desviación típica (muestra)", N > 1 ? Math.sqrt(sc / (N - 1)) : 0, "num"],
  ["Número total de datos (N)", N, "num"],
  ["Tabla: marca de clase, frecuencia, acumulada y %", I.map(function (c) { return f(c.x) + ": " + f(c.f) + " · " + f(c.F) + " · " + f(c.f / N * 100) + " %"; }).join("  |  "), "texto"],
];
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p>Cuando los datos están agrupados se usa la <strong>marca de clase</strong> (el punto medio de cada intervalo, xᵢ) como representante de todos los datos del intervalo.</p>
<code class="formula">media = Σ xᵢ · fᵢ / N</code>
<code class="formula">mediana = Lᵢ + (N/2 − Fᵢ₋₁) / fᵢ · a</code>
<code class="formula">moda = Lᵢ + d₁ / (d₁ + d₂) · a</code>
<p>Lᵢ es el límite inferior del intervalo que contiene la mediana (el primero cuya frecuencia acumulada llega a N/2), Fᵢ₋₁ la frecuencia acumulada hasta el anterior, fᵢ su frecuencia y a su amplitud. En la moda, d₁ y d₂ son las diferencias entre la frecuencia del intervalo modal y las de los intervalos de antes y de después. Los cuartiles se calculan como la mediana, con N/4 y 3N/4.</p>
<h2>Ejemplo</h2>
<p>Con 5, 8, 12, 4 y 1 datos en los intervalos de 0 a 50 de 10 en 10 (N = 30), las marcas son 5, 15, 25, 35 y 45. Media = 630 / 30 = <strong>21</strong>. La mediana cae en [20, 30): 20 + (15 − 13) / 12 · 10 = 21,67. La moda: 20 + 4 / (4 + 8) · 10 = 23,33. La desviación típica de la población es √(3.120 / 30) = 10,2.</p>
<p>Los resultados son aproximados: suponen que los datos están repartidos de forma uniforme dentro de cada intervalo. La fórmula de la moda da el mejor resultado cuando todos los intervalos tienen la misma amplitud.</p>
""",
        "faq": [
            ("¿Qué es la marca de clase?", "El punto medio del intervalo: (límite inferior + límite superior) / 2. En [10, 20) es 15."),
            ("¿Por qué la media no coincide con la de los datos originales?", "Porque al agrupar se pierde información y cada dato se sustituye por la marca de su intervalo. La diferencia suele ser pequeña."),
            ("¿Qué hago con intervalos de distinta amplitud?", "La media, la mediana y los cuartiles funcionan igual. Para la moda, lo correcto sería usar la densidad de frecuencia (frecuencia / amplitud), así que tómala como orientativa."),
        ],
        "relacionadas": ["media-mediana-moda", "percentiles-cuartiles", "desviacion-tipica", "coeficiente-variacion"],
    },
    {
        "slug": "prueba-t-student",
        "titulo": "Calculadora de la prueba t de Student",
        "titulo_seo": "Prueba t de Student para comparar dos medias: independientes, Welch o pareadas, con valor p",
        "categoria": "matematicas",
        "descripcion": "Compara las medias de dos grupos con la prueba t de Student: estadístico t, grados de libertad, valor p y si la diferencia es significativa.",
        "palabras": ["prueba t de student", "t de student", "comparar dos medias", "test t", "t de welch", "muestras pareadas", "valor p t student"],
        "intro": "Pega los datos de cada grupo separados por espacios. Elige si los grupos son independientes (personas distintas) o pareados (las mismas personas antes y después).",
        "campos": [
            {"id": "a", "etiqueta": "Datos del grupo 1", "tipo": "texto", "valor": "5,1 4,9 5,6 5,8 6,0 5,5 5,3", "ejemplo": "Por ejemplo: 5,1 4,9 5,6 5,8"},
            {"id": "b", "etiqueta": "Datos del grupo 2", "tipo": "texto", "valor": "4,8 4,5 5,0 4,7 5,2 4,6 4,9", "ejemplo": "Por ejemplo: 4,8 4,5 5,0 4,7"},
            {"id": "t", "etiqueta": "Tipo de prueba", "tipo": "opciones", "valor": "welch", "opciones": [("welch", "Independientes, sin suponer varianzas iguales (Welch)"), ("igual", "Independientes, con varianzas iguales (Student clásica)"), ("par", "Pareadas: mismos casos medidos dos veces")]},
        ],
        "calculo": r"""
function leer(txt) {
  var tr = String(txt || "").trim().split(/[\s;]+/), xs = [];
  for (var i = 0; i < tr.length; i++) {
    if (tr[i] === "") continue;
    var n = Number(tr[i].replace(",", "."));
    if (!isFinite(n)) return "No entiendo «" + tr[i] + "». Escribe solo números separados por espacios.";
    xs.push(n);
  }
  return xs;
}
function lg(x) {
  var c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
  var y = x, t = x + 5.5; t -= (x + 0.5) * Math.log(t);
  var s = 1.000000000190015;
  for (var j = 0; j < 6; j++) s += c[j] / ++y;
  return -t + Math.log(2.5066282746310005 * s / x);
}
function cf(a, b, x) {
  var qab = a + b, qap = a + 1, qam = a - 1, c = 1, d = 1 - qab * x / qap;
  if (Math.abs(d) < 1e-300) d = 1e-300;
  d = 1 / d; var h = d;
  for (var m = 1; m <= 300; m++) {
    var m2 = 2 * m, aa = m * (b - m) * x / ((qam + m2) * (a + m2));
    d = 1 + aa * d; if (Math.abs(d) < 1e-300) d = 1e-300; c = 1 + aa / c; if (Math.abs(c) < 1e-300) c = 1e-300; d = 1 / d; h *= d * c;
    aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2));
    d = 1 + aa * d; if (Math.abs(d) < 1e-300) d = 1e-300; c = 1 + aa / c; if (Math.abs(c) < 1e-300) c = 1e-300; d = 1 / d;
    var del = d * c; h *= del;
    if (Math.abs(del - 1) < 1e-12) break;
  }
  return h;
}
function ibeta(a, b, x) {
  if (x <= 0) return 0; if (x >= 1) return 1;
  var bt = Math.exp(lg(a + b) - lg(a) - lg(b) + a * Math.log(x) + b * Math.log(1 - x));
  return x < (a + 1) / (a + b + 2) ? bt * cf(a, b, x) / a : 1 - bt * cf(b, a, 1 - x) / b;
}
function est(xs) {
  var n = xs.length, m = xs.reduce(function (s, x) { return s + x; }, 0) / n;
  var v2 = xs.reduce(function (s, x) { return s + (x - m) * (x - m); }, 0) / (n - 1);
  return { n: n, m: m, v: v2 };
}
var a = leer(v.a), b = leer(v.b);
if (typeof a === "string") return a;
if (typeof b === "string") return b;
if (a.length < 2 || b.length < 2) return "Cada grupo necesita al menos 2 datos.";
var t, gl, dif, se;
if (v.t === "par") {
  if (a.length !== b.length) return "En la prueba pareada los dos grupos tienen que tener los mismos datos (" + a.length + " y " + b.length + ").";
  var d = est(a.map(function (x, i) { return x - b[i]; }));
  dif = d.m; se = Math.sqrt(d.v / d.n); gl = d.n - 1;
} else {
  var A = est(a), B = est(b);
  dif = A.m - B.m;
  if (v.t === "igual") {
    gl = A.n + B.n - 2;
    var sp = ((A.n - 1) * A.v + (B.n - 1) * B.v) / gl;
    se = Math.sqrt(sp * (1 / A.n + 1 / B.n));
  } else {
    var qa = A.v / A.n, qb = B.v / B.n;
    se = Math.sqrt(qa + qb);
    gl = (qa + qb) * (qa + qb) / (qa * qa / (A.n - 1) + qb * qb / (B.n - 1));
  }
}
if (!(se > 0)) return "Los datos no tienen ninguna variación: la prueba t no se puede calcular.";
t = dif / se;
var p = ibeta(gl / 2, 0.5, gl / (gl + t * t));
var ma = a.reduce(function (s, x) { return s + x; }, 0) / a.length, mb = b.reduce(function (s, x) { return s + x; }, 0) / b.length;
var fp = function (x) { return x < 0.0001 ? "< 0,0001" : x.toFixed(4).replace(".", ","); };
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
return [
  ["Estadístico t", t, "num"],
  ["Valor p (dos colas)", fp(p), "texto"],
  ["Conclusión (nivel del 5 %)", p < 0.05 ? "Diferencia significativa entre las medias" : "No significativa: no hay pruebas de que las medias sean distintas", "texto"],
  ["Grados de libertad", f(gl), "texto"],
  ["Media del grupo 1 y del grupo 2", f(ma) + " y " + f(mb), "texto"],
  ["Diferencia de medias", dif, "num"],
  ["Error típico de la diferencia", se, "num"],
  ["Valor p de una cola", fp(p / 2), "texto"],
];
""",
        "explicacion": """
<h2>Fórmulas</h2>
<code class="formula">t = (media₁ − media₂) / error típico</code>
<p>En la prueba de <strong>Welch</strong>, el error típico es √(s₁²/n₁ + s₂²/n₂) y los grados de libertad se calculan con la fórmula de Welch-Satterthwaite (pueden tener decimales). En la <strong>t de Student clásica</strong> se combina la varianza de los dos grupos, s² = [(n₁ − 1)s₁² + (n₂ − 1)s₂²] / (n₁ + n₂ − 2), y hay n₁ + n₂ − 2 grados de libertad. En la <strong>pareada</strong> se restan los datos de dos en dos y se comprueba si la media de las diferencias es 0, con n − 1 grados de libertad.</p>
<p>El valor p sale de la distribución t con esos grados de libertad: es la probabilidad de ver una diferencia igual o mayor por puro azar si en realidad las medias fueran iguales.</p>
<h2>Ejemplo</h2>
<p>Grupo 1: 5,1 4,9 5,6 5,8 6,0 5,5 5,3 (media 5,457). Grupo 2: 4,8 4,5 5,0 4,7 5,2 4,6 4,9 (media 4,814). La diferencia es 0,643 y con Welch t = 3,73 con 10,05 grados de libertad, y un valor p de 0,0039: la diferencia es <strong>significativa</strong>.</p>
<h2>Cuándo usar cada una</h2>
<p>Usa la pareada cuando cada dato del grupo 1 va emparejado con uno del grupo 2 (la misma persona antes y después, el mismo coche con dos neumáticos). Si los grupos son independientes, Welch es la opción más segura y es la que recomiendan hoy muchos estadísticos; la clásica solo es correcta si las varianzas son parecidas. La prueba supone datos aproximadamente normales, algo que importa menos cuanto más grandes son los grupos.</p>
""",
        "faq": [
            ("¿Qué significa un valor p menor que 0,05?", "Que si las medias fueran iguales sería raro (menos de un 5 % de probabilidad) ver una diferencia tan grande. Se dice que la diferencia es estadísticamente significativa, lo que no quiere decir que sea grande o importante."),
            ("¿Uso una cola o dos?", "Dos colas si te vale una diferencia en cualquier sentido, que es lo habitual. Una cola solo si antes de mirar los datos ya habías decidido que solo te interesaba un sentido."),
            ("¿Y si tengo más de dos grupos?", "Entonces se usa el análisis de la varianza (ANOVA). Hacer muchas pruebas t de dos en dos aumenta la probabilidad de un falso positivo."),
        ],
        "relacionadas": ["intervalo-confianza-media", "prueba-chi-cuadrado", "desviacion-tipica", "tamano-muestra"],
    },
    {
        "slug": "circunferencia-tres-puntos",
        "titulo": "Ecuación de la circunferencia que pasa por tres puntos",
        "titulo_seo": "Calcular la circunferencia que pasa por tres puntos: centro, radio y ecuación",
        "categoria": "matematicas",
        "descripcion": "Calcula el centro, el radio y la ecuación (reducida y general) de la circunferencia que pasa por tres puntos del plano.",
        "palabras": ["circunferencia que pasa por tres puntos", "ecuacion de la circunferencia", "centro y radio circunferencia", "circunferencia tres puntos", "circuncentro", "ecuacion general circunferencia"],
        "intro": "Escribe las coordenadas de los tres puntos. Te damos el centro, el radio y la ecuación de la única circunferencia que pasa por los tres.",
        "campos": [
            {"id": "x1", "etiqueta": "Punto A: coordenada x", "valor": 0, "paso": "any"},
            {"id": "y1", "etiqueta": "Punto A: coordenada y", "valor": 0, "paso": "any"},
            {"id": "x2", "etiqueta": "Punto B: coordenada x", "valor": 4, "paso": "any"},
            {"id": "y2", "etiqueta": "Punto B: coordenada y", "valor": 0, "paso": "any"},
            {"id": "x3", "etiqueta": "Punto C: coordenada x", "valor": 0, "paso": "any"},
            {"id": "y3", "etiqueta": "Punto C: coordenada y", "valor": 2, "paso": "any"},
        ],
        "calculo": r"""
var x1 = +v.x1, y1 = +v.y1, x2 = +v.x2, y2 = +v.y2, x3 = +v.x3, y3 = +v.y3;
if (![x1, y1, x2, y2, x3, y3].every(isFinite)) return "Escribe las seis coordenadas.";
var D = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2));
var esc = Math.max(1, Math.abs(x1), Math.abs(y1), Math.abs(x2), Math.abs(y2), Math.abs(x3), Math.abs(y3));
if (Math.abs(D) < 1e-12 * esc * esc) return "Los tres puntos están alineados (o hay dos iguales): no hay ninguna circunferencia que pase por los tres.";
var s1 = x1 * x1 + y1 * y1, s2 = x2 * x2 + y2 * y2, s3 = x3 * x3 + y3 * y3;
var a = (s1 * (y2 - y3) + s2 * (y3 - y1) + s3 * (y1 - y2)) / D;
var b = (s1 * (x3 - x2) + s2 * (x1 - x3) + s3 * (x2 - x1)) / D;
var r2 = (x1 - a) * (x1 - a) + (y1 - b) * (y1 - b), r = Math.sqrt(r2);
var cl = function (z) { var q = Math.round(z * 1e6) / 1e6; return q === 0 ? 0 : q; };
var f = function (z) { return cl(z).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var par = function (l, c) { c = cl(c); return c === 0 ? l + "²" : "(" + l + (c > 0 ? " − " : " + ") + f(Math.abs(c)) + ")²"; };
var E = -2 * a, F = -2 * b, G = a * a + b * b - r2;
var term = function (c, l) { c = cl(c); if (c === 0) return ""; return (c > 0 ? " + " : " − ") + (Math.abs(c) === 1 && l ? "" : f(Math.abs(c))) + l; };
return [
  ["Centro", "(" + f(a) + ", " + f(b) + ")", "texto"],
  ["Radio", r, "num"],
  ["Ecuación reducida", par("x", a) + " + " + par("y", b) + " = " + f(r2), "texto"],
  ["Ecuación general", "x² + y²" + term(E, "x") + term(F, "y") + term(G, "") + " = 0", "texto"],
  ["Longitud de la circunferencia", 2 * Math.PI * r, "num"],
  ["Área del círculo", Math.PI * r2, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El centro de la circunferencia está a la misma distancia de los tres puntos, así que es el punto donde se cortan las mediatrices de los segmentos AB y BC (el <strong>circuncentro</strong> del triángulo ABC). El radio es la distancia del centro a cualquiera de los puntos.</p>
<code class="formula">(x − a)² + (y − b)² = r²  ⟺  x² + y² + Dx + Ey + F = 0</code>
<p>con D = −2a, E = −2b y F = a² + b² − r². La calculadora resuelve el sistema que sale de sustituir los tres puntos en la ecuación general.</p>
<h2>Ejemplo</h2>
<p>Con A(0, 0), B(4, 0) y C(0, 2): la mediatriz de AB es x = 2 y la de AC es y = 1, así que el centro es <strong>(2, 1)</strong> y el radio √(2² + 1²) = √5 ≈ 2,236. Ecuación: (x − 2)² + (y − 1)² = 5, o x² + y² − 4x − 2y = 0.</p>
<p>Si los tres puntos están alineados no existe ninguna circunferencia que pase por ellos: las mediatrices son paralelas y no se cortan.</p>
""",
        "faq": [
            ("¿Siempre hay una circunferencia que pase por tres puntos?", "Sí, y solo una, siempre que los tres puntos no estén en línea recta."),
            ("¿Cómo saco el centro y el radio de la ecuación general?", "De x² + y² + Dx + Ey + F = 0: el centro es (−D/2, −E/2) y el radio, √(D²/4 + E²/4 − F)."),
            ("¿Para qué sirve en la vida real?", "Para encontrar el centro de un arco o de una pieza redonda de la que solo tienes un trozo, por ejemplo, para hacer una rueda, una mesa o una plantilla."),
        ],
        "relacionadas": ["distancia-entre-dos-puntos", "ecuacion-de-la-recta", "arco-sector-circular", "area-figuras"],
    },
    {
        "slug": "distancia-punto-recta",
        "titulo": "Calculadora de la distancia de un punto a una recta",
        "titulo_seo": "Distancia de un punto a una recta en el plano y pie de la perpendicular",
        "categoria": "matematicas",
        "descripcion": "Calcula la distancia de un punto a una recta dada en forma general (Ax + By + C = 0) o explícita (y = mx + n), y el punto más cercano.",
        "palabras": ["distancia de un punto a una recta", "distancia punto recta", "formula distancia punto recta", "pie de la perpendicular", "proyeccion de un punto sobre una recta", "distancia ax+by+c"],
        "intro": "Elige cómo tienes escrita la recta, escribe sus coeficientes y las coordenadas del punto.",
        "campos": [
            {"id": "forma", "etiqueta": "Forma de la recta", "tipo": "opciones", "valor": "gen", "opciones": [("gen", "General: Ax + By + C = 0"), ("exp", "Explícita: y = mx + n")]},
            {"id": "a", "etiqueta": "A", "valor": 3, "paso": "any", "segun": {"forma": {"gen": "A (coeficiente de x)", "exp": "Pendiente (m)"}}},
            {"id": "b", "etiqueta": "B", "valor": 4, "paso": "any", "segun": {"forma": {"gen": "B (coeficiente de y)", "exp": "Ordenada en el origen (n)"}}},
            {"id": "c", "etiqueta": "C", "valor": -10, "paso": "any", "segun": {"forma": {"gen": "C (término independiente)", "exp": None}}},
            {"id": "x0", "etiqueta": "Punto: coordenada x", "valor": 5, "paso": "any"},
            {"id": "y0", "etiqueta": "Punto: coordenada y", "valor": 5, "paso": "any"},
        ],
        "calculo": r"""
var A, B, C;
if (v.forma === "exp") { A = Number(v.a); B = -1; C = Number(v.b); }
else { A = Number(v.a); B = Number(v.b); C = Number(v.c); }
var x0 = Number(v.x0), y0 = Number(v.y0);
if (![A, B, C, x0, y0].every(isFinite)) return "Rellena todos los datos.";
var nn = A * A + B * B;
if (nn === 0) return "A y B no pueden ser 0 a la vez: eso no es una recta.";
var val = A * x0 + B * y0 + C, d = Math.abs(val) / Math.sqrt(nn), t = val / nn;
var cl = function (z) { var q = Math.round(z * 1e6) / 1e6; return q === 0 ? 0 : q; };
var f = function (z) { return cl(z).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var px = x0 - A * t, py = y0 - B * t;
var term = function (c, l, primero) { c = cl(c); if (c === 0) return ""; var s = (Math.abs(c) === 1 && l ? "" : f(Math.abs(c))) + l; return primero ? (c < 0 ? "−" : "") + s : (c < 0 ? " − " : " + ") + s; };
var ec = (term(A, "x", true) + term(B, "y", A === 0 || cl(A) === 0) + term(C, "", false)).replace(/^ \+ /, "") + " = 0";
return [
  ["Distancia del punto a la recta", d, "num"],
  ["Punto de la recta más cercano (pie de la perpendicular)", "(" + f(px) + ", " + f(py) + ")", "texto"],
  ["Recta en forma general", ec, "texto"],
  ["Posición del punto", Math.abs(val) < 1e-12 ? "El punto está sobre la recta" : "Fuera de la recta", "texto"],
  ["Punto simétrico respecto a la recta", "(" + f(x0 - 2 * A * t) + ", " + f(y0 - 2 * B * t) + ")", "texto"],
];
""",
        "explicacion": """
<h2>Fórmula</h2>
<code class="formula">d = |A·x₀ + B·y₀ + C| / √(A² + B²)</code>
<p>Con la recta escrita como Ax + By + C = 0 y el punto P(x₀, y₀). Si la tienes como y = mx + n, pásala a mx − y + n = 0 (A = m, B = −1, C = n); la calculadora lo hace sola.</p>
<h2>Ejemplo</h2>
<p>Distancia del punto (5, 5) a la recta 3x + 4y − 10 = 0: |3·5 + 4·5 − 10| / √(9 + 16) = 25 / 5 = <strong>5</strong>. El punto de la recta más cercano es (2, 1), y el simétrico de (5, 5) respecto a la recta es (−1, −3).</p>
<h2>Pie de la perpendicular</h2>
<p>La distancia se mide en perpendicular a la recta. El punto donde la perpendicular corta a la recta es (x₀ − A·t, y₀ − B·t), con t = (A·x₀ + B·y₀ + C) / (A² + B²). Para la distancia entre dos rectas paralelas, toma un punto cualquiera de una y calcula su distancia a la otra.</p>
""",
        "faq": [
            ("¿Por qué el valor absoluto?", "Porque A·x₀ + B·y₀ + C es positivo a un lado de la recta y negativo al otro. El signo dice en qué lado está el punto; la distancia siempre es positiva."),
            ("¿Cómo paso y = 2x + 3 a forma general?", "Pasa todo a un lado: 2x − y + 3 = 0, así que A = 2, B = −1 y C = 3."),
            ("¿Qué pasa si sale 0?", "Que el punto está sobre la recta."),
        ],
        "relacionadas": ["distancia-entre-dos-puntos", "ecuacion-de-la-recta", "interseccion-dos-rectas", "pitagoras"],
    },
    {
        "slug": "interseccion-dos-rectas",
        "titulo": "Punto de corte de dos rectas y ángulo entre ellas",
        "titulo_seo": "Calcular la intersección de dos rectas, el ángulo que forman y si son paralelas o perpendiculares",
        "categoria": "matematicas",
        "descripcion": "Calcula el punto de corte de dos rectas, el ángulo que forman y si son secantes, paralelas, coincidentes o perpendiculares.",
        "palabras": ["interseccion de dos rectas", "punto de corte de dos rectas", "angulo entre dos rectas", "rectas paralelas", "rectas perpendiculares", "posicion relativa de dos rectas"],
        "intro": "Elige cómo tienes escritas las rectas y escribe los coeficientes de cada una.",
        "campos": [
            {"id": "forma", "etiqueta": "Forma de las rectas", "tipo": "opciones", "valor": "exp", "opciones": [("exp", "Explícita: y = mx + n"), ("gen", "General: Ax + By + C = 0")]},
            {"id": "a1", "etiqueta": "Recta 1: pendiente (m)", "valor": 2, "paso": "any", "segun": {"forma": {"exp": "Recta 1: pendiente (m)", "gen": "Recta 1: A (coeficiente de x)"}}},
            {"id": "b1", "etiqueta": "Recta 1: ordenada en el origen (n)", "valor": 1, "paso": "any", "segun": {"forma": {"exp": "Recta 1: ordenada en el origen (n)", "gen": "Recta 1: B (coeficiente de y)"}}},
            {"id": "c1", "etiqueta": "Recta 1: C (término independiente)", "valor": 0, "paso": "any", "segun": {"forma": {"exp": None, "gen": "Recta 1: C (término independiente)"}}},
            {"id": "a2", "etiqueta": "Recta 2: pendiente (m)", "valor": -1, "paso": "any", "segun": {"forma": {"exp": "Recta 2: pendiente (m)", "gen": "Recta 2: A (coeficiente de x)"}}},
            {"id": "b2", "etiqueta": "Recta 2: ordenada en el origen (n)", "valor": 4, "paso": "any", "segun": {"forma": {"exp": "Recta 2: ordenada en el origen (n)", "gen": "Recta 2: B (coeficiente de y)"}}},
            {"id": "c2", "etiqueta": "Recta 2: C (término independiente)", "valor": 0, "paso": "any", "segun": {"forma": {"exp": None, "gen": "Recta 2: C (término independiente)"}}},
        ],
        "calculo": r"""
var A1, B1, C1, A2, B2, C2;
if (v.forma === "gen") { A1 = +v.a1; B1 = +v.b1; C1 = +v.c1; A2 = +v.a2; B2 = +v.b2; C2 = +v.c2; }
else { A1 = +v.a1; B1 = -1; C1 = +v.b1; A2 = +v.a2; B2 = -1; C2 = +v.b2; }
if (![A1, B1, C1, A2, B2, C2].every(isFinite)) return "Rellena todos los coeficientes.";
if (A1 === 0 && B1 === 0) return "En la recta 1, A y B no pueden ser 0 a la vez.";
if (A2 === 0 && B2 === 0) return "En la recta 2, A y B no pueden ser 0 a la vez.";
var n1 = Math.sqrt(A1 * A1 + B1 * B1), n2 = Math.sqrt(A2 * A2 + B2 * B2);
var det = A1 * B2 - A2 * B1;
var cl = function (z) { var q = Math.round(z * 1e6) / 1e6; return q === 0 ? 0 : q; };
var f = function (z) { return cl(z).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
if (Math.abs(det) < 1e-12 * n1 * n2) {
  var coinc = Math.abs(A1 * C2 - A2 * C1) < 1e-9 * n1 * n2 * Math.max(1, Math.abs(C1), Math.abs(C2)) && Math.abs(B1 * C2 - B2 * C1) < 1e-9 * n1 * n2 * Math.max(1, Math.abs(C1), Math.abs(C2));
  var r = [["Posición", coinc ? "Coincidentes: son la misma recta (infinitos puntos en común)" : "Paralelas: no se cortan", "texto"], ["Ángulo entre ellas", 0, "num"]];
  if (!coinc) r.push(["Distancia entre las rectas", Math.abs(C2 / n2 - C1 / n1 * Math.sign(A1 * A2 + B1 * B2)), "num"]);
  return r;
}
var x = (B1 * C2 - B2 * C1) / det, y = (C1 * A2 - C2 * A1) / det;
var cos = Math.min(1, Math.abs(A1 * A2 + B1 * B2) / (n1 * n2)), ang = Math.acos(cos) * 180 / Math.PI;
var perp = Math.abs(A1 * A2 + B1 * B2) < 1e-12 * n1 * n2;
return [
  ["Punto de corte", "(" + f(x) + ", " + f(y) + ")", "texto"],
  ["Ángulo que forman (grados)", perp ? 90 : ang, "num"],
  ["Ángulo suplementario (grados)", 180 - (perp ? 90 : ang), "num"],
  ["Posición", perp ? "Secantes y perpendiculares" : "Secantes: se cortan en un punto", "texto"],
  ["Coordenada x del corte", cl(x), "num"],
  ["Coordenada y del corte", cl(y), "num"],
];
""",
        "explicacion": """
<h2>Punto de corte</h2>
<p>El punto de corte es la solución del sistema formado por las dos ecuaciones. Con las rectas en forma general A₁x + B₁y + C₁ = 0 y A₂x + B₂y + C₂ = 0:</p>
<code class="formula">x = (B₁C₂ − B₂C₁) / (A₁B₂ − A₂B₁) · y = (C₁A₂ − C₂A₁) / (A₁B₂ − A₂B₁)</code>
<p>Si el denominador es 0, las rectas tienen la misma dirección: son paralelas o la misma recta.</p>
<h2>Ángulo entre dos rectas</h2>
<code class="formula">cos α = |A₁A₂ + B₁B₂| / (√(A₁² + B₁²) · √(A₂² + B₂²))</code>
<p>Con pendientes también vale tan α = |(m₁ − m₂) / (1 + m₁m₂)|. Dos rectas son perpendiculares si m₁ · m₂ = −1 (o A₁A₂ + B₁B₂ = 0), y paralelas si tienen la misma pendiente.</p>
<h2>Ejemplo</h2>
<p>y = 2x + 1 e y = −x + 4. Igualando: 2x + 1 = −x + 4, así que x = 1 e y = 3. El punto de corte es <strong>(1, 3)</strong>. El ángulo: tan α = |(2 − (−1)) / (1 + 2·(−1))| = 3, α = 71,57°.</p>
""",
        "faq": [
            ("¿Cómo escribo una recta vertical, como x = 3?", "En forma general: x − 3 = 0, es decir, A = 1, B = 0 y C = −3. Las rectas verticales no tienen pendiente, así que no se pueden escribir en forma explícita."),
            ("¿Qué ángulo se da, el agudo o el obtuso?", "El agudo (entre 0° y 90°), que es el que se toma como ángulo entre dos rectas. También te damos el suplementario."),
            ("¿Cómo sé si dos rectas son paralelas sin calcular?", "En forma explícita, si tienen la misma pendiente y distinta ordenada en el origen. Si también coincide la ordenada, son la misma recta."),
        ],
        "relacionadas": ["ecuacion-de-la-recta", "sistema-ecuaciones-2x2", "distancia-punto-recta", "pendiente-porcentaje-grados"],
    },
    {
        "slug": "area-trapecio-rombo",
        "titulo": "Área y perímetro de un trapecio, un rombo o un romboide",
        "titulo_seo": "Calcular el área y el perímetro de un trapecio, un rombo o un romboide (paralelogramo)",
        "categoria": "matematicas",
        "descripcion": "Calcula el área y el perímetro de un trapecio (con sus bases y su altura), un rombo (con sus diagonales) o un romboide.",
        "palabras": ["area del trapecio", "area del rombo", "area del romboide", "perimetro trapecio", "perimetro rombo", "area paralelogramo", "diagonales del rombo"],
        "intro": "Elige la figura y escribe sus medidas. En el trapecio, si dejas los lados oblicuos en 0, lo calculamos como trapecio isósceles.",
        "campos": [
            {"id": "fig", "etiqueta": "Figura", "tipo": "opciones", "valor": "trapecio", "opciones": [("trapecio", "Trapecio"), ("rombo", "Rombo"), ("romboide", "Romboide o paralelogramo")]},
            {"id": "u", "etiqueta": "Unidad de las medidas", "tipo": "opciones", "valor": "cm", "opciones": [("cm", "Centímetros"), ("m", "Metros"), ("mm", "Milímetros")]},
            {"id": "a", "etiqueta": "Base mayor", "valor": 10, "min": 0, "paso": "any", "segun": {"fig": {"trapecio": "Base mayor", "rombo": "Diagonal mayor", "romboide": "Base"}}},
            {"id": "b", "etiqueta": "Base menor", "valor": 6, "min": 0, "paso": "any", "segun": {"fig": {"trapecio": "Base menor", "rombo": "Diagonal menor", "romboide": None}}},
            {"id": "h", "etiqueta": "Altura", "valor": 4, "min": 0, "paso": "any", "segun": {"fig": {"trapecio": "Altura", "rombo": None, "romboide": "Altura"}}},
            {"id": "l1", "etiqueta": "Lado oblicuo 1 (0 si es isósceles)", "valor": 0, "min": 0, "paso": "any", "segun": {"fig": {"trapecio": "Lado oblicuo 1 (0 si es isósceles)", "rombo": None, "romboide": "Lado inclinado"}}},
            {"id": "l2", "etiqueta": "Lado oblicuo 2 (0 si es isósceles)", "valor": 0, "min": 0, "paso": "any", "segun": {"fig": {"trapecio": "Lado oblicuo 2 (0 si es isósceles)", "rombo": None, "romboide": None}}},
        ],
        "calculo": r"""
var u = v.u || "cm", a = Number(v.a), b = Number(v.b), h = Number(v.h), l1 = Number(v.l1), l2 = Number(v.l2);
var f = function (z) { return z.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
if (v.fig === "rombo") {
  if (!(a > 0 && b > 0)) return "Escribe las dos diagonales, mayores que 0.";
  var lado = Math.sqrt(a * a / 4 + b * b / 4), area = a * b / 2;
  return [
    ["Área (" + u + "²)", area, "num"],
    ["Perímetro (" + u + ")", 4 * lado, "num"],
    ["Lado (" + u + ")", lado, "num"],
    ["Altura (" + u + ")", area / lado, "num"],
    ["Ángulos", f(2 * Math.atan(b / a) * 180 / Math.PI) + "° y " + f(180 - 2 * Math.atan(b / a) * 180 / Math.PI) + "°", "texto"],
  ];
}
if (v.fig === "romboide") {
  if (!(a > 0 && h > 0)) return "Escribe la base y la altura, mayores que 0.";
  var r = [["Área (" + u + "²)", a * h, "num"]];
  if (l1 > 0) {
    if (l1 < h) return "El lado inclinado no puede ser más corto que la altura.";
    var ang = Math.asin(h / l1) * 180 / Math.PI;
    r.push(["Perímetro (" + u + ")", 2 * (a + l1), "num"]);
    r.push(["Ángulos", f(ang) + "° y " + f(180 - ang) + "°", "texto"]);
  } else r.push(["Perímetro", "Escribe el lado inclinado para calcularlo", "texto"]);
  return r;
}
if (!(a > 0 && b >= 0 && h > 0)) return "Escribe las bases y la altura del trapecio (mayores que 0).";
if (b > a) { var t = a; a = b; b = t; }
var area2 = (a + b) / 2 * h, iso = !(l1 > 0) && !(l2 > 0), c1, c2;
if (iso) { c1 = c2 = Math.sqrt(h * h + (a - b) * (a - b) / 4); }
else {
  c1 = l1; c2 = l2;
  if (!(c1 > 0 && c2 > 0)) return "Escribe los dos lados oblicuos, o deja los dos en 0 para un trapecio isósceles.";
  if (c1 < h || c2 < h) return "Los lados oblicuos no pueden ser más cortos que la altura.";
  var p1 = Math.sqrt(c1 * c1 - h * h), p2 = Math.sqrt(c2 * c2 - h * h);
  if (Math.abs(p1 + p2 - (a - b)) > 0.01 * Math.max(1, a) && Math.abs(Math.abs(p1 - p2) - (a - b)) > 0.01 * Math.max(1, a)) return "Esas medidas no encajan en un trapecio: revisa los lados oblicuos, las bases y la altura.";
}
return [
  ["Área (" + u + "²)", area2, "num"],
  ["Perímetro (" + u + ")", a + b + c1 + c2, "num"],
  ["Lados oblicuos (" + u + ")", f(c1) + " y " + f(c2) + (iso ? " (isósceles)" : ""), "texto"],
  ["Base media (" + u + ")", (a + b) / 2, "num"],
  ["Diagonal" + (iso ? "" : "es") + " (" + u + ")", iso ? f(Math.sqrt(h * h + (a + b) * (a + b) / 4)) : "Depende de cómo estén colocados los lados", "texto"],
];
""",
        "explicacion": """
<h2>Fórmulas</h2>
<code class="formula">Trapecio: A = (B + b) / 2 · h</code>
<code class="formula">Rombo: A = D · d / 2 · lado = √((D/2)² + (d/2)²)</code>
<code class="formula">Romboide: A = base · altura</code>
<p>En el trapecio, B y b son las bases (los lados paralelos) y h la distancia entre ellas. En el rombo, D y d son las diagonales, que se cortan en ángulo recto por la mitad: por eso cada lado es la hipotenusa de un triángulo con catetos D/2 y d/2. El romboide (o paralelogramo) tiene el área de un rectángulo con su misma base y altura.</p>
<h2>Ejemplos</h2>
<p><strong>Trapecio</strong> de bases 10 y 6 cm y altura 4 cm: A = (10 + 6) / 2 · 4 = <strong>32 cm²</strong>. Si es isósceles, cada lado oblicuo mide √(4² + 2²) = 4,47 cm y el perímetro es 24,94 cm.</p>
<p><strong>Rombo</strong> de diagonales 8 y 6 cm: A = 8 · 6 / 2 = 24 cm², lado = √(4² + 3²) = 5 cm, perímetro 20 cm.</p>
<p><strong>Romboide</strong> de base 8 cm, altura 5 cm y lado inclinado 6 cm: A = 40 cm² y perímetro 2 · (8 + 6) = 28 cm.</p>
""",
        "faq": [
            ("¿La altura del trapecio es el lado oblicuo?", "No, salvo en el trapecio rectángulo. La altura es la distancia perpendicular entre las dos bases, y el lado oblicuo siempre es igual o más largo."),
            ("¿Cómo calculo el área de un rombo si solo sé el lado?", "Con el lado solo no basta: hace falta también una diagonal o la altura. Con el lado y la altura, el área es lado · altura."),
            ("¿Qué es un trapecio isósceles?", "El que tiene los dos lados no paralelos iguales. Es simétrico, y sus ángulos de la base son iguales."),
        ],
        "relacionadas": ["area-figuras", "perimetro-figuras", "poligono-regular-area", "pitagoras"],
    },
    {
        "slug": "ecuacion-exponencial",
        "titulo": "Resolver ecuaciones exponenciales",
        "titulo_seo": "Calculadora de ecuaciones exponenciales a·b^(kx) = c, con los pasos",
        "categoria": "matematicas",
        "descripcion": "Resuelve ecuaciones exponenciales del tipo a·b^(kx) = c con logaritmos y comprueba la solución. Ideal para deberes y exámenes.",
        "palabras": ["ecuacion exponencial", "resolver ecuaciones exponenciales", "despejar exponente", "ecuaciones con logaritmos", "2 elevado a x", "calculadora exponencial"],
        "intro": "Escribe los números de la ecuación a · b^(k·x) = c. Si tu ecuación es b^x = c, deja a = 1 y k = 1.",
        "campos": [
            {"id": "a", "etiqueta": "Coeficiente a (multiplica a la potencia)", "valor": 3, "paso": "any"},
            {"id": "b", "etiqueta": "Base b", "valor": 2, "min": 0, "paso": "any"},
            {"id": "k", "etiqueta": "Número k que multiplica a x en el exponente", "valor": 1, "paso": "any"},
            {"id": "c", "etiqueta": "Resultado c (lo que hay al otro lado del igual)", "valor": 96, "paso": "any"},
        ],
        "calculo": r"""
var a = Number(v.a), b = Number(v.b), k = Number(v.k), c = Number(v.c);
if (!isFinite(a) || !isFinite(b) || !isFinite(k) || !isFinite(c)) return "Escribe los cuatro números.";
if (a === 0) return "Si a = 0 la ecuación queda 0 = c: no hay x que despejar.";
if (!(b > 0) || b === 1) return "La base tiene que ser positiva y distinta de 1.";
if (k === 0) return "Si k = 0 el exponente no depende de x: no hay ecuación exponencial.";
var q = c / a;
if (!(q > 0)) return "No tiene solución real: una potencia de base positiva siempre da un número positivo, y c / a = " + q.toLocaleString("es-ES", { maximumFractionDigits: 6 }) + ".";
var x = Math.log(q) / (k * Math.log(b));
var f = function (z) { return z.toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
return [
  ["x", Math.abs(x - Math.round(x)) < 1e-10 ? Math.round(x) : x, "num"],
  ["Paso 1: dividir entre a", "b^(k·x) = c / a = " + f(q), "texto"],
  ["Paso 2: aplicar logaritmos", "k·x = ln(" + f(q) + ") / ln(" + f(b) + ") = " + f(k * x), "texto"],
  ["Comprobación a · b^(k·x)", a * Math.pow(b, k * x), "num"],
];
""",
        "explicacion": """
<h2>Cómo se resuelve</h2>
<p>Una ecuación exponencial tiene la incógnita en el exponente. Si se puede escribir como a · b<sup>k·x</sup> = c, se despeja así:</p>
<code class="formula">b^(k·x) = c / a → k·x = log(c / a) / log(b) → x = log(c / a) / (k · log b)</code>
<p>Da igual usar logaritmos decimales o neperianos: el cociente es el mismo. Para que haya solución real, la base tiene que ser positiva y distinta de 1, y c / a tiene que ser positivo.</p>
<h2>Ejemplo</h2>
<p>3 · 2<sup>x</sup> = 96. Dividimos entre 3: 2<sup>x</sup> = 32 = 2<sup>5</sup>, así que <strong>x = 5</strong>. Con logaritmos: x = ln 32 / ln 2 = 3,4657 / 0,6931 = 5.</p>
<p>Cuando los dos lados se pueden escribir con la misma base, basta con igualar los exponentes. Si no, como en 5<sup>x</sup> = 7, se usan logaritmos: x = ln 7 / ln 5 ≈ 1,209.</p>
""",
        "faq": [
            ("¿Y si la ecuación es 2^(x+3) = 64?", "Escribe 2^(x+3) como 2³ · 2^x = 8 · 2^x. Así queda a = 8, b = 2, k = 1 y c = 64, y sale x = 3."),
            ("¿Por qué a veces no tiene solución?", "Porque una potencia de base positiva siempre es positiva. Si c / a es 0 o negativo, ningún valor de x lo consigue, como en 2^x = −4."),
            ("¿Qué hago con ecuaciones como 4^x − 3·2^x − 4 = 0?", "Se hace el cambio t = 2^x, que convierte 4^x en t². Queda t² − 3t − 4 = 0, con t = 4 (y t = −1, que no vale). Luego 2^x = 4 da x = 2."),
        ],
        "relacionadas": ["logaritmos", "potencias", "ecuacion-segundo-grado", "ecuacion-primer-grado"],
    },
    {
        "slug": "media-movil",
        "titulo": "Calculadora de media móvil",
        "titulo_seo": "Calcular la media móvil simple, ponderada y exponencial de una serie de datos",
        "categoria": "matematicas",
        "descripcion": "Calcula la media móvil simple, ponderada o exponencial de una serie de datos con el periodo que elijas. Pega los valores y listo.",
        "palabras": ["media movil", "media movil simple", "media movil ponderada", "media movil exponencial", "promedio movil", "sma", "ema", "suavizar datos"],
        "intro": "Pega los datos en orden (del más antiguo al más reciente), elige el periodo y el tipo de media móvil.",
        "campos": [
            {"id": "datos", "etiqueta": "Serie de datos, en orden", "tipo": "texto", "valor": "10 12 13 12 15 16 18 17 20", "ejemplo": "Por ejemplo: 10 12 13 12 15 16"},
            {"id": "n", "etiqueta": "Periodo (cuántos datos entran en cada media)", "valor": 3, "min": 1, "paso": 1},
            {"id": "tipo", "etiqueta": "Tipo de media móvil", "tipo": "opciones", "valor": "simple", "opciones": [("simple", "Simple (todos pesan igual)"), ("ponderada", "Ponderada (los recientes pesan más)"), ("exponencial", "Exponencial")]},
        ],
        "calculo": r"""
var trozos = String(v.datos || "").trim().split(/[\s;]+/), xs = [];
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i].replace(/,$/, "");
  if (t === "") continue;
  var partes = (t.match(/,/g) || []).length > 1 ? t.split(",") : [t.replace(",", ".")];
  for (var j = 0; j < partes.length; j++) {
    if (partes[j] === "") continue;
    var num = Number(partes[j].replace(",", "."));
    if (!isFinite(num)) return "No entiendo «" + partes[j] + "». Escribe solo números separados por espacios.";
    xs.push(num);
  }
}
var n = Math.round(Number(v.n));
if (!(n >= 1)) return "El periodo tiene que ser 1 o más.";
if (xs.length < n) return "Hacen falta al menos " + n + " datos para un periodo de " + n + ".";
var m = [], tipo = v.tipo || "simple";
if (tipo === "exponencial") {
  var alfa = 2 / (n + 1), e = 0;
  for (var p = 0; p < n; p++) e += xs[p] / n;
  m.push(e);
  for (var q = n; q < xs.length; q++) { e = alfa * xs[q] + (1 - alfa) * e; m.push(e); }
} else {
  for (var r = n - 1; r < xs.length; r++) {
    var s = 0, w = 0;
    for (var h = 0; h < n; h++) {
      var peso = tipo === "ponderada" ? n - h : 1;
      s += xs[r - h] * peso; w += peso;
    }
    m.push(s / w);
  }
}
var f = function (z) { return z.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var res = [
  ["Última media móvil", m[m.length - 1], "num"],
  ["Medias móviles (desde el dato " + n + ")", m.map(f).join(" · "), "texto"],
  ["Número de medias", m.length, "int"],
  ["Último dato frente a su media", xs[xs.length - 1] > m[m.length - 1] ? "Por encima de la media móvil" : (xs[xs.length - 1] < m[m.length - 1] ? "Por debajo de la media móvil" : "Igual a la media móvil"), "texto"],
];
if (tipo === "exponencial") res.push(["Factor de suavizado α = 2 / (n + 1)", 2 / (n + 1), "num"]);
return res;
""",
        "explicacion": """
<h2>Qué es una media móvil</h2>
<p>Una media móvil es la media de los últimos n datos, recalculada cada vez que llega uno nuevo. Sirve para suavizar una serie (ventas, temperaturas, cotizaciones) y ver la tendencia sin el ruido del día a día.</p>
<code class="formula">Simple: MMₜ = (xₜ + xₜ₋₁ + … + xₜ₋ₙ₊₁) / n</code>
<code class="formula">Ponderada: MMPₜ = (n·xₜ + (n−1)·xₜ₋₁ + … + 1·xₜ₋ₙ₊₁) / (n + (n−1) + … + 1)</code>
<code class="formula">Exponencial: EMAₜ = α·xₜ + (1 − α)·EMAₜ₋₁, con α = 2 / (n + 1)</code>
<p>La exponencial empieza con la media simple de los n primeros datos y luego da cada vez menos peso a los datos antiguos, sin olvidarlos del todo.</p>
<h2>Ejemplo</h2>
<p>Con los datos 10, 12, 13, 12, 15, 16, 18, 17, 20 y periodo 3, la última media simple es (18 + 17 + 20) / 3 = <strong>18,33</strong>. La ponderada da (1·18 + 2·17 + 3·20) / 6 = 18,67, porque el 20, el más reciente, pesa el triple.</p>
""",
        "faq": [
            ("¿Qué periodo elijo?", "Un periodo corto sigue de cerca los cambios pero tiene más ruido; uno largo suaviza más pero reacciona tarde. Con datos diarios se usan mucho 7, 20, 50 o 200 días; con datos mensuales, 3 o 12 meses."),
            ("¿Qué diferencia hay entre la media simple y la exponencial?", "La simple da el mismo peso a los n últimos datos y olvida de golpe los anteriores. La exponencial pesa más lo reciente y reacciona antes a los cambios de tendencia."),
            ("¿Por qué hay menos medias que datos?", "Porque la primera media necesita n datos. Con 9 datos y periodo 3 salen 7 medias móviles."),
        ],
        "relacionadas": ["media-mediana-moda", "media-ponderada", "regresion-lineal", "desviacion-tipica"],
    },
    {
        "slug": "ecuacion-bicuadrada",
        "titulo": "Resolver ecuaciones bicuadradas",
        "titulo_seo": "Calculadora de ecuaciones bicuadradas ax⁴ + bx² + c = 0, paso a paso",
        "categoria": "matematicas",
        "descripcion": "Resuelve ecuaciones bicuadradas ax⁴ + bx² + c = 0 con el cambio z = x². Da las soluciones reales y los pasos.",
        "palabras": ["ecuacion bicuadrada", "ecuaciones bicuadradas", "resolver bicuadrada", "ecuacion de cuarto grado", "x4", "cambio de variable z = x2"],
        "intro": "Escribe los coeficientes de la ecuación ax⁴ + bx² + c = 0. Si falta un término, pon 0.",
        "campos": [
            {"id": "a", "etiqueta": "Coeficiente a (de x⁴)", "valor": 1, "paso": "any"},
            {"id": "b", "etiqueta": "Coeficiente b (de x²)", "valor": -5, "paso": "any"},
            {"id": "c", "etiqueta": "Término independiente c", "valor": 4, "paso": "any"},
        ],
        "calculo": r"""
var a = Number(v.a), b = Number(v.b), c = Number(v.c);
if (!isFinite(a) || !isFinite(b) || !isFinite(c)) return "Escribe los tres coeficientes.";
if (a === 0) return "Si a = 0 no es bicuadrada: queda bx² + c = 0, que es de segundo grado.";
var f = function (z) { var q = Math.round(z * 1e6) / 1e6; return (q === 0 ? 0 : q).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var D = b * b - 4 * a * c;
if (D < -1e-12 * Math.max(1, b * b, Math.abs(4 * a * c))) {
  return [["Soluciones reales", "Ninguna", "texto"], ["Ecuación en z = x²", "az² + bz + c = 0 tiene discriminante negativo (" + f(D) + ")", "texto"], ["Número de soluciones reales", 0, "int"]];
}
if (D < 0) D = 0;
var zs = D === 0 ? [-b / (2 * a)] : [(-b - Math.sqrt(D)) / (2 * a), (-b + Math.sqrt(D)) / (2 * a)];
var xs = [];
zs.forEach(function (z) {
  if (Math.abs(z) < 1e-12) { if (xs.indexOf(0) < 0) xs.push(0); }
  else if (z > 0) { xs.push(-Math.sqrt(z)); xs.push(Math.sqrt(z)); }
});
xs.sort(function (p, q) { return p - q; });
return [
  ["Soluciones reales", xs.length ? xs.map(function (x) { return "x = " + f(x); }).join(" · ") : "Ninguna (los valores de z son negativos)", "texto"],
  ["Número de soluciones reales", xs.length, "int"],
  ["Valores de z = x²", zs.map(f).join(" y "), "texto"],
  ["Discriminante b² − 4ac", D, "num"],
];
""",
        "explicacion": """
<h2>Cómo se resuelve una bicuadrada</h2>
<p>Una ecuación bicuadrada solo tiene potencias pares de x: ax⁴ + bx² + c = 0. Se resuelve con el cambio de variable <strong>z = x²</strong>, que la convierte en una ecuación de segundo grado:</p>
<code class="formula">az² + bz + c = 0 → z = (−b ± √(b² − 4ac)) / 2a → x = ±√z</code>
<p>Cada valor de z positivo da dos soluciones (x = √z y x = −√z), z = 0 da x = 0, y un z negativo no da soluciones reales. Por eso una bicuadrada puede tener 4, 3, 2, 1 o ninguna solución real.</p>
<h2>Ejemplo</h2>
<p>x⁴ − 5x² + 4 = 0. Con z = x²: z² − 5z + 4 = 0, que da z = 1 y z = 4. Deshaciendo el cambio: x = ±1 y x = ±2. Las cuatro soluciones son <strong>−2, −1, 1 y 2</strong>.</p>
""",
        "faq": [
            ("¿Cuántas soluciones puede tener?", "Como máximo cuatro reales. Puede tener 4, 3 (si un valor de z es 0), 2, 1 (solo x = 0) o ninguna."),
            ("¿Y si me sale z negativo?", "Ese valor de z no da soluciones reales, porque ningún número real al cuadrado es negativo. Se descarta y se usan solo los z positivos o cero."),
            ("¿Sirve para ecuaciones como x⁶ − 9x³ + 8 = 0?", "Esa no es bicuadrada, pero se resuelve igual con z = x³: z² − 9z + 8 = 0, con z = 1 y z = 8, que dan x = 1 y x = 2."),
        ],
        "relacionadas": ["ecuacion-segundo-grado", "ecuacion-tercer-grado", "regla-de-ruffini", "raiz-cuadrada"],
    },
    {
        "slug": "inecuaciones",
        "titulo": "Resolver inecuaciones de primer y segundo grado",
        "titulo_seo": "Calculadora de inecuaciones de primer y segundo grado con el intervalo solución",
        "categoria": "matematicas",
        "descripcion": "Resuelve inecuaciones de primer y segundo grado (ax² + bx + c > 0, ≥, <, ≤) y da la solución en forma de intervalo.",
        "palabras": ["inecuaciones", "resolver inecuaciones", "inecuaciones de segundo grado", "inecuaciones de primer grado", "intervalo solucion", "desigualdades"],
        "intro": "Pasa todo a un lado para que quede ax² + bx + c comparado con 0. Para una inecuación de primer grado, pon a = 0.",
        "campos": [
            {"id": "a", "etiqueta": "Coeficiente a (de x²; 0 si es de primer grado)", "valor": 1, "paso": "any"},
            {"id": "b", "etiqueta": "Coeficiente b (de x)", "valor": -5, "paso": "any"},
            {"id": "c", "etiqueta": "Término independiente c", "valor": 6, "paso": "any"},
            {"id": "op", "etiqueta": "Signo", "tipo": "opciones", "valor": ">", "opciones": [(">", "> 0 (mayor que cero)"), (">=", "≥ 0 (mayor o igual que cero)"), ("<", "< 0 (menor que cero)"), ("<=", "≤ 0 (menor o igual que cero)")]},
        ],
        "calculo": r"""
var a = Number(v.a), b = Number(v.b), c = Number(v.c), op = v.op || ">";
if (!isFinite(a) || !isFinite(b) || !isFinite(c)) return "Escribe los tres coeficientes.";
var f = function (z) { var q = Math.round(z * 1e6) / 1e6; return (q === 0 ? 0 : q).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var gira = { ">": "<", ">=": "<=", "<": ">", "<=": ">=" };
var cumple = function (y) { return op === ">" ? y > 0 : op === ">=" ? y >= 0 : op === "<" ? y < 0 : y <= 0; };
var sol, raices = "No hay";
if (a === 0) {
  if (b === 0) sol = cumple(c) ? "ℝ (todos los números reales)" : "∅ (no tiene solución)";
  else {
    var r = -c / b, o = b > 0 ? op : gira[op];
    raices = "x = " + f(r);
    sol = o === ">" ? "(" + f(r) + ", +∞)" : o === ">=" ? "[" + f(r) + ", +∞)" : o === "<" ? "(−∞, " + f(r) + ")" : "(−∞, " + f(r) + "]";
  }
} else {
  var o2 = a > 0 ? op : gira[op];
  var A = Math.abs(a), B = a > 0 ? b : -b, C = a > 0 ? c : -c;
  var D = B * B - 4 * A * C;
  if (Math.abs(D) < 1e-12 * Math.max(1, B * B)) D = 0;
  if (D > 0) {
    var r1 = (-B - Math.sqrt(D)) / (2 * A), r2 = (-B + Math.sqrt(D)) / (2 * A);
    raices = "x = " + f(r1) + " y x = " + f(r2);
    sol = o2 === ">" ? "(−∞, " + f(r1) + ") ∪ (" + f(r2) + ", +∞)" : o2 === ">=" ? "(−∞, " + f(r1) + "] ∪ [" + f(r2) + ", +∞)" : o2 === "<" ? "(" + f(r1) + ", " + f(r2) + ")" : "[" + f(r1) + ", " + f(r2) + "]";
  } else if (D === 0) {
    var r0 = -B / (2 * A);
    raices = "x = " + f(r0) + " (doble)";
    sol = o2 === ">" ? "ℝ − {" + f(r0) + "} (todos menos " + f(r0) + ")" : o2 === ">=" ? "ℝ (todos los números reales)" : o2 === "<" ? "∅ (no tiene solución)" : "{" + f(r0) + "} (solo x = " + f(r0) + ")";
  } else {
    sol = o2 === ">" || o2 === ">=" ? "ℝ (todos los números reales)" : "∅ (no tiene solución)";
  }
}
var signo = { ">": ">", ">=": "≥", "<": "<", "<=": "≤" }[op];
return [
  ["Solución", sol, "texto"],
  ["Inecuación", (function () {
    var tx = "", ts = [[a, "x²"], [b, "x"], [c, ""]];
    ts.forEach(function (q) {
      if (q[0] === 0) return;
      var m = Math.abs(q[0]), txt = (m === 1 && q[1] ? "" : f(m)) + q[1];
      tx += tx === "" ? (q[0] < 0 ? "−" : "") + txt : (q[0] < 0 ? " − " : " + ") + txt;
    });
    return (tx || "0") + " " + signo + " 0";
  })(), "texto"],
  ["Raíces (donde la expresión vale 0)", raices, "texto"],
  ["Grado", a !== 0 ? 2 : 1, "int"],
];
""",
        "explicacion": """
<h2>Inecuaciones de primer grado</h2>
<p>Se despeja x como en una ecuación, con una regla extra: <strong>si multiplicas o divides por un número negativo, el signo se da la vuelta</strong>. Por ejemplo, −2x + 6 > 0 → −2x > −6 → x < 3, es decir, (−∞, 3).</p>
<h2>Inecuaciones de segundo grado</h2>
<p>Se buscan las raíces de ax² + bx + c = 0 y se mira el signo de la parábola. Si a > 0, la parábola abre hacia arriba: es positiva fuera de las raíces y negativa entre ellas.</p>
<code class="formula">a > 0 y raíces r₁ < r₂: ax² + bx + c > 0 en (−∞, r₁) ∪ (r₂, +∞) · < 0 en (r₁, r₂)</code>
<p>Con ≥ o ≤ las raíces entran en la solución (corchete); con > o < se quedan fuera (paréntesis). Si no hay raíces reales, la expresión tiene siempre el mismo signo que a.</p>
<h2>Ejemplo</h2>
<p>x² − 5x + 6 > 0. Las raíces son 2 y 3, y a = 1 > 0, así que la expresión es positiva fuera de ellas: la solución es <strong>(−∞, 2) ∪ (3, +∞)</strong>. Comprobación: con x = 0 vale 6 > 0, y con x = 2,5 vale −0,25, que no cumple.</p>
""",
        "faq": [
            ("¿Cómo paso mi inecuación a la forma ax² + bx + c > 0?", "Pasa todos los términos a la izquierda cambiándolos de signo. Por ejemplo, x² > 5x − 6 queda x² − 5x + 6 > 0."),
            ("¿Cuándo uso corchete y cuándo paréntesis?", "Corchete [ ] si el extremo es parte de la solución (con ≥ o ≤) y paréntesis ( ) si no lo es (con > o <). El infinito siempre va con paréntesis."),
            ("¿Qué significa ℝ y ∅?", "ℝ es el conjunto de todos los números reales: cualquier x cumple la inecuación. ∅ es el conjunto vacío: ningún x la cumple."),
        ],
        "relacionadas": ["ecuacion-segundo-grado", "ecuacion-primer-grado", "vertice-parabola", "sistema-ecuaciones-2x2"],
    },
    {
        "slug": "area-poligono-coordenadas",
        "titulo": "Área de un polígono a partir de las coordenadas",
        "titulo_seo": "Calcular el área de un polígono con las coordenadas de sus vértices (fórmula de Gauss)",
        "categoria": "matematicas",
        "descripcion": "Calcula el área, el perímetro y el centroide de un polígono a partir de las coordenadas de sus vértices con la fórmula del área de Gauss.",
        "palabras": ["area poligono coordenadas", "formula de gauss area", "formula del zapato", "shoelace", "area con coordenadas", "area de un poligono irregular", "vertices"],
        "intro": "Escribe los vértices en orden (siguiendo el contorno), cada uno como «x y», separados por punto y coma.",
        "campos": [
            {"id": "pts", "etiqueta": "Vértices en orden (x y; x y; …)", "tipo": "texto", "valor": "0 0; 6 0; 6 4; 3 7; 0 4", "ejemplo": "Por ejemplo: 0 0; 6 0; 6 4; 3 7; 0 4", "ayuda": "Separa x e y con un espacio y cada vértice con punto y coma. También vale (2, 3); (5, 1)."},
            {"id": "u", "etiqueta": "Unidad de las coordenadas", "tipo": "opciones", "valor": "m", "opciones": [("m", "Metros"), ("cm", "Centímetros"), ("km", "Kilómetros"), ("u", "Sin unidad")]},
        ],
        "calculo": r"""
var trozos = String(v.pts || "").split(/[;\n]+/), P = [];
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i].replace(/[()]/g, "").trim();
  if (t === "") continue;
  var xy = /,\s/.test(t) ? t.split(/,\s+/) : (/\s/.test(t) ? t.split(/\s+/) : t.split(","));
  if (xy.length !== 2) return "No entiendo el vértice «" + trozos[i].trim() + "». Escribe x e y separados por un espacio.";
  var x = Number(xy[0].replace(",", ".")), y = Number(xy[1].replace(",", "."));
  if (!isFinite(x) || !isFinite(y)) return "No entiendo el vértice «" + trozos[i].trim() + "».";
  P.push([x, y]);
}
if (P.length < 3) return "Hacen falta al menos 3 vértices.";
var n = P.length, s = 0, per = 0, cx = 0, cy = 0;
for (var k = 0; k < n; k++) {
  var p = P[k], q = P[(k + 1) % n], cr = p[0] * q[1] - q[0] * p[1];
  s += cr; cx += (p[0] + q[0]) * cr; cy += (p[1] + q[1]) * cr;
  per += Math.hypot(q[0] - p[0], q[1] - p[1]);
}
if (Math.abs(s) < 1e-12) return "El área sale 0: los puntos están alineados o el contorno se cruza sobre sí mismo.";
var u = v.u === "u" ? "" : " (" + v.u + ")", u2 = v.u === "u" ? "" : " (" + v.u + "²)";
var f = function (z) { var q2 = Math.round(z * 1e6) / 1e6; return (q2 === 0 ? 0 : q2).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var r = [
  ["Área" + u2, Math.abs(s) / 2, "num"],
  ["Perímetro" + u, per, "num"],
  ["Número de vértices", n, "int"],
  ["Centroide (centro de gravedad)", "(" + f(cx / (3 * s)) + ", " + f(cy / (3 * s)) + ")", "texto"],
  ["Sentido de los vértices", s > 0 ? "Antihorario" : "Horario", "texto"],
];
if (v.u === "m") r.splice(1, 0, ["Área en hectáreas", Math.abs(s) / 2 / 10000, "num"]);
return r;
""",
        "explicacion": """
<h2>Fórmula del área de Gauss (o del zapato)</h2>
<p>Si conoces las coordenadas de los vértices (x₁, y₁), (x₂, y₂), …, (xₙ, yₙ) en orden, el área del polígono es:</p>
<code class="formula">A = ½ · |(x₁y₂ − x₂y₁) + (x₂y₃ − x₃y₂) + … + (xₙy₁ − x₁yₙ)|</code>
<p>Se llama «del zapato» porque, al escribir las coordenadas en dos columnas, los productos cruzados se dibujan como los cordones. Funciona con cualquier polígono simple, cóncavo o convexo, siempre que los vértices sigan el contorno y los lados no se crucen.</p>
<p>El signo de la suma indica el sentido: positivo si los vértices van en sentido antihorario y negativo si van en sentido horario. El área es su valor absoluto.</p>
<h2>Ejemplo</h2>
<p>Una «casita» con vértices (0, 0), (6, 0), (6, 4), (3, 7) y (0, 4): los productos cruzados son 0, 24, 30, 12 y 0, que suman 66. El área es 66 / 2 = <strong>33 unidades cuadradas</strong>: un rectángulo de 6 × 4 = 24 más un tejado triangular de 6 × 3 / 2 = 9.</p>
""",
        "faq": [
            ("¿Importa por qué vértice empiezo?", "No. Puedes empezar por cualquiera y recorrer el contorno en cualquier sentido; lo que importa es no saltarte el orden."),
            ("¿Sirve para medir un terreno?", "Sí, si tienes las coordenadas de las esquinas en metros (por ejemplo, UTM del catastro o de un GPS). Para coordenadas en grados de latitud y longitud, primero hay que pasarlas a metros."),
            ("¿Qué pasa si los lados se cruzan?", "Con un polígono en forma de lazo la fórmula da un resultado sin sentido, porque las zonas se restan. Ordena los vértices siguiendo el contorno."),
        ],
        "relacionadas": ["area-terreno-irregular", "area-figuras", "distancia-entre-dos-puntos", "determinante-matriz"],
    },
    {
        "slug": "correlacion-spearman",
        "titulo": "Coeficiente de correlación de Spearman",
        "titulo_seo": "Calcular el coeficiente de correlación de Spearman (rho) entre dos listas de datos",
        "categoria": "matematicas",
        "descripcion": "Calcula el coeficiente de correlación de rangos de Spearman (rho) entre dos variables, con los rangos, el valor p y su interpretación.",
        "palabras": ["correlacion de spearman", "coeficiente de spearman", "rho de spearman", "correlacion por rangos", "correlacion no parametrica", "spearman calculadora"],
        "intro": "Pega los valores de las dos variables en el mismo orden: el primero de X va con el primero de Y, y así sucesivamente.",
        "campos": [
            {"id": "x", "etiqueta": "Valores de la variable X", "tipo": "texto", "valor": "2 4 5 1 3 6 8 7 10 9", "ejemplo": "Por ejemplo: horas de estudio 2 4 5 1 3"},
            {"id": "y", "etiqueta": "Valores de la variable Y (mismo orden)", "tipo": "texto", "valor": "5 6 7,5 4 5,5 7 9 8,5 9,5 6", "ejemplo": "Por ejemplo: notas 5 6 7,5 4 5,5"},
        ],
        "calculo": r"""
function leer(txt) {
  var tr = String(txt || "").trim().split(/[\s;]+/), xs = [];
  for (var i = 0; i < tr.length; i++) {
    if (tr[i] === "") continue;
    var n = Number(tr[i].replace(",", "."));
    if (!isFinite(n)) return "No entiendo «" + tr[i] + "». Escribe solo números separados por espacios.";
    xs.push(n);
  }
  return xs;
}
function rangos(xs) {
  var idx = xs.map(function (x, i) { return i; }).sort(function (a, b) { return xs[a] - xs[b]; }), r = new Array(xs.length), i = 0, emp = false;
  while (i < idx.length) {
    var j = i;
    while (j + 1 < idx.length && xs[idx[j + 1]] === xs[idx[i]]) j++;
    if (j > i) emp = true;
    for (var k = i; k <= j; k++) r[idx[k]] = (i + j) / 2 + 1;
    i = j + 1;
  }
  return { r: r, emp: emp };
}
function lg(x) {
  var c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
  var y = x, t = x + 5.5; t -= (x + 0.5) * Math.log(t);
  var s = 1.000000000190015;
  for (var j = 0; j < 6; j++) s += c[j] / ++y;
  return -t + Math.log(2.5066282746310005 * s / x);
}
function cf(a, b, x) {
  var qab = a + b, qap = a + 1, qam = a - 1, c = 1, d = 1 - qab * x / qap;
  if (Math.abs(d) < 1e-300) d = 1e-300;
  d = 1 / d; var h = d;
  for (var m = 1; m <= 300; m++) {
    var m2 = 2 * m, aa = m * (b - m) * x / ((qam + m2) * (a + m2));
    d = 1 + aa * d; if (Math.abs(d) < 1e-300) d = 1e-300; c = 1 + aa / c; if (Math.abs(c) < 1e-300) c = 1e-300; d = 1 / d; h *= d * c;
    aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2));
    d = 1 + aa * d; if (Math.abs(d) < 1e-300) d = 1e-300; c = 1 + aa / c; if (Math.abs(c) < 1e-300) c = 1e-300; d = 1 / d;
    var del = d * c; h *= del;
    if (Math.abs(del - 1) < 1e-12) break;
  }
  return h;
}
function ibeta(a, b, x) {
  if (x <= 0) return 0; if (x >= 1) return 1;
  var bt = Math.exp(lg(a + b) - lg(a) - lg(b) + a * Math.log(x) + b * Math.log(1 - x));
  return x < (a + 1) / (a + b + 2) ? bt * cf(a, b, x) / a : 1 - bt * cf(b, a, 1 - x) / b;
}
var X = leer(v.x), Y = leer(v.y);
if (typeof X === "string") return X;
if (typeof Y === "string") return Y;
if (X.length !== Y.length) return "Las dos listas tienen que tener los mismos datos (ahora hay " + X.length + " y " + Y.length + ").";
var n = X.length;
if (n < 3) return "Hacen falta al menos 3 parejas de datos.";
var RX = rangos(X), RY = rangos(Y), rx = RX.r, ry = RY.r, m = (n + 1) / 2, sxy = 0, sxx = 0, syy = 0, d2 = 0;
for (var i = 0; i < n; i++) { sxy += (rx[i] - m) * (ry[i] - m); sxx += (rx[i] - m) * (rx[i] - m); syy += (ry[i] - m) * (ry[i] - m); d2 += (rx[i] - ry[i]) * (rx[i] - ry[i]); }
if (sxx === 0 || syy === 0) return "Una de las variables tiene todos los valores iguales: la correlación no se puede calcular.";
var rho = sxy / Math.sqrt(sxx * syy), ab = Math.abs(rho);
var fuerza = ab >= 0.9 ? "muy fuerte" : ab >= 0.7 ? "fuerte" : ab >= 0.4 ? "moderada" : ab >= 0.2 ? "débil" : "muy débil o nula";
var gl = n - 2, p;
if (ab >= 1 - 1e-12) p = 0;
else { var t = rho * Math.sqrt(gl / (1 - rho * rho)); p = ibeta(gl / 2, 0.5, gl / (gl + t * t)); }
var fp = function (x) { return x < 0.0001 ? "< 0,0001" : x.toFixed(4).replace(".", ","); };
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
return [
  ["Coeficiente de Spearman (rho)", rho, "num"],
  ["Interpretación", rho === 0 ? "Sin relación monótona" : "Relación " + (rho > 0 ? "creciente" : "decreciente") + " " + fuerza, "texto"],
  ["Valor p (dos colas, aproximación t)", fp(p), "texto"],
  ["¿Significativa al 5 %?", p < 0.05 ? "Sí" : "No", "texto"],
  ["Número de parejas", n, "int"],
  ["Suma de d² (diferencias de rangos)", d2, "num"],
  ["Rangos de X", rx.map(f).join(" · "), "texto"],
  ["Rangos de Y", ry.map(f).join(" · "), "texto"],
  ["Empates", RX.emp || RY.emp ? "Hay empates: se usa el rango medio y la correlación de Pearson de los rangos" : "No hay empates", "texto"],
];
""",
        "explicacion": """
<h2>Qué mide</h2>
<p>El coeficiente de Spearman (ρ, rho) mide si dos variables suben o bajan a la vez, aunque la relación no sea una línea recta. En lugar de usar los valores, usa su <strong>orden</strong> (los rangos): el valor más pequeño tiene rango 1, el siguiente 2, etc. Va de −1 a 1.</p>
<code class="formula">ρ = 1 − 6 · Σd² / (n · (n² − 1))</code>
<p>d es la diferencia entre el rango de X y el de Y de cada pareja. Esta fórmula sirve cuando no hay empates; si los hay, a los valores repetidos se les da el rango medio y ρ se calcula como la correlación de Pearson de los rangos, que es lo que hace esta calculadora.</p>
<h2>Cómo se interpreta</h2>
<p>ρ cerca de 1: cuando una sube, la otra también. Cerca de −1: cuando una sube, la otra baja. Cerca de 0: no hay relación monótona. Como guía: por encima de 0,7 en valor absoluto es fuerte, entre 0,4 y 0,7 moderada y por debajo de 0,4 débil. El valor p dice si la relación podría deberse al azar; con menos de 10 parejas es solo orientativo.</p>
<h2>Ejemplo</h2>
<p>Con 5 alumnos cuyos rangos en horas de estudio son 1, 2, 3, 4, 5 y en nota 2, 1, 3, 5, 4, las diferencias al cuadrado suman 1 + 1 + 0 + 1 + 1 = 4, y ρ = 1 − 6 · 4 / (5 · 24) = <strong>0,8</strong>.</p>
""",
        "faq": [
            ("¿Cuándo uso Spearman en vez de Pearson?", "Cuando los datos son ordinales (puestos, valoraciones de 1 a 5), cuando hay valores muy extremos o cuando la relación es creciente pero no lineal. Pearson mide solo relaciones en línea recta."),
            ("¿Una correlación alta significa que una variable causa la otra?", "No. Solo dice que se mueven juntas. Puede haber una tercera variable que influya en las dos, o ser casualidad."),
            ("¿Qué hago con los valores repetidos?", "Nada: la calculadora les asigna el rango medio. Por ejemplo, si dos valores empatan en los puestos 3 y 4, los dos reciben el rango 3,5."),
        ],
        "relacionadas": ["regresion-lineal", "prueba-t-student", "prueba-chi-cuadrado", "percentiles-cuartiles"],
    },
    {
        "slug": "anova-un-factor",
        "titulo": "ANOVA de un factor",
        "titulo_seo": "Calculadora de ANOVA de un factor: comparar las medias de tres o más grupos",
        "categoria": "matematicas",
        "descripcion": "Calcula el ANOVA de un factor para comparar las medias de varios grupos: tabla con sumas de cuadrados, F, valor p y conclusión.",
        "palabras": ["anova", "anova de un factor", "analisis de la varianza", "anova calculadora", "comparar medias de varios grupos", "estadistico f", "tabla anova"],
        "intro": "Escribe los datos de cada grupo separados por espacios y separa un grupo de otro con punto y coma.",
        "campos": [
            {"id": "datos", "etiqueta": "Datos de los grupos (grupo; grupo; grupo)", "tipo": "texto", "valor": "6 8 4 5 3 4; 8 12 9 11 6 8; 13 9 11 8 7 12", "ejemplo": "Por ejemplo: 6 8 4; 8 12 9; 13 9 11", "ayuda": "Los números de un grupo van separados por espacios y los grupos por punto y coma. Los decimales, con coma o punto."},
            {"id": "alfa", "etiqueta": "Nivel de significación", "tipo": "opciones", "valor": "0.05", "opciones": [("0.05", "5 % (el habitual)"), ("0.01", "1 %"), ("0.1", "10 %")]},
        ],
        "calculo": r"""
function lg(x) {
  var c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
  var y = x, t = x + 5.5; t -= (x + 0.5) * Math.log(t);
  var s = 1.000000000190015;
  for (var j = 0; j < 6; j++) s += c[j] / ++y;
  return -t + Math.log(2.5066282746310005 * s / x);
}
function cf(a, b, x) {
  var qab = a + b, qap = a + 1, qam = a - 1, c = 1, d = 1 - qab * x / qap;
  if (Math.abs(d) < 1e-300) d = 1e-300;
  d = 1 / d; var h = d;
  for (var m = 1; m <= 300; m++) {
    var m2 = 2 * m, aa = m * (b - m) * x / ((qam + m2) * (a + m2));
    d = 1 + aa * d; if (Math.abs(d) < 1e-300) d = 1e-300; c = 1 + aa / c; if (Math.abs(c) < 1e-300) c = 1e-300; d = 1 / d; h *= d * c;
    aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2));
    d = 1 + aa * d; if (Math.abs(d) < 1e-300) d = 1e-300; c = 1 + aa / c; if (Math.abs(c) < 1e-300) c = 1e-300; d = 1 / d;
    var del = d * c; h *= del;
    if (Math.abs(del - 1) < 1e-12) break;
  }
  return h;
}
function ibeta(a, b, x) {
  if (x <= 0) return 0; if (x >= 1) return 1;
  var bt = Math.exp(lg(a + b) - lg(a) - lg(b) + a * Math.log(x) + b * Math.log(1 - x));
  return x < (a + 1) / (a + b + 2) ? bt * cf(a, b, x) / a : 1 - bt * cf(b, a, 1 - x) / b;
}
var bloques = String(v.datos || "").split(/[;\n]+/), G = [];
for (var i = 0; i < bloques.length; i++) {
  var tr = bloques[i].trim();
  if (tr === "") continue;
  var xs = [], ps = tr.split(/\s+/);
  for (var j = 0; j < ps.length; j++) {
    var n = Number(ps[j].replace(",", "."));
    if (!isFinite(n)) return "No entiendo «" + ps[j] + "» en el grupo " + (G.length + 1) + ". Separa los números con espacios y los grupos con punto y coma.";
    xs.push(n);
  }
  G.push(xs);
}
var k = G.length;
if (k < 2) return "Hacen falta al menos 2 grupos, separados por punto y coma.";
var N = 0, total = 0;
for (var g = 0; g < k; g++) { if (G[g].length < 1) return "Cada grupo necesita al menos un dato."; N += G[g].length; total += G[g].reduce(function (s, x) { return s + x; }, 0); }
if (N - k < 1) return "Hace falta algún grupo con más de un dato.";
var M = total / N, scb = 0, scw = 0, medias = [];
G.forEach(function (xs) {
  var m = xs.reduce(function (s, x) { return s + x; }, 0) / xs.length;
  medias.push(m);
  scb += xs.length * (m - M) * (m - M);
  xs.forEach(function (x) { scw += (x - m) * (x - m); });
});
var gl1 = k - 1, gl2 = N - k, cmb = scb / gl1, cmw = scw / gl2;
if (!(cmw > 0)) return "No hay variación dentro de los grupos: el ANOVA no se puede calcular.";
var F = cmb / cmw, p = ibeta(gl2 / 2, gl1 / 2, gl2 / (gl2 + gl1 * F)), alfa = Number(v.alfa) || 0.05;
var fp = function (x) { return x < 0.0001 ? "< 0,0001" : x.toFixed(4).replace(".", ","); };
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
return [
  ["Estadístico F", F, "num"],
  ["Valor p", fp(p), "texto"],
  ["Conclusión (nivel del " + f(alfa * 100) + " %)", p < alfa ? "Hay diferencias significativas entre las medias de los grupos" : "No hay pruebas de que las medias sean distintas", "texto"],
  ["Medias de los grupos", medias.map(function (m, i) { return "G" + (i + 1) + ": " + f(m); }).join(" · "), "texto"],
  ["Media general", M, "num"],
  ["Suma de cuadrados entre grupos (gl " + gl1 + ")", scb, "num"],
  ["Suma de cuadrados dentro de los grupos (gl " + gl2 + ")", scw, "num"],
  ["Cuadrado medio entre / dentro", f(cmb) + " / " + f(cmw), "texto"],
  ["Eta cuadrado (tamaño del efecto)", scb / (scb + scw), "num"],
];
""",
        "explicacion": """
<h2>Para qué sirve</h2>
<p>El ANOVA (análisis de la varianza) de un factor comprueba si las medias de tres o más grupos son iguales o si al menos una es distinta. Por ejemplo, si tres métodos de estudio dan notas medias diferentes. Hacer varias pruebas t por parejas aumentaría el riesgo de encontrar diferencias por casualidad; el ANOVA lo hace en una sola prueba.</p>
<h2>Cómo se calcula</h2>
<code class="formula">SC entre = Σ nᵢ · (x̄ᵢ − x̄)² · SC dentro = Σ Σ (x − x̄ᵢ)²</code>
<code class="formula">F = (SC entre / (k − 1)) / (SC dentro / (N − k))</code>
<p>k es el número de grupos y N el total de datos. Si las medias fueran iguales, F estaría cerca de 1. Cuanto mayor es F, más se separan las medias en comparación con la variación dentro de cada grupo. El valor p sale de la distribución F con (k − 1, N − k) grados de libertad.</p>
<h2>Ejemplo</h2>
<p>Con los grupos 6 8 4 5 3 4 (media 5), 8 12 9 11 6 8 (media 9) y 13 9 11 8 7 12 (media 10), la media general es 8. SC entre = 6 · (9 + 1 + 4) = 84 y SC dentro = 68. F = (84 / 2) / (68 / 15) = <strong>9,26</strong>, con un valor p de 0,0024: las medias son distintas.</p>
""",
        "faq": [
            ("¿El ANOVA dice qué grupo es diferente?", "No: solo dice si hay alguna diferencia. Para saber entre qué grupos, se hacen pruebas posteriores (post hoc), como la de Tukey o pruebas t con la corrección de Bonferroni."),
            ("¿Qué condiciones tienen que cumplir los datos?", "Que las observaciones sean independientes, que cada grupo siga aproximadamente una distribución normal y que las varianzas de los grupos sean parecidas. Con grupos de tamaño similar, el ANOVA tolera bien pequeñas desviaciones."),
            ("¿Qué es el eta cuadrado?", "La proporción de la variación total que se explica por pertenecer a un grupo u otro. Como orientación, 0,01 es un efecto pequeño, 0,06 mediano y 0,14 grande."),
        ],
        "relacionadas": ["prueba-t-student", "desviacion-tipica", "prueba-chi-cuadrado", "intervalo-confianza-media"],
    },
    {
        "slug": "distribucion-exponencial",
        "titulo": "Distribución exponencial",
        "titulo_seo": "Calculadora de la distribución exponencial: probabilidad de tiempos de espera",
        "categoria": "matematicas",
        "descripcion": "Calcula probabilidades con la distribución exponencial: que un tiempo de espera sea menor, mayor o esté entre dos valores, con la media o la tasa.",
        "palabras": ["distribucion exponencial", "probabilidad exponencial", "tiempo de espera probabilidad", "tasa lambda", "exponencial calculadora", "tiempo entre llegadas"],
        "intro": "Escribe el tiempo medio de espera (o la tasa λ) y los tiempos que quieres consultar, en la misma unidad (minutos, horas, años…).",
        "campos": [
            {"id": "modo", "etiqueta": "Dato que conoces", "tipo": "opciones", "valor": "media", "opciones": [("media", "Tiempo medio de espera (μ)"), ("tasa", "Tasa de sucesos por unidad de tiempo (λ)")]},
            {"id": "p", "etiqueta": "Tiempo medio μ", "valor": 10, "min": 0, "paso": "any", "segun": {"modo": {"media": "Tiempo medio μ", "tasa": "Tasa λ (sucesos por unidad de tiempo)"}}},
            {"id": "x1", "etiqueta": "Tiempo x", "valor": 5, "min": 0, "paso": "any"},
            {"id": "x2", "etiqueta": "Segundo tiempo (para «entre x y este»; 0 para no usarlo)", "valor": 15, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var p = Number(v.p), x1 = Number(v.x1), x2 = Number(v.x2);
if (!(p > 0)) return "Escribe un tiempo medio o una tasa mayor que 0.";
if (!(x1 >= 0)) return "El tiempo x tiene que ser 0 o mayor.";
var l = v.modo === "tasa" ? p : 1 / p, mu = 1 / l;
var F = function (x) { return 1 - Math.exp(-l * x); };
var pc = function (x) { return (x * 100).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " %"; };
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var r = [
  ["P(X ≤ " + f(x1) + "): esperar como mucho " + f(x1), F(x1), "num"],
  ["P(X > " + f(x1) + "): esperar más de " + f(x1), pc(1 - F(x1)), "texto"],
];
if (x2 > 0) {
  var a = Math.min(x1, x2), b = Math.max(x1, x2);
  r.push(["P(" + f(a) + " < X < " + f(b) + ")", pc(F(b) - F(a)), "texto"]);
}
r.push(["Como porcentaje, P(X ≤ " + f(x1) + ")", pc(F(x1)), "texto"]);
r.push(["Tasa λ", l, "num"]);
r.push(["Media y desviación típica", mu, "num"]);
r.push(["Mediana (la mitad espera menos que esto)", mu * Math.LN2, "num"]);
return r;
""",
        "explicacion": """
<h2>Qué es la distribución exponencial</h2>
<p>Describe el tiempo que pasa hasta que ocurre un suceso que llega al azar y a un ritmo constante: el próximo cliente en una tienda, la siguiente llamada a un centro de atención o la avería de un componente electrónico. Es la pareja de la distribución de Poisson: si los sucesos por unidad de tiempo siguen una Poisson de tasa λ, el tiempo entre ellos es exponencial.</p>
<code class="formula">P(X ≤ x) = 1 − e^(−λx) · P(X > x) = e^(−λx) · media = 1 / λ</code>
<p>La media y la desviación típica son iguales (1/λ), y la mediana es ln 2 / λ ≈ 0,693 · media: más de la mitad de las esperas son más cortas que la media.</p>
<h2>Ejemplo</h2>
<p>A una ventanilla llega de media un cliente cada 10 minutos (λ = 0,1 por minuto). La probabilidad de que el siguiente llegue en menos de 5 minutos es 1 − e<sup>−0,5</sup> = <strong>0,3935</strong> (39,35 %). La de que tarde entre 5 y 15 minutos es e<sup>−0,5</sup> − e<sup>−1,5</sup> = 38,34 %.</p>
<p>La exponencial «no tiene memoria»: si ya llevas 10 minutos esperando, la probabilidad de esperar 5 más es la misma que al principio.</p>
""",
        "faq": [
            ("¿Cómo paso de la media a la tasa λ?", "λ = 1 / media. Si llega un autobús cada 20 minutos de media, λ = 1/20 = 0,05 autobuses por minuto, o 3 por hora."),
            ("¿Qué significa que no tiene memoria?", "Que el tiempo ya esperado no cambia lo que queda: P(X > s + t | X > s) = P(X > t). Por eso sirve para sucesos al azar, pero no para cosas que se desgastan con el tiempo."),
            ("¿Qué diferencia hay con la distribución de Poisson?", "La de Poisson cuenta cuántos sucesos hay en un intervalo (un número entero); la exponencial mide el tiempo entre un suceso y el siguiente (un número continuo)."),
        ],
        "relacionadas": ["distribucion-poisson", "distribucion-normal", "distribucion-binomial", "probabilidad"],
    },
    {
        "slug": "cifras-significativas",
        "titulo": "Contador de cifras significativas",
        "titulo_seo": "Contar las cifras significativas de un número y redondear a n cifras significativas",
        "categoria": "matematicas",
        "descripcion": "Cuenta las cifras significativas de un número, te dice cuáles son y lo redondea a las cifras significativas que quieras, también en notación científica.",
        "palabras": ["cifras significativas", "contar cifras significativas", "cuantas cifras significativas tiene", "redondear cifras significativas", "ceros significativos", "notacion cientifica"],
        "intro": "Escribe el número tal como aparece (con los ceros que tenga, sin separador de miles). Los decimales, con coma o punto.",
        "campos": [
            {"id": "num", "etiqueta": "Número", "tipo": "texto", "valor": "0,004560", "ejemplo": "Por ejemplo: 0,004560 o 12300 o 3,20e5"},
            {"id": "n", "etiqueta": "Redondear a estas cifras significativas", "valor": 2, "min": 1, "max": 15, "paso": 1},
        ],
        "calculo": r"""
var s = String(v.num || "").trim().replace(/\s/g, "").replace(/×10\^?/i, "e").replace(/^\+/, "");
if (s === "") return "Escribe un número.";
var m = s.match(/^(-?)(\d*)(?:[.,](\d*))?(?:[eE]([+-]?\d+))?$/);
if (!m || (m[2] === "" && (m[3] === undefined || m[3] === ""))) return "No entiendo «" + v.num + "». Escribe un número sin separador de miles, como 0,0450 o 12300.";
var ent = m[2], dec = m[3], conComa = dec !== undefined, todos = ent + (dec || "");
var primero = todos.search(/[1-9]/);
if (primero < 0) return [["Cifras significativas", 0, "int"], ["Nota", "El cero no tiene cifras significativas (salvo que se escriba con decimales que indiquen la precisión, como 0,00).", "texto"]];
var cifras, ambiguo = false;
if (conComa) cifras = todos.slice(primero);
else {
  var sinFin = ent.replace(/0+$/, "");
  cifras = ent.slice(primero, sinFin.length);
  ambiguo = sinFin.length < ent.length;
}
var x = Number((m[1] || "") + (ent || "0") + "." + (dec || "") + (m[4] ? "e" + m[4] : ""));
var n = Math.round(Number(v.n));
if (!(n >= 1 && n <= 15)) return "Elige entre 1 y 15 cifras significativas para redondear.";
var r = Number(x.toPrecision(n)), e = Math.floor(Math.log10(Math.abs(r)));
var dd = Math.max(0, n - 1 - e), red = dd > 20 ? r.toExponential(n - 1) : r.toFixed(dd);
var cien = r.toExponential(n - 1).split("e");
var res = [
  ["Cifras significativas", cifras.length, "int"],
  ["Cuáles son", cifras.split("").join(" "), "texto"],
];
if (ambiguo) res.push(["Ceros finales", "Los ceros del final de un número entero son ambiguos: aquí no se cuentan. Si son medidos, escríbelo en notación científica (" + Number(x).toExponential(ent.length - primero - 1).replace(".", ",").replace(/e\+?/, " × 10^") + " tendría " + (ent.length - primero) + ").", "texto"]);
res.push(["Redondeado a " + n + " cifras significativas", red.replace(".", ","), "texto"]);
res.push(["En notación científica", cien[0].replace(".", ",") + " × 10^" + Number(cien[1]), "texto"]);
return res;
""",
        "explicacion": """
<h2>Reglas para contar cifras significativas</h2>
<ul>
<li>Todas las cifras distintas de cero son significativas: 456 tiene 3.</li>
<li>Los ceros entre cifras significativas también: 4,05 tiene 3.</li>
<li>Los ceros a la izquierda nunca cuentan, solo indican la posición de la coma: 0,0045 tiene 2.</li>
<li>Los ceros a la derecha de la coma decimal sí cuentan, porque indican precisión: 4,50 tiene 3 y 0,004560 tiene 4.</li>
<li>Los ceros al final de un número entero son ambiguos: 12 300 puede tener 3, 4 o 5. Para dejarlo claro se usa la notación científica: 1,230 × 10⁴ tiene 4.</li>
</ul>
<h2>Redondear a n cifras significativas</h2>
<p>Se cuentan n cifras desde la primera distinta de cero y se redondea la última mirando la siguiente: si es 5 o más, sube. Ejemplo: 0,004560 a 2 cifras significativas es <strong>0,0046</strong>, y 123 456 a 3 es 123 000 (1,23 × 10⁵).</p>
<p>En física y química, el resultado de una multiplicación o división se da con tantas cifras significativas como el dato que menos tenga.</p>
""",
        "faq": [
            ("¿Cuántas cifras significativas tiene 0,0050?", "Dos: el 5 y el cero final. Los ceros de la izquierda solo marcan la posición de la coma."),
            ("¿Y 100?", "Depende de cómo se midió. Escrito así es ambiguo; por convenio se dice que tiene 1. Si quieres indicar 3, escríbelo como 1,00 × 10²."),
            ("¿Qué diferencia hay entre decimales y cifras significativas?", "Los decimales se cuentan desde la coma; las cifras significativas, desde la primera cifra distinta de cero. 0,0046 tiene 4 decimales pero solo 2 cifras significativas."),
        ],
        "relacionadas": ["redondear-numeros", "notacion-cientifica", "porcentaje-de-error", "decimal-a-fraccion"],
    },
    {
        "slug": "suma-de-series",
        "titulo": "Suma de los números de 1 a n, de sus cuadrados y de sus cubos",
        "titulo_seo": "Calcular la suma de 1 a n, la suma de cuadrados, de cubos, de pares y de impares",
        "categoria": "matematicas",
        "descripcion": "Suma los números enteros de 1 a n (o entre dos números), sus cuadrados y sus cubos, y los pares e impares, con las fórmulas de Gauss.",
        "palabras": ["suma de 1 a n", "suma de los primeros n numeros", "suma de cuadrados", "suma de cubos", "formula de gauss suma", "suma de numeros pares", "suma de impares", "sumatorio"],
        "intro": "Escribe hasta qué número quieres sumar. Si no empiezas en 1, cambia el número inicial.",
        "campos": [
            {"id": "m", "etiqueta": "Desde el número", "valor": 1, "min": 0, "paso": 1},
            {"id": "n", "etiqueta": "Hasta el número", "valor": 100, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var m = Number(v.m), n = Number(v.n);
if (!(Number.isInteger(m) && Number.isInteger(n))) return "Escribe números enteros.";
if (m < 0 || n < 0) return "Usa números de 0 en adelante.";
if (m > n) return "El número inicial no puede ser mayor que el final.";
if (n > 1e9) return "Elige un número final de hasta mil millones.";
var B = function (x) { return BigInt(x); };
var S1 = function (x) { x = B(x); return x * (x + 1n) / 2n; };
var S2 = function (x) { x = B(x); return x * (x + 1n) * (2n * x + 1n) / 6n; };
var S3 = function (x) { var s = S1(x); return s * s; };
var Sp = function (x) { var k = B(Math.floor(x / 2)); return k * (k + 1n); };
var Si = function (x) { var k = B(Math.floor((x + 1) / 2)); return k * k; };
var a = Math.max(m - 1, 0);
var t = function (F) { return (F(n) - F(a)).toLocaleString("es-ES"); };
var cuantos = n - m + 1;
return [
  ["Suma de " + m.toLocaleString("es-ES") + " a " + n.toLocaleString("es-ES"), Number(S1(n) - S1(a)), "int"],
  ["Suma exacta", t(S1), "texto"],
  ["Suma de los cuadrados", t(S2), "texto"],
  ["Suma de los cubos", t(S3), "texto"],
  ["Suma de los pares", t(Sp), "texto"],
  ["Suma de los impares", t(Si), "texto"],
  ["Cuántos números se suman", cuantos, "int"],
  ["Media de los números", (m + n) / 2, "num"],
];
""",
        "explicacion": """
<h2>Las fórmulas</h2>
<code class="formula">1 + 2 + … + n = n · (n + 1) / 2</code>
<code class="formula">1² + 2² + … + n² = n · (n + 1) · (2n + 1) / 6</code>
<code class="formula">1³ + 2³ + … + n³ = [n · (n + 1) / 2]²</code>
<p>La primera es la de Gauss: se cuenta que, de niño, sumó los números de 1 a 100 emparejando el primero con el último (1 + 100), el segundo con el penúltimo (2 + 99)… Son 50 parejas que suman 101: 5050. La suma de los cubos es justo el cuadrado de la suma de los números.</p>
<p>La suma de los n primeros impares es n² (1 + 3 + 5 + 7 = 16 = 4²) y la de los n primeros pares es n · (n + 1).</p>
<h2>Sumar entre dos números</h2>
<p>Para sumar de m a n se resta la suma hasta m − 1: por ejemplo, de 50 a 100 es 5050 − 1225 = 3825. Con 1 a 100: la suma es <strong>5050</strong>, la de cuadrados 338 350 y la de cubos 25 502 500.</p>
""",
        "faq": [
            ("¿Cuánto suman los números del 1 al 100?", "5050: 100 · 101 / 2."),
            ("¿Cuánto suman los números del 1 al 1000?", "500 500: 1000 · 1001 / 2."),
            ("¿Esto es una progresión aritmética?", "Sí: los números de 1 a n son una progresión aritmética de diferencia 1. Para otras diferencias, usa la calculadora de progresiones."),
        ],
        "relacionadas": ["progresion-aritmetica-geometrica", "sucesion-fibonacci", "potencias", "factorial"],
    },
    {
        "slug": "ecuacion-plano-tres-puntos",
        "titulo": "Ecuación del plano que pasa por tres puntos",
        "titulo_seo": "Calcular la ecuación del plano que pasa por tres puntos del espacio",
        "categoria": "matematicas",
        "descripcion": "Calcula la ecuación general del plano que pasa por tres puntos, su vector normal, las ecuaciones paramétricas y la distancia al origen.",
        "palabras": ["ecuacion del plano", "plano que pasa por tres puntos", "ecuacion general del plano", "vector normal del plano", "ecuaciones parametricas plano", "geometria en el espacio"],
        "intro": "Escribe las coordenadas (x, y, z) de los tres puntos. No pueden estar en la misma recta.",
        "campos": [
            {"id": "ax", "etiqueta": "Punto A: x", "valor": 1, "paso": "any"},
            {"id": "ay", "etiqueta": "Punto A: y", "valor": 2, "paso": "any"},
            {"id": "az", "etiqueta": "Punto A: z", "valor": 3, "paso": "any"},
            {"id": "bx", "etiqueta": "Punto B: x", "valor": 2, "paso": "any"},
            {"id": "by", "etiqueta": "Punto B: y", "valor": 3, "paso": "any"},
            {"id": "bz", "etiqueta": "Punto B: z", "valor": 1, "paso": "any"},
            {"id": "cx", "etiqueta": "Punto C: x", "valor": 3, "paso": "any"},
            {"id": "cy", "etiqueta": "Punto C: y", "valor": 1, "paso": "any"},
            {"id": "cz", "etiqueta": "Punto C: z", "valor": 2, "paso": "any"},
        ],
        "calculo": r"""
var A = [Number(v.ax), Number(v.ay), Number(v.az)], B = [Number(v.bx), Number(v.by), Number(v.bz)], C = [Number(v.cx), Number(v.cy), Number(v.cz)];
if (A.concat(B, C).some(function (z) { return !isFinite(z); })) return "Escribe las tres coordenadas de cada punto.";
var u = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], w = [C[0] - A[0], C[1] - A[1], C[2] - A[2]];
var n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
var nn = Math.hypot(n[0], n[1], n[2]), escala = Math.max(1, Math.hypot(u[0], u[1], u[2]) * Math.hypot(w[0], w[1], w[2]));
if (nn < 1e-12 * escala) return "Los tres puntos están en la misma recta (o se repiten): por ellos pasan infinitos planos.";
var d = -(n[0] * A[0] + n[1] * A[1] + n[2] * A[2]);
var todos = n.concat([d]);
if (todos.every(function (z) { return Math.abs(z - Math.round(z)) < 1e-9; })) {
  var mcd = function (p, q) { p = Math.abs(Math.round(p)); q = Math.abs(Math.round(q)); while (q) { var t = p % q; p = q; q = t; } return p; };
  var g = todos.reduce(function (p, q) { return mcd(p, q); }, 0);
  var prim = n[0] !== 0 ? n[0] : (n[1] !== 0 ? n[1] : n[2]);
  if (g > 0) { if (prim < 0) g = -g; n = n.map(function (z) { return Math.round(z) / g; }); d = Math.round(d) / g; }
}
var f = function (z) { var q = Math.round(z * 1e6) / 1e6; return (q === 0 ? 0 : q).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var ec = "", vars = ["x", "y", "z"];
for (var i = 0; i < 3; i++) {
  if (Math.abs(n[i]) < 1e-12) continue;
  var m = Math.abs(n[i]), t2 = (Math.abs(m - 1) < 1e-12 ? "" : f(m)) + vars[i];
  ec += ec === "" ? (n[i] < 0 ? "−" : "") + t2 : (n[i] < 0 ? " − " : " + ") + t2;
}
if (Math.abs(d) > 1e-12) ec += (d < 0 ? " − " : " + ") + f(Math.abs(d));
ec += " = 0";
var param = "x = " + f(A[0]) + " + " + f(u[0]) + "λ + " + f(w[0]) + "μ · y = " + f(A[1]) + " + " + f(u[1]) + "λ + " + f(w[1]) + "μ · z = " + f(A[2]) + " + " + f(u[2]) + "λ + " + f(w[2]) + "μ";
return [
  ["Ecuación general del plano", ec, "texto"],
  ["Vector normal", "(" + n.map(f).join(", ") + ")", "texto"],
  ["Vectores directores AB y AC", "(" + u.map(f).join(", ") + ") y (" + w.map(f).join(", ") + ")", "texto"],
  ["Ecuaciones paramétricas", param.replace(/\+ -/g, "− ").replace(/([+−] )1([λμ])/g, "$1$2"), "texto"],
  ["Distancia del plano al origen", Math.abs(d) / Math.hypot(n[0], n[1], n[2]), "num"],
  ["Área del triángulo ABC", nn / 2, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con tres puntos A, B y C no alineados se forman dos vectores del plano, AB y AC. Su producto vectorial da un vector <strong>normal</strong> n = (a, b, c), perpendicular al plano. La ecuación general es:</p>
<code class="formula">n = AB × AC = (a, b, c) · ax + by + cz + d = 0, con d = −(a·x_A + b·y_A + c·z_A)</code>
<p>Las ecuaciones paramétricas usan un punto y los dos vectores directores: (x, y, z) = A + λ·AB + μ·AC. La distancia del plano al origen es |d| / √(a² + b² + c²), y la mitad del módulo del vector normal es el área del triángulo ABC.</p>
<h2>Ejemplo</h2>
<p>A(1, 2, 3), B(2, 3, 1) y C(3, 1, 2). AB = (1, 1, −2) y AC = (2, −1, −1). El producto vectorial da (−3, −3, −3), que simplificado es (1, 1, 1). Con A: 1 + 2 + 3 + d = 0, así que d = −6. El plano es <strong>x + y + z − 6 = 0</strong>. Comprobación con B: 2 + 3 + 1 − 6 = 0.</p>
""",
        "faq": [
            ("¿Por qué no pueden estar alineados los tres puntos?", "Porque por una recta pasan infinitos planos (como las páginas de un libro abierto alrededor del lomo). Hace falta un tercer punto fuera de la recta para fijar uno solo."),
            ("¿La ecuación del plano es única?", "No del todo: se puede multiplicar por cualquier número distinto de 0 y sigue siendo el mismo plano. Por eso la simplificamos dividiendo entre el máximo común divisor cuando los coeficientes son enteros."),
            ("¿Cómo compruebo si un cuarto punto está en el plano?", "Sustituye sus coordenadas en la ecuación: si da 0, está en el plano. Si da otro número, ese número dividido entre el módulo del vector normal es su distancia con signo."),
        ],
        "relacionadas": ["producto-vectorial", "producto-escalar-vectores", "determinante-matriz", "distancia-punto-recta"],
    },
    {
        "slug": "tabla-valores-funcion",
        "titulo": "Tabla de valores de una función",
        "titulo_seo": "Hacer la tabla de valores de una función lineal, cuadrática o exponencial",
        "categoria": "matematicas",
        "descripcion": "Genera la tabla de valores de una función lineal, cuadrática o exponencial entre dos valores de x, con el paso que quieras. Ideal para dibujar la gráfica.",
        "palabras": ["tabla de valores", "tabla de valores de una funcion", "tabla de valores funcion cuadratica", "tabla de valores funcion lineal", "valores para graficar", "funcion exponencial tabla"],
        "intro": "Elige el tipo de función, escribe sus coeficientes y el intervalo de x. Te damos los pares (x, y) para dibujar la gráfica.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de función", "tipo": "opciones", "valor": "cuadratica", "opciones": [("lineal", "Lineal: y = m·x + n"), ("cuadratica", "Cuadrática: y = a·x² + b·x + c"), ("exponencial", "Exponencial: y = a·bˣ")]},
            {"id": "a", "etiqueta": "a", "valor": 1, "paso": "any", "segun": {"tipo": {"lineal": "Pendiente m", "cuadratica": "Coeficiente a (de x²)", "exponencial": "Coeficiente a"}}},
            {"id": "b", "etiqueta": "b", "valor": -2, "paso": "any", "segun": {"tipo": {"lineal": "Ordenada en el origen n", "cuadratica": "Coeficiente b (de x)", "exponencial": "Base b (positiva)"}}},
            {"id": "c", "etiqueta": "Término independiente c", "valor": -3, "paso": "any", "segun": {"tipo": {"lineal": None, "cuadratica": "Término independiente c", "exponencial": None}}},
            {"id": "x1", "etiqueta": "x desde", "valor": -2, "paso": "any"},
            {"id": "x2", "etiqueta": "x hasta", "valor": 4, "paso": "any"},
            {"id": "paso", "etiqueta": "Paso (cada cuánto)", "valor": 1, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var t = v.tipo || "cuadratica", a = Number(v.a), b = Number(v.b), c = Number(v.c) || 0, x1 = Number(v.x1), x2 = Number(v.x2), p = Number(v.paso);
if (![a, b, x1, x2, p].every(isFinite)) return "Rellena todos los campos con números.";
if (!(p > 0)) return "El paso tiene que ser mayor que 0.";
if (x2 < x1) { var tt = x1; x1 = x2; x2 = tt; }
var filas = Math.floor((x2 - x1) / p + 1e-9) + 1;
if (filas > 201) return "Salen " + filas + " filas: aumenta el paso o reduce el intervalo (máximo 201).";
if (t === "exponencial" && !(b > 0)) return "En la función exponencial la base tiene que ser positiva.";
var fn = t === "lineal" ? function (x) { return a * x + b; } : t === "cuadratica" ? function (x) { return a * x * x + b * x + c; } : function (x) { return a * Math.pow(b, x); };
var f = function (z) { var q = Math.round(z * 1e6) / 1e6; return (q === 0 ? 0 : q).toLocaleString("es-ES", { maximumFractionDigits: 6 }); };
var pares = [], ys = [];
for (var i = 0; i < filas; i++) { var x = Math.round((x1 + i * p) * 1e9) / 1e9, y = fn(x); ys.push(y); pares.push("(" + f(x) + ", " + f(y) + ")"); }
var r = [
  ["Tabla de valores (x, y)", pares.join(" · "), "texto"],
  ["Número de puntos", filas, "int"],
  ["y mínima y máxima de la tabla", f(Math.min.apply(null, ys)) + " y " + f(Math.max.apply(null, ys)), "texto"],
  ["Corte con el eje y (x = 0)", t === "lineal" ? b : t === "cuadratica" ? c : a, "num"],
];
if (t === "cuadratica" && a !== 0) r.push(["Vértice de la parábola", "(" + f(-b / (2 * a)) + ", " + f(fn(-b / (2 * a))) + ")", "texto"]);
if (t === "lineal" && a !== 0) r.push(["Corte con el eje x", -b / a, "num"]);
return r;
""",
        "explicacion": """
<h2>Para qué sirve una tabla de valores</h2>
<p>Para dibujar la gráfica de una función a mano: se eligen varios valores de x, se calcula la y de cada uno y se marcan los puntos (x, y) en los ejes. Después se unen con una línea (recta en la lineal, curva en las demás).</p>
<code class="formula">Lineal: y = m·x + n · Cuadrática: y = a·x² + b·x + c · Exponencial: y = a·bˣ</code>
<p>En la lineal bastan dos puntos, pero conviene poner tres para comprobar. En la cuadrática es útil incluir el vértice, x = −b / 2a, y algunos valores a cada lado, porque la parábola es simétrica. En la exponencial, si b > 1 crece cada vez más deprisa, y si 0 < b < 1 decrece hacia 0.</p>
<h2>Ejemplo</h2>
<p>y = x² − 2x − 3 entre −2 y 4: los puntos son (−2, 5), (−1, 0), (0, −3), (1, −4), (2, −3), (3, 0) y (4, 5). El vértice es <strong>(1, −4)</strong> y la parábola corta el eje x en −1 y 3.</p>
""",
        "faq": [
            ("¿Cuántos puntos necesito para dibujar la gráfica?", "Para una recta, 2 (mejor 3). Para una parábola, al menos 5 incluyendo el vértice. Para una exponencial, unos 5 o 6 repartidos a los dos lados de x = 0."),
            ("¿Puedo usar decimales en el paso?", "Sí. Con un paso de 0,5 o 0,25 la tabla tiene más puntos y la curva sale más precisa."),
            ("¿Qué pasa si a = 0 en la cuadrática?", "Deja de ser una parábola y queda una recta, y = b·x + c. La tabla se calcula igual."),
        ],
        "relacionadas": ["vertice-parabola", "ecuacion-de-la-recta", "ecuacion-segundo-grado", "logaritmos"],
    },
    {
        "slug": "rango-matriz",
        "titulo": "Rango de una matriz",
        "titulo_seo": "Calcular el rango de una matriz por el método de Gauss, paso a paso",
        "categoria": "matematicas",
        "descripcion": "Calcula el rango de una matriz de cualquier tamaño hasta 6x6 por el método de Gauss y muestra la matriz escalonada.",
        "palabras": ["rango de una matriz", "calcular rango matriz", "rango por gauss", "matriz escalonada", "rango matriz 3x3", "rango matriz 4x4", "filas linealmente independientes"],
        "intro": "Escribe la matriz fila a fila: los números de cada fila separados por espacios y las filas separadas por punto y coma.",
        "campos": [
            {"id": "m", "etiqueta": "Matriz (fila; fila; fila)", "tipo": "texto", "valor": "1 2 3; 2 4 6; 1 0 1", "ejemplo": "Por ejemplo: 1 2 3; 2 4 6; 1 0 1", "ayuda": "Hasta 6 filas y 6 columnas. Los decimales con coma o punto, y también valen fracciones como 1/2."},
        ],
        "calculo": r"""
var filas = String(v.m || "").split(/[;\n]+/), M = [];
for (var i = 0; i < filas.length; i++) {
  var t = filas[i].trim();
  if (t === "") continue;
  var fila = t.split(/\s+/).map(function (s) {
    s = s.replace(",", ".");
    if (/^-?\d*\.?\d+\/\d*\.?\d+$/.test(s)) { var pq = s.split("/"); return Number(pq[0]) / Number(pq[1]); }
    return Number(s);
  });
  if (fila.some(function (z) { return !isFinite(z); })) return "No entiendo la fila «" + t + "». Escribe solo números separados por espacios.";
  M.push(fila);
}
if (M.length === 0) return "Escribe la matriz.";
var nc = M[0].length;
if (M.some(function (r) { return r.length !== nc; })) return "Todas las filas tienen que tener el mismo número de elementos.";
if (M.length > 6 || nc > 6) return "Como máximo 6 filas y 6 columnas.";
var nf = M.length, E = M.map(function (r) { return r.slice(); }), maxAbs = 0;
E.forEach(function (r) { r.forEach(function (z) { maxAbs = Math.max(maxAbs, Math.abs(z)); }); });
var eps = 1e-10 * Math.max(1, maxAbs), rango = 0, pivotes = [];
for (var col = 0; col < nc && rango < nf; col++) {
  var piv = rango;
  for (var k = rango + 1; k < nf; k++) if (Math.abs(E[k][col]) > Math.abs(E[piv][col])) piv = k;
  if (Math.abs(E[piv][col]) < eps) continue;
  var tmp = E[piv]; E[piv] = E[rango]; E[rango] = tmp;
  for (var j = rango + 1; j < nf; j++) {
    var fac = E[j][col] / E[rango][col];
    for (var c2 = col; c2 < nc; c2++) { E[j][c2] -= fac * E[rango][c2]; if (Math.abs(E[j][c2]) < eps) E[j][c2] = 0; }
  }
  pivotes.push(col + 1);
  rango++;
}
var f = function (z) { var q = Math.round(z * 1e4) / 1e4; return (q === 0 ? 0 : q).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var maxR = Math.min(nf, nc);
return [
  ["Rango", rango, "int"],
  ["Tamaño de la matriz", nf + " × " + nc, "texto"],
  ["¿Rango máximo?", rango === maxR ? "Sí: rango máximo (" + maxR + ")" : "No: el máximo posible sería " + maxR, "texto"],
  ["Filas linealmente independientes", rango + " de " + nf, "texto"],
  ["Columnas con pivote", pivotes.length ? pivotes.join(", ") : "Ninguna (matriz nula)", "texto"],
  ["Matriz escalonada", E.map(function (r) { return "[" + r.map(f).join("  ") + "]"; }).join(" · "), "texto"],
];
""",
        "explicacion": """
<h2>Qué es el rango</h2>
<p>El rango de una matriz es el número de filas (o de columnas, da lo mismo) linealmente independientes: las que no se pueden obtener combinando las demás. También es el tamaño del mayor menor (determinante de una submatriz cuadrada) distinto de cero.</p>
<h2>Método de Gauss</h2>
<p>Se hacen operaciones elementales con las filas (intercambiarlas, multiplicar una por un número distinto de 0 y sumarle a una fila un múltiplo de otra) hasta dejar la matriz <strong>escalonada</strong>: con ceros debajo de cada primer elemento no nulo. Estas operaciones no cambian el rango. El rango es el número de filas que no quedan enteras a cero.</p>
<h2>Ejemplo</h2>
<p>En la matriz con filas (1, 2, 3), (2, 4, 6) y (1, 0, 1), la segunda fila es el doble de la primera. Al escalonar, esa fila se anula y quedan dos filas no nulas: el rango es <strong>2</strong>. Su determinante es 0, por eso el rango no llega a 3.</p>
""",
        "faq": [
            ("¿Para qué sirve el rango?", "Para saber si un sistema de ecuaciones tiene solución (teorema de Rouché-Frobenius: si el rango de la matriz de coeficientes y el de la ampliada coinciden, es compatible), y si unos vectores son linealmente independientes."),
            ("¿Cuál es el rango máximo de una matriz?", "El menor entre el número de filas y el de columnas. Una matriz 3 × 4 tiene como mucho rango 3."),
            ("¿Qué relación hay con el determinante?", "Una matriz cuadrada n × n tiene rango n si y solo si su determinante es distinto de 0."),
        ],
        "relacionadas": ["determinante-matriz", "multiplicar-matrices", "sistema-ecuaciones-3x3", "sistema-ecuaciones-2x2"],
    },
    {
        "slug": "area-perimetro-elipse",
        "titulo": "Calculadora del área y el perímetro de una elipse",
        "titulo_seo": "Área, perímetro, excentricidad y focos de una elipse",
        "categoria": "matematicas",
        "descripcion": "Calcula el área y el perímetro de una elipse (u óvalo) a partir de sus ejes o semiejes, y también la excentricidad y la distancia de los focos.",
        "palabras": ["area elipse", "perimetro elipse", "area de un ovalo", "excentricidad elipse", "focos de una elipse", "formula perimetro elipse ramanujan"],
        "intro": "Pon las dos medidas de la elipse y elige si son los ejes completos (de borde a borde) o los semiejes (del centro al borde). Las unidades del resultado son las mismas que uses.",
        "campos": [
            {"id": "tipo", "etiqueta": "¿Qué medidas tienes?", "tipo": "opciones", "valor": "semi", "opciones": [("semi", "Los semiejes (del centro al borde)"), ("ejes", "Los ejes completos (de borde a borde)")]},
            {"id": "a", "etiqueta": "Semieje mayor", "valor": 5, "paso": "any", "min": 0, "segun": {"tipo": {"semi": "Semieje mayor", "ejes": "Eje mayor (largo total)"}}},
            {"id": "b", "etiqueta": "Semieje menor", "valor": 3, "paso": "any", "min": 0, "segun": {"tipo": {"semi": "Semieje menor", "ejes": "Eje menor (ancho total)"}}},
        ],
        "calculo": r"""
if (!(v.a > 0) || !(v.b > 0)) return "Pon las dos medidas de la elipse.";
var a = Math.max(v.a, v.b), b = Math.min(v.a, v.b);
if (v.tipo === "ejes") { a = a / 2; b = b / 2; }
var h = Math.pow((a - b) / (a + b), 2);
var per = Math.PI * (a + b) * (1 + 3 * h / (10 + Math.sqrt(4 - 3 * h)));
var c = Math.sqrt(a * a - b * b);
return [["Área", Math.PI * a * b, "num"], ["Perímetro", per, "num"], ["Excentricidad", c / a, "num"], ["Distancia del centro a cada foco", c, "num"], ["Semieje mayor", a, "num"], ["Semieje menor", b, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una elipse tiene un semieje mayor <em>a</em> y un semieje menor <em>b</em>, que van del centro al borde. El área tiene una fórmula exacta; el perímetro no, y se usa la aproximación de Ramanujan, que es muy precisa (el error es despreciable incluso en elipses muy alargadas):</p>
<code class="formula">área = π · a · b<br>perímetro ≈ π (a + b) [1 + 3h ÷ (10 + √(4 − 3h))], con h = ((a − b) ÷ (a + b))²<br>c = √(a² − b²) · excentricidad = c ÷ a</code>
<h2>Ejemplo</h2>
<p>Con semiejes de 5 y 3 cm, el área es π × 5 × 3 ≈ <strong>47,12 cm²</strong> y el perímetro, unos <strong>25,53 cm</strong>. Los focos están a √(25 − 9) = 4 cm del centro y la excentricidad es 0,8.</p>
<h2>Cómo interpretarlo</h2>
<p>La excentricidad va de 0 a 1: 0 es un círculo y, cuanto más se acerca a 1, más alargada es la elipse. Si los dos semiejes son iguales, el resultado es el de un círculo de ese radio. Sirve, por ejemplo, para calcular la superficie de una mesa o un parterre ovalado, o el borde que hace falta para rodearlo.</p>
""",
        "faq": [
            ("¿Cuál es la fórmula del área de una elipse?", "π multiplicado por los dos semiejes: A = π · a · b. Si tienes los ejes completos, divídelos antes entre 2."),
            ("¿Por qué el perímetro de la elipse es aproximado?", "Porque no existe una fórmula exacta con operaciones sencillas: el valor exacto es una integral elíptica. La aproximación de Ramanujan acierta en varias cifras decimales."),
            ("¿Un óvalo es una elipse?", "En el lenguaje común sí, aunque en geometría un óvalo dibujado con arcos de circunferencia no es exactamente una elipse. Para mesas y parterres la diferencia es pequeña."),
        ],
        "relacionadas": ["area-figuras", "perimetro-figuras", "arco-sector-circular", "circunferencia-tres-puntos"],
    },
    {
        "slug": "numero-aureo-proporcion",
        "titulo": "Calculadora del número áureo y la proporción áurea",
        "titulo_seo": "Proporción áurea: dividir una medida con el número áureo (1,618)",
        "categoria": "matematicas",
        "descripcion": "Divide una longitud en proporción áurea o calcula la medida que falta con el número áureo φ = 1,618 para diseños, rectángulos y composiciones.",
        "palabras": ["numero aureo", "proporcion aurea", "calcular proporcion aurea", "rectangulo aureo", "phi 1,618", "seccion aurea medidas"],
        "intro": "Elige qué medida tienes: la longitud total que quieres dividir, la parte mayor o la parte menor. Te damos las otras dos para que estén en proporción áurea.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué medida tienes?", "tipo": "opciones", "valor": "total", "opciones": [("total", "La longitud total (la quiero dividir)"), ("mayor", "La parte mayor (o el lado largo)"), ("menor", "La parte menor (o el lado corto)")]},
            {"id": "x", "etiqueta": "Medida", "valor": 100, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "Pon una medida mayor que cero.";
var phi = (1 + Math.sqrt(5)) / 2, M, m;
if (v.modo === "mayor") { M = v.x; m = M / phi; } else if (v.modo === "menor") { m = v.x; M = m * phi; } else { M = v.x / phi; m = v.x - M; }
return [["Parte mayor", M, "num"], ["Parte menor", m, "num"], ["Total (mayor + menor)", M + m, "num"], ["Lado largo de un rectángulo áureo con lado corto " + String(Math.round(m * 100) / 100).replace(".", ","), M, "num"], ["Número áureo φ", phi, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Dos medidas están en proporción áurea cuando el total es a la parte mayor lo que la parte mayor es a la menor. Esa razón es el número áureo:</p>
<code class="formula">φ = (1 + √5) ÷ 2 ≈ 1,6180339887<br>parte mayor = total ÷ φ · parte menor = total − parte mayor = parte mayor ÷ φ</code>
<h2>Ejemplo</h2>
<p>Para dividir 100 cm en proporción áurea, la parte mayor mide 100 ÷ 1,618 ≈ <strong>61,80 cm</strong> y la menor, 38,20 cm. Comprobación: 100 ÷ 61,80 ≈ 61,80 ÷ 38,20 ≈ 1,618.</p>
<h2>Cómo interpretarlo</h2>
<p>Un rectángulo áureo tiene sus lados en esta proporción: si el corto mide 38,2, el largo mide 61,8. Se usa en diseño gráfico, fotografía, arquitectura y maquetación porque resulta equilibrado a la vista, aunque no es una regla obligatoria. Los cocientes de dos números seguidos de la sucesión de Fibonacci (8/5, 13/8, 21/13…) se acercan cada vez más a φ.</p>
""",
        "faq": [
            ("¿Cuánto vale el número áureo?", "φ = (1 + √5) / 2 ≈ 1,6180339887. Es un número irracional: sus decimales no se acaban ni se repiten."),
            ("¿Qué relación tiene con Fibonacci?", "Si divides un número de la sucesión de Fibonacci entre el anterior (por ejemplo, 89 / 55), el resultado se acerca a 1,618, y se acerca más cuanto más avanzas."),
            ("¿Qué es un rectángulo áureo?", "Un rectángulo en el que el lado largo es 1,618 veces el corto. Si le quitas un cuadrado, el rectángulo que queda vuelve a ser áureo."),
        ],
        "relacionadas": ["sucesion-fibonacci", "escala-planos", "regla-de-tres", "poligono-regular-area"],
    },
    {
        "slug": "media-recortada",
        "titulo": "Calculadora de la media recortada (media truncada)",
        "titulo_seo": "Media recortada o truncada: la media sin los valores extremos",
        "categoria": "matematicas",
        "descripcion": "Calcula la media recortada de una lista de números quitando un porcentaje de valores por cada extremo, y compárala con la media y la mediana.",
        "palabras": ["media recortada", "media truncada", "media acotada excel", "trimmed mean", "media sin valores extremos", "media recortada al 10"],
        "intro": "Pega tus números separados por espacios, punto y coma o saltos de línea, y elige qué porcentaje de datos quitas por cada extremo (por arriba y por abajo).",
        "campos": [
            {"id": "datos", "etiqueta": "Lista de números", "tipo": "texto", "valor": "1 2 3 4 5 6 7 8 9 100", "ejemplo": "Por ejemplo: 12 15 14 90 13 16"},
            {"id": "p", "etiqueta": "Porcentaje que se quita por cada extremo", "valor": 10, "paso": "any", "min": 0, "max": 49.9, "unidad": "%", "ayuda": "Un 10 % quita el 10 % de los datos más bajos y el 10 % de los más altos."},
        ],
        "calculo": r"""
var trozos = String(v.datos || "").trim().split(/[\s;]+/), xs = [];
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
if (xs.length < 3) return "Escribe al menos 3 números.";
var p = v.p > 0 ? v.p : 0;
if (p >= 50) return "El porcentaje por cada extremo tiene que ser menor del 50 %.";
xs.sort(function (a, b) { return a - b; });
var N = xs.length, k = Math.floor(N * p / 100 + 1e-9);
if (N - 2 * k < 1) return "Con ese porcentaje no queda ningún dato.";
var s = 0, st = 0;
for (var i = 0; i < N; i++) { s += xs[i]; if (i >= k && i < N - k) st += xs[i]; }
var med = N % 2 ? xs[(N - 1) / 2] : (xs[N / 2 - 1] + xs[N / 2]) / 2;
return [["Media recortada", st / (N - 2 * k), "num"], ["Media normal", s / N, "num"], ["Mediana", med, "num"], ["Datos quitados por cada extremo", k, "int"], ["Datos usados", N - 2 * k, "int"], ["Datos en total", N, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se ordenan los datos de menor a mayor, se quitan los <em>k</em> más bajos y los <em>k</em> más altos, y se hace la media de los que quedan:</p>
<code class="formula">k = parte entera de (n × porcentaje por extremo)<br>media recortada = suma de los datos que quedan ÷ (n − 2k)</code>
<h2>Ejemplo</h2>
<p>Con los datos 1, 2, 3, 4, 5, 6, 7, 8, 9 y 100 y un recorte del 10 %, se quita 1 dato por cada lado (el 1 y el 100). La media de 2 a 9 es <strong>5,5</strong>, mientras que la media normal sale 14,5 por culpa del 100.</p>
<h2>Cómo interpretarlo</h2>
<p>La media recortada está entre la media y la mediana: aprovecha casi todos los datos pero no se deja arrastrar por los valores extremos o los errores de medida. Se usa en jurados deportivos (se quitan la nota más alta y la más baja), en estadísticas económicas y con datos que tienen valores atípicos. Con un 0 % es la media normal; cerca del 50 % se acerca a la mediana.</p>
""",
        "faq": [
            ("¿Cómo se hace en Excel?", "Con MEDIA.ACOTADA (TRIMMEAN en inglés). Ojo: Excel pide el porcentaje total que se quita, así que un 20 % en Excel equivale a un 10 % por cada extremo aquí."),
            ("¿Qué pasa si el porcentaje no da un número entero de datos?", "Se redondea hacia abajo. Con 15 datos y un 10 % por extremo, 1,5 se queda en 1 dato por cada lado."),
            ("¿Cuándo usar la media recortada en vez de la mediana?", "Cuando quieres reducir el efecto de los extremos sin desaprovechar tanta información como la mediana, que solo mira el valor central."),
        ],
        "relacionadas": ["media-mediana-moda", "media-ponderada", "desviacion-tipica", "percentiles-cuartiles"],
    },
    {
        "slug": "ecuacion-circunferencia",
        "titulo": "Ecuación de la circunferencia: centro y radio",
        "titulo_seo": "Centro y radio de una circunferencia a partir de su ecuación general, y al revés",
        "categoria": "matematicas",
        "descripcion": "Halla el centro y el radio de una circunferencia a partir de su ecuación general x² + y² + Dx + Ey + F = 0, o escribe la ecuación desde el centro y el radio.",
        "palabras": ["ecuacion de la circunferencia", "centro y radio circunferencia", "ecuacion general circunferencia", "ecuacion canonica circunferencia", "x2+y2+dx+ey+f=0", "hallar centro y radio"],
        "intro": "Elige qué tienes. Si es la ecuación general, escribe sus coeficientes (A es el número que multiplica a x² y a y², normalmente 1). Si tienes el centro y el radio, te damos las dos formas de la ecuación.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué tienes?", "tipo": "opciones", "valor": "gen", "opciones": [("gen", "La ecuación general Ax² + Ay² + Dx + Ey + F = 0"), ("cr", "El centro y el radio")]},
            {"id": "a", "etiqueta": "Coeficiente A (de x² y y²)", "valor": 1, "paso": "any", "segun": {"modo": {"gen": "Coeficiente A (de x² y y²)", "cr": None}}},
            {"id": "d", "etiqueta": "Coeficiente D (de x)", "valor": -4, "paso": "any", "segun": {"modo": {"gen": "Coeficiente D (de x)", "cr": None}}},
            {"id": "e", "etiqueta": "Coeficiente E (de y)", "valor": 6, "paso": "any", "segun": {"modo": {"gen": "Coeficiente E (de y)", "cr": None}}},
            {"id": "f", "etiqueta": "Término independiente F", "valor": -12, "paso": "any", "segun": {"modo": {"gen": "Término independiente F", "cr": None}}},
            {"id": "h", "etiqueta": "Coordenada x del centro", "valor": 2, "paso": "any", "segun": {"modo": {"gen": None, "cr": "Coordenada x del centro"}}},
            {"id": "k", "etiqueta": "Coordenada y del centro", "valor": -3, "paso": "any", "segun": {"modo": {"gen": None, "cr": "Coordenada y del centro"}}},
            {"id": "r", "etiqueta": "Radio", "valor": 5, "paso": "any", "min": 0, "segun": {"modo": {"gen": None, "cr": "Radio"}}},
        ],
        "calculo": r"""
function f(x) { var y = Math.round(x * 10000) / 10000; if (y === 0) y = 0; return String(y).replace(".", ",").replace("-", "−"); }
function t(c, s) { if (c === 0) return ""; return (c < 0 ? " − " : " + ") + (Math.abs(c) === 1 && s ? "" : f(Math.abs(c))) + s; }
function des(var_, c) { return c === 0 ? var_ + "²" : "(" + var_ + (c > 0 ? " − " + f(c) : " + " + f(-c)) + ")²"; }
var h, k, r2, D, E, F;
if (v.modo === "cr") {
  if (!(v.r > 0)) return "Pon un radio mayor que cero.";
  h = Number(v.h) || 0; k = Number(v.k) || 0; r2 = v.r * v.r; D = -2 * h; E = -2 * k; F = h * h + k * k - r2;
} else {
  var A = Number(v.a);
  if (!A) return "El coeficiente A no puede ser 0: entonces no es una circunferencia.";
  D = (Number(v.d) || 0) / A; E = (Number(v.e) || 0) / A; F = (Number(v.f) || 0) / A;
  h = -D / 2; k = -E / 2; r2 = h * h + k * k - F;
  if (r2 < -1e-12) return "No es una circunferencia real: el radio al cuadrado sale " + f(r2) + ", negativo.";
  if (r2 < 1e-12) return "Es un solo punto, el (" + f(h) + ", " + f(k) + "): el radio es 0.";
}
var r = Math.sqrt(r2);
return [["Centro", "(" + f(h) + ", " + f(k) + ")", "texto"], ["Radio", r, "num"], ["Ecuación reducida", des("x", h) + " + " + des("y", k) + " = " + f(r2), "texto"], ["Ecuación general", "x² + y²" + t(D, "x") + t(E, "y") + t(F, "") + " = 0", "texto"], ["Área del círculo", Math.PI * r2, "num"], ["Longitud de la circunferencia", 2 * Math.PI * r, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La ecuación reducida (o canónica) de una circunferencia de centro (h, k) y radio r es (x − h)² + (y − k)² = r². Si se desarrollan los cuadrados sale la ecuación general:</p>
<code class="formula">x² + y² + Dx + Ey + F = 0, con D = −2h, E = −2k, F = h² + k² − r²<br>centro = (−D/2, −E/2) · r = √((D/2)² + (E/2)² − F)</code>
<p>Si x² e y² llevan un coeficiente A distinto de 1, primero se divide toda la ecuación entre A.</p>
<h2>Ejemplo</h2>
<p>En x² + y² − 4x + 6y − 12 = 0, el centro es (4/2, −6/2) = <strong>(2, −3)</strong> y r² = 2² + 3² + 12 = 25, así que el radio es <strong>5</strong>. La ecuación reducida es (x − 2)² + (y + 3)² = 25.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el radio al cuadrado sale negativo, la ecuación no representa ninguna circunferencia real; si sale 0, es un solo punto. Para que una ecuación de segundo grado sea una circunferencia, x² e y² deben tener el mismo coeficiente y no puede haber término en xy.</p>
""",
        "faq": [
            ("¿Cómo saco el centro de la ecuación general?", "Divide entre el coeficiente de x² si no es 1 y cambia de signo la mitad de D y de E: el centro es (−D/2, −E/2)."),
            ("¿Cuándo una ecuación no es una circunferencia?", "Cuando x² e y² tienen coeficientes distintos (sería una elipse o una hipérbola), cuando hay un término en xy o cuando el radio al cuadrado sale negativo."),
            ("¿Qué es la ecuación canónica?", "Es la forma (x − h)² + (y − k)² = r², en la que se leen directamente el centro y el radio."),
        ],
        "relacionadas": ["circunferencia-tres-puntos", "distancia-entre-dos-puntos", "ecuacion-de-la-recta", "ecuacion-segundo-grado"],
    },
    {
        "slug": "volumen-tronco-cono",
        "titulo": "Calculadora del volumen y la superficie de un tronco de cono",
        "titulo_seo": "Volumen, generatriz y superficie de un tronco de cono (en litros)",
        "categoria": "matematicas",
        "descripcion": "Calcula el volumen en litros, la generatriz y la superficie lateral y total de un tronco de cono, como un cubo, una maceta o una tolva.",
        "palabras": ["volumen tronco de cono", "tronco de cono formula", "superficie tronco cono", "generatriz tronco de cono", "volumen cubo litros", "volumen tronco conico"],
        "intro": "Pon las medidas de la base grande, la base pequeña y la altura (en línea recta, no por el lado). Elige si las bases son radios o diámetros y la unidad, y te damos también el volumen en litros.",
        "campos": [
            {"id": "tipo", "etiqueta": "Medidas de las bases", "tipo": "opciones", "valor": "radio", "opciones": [("radio", "Radios"), ("diam", "Diámetros")]},
            {"id": "R", "etiqueta": "Radio de la base grande", "valor": 10, "paso": "any", "min": 0, "segun": {"tipo": {"radio": "Radio de la base grande", "diam": "Diámetro de la base grande"}}},
            {"id": "r", "etiqueta": "Radio de la base pequeña", "valor": 5, "paso": "any", "min": 0, "segun": {"tipo": {"radio": "Radio de la base pequeña", "diam": "Diámetro de la base pequeña"}}},
            {"id": "h", "etiqueta": "Altura", "valor": 12, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de las medidas", "tipo": "opciones", "valor": "cm", "opciones": [("cm", "Centímetros"), ("m", "Metros"), ("mm", "Milímetros")]},
        ],
        "calculo": r"""
if (!(v.R > 0) || !(v.r >= 0) || !(v.h > 0)) return "Pon las dos bases y la altura.";
var R = Math.max(v.R, v.r), r = Math.min(v.R, v.r);
if (v.tipo === "diam") { R /= 2; r /= 2; }
var V = Math.PI * v.h / 3 * (R * R + R * r + r * r), g = Math.sqrt(v.h * v.h + (R - r) * (R - r));
var lat = Math.PI * (R + r) * g, tot = lat + Math.PI * (R * R + r * r);
var litros = v.u === "m" ? V * 1000 : (v.u === "mm" ? V / 1e6 : V / 1000);
return [["Volumen en litros", litros, "num"], ["Volumen (unidades cúbicas)", V, "num"], ["Generatriz (largo del lado)", g, "num"], ["Superficie lateral", lat, "num"], ["Superficie total (con las dos bases)", tot, "num"], ["Superficie abierta por arriba (lateral + base pequeña)", lat + Math.PI * r * r, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un tronco de cono es un cono al que se le ha cortado la punta con un corte paralelo a la base. Con el radio grande R, el pequeño r y la altura h:</p>
<code class="formula">V = π · h ÷ 3 · (R² + R·r + r²)<br>generatriz g = √(h² + (R − r)²)<br>superficie lateral = π (R + r) g · total = lateral + πR² + πr²</code>
<p>Si mides en centímetros, el volumen sale en cm³: divide entre 1.000 para tenerlo en litros.</p>
<h2>Ejemplo</h2>
<p>Un cubo con radios de 10 y 5 cm y 12 cm de altura tiene un volumen de π × 12 ÷ 3 × (100 + 50 + 25) ≈ 2.199 cm³, unos <strong>2,2 litros</strong>. Su generatriz mide √(144 + 25) = 13 cm, y la superficie lateral, π × 15 × 13 ≈ 612,6 cm².</p>
<h2>Cómo interpretarlo</h2>
<p>La altura es la distancia en vertical entre las dos bases; si solo puedes medir el lado inclinado, esa medida es la generatriz, y la altura es √(g² − (R − r)²). La superficie «abierta por arriba» sirve para recipientes sin tapa, como un cubo o una maceta, cuando la boca es la base grande. Si r es 0, el resultado es el de un cono completo.</p>
""",
        "faq": [
            ("¿Cómo calculo los litros de un cubo o una maceta?", "Mide en centímetros el diámetro de arriba, el del fondo y la altura por dentro, elige diámetros y lee el resultado en litros."),
            ("¿Qué es la generatriz?", "La longitud del lado inclinado, desde el borde de una base hasta el borde de la otra."),
            ("¿Por qué no basta con la media de las bases?", "Usar el radio medio da un volumen algo menor que el real. La fórmula con R² + R·r + r² es la exacta."),
        ],
        "relacionadas": ["volumen-cono-esfera", "volumen", "tierra-macetas-litros", "capacidad-deposito-litros"],
    },
    {
        "slug": "angulos-poligono",
        "titulo": "Calculadora de los ángulos y las diagonales de un polígono",
        "titulo_seo": "Suma de los ángulos interiores, ángulo interior y exterior y diagonales de un polígono",
        "categoria": "matematicas",
        "descripcion": "Calcula la suma de los ángulos interiores de un polígono, el ángulo interior, exterior y central de uno regular y su número de diagonales.",
        "palabras": ["suma angulos interiores poligono", "angulo interior poligono regular", "angulo exterior poligono", "numero de diagonales poligono", "angulos de un hexagono", "cuantos lados tiene un poligono"],
        "intro": "Pon el número de lados del polígono. Si lo que sabes es el ángulo interior de un polígono regular, elige la otra opción y te decimos cuántos lados tiene.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué sabes?", "tipo": "opciones", "valor": "n", "opciones": [("n", "El número de lados"), ("ang", "El ángulo interior de un polígono regular")]},
            {"id": "n", "etiqueta": "Número de lados", "valor": 6, "paso": 1, "min": 3, "segun": {"modo": {"n": "Número de lados", "ang": None}}},
            {"id": "a", "etiqueta": "Ángulo interior", "valor": 140, "paso": "any", "min": 0, "max": 179.99, "unidad": "°", "segun": {"modo": {"n": None, "ang": "Ángulo interior"}}},
        ],
        "calculo": r"""
var n;
if (v.modo === "ang") {
  if (!(v.a >= 60 && v.a < 180)) return "El ángulo interior de un polígono regular está entre 60° (triángulo) y 180°.";
  n = 360 / (180 - v.a);
  if (Math.abs(n - Math.round(n)) > 1e-6) return "No hay ningún polígono regular con ese ángulo interior: saldrían " + String(Math.round(n * 100) / 100).replace(".", ",") + " lados.";
  n = Math.round(n);
} else {
  n = Math.round(v.n);
  if (!(n >= 3)) return "Un polígono tiene al menos 3 lados.";
}
var nom = {3: "triángulo", 4: "cuadrilátero", 5: "pentágono", 6: "hexágono", 7: "heptágono", 8: "octógono", 9: "eneágono", 10: "decágono", 11: "endecágono", 12: "dodecágono", 15: "pentadecágono", 20: "icoságono"}[n];
var r = [["Suma de los ángulos interiores (°)", (n - 2) * 180, "num"], ["Ángulo interior si es regular (°)", (n - 2) * 180 / n, "num"], ["Ángulo exterior si es regular (°)", 360 / n, "num"], ["Ángulo central si es regular (°)", 360 / n, "num"], ["Número de diagonales", n * (n - 3) / 2, "int"], ["Número de lados", n, "int"]];
if (nom) r.push(["Nombre", nom, "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Desde un vértice se puede dividir cualquier polígono de <em>n</em> lados en n − 2 triángulos, y cada uno suma 180°. Si el polígono es regular, todos sus ángulos son iguales:</p>
<code class="formula">suma de ángulos interiores = (n − 2) × 180°<br>ángulo interior = (n − 2) × 180° ÷ n · ángulo exterior = ángulo central = 360° ÷ n<br>diagonales = n (n − 3) ÷ 2</code>
<p>Al revés, si conoces el ángulo interior α de un polígono regular: n = 360 ÷ (180 − α).</p>
<h2>Ejemplo</h2>
<p>Un hexágono tiene 6 lados: sus ángulos interiores suman 4 × 180 = <strong>720°</strong>, así que en uno regular cada uno mide 120°. El exterior mide 60° y tiene 6 × 3 ÷ 2 = 9 diagonales. Un polígono regular con ángulos de 140° tiene 360 ÷ 40 = 9 lados: es un eneágono.</p>
<h2>Cómo interpretarlo</h2>
<p>La suma de los ángulos interiores vale para cualquier polígono convexo de n lados, sea regular o no. Los ángulos exteriores de cualquier polígono convexo suman siempre 360°. Los valores «si es regular» solo sirven cuando todos los lados y ángulos son iguales.</p>
""",
        "faq": [
            ("¿Cuánto suman los ángulos de un pentágono?", "(5 − 2) × 180 = 540°. En un pentágono regular cada ángulo mide 108°."),
            ("¿Cuántas diagonales tiene un octógono?", "8 × 5 ÷ 2 = 20 diagonales."),
            ("¿Qué diferencia hay entre el ángulo exterior y el central?", "El exterior es el que forma un lado con la prolongación del lado de al lado; el central, el que forman dos radios a vértices seguidos. En un polígono regular los dos miden 360° ÷ n."),
        ],
        "relacionadas": ["poligono-regular-area", "perimetro-figuras", "resolver-triangulo", "seno-coseno-tangente"],
    },
    {
        "slug": "area-corona-circular",
        "titulo": "Calculadora del área de una corona circular",
        "titulo_seo": "Área y perímetro de una corona circular o un anillo",
        "categoria": "matematicas",
        "descripcion": "Calcula el área de una corona circular (un anillo entre dos círculos con el mismo centro), su ancho y sus perímetros a partir de los radios o diámetros.",
        "palabras": ["area corona circular", "corona circular formula", "area de un anillo", "superficie arandela", "area entre dos circulos", "perimetro corona circular"],
        "intro": "Pon el radio (o el diámetro) del círculo grande y el del pequeño. La corona es la parte que queda entre los dos, como una arandela, un aro o el borde de una pista.",
        "campos": [
            {"id": "tipo", "etiqueta": "Medidas", "tipo": "opciones", "valor": "radio", "opciones": [("radio", "Radios"), ("diam", "Diámetros")]},
            {"id": "R", "etiqueta": "Radio exterior", "valor": 10, "paso": "any", "min": 0, "segun": {"tipo": {"radio": "Radio exterior", "diam": "Diámetro exterior"}}},
            {"id": "r", "etiqueta": "Radio interior", "valor": 6, "paso": "any", "min": 0, "segun": {"tipo": {"radio": "Radio interior", "diam": "Diámetro interior"}}},
        ],
        "calculo": r"""
if (!(v.R > 0) || !(v.r >= 0)) return "Pon las dos medidas.";
var R = Math.max(v.R, v.r), r = Math.min(v.R, v.r);
if (v.tipo === "diam") { R /= 2; r /= 2; }
if (R === r) return "Si los dos radios son iguales, la corona no tiene superficie.";
var A = Math.PI * (R * R - r * r);
return [["Área de la corona", A, "num"], ["Ancho de la corona (R − r)", R - r, "num"], ["Perímetro exterior", 2 * Math.PI * R, "num"], ["Perímetro interior", 2 * Math.PI * r, "num"], ["Área del círculo grande", Math.PI * R * R, "num"], ["Parte del círculo grande que ocupa la corona", A / (Math.PI * R * R) * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una corona circular es la superficie entre dos circunferencias con el mismo centro. Su área es la del círculo grande menos la del pequeño:</p>
<code class="formula">A = π · R² − π · r² = π · (R² − r²)<br>ancho = R − r</code>
<p>Si tienes diámetros, divídelos entre 2 antes de usar la fórmula; la calculadora lo hace sola.</p>
<h2>Ejemplo</h2>
<p>Con un radio exterior de 10 cm y uno interior de 6 cm: A = π × (100 − 36) = π × 64 ≈ <strong>201,06 cm²</strong>. La corona mide 4 cm de ancho y ocupa el 64 % del círculo grande.</p>
<h2>Cómo interpretarlo</h2>
<p>El área sale en la unidad de las medidas al cuadrado: si mides en centímetros, en cm². Sirve para calcular el material de una arandela, la superficie de un camino alrededor de una fuente redonda o la sección de un tubo (radio exterior e interior de la pared).</p>
""",
        "faq": [
            ("¿Cómo calculo la sección de un tubo?", "Es una corona circular: usa el diámetro exterior y el interior del tubo. El resultado es la superficie de la pared, la que sirve para saber su peso por metro."),
            ("¿Puedo usar el ancho en vez del radio interior?", "Sí: el radio interior es el exterior menos el ancho. Con un aro de 10 cm de radio y 3 cm de ancho, el radio interior es 7 cm."),
            ("¿El área depende solo del ancho?", "No. Dos coronas del mismo ancho tienen más área cuanto más grandes son, porque A = π · (R + r) · (R − r)."),
        ],
        "relacionadas": ["area-figuras", "arco-sector-circular", "perimetro-figuras", "area-perimetro-elipse"],
    },
    {
        "slug": "casquete-esferico",
        "titulo": "Calculadora del volumen y la superficie de un casquete esférico",
        "titulo_seo": "Volumen, superficie y radio de la base de un casquete esférico",
        "categoria": "matematicas",
        "descripcion": "Calcula el volumen, la superficie curva y total y el radio de la base de un casquete esférico a partir del radio de la esfera o de la base y su altura.",
        "palabras": ["casquete esferico", "volumen casquete esferico", "area casquete esferico", "segmento esferico una base", "volumen cupula", "radio esfera desde casquete"],
        "intro": "Un casquete esférico es el trozo de esfera que queda al cortarla con un plano, como una cúpula o una lente. Pon su altura y el radio de la esfera o, si no lo sabes, el radio del círculo de la base.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué medidas tienes?", "tipo": "opciones", "valor": "R", "opciones": [("R", "Radio de la esfera y altura"), ("a", "Radio de la base y altura")]},
            {"id": "R", "etiqueta": "Radio de la esfera", "valor": 10, "paso": "any", "min": 0, "segun": {"modo": {"R": "Radio de la esfera", "a": None}}},
            {"id": "a", "etiqueta": "Radio de la base del casquete", "valor": 8, "paso": "any", "min": 0, "segun": {"modo": {"R": None, "a": "Radio de la base del casquete"}}},
            {"id": "h", "etiqueta": "Altura del casquete", "valor": 4, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var h = v.h, R, a;
if (!(h > 0)) return "Pon la altura del casquete.";
if (v.modo === "a") {
  if (!(v.a > 0)) return "Pon el radio de la base.";
  a = v.a; R = (a * a + h * h) / (2 * h);
} else {
  if (!(v.R > 0)) return "Pon el radio de la esfera.";
  R = v.R;
  if (h > 2 * R) return "La altura del casquete no puede ser mayor que el diámetro de la esfera (" + String(2 * R).replace(".", ",") + ").";
  a = Math.sqrt(h * (2 * R - h));
}
var V = Math.PI * h * h * (3 * R - h) / 3, Sc = 2 * Math.PI * R * h, Sb = Math.PI * a * a;
return [["Volumen", V, "num"], ["Superficie curva", Sc, "num"], ["Superficie total (con la base)", Sc + Sb, "num"], ["Radio de la base", a, "num"], ["Radio de la esfera", R, "num"], ["Parte del volumen de la esfera", V / (4 / 3 * Math.PI * R * R * R) * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con el radio de la esfera R y la altura del casquete h (la distancia desde la base hasta el punto más alto):</p>
<code class="formula">V = π · h² · (3R − h) ÷ 3<br>superficie curva = 2π · R · h<br>radio de la base a = √(h · (2R − h))</code>
<p>Si conoces el radio de la base a en lugar del de la esfera, se despeja R = (a² + h²) ÷ (2h), y el volumen también es V = π · h · (3a² + h²) ÷ 6.</p>
<h2>Ejemplo</h2>
<p>En una esfera de radio 10, un casquete de 4 de altura tiene una base de radio √(4 × 16) = 8, un volumen de π × 16 × 26 ÷ 3 ≈ <strong>435,63</strong> y una superficie curva de 2π × 10 × 4 ≈ 251,33.</p>
<h2>Cómo interpretarlo</h2>
<p>Las superficies salen en la unidad al cuadrado y el volumen, al cubo: con centímetros, cm² y cm³ (divide entre 1.000 para litros). Si la altura es igual al radio, el casquete es media esfera; si es el doble del radio, la esfera entera.</p>
""",
        "faq": [
            ("¿Cómo saco el radio de una esfera de la que solo tengo un trozo?", "Mide el radio del círculo del corte (a) y la altura del trozo (h), y usa R = (a² + h²) ÷ (2h). Elige la opción «Radio de la base y altura»."),
            ("¿Qué diferencia hay con un segmento esférico?", "El casquete tiene una sola base plana. Un segmento esférico de dos bases es la parte entre dos cortes paralelos."),
            ("¿La superficie curva depende de dónde se corte?", "Solo de la altura: dos casquetes de la misma esfera y la misma altura tienen la misma superficie curva, se corten donde se corten."),
        ],
        "relacionadas": ["volumen-cono-esfera", "volumen", "area-corona-circular", "volumen-tronco-cono"],
    },
    {
        "slug": "recta-paralela-perpendicular",
        "titulo": "Calculadora de la recta paralela y perpendicular por un punto",
        "titulo_seo": "Recta paralela y perpendicular a otra que pasa por un punto",
        "categoria": "matematicas",
        "descripcion": "Calcula la ecuación de la recta paralela y de la perpendicular a una recta dada que pasan por un punto, en forma general y explícita.",
        "palabras": ["recta paralela por un punto", "recta perpendicular por un punto", "ecuacion recta paralela", "ecuacion recta perpendicular", "pendiente perpendicular", "rectas paralelas y perpendiculares"],
        "intro": "Escribe la recta en forma general Ax + By + C = 0 (por ejemplo, y = 2x + 3 es 2x − y + 3 = 0) y las coordenadas del punto por el que tiene que pasar la nueva recta.",
        "campos": [
            {"id": "A", "etiqueta": "Coeficiente de x (A)", "valor": 2, "paso": "any"},
            {"id": "B", "etiqueta": "Coeficiente de y (B)", "valor": -1, "paso": "any"},
            {"id": "C", "etiqueta": "Término independiente (C)", "valor": 3, "paso": "any"},
            {"id": "x0", "etiqueta": "Coordenada x del punto", "valor": 1, "paso": "any"},
            {"id": "y0", "etiqueta": "Coordenada y del punto", "valor": 4, "paso": "any"},
        ],
        "calculo": r"""
var A = +v.A || 0, B = +v.B || 0, C = +v.C || 0, x0 = +v.x0 || 0, y0 = +v.y0 || 0;
if (A === 0 && B === 0) return "A y B no pueden ser 0 a la vez: no sería una recta.";
var f = function (x) { return (Math.round(x * 1e4) / 1e4).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var gen = function (a, b, c) {
  if (a < 0 || (a === 0 && b < 0)) { a = -a; b = -b; c = -c; }
  var s = "", t = function (k, l) { if (Math.abs(k) < 1e-12) return; var abs = Math.abs(k); s += (s ? (k < 0 ? " − " : " + ") : (k < 0 ? "−" : "")) + (l && Math.abs(abs - 1) < 1e-12 ? "" : f(abs)) + l; };
  t(a, "x"); t(b, "y"); t(c, ""); return s + " = 0";
};
var exp = function (a, b, c) {
  if (Math.abs(b) < 1e-12) return "x = " + f(-c / a) + " (recta vertical)";
  var m = -a / b, n = -c / b, s = "y = ";
  if (Math.abs(m) > 1e-12) s += (Math.abs(m - 1) < 1e-12 ? "" : Math.abs(m + 1) < 1e-12 ? "−" : f(m).replace("-", "−")) + "x";
  if (Math.abs(n) > 1e-12 || Math.abs(m) <= 1e-12) s += (Math.abs(m) > 1e-12 ? (n < 0 ? " − " : " + ") + f(Math.abs(n)) : f(n).replace("-", "−"));
  return s;
};
var Cp = -(A * x0 + B * y0), Cq = -(B * x0 - A * y0);
var pend = function (a, b) { return Math.abs(b) < 1e-12 ? "No tiene (vertical)" : f(-a / b).replace("-", "−"); };
var r = [["Recta paralela", gen(A, B, Cp), "texto"], ["Paralela en forma explícita", exp(A, B, Cp), "texto"], ["Recta perpendicular", gen(B, -A, Cq), "texto"], ["Perpendicular en forma explícita", exp(B, -A, Cq), "texto"], ["Pendiente de la recta dada y de la paralela", pend(A, B), "texto"], ["Pendiente de la perpendicular", pend(B, -A), "texto"]];
if (Math.abs(A * x0 + B * y0 + C) < 1e-9) r.push(["Aviso", "El punto está sobre la recta dada: la paralela es la misma recta.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Dos rectas paralelas tienen los mismos coeficientes A y B; solo cambia C. Para una perpendicular se intercambian A y B y se cambia el signo de uno. Después se busca la C que hace que la recta pase por el punto (x₀, y₀):</p>
<code class="formula">paralela: A·x + B·y − (A·x₀ + B·y₀) = 0<br>perpendicular: B·x − A·y − (B·x₀ − A·y₀) = 0</code>
<p>En forma explícita (y = mx + n), la paralela tiene la misma pendiente m y la perpendicular tiene la pendiente −1/m.</p>
<h2>Ejemplo</h2>
<p>La recta y = 2x + 3 es 2x − y + 3 = 0. La paralela por (1, 4) es 2x − y + 2 = 0, es decir, <strong>y = 2x + 2</strong>. La perpendicular es x + 2y − 9 = 0, o <strong>y = −0,5x + 4,5</strong>. Las dos pasan por (1, 4): 2 × 1 + 2 = 4 y −0,5 + 4,5 = 4.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la recta es vertical (B = 0), la paralela también lo es (x = x₀) y la perpendicular es horizontal (y = y₀). El producto de las pendientes de dos rectas perpendiculares es siempre −1.</p>
""",
        "faq": [
            ("¿Cómo paso y = mx + n a la forma general?", "Pasa todo a un lado: mx − y + n = 0. Así A = m, B = −1 y C = n."),
            ("¿Cuál es la pendiente de una recta perpendicular?", "La inversa cambiada de signo: si la recta tiene pendiente 3, la perpendicular tiene −1/3."),
            ("¿Y si el punto está en la recta?", "La paralela por ese punto es la propia recta, y la perpendicular la corta justo en él."),
        ],
        "relacionadas": ["ecuacion-de-la-recta", "distancia-punto-recta", "interseccion-dos-rectas", "pendiente-porcentaje-grados"],
    },
    {
        "slug": "area-superficie-prisma-piramide",
        "titulo": "Calculadora del área y el volumen de un prisma o una pirámide",
        "titulo_seo": "Área lateral, área total y volumen de un prisma o una pirámide regular",
        "categoria": "matematicas",
        "descripcion": "Calcula el área de la base, el área lateral, el área total y el volumen de un prisma o una pirámide regular de cualquier número de lados.",
        "palabras": ["area lateral prisma", "area total piramide", "area prisma hexagonal", "area piramide cuadrangular", "apotema piramide", "volumen prisma piramide"],
        "intro": "Elige prisma o pirámide, pon cuántos lados tiene la base (3 triangular, 4 cuadrada, 6 hexagonal…), la longitud de un lado de la base y la altura del cuerpo.",
        "campos": [
            {"id": "cuerpo", "etiqueta": "Cuerpo", "tipo": "opciones", "valor": "piramide", "opciones": [("piramide", "Pirámide regular"), ("prisma", "Prisma regular")]},
            {"id": "n", "etiqueta": "Número de lados de la base", "valor": 4, "paso": 1, "min": 3},
            {"id": "l", "etiqueta": "Lado de la base", "valor": 6, "paso": "any", "min": 0},
            {"id": "h", "etiqueta": "Altura", "valor": 4, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var n = Math.round(v.n), l = v.l, h = v.h;
if (!(n >= 3)) return "La base tiene que tener al menos 3 lados.";
if (!(l > 0) || !(h > 0)) return "Pon el lado de la base y la altura.";
var ab = l / (2 * Math.tan(Math.PI / n)), P = n * l, Ab = P * ab / 2;
if (v.cuerpo === "prisma") {
  var lat = P * h;
  return [["Área total", lat + 2 * Ab, "num"], ["Área lateral", lat, "num"], ["Área de una base", Ab, "num"], ["Volumen", Ab * h, "num"], ["Perímetro de la base", P, "num"], ["Apotema de la base", ab, "num"]];
}
var ap = Math.sqrt(h * h + ab * ab), latp = P * ap / 2, arista = Math.sqrt(ap * ap + l * l / 4);
return [["Área total", latp + Ab, "num"], ["Área lateral", latp, "num"], ["Área de la base", Ab, "num"], ["Volumen", Ab * h / 3, "num"], ["Apotema de la pirámide (altura de cada cara)", ap, "num"], ["Arista lateral", arista, "num"], ["Apotema de la base", ab, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La base es un polígono regular de n lados de longitud l. Su apotema (la distancia del centro al medio de un lado) y su área son:</p>
<code class="formula">apotema de la base a<sub>b</sub> = l ÷ (2 · tan(180° ÷ n)) · área de la base = perímetro × a<sub>b</sub> ÷ 2</code>
<p><strong>Prisma:</strong> área lateral = perímetro × altura; área total = lateral + 2 bases; volumen = base × altura.</p>
<p><strong>Pirámide:</strong> la apotema de la pirámide (la altura de cada cara triangular) es a<sub>p</sub> = √(h² + a<sub>b</sub>²); área lateral = perímetro × a<sub>p</sub> ÷ 2; área total = lateral + base; volumen = base × altura ÷ 3.</p>
<h2>Ejemplo</h2>
<p>Una pirámide de base cuadrada de 6 cm de lado y 4 cm de altura: la apotema de la base es 3, la de la pirámide √(16 + 9) = 5, el área lateral 24 × 5 ÷ 2 = 60 cm², la total 60 + 36 = <strong>96 cm²</strong> y el volumen 36 × 4 ÷ 3 = 48 cm³.</p>
<h2>Cómo interpretarlo</h2>
<p>La altura es la del cuerpo, en vertical desde la base hasta la cúspide (o hasta la otra base). No la confundas con la apotema de la pirámide, que se mide sobre una cara inclinada. Las áreas salen en unidades al cuadrado y el volumen, al cubo.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre altura y apotema en una pirámide?", "La altura va del vértice al centro de la base, en vertical. La apotema va del vértice al punto medio de un lado de la base, por la cara: siempre es mayor."),
            ("¿Sirve para un cubo?", "Sí: un cubo es un prisma de base cuadrada (4 lados) con la altura igual al lado."),
            ("¿Y si la base no es regular?", "Esta calculadora es para bases regulares. Con otra base, el área lateral del prisma sigue siendo perímetro × altura y el volumen, área de la base × altura."),
        ],
        "relacionadas": ["volumen", "poligono-regular-area", "angulos-poligono", "volumen-cono-esfera"],
    },
    {
        "slug": "teorema-de-tales",
        "titulo": "Calculadora del teorema de Tales",
        "titulo_seo": "Teorema de Tales: segmento que falta y razón de proporcionalidad",
        "categoria": "matematicas",
        "descripcion": "Calcula el segmento que falta con el teorema de Tales: segmentos proporcionales entre rectas paralelas, triángulos semejantes o alturas por la sombra.",
        "palabras": ["teorema de tales", "teorema de tales calculadora", "segmentos proporcionales", "calcular altura con sombra", "triangulos en posicion de tales", "razon de proporcionalidad"],
        "intro": "Si varias rectas paralelas cortan a dos rectas, los segmentos de una son proporcionales a los de la otra. Pon dos segmentos de la primera recta y el que corresponde al primero en la segunda, y te damos el que falta.",
        "campos": [
            {"id": "a", "etiqueta": "Segmento a (primera recta)", "valor": 3, "paso": "any", "min": 0},
            {"id": "b", "etiqueta": "Segmento b (primera recta)", "valor": 5, "paso": "any", "min": 0},
            {"id": "c", "etiqueta": "Segmento a' (segunda recta, el que corresponde a a)", "valor": 4.5, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.a > 0) || !(v.b > 0) || !(v.c > 0)) return "Pon los tres segmentos, mayores que 0.";
var d = v.b * v.c / v.a;
return [["Segmento b' (el que falta)", d, "num"], ["Razón de proporcionalidad (a' ÷ a)", v.c / v.a, "num"], ["Suma en la primera recta (a + b)", v.a + v.b, "num"], ["Suma en la segunda recta (a' + b')", v.c + d, "num"], ["Proporción", "a ÷ b = a' ÷ b'", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El teorema de Tales dice que, si dos rectas son cortadas por varias paralelas, los segmentos que quedan en una son proporcionales a los de la otra:</p>
<code class="formula">a ÷ b = a' ÷ b' &nbsp;→&nbsp; b' = b × a' ÷ a</code>
<p>Lo mismo pasa en dos triángulos en posición de Tales (uno dentro de otro, con un lado paralelo): sus lados son proporcionales.</p>
<h2>Ejemplo</h2>
<p>Si en la primera recta los segmentos miden 3 y 5 cm y en la segunda el primero mide 4,5 cm, el que falta mide 5 × 4,5 ÷ 3 = <strong>7,5 cm</strong>. La razón es 1,5: la segunda recta está «ampliada» un 50 %.</p>
<p><strong>Altura por la sombra:</strong> un palo de 1 m da una sombra de 0,8 m y un árbol da una de 6 m a la misma hora. Pon a = 0,8 (sombra del palo), b = 6 (sombra del árbol) y a' = 1 (altura del palo): el árbol mide 6 × 1 ÷ 0,8 = 7,5 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Todas las medidas tienen que ir en la misma unidad. Lo importante es emparejar bien: a y a' son segmentos correspondientes (entre las mismas dos paralelas), igual que b y b'.</p>
""",
        "faq": [
            ("¿Cómo calculo la altura de un edificio con su sombra?", "Mide a la vez la sombra de un objeto de altura conocida y la del edificio. La altura del edificio es la sombra del edificio × altura del objeto ÷ sombra del objeto."),
            ("¿Qué son triángulos en posición de Tales?", "Dos triángulos que comparten un ángulo y tienen los lados opuestos paralelos. Son semejantes, así que sus lados son proporcionales."),
            ("¿Es lo mismo que una regla de tres?", "En la práctica sí: la proporción a ÷ b = a' ÷ b' se resuelve con una regla de tres directa."),
        ],
        "relacionadas": ["regla-de-tres", "resolver-triangulo", "escala-planos", "numero-aureo-proporcion"],
    },
    {
        "slug": "media-cuadratica-rms",
        "titulo": "Calculadora de la media cuadrática (valor eficaz o RMS)",
        "titulo_seo": "Media cuadrática o valor eficaz (RMS) de una lista de números",
        "categoria": "matematicas",
        "descripcion": "Calcula la media cuadrática o valor eficaz (RMS) de una lista de números y compárala con la media aritmética. También el valor eficaz de una onda senoidal.",
        "palabras": ["media cuadratica", "valor eficaz rms", "root mean square", "calcular rms", "valor eficaz onda senoidal", "media cuadratica formula"],
        "intro": "Pega tus números separados por espacios, punto y coma o saltos de línea. Si lo que quieres es el valor eficaz de una corriente o tensión senoidal, elige esa opción y pon su valor de pico.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "lista", "opciones": [("lista", "La media cuadrática de una lista"), ("seno", "El valor eficaz de una onda senoidal")]},
            {"id": "datos", "etiqueta": "Lista de números", "tipo": "texto", "valor": "1 2 3 4 5", "ejemplo": "Por ejemplo: 3 -4 5 -2", "segun": {"modo": {"lista": "Lista de números", "seno": None}}},
            {"id": "pico", "etiqueta": "Valor de pico (amplitud)", "valor": 325, "paso": "any", "min": 0, "segun": {"modo": {"lista": None, "seno": "Valor de pico (amplitud)"}}},
        ],
        "calculo": r"""
if (v.modo === "seno") {
  if (!(v.pico > 0)) return "Pon el valor de pico.";
  return [["Valor eficaz (RMS)", v.pico / Math.SQRT2, "num"], ["Valor de pico a pico", 2 * v.pico, "num"], ["Valor medio de media onda", 2 * v.pico / Math.PI, "num"], ["Factor de cresta (pico ÷ RMS)", Math.SQRT2, "num"]];
}
var trozos = String(v.datos || "").trim().split(/[\s;]+/), xs = [];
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
if (xs.length < 1) return "Escribe al menos un número.";
var s = 0, s2 = 0, sa = 0;
for (var k = 0; k < xs.length; k++) { s += xs[k]; s2 += xs[k] * xs[k]; sa += Math.abs(xs[k]); }
var N = xs.length, rms = Math.sqrt(s2 / N), m = s / N;
return [["Media cuadrática (RMS)", rms, "num"], ["Media aritmética", m, "num"], ["Media de los valores absolutos", sa / N, "num"], ["Suma de los cuadrados", s2, "num"], ["Desviación típica de la población", Math.sqrt(Math.max(0, s2 / N - m * m)), "num"], ["Cantidad de números", N, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La media cuadrática (en inglés, <em>root mean square</em> o RMS) es la raíz cuadrada de la media de los cuadrados:</p>
<code class="formula">RMS = √((x₁² + x₂² + … + xₙ²) ÷ n)</code>
<p>Para una onda senoidal de amplitud (valor de pico) V<sub>p</sub>, el valor eficaz es V<sub>p</sub> ÷ √2 ≈ 0,707 × V<sub>p</sub>.</p>
<h2>Ejemplo</h2>
<p>Con 1, 2, 3, 4 y 5, la suma de los cuadrados es 1 + 4 + 9 + 16 + 25 = 55; dividida entre 5 da 11, y su raíz es <strong>3,32</strong>. La media aritmética es 3. La tensión de un enchufe de 230 V eficaces tiene un pico de unos 325 V: 325 ÷ √2 ≈ 229,8 V.</p>
<h2>Cómo interpretarlo</h2>
<p>La media cuadrática siempre es igual o mayor que la media aritmética, y da más peso a los valores grandes. Como eleva al cuadrado, los negativos cuentan como positivos: la RMS de 3 y −3 es 3, aunque su media sea 0. En electricidad, el valor eficaz es el que produce el mismo calor que una corriente continua de ese valor.</p>
""",
        "faq": [
            ("¿Para qué sirve la media cuadrática?", "Para medir el «tamaño» típico de valores que pueden ser positivos y negativos, como una señal, una vibración o los errores de una predicción (error cuadrático medio)."),
            ("¿Por qué los 230 V del enchufe son un valor eficaz?", "Porque la tensión alterna sube y baja de +325 a −325 V. 230 V es su valor RMS, el que produce la misma potencia que 230 V de continua."),
            ("¿Qué relación tiene con la desviación típica?", "RMS² = media² + desviación típica² (de la población). Si la media es 0, la RMS y la desviación típica coinciden."),
        ],
        "relacionadas": ["media-geometrica", "media-armonica", "desviacion-tipica", "media-mediana-moda"],
    },
    {
        "slug": "angulo-entre-dos-rectas",
        "titulo": "Calculadora del ángulo entre dos rectas",
        "titulo_seo": "Ángulo que forman dos rectas a partir de sus pendientes o ecuaciones",
        "categoria": "matematicas",
        "descripcion": "Calcula el ángulo que forman dos rectas en grados y radianes a partir de sus pendientes o de sus ecuaciones generales, y si son paralelas o perpendiculares.",
        "palabras": ["angulo entre dos rectas", "angulo que forman dos rectas", "angulo entre rectas pendientes", "formula angulo dos rectas", "rectas perpendiculares pendiente", "angulo entre rectas ecuacion general"],
        "intro": "Elige si conoces las pendientes de las dos rectas (y = mx + n) o sus ecuaciones generales (Ax + By + C = 0), y pon los números. Te damos el ángulo agudo que forman y su suplementario.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué conoces?", "tipo": "opciones", "valor": "m", "opciones": [("m", "Las pendientes"), ("g", "Las ecuaciones generales")]},
            {"id": "m1", "etiqueta": "Pendiente de la primera recta", "valor": 2, "paso": "any", "segun": {"modo": {"m": "Pendiente de la primera recta", "g": None}}},
            {"id": "m2", "etiqueta": "Pendiente de la segunda recta", "valor": 0.5, "paso": "any", "segun": {"modo": {"m": "Pendiente de la segunda recta", "g": None}}},
            {"id": "A1", "etiqueta": "A de la primera recta", "valor": 2, "paso": "any", "segun": {"modo": {"m": None, "g": "A de la primera recta"}}},
            {"id": "B1", "etiqueta": "B de la primera recta", "valor": -1, "paso": "any", "segun": {"modo": {"m": None, "g": "B de la primera recta"}}},
            {"id": "A2", "etiqueta": "A de la segunda recta", "valor": 1, "paso": "any", "segun": {"modo": {"m": None, "g": "A de la segunda recta"}}},
            {"id": "B2", "etiqueta": "B de la segunda recta", "valor": -2, "paso": "any", "segun": {"modo": {"m": None, "g": "B de la segunda recta"}}},
        ],
        "calculo": r"""
var a1, b1, a2, b2;
if (v.modo === "g") { a1 = +v.A1 || 0; b1 = +v.B1 || 0; a2 = +v.A2 || 0; b2 = +v.B2 || 0; }
else { a1 = +v.m1 || 0; b1 = -1; a2 = +v.m2 || 0; b2 = -1; }
var n1 = Math.sqrt(a1 * a1 + b1 * b1), n2 = Math.sqrt(a2 * a2 + b2 * b2);
if (n1 === 0 || n2 === 0) return "En cada recta, A y B no pueden ser 0 a la vez.";
var c = Math.min(1, Math.abs(a1 * a2 + b1 * b2) / (n1 * n2)), th = Math.acos(c) * 180 / Math.PI;
if (th < 1e-9) th = 0;
var tipo = th < 1e-7 ? "Paralelas (o la misma recta)" : Math.abs(th - 90) < 1e-7 ? "Perpendiculares" : "Secantes (se cortan)";
return [["Ángulo agudo entre las rectas", th, "num"], ["Ángulo suplementario (obtuso)", 180 - th, "num"], ["Ángulo en radianes", th * Math.PI / 180, "num"], ["Posición", tipo, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con las pendientes m₁ y m₂ de las dos rectas, la tangente del ángulo agudo que forman es:</p>
<code class="formula">tan θ = | (m₂ − m₁) ÷ (1 + m₁ · m₂) |</code>
<p>Con las ecuaciones generales A₁x + B₁y + C₁ = 0 y A₂x + B₂y + C₂ = 0 se usa el coseno, que también sirve para rectas verticales:</p>
<code class="formula">cos θ = | A₁·A₂ + B₁·B₂ | ÷ ( √(A₁² + B₁²) · √(A₂² + B₂²) )</code>
<h2>Ejemplo</h2>
<p>Las rectas y = 2x + 1 e y = 0,5x − 3 tienen pendientes 2 y 0,5: tan θ = |−1,5 ÷ 2| = 0,75, así que forman un ángulo de <strong>36,87°</strong> (y su suplementario, 143,13°).</p>
<h2>Cómo interpretarlo</h2>
<p>Dos rectas que se cortan forman dos ángulos que suman 180°; por convenio se da el agudo. Si las pendientes son iguales, las rectas son paralelas (0°). Si su producto es −1 (1 + m₁·m₂ = 0), son perpendiculares (90°). El término C no influye en el ángulo, por eso no se pide.</p>
""",
        "faq": [
            ("¿Cómo sé si dos rectas son perpendiculares?", "Si el producto de sus pendientes es −1, o si A₁·A₂ + B₁·B₂ = 0 en las ecuaciones generales."),
            ("¿Y si una de las rectas es vertical?", "No tiene pendiente, así que usa la opción de ecuaciones generales: una recta vertical es x = k, es decir, A = 1 y B = 0."),
            ("¿Por qué salen dos ángulos?", "Al cortarse, dos rectas forman dos pares de ángulos iguales, uno agudo y otro obtuso, que suman 180°."),
        ],
        "relacionadas": ["ecuacion-de-la-recta", "recta-paralela-perpendicular", "interseccion-dos-rectas", "pendiente-porcentaje-grados"],
    },
    {
        "slug": "baricentro-triangulo",
        "titulo": "Calculadora del baricentro, el área y el perímetro de un triángulo por sus vértices",
        "titulo_seo": "Baricentro (centroide), área y perímetro de un triángulo con las coordenadas de sus vértices",
        "categoria": "matematicas",
        "descripcion": "Calcula el baricentro o centroide de un triángulo, su área, sus lados y su perímetro a partir de las coordenadas de sus tres vértices.",
        "palabras": ["baricentro de un triangulo", "centroide triangulo coordenadas", "area triangulo por vertices", "perimetro triangulo coordenadas", "baricentro formula", "centro de gravedad triangulo"],
        "intro": "Pon las coordenadas (x, y) de los tres vértices del triángulo. Te damos el baricentro, que es el punto donde se cortan las medianas, además del área, los lados y el perímetro.",
        "campos": [
            {"id": "x1", "etiqueta": "x del vértice A", "valor": 0, "paso": "any"},
            {"id": "y1", "etiqueta": "y del vértice A", "valor": 0, "paso": "any"},
            {"id": "x2", "etiqueta": "x del vértice B", "valor": 6, "paso": "any"},
            {"id": "y2", "etiqueta": "y del vértice B", "valor": 0, "paso": "any"},
            {"id": "x3", "etiqueta": "x del vértice C", "valor": 3, "paso": "any"},
            {"id": "y3", "etiqueta": "y del vértice C", "valor": 6, "paso": "any"},
        ],
        "calculo": r"""
var x1 = +v.x1 || 0, y1 = +v.y1 || 0, x2 = +v.x2 || 0, y2 = +v.y2 || 0, x3 = +v.x3 || 0, y3 = +v.y3 || 0;
var A = Math.abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2;
var d = function (a, b, c, e) { return Math.sqrt((c - a) * (c - a) + (e - b) * (e - b)); };
var ab = d(x1, y1, x2, y2), bc = d(x2, y2, x3, y3), ca = d(x3, y3, x1, y1);
if (A < 1e-12) return "Los tres puntos están en línea recta: no forman un triángulo.";
var f = function (x) { return (Math.round(x * 1e4) / 1e4).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
return [["Baricentro G", "(" + f((x1 + x2 + x3) / 3) + ", " + f((y1 + y2 + y3) / 3) + ")", "texto"], ["Área", A, "num"], ["Perímetro", ab + bc + ca, "num"], ["Lado AB", ab, "num"], ["Lado BC", bc, "num"], ["Lado CA", ca, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El baricentro es la media de las coordenadas de los vértices. El área se obtiene con la fórmula del determinante (o de la «lazada») y cada lado, con la distancia entre dos puntos:</p>
<code class="formula">G = ((x₁ + x₂ + x₃) ÷ 3, (y₁ + y₂ + y₃) ÷ 3)<br>área = |x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)| ÷ 2<br>lado AB = √((x₂ − x₁)² + (y₂ − y₁)²)</code>
<h2>Ejemplo</h2>
<p>Con A(0, 0), B(6, 0) y C(3, 6), el baricentro es G = (9 ÷ 3, 6 ÷ 3) = <strong>(3, 2)</strong>. El área es |0 + 6 × 6 + 0| ÷ 2 = 18; los lados miden 6 y √45 ≈ 6,71 (dos veces), y el perímetro, unos 19,42.</p>
<h2>Cómo interpretarlo</h2>
<p>El baricentro está siempre dentro del triángulo, a dos tercios de cada vértice sobre su mediana. Es el centro de gravedad de una placa triangular de grosor uniforme: si la apoyas en ese punto, queda en equilibrio. Las unidades del área son las de las coordenadas al cuadrado.</p>
""",
        "faq": [
            ("¿Qué es una mediana de un triángulo?", "El segmento que une un vértice con el punto medio del lado opuesto. Las tres medianas se cortan en el baricentro."),
            ("¿Es lo mismo baricentro que circuncentro?", "No. El circuncentro es el centro de la circunferencia que pasa por los tres vértices, y solo coincide con el baricentro en un triángulo equilátero."),
            ("¿Por qué me sale que no es un triángulo?", "Porque los tres puntos están alineados: el área es 0."),
        ],
        "relacionadas": ["area-poligono-coordenadas", "distancia-entre-dos-puntos", "resolver-triangulo", "circunferencia-tres-puntos"],
    },
    {
        "slug": "desviacion-media-absoluta",
        "titulo": "Calculadora de la desviación media absoluta",
        "titulo_seo": "Desviación media absoluta respecto a la media y a la mediana (y MAD)",
        "categoria": "matematicas",
        "descripcion": "Calcula la desviación media absoluta de una lista de números respecto a la media y a la mediana, y la mediana de las desviaciones absolutas (MAD).",
        "palabras": ["desviacion media", "desviacion media absoluta", "desviacion absoluta media formula", "mad estadistica", "desviacion media respecto a la mediana", "calcular desviacion media"],
        "intro": "Pega tus números separados por espacios, punto y coma o saltos de línea. Te damos cuánto se separan de media de la media y de la mediana.",
        "campos": [
            {"id": "datos", "etiqueta": "Lista de números", "tipo": "texto", "valor": "2 4 4 4 5 5 7 9", "ejemplo": "Por ejemplo: 10 12 9 15 11"},
        ],
        "calculo": r"""
var trozos = String(v.datos || "").trim().split(/[\s;]+/), xs = [];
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
if (xs.length < 2) return "Escribe al menos 2 números.";
var med = function (a) { var s = a.slice().sort(function (p, q) { return p - q; }), k = s.length; return k % 2 ? s[(k - 1) / 2] : (s[k / 2 - 1] + s[k / 2]) / 2; };
var N = xs.length, m = 0;
for (var k = 0; k < N; k++) m += xs[k];
m /= N;
var me = med(xs), dm = 0, dme = 0, ab = [];
for (var k2 = 0; k2 < N; k2++) { dm += Math.abs(xs[k2] - m); dme += Math.abs(xs[k2] - me); ab.push(Math.abs(xs[k2] - me)); }
return [["Desviación media respecto a la media", dm / N, "num"], ["Desviación media respecto a la mediana", dme / N, "num"], ["Mediana de las desviaciones absolutas (MAD)", med(ab), "num"], ["Media", m, "num"], ["Mediana", me, "num"], ["Cantidad de números", N, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se mide cuánto se aleja cada dato del centro, sin tener en cuenta el signo, y se hace la media de esas distancias:</p>
<code class="formula">desviación media = (|x₁ − x̄| + |x₂ − x̄| + … + |xₙ − x̄|) ÷ n</code>
<p>Lo mismo se puede hacer respecto a la mediana. La MAD (<em>median absolute deviation</em>) es todavía más resistente a los valores extremos: es la mediana de las distancias a la mediana.</p>
<h2>Ejemplo</h2>
<p>Con 2, 4, 4, 4, 5, 5, 7 y 9, la media es 5. Las distancias a 5 son 3, 1, 1, 1, 0, 0, 2 y 4, que suman 12: la desviación media es 12 ÷ 8 = <strong>1,5</strong>. La mediana es 4,5 y la MAD sale 0,5.</p>
<h2>Cómo interpretarlo</h2>
<p>La desviación media dice cuánto se separan los datos del centro «de media», en las mismas unidades que los datos. Es más fácil de explicar que la desviación típica y le afectan menos los valores extremos, aunque la desviación típica es la que más se usa en estadística. La desviación media respecto a la mediana es siempre la menor posible.</p>
""",
        "faq": [
            ("¿Qué diferencia hay con la desviación típica?", "La desviación típica eleva las distancias al cuadrado antes de promediar, así que da más peso a los datos alejados. Suele salir algo mayor que la desviación media."),
            ("¿Por qué se usa el valor absoluto?", "Porque, sin él, las distancias por encima y por debajo de la media se anulan y la suma siempre daría 0."),
            ("¿Para qué sirve la MAD?", "Para medir la dispersión cuando hay valores atípicos, y para detectarlos: un dato que está a más de unas 3 MAD de la mediana suele considerarse raro."),
        ],
        "relacionadas": ["desviacion-tipica", "media-mediana-moda", "coeficiente-variacion", "media-recortada"],
    },
    {
        "slug": "mediatriz-segmento",
        "titulo": "Calculadora de la mediatriz de un segmento",
        "titulo_seo": "Mediatriz de un segmento: ecuación a partir de dos puntos",
        "categoria": "matematicas",
        "descripcion": "Calcula la ecuación de la mediatriz del segmento que une dos puntos, en forma general y explícita, con el punto medio y la pendiente.",
        "palabras": ["mediatriz", "mediatriz de un segmento", "ecuacion de la mediatriz", "calcular mediatriz dos puntos", "mediatriz formula", "recta mediatriz"],
        "intro": "Escribe las coordenadas de los dos extremos del segmento. Te damos la recta que lo corta por la mitad y en ángulo recto.",
        "campos": [
            {"id": "x1", "etiqueta": "Coordenada x del primer punto", "valor": 1, "paso": "any"},
            {"id": "y1", "etiqueta": "Coordenada y del primer punto", "valor": 2, "paso": "any"},
            {"id": "x2", "etiqueta": "Coordenada x del segundo punto", "valor": 5, "paso": "any"},
            {"id": "y2", "etiqueta": "Coordenada y del segundo punto", "valor": 6, "paso": "any"},
        ],
        "calculo": r"""
var x1 = +v.x1 || 0, y1 = +v.y1 || 0, x2 = +v.x2 || 0, y2 = +v.y2 || 0;
if (x1 === x2 && y1 === y2) return "Los dos puntos son el mismo: no hay segmento.";
var f = function (x) { return (Math.round(x * 1e4) / 1e4).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var gen = function (a, b, c) {
  if (a < 0 || (a === 0 && b < 0)) { a = -a; b = -b; c = -c; }
  var s = "", t = function (k, l) { if (Math.abs(k) < 1e-12) return; var abs = Math.abs(k); s += (s ? (k < 0 ? " − " : " + ") : (k < 0 ? "−" : "")) + (l && Math.abs(abs - 1) < 1e-12 ? "" : f(abs)) + l; };
  t(a, "x"); t(b, "y"); t(c, ""); return s + " = 0";
};
var a = x2 - x1, b = y2 - y1, c = -((x2 * x2 - x1 * x1) + (y2 * y2 - y1 * y1)) / 2;
var mx = (x1 + x2) / 2, my = (y1 + y2) / 2, ex;
if (Math.abs(b) < 1e-12) ex = "x = " + f(mx).replace("-", "−") + " (recta vertical)";
else {
  var m = -a / b, n = -c / b; ex = "y = ";
  if (Math.abs(m) > 1e-12) ex += (Math.abs(m - 1) < 1e-12 ? "" : Math.abs(m + 1) < 1e-12 ? "−" : f(m).replace("-", "−")) + "x";
  if (Math.abs(n) > 1e-12 || Math.abs(m) <= 1e-12) ex += (Math.abs(m) > 1e-12 ? (n < 0 ? " − " : " + ") + f(Math.abs(n)) : f(n).replace("-", "−"));
}
return [["Mediatriz (forma general)", gen(a, b, c), "texto"], ["Mediatriz (forma explícita)", ex, "texto"], ["Punto medio del segmento", "(" + f(mx).replace("-", "−") + "; " + f(my).replace("-", "−") + ")", "texto"], ["Pendiente de la mediatriz", Math.abs(b) < 1e-12 ? "No tiene (vertical)" : f(-a / b).replace("-", "−"), "texto"], ["Longitud del segmento", Math.sqrt(a * a + b * b), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La mediatriz de un segmento es la recta perpendicular que pasa por su punto medio. También es el conjunto de puntos que están a la misma distancia de los dos extremos A(x₁, y₁) y B(x₂, y₂). Si igualas esas dos distancias y simplificas, sale:</p>
<code class="formula">(x₂ − x₁)·x + (y₂ − y₁)·y − [(x₂² − x₁²) + (y₂² − y₁²)] ÷ 2 = 0</code>
<p>El punto medio es ((x₁ + x₂) ÷ 2, (y₁ + y₂) ÷ 2) y la pendiente de la mediatriz es la del segmento invertida y cambiada de signo.</p>
<h2>Ejemplo</h2>
<p>Entre A(1, 2) y B(5, 6): 4x + 4y − [(25 − 1) + (36 − 4)] ÷ 2 = 0, es decir, 4x + 4y − 28 = 0, o <strong>y = −x + 7</strong>. El punto medio (3, 4) cumple la ecuación: 3 + 4 = 7.</p>
<h2>Cómo interpretarlo</h2>
<p>Cualquier punto de la mediatriz está igual de lejos de A que de B. Por eso las mediatrices de los tres lados de un triángulo se cortan en el circuncentro, el centro de la circunferencia que pasa por los tres vértices. Si el segmento es horizontal, la mediatriz es vertical, y al revés.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre mediatriz y mediana?", "La mediatriz es una recta perpendicular a un segmento por su punto medio. La mediana de un triángulo une un vértice con el punto medio del lado opuesto y no tiene por qué ser perpendicular."),
            ("¿Por qué la ecuación no sale simplificada?", "Se puede dividir entera por cualquier número y sigue siendo la misma recta: 4x + 4y − 28 = 0 es igual que x + y − 7 = 0."),
            ("¿Para qué sirve la mediatriz?", "Para encontrar puntos que estén a la misma distancia de otros dos, como el centro de una circunferencia que pasa por tres puntos."),
        ],
        "relacionadas": ["recta-paralela-perpendicular", "distancia-entre-dos-puntos", "ecuacion-de-la-recta", "circunferencia-tres-puntos"],
    },
    {
        "slug": "punto-simetrico",
        "titulo": "Calculadora del punto simétrico",
        "titulo_seo": "Punto simétrico respecto de otro punto o de una recta",
        "categoria": "matematicas",
        "descripcion": "Calcula el punto simétrico de un punto respecto de otro punto (centro de simetría) o respecto de una recta Ax + By + C = 0.",
        "palabras": ["punto simetrico", "simetrico de un punto respecto a una recta", "simetrico respecto a un punto", "simetria axial punto", "simetria central", "reflejar punto en una recta"],
        "intro": "Elige si la simetría es respecto de un punto (central) o de una recta (axial), y escribe las coordenadas del punto que quieres reflejar.",
        "campos": [
            {"id": "modo", "etiqueta": "Simétrico respecto de", "tipo": "opciones", "valor": "recta", "opciones": [("recta", "Una recta (simetría axial)"), ("punto", "Un punto (simetría central)")]},
            {"id": "x0", "etiqueta": "Coordenada x del punto que reflejas", "valor": 3, "paso": "any"},
            {"id": "y0", "etiqueta": "Coordenada y del punto que reflejas", "valor": 1, "paso": "any"},
            {"id": "A", "etiqueta": "Coeficiente de x de la recta (A)", "valor": 1, "paso": "any", "segun": {"modo": {"recta": "Coeficiente de x de la recta (A)", "punto": "Coordenada x del centro de simetría"}}},
            {"id": "B", "etiqueta": "Coeficiente de y de la recta (B)", "valor": -1, "paso": "any", "segun": {"modo": {"recta": "Coeficiente de y de la recta (B)", "punto": "Coordenada y del centro de simetría"}}},
            {"id": "C", "etiqueta": "Término independiente de la recta (C)", "valor": 0, "paso": "any", "segun": {"modo": {"recta": "Término independiente de la recta (C)", "punto": None}}},
        ],
        "calculo": r"""
var x0 = +v.x0 || 0, y0 = +v.y0 || 0, A = +v.A || 0, B = +v.B || 0, C = +v.C || 0;
var f = function (x) { return (Math.round(x * 1e4) / 1e4).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var p = function (x, y) { return "(" + f(x).replace("-", "−") + "; " + f(y).replace("-", "−") + ")"; };
var sx, sy, mx, my;
if (v.modo === "punto") { mx = A; my = B; sx = 2 * A - x0; sy = 2 * B - y0; }
else {
  if (A === 0 && B === 0) return "A y B no pueden ser 0 a la vez: no sería una recta.";
  var d = (A * x0 + B * y0 + C) / (A * A + B * B);
  sx = x0 - 2 * A * d; sy = y0 - 2 * B * d; mx = x0 - A * d; my = y0 - B * d;
}
var dist = Math.sqrt((sx - x0) * (sx - x0) + (sy - y0) * (sy - y0));
var r = [["Punto simétrico", p(sx, sy), "texto"], ["Coordenada x del simétrico", sx, "num"], ["Coordenada y del simétrico", sy, "num"], [v.modo === "punto" ? "Centro de simetría (punto medio)" : "Pie de la perpendicular en la recta (punto medio)", p(mx, my), "texto"], ["Distancia entre el punto y su simétrico", dist, "num"]];
if (dist < 1e-9) r.push(["Aviso", v.modo === "punto" ? "El punto es el propio centro: es su mismo simétrico." : "El punto está sobre la recta: es su mismo simétrico.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p><strong>Respecto de un punto M(a, b).</strong> M tiene que quedar justo en el medio del punto P(x₀, y₀) y su simétrico P′, así que:</p>
<code class="formula">P′ = (2a − x₀, 2b − y₀)</code>
<p><strong>Respecto de una recta Ax + By + C = 0.</strong> P′ está al otro lado de la recta, a la misma distancia y sobre la perpendicular que pasa por P:</p>
<code class="formula">d = (A·x₀ + B·y₀ + C) ÷ (A² + B²)<br>P′ = (x₀ − 2·A·d, y₀ − 2·B·d)</code>
<p>El punto medio entre P y P′ es el pie de la perpendicular, (x₀ − A·d, y₀ − B·d), que está sobre la recta.</p>
<h2>Ejemplo</h2>
<p>El simétrico de P(3, 1) respecto de la recta y = x (es decir, x − y = 0): d = (3 − 1) ÷ 2 = 1, así que P′ = (3 − 2, 1 + 2) = <strong>(1, 3)</strong>. Reflejar en la recta y = x intercambia las coordenadas. Respecto del punto (2, 2), el simétrico de (3, 1) sería (4 − 3, 4 − 1) = (1, 3).</p>
<h2>Cómo interpretarlo</h2>
<p>La simetría axial es como un espejo colocado sobre la recta; la central equivale a girar el punto 180° alrededor del centro. La distancia entre el punto y su simétrico es el doble de la distancia del punto a la recta o al centro.</p>
""",
        "faq": [
            ("¿Cómo escribo la recta y = mx + n?", "Pásala a la forma general: mx − y + n = 0. Así A = m, B = −1 y C = n. Por ejemplo, y = 2x + 1 es A = 2, B = −1 y C = 1."),
            ("¿Y si la recta es el eje X o el eje Y?", "El eje X es y = 0 (A = 0, B = 1, C = 0) y el simétrico de (x, y) es (x, −y). El eje Y es x = 0 (A = 1, B = 0, C = 0) y el simétrico es (−x, y)."),
            ("¿Qué es el simétrico respecto del origen?", "Es la simetría central con centro en (0, 0): el simétrico de (x, y) es (−x, −y)."),
        ],
        "relacionadas": ["distancia-punto-recta", "recta-paralela-perpendicular", "distancia-entre-dos-puntos", "mediatriz-segmento"],
    },
    {
        "slug": "area-superficie-cilindro",
        "titulo": "Calculadora del área y el volumen de un cilindro",
        "titulo_seo": "Área lateral, área total y volumen de un cilindro",
        "categoria": "matematicas",
        "descripcion": "Calcula el área lateral, el área de las bases, el área total y el volumen de un cilindro a partir del radio o el diámetro y la altura.",
        "palabras": ["area de un cilindro", "area lateral cilindro", "area total cilindro", "superficie cilindro", "volumen cilindro", "formula area cilindro"],
        "intro": "Pon el radio o el diámetro de la base y la altura del cilindro, en la misma unidad. Te damos las áreas y el volumen, también en litros.",
        "campos": [
            {"id": "tipo", "etiqueta": "Medida de la base que tienes", "tipo": "opciones", "valor": "r", "opciones": [("r", "Radio"), ("d", "Diámetro")]},
            {"id": "m", "etiqueta": "Radio de la base", "valor": 5, "paso": "any", "min": 0, "segun": {"tipo": {"r": "Radio de la base", "d": "Diámetro de la base"}}},
            {"id": "h", "etiqueta": "Altura", "valor": 10, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de las medidas", "tipo": "opciones", "valor": "cm", "opciones": [("mm", "Milímetros"), ("cm", "Centímetros"), ("m", "Metros")]},
        ],
        "calculo": r"""
if (!(v.m > 0) || !(v.h > 0)) return "Pon la medida de la base y la altura, mayores que 0.";
var r = v.tipo === "d" ? v.m / 2 : v.m, h = +v.h, u = v.u || "cm";
var lit = { mm: 1e-6, cm: 1e-3, m: 1000 }[u] || 1e-3;
var V = Math.PI * r * r * h;
return [["Área total (" + u + "²)", 2 * Math.PI * r * (r + h), "num"], ["Área lateral (" + u + "²)", 2 * Math.PI * r * h, "num"], ["Área de una base (" + u + "²)", Math.PI * r * r, "num"], ["Volumen (" + u + "³)", V, "num"], ["Capacidad en litros", V * lit, "num"], ["Perímetro de la base (" + u + ")", 2 * Math.PI * r, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Si desenrollas un cilindro, la cara lateral es un rectángulo cuya base es el perímetro de la circunferencia (2πr) y cuya altura es la del cilindro. Las dos tapas son círculos:</p>
<code class="formula">área lateral = 2·π·r·h<br>área de una base = π·r²<br>área total = 2·π·r·(r + h)<br>volumen = π·r²·h</code>
<h2>Ejemplo</h2>
<p>Un cilindro de 5 cm de radio y 10 cm de altura tiene un área lateral de 2 × π × 5 × 10 ≈ 314,16 cm², cada base mide π × 25 ≈ 78,54 cm² y el área total es <strong>471,24 cm²</strong>. El volumen es π × 25 × 10 ≈ <strong>785,40 cm³</strong>, unos 0,79 litros.</p>
<h2>Cómo interpretarlo</h2>
<p>El área lateral es lo que necesitas para forrar una lata sin las tapas (una etiqueta, por ejemplo); el área total, para fabricarla entera. El volumen dice cuánto cabe dentro. Un litro son 1.000 cm³ y un metro cúbico son 1.000 litros.</p>
""",
        "faq": [
            ("¿Qué es el área lateral de un cilindro?", "La superficie de la pared curva, sin contar las dos tapas circulares."),
            ("¿Y si el cilindro está abierto por arriba?", "Suma el área lateral y una sola base: 2πrh + πr². Es el caso de un vaso o de un depósito abierto."),
            ("¿Cómo saco el radio si solo tengo el perímetro?", "Divide el perímetro entre 2π (unos 6,283). Por ejemplo, con 31,4 cm de perímetro el radio es 5 cm."),
        ],
        "relacionadas": ["volumen", "volumen-cono-esfera", "area-superficie-prisma-piramide", "area-figuras"],
    },
    {
        "slug": "circuncentro-incentro-triangulo",
        "titulo": "Calculadora del circuncentro, el incentro y el ortocentro de un triángulo",
        "titulo_seo": "Circuncentro, incentro, ortocentro y radios de un triángulo por sus vértices",
        "categoria": "matematicas",
        "descripcion": "Calcula el circuncentro, el incentro y el ortocentro de un triángulo por sus vértices, y los radios de las circunferencias inscrita y circunscrita.",
        "palabras": ["circuncentro", "incentro", "ortocentro", "radio circunferencia circunscrita", "radio circunferencia inscrita", "puntos notables triangulo"],
        "intro": "Escribe las coordenadas de los tres vértices del triángulo. Te damos sus puntos notables y los radios de las circunferencias que pasan por los vértices y que tocan los lados.",
        "campos": [
            {"id": "ax", "etiqueta": "Vértice A: coordenada x", "valor": 0, "paso": "any"},
            {"id": "ay", "etiqueta": "Vértice A: coordenada y", "valor": 0, "paso": "any"},
            {"id": "bx", "etiqueta": "Vértice B: coordenada x", "valor": 4, "paso": "any"},
            {"id": "by", "etiqueta": "Vértice B: coordenada y", "valor": 0, "paso": "any"},
            {"id": "cx", "etiqueta": "Vértice C: coordenada x", "valor": 0, "paso": "any"},
            {"id": "cy", "etiqueta": "Vértice C: coordenada y", "valor": 3, "paso": "any"},
        ],
        "calculo": r"""
var ax = +v.ax || 0, ay = +v.ay || 0, bx = +v.bx || 0, by = +v.by || 0, cx = +v.cx || 0, cy = +v.cy || 0;
var D = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by));
var S = Math.abs(D) / 4;
if (S < 1e-12) return "Los tres puntos están alineados: no forman un triángulo.";
var f = function (x) { return (Math.round(x * 1e4) / 1e4).toLocaleString("es-ES", { maximumFractionDigits: 4 }); };
var p = function (x, y) { return "(" + f(x).replace("-", "−") + "; " + f(y).replace("-", "−") + ")"; };
var A2 = ax * ax + ay * ay, B2 = bx * bx + by * by, C2 = cx * cx + cy * cy;
var ux = (A2 * (by - cy) + B2 * (cy - ay) + C2 * (ay - by)) / D, uy = (A2 * (cx - bx) + B2 * (ax - cx) + C2 * (bx - ax)) / D;
var dd = function (x1, y1, x2, y2) { return Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)); };
var a = dd(bx, by, cx, cy), b = dd(cx, cy, ax, ay), c = dd(ax, ay, bx, by), P = a + b + c;
var ix = (a * ax + b * bx + c * cx) / P, iy = (a * ay + b * by + c * cy) / P;
var hx = ax + bx + cx - 2 * ux, hy = ay + by + cy - 2 * uy;
var l = [a, b, c].sort(function (m, n) { return m - n; }), q = l[2] * l[2] - l[0] * l[0] - l[1] * l[1], tipo;
if (Math.abs(q) < 1e-9 * l[2] * l[2]) tipo = "Rectángulo: el circuncentro está en el punto medio de la hipotenusa";
else if (q > 0) tipo = "Obtusángulo: el circuncentro y el ortocentro quedan fuera del triángulo";
else tipo = "Acutángulo: los tres puntos quedan dentro del triángulo";
return [["Circuncentro", p(ux, uy), "texto"], ["Radio de la circunferencia circunscrita (R)", a * b * c / (4 * S), "num"], ["Incentro", p(ix, iy), "texto"], ["Radio de la circunferencia inscrita (r)", 2 * S / P, "num"], ["Ortocentro", p(hx, hy), "texto"], ["Baricentro", p((ax + bx + cx) / 3, (ay + by + cy) / 3), "texto"], ["Tipo de triángulo", tipo, "texto"], ["Área", S, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>circuncentro</strong> O es el punto donde se cortan las mediatrices de los lados; está a la misma distancia de los tres vértices, y esa distancia es el radio de la circunferencia circunscrita:</p>
<code class="formula">R = a·b·c ÷ (4 · área)</code>
<p>El <strong>incentro</strong> I es el punto donde se cortan las bisectrices; está a la misma distancia de los tres lados. Es la media de los vértices ponderada por la longitud del lado opuesto a cada uno:</p>
<code class="formula">I = (a·A + b·B + c·C) ÷ (a + b + c)<br>r = área ÷ semiperímetro</code>
<p>El <strong>ortocentro</strong> H, donde se cortan las alturas, se obtiene con la recta de Euler: H = A + B + C − 2·O.</p>
<h2>Ejemplo</h2>
<p>Con A(0, 0), B(4, 0) y C(0, 3), los lados miden a = 5, b = 3 y c = 4 y el área es 6. El circuncentro es (2; 1,5), el punto medio de la hipotenusa, y R = 5 × 3 × 4 ÷ 24 = <strong>2,5</strong>. El incentro es ((5·0 + 3·4 + 4·0) ÷ 12, (5·0 + 3·0 + 4·3) ÷ 12) = (1, 1) y r = 6 ÷ 6 = <strong>1</strong>. El ortocentro es el vértice del ángulo recto, (0, 0).</p>
<h2>Cómo interpretarlo</h2>
<p>El incentro siempre queda dentro del triángulo. El circuncentro y el ortocentro quedan dentro solo si todos los ángulos son agudos; en un triángulo rectángulo el ortocentro es el vértice del ángulo recto. El circuncentro, el baricentro y el ortocentro están siempre en una misma recta, la recta de Euler.</p>
""",
        "faq": [
            ("¿Para qué sirve el circuncentro?", "Para encontrar el punto que está a la misma distancia de tres lugares, por ejemplo dónde poner algo que dé servicio por igual a tres pueblos."),
            ("¿Para qué sirve el incentro?", "Es el centro del círculo más grande que cabe dentro del triángulo, útil para recortar o encajar piezas redondas."),
            ("¿Por qué el circuncentro sale fuera del triángulo?", "Porque el triángulo tiene un ángulo obtuso, de más de 90°. Es normal."),
        ],
        "relacionadas": ["baricentro-triangulo", "circunferencia-tres-puntos", "resolver-triangulo", "mediatriz-segmento"],
    },
    {
        "slug": "poliedros-regulares",
        "titulo": "Calculadora del área y el volumen de los poliedros regulares",
        "titulo_seo": "Área y volumen del tetraedro, cubo, octaedro, dodecaedro e icosaedro",
        "categoria": "matematicas",
        "descripcion": "Calcula el área, el volumen y los radios de los cinco poliedros regulares (tetraedro, cubo, octaedro, dodecaedro e icosaedro) a partir de la arista.",
        "palabras": ["area tetraedro", "volumen tetraedro", "volumen octaedro", "volumen dodecaedro", "volumen icosaedro", "poliedros regulares formulas", "solidos platonicos"],
        "intro": "Elige el poliedro y escribe cuánto mide su arista (el lado de cada cara). Te damos el área, el volumen y los radios de las esferas inscrita y circunscrita.",
        "campos": [
            {"id": "pol", "etiqueta": "Poliedro", "tipo": "opciones", "valor": "tetra", "opciones": [("tetra", "Tetraedro (4 triángulos)"), ("cubo", "Cubo o hexaedro (6 cuadrados)"), ("octa", "Octaedro (8 triángulos)"), ("dodeca", "Dodecaedro (12 pentágonos)"), ("icosa", "Icosaedro (20 triángulos)")]},
            {"id": "a", "etiqueta": "Arista", "valor": 2, "paso": "any", "min": 0, "ayuda": "La longitud de un lado de cualquiera de sus caras."},
        ],
        "calculo": r"""
if (!(v.a > 0)) return "Pon la longitud de la arista, mayor que 0.";
var a = +v.a, s3 = Math.sqrt(3), s5 = Math.sqrt(5);
var d = {
  tetra: [s3, 1 / (6 * Math.SQRT2), Math.sqrt(6) / 4, Math.sqrt(6) / 12, 4, 6, 4, "triángulos equiláteros"],
  cubo: [6, 1, s3 / 2, 0.5, 6, 12, 8, "cuadrados"],
  octa: [2 * s3, Math.SQRT2 / 3, 1 / Math.SQRT2, Math.sqrt(6) / 6, 8, 12, 6, "triángulos equiláteros"],
  dodeca: [3 * Math.sqrt(25 + 10 * s5), (15 + 7 * s5) / 4, s3 * (1 + s5) / 4, Math.sqrt((25 + 11 * s5) / 10) / 2, 12, 30, 20, "pentágonos regulares"],
  icosa: [5 * s3, 5 * (3 + s5) / 12, Math.sqrt(10 + 2 * s5) / 4, s3 * (3 + s5) / 12, 20, 30, 12, "triángulos equiláteros"]
}[v.pol] || null;
if (!d) return "Elige un poliedro.";
return [["Área total", d[0] * a * a, "num"], ["Volumen", d[1] * a * a * a, "num"], ["Radio de la esfera circunscrita", d[2] * a, "num"], ["Radio de la esfera inscrita", d[3] * a, "num"], ["Área de una cara", d[0] * a * a / d[4], "num"], ["Caras", d[4] + " " + d[7], "texto"], ["Aristas", d[5], "int"], ["Vértices", d[6], "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los poliedros regulares (o sólidos platónicos) tienen todas las caras iguales y regulares, y en cada vértice se juntan las mismas caras. Solo hay cinco. Con la arista <em>a</em>:</p>
<code class="formula">tetraedro: área = √3·a², volumen = a³ ÷ (6√2)<br>cubo: área = 6·a², volumen = a³<br>octaedro: área = 2√3·a², volumen = √2·a³ ÷ 3<br>dodecaedro: área = 3·√(25 + 10√5)·a², volumen = (15 + 7√5)·a³ ÷ 4<br>icosaedro: área = 5√3·a², volumen = 5·(3 + √5)·a³ ÷ 12</code>
<p>La esfera circunscrita pasa por todos los vértices y la inscrita toca el centro de todas las caras.</p>
<h2>Ejemplo</h2>
<p>Un tetraedro de 2 cm de arista tiene un área de √3 × 4 ≈ <strong>6,93 cm²</strong> (cuatro triángulos de 1,73 cm²) y un volumen de 8 ÷ (6 × 1,414) ≈ <strong>0,94 cm³</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Las unidades del área son las de la arista al cuadrado y las del volumen, al cubo. Para cualquier poliedro convexo se cumple la fórmula de Euler: caras + vértices − aristas = 2. Los dados de rol de 4, 6, 8, 12 y 20 caras tienen precisamente estas formas.</p>
""",
        "faq": [
            ("¿Por qué solo hay cinco poliedros regulares?", "Porque en cada vértice tienen que juntarse al menos tres caras y sus ángulos deben sumar menos de 360°. Eso solo se consigue con 3, 4 o 5 triángulos, 3 cuadrados o 3 pentágonos."),
            ("¿Cuál tiene más volumen con la misma arista?", "El dodecaedro: con arista 1 mide unos 7,66, frente a 2,18 del icosaedro y 1 del cubo."),
            ("¿Qué es la esfera circunscrita?", "La esfera más pequeña que contiene el poliedro, que pasa por todos sus vértices."),
        ],
        "relacionadas": ["volumen", "area-superficie-prisma-piramide", "volumen-cono-esfera", "poligono-regular-area"],
    },
    {
        "slug": "volumen-ortoedro-diagonal",
        "titulo": "Calculadora del volumen, el área y la diagonal de un ortoedro",
        "titulo_seo": "Ortoedro (caja rectangular): volumen, área total y diagonal",
        "categoria": "matematicas",
        "descripcion": "Calcula el volumen, el área total, la diagonal del espacio y las diagonales de las caras de un ortoedro o caja rectangular a partir de sus tres aristas.",
        "palabras": ["ortoedro", "volumen ortoedro", "area ortoedro", "diagonal ortoedro", "diagonal de una caja", "paralelepipedo rectangular"],
        "intro": "Pon el largo, el ancho y el alto de la caja, en la misma unidad. Te damos el volumen, la superficie y la diagonal más larga, la que va de una esquina a la opuesta.",
        "campos": [
            {"id": "l", "etiqueta": "Largo", "valor": 4, "paso": "any", "min": 0},
            {"id": "w", "etiqueta": "Ancho", "valor": 3, "paso": "any", "min": 0},
            {"id": "h", "etiqueta": "Alto", "valor": 12, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de las medidas", "tipo": "opciones", "valor": "cm", "opciones": [("mm", "Milímetros"), ("cm", "Centímetros"), ("m", "Metros")]},
        ],
        "calculo": r"""
if (!(v.l > 0) || !(v.w > 0) || !(v.h > 0)) return "Pon las tres medidas, mayores que 0.";
var l = +v.l, w = +v.w, h = +v.h, u = v.u || "cm", V = l * w * h;
var lit = { mm: 1e-6, cm: 1e-3, m: 1000 }[u] || 1e-3;
return [["Diagonal del ortoedro (" + u + ")", Math.sqrt(l * l + w * w + h * h), "num"], ["Volumen (" + u + "³)", V, "num"], ["Capacidad en litros", V * lit, "num"], ["Área total (" + u + "²)", 2 * (l * w + l * h + w * h), "num"], ["Diagonal de la base, largo × ancho (" + u + ")", Math.sqrt(l * l + w * w), "num"], ["Diagonal de la cara largo × alto (" + u + ")", Math.sqrt(l * l + h * h), "num"], ["Diagonal de la cara ancho × alto (" + u + ")", Math.sqrt(w * w + h * h), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un ortoedro es una caja con seis caras rectangulares, como un ladrillo o una caja de zapatos. Con el largo <em>l</em>, el ancho <em>a</em> y el alto <em>h</em>:</p>
<code class="formula">volumen = l · a · h<br>área total = 2·(l·a + l·h + a·h)<br>diagonal = √(l² + a² + h²)</code>
<p>La diagonal sale de aplicar dos veces el teorema de Pitágoras: primero en la base (√(l² + a²)) y luego con la altura.</p>
<h2>Ejemplo</h2>
<p>Una caja de 4 × 3 × 12 cm tiene un volumen de <strong>144 cm³</strong> y un área total de 2 × (12 + 48 + 36) = <strong>192 cm²</strong>. La diagonal de la base es √(16 + 9) = 5 cm y la del ortoedro, √(16 + 9 + 144) = <strong>13 cm</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>La diagonal es el objeto recto más largo que cabe dentro de la caja: una varilla de 13 cm entra justa en una caja de 4 × 3 × 12 cm, aunque ninguna arista mida tanto. El área total es el cartón o el material que necesitas para forrarla entera. Un litro son 1.000 cm³.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre ortoedro y prisma?", "Un ortoedro es un prisma recto cuya base es un rectángulo. Si las tres aristas son iguales, es un cubo."),
            ("¿Cabe un objeto largo en una caja más corta?", "Sí, si no supera la diagonal del ortoedro y es lo bastante fino: se coloca de una esquina de abajo a la opuesta de arriba."),
            ("¿Cuál es la diagonal de un cubo?", "La arista por √3, unas 1,732 veces la arista."),
        ],
        "relacionadas": ["volumen", "area-superficie-prisma-piramide", "pitagoras", "cajas-palet-contenedor"],
    },
    {
        "slug": "toro-volumen-superficie",
        "titulo": "Calculadora del volumen y la superficie de un toro",
        "titulo_seo": "Volumen y área de un toro (forma de donut o rosquilla)",
        "categoria": "matematicas",
        "descripcion": "Calcula el volumen y la superficie de un toro, la forma de un donut o un flotador, con los radios o con los diámetros exterior e interior.",
        "palabras": ["volumen toro", "area toro", "superficie toro geometria", "volumen donut", "volumen rosquilla", "formula toro"],
        "intro": "Puedes dar los dos radios del toro o medir el diámetro exterior y el del agujero, que suele ser más fácil con un objeto real.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué medidas tienes", "tipo": "opciones", "valor": "radios", "opciones": [("radios", "Radio mayor y radio del tubo"), ("diam", "Diámetro exterior y diámetro del agujero")]},
            {"id": "a", "etiqueta": "Radio mayor (del centro al centro del tubo)", "valor": 10, "paso": "any", "min": 0, "segun": {"modo": {"radios": "Radio mayor (del centro al centro del tubo)", "diam": "Diámetro exterior"}}},
            {"id": "b", "etiqueta": "Radio del tubo", "valor": 3, "paso": "any", "min": 0, "segun": {"modo": {"radios": "Radio del tubo", "diam": "Diámetro del agujero"}}},
            {"id": "u", "etiqueta": "Unidad de las medidas", "tipo": "opciones", "valor": "cm", "opciones": [("mm", "Milímetros"), ("cm", "Centímetros"), ("m", "Metros")]},
        ],
        "calculo": r"""
var a = +v.a || 0, b = +v.b || 0, R, r, u = v.u || "cm";
if (v.modo === "diam") { if (!(a > 0) || !(b >= 0) || b >= a) return "El diámetro exterior tiene que ser mayor que el del agujero."; R = (a + b) / 4; r = (a - b) / 4; }
else { if (!(a > 0) || !(b > 0)) return "Pon los dos radios, mayores que 0."; if (b > a) return "El radio del tubo no puede ser mayor que el radio mayor: el toro se cortaría a sí mismo."; R = a; r = b; }
var lit = { mm: 1e-6, cm: 1e-3, m: 1000 }[u] || 1e-3, V = 2 * Math.PI * Math.PI * R * r * r;
return [["Volumen (" + u + "³)", V, "num"], ["Superficie (" + u + "²)", 4 * Math.PI * Math.PI * R * r, "num"], ["Capacidad en litros", V * lit, "num"], ["Radio mayor (" + u + ")", R, "num"], ["Radio del tubo (" + u + ")", r, "num"], ["Diámetro exterior (" + u + ")", 2 * (R + r), "num"], ["Diámetro del agujero (" + u + ")", 2 * (R - r), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un toro se forma al girar un círculo de radio <em>r</em> (el tubo) alrededor de un eje que está a una distancia <em>R</em> de su centro (el radio mayor). Por el teorema de Pappus, el volumen es el área del círculo por la longitud de la vuelta que da su centro, y la superficie, el perímetro del círculo por esa misma vuelta:</p>
<code class="formula">volumen = π·r² × 2·π·R = 2·π²·R·r²<br>superficie = 2·π·r × 2·π·R = 4·π²·R·r</code>
<p>Con los diámetros exterior D y del agujero d: R = (D + d) ÷ 4 y r = (D − d) ÷ 4.</p>
<h2>Ejemplo</h2>
<p>Con R = 10 cm y r = 3 cm, el volumen es 2 × π² × 10 × 9 ≈ <strong>1.776,5 cm³</strong> (casi 1,8 litros) y la superficie, 4 × π² × 10 × 3 ≈ <strong>1.184,4 cm²</strong>. Su diámetro exterior es 26 cm y el agujero mide 14 cm.</p>
<h2>Cómo interpretarlo</h2>
<p>El volumen sirve para saber cuánto aire cabe en un flotador o cuánta masa lleva una rosquilla; la superficie, para el material de una cámara de neumático o el glaseado de un donut. Las fórmulas valen para un tubo de sección circular; si está aplastado, el resultado es aproximado.</p>
""",
        "faq": [
            ("¿Qué es el radio mayor de un toro?", "La distancia del centro del agujero al centro del tubo, no al borde exterior."),
            ("¿Cómo mido un flotador o un neumático?", "Mide el diámetro de fuera a fuera y el del agujero, y elige la opción de diámetros."),
            ("¿Qué pasa si el radio del tubo es igual al radio mayor?", "El agujero desaparece: es un toro de cuerno, que se toca en el centro. Las fórmulas siguen valiendo."),
        ],
        "relacionadas": ["volumen-cono-esfera", "area-corona-circular", "area-superficie-cilindro", "volumen"],
    },
    {
        "slug": "area-cuadrilatero-cuatro-lados",
        "titulo": "Calculadora del área de un cuadrilátero con sus cuatro lados",
        "titulo_seo": "Área de un cuadrilátero irregular con los cuatro lados y un ángulo o una diagonal",
        "categoria": "matematicas",
        "descripcion": "Calcula el área de un cuadrilátero irregular con sus cuatro lados y una diagonal o un ángulo, y el área máxima posible con esos lados.",
        "palabras": ["area cuadrilatero irregular", "area cuadrilatero cuatro lados", "area de un terreno de cuatro lados", "formula de brahmagupta", "area cuadrilatero con diagonal", "area trapezoide"],
        "intro": "Mide los cuatro lados en orden, dando la vuelta: AB, BC, CD y DA. Con solo los lados el área no queda fijada, así que añade la diagonal AC o el ángulo en B. Te damos también el área máxima que podría tener.",
        "campos": [
            {"id": "modo", "etiqueta": "Dato extra que tienes", "tipo": "opciones", "valor": "ang", "opciones": [("ang", "El ángulo en el vértice B"), ("diag", "La diagonal AC"), ("max", "Ninguno: dame el área máxima")]},
            {"id": "a", "etiqueta": "Lado AB", "valor": 5, "paso": "any", "min": 0},
            {"id": "b", "etiqueta": "Lado BC", "valor": 6, "paso": "any", "min": 0},
            {"id": "c", "etiqueta": "Lado CD", "valor": 7, "paso": "any", "min": 0},
            {"id": "d", "etiqueta": "Lado DA", "valor": 8, "paso": "any", "min": 0},
            {"id": "x", "etiqueta": "Ángulo en B (entre AB y BC)", "valor": 90, "paso": "any", "min": 0, "unidad": "°", "segun": {"modo": {"ang": "Ángulo en B (entre AB y BC)", "diag": "Diagonal AC", "max": None}}},
        ],
        "calculo": r"""
var a = +v.a, b = +v.b, c = +v.c, d = +v.d;
if (!(a > 0) || !(b > 0) || !(c > 0) || !(d > 0)) return "Pon los cuatro lados, mayores que 0.";
var m = Math.max(a, b, c, d);
if (m >= a + b + c + d - m) return "Con esos lados no se puede cerrar un cuadrilátero: el lado mayor tiene que ser menor que la suma de los otros tres.";
var s = (a + b + c + d) / 2, Amax = Math.sqrt((s - a) * (s - b) * (s - c) * (s - d));
var her = function (x, y, z) { var t = (x + y + z) / 2, q = t * (t - x) * (t - y) * (t - z); return q < 0 ? NaN : Math.sqrt(Math.max(0, q)); };
var r = [];
if (v.modo !== "max") {
  var p;
  if (v.modo === "diag") p = +v.x;
  else { if (!(v.x > 0 && v.x < 180)) return "El ángulo tiene que estar entre 0° y 180°."; p = Math.sqrt(a * a + b * b - 2 * a * b * Math.cos(v.x * Math.PI / 180)); }
  if (!(p > 0)) return "Pon la diagonal, mayor que 0.";
  if (p >= a + b || p <= Math.abs(a - b) || p >= c + d || p <= Math.abs(c - d)) return "Con esa diagonal (o ese ángulo) no se pueden formar los dos triángulos ABC y ACD.";
  var t1 = her(a, b, p), t2 = her(c, d, p);
  r.push(["Área del cuadrilátero", t1 + t2, "num"], ["Área del triángulo ABC", t1, "num"], ["Área del triángulo ACD", t2, "num"], ["Diagonal AC", p, "num"]);
}
r.push(["Área máxima con esos lados (inscrito en una circunferencia)", Amax, "num"], ["Perímetro", 2 * s, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con los cuatro lados no basta: un cuadrilátero se puede «aplastar» sin cambiar sus lados, y el área cambia. Por eso hace falta un dato más. La diagonal AC lo divide en dos triángulos, ABC (lados AB, BC y AC) y ACD (lados CD, DA y AC), y el área de cada uno se calcula con la fórmula de Herón:</p>
<code class="formula">área de un triángulo = √(s·(s − x)·(s − y)·(s − z)), con s = (x + y + z) ÷ 2</code>
<p>Si tienes el ángulo en B, la diagonal sale del teorema del coseno: AC = √(AB² + BC² − 2·AB·BC·cos B). Sin ningún dato más, la fórmula de Brahmagupta da el área máxima, la del cuadrilátero que se puede inscribir en una circunferencia:</p>
<code class="formula">área máxima = √((s − a)·(s − b)·(s − c)·(s − d)), con s = semiperímetro</code>
<h2>Ejemplo</h2>
<p>Con lados 5, 6, 7 y 8 y un ángulo recto en B, la diagonal AC es √(25 + 36) ≈ 7,81. El triángulo ABC mide 5 × 6 ÷ 2 = 15 y el ACD, con lados 7, 8 y 7,81, unos 24,80: en total, <strong>39,80</strong>. El área máxima con esos lados sería √(8 × 7 × 6 × 5) ≈ 40,99.</p>
<h2>Cómo interpretarlo</h2>
<p>Se supone que el cuadrilátero es convexo, es decir, que B y D quedan a lados distintos de la diagonal AC. Para medir un terreno, la diagonal es más fácil de medir con precisión que un ángulo. Las unidades del área son las de los lados al cuadrado: con metros, m².</p>
""",
        "faq": [
            ("¿Por qué no basta con los cuatro lados?", "Porque un cuadrilátero no es rígido: con los mismos lados puede ser un rectángulo o un rombo casi plano, con áreas muy distintas."),
            ("¿Sirve multiplicar las medias de los lados opuestos?", "Es la fórmula antigua de los agrimensores, (a + c) ÷ 2 × (b + d) ÷ 2. Solo es exacta para rectángulos y siempre da de más en los demás casos."),
            ("¿Y si el terreno tiene más de cuatro lados?", "Divídelo en triángulos con diagonales o usa las coordenadas de los vértices con la fórmula del área de un polígono."),
        ],
        "relacionadas": ["area-terreno-irregular", "area-poligono-coordenadas", "resolver-triangulo", "area-trapecio-rombo"],
    },
    {
        "slug": "tronco-piramide-volumen",
        "titulo": "Calculadora del volumen y el área de un tronco de pirámide",
        "titulo_seo": "Volumen, área lateral y área total de un tronco de pirámide cuadrada o rectangular",
        "categoria": "matematicas",
        "descripcion": "Calcula el volumen en litros, las apotemas, el área lateral y el área total de un tronco de pirámide de bases cuadradas o rectangulares.",
        "palabras": ["volumen tronco de piramide", "tronco de piramide cuadrangular", "area tronco de piramide", "tronco de piramide rectangular", "volumen tolva", "volumen jardinera trapezoidal"],
        "intro": "Escribe las medidas de la base mayor, las de la base menor y la altura (la distancia entre las dos bases, en vertical). Sirve para tolvas, jardineras, zanjas o macetas con forma de pirámide cortada.",
        "campos": [
            {"id": "forma", "etiqueta": "Forma de las bases", "tipo": "opciones", "valor": "cuad", "opciones": [("cuad", "Cuadradas"), ("rect", "Rectangulares")]},
            {"id": "a1", "etiqueta": "Lado de la base mayor", "valor": 6, "paso": "any", "min": 0, "segun": {"forma": {"cuad": "Lado de la base mayor", "rect": "Largo de la base mayor"}}},
            {"id": "b1", "etiqueta": "Ancho de la base mayor", "valor": 6, "paso": "any", "min": 0, "segun": {"forma": {"cuad": None, "rect": "Ancho de la base mayor"}}},
            {"id": "a2", "etiqueta": "Lado de la base menor", "valor": 4, "paso": "any", "min": 0, "segun": {"forma": {"cuad": "Lado de la base menor", "rect": "Largo de la base menor"}}},
            {"id": "b2", "etiqueta": "Ancho de la base menor", "valor": 4, "paso": "any", "min": 0, "segun": {"forma": {"cuad": None, "rect": "Ancho de la base menor"}}},
            {"id": "h", "etiqueta": "Altura del tronco", "valor": 3, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de las medidas", "tipo": "opciones", "valor": "cm", "opciones": [("mm", "Milímetros"), ("cm", "Centímetros"), ("m", "Metros")]},
        ],
        "calculo": r"""
var a1 = +v.a1, a2 = +v.a2, h = +v.h, b1 = v.forma === "rect" ? +v.b1 : a1, b2 = v.forma === "rect" ? +v.b2 : a2, u = v.u || "cm";
if (!(a1 > 0) || !(b1 > 0) || !(a2 >= 0) || !(b2 >= 0) || !(h > 0)) return "Pon todas las medidas, mayores que 0 (la base menor puede ser 0: entonces es una pirámide entera).";
if (a2 > a1 || b2 > b1) return "La base menor no puede ser más grande que la mayor en ninguna de sus medidas.";
var A1 = a1 * b1, A2 = a2 * b2, Am = (a1 + a2) / 2 * ((b1 + b2) / 2);
var V = h / 6 * (A1 + A2 + 4 * Am);
var ha = Math.sqrt(h * h + Math.pow((b1 - b2) / 2, 2)), hb = Math.sqrt(h * h + Math.pow((a1 - a2) / 2, 2));
var L = (a1 + a2) * ha + (b1 + b2) * hb;
var lit = { mm: 1e-6, cm: 1e-3, m: 1000 }[u] || 1e-3;
var r = [["Volumen (" + u + "³)", V, "num"], ["Capacidad en litros", V * lit, "num"], ["Área lateral (" + u + "²)", L, "num"], ["Área total (" + u + "²)", L + A1 + A2, "num"], ["Área de la base mayor (" + u + "²)", A1, "num"], ["Área de la base menor (" + u + "²)", A2, "num"]];
if (v.forma === "rect") r.push(["Apotema de las caras sobre el largo (" + u + ")", ha, "num"], ["Apotema de las caras sobre el ancho (" + u + ")", hb, "num"]);
else r.push(["Apotema de las caras (" + u + ")", ha, "num"]);
r.push(["Arista lateral (" + u + ")", Math.sqrt(h * h + Math.pow((a1 - a2) / 2, 2) + Math.pow((b1 - b2) / 2, 2)), "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un tronco de pirámide es lo que queda al cortar una pirámide con un plano paralelo a la base. Con bases de área A₁ (mayor) y A₂ (menor) y altura h, el volumen se calcula con la fórmula del prismatoide, que usa también la sección a media altura (Aₘ, con las medias de los lados):</p>
<code class="formula">V = h ÷ 6 × (A₁ + A₂ + 4·Aₘ)</code>
<p>Si las bases son cuadradas (o rectángulos proporcionales), da lo mismo que la fórmula clásica V = h ÷ 3 × (A₁ + A₂ + √(A₁·A₂)). Las caras laterales son trapecios; su altura (la apotema) sale de Pitágoras: apotema = √(h² + ((lado mayor − lado menor) ÷ 2)²). El área lateral es la suma de los cuatro trapecios y el área total le suma las dos bases.</p>
<h2>Ejemplo</h2>
<p>Con bases cuadradas de 6 y 4 cm y 3 cm de altura: V = 3 ÷ 3 × (36 + 16 + √576) = 36 + 16 + 24 = <strong>76 cm³</strong>. La apotema es √(9 + 1) ≈ 3,162 cm, así que el área lateral es 4 × (6 + 4) ÷ 2 × 3,162 ≈ <strong>63,25 cm²</strong> y el área total, 63,25 + 36 + 16 ≈ 115,25 cm².</p>
<h2>Cómo interpretarlo</h2>
<p>Se supone que la base menor está centrada sobre la mayor y que las caras son planas. Para calcular lo que cabe dentro de una jardinera o una tolva, usa las medidas interiores. El área lateral te dice cuánto material hace falta para forrar los costados.</p>
""",
        "faq": [
            ("¿Qué altura tengo que medir?", "La distancia en vertical entre las dos bases, no la longitud inclinada de la cara (esa es la apotema)."),
            ("¿Y si la base menor mide 0?", "Entonces es una pirámide entera y el volumen es el área de la base por la altura dividido entre 3."),
            ("¿Vale la media de las dos bases por la altura?", "No: (A₁ + A₂) ÷ 2 × h siempre da algo más de la cuenta. En el ejemplo saldría 78 cm³ en vez de 76."),
        ],
        "relacionadas": ["volumen-tronco-cono", "area-superficie-prisma-piramide", "volumen-cono-esfera", "volumen"],
    },
    {
        "slug": "elipsoide-volumen-superficie",
        "titulo": "Calculadora del volumen y la superficie de un elipsoide",
        "titulo_seo": "Volumen y superficie de un elipsoide con sus tres semiejes",
        "categoria": "matematicas",
        "descripcion": "Calcula el volumen exacto y la superficie aproximada de un elipsoide a partir de sus tres semiejes o de sus tres diámetros, con la capacidad en litros.",
        "palabras": ["volumen elipsoide", "superficie elipsoide", "area elipsoide", "volumen de un huevo", "elipsoide de revolucion", "esferoide volumen", "volumen ovalado"],
        "intro": "Escribe los tres semiejes del elipsoide (la mitad de su largo, de su ancho y de su alto) o, si lo prefieres, sus tres medidas completas de lado a lado.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué medidas tienes", "tipo": "opciones", "valor": "semi", "opciones": [("semi", "Los tres semiejes (mitades)"), ("diam", "El largo, el ancho y el alto completos")]},
            {"id": "a", "etiqueta": "Semieje a", "valor": 3, "paso": "any", "min": 0, "segun": {"modo": {"semi": "Semieje a", "diam": "Largo total"}}},
            {"id": "b", "etiqueta": "Semieje b", "valor": 2, "paso": "any", "min": 0, "segun": {"modo": {"semi": "Semieje b", "diam": "Ancho total"}}},
            {"id": "c", "etiqueta": "Semieje c", "valor": 1, "paso": "any", "min": 0, "segun": {"modo": {"semi": "Semieje c", "diam": "Alto total"}}},
            {"id": "u", "etiqueta": "Unidad de las medidas", "tipo": "opciones", "valor": "cm", "opciones": [("mm", "Milímetros"), ("cm", "Centímetros"), ("m", "Metros")]},
        ],
        "calculo": r"""
var k = v.modo === "diam" ? 0.5 : 1, a = +v.a * k, b = +v.b * k, c = +v.c * k, u = v.u || "cm";
if (!(a > 0) || !(b > 0) || !(c > 0)) return "Pon las tres medidas, mayores que 0.";
var V = 4 / 3 * Math.PI * a * b * c, p = 1.6075;
var S = 4 * Math.PI * Math.pow((Math.pow(a * b, p) + Math.pow(a * c, p) + Math.pow(b * c, p)) / 3, 1 / p);
var lit = { mm: 1e-6, cm: 1e-3, m: 1000 }[u] || 1e-3;
var r = [["Volumen (" + u + "³)", V, "num"], ["Capacidad en litros", V * lit, "num"], ["Superficie aproximada (" + u + "²)", S, "num"]];
var e = 1e-9 * Math.max(a, b, c);
if (Math.abs(a - b) < e && Math.abs(b - c) < e) r.push(["Tipo", "Es una esfera: la superficie es exacta, 4·π·r²", "texto"]);
else if (Math.abs(a - b) < e || Math.abs(a - c) < e || Math.abs(b - c) < e) r.push(["Tipo", "Elipsoide de revolución (dos semiejes iguales)", "texto"]);
else r.push(["Tipo", "Elipsoide de tres ejes distintos", "texto"]);
r.push(["Diámetro de la esfera del mismo volumen (" + u + ")", 2 * Math.cbrt(a * b * c), "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un elipsoide es una esfera estirada o aplastada en tres direcciones. Si sus semiejes son a, b y c (la mitad de cada medida), el volumen es exacto:</p>
<code class="formula">V = 4 ÷ 3 × π × a × b × c</code>
<p>La superficie, en cambio, no tiene una fórmula sencilla exacta. Usamos la aproximación de Knud Thomsen, con p ≈ 1,6075, que se equivoca como mucho en un 1,06 %:</p>
<code class="formula">S ≈ 4·π × ((aᵖ·bᵖ + aᵖ·cᵖ + bᵖ·cᵖ) ÷ 3)^(1/p)</code>
<h2>Ejemplo</h2>
<p>Con semiejes de 3, 2 y 1 cm, el volumen es 4 ÷ 3 × π × 6 = 8π ≈ <strong>25,13 cm³</strong> y la superficie sale unos <strong>49 cm²</strong>. Una esfera del mismo volumen tendría 2 × ∛6 ≈ 3,63 cm de diámetro.</p>
<h2>Cómo interpretarlo</h2>
<p>Si los tres semiejes son iguales, el elipsoide es una esfera y la superficie es exacta. Con dos iguales es un elipsoide de revolución (como un balón de rugby o una lenteja). Para un huevo, que es más ancho por un lado, el resultado es una buena aproximación.</p>
""",
        "faq": [
            ("¿Qué es un semieje?", "La distancia del centro al borde en una dirección: la mitad del largo, del ancho o del alto."),
            ("¿Por qué la superficie es aproximada?", "La superficie de un elipsoide de ejes distintos necesita integrales elípticas. La fórmula de Thomsen da un error menor del 1,06 %, de sobra para un uso práctico."),
            ("¿Cómo calculo el volumen de un huevo?", "Mide su largo y su ancho máximo, pon el ancho dos veces (ancho y alto) con la opción de medidas completas. Sale el volumen de un elipsoide parecido, con un error pequeño."),
        ],
        "relacionadas": ["volumen-cono-esfera", "area-perimetro-elipse", "casquete-esferico", "toro-volumen-superficie"],
    },
    {
        "slug": "distancia-punto-plano",
        "titulo": "Calculadora de la distancia de un punto a un plano",
        "titulo_seo": "Distancia de un punto a un plano en el espacio y pie de la perpendicular",
        "categoria": "matematicas",
        "descripcion": "Calcula la distancia de un punto a un plano Ax + By + Cz + D = 0, el pie de la perpendicular y a qué lado del plano está el punto.",
        "palabras": ["distancia punto plano", "distancia de un punto a un plano", "proyeccion de un punto sobre un plano", "pie de la perpendicular plano", "geometria en el espacio", "distancia punto plano formula"],
        "intro": "Escribe los coeficientes del plano en la forma general Ax + By + Cz + D = 0 y las tres coordenadas del punto.",
        "campos": [
            {"id": "A", "etiqueta": "Coeficiente de x del plano (A)", "valor": 2, "paso": "any"},
            {"id": "B", "etiqueta": "Coeficiente de y del plano (B)", "valor": -1, "paso": "any"},
            {"id": "C", "etiqueta": "Coeficiente de z del plano (C)", "valor": 2, "paso": "any"},
            {"id": "D", "etiqueta": "Término independiente del plano (D)", "valor": -3, "paso": "any"},
            {"id": "x0", "etiqueta": "Coordenada x del punto", "valor": 1, "paso": "any"},
            {"id": "y0", "etiqueta": "Coordenada y del punto", "valor": 2, "paso": "any"},
            {"id": "z0", "etiqueta": "Coordenada z del punto", "valor": 3, "paso": "any"},
        ],
        "calculo": r"""
var A = +v.A || 0, B = +v.B || 0, C = +v.C || 0, D = +v.D || 0, x = +v.x0 || 0, y = +v.y0 || 0, z = +v.z0 || 0;
var n2 = A * A + B * B + C * C;
if (!(n2 > 0)) return "A, B y C no pueden ser 0 a la vez: no sería un plano.";
var f = function (q) { return (Math.round(q * 1e4) / 1e4).toLocaleString("es-ES", { maximumFractionDigits: 4 }).replace("-", "−"); };
var s = A * x + B * y + C * z + D, t = s / n2, d = Math.abs(s) / Math.sqrt(n2);
var lado = Math.abs(s) < 1e-12 ? "El punto está sobre el plano" : (s > 0 ? "En el lado hacia el que apunta el vector normal (A, B, C)" : "En el lado contrario al vector normal (A, B, C)");
return [["Distancia del punto al plano", d, "num"], ["Pie de la perpendicular (proyección)", "(" + f(x - A * t) + "; " + f(y - B * t) + "; " + f(z - C * t) + ")", "texto"], ["Simétrico del punto respecto del plano", "(" + f(x - 2 * A * t) + "; " + f(y - 2 * B * t) + "; " + f(z - 2 * C * t) + ")", "texto"], ["Posición", lado, "texto"], ["Módulo del vector normal", Math.sqrt(n2), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La distancia de un punto P(x₀, y₀, z₀) a un plano Ax + By + Cz + D = 0 es la longitud del segmento perpendicular que va del punto al plano. Se calcula sustituyendo el punto en la ecuación y dividiendo por el módulo del vector normal (A, B, C):</p>
<code class="formula">d = |A·x₀ + B·y₀ + C·z₀ + D| ÷ √(A² + B² + C²)</code>
<p>El pie de la perpendicular (la proyección del punto en el plano) es P − t·(A, B, C), con t = (A·x₀ + B·y₀ + C·z₀ + D) ÷ (A² + B² + C²). El signo de ese valor indica a qué lado del plano está el punto.</p>
<h2>Ejemplo</h2>
<p>Para el punto (1, 2, 3) y el plano 2x − y + 2z − 3 = 0: al sustituir sale 2 − 2 + 6 − 3 = 3, y el módulo del vector normal es √(4 + 1 + 4) = 3. La distancia es 3 ÷ 3 = <strong>1</strong>. Con t = 3 ÷ 9 = 1/3, el pie de la perpendicular es (1 − 2/3, 2 + 1/3, 3 − 2/3) ≈ <strong>(0,3333; 2,3333; 2,3333)</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Una distancia 0 significa que el punto está en el plano. Si tienes el plano dado por tres puntos, saca antes su ecuación general con la calculadora de la ecuación del plano. La distancia sale en las mismas unidades que las coordenadas.</p>
""",
        "faq": [
            ("¿Y si el plano no está en forma general?", "Pasa todos los términos a un lado: por ejemplo, z = 2x + 1 se escribe 2x + 0y − z + 1 = 0, así que A = 2, B = 0, C = −1 y D = 1."),
            ("¿Cómo sé si dos puntos están al mismo lado del plano?", "Sustituye los dos en Ax + By + Cz + D: si los resultados tienen el mismo signo, están al mismo lado."),
            ("¿Cómo calculo la distancia entre dos planos paralelos?", "Toma cualquier punto de uno de ellos y calcula su distancia al otro plano."),
        ],
        "relacionadas": ["ecuacion-plano-tres-puntos", "distancia-punto-recta", "producto-vectorial", "distancia-entre-dos-puntos"],
    },
    {
        "slug": "area-segmento-circular",
        "titulo": "Calculadora del área de un segmento circular",
        "titulo_seo": "Área de un segmento circular con el radio y la cuerda, la flecha o ambas",
        "categoria": "matematicas",
        "descripcion": "Calcula el área de un segmento circular con el radio y la cuerda, el radio y la flecha, o la cuerda y la flecha, y el ángulo y el arco.",
        "palabras": ["area segmento circular", "segmento circular cuerda flecha", "area de un segmento de circulo", "flecha de un arco", "area arco cuerda", "segmento circular formula"],
        "intro": "Un segmento circular es la parte del círculo que queda entre una cuerda y su arco. Elige los dos datos que tienes: el radio, la cuerda (el ancho en recto) o la flecha (la altura del arco sobre la cuerda).",
        "campos": [
            {"id": "modo", "etiqueta": "Datos que tienes", "tipo": "opciones", "valor": "rc", "opciones": [("rc", "Radio y cuerda"), ("rh", "Radio y flecha"), ("ch", "Cuerda y flecha")]},
            {"id": "p", "etiqueta": "Radio", "valor": 10, "paso": "any", "min": 0, "segun": {"modo": {"rc": "Radio", "rh": "Radio", "ch": "Cuerda"}}},
            {"id": "q", "etiqueta": "Cuerda", "valor": 10, "paso": "any", "min": 0, "segun": {"modo": {"rc": "Cuerda", "rh": "Flecha (altura del arco)", "ch": "Flecha (altura del arco)"}}},
        ],
        "calculo": r"""
var p = +v.p, q = +v.q, r, h;
if (!(p > 0) || !(q > 0)) return "Pon los dos datos, mayores que 0.";
if (v.modo === "rc") { if (q > 2 * p) return "La cuerda no puede ser mayor que el diámetro (2 × radio)."; r = p; h = r - Math.sqrt(r * r - q * q / 4); }
else if (v.modo === "rh") { if (q > 2 * p) return "La flecha no puede ser mayor que el diámetro (2 × radio)."; r = p; h = q; }
else { r = (p * p / 4 + q * q) / (2 * q); h = q; }
var t = 2 * Math.acos((r - h) / r), A = r * r / 2 * (t - Math.sin(t)), c = 2 * Math.sqrt(Math.max(0, h * (2 * r - h)));
return [["Área del segmento circular", A, "num"], ["Área del resto del círculo", Math.PI * r * r - A, "num"], ["Ángulo central (°)", t * 180 / Math.PI, "num"], ["Longitud del arco", r * t, "num"], ["Radio", r, "num"], ["Cuerda", c, "num"], ["Flecha", h, "num"], ["Porcentaje del círculo", A / (Math.PI * r * r) * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El área del segmento es la del sector circular menos la del triángulo que forman los dos radios y la cuerda. Con el ángulo central θ en radianes:</p>
<code class="formula">área = r² ÷ 2 × (θ − sen θ)</code>
<p>El ángulo sale de la flecha h (la altura del arco sobre la cuerda): θ = 2·arccos((r − h) ÷ r). Si tienes la cuerda c en lugar de la flecha, h = r − √(r² − c²/4), que corresponde al segmento menor. Con la cuerda y la flecha, el radio es r = (c²/4 + h²) ÷ (2·h).</p>
<h2>Ejemplo</h2>
<p>Con radio 10 y cuerda 10, el ángulo central es 60° (θ ≈ 1,0472 rad) y la flecha, 10 − √75 ≈ 1,34. El área es 50 × (1,0472 − 0,8660) ≈ <strong>9,06</strong>, un 2,9 % del círculo, y el arco mide 10 × 1,0472 ≈ 10,47.</p>
<h2>Cómo interpretarlo</h2>
<p>Con una flecha mayor que el radio, el segmento es el mayor (más de medio círculo). Con la cuerda y la flecha se puede calcular el área de un arco de ventana, de un ojo de puente o del líquido en un depósito cilíndrico tumbado. Las unidades del área son las de las medidas al cuadrado.</p>
""",
        "faq": [
            ("¿Qué es la flecha de un arco?", "La distancia máxima entre la cuerda y el arco, medida en perpendicular desde el centro de la cuerda. También se llama sagita."),
            ("¿Y si quiero el segmento mayor?", "Con el radio y la cuerda te damos el menor y, en «resto del círculo», el mayor. Con la flecha, pon una flecha mayor que el radio."),
            ("¿Cómo saco el radio de un arco que he medido?", "Mide la cuerda y la flecha y elige esa opción: el radio sale de r = (c²/4 + h²) ÷ (2·h)."),
        ],
        "relacionadas": ["arco-sector-circular", "area-corona-circular", "circunferencia-tres-puntos", "area-figuras"],
    },
    {
        "slug": "interseccion-recta-circunferencia",
        "titulo": "Calculadora de los puntos de corte de una recta y una circunferencia",
        "titulo_seo": "Intersección de una recta y una circunferencia: secante, tangente o exterior",
        "categoria": "matematicas",
        "descripcion": "Calcula los puntos de corte de una recta y una circunferencia, si la recta es secante, tangente o exterior, y la longitud de la cuerda.",
        "palabras": ["interseccion recta circunferencia", "puntos de corte recta circunferencia", "posicion relativa recta circunferencia", "recta tangente secante exterior", "corte recta y circulo"],
        "intro": "Escribe el centro y el radio de la circunferencia, y la recta en forma explícita (y = m·x + n) o general (Ax + By + C = 0).",
        "campos": [
            {"id": "a", "etiqueta": "Coordenada x del centro", "valor": 0, "paso": "any"},
            {"id": "b", "etiqueta": "Coordenada y del centro", "valor": 0, "paso": "any"},
            {"id": "r", "etiqueta": "Radio de la circunferencia", "valor": 5, "paso": "any", "min": 0},
            {"id": "forma", "etiqueta": "Forma de la recta", "tipo": "opciones", "valor": "exp", "opciones": [("exp", "y = m·x + n"), ("gen", "A·x + B·y + C = 0")]},
            {"id": "A", "etiqueta": "Pendiente (m)", "valor": 1, "paso": "any", "segun": {"forma": {"exp": "Pendiente (m)", "gen": "Coeficiente de x (A)"}}},
            {"id": "B", "etiqueta": "Ordenada en el origen (n)", "valor": 1, "paso": "any", "segun": {"forma": {"exp": "Ordenada en el origen (n)", "gen": "Coeficiente de y (B)"}}},
            {"id": "C", "etiqueta": "Término independiente (C)", "valor": 0, "paso": "any", "segun": {"forma": {"exp": None, "gen": "Término independiente (C)"}}},
        ],
        "calculo": r"""
var a = +v.a || 0, b = +v.b || 0, r = +v.r, A, B, C;
if (!(r > 0)) return "El radio tiene que ser mayor que 0.";
if (v.forma === "gen") { A = +v.A || 0; B = +v.B || 0; C = +v.C || 0; } else { A = +v.A || 0; B = -1; C = +v.B || 0; }
var n2 = A * A + B * B;
if (!(n2 > 0)) return "A y B no pueden ser 0 a la vez: no sería una recta.";
var f = function (x) { return (Math.round(x * 1e4) / 1e4).toLocaleString("es-ES", { maximumFractionDigits: 4 }).replace("-", "−"); };
var s = A * a + B * b + C, d = Math.abs(s) / Math.sqrt(n2), fx = a - A * s / n2, fy = b - B * s / n2;
var res = [["Distancia del centro a la recta", d, "num"]];
if (d > r * (1 + 1e-9)) { res.unshift(["Posición", "Exterior: la recta no corta la circunferencia", "texto"]); res.push(["Punto de la recta más cercano al centro", "(" + f(fx) + "; " + f(fy) + ")", "texto"], ["Separación entre la recta y la circunferencia", d - r, "num"]); return res; }
if (Math.abs(d - r) <= r * 1e-9) { res.unshift(["Posición", "Tangente: la toca en un solo punto", "texto"], ["Punto de tangencia", "(" + f(fx) + "; " + f(fy) + ")", "texto"]); return res; }
var k = Math.sqrt(r * r - d * d) / Math.sqrt(n2), ux = -B * k, uy = A * k;
res.unshift(["Posición", "Secante: la corta en dos puntos", "texto"], ["Punto de corte 1", "(" + f(fx + ux) + "; " + f(fy + uy) + ")", "texto"], ["Punto de corte 2", "(" + f(fx - ux) + "; " + f(fy - uy) + ")", "texto"]);
res.push(["Longitud de la cuerda", 2 * Math.sqrt(r * r - d * d), "num"], ["Punto medio de la cuerda", "(" + f(fx) + "; " + f(fy) + ")", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se mide la distancia d del centro (a, b) a la recta Ax + By + C = 0 (una recta y = m·x + n equivale a m·x − y + n = 0):</p>
<code class="formula">d = |A·a + B·b + C| ÷ √(A² + B²)</code>
<p>Si d es mayor que el radio, la recta es <strong>exterior</strong>; si es igual, <strong>tangente</strong>, y si es menor, <strong>secante</strong>. En ese caso, los dos puntos de corte están a ambos lados del pie de la perpendicular desde el centro, a una distancia √(r² − d²) a lo largo de la recta. Es lo mismo que resolver el sistema que forman las dos ecuaciones.</p>
<h2>Ejemplo</h2>
<p>Para la circunferencia de centro (0, 0) y radio 5 y la recta y = x + 1: al sustituir, x² + (x + 1)² = 25, es decir, x² + x − 12 = 0, con soluciones x = 3 y x = −4. Los puntos de corte son <strong>(3, 4)</strong> y <strong>(−4, −3)</strong>. La distancia del centro a la recta es 1 ÷ √2 ≈ 0,707 y la cuerda mide 2 × √(25 − 0,5) ≈ 9,90.</p>
<h2>Cómo interpretarlo</h2>
<p>Los resultados se redondean a cuatro decimales. Si la recta es vertical (x = k), usa la forma general con A = 1, B = 0 y C = −k. Si tienes la circunferencia como x² + y² + Dx + Ey + F = 0, el centro es (−D/2, −E/2) y el radio, √(D²/4 + E²/4 − F).</p>
""",
        "faq": [
            ("¿Cómo escribo una recta vertical?", "Con la forma general: x = 4 es 1·x + 0·y − 4 = 0, así que A = 1, B = 0 y C = −4."),
            ("¿Qué significa que la recta sea tangente?", "Que solo toca la circunferencia en un punto, y en ese punto es perpendicular al radio."),
            ("¿Para qué sirve la longitud de la cuerda?", "Es la distancia entre los dos puntos de corte, el trozo de recta que queda dentro del círculo."),
        ],
        "relacionadas": ["ecuacion-circunferencia", "distancia-punto-recta", "interseccion-dos-rectas", "ecuacion-segundo-grado"],
    },
    {
        "slug": "angulo-entre-planos",
        "titulo": "Calculadora del ángulo entre dos planos o entre una recta y un plano",
        "titulo_seo": "Ángulo entre dos planos y ángulo entre una recta y un plano en el espacio",
        "categoria": "matematicas",
        "descripcion": "Calcula el ángulo entre dos planos con sus vectores normales, o entre una recta y un plano, y dice si son paralelos o perpendiculares.",
        "palabras": ["angulo entre dos planos", "angulo entre recta y plano", "angulo entre planos formula", "planos perpendiculares", "recta paralela a un plano", "geometria en el espacio angulos"],
        "intro": "Elige qué quieres comparar. De cada plano Ax + By + Cz + D = 0 solo hacen falta A, B y C (su vector normal); de la recta, su vector director.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "pp", "opciones": [("pp", "Ángulo entre dos planos"), ("rp", "Ángulo entre una recta y un plano")]},
            {"id": "a1", "etiqueta": "A del primer plano", "valor": 1, "paso": "any", "segun": {"modo": {"pp": "A del primer plano", "rp": "Componente x del vector director de la recta"}}},
            {"id": "b1", "etiqueta": "B del primer plano", "valor": 1, "paso": "any", "segun": {"modo": {"pp": "B del primer plano", "rp": "Componente y del vector director de la recta"}}},
            {"id": "c1", "etiqueta": "C del primer plano", "valor": 1, "paso": "any", "segun": {"modo": {"pp": "C del primer plano", "rp": "Componente z del vector director de la recta"}}},
            {"id": "a2", "etiqueta": "A del segundo plano", "valor": 2, "paso": "any", "segun": {"modo": {"pp": "A del segundo plano", "rp": "A del plano"}}},
            {"id": "b2", "etiqueta": "B del segundo plano", "valor": -1, "paso": "any", "segun": {"modo": {"pp": "B del segundo plano", "rp": "B del plano"}}},
            {"id": "c2", "etiqueta": "C del segundo plano", "valor": 1, "paso": "any", "segun": {"modo": {"pp": "C del segundo plano", "rp": "C del plano"}}},
        ],
        "calculo": r"""
var p = [+v.a1 || 0, +v.b1 || 0, +v.c1 || 0], q = [+v.a2 || 0, +v.b2 || 0, +v.c2 || 0];
var m1 = Math.sqrt(p[0] * p[0] + p[1] * p[1] + p[2] * p[2]), m2 = Math.sqrt(q[0] * q[0] + q[1] * q[1] + q[2] * q[2]);
var rp = v.modo === "rp";
if (!(m1 > 0)) return rp ? "El vector director de la recta no puede ser (0, 0, 0)." : "A, B y C del primer plano no pueden ser 0 a la vez.";
if (!(m2 > 0)) return "A, B y C del " + (rp ? "plano" : "segundo plano") + " no pueden ser 0 a la vez.";
var pe = p[0] * q[0] + p[1] * q[1] + p[2] * q[2], k = Math.min(1, Math.abs(pe) / (m1 * m2));
var ang = (rp ? Math.asin(k) : Math.acos(k)) * 180 / Math.PI;
var cx = [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]], par = Math.sqrt(cx[0] * cx[0] + cx[1] * cx[1] + cx[2] * cx[2]) < 1e-9 * m1 * m2, perp = Math.abs(pe) < 1e-9 * m1 * m2;
var pos;
if (rp) pos = perp ? "La recta es paralela al plano (o está contenida en él)" : (par ? "La recta es perpendicular al plano" : "La recta corta al plano de forma oblicua");
else pos = par ? "Los planos son paralelos (o el mismo plano)" : (perp ? "Los planos son perpendiculares" : "Los planos se cortan de forma oblicua");
var g = Math.floor(ang + 1e-9), mi = Math.floor((ang - g) * 60 + 1e-9), s = Math.round(((ang - g) * 60 - mi) * 60);
if (s === 60) { s = 0; mi++; } if (mi === 60) { mi = 0; g++; }
return [["Ángulo (grados)", ang, "num"], ["Ángulo en grados, minutos y segundos", g + "° " + mi + "′ " + s + "″", "texto"], ["Ángulo (radianes)", ang * Math.PI / 180, "num"], ["Posición", pos, "texto"], ["Producto escalar de los vectores", pe, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ángulo entre dos planos es el ángulo agudo que forman sus vectores normales n₁ = (A₁, B₁, C₁) y n₂ = (A₂, B₂, C₂). Se saca del producto escalar:</p>
<code class="formula">cos α = |n₁ · n₂| ÷ (|n₁| × |n₂|)</code>
<p>Entre una recta de vector director u y un plano de normal n, el ángulo es el complementario del que forman u y n, así que se usa el seno:</p>
<code class="formula">sen α = |u · n| ÷ (|u| × |n|)</code>
<p>Si el producto escalar es 0, los planos son perpendiculares (o la recta es paralela al plano). Si los vectores son proporcionales, los planos son paralelos (o la recta es perpendicular al plano).</p>
<h2>Ejemplo</h2>
<p>Para los planos x + y + z = 0 y 2x − y + z = 5: n₁ · n₂ = 2 − 1 + 1 = 2, |n₁| = √3 y |n₂| = √6. Entonces cos α = 2 ÷ √18 ≈ 0,4714 y α ≈ <strong>61,87°</strong>. Para la recta de dirección (1, 2, 2) y el plano x + y + z = 0: sen α = 5 ÷ (3 × √3) ≈ 0,9623, así que α ≈ <strong>74,21°</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado siempre está entre 0° y 90°, porque se toma el ángulo agudo. El término D de los planos no influye en el ángulo: solo mueve el plano sin girarlo. Si tienes la recta como dos puntos, su vector director es la resta de uno menos el otro.</p>
""",
        "faq": [
            ("¿Por qué no me pide el término D?", "Porque D solo desplaza el plano en paralelo; el ángulo depende únicamente de su orientación, que la da el vector normal (A, B, C)."),
            ("¿Cómo saco el vector director de una recta?", "Si la tienes en forma continua (x − x₀)/u₁ = (y − y₀)/u₂ = (z − z₀)/u₃, es (u₁, u₂, u₃). Si tienes dos puntos, réstalos."),
            ("¿Qué significa un ángulo de 0° entre recta y plano?", "Que la recta es paralela al plano o está contenida en él: no lo atraviesa."),
        ],
        "relacionadas": ["angulo-entre-dos-rectas", "producto-escalar-vectores", "distancia-punto-plano", "ecuacion-plano-tres-puntos"],
    },
]

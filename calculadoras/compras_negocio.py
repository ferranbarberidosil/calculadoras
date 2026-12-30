CALCULADORAS = [
    {
        "slug": "iva",
        "titulo": "Calculadora de IVA",
        "titulo_seo": "Calculadora de IVA: añadir o quitar el IVA de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Añade o quita el IVA de un precio al instante. Funciona con el 21 %, 10 %, 4 % o cualquier otro tipo de IVA.",
        "palabras": ["iva", "impuesto", "precio sin iva", "base imponible", "21"],
        "intro": "Elige si quieres sumar el IVA a una base o sacar la base de un precio con IVA incluido.",
        "campos": [
            {"id": "importe", "etiqueta": "Importe", "valor": 100, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "tipo", "etiqueta": "Tipo de IVA", "valor": 21, "unidad": "%", "min": 0, "paso": 1, "ayuda": "En España: 21 % general, 10 % reducido y 4 % superreducido."},
            {"id": "modo", "etiqueta": "¿Qué quieres hacer?", "tipo": "opciones", "valor": "sumar",
             "opciones": [("sumar", "Añadir IVA (el importe es sin IVA)"), ("quitar", "Quitar IVA (el importe ya lleva IVA)")]},
        ],
        "calculo": r"""
var t = v.tipo / 100, base, total;
if (v.modo === "quitar") { total = v.importe; base = total / (1 + t); } else { base = v.importe; total = base * (1 + t); }
return [[v.modo === "quitar" ? "Precio sin IVA" : "Precio con IVA", v.modo === "quitar" ? base : total, "eur"], ["Base imponible", base, "eur"], ["Cuota de IVA", total - base, "eur"], ["Total con IVA", total, "eur"]];
""",
        "explicacion": """
<h2>Cómo calcular el IVA</h2>
<p><strong>Añadir IVA:</strong> multiplica la base por 1 más el tipo. Con el 21 %: base × 1,21.</p>
<p><strong>Quitar IVA:</strong> divide el precio final entre 1 más el tipo. Con el 21 %: precio ÷ 1,21. Un error frecuente es restar el 21 % del precio final, lo que da una base demasiado baja.</p>
<code class="formula">Total = Base · (1 + IVA) · Base = Total / (1 + IVA)</code>
<h2>Ejemplos resueltos</h2>
<table><tr><th>Caso</th><th>Cálculo</th><th>Resultado</th></tr>
<tr><td>Añadir el 21 % a 100 €</td><td>100 × 1,21</td><td>121 € (IVA: 21 €)</td></tr>
<tr><td>Quitar el 21 % a 121 €</td><td>121 ÷ 1,21</td><td>Base de 100 € (IVA: 21 €)</td></tr>
<tr><td>Quitar el 21 % a 59,90 €</td><td>59,90 ÷ 1,21</td><td>Base de 49,50 € (IVA: 10,40 €)</td></tr>
<tr><td>Añadir el 10 % a 50 €</td><td>50 × 1,10</td><td>55 € (IVA: 5 €)</td></tr>
</table>
<p>Fíjate en el tercer caso: si restaras el 21 % a 59,90 € te saldría una base de 47,32 €, casi 2,20 € menos de la real.</p>
""",
        "faq": [
            ("¿Por qué no se resta simplemente el 21 %?", "Porque el 21 % se calcula sobre la base, no sobre el total. Si el total es 121 €, la base es 100 € y el IVA 21 €; restar el 21 % de 121 daría 95,59 €, que es incorrecto."),
            ("¿Qué productos llevan IVA reducido?", "Depende de la normativa vigente. En general, alimentos básicos, libros y medicamentos llevan tipos reducidos. Consulta la web de la Agencia Tributaria para tu caso."),
            ('¿El IVA se calcula antes o después del descuento?', 'Después. Si en la factura se aplica un descuento, el IVA se calcula sobre el importe ya rebajado, que es la base imponible.'),
            ('¿Cómo se calcula el IVA de una factura con productos a distintos tipos?', 'Se suman por separado las bases de cada tipo (por ejemplo, todo lo que va al 21 % y todo lo que va al 10 %), se aplica a cada suma su tipo y al final se suman las cuotas de IVA y las bases.'),
        ],
        "relacionadas": ["descuento", "margen-beneficio", "porcentaje"],
    },
    {
        "slug": "descuento",
        "titulo": "Calculadora de descuentos",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el precio final con descuento y cuánto te ahorras. También para descuentos dobles como un 20 % más un 10 % extra.",
        "palabras": ["rebajas", "oferta", "precio rebajado", "black friday"],
        "intro": "Pon el precio original y el descuento. Si hay un segundo descuento encima, añádelo también.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio original", "valor": 80, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "d1", "etiqueta": "Descuento", "valor": 20, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "d2", "etiqueta": "Descuento adicional (opcional)", "valor": 0, "unidad": "%", "min": 0, "max": 100, "paso": 1},
        ],
        "calculo": r"""
var final = v.precio * (1 - v.d1 / 100) * (1 - v.d2 / 100);
return [["Precio final", final, "eur"], ["Te ahorras", v.precio - final, "eur"], ["Descuento total real", v.precio > 0 ? (1 - final / v.precio) * 100 : 0, "pct"]];
""",
        "explicacion": """
<h2>Cómo se aplica un descuento</h2>
<p>El precio final es el precio original por (1 − descuento). Cuando hay dos descuentos seguidos, el segundo se aplica sobre el precio ya rebajado, no sobre el original. Por eso un 20 % + 10 % no es un 30 %, sino un 28 %.</p>
<code class="formula">Precio final = Precio · (1 − d1) · (1 − d2)</code>
<h2>Ejemplos resueltos</h2>
<table><tr><th>Caso</th><th>Cálculo</th><th>Resultado</th></tr>
<tr><td>80 € con un 25 % de descuento</td><td>80 × 0,75</td><td>60 € (ahorras 20 €)</td></tr>
<tr><td>Precio original si pagas 80 € tras un 20 %</td><td>80 ÷ 0,80</td><td>100 €</td></tr>
<tr><td>Descuento aplicado si 50 € se quedan en 35 €</td><td>(1 − 35 ÷ 50) × 100</td><td>30 %</td></tr>
</table>
""",
        "faq": [
            ("¿Un 50 % + 20 % es un 70 %?", "No: es un 60 %. Tras el 50 % el producto vale la mitad, y el 20 % se aplica sobre esa mitad."),
            ('¿Cómo sé el precio original si solo conozco el precio rebajado?', 'Divide el precio rebajado entre (1 − descuento). Si pagas 80 € con un 20 % de descuento, el precio original era 80 ÷ 0,80 = 100 €.'),
            ('¿Qué es mejor, un 3x2 o un 30 % de descuento?', 'Si de verdad necesitas las tres unidades, el 3x2 equivale a un 33,3 % de descuento y es algo mejor. Si solo querías una o dos, el 30 % sale más barato.'),
            ('¿Cómo calculo qué porcentaje me han descontado?', 'Divide el precio final entre el original, réstale ese número a 1 y multiplica por 100. De 50 € a 35 € hay un 30 % de descuento.'),
        ],
        "relacionadas": ["porcentaje", "iva"],
    },
    {
        "slug": "porcentaje",
        "titulo": "Calculadora de porcentajes",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el porcentaje de una cantidad y qué porcentaje es un número de otro. Rápido y sin fórmulas.",
        "palabras": ["tanto por ciento", "porcentaje de", "calcular porcentaje"],
        "intro": "Escribe un porcentaje y una cantidad: te decimos cuánto es, y también qué porcentaje representa el primer número sobre el segundo.",
        "campos": [
            {"id": "a", "etiqueta": "Número A", "valor": 15, "paso": "any"},
            {"id": "b", "etiqueta": "Número B", "valor": 200, "paso": "any"},
        ],
        "calculo": r"""
return [["El A % de B es", v.a / 100 * v.b, "num"], ["A es este % de B", v.b !== 0 ? v.a / v.b * 100 : NaN, "pct"], ["B más el A %", v.b * (1 + v.a / 100), "num"], ["B menos el A %", v.b * (1 - v.a / 100), "num"]];
""",
        "explicacion": """
<h2>Las operaciones con porcentajes más comunes</h2>
<p><strong>El A % de B:</strong> A ÷ 100 × B. Por ejemplo, el 15 % de 200 es 30.</p>
<p><strong>Qué porcentaje es A de B:</strong> A ÷ B × 100. Por ejemplo, 15 es el 7,5 % de 200.</p>
<p><strong>Sumar o restar un porcentaje:</strong> B × (1 ± A ÷ 100).</p>
<h2>Más ejemplos útiles</h2>
<p><strong>Variación porcentual:</strong> (nuevo − anterior) ÷ anterior × 100. Si algo pasa de 50 € a 60 €, sube un 20 %; si baja de 60 € a 50 €, baja un 16,67 %, porque la base es distinta.</p>
<p><strong>Subidas y bajadas seguidas:</strong> subir un 20 % y luego bajar un 20 % no deja el precio igual: 100 → 120 → 96.</p>
<code class="formula">Variación = (nuevo − anterior) / anterior × 100</code>
""",
        "faq": [
            ("¿Cómo calculo un porcentaje de cabeza?", "Calcula el 10 % moviendo la coma un lugar a la izquierda y ajusta desde ahí: el 15 % es el 10 % más la mitad del 10 %."),
            ('¿Qué diferencia hay entre puntos porcentuales y porcentaje?', 'Si un tipo pasa del 5 % al 7 %, ha subido 2 puntos porcentuales, pero en porcentaje ha subido un 40 % (2 ÷ 5 × 100).'),
            ('¿Cómo calculo el aumento porcentual entre dos cantidades?', 'Resta la cantidad anterior a la nueva, divide el resultado entre la anterior y multiplica por 100. De 80 a 100 hay un aumento del 25 %.'),
            ('¿Cómo saco el total si sé una parte y su porcentaje?', 'Divide la parte entre el porcentaje y multiplica por 100. Si 30 es el 15 % de algo, el total es 30 ÷ 15 × 100 = 200.'),
        ],
        "relacionadas": ["variacion-porcentual", "descuento"],
    },
    {
        "slug": "variacion-porcentual",
        "titulo": "Calculadora de variación porcentual",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el porcentaje de aumento o disminución entre dos valores: precios, ventas, visitas o cualquier dato.",
        "palabras": ["incremento", "aumento porcentual", "crecimiento", "diferencia porcentual"],
        "intro": "Pon el valor inicial y el final para saber cuánto ha subido o bajado en porcentaje.",
        "campos": [
            {"id": "inicial", "etiqueta": "Valor inicial", "valor": 80, "paso": "any"},
            {"id": "final", "etiqueta": "Valor final", "valor": 100, "paso": "any"},
        ],
        "calculo": r"""
if (v.inicial === 0) return "El valor inicial no puede ser 0.";
var p = (v.final - v.inicial) / Math.abs(v.inicial) * 100;
return [[p >= 0 ? "Aumento" : "Disminución", Math.abs(p), "pct"], ["Diferencia", v.final - v.inicial, "num"], ["El final es este % del inicial", v.final / v.inicial * 100, "pct"]];
""",
        "explicacion": """
<h2>Fórmula de la variación porcentual</h2>
<code class="formula">Variación = (Final − Inicial) / Inicial · 100</code>
<p>Ojo: subir un 25 % y luego bajar un 25 % no te deja igual. De 80 a 100 es un +25 %, pero de 100 a 80 es un −20 %, porque cada porcentaje se calcula sobre un valor de partida distinto.</p>
""",
        "faq": [
            ("¿Y si el resultado es negativo?", "Significa que el valor ha bajado. La calculadora lo muestra como disminución."),
        ],
        "relacionadas": ["porcentaje", "rentabilidad-inversion"],
    },
    {
        "slug": "margen-beneficio",
        "titulo": "Calculadora de margen de beneficio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el margen de beneficio y el markup a partir del coste y el precio de venta, o el precio para lograr un margen.",
        "palabras": ["margen", "markup", "precio de venta", "beneficio", "negocio"],
        "intro": "Pon lo que te cuesta un producto y el precio al que lo vendes. Te damos el margen y el beneficio, y el precio que necesitarías para el margen que buscas.",
        "campos": [
            {"id": "coste", "etiqueta": "Coste del producto", "valor": 30, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "venta", "etiqueta": "Precio de venta (sin IVA)", "valor": 50, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "objetivo", "etiqueta": "Margen que te gustaría tener", "valor": 50, "unidad": "%", "min": 0, "max": 99, "paso": 1},
        ],
        "calculo": r"""
if (v.venta <= 0) return "El precio de venta tiene que ser mayor que 0.";
var b = v.venta - v.coste;
return [["Margen de beneficio", b / v.venta * 100, "pct"], ["Beneficio por unidad", b, "eur"], ["Markup (sobre el coste)", v.coste > 0 ? b / v.coste * 100 : NaN, "pct"], ["Precio para el margen deseado", v.coste / (1 - v.objetivo / 100), "eur"]];
""",
        "explicacion": """
<h2>Margen y markup no son lo mismo</h2>
<p>El <strong>margen</strong> es el beneficio dividido entre el precio de venta. El <strong>markup</strong> es el beneficio dividido entre el coste. Comprar a 30 € y vender a 50 € es un margen del 40 % pero un markup del 66,67 %.</p>
<code class="formula">Margen = (Venta − Coste) / Venta · Precio para un margen = Coste / (1 − margen)</code>
""",
        "faq": [
            ("¿Incluyo el IVA?", "No. Calcula el margen con precios sin IVA, porque el IVA no es tuyo: lo ingresas a Hacienda."),
        ],
        "relacionadas": ["punto-equilibrio", "iva"],
    },
    {
        "slug": "punto-equilibrio",
        "titulo": "Calculadora de punto de equilibrio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántas unidades necesitas vender para cubrir los costes fijos de tu negocio y cuánto facturar para no perder dinero.",
        "palabras": ["break even", "umbral de rentabilidad", "emprender"],
        "intro": "Introduce tus costes fijos mensuales, el precio de venta y el coste de cada unidad.",
        "campos": [
            {"id": "fijos", "etiqueta": "Costes fijos al mes", "valor": 3000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Alquiler, sueldos, cuota de autónomo, software…"},
            {"id": "precio", "etiqueta": "Precio de venta por unidad", "valor": 25, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "variable", "etiqueta": "Coste variable por unidad", "valor": 10, "unidad": "€", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var mc = v.precio - v.variable;
if (mc <= 0) return "El precio tiene que ser mayor que el coste por unidad: si no, cada venta pierde dinero.";
var u = v.fijos / mc;
return [["Unidades al mes para no perder", Math.ceil(u), "int"], ["Facturación mínima al mes", Math.ceil(u) * v.precio, "eur"], ["Margen de contribución por unidad", mc, "eur"], ["Unidades al día (30 días)", u / 30, "num"]];
""",
        "explicacion": """
<h2>Qué es el punto de equilibrio</h2>
<p>Es el número de ventas a partir del cual tu negocio deja de perder dinero. Cada unidad vendida aporta su margen de contribución (precio menos coste variable) para pagar los costes fijos.</p>
<code class="formula">Unidades = Costes fijos / (Precio − Coste variable)</code>
""",
        "faq": [
            ("¿Qué son los costes variables?", "Los que aumentan con cada venta: materia prima, envío, comisiones de pago, etc."),
        ],
        "relacionadas": ["margen-beneficio"],
    },
    {
        "slug": "precio-por-kilo",
        "titulo": "Calculadora de precio por kilo",
        "titulo_seo": "Calculadora de precio por kilo: compara qué producto sale más barato",
        "categoria": "compras-y-negocio",
        "descripcion": "Compara dos productos por su precio por kilo o por litro y descubre cuál sale más barato y cuánto ahorras.",
        "palabras": ["precio por litro", "comparar precios", "supermercado", "oferta"],
        "intro": "Pon el precio y el peso (o el volumen) de dos productos. Te decimos cuál sale más barato de verdad.",
        "campos": [
            {"id": "p1", "etiqueta": "Precio del producto A", "valor": 2.49, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "g1", "etiqueta": "Peso o volumen del producto A", "valor": 750, "unidad": "g o ml", "min": 0, "paso": 1},
            {"id": "p2", "etiqueta": "Precio del producto B", "valor": 3.19, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "g2", "etiqueta": "Peso o volumen del producto B", "valor": 1000, "unidad": "g o ml", "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (v.g1 <= 0 || v.g2 <= 0) return "Pon el peso o volumen de los dos productos.";
var k1 = v.p1 / v.g1 * 1000, k2 = v.p2 / v.g2 * 1000;
var mejor = k1 === k2 ? "Salen igual" : (k1 < k2 ? "El producto A" : "El producto B");
var dif = Math.abs(k1 - k2) / Math.max(k1, k2) * 100;
return [["Sale más barato", mejor, "texto"], ["Precio por kg o litro de A", k1, "eur"], ["Precio por kg o litro de B", k2, "eur"], ["Diferencia", dif, "pct"]];
""",
        "explicacion": """
<h2>Por qué comparar el precio por kilo</h2>
<p>Los envases grandes no siempre son los más baratos, y las ofertas de tipo "3x2" o los formatos raros despistan. Dividir el precio entre el peso permite comparar de verdad.</p>
<code class="formula">Precio por kg = precio / gramos × 1.000</code>
<p>En España, los supermercados están obligados a mostrar el precio por unidad de medida en la etiqueta, pero a veces la letra es muy pequeña.</p>
""",
        "faq": [
            ("¿Sirve para líquidos?", "Sí: pon los mililitros en lugar de los gramos y el resultado será el precio por litro."),
        ],
        "relacionadas": ["descuento", "porcentaje"],
    },
{
        "slug": "precio-con-iva-mexico",
        "titulo": "Calculadora de IVA en México (16 % y 8 %)",
        "titulo_seo": "Calcular IVA en México: agregar o quitar el 16 % (o el 8 % fronterizo)",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de México: agrega el 16 % a un precio o desglosa el IVA de un precio con IVA incluido. También con la tasa del 8 % de la frontera.",
        "palabras": ["iva mexico", "16 por ciento", "sacar iva", "precio con iva", "desglosar iva", "sat", "iva frontera", "8%"],
        "intro": "Escribe el importe en pesos, elige si ya lleva IVA o no y la tasa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Importe", "valor": 1000, "min": 0, "paso": "any", "unidad": "MXN"},
            {"id": "modo", "etiqueta": "El importe es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin IVA (quiero agregarlo)"), ("con", "Con IVA incluido (quiero desglosarlo)")]},
            {"id": "t", "etiqueta": "Tasa de IVA", "tipo": "opciones", "valor": 16, "opciones": [(16, "16 % (tasa general)"), (8, "8 % (región fronteriza norte o sur, con estímulo fiscal)"), (0, "0 % (alimentos y medicinas, entre otros)")]},
        ],
        "calculo": r"""
var p = function (x) { return "$" + x.toLocaleString("es-MX", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " MXN"; };
var base = v.modo === "sin" ? v.x : v.x / (1 + v.t / 100), iva = base * v.t / 100;
return [[v.modo === "sin" ? "Precio con IVA" : "Precio sin IVA (subtotal)", p(v.modo === "sin" ? base + iva : base), "texto"], ["IVA (" + v.t + " %)", p(iva), "texto"], ["Subtotal sin IVA", p(base), "texto"], ["Total con IVA", p(base + iva), "texto"]];
""",
        "explicacion": """
<h2>Tasas del IVA en México</h2>
<ul>
<li><strong>16 %</strong>: tasa general (artículo 1 de la Ley del IVA).</li>
<li><strong>8 %</strong>: en la región fronteriza norte y sur, los contribuyentes inscritos en el estímulo fiscal aplican un crédito del 50 % del IVA, de modo que la tasa efectiva queda en el 8 %. Según el decreto publicado en el DOF en diciembre de 2025, el estímulo está vigente hasta el 31 de diciembre de 2026; comprueba en el SAT si se ha prorrogado.</li>
<li><strong>0 %</strong>: alimentos no procesados, medicinas, agua no gaseosa y otros bienes del artículo 2-A de la ley.</li>
</ul>
<code class="formula">con IVA = subtotal × 1,16 · subtotal = total / 1,16 · IVA = total − subtotal</code>
<p>Para desglosar el IVA de un precio que ya lo incluye no se resta el 16 % del total: se divide entre 1,16. Por ejemplo, de $1,160 con IVA, el subtotal es $1,000 y el IVA, $160.</p>
<p>Fuentes: SAT (minisitio de estímulos fiscales de la región fronteriza) y Diario Oficial de la Federación, consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cómo saco el IVA de una cantidad en México?", "Si la cantidad no lleva IVA, multiplica por 0,16 para saber el IVA, o por 1,16 para el total. Si ya lo lleva, divide entre 1,16 para obtener el subtotal."),
            ("¿Cuánto es el IVA de 1000 pesos?", "160 pesos con la tasa del 16 %, así que el total es 1160 pesos."),
            ("¿Quién puede cobrar el 8 % de IVA?", "Los contribuyentes con domicilio fiscal, sucursal o establecimiento en los municipios de la región fronteriza que se hayan inscrito en el estímulo ante el SAT."),
        ],
        "relacionadas": ["iva", "iva-argentina", "descuento", "margen-beneficio"],
    },
    {
        "slug": "iva-argentina",
        "titulo": "Calculadora de IVA en Argentina (21 %, 10,5 % y 27 %)",
        "titulo_seo": "Calcular IVA en Argentina: sumar o sacar el 21 %, 10,5 % o 27 %",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de Argentina: suma el 21 %, 10,5 % o 27 % a un precio neto o saca el IVA de un precio final con IVA incluido.",
        "palabras": ["iva argentina", "21%", "10,5%", "27%", "sacar iva", "precio neto", "arca", "afip", "precio final"],
        "intro": "Escribí el importe en pesos, elegí si ya incluye IVA y la alícuota que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Importe", "valor": 10000, "min": 0, "paso": "any", "unidad": "ARS"},
            {"id": "modo", "etiqueta": "El importe es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Neto, sin IVA (quiero sumarlo)"), ("con", "Final, con IVA incluido (quiero sacarlo)")]},
            {"id": "t", "etiqueta": "Alícuota de IVA", "tipo": "opciones", "valor": 21, "opciones": [(21, "21 % (general)"), (10.5, "10,5 % (reducida)"), (27, "27 % (luz, gas, agua y telecomunicaciones fuera de viviendas)")]},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + x.toLocaleString("es-AR", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var neto = v.modo === "sin" ? v.x : v.x / (1 + v.t / 100), iva = neto * v.t / 100;
return [[v.modo === "sin" ? "Precio final con IVA" : "Precio neto sin IVA", p(v.modo === "sin" ? neto + iva : neto), "texto"], ["IVA (" + String(v.t).replace(".", ",") + " %)", p(iva), "texto"], ["Neto sin IVA", p(neto), "texto"], ["Total con IVA", p(neto + iva), "texto"]];
""",
        "explicacion": """
<h2>Alícuotas del IVA en Argentina</h2>
<p>Según el artículo 28 de la Ley de Impuesto al Valor Agregado (texto actualizado consultado en argentina.gob.ar en diciembre de 2026):</p>
<ul>
<li><strong>21 %</strong>: alícuota general, la de la mayoría de bienes y servicios.</li>
<li><strong>10,5 %</strong>: alícuota reducida (la mitad de la general) para, entre otros, carnes y animales vivos, frutas, verduras y hortalizas frescas, granos, harina de trigo, pan y productos de panadería sin envasar, intereses de préstamos y transporte de pasajeros.</li>
<li><strong>27 %</strong>: venta de gas, energía eléctrica y agua por medidor, y algunos servicios de telecomunicaciones, cuando no son para una vivienda y el comprador es responsable inscripto o monotributista.</li>
</ul>
<code class="formula">final = neto × (1 + alícuota) · neto = final / (1 + alícuota)</code>
<p>Para sacar el IVA de un precio final no se resta el 21 %: se divide entre 1,21. De $ 12.100 con IVA, el neto es $ 10.000 y el IVA, $ 2.100.</p>
""",
        "faq": [
            ("¿Cómo saco el IVA del 21 % de un precio final?", "Dividí el precio entre 1,21 para obtener el neto. La diferencia entre el precio final y el neto es el IVA."),
            ("¿Qué productos tienen IVA del 10,5 %?", "Entre otros, la carne, las frutas y verduras frescas, el pan sin envasar, la harina de trigo y el transporte de pasajeros."),
            ("¿Cuándo se aplica el 27 %?", "En la luz, el gas, el agua y ciertos servicios de telecomunicaciones que no son para viviendas, cuando el cliente es responsable inscripto o monotributista."),
        ],
        "relacionadas": ["iva", "precio-con-iva-mexico", "descuento", "margen-beneficio"],
    },
{
        "slug": "iva-colombia",
        "titulo": "Calculadora de IVA en Colombia (19 % y 5 %)",
        "titulo_seo": "Calcular IVA en Colombia: sumar o sacar el 19 % (o el 5 %)",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de Colombia: suma el 19 % o el 5 % a un precio o saca el IVA de un precio que ya lo incluye. Con las tarifas del Estatuto Tributario.",
        "palabras": ["iva colombia", "19%", "5%", "sacar iva", "precio con iva", "dian", "desglosar iva", "base gravable"],
        "intro": "Escribe el valor en pesos, elige si ya incluye IVA y la tarifa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Valor", "valor": 100000, "min": 0, "paso": "any", "unidad": "COP"},
            {"id": "modo", "etiqueta": "El valor es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin IVA (quiero sumarlo)"), ("con", "Con IVA incluido (quiero sacarlo)")]},
            {"id": "t", "etiqueta": "Tarifa de IVA", "tipo": "opciones", "valor": 19, "opciones": [(19, "19 % (tarifa general)"), (5, "5 % (tarifa diferencial)"), (0, "0 % (bienes exentos)")]},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + x.toLocaleString("es-CO", { minimumFractionDigits: 0, maximumFractionDigits: 2 }); };
var base = v.modo === "sin" ? v.x : v.x / (1 + v.t / 100), iva = base * v.t / 100;
return [[v.modo === "sin" ? "Precio con IVA" : "Precio sin IVA (base gravable)", p(v.modo === "sin" ? base + iva : base), "texto"], ["IVA (" + v.t + " %)", p(iva), "texto"], ["Base sin IVA", p(base), "texto"], ["Total con IVA", p(base + iva), "texto"]];
""",
        "explicacion": """
<h2>Tarifas del IVA en Colombia</h2>
<ul>
<li><strong>19 %</strong>: tarifa general (artículo 468 del Estatuto Tributario). Es la de la mayoría de bienes y servicios.</li>
<li><strong>5 %</strong>: tarifa diferencial para los bienes y servicios del artículo 468-1 y 468-3, como algunos alimentos procesados, ciertos productos agrícolas e insumos y la vivienda nueva por encima de cierto valor. En 2026 el Decreto 1474 de 2025 intentó pasar algunos de estos bienes (licores y vinos) al 19 %, pero la Corte Constitucional lo suspendió el 29 de enero de 2026 y volvió a aplicarse el 5 %.</li>
<li><strong>0 %</strong>: bienes exentos (artículo 477), como la carne, el huevo o la leche, que no generan IVA en la venta. Los bienes excluidos (artículo 424) directamente no causan el impuesto.</li>
</ul>
<code class="formula">con IVA = base × (1 + tarifa) · base = total / (1 + tarifa)</code>
<p>Para sacar el IVA de un precio que ya lo incluye no se resta el 19 % del total: se divide entre 1,19. De $ 119.000 con IVA, la base es $ 100.000 y el IVA, $ 19.000.</p>
<p>Fuentes: Estatuto Tributario (artículos 468 y 468-1) y Concepto DIAN 4031 de 2026, consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cómo saco el IVA del 19 % de un precio?", "Divide el precio entre 1,19 para obtener la base sin IVA. La diferencia entre el precio y la base es el IVA."),
            ("¿Cuánto es el IVA de 100.000 pesos?", "19.000 pesos con la tarifa general, así que el total es 119.000 pesos."),
            ("¿Qué diferencia hay entre bienes exentos y excluidos?", "Los exentos están gravados al 0 % y quien los vende puede pedir la devolución del IVA que pagó en sus compras; los excluidos no causan IVA y no dan ese derecho."),
        ],
        "relacionadas": ["iva", "precio-con-iva-mexico", "iva-argentina", "descuento"],
    },
    {
        "slug": "precio-venta-amazon",
        "titulo": "Calculadora de precio de venta en Amazon y marketplaces",
        "titulo_seo": "Precio de venta en Amazon: comisiones, envío, IVA y margen",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula a qué precio vender en Amazon, eBay u otro marketplace para cubrir el coste, el envío, la comisión y el IVA, y ganar el margen que quieres.",
        "palabras": ["amazon", "marketplace", "comision amazon", "precio de venta", "fba", "ebay", "margen", "vender online"],
        "intro": "Escribe lo que te cuesta el producto, el envío y la comisión del marketplace, y el margen que quieres ganar.",
        "campos": [
            {"id": "coste", "etiqueta": "Coste del producto (sin IVA)", "valor": 10, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "envio", "etiqueta": "Envío y logística por unidad", "valor": 4, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "com", "etiqueta": "Comisión del marketplace", "valor": 15, "min": 0, "max": 90, "paso": "any", "unidad": "% del precio"},
            {"id": "fija", "etiqueta": "Tarifa fija por venta", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "m", "etiqueta": "Margen que quieres ganar", "valor": 20, "min": 0, "max": 90, "paso": "any", "unidad": "% del precio sin IVA"},
            {"id": "iva", "etiqueta": "IVA del producto", "tipo": "opciones", "valor": 21, "opciones": [(21, "21 % (general)"), (10, "10 % (reducido)"), (4, "4 % (superreducido)"), (0, "Sin IVA")]},
        ],
        "calculo": r"""
var i = v.iva / 100, c = v.com / 100, m = v.m / 100, F = v.coste + v.envio + v.fija;
var d = (1 - m) / (1 + i) - c;
if (d <= 0) return "Con esa comisión y ese margen no hay precio posible: baja el margen.";
var P = F / d, sin = P / (1 + i), comision = c * P, benef = sin - comision - F;
return [["Precio de venta (con IVA)", P, "eur"], ["Precio sin IVA", sin, "eur"], ["IVA que pagas a Hacienda", P - sin, "eur"], ["Comisión del marketplace", comision + v.fija, "eur"], ["Beneficio por unidad", benef, "eur"], ["Margen sobre el coste", F > 0 ? benef / (v.coste + v.envio) * 100 : 0, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En Amazon y la mayoría de marketplaces la comisión se cobra sobre el <strong>precio total que paga el cliente, IVA incluido</strong>. Por eso no basta con sumar costes y margen: hay que despejar el precio de forma que, después de quitar el IVA, la comisión, la tarifa fija, el envío y el coste, quede el margen que buscas.</p>
<code class="formula">precio = (coste + envío + tarifa fija) / [(1 − margen) / (1 + IVA) − comisión]</code>
<p>El margen se mide sobre el precio sin IVA. Por ejemplo, con un coste de 10 €, 4 € de envío, un 15 % de comisión, un 20 % de margen y un 21 % de IVA, el precio es de 27,39 €: sin IVA son 22,64 €, la comisión 4,11 € y te quedan 4,53 € de beneficio (el 20 % de 22,64 €).</p>
<p>La comisión depende de la categoría y del marketplace (en Amazon suele estar entre el 7 % y el 15 %, con mínimos por artículo). Consulta la tabla vigente de tu vendedor y añade aparte las cuotas mensuales y la publicidad.</p>
""",
        "faq": [
            ("¿La comisión de Amazon se calcula con o sin IVA?", "Sobre el precio total de venta, con el IVA incluido, y también sobre el envío que pague el cliente."),
            ("¿Qué margen es razonable en Amazon?", "Muchos vendedores buscan al menos un 15-25 % sobre el precio sin IVA para cubrir devoluciones, publicidad y cuotas mensuales."),
            ("¿Por qué no me sale el precio con un margen alto?", "Si la comisión más el margen se comen todo el precio, ninguna cifra cubre los costes. Baja el margen o busca un marketplace con menos comisión."),
        ],
        "relacionadas": ["margen-beneficio", "iva", "punto-equilibrio", "descuento"],
    },
    {
        "slug": "roi-marketing",
        "titulo": "Calculadora de ROI y ROAS de una campaña de publicidad",
        "titulo_seo": "Calcular ROI y ROAS de campañas: Google Ads, Meta y más",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ROAS, el ROI real, el coste por venta (CPA) y el ROAS mínimo para no perder dinero en una campaña de publicidad online.",
        "palabras": ["roi", "roas", "cpa", "google ads", "facebook ads", "retorno de la inversion", "publicidad", "marketing"],
        "intro": "Escribe lo que has gastado en la campaña, lo que has vendido gracias a ella y el margen bruto de tus productos.",
        "campos": [
            {"id": "inv", "etiqueta": "Inversión en publicidad", "valor": 1000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "ing", "etiqueta": "Ventas generadas por la campaña", "valor": 4000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "mg", "etiqueta": "Margen bruto de los productos", "valor": 40, "min": 0, "max": 100, "paso": "any", "unidad": "% de las ventas"},
            {"id": "n", "etiqueta": "Número de ventas (pedidos)", "valor": 50, "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (v.inv <= 0) return "Escribe cuánto has invertido en la campaña.";
var bruto = v.ing * v.mg / 100, roi = (bruto - v.inv) / v.inv * 100, r = [];
r.push(["ROAS", (v.ing / v.inv).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " (" + Math.round(v.ing / v.inv * 100) + " %)", "texto"]);
r.push(["ROI real (sobre el margen)", roi, "pct"]);
r.push(["Beneficio después de la publicidad", bruto - v.inv, "eur"]);
if (v.mg > 0) r.push(["ROAS mínimo para no perder", (100 / v.mg).toLocaleString("es-ES", { maximumFractionDigits: 2 }), "texto"]);
if (v.n > 0) { r.push(["Coste por venta (CPA)", v.inv / v.n, "eur"]); r.push(["Ticket medio", v.ing / v.n, "eur"]); }
return r;
""",
        "explicacion": """
<h2>ROAS y ROI no son lo mismo</h2>
<ul>
<li><strong>ROAS</strong> (retorno del gasto publicitario) = ventas / inversión. Un ROAS de 4 significa que por cada euro invertido has vendido cuatro.</li>
<li><strong>ROI</strong> = (margen bruto de esas ventas − inversión) / inversión. Tiene en cuenta lo que te cuesta el producto, así que dice si de verdad ganas dinero.</li>
<li><strong>ROAS mínimo</strong> = 1 / margen bruto. Con un margen del 40 %, necesitas un ROAS de 2,5 solo para cubrir la publicidad.</li>
<li><strong>CPA</strong> = inversión / número de ventas.</li>
</ul>
<code class="formula">ROAS = ventas / inversión · ROI = (ventas × margen − inversión) / inversión</code>
<p>Ejemplo: 1.000 € de inversión, 4.000 € de ventas y un margen del 40 %. El ROAS es 4, pero el margen de esas ventas es de 1.600 €, así que el beneficio es de 600 € y el ROI, del 60 %.</p>
""",
        "faq": [
            ("¿Qué es un buen ROAS?", "Depende del margen: con un margen del 50 % cualquier ROAS por encima de 2 es rentable; con un margen del 20 % necesitas más de 5."),
            ("¿Por qué mi ROAS es alto y pierdo dinero?", "Porque el ROAS no descuenta el coste del producto. Mira el ROI o compara tu ROAS con el ROAS mínimo."),
            ("¿El ROI debe incluir otros costes?", "Para ser exacto, sí: suma a la inversión las comisiones de agencia, el diseño de los anuncios y los envíos que no cobres."),
        ],
        "relacionadas": ["rentabilidad-inversion", "margen-beneficio", "punto-equilibrio", "porcentaje"],
    },
{
        "slug": "iva-peru",
        "titulo": "Calculadora de IGV en Perú (18 %)",
        "titulo_seo": "Calcular IGV en Perú: sumar o sacar el 18 % de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IGV de Perú: suma el 18 % a un valor de venta o saca el IGV de un precio que ya lo incluye. Con la tasa reducida de restaurantes MYPE.",
        "palabras": ["igv", "igv peru", "18%", "sacar igv", "precio con igv", "sunat", "valor de venta", "ipm"],
        "intro": "Escribe el importe en soles, elige si ya incluye IGV y la tasa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Importe", "valor": 100, "min": 0, "paso": "any", "unidad": "PEN"},
            {"id": "modo", "etiqueta": "El importe es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin IGV (quiero sumarlo)"), ("con", "Con IGV incluido (quiero sacarlo)")]},
            {"id": "t", "etiqueta": "Tasa", "tipo": "opciones", "valor": 18, "opciones": [(18, "18 % (16 % IGV + 2 % IPM, tasa general)"), (10.5, "10,5 % (restaurantes y hoteles MYPE, 2026)"), (0, "0 % (exonerado o inafecto)")]},
        ],
        "calculo": r"""
var p = function (x) { return "S/ " + x.toLocaleString("es-PE", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var base = v.modo === "sin" ? v.x : v.x / (1 + v.t / 100), imp = base * v.t / 100;
return [[v.modo === "sin" ? "Precio de venta con IGV" : "Valor de venta sin IGV", p(v.modo === "sin" ? base + imp : base), "texto"], ["IGV (" + String(v.t).replace(".", ",") + " %)", p(imp), "texto"], ["Valor de venta (sin IGV)", p(base), "texto"], ["Precio de venta (con IGV)", p(base + imp), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula el IGV</h2>
<p>En Perú, lo que se cobra en la factura como "IGV" es en realidad la suma de dos impuestos: el <strong>Impuesto General a las Ventas (16 %)</strong> y el <strong>Impuesto de Promoción Municipal (2 %)</strong>. Juntos dan la tasa general del <strong>18 %</strong>, que se aplica sobre el valor de venta.</p>
<code class="formula">precio con IGV = valor de venta × 1,18 · valor de venta = precio / 1,18</code>
<p>Para sacar el IGV de un precio que ya lo incluye no se resta el 18 %: se divide entre 1,18. De S/ 118 con IGV, el valor de venta es S/ 100 y el IGV, S/ 18.</p>
<p>Los restaurantes, hoteles y alojamientos turísticos que son micro o pequeñas empresas tienen una tasa reducida temporal: en 2026 es del 10,5 % (8 % de IGV y 2,5 % de IPM) y en 2027 sube al 15 %, según la Ley 32387.</p>
<p>Fuente: SUNAT, orientación tributaria sobre el IGV y la tasa reducida para restaurantes y hoteles, consultada en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cómo saco el IGV de un precio?", "Divide el precio entre 1,18 para obtener el valor de venta. La diferencia entre el precio y el valor de venta es el IGV."),
            ("¿Cuánto es el IGV de 100 soles?", "18 soles, así que el precio con IGV es de 118 soles."),
            ("¿El IGV es del 16 % o del 18 %?", "El IGV propiamente dicho es del 16 %, pero siempre se cobra junto con el IPM del 2 %, así que en la práctica se suma un 18 %."),
        ],
        "relacionadas": ["iva", "iva-colombia", "precio-con-iva-mexico", "iva-argentina"],
    },
    {
        "slug": "iva-chile",
        "titulo": "Calculadora de IVA en Chile (19 %)",
        "titulo_seo": "Calcular IVA en Chile: sumar o sacar el 19 % de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de Chile: suma el 19 % a un monto neto o saca el IVA de un precio bruto. Útil para boletas y facturas.",
        "palabras": ["iva chile", "19%", "sacar iva", "neto", "bruto", "sii", "boleta", "factura"],
        "intro": "Escribe el monto en pesos chilenos y elige si es neto (sin IVA) o bruto (con IVA).",
        "campos": [
            {"id": "x", "etiqueta": "Monto", "valor": 100000, "min": 0, "paso": "any", "unidad": "CLP"},
            {"id": "modo", "etiqueta": "El monto es", "tipo": "opciones", "valor": "neto", "opciones": [("neto", "Neto, sin IVA (quiero sumarlo)"), ("bruto", "Bruto, con IVA (quiero sacarlo)")]},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + Math.round(x).toLocaleString("es-CL"); };
var neto = v.modo === "neto" ? v.x : v.x / 1.19, iva = neto * 0.19;
return [[v.modo === "neto" ? "Total con IVA (bruto)" : "Monto neto (sin IVA)", p(v.modo === "neto" ? neto + iva : neto), "texto"], ["IVA (19 %)", p(iva), "texto"], ["Neto", p(neto), "texto"], ["Bruto", p(neto + iva), "texto"]];
""",
        "explicacion": """
<h2>El IVA en Chile</h2>
<p>El Impuesto al Valor Agregado de Chile tiene una tasa única del <strong>19 %</strong> que se aplica sobre el precio neto de la venta de bienes y de la mayoría de servicios. En las facturas se separa el neto del IVA; en las boletas el precio que ves ya es bruto.</p>
<code class="formula">bruto = neto × 1,19 · neto = bruto / 1,19 · IVA = neto × 0,19</code>
<p>Para sacar el IVA de un precio bruto no se resta el 19 %: se divide entre 1,19. De $ 119.000 brutos, el neto es $ 100.000 y el IVA, $ 19.000. Los resultados se redondean al peso, porque en Chile no se usan decimales.</p>
<p>Fuente: Servicio de Impuestos Internos (SII), preguntas frecuentes sobre el IVA (Ley 21.210), consultadas en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cómo saco el IVA de un monto bruto?", "Divide el monto entre 1,19 para obtener el neto; la diferencia es el IVA. Restar el 19 % del bruto da un resultado incorrecto."),
            ("¿Cuánto es el IVA de 100.000 pesos?", "19.000 pesos sobre un neto de 100.000, con un bruto de 119.000."),
            ("¿Hay tasas reducidas de IVA en Chile?", "No: la tasa es única del 19 %. Algunas operaciones están exentas, como ciertos servicios de salud, educación o el transporte de pasajeros."),
        ],
        "relacionadas": ["iva", "iva-peru", "iva-argentina", "iva-colombia"],
    },
    {
        "slug": "iva-ecuador",
        "titulo": "Calculadora de IVA en Ecuador (15 %)",
        "titulo_seo": "Calcular IVA en Ecuador: sumar o sacar el 15 % de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de Ecuador: suma el 15 % a un precio o saca el IVA de un valor que ya lo incluye. También con la tarifa del 5 % y del 0 %.",
        "palabras": ["iva ecuador", "15%", "sacar iva", "precio con iva", "sri", "subtotal", "tarifa 0", "factura"],
        "intro": "Escribe el valor en dólares, elige si ya incluye IVA y la tarifa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Valor", "valor": 100, "min": 0, "paso": "any", "unidad": "USD"},
            {"id": "modo", "etiqueta": "El valor es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin IVA (quiero sumarlo)"), ("con", "Con IVA incluido (quiero sacarlo)")]},
            {"id": "t", "etiqueta": "Tarifa de IVA", "tipo": "opciones", "valor": 15, "opciones": [(15, "15 % (tarifa general)"), (5, "5 % (materiales de construcción)"), (0, "0 % (bienes y servicios con tarifa cero)")]},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + x.toLocaleString("es-EC", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var base = v.modo === "sin" ? v.x : v.x / (1 + v.t / 100), iva = base * v.t / 100;
return [[v.modo === "sin" ? "Total con IVA" : "Subtotal sin IVA", p(v.modo === "sin" ? base + iva : base), "texto"], ["IVA (" + v.t + " %)", p(iva), "texto"], ["Subtotal sin IVA", p(base), "texto"], ["Total con IVA", p(base + iva), "texto"]];
""",
        "explicacion": """
<h2>Tarifas del IVA en Ecuador</h2>
<ul>
<li><strong>15 %</strong>: tarifa general desde el 1 de abril de 2024. La Ley Orgánica para Enfrentar el Conflicto Armado Interno fijó una base del 13 % y permitió al Presidente subirla hasta el 15 %; el Decreto Ejecutivo 470 la mantuvo en el 15 % y el SRI confirmó que sigue vigente en 2026.</li>
<li><strong>5 %</strong>: tarifa reducida para los materiales de construcción.</li>
<li><strong>0 %</strong>: bienes y servicios con tarifa cero, como los alimentos de primera necesidad sin procesar, las medicinas o la educación.</li>
</ul>
<code class="formula">total = subtotal × (1 + tarifa) · subtotal = total / (1 + tarifa)</code>
<p>Para sacar el IVA de un precio que ya lo incluye no se resta el 15 %: se divide entre 1,15. De $ 115 con IVA, el subtotal es $ 100 y el IVA, $ 15.</p>
<p>Fuentes: Servicio de Rentas Internas (SRI), circular NAC-DGECCGC25-00000006, y Decreto Ejecutivo 470, consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto es el IVA en Ecuador en 2026?", "La tarifa general es del 15 %, la misma que se aplica desde abril de 2024."),
            ("¿Cómo saco el IVA del 15 % de un precio?", "Divide el precio entre 1,15 para obtener el subtotal. La diferencia entre el precio y el subtotal es el IVA."),
            ("¿Cuánto es el IVA de 100 dólares?", "15 dólares, así que el total es de 115 dólares."),
        ],
        "relacionadas": ["iva", "iva-peru", "iva-colombia", "iva-chile"],
    },
    {
        "slug": "iva-uruguay",
        "titulo": "Calculadora de IVA en Uruguay (22 % y 10 %)",
        "titulo_seo": "Calcular IVA en Uruguay: sumar o sacar el 22 % o el 10 % de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de Uruguay: suma el 22 % (tasa básica) o el 10 % (tasa mínima) a un precio, o sácalo de un importe que ya lo incluye.",
        "palabras": ["iva uruguay", "22%", "10%", "tasa basica", "tasa minima", "dgi", "sacar iva", "precio con iva"],
        "intro": "Escribe el importe en pesos uruguayos, elige si ya incluye IVA y la tasa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Importe", "valor": 1000, "min": 0, "paso": "any", "unidad": "UYU"},
            {"id": "modo", "etiqueta": "El importe es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin IVA (quiero sumarlo)"), ("con", "Con IVA incluido (quiero sacarlo)")]},
            {"id": "t", "etiqueta": "Tasa de IVA", "tipo": "opciones", "valor": 22, "opciones": [(22, "22 % (tasa básica)"), (10, "10 % (tasa mínima: alimentos básicos, medicamentos, hoteles…)"), (0, "0 % (exento)")]},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + x.toLocaleString("es-UY", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var t = Number(v.t), base = v.modo === "sin" ? v.x : v.x / (1 + t / 100), iva = base * t / 100;
return [[v.modo === "sin" ? "Precio con IVA" : "Precio sin IVA", p(v.modo === "sin" ? base + iva : base), "texto"], ["IVA (" + t + " %)", p(iva), "texto"], ["Precio sin IVA", p(base), "texto"], ["Precio con IVA", p(base + iva), "texto"]];
""",
        "explicacion": """
<h2>Las tasas del IVA en Uruguay</h2>
<ul>
<li><strong>Tasa básica, 22 %</strong>: la que se aplica a la mayoría de bienes y servicios.</li>
<li><strong>Tasa mínima, 10 %</strong>: para ciertos productos y servicios, como el pan, la carne, el arroz, la leche no exenta, los medicamentos, los servicios de salud o el hospedaje en hoteles.</li>
<li><strong>Exentos</strong>: por ejemplo, la venta de leche fresca, frutas y verduras, libros o los alquileres de vivienda.</li>
</ul>
<code class="formula">precio con IVA = precio sin IVA × (1 + tasa) · precio sin IVA = precio con IVA / (1 + tasa)</code>
<p>Para sacar el IVA de un precio que ya lo incluye no se resta el 22 %: se divide entre 1,22. De $ 1.220 con IVA, el precio sin IVA es $ 1.000 y el IVA, $ 220. Con la tasa mínima se divide entre 1,10.</p>
<p>Fuente: Texto Ordenado DGI 1996, Título 10, artículo 16 (tasas básica y mínima), publicado por IMPO, consultado en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto es el IVA en Uruguay?", "La tasa básica es del 22 % y la tasa mínima, del 10 %. Algunos bienes y servicios están exentos."),
            ("¿Cómo saco el IVA del 22 % de un precio?", "Divide el precio entre 1,22 para obtener el importe sin IVA; la diferencia es el IVA."),
            ("¿Cuánto es el IVA de 1.000 pesos?", "220 pesos con la tasa básica (total 1.220) o 100 pesos con la mínima (total 1.100)."),
        ],
        "relacionadas": ["iva", "iva-argentina", "iva-chile", "iva-peru"],
    },
    {
        "slug": "itbis-republica-dominicana",
        "titulo": "Calculadora de ITBIS en República Dominicana (18 %)",
        "titulo_seo": "Calcular ITBIS: sumar o sacar el 18 % de un precio en República Dominicana",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ITBIS de República Dominicana: suma el 18 % (o el 16 % reducido) a un precio, o sácalo de un monto que ya lo incluye.",
        "palabras": ["itbis", "republica dominicana", "18%", "16%", "dgii", "sacar itbis", "precio con itbis", "rd$"],
        "intro": "Escribe el monto en pesos dominicanos, elige si ya incluye ITBIS y la tasa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Monto", "valor": 1000, "min": 0, "paso": "any", "unidad": "DOP"},
            {"id": "modo", "etiqueta": "El monto es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin ITBIS (quiero sumarlo)"), ("con", "Con ITBIS incluido (quiero sacarlo)")]},
            {"id": "t", "etiqueta": "Tasa de ITBIS", "tipo": "opciones", "valor": 18, "opciones": [(18, "18 % (tasa general)"), (16, "16 % (tasa reducida: algunos productos de la canasta básica)"), (0, "0 % (exportaciones o exentos)")]},
        ],
        "calculo": r"""
var p = function (x) { return "RD$ " + x.toLocaleString("es-DO", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var t = Number(v.t), base = v.modo === "sin" ? v.x : v.x / (1 + t / 100), imp = base * t / 100;
return [[v.modo === "sin" ? "Precio con ITBIS" : "Precio sin ITBIS", p(v.modo === "sin" ? base + imp : base), "texto"], ["ITBIS (" + t + " %)", p(imp), "texto"], ["Precio sin ITBIS", p(base), "texto"], ["Precio con ITBIS", p(base + imp), "texto"]];
""",
        "explicacion": """
<h2>Qué es el ITBIS y cuánto es</h2>
<p>El <strong>Impuesto sobre las Transferencias de Bienes Industrializados y Servicios (ITBIS)</strong> es el IVA de República Dominicana. Tiene tres tasas:</p>
<ul>
<li><strong>18 %</strong>: tasa general para la venta de bienes y la prestación de servicios.</li>
<li><strong>16 %</strong>: tasa reducida para algunos productos de la canasta básica que enumera el artículo 344 del Código Tributario (como el yogur, el café, el chocolate o el azúcar).</li>
<li><strong>0 %</strong>: para las exportaciones.</li>
</ul>
<code class="formula">precio con ITBIS = precio sin ITBIS × 1,18 · precio sin ITBIS = precio con ITBIS / 1,18</code>
<p>Para sacar el ITBIS de un precio que ya lo incluye no se resta el 18 %: se divide entre 1,18. De RD$ 1.180, el precio sin ITBIS es RD$ 1.000 y el ITBIS, RD$ 180.</p>
<p>Fuente: Dirección General de Impuestos Internos (DGII), "Tasas ITBIS", y Código Tributario (Ley 11-92, modificado por la Ley 253-12), consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto es el ITBIS en 2026?", "La tasa general sigue siendo del 18 %, con una tasa reducida del 16 % para algunos productos de la canasta básica."),
            ("¿Cómo saco el ITBIS de un precio?", "Divide el precio entre 1,18. El resultado es el precio sin ITBIS, y la diferencia, el impuesto."),
            ("¿Cuánto es el ITBIS de 1.000 pesos?", "180 pesos, con un total de RD$ 1.180."),
        ],
        "relacionadas": ["iva", "iva-colombia", "precio-con-iva-mexico", "iva-guatemala"],
    },
    {
        "slug": "iva-guatemala",
        "titulo": "Calculadora de IVA en Guatemala (12 %)",
        "titulo_seo": "Calcular IVA en Guatemala: sumar o sacar el 12 % de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de Guatemala: suma el 12 % a un precio o saca el IVA de un monto que ya lo incluye, como en las facturas.",
        "palabras": ["iva guatemala", "12%", "sat", "sacar iva", "precio con iva", "quetzales", "factura", "pequeño contribuyente"],
        "intro": "Escribe el monto en quetzales y elige si ya incluye IVA o no.",
        "campos": [
            {"id": "x", "etiqueta": "Monto", "valor": 1000, "min": 0, "paso": "any", "unidad": "GTQ"},
            {"id": "modo", "etiqueta": "El monto es", "tipo": "opciones", "valor": "con", "opciones": [("con", "Con IVA incluido (quiero sacarlo)"), ("sin", "Sin IVA (quiero sumarlo)")]},
        ],
        "calculo": r"""
var p = function (x) { return "Q " + x.toLocaleString("es-GT", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var base = v.modo === "sin" ? v.x : v.x / 1.12, iva = base * 0.12;
return [[v.modo === "sin" ? "Precio con IVA" : "Precio sin IVA", p(v.modo === "sin" ? base + iva : base), "texto"], ["IVA (12 %)", p(iva), "texto"], ["Precio sin IVA", p(base), "texto"], ["Precio con IVA", p(base + iva), "texto"]];
""",
        "explicacion": """
<h2>El IVA en Guatemala</h2>
<p>El Impuesto al Valor Agregado de Guatemala tiene una <strong>tarifa única del 12 %</strong>, que va incluida en el precio de venta de los bienes y en el valor de los servicios. Por eso, en Guatemala lo habitual es tener el precio con IVA y querer saber cuánto impuesto lleva.</p>
<code class="formula">precio sin IVA = precio con IVA / 1,12 · IVA = precio sin IVA × 0,12</code>
<p>Para sacar el IVA de un precio no se multiplica por 0,12: se divide entre 1,12. De Q 1.120, el precio sin IVA es Q 1.000 y el IVA, Q 120. Multiplicar Q 1.120 por 0,12 daría Q 134,40, que es incorrecto.</p>
<p>Los pequeños contribuyentes no cobran el 12 %: pagan un 5 % sobre sus ingresos brutos y esta calculadora no se aplica a su caso.</p>
<p>Fuente: Ley del Impuesto al Valor Agregado (Decreto 27-92), artículo 10, reformado por el Decreto 66-2002, y Superintendencia de Administración Tributaria (SAT), consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cómo se saca el IVA en Guatemala?", "Divide el precio entre 1,12 para obtener el precio sin IVA, y réstalo del total para saber el IVA."),
            ("¿Cuánto es el IVA de 1.000 quetzales?", "Si los Q 1.000 ya incluyen IVA, el impuesto es de Q 107,14. Si no lo incluyen, se suman Q 120 y el total es Q 1.120."),
            ("¿Cuánto paga un pequeño contribuyente?", "Un 5 % sobre sus ingresos brutos, en lugar del IVA general del 12 %."),
        ],
        "relacionadas": ["iva", "itbis-republica-dominicana", "precio-con-iva-mexico", "iva-colombia"],
    },
    {
        "slug": "iva-paraguay",
        "titulo": "Calculadora de IVA en Paraguay (10 % y 5 %)",
        "titulo_seo": "Calcular IVA en Paraguay: sumar o sacar el 10 % o el 5 % de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de Paraguay: suma el 10 % o el 5 % a un precio, o sácalo de un monto en guaraníes que ya lo incluye (dividir entre 11 o 21).",
        "palabras": ["iva paraguay", "10%", "5%", "dnit", "guaranies", "sacar iva", "dividir entre 11", "precio con iva"],
        "intro": "Escribe el monto en guaraníes, elige si ya incluye IVA y la tasa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Monto", "valor": 110000, "min": 0, "paso": "any", "unidad": "PYG"},
            {"id": "modo", "etiqueta": "El monto es", "tipo": "opciones", "valor": "con", "opciones": [("con", "Con IVA incluido (quiero sacarlo)"), ("sin", "Sin IVA (quiero sumarlo)")]},
            {"id": "t", "etiqueta": "Tasa de IVA", "tipo": "opciones", "valor": 10, "opciones": [(10, "10 % (tasa general)"), (5, "5 % (canasta básica, medicamentos, alquiler de vivienda, inmuebles…)"), (0, "0 % (exento)")]},
        ],
        "calculo": r"""
var p = function (x) { return "Gs. " + Math.round(x).toLocaleString("es-PY"); };
var t = Number(v.t), base = v.modo === "sin" ? v.x : v.x / (1 + t / 100), iva = base * t / 100;
return [[v.modo === "sin" ? "Precio con IVA" : "Precio sin IVA", p(v.modo === "sin" ? base + iva : base), "texto"], ["IVA (" + t + " %)", p(iva), "texto"], ["Precio sin IVA", p(base), "texto"], ["Precio con IVA", p(base + iva), "texto"]];
""",
        "explicacion": """
<h2>Las tasas del IVA en Paraguay</h2>
<ul>
<li><strong>10 %</strong>: la tasa general, para la mayoría de bienes y servicios, incluido el alquiler de locales comerciales.</li>
<li><strong>5 %</strong>: para el alquiler de vivienda, la venta de inmuebles, los productos de la canasta familiar (arroz, fideos, aceite, yerba mate, leche, huevos, harina, sal yodada), los productos agrícolas y pecuarios sin transformar y los medicamentos de uso humano.</li>
</ul>
<code class="formula">IVA incluido al 10 % = precio con IVA / 11 · IVA incluido al 5 % = precio con IVA / 21</code>
<p>En Paraguay los precios y las facturas suelen llevar el IVA incluido. Para saber cuánto impuesto contiene un precio al 10 % se divide entre 11: de Gs. 110.000, el IVA es Gs. 10.000 y el precio sin IVA, Gs. 100.000. Al 5 % se divide entre 21. Los guaraníes no tienen decimales, así que los importes se redondean.</p>
<p>Fuente: Ley 6380/2019, artículo 83 (tasas), y cartilla del IVA de la Dirección Nacional de Ingresos Tributarios (DNIT), consultadas en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cómo se calcula el IVA incluido en Paraguay?", "Al 10 %, divide el precio entre 11; al 5 %, entre 21. El resultado es el IVA que contiene el precio."),
            ("¿Qué productos pagan el 5 % de IVA?", "Los de la canasta familiar, los productos agrícolas y pecuarios sin transformar, los medicamentos, el alquiler de vivienda y la venta de inmuebles."),
            ("¿Cuánto IVA tiene una factura de 110.000 guaraníes?", "Gs. 10.000 si es al 10 %, y unos Gs. 5.238 si es al 5 %."),
        ],
        "relacionadas": ["iva", "iva-argentina", "iva-uruguay", "iva-chile"],
    },
    {
        "slug": "iva-bolivia",
        "titulo": "Calculadora de IVA en Bolivia (13 %)",
        "titulo_seo": "Calcular IVA en Bolivia: el 13 % incluido en el precio de la factura",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de Bolivia: el 13 % que va incluido en el precio facturado, el neto, o el precio a facturar para cobrar un neto concreto.",
        "palabras": ["iva bolivia", "13%", "impuestos nacionales", "sin", "factura", "bolivianos", "14,94%", "debito fiscal"],
        "intro": "Escribe el importe en bolivianos y elige si es el precio facturado (con IVA) o el neto que quieres recibir.",
        "campos": [
            {"id": "x", "etiqueta": "Importe", "valor": 1000, "min": 0, "paso": "any", "unidad": "BOB"},
            {"id": "modo", "etiqueta": "El importe es", "tipo": "opciones", "valor": "con", "opciones": [("con", "Precio facturado (ya incluye el IVA)"), ("sin", "Neto sin IVA (quiero saber cuánto facturar)")]},
        ],
        "calculo": r"""
var p = function (x) { return "Bs " + x.toLocaleString("es-BO", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var total = v.modo === "con" ? v.x : v.x / 0.87, iva = total * 0.13, neto = total - iva;
return [[v.modo === "con" ? "IVA incluido (13 %)" : "Precio a facturar", p(v.modo === "con" ? iva : total), "texto"], ["IVA (13 % del precio)", p(iva), "texto"], ["Neto sin IVA", p(neto), "texto"], ["Precio facturado", p(total), "texto"], ["IVA sobre el neto (tasa efectiva)", "14,94 %", "texto"]];
""",
        "explicacion": """
<h2>Cómo funciona el IVA en Bolivia</h2>
<p>La alícuota del IVA en Bolivia es del <strong>13 %</strong> y, a diferencia de otros países, el impuesto <strong>forma parte del precio facturado</strong>: el 13 % se calcula sobre el importe total de la factura, no sobre un precio sin impuesto. Por eso el cálculo es distinto al de otros países.</p>
<code class="formula">IVA = precio facturado × 0,13 · neto = precio facturado × 0,87 · precio a facturar = neto / 0,87</code>
<p>De una factura de Bs 1.000, el IVA es Bs 130 y el neto, Bs 870. Si quieres recibir Bs 1.000 netos, tienes que facturar Bs 1.149,43, porque el 13 % de esa cifra es Bs 149,43. Medido sobre el neto, el IVA equivale a un 14,94 % (13 / 87).</p>
<p>La venta de libros y el transporte internacional de carga tienen alícuota del 0 %. Esta calculadora no incluye el Impuesto a las Transacciones (IT), que se paga aparte.</p>
<p>Fuente: Ley 843, Título I (artículo 15, alícuota), y guía del IVA del Servicio de Impuestos Nacionales (SIN), consultadas en diciembre de 2026.</p>
""",
        "faq": [
            ("¿El IVA en Bolivia es del 13 % o del 14,94 %?", "La alícuota es del 13 % del precio facturado. Si se mide sobre el precio sin impuesto, equivale al 14,94 %."),
            ("¿Cuánto IVA tiene una factura de 1.000 bolivianos?", "Bs 130, y el neto es de Bs 870."),
            ("¿Cuánto tengo que facturar para recibir 1.000 Bs netos?", "Bs 1.149,43: se divide el neto entre 0,87."),
        ],
        "relacionadas": ["iva", "iva-peru", "iva-chile", "iva-argentina"],
    },
    {
        "slug": "iva-costa-rica",
        "titulo": "Calculadora de IVA en Costa Rica (13 % y tarifas reducidas)",
        "titulo_seo": "Calcular IVA en Costa Rica: 13 %, 4 %, 2 % y 1 %",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de Costa Rica: suma o saca el 13 % general o las tarifas reducidas del 4 %, 2 % y 1 % de un precio en colones.",
        "palabras": ["iva costa rica", "13%", "4%", "2%", "1%", "hacienda", "colones", "canasta basica", "sacar iva"],
        "intro": "Escribe el monto en colones, elige si ya incluye IVA y la tarifa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Monto", "valor": 10000, "min": 0, "paso": "any", "unidad": "CRC"},
            {"id": "modo", "etiqueta": "El monto es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin IVA (quiero sumarlo)"), ("con", "Con IVA incluido (quiero sacarlo)")]},
            {"id": "t", "etiqueta": "Tarifa de IVA", "tipo": "opciones", "valor": 13, "opciones": [(13, "13 % (tarifa general)"), (4, "4 % (boletos de avión, servicios de salud privados)"), (2, "2 % (medicamentos, educación privada, seguros personales)"), (1, "1 % (canasta básica, productos agropecuarios)"), (0, "0 % (exento)")]},
        ],
        "calculo": r"""
var p = function (x) { return "₡" + x.toLocaleString("es-CR", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var t = Number(v.t), base = v.modo === "sin" ? v.x : v.x / (1 + t / 100), iva = base * t / 100;
return [[v.modo === "sin" ? "Precio con IVA" : "Precio sin IVA", p(v.modo === "sin" ? base + iva : base), "texto"], ["IVA (" + t + " %)", p(iva), "texto"], ["Precio sin IVA", p(base), "texto"], ["Precio con IVA", p(base + iva), "texto"]];
""",
        "explicacion": """
<h2>Las tarifas del IVA en Costa Rica</h2>
<ul>
<li><strong>13 %</strong>: tarifa general para la venta de bienes y la prestación de servicios.</li>
<li><strong>4 %</strong>: boletos de avión con origen o destino en Costa Rica y servicios de salud privados prestados por centros o profesionales autorizados.</li>
<li><strong>2 %</strong>: medicamentos y sus insumos, servicios de educación privada y primas de seguros personales.</li>
<li><strong>1 %</strong>: bienes de la canasta básica, productos agropecuarios y algunos insumos agrícolas y veterinarios.</li>
</ul>
<code class="formula">precio con IVA = precio sin IVA × (1 + tarifa) · precio sin IVA = precio con IVA / (1 + tarifa)</code>
<p>Para sacar el IVA de un precio que ya lo incluye se divide entre 1,13 (o 1,04, 1,02, 1,01). De ₡11.300 con IVA, el precio sin IVA es ₡10.000 y el IVA, ₡1.300.</p>
<p>Fuente: Ley 9635 de Fortalecimiento de las Finanzas Públicas, Título I (Ley del Impuesto al Valor Agregado), artículos 10 y 11, consultada en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto es el IVA en Costa Rica?", "La tarifa general es del 13 %. Hay tarifas reducidas del 4 %, 2 % y 1 % para algunos bienes y servicios."),
            ("¿Cuánto IVA paga la canasta básica?", "Un 1 %."),
            ("¿Cómo saco el IVA de un precio en Costa Rica?", "Divide el precio entre 1,13 para obtener el monto sin IVA; la diferencia es el impuesto."),
        ],
        "relacionadas": ["iva", "iva-guatemala", "itbis-republica-dominicana", "iva-colombia"],
    },
    {
        "slug": "iva-el-salvador",
        "titulo": "Calculadora de IVA en El Salvador (13 %)",
        "titulo_seo": "Calcular IVA en El Salvador: sumar o sacar el 13 % de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA de El Salvador: suma el 13 % a un precio en dólares o sácalo de un monto que ya lo incluye.",
        "palabras": ["iva el salvador", "13%", "ministerio de hacienda", "dolares", "sacar iva", "precio con iva", "factura", "credito fiscal"],
        "intro": "Escribe el monto en dólares y elige si ya incluye IVA o no.",
        "campos": [
            {"id": "x", "etiqueta": "Monto", "valor": 100, "min": 0, "paso": "any", "unidad": "USD"},
            {"id": "modo", "etiqueta": "El monto es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin IVA (quiero sumarlo)"), ("con", "Con IVA incluido (quiero sacarlo)")]},
        ],
        "calculo": r"""
var p = function (x) { return "$" + x.toLocaleString("es-SV", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var base = v.modo === "sin" ? v.x : v.x / 1.13, iva = base * 0.13;
return [[v.modo === "sin" ? "Precio con IVA" : "Precio sin IVA", p(v.modo === "sin" ? base + iva : base), "texto"], ["IVA (13 %)", p(iva), "texto"], ["Precio sin IVA", p(base), "texto"], ["Precio con IVA", p(base + iva), "texto"]];
""",
        "explicacion": """
<h2>El IVA en El Salvador</h2>
<p>El Impuesto a la Transferencia de Bienes Muebles y a la Prestación de Servicios (IVA) tiene una <strong>tasa única del 13 %</strong> sobre la base imponible. Las exportaciones tienen una tasa del 0 %.</p>
<code class="formula">precio con IVA = precio sin IVA × 1,13 · precio sin IVA = precio con IVA / 1,13</code>
<p>Para sacar el IVA de un precio que ya lo incluye se divide entre 1,13, no se resta el 13 %. De $113 con IVA, el precio sin IVA es $100 y el IVA, $13. Restar el 13 % a $113 daría $98,31, que es incorrecto.</p>
<p>Fuente: Ley de Impuesto a la Transferencia de Bienes Muebles y a la Prestación de Servicios, artículos 54 (tasa del 13 %) y 75 (exportaciones al 0 %), consultada en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto es el IVA en El Salvador?", "El 13 %, una tasa única para bienes y servicios. Las exportaciones van al 0 %."),
            ("¿Cómo saco el IVA de un precio?", "Divide el precio entre 1,13 para obtener el precio sin IVA; la diferencia es el IVA."),
            ("¿Cuánto es el IVA de 100 dólares?", "$13, con un total de $113. Si los $100 ya incluyen IVA, el impuesto es de $11,50."),
        ],
        "relacionadas": ["iva", "iva-guatemala", "iva-costa-rica", "itbis-republica-dominicana"],
    },
    {
        "slug": "itbms-panama",
        "titulo": "Calculadora de ITBMS en Panamá (7 %)",
        "titulo_seo": "Calcular ITBMS en Panamá: sumar o sacar el 7 %, 10 % o 15 % de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ITBMS de Panamá: suma el 7 % (o el 10 % y el 15 %) a un precio en balboas o dólares, o sácalo de un monto que ya lo incluye.",
        "palabras": ["itbms", "panama", "7%", "10%", "15%", "dgi", "iva panama", "balboas", "sacar itbms"],
        "intro": "Escribe el monto en balboas o dólares, elige si ya incluye ITBMS y la tarifa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Monto", "valor": 100, "min": 0, "paso": "any", "unidad": "B/."},
            {"id": "modo", "etiqueta": "El monto es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin ITBMS (quiero sumarlo)"), ("con", "Con ITBMS incluido (quiero sacarlo)")]},
            {"id": "t", "etiqueta": "Tarifa de ITBMS", "tipo": "opciones", "valor": 7, "opciones": [(7, "7 % (tarifa general)"), (10, "10 % (bebidas alcohólicas y hospedaje)"), (15, "15 % (productos de tabaco)"), (0, "0 % (exento)")]},
        ],
        "calculo": r"""
var p = function (x) { return "B/. " + x.toLocaleString("es-PA", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var t = Number(v.t), base = v.modo === "sin" ? v.x : v.x / (1 + t / 100), imp = base * t / 100;
return [[v.modo === "sin" ? "Precio con ITBMS" : "Precio sin ITBMS", p(v.modo === "sin" ? base + imp : base), "texto"], ["ITBMS (" + t + " %)", p(imp), "texto"], ["Precio sin ITBMS", p(base), "texto"], ["Precio con ITBMS", p(base + imp), "texto"]];
""",
        "explicacion": """
<h2>Qué es el ITBMS y cuánto es</h2>
<p>El <strong>Impuesto de Transferencia de Bienes Corporales Muebles y la Prestación de Servicios (ITBMS)</strong> es el equivalente panameño del IVA. Tiene tres tarifas:</p>
<ul>
<li><strong>7 %</strong>: tarifa general desde el 1 de julio de 2010, también para la comida de restaurantes.</li>
<li><strong>10 %</strong>: bebidas alcohólicas y servicios de hospedaje o alojamiento.</li>
<li><strong>15 %</strong>: productos derivados del tabaco.</li>
</ul>
<code class="formula">precio con ITBMS = precio sin ITBMS × (1 + tarifa) · precio sin ITBMS = precio con ITBMS / (1 + tarifa)</code>
<p>Para sacar el ITBMS de un precio que ya lo incluye se divide entre 1,07: de B/. 107, el precio sin impuesto es B/. 100 y el ITBMS, B/. 7. El balboa vale lo mismo que el dólar, así que sirve igual con importes en dólares.</p>
<p>Fuente: Dirección General de Ingresos (DGI) de Panamá, generalidades del ITBMS, y Ley 8 de 2010, artículo 76, consultadas en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto es el ITBMS en Panamá?", "El 7 % con carácter general, el 10 % para bebidas alcohólicas y hospedaje, y el 15 % para productos de tabaco."),
            ("¿Cómo saco el ITBMS de un precio?", "Divide el precio entre 1,07 (o 1,10 o 1,15). La diferencia con el total es el impuesto."),
            ("¿Cuánto es el 7 % de 100 dólares?", "7 dólares, con un total de 107."),
        ],
        "relacionadas": ["iva", "iva-costa-rica", "itbis-republica-dominicana", "iva-guatemala"],
    },
    {
        "slug": "isv-honduras",
        "titulo": "Calculadora de ISV en Honduras (15 % y 18 %)",
        "titulo_seo": "Calcular ISV en Honduras: sumar o sacar el 15 % o el 18 % de un precio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el impuesto sobre ventas (ISV) de Honduras: suma el 15 % o el 18 % a un precio en lempiras, o sácalo de un monto que ya lo incluye.",
        "palabras": ["isv honduras", "impuesto sobre ventas", "15%", "18%", "sar", "lempiras", "sacar isv", "iva honduras"],
        "intro": "Escribe el monto en lempiras, elige si ya incluye ISV y la tasa que corresponde.",
        "campos": [
            {"id": "x", "etiqueta": "Monto", "valor": 1000, "min": 0, "paso": "any", "unidad": "HNL"},
            {"id": "modo", "etiqueta": "El monto es", "tipo": "opciones", "valor": "sin", "opciones": [("sin", "Sin ISV (quiero sumarlo)"), ("con", "Con ISV incluido (quiero sacarlo)")]},
            {"id": "t", "etiqueta": "Tasa de ISV", "tipo": "opciones", "valor": 15, "opciones": [(15, "15 % (tasa general)"), (18, "18 % (bebidas alcohólicas, cigarrillos, boletos aéreos en clase ejecutiva o primera)"), (0, "0 % (exento)")]},
        ],
        "calculo": r"""
var p = function (x) { return "L " + x.toLocaleString("es-HN", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var t = Number(v.t), base = v.modo === "sin" ? v.x : v.x / (1 + t / 100), imp = base * t / 100;
return [[v.modo === "sin" ? "Precio con ISV" : "Precio sin ISV", p(v.modo === "sin" ? base + imp : base), "texto"], ["ISV (" + t + " %)", p(imp), "texto"], ["Precio sin ISV", p(base), "texto"], ["Precio con ISV", p(base + imp), "texto"]];
""",
        "explicacion": """
<h2>Las tasas del ISV en Honduras</h2>
<p>El <strong>Impuesto sobre Ventas (ISV)</strong> es el equivalente hondureño del IVA. Tiene dos tasas:</p>
<ul>
<li><strong>15 %</strong>: la tasa general para la importación y la venta de bienes y servicios.</li>
<li><strong>18 %</strong>: para bebidas alcohólicas, cigarrillos y boletos aéreos en clase ejecutiva, primera clase o asientos superiores a la clase económica.</li>
</ul>
<code class="formula">precio con ISV = precio sin ISV × (1 + tasa) · precio sin ISV = precio con ISV / (1 + tasa)</code>
<p>Para sacar el ISV de un precio que ya lo incluye se divide entre 1,15 (o 1,18). De L 1.150, el precio sin impuesto es L 1.000 y el ISV, L 150. Muchos productos de la canasta básica, medicamentos y servicios están exentos.</p>
<p>Fuente: Ley del Impuesto sobre Ventas (Decreto-Ley 24 de 1963), artículo 6, texto consolidado vigente desde el 25 de agosto de 2016, y Servicio de Administración de Rentas (SAR), consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto es el ISV en Honduras?", "El 15 % con carácter general y el 18 % para bebidas alcohólicas, cigarrillos y boletos de avión en clases superiores."),
            ("¿Cómo saco el 15 % de ISV de un precio?", "Divide el precio entre 1,15 para obtener el precio sin ISV; la diferencia es el impuesto."),
            ("¿Cuánto es el ISV de 1.000 lempiras?", "L 150 al 15 % (total L 1.150). Si los L 1.000 ya lo incluyen, el ISV es de L 130,43."),
        ],
        "relacionadas": ["iva", "iva-guatemala", "iva-el-salvador", "iva-costa-rica"],
    },
    {
        "slug": "descuento-sucesivo",
        "titulo": "Calculadora de descuentos sucesivos",
        "titulo_seo": "Descuentos sucesivos: cuánto es un 20 % + 10 % de descuento real",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el descuento total real de dos o más descuentos seguidos (20 % + 10 %, rebajas más cupón) y el precio final.",
        "palabras": ["descuentos sucesivos", "descuento sobre descuento", "20 + 10 descuento", "doble descuento", "rebajas", "cupon", "descuento acumulado", "descuento compuesto"],
        "intro": "Escribe el precio y los descuentos en el orden en que se aplican, separados por punto y coma.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio original", "valor": 80, "unidad": "€", "min": 0, "paso": "any"},
            {"id": "d", "etiqueta": "Descuentos (%)", "tipo": "texto", "valor": "20; 10", "ejemplo": "Por ejemplo: 20; 10 o 30; 15; 5"},
        ],
        "calculo": r"""
var partes = String(v.d).split(/[;\/+]|\s+y\s+/).map(function (s) { return s.replace("%", "").replace(",", ".").trim(); }).filter(function (s) { return s !== ""; });
if (!partes.length) return "Escribe al menos un descuento.";
var ds = partes.map(parseFloat);
if (ds.some(function (d) { return !isFinite(d) || d < 0 || d > 100; })) return "Cada descuento tiene que ser un número entre 0 y 100.";
if (!(v.precio >= 0)) return "Escribe el precio original.";
var factor = 1, suma = 0;
ds.forEach(function (d) { factor *= 1 - d / 100; suma += d; });
var r = [["Descuento total real", (1 - factor) * 100, "pct"], ["Precio final", v.precio * factor, "eur"], ["Ahorro", v.precio * (1 - factor), "eur"]];
var p = v.precio;
ds.forEach(function (d, i) { p *= 1 - d / 100; r.push(["Precio tras el descuento " + (i + 1) + " (" + d.toLocaleString("es-ES") + " %)", p, "eur"]); });
if (ds.length > 1) r.push(["Lo que sería sumando los porcentajes (incorrecto)", Math.min(suma, 100), "pct"]);
return r;
""",
        "explicacion": """
<h2>Por qué un 20 % + 10 % no es un 30 %</h2>
<p>Cuando se aplican varios descuentos seguidos, cada uno se calcula sobre el precio que ha quedado después del anterior, no sobre el original. Por eso el descuento total es menor que la suma de los porcentajes.</p>
<code class="formula">precio final = precio × (1 − d₁/100) × (1 − d₂/100) × … · descuento total = 1 − (1 − d₁/100) × (1 − d₂/100) × …</code>
<p>Ejemplo: 80 € con un 20 % y luego un 10 %. Tras el primero quedan 64 €; el 10 % de 64 € son 6,40 €, así que pagas 57,60 €. El descuento total es 1 − 0,8 × 0,9 = 0,28, es decir, un <strong>28 %</strong>, no un 30 %.</p>
<p>El orden de los descuentos no cambia el precio final: un 10 % y luego un 20 % da el mismo resultado.</p>
""",
        "faq": [
            ("¿Cuánto es un 50 % + 20 % de descuento?", "Un 60 % en total: pagas 0,5 × 0,8 = 0,4 del precio."),
            ("¿Importa el orden de los descuentos?", "No: el precio final es el mismo en cualquier orden."),
            ("¿Y si el segundo descuento es una cantidad fija en euros?", "Aplica primero el porcentaje y resta luego los euros; en ese caso el orden sí importa."),
        ],
        "relacionadas": ["descuento", "porcentaje", "precio-unitario-oferta", "variacion-porcentual"],
    },
    {
        "slug": "precio-unitario-oferta",
        "titulo": "Calculadora de ofertas: 3x2, 2x1 y segunda unidad",
        "titulo_seo": "¿Qué oferta sale mejor? 3x2, 2x1, 2ª unidad al 50 % o al 70 %",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el descuento real de las ofertas 2x1, 3x2, 4x3 o segunda unidad rebajada, el precio por unidad y el precio por kilo o litro.",
        "palabras": ["3x2", "2x1", "segunda unidad al 50", "segunda unidad al 70", "oferta supermercado", "descuento real", "que oferta sale mejor", "precio por kilo"],
        "intro": "Escribe el precio de una unidad, elige la oferta y, si quieres, lo que pesa o mide cada unidad para ver el precio por kilo o litro.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de una unidad", "valor": 3.5, "unidad": "€", "min": 0, "paso": "any"},
            {"id": "of", "etiqueta": "Oferta", "tipo": "opciones", "valor": "3x2", "opciones": [("2x1", "2x1 (llevas 2, pagas 1)"), ("3x2", "3x2 (llevas 3, pagas 2)"), ("4x3", "4x3 (llevas 4, pagas 3)"), ("2a50", "2ª unidad al 50 % de descuento"), ("2a70", "2ª unidad al 70 % de descuento"), ("3a50", "3ª unidad al 50 % de descuento")]},
            {"id": "cant", "etiqueta": "Gramos o mililitros por unidad", "valor": 500, "unidad": "g/ml", "min": 0, "paso": "any", "ayuda": "Opcional. Pon 0 si no te interesa el precio por kilo o litro."},
            {"id": "alt", "etiqueta": "Precio por kilo o litro de otra opción", "valor": 0, "unidad": "€", "min": 0, "paso": "any", "ayuda": "Opcional: por ejemplo, el formato grande o la marca blanca. Pon 0 para no comparar."},
        ],
        "calculo": r"""
if (!(v.precio > 0)) return "Escribe el precio de una unidad.";
var O = { "2x1": [2, 1], "3x2": [3, 2], "4x3": [4, 3], "2a50": [2, 1.5], "2a70": [2, 1.3], "3a50": [3, 2.5] };
var o = O[v.of], lleva = o[0], paga = o[1];
var total = v.precio * paga, unidad = total / lleva;
var r = [["Descuento real por unidad", (1 - paga / lleva) * 100, "pct"], ["Precio por unidad con la oferta", unidad, "eur"], ["Unidades que te llevas", lleva, "int"], ["Pagas en total", total, "eur"], ["Ahorras", v.precio * lleva - total, "eur"]];
if (v.cant > 0) {
  var pk = unidad / v.cant * 1000;
  r.push(["Precio por kilo o litro con la oferta", pk, "eur"]);
  r.push(["Precio por kilo o litro sin la oferta", v.precio / v.cant * 1000, "eur"]);
  if (v.alt > 0) r.push(["Comparación", pk < v.alt ? "Sale mejor la oferta (" + ((1 - pk / v.alt) * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " % más barata)" : pk > v.alt ? "Sale mejor la otra opción (" + ((1 - v.alt / pk) * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " % más barata)" : "Cuestan lo mismo", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>El descuento real de cada oferta</h2>
<p>Las ofertas de varias unidades parecen más generosas de lo que son, porque el descuento se reparte entre todas las unidades que te llevas. El descuento real es:</p>
<code class="formula">descuento real = 1 − unidades que pagas / unidades que te llevas</code>
<table>
<tr><th>Oferta</th><th>Pagas</th><th>Descuento real</th></tr>
<tr><td>2x1</td><td>1 de 2</td><td>50 %</td></tr>
<tr><td>2ª unidad al 70 %</td><td>1,3 de 2</td><td>35 %</td></tr>
<tr><td>3x2</td><td>2 de 3</td><td>33,3 %</td></tr>
<tr><td>4x3</td><td>3 de 4</td><td>25 %</td></tr>
<tr><td>2ª unidad al 50 %</td><td>1,5 de 2</td><td>25 %</td></tr>
<tr><td>3ª unidad al 50 %</td><td>2,5 de 3</td><td>16,7 %</td></tr>
</table>
<p>Ejemplo: un producto de 3,50 € en 3x2. Pagas 7 € por 3 unidades, así que cada una te sale a 2,33 €: un 33,3 % menos.</p>
<p>Si indicas cuánto pesa o mide cada unidad, verás el precio por kilo o litro, que es la mejor forma de comparar con el formato grande o con otra marca. Y recuerda: solo es un ahorro si de verdad ibas a gastar todas las unidades.</p>
""",
        "faq": [
            ("¿Qué es mejor, un 3x2 o la segunda unidad al 50 %?", "El 3x2: es un 33,3 % de descuento, frente al 25 % de la segunda unidad al 50 %."),
            ("¿Cuánto descuento es la segunda unidad al 70 %?", "Un 35 % por unidad si compras dos."),
            ("¿Un 2x1 es un 50 % de descuento?", "Sí, siempre que te lleves las dos unidades."),
        ],
        "relacionadas": ["precio-por-kilo", "descuento", "descuento-sucesivo", "porcentaje"],
    },
    {
        "slug": "margen-vs-markup",
        "titulo": "Calculadora de margen y markup (recargo)",
        "titulo_seo": "Margen a markup y markup a margen: diferencia y conversión",
        "categoria": "compras-y-negocio",
        "descripcion": "Convierte el margen sobre el precio de venta en recargo (markup) sobre el coste y al revés, y calcula el precio de venta a partir del coste.",
        "palabras": ["margen vs markup", "markup", "recargo sobre coste", "margen sobre venta", "margen a markup", "precio de venta", "coeficiente", "multiplicador"],
        "intro": "Elige qué porcentaje tienes y, si quieres, escribe el coste del producto para ver el precio de venta.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué porcentaje tienes", "tipo": "opciones", "valor": "margen", "opciones": [("margen", "Margen sobre el precio de venta"), ("markup", "Markup o recargo sobre el coste")]},
            {"id": "p", "etiqueta": "Margen", "valor": 40, "unidad": "%", "min": 0, "paso": "any", "segun": {"modo": {"margen": "Margen", "markup": "Markup (recargo)"}}},
            {"id": "coste", "etiqueta": "Coste del producto", "valor": 30, "unidad": "€", "min": 0, "paso": "any", "ayuda": "Opcional. Pon 0 si solo quieres convertir el porcentaje."},
        ],
        "calculo": r"""
var m, k;
if (v.modo === "margen") { if (!(v.p >= 0 && v.p < 100)) return "El margen tiene que estar entre 0 y 100 % (sin llegar a 100)."; m = v.p / 100; k = m / (1 - m); }
else { if (!(v.p >= 0)) return "Escribe un markup válido."; k = v.p / 100; m = k / (1 + k); }
var r = [["Margen sobre la venta", m * 100, "pct"], ["Markup sobre el coste", k * 100, "pct"], ["Multiplicador del coste", (1 + k).toLocaleString("es-ES", { maximumFractionDigits: 4 }), "texto"]];
if (v.coste > 0) { var pv = v.coste * (1 + k); r.push(["Precio de venta (sin impuestos)", pv, "eur"]); r.push(["Beneficio por unidad", pv - v.coste, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Margen y markup no son lo mismo</h2>
<p>Los dos miden el beneficio en porcentaje, pero sobre una base distinta:</p>
<ul>
<li><strong>Margen</strong>: beneficio dividido entre el <strong>precio de venta</strong>.</li>
<li><strong>Markup</strong> o recargo: beneficio dividido entre el <strong>coste</strong>.</li>
</ul>
<code class="formula">markup = margen / (1 − margen) · margen = markup / (1 + markup) · precio = coste × (1 + markup) = coste / (1 − margen)</code>
<p>Ejemplo: quieres un margen del 40 % sobre un producto que te cuesta 30 €. El markup es 0,4 / 0,6 = 66,67 %, así que el precio de venta es 30 × 1,6667 = 50 €. Comprobación: ganas 20 €, que es el 40 % de 50 € y el 66,67 % de 30 €.</p>
<p>El error típico es sumar al coste el porcentaje de margen deseado: 30 € + 40 % = 42 €, que solo da un margen del 28,6 %. Los precios aquí son sin IVA.</p>
""",
        "faq": [
            ("¿Qué markup necesito para un margen del 50 %?", "Un markup del 100 %: vender al doble del coste."),
            ("¿Qué margen es un markup del 25 %?", "Un 20 % sobre el precio de venta."),
            ("¿El margen puede ser mayor que el 100 %?", "No. El markup sí puede superar el 100 %; el margen siempre es menor que el 100 %."),
        ],
        "relacionadas": ["margen-beneficio", "punto-equilibrio", "precio-venta-amazon", "iva"],
    },
    {
        "slug": "comision-ventas",
        "titulo": "Calculadora de comisión por ventas",
        "titulo_seo": "Comisión por ventas: porcentaje fijo o por tramos, con sueldo base",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula la comisión de un comercial por sus ventas con un porcentaje fijo o por tramos (escalonada o por tramo alcanzado), más el sueldo fijo.",
        "palabras": ["comision por ventas", "calcular comision", "comision comercial", "comision por tramos", "comision escalonada", "porcentaje de comision", "sueldo variable", "incentivos ventas"],
        "intro": "Escribe las ventas del periodo y elige cómo se calcula la comisión. Para los tramos, escribe desde qué importe se aplica cada porcentaje.",
        "campos": [
            {"id": "ventas", "etiqueta": "Ventas del periodo", "valor": 25000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "modo", "etiqueta": "Tipo de comisión", "tipo": "opciones", "valor": "esc",
             "opciones": [("fijo", "Un porcentaje fijo sobre todas las ventas"), ("esc", "Por tramos escalonados (cada parte a su %)"), ("alc", "Por tramo alcanzado (todo al % del último tramo)")]},
            {"id": "pct", "etiqueta": "Porcentaje de comisión", "valor": 5, "min": 0, "paso": "any", "unidad": "%",
             "segun": {"modo": {"fijo": "Porcentaje de comisión", "esc": None, "alc": None}}},
            {"id": "tramos", "etiqueta": "Tramos (desde qué importe y qué %)", "tipo": "texto", "valor": "0 3; 10000 5; 20000 7",
             "ejemplo": "Importe desde el que se aplica y porcentaje: 0 3; 10000 5; 20000 7",
             "segun": {"modo": {"fijo": None, "esc": "Tramos (desde qué importe y qué %)", "alc": "Tramos (desde qué importe y qué %)"}}},
            {"id": "base", "etiqueta": "Sueldo fijo del periodo (opcional)", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.ventas >= 0)) return "Escribe el importe de las ventas.";
var com, det = "";
var fm = function (n) { return n.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
if (v.modo === "fijo") { if (!(v.pct >= 0)) return "Escribe el porcentaje."; com = v.ventas * v.pct / 100; det = fm(v.ventas) + " € × " + fm(v.pct) + " %"; }
else {
  var tr = String(v.tramos).split(/[;\n]/).map(function (s) { return s.trim(); }).filter(function (s) { return s; }).map(function (s) {
    var t = s.replace(/[%€]/g, "").split(/\s+/);
    var num = function (x) { x = String(x || ""); if (x.indexOf(",") >= 0 || /^\d{1,3}(\.\d{3})+$/.test(x)) x = x.replace(/\./g, "").replace(",", "."); return parseFloat(x); };
    return t.length === 2 ? [num(t[0]), num(t[1])] : [NaN, NaN];
  });
  if (!tr.length || tr.some(function (x) { return !isFinite(x[0]) || !isFinite(x[1]) || x[0] < 0 || x[1] < 0; })) return "Revisa los tramos: escribe el importe desde el que se aplica y el porcentaje, separados por un espacio, y cada tramo separado por punto y coma.";
  tr.sort(function (a, b) { return a[0] - b[0]; });
  if (tr[0][0] > 0) tr.unshift([0, 0]);
  if (v.modo === "alc") {
    var p = 0; tr.forEach(function (x) { if (v.ventas >= x[0]) p = x[1]; });
    com = v.ventas * p / 100; det = "Todo al " + fm(p) + " %";
  } else {
    com = 0; var partes = [];
    for (var k = 0; k < tr.length; k++) {
      var desde = tr[k][0], hasta = k + 1 < tr.length ? tr[k + 1][0] : Infinity;
      if (v.ventas <= desde) break;
      var trozo = Math.min(v.ventas, hasta) - desde;
      com += trozo * tr[k][1] / 100; partes.push(fm(trozo) + " € al " + fm(tr[k][1]) + " %");
    }
    det = partes.join(" + ");
  }
}
var base = v.base || 0;
return [["Comisión", com, "eur"], ["Cálculo", det || "sin comisión", "texto"], ["Comisión sobre las ventas (porcentaje efectivo)", v.ventas > 0 ? com / v.ventas * 100 : 0, "pct"], ["Total a cobrar (fijo + comisión)", base + com, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula una comisión por ventas</h2>
<p><strong>Porcentaje fijo</strong>: comisión = ventas × porcentaje. Con 25.000 € de ventas al 5 %, la comisión es de 1.250 €.</p>
<p><strong>Por tramos escalonados</strong>: cada parte de las ventas cobra el porcentaje de su tramo, igual que funcionan los tramos de un impuesto. Con los tramos «0 3; 10000 5; 20000 7» y 25.000 € de ventas:</p>
<code class="formula">10.000 × 3 % + 10.000 × 5 % + 5.000 × 7 % = 300 + 500 + 350 = 1.150 €</code>
<p><strong>Por tramo alcanzado</strong>: cuando superas un umbral, todas las ventas cobran el porcentaje de ese tramo. Con los mismos datos: 25.000 × 7 % = <strong>1.750 €</strong>. Es más generoso, pero crea saltos bruscos justo en cada umbral.</p>
<p>Las comisiones se suman al sueldo fijo y cotizan y tributan como salario. El resultado es la cantidad bruta, antes de retenciones y cotizaciones. Revisa tu contrato: algunas empresas calculan la comisión sobre el margen o sobre las ventas cobradas, no sobre las facturadas.</p>
""",
        "faq": [
            ("¿Cómo escribo los tramos?", "Cada tramo es «importe desde el que se aplica» y «porcentaje», separados por un espacio, y los tramos, por punto y coma: 0 3; 10000 5; 20000 7."),
            ("¿Qué diferencia hay entre escalonado y por tramo alcanzado?", "En el escalonado solo la parte que supera cada umbral cobra el porcentaje mayor; en el de tramo alcanzado, todas las ventas lo cobran."),
            ("¿La comisión es bruta o neta?", "Bruta: de ella se descuentan la retención de IRPF y las cotizaciones, igual que del sueldo."),
        ],
        "relacionadas": ["margen-beneficio", "porcentaje", "sueldo-neto-espana", "subida-salarial"],
    },
    {
        "slug": "beneficio-reventa",
        "titulo": "Calculadora de beneficio al revender",
        "titulo_seo": "Beneficio al revender: ganancia real descontando comisiones y envío",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto ganas de verdad al revender un artículo en una app de segunda mano o tienda online, descontando comisiones, envío y otros gastos.",
        "palabras": ["beneficio reventa", "cuanto gano vendiendo", "comision venta segunda mano", "reventa", "ganancia neta venta", "precio minimo de venta", "comisiones plataforma", "revender ropa"],
        "intro": "Escribe lo que te costó el artículo, el precio de venta y las comisiones de la plataforma. Consulta las comisiones vigentes en la web de la plataforma que uses.",
        "campos": [
            {"id": "compra", "etiqueta": "Lo que te costó el artículo", "valor": 40, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "venta", "etiqueta": "Precio de venta", "valor": 75, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "pct", "etiqueta": "Comisión de la plataforma (porcentaje)", "valor": 10, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "fija", "etiqueta": "Comisión fija por venta", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "envio", "etiqueta": "Envío y embalaje que pagas tú", "valor": 5, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "otros", "etiqueta": "Otros gastos (limpieza, arreglos…)", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.venta >= 0) || !(v.compra >= 0)) return "Escribe el precio de compra y el de venta.";
if (!(v.pct >= 0 && v.pct < 100)) return "La comisión tiene que estar entre 0 y 100 %.";
var com = v.venta * v.pct / 100 + (v.fija || 0), gastos = com + (v.envio || 0) + (v.otros || 0);
var recibes = v.venta - com, ben = v.venta - gastos - v.compra;
var minimo = (v.compra + (v.fija || 0) + (v.envio || 0) + (v.otros || 0)) / (1 - v.pct / 100);
return [["Beneficio neto", ben, "eur"], ["Comisiones de la plataforma", com, "eur"], ["Te ingresa la plataforma", recibes, "eur"], ["Rentabilidad sobre lo que te costó", v.compra > 0 ? ben / v.compra * 100 : 0, "pct"], ["Margen sobre el precio de venta", v.venta > 0 ? ben / v.venta * 100 : 0, "pct"], ["Precio mínimo para no perder dinero", minimo, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula lo que ganas al revender</h2>
<p>El beneficio no es la diferencia entre el precio de venta y el de compra: hay que restar todo lo que se queda por el camino.</p>
<code class="formula">beneficio = precio de venta − comisión (% × venta + fija) − envío − otros gastos − coste del artículo</code>
<p>Ejemplo: compraste unas zapatillas por 40 € y las vendes por 75 € en una plataforma que cobra un 10 % al vendedor, y pagas 5 € de envío. Comisión: 7,50 €. Beneficio: 75 − 7,50 − 5 − 40 = <strong>22,50 €</strong>, un 56,25 % sobre lo que te costaron.</p>
<p>El <strong>precio mínimo</strong> es el que cubre exactamente el coste, las comisiones y los gastos: (coste + comisión fija + envío + otros) / (1 − % de comisión). Por debajo de ese precio, pierdes dinero.</p>
<p>Cada plataforma tiene sus propias comisiones, y algunas las cobran al comprador en lugar de al vendedor: en ese caso, pon un 0 %. Si vendes de forma habitual, puede que tengas que declararlo como actividad económica; consulta a la Agencia Tributaria o a un asesor.</p>
""",
        "faq": [
            ("¿Y si la comisión la paga el comprador?", "Entonces pon 0 en las comisiones: tú recibes el precio de venta íntegro, menos el envío si lo pagas tú."),
            ("¿Qué precio pongo para ganar una cantidad concreta?", "Súmala al coste en «Otros gastos» y mira el precio mínimo: ese es el precio que te deja exactamente ese beneficio."),
            ("¿Cuento el tiempo que dedico?", "La calculadora no lo incluye. Si quieres tenerlo en cuenta, añade su valor en «Otros gastos»."),
        ],
        "relacionadas": ["margen-beneficio", "margen-vs-markup", "precio-venta-amazon", "roi-marketing"],
    },
    {
        "slug": "precio-original-descuento",
        "titulo": "Calcular el precio original antes del descuento",
        "titulo_seo": "Precio original antes del descuento: calculadora inversa de rebajas",
        "categoria": "compras-y-negocio",
        "descripcion": "Si pagaste un precio rebajado, calcula cuánto costaba antes del descuento y cuánto te has ahorrado. Admite dos descuentos seguidos.",
        "palabras": ["precio original", "precio antes del descuento", "descuento inverso", "cuanto costaba", "precio sin descuento", "rebajas", "porcentaje de descuento"],
        "intro": "Escribe lo que has pagado y el porcentaje de descuento que te han hecho. Si hubo un segundo descuento encima del primero, añádelo.",
        "campos": [
            {"id": "p", "etiqueta": "Precio que has pagado", "valor": 70, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "d1", "etiqueta": "Descuento aplicado", "valor": 30, "min": 0, "max": 99.99, "paso": "any", "unidad": "%"},
            {"id": "d2", "etiqueta": "Segundo descuento (si lo hubo)", "valor": 0, "min": 0, "max": 99.99, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.p >= 0)) return "Escribe el precio que has pagado.";
var d1 = v.d1 || 0, d2 = v.d2 || 0;
if (d1 < 0 || d1 >= 100 || d2 < 0 || d2 >= 100) return "Cada descuento tiene que estar entre 0 y menos de 100 %.";
var f = (1 - d1 / 100) * (1 - d2 / 100), orig = v.p / f;
return [["Precio original", orig, "eur"], ["Te has ahorrado", orig - v.p, "eur"], ["Descuento total equivalente", (1 - f) * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula el precio antes de la rebaja</h2>
<p>Un error muy común es sumar el descuento al precio pagado. Si algo cuesta 70 € con un 30 % de descuento, no costaba 70 + 30 % = 91 €. Lo que pagas es el 70 % del precio original, así que hay que <strong>dividir</strong>:</p>
<code class="formula">precio original = precio pagado / (1 − descuento / 100)</code>
<p>Ejemplo: 70 / (1 − 0,30) = 70 / 0,70 = <strong>100 €</strong>. Te has ahorrado 30 €.</p>
<p>Con dos descuentos seguidos (por ejemplo, un 20 % y luego otro 10 % en caja), se divide entre los dos factores: precio / (0,80 × 0,90). El descuento total equivalente es 1 − 0,80 × 0,90 = 28 %, no 30 %.</p>
""",
        "faq": [
            ("Pagué 45 € con un 25 % de descuento, ¿cuánto costaba?", "45 / 0,75 = 60 €."),
            ("¿Por qué no vale sumar el porcentaje al precio rebajado?", "Porque el descuento se calculó sobre el precio original, que es mayor que el rebajado. Sumar el porcentaje al precio rebajado siempre da una cifra más baja que la real."),
            ("¿Sirve también para quitar el IVA?", "Para quitar el IVA usa la calculadora de IVA: allí se divide entre (1 + IVA), no entre (1 − descuento)."),
        ],
        "relacionadas": ["descuento", "descuento-sucesivo", "porcentaje", "iva"],
    },
    {
        "slug": "peso-volumetrico",
        "titulo": "Calculadora de peso volumétrico para envíos",
        "titulo_seo": "Peso volumétrico de un paquete: calculadora para envíos y mensajería",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el peso volumétrico de un paquete según sus medidas y el divisor de la empresa de mensajería, y qué peso te van a cobrar.",
        "palabras": ["peso volumetrico", "calcular peso volumetrico", "envio paquete", "mensajeria", "divisor 5000", "peso facturable", "peso volumetrico aereo"],
        "intro": "Escribe las medidas exteriores de la caja en centímetros, su peso real y el divisor que usa tu empresa de envíos (aparece en sus condiciones).",
        "campos": [
            {"id": "l", "etiqueta": "Largo", "valor": 40, "min": 0, "paso": "any", "unidad": "cm"},
            {"id": "a", "etiqueta": "Ancho", "valor": 30, "min": 0, "paso": "any", "unidad": "cm"},
            {"id": "h", "etiqueta": "Alto", "valor": 20, "min": 0, "paso": "any", "unidad": "cm"},
            {"id": "p", "etiqueta": "Peso real del paquete", "valor": 3, "min": 0, "paso": "any", "unidad": "kg"},
            {"id": "div", "etiqueta": "Divisor de la mensajería", "tipo": "opciones", "valor": "5000", "opciones": [("5000", "5.000 (el más habitual en mensajería urgente)"), ("4000", "4.000"), ("6000", "6.000 (habitual en carga aérea)"), ("3000", "3.000")]},
        ],
        "calculo": r"""
if (!(v.l > 0 && v.a > 0 && v.h > 0)) return "Escribe las tres medidas de la caja.";
var d = Number(v.div), cm3 = v.l * v.a * v.h, vol = cm3 / d, real = v.p > 0 ? v.p : 0;
var fac = Math.max(vol, real);
return [["Peso volumétrico", vol.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " kg", "texto"], ["Peso que te cobrarán (el mayor)", fac.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " kg (" + (vol > real ? "manda el volumen" : "manda el peso real") + ")", "texto"], ["Redondeado al medio kilo superior", (Math.ceil(fac * 2 - 1e-9) / 2).toLocaleString("es-ES") + " kg", "texto"], ["Volumen de la caja", (cm3 / 1e6).toLocaleString("es-ES", { maximumFractionDigits: 4 }) + " m³", "texto"]];
""",
        "explicacion": """
<h2>Qué es el peso volumétrico</h2>
<p>Las empresas de mensajería cobran por el espacio que ocupa un paquete, no solo por lo que pesa: una caja grande con poco peso ocupa el mismo hueco en la furgoneta o el avión que una caja pesada. Por eso calculan un <strong>peso volumétrico</strong> y cobran el <strong>mayor</strong> entre ese y el peso real.</p>
<code class="formula">peso volumétrico (kg) = largo × ancho × alto (cm) / divisor</code>
<p>Ejemplo: una caja de 40 × 30 × 20 cm ocupa 24.000 cm³. Con el divisor 5.000, su peso volumétrico es 24.000 / 5.000 = <strong>4,8 kg</strong>. Si pesa 3 kg de verdad, te cobrarán por 4,8 kg (o por 5 kg si redondean al medio kilo).</p>
<p>El divisor lo fija cada empresa y servicio: 5.000 es el más común en paquetería urgente, 6.000 en carga aérea y algunas usan 4.000 o 3.000 en envíos nacionales por carretera. Consulta las condiciones de la tuya. Para pagar menos, usa la caja más pequeña en la que quepa el producto.</p>
""",
        "faq": [
            ("¿Se miden las medidas por dentro o por fuera?", "Por fuera, con la caja ya cerrada y redondeando al centímetro superior."),
            ("¿Qué pasa si el peso real es mayor que el volumétrico?", "Entonces te cobran por el peso real: siempre se aplica el mayor de los dos."),
            ("¿Cuál es el peso volumétrico de una caja de 50 × 40 × 30?", "Con divisor 5.000, 60.000 / 5.000 = 12 kg."),
        ],
        "relacionadas": ["precio-venta-amazon", "volumen", "metros-cubicos-litros", "beneficio-reventa"],
    },
    {
        "slug": "porcentaje-de-aumento-precio",
        "titulo": "Calculadora de aumento de precio en porcentaje",
        "titulo_seo": "Cuánto ha subido un precio en porcentaje y precio final tras varias subidas",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto ha subido un precio en %, el precio final tras varias subidas seguidas o el precio que tenía antes de una subida.",
        "palabras": ["aumento de precio", "subida de precio porcentaje", "cuanto ha subido", "precio tras subida", "subidas sucesivas", "precio antes de la subida", "incremento porcentual precio"],
        "intro": "Elige qué quieres saber: cuánto ha subido algo, cuánto costará después de varias subidas o cuánto costaba antes de subir.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "varias", "opciones": [("varias", "Precio final tras una o varias subidas"), ("subida", "Cuánto ha subido (precio antes y ahora)"), ("antes", "Precio antes de una subida")]},
            {"id": "p", "etiqueta": "Precio inicial", "valor": 100, "unidad": "€", "min": 0, "paso": "any", "segun": {"modo": {"varias": "Precio inicial", "subida": "Precio antes", "antes": "Precio después de la subida"}}},
            {"id": "ahora", "etiqueta": "Precio ahora", "valor": 120, "unidad": "€", "min": 0, "paso": "any", "segun": {"modo": {"varias": None, "subida": "Precio ahora", "antes": None}}},
            {"id": "subidas", "etiqueta": "Subidas (%)", "tipo": "texto", "valor": "10; 5; 3", "ejemplo": "Por ejemplo: 10; 5; 3 (una bajada se escribe en negativo: -4)", "segun": {"modo": {"varias": "Subidas (%)", "subida": None, "antes": None}}},
            {"id": "pct", "etiqueta": "Subida aplicada", "valor": 21, "unidad": "%", "paso": "any", "segun": {"modo": {"varias": None, "subida": None, "antes": "Subida aplicada"}}},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { minimumFractionDigits: d, maximumFractionDigits: d }); };
if (v.modo === "subida") {
  if (!(v.p > 0 && v.ahora >= 0)) return "Escribe el precio de antes (mayor que 0) y el de ahora.";
  var d = v.ahora - v.p;
  return [["Variación", d / v.p * 100, "pct"], ["Diferencia en euros", d, "eur"],
    ["Ahora cuesta", f(v.ahora / v.p, 3) + " veces lo que costaba", "texto"]];
}
if (v.modo === "antes") {
  if (!(v.p >= 0) || !(v.pct > -100)) return "Escribe el precio final y una subida mayor que −100 %.";
  var a = v.p / (1 + v.pct / 100);
  return [["Precio antes de la subida", a, "eur"], ["La subida ha sido de", v.p - a, "eur"]];
}
if (!(v.p >= 0)) return "Escribe el precio inicial.";
var l = String(v.subidas).split(/[;\s]+/).filter(function (x) { return x !== ""; }).map(function (x) { return parseFloat(x.replace(",", ".")); });
if (!l.length || l.some(function (x) { return !isFinite(x) || x <= -100; })) return "Escribe las subidas en %, separadas por punto y coma (por ejemplo: 10; 5; 3).";
var p = v.p, r = [];
l.forEach(function (s, i) { p = p * (1 + s / 100); r.push(["Tras la subida " + (i + 1) + " (" + f(s, 2).replace(/,00$/, "") + " %)", p, "eur"]); });
var suma = l.reduce(function (a, b) { return a + b; }, 0);
r.unshift(["Subida total acumulada", (p / v.p - 1) * 100, "pct"]);
r.unshift(["Precio final", p, "eur"]);
r.push(["Suma simple de los porcentajes (no es la subida real)", suma, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cuánto ha subido un precio</h2>
<p>La subida en porcentaje compara la diferencia con el precio de partida:</p>
<code class="formula">Subida (%) = (precio ahora − precio antes) ÷ precio antes × 100</code>
<p>Ejemplo: si algo costaba 100 € y ahora cuesta 120 €, ha subido (120 − 100) ÷ 100 = <strong>20 %</strong>.</p>
<h2>Varias subidas seguidas</h2>
<p>Las subidas no se suman: cada una se aplica sobre el precio que ya ha subido. Por eso se multiplican los factores:</p>
<code class="formula">Precio final = precio inicial × (1 + s₁/100) × (1 + s₂/100) × …</code>
<p>Ejemplo: 100 € con subidas del 10 %, 5 % y 3 %: 100 × 1,10 × 1,05 × 1,03 = <strong>118,97 €</strong>. La subida real es del 18,97 %, no del 18 % que saldría sumando. Las bajadas se escriben en negativo.</p>
<h2>Precio antes de una subida</h2>
<p>Para quitar una subida no se resta el porcentaje, se divide: precio antes = precio después ÷ (1 + subida/100). Si algo cuesta 121 € después de subir un 21 %, antes costaba 121 ÷ 1,21 = 100 €, no 95,59 €.</p>
""",
        "faq": [
            ("¿Si un precio sube un 10 % y luego baja un 10 % vuelve al mismo?", "No. 100 € × 1,10 = 110 €, y 110 € × 0,90 = 99 €. Queda un 1 % por debajo del precio inicial."),
            ("¿Por qué no puedo sumar los porcentajes?", "Porque cada subida se calcula sobre el precio ya subido. Con subidas pequeñas la diferencia es poca, pero crece con subidas grandes o con muchas seguidas."),
            ("¿Cómo sé cuánto ha subido algo por la inflación?", "Para comparar con la subida general de precios usa la calculadora de inflación, que tiene en cuenta el IPC."),
        ],
        "relacionadas": ["variacion-porcentual", "descuento-sucesivo", "porcentaje", "inflacion"],
    },
    {
        "slug": "coste-impresion-3d",
        "titulo": "Coste de una pieza impresa en 3D",
        "titulo_seo": "Calculadora de coste de impresión 3D: filamento, electricidad, desgaste y precio de venta",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto cuesta imprimir una pieza en 3D: filamento, electricidad, desgaste de la impresora y fallos, y a qué precio venderla.",
        "palabras": ["coste impresion 3d", "precio pieza 3d", "cuanto cobrar impresion 3d", "coste filamento", "pla", "consumo impresora 3d", "calculadora impresion 3d"],
        "intro": "Escribe el peso y el tiempo que te da el laminador (Cura, PrusaSlicer, Bambu Studio…), el precio de la bobina y los datos de tu impresora.",
        "campos": [
            {"id": "gr", "etiqueta": "Peso de la pieza (filamento usado)", "valor": 50, "min": 0, "paso": "any", "unidad": "g"},
            {"id": "pk", "etiqueta": "Precio de la bobina por kilo", "valor": 20, "min": 0, "paso": "any", "unidad": "€/kg"},
            {"id": "hr", "etiqueta": "Tiempo de impresión", "valor": 4, "min": 0, "paso": "any", "unidad": "horas"},
            {"id": "w", "etiqueta": "Consumo medio de la impresora", "valor": 120, "min": 0, "paso": "any", "unidad": "W"},
            {"id": "luz", "etiqueta": "Precio de la luz", "valor": 0.15, "min": 0, "paso": "any", "unidad": "€/kWh"},
            {"id": "imp", "etiqueta": "Precio de la impresora", "valor": 300, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "vida", "etiqueta": "Vida útil de la impresora", "valor": 3000, "min": 1, "paso": "any", "unidad": "horas"},
            {"id": "fallo", "etiqueta": "Margen por impresiones fallidas", "valor": 10, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "ben", "etiqueta": "Beneficio que quieres añadir", "valor": 50, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var n = ["gr", "pk", "hr", "w", "luz", "imp", "vida", "fallo", "ben"].map(function (k) { return Number(v[k]); });
if (!n.every(function (x) { return x >= 0; })) return "Ningún dato puede ser negativo.";
if (!(n[0] > 0 && n[2] > 0)) return "Escribe el peso de la pieza y el tiempo de impresión.";
if (!(n[6] > 0)) return "La vida útil de la impresora tiene que ser mayor que 0.";
var fil = n[0] / 1000 * n[1], ele = n[3] / 1000 * n[2] * n[4], des = n[5] / n[6] * n[2];
var sub = fil + ele + des, coste = sub * (1 + n[7] / 100), pv = coste * (1 + n[8] / 100);
return [
  ["Coste total de la pieza", coste, "eur"],
  ["Filamento", fil, "eur"],
  ["Electricidad", ele, "eur"],
  ["Desgaste de la impresora", des, "eur"],
  ["Margen por fallos", coste - sub, "eur"],
  ["Precio de venta con tu beneficio", pv, "eur"],
  ["Coste por hora de impresión", coste / n[2], "eur"],
];
""",
        "explicacion": """
<h2>De qué se compone el coste</h2>
<ul>
<li><strong>Filamento</strong>: gramos de la pieza ÷ 1.000 × precio del kilo.</li>
<li><strong>Electricidad</strong>: consumo en kW × horas × precio del kWh. Una impresora FDM doméstica suele gastar de media entre 80 y 150 W; la cama caliente es lo que más consume.</li>
<li><strong>Desgaste</strong>: el precio de la impresora repartido entre las horas que esperas que dure. Si quieres, súmale las boquillas, correas y repuestos.</li>
<li><strong>Fallos</strong>: un porcentaje para cubrir las impresiones que salen mal y hay que repetir.</li>
</ul>
<code class="formula">Coste = (filamento + luz + desgaste) × (1 + % fallos)</code>
<h2>Ejemplo</h2>
<p>Una pieza de 50 g de PLA a 20 €/kg cuesta 1 € de filamento. Cuatro horas a 120 W con la luz a 0,15 €/kWh son 0,07 €. Una impresora de 300 € que dura 3.000 horas se desgasta 0,10 € por hora: 0,40 €. Con un 10 % por fallos, la pieza cuesta unos <strong>1,62 €</strong>, y con un 50 % de beneficio se vendería a 2,43 €.</p>
<p>Si vendes piezas, no olvides tu tiempo de diseño, preparación y posprocesado, el embalaje y, si eres profesional, el IVA.</p>
""",
        "faq": [
            ("¿Cuánto gasta de luz una impresora 3D?", "Poco: a 120 W de media, una impresión de 10 horas consume 1,2 kWh, unos 18 céntimos con la luz a 0,15 €/kWh."),
            ("¿Dónde veo cuántos gramos lleva una pieza?", "El programa laminador (Cura, PrusaSlicer, OrcaSlicer, Bambu Studio…) lo indica al preparar la impresión, junto con el tiempo estimado."),
            ("¿Cuánto cobrar por una impresión 3D?", "Además del coste, cuenta tu tiempo. Muchos talleres cobran el coste de material y máquina multiplicado por 2 o 3, más una tarifa por hora de diseño."),
        ],
        "relacionadas": ["margen-beneficio", "consumo-electrodomesticos", "precio-hora-luz", "tarifa-freelance"],
    },
{
        "slug": "validar-iban",
        "titulo": "Validar un IBAN",
        "titulo_seo": "Validar IBAN: comprobar si una cuenta bancaria es correcta",
        "categoria": "compras-y-negocio",
        "descripcion": "Comprueba si un IBAN es válido con sus dígitos de control (norma ISO 13616) y, si es español, también los dígitos de control de la cuenta.",
        "palabras": ["validar iban", "comprobar iban", "iban correcto", "verificar cuenta bancaria", "digitos de control iban", "calcular iban", "iban españa"],
        "intro": "Pega el IBAN, con o sin espacios. La comprobación se hace en tu navegador: el número no se envía a ningún sitio.",
        "campos": [
            {"id": "iban", "etiqueta": "IBAN", "tipo": "texto", "valor": "ES91 2100 0418 4502 0005 1332", "ejemplo": "Por ejemplo: ES91 2100 0418 4502 0005 1332"},
        ],
        "calculo": r"""
var s = String(v.iban).toUpperCase().replace(/^IBAN/, "").replace(/[\s\-.]/g, "");
if (!s) return "Escribe un IBAN.";
if (!/^[A-Z]{2}\d{2}[A-Z0-9]+$/.test(s)) return "Un IBAN empieza por las dos letras del país y dos números, seguidos de letras y números.";
var L = { ES: 24, AD: 24, PT: 25, FR: 27, DE: 22, IT: 27, GB: 22, IE: 22, NL: 18, BE: 16, LU: 20, CH: 21, AT: 20, PL: 28, SE: 24, DK: 18, FI: 18, NO: 15, GR: 27, CZ: 24, SK: 24, HU: 28, RO: 24, BG: 22, HR: 21, SI: 19, LT: 20, LV: 21, EE: 20, MT: 31, CY: 28, IS: 26, LI: 21, MC: 27, SM: 27, BR: 29, DO: 28, CR: 22, GT: 28, SV: 28 };
var N = { ES: "España", AD: "Andorra", PT: "Portugal", FR: "Francia", DE: "Alemania", IT: "Italia", GB: "Reino Unido", IE: "Irlanda", NL: "Países Bajos", BE: "Bélgica", LU: "Luxemburgo", CH: "Suiza", AT: "Austria", PL: "Polonia", SE: "Suecia", DK: "Dinamarca", FI: "Finlandia", NO: "Noruega", GR: "Grecia", CZ: "Chequia", SK: "Eslovaquia", HU: "Hungría", RO: "Rumanía", BG: "Bulgaria", HR: "Croacia", SI: "Eslovenia", LT: "Lituania", LV: "Letonia", EE: "Estonia", MT: "Malta", CY: "Chipre", IS: "Islandia", LI: "Liechtenstein", MC: "Mónaco", SM: "San Marino", BR: "Brasil", DO: "República Dominicana", CR: "Costa Rica", GT: "Guatemala", SV: "El Salvador" };
var pais = s.slice(0, 2);
var mod = function (x) { var r = 0; for (var i = 0; i < x.length; i++) { var c = x.charCodeAt(i); var d = c >= 65 ? String(c - 55) : x[i]; for (var j = 0; j < d.length; j++) r = (r * 10 + Number(d[j])) % 97; } return r; };
var okLong = L[pais] ? s.length === L[pais] : s.length >= 15 && s.length <= 34;
var okMod = mod(s.slice(4) + s.slice(0, 4)) === 1;
var dc = 98 - mod(s.slice(4) + pais + "00");
dc = (dc < 10 ? "0" : "") + dc;
var r = [
  ["¿Es válido?", okLong && okMod ? "Sí, el IBAN es correcto" : !okLong ? "No: un IBAN de " + (N[pais] || pais) + " tiene " + (L[pais] || "entre 15 y 34") + " caracteres y este tiene " + s.length : "No: los dígitos de control no cuadran (puede haber un número mal copiado)", "texto"],
  ["País", N[pais] || pais + " (país no incluido en nuestra lista de longitudes)", "texto"],
  ["IBAN en formato de papel", s.replace(/(.{4})/g, "$1 ").trim(), "texto"],
  ["Dígitos de control del IBAN", s.slice(2, 4) + (okMod ? " (correctos)" : " (con el resto del número, deberían ser " + dc + ")"), "texto"],
];
if (pais === "ES" && s.length === 24 && /^\d+$/.test(s.slice(4))) {
  var b = s.slice(4), P = [1, 2, 4, 8, 5, 10, 9, 7, 3, 6];
  var dcc = function (x) { var t = 0; for (var i = 0; i < 10; i++) t += Number(x[i]) * P[i]; var d = 11 - t % 11; return d === 11 ? 0 : d === 10 ? 1 : d; };
  var dcOk = "" + dcc("00" + b.slice(0, 8)) + dcc(b.slice(10));
  var bancos = { "0049": "Banco Santander", "0182": "BBVA", "2100": "CaixaBank", "0081": "Banco Sabadell", "0128": "Bankinter", "1465": "ING", "0073": "Openbank", "2085": "Ibercaja", "2080": "Abanca", "2103": "Unicaja", "3058": "Cajamar", "2095": "Kutxabank" };
  r.push(["Entidad", b.slice(0, 4) + (bancos[b.slice(0, 4)] ? " (" + bancos[b.slice(0, 4)] + ")" : ""), "texto"]);
  r.push(["Oficina", b.slice(4, 8), "texto"]);
  r.push(["Dígitos de control de la cuenta", b.slice(8, 10) + (b.slice(8, 10) === dcOk ? " (correctos)" : " (deberían ser " + dcOk + ")"), "texto"]);
  r.push(["Número de cuenta", b.slice(10), "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se valida un IBAN</h2>
<p>El IBAN (código internacional de cuenta bancaria) sigue la norma ISO 13616. Empieza con el código del país (ES), dos dígitos de control y el número de cuenta nacional. Los dígitos de control se calculan con el <strong>módulo 97</strong>:</p>
<ol>
<li>Se pasan los cuatro primeros caracteres al final.</li>
<li>Cada letra se cambia por un número: A = 10, B = 11… Z = 35.</li>
<li>Se divide el número resultante entre 97. Si el IBAN es correcto, el resto es <strong>1</strong>.</li>
</ol>
<p>También comprobamos la longitud, que es fija en cada país: 24 caracteres en España, 25 en Portugal, 27 en Francia o Italia, 22 en Alemania.</p>
<h2>El IBAN español</h2>
<p>En España, tras «ES» y los dos dígitos de control vienen los 20 dígitos de la cuenta: <strong>entidad</strong> (4), <strong>oficina</strong> (4), <strong>dígitos de control</strong> de la cuenta (2) y <strong>número de cuenta</strong> (10). Estos dos dígitos de control nacionales se calculan con pesos 1, 2, 4, 8, 5, 10, 9, 7, 3, 6 y el módulo 11, y también los comprobamos.</p>
<h2>Ejemplo</h2>
<p>ES91 2100 0418 4502 0005 1332 es válido: el resto de dividir entre 97 es 1, la entidad 2100 es CaixaBank y los dígitos de control de la cuenta (45) son correctos.</p>
<p>Que un IBAN sea válido solo quiere decir que no tiene errores al copiarlo: no garantiza que la cuenta exista ni quién es el titular.</p>
""",
        "faq": [
            ("¿Cuántos dígitos tiene un IBAN español?", "24 caracteres: ES, 2 dígitos de control y los 20 dígitos de la cuenta."),
            ("¿Detecta cualquier error?", "Detecta todos los errores de un solo carácter y casi todos los de dos cifras cambiadas de sitio, que son los más comunes al copiar."),
            ("¿Es peligroso dar mi IBAN?", "Con el IBAN solo se puede ingresar dinero o pedir domiciliaciones, que puedes devolver. Aun así, vigila los recibos que no reconozcas."),
        ],
        "relacionadas": ["letra-dni", "tae", "descuento-pronto-pago", "interes-simple"],
    },
    {
        "slug": "descuento-pronto-pago",
        "titulo": "Descuento por pronto pago",
        "titulo_seo": "Descuento por pronto pago: cuánto ahorras y qué interés anual equivale",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto ahorras con un descuento por pronto pago y qué interés anual equivale, para saber si te conviene pagar antes o financiarte.",
        "palabras": ["descuento pronto pago", "descuento por pronto pago", "2/10 neto 30", "coste del descuento por pronto pago", "interes equivalente descuento", "pagar antes factura descuento"],
        "intro": "Escribe el importe de la factura, el descuento que te ofrecen por pagar antes y los plazos. Si quieres compararlo, añade el interés de tu financiación o lo que te rinde el dinero.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la factura", "valor": 1000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "d", "etiqueta": "Descuento por pronto pago", "valor": 2, "min": 0, "max": 99, "paso": "any", "unidad": "%"},
            {"id": "n1", "etiqueta": "Días para pagar con descuento", "valor": 10, "min": 0, "paso": 1, "unidad": "días"},
            {"id": "n2", "etiqueta": "Días de plazo normal sin descuento", "valor": 30, "min": 1, "paso": 1, "unidad": "días"},
            {"id": "tf", "etiqueta": "Interés anual de tu financiación o de tu ahorro", "valor": 6, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var imp = Number(v.imp), d = Number(v.d) / 100, n1 = Number(v.n1), n2 = Number(v.n2), tf = Number(v.tf) / 100 || 0;
if (!(imp > 0)) return "Escribe el importe de la factura.";
if (!(d > 0 && d < 1)) return "El descuento tiene que estar entre 0 y 100 %.";
if (!(n2 > n1 && n1 >= 0)) return "El plazo normal tiene que ser mayor que el plazo con descuento.";
var dias = n2 - n1, k = d / (1 - d);
var simple = k * 365 / dias, tae = Math.pow(1 + k, 365 / dias) - 1;
return [
  ["Ahorro si pagas pronto", imp * d, "eur"],
  ["Importe a pagar con descuento", imp * (1 - d), "eur"],
  ["Interés anual equivalente (simple)", simple * 100, "pct"],
  ["Interés anual equivalente (TAE, compuesto)", tae * 100, "pct"],
  ["Días que adelantas el pago", dias, "dias"],
  ["¿Te conviene?", simple > tf ? "Sí: el descuento equivale a un " + (simple * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " % anual, más que el " + (tf * 100).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " % de tu dinero o tu financiación" : "No: te sale mejor pagar al final del plazo y tener el dinero mientras tanto", "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Pagar antes con descuento es como prestarle dinero a tu proveedor durante los días que adelantas el pago y cobrar por ello el descuento. El interés equivalente es:</p>
<code class="formula">Interés anual = d ÷ (1 − d) × 365 ÷ (días de plazo − días con descuento)</code>
<p>Se divide entre (1 − d) porque lo que adelantas es el importe ya descontado. La versión TAE capitaliza ese interés: (1 + d/(1 − d))<sup>365/días</sup> − 1.</p>
<h2>Ejemplo: «2/10 neto 30»</h2>
<p>Una factura de 1.000 € con un 2 % de descuento si pagas en 10 días y, si no, a 30 días. Pagando antes ahorras <strong>20 €</strong> por adelantar 980 € durante 20 días: 2/98 × 365/20 = <strong>37,2 % anual</strong> (un 44,6 % TAE).</p>
<p>Es muchísimo más de lo que cuesta una póliza de crédito o de lo que rinde un depósito, así que casi siempre conviene aprovecharlo, incluso pidiendo prestado el dinero.</p>
<h2>Para el que lo ofrece</h2>
<p>Si eres tú quien da el descuento, la misma cuenta te dice cuánto te cuesta cobrar antes: un 2 % por cobrar 20 días antes es una financiación cara. A veces compensa igualmente si te evita impagos o tensiones de tesorería.</p>
""",
        "faq": [
            ("¿Qué significa 2/10 neto 30?", "Que tienes un 2 % de descuento si pagas en 10 días y, si no, debes pagar el importe completo a 30 días."),
            ("¿El descuento por pronto pago lleva IVA?", "En España, el descuento por pronto pago que se aplica en la propia factura reduce la base imponible del IVA. Si se concede después, se hace con una factura rectificativa (artículos 78 y 80 de la Ley 37/1992 del IVA, vigente en 2026)."),
            ("¿Cuándo no conviene pagar antes?", "Cuando el interés equivalente es menor que lo que te cuesta financiarte o lo que te rinde el dinero, o si pagar antes te deja sin liquidez."),
        ],
        "relacionadas": ["descuento", "tae", "interes-simple", "margen-beneficio"],
    },
{
        "slug": "interes-de-demora",
        "titulo": "Calculadora de intereses de demora de una deuda",
        "titulo_seo": "Intereses de demora de una deuda con el interés legal del dinero 2026",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula los intereses de demora de una deuda entre dos fechas con el interés legal del dinero (3,25 %), el de operaciones comerciales o el tipo que elijas.",
        "palabras": ["intereses de demora", "calcular intereses de demora", "interes legal del dinero 2026", "intereses factura impagada", "interes de demora operaciones comerciales", "interes moratorio", "deuda intereses por dias"],
        "intro": "Escribe lo que te deben, desde cuándo y hasta cuándo, y el tipo de interés que se aplica. Calculamos los intereses día a día.",
        "campos": [
            {"id": "cap", "etiqueta": "Importe de la deuda", "valor": 5000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "desde", "etiqueta": "Fecha desde la que se debe (vencimiento)", "tipo": "fecha", "valor": "2026-01-15"},
            {"id": "hasta", "etiqueta": "Fecha de pago o de cálculo", "tipo": "fecha", "valor": "hoy"},
            {"id": "tipo", "etiqueta": "Tipo de interés", "tipo": "opciones", "valor": "3.25", "opciones": [
                ("3.25", "Interés legal del dinero: 3,25 % (deudas entre particulares)"),
                ("5.25", "Interés procesal: 5,25 % (tras una sentencia: legal + 2 puntos)"),
                ("10.40", "Operaciones comerciales entre empresas: 10,40 % (2.º semestre de 2026)"),
                ("4.0625", "Interés de demora tributario: 4,0625 % (deudas con Hacienda)"),
                ("otro", "Otro tipo (el de tu contrato)")]},
            {"id": "otro", "etiqueta": "Tipo de interés anual", "valor": 5, "min": 0, "paso": "any", "unidad": "%",
             "segun": {"tipo": {"3.25": None, "5.25": None, "10.40": None, "4.0625": None, "otro": "Tipo de interés anual del contrato"}}},
        ],
        "calculo": r"""
var c = Number(v.cap), t = (v.tipo === "otro" ? Number(v.otro) : Number(v.tipo)) / 100;
if (!(c > 0)) return "Escribe el importe de la deuda.";
if (!(t >= 0)) return "Escribe un tipo de interés válido.";
if (!v.desde || !v.hasta) return "Elige las dos fechas.";
var a = new Date(v.desde + "T00:00:00"), b = new Date(v.hasta + "T00:00:00");
var dias = Math.round((b - a) / 86400000);
if (dias <= 0) return "La fecha de pago tiene que ser posterior a la de vencimiento.";
var i = c * t * dias / 365;
return [
  ["Intereses de demora", i, "eur"],
  ["Total a pagar (deuda + intereses)", c + i, "eur"],
  ["Días de retraso", dias, "dias"],
  ["Tipo aplicado", t * 100, "pct"],
  ["Intereses por cada día de retraso", c * t / 365, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calculan</h2>
<p>Los intereses de demora se calculan como un interés simple, día a día, desde que la deuda vence hasta que se paga:</p>
<code class="formula">Intereses = deuda × tipo anual × días ÷ 365</code>
<h2>Qué tipo se aplica</h2>
<ul>
<li><strong>Interés legal del dinero (3,25 %):</strong> se aplica a las deudas entre particulares cuando no se ha pactado otro tipo (artículo 1108 del Código Civil).</li>
<li><strong>Interés procesal (5,25 %):</strong> desde que hay una sentencia que condena a pagar, el interés legal sube 2 puntos (artículo 576 de la Ley de Enjuiciamiento Civil).</li>
<li><strong>Operaciones comerciales (10,40 %):</strong> las facturas entre empresas, o entre empresas y la Administración, pagadas tarde. Es el tipo del BCE más 8 puntos, y se revisa cada semestre (Ley 3/2004).</li>
<li><strong>Interés de demora tributario (4,0625 %):</strong> el que cobra Hacienda por pagar tarde.</li>
</ul>
<p>Fuentes: el interés legal (3,25 %) y el de demora tributario (4,0625 %) son los de la Ley 31/2022 de Presupuestos para 2023, prorrogados en 2026 según el <a href="https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/guia-principales-novedades/otras-cuestiones-interes.html" rel="nofollow">manual de la Agencia Tributaria</a>. El 10,40 % es el que fija para el segundo semestre de 2026 la <a href="https://boe.es/boe/dias/2026/07/01/pdfs/BOE-A-2026-14327.pdf" rel="nofollow">resolución del Tesoro publicada en el BOE del 1 de julio de 2026</a>.</p>
<h2>Ejemplo</h2>
<p>Una deuda de 5.000 € que vence el 15 de enero de 2026 y se paga el 22 de diciembre de 2026 lleva 341 días de retraso. Con el interés legal: 5.000 × 0,0325 × 341 ÷ 365 = <strong>151,82 €</strong> de intereses.</p>
""",
        "faq": [
            ("¿Qué pasa si la deuda abarca varios años con tipos distintos?", "Lo exacto es calcular cada tramo con el tipo de su año o semestre y sumarlos. Puedes hacerlo con esta calculadora poniendo las fechas de cada tramo por separado."),
            ("¿Puedo pactar un interés de demora más alto?", "Sí, en un contrato se puede pactar otro tipo, pero si es abusivo un juez puede anularlo. En los préstamos hipotecarios a particulares el interés de demora no puede superar el ordinario más 3 puntos."),
            ("¿Se usa el año de 365 o de 360 días?", "Para los intereses de demora legales se usa el año natural de 365 días. Algunos contratos bancarios usan 360, lo que sube un poco los intereses."),
        ],
        "relacionadas": ["interes-simple", "dias-entre-fechas", "deuda-tarjeta", "descuento-pronto-pago"],
    },
    {
        "slug": "escandallo-coste-plato",
        "titulo": "Escandallo: coste de un plato",
        "titulo_seo": "Calculadora de escandallo: coste por ración, food cost y precio de un plato",
        "categoria": "compras-y-negocio",
        "descripcion": "Haz el escandallo de un plato o producto: coste de los ingredientes con merma, coste por ración y precio de venta según el food cost que buscas.",
        "palabras": ["escandallo", "calcular escandallo plato", "food cost", "coste por racion", "precio de un plato restaurante", "escandallo de cocina"],
        "intro": "Escribe la cantidad y el precio de cada ingrediente, cuántas raciones salen y el food cost que quieres. Te damos el coste por ración y el precio de venta.",
        "campos": [
            {"id": "ing", "etiqueta": "Ingredientes (cantidad x precio por unidad o kilo)", "tipo": "texto", "valor": "0,5 x 12; 0,2 x 3; 0,1 x 8", "ejemplo": "Por ejemplo: 0,5 x 12; 0,2 x 3 (0,5 kg a 12 €/kg; 0,2 kg a 3 €/kg)"},
            {"id": "rac", "etiqueta": "Raciones que salen", "valor": 4, "unidad": "raciones", "min": 1, "paso": 1},
            {"id": "mer", "etiqueta": "Merma (lo que se pierde al limpiar y cocinar)", "valor": 10, "unidad": "%", "min": 0, "max": 90, "paso": 1},
            {"id": "fc", "etiqueta": "Food cost que buscas", "valor": 30, "unidad": "%", "min": 1, "max": 100, "paso": 1, "ayuda": "Qué parte del precio de venta se va en ingredientes. En restauración suele estar entre el 25 % y el 35 %."},
        ],
        "calculo": r"""
var partes = String(v.ing || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(Boolean);
if (!partes.length) return "Escribe al menos un ingrediente, por ejemplo: 0,5 x 12.";
var num = function (s) { return Number(s.indexOf(",") >= 0 || /^\d{1,3}(\.\d{3})+$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s); };
var c = 0;
for (var i = 0; i < partes.length; i++) {
  var m = partes[i].match(/^([\d.,]+)\s*(?:x|×|\*|a|por)\s*([\d.,]+)/i);
  if (!m) return "No entiendo '" + partes[i] + "'. Escríbelo como 'cantidad x precio', por ejemplo: 0,5 x 12.";
  var a = num(m[1]), b = num(m[2]);
  if (!(a >= 0 && b >= 0)) return "Revisa '" + partes[i] + "'.";
  c += a * b;
}
var cm = c / (1 - v.mer / 100);
var cr = cm / v.rac;
var pv = cr / (v.fc / 100);
return [
  ["Coste por ración", cr, "eur"],
  ["Precio de venta por ración (sin IVA)", pv, "eur"],
  ["Margen bruto por ración", pv - cr, "eur"],
  ["Coste de los ingredientes", c, "eur"],
  ["Coste de la receta con merma", cm, "eur"],
  ["Multiplicador sobre el coste", pv / cr, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">coste de ingredientes = Σ (cantidad × precio)</code>
<code class="formula">coste con merma = coste de ingredientes / (1 − merma)</code>
<code class="formula">coste por ración = coste con merma / raciones</code>
<code class="formula">precio de venta = coste por ración / food cost</code>
<h2>Ejemplo</h2>
<p>Una receta con 0,5 kg a 12 €/kg, 0,2 kg a 3 €/kg y 0,1 kg a 8 €/kg cuesta 6 + 0,60 + 0,80 = 7,40 €. Con un 10 % de merma sube a 8,22 €. Si salen 4 raciones, cada una cuesta 2,06 €, y para un food cost del 30 % el precio debe ser 2,06 / 0,30 = <strong>6,85 € sin IVA</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El food cost solo cubre la materia prima. El resto del precio tiene que pagar el personal, el local, la energía y dejar beneficio. Al precio de venta hay que añadirle el IVA que corresponda antes de ponerlo en la carta.</p>
""",
        "faq": [
            ("¿Qué es el food cost?", "El porcentaje del precio de venta que se gasta en ingredientes. Un plato que se vende a 10 € y cuesta 3 € tiene un food cost del 30 %."),
            ("¿Cómo calculo la merma?", "Pesa el producto antes y después de limpiarlo y cocinarlo. Si compras 1 kg y aprovechas 800 g, la merma es del 20 %."),
            ("¿Por qué la merma sube el coste y no lo baja?", "Porque pagas el producto entero pero solo aprovechas una parte. El coste de lo que sí sirve es mayor que el precio de compra."),
        ],
        "relacionadas": ["margen-beneficio", "margen-vs-markup", "precio-por-kilo", "punto-equilibrio"],
    },
    {
        "slug": "roas-publicidad",
        "titulo": "ROAS de una campaña de publicidad",
        "titulo_seo": "Calculadora de ROAS y ROAS mínimo (break-even) para no perder dinero",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ROAS de tus anuncios, el ROAS mínimo para no perder dinero según tu margen y el beneficio real de la campaña.",
        "palabras": ["calcular roas", "roas formula", "roas minimo", "break even roas", "retorno de la inversion publicitaria", "roas facebook ads google ads"],
        "intro": "Escribe lo que has invertido en anuncios, lo que has vendido con ellos y tu margen. Te decimos el ROAS, el mínimo que necesitas y si ganas dinero.",
        "campos": [
            {"id": "inv", "etiqueta": "Inversión en publicidad", "valor": 1000, "unidad": "€", "min": 0.01, "paso": 10},
            {"id": "ing", "etiqueta": "Ventas atribuidas a los anuncios (sin IVA)", "valor": 4000, "unidad": "€", "min": 0, "paso": 10},
            {"id": "mar", "etiqueta": "Margen bruto de lo que vendes", "valor": 40, "unidad": "%", "min": 0.1, "max": 100, "paso": 1, "ayuda": "Lo que te queda de cada venta tras pagar el producto, el envío y las comisiones."},
        ],
        "calculo": r"""
var roas = v.ing / v.inv;
var be = 100 / v.mar;
var ben = v.ing * v.mar / 100 - v.inv;
var ver = roas > be + 1e-9 ? "La campaña gana dinero" : (Math.abs(roas - be) <= 1e-9 ? "La campaña ni gana ni pierde" : "La campaña pierde dinero");
return [
  ["ROAS", roas, "num"],
  ["ROAS en porcentaje", roas * 100, "pct"],
  ["ROAS mínimo para no perder", be, "num"],
  ["Beneficio de la campaña", ben, "eur"],
  ["ROI de la campaña", ben / v.inv * 100, "pct"],
  ["Ventas mínimas para cubrir la inversión", v.inv * be, "eur"],
  ["Veredicto", ver, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ROAS = ventas atribuidas / inversión en publicidad</code>
<code class="formula">ROAS mínimo = 1 / margen bruto</code>
<code class="formula">beneficio = ventas × margen − inversión</code>
<h2>Ejemplo</h2>
<p>Con 1.000 € de anuncios que generan 4.000 € en ventas, el ROAS es 4 (400 %). Si tu margen es del 40 %, esas ventas te dejan 1.600 €: ganas 600 € y el ROI es del 60 %. El ROAS mínimo para no perder es 1 / 0,40 = <strong>2,5</strong>.</p>
<h2>ROAS y ROI no son lo mismo</h2>
<p>El ROAS compara ventas con inversión; el ROI compara beneficio con inversión. Un ROAS de 2 parece bueno, pero con un margen del 30 % estás perdiendo dinero. Por eso lo importante es superar tu ROAS mínimo.</p>
""",
        "faq": [
            ("¿Qué es un buen ROAS?", "El que supera tu ROAS mínimo con margen suficiente. Con un margen del 50 % necesitas más de 2; con un 25 %, más de 4."),
            ("¿Incluyo el IVA en las ventas?", "No. El IVA no es tuyo: usa las ventas sin IVA para que la cuenta sea real."),
            ("¿Y si el cliente vuelve a comprar?", "El ROAS de una campaña solo cuenta la primera venta. Si tus clientes repiten, puedes aceptar un ROAS algo menor; para eso es útil calcular el valor de vida del cliente."),
        ],
        "relacionadas": ["roi-marketing", "margen-beneficio", "punto-equilibrio", "porcentaje"],
    },
    {
        "slug": "valor-vida-cliente-ltv",
        "titulo": "Valor de vida del cliente (LTV)",
        "titulo_seo": "Calculadora del valor de vida del cliente (LTV o CLV) y ratio LTV/CAC",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el valor de vida de un cliente (LTV) en ventas y en margen, el ratio LTV/CAC y cuánto puedes gastar como máximo en captar un cliente.",
        "palabras": ["ltv cliente", "customer lifetime value", "valor de vida del cliente", "calcular clv", "ratio ltv cac", "cuanto gastar en captar un cliente"],
        "intro": "Escribe lo que gasta un cliente cada vez, cuántas veces compra al año, cuántos años sigue contigo y tu margen. Te damos su valor y lo que puedes invertir en captarlo.",
        "campos": [
            {"id": "tic", "etiqueta": "Gasto medio por compra (sin IVA)", "valor": 50, "unidad": "€", "min": 0, "paso": 1},
            {"id": "fr", "etiqueta": "Compras al año por cliente", "valor": 4, "unidad": "compras", "min": 0, "paso": 0.5},
            {"id": "an", "etiqueta": "Años que sigue siendo cliente", "valor": 3, "unidad": "años", "min": 0.1, "paso": 0.5},
            {"id": "mar", "etiqueta": "Margen bruto", "valor": 40, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "cac", "etiqueta": "Coste de captar un cliente (CAC)", "valor": 60, "unidad": "€", "min": 0, "paso": 1, "ayuda": "Pon 0 si no lo sabes."},
        ],
        "calculo": r"""
var ventas = v.tic * v.fr * v.an;
var ltv = ventas * v.mar / 100;
var r = [
  ["Valor de vida del cliente (en margen)", ltv, "eur"],
  ["Ventas totales de un cliente", ventas, "eur"],
  ["Margen por cliente y año", v.tic * v.fr * v.mar / 100, "eur"],
  ["CAC máximo recomendado (LTV / 3)", ltv / 3, "eur"],
];
if (v.cac > 0) {
  var ratio = ltv / v.cac;
  r.push(["Ratio LTV/CAC", ratio, "num"]);
  r.push(["Valoración", ratio >= 3 ? "Buena: cada cliente deja al menos 3 veces lo que cuesta captarlo" : (ratio >= 1 ? "Justa: recuperas lo que cuesta captarlo, pero con poco margen" : "Mala: captar cada cliente cuesta más de lo que deja"), "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ventas por cliente = gasto por compra × compras al año × años</code>
<code class="formula">LTV = ventas por cliente × margen bruto</code>
<code class="formula">ratio LTV/CAC = LTV / coste de captar un cliente</code>
<p>Usamos el LTV en margen, no en ventas, porque es lo que el cliente deja de verdad para pagar la captación y el resto de gastos.</p>
<h2>Ejemplo</h2>
<p>Un cliente que gasta 50 € cuatro veces al año durante 3 años compra 600 €. Con un 40 % de margen deja <strong>240 €</strong>. Si captarlo cuesta 60 €, el ratio LTV/CAC es 4, y como regla general podrías gastar hasta 80 € en captar cada cliente.</p>
<h2>Cómo interpretarlo</h2>
<p>Un ratio LTV/CAC de 3 o más se considera sano. Por debajo de 1 pierdes dinero con cada cliente nuevo. Si el ratio es muy alto, quizá estés invirtiendo poco en crecer.</p>
""",
        "faq": [
            ("¿Cómo sé cuántos años sigue un cliente?", "Si sabes qué porcentaje de clientes pierdes al año (churn), la duración media es 1 / churn. Con un 25 % de bajas al año, unos 4 años."),
            ("¿LTV en ventas o en margen?", "Para decidir cuánto gastar en captar clientes, en margen. El LTV en ventas exagera lo que vale un cliente."),
            ("¿Por qué el CAC máximo es un tercio del LTV?", "Es una regla práctica muy usada: deja dos tercios del margen para cubrir el resto de gastos y el beneficio."),
        ],
        "relacionadas": ["roas-publicidad", "roi-marketing", "margen-beneficio", "punto-equilibrio"],
    },
    {
        "slug": "coste-adquisicion-cliente-cac",
        "titulo": "Coste de adquisición de clientes (CAC)",
        "titulo_seo": "Calculadora del CAC: coste de adquisición de clientes y meses para recuperarlo",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el coste de adquisición de cliente (CAC) con tus gastos de marketing y ventas, y los meses que tardas en recuperarlo con el margen de cada cliente.",
        "palabras": ["cac", "coste de adquisicion de clientes", "calcular cac", "customer acquisition cost", "payback cac", "meses recuperar cac"],
        "intro": "Escribe lo que has gastado en marketing y ventas y los clientes nuevos que has conseguido. Te damos el CAC y cuántos meses tardas en recuperarlo.",
        "campos": [
            {"id": "mk", "etiqueta": "Gasto en marketing del periodo", "valor": 5000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Anuncios, herramientas, agencias y el sueldo de quien hace marketing."},
            {"id": "vt", "etiqueta": "Gasto en ventas del periodo", "valor": 3000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Sueldos y comisiones comerciales, viajes y herramientas de ventas."},
            {"id": "cl", "etiqueta": "Clientes nuevos en el periodo", "valor": 40, "unidad": "clientes", "min": 1, "paso": 1},
            {"id": "im", "etiqueta": "Ingreso mensual por cliente (sin IVA)", "valor": 50, "unidad": "€", "min": 0, "paso": 1},
            {"id": "mar", "etiqueta": "Margen bruto", "valor": 80, "unidad": "%", "min": 0, "max": 100, "paso": 1},
        ],
        "calculo": r"""
var cac = (v.mk + v.vt) / v.cl;
var mm = v.im * v.mar / 100;
var r = [
  ["Coste de adquisición por cliente (CAC)", cac, "eur"],
  ["Gasto total de captación", v.mk + v.vt, "eur"],
  ["Margen mensual por cliente", mm, "eur"],
];
if (mm > 0) {
  var meses = cac / mm;
  r.push(["Meses para recuperar el CAC", meses, "meses"]);
  r.push(["Valoración", meses <= 12 ? "Buena: recuperas lo invertido en un año o menos" : (meses <= 24 ? "Aceptable si los clientes se quedan varios años" : "Lenta: necesitas clientes que duren mucho para que compense"), "texto"]);
} else r.push(["Meses para recuperar el CAC", "Sin margen no se recupera", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">CAC = (gasto en marketing + gasto en ventas) / clientes nuevos</code>
<code class="formula">meses para recuperarlo = CAC / (ingreso mensual por cliente × margen bruto)</code>
<h2>Ejemplo</h2>
<p>Si en un trimestre gastas 5.000 € en marketing y 3.000 € en ventas y consigues 40 clientes, el CAC es <strong>200 €</strong>. Si cada cliente paga 50 € al mes con un 80 % de margen, te deja 40 € al mes: tardas 5 meses en recuperar lo que costó captarlo.</p>
<h2>Cómo interpretarlo</h2>
<p>En negocios de suscripción se considera bueno recuperar el CAC en menos de 12 meses. Compara el CAC por canal (anuncios, ferias, comerciales) para saber dónde invertir más.</p>
""",
        "faq": [
            ("¿Qué gastos entran en el CAC?", "Todos los que sirven para conseguir clientes nuevos: publicidad, herramientas, agencias y la parte del sueldo del equipo de marketing y ventas dedicada a captar."),
            ("¿Qué periodo uso?", "El mismo para gastos y clientes. Si las ventas tardan en cerrarse, usa un periodo largo (un trimestre o un año) para que los datos cuadren."),
            ("¿Cómo se relaciona con el LTV?", "El valor de vida del cliente (LTV) debería ser al menos tres veces el CAC para que el negocio sea rentable."),
        ],
        "relacionadas": ["valor-vida-cliente-ltv", "roas-publicidad", "roi-marketing", "margen-beneficio"],
    },
    {
        "slug": "rotacion-inventario",
        "titulo": "Rotación de inventario y días de stock",
        "titulo_seo": "Calculadora de rotación de inventario y días de stock",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántas veces rota tu inventario al año, cuántos días tarda en venderse el stock y el inventario medio de tu negocio.",
        "palabras": ["rotacion de inventario", "rotacion de stock formula", "dias de inventario", "indice de rotacion de existencias", "cobertura de stock", "calcular rotacion inventario"],
        "intro": "Escribe el coste de lo que has vendido en el año y el valor del inventario al principio y al final. Te damos la rotación y los días de stock.",
        "campos": [
            {"id": "cv", "etiqueta": "Coste de las ventas del año", "valor": 240000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "Lo que te costó la mercancía que vendiste, no el precio al que la vendiste."},
            {"id": "ii", "etiqueta": "Inventario al principio del año", "valor": 50000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "fin", "etiqueta": "Inventario al final del año", "valor": 30000, "unidad": "€", "min": 0, "paso": 1000},
        ],
        "calculo": r"""
var med = (v.ii + v.fin) / 2;
if (med <= 0) return "El inventario medio tiene que ser mayor que cero.";
var rot = v.cv / med;
var r = [
  ["Rotación del inventario", rot, "num"],
  ["Inventario medio", med, "eur"],
];
if (rot > 0) {
  r.push(["Días que tarda en venderse el stock", 365 / rot, "dias"]);
  r.push(["Semanas de stock", 52 / rot, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">inventario medio = (inventario inicial + inventario final) / 2</code>
<code class="formula">rotación = coste de las ventas / inventario medio</code>
<code class="formula">días de stock = 365 / rotación</code>
<h2>Ejemplo</h2>
<p>Una tienda que ha vendido mercancía que le costó 240.000 € y tenía 50.000 € de stock en enero y 30.000 € en diciembre tiene un inventario medio de 40.000 €. Su inventario rota <strong>6 veces al año</strong>: el stock tarda unos 61 días en venderse.</p>
<h2>Cómo interpretarlo</h2>
<p>Una rotación alta significa que el dinero está poco tiempo parado en el almacén. Una rotación baja puede indicar exceso de stock o productos que no se venden. Lo normal depende mucho del sector: un supermercado rota mucho más que una joyería.</p>
""",
        "faq": [
            ("¿Por qué uso el coste de las ventas y no las ventas?", "Porque el inventario está valorado a precio de coste. Si usas las ventas, la rotación sale más alta de lo que es."),
            ("¿Puedo calcularla por meses?", "Sí, con el coste de las ventas del mes. Para pasarla a días, divide 30 entre la rotación en lugar de 365."),
            ("¿Y si solo tengo un dato de inventario?", "Pon el mismo valor al principio y al final. Si el stock varía mucho a lo largo del año, es mejor hacer la media de varios meses."),
        ],
        "relacionadas": ["margen-beneficio", "punto-equilibrio", "beneficio-reventa", "margen-vs-markup"],
    },
    {
        "slug": "punto-pedido-stock-seguridad",
        "titulo": "Punto de pedido y stock de seguridad",
        "titulo_seo": "Calculadora del punto de pedido y el stock de seguridad",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el stock de seguridad y el punto de pedido de un producto según su consumo diario y el plazo de entrega del proveedor.",
        "palabras": ["punto de pedido", "stock de seguridad formula", "calcular stock de seguridad", "stock minimo", "cuando hacer un pedido", "punto de reorden"],
        "intro": "Escribe cuánto se consume al día y cuánto tarda tu proveedor, de media y en el peor caso. Te decimos el stock de seguridad y con cuántas unidades hay que pedir.",
        "campos": [
            {"id": "cm", "etiqueta": "Consumo medio al día", "valor": 20, "unidad": "unidades", "min": 0, "paso": 1},
            {"id": "cx", "etiqueta": "Consumo máximo al día", "valor": 30, "unidad": "unidades", "min": 0, "paso": 1},
            {"id": "pm", "etiqueta": "Plazo de entrega medio", "valor": 5, "unidad": "días", "min": 0, "paso": 1},
            {"id": "px", "etiqueta": "Plazo de entrega máximo", "valor": 7, "unidad": "días", "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (v.cx < v.cm || v.px < v.pm) return "El consumo y el plazo máximos no pueden ser menores que los medios.";
var ss = v.cx * v.px - v.cm * v.pm;
var pp = v.cm * v.pm + ss;
var r = [
  ["Punto de pedido", pp, "num"],
  ["Stock de seguridad", ss, "num"],
  ["Consumo medio durante el plazo de entrega", v.cm * v.pm, "num"],
];
if (v.cm > 0) r.push(["Días que cubre el stock de seguridad", ss / v.cm, "dias"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">stock de seguridad = consumo máximo × plazo máximo − consumo medio × plazo medio</code>
<code class="formula">punto de pedido = consumo medio × plazo medio + stock de seguridad</code>
<p>Cuando las existencias bajan hasta el punto de pedido, es el momento de pedir: lo que queda cubre el consumo normal mientras llega el pedido, y el stock de seguridad cubre un consumo más alto o un retraso del proveedor.</p>
<h2>Ejemplo</h2>
<p>Si vendes 20 unidades al día (30 en los días fuertes) y el proveedor tarda 5 días (7 como mucho), el stock de seguridad es 30 × 7 − 20 × 5 = 110 unidades y el punto de pedido es 100 + 110 = <strong>210 unidades</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Este método cubre el peor caso a la vez en consumo y en plazo, así que es prudente. Si el stock te sale caro de mantener, revisa los máximos con datos reales y ajústalos.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre stock de seguridad y stock mínimo?", "Se suelen usar como sinónimos: es la reserva que no deberías tocar en condiciones normales y que te protege de las roturas de stock."),
            ("¿De dónde saco el consumo máximo?", "Del historial de ventas: el consumo de los días o semanas más fuertes, sin contar picos excepcionales que no se vayan a repetir."),
            ("¿Cuánto pido cada vez?", "El punto de pedido dice cuándo pedir; cuánto pedir lo puedes calcular con la cantidad económica de pedido (fórmula de Wilson)."),
        ],
        "relacionadas": ["rotacion-inventario", "cantidad-economica-pedido", "punto-equilibrio", "margen-beneficio"],
    },
    {
        "slug": "cantidad-economica-pedido",
        "titulo": "Cantidad económica de pedido (Wilson)",
        "titulo_seo": "Calculadora de la cantidad económica de pedido (EOQ, fórmula de Wilson)",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula con la fórmula de Wilson (EOQ) cuántas unidades pedir cada vez para que el coste de hacer pedidos y de almacenar sea el mínimo.",
        "palabras": ["cantidad economica de pedido", "formula de wilson", "eoq", "lote economico de compra", "cuanto pedir cada vez", "modelo de wilson inventario"],
        "intro": "Escribe la demanda anual, lo que cuesta hacer un pedido y lo que cuesta guardar una unidad un año. Te decimos cuánto pedir cada vez y cuántos pedidos hacer.",
        "campos": [
            {"id": "d", "etiqueta": "Demanda al año", "valor": 12000, "unidad": "unidades", "min": 1, "paso": 1},
            {"id": "s", "etiqueta": "Coste de hacer un pedido", "valor": 50, "unidad": "€", "min": 0.01, "paso": 1, "ayuda": "Transporte fijo, gestión administrativa y recepción de cada pedido, sin contar el precio de la mercancía."},
            {"id": "h", "etiqueta": "Coste de almacenar una unidad un año", "valor": 2, "unidad": "€", "min": 0.01, "paso": 0.1, "ayuda": "Espacio, seguros, mermas y el coste del dinero inmovilizado. Suele ser entre el 15 % y el 30 % del precio de la unidad."},
        ],
        "calculo": r"""
var q = Math.sqrt(2 * v.d * v.s / v.h);
var n = v.d / q;
var cp = n * v.s, ca = q / 2 * v.h;
return [
  ["Cantidad económica por pedido", q, "num"],
  ["Pedidos al año", n, "num"],
  ["Días entre pedidos", 365 / n, "dias"],
  ["Coste anual de hacer pedidos", cp, "eur"],
  ["Coste anual de almacenaje", ca, "eur"],
  ["Coste anual total", cp + ca, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Q = √(2 × demanda anual × coste por pedido / coste de almacenaje por unidad y año)</code>
<p>Pedir poco cada vez obliga a hacer muchos pedidos; pedir mucho llena el almacén. La fórmula de Wilson busca el punto en el que la suma de los dos costes es mínima, que es cuando los dos son iguales.</p>
<h2>Ejemplo</h2>
<p>Con una demanda de 12.000 unidades al año, 50 € por pedido y 2 € por unidad almacenada un año, Q = √(2 × 12.000 × 50 / 2) = <strong>775 unidades</strong> por pedido. Son unos 15,5 pedidos al año, uno cada 24 días, con un coste de 775 € en pedidos y 775 € en almacenaje.</p>
<h2>Limitaciones</h2>
<p>El modelo supone que la demanda es constante y que el precio no cambia con la cantidad. Si el proveedor hace descuentos por volumen, compara el coste total con y sin descuento antes de decidir.</p>
""",
        "faq": [
            ("¿Qué incluye el coste de almacenaje?", "El alquiler del espacio, los seguros, las mermas y la obsolescencia y lo que te costaría el dinero que tienes parado en stock."),
            ("¿Y si el resultado no es un número redondo?", "Redondea a la caja o al lote que vende el proveedor. Cerca del óptimo el coste total cambia muy poco."),
            ("¿Cuándo hago el pedido?", "Cuando el stock baje al punto de pedido, que depende del consumo diario y del plazo de entrega."),
        ],
        "relacionadas": ["punto-pedido-stock-seguridad", "rotacion-inventario", "precio-unitario-oferta", "punto-equilibrio"],
    },
    {
        "slug": "tasa-conversion-ecommerce",
        "titulo": "Tasa de conversión de una tienda online",
        "titulo_seo": "Calculadora de la tasa de conversión de una tienda online y ventas por visita",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula la tasa de conversión de tu tienda online, el ingreso por visita y cuánto venderías más si mejoras la conversión.",
        "palabras": ["tasa de conversion", "calcular tasa de conversion", "conversion ecommerce", "ingreso por visita", "tasa de conversion tienda online", "porcentaje de conversion"],
        "intro": "Escribe las visitas, los pedidos y el ticket medio de tu tienda. Te damos la tasa de conversión y lo que ganarías subiéndola.",
        "campos": [
            {"id": "vis", "etiqueta": "Visitas (sesiones)", "valor": 20000, "unidad": "visitas", "min": 1, "paso": 100},
            {"id": "ped", "etiqueta": "Pedidos", "valor": 300, "unidad": "pedidos", "min": 0, "paso": 1},
            {"id": "tic", "etiqueta": "Ticket medio (sin IVA)", "valor": 60, "unidad": "€", "min": 0, "paso": 1},
            {"id": "obj", "etiqueta": "Tasa de conversión objetivo", "valor": 2, "unidad": "%", "min": 0, "max": 100, "paso": 0.1},
        ],
        "calculo": r"""
var tc = v.ped / v.vis * 100;
var ventas = v.ped * v.tic;
var pobj = v.vis * v.obj / 100;
return [
  ["Tasa de conversión", tc, "pct"],
  ["Ventas", ventas, "eur"],
  ["Ingreso por visita", ventas / v.vis, "eur"],
  ["Visitas por pedido", v.ped > 0 ? v.vis / v.ped : 0, "num"],
  ["Pedidos con la conversión objetivo", pobj, "num"],
  ["Ventas con la conversión objetivo", pobj * v.tic, "eur"],
  ["Diferencia de ventas", (pobj - v.ped) * v.tic, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">tasa de conversión = pedidos / visitas × 100</code>
<code class="formula">ingreso por visita = ventas / visitas</code>
<h2>Ejemplo</h2>
<p>Una tienda con 20.000 visitas y 300 pedidos tiene una conversión del <strong>1,5 %</strong>. Con un ticket medio de 60 € vende 18.000 €, 0,90 € por visita. Si sube la conversión al 2 % con las mismas visitas, haría 400 pedidos y 24.000 €: 6.000 € más.</p>
<h2>Cómo interpretarlo</h2>
<p>Las tasas de conversión cambian mucho según el sector, el precio y el origen de las visitas. Lo más útil es comparar tu tienda consigo misma: por meses, por canal (buscadores, anuncios, redes) y por dispositivo.</p>
""",
        "faq": [
            ("¿Qué es una buena tasa de conversión?", "En muchas tiendas online está entre el 1 % y el 3 %. Productos caros o de compra pensada convierten menos; productos baratos o de recompra, más."),
            ("¿Visitas o usuarios?", "Lo habitual es usar sesiones (visitas). Si usas usuarios únicos, la tasa sale más alta: elige uno y úsalo siempre."),
            ("¿Qué es más fácil, subir la conversión o las visitas?", "Depende. Mejorar la conversión aprovecha el tráfico que ya pagas, y su efecto se multiplica cuando después consigues más visitas."),
        ],
        "relacionadas": ["ticket-medio", "roas-publicidad", "porcentaje", "roi-marketing"],
    },
    {
        "slug": "ticket-medio",
        "titulo": "Ticket medio y ventas necesarias",
        "titulo_seo": "Calculadora del ticket medio y de las ventas necesarias para un objetivo",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ticket medio de tu negocio, los artículos por ticket y cuántas ventas o qué ticket necesitas para llegar a tu objetivo de facturación.",
        "palabras": ["ticket medio", "como calcular el ticket medio", "ticket promedio", "valor medio del pedido", "articulos por ticket", "ventas necesarias objetivo"],
        "intro": "Escribe lo que has vendido, cuántos tickets has hecho y tu objetivo. Te damos el ticket medio y lo que necesitas para llegar a la meta.",
        "campos": [
            {"id": "ven", "etiqueta": "Ventas del periodo", "valor": 45000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tk", "etiqueta": "Número de tickets o pedidos", "valor": 1500, "unidad": "tickets", "min": 1, "paso": 1},
            {"id": "art", "etiqueta": "Artículos vendidos (opcional)", "valor": 3000, "unidad": "artículos", "min": 0, "paso": 1, "ayuda": "Pon 0 si no lo sabes."},
            {"id": "obj", "etiqueta": "Objetivo de ventas para el periodo", "valor": 60000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var tm = v.ven / v.tk;
var r = [
  ["Ticket medio", tm, "eur"],
];
if (v.art > 0) {
  r.push(["Artículos por ticket", v.art / v.tk, "num"]);
  r.push(["Precio medio por artículo", v.ven / v.art, "eur"]);
}
if (tm > 0) r.push(["Tickets necesarios con tu ticket medio", v.obj / tm, "num"]);
r.push(["Ticket medio necesario con tus tickets", v.obj / v.tk, "eur"]);
r.push(["Ventas que faltan", Math.max(0, v.obj - v.ven), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ticket medio = ventas / número de tickets</code>
<code class="formula">artículos por ticket = artículos vendidos / tickets</code>
<code class="formula">tickets necesarios = objetivo / ticket medio</code>
<h2>Ejemplo</h2>
<p>Una tienda que ha vendido 45.000 € en 1.500 tickets tiene un ticket medio de <strong>30 €</strong>, con 2 artículos por ticket a 15 € cada uno. Para llegar a 60.000 € necesitaría 2.000 tickets con ese ticket medio, o subir el ticket medio a 40 € con los mismos clientes.</p>
<h2>Cómo subir el ticket medio</h2>
<p>Las formas más habituales son ofrecer productos complementarios, packs, un umbral de envío gratis algo por encima del ticket actual o versiones superiores del mismo producto.</p>
""",
        "faq": [
            ("¿Incluyo el IVA?", "Puedes calcularlo con o sin IVA, pero usa siempre el mismo criterio. Para analizar márgenes es mejor sin IVA."),
            ("¿Cuento las devoluciones?", "Lo más correcto es restar las devoluciones de las ventas y no contar como ticket las que se devuelven enteras."),
            ("¿Qué es mejor, más tickets o un ticket más alto?", "Las dos cosas suben las ventas, pero subir el ticket suele ser más barato que conseguir clientes nuevos."),
        ],
        "relacionadas": ["tasa-conversion-ecommerce", "margen-beneficio", "punto-equilibrio", "porcentaje"],
    },
    {
        "slug": "comision-tpv-pasarela",
        "titulo": "Comisión del TPV o la pasarela de pago",
        "titulo_seo": "Calculadora de comisiones del TPV, Stripe, PayPal o Bizum: cuánto recibes y cuánto cobrar",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto te cobra el TPV o la pasarela de pago por cada venta, cuánto recibes y cuánto debes cobrar para recibir una cantidad exacta.",
        "palabras": ["comision tpv", "comision paypal calculadora", "comision stripe", "cuanto me cobra paypal", "cuanto cobrar para recibir", "comision pasarela de pago"],
        "intro": "Escribe el importe y la comisión de tu TPV o pasarela de pago (porcentaje y parte fija). Te decimos cuánto te llega y cuánto cobrar para recibir lo que quieres.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la venta", "valor": 100, "unidad": "€", "min": 0, "paso": 1},
            {"id": "pct", "etiqueta": "Comisión en porcentaje", "valor": 1.4, "unidad": "%", "min": 0, "max": 99, "paso": 0.01, "ayuda": "Mírala en tu contrato o en la web de tu proveedor: cambia según el tipo de tarjeta y el país."},
            {"id": "fij", "etiqueta": "Comisión fija por operación", "valor": 0.25, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "ops", "etiqueta": "Ventas al mes", "valor": 200, "unidad": "ventas", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var com = v.imp * v.pct / 100 + v.fij;
var cobrar = (v.imp + v.fij) / (1 - v.pct / 100);
return [
  ["Comisión por venta", com, "eur"],
  ["Lo que recibes", v.imp - com, "eur"],
  ["Comisión real en porcentaje", v.imp > 0 ? com / v.imp * 100 : 0, "pct"],
  ["Importe a cobrar para recibir " + String(v.imp).replace(".", ",") + " €", cobrar, "eur"],
  ["Comisiones al mes", com * v.ops, "eur"],
  ["Comisiones al año", com * v.ops * 12, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">comisión = importe × porcentaje + parte fija</code>
<code class="formula">importe a cobrar para recibir X = (X + parte fija) / (1 − porcentaje)</code>
<p>Para recibir una cantidad exacta no basta con sumarle la comisión, porque la comisión también se cobra sobre lo que añades.</p>
<h2>Ejemplo</h2>
<p>Con una comisión del 1,4 % más 0,25 €, una venta de 100 € paga 1,65 € y te llegan 98,35 €. Para recibir 100 € exactos tendrías que cobrar (100 + 0,25) / 0,986 = <strong>101,67 €</strong>. Con 200 ventas al mes, las comisiones suman 330 € al mes y 3.960 € al año.</p>
<h2>La parte fija pesa en las ventas pequeñas</h2>
<p>En una venta de 5 €, una comisión fija de 0,25 € es un 5 % por sí sola. Por eso a algunos negocios les compensa poner un importe mínimo para pagar con tarjeta, si su contrato lo permite.</p>
""",
        "faq": [
            ("¿Dónde veo mi comisión?", "En el contrato del TPV con tu banco o en la página de tarifas de la pasarela de pago. Suele variar según la tarjeta (europea o no, de empresa o particular) y la moneda."),
            ("¿Puedo cobrar la comisión al cliente?", "La directiva europea de servicios de pago (Directiva (UE) 2015/2366, artículo 62), aplicada en España por el Real Decreto-ley 19/2018, no permite aplicar recargos por pagar con las tarjetas de consumo más habituales. Lo habitual es incluir el coste en el precio."),
            ("¿Las comisiones son gasto deducible?", "Sí: para un negocio son un gasto más de la actividad, como cualquier otro servicio bancario."),
        ],
        "relacionadas": ["margen-beneficio", "porcentaje", "precio-venta-amazon", "comision-ventas"],
    },
    {
        "slug": "cpm-cpc-ctr",
        "titulo": "CPM, CPC y CTR de una campaña",
        "titulo_seo": "Calculadora de CPM, CPC y CTR: métricas de una campaña de publicidad online",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el CPM, el CPC, el CTR y el coste por conversión de una campaña de publicidad a partir de la inversión, las impresiones y los clics.",
        "palabras": ["cpm", "cpc", "ctr", "calcular cpm", "coste por clic", "coste por mil impresiones", "porcentaje de clics", "coste por conversion"],
        "intro": "Escribe lo que has gastado en la campaña, las impresiones, los clics y las conversiones. Te damos las métricas principales para compararla con otras.",
        "campos": [
            {"id": "inv", "etiqueta": "Inversión en la campaña", "valor": 500, "unidad": "€", "min": 0, "paso": 1},
            {"id": "imp", "etiqueta": "Impresiones", "valor": 100000, "unidad": "impresiones", "min": 1, "paso": 1},
            {"id": "cli", "etiqueta": "Clics", "valor": 1500, "unidad": "clics", "min": 0, "paso": 1},
            {"id": "con", "etiqueta": "Conversiones (ventas, registros…)", "valor": 45, "unidad": "conversiones", "min": 0, "paso": 1, "ayuda": "Pon 0 si no las mides."},
        ],
        "calculo": r"""
if (v.cli > v.imp) return "Los clics no pueden ser más que las impresiones.";
if (v.con > v.cli) return "Las conversiones no pueden ser más que los clics.";
var r = [
  ["CPM (coste por mil impresiones)", v.inv / v.imp * 1000, "eur"],
  ["CTR (porcentaje de clics)", v.cli / v.imp * 100, "pct"],
];
if (v.cli > 0) r.push(["CPC (coste por clic)", v.inv / v.cli, "eur"]);
if (v.con > 0) {
  r.push(["Tasa de conversión de los clics", v.con / v.cli * 100, "pct"]);
  r.push(["Coste por conversión (CPA)", v.inv / v.con, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">CPM = inversión / impresiones × 1.000</code>
<code class="formula">CTR = clics / impresiones × 100</code>
<code class="formula">CPC = inversión / clics</code>
<code class="formula">CPA = inversión / conversiones</code>
<h2>Ejemplo</h2>
<p>Una campaña de 500 € con 100.000 impresiones tiene un CPM de <strong>5 €</strong>. Con 1.500 clics, el CTR es del 1,5 % y cada clic cuesta 0,33 €. Si 45 de esos clics compran, la conversión es del 3 % y cada venta ha costado 11,11 € de publicidad.</p>
<h2>Cómo interpretarlo</h2>
<p>El CTR mide si el anuncio llama la atención; la conversión, si la página convence. Un CPC bajo no sirve de mucho si los clics no compran: la métrica que manda es el coste por conversión comparado con lo que ganas en cada venta.</p>
""",
        "faq": [
            ("¿Qué es un buen CTR?", "Depende mucho del canal: en anuncios de búsqueda suele ser bastante más alto que en anuncios gráficos o en redes sociales. Compara siempre con campañas parecidas tuyas."),
            ("¿Relación entre CPM y CPC?", "CPC = CPM / (1.000 × CTR). Con un CPM de 5 € y un CTR del 1,5 %, el clic sale a 5 / 15 = 0,33 €."),
            ("¿Qué coste por conversión me puedo permitir?", "Como máximo, el beneficio que te deja una venta (o el valor de vida del cliente, si repite). Por encima, la campaña pierde dinero."),
        ],
        "relacionadas": ["roas-publicidad", "tasa-conversion-ecommerce", "coste-adquisicion-cliente-cac", "roi-marketing"],
    },
    {
        "slug": "churn-mrr-suscripciones",
        "titulo": "Churn y MRR de un negocio de suscripción",
        "titulo_seo": "Calculadora de churn y MRR: tasa de bajas e ingresos recurrentes de una suscripción",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula la tasa de bajas (churn), el MRR, el ARR y cómo evolucionarán tus suscriptores e ingresos en los próximos meses.",
        "palabras": ["churn", "tasa de churn", "mrr", "arr", "ingresos recurrentes", "tasa de cancelacion", "calcular churn suscripciones", "saas metricas"],
        "intro": "Escribe cuántos clientes tenías a principio de mes, las altas y las bajas y la cuota media. Te damos el churn, el MRR y una proyección.",
        "campos": [
            {"id": "ini", "etiqueta": "Clientes a principio de mes", "valor": 800, "unidad": "clientes", "min": 1, "paso": 1},
            {"id": "alt", "etiqueta": "Altas en el mes", "valor": 60, "unidad": "clientes", "min": 0, "paso": 1},
            {"id": "baj", "etiqueta": "Bajas en el mes", "valor": 40, "unidad": "clientes", "min": 0, "paso": 1},
            {"id": "cuo", "etiqueta": "Cuota media mensual por cliente", "valor": 25, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "mes", "etiqueta": "Meses a proyectar", "valor": 12, "unidad": "meses", "min": 1, "max": 120, "paso": 1},
        ],
        "calculo": r"""
if (v.baj > v.ini) return "Las bajas no pueden ser más que los clientes de principio de mes.";
var ch = v.baj / v.ini;
var fin = v.ini + v.alt - v.baj;
var n = fin;
for (var i = 0; i < v.mes; i++) n = n * (1 - ch) + v.alt;
var r = [
  ["Churn mensual", ch * 100, "pct"],
  ["Retención mensual", (1 - ch) * 100, "pct"],
  ["Churn anual equivalente", (1 - Math.pow(1 - ch, 12)) * 100, "pct"],
  ["Clientes a final de mes", fin, "int"],
  ["MRR (ingresos recurrentes al mes)", fin * v.cuo, "eur"],
  ["ARR (ingresos recurrentes al año)", fin * v.cuo * 12, "eur"],
];
if (ch > 0) {
  r.push(["Vida media de un cliente", 1 / ch, "meses"]);
  r.push(["Clientes máximos con estas altas y este churn", v.alt / ch, "int"]);
}
r.push(["Clientes previstos en " + v.mes + " meses", n, "int"]);
r.push(["MRR previsto en " + v.mes + " meses", n * v.cuo, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">churn = bajas del mes / clientes a principio de mes</code>
<code class="formula">MRR = clientes × cuota media mensual</code>
<code class="formula">churn anual = 1 − (1 − churn mensual)<sup>12</sup></code>
<code class="formula">clientes máximos = altas al mes / churn</code>
<p>La proyección supone que cada mes entran las mismas altas y se va el mismo porcentaje de clientes.</p>
<h2>Ejemplo</h2>
<p>Con 800 clientes, 60 altas y 40 bajas, el churn es del <strong>5 %</strong> mensual (un 46 % al año) y acabas el mes con 820 clientes. A 25 € de media, el MRR es de 20.500 €. Un cliente dura de media 20 meses y, con 60 altas al mes, el negocio se estancaría en torno a 1.200 clientes.</p>
<h2>Por qué importa tanto el churn</h2>
<p>El número de clientes máximos muestra el techo: si no bajas el churn, por muchas altas que consigas el negocio deja de crecer al llegar a ese punto.</p>
""",
        "faq": [
            ("¿Qué es un buen churn?", "Depende del tipo de cliente y del precio. En suscripciones a empresas suele ser bastante más bajo que en suscripciones a particulares. Lo importante es que baje con el tiempo."),
            ("¿Churn de clientes o de ingresos?", "Esta calculadora mide el churn de clientes. El de ingresos tiene en cuenta además las subidas y bajadas de plan de los que se quedan."),
            ("¿Cómo se relaciona con el valor de vida del cliente?", "La vida media es 1 / churn. Multiplicada por la cuota y el margen, da el valor de vida del cliente (LTV)."),
        ],
        "relacionadas": ["valor-vida-cliente-ltv", "coste-adquisicion-cliente-cac", "ticket-medio", "variacion-porcentual"],
    },
    {
        "slug": "fondo-de-maniobra",
        "titulo": "Fondo de maniobra y ratios de liquidez",
        "titulo_seo": "Calculadora del fondo de maniobra y de los ratios de liquidez, tesorería y disponibilidad",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el fondo de maniobra de una empresa y sus ratios de liquidez, prueba ácida y disponibilidad a partir del balance, con su interpretación.",
        "palabras": ["fondo de maniobra", "capital circulante", "ratio de liquidez", "prueba acida", "ratio de tesoreria", "ratio de disponibilidad", "calcular fondo de maniobra"],
        "intro": "Copia del balance el activo corriente desglosado y el pasivo corriente. Te damos el fondo de maniobra y los ratios de liquidez.",
        "campos": [
            {"id": "exi", "etiqueta": "Existencias", "valor": 40000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "deu", "etiqueta": "Clientes y otras cuentas a cobrar", "valor": 60000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tes", "etiqueta": "Tesorería (caja y bancos)", "valor": 20000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "pc", "etiqueta": "Pasivo corriente (deudas a menos de un año)", "valor": 80000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var ac = v.exi + v.deu + v.tes;
if (v.pc <= 0) return "Escribe un pasivo corriente mayor que 0.";
var liq = ac / v.pc;
var ver = liq < 1 ? "Riesgo: el activo corriente no cubre las deudas a corto plazo" : (liq < 1.5 ? "Ajustada: cubre las deudas con poco margen" : (liq <= 2.5 ? "Holgada" : "Muy alta: quizá hay recursos ociosos"));
return [
  ["Fondo de maniobra", ac - v.pc, "eur"],
  ["Activo corriente", ac, "eur"],
  ["Ratio de liquidez", liq, "num"],
  ["Prueba ácida (sin existencias)", (v.deu + v.tes) / v.pc, "num"],
  ["Ratio de disponibilidad (solo tesorería)", v.tes / v.pc, "num"],
  ["Situación según la liquidez", ver, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">fondo de maniobra = activo corriente − pasivo corriente</code>
<code class="formula">liquidez = activo corriente / pasivo corriente</code>
<code class="formula">prueba ácida = (activo corriente − existencias) / pasivo corriente</code>
<code class="formula">disponibilidad = tesorería / pasivo corriente</code>
<h2>Ejemplo</h2>
<p>Una empresa con 40.000 € en existencias, 60.000 € por cobrar y 20.000 € en el banco tiene 120.000 € de activo corriente. Si debe 80.000 € a corto plazo, su fondo de maniobra es de <strong>40.000 €</strong> y su liquidez de 1,5. Sin contar las existencias, la prueba ácida es 1: podría pagar todo lo que debe a corto con lo que cobra y lo que tiene.</p>
<h2>Cómo interpretarlo</h2>
<p>Un fondo de maniobra positivo indica que los bienes y derechos que se convierten en dinero en menos de un año cubren las deudas de ese plazo. Las referencias de la tabla son orientativas: un supermercado que cobra al contado y paga a 60 días puede vivir con un fondo de maniobra negativo sin problemas.</p>
""",
        "faq": [
            ("¿Un fondo de maniobra negativo es malo?", "Suele ser una señal de alerta, pero no siempre: en negocios que cobran antes de pagar a los proveedores es normal."),
            ("¿Por qué la prueba ácida quita las existencias?", "Porque son lo más difícil de convertir en dinero rápido: primero hay que venderlas y luego cobrarlas."),
            ("¿De dónde saco los datos?", "Del balance de situación: el activo corriente y el pasivo corriente aparecen en apartados separados."),
        ],
        "relacionadas": ["periodo-medio-cobro-pago", "roe-roa-rentabilidad", "deuda-ebitda-empresa", "punto-equilibrio"],
    },
    {
        "slug": "periodo-medio-cobro-pago",
        "titulo": "Periodo medio de cobro, de pago y ciclo de caja",
        "titulo_seo": "Calculadora del periodo medio de cobro, de pago y del ciclo de caja (periodo de maduración)",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántos días tardas de media en cobrar a tus clientes y en pagar a tus proveedores, los días de existencias y el ciclo de caja.",
        "palabras": ["periodo medio de cobro", "periodo medio de pago", "ciclo de caja", "periodo de maduracion", "dias de cobro", "pmc pmp", "ciclo de conversion de efectivo"],
        "intro": "Escribe las ventas y compras del año y lo que tienes pendiente de cobrar, de pagar y en almacén. Te damos los días de cada parte y el ciclo de caja.",
        "campos": [
            {"id": "ven", "etiqueta": "Ventas del año", "valor": 600000, "unidad": "€", "min": 1, "paso": 1000},
            {"id": "cli", "etiqueta": "Saldo de clientes (pendiente de cobro)", "valor": 90000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "com", "etiqueta": "Compras del año", "valor": 400000, "unidad": "€", "min": 1, "paso": 1000},
            {"id": "pro", "etiqueta": "Saldo de proveedores (pendiente de pago)", "valor": 50000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "cv", "etiqueta": "Coste de las ventas del año", "valor": 380000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "Pon 0 si no tienes existencias o no lo sabes."},
            {"id": "exi", "etiqueta": "Existencias medias", "valor": 47500, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var pmc = v.cli / v.ven * 365;
var pmp = v.pro / v.com * 365;
var pmx = v.cv > 0 ? v.exi / v.cv * 365 : 0;
var ciclo = pmx + pmc - pmp;
return [
  ["Periodo medio de cobro", pmc, "dias"],
  ["Periodo medio de pago", pmp, "dias"],
  ["Días de existencias", pmx, "dias"],
  ["Ciclo de caja", ciclo, "dias"],
  ["Dinero que necesitas financiar (aprox.)", Math.max(0, ciclo) * v.cv / 365, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">periodo medio de cobro = saldo de clientes / ventas × 365</code>
<code class="formula">periodo medio de pago = saldo de proveedores / compras × 365</code>
<code class="formula">días de existencias = existencias medias / coste de las ventas × 365</code>
<code class="formula">ciclo de caja = días de existencias + cobro − pago</code>
<h2>Ejemplo</h2>
<p>Con 600.000 € de ventas y 90.000 € por cobrar, tardas <strong>54,75 días</strong> en cobrar. Con 400.000 € de compras y 50.000 € por pagar, pagas a 45,6 días. Las existencias duran 45,6 días. El ciclo de caja es de 45,6 + 54,75 − 45,6 = 54,75 días: ese es el tiempo que tu dinero está inmovilizado, unos 57.000 € que hay que financiar.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más corto el ciclo de caja, menos dinero necesitas para funcionar. Se acorta cobrando antes, teniendo menos stock o pagando más tarde, dentro de los plazos legales.</p>
""",
        "faq": [
            ("¿Incluyo el IVA en los saldos?", "Los saldos de clientes y proveedores suelen llevar IVA y las ventas y compras de la cuenta de resultados no. Para afinar, quita el IVA de los saldos o súmalo a ventas y compras."),
            ("¿Qué plazo máximo de pago hay en España?", "La Ley 3/2004 de lucha contra la morosidad fija 30 días por defecto y permite pactar hasta 60 días entre empresas."),
            ("¿Qué significa un ciclo de caja negativo?", "Que cobras y vendes antes de pagar a tus proveedores: ellos financian tu actividad, como pasa en muchos supermercados."),
        ],
        "relacionadas": ["fondo-de-maniobra", "rotacion-inventario", "interes-de-demora", "descuento-pronto-pago"],
    },
    {
        "slug": "roe-roa-rentabilidad",
        "titulo": "ROE y ROA: rentabilidad financiera y económica",
        "titulo_seo": "Calculadora de ROE y ROA: rentabilidad financiera y económica de una empresa",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ROE (rentabilidad financiera) y el ROA (rentabilidad económica) de una empresa a partir del beneficio, el activo y el patrimonio neto.",
        "palabras": ["roe", "roa", "rentabilidad financiera", "rentabilidad economica", "calcular roe", "calcular roa", "return on equity", "apalancamiento financiero"],
        "intro": "Escribe el beneficio antes de intereses e impuestos, el beneficio neto, el activo total y el patrimonio neto. Te damos el ROE, el ROA y el efecto del endeudamiento.",
        "campos": [
            {"id": "bait", "etiqueta": "Beneficio antes de intereses e impuestos (BAII)", "valor": 120000, "unidad": "€", "paso": 1000},
            {"id": "bn", "etiqueta": "Beneficio neto", "valor": 75000, "unidad": "€", "paso": 1000},
            {"id": "act", "etiqueta": "Activo total", "valor": 1000000, "unidad": "€", "min": 1, "paso": 1000},
            {"id": "pn", "etiqueta": "Patrimonio neto (fondos propios)", "valor": 500000, "unidad": "€", "min": 1, "paso": 1000},
            {"id": "ven", "etiqueta": "Ventas (opcional)", "valor": 1500000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "Para separar el margen y la rotación. Pon 0 si no lo necesitas."},
        ],
        "calculo": r"""
if (v.pn > v.act) return "El patrimonio neto no puede ser mayor que el activo total.";
var r = [
  ["ROE (rentabilidad financiera)", v.bn / v.pn * 100, "pct"],
  ["ROA (rentabilidad económica)", v.bait / v.act * 100, "pct"],
  ["Apalancamiento (activo / patrimonio)", v.act / v.pn, "num"],
  ["Endeudamiento (deudas / activo)", (v.act - v.pn) / v.act * 100, "pct"],
];
if (v.ven > 0) {
  r.push(["Margen sobre ventas (BAII / ventas)", v.bait / v.ven * 100, "pct"]);
  r.push(["Rotación del activo (ventas / activo)", v.ven / v.act, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ROE = beneficio neto / patrimonio neto × 100</code>
<code class="formula">ROA = BAII / activo total × 100</code>
<code class="formula">ROA = margen sobre ventas × rotación del activo</code>
<h2>Ejemplo</h2>
<p>Una empresa con 1.000.000 € de activo, financiada a medias con fondos propios y deuda, gana 120.000 € antes de intereses e impuestos y 75.000 € netos. Su ROA es del <strong>12 %</strong> y su ROE del <strong>15 %</strong>. Con 1.500.000 € de ventas, el margen es del 8 % y el activo rota 1,5 veces al año (8 % × 1,5 = 12 %).</p>
<h2>Cómo interpretarlo</h2>
<p>El ROA mide lo bien que la empresa rentabiliza todo lo que tiene, sin importar cómo se financia. El ROE mide lo que ganan los socios por cada euro que han puesto. Si el ROA es mayor que el coste de la deuda, endeudarse sube el ROE (apalancamiento positivo); si es menor, lo baja.</p>
""",
        "faq": [
            ("¿Por qué el ROA usa el BAII y el ROE el beneficio neto?", "El ROA mide la rentabilidad de los activos antes de pagar a quien los financia (bancos y Hacienda); el ROE, lo que queda para los socios. Algunas fuentes usan el beneficio neto en los dos: elige un criterio y úsalo siempre."),
            ("¿Qué es un buen ROE?", "Depende del sector y del riesgo. Lo útil es compararlo con empresas parecidas y con lo que el socio podría ganar en otra inversión de riesgo similar."),
            ("¿Uso el activo de final de año o el medio?", "Lo más preciso es la media entre el principio y el final del año, sobre todo si la empresa ha crecido mucho."),
        ],
        "relacionadas": ["fondo-de-maniobra", "deuda-ebitda-empresa", "margen-beneficio", "apalancamiento-rentabilidad"],
    },
    {
        "slug": "margen-contribucion",
        "titulo": "Margen de contribución",
        "titulo_seo": "Calculadora del margen de contribución unitario, total y en porcentaje",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el margen de contribución por unidad, el total, el ratio sobre ventas y cuántas unidades necesitas vender para cubrir los costes fijos.",
        "palabras": ["margen de contribucion", "margen de contribucion unitario", "ratio de contribucion", "costes variables", "contribucion marginal", "calcular margen de contribucion"],
        "intro": "Escribe el precio de venta, el coste variable de cada unidad, las unidades vendidas y tus costes fijos. Te damos el margen de contribución y lo que deja para cubrir los fijos.",
        "campos": [
            {"id": "pre", "etiqueta": "Precio de venta por unidad (sin IVA)", "valor": 50, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "cvu", "etiqueta": "Coste variable por unidad", "valor": 30, "unidad": "€", "min": 0, "paso": 0.5, "ayuda": "Materia prima, envío, comisiones… todo lo que sube con cada unidad vendida."},
            {"id": "uds", "etiqueta": "Unidades vendidas", "valor": 1000, "unidad": "unidades", "min": 0, "paso": 1},
            {"id": "cf", "etiqueta": "Costes fijos del periodo", "valor": 15000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
if (v.pre <= 0) return "Escribe un precio de venta mayor que 0.";
var mcu = v.pre - v.cvu;
var r = [
  ["Margen de contribución por unidad", mcu, "eur"],
  ["Ratio de contribución", mcu / v.pre * 100, "pct"],
  ["Margen de contribución total", mcu * v.uds, "eur"],
  ["Beneficio tras costes fijos", mcu * v.uds - v.cf, "eur"],
];
if (mcu > 0) {
  r.push(["Unidades para cubrir los costes fijos", v.cf / mcu, "num"]);
  r.push(["Ventas para cubrir los costes fijos", v.cf / (mcu / v.pre), "eur"]);
} else r.push(["Aviso", "Cada unidad vendida no cubre ni su coste variable", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">margen de contribución unitario = precio − coste variable unitario</code>
<code class="formula">ratio de contribución = margen unitario / precio × 100</code>
<code class="formula">beneficio = margen unitario × unidades − costes fijos</code>
<h2>Ejemplo</h2>
<p>Un producto que se vende a 50 € y tiene 30 € de costes variables deja <strong>20 €</strong> por unidad, un 40 % del precio. Con 1.000 unidades, el margen de contribución total es de 20.000 €; tras pagar 15.000 € de costes fijos quedan 5.000 € de beneficio. Para cubrir los fijos hacen falta 750 unidades, es decir, 37.500 € de ventas.</p>
<h2>Para qué sirve</h2>
<p>El margen de contribución dice cuánto aporta cada venta a pagar los costes fijos y, una vez cubiertos, al beneficio. Sirve para decidir qué productos empujar, si aceptar un pedido con descuento o si conviene dejar de vender algo.</p>
""",
        "faq": [
            ("¿En qué se diferencia del margen bruto?", "El margen bruto resta el coste de la mercancía; el de contribución resta todos los costes variables, incluidos envíos, comisiones de venta o de pago."),
            ("¿Es lo mismo que el punto de equilibrio?", "Están relacionados: el punto de equilibrio son los costes fijos divididos entre el margen de contribución unitario."),
            ("¿Un producto con margen de contribución bajo se debe eliminar?", "No necesariamente: si es positivo, ayuda a pagar los fijos. Lo que no tiene sentido es vender por debajo del coste variable, salvo como estrategia puntual."),
        ],
        "relacionadas": ["punto-equilibrio", "margen-beneficio", "apalancamiento-operativo", "margen-vs-markup"],
    },
    {
        "slug": "ebitda-margen",
        "titulo": "EBITDA y margen EBITDA",
        "titulo_seo": "Calculadora de EBITDA y margen EBITDA a partir de la cuenta de resultados",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el EBITDA y el margen EBITDA de una empresa desde el beneficio neto o desde los ingresos y gastos, con el EBIT y el margen neto.",
        "palabras": ["ebitda", "calcular ebitda", "margen ebitda", "ebit", "beneficio operativo", "resultado de explotacion", "ebitda formula"],
        "intro": "Escribe el beneficio neto, los impuestos, los intereses, las amortizaciones y las ventas. Te damos el EBITDA, el EBIT y sus márgenes.",
        "campos": [
            {"id": "ven", "etiqueta": "Ventas (cifra de negocio)", "valor": 2000000, "unidad": "€", "min": 1, "paso": 1000},
            {"id": "bn", "etiqueta": "Beneficio neto", "valor": 150000, "unidad": "€", "paso": 1000},
            {"id": "imp", "etiqueta": "Impuesto sobre beneficios", "valor": 50000, "unidad": "€", "paso": 1000},
            {"id": "int", "etiqueta": "Gastos financieros netos (intereses)", "valor": 40000, "unidad": "€", "paso": 1000},
            {"id": "amo", "etiqueta": "Amortizaciones y deterioros", "valor": 110000, "unidad": "€", "min": 0, "paso": 1000},
        ],
        "calculo": r"""
var ebit = v.bn + v.imp + v.int;
var ebitda = ebit + v.amo;
return [
  ["EBITDA", ebitda, "eur"],
  ["Margen EBITDA", ebitda / v.ven * 100, "pct"],
  ["EBIT (resultado de explotación)", ebit, "eur"],
  ["Margen EBIT", ebit / v.ven * 100, "pct"],
  ["Beneficio antes de impuestos", v.bn + v.imp, "eur"],
  ["Margen neto", v.bn / v.ven * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">EBIT = beneficio neto + impuestos + intereses</code>
<code class="formula">EBITDA = EBIT + amortizaciones y deterioros</code>
<code class="formula">margen EBITDA = EBITDA / ventas × 100</code>
<p>Si tienes los ingresos y gastos, también puedes calcularlo de arriba abajo: ventas menos aprovisionamientos, personal y otros gastos de explotación.</p>
<h2>Ejemplo</h2>
<p>Una empresa con 2.000.000 € de ventas gana 150.000 € netos tras pagar 50.000 € de impuestos y 40.000 € de intereses. Su EBIT es de 240.000 € y, sumando 110.000 € de amortizaciones, el EBITDA es de <strong>350.000 €</strong>: un margen EBITDA del 17,5 %.</p>
<h2>Cómo interpretarlo</h2>
<p>El EBITDA aproxima lo que genera el negocio con su actividad, antes de cómo se financia, de los impuestos y del desgaste de los activos. Sirve para comparar empresas, pero no es caja: no descuenta las inversiones que hay que hacer para reponer la maquinaria ni lo que se queda en clientes y existencias.</p>
""",
        "faq": [
            ("¿Qué significan las siglas?", "Earnings Before Interest, Taxes, Depreciation and Amortization: beneficio antes de intereses, impuestos, depreciaciones y amortizaciones."),
            ("¿Qué es un buen margen EBITDA?", "Depende mucho del sector: en distribución y comercio suele ser bajo y en software o infraestructuras, alto. Compáralo con empresas parecidas."),
            ("¿Los ingresos financieros se restan?", "Sí: si la empresa tiene ingresos financieros, usa los gastos financieros netos (gastos menos ingresos)."),
        ],
        "relacionadas": ["deuda-ebitda-empresa", "roe-roa-rentabilidad", "margen-beneficio", "valoracion-dcf"],
    },
    {
        "slug": "periodo-recuperacion-payback",
        "titulo": "Periodo de recuperación de una inversión (payback)",
        "titulo_seo": "Calculadora del payback: en cuánto tiempo recupero una inversión, simple y descontado",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula en cuántos años recuperas una inversión con los flujos de caja de cada año, con el payback simple y el descontado a la tasa que elijas.",
        "palabras": ["payback", "periodo de recuperacion", "plazo de recuperacion de la inversion", "payback descontado", "cuando recupero la inversion", "calcular payback"],
        "intro": "Escribe la inversión inicial y el dinero que te dejará cada año, separado por punto y coma. Te decimos cuándo la recuperas, con y sin descontar el valor del dinero en el tiempo.",
        "campos": [
            {"id": "inv", "etiqueta": "Inversión inicial", "valor": 50000, "unidad": "€", "min": 1, "paso": 100},
            {"id": "flu", "etiqueta": "Flujos de caja de cada año, separados por punto y coma", "tipo": "texto", "valor": "12000; 15000; 18000; 20000; 20000", "ejemplo": "12000; 15000; 18000; 20000", "ayuda": "Lo que entra menos lo que sale cada año. Si es el mismo todos los años, repítelo."},
            {"id": "tasa", "etiqueta": "Tasa de descuento", "valor": 8, "unidad": "%", "min": 0, "max": 100, "paso": 0.5, "ayuda": "La rentabilidad que podrías conseguir en otra inversión parecida."},
        ],
        "calculo": r"""
var f = String(v.flu).split(";").map(function (x) { return parseFloat(x.trim().replace(/\./g, "").replace(",", ".")); }).filter(function (x) { return !isNaN(x); });
if (!f.length) return "Escribe al menos un flujo de caja.";
function pb(desc) {
  var acum = -v.inv;
  for (var i = 0; i < f.length; i++) {
    var x = desc ? f[i] / Math.pow(1 + v.tasa / 100, i + 1) : f[i];
    if (acum + x >= 0 && x > 0) return i + (-acum) / x;
    acum += x;
  }
  return null;
}
var s = pb(false), d = pb(true);
var van = -v.inv, tot = 0;
for (var i = 0; i < f.length; i++) { van += f[i] / Math.pow(1 + v.tasa / 100, i + 1); tot += f[i]; }
return [
  ["Payback simple", s === null ? "No se recupera en los años indicados" : s, s === null ? "texto" : "anios"],
  ["Payback descontado", d === null ? "No se recupera en los años indicados" : d, d === null ? "texto" : "anios"],
  ["Suma de los flujos", tot, "eur"],
  ["VAN al " + String(v.tasa).replace(".", ",") + " %", van, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se van sumando los flujos de cada año a la inversión (en negativo) hasta que el acumulado llega a cero. El año en que se cruza se reparte en proporción:</p>
<code class="formula">payback = años completos + lo que falta por recuperar / flujo del año siguiente</code>
<p>En el payback descontado, cada flujo se divide antes entre (1 + tasa)<sup>año</sup>, porque un euro dentro de cinco años vale menos que uno hoy.</p>
<h2>Ejemplo</h2>
<p>Inviertes 50.000 € y ganas 12.000, 15.000, 18.000, 20.000 y 20.000 € en los cinco años siguientes. Tras tres años llevas 45.000 €; faltan 5.000 € de los 20.000 € del cuarto año, así que el payback simple es de <strong>3,25 años</strong>. Descontando al 8 %, la recuperación se retrasa a unos 3,8 años.</p>
<h2>Cómo interpretarlo</h2>
<p>El payback mide el riesgo y la liquidez: cuanto antes recuperas, menos expuesto estás. Pero no dice cuánto ganas después; para eso mira el VAN o la TIR.</p>
""",
        "faq": [
            ("¿Qué payback es bueno?", "Depende del sector y del riesgo. Muchas pymes buscan recuperar las inversiones pequeñas en 2 o 3 años; en infraestructuras se aceptan plazos mucho más largos."),
            ("¿Por qué es mejor el descontado?", "Porque tiene en cuenta que el dinero futuro vale menos que el de hoy. El simple es más fácil, pero siempre sale más corto."),
            ("¿Puedo poner flujos negativos?", "Sí: si algún año hay que invertir más, ponlo en negativo y se restará del acumulado."),
        ],
        "relacionadas": ["valor-actual-neto-van", "tir-inversion", "roi-marketing", "punto-equilibrio"],
    },
    {
        "slug": "apalancamiento-operativo",
        "titulo": "Grado de apalancamiento operativo",
        "titulo_seo": "Calculadora del apalancamiento operativo: cuánto sube el beneficio si suben las ventas",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el grado de apalancamiento operativo de tu negocio y cuánto cambiaría el beneficio si las ventas suben o bajan un porcentaje.",
        "palabras": ["apalancamiento operativo", "grado de apalancamiento operativo", "gao", "palanca operativa", "costes fijos y beneficio", "sensibilidad del beneficio a las ventas"],
        "intro": "Escribe tus ventas, los costes variables, los costes fijos y cuánto prevés que cambien las ventas. Te decimos cuánto se movería el beneficio.",
        "campos": [
            {"id": "ven", "etiqueta": "Ventas", "valor": 200000, "unidad": "€", "min": 1, "paso": 1000},
            {"id": "cv", "etiqueta": "Costes variables", "valor": 120000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "cf", "etiqueta": "Costes fijos", "valor": 50000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "var", "etiqueta": "Cambio previsto en las ventas", "valor": 10, "unidad": "%", "min": -100, "paso": 1, "ayuda": "En negativo si bajan."},
        ],
        "calculo": r"""
var mc = v.ven - v.cv;
var bai = mc - v.cf;
if (bai <= 0) return "Con estos datos el negocio no tiene beneficio: el apalancamiento operativo solo tiene sentido por encima del punto de equilibrio.";
var gao = mc / bai;
var ven2 = v.ven * (1 + v.var / 100);
var bai2 = (ven2 - v.cv * (1 + v.var / 100)) - v.cf;
return [
  ["Grado de apalancamiento operativo", gao, "num"],
  ["Beneficio actual", bai, "eur"],
  ["Beneficio con el cambio de ventas", bai2, "eur"],
  ["Cambio del beneficio", (bai2 - bai) / bai * 100, "pct"],
  ["Margen de seguridad sobre el punto de equilibrio", bai / mc * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">GAO = margen de contribución / beneficio = (ventas − costes variables) / (ventas − costes variables − costes fijos)</code>
<code class="formula">cambio del beneficio ≈ GAO × cambio de las ventas</code>
<h2>Ejemplo</h2>
<p>Con 200.000 € de ventas, 120.000 € de costes variables y 50.000 € de fijos, el margen de contribución es de 80.000 € y el beneficio de 30.000 €. El GAO es 80.000 / 30.000 = <strong>2,67</strong>: si las ventas suben un 10 %, el beneficio sube un 26,7 %, hasta 38.000 €. Si bajan un 10 %, el beneficio cae lo mismo.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuantos más costes fijos tiene un negocio, mayor es su apalancamiento: gana mucho cuando las ventas suben y sufre mucho cuando bajan. Cerca del punto de equilibrio el GAO se dispara, porque un pequeño cambio de ventas cambia mucho un beneficio pequeño.</p>
""",
        "faq": [
            ("¿Es bueno un apalancamiento alto?", "Es más riesgo: amplifica las subidas y también las bajadas. Es cómodo si esperas crecer y peligroso si las ventas son inestables."),
            ("¿Qué es el margen de seguridad?", "Cuánto pueden caer las ventas antes de entrar en pérdidas. Es justo la inversa del GAO."),
            ("¿Y el apalancamiento financiero?", "Es el mismo efecto pero causado por la deuda: los intereses son un coste fijo más. Juntos forman el apalancamiento total."),
        ],
        "relacionadas": ["margen-contribucion", "punto-equilibrio", "roe-roa-rentabilidad", "ebitda-margen"],
    },
    {
        "slug": "nps-clientes",
        "titulo": "NPS (Net Promoter Score) de clientes",
        "titulo_seo": "Calculadora del NPS (Net Promoter Score): promotores, pasivos y detractores",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el Net Promoter Score de tus clientes a partir de las respuestas de 0 a 10, con el porcentaje de promotores, pasivos y detractores.",
        "palabras": ["nps", "net promoter score", "calcular nps", "promotores detractores", "satisfaccion del cliente", "indice de recomendacion", "como se calcula el nps"],
        "intro": "Escribe cuántos clientes han respondido cada grupo de notas en la pregunta «¿Recomendarías nuestra empresa?». Te damos el NPS y su interpretación.",
        "campos": [
            {"id": "pro", "etiqueta": "Promotores (respuestas de 9 y 10)", "valor": 120, "unidad": "respuestas", "min": 0, "paso": 1},
            {"id": "pas", "etiqueta": "Pasivos (respuestas de 7 y 8)", "valor": 50, "unidad": "respuestas", "min": 0, "paso": 1},
            {"id": "det", "etiqueta": "Detractores (respuestas de 0 a 6)", "valor": 30, "unidad": "respuestas", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var t = v.pro + v.pas + v.det;
if (t <= 0) return "Escribe al menos una respuesta.";
var nps = (v.pro - v.det) / t * 100;
var ver = nps < 0 ? "Negativo: hay más detractores que promotores" : (nps < 30 ? "Positivo, con margen de mejora" : (nps < 70 ? "Bueno" : "Excelente"));
return [
  ["NPS", nps, "num"],
  ["Promotores", v.pro / t * 100, "pct"],
  ["Pasivos", v.pas / t * 100, "pct"],
  ["Detractores", v.det / t * 100, "pct"],
  ["Respuestas totales", t, "int"],
  ["Valoración orientativa", ver, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se pregunta a los clientes, de 0 a 10, si recomendarían la empresa a un amigo. Las respuestas se agrupan en promotores (9 y 10), pasivos (7 y 8) y detractores (0 a 6).</p>
<code class="formula">NPS = % de promotores − % de detractores</code>
<p>El resultado va de −100 (todos detractores) a +100 (todos promotores). Los pasivos no suman ni restan, pero cuentan en el total.</p>
<h2>Ejemplo</h2>
<p>Con 120 promotores, 50 pasivos y 30 detractores (200 respuestas), hay un 60 % de promotores y un 15 % de detractores: el NPS es <strong>45</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Las referencias de la tabla son orientativas: el NPS cambia mucho entre sectores y países. Lo más útil es seguir tu propio NPS en el tiempo y leer los comentarios de los detractores para saber qué mejorar.</p>
""",
        "faq": [
            ("¿El NPS es un porcentaje?", "No: es una diferencia entre dos porcentajes y se expresa como un número entre −100 y 100."),
            ("¿Cuántas respuestas necesito?", "Con pocas respuestas el NPS cambia mucho por azar. A partir de unas 100 empieza a ser más estable."),
            ("¿Y el eNPS?", "Es la misma pregunta hecha a los empleados sobre la empresa como lugar de trabajo. También tenemos calculadora para eso."),
        ],
        "relacionadas": ["enps-satisfaccion-empleados", "churn-mrr-suscripciones", "valor-vida-cliente-ltv", "porcentaje"],
    },
    {
        "slug": "descuento-ventas-extra-necesarias",
        "titulo": "Ventas extra necesarias para compensar un descuento",
        "titulo_seo": "Calculadora: cuánto más tengo que vender para compensar un descuento o una rebaja",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántas unidades más tienes que vender para ganar lo mismo después de hacer un descuento, según tu precio y tu coste.",
        "palabras": ["cuanto vender para compensar un descuento", "descuento y margen", "rebajas beneficio", "ventas extra descuento", "afecta el descuento al beneficio", "promocion rentable"],
        "intro": "Escribe el precio, lo que te cuesta cada unidad y el descuento que quieres hacer. Te decimos cuánto tienen que subir las ventas para ganar lo mismo.",
        "campos": [
            {"id": "pre", "etiqueta": "Precio de venta normal (sin IVA)", "valor": 40, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "cos", "etiqueta": "Coste variable por unidad", "valor": 24, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "des", "etiqueta": "Descuento", "valor": 20, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "uds", "etiqueta": "Unidades que vendes sin descuento", "valor": 100, "unidad": "unidades", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var m1 = v.pre - v.cos;
var p2 = v.pre * (1 - v.des / 100);
var m2 = p2 - v.cos;
if (m1 <= 0) return "El precio normal tiene que ser mayor que el coste.";
if (m2 <= 0) return "Con este descuento vendes por debajo del coste: cada unidad extra te hace perder más dinero.";
var u2 = v.uds * m1 / m2;
return [
  ["Aumento de ventas necesario", (m1 / m2 - 1) * 100, "pct"],
  ["Unidades que necesitas vender", u2, "num"],
  ["Precio con descuento", p2, "eur"],
  ["Margen por unidad sin descuento", m1, "eur"],
  ["Margen por unidad con descuento", m2, "eur"],
  ["Beneficio a igualar", v.uds * m1, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">margen con descuento = precio × (1 − descuento) − coste</code>
<code class="formula">unidades necesarias = unidades actuales × margen sin descuento / margen con descuento</code>
<h2>Ejemplo</h2>
<p>Vendes a 40 € algo que te cuesta 24 €: ganas 16 € por unidad. Con un 20 % de descuento lo vendes a 32 € y solo ganas 8 €. Para ganar los mismos 1.600 € que con 100 unidades, tienes que vender <strong>200 unidades: el doble</strong>.</p>
<h2>Por qué sorprende tanto</h2>
<p>El descuento sale entero de tu margen, no del precio. Cuanto más estrecho es el margen, más ventas extra hacen falta: con un margen del 40 %, un descuento del 20 % se come la mitad del beneficio por unidad.</p>
""",
        "faq": [
            ("¿Entonces nunca compensa hacer descuentos?", "Puede compensar si atrae clientes que luego repiten, si liquidas stock que se iba a quedar sin vender o si los costes fijos ya están cubiertos. Pero conviene hacer esta cuenta antes."),
            ("¿Qué coste pongo?", "Solo el coste variable de cada unidad: compra o fabricación, envío, comisiones. Los costes fijos no cambian por vender más."),
            ("¿Y si en vez de bajar el precio regalo algo?", "Un regalo cuesta lo que te cuesta a ti, no su precio de venta, así que suele comerse menos margen que un descuento del mismo valor para el cliente."),
        ],
        "relacionadas": ["margen-contribucion", "descuento", "margen-beneficio", "elasticidad-precio-demanda"],
    },
    {
        "slug": "umbral-envio-gratis",
        "titulo": "Umbral de envío gratis",
        "titulo_seo": "Calculadora del envío gratis: a partir de qué importe ofrecerlo sin perder dinero",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula a partir de qué importe de pedido puedes ofrecer el envío gratis sin perder dinero, según tu margen y lo que te cuesta cada envío.",
        "palabras": ["envio gratis a partir de", "umbral envio gratis", "pedido minimo envio gratis", "cuanto cobrar el envio", "envio gratuito tienda online", "coste de envio ecommerce"],
        "intro": "Escribe tu margen, lo que te cuesta cada envío, tu ticket medio y el beneficio mínimo que quieres por pedido. Te damos el importe mínimo para el envío gratis.",
        "campos": [
            {"id": "mar", "etiqueta": "Margen bruto sobre el precio de venta", "valor": 35, "unidad": "%", "min": 1, "max": 100, "paso": 1, "ayuda": "Lo que te queda de cada euro vendido tras pagar el producto."},
            {"id": "env", "etiqueta": "Coste de cada envío", "valor": 6, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "ben", "etiqueta": "Beneficio mínimo que quieres por pedido", "valor": 5, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "tic", "etiqueta": "Ticket medio actual", "valor": 38, "unidad": "€", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var m = v.mar / 100;
var umb = (v.env + v.ben) / m;
var benAct = v.tic * m - v.env;
return [
  ["Importe mínimo para el envío gratis", umb, "eur"],
  ["Importe para no perder dinero con el envío", v.env / m, "eur"],
  ["Beneficio de un pedido medio pagando tú el envío", benAct, "eur"],
  umb > v.tic ? ["Lo que le falta a tu ticket medio", umb - v.tic, "eur"] : ["Tu ticket medio ya supera el umbral en", v.tic - umb, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">importe mínimo = (coste del envío + beneficio mínimo) / margen</code>
<p>Cada euro de pedido deja el margen en porcentaje; hace falta un pedido lo bastante grande para que ese margen pague el envío y además deje el beneficio que quieres.</p>
<h2>Ejemplo</h2>
<p>Con un margen del 35 %, un envío de 6 € y un beneficio mínimo de 5 € por pedido, el envío gratis debería empezar en (6 + 5) / 0,35 = <strong>31,43 €</strong>. Solo para no perder dinero bastaría con 17,14 €. Con un ticket medio de 38 €, ya estás por encima.</p>
<h2>Cómo elegir el umbral</h2>
<p>Muchas tiendas lo ponen algo por encima del ticket medio actual: así el envío gratis anima a añadir un producto más y sube el ticket. Si lo pones muy por debajo, regalas el envío a pedidos que ya ibas a recibir.</p>
""",
        "faq": [
            ("¿El margen incluye el IVA?", "Usa el margen sobre el precio sin IVA y compara el resultado con importes sin IVA, o súmale el IVA al final para mostrarlo en la web."),
            ("¿Y las devoluciones?", "Si tienes muchas devoluciones gratuitas, súmale al coste del envío la parte proporcional de los envíos de vuelta."),
            ("¿Es mejor subir los precios y dar siempre envío gratis?", "Es otra opción habitual. Con esta calculadora puedes ver cuánto tendría que subir el precio medio para cubrir el envío."),
        ],
        "relacionadas": ["ticket-medio", "margen-beneficio", "peso-volumetrico", "tasa-conversion-ecommerce"],
    },
    {
        "slug": "plan-anual-o-mensual",
        "titulo": "Plan anual o mensual: descuento real",
        "titulo_seo": "Calculadora: pagar una suscripción anual o mensual, descuento real y meses gratis",
        "categoria": "compras-y-negocio",
        "descripcion": "Compara el precio de una suscripción mensual con el plan anual: cuánto te ahorras, qué descuento es y a partir de cuántos meses compensa.",
        "palabras": ["plan anual o mensual", "suscripcion anual vs mensual", "descuento plan anual", "compensa pagar anual", "meses gratis plan anual", "precio anual suscripcion"],
        "intro": "Escribe el precio al mes del plan mensual y el precio del plan anual. Te decimos cuánto ahorras y cuántos meses tienes que usarlo para que compense.",
        "campos": [
            {"id": "men", "etiqueta": "Precio del plan mensual (al mes)", "valor": 12.99, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "anu", "etiqueta": "Precio del plan anual (total del año)", "valor": 119.99, "unidad": "€", "min": 0, "paso": 0.01},
        ],
        "calculo": r"""
if (v.men <= 0) return "Escribe el precio del plan mensual.";
var a12 = v.men * 12;
var ah = a12 - v.anu;
var r = [
  ["Ahorro al año con el plan anual", ah, "eur"],
  ["Descuento del plan anual", ah / a12 * 100, "pct"],
  ["Precio al mes del plan anual", v.anu / 12, "eur"],
  ["Meses gratis equivalentes", ah / v.men, "num"],
  ["Meses de uso a partir de los que compensa el anual", Math.ceil(v.anu / v.men - 1e-9), "int"],
];
if (ah <= 0) r.push(["Aviso", "El plan anual no sale más barato que pagar 12 meses", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ahorro = precio mensual × 12 − precio anual</code>
<code class="formula">descuento = ahorro / (precio mensual × 12) × 100</code>
<code class="formula">meses para que compense = precio anual / precio mensual (redondeado hacia arriba)</code>
<h2>Ejemplo</h2>
<p>Un servicio cuesta 12,99 € al mes o 119,99 € al año. Doce meses sueltos son 155,88 €, así que el anual ahorra 35,89 €: un <strong>23 % de descuento</strong>, casi 2,8 meses gratis. Pero solo compensa si lo vas a usar al menos 10 meses: si lo usarías 9, pagar mes a mes sale más barato (116,91 €).</p>
<h2>Cómo decidir</h2>
<p>El anual compensa si estás seguro de usarlo casi todo el año. Si lo usas por temporadas o lo estás probando, el mensual te deja darte de baja sin perder dinero.</p>
""",
        "faq": [
            ("¿Me devuelven el dinero si cancelo el anual?", "Depende de las condiciones de cada servicio. Muchos no devuelven la parte no usada: léelas antes de pagar."),
            ("¿Sirve para vender suscripciones?", "Sí: si tienes un negocio, te dice qué descuento estás dando con tu plan anual y cuántos meses regalas."),
        ],
        "relacionadas": ["churn-mrr-suscripciones", "descuento", "precio-unitario-oferta", "porcentaje"],
    },
    {
        "slug": "cuota-de-mercado",
        "titulo": "Cuota de mercado",
        "titulo_seo": "Calculadora de la cuota de mercado y de las ventas necesarias para una cuota objetivo",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula la cuota de mercado de tu empresa, la cuota relativa frente al líder y cuánto tendrías que vender para alcanzar una cuota objetivo.",
        "palabras": ["cuota de mercado", "como calcular la cuota de mercado", "market share", "cuota de mercado relativa", "participacion de mercado", "porcentaje de mercado"],
        "intro": "Escribe tus ventas, las ventas totales del mercado y las del líder. Te damos tu cuota, la cuota relativa y las ventas que necesitas para tu objetivo.",
        "campos": [
            {"id": "tus", "etiqueta": "Tus ventas", "valor": 1200000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "También puedes usar unidades, siempre que todo esté en la misma medida."},
            {"id": "mer", "etiqueta": "Ventas totales del mercado", "valor": 15000000, "unidad": "€", "min": 1, "paso": 1000},
            {"id": "lid", "etiqueta": "Ventas del líder (o del mayor competidor)", "valor": 4500000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "obj", "etiqueta": "Cuota objetivo", "valor": 10, "unidad": "%", "min": 0, "max": 100, "paso": 0.5},
        ],
        "calculo": r"""
if (v.tus > v.mer) return "Tus ventas no pueden ser mayores que las del mercado entero.";
var r = [
  ["Tu cuota de mercado", v.tus / v.mer * 100, "pct"],
];
if (v.lid > 0) {
  r.push(["Cuota del líder", v.lid / v.mer * 100, "pct"]);
  r.push(["Cuota relativa (tus ventas / líder)", v.tus / v.lid, "num"]);
}
var nec = v.mer * v.obj / 100;
r.push(["Ventas para la cuota objetivo", nec, "eur"]);
r.push(["Ventas que te faltan", Math.max(0, nec - v.tus), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">cuota de mercado = tus ventas / ventas del mercado × 100</code>
<code class="formula">cuota relativa = tus ventas / ventas del líder</code>
<code class="formula">ventas para la cuota objetivo = ventas del mercado × cuota objetivo</code>
<h2>Ejemplo</h2>
<p>Si vendes 1,2 millones en un mercado de 15 millones, tu cuota es del <strong>8 %</strong>. El líder vende 4,5 millones (30 %), así que tu cuota relativa es 0,27: vendes algo más de una cuarta parte que él. Para llegar al 10 % necesitarías vender 1,5 millones con el mercado del mismo tamaño: 300.000 € más.</p>
<h2>Cómo interpretarlo</h2>
<p>Una cuota relativa mayor que 1 significa que eres el líder. Recuerda que el mercado también cambia: si crece, tu cuota puede bajar aunque vendas más.</p>
""",
        "faq": [
            ("¿De dónde saco el tamaño del mercado?", "De estudios de asociaciones del sector, institutos de estadística, informes de consultoras o de las cuentas que publican tus competidores en el registro mercantil."),
            ("¿En euros o en unidades?", "Las dos son válidas y pueden dar resultados distintos: una marca cara puede tener poca cuota en unidades y mucha en euros."),
        ],
        "relacionadas": ["porcentaje", "variacion-porcentual", "ticket-medio", "roas-publicidad"],
    },
    {
        "slug": "elasticidad-precio-demanda",
        "titulo": "Elasticidad precio de la demanda",
        "titulo_seo": "Calculadora de la elasticidad precio de la demanda y del efecto en los ingresos",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula la elasticidad precio de la demanda con el método del punto medio a partir de dos precios y dos cantidades, y cómo cambian los ingresos.",
        "palabras": ["elasticidad precio de la demanda", "calcular elasticidad", "elasticidad punto medio", "demanda elastica inelastica", "elasticidad arco", "efecto de subir el precio en las ventas"],
        "intro": "Escribe el precio y las unidades vendidas antes y después de un cambio de precio. Te damos la elasticidad y qué ha pasado con los ingresos.",
        "campos": [
            {"id": "p1", "etiqueta": "Precio inicial", "valor": 10, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "q1", "etiqueta": "Unidades vendidas al precio inicial", "valor": 1000, "unidad": "unidades", "min": 0, "paso": 1},
            {"id": "p2", "etiqueta": "Precio nuevo", "valor": 12, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "q2", "etiqueta": "Unidades vendidas al precio nuevo", "valor": 850, "unidad": "unidades", "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (v.p1 === v.p2) return "Los dos precios tienen que ser distintos.";
if (v.p1 + v.p2 <= 0 || v.q1 + v.q2 <= 0) return "Escribe precios y cantidades mayores que 0.";
var dq = (v.q2 - v.q1) / ((v.q1 + v.q2) / 2);
var dp = (v.p2 - v.p1) / ((v.p1 + v.p2) / 2);
var e = dq / dp;
var a = Math.abs(e);
var tipo = a > 1 ? "Elástica: la cantidad cambia más que el precio" : (a < 1 ? "Inelástica: la cantidad cambia menos que el precio" : "Unitaria");
var i1 = v.p1 * v.q1, i2 = v.p2 * v.q2;
return [
  ["Elasticidad precio (punto medio)", e, "num"],
  ["Tipo de demanda", tipo, "texto"],
  ["Cambio del precio", (v.p2 - v.p1) / v.p1 * 100, "pct"],
  ["Cambio de las unidades", v.q1 > 0 ? (v.q2 - v.q1) / v.q1 * 100 : 0, "pct"],
  ["Ingresos antes", i1, "eur"],
  ["Ingresos después", i2, "eur"],
  ["Cambio de los ingresos", i2 - i1, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usa el método del punto medio (elasticidad arco), que da el mismo resultado tanto si el precio sube como si baja:</p>
<code class="formula">elasticidad = [(Q2 − Q1) / ((Q1 + Q2) / 2)] / [(P2 − P1) / ((P1 + P2) / 2)]</code>
<h2>Ejemplo</h2>
<p>Subes el precio de 10 € a 12 € y las ventas bajan de 1.000 a 850 unidades. La cantidad cambia −16,2 % y el precio +18,2 % (sobre el punto medio): la elasticidad es <strong>−0,89</strong>, una demanda inelástica. Por eso los ingresos suben, de 10.000 € a 10.200 €.</p>
<h2>Cómo interpretarlo</h2>
<p>La elasticidad suele ser negativa: si sube el precio, se vende menos. Si su valor absoluto es menor que 1, subir el precio aumenta los ingresos; si es mayor que 1, los reduce. Ten en cuenta que entre las dos fechas pueden haber cambiado otras cosas (temporada, competencia, publicidad).</p>
""",
        "faq": [
            ("¿Por qué el punto medio y no el cambio simple?", "Porque con el cambio simple sale una elasticidad distinta si el precio sube o si baja entre los mismos dos valores. El punto medio lo evita."),
            ("¿Qué productos suelen ser inelásticos?", "Los de primera necesidad, los que tienen pocos sustitutos y los que suponen poco gasto, como la sal o los medicamentos."),
            ("¿Más ingresos significa más beneficio?", "No siempre: si subes el precio y vendes menos, además ahorras el coste de las unidades que dejas de vender, así que el beneficio puede subir aunque los ingresos bajen."),
        ],
        "relacionadas": ["variacion-porcentual", "descuento-ventas-extra-necesarias", "margen-contribucion", "porcentaje-de-aumento-precio"],
    },
    {
        "slug": "coste-unitario-produccion",
        "titulo": "Coste unitario de producción",
        "titulo_seo": "Calculadora del coste unitario de producción de un lote",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto te cuesta fabricar cada unidad de un lote sumando materiales, mano de obra y costes fijos, y a qué precio venderla.",
        "palabras": ["coste unitario de produccion", "como calcular el coste unitario", "coste por unidad", "coste de fabricacion por unidad", "coste de un lote", "coste unitario producto"],
        "intro": "Escribe los costes de un lote y cuántas unidades salen de él. Te damos el coste de cada unidad y el precio de venta para el margen que buscas.",
        "campos": [
            {"id": "uds", "etiqueta": "Unidades del lote", "valor": 500, "unidad": "unidades", "min": 1, "paso": 1},
            {"id": "mat", "etiqueta": "Materiales y materias primas del lote", "valor": 2500, "unidad": "€", "min": 0, "paso": 10},
            {"id": "horas", "etiqueta": "Horas de mano de obra del lote", "valor": 40, "unidad": "horas", "min": 0, "paso": 0.5},
            {"id": "ch", "etiqueta": "Coste por hora de mano de obra", "valor": 18, "unidad": "€/h", "min": 0, "paso": 0.5, "ayuda": "Lo que cuesta de verdad cada hora: sueldo más cotizaciones."},
            {"id": "fijos", "etiqueta": "Costes fijos asignados al lote", "valor": 1200, "unidad": "€", "min": 0, "paso": 10, "ayuda": "La parte del alquiler, la luz, las máquinas y otros gastos generales que corresponde a este lote."},
            {"id": "m", "etiqueta": "Margen que quieres sobre el precio de venta", "valor": 40, "unidad": "%", "min": 0, "max": 95, "paso": 1},
        ],
        "calculo": r"""
var mo = v.horas * v.ch;
var total = v.mat + mo + v.fijos;
if (total <= 0) return "Escribe algún coste mayor que 0.";
var cu = total / v.uds;
var cv = (v.mat + mo) / v.uds;
return [
  ["Coste por unidad", cu, "eur"],
  ["Coste total del lote", total, "eur"],
  ["Parte variable por unidad (materiales y mano de obra)", cv, "eur"],
  ["Parte fija por unidad", v.fijos / v.uds, "eur"],
  ["Mano de obra del lote", mo, "eur"],
  ["Precio de venta para tu margen (sin IVA)", cu / (1 - v.m / 100), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">coste del lote = materiales + horas × coste por hora + costes fijos asignados</code>
<code class="formula">coste por unidad = coste del lote / unidades</code>
<code class="formula">precio de venta = coste por unidad / (1 − margen)</code>
<h2>Ejemplo</h2>
<p>Un lote de 500 unidades lleva 2.500 € de materiales, 40 horas de trabajo a 18 € (720 €) y 1.200 € de costes fijos: 4.420 € en total. Cada unidad cuesta <strong>8,84 €</strong>. Para ganar un 40 % sobre el precio de venta tendrías que venderla a 14,73 € sin IVA.</p>
<h2>Cómo interpretarlo</h2>
<p>La parte variable es lo que cuesta de más cada unidad que fabricas; la fija se reparte y baja cuantas más unidades salen del lote. Por eso los lotes grandes suelen tener un coste unitario menor.</p>
""",
        "faq": [
            ("¿Cómo reparto los costes fijos entre lotes?", "Lo más sencillo es repartir los costes fijos del mes según las horas o las unidades de cada lote. Lo importante es que al final del año todos los costes fijos estén repartidos."),
            ("¿Incluyo las unidades defectuosas?", "Pon en unidades solo las que puedes vender. Así el coste de las defectuosas se reparte entre las buenas, que es lo que pasa en la realidad."),
            ("¿El margen es lo mismo que el recargo?", "No. Un margen del 40 % sobre el precio equivale a un recargo del 66,7 % sobre el coste. Esta calculadora usa el margen sobre el precio de venta."),
        ],
        "relacionadas": ["margen-beneficio", "margen-vs-markup", "punto-equilibrio", "escandallo-coste-plato"],
    },
    {
        "slug": "ventas-por-metro-cuadrado",
        "titulo": "Ventas por metro cuadrado de una tienda",
        "titulo_seo": "Calculadora de ventas y beneficio por metro cuadrado de un comercio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula las ventas, el beneficio y el alquiler por metro cuadrado de una tienda, y qué parte de las ventas se va en alquiler.",
        "palabras": ["ventas por metro cuadrado", "ventas por m2", "rentabilidad por metro cuadrado", "beneficio por metro cuadrado tienda", "alquiler sobre ventas", "productividad del espacio comercial"],
        "intro": "Escribe las ventas y el beneficio de un año, la superficie de venta y el alquiler. Te damos cuánto rinde cada metro cuadrado.",
        "campos": [
            {"id": "ventas", "etiqueta": "Ventas anuales (sin IVA)", "valor": 360000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "m2", "etiqueta": "Superficie de venta", "valor": 120, "unidad": "m²", "min": 1, "paso": 1, "ayuda": "Solo la zona abierta al público, sin almacén ni oficinas."},
            {"id": "ben", "etiqueta": "Beneficio anual", "valor": 36000, "unidad": "€", "paso": 100},
            {"id": "alq", "etiqueta": "Alquiler mensual del local", "valor": 3000, "unidad": "€", "min": 0, "paso": 50},
        ],
        "calculo": r"""
var alqAnual = v.alq * 12;
var r = [
  ["Ventas por m² al año", v.ventas / v.m2, "eur"],
  ["Ventas por m² al mes", v.ventas / v.m2 / 12, "eur"],
  ["Beneficio por m² al año", v.ben / v.m2, "eur"],
  ["Alquiler por m² al mes", v.alq / v.m2, "eur"],
];
if (v.ventas > 0) r.push(["Alquiler sobre las ventas", alqAnual / v.ventas * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ventas por m² = ventas anuales / superficie de venta</code>
<code class="formula">alquiler sobre ventas = alquiler anual / ventas anuales × 100</code>
<h2>Ejemplo</h2>
<p>Una tienda de 120 m² vende 360.000 € al año: <strong>3.000 € por m²</strong>, 250 € por m² al mes. Gana 36.000 € (300 € por m²) y paga 3.000 € al mes de alquiler, 25 € por m², que son el 10 % de sus ventas.</p>
<h2>Cómo interpretarlo</h2>
<p>Las ventas por metro cuadrado sirven para comparar tiendas de distinto tamaño, o un local con otro antes de mudarte. Compara siempre con negocios del mismo sector: una joyería y un supermercado tienen cifras muy distintas.</p>
""",
        "faq": [
            ("¿Qué porcentaje de las ventas es razonable pagar de alquiler?", "Depende mucho del sector y del margen. En comercio se suele considerar cómodo que el alquiler no pase de una décima parte de las ventas, pero con márgenes altos se puede asumir más."),
            ("¿Cuento el almacén?", "Para las ventas por metro cuadrado se usa la superficie de venta. Si quieres saber cuánto pagas por todo el local, divide el alquiler entre la superficie total."),
        ],
        "relacionadas": ["ticket-medio", "punto-equilibrio", "margen-contribucion", "precio-por-metro-cuadrado"],
    },
    {
        "slug": "ratio-solvencia-endeudamiento-empresa",
        "titulo": "Ratios de solvencia y endeudamiento de una empresa",
        "titulo_seo": "Calculadora de ratios de solvencia, endeudamiento y autonomía financiera",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula la solvencia, el endeudamiento, la autonomía financiera y la calidad de la deuda de una empresa a partir de su balance.",
        "palabras": ["ratio de solvencia", "ratio de endeudamiento", "autonomia financiera", "calidad de la deuda", "ratios financieros balance", "ratio de garantia"],
        "intro": "Escribe el activo total y las deudas a largo y a corto plazo del balance. Te damos los principales ratios de solvencia y endeudamiento.",
        "campos": [
            {"id": "act", "etiqueta": "Activo total", "valor": 1000000, "unidad": "€", "min": 1, "paso": 1000},
            {"id": "pnc", "etiqueta": "Pasivo no corriente (deudas a largo plazo)", "valor": 300000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "pc", "etiqueta": "Pasivo corriente (deudas a corto plazo)", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
        ],
        "calculo": r"""
var pas = v.pnc + v.pc;
var pn = v.act - pas;
if (pas <= 0) return "La empresa no tiene deudas: los ratios de endeudamiento son 0.";
var r = [
  ["Patrimonio neto (activo − pasivo)", pn, "eur"],
  ["Solvencia o garantía (activo / pasivo)", v.act / pas, "num"],
  ["Endeudamiento (pasivo / activo)", pas / v.act, "num"],
  ["Calidad de la deuda (pasivo corriente / pasivo)", v.pc / pas, "num"],
  ["Activo financiado con fondos propios", pn / v.act * 100, "pct"],
];
if (pn > 0) {
  r.splice(3, 0, ["Endeudamiento sobre fondos propios (pasivo / patrimonio neto)", pas / pn, "num"]);
  r.splice(4, 0, ["Autonomía financiera (patrimonio neto / pasivo)", pn / pas, "num"]);
}
var veredicto = pn <= 0 ? "Patrimonio neto negativo: las deudas superan al activo" :
  (v.act / pas < 1.5 ? "Solvencia ajustada: mucha deuda para el activo que tiene" :
  (pas / v.act > 0.6 ? "Endeudamiento alto" : "Estructura financiera equilibrada"));
r.push(["Valoración orientativa", veredicto, "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">patrimonio neto = activo − (pasivo no corriente + pasivo corriente)</code>
<code class="formula">solvencia = activo total / pasivo total</code>
<code class="formula">endeudamiento = pasivo total / activo total</code>
<code class="formula">autonomía financiera = patrimonio neto / pasivo total</code>
<code class="formula">calidad de la deuda = pasivo corriente / pasivo total</code>
<h2>Ejemplo</h2>
<p>Una empresa con 1.000.000 € de activo, 300.000 € de deudas a largo y 200.000 € a corto tiene 500.000 € de patrimonio neto. Su solvencia es <strong>2</strong> (tiene 2 € de bienes por cada euro que debe), su endeudamiento 0,5 y su autonomía financiera 1. El 40 % de sus deudas vence a corto plazo.</p>
<h2>Cómo interpretarlo</h2>
<p>Como orientación, se suele considerar sana una solvencia por encima de 1,5 y un endeudamiento entre 0,4 y 0,6. Una calidad de la deuda baja es mejor: significa que la mayor parte de la deuda vence a largo plazo. Los valores normales cambian mucho según el sector, así que compara con empresas parecidas.</p>
""",
        "faq": [
            ("¿Dónde encuentro estos datos?", "En el balance de situación de las cuentas anuales. Las de cualquier sociedad se pueden pedir en el Registro Mercantil."),
            ("¿Qué significa una solvencia menor que 1?", "Que el activo no alcanza para pagar todas las deudas: el patrimonio neto es negativo. Es una situación delicada que conviene analizar con un asesor."),
            ("¿Es malo tener deuda?", "No necesariamente. Una deuda moderada puede aumentar la rentabilidad de los fondos propios, pero también el riesgo si las cosas van mal."),
        ],
        "relacionadas": ["fondo-de-maniobra", "roe-roa-rentabilidad", "deuda-ebitda-empresa", "periodo-medio-cobro-pago"],
    },
    {
        "slug": "tasa-retencion-clientes",
        "titulo": "Tasa de retención y de recompra de clientes",
        "titulo_seo": "Calculadora de la tasa de retención de clientes y de la tasa de recompra",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula la tasa de retención de clientes de un periodo, la tasa de abandono y el porcentaje de clientes que vuelven a comprar.",
        "palabras": ["tasa de retencion de clientes", "como calcular la retencion de clientes", "customer retention rate", "tasa de recompra", "clientes recurrentes", "repeat purchase rate"],
        "intro": "Escribe los clientes que tenías al empezar y al acabar el periodo y los nuevos que llegaron. Si quieres, añade cuántos compraron más de una vez.",
        "campos": [
            {"id": "ini", "etiqueta": "Clientes al inicio del periodo", "valor": 800, "unidad": "clientes", "min": 1, "paso": 1},
            {"id": "fin", "etiqueta": "Clientes al final del periodo", "valor": 850, "unidad": "clientes", "min": 0, "paso": 1},
            {"id": "nue", "etiqueta": "Clientes nuevos en el periodo", "valor": 150, "unidad": "clientes", "min": 0, "paso": 1},
            {"id": "comp", "etiqueta": "Clientes que compraron en el periodo", "valor": 1000, "unidad": "clientes", "min": 0, "paso": 1, "ayuda": "Opcional, para la tasa de recompra. Déjalo en 0 si no lo sabes."},
            {"id": "rep", "etiqueta": "De ellos, los que compraron más de una vez", "valor": 280, "unidad": "clientes", "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (v.nue > v.fin) return "Los clientes nuevos no pueden ser más que los clientes al final.";
var quedan = v.fin - v.nue;
if (quedan > v.ini) return "Los clientes que siguen (final − nuevos) no pueden ser más que los del inicio.";
var ret = quedan / v.ini * 100;
var r = [
  ["Tasa de retención", ret, "pct"],
  ["Tasa de abandono (churn)", 100 - ret, "pct"],
  ["Clientes que se han quedado", quedan, "int"],
  ["Clientes perdidos", v.ini - quedan, "int"],
  ["Crecimiento neto de clientes", (v.fin - v.ini) / v.ini * 100, "pct"],
];
if (v.comp > 0) {
  if (v.rep > v.comp) return "Los clientes que repiten no pueden ser más que los que compraron.";
  r.push(["Tasa de recompra", v.rep / v.comp * 100, "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">retención = (clientes al final − clientes nuevos) / clientes al inicio × 100</code>
<code class="formula">abandono = 100 − retención</code>
<code class="formula">recompra = clientes que compraron más de una vez / clientes que compraron × 100</code>
<h2>Ejemplo</h2>
<p>Empiezas el año con 800 clientes, llegan 150 nuevos y acabas con 850. De los 800 iniciales siguen 700: la retención es del <strong>87,5 %</strong> y has perdido el 12,5 %. Si de 1.000 compradores 280 repitieron, la tasa de recompra es del 28 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Se restan los clientes nuevos para medir solo cuántos de los que ya tenías se han quedado. Conseguir un cliente nuevo suele costar bastante más que conservar uno, por eso subir unos puntos la retención puede tener mucho efecto en el beneficio.</p>
""",
        "faq": [
            ("¿Qué es un cliente activo?", "Depende del negocio: en una suscripción, el que sigue pagando; en una tienda, por ejemplo, el que ha comprado en los últimos 12 meses. Usa siempre la misma definición para comparar periodos."),
            ("¿Qué periodo uso?", "El que se ajuste a tu ritmo de compra: mensual para suscripciones, anual para la mayoría de tiendas."),
        ],
        "relacionadas": ["churn-mrr-suscripciones", "valor-vida-cliente-ltv", "coste-adquisicion-cliente-cac", "nps-clientes"],
    },
    {
        "slug": "rentabilidad-por-empleado-hora-tienda",
        "titulo": "Ventas por hora y por empleado de una tienda",
        "titulo_seo": "Calculadora de ventas por hora de apertura y por empleado de un comercio",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula las ventas por hora de apertura, por hora trabajada y por empleado de un comercio, los tickets por hora y el peso del coste de personal.",
        "palabras": ["ventas por hora", "ventas por empleado", "productividad tienda", "ventas por hora trabajada", "coste de personal sobre ventas", "kpi comercio"],
        "intro": "Escribe las ventas de un mes, el horario de apertura, las horas que ha trabajado el personal y lo que cuesta. Te damos los indicadores de productividad.",
        "campos": [
            {"id": "ventas", "etiqueta": "Ventas del mes (sin IVA)", "valor": 45000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "dias", "etiqueta": "Días abiertos en el mes", "valor": 26, "unidad": "días", "min": 1, "max": 31, "paso": 1},
            {"id": "hd", "etiqueta": "Horas de apertura al día", "valor": 10, "unidad": "horas", "min": 0.5, "max": 24, "paso": 0.5},
            {"id": "ht", "etiqueta": "Horas trabajadas por todo el personal en el mes", "valor": 780, "unidad": "horas", "min": 1, "paso": 1},
            {"id": "emp", "etiqueta": "Número de empleados", "valor": 5, "unidad": "personas", "min": 1, "paso": 1},
            {"id": "cp", "etiqueta": "Coste de personal del mes", "valor": 12000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Sueldos más cotizaciones a la Seguridad Social."},
            {"id": "tk", "etiqueta": "Tickets (ventas) del mes", "valor": 2500, "unidad": "tickets", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var ha = v.dias * v.hd;
var r = [
  ["Ventas por hora de apertura", v.ventas / ha, "eur"],
  ["Ventas por hora trabajada", v.ventas / v.ht, "eur"],
  ["Ventas por empleado al mes", v.ventas / v.emp, "eur"],
  ["Horas de apertura al mes", ha, "horas"],
];
if (v.tk > 0) {
  r.push(["Tickets por hora de apertura", v.tk / ha, "num"]);
  r.push(["Ticket medio", v.ventas / v.tk, "eur"]);
}
if (v.ventas > 0) r.push(["Coste de personal sobre ventas", v.cp / v.ventas * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ventas por hora de apertura = ventas / (días abiertos × horas al día)</code>
<code class="formula">ventas por hora trabajada = ventas / horas trabajadas por el personal</code>
<code class="formula">coste de personal sobre ventas = coste de personal / ventas × 100</code>
<h2>Ejemplo</h2>
<p>Una tienda abre 26 días a 10 horas (260 horas al mes) y vende 45.000 €: <strong>173,08 € por hora de apertura</strong>. El personal trabaja 780 horas, así que cada hora trabajada genera 57,69 €, y cada uno de los 5 empleados vende 9.000 € al mes. Con 2.500 tickets atiende 9,6 por hora, y el personal cuesta el 26,7 % de las ventas.</p>
<h2>Cómo interpretarlo</h2>
<p>Si calculas estos datos por franjas horarias o por días, verás en qué momentos sobra o falta personal. Un coste de personal que sube sobre las ventas es una señal de alerta, aunque los valores normales dependen mucho del sector.</p>
""",
        "faq": [
            ("¿Por qué separar horas de apertura y horas trabajadas?", "Porque una tienda abierta 10 horas puede tener a tres personas a la vez. Las ventas por hora trabajada miden la productividad del equipo; las ventas por hora de apertura, la del horario."),
            ("¿Cómo mejoro las ventas por hora?", "Ajustando el horario y los turnos a las horas con más clientes, y subiendo el ticket medio con productos complementarios."),
        ],
        "relacionadas": ["ticket-medio", "productividad-por-hora", "ingresos-por-empleado", "objetivo-ventas-diario"],
    },
    {
        "slug": "coste-devoluciones-ecommerce",
        "titulo": "Coste de las devoluciones de una tienda online",
        "titulo_seo": "Calculadora del coste de las devoluciones en un ecommerce",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto le cuestan las devoluciones a una tienda online al mes y al año: envíos, gestión y producto que no se puede volver a vender.",
        "palabras": ["coste devoluciones ecommerce", "tasa de devoluciones tienda online", "cuanto cuestan las devoluciones", "logistica inversa coste", "devoluciones gratis coste", "coste por devolucion"],
        "intro": "Escribe tus pedidos, el valor medio y qué porcentaje se devuelve, y lo que te cuesta cada devolución. Te damos el coste total y su peso sobre las ventas.",
        "campos": [
            {"id": "ped", "etiqueta": "Pedidos al mes", "valor": 1000, "unidad": "pedidos", "min": 1, "paso": 1},
            {"id": "vm", "etiqueta": "Valor medio del pedido (sin IVA)", "valor": 60, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "tasa", "etiqueta": "Pedidos que se devuelven", "valor": 12, "unidad": "%", "min": 0, "max": 100, "paso": 0.5},
            {"id": "env", "etiqueta": "Envío de cada devolución que pagas tú", "valor": 6, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Pon 0 si el cliente paga la devolución."},
            {"id": "ges", "etiqueta": "Gestión de cada devolución", "valor": 3, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Tiempo de revisar, reembolsar y volver a guardar el producto."},
            {"id": "nr", "etiqueta": "Devoluciones que no se pueden revender", "valor": 10, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "cp", "etiqueta": "Coste del producto sobre su precio", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 1},
        ],
        "calculo": r"""
var dev = v.ped * v.tasa / 100;
var logistica = dev * (v.env + v.ges);
var perdida = dev * v.nr / 100 * v.vm * v.cp / 100;
var total = logistica + perdida;
var ventas = v.ped * v.vm;
return [
  ["Coste de las devoluciones al mes", total, "eur"],
  ["Coste al año", total * 12, "eur"],
  ["Devoluciones al mes", dev, "num"],
  ["Ventas devueltas al mes", dev * v.vm, "eur"],
  ["Envíos y gestión", logistica, "eur"],
  ["Producto que no se puede revender", perdida, "eur"],
  ["Coste medio por devolución", dev > 0 ? total / dev : 0, "eur"],
  ["Coste sobre las ventas brutas", ventas > 0 ? total / ventas * 100 : 0, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">devoluciones = pedidos × tasa de devolución</code>
<code class="formula">coste = devoluciones × (envío + gestión) + devoluciones × % no revendible × valor del pedido × coste del producto</code>
<h2>Ejemplo</h2>
<p>Con 1.000 pedidos de 60 € y un 12 % de devoluciones, vuelven 120 pedidos al mes (7.200 € de ventas). El envío y la gestión cuestan 9 € por devolución (1.080 €), y el 10 % no se puede revender: 12 productos que te costaron 30 € (360 €). En total, <strong>1.440 € al mes</strong>, 17.280 € al año y el 2,4 % de las ventas brutas.</p>
<h2>Cómo interpretarlo</h2>
<p>Además de este coste, las ventas devueltas no cuentan como ingreso. Bajar la tasa de devoluciones con buenas fotos, tablas de tallas y descripciones claras suele salir más barato que cobrar las devoluciones.</p>
""",
        "faq": [
            ("¿Qué tasa de devoluciones es normal?", "Varía mucho por sector: en moda y calzado es habitual que sea alta, mientras que en electrónica o alimentación suele ser mucho más baja. Compárate con tiendas de tu mismo sector."),
            ("¿Compensa ofrecer devoluciones gratis?", "Pueden aumentar las ventas porque dan confianza, pero también las devoluciones. Calcula el coste con las dos tasas y compáralo con las ventas extra que esperas."),
        ],
        "relacionadas": ["tasa-conversion-ecommerce", "ticket-medio", "umbral-envio-gratis", "margen-contribucion"],
    },
    {
        "slug": "precio-hora-maquina",
        "titulo": "Coste por hora de una máquina",
        "titulo_seo": "Calculadora del coste horario de una máquina: amortización, energía y mantenimiento",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el coste por hora de uso de una máquina sumando amortización, coste del dinero, energía, mantenimiento, seguro y operario.",
        "palabras": ["coste hora maquina", "precio hora maquina", "coste horario maquinaria", "tarifa hora maquina", "amortizacion por hora", "coste de funcionamiento maquina"],
        "intro": "Escribe lo que costó la máquina, cuántos años y horas la usarás, lo que consume y sus gastos fijos. Te damos cuánto te cuesta cada hora de uso.",
        "campos": [
            {"id": "pc", "etiqueta": "Precio de compra", "valor": 60000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "vr", "etiqueta": "Valor de venta al final de su vida", "valor": 6000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "anios", "etiqueta": "Años de vida útil", "valor": 10, "unidad": "años", "min": 1, "paso": 1},
            {"id": "h", "etiqueta": "Horas de uso al año", "valor": 1600, "unidad": "horas", "min": 1, "paso": 10},
            {"id": "i", "etiqueta": "Interés del dinero invertido", "valor": 4, "unidad": "%", "min": 0, "paso": 0.1, "ayuda": "Lo que pagas de préstamo o lo que ganarías con ese dinero. Pon 0 para no contarlo."},
            {"id": "kw", "etiqueta": "Potencia media consumida", "valor": 15, "unidad": "kW", "min": 0, "paso": 0.1},
            {"id": "pk", "etiqueta": "Precio de la electricidad", "valor": 0.15, "unidad": "€/kWh", "min": 0, "paso": 0.01},
            {"id": "mant", "etiqueta": "Mantenimiento y reparaciones al año", "valor": 2400, "unidad": "€", "min": 0, "paso": 50},
            {"id": "otros", "etiqueta": "Seguro y otros gastos fijos al año", "valor": 800, "unidad": "€", "min": 0, "paso": 50},
            {"id": "op", "etiqueta": "Coste por hora del operario", "valor": 0, "unidad": "€/h", "min": 0, "paso": 0.5, "ayuda": "Pon 0 si solo quieres el coste de la máquina."},
        ],
        "calculo": r"""
if (v.vr > v.pc) return "El valor final no puede ser mayor que el precio de compra.";
var am = (v.pc - v.vr) / (v.anios * v.h);
var fin = (v.pc + v.vr) / 2 * v.i / 100 / v.h;
var en = v.kw * v.pk;
var mt = v.mant / v.h;
var ot = v.otros / v.h;
var maq = am + fin + en + mt + ot;
var r = [
  ["Coste por hora de la máquina", maq, "eur"],
  ["Amortización por hora", am, "eur"],
  ["Coste del dinero por hora", fin, "eur"],
  ["Energía por hora", en, "eur"],
  ["Mantenimiento por hora", mt, "eur"],
  ["Seguro y otros por hora", ot, "eur"],
];
if (v.op > 0) r.splice(1, 0, ["Coste por hora con operario", maq + v.op, "eur"]);
r.push(["Coste al año (sin operario)", maq * v.h, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">amortización por hora = (precio de compra − valor final) / (años × horas al año)</code>
<code class="formula">coste del dinero por hora = (precio de compra + valor final) / 2 × interés / horas al año</code>
<code class="formula">energía por hora = potencia (kW) × precio del kWh</code>
<p>Se suman también el mantenimiento y los gastos fijos anuales divididos entre las horas de uso, y el operario si lo indicas.</p>
<h2>Ejemplo</h2>
<p>Una máquina de 60.000 € que se venderá por 6.000 € tras 10 años de 1.600 horas se amortiza a 3,38 € la hora. El dinero invertido al 4 % sobre el capital medio (33.000 €) son 0,83 €/h, la electricidad 2,25 €/h (15 kW a 0,15 €), el mantenimiento 1,50 €/h y el seguro 0,50 €/h. En total, <strong>8,45 € por hora</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Este es el coste mínimo que tiene que cubrir cada hora que la máquina trabaja. Si la usas menos horas de las previstas, el coste por hora sube, porque la amortización y los gastos fijos se reparten entre menos horas.</p>
""",
        "faq": [
            ("¿Por qué se usa el capital medio para el interés?", "Porque el dinero invertido en la máquina va bajando a medida que se amortiza: al principio vale el precio de compra y al final su valor residual. La media de los dos es una buena aproximación."),
            ("¿Es la misma amortización que la fiscal?", "No necesariamente. Esta es la amortización técnica, según la vida real que esperas. La fiscal tiene límites y coeficientes propios que fija Hacienda."),
        ],
        "relacionadas": ["depreciacion-activo", "coste-unitario-produccion", "coste-hora-real-empleado", "punto-equilibrio"],
    },
    {
        "slug": "mermas-alimentacion",
        "titulo": "Merma y coste real del producto aprovechable",
        "titulo_seo": "Calculadora de mermas en alimentación: rendimiento y coste por kilo aprovechable",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el porcentaje de merma y el rendimiento de un alimento, su coste real por kilo aprovechable y cuánto comprar para la cantidad que necesitas.",
        "palabras": ["calcular merma", "porcentaje de merma", "merma en cocina", "rendimiento de un producto", "coste real por kilo", "merma alimentos hosteleria"],
        "intro": "Escribe cuánto compras, a qué precio y cuánto te queda después de limpiar, deshuesar o cocinar. Te damos la merma y lo que te cuesta de verdad cada kilo.",
        "campos": [
            {"id": "bruto", "etiqueta": "Peso comprado", "valor": 10, "unidad": "kg", "min": 0.001, "paso": 0.1},
            {"id": "precio", "etiqueta": "Precio de compra por kilo", "valor": 12, "unidad": "€/kg", "min": 0, "paso": 0.1},
            {"id": "neto", "etiqueta": "Peso aprovechable", "valor": 7, "unidad": "kg", "min": 0, "paso": 0.1, "ayuda": "Lo que queda listo para usar o servir."},
            {"id": "nec", "etiqueta": "Peso aprovechable que necesitas", "valor": 15, "unidad": "kg", "min": 0, "paso": 0.1, "ayuda": "Opcional: para saber cuánto tienes que comprar."},
        ],
        "calculo": r"""
if (v.neto <= 0) return "El peso aprovechable tiene que ser mayor que 0.";
if (v.neto > v.bruto) return "El peso aprovechable no puede ser mayor que el comprado.";
var rend = v.neto / v.bruto;
var r = [
  ["Merma", (1 - rend) * 100, "pct"],
  ["Rendimiento", rend * 100, "pct"],
  ["Coste real por kilo aprovechable", v.precio / rend, "eur"],
  ["Kilos perdidos", v.bruto - v.neto, "num"],
  ["Dinero perdido en merma", (v.bruto - v.neto) * v.precio, "eur"],
];
if (v.nec > 0) {
  r.push(["Kilos que tienes que comprar", v.nec / rend, "num"]);
  r.push(["Coste de esa compra", v.nec / rend * v.precio, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">rendimiento = peso aprovechable / peso comprado</code>
<code class="formula">merma = 1 − rendimiento</code>
<code class="formula">coste real por kilo = precio de compra / rendimiento</code>
<code class="formula">kilos a comprar = kilos aprovechables que necesitas / rendimiento</code>
<h2>Ejemplo</h2>
<p>Compras 10 kg de pescado a 12 €/kg y, después de limpiarlo, te quedan 7 kg. La merma es del <strong>30 %</strong> y cada kilo aprovechable te cuesta en realidad 17,14 €. Si necesitas 15 kg limpios, tienes que comprar 21,43 kg, que cuestan 257,14 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El coste real por kilo aprovechable es el que debes usar en el escandallo de tus platos. Si solo usas el precio de compra, te saldrán costes más bajos de lo que son y márgenes que no tienes.</p>
""",
        "faq": [
            ("¿La cocción también es merma?", "Sí. Al cocinar, la carne y el pescado pierden agua y peso. Si vendes por raciones cocinadas, mide el peso después de cocinar."),
            ("¿Cómo reduzco la merma?", "Comprando piezas con mejor rendimiento, aprovechando recortes para fondos, guisos o croquetas y controlando la conservación para que no se estropee producto."),
        ],
        "relacionadas": ["escandallo-coste-plato", "precio-por-kilo", "margen-beneficio", "coste-unitario-produccion"],
    },
    {
        "slug": "break-even-restaurante",
        "titulo": "Punto de equilibrio de un restaurante",
        "titulo_seo": "Cuántos cubiertos necesita un restaurante para cubrir gastos",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántos cubiertos al mes y al día necesita un restaurante o bar para cubrir sus gastos fijos, y la rotación de mesas que supone.",
        "palabras": ["punto de equilibrio restaurante", "break even restaurante", "cuantos cubiertos necesito", "cubiertos al dia para cubrir gastos", "rentabilidad restaurante", "rotacion de mesas"],
        "intro": "Escribe los gastos fijos del mes, el ticket medio por cubierto, el coste de la comida y los días que abres. Te damos los cubiertos que necesitas para no perder dinero.",
        "campos": [
            {"id": "fijos", "etiqueta": "Gastos fijos al mes", "valor": 18000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Alquiler, personal, suministros, seguros, gestoría, cuotas de préstamos…"},
            {"id": "ticket", "etiqueta": "Ticket medio por cubierto (sin IVA)", "valor": 25, "unidad": "€", "min": 0.01, "paso": 0.5},
            {"id": "fc", "etiqueta": "Coste de la comida y la bebida (food cost)", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "otv", "etiqueta": "Otros costes variables por cubierto", "valor": 1, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Desechables, lavandería, comisión de la tarjeta…"},
            {"id": "dias", "etiqueta": "Días abiertos al mes", "valor": 26, "unidad": "días", "min": 1, "max": 31, "paso": 1},
            {"id": "plazas", "etiqueta": "Plazas del local", "valor": 40, "unidad": "plazas", "min": 0, "paso": 1, "ayuda": "Opcional, para la rotación de mesas."},
        ],
        "calculo": r"""
var mc = v.ticket * (1 - v.fc / 100) - v.otv;
if (mc <= 0) return "Con estos costes no ganas nada por cubierto: ningún número de clientes cubre los gastos fijos.";
var mes = v.fijos / mc;
var dia = mes / v.dias;
var r = [
  ["Cubiertos al día necesarios", Math.ceil(dia), "int"],
  ["Cubiertos al mes necesarios", Math.ceil(mes), "int"],
  ["Margen por cubierto", mc, "eur"],
  ["Ventas mínimas al mes (sin IVA)", mes * v.ticket, "eur"],
];
if (v.plazas > 0) r.push(["Rotación diaria necesaria (veces que se llena el local)", dia / v.plazas, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">margen por cubierto = ticket medio × (1 − food cost) − otros costes variables</code>
<code class="formula">cubiertos al mes = gastos fijos / margen por cubierto</code>
<code class="formula">rotación = cubiertos al día / plazas</code>
<h2>Ejemplo</h2>
<p>Un restaurante con 18.000 € de gastos fijos, un ticket de 25 € sin IVA, un food cost del 30 % y 1 € de otros costes gana 16,50 € por cubierto. Necesita 1.091 cubiertos al mes: <strong>42 al día</strong> si abre 26 días. Con 40 plazas, eso es llenar el local algo más de una vez al día. Las ventas mínimas son unos 27.273 € al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>Por debajo de esos cubiertos el restaurante pierde dinero; cada cubierto de más deja 16,50 € de beneficio antes de impuestos. Si te salen demasiados cubiertos para tu local, revisa el ticket medio, el food cost o los gastos fijos.</p>
""",
        "faq": [
            ("¿Qué es el food cost?", "El porcentaje del precio de venta que se va en materia prima. Puedes calcularlo plato a plato con el escandallo o, en global, dividiendo las compras de comida y bebida del mes entre las ventas."),
            ("¿El personal es un coste fijo?", "La plantilla de base sí. Si contratas extras los días de más trabajo, esa parte se comporta como un coste variable."),
        ],
        "relacionadas": ["escandallo-coste-plato", "punto-equilibrio", "mermas-alimentacion", "ticket-medio"],
    },
    {
        "slug": "rentabilidad-maquina-vending",
        "titulo": "Rentabilidad de una máquina de vending",
        "titulo_seo": "Calculadora de la rentabilidad de una máquina expendedora (vending)",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el beneficio mensual y anual de una máquina de vending, la rentabilidad sobre la inversión y en cuántos meses la recuperas.",
        "palabras": ["rentabilidad maquina vending", "cuanto gana una maquina expendedora", "negocio vending rentable", "beneficio maquina de vending", "vending calculadora", "amortizar maquina expendedora"],
        "intro": "Escribe el precio de la máquina, cuánto vende al día, el precio y el coste de los productos y lo que le das al local. Te damos lo que gana y cuándo la recuperas.",
        "campos": [
            {"id": "maq", "etiqueta": "Precio de la máquina", "valor": 4000, "unidad": "€", "min": 0, "paso": 50},
            {"id": "ud", "etiqueta": "Productos vendidos al día", "valor": 30, "unidad": "unidades", "min": 0, "paso": 1},
            {"id": "pv", "etiqueta": "Precio medio de venta (sin IVA)", "valor": 1.5, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "cu", "etiqueta": "Coste medio de cada producto", "valor": 0.6, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "com", "etiqueta": "Comisión para el local", "valor": 15, "unidad": "% de las ventas", "min": 0, "max": 100, "paso": 1},
            {"id": "dias", "etiqueta": "Días de venta al mes", "valor": 30, "unidad": "días", "min": 1, "max": 31, "paso": 1},
            {"id": "gm", "etiqueta": "Otros gastos al mes", "valor": 120, "unidad": "€", "min": 0, "paso": 5, "ayuda": "Desplazamientos para reponer, electricidad si la pagas tú, datáfono, seguro…"},
            {"id": "anios", "etiqueta": "Años para amortizar la máquina", "valor": 5, "unidad": "años", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var uds = v.ud * v.dias;
var ventas = uds * v.pv;
var coste = uds * v.cu;
var comision = ventas * v.com / 100;
var caja = ventas - coste - comision - v.gm;
var amort = v.maq / (v.anios * 12);
var neto = caja - amort;
var r = [
  ["Beneficio al mes (con amortización)", neto, "eur"],
  ["Beneficio al año", neto * 12, "eur"],
  ["Ventas al mes", ventas, "eur"],
  ["Coste de los productos", coste, "eur"],
  ["Comisión del local", comision, "eur"],
  ["Dinero que deja cada mes (antes de amortizar)", caja, "eur"],
];
if (v.maq > 0) r.push(["Rentabilidad anual sobre la inversión", neto * 12 / v.maq * 100, "pct"]);
if (caja > 0 && v.maq > 0) r.push(["Meses para recuperar la máquina", v.maq / caja, "meses"]);
else if (v.maq > 0) r.push(["Recuperación", "Con estos números la máquina no se recupera", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ventas al mes = productos al día × días × precio de venta</code>
<code class="formula">dinero que deja = ventas − coste de los productos − comisión del local − otros gastos</code>
<code class="formula">beneficio = dinero que deja − precio de la máquina / (años × 12)</code>
<code class="formula">meses para recuperarla = precio de la máquina / dinero que deja al mes</code>
<h2>Ejemplo</h2>
<p>Una máquina de 4.000 € que vende 30 productos al día a 1,50 € factura 1.350 € al mes. Los productos cuestan 540 €, el local se queda 202,50 € y hay 120 € de otros gastos: deja 487,50 € al mes y se recupera en <strong>8,2 meses</strong>. Amortizándola en 5 años (66,67 € al mes), el beneficio es de 420,83 € al mes, unos 5.050 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo que más cambia el resultado es la ubicación: las ventas diarias. Prueba con una cifra prudente antes de comprar. El beneficio es antes de impuestos y no incluye el valor de tu tiempo reponiendo la máquina.</p>
""",
        "faq": [
            ("¿Por qué el precio sin IVA?", "Porque el IVA que cobras en cada venta no es tuyo: lo ingresas a Hacienda. Si solo sabes el precio con IVA, divídelo entre 1 más el tipo de IVA que corresponda al producto."),
            ("¿Cuánto vende una máquina de vending?", "Depende muchísimo del sitio: una máquina en una fábrica con turnos o en un hospital puede vender varias veces más que una en una oficina pequeña. Pide datos al local si ya tuvo una."),
        ],
        "relacionadas": ["periodo-recuperacion-payback", "punto-equilibrio", "margen-beneficio", "precio-hora-maquina"],
    },
    {
        "slug": "precio-dropshipping",
        "titulo": "Precio de venta en dropshipping",
        "titulo_seo": "Calculadora de precio y margen en dropshipping con comisiones y publicidad",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula a qué precio vender un producto de dropshipping para ganar el margen que quieres, contando proveedor, envío, comisiones y publicidad.",
        "palabras": ["calculadora dropshipping", "precio de venta dropshipping", "margen dropshipping", "beneficio dropshipping", "roas break even", "cuanto cobrar dropshipping"],
        "intro": "Escribe lo que pagas al proveedor, el envío, las comisiones y lo que te cuesta conseguir cada venta en anuncios. Te damos el precio que necesitas y el ROAS mínimo.",
        "campos": [
            {"id": "prov", "etiqueta": "Precio del proveedor por unidad", "valor": 12, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "env", "etiqueta": "Envío al cliente", "valor": 4, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "comp", "etiqueta": "Comisiones de la tienda y del pago", "valor": 5, "unidad": "% del precio", "min": 0, "max": 50, "paso": 0.1},
            {"id": "comf", "etiqueta": "Comisión fija por pedido", "valor": 0.3, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "cpa", "etiqueta": "Publicidad por cada venta (CPA)", "valor": 8, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "m", "etiqueta": "Beneficio que quieres sobre el precio", "valor": 20, "unidad": "%", "min": 0, "max": 90, "paso": 1},
            {"id": "iva", "etiqueta": "IVA que se añade al precio", "valor": 21, "unidad": "%", "min": 0, "max": 30, "paso": 1, "ayuda": "21 % es el tipo general en España (artículo 90 de la Ley 37/1992 del IVA, Agencia Tributaria, 2026). Pon 0 si no cobras IVA."},
        ],
        "calculo": r"""
var fijos = v.prov + v.env + v.comf + v.cpa;
var den = 1 - v.comp / 100 - v.m / 100;
if (den <= 0) return "Las comisiones y el beneficio suman el 100 % o más del precio: baja alguno de los dos.";
var p = fijos / den;
var com = p * v.comp / 100;
var antesAds = p - v.prov - v.env - v.comf - com;
var r = [
  ["Precio de venta (sin IVA)", p, "eur"],
  ["Precio de venta con IVA", p * (1 + v.iva / 100), "eur"],
  ["Beneficio por venta", p - fijos - com, "eur"],
  ["Comisiones por venta", com + v.comf, "eur"],
  ["Margen antes de publicidad", antesAds, "eur"],
];
if (antesAds > 0) r.push(["ROAS mínimo para no perder dinero", p / antesAds, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">precio = (proveedor + envío + comisión fija + publicidad por venta) / (1 − comisión % − beneficio %)</code>
<code class="formula">ROAS mínimo = precio / (precio − proveedor − envío − comisiones)</code>
<h2>Ejemplo</h2>
<p>Un producto que cuesta 12 € más 4 € de envío, con un 5 % y 0,30 € de comisiones y 8 € de anuncios por venta, tiene que venderse a <strong>32,40 € sin IVA</strong> (39,20 € con el 21 %) para ganar el 20 %: 6,48 € por venta. Antes de pagar la publicidad quedan 14,48 €, así que necesitas un ROAS de al menos 2,24 para no perder dinero.</p>
<h2>Cómo interpretarlo</h2>
<p>El dato clave del dropshipping suele ser el coste de publicidad por venta: si sube, el beneficio desaparece rápido. Vigila el ROAS real de tus campañas y compáralo con el mínimo que te da esta calculadora.</p>
""",
        "faq": [
            ("¿Qué es el ROAS?", "Las ventas que consigues por cada euro de publicidad. Un ROAS de 3 significa que por cada euro en anuncios vendes 3 €."),
            ("¿Tengo que cobrar IVA si el proveedor está fuera de la UE?", "Las ventas a consumidores de la UE llevan IVA y las importaciones pueden tener aranceles y gastos de aduana. Consulta con un asesor o con la Agencia Tributaria cómo se aplica en tu caso."),
            ("¿Y las devoluciones?", "No están incluidas. Si tienes muchas, súmalas al coste de publicidad por venta o reserva un porcentaje para ellas."),
        ],
        "relacionadas": ["roas-publicidad", "precio-venta-amazon", "coste-devoluciones-ecommerce", "margen-beneficio"],
    },
    {
        "slug": "ratio-liquidez-prueba-acida",
        "titulo": "Ratios de liquidez, prueba ácida y tesorería",
        "titulo_seo": "Calculadora del ratio de liquidez, la prueba ácida y el ratio de tesorería",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ratio de liquidez general, la prueba ácida, el ratio de disponibilidad y el fondo de maniobra de una empresa a partir de su balance.",
        "palabras": ["ratio de liquidez", "prueba acida", "acid test", "ratio de tesoreria", "ratio de disponibilidad", "liquidez empresa balance"],
        "intro": "Escribe el activo corriente, las existencias, el efectivo y las deudas a corto plazo del balance. Te damos los ratios para saber si la empresa puede pagar lo que vence pronto.",
        "campos": [
            {"id": "ac", "etiqueta": "Activo corriente", "valor": 300000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "Existencias, clientes, inversiones a corto plazo y efectivo."},
            {"id": "ex", "etiqueta": "Existencias", "valor": 120000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "ef", "etiqueta": "Efectivo y equivalentes", "valor": 40000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "pc", "etiqueta": "Pasivo corriente (deudas a corto plazo)", "valor": 200000, "unidad": "€", "min": 1, "paso": 1000},
        ],
        "calculo": r"""
if (v.ex + v.ef > v.ac) return "Las existencias y el efectivo forman parte del activo corriente: no pueden sumar más que él.";
var liq = v.ac / v.pc;
var acida = (v.ac - v.ex) / v.pc;
var disp = v.ef / v.pc;
var ver = liq < 1 ? "Riesgo: el activo corriente no cubre las deudas a corto plazo" :
  (acida < 0.8 ? "Liquidez ajustada: depende de vender las existencias" :
  (liq > 2.5 ? "Liquidez holgada: quizá hay recursos ociosos" : "Liquidez adecuada"));
return [
  ["Liquidez general (activo corriente / pasivo corriente)", liq, "num"],
  ["Prueba ácida ((activo corriente − existencias) / pasivo corriente)", acida, "num"],
  ["Disponibilidad o tesorería inmediata (efectivo / pasivo corriente)", disp, "num"],
  ["Fondo de maniobra", v.ac - v.pc, "eur"],
  ["Valoración orientativa", ver, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">liquidez general = activo corriente / pasivo corriente</code>
<code class="formula">prueba ácida = (activo corriente − existencias) / pasivo corriente</code>
<code class="formula">disponibilidad = efectivo / pasivo corriente</code>
<code class="formula">fondo de maniobra = activo corriente − pasivo corriente</code>
<h2>Ejemplo</h2>
<p>Una empresa con 300.000 € de activo corriente (120.000 € en existencias y 40.000 € en efectivo) y 200.000 € de deudas a corto plazo tiene una liquidez general de <strong>1,5</strong>, una prueba ácida de 0,9 y una disponibilidad de 0,2. Su fondo de maniobra es de 100.000 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Como referencia orientativa, se suele considerar razonable una liquidez general entre 1,5 y 2 y una prueba ácida cercana a 1. La prueba ácida quita las existencias porque son lo más difícil de convertir en dinero rápido. Un comercio que cobra al contado puede funcionar bien con ratios más bajos que una industria; compara siempre con tu sector.</p>
""",
        "faq": [
            ("¿Una liquidez muy alta es buena?", "No siempre: puede indicar dinero parado en caja, en existencias o en clientes que tardan en pagar, que no está generando rentabilidad."),
            ("¿Qué diferencia hay con el fondo de maniobra?", "El fondo de maniobra es la diferencia en euros entre activo y pasivo corriente; el ratio de liquidez es la misma comparación en forma de cociente, útil para comparar empresas de distinto tamaño."),
        ],
        "relacionadas": ["fondo-de-maniobra", "ratio-solvencia-endeudamiento-empresa", "periodo-medio-cobro-pago", "rotacion-inventario"],
    },
    {
        "slug": "punto-equilibrio-multiproducto",
        "titulo": "Punto de equilibrio con varios productos",
        "titulo_seo": "Calculadora del punto de equilibrio multiproducto con mezcla de ventas",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántas unidades de cada producto tienes que vender para cubrir los costes fijos de un negocio con varios productos, según el peso de cada uno.",
        "palabras": ["punto de equilibrio multiproducto", "punto de equilibrio varios productos", "mezcla de ventas", "margen de contribucion ponderado", "umbral de rentabilidad varios productos", "break even multiproducto"],
        "intro": "Escribe los costes fijos y, para cada producto, su precio, su coste variable y qué parte de las unidades vendidas supone. Te damos el punto de equilibrio de cada uno.",
        "campos": [
            {"id": "cf", "etiqueta": "Costes fijos del periodo", "valor": 30000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "p1", "etiqueta": "Producto 1: precio de venta", "valor": 20, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "c1", "etiqueta": "Producto 1: coste variable por unidad", "valor": 12, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "w1", "etiqueta": "Producto 1: peso en las unidades vendidas", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "p2", "etiqueta": "Producto 2: precio de venta", "valor": 35, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "c2", "etiqueta": "Producto 2: coste variable por unidad", "valor": 20, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "w2", "etiqueta": "Producto 2: peso en las unidades vendidas", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "p3", "etiqueta": "Producto 3: precio de venta", "valor": 10, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "c3", "etiqueta": "Producto 3: coste variable por unidad", "valor": 4, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "w3", "etiqueta": "Producto 3: peso en las unidades vendidas", "valor": 20, "unidad": "%", "min": 0, "max": 100, "paso": 1, "ayuda": "Pon 0 si solo tienes dos productos. Los tres pesos tienen que sumar 100 %."},
        ],
        "calculo": r"""
var s = v.w1 + v.w2 + v.w3;
if (Math.abs(s - 100) > 0.5) return "Los pesos de los productos tienen que sumar 100 % (ahora suman " + s + " %).";
var w = [v.w1 / 100, v.w2 / 100, v.w3 / 100], p = [v.p1, v.p2, v.p3], c = [v.c1, v.c2, v.c3];
var mp = 0, pm = 0;
for (var i = 0; i < 3; i++) { mp += w[i] * (p[i] - c[i]); pm += w[i] * p[i]; }
if (mp <= 0) return "El margen medio por unidad es 0 o negativo: con estos precios nunca se cubren los costes fijos.";
var tot = v.cf / mp;
var r = [
  ["Unidades totales para cubrir costes", tot, "num"],
  ["Ventas en el punto de equilibrio", tot * pm, "eur"],
  ["Margen de contribución medio por unidad", mp, "eur"],
];
for (var j = 0; j < 3; j++) if (w[j] > 0) r.push(["Producto " + (j + 1) + ": unidades", tot * w[j], "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">margen medio = Σ peso de cada producto × (precio − coste variable)</code>
<code class="formula">unidades totales = costes fijos / margen medio</code>
<code class="formula">unidades de cada producto = unidades totales × su peso</code>
<h2>Ejemplo</h2>
<p>Con 30.000 € de costes fijos y tres productos que dejan 8 €, 15 € y 6 € de margen y suponen el 50 %, el 30 % y el 20 % de las unidades, el margen medio es 9,70 €. Hay que vender <strong>3.093 unidades</strong> en total: unas 1.546 del primero, 928 del segundo y 619 del tercero, que suman unos 69.588 € de ventas.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado solo vale si se mantiene la mezcla de ventas. Si vendes más del producto con menos margen, necesitarás más unidades para cubrir los mismos costes; si vendes más del de mayor margen, menos.</p>
""",
        "faq": [
            ("¿De dónde saco los pesos?", "De tus ventas pasadas: divide las unidades vendidas de cada producto entre el total. Si vas a lanzar algo nuevo, usa una previsión prudente."),
            ("¿Puedo usar el peso en euros en vez de en unidades?", "Esta calculadora usa el peso en unidades. Si solo tienes el peso en euros, puedes convertirlo dividiendo las ventas de cada producto entre su precio."),
        ],
        "relacionadas": ["punto-equilibrio", "margen-contribucion", "apalancamiento-operativo", "break-even-restaurante"],
    },
    {
        "slug": "tasa-abandono-carrito",
        "titulo": "Tasa de abandono del carrito",
        "titulo_seo": "Calculadora de la tasa de abandono del carrito y las ventas recuperables",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula la tasa de abandono del carrito de tu tienda online, cuánto dinero se queda en los carritos y cuánto podrías recuperar con recordatorios.",
        "palabras": ["tasa de abandono del carrito", "abandono de carrito", "cart abandonment rate", "carritos abandonados", "recuperar carritos abandonados", "como calcular abandono carrito"],
        "intro": "Escribe los carritos creados y las compras terminadas en un periodo, el valor medio y qué parte crees que podrías recuperar. Te damos el abandono y el dinero en juego.",
        "campos": [
            {"id": "car", "etiqueta": "Carritos creados", "valor": 2000, "unidad": "carritos", "min": 1, "paso": 1},
            {"id": "com", "etiqueta": "Compras completadas", "valor": 600, "unidad": "compras", "min": 0, "paso": 1},
            {"id": "vm", "etiqueta": "Valor medio del carrito", "valor": 70, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "rec", "etiqueta": "Carritos abandonados que podrías recuperar", "valor": 10, "unidad": "%", "min": 0, "max": 100, "paso": 0.5, "ayuda": "Con correos de recordatorio, mejoras en el pago o en los gastos de envío."},
            {"id": "mg", "etiqueta": "Margen sobre las ventas", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 1},
        ],
        "calculo": r"""
if (v.com > v.car) return "Las compras no pueden ser más que los carritos creados.";
var ab = v.car - v.com;
var rec = ab * v.rec / 100 * v.vm;
return [
  ["Tasa de abandono del carrito", ab / v.car * 100, "pct"],
  ["Carritos abandonados", ab, "int"],
  ["Dinero que se queda en los carritos", ab * v.vm, "eur"],
  ["Ventas que podrías recuperar", rec, "eur"],
  ["Beneficio que podrías recuperar", rec * v.mg / 100, "eur"],
  ["Tasa de finalización de compra", v.com / v.car * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">tasa de abandono = (carritos creados − compras completadas) / carritos creados × 100</code>
<code class="formula">ventas recuperables = carritos abandonados × % recuperable × valor medio</code>
<h2>Ejemplo</h2>
<p>De 2.000 carritos creados, solo 600 terminan en compra: la tasa de abandono es del <strong>70 %</strong>. Los 1.400 carritos abandonados suman 98.000 €. Si recuperas el 10 %, son 9.800 € más de ventas y, con un margen del 30 %, 2.940 € de beneficio.</p>
<h2>Cómo interpretarlo</h2>
<p>Las tiendas online suelen tener tasas de abandono altas, porque mucha gente usa el carrito para comparar o guardar productos. Lo útil es seguir tu propia tasa mes a mes y ver si baja al cambiar algo: gastos de envío visibles desde el principio, menos pasos en el pago o más formas de pago.</p>
""",
        "faq": [
            ("¿Por qué abandona la gente el carrito?", "Las causas más habituales son gastos de envío inesperados, tener que crear una cuenta, un proceso de pago largo o pocas formas de pago."),
            ("¿Dónde veo los carritos creados?", "En las estadísticas de tu plataforma de tienda online o en tu herramienta de analítica, como el evento de añadir al carrito."),
        ],
        "relacionadas": ["tasa-conversion-ecommerce", "ticket-medio", "umbral-envio-gratis", "coste-devoluciones-ecommerce"],
    },
    {
        "slug": "valoracion-empresa-multiplos",
        "titulo": "Valor de una empresa por múltiplos",
        "titulo_seo": "Calculadora del valor de una empresa por múltiplos de EBITDA y de ventas",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula un valor orientativo de una empresa o negocio con múltiplos de EBITDA y de ventas, restando la deuda neta para llegar al valor de las acciones.",
        "palabras": ["valor de una empresa por multiplos", "valoracion por multiplos", "multiplo ebitda", "cuanto vale mi empresa", "valorar un negocio", "enterprise value equity value"],
        "intro": "Escribe el EBITDA, las ventas y la deuda neta de la empresa, y los múltiplos que se pagan en su sector. Te damos el valor de la empresa y el de sus participaciones.",
        "campos": [
            {"id": "eb", "etiqueta": "EBITDA anual", "valor": 250000, "unidad": "€", "paso": 1000},
            {"id": "ve", "etiqueta": "Ventas anuales", "valor": 2000000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "dn", "etiqueta": "Deuda financiera neta", "valor": 300000, "unidad": "€", "paso": 1000, "ayuda": "Préstamos y créditos menos la caja. Si tiene más caja que deuda, ponla en negativo."},
            {"id": "me", "etiqueta": "Múltiplo de EBITDA", "valor": 6, "unidad": "veces", "min": 0, "paso": 0.1},
            {"id": "mv", "etiqueta": "Múltiplo de ventas", "valor": 0.8, "unidad": "veces", "min": 0, "paso": 0.05},
        ],
        "calculo": r"""
var evE = v.eb * v.me, evV = v.ve * v.mv;
var r = [];
if (v.eb > 0) {
  r.push(["Valor de la empresa por EBITDA", evE, "eur"]);
  r.push(["Valor de las acciones por EBITDA", evE - v.dn, "eur"]);
}
r.push(["Valor de la empresa por ventas", evV, "eur"]);
r.push(["Valor de las acciones por ventas", evV - v.dn, "eur"]);
if (v.eb > 0 && v.ve > 0) {
  r.push(["Margen EBITDA", v.eb / v.ve * 100, "pct"]);
  r.push(["Múltiplo de EBITDA implícito en la valoración por ventas", evV / v.eb, "num"]);
}
if (v.eb <= 0) r.push(["Aviso", "Con EBITDA negativo no tiene sentido valorar por múltiplo de EBITDA", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">valor de la empresa = EBITDA × múltiplo de EBITDA (o ventas × múltiplo de ventas)</code>
<code class="formula">valor de las acciones = valor de la empresa − deuda financiera neta</code>
<h2>Ejemplo</h2>
<p>Una empresa con 250.000 € de EBITDA, valorada a 6 veces, vale <strong>1.500.000 €</strong>. Como tiene 300.000 € de deuda neta, sus acciones o participaciones valen 1.200.000 €. Por ventas, 2 millones a 0,8 veces dan 1.600.000 € y 1.300.000 € para los socios.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una valoración rápida y orientativa. Los múltiplos cambian mucho según el sector, el tamaño, el crecimiento y el riesgo: las empresas pequeñas suelen venderse a múltiplos más bajos que las grandes cotizadas. Para una compraventa real conviene completarla con un descuento de flujos de caja y con la ayuda de un experto.</p>
""",
        "faq": [
            ("¿Qué múltiplo uso?", "El de operaciones recientes de empresas parecidas de tu sector y tamaño. Los publican algunos informes de firmas de asesoramiento y bases de datos de transacciones."),
            ("¿Por qué se resta la deuda?", "Porque el valor de la empresa es para todos los que la financian. Quien compra las acciones asume también la deuda, así que paga el valor de la empresa menos lo que se debe."),
        ],
        "relacionadas": ["valoracion-dcf", "ebitda-margen", "deuda-ebitda-empresa", "per-acciones"],
    },
    {
        "slug": "coste-almacenamiento-inventario",
        "titulo": "Coste de mantener el inventario",
        "titulo_seo": "Calculadora del coste de almacenamiento y mantenimiento del inventario",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto te cuesta al año tener mercancía en stock: dinero inmovilizado, almacén, seguros y obsolescencia, en euros y en % del inventario.",
        "palabras": ["coste de mantener inventario", "coste de almacenamiento", "coste de posesion del stock", "holding cost", "tasa de mantenimiento inventario", "cuanto cuesta tener stock"],
        "intro": "Escribe el valor medio de tu inventario y lo que te cuesta guardarlo. Te damos el coste anual de tener ese stock y qué porcentaje supone sobre su valor.",
        "campos": [
            {"id": "vi", "etiqueta": "Valor medio del inventario (a precio de coste)", "valor": 50000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "cc", "etiqueta": "Coste del dinero inmovilizado", "valor": 8, "unidad": "% anual", "min": 0, "paso": 0.1, "ayuda": "El interés que pagas por financiarte o lo que ganarías invirtiendo ese dinero."},
            {"id": "alm", "etiqueta": "Coste anual del almacén", "valor": 6000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Alquiler o amortización del espacio, luz, personal de almacén."},
            {"id": "seg", "etiqueta": "Seguros e impuestos sobre el stock", "valor": 1, "unidad": "% anual", "min": 0, "paso": 0.1},
            {"id": "obs", "etiqueta": "Obsolescencia, roturas y robos", "valor": 3, "unidad": "% anual", "min": 0, "paso": 0.1},
            {"id": "otros", "etiqueta": "Otros costes anuales", "valor": 1000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
if (v.vi <= 0) return "Escribe el valor medio del inventario.";
var cap = v.vi * v.cc / 100, seg = v.vi * v.seg / 100, obs = v.vi * v.obs / 100;
var tot = cap + seg + obs + v.alm + v.otros;
return [
  ["Coste anual de mantener el inventario", tot, "eur"],
  ["Tasa de mantenimiento (sobre el valor del stock)", tot / v.vi * 100, "pct"],
  ["Coste al mes", tot / 12, "eur"],
  ["Coste del dinero inmovilizado", cap, "eur"],
  ["Coste de seguros e impuestos", seg, "eur"],
  ["Coste de obsolescencia y pérdidas", obs, "eur"],
  ["Coste por cada 100 € de stock al año", tot / v.vi * 100, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">coste anual = valor del inventario × (coste del dinero + seguros + obsolescencia) + almacén + otros</code>
<code class="formula">tasa de mantenimiento = coste anual / valor del inventario × 100</code>
<h2>Ejemplo</h2>
<p>Con 50.000 € de stock medio, un 8 % de coste del dinero, un 1 % de seguros, un 3 % de obsolescencia, 6.000 € de almacén y 1.000 € de otros gastos, mantener el inventario cuesta <strong>13.000 € al año</strong>: un 26 % de su valor. Cada 100 € de mercancía parada cuestan 26 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>En muchos negocios este coste está entre el 15 % y el 35 % del valor del stock, y a menudo no se ve porque está repartido en varias partidas. Sirve para decidir si compensa comprar más cantidad para conseguir un descuento: el descuento tiene que ser mayor que el coste de tener esa mercancía más tiempo en el almacén.</p>
""",
        "faq": [
            ("¿Cómo saco el valor medio del inventario?", "Suma el valor del stock al principio y al final del año y divide entre dos. Si tienes el dato de cada mes, haz la media de los doce."),
            ("¿Qué pongo como coste del dinero?", "Si el stock se financia con un préstamo o una póliza, su tipo de interés. Si se paga con fondos propios, la rentabilidad que podrías conseguir con ese dinero en otra parte."),
            ("¿Cómo bajo este coste?", "Reduciendo el stock medio: pedidos más pequeños y frecuentes, liquidar el género que no rota y ajustar el stock de seguridad."),
        ],
        "relacionadas": ["rotacion-inventario", "cantidad-economica-pedido", "punto-pedido-stock-seguridad", "fondo-de-maniobra"],
    },
    {
        "slug": "roi-email-marketing",
        "titulo": "ROI del email marketing",
        "titulo_seo": "Calculadora de ROI de una campaña de email marketing: aperturas, clics y ventas",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula las aperturas, los clics, las ventas y la rentabilidad (ROI) de una campaña de email marketing a partir de sus tasas y su coste.",
        "palabras": ["roi email marketing", "rentabilidad campaña email", "tasa de apertura", "ctor", "ventas newsletter", "calculadora email marketing"],
        "intro": "Escribe los correos enviados, las tasas de apertura, clic y compra, el ticket medio y lo que cuesta la campaña. Te damos las ventas y el ROI.",
        "campos": [
            {"id": "env", "etiqueta": "Correos entregados", "valor": 20000, "unidad": "correos", "min": 0, "paso": 100},
            {"id": "ap", "etiqueta": "Tasa de apertura", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 0.1},
            {"id": "ctor", "etiqueta": "Clics sobre los correos abiertos (CTOR)", "valor": 15, "unidad": "%", "min": 0, "max": 100, "paso": 0.1},
            {"id": "cv", "etiqueta": "Compras sobre los clics", "valor": 4, "unidad": "%", "min": 0, "max": 100, "paso": 0.1},
            {"id": "tm", "etiqueta": "Ticket medio de la compra", "valor": 70, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "mg", "etiqueta": "Margen sobre la venta", "valor": 40, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "coste", "etiqueta": "Coste de la campaña", "valor": 250, "unidad": "€", "min": 0, "paso": 10, "ayuda": "Herramienta de envío, diseño, redacción y horas dedicadas."},
        ],
        "calculo": r"""
var ab = v.env * v.ap / 100, cl = ab * v.ctor / 100, ve = cl * v.cv / 100;
var ing = ve * v.tm, mb = ing * v.mg / 100;
var r = [
  ["Ventas conseguidas", ve, "num"],
  ["Ingresos de la campaña", ing, "eur"],
  ["Margen generado", mb, "eur"],
  ["Beneficio neto de la campaña", mb - v.coste, "eur"],
];
if (v.coste > 0) {
  r.push(["ROI (sobre el margen)", (mb - v.coste) / v.coste * 100, "pct"]);
  r.push(["Ingresos por cada euro invertido", ing / v.coste, "eur"]);
}
r.push(["Correos abiertos", ab, "int"]);
r.push(["Clics", cl, "int"]);
if (v.env > 0) r.push(["Ingresos por correo entregado", ing / v.env, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">aperturas = entregados × tasa de apertura · clics = aperturas × CTOR · ventas = clics × tasa de compra</code>
<code class="formula">ROI = (ventas × ticket medio × margen − coste) / coste × 100</code>
<h2>Ejemplo</h2>
<p>De 20.000 correos se abren 6.000 (30 %), hacen clic 900 (15 % de los abiertos) y compran 36 (4 % de los clics). Con un ticket de 70 € son 2.520 € de ventas y 1.008 € de margen. Si la campaña cuesta 250 €, el beneficio es 758 € y el <strong>ROI, del 303 %</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El ROI se calcula sobre el margen, no sobre las ventas, porque vender 2.520 € no significa ganarlos. Si quieres mejorar la campaña, mira qué paso del embudo es más débil: el asunto influye en la apertura, el contenido en los clics y la página de destino en la compra.</p>
""",
        "faq": [
            ("¿Qué es el CTOR?", "Es el porcentaje de personas que hacen clic de entre las que abrieron el correo. Mide si el contenido interesa, sin depender de cuántos lo abrieron."),
            ("¿La tasa de apertura es fiable?", "Cada vez menos, porque algunos programas de correo abren los mensajes automáticamente. Por eso conviene fijarse más en los clics y en las ventas."),
        ],
        "relacionadas": ["roi-marketing", "tasa-conversion-ecommerce", "cpm-cpc-ctr", "coste-adquisicion-cliente-cac"],
    },
    {
        "slug": "conversion-freemium",
        "titulo": "Conversión freemium a pago",
        "titulo_seo": "Calculadora freemium: usuarios gratuitos necesarios según la conversión a pago",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántos usuarios gratuitos necesitas para llegar a unos ingresos mensuales según el precio y la tasa de conversión a la versión de pago.",
        "palabras": ["conversion freemium", "tasa de conversion freemium", "usuarios gratuitos a pago", "modelo freemium ingresos", "cuantos usuarios necesito", "free to paid"],
        "intro": "Escribe cuánto quieres ingresar al mes, el precio de tu plan de pago y qué porcentaje de usuarios acaba pagando. Te damos los usuarios que necesitas.",
        "campos": [
            {"id": "obj", "etiqueta": "Ingresos mensuales objetivo", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "p", "etiqueta": "Precio del plan de pago al mes", "valor": 15, "unidad": "€", "min": 0.01, "paso": 0.5},
            {"id": "cv", "etiqueta": "Usuarios que pasan a pago", "valor": 3, "unidad": "%", "min": 0.01, "max": 100, "paso": 0.1, "ayuda": "Usuarios de pago sobre el total de usuarios activos."},
            {"id": "ua", "etiqueta": "Usuarios activos que tienes ahora", "valor": 8000, "unidad": "usuarios", "min": 0, "paso": 100},
            {"id": "cu", "etiqueta": "Coste mensual de cada usuario gratuito", "valor": 0.1, "unidad": "€", "min": 0, "paso": 0.01, "ayuda": "Servidores, soporte y otros costes que genera cada usuario. Pon 0 si no lo sabes."},
        ],
        "calculo": r"""
if (v.p <= 0 || v.cv <= 0) return "El precio y la conversión tienen que ser mayores que 0.";
var pago = Math.ceil(v.obj / v.p - 1e-9);
var tot = Math.ceil(pago / (v.cv / 100) - 1e-9);
var falta = Math.max(0, tot - v.ua);
var ingAct = v.ua * v.cv / 100 * v.p;
return [
  ["Usuarios activos necesarios en total", tot, "int"],
  ["De ellos, usuarios de pago", pago, "int"],
  ["Usuarios que te faltan", falta, "int"],
  ["Ingresos mensuales actuales", ingAct, "eur"],
  ["Ingresos medios por usuario activo", v.p * v.cv / 100, "eur"],
  ["Coste mensual de los usuarios gratuitos al llegar al objetivo", (tot - pago) * v.cu, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">usuarios de pago = ingresos objetivo / precio</code>
<code class="formula">usuarios totales = usuarios de pago / tasa de conversión</code>
<h2>Ejemplo</h2>
<p>Para ingresar 10.000 € al mes con un plan de 15 € hacen falta 667 clientes de pago. Si paga el 3 % de los usuarios, necesitas <strong>22.234 usuarios activos</strong>. Con 8.000 hoy ingresas unos 3.600 € y te faltan 14.234 usuarios.</p>
<h2>Cómo interpretarlo</h2>
<p>Cada usuario activo te aporta de media el precio por la conversión: 0,45 € al mes en el ejemplo. Ese número tiene que ser mayor que lo que cuesta atraerlo y mantenerlo. Subir la conversión un punto suele valer tanto como conseguir miles de usuarios nuevos.</p>
""",
        "faq": [
            ("¿Qué conversión es normal en un freemium?", "Muchos productos se mueven entre el 1 % y el 5 %, aunque depende mucho de lo generoso que sea el plan gratuito y del tipo de cliente."),
            ("¿Cuento los usuarios registrados o los activos?", "Mejor los activos: muchos registrados no vuelven nunca y harían que la conversión pareciera más baja de lo que es."),
        ],
        "relacionadas": ["churn-mrr-suscripciones", "valor-vida-cliente-ltv", "coste-adquisicion-cliente-cac", "plan-anual-o-mensual"],
    },
    {
        "slug": "presupuesto-marketing-leads",
        "titulo": "Presupuesto de marketing según los leads",
        "titulo_seo": "Calculadora del presupuesto de marketing para un objetivo de ventas según los leads",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántos leads y cuánto presupuesto de marketing necesitas para llegar a un objetivo de ventas, según el ticket, la conversión y el coste por lead.",
        "palabras": ["presupuesto de marketing", "cuantos leads necesito", "coste por lead", "embudo de ventas", "objetivo de ventas leads", "cpl"],
        "intro": "Escribe cuánto quieres vender, el ticket medio, qué parte de los leads acaba comprando y cuánto te cuesta cada lead. Te damos los leads y el presupuesto necesarios.",
        "campos": [
            {"id": "obj", "etiqueta": "Objetivo de ventas", "valor": 100000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "t", "etiqueta": "Ticket medio por cliente", "valor": 2000, "unidad": "€", "min": 0.01, "paso": 10},
            {"id": "cl", "etiqueta": "Leads que llegan a cualificarse", "valor": 40, "unidad": "%", "min": 0.01, "max": 100, "paso": 1, "ayuda": "Pon 100 si no distingues entre leads y leads cualificados."},
            {"id": "cv", "etiqueta": "Leads cualificados que acaban comprando", "valor": 25, "unidad": "%", "min": 0.01, "max": 100, "paso": 0.5},
            {"id": "cpl", "etiqueta": "Coste por lead", "valor": 40, "unidad": "€", "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (v.t <= 0) return "Escribe el ticket medio.";
var cli = Math.ceil(v.obj / v.t - 1e-9);
var lq = Math.ceil(cli / (v.cv / 100) - 1e-9);
var leads = Math.ceil(lq / (v.cl / 100) - 1e-9);
var pres = leads * v.cpl;
var r = [
  ["Presupuesto de marketing necesario", pres, "eur"],
  ["Leads necesarios", leads, "int"],
  ["Leads cualificados", lq, "int"],
  ["Clientes necesarios", cli, "int"],
  ["Coste de captar cada cliente (CAC)", cli > 0 ? pres / cli : 0, "eur"],
];
if (v.obj > 0) r.push(["Presupuesto sobre las ventas", pres / v.obj * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">clientes = ventas objetivo / ticket medio</code>
<code class="formula">leads = clientes / % de compra / % de cualificación</code>
<code class="formula">presupuesto = leads × coste por lead</code>
<h2>Ejemplo</h2>
<p>Para vender 100.000 € con un ticket de 2.000 € hacen falta 50 clientes. Si compra el 25 % de los leads cualificados y se cualifica el 40 % de los leads, necesitas 200 cualificados y <strong>500 leads</strong>. A 40 € cada uno, el presupuesto es de 20.000 €: un 20 % de las ventas y 400 € por cliente.</p>
<h2>Cómo interpretarlo</h2>
<p>Compara el coste por cliente con el margen que te deja cada cliente a lo largo del tiempo. Si el presupuesto sale demasiado alto, puedes bajar el coste por lead, mejorar la cualificación o subir la conversión del equipo de ventas: cualquiera de las tres reduce el gasto.</p>
""",
        "faq": [
            ("¿Qué es un lead cualificado?", "Un contacto que encaja con tu cliente ideal y tiene interés real en comprar: por ejemplo, alguien que pide presupuesto, no solo quien descarga una guía."),
            ("¿De dónde saco el coste por lead?", "Divide lo que gastaste en una campaña entre los contactos que consiguió. Las plataformas de anuncios lo muestran como coste por resultado."),
        ],
        "relacionadas": ["coste-adquisicion-cliente-cac", "roi-marketing", "valor-vida-cliente-ltv", "cpm-cpc-ctr"],
    },
    {
        "slug": "utilizacion-capacidad-produccion",
        "titulo": "Utilización de la capacidad productiva",
        "titulo_seo": "Calculadora de la tasa de utilización de la capacidad de producción",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula qué porcentaje de tu capacidad de producción usas, cuánta capacidad está ociosa, cuánto cuesta y cuántas unidades faltan para tu objetivo.",
        "palabras": ["utilizacion de la capacidad", "tasa de utilizacion capacidad productiva", "capacidad ociosa", "coste capacidad ociosa", "capacidad instalada", "grado de utilizacion"],
        "intro": "Escribe la producción máxima posible, lo que produces de verdad y tus costes fijos. Te damos el grado de utilización y lo que te cuesta la capacidad que no usas.",
        "campos": [
            {"id": "cap", "etiqueta": "Capacidad máxima del periodo", "valor": 10000, "unidad": "unidades", "min": 1, "paso": 10},
            {"id": "prod", "etiqueta": "Producción real del periodo", "valor": 7800, "unidad": "unidades", "min": 0, "paso": 10},
            {"id": "obj", "etiqueta": "Utilización objetivo", "valor": 85, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "cf", "etiqueta": "Costes fijos de producción del periodo", "valor": 50000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
if (v.cap <= 0) return "Escribe la capacidad máxima.";
var u = v.prod / v.cap;
var r = [
  ["Utilización de la capacidad", u * 100, "pct"],
  ["Capacidad ociosa", Math.max(0, v.cap - v.prod), "int"],
  ["Unidades que faltan para el objetivo", Math.max(0, v.cap * v.obj / 100 - v.prod), "int"],
  ["Coste de la capacidad ociosa", v.cf * Math.max(0, 1 - u), "eur"],
];
if (v.prod > 0) r.push(["Coste fijo por unidad producida", v.cf / v.prod, "eur"]);
r.push(["Coste fijo por unidad a plena capacidad", v.cf / v.cap, "eur"]);
if (u > 1) r.push(["Aviso", "Produces por encima de la capacidad indicada: revisa el dato o cuenta las horas extra", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">utilización = producción real / capacidad máxima × 100</code>
<code class="formula">coste de la capacidad ociosa = costes fijos × (1 − utilización)</code>
<h2>Ejemplo</h2>
<p>Una planta que puede fabricar 10.000 unidades y fabrica 7.800 trabaja al <strong>78 % de su capacidad</strong>. Le sobran 2.200 unidades de capacidad y, para llegar a un 85 %, tendría que fabricar 700 más. Con 50.000 € de costes fijos, la parte que no se aprovecha cuesta 11.000 €, y cada unidad carga con 6,41 € de costes fijos en lugar de 5 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Una utilización baja encarece cada unidad, porque los costes fijos se reparten entre menos producción. Una utilización cercana al 100 % tampoco es ideal: deja poco margen para averías, pedidos urgentes o mantenimiento. Muchas empresas se marcan un objetivo entre el 80 % y el 90 %.</p>
""",
        "faq": [
            ("¿Cómo mido la capacidad máxima?", "Multiplica las horas disponibles de la máquina o de la línea que limita la producción por las unidades que saca por hora, descontando paradas programadas."),
            ("¿Es lo mismo que el OEE?", "No. El OEE tiene en cuenta también la velocidad real y los defectos. La utilización solo compara lo que produces con lo que podrías producir."),
        ],
        "relacionadas": ["oee-eficiencia-produccion", "coste-unitario-produccion", "precio-hora-maquina", "punto-equilibrio"],
    },
    {
        "slug": "margen-bruto-operativo-neto",
        "titulo": "Margen bruto, operativo y neto",
        "titulo_seo": "Calculadora del margen bruto, operativo y neto de una empresa",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el margen bruto, el margen operativo (EBIT) y el margen neto de un negocio a partir de las ventas, los costes, los gastos y los impuestos.",
        "palabras": ["margen bruto", "margen operativo", "margen neto", "margen ebit", "cuenta de resultados", "como calcular el margen neto", "rentabilidad sobre ventas"],
        "intro": "Escribe las cifras principales de la cuenta de resultados del año. Te damos los tres márgenes, en euros y en porcentaje sobre las ventas.",
        "campos": [
            {"id": "ve", "etiqueta": "Ventas (ingresos)", "valor": 500000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "cv", "etiqueta": "Coste de las ventas", "valor": 300000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "Mercancía o materia prima consumida y otros costes directos de lo vendido."},
            {"id": "go", "etiqueta": "Gastos operativos", "valor": 120000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "Personal, alquiler, suministros, marketing, amortizaciones y demás gastos del negocio."},
            {"id": "gf", "etiqueta": "Gastos financieros netos", "valor": 10000, "unidad": "€", "paso": 100, "ayuda": "Intereses pagados menos intereses cobrados."},
            {"id": "ti", "etiqueta": "Tipo del impuesto sobre beneficios", "valor": 25, "unidad": "%", "min": 0, "max": 100, "paso": 0.5, "ayuda": "El tipo que pague tu empresa, o tu tipo medio si eres autónomo."},
        ],
        "calculo": r"""
if (v.ve <= 0) return "Escribe las ventas.";
var mb = v.ve - v.cv, ebit = mb - v.go, bai = ebit - v.gf;
var imp = bai > 0 ? bai * v.ti / 100 : 0, neto = bai - imp;
return [
  ["Margen bruto", mb / v.ve * 100, "pct"],
  ["Margen operativo (EBIT)", ebit / v.ve * 100, "pct"],
  ["Margen neto", neto / v.ve * 100, "pct"],
  ["Beneficio bruto", mb, "eur"],
  ["Beneficio operativo (EBIT)", ebit, "eur"],
  ["Beneficio antes de impuestos", bai, "eur"],
  ["Impuesto sobre beneficios", imp, "eur"],
  ["Beneficio neto", neto, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">margen bruto = (ventas − coste de las ventas) / ventas</code>
<code class="formula">margen operativo = (beneficio bruto − gastos operativos) / ventas</code>
<code class="formula">margen neto = (beneficio operativo − gastos financieros − impuestos) / ventas</code>
<h2>Ejemplo</h2>
<p>Con 500.000 € de ventas y 300.000 € de coste de las ventas, el beneficio bruto es 200.000 € (margen bruto del 40 %). Tras 120.000 € de gastos operativos quedan 80.000 € (margen operativo del 16 %). Restando 10.000 € de intereses y un 25 % de impuesto sobre los 70.000 € restantes, el beneficio neto es 52.500 €: un <strong>margen neto del 10,5 %</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Cada margen responde a una pregunta. El bruto dice si vendes por encima de lo que te cuesta el producto; el operativo, si el negocio en sí es rentable; y el neto, lo que queda de verdad para los dueños tras pagar la deuda y los impuestos. Si el bruto es bueno y el operativo malo, el problema está en la estructura de gastos.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre EBIT y EBITDA?", "El EBITDA no resta las amortizaciones. Si quieres el EBITDA, saca las amortizaciones de los gastos operativos o usa la calculadora de EBITDA."),
            ("¿Qué margen neto es bueno?", "Depende del sector: un supermercado puede ganar dinero con un 2 % o 3 %, mientras que una empresa de software puede superar el 20 %. Compara con empresas parecidas."),
            ("¿Por qué el impuesto sale 0?", "Porque si el beneficio antes de impuestos es negativo no se paga impuesto sobre beneficios en ese año."),
        ],
        "relacionadas": ["ebitda-margen", "margen-beneficio", "margen-contribucion", "roe-roa-rentabilidad"],
    },
    {
        "slug": "coste-envio-por-pedido",
        "titulo": "Coste logístico por pedido",
        "titulo_seo": "Calculadora del coste de envío y logística por pedido de una tienda online",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto te cuesta de verdad cada pedido: embalaje, preparación, transporte y almacén, y cuánto asumes después de lo que cobras al cliente por el envío.",
        "palabras": ["coste de envio por pedido", "coste logistico por pedido", "coste preparacion pedidos", "fulfillment coste", "cuanto cuesta enviar un pedido", "logistica ecommerce"],
        "intro": "Escribe cuántos pedidos envías al mes y lo que te cuesta prepararlos y mandarlos. Te damos el coste real por pedido y lo que pagas tú.",
        "campos": [
            {"id": "ped", "etiqueta": "Pedidos al mes", "valor": 1000, "unidad": "pedidos", "min": 1, "paso": 10},
            {"id": "emb", "etiqueta": "Embalaje por pedido", "valor": 0.8, "unidad": "€", "min": 0, "paso": 0.05, "ayuda": "Caja, relleno, cinta y etiqueta."},
            {"id": "min", "etiqueta": "Minutos para preparar un pedido", "valor": 6, "unidad": "min", "min": 0, "paso": 0.5},
            {"id": "ch", "etiqueta": "Coste por hora del personal de almacén", "valor": 15, "unidad": "€/h", "min": 0, "paso": 0.5},
            {"id": "tr", "etiqueta": "Transporte medio por pedido", "valor": 4.5, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "fijo", "etiqueta": "Costes fijos de almacén al mes", "valor": 1500, "unidad": "€", "min": 0, "paso": 50, "ayuda": "Alquiler del espacio, software de envíos y otros gastos que no dependen de los pedidos."},
            {"id": "cob", "etiqueta": "Lo que cobras de media al cliente por el envío", "valor": 3, "unidad": "€", "min": 0, "paso": 0.05},
        ],
        "calculo": r"""
if (v.ped <= 0) return "Escribe el número de pedidos.";
var prep = v.min / 60 * v.ch, fpp = v.fijo / v.ped;
var tot = v.emb + prep + v.tr + fpp;
return [
  ["Coste real por pedido", tot, "eur"],
  ["Coste que asumes tú por pedido", tot - v.cob, "eur"],
  ["Coste logístico al mes", tot * v.ped, "eur"],
  ["Coste que asumes tú al mes", (tot - v.cob) * v.ped, "eur"],
  ["Preparación por pedido", prep, "eur"],
  ["Parte de costes fijos por pedido", fpp, "eur"],
  ["Transporte sobre el coste total", v.tr / tot * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">coste por pedido = embalaje + (minutos / 60 × coste por hora) + transporte + costes fijos / pedidos</code>
<code class="formula">coste que asumes = coste por pedido − lo que cobras por el envío</code>
<h2>Ejemplo</h2>
<p>Con 1.000 pedidos al mes, 0,80 € de embalaje, 6 minutos de preparación a 15 €/hora (1,50 €), 4,50 € de transporte y 1.500 € de costes fijos (1,50 € por pedido), cada pedido cuesta <strong>8,30 €</strong>. Si cobras 3 € de envío de media, asumes 5,30 € por pedido: 5.300 € al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>Muchas tiendas solo miran la tarifa del transportista y se olvidan del embalaje, del tiempo de preparación y del almacén. Con el coste real puedes fijar mejor el precio del envío, el pedido mínimo para envío gratis o comparar con una empresa de logística externa que cobre por pedido.</p>
""",
        "faq": [
            ("¿Cómo mido los minutos de preparación?", "Cronometra a la persona que prepara los pedidos durante unos días, o divide las horas de almacén del mes entre los pedidos enviados."),
            ("¿Compensa externalizar la logística?", "Compara el coste real por pedido de esta calculadora con lo que te cobraría el operador logístico por almacenaje, preparación y envío. A partir de cierto volumen suele compensar."),
        ],
        "relacionadas": ["umbral-envio-gratis", "peso-volumetrico", "coste-devoluciones-ecommerce", "ticket-medio"],
    },
    {
        "slug": "rentabilidad-franquicia",
        "titulo": "Rentabilidad de una franquicia",
        "titulo_seo": "Calculadora de rentabilidad de una franquicia con canon y royalties",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el beneficio, la rentabilidad y en cuántos meses recuperas la inversión de una franquicia, con canon de entrada, royalties y publicidad.",
        "palabras": ["rentabilidad franquicia", "es rentable una franquicia", "canon de entrada", "royalties franquicia", "recuperar inversion franquicia", "beneficio franquicia"],
        "intro": "Escribe la inversión, las ventas que esperas y lo que te cobra la central. Te damos el beneficio, la rentabilidad y el plazo de recuperación.",
        "campos": [
            {"id": "can", "etiqueta": "Canon de entrada", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "inv", "etiqueta": "Resto de la inversión inicial", "valor": 80000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "Obras, mobiliario, equipos, stock inicial y fianzas."},
            {"id": "ve", "etiqueta": "Ventas mensuales esperadas", "valor": 30000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "cm", "etiqueta": "Coste de la mercancía sobre ventas", "valor": 35, "unidad": "%", "min": 0, "max": 100, "paso": 0.5},
            {"id": "roy", "etiqueta": "Royalty sobre ventas", "valor": 5, "unidad": "%", "min": 0, "max": 100, "paso": 0.5},
            {"id": "pub", "etiqueta": "Canon de publicidad sobre ventas", "valor": 2, "unidad": "%", "min": 0, "max": 100, "paso": 0.5},
            {"id": "gf", "etiqueta": "Gastos fijos mensuales", "valor": 12000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Personal, alquiler, suministros, seguros, gestoría."},
        ],
        "calculo": r"""
var inv = v.can + v.inv;
var mc = 1 - (v.cm + v.roy + v.pub) / 100;
var ben = v.ve * mc - v.gf;
var r = [
  ["Beneficio mensual antes de impuestos", ben, "eur"],
  ["Beneficio anual antes de impuestos", ben * 12, "eur"],
  ["Inversión total", inv, "eur"],
];
if (ben > 0 && inv > 0) {
  r.push(["Meses para recuperar la inversión", inv / ben, "meses"]);
  r.push(["Rentabilidad anual sobre la inversión", ben * 12 / inv * 100, "pct"]);
} else if (ben <= 0) r.push(["Aviso", "Con estas cifras la franquicia pierde dinero cada mes", "texto"]);
r.push(["Pagos anuales a la central (royalty y publicidad)", v.ve * 12 * (v.roy + v.pub) / 100, "eur"]);
if (mc > 0) r.push(["Ventas mensuales para no perder dinero", v.gf / mc, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">beneficio mensual = ventas × (1 − % mercancía − % royalty − % publicidad) − gastos fijos</code>
<code class="formula">meses de recuperación = (canon de entrada + inversión) / beneficio mensual</code>
<h2>Ejemplo</h2>
<p>Una franquicia con 20.000 € de canon y 80.000 € de inversión que vende 30.000 € al mes, con un 35 % de coste de mercancía, un 5 % de royalty y un 2 % de publicidad, deja 17.400 € de margen. Tras 12.000 € de gastos fijos, gana <strong>5.400 € al mes</strong>: recupera los 100.000 € en unos 18,5 meses y rinde un 64,8 % anual antes de impuestos. A la central le paga 25.200 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>El dato clave es la previsión de ventas: pide a la central las ventas reales de franquicias parecidas y calcula también un escenario pesimista. El resultado es antes de impuestos y no incluye tu propio sueldo si trabajas en el local: si es así, inclúyelo en los gastos fijos.</p>
""",
        "faq": [
            ("¿Qué es el royalty?", "Un pago periódico a la central por usar la marca y su saber hacer, normalmente un porcentaje de las ventas o una cuota fija al mes."),
            ("¿Cuánto tarda en recuperarse una franquicia?", "Depende mucho del sector. Conviene desconfiar de plazos muy cortos y comprobar las cifras con otros franquiciados de la misma marca."),
        ],
        "relacionadas": ["periodo-recuperacion-payback", "punto-equilibrio", "break-even-restaurante", "valor-actual-neto-van"],
    },
    {
        "slug": "precio-menu-del-dia",
        "titulo": "Precio del menú del día",
        "titulo_seo": "Calculadora del precio del menú del día según el coste y el margen",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula a qué precio vender el menú del día según el coste de los platos, la parte de los gastos del local, el margen que quieres y el IVA del 10 %.",
        "palabras": ["precio menu del dia", "calcular precio menu", "escandallo menu del dia", "food cost menu", "cuanto cobrar por un menu", "margen restaurante menu"],
        "intro": "Escribe lo que te cuesta cada parte del menú y el margen que quieres ganar. Te damos el precio con IVA y el porcentaje que supone la comida.",
        "campos": [
            {"id": "p1", "etiqueta": "Coste del primer plato", "valor": 1.8, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "p2", "etiqueta": "Coste del segundo plato", "valor": 3.2, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "po", "etiqueta": "Coste del postre o café", "valor": 0.8, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "pb", "etiqueta": "Coste del pan y la bebida", "valor": 0.9, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "ot", "etiqueta": "Otros costes por menú (personal, local, energía)", "valor": 3, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "mg", "etiqueta": "Beneficio que quieres sobre el precio sin IVA", "valor": 25, "unidad": "%", "min": 0, "max": 95, "paso": 1},
            {"id": "iva", "etiqueta": "IVA", "valor": 10, "unidad": "%", "min": 0, "paso": 1, "ayuda": "En España los servicios de restauración tributan al 10 % (Agencia Tributaria, manual de IVA 2026)."},
        ],
        "calculo": r"""
if (v.mg >= 100) return "El beneficio tiene que ser menor que el 100 % del precio.";
var com = v.p1 + v.p2 + v.po + v.pb, cost = com + v.ot;
var sin = cost / (1 - v.mg / 100), con = sin * (1 + v.iva / 100);
var red = Math.ceil(con * 2 - 1e-9) / 2;
var r = [
  ["Precio del menú con IVA", con, "eur"],
  ["Precio redondeado (al medio euro)", red, "eur"],
  ["Precio sin IVA", sin, "eur"],
  ["Coste de la comida", com, "eur"],
  ["Coste total por menú", cost, "eur"],
];
if (sin > 0) r.push(["Coste de la comida sobre el precio sin IVA (food cost)", com / sin * 100, "pct"]);
r.push(["Beneficio por menú", sin - cost, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">precio sin IVA = (coste de la comida + otros costes) / (1 − % de beneficio)</code>
<code class="formula">precio con IVA = precio sin IVA × (1 + IVA)</code>
<p>El IVA de los servicios de restauración en España es del 10 %, según el manual práctico de IVA 2026 de la Agencia Tributaria (tipo reducido del artículo 91 de la Ley 37/1992).</p>
<h2>Ejemplo</h2>
<p>Un menú con un primero de 1,80 €, un segundo de 3,20 €, postre de 0,80 € y pan y bebida de 0,90 € cuesta 6,70 € en comida. Con 3 € de otros costes son 9,70 €. Para ganar un 25 % del precio sin IVA hay que cobrar 12,93 € sin IVA, <strong>14,23 € con IVA</strong>; redondeado, 14,50 €. La comida supone el 51,8 % del precio.</p>
<h2>Cómo interpretarlo</h2>
<p>En el menú del día el coste de la comida suele pesar más que en la carta, porque el precio es ajustado y se compensa con volumen y bebidas. Si el precio te sale por encima de lo que cobra la competencia, revisa los platos más caros o el reparto de los costes del local.</p>
""",
        "faq": [
            ("¿Cómo calculo el coste de cada plato?", "Con un escandallo: suma el coste de cada ingrediente según la cantidad que lleva una ración, teniendo en cuenta las mermas."),
            ("¿Qué pongo en otros costes?", "Divide los gastos del mes que no son comida (personal, alquiler, luz, gas) entre todos los menús y cubiertos que sirves. Si solo quieres cubrir parte con el menú, pon esa parte."),
        ],
        "relacionadas": ["escandallo-coste-plato", "break-even-restaurante", "mermas-alimentacion", "margen-vs-markup"],
    },
    {
        "slug": "dias-de-caja-runway",
        "titulo": "Runway: meses de caja de una empresa",
        "titulo_seo": "Calculadora de runway y burn rate: cuántos meses aguanta tu empresa con su caja",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el burn rate y el runway de una startup o empresa: cuántos meses aguanta con la caja actual según sus ingresos, sus gastos y el crecimiento.",
        "palabras": ["runway", "burn rate", "cuantos meses de caja", "meses de supervivencia startup", "quema de caja", "calculadora runway"],
        "intro": "Escribe la caja que tienes, los ingresos y los gastos de cada mes y, si quieres, cuánto crecen los ingresos. Te damos cuántos meses de caja te quedan.",
        "campos": [
            {"id": "caja", "etiqueta": "Caja disponible", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "ing", "etiqueta": "Ingresos mensuales", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "gas", "etiqueta": "Gastos mensuales", "valor": 45000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "g", "etiqueta": "Crecimiento mensual de los ingresos", "valor": 0, "unidad": "%", "min": -50, "max": 100, "paso": 0.5, "ayuda": "Pon 0 para suponer que los ingresos no cambian."},
        ],
        "calculo": r"""
var neto = v.gas - v.ing;
if (neto <= 0 && v.g >= 0) return [["Burn rate neto", neto, "eur"], ["Runway", "Ingresas más de lo que gastas: no quemas caja", "texto"]];
var r = [["Burn rate bruto (gastos al mes)", v.gas, "eur"], ["Burn rate neto (lo que pierdes al mes)", neto, "eur"]];
if (neto > 0) r.push(["Runway sin crecimiento", v.caja / neto, "meses"]);
var c = v.caja, ing = v.ing, m = 0, fin = null;
while (m < 600) {
  var q = v.gas - ing;
  if (q > 0 && c < q) { fin = m + c / q; break; }
  c -= q; m++; ing *= 1 + v.g / 100;
  if (q <= 0 && v.g >= 0) break;
}
if (v.g !== 0) {
  if (fin !== null) r.push(["Runway con el crecimiento indicado", fin, "meses"]);
  else r.push(["Runway con el crecimiento indicado", "La empresa deja de perder dinero antes de quedarse sin caja (tras unos " + m + " meses)", "texto"]);
}
var meses = fin !== null ? fin : (neto > 0 ? v.caja / neto : 0);
if (meses > 0 && meses < 6) r.push(["Aviso", "Menos de 6 meses de caja: conviene buscar financiación o recortar gastos ya", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">burn rate neto = gastos mensuales − ingresos mensuales</code>
<code class="formula">runway = caja disponible / burn rate neto</code>
<p>Si indicas un crecimiento de los ingresos, la calculadora simula mes a mes: cada mes los ingresos suben ese porcentaje y la pérdida se va reduciendo.</p>
<h2>Ejemplo</h2>
<p>Una startup con 150.000 € en el banco, 20.000 € de ingresos y 45.000 € de gastos al mes pierde 25.000 € al mes. Su runway es de <strong>6 meses</strong>. Si los ingresos crecieran un 5 % al mes, aguantaría algo más, porque cada mes perdería un poco menos.</p>
<h2>Cómo interpretarlo</h2>
<p>Buscar financiación suele llevar entre 3 y 6 meses, así que conviene empezar cuando quedan bastantes más meses de caja. Con poco runway, las dos palancas son reducir gastos o acelerar los ingresos.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre burn rate bruto y neto?", "El bruto es todo lo que gastas al mes. El neto es lo que pierdes de verdad: los gastos menos los ingresos."),
            ("¿Cuenta la financiación pendiente de cobrar?", "Solo si es segura. Lo prudente es calcular el runway con la caja que ya tienes y añadir aparte un escenario con el dinero que esperas recibir."),
        ],
        "relacionadas": ["fondo-de-maniobra", "periodo-recuperacion-payback", "churn-mrr-suscripciones", "punto-equilibrio"],
    },
    {
        "slug": "ciclo-conversion-efectivo",
        "titulo": "Ciclo de conversión del efectivo",
        "titulo_seo": "Calculadora del ciclo de conversión del efectivo: días de inventario, cobro y pago",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ciclo de conversión del efectivo de una empresa: días de inventario, de cobro a clientes y de pago a proveedores, y el dinero inmovilizado.",
        "palabras": ["ciclo de conversion del efectivo", "ciclo de caja", "cash conversion cycle", "periodo medio de maduracion", "dias de inventario", "dio dso dpo"],
        "intro": "Escribe los saldos medios de existencias, clientes y proveedores y las cifras anuales de ventas, coste de ventas y compras. Te damos los días de cada fase y el ciclo completo.",
        "campos": [
            {"id": "ex", "etiqueta": "Existencias medias", "valor": 60000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "cv", "etiqueta": "Coste de las ventas anual", "valor": 365000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "cl", "etiqueta": "Saldo medio de clientes (pendiente de cobro)", "valor": 50000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "ve", "etiqueta": "Ventas anuales", "valor": 600000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "pr", "etiqueta": "Saldo medio de proveedores (pendiente de pago)", "valor": 40000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "co", "etiqueta": "Compras anuales", "valor": 300000, "unidad": "€", "min": 0, "paso": 1000},
        ],
        "calculo": r"""
if (v.cv <= 0 || v.ve <= 0 || v.co <= 0) return "Las ventas, el coste de las ventas y las compras tienen que ser mayores que 0.";
var dio = v.ex / v.cv * 365, dso = v.cl / v.ve * 365, dpo = v.pr / v.co * 365;
var ccc = dio + dso - dpo;
var r = [
  ["Ciclo de conversión del efectivo", ccc, "dias"],
  ["Días de inventario (DIO)", dio, "dias"],
  ["Días de cobro a clientes (DSO)", dso, "dias"],
  ["Días de pago a proveedores (DPO)", dpo, "dias"],
  ["Periodo de maduración (inventario + cobro)", dio + dso, "dias"],
  ["Dinero inmovilizado (existencias + clientes − proveedores)", v.ex + v.cl - v.pr, "eur"],
];
if (ccc < 0) r.push(["Interpretación", "Ciclo negativo: cobras antes de pagar a tus proveedores, y son ellos quienes te financian", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">días de inventario = existencias medias / coste de las ventas × 365</code>
<code class="formula">días de cobro = saldo de clientes / ventas × 365</code>
<code class="formula">días de pago = saldo de proveedores / compras × 365</code>
<code class="formula">ciclo de conversión del efectivo = días de inventario + días de cobro − días de pago</code>
<h2>Ejemplo</h2>
<p>Con 60.000 € de existencias y 365.000 € de coste de ventas, la mercancía tarda 60 días en venderse. Con 50.000 € pendientes de cobro sobre 600.000 € de ventas, los clientes pagan en 30,4 días. Y con 40.000 € pendientes con proveedores sobre 300.000 € de compras, se les paga en 48,7 días. El ciclo es de <strong>41,8 días</strong>: el tiempo que el dinero está fuera de la caja.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más corto, mejor: menos dinero atado al negocio y menos necesidad de financiación. Para acortarlo puedes vender el stock más deprisa, cobrar antes o negociar pagar más tarde. Los supermercados suelen tener ciclos negativos porque cobran al contado y pagan a 60 días o más.</p>
""",
        "faq": [
            ("¿Por qué el inventario se divide entre el coste de las ventas?", "Porque las existencias están valoradas a precio de coste. Dividirlas entre las ventas, que llevan el margen, daría menos días de los reales."),
            ("¿Si no tengo el dato de compras?", "Puedes usar el coste de las ventas como aproximación, sabiendo que el resultado será menos exacto si el stock ha cambiado mucho durante el año."),
        ],
        "relacionadas": ["periodo-medio-cobro-pago", "rotacion-inventario", "fondo-de-maniobra", "ratio-liquidez-prueba-acida"],
    },
    {
        "slug": "coste-financiar-stock",
        "titulo": "Coste de financiar el stock con una póliza",
        "titulo_seo": "Calculadora del coste de financiar el stock con una póliza de crédito",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto te cuesta financiar una compra de mercancía con una póliza de crédito: intereses, comisiones y qué parte del margen se come la financiación.",
        "palabras": ["financiar stock", "coste financiar inventario", "poliza de credito stock", "intereses poliza de credito", "financiar compra de mercancia", "coste financiero existencias"],
        "intro": "Escribe cuánto stock financias, cuánto tarda en venderse y las condiciones de la póliza. Te damos el coste total y lo que reduce tu margen.",
        "campos": [
            {"id": "st", "etiqueta": "Importe del stock que financias", "valor": 50000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "me", "etiqueta": "Meses hasta venderlo y devolver el dinero", "valor": 4, "unidad": "meses", "min": 0.5, "paso": 0.5},
            {"id": "lim", "etiqueta": "Límite de la póliza", "valor": 80000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Tipo de interés de la póliza (TIN)", "valor": 7, "unidad": "% anual", "min": 0, "paso": 0.1},
            {"id": "ap", "etiqueta": "Comisión de apertura sobre el límite", "valor": 0.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "nd", "etiqueta": "Comisión de no disposición", "valor": 0.15, "unidad": "% anual", "min": 0, "paso": 0.05, "ayuda": "Se cobra sobre la parte del límite que no usas."},
            {"id": "mg", "etiqueta": "Margen bruto al vender ese stock", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 1, "ayuda": "Margen sobre el precio de venta."},
        ],
        "calculo": r"""
if (v.st > v.lim) return "El stock que financias no puede ser mayor que el límite de la póliza.";
var t = v.me / 12;
var itr = v.st * v.tin / 100 * t, ap = v.lim * v.ap / 100, nd = (v.lim - v.st) * v.nd / 100 * t;
var tot = itr + ap + nd;
var r = [
  ["Coste total de la financiación", tot, "eur"],
  ["Intereses", itr, "eur"],
  ["Comisión de apertura", ap, "eur"],
  ["Comisión de no disposición", nd, "eur"],
];
if (v.st > 0) {
  r.push(["Coste por cada 100 € de stock", tot / v.st * 100, "eur"]);
  r.push(["Coste anual equivalente", tot / v.st / t * 100, "pct"]);
}
if (v.mg > 0 && v.mg < 100 && v.st > 0) {
  var mb = v.st / (1 - v.mg / 100) - v.st;
  r.push(["Margen bruto de vender el stock", mb, "eur"]);
  r.push(["Parte del margen que se come la financiación", tot / mb * 100, "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">intereses = importe dispuesto × TIN × meses / 12</code>
<code class="formula">no disposición = (límite − dispuesto) × comisión × meses / 12</code>
<code class="formula">coste total = intereses + comisión de apertura + comisión de no disposición</code>
<h2>Ejemplo</h2>
<p>Financiar 50.000 € de mercancía durante 4 meses con una póliza de 80.000 € al 7 % cuesta 1.166,67 € de intereses, 400 € de apertura y 15 € de no disposición: <strong>1.581,67 €</strong>, unos 3,16 € por cada 100 € de stock. Si al venderlo ganas un 30 % sobre el precio de venta, el margen es de 21.428,57 € y la financiación se lleva un 7,4 %.</p>
<h2>Cómo interpretarlo</h2>
<p>El coste anual equivalente suele ser bastante mayor que el TIN cuando la póliza se usa poco tiempo, porque la comisión de apertura se paga entera. Compara ese coste con el descuento que te da el proveedor por comprar más o por pagar al contado.</p>
""",
        "faq": [
            ("¿Qué es una póliza de crédito?", "Una línea de dinero que el banco pone a tu disposición hasta un límite. Solo pagas intereses por lo que usas, pero suele haber comisión de apertura y de no disposición."),
            ("¿Este cálculo vale para un préstamo?", "En parte. En un préstamo recibes todo el dinero de golpe y pagas intereses por todo desde el primer día, sin comisión de no disposición."),
        ],
        "relacionadas": ["intereses-poliza-credito", "coste-almacenamiento-inventario", "rotacion-inventario", "descuento-pronto-pago"],
    },
    {
        "slug": "ingresos-recurrentes-arr",
        "titulo": "ARR, crecimiento y regla del 40",
        "titulo_seo": "Calculadora de ARR, crecimiento mensual y regla del 40 de una empresa SaaS",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ARR de una empresa SaaS, su crecimiento anual y mensual medio, la proyección a un año y si cumple la regla del 40.",
        "palabras": ["arr", "ingresos recurrentes anuales", "regla del 40", "rule of 40", "crecimiento mrr", "cmgr", "metricas saas"],
        "intro": "Escribe los ingresos recurrentes mensuales (MRR) de ahora y de hace un año, y tu margen de beneficio. Te damos el ARR, el crecimiento y la regla del 40.",
        "campos": [
            {"id": "mrr", "etiqueta": "MRR actual", "valor": 50000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Ingresos recurrentes de este mes, sin cobros puntuales."},
            {"id": "ant", "etiqueta": "MRR hace 12 meses", "valor": 35000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "mg", "etiqueta": "Margen de beneficio", "valor": -10, "unidad": "%", "min": -200, "max": 100, "paso": 1, "ayuda": "Margen EBITDA o de flujo de caja libre. En negativo si hay pérdidas."},
        ],
        "calculo": r"""
var arr = v.mrr * 12;
var r = [["ARR (ingresos recurrentes anuales)", arr, "eur"]];
if (v.ant <= 0) { r.push(["Aviso", "Sin MRR de hace un año no se puede calcular el crecimiento", "texto"]); return r; }
var ga = (v.mrr / v.ant - 1) * 100;
var gm = (Math.pow(v.mrr / v.ant, 1 / 12) - 1) * 100;
var r40 = ga + v.mg;
r.push(["Crecimiento anual", ga, "pct"]);
r.push(["Crecimiento mensual medio (CMGR)", gm, "pct"]);
r.push(["ARR dentro de un año al mismo ritmo", arr * v.mrr / v.ant, "eur"]);
r.push(["Regla del 40 (crecimiento + margen)", r40, "num"]);
r.push(["Veredicto", r40 >= 40 ? "Cumple la regla del 40" : "No llega a 40: le faltan " + (40 - r40).toFixed(1).replace(".", ",") + " puntos", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ARR = MRR × 12</code>
<code class="formula">crecimiento mensual medio = (MRR actual / MRR de hace 12 meses)^(1/12) − 1</code>
<code class="formula">regla del 40 = crecimiento anual (%) + margen de beneficio (%)</code>
<h2>Ejemplo</h2>
<p>Una empresa con un MRR de 50.000 € tiene un ARR de 600.000 €. Si hace un año su MRR era de 35.000 €, ha crecido un 42,9 % anual, un 3,0 % al mes de media. Con un margen del −10 %, su regla del 40 da <strong>32,9</strong>: no la cumple por 7,1 puntos.</p>
<h2>Cómo interpretarlo</h2>
<p>La regla del 40 es una referencia que usan muchos inversores en software: una empresa sana puede crecer mucho perdiendo dinero o crecer poco siendo muy rentable, pero la suma de ambas cosas debería llegar a 40. Es orientativa y pesa más en empresas ya consolidadas que en las que empiezan.</p>
""",
        "faq": [
            ("¿Qué entra en el MRR?", "Solo las cuotas recurrentes: suscripciones mensuales y la parte mensual de las anuales. No entran instalaciones, consultoría ni cobros puntuales."),
            ("¿Qué margen uso para la regla del 40?", "Lo más habitual es el margen EBITDA o el margen de flujo de caja libre. Usa siempre el mismo para comparar de un año a otro."),
        ],
        "relacionadas": ["churn-mrr-suscripciones", "crecimiento-anual-cagr", "valor-vida-cliente-ltv", "conversion-freemium"],
    },
    {
        "slug": "rentabilidad-food-truck",
        "titulo": "Rentabilidad de un food truck",
        "titulo_seo": "Calculadora de rentabilidad de un food truck por evento y al mes",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto gana un food truck por evento y al mes según los clientes, el ticket, el coste del producto y los gastos, y cuándo recuperas la inversión.",
        "palabras": ["rentabilidad food truck", "cuanto gana un food truck", "beneficio food truck", "negocio food truck", "foodtruck eventos", "montar un food truck"],
        "intro": "Escribe cuántos eventos haces al mes, los clientes y el ticket de cada uno, y tus gastos. Te damos el beneficio por evento, al mes y el plazo para recuperar la inversión.",
        "campos": [
            {"id": "ev", "etiqueta": "Eventos o días de venta al mes", "valor": 8, "unidad": "eventos", "min": 0, "paso": 1},
            {"id": "cli", "etiqueta": "Clientes por evento", "valor": 250, "unidad": "clientes", "min": 0, "paso": 5},
            {"id": "tk", "etiqueta": "Ticket medio por cliente", "valor": 9, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Sin IVA."},
            {"id": "cp", "etiqueta": "Coste del producto sobre ventas", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 0.5},
            {"id": "pl", "etiqueta": "Precio de la plaza o canon del evento", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
            {"id": "pe", "etiqueta": "Personal por evento", "valor": 250, "unidad": "€", "min": 0, "paso": 10},
            {"id": "cg", "etiqueta": "Combustible, gas y desplazamiento por evento", "valor": 60, "unidad": "€", "min": 0, "paso": 5},
            {"id": "gf", "etiqueta": "Gastos fijos mensuales", "valor": 900, "unidad": "€", "min": 0, "paso": 10, "ayuda": "Seguro, cuota de financiación, licencias, mantenimiento, gestoría."},
            {"id": "inv", "etiqueta": "Inversión inicial (vehículo y equipamiento)", "valor": 45000, "unidad": "€", "min": 0, "paso": 500},
        ],
        "calculo": r"""
var ve = v.cli * v.tk;
var bev = ve * (1 - v.cp / 100) - v.pl - v.pe - v.cg;
var bm = bev * v.ev - v.gf;
var r = [
  ["Beneficio por evento", bev, "eur"],
  ["Beneficio al mes", bm, "eur"],
  ["Ventas por evento", ve, "eur"],
  ["Ventas al mes", ve * v.ev, "eur"],
];
if (bev > 0) r.push(["Eventos al mes para cubrir los gastos fijos", v.gf / bev, "num"]);
else r.push(["Aviso", "Cada evento pierde dinero: sube el ticket, atrae más clientes o busca plazas más baratas", "texto"]);
var mu = v.tk * (1 - v.cp / 100);
if (mu > 0) r.push(["Clientes por evento para no perder dinero en él", (v.pl + v.pe + v.cg) / mu, "num"]);
if (bm > 0 && v.inv > 0) r.push(["Meses para recuperar la inversión", v.inv / bm, "meses"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">beneficio por evento = clientes × ticket × (1 − % coste del producto) − plaza − personal − combustible</code>
<code class="formula">beneficio mensual = beneficio por evento × eventos − gastos fijos</code>
<h2>Ejemplo</h2>
<p>Un food truck que atiende a 250 clientes con un ticket de 9 € vende 2.250 € por evento. Tras un 30 % de coste del producto, 300 € de plaza, 250 € de personal y 60 € de combustible, gana 965 € por evento. Con 8 eventos y 900 € de gastos fijos, deja <strong>6.820 € al mes</strong> antes de impuestos, y recupera 45.000 € de inversión en unos 6,6 meses.</p>
<h2>Cómo interpretarlo</h2>
<p>La rentabilidad depende sobre todo de los eventos: los grandes festivales traen muchos clientes pero cobran plazas caras, y los mercados pequeños al revés. Calcula cada tipo de evento por separado y quédate con los que dejan más beneficio por día de trabajo. Ten en cuenta que en invierno suele haber menos eventos.</p>
""",
        "faq": [
            ("¿Cuánto cuesta una plaza en un evento?", "Varía mucho: desde un canon fijo pequeño en mercados locales hasta cantidades altas o un porcentaje de las ventas en festivales grandes. Pregunta siempre antes de comprometerte."),
            ("¿El resultado incluye impuestos?", "No: es el beneficio antes de impuestos y, si trabajas tú en el camión, antes de tu propio sueldo, salvo que lo incluyas en el personal."),
        ],
        "relacionadas": ["break-even-restaurante", "rentabilidad-franquicia", "escandallo-coste-plato", "punto-equilibrio"],
    },
    {
        "slug": "crecimiento-ventas-interanual",
        "titulo": "Crecimiento de las ventas mes a mes y año a año",
        "titulo_seo": "Calculadora de crecimiento de ventas: mensual, interanual y tasa media",
        "categoria": "compras-y-negocio",
        "descripcion": "Pega las ventas de cada mes y calcula el crecimiento del último mes, el interanual, el total y la tasa media de crecimiento mensual y anual.",
        "palabras": ["crecimiento ventas", "crecimiento interanual", "variacion mensual ventas", "tasa de crecimiento media", "crecimiento mes a mes", "evolucion ventas", "yoy"],
        "intro": "Escribe las ventas de cada mes, de la más antigua a la más reciente, separadas por punto y coma. Con 13 meses o más te damos también el crecimiento interanual.",
        "campos": [
            {"id": "lista", "etiqueta": "Ventas de cada mes (de la más antigua a la más reciente)", "tipo": "texto", "valor": "12000; 12500; 11800; 13200; 14000; 13800; 15100", "ejemplo": "Por ejemplo: 12000; 12500; 11800; 13200"},
        ],
        "calculo": r"""
var num = function (s) { return Number(s.indexOf(",") >= 0 || /^\d{1,3}(\.\d{3})+$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s); };
var p = String(v.lista || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(Boolean);
var x = [];
for (var i = 0; i < p.length; i++) { var n = num(p[i].replace(/[€\s]/g, "")); if (!(n >= 0) || p[i] === "") return "No entiendo el valor '" + p[i] + "'. Escribe solo números separados por punto y coma."; x.push(n); }
if (x.length < 2) return "Escribe al menos las ventas de dos meses.";
var k = x.length, u = x[k - 1], a = x[k - 2], ini = x[0];
var r = [];
if (a > 0) r.push(["Crecimiento del último mes", (u / a - 1) * 100, "pct"]);
if (k >= 13 && x[k - 13] > 0) r.push(["Crecimiento interanual (mismo mes del año anterior)", (u / x[k - 13] - 1) * 100, "pct"]);
if (ini > 0) {
  r.push(["Crecimiento total del periodo", (u / ini - 1) * 100, "pct"]);
  var gm = Math.pow(u / ini, 1 / (k - 1)) - 1;
  r.push(["Tasa media de crecimiento mensual", gm * 100, "pct"]);
  r.push(["Equivalente anual a ese ritmo", (Math.pow(1 + gm, 12) - 1) * 100, "pct"]);
}
var mejor = -Infinity, peor = Infinity, im = 0, ip = 0;
for (var j = 1; j < k; j++) { if (x[j - 1] > 0) { var g = x[j] / x[j - 1] - 1; if (g > mejor) { mejor = g; im = j; } if (g < peor) { peor = g; ip = j; } } }
if (isFinite(mejor)) { r.push(["Mejor mes (mes " + (im + 1) + ")", mejor * 100, "pct"]); r.push(["Peor mes (mes " + (ip + 1) + ")", peor * 100, "pct"]); }
var s = 0; for (var t = 0; t < k; t++) s += x[t];
r.push(["Ventas totales del periodo", s, "eur"]);
r.push(["Media mensual", s / k, "eur"]);
if (!r.length) return "La primera venta no puede ser cero para calcular el crecimiento.";
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">crecimiento de un mes = ventas del mes / ventas del mes anterior − 1</code>
<code class="formula">interanual = ventas del mes / ventas del mismo mes del año anterior − 1</code>
<code class="formula">tasa media mensual = (última / primera)^(1 / (meses − 1)) − 1</code>
<h2>Ejemplo</h2>
<p>Con unas ventas de 12.000; 12.500; 11.800; 13.200; 14.000; 13.800 y 15.100 €, el último mes crece un 9,42 % (15.100 / 13.800 − 1). En los seis saltos del periodo las ventas suben un 25,83 % en total, lo que equivale a una tasa media del <strong>3,90 % al mes</strong>, un 58,5 % anual si se mantuviera.</p>
<h2>Cómo interpretarlo</h2>
<p>El crecimiento de un mes frente al anterior se ve muy afectado por la estacionalidad: diciembre o agosto no se pueden comparar con el mes de antes. Por eso el interanual, que compara con el mismo mes del año pasado, es la referencia más fiable. La tasa media resume la tendencia sin fijarse en los altibajos intermedios.</p>
""",
        "faq": [
            ("¿Qué es el crecimiento interanual?", "El que compara un mes con el mismo mes del año anterior, por ejemplo marzo de este año con marzo del pasado. Así se elimina el efecto de la temporada."),
            ("¿Por qué la tasa media no es la media de los crecimientos?", "Porque los crecimientos se encadenan. La tasa media compuesta es la que, aplicada cada mes, lleva exactamente de la primera cifra a la última."),
            ("¿Puedo usarlo con semanas o años?", "Sí: la cuenta es la misma. Solo ten en cuenta que la tasa 'mensual' será entonces semanal o anual, y que el interanual solo tiene sentido con meses."),
        ],
        "relacionadas": ["crecimiento-anual-cagr", "variacion-porcentual", "ticket-medio", "ingresos-recurrentes-arr"],
    },
    {
        "slug": "precio-psicologico",
        "titulo": "Precio psicológico: terminado en ,99 o ,95",
        "titulo_seo": "Calculadora de precio psicológico: precio terminado en ,99 o ,95 y su efecto en el margen",
        "categoria": "compras-y-negocio",
        "descripcion": "Convierte un precio redondo en un precio psicológico terminado en ,99, ,95, ,90 o en 9 y calcula cuánto margen pierdes y cuántas ventas extra necesitas.",
        "palabras": ["precio psicologico", "precio terminado en 99", "precios 9,99", "precio impar", "precio ,95", "fijar precio psicologico", "precio charm"],
        "intro": "Escribe el precio redondo que tenías pensado, el coste del producto y el IVA. Te damos el precio psicológico y cuánto cambia tu margen.",
        "campos": [
            {"id": "p", "etiqueta": "Precio redondo de venta (con IVA)", "valor": 20, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "fin", "etiqueta": "Terminación", "tipo": "opciones", "valor": "99",
             "opciones": [("99", "En ,99 (19,99)"), ("95", "En ,95 (19,95)"), ("90", "En ,90 (19,90)"), ("9", "En 9 euros (19, 29, 99…)")]},
            {"id": "c", "etiqueta": "Coste del producto por unidad (sin IVA)", "valor": 8, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "iva", "etiqueta": "IVA incluido en el precio", "valor": 21, "unidad": "%", "min": 0, "paso": 0.1, "ayuda": "Pon 0 si el precio es sin IVA."},
            {"id": "u", "etiqueta": "Unidades vendidas al mes", "valor": 500, "unidad": "uds.", "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (!(v.p > 0)) return "Escribe un precio mayor que cero.";
var q;
if (v.fin === "9") q = Math.floor((v.p - 9) / 10 + 1e-9) * 10 + 9;
else { var d = Number(v.fin) / 100; q = Math.floor(v.p - d + 1e-9) + d; }
if (!(q > 0)) return "El precio es demasiado bajo para esa terminación.";
var k = 1 + v.iva / 100;
var m0 = v.p / k - v.c, m1 = q / k - v.c;
var r = [
  ["Precio psicológico", q, "eur"],
  ["Rebaja por unidad", v.p - q, "eur"],
  ["Rebaja sobre el precio redondo", (1 - q / v.p) * 100, "pct"],
  ["Margen por unidad con el precio redondo (sin IVA)", m0, "eur"],
  ["Margen por unidad con el precio psicológico (sin IVA)", m1, "eur"],
];
if (m1 > 0 && m0 > 0) {
  r.push(["Ventas extra necesarias para ganar lo mismo", (m0 / m1 - 1) * 100, "pct"]);
  if (v.u > 0) r.push(["Margen que pierdes al mes si vendes lo mismo", (m0 - m1) * v.u, "eur"]);
} else r.push(["Aviso", "Con ese precio no cubres el coste del producto", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se toma el precio más alto con la terminación elegida que no supera tu precio redondo: 20 € pasa a 19,99 €; 25 € con terminación en 9 pasa a 19 €.</p>
<code class="formula">margen = precio / (1 + IVA) − coste</code>
<code class="formula">ventas extra necesarias = margen con el precio redondo / margen con el precio psicológico − 1</code>
<h2>Ejemplo</h2>
<p>Un producto que pensabas vender a 20 € con IVA y que te cuesta 8 €: a 19,99 € pierdes 0,83 céntimos de margen por unidad (8,529 € frente a 8,521 €). Te basta con vender un <strong>0,10 % más</strong> para ganar lo mismo; con 500 unidades al mes dejas de ganar unos 4 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Los precios terminados en 9 se perciben más baratos porque leemos la primera cifra (19 frente a 20). Funcionan mejor en productos de consumo y ofertas; en productos de lujo, un precio redondo transmite más calidad. Si la rebaja es grande, como bajar de 25 a 19 €, comprueba que las ventas extra que necesitas son realistas.</p>
""",
        "faq": [
            ("¿De verdad se vende más con precios acabados en ,99?", "Muchos estudios de marketing lo apuntan, sobre todo cuando cambia la primera cifra (de 20 a 19,99). Si solo cambian los céntimos de la misma decena, el efecto es menor."),
            ("¿Por qué el margen se calcula sin IVA?", "Porque el IVA que cobras no es tuyo: lo ingresas a Hacienda. Lo que te queda es el precio sin IVA menos el coste."),
        ],
        "relacionadas": ["margen-beneficio", "descuento-ventas-extra-necesarias", "margen-vs-markup", "elasticidad-precio-demanda"],
    },
    {
        "slug": "margenes-cadena-distribucion",
        "titulo": "Precio final con los márgenes de la cadena de distribución",
        "titulo_seo": "Calculadora de márgenes de distribución: fabricante, distribuidor y tienda hasta el PVP",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el precio de venta al público a partir del coste de fabricación y los márgenes del fabricante, el distribuidor y la tienda, con el IVA.",
        "palabras": ["cadena de distribucion margenes", "pvp desde coste", "margen distribuidor", "margen tienda", "precio mayorista minorista", "escandallo de precios", "multiplicador de precio"],
        "intro": "Escribe el coste de fabricación y el margen que pone cada eslabón. Te damos el precio de cada uno, el PVP final y cuánto se lleva cada parte.",
        "campos": [
            {"id": "c", "etiqueta": "Coste de fabricación por unidad", "valor": 10, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "m1", "etiqueta": "Margen del fabricante", "valor": 30, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "m2", "etiqueta": "Margen del distribuidor o mayorista", "valor": 20, "unidad": "%", "min": 0, "paso": 0.5, "ayuda": "Pon 0 si vendes directamente a la tienda."},
            {"id": "m3", "etiqueta": "Margen de la tienda", "valor": 40, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "tipo", "etiqueta": "Los márgenes son…", "tipo": "opciones", "valor": "venta",
             "opciones": [("venta", "Sobre el precio de venta (margen comercial)"), ("coste", "Sobre el coste (markup o recargo)")]},
            {"id": "iva", "etiqueta": "IVA del producto", "valor": 21, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var ms = [v.m1, v.m2, v.m3];
if (v.tipo === "venta" && ms.some(function (m) { return m >= 100; })) return "Un margen sobre el precio de venta tiene que ser menor del 100 %.";
var sube = function (p, m) { return v.tipo === "venta" ? p / (1 - m / 100) : p * (1 + m / 100); };
var p1 = sube(v.c, v.m1), p2 = sube(p1, v.m2), p3 = sube(p2, v.m3);
var pvp = p3 * (1 + v.iva / 100);
var r = [
  ["PVP con IVA", pvp, "eur"],
  ["PVP sin IVA", p3, "eur"],
  ["Precio de venta del fabricante", p1, "eur"],
  ["Precio de venta del distribuidor", p2, "eur"],
];
if (v.c > 0) r.push(["Multiplicador sobre el coste (PVP sin IVA / coste)", p3 / v.c, "num"]);
if (pvp > 0) {
  r.push(["Parte del PVP: coste de fabricación", v.c / pvp * 100, "pct"]);
  r.push(["Parte del PVP: fabricante", (p1 - v.c) / pvp * 100, "pct"]);
  r.push(["Parte del PVP: distribuidor", (p2 - p1) / pvp * 100, "pct"]);
  r.push(["Parte del PVP: tienda", (p3 - p2) / pvp * 100, "pct"]);
  r.push(["Parte del PVP: IVA", (pvp - p3) / pvp * 100, "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada eslabón compra al precio del anterior y le suma su margen:</p>
<code class="formula">margen sobre la venta: precio = precio de compra / (1 − margen)</code>
<code class="formula">margen sobre el coste: precio = precio de compra × (1 + margen)</code>
<code class="formula">PVP = precio de la tienda × (1 + IVA)</code>
<h2>Ejemplo</h2>
<p>Un producto que cuesta 10 € fabricar, con márgenes del 30 %, 20 % y 40 % sobre la venta: el fabricante lo vende a 14,29 €, el distribuidor a 17,86 € y la tienda a 29,76 € sin IVA. Con un 21 % de IVA, el PVP es de <strong>36,01 €</strong>, 2,98 veces el coste de fabricación.</p>
<h2>Cómo interpretarlo</h2>
<p>Cada intermediario multiplica el precio, por eso un producto puede costar al público tres o cuatro veces lo que cuesta fabricarlo. Si quieres un PVP concreto, prueba márgenes distintos o quita un eslabón (vender directamente a tiendas o al cliente final).</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre margen y markup?", "El margen se calcula sobre el precio de venta y el markup sobre el coste. Un 40 % de margen equivale a un 66,7 % de markup."),
            ("¿Cada eslabón paga IVA?", "Sí, pero las empresas se lo deducen. Solo el consumidor final lo soporta de verdad, por eso aquí se suma al final."),
        ],
        "relacionadas": ["margen-vs-markup", "margen-beneficio", "precio-dropshipping", "coste-unitario-produccion"],
    },
    {
        "slug": "objetivo-ventas-beneficio",
        "titulo": "Cuánto tengo que vender para ganar lo que quiero",
        "titulo_seo": "Calculadora de objetivo de ventas: cuánto vender para ganar un beneficio concreto",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántas unidades y cuántos euros tienes que vender al mes para cubrir los gastos fijos y ganar el beneficio que te has propuesto.",
        "palabras": ["objetivo de ventas", "cuanto tengo que vender", "ventas para ganar", "beneficio objetivo", "unidades a vender", "ventas necesarias beneficio", "meta de ventas"],
        "intro": "Escribe tus gastos fijos, el beneficio que quieres, el precio de venta y lo que te cuesta cada unidad. Te decimos cuánto tienes que vender.",
        "campos": [
            {"id": "gf", "etiqueta": "Gastos fijos del periodo", "valor": 3000, "unidad": "€", "min": 0, "paso": 10, "ayuda": "Alquiler, sueldos, cuotas, seguros… del mes o del periodo que quieras."},
            {"id": "b", "etiqueta": "Beneficio que quieres ganar", "valor": 2000, "unidad": "€", "min": 0, "paso": 10},
            {"id": "p", "etiqueta": "Precio de venta por unidad (sin IVA)", "valor": 25, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "cv", "etiqueta": "Coste variable por unidad", "valor": 10, "unidad": "€", "min": 0, "paso": 0.01, "ayuda": "Producto, materiales, envío, comisiones por venta."},
            {"id": "t", "etiqueta": "Impuesto sobre el beneficio (opcional)", "valor": 0, "unidad": "%", "min": 0, "max": 99, "paso": 0.5, "ayuda": "Si el beneficio que quieres es después de impuestos, pon el tipo que pagas."},
        ],
        "calculo": r"""
var mu = v.p - v.cv;
if (!(mu > 0)) return "El precio tiene que ser mayor que el coste variable: si no, cuanto más vendes más pierdes.";
var bai = v.b / (1 - v.t / 100);
var u = (v.gf + bai) / mu;
var ue = v.gf / mu;
return [
  ["Unidades que tienes que vender", Math.ceil(u - 1e-9), "int"],
  ["Ventas necesarias (sin IVA)", Math.ceil(u - 1e-9) * v.p, "eur"],
  ["Margen de contribución por unidad", mu, "eur"],
  ["Beneficio antes de impuestos necesario", bai, "eur"],
  ["Unidades para no perder dinero (punto de equilibrio)", Math.ceil(ue - 1e-9), "int"],
  ["Unidades extra sobre el punto de equilibrio", Math.ceil(u - 1e-9) - Math.ceil(ue - 1e-9), "int"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">margen por unidad = precio − coste variable</code>
<code class="formula">unidades = (gastos fijos + beneficio antes de impuestos) / margen por unidad</code>
<code class="formula">beneficio antes de impuestos = beneficio deseado / (1 − impuesto)</code>
<h2>Ejemplo</h2>
<p>Con 3.000 € de gastos fijos, un producto que vendes a 25 € y te cuesta 10 € deja 15 € por unidad. Para ganar 2.000 € tienes que vender (3.000 + 2.000) / 15 = 333,3, es decir, <strong>334 unidades</strong>: 8.350 € de ventas. Las primeras 200 solo cubren los gastos fijos.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el objetivo te parece inalcanzable, tienes tres palancas: subir el precio, bajar el coste variable o recortar gastos fijos. Pruébalas aquí para ver cuál reduce más las unidades necesarias.</p>
""",
        "faq": [
            ("¿Qué diferencia hay con el punto de equilibrio?", "El punto de equilibrio es lo que tienes que vender para ganar cero. Esta calculadora añade el beneficio que quieres conseguir encima."),
            ("¿Y si vendo varios productos?", "Usa como precio y coste variable las medias ponderadas por lo que vendes de cada uno, o la calculadora de punto de equilibrio multiproducto."),
        ],
        "relacionadas": ["punto-equilibrio", "margen-contribucion", "punto-equilibrio-multiproducto", "apalancamiento-operativo"],
    },
    {
        "slug": "precio-servicio-coste-hora",
        "titulo": "Precio de un servicio por horas",
        "titulo_seo": "Calculadora para presupuestar un servicio: horas, coste por hora, materiales y margen",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el precio de un trabajo o servicio a partir de las horas estimadas, tu coste por hora, los materiales, un margen para imprevistos y tu beneficio.",
        "palabras": ["presupuesto servicio", "precio de un servicio", "cuanto cobrar por un trabajo", "presupuesto por horas", "precio mano de obra", "calcular presupuesto trabajo", "margen servicio"],
        "intro": "Escribe cuántas horas te llevará el trabajo, cuánto te cuesta cada hora, los materiales y el margen que quieres ganar. Te damos el precio del presupuesto.",
        "campos": [
            {"id": "h", "etiqueta": "Horas estimadas del trabajo", "valor": 10, "unidad": "h", "min": 0, "paso": 0.25},
            {"id": "ch", "etiqueta": "Coste por hora", "valor": 30, "unidad": "€/h", "min": 0, "paso": 0.5, "ayuda": "Lo que te cuesta una hora: tu sueldo o el del empleado, más la parte de gastos generales."},
            {"id": "imp", "etiqueta": "Margen de horas para imprevistos", "valor": 10, "unidad": "%", "min": 0, "paso": 1},
            {"id": "mat", "etiqueta": "Materiales y otros gastos del trabajo", "valor": 50, "unidad": "€", "min": 0, "paso": 1},
            {"id": "mg", "etiqueta": "Margen de beneficio sobre el precio", "valor": 25, "unidad": "%", "min": 0, "max": 95, "paso": 1},
            {"id": "iva", "etiqueta": "IVA a añadir", "valor": 21, "unidad": "%", "min": 0, "paso": 0.1, "ayuda": "Pon 0 si no aplicas IVA a este servicio."},
        ],
        "calculo": r"""
if (!(v.mg < 100)) return "El margen tiene que ser menor del 100 %.";
var hr = v.h * (1 + v.imp / 100);
var cmo = hr * v.ch;
var coste = cmo + v.mat;
var p = coste / (1 - v.mg / 100);
var r = [
  ["Precio sin IVA", p, "eur"],
  ["Precio con IVA", p * (1 + v.iva / 100), "eur"],
  ["Horas con imprevistos", hr, "horas"],
  ["Coste de la mano de obra", cmo, "eur"],
  ["Coste total del trabajo", coste, "eur"],
  ["Beneficio", p - coste, "eur"],
];
if (v.h > 0) r.push(["Precio por hora estimada (sin IVA)", p / v.h, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">horas con imprevistos = horas × (1 + % imprevistos)</code>
<code class="formula">coste = horas con imprevistos × coste por hora + materiales</code>
<code class="formula">precio sin IVA = coste / (1 − margen)</code>
<h2>Ejemplo</h2>
<p>Un trabajo de 10 horas con un 10 % de imprevistos son 11 horas. A 30 € la hora, la mano de obra cuesta 330 €; con 50 € de materiales, el coste es de 380 €. Para ganar un 25 % sobre el precio hay que cobrar 380 / 0,75 = <strong>506,67 € sin IVA</strong> (613,07 € con un 21 % de IVA), unos 50,67 € por cada hora estimada.</p>
<h2>Cómo interpretarlo</h2>
<p>El error más común al presupuestar es contar solo las horas productivas y olvidar los desplazamientos, las llamadas o las correcciones: por eso conviene un margen para imprevistos. Si el precio por hora resultante es más alto que el del mercado, revisa tu coste por hora o las horas que dedicas.</p>
""",
        "faq": [
            ("¿Qué es el coste por hora?", "Lo que te cuesta de verdad una hora de trabajo: el sueldo (o lo que quieres ganar tú) más la parte de alquiler, seguros, herramientas y demás gastos generales que corresponde a cada hora."),
            ("¿Margen sobre el precio o sobre el coste?", "Aquí es sobre el precio: un 25 % de margen significa que de cada 100 € que cobras, 25 € son beneficio. Equivale a un recargo del 33,3 % sobre el coste."),
        ],
        "relacionadas": ["tarifa-freelance", "tarifa-efectiva-proyecto", "margen-vs-markup", "precio-hora-maquina"],
    },
    {
        "slug": "entradas-equilibrio-evento",
        "titulo": "Entradas para cubrir los gastos de un evento",
        "titulo_seo": "Calculadora de punto de equilibrio de un evento: cuántas entradas vender",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántas entradas tienes que vender para cubrir los gastos de un concierto, fiesta o evento, qué parte del aforo es y cuánto ganarías.",
        "palabras": ["punto de equilibrio evento", "cuantas entradas vender", "rentabilidad concierto", "presupuesto evento", "organizar fiesta entradas", "aforo minimo rentable", "beneficio evento"],
        "intro": "Escribe los gastos fijos del evento, el precio de la entrada y lo que te cuesta cada asistente. Te decimos cuántas entradas necesitas vender para no perder dinero.",
        "campos": [
            {"id": "gf", "etiqueta": "Gastos fijos del evento", "valor": 6000, "unidad": "€", "min": 0, "paso": 10, "ayuda": "Sala, artistas, sonido, seguridad, publicidad, permisos…"},
            {"id": "p", "etiqueta": "Precio de la entrada (sin IVA)", "valor": 20, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "com", "etiqueta": "Comisión de la plataforma de venta", "valor": 5, "unidad": "%", "min": 0, "max": 100, "paso": 0.1},
            {"id": "cv", "etiqueta": "Coste por asistente", "valor": 3, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Pulseras, consumición incluida, regalo, limpieza…"},
            {"id": "ex", "etiqueta": "Ingresos extra por asistente", "valor": 4, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Margen medio de la barra o el merchandising por persona."},
            {"id": "af", "etiqueta": "Aforo", "valor": 800, "unidad": "personas", "min": 0, "paso": 1},
            {"id": "pr", "etiqueta": "Entradas que esperas vender", "valor": 500, "unidad": "entradas", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var mu = v.p * (1 - v.com / 100) + v.ex - v.cv;
if (!(mu > 0)) return "Cada asistente te cuesta más de lo que deja: sube el precio o reduce el coste por asistente.";
var eq = Math.ceil(v.gf / mu - 1e-9);
var r = [
  ["Entradas para cubrir los gastos", eq, "int"],
  ["Lo que deja cada asistente", mu, "eur"],
];
if (v.af > 0) {
  r.push(["Parte del aforo que hay que llenar", eq / v.af * 100, "pct"]);
  if (eq > v.af) r.push(["Aviso", "Ni llenando el aforo cubres los gastos", "texto"]);
  r.push(["Beneficio si se llena", v.af * mu - v.gf, "eur"]);
}
if (v.pr > 0) r.push(["Beneficio con las entradas previstas", v.pr * mu - v.gf, "eur"]);
if (v.pr > 0) r.push(["Precio mínimo de la entrada con las previstas", Math.max(0, (v.gf / v.pr + v.cv - v.ex) / (1 - v.com / 100)), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">lo que deja cada asistente = precio × (1 − comisión) + ingresos extra − coste por asistente</code>
<code class="formula">entradas de equilibrio = gastos fijos / lo que deja cada asistente</code>
<h2>Ejemplo</h2>
<p>Un concierto con 6.000 € de gastos fijos y entradas de 20 €: tras un 5 % de comisión quedan 19 €, más 4 € de margen de barra y menos 3 € de coste por persona, cada asistente deja 20 €. Hacen falta <strong>300 entradas</strong>, el 37,5 % de un aforo de 800. Si vendes 500, ganas 4.000 €; si llenas, 10.000 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el equilibrio está por encima del 60 o 70 % del aforo, el evento es arriesgado: un mal día o la lluvia te dejan en pérdidas. El precio mínimo te dice cuánto tendrías que cobrar para no perder dinero con las entradas que esperas vender.</p>
""",
        "faq": [
            ("¿Por qué el precio va sin IVA?", "Porque el IVA de la entrada no es tuyo: lo ingresas a Hacienda. Si el precio que cobras lo incluye, quítalo antes de escribirlo."),
            ("¿Cuento las invitaciones?", "No como entradas vendidas, pero sí su coste por asistente. Si regalas muchas, súmalas a los gastos fijos."),
        ],
        "relacionadas": ["punto-equilibrio", "mesas-para-evento", "break-even-restaurante", "rentabilidad-food-truck"],
    },
    {
        "slug": "tasa-recompra-clientes",
        "titulo": "Tasa de recompra y frecuencia de compra",
        "titulo_seo": "Calculadora de tasa de recompra de clientes y frecuencia de compra",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula qué porcentaje de tus clientes repite, cuántas veces compra cada cliente de media, el ticket medio y lo que deja cada cliente en el periodo.",
        "palabras": ["tasa de recompra", "repeat purchase rate", "frecuencia de compra", "clientes recurrentes", "porcentaje clientes que repiten", "fidelizacion clientes", "pedidos por cliente"],
        "intro": "Escribe cuántos clientes compraron en el periodo, cuántos lo hicieron más de una vez, el número de pedidos y las ventas. Te damos la tasa de recompra y la frecuencia.",
        "campos": [
            {"id": "cl", "etiqueta": "Clientes que compraron en el periodo", "valor": 1200, "unidad": "clientes", "min": 0, "paso": 1},
            {"id": "rep", "etiqueta": "Clientes que compraron más de una vez", "valor": 300, "unidad": "clientes", "min": 0, "paso": 1},
            {"id": "ped", "etiqueta": "Pedidos totales", "valor": 1800, "unidad": "pedidos", "min": 0, "paso": 1},
            {"id": "ven", "etiqueta": "Ventas totales (opcional)", "valor": 72000, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
if (!(v.cl > 0)) return "Escribe cuántos clientes compraron.";
if (v.rep > v.cl) return "Los clientes que repiten no pueden ser más que el total.";
if (v.ped < v.cl) return "Los pedidos no pueden ser menos que los clientes: cada cliente hizo al menos uno.";
var r = [
  ["Tasa de recompra", v.rep / v.cl * 100, "pct"],
  ["Frecuencia de compra (pedidos por cliente)", v.ped / v.cl, "num"],
  ["Clientes que compraron una sola vez", v.cl - v.rep, "int"],
];
if (v.rep > 0) r.push(["Pedidos medios de los que repiten", (v.ped - (v.cl - v.rep)) / v.rep, "num"]);
r.push(["Parte de los pedidos que vienen de clientes que repiten", (v.ped - (v.cl - v.rep)) / v.ped * 100, "pct"]);
if (v.ven > 0) {
  r.push(["Ticket medio por pedido", v.ven / v.ped, "eur"]);
  r.push(["Ventas por cliente en el periodo", v.ven / v.cl, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">tasa de recompra = clientes con más de un pedido / clientes totales</code>
<code class="formula">frecuencia de compra = pedidos / clientes</code>
<code class="formula">pedidos de los que repiten = (pedidos − clientes de una sola compra) / clientes que repiten</code>
<h2>Ejemplo</h2>
<p>Una tienda online con 1.200 clientes, de los que 300 han comprado más de una vez, y 1.800 pedidos tiene una tasa de recompra del <strong>25 %</strong> y una frecuencia de 1,5 pedidos por cliente. Los 900 clientes de una sola compra hicieron 900 pedidos, así que los 300 que repiten hicieron 900: 3 cada uno, la mitad de todos los pedidos. Con 72.000 € de ventas, el ticket medio es de 40 € y cada cliente deja 60 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Captar un cliente nuevo suele costar bastante más que conseguir que uno vuelva, por eso la recompra es clave para la rentabilidad. Compárala siempre con el mismo periodo (un año, por ejemplo) y en tu sector: en alimentación es mucho más alta que en muebles o electrónica.</p>
""",
        "faq": [
            ("¿Qué periodo uso?", "El que tenga sentido para tu producto: un año es lo más habitual. En periodos cortos la tasa sale más baja porque los clientes no han tenido tiempo de volver."),
            ("¿Qué es una buena tasa de recompra?", "Depende mucho del sector. Lo importante es que suba con el tiempo; compara tu tasa con la del año anterior."),
        ],
        "relacionadas": ["tasa-retencion-clientes", "valor-vida-cliente-ltv", "ticket-medio", "churn-mrr-suscripciones"],
    },
    {
        "slug": "coste-por-lead-cpl",
        "titulo": "Coste por lead (CPL) y coste por venta",
        "titulo_seo": "Calculadora de coste por lead (CPL), coste por venta (CPA) y conversión de una campaña",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el coste por lead, el coste por venta y la conversión de una campaña de publicidad, y si los ingresos compensan la inversión.",
        "palabras": ["coste por lead", "cpl", "cpa", "coste por adquisicion", "coste por contacto", "conversion leads ventas", "campaña captacion leads"],
        "intro": "Escribe lo que has invertido en la campaña, los clics, los leads (contactos) y las ventas que salieron de ellos. Te damos el coste de cada lead y de cada venta.",
        "campos": [
            {"id": "inv", "etiqueta": "Inversión en la campaña", "valor": 2000, "unidad": "€", "min": 0, "paso": 10},
            {"id": "cl", "etiqueta": "Clics o visitas (opcional)", "valor": 4000, "unidad": "clics", "min": 0, "paso": 1},
            {"id": "ld", "etiqueta": "Leads conseguidos", "valor": 160, "unidad": "leads", "min": 0, "paso": 1, "ayuda": "Formularios, llamadas, registros…"},
            {"id": "vt", "etiqueta": "Ventas cerradas", "valor": 12, "unidad": "ventas", "min": 0, "paso": 1},
            {"id": "im", "etiqueta": "Margen bruto medio por venta (opcional)", "valor": 600, "unidad": "€", "min": 0, "paso": 1, "ayuda": "Lo que te deja cada venta antes de la publicidad."},
        ],
        "calculo": r"""
if (!(v.ld > 0)) return "Escribe cuántos leads has conseguido.";
if (v.vt > v.ld) return "Las ventas no pueden ser más que los leads.";
var r = [["Coste por lead (CPL)", v.inv / v.ld, "eur"]];
if (v.vt > 0) r.push(["Coste por venta (CPA)", v.inv / v.vt, "eur"]);
r.push(["Conversión de lead a venta", v.vt / v.ld * 100, "pct"]);
if (v.cl > 0) {
  r.push(["Conversión de clic a lead", v.ld / v.cl * 100, "pct"]);
  r.push(["Coste por clic", v.inv / v.cl, "eur"]);
}
if (v.im > 0) {
  var mb = v.vt * v.im;
  r.push(["Margen generado por las ventas", mb, "eur"]);
  r.push(["Beneficio de la campaña", mb - v.inv, "eur"]);
  r.push(["CPL máximo para no perder dinero", v.vt / v.ld * v.im, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">CPL = inversión / leads</code>
<code class="formula">coste por venta = inversión / ventas</code>
<code class="formula">CPL máximo = conversión de lead a venta × margen por venta</code>
<h2>Ejemplo</h2>
<p>Una campaña de 2.000 € que trae 4.000 clics, 160 leads y 12 ventas tiene un coste por lead de <strong>12,50 €</strong> y un coste por venta de 166,67 €. El 4 % de los clics deja sus datos y el 7,5 % de los leads compra. Si cada venta deja 600 € de margen, la campaña genera 7.200 € y un beneficio de 5.200 €; podrías pagar hasta 45 € por lead sin perder dinero.</p>
<h2>Cómo interpretarlo</h2>
<p>Un CPL bajo no sirve de nada si esos leads no compran: compara campañas por el coste por venta y por el beneficio. El CPL máximo te dice hasta dónde puedes subir la puja en Google o en redes sociales manteniendo la rentabilidad.</p>
""",
        "faq": [
            ("¿Qué es un lead?", "Un contacto interesado que te deja sus datos: un formulario, una llamada, una solicitud de presupuesto o un registro."),
            ("¿Qué diferencia hay entre CPL y CPA?", "El CPL es lo que pagas por cada contacto y el CPA (o coste por adquisición) lo que pagas por cada cliente que acaba comprando."),
        ],
        "relacionadas": ["coste-adquisicion-cliente-cac", "cpm-cpc-ctr", "presupuesto-marketing-leads", "roas-publicidad"],
    },
    {
        "slug": "valoracion-inventario-fifo-pmp",
        "titulo": "Valoración de existencias: FIFO y precio medio ponderado",
        "titulo_seo": "Calculadora de valoración de inventario con FIFO y precio medio ponderado (PMP)",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el coste de las ventas y el valor de las existencias finales con el método FIFO y con el precio medio ponderado, a partir de tus compras.",
        "palabras": ["fifo", "precio medio ponderado", "pmp", "valoracion existencias", "valoracion inventario", "coste de ventas", "metodo fifo ejemplo"],
        "intro": "Escribe las compras del periodo en orden, como 'cantidad a precio', y las unidades vendidas. Te damos el coste de ventas y el valor del stock con los dos métodos.",
        "campos": [
            {"id": "lotes", "etiqueta": "Existencias iniciales y compras, en orden (cantidad a precio)", "tipo": "texto", "valor": "100 a 10; 50 a 12; 80 a 13", "ejemplo": "Por ejemplo: 100 a 10; 50 a 12; 80 a 13"},
            {"id": "vend", "etiqueta": "Unidades vendidas en el periodo", "valor": 170, "unidad": "uds.", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var num = function (s) { return Number(s.indexOf(",") >= 0 || /^\d{1,3}(\.\d{3})+$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s); };
var p = String(v.lotes || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(Boolean);
if (!p.length) return "Escribe al menos una compra, por ejemplo: 100 a 10.";
var L = [], n = 0, c = 0;
for (var i = 0; i < p.length; i++) {
  var m = p[i].replace(/\s+/g, " ").match(/^([\d.,]+)\s*(?:a|x|@|por|\*)\s*([\d.,]+)/i);
  if (!m) return "No entiendo '" + p[i] + "'. Escríbelo como 'cantidad a precio', por ejemplo: 100 a 10.";
  var q = num(m[1]), pr = num(m[2]);
  if (!(q > 0 && pr >= 0)) return "Revisa la compra '" + p[i] + "'.";
  L.push([q, pr]); n += q; c += q * pr;
}
if (!(v.vend >= 0)) return "Escribe las unidades vendidas.";
if (v.vend > n) return "Has vendido más unidades (" + v.vend + ") de las que tenías (" + n + ").";
var res = v.vend, cf = 0;
for (var j = 0; j < L.length && res > 0; j++) { var t = Math.min(res, L[j][0]); cf += t * L[j][1]; res -= t; }
var pmp = c / n;
return [
  ["Coste de las ventas (FIFO)", cf, "eur"],
  ["Valor de las existencias finales (FIFO)", c - cf, "eur"],
  ["Precio medio ponderado (PMP)", pmp, "eur"],
  ["Coste de las ventas (PMP)", v.vend * pmp, "eur"],
  ["Valor de las existencias finales (PMP)", (n - v.vend) * pmp, "eur"],
  ["Unidades en existencias al final", n - v.vend, "num"],
  ["Diferencia de coste de ventas (PMP − FIFO)", v.vend * pmp - cf, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p><strong>FIFO</strong> (lo primero que entra es lo primero que sale): las unidades vendidas se valoran al precio de las compras más antiguas, y el stock que queda al de las más recientes.</p>
<p><strong>Precio medio ponderado</strong>: todas las unidades se valoran al mismo precio medio.</p>
<code class="formula">PMP = suma de (cantidad × precio) / unidades totales</code>
<code class="formula">existencias finales = coste total de las compras − coste de las ventas</code>
<h2>Ejemplo</h2>
<p>Con 100 unidades a 10 €, 50 a 12 € y 80 a 13 € (2.640 € y 230 unidades) y 170 vendidas: con FIFO las ventas cuestan 100 × 10 + 50 × 12 + 20 × 13 = <strong>1.860 €</strong> y las 60 que quedan valen 780 €. Con el precio medio ponderado (11,48 €), las ventas cuestan 1.951,30 € y el stock 688,70 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuando los precios suben, FIFO da un coste de ventas más bajo (y más beneficio) y un stock valorado más cerca del precio actual. En España, el Plan General de Contabilidad (Real Decreto 1514/2007, norma 10.ª) usa como regla general el precio medio ponderado y acepta el FIFO para bienes intercambiables; no contempla el LIFO. Esta calculadora usa el precio medio de todo el periodo; si recalculas el medio tras cada compra (PMP móvil), el resultado puede variar.</p>
""",
        "faq": [
            ("¿Puedo usar LIFO en España?", "No: la norma de registro y valoración 10.ª del Plan General de Contabilidad (Real Decreto 1514/2007) fija como regla general el precio medio ponderado y acepta el FIFO para bienes intercambiables; el LIFO no está previsto."),
            ("¿Dónde pongo las existencias iniciales?", "Como primera línea de la lista, con su cantidad y su precio de valoración."),
        ],
        "relacionadas": ["rotacion-inventario", "coste-almacenamiento-inventario", "precio-medio-acciones", "margen-bruto-operativo-neto"],
    },
    {
        "slug": "descuento-por-volumen",
        "titulo": "Descuento por volumen: precio por tramos de cantidad",
        "titulo_seo": "Calculadora de descuento por volumen: precio por tramos y precio medio por unidad",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el total y el precio medio por unidad de un pedido con precios por tramos de cantidad, y cuánto costaría llegar al siguiente tramo.",
        "palabras": ["descuento por volumen", "precio por tramos", "precio por cantidad", "descuento por cantidad", "tarifa escalonada", "precio mayorista por unidades", "rappel"],
        "intro": "Escribe la tabla de precios por tramos ('desde cantidad: precio') y la cantidad que quieres comprar. Te damos el total y el precio medio por unidad.",
        "campos": [
            {"id": "tr", "etiqueta": "Tramos (desde cantidad: precio por unidad)", "tipo": "texto", "valor": "1: 10; 50: 9; 100: 8; 500: 7", "ejemplo": "Por ejemplo: 1: 10; 50: 9; 100: 8"},
            {"id": "q", "etiqueta": "Cantidad que quieres comprar", "valor": 120, "unidad": "uds.", "min": 1, "paso": 1},
            {"id": "modo", "etiqueta": "Cómo se aplica el descuento", "tipo": "opciones", "valor": "todo",
             "opciones": [("todo", "Todas las unidades al precio del tramo alcanzado"), ("escalonado", "Escalonado: cada tramo a su precio")]},
        ],
        "calculo": r"""
var num = function (s) { return Number(s.indexOf(",") >= 0 || /^\d{1,3}(\.\d{3})+$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s); };
var p = String(v.tr || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(Boolean);
var T = [];
for (var i = 0; i < p.length; i++) {
  var m = p[i].replace(/\s+/g, " ").match(/^([\d.,]+)\s*[:=]\s*([\d.,]+)/);
  if (!m) return "No entiendo el tramo '" + p[i] + "'. Escríbelo como 'desde cantidad: precio', por ejemplo: 50: 9.";
  var d = num(m[1]), pr = num(m[2]);
  if (!(d >= 0 && pr >= 0)) return "Revisa el tramo '" + p[i] + "'.";
  T.push([d, pr]);
}
if (!T.length) return "Escribe al menos un tramo, por ejemplo: 1: 10.";
T.sort(function (a, b) { return a[0] - b[0]; });
if (T[0][0] > 1) T.unshift([1, T[0][1]]);
var q = Math.floor(v.q);
if (!(q >= 1)) return "Escribe una cantidad de al menos 1 unidad.";
var precioDe = function (n) { var r = T[0][1]; for (var k = 0; k < T.length; k++) if (n >= T[k][0]) r = T[k][1]; return r; };
var totalDe = function (n) {
  if (v.modo !== "escalonado") return n * precioDe(n);
  var t = 0;
  for (var k = 0; k < T.length; k++) {
    var desde = Math.max(T[k][0], 1), hasta = k + 1 < T.length ? T[k + 1][0] - 1 : Infinity;
    if (n < desde) break;
    t += (Math.min(n, hasta) - desde + 1) * T[k][1];
  }
  return t;
};
var tot = totalDe(q), base = q * T[0][1];
var r = [
  ["Total del pedido", tot, "eur"],
  ["Precio medio por unidad", tot / q, "eur"],
  ["Ahorro frente al precio sin descuento", base - tot, "eur"],
  ["Descuento medio", base > 0 ? (1 - tot / base) * 100 : 0, "pct"],
];
var sig = null;
for (var k2 = 0; k2 < T.length; k2++) if (T[k2][0] > q) { sig = T[k2]; break; }
if (sig) {
  var ts = totalDe(sig[0]);
  r.push(["Siguiente tramo", "desde " + sig[0] + " unidades a " + String(sig[1]).replace(".", ",") + " €", "texto"]);
  r.push(["Unidades que faltan para llegar", sig[0] - q, "int"]);
  r.push(["Total si compras " + sig[0] + " unidades", ts, "eur"]);
  if (ts >= tot) r.push(["Diferencia que pagarías por llegar", ts - tot, "eur"]);
  else r.push(["Comprar " + sig[0] + " unidades te sale más barato: ahorras", tot - ts, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Hay dos formas habituales de aplicar los descuentos por volumen:</p>
<ul>
<li><strong>Todo al precio del tramo</strong>: si llegas a 100 unidades, todas se cobran al precio de ese tramo.</li>
<li><strong>Escalonado</strong>: las primeras unidades se cobran al precio del primer tramo, las siguientes al del segundo, y así sucesivamente (como los tramos del IRPF).</li>
</ul>
<code class="formula">precio medio por unidad = total del pedido / unidades</code>
<h2>Ejemplo</h2>
<p>Con los tramos 1: 10 €, 50: 9 €, 100: 8 € y 500: 7 €, un pedido de 120 unidades cuesta <strong>960 €</strong> (8 € la unidad) si todo va al precio del tramo, frente a 1.200 € sin descuento. En modo escalonado cuesta 49 × 10 + 50 × 9 + 21 × 8 = 1.108 €, 9,23 € de media.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuando todas las unidades bajan de precio al cambiar de tramo, a veces comprar unas pocas más sale más barato que quedarse justo debajo: por ejemplo, 49 unidades a 10 € cuestan 490 € y 50 a 9 € solo 450 €. Fíjate en la diferencia que pagarías por llegar al siguiente tramo, pero compra solo lo que vayas a vender o usar.</p>
""",
        "faq": [
            ("¿Cómo escribo los tramos?", "Cada tramo como 'cantidad desde la que se aplica: precio', separados por punto y coma. Por ejemplo: 1: 10; 50: 9; 100: 8."),
            ("¿Qué es un rappel?", "Un descuento por volumen que se calcula sobre lo comprado en un periodo, normalmente un año, y se paga al final como abono. La cuenta de tramos es la misma."),
        ],
        "relacionadas": ["descuento", "precio-unitario-oferta", "cantidad-economica-pedido", "descuento-sucesivo"],
    },
    {
        "slug": "comision-marketplace",
        "titulo": "Cuánto te queda al vender en un marketplace",
        "titulo_seo": "Calculadora de comisiones de marketplace: lo que te queda tras comisión, envío e IVA",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula lo que te queda de cada venta en Amazon, Etsy, eBay u otro marketplace después de la comisión, la tarifa fija, el envío, la pasarela y el IVA.",
        "palabras": ["comision marketplace", "cuanto me queda vender amazon", "comisiones etsy", "comision ebay", "beneficio por venta marketplace", "tarifas vendedor", "calculadora comisiones venta online"],
        "intro": "Escribe el precio al que vendes (con IVA), las comisiones del marketplace, el envío y lo que te cuesta el producto. Te decimos cuánto te queda y tu margen real.",
        "campos": [
            {"id": "p", "etiqueta": "Precio de venta al cliente (con IVA)", "valor": 30, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "iva", "etiqueta": "IVA incluido en el precio", "valor": 21, "unidad": "%", "min": 0, "paso": 0.1, "ayuda": "Pon 0 si no repercutes IVA."},
            {"id": "com", "etiqueta": "Comisión del marketplace", "valor": 15, "unidad": "%", "min": 0, "max": 100, "paso": 0.1, "ayuda": "Porcentaje sobre el precio total que paga el cliente. Mira las tarifas de tu categoría."},
            {"id": "fija", "etiqueta": "Tarifa fija por venta", "valor": 0.5, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "pas", "etiqueta": "Comisión de la pasarela de pago", "valor": 0, "unidad": "%", "min": 0, "max": 100, "paso": 0.1, "ayuda": "Solo si el marketplace la cobra aparte."},
            {"id": "env", "etiqueta": "Coste del envío que pagas tú", "valor": 4, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "c", "etiqueta": "Coste del producto", "valor": 8, "unidad": "€", "min": 0, "paso": 0.01},
        ],
        "calculo": r"""
if (!(v.p > 0)) return "Escribe el precio de venta.";
var base = v.p / (1 + v.iva / 100);
var cuota = v.p - base;
var comis = v.p * v.com / 100 + v.fija + v.p * v.pas / 100;
var cobras = v.p - comis;
var queda = base - comis - v.env;
var ben = queda - v.c;
var r = [
  ["Beneficio por venta", ben, "eur"],
  ["Margen sobre el precio sin IVA", base > 0 ? ben / base * 100 : 0, "pct"],
  ["Lo que te ingresa el marketplace", cobras, "eur"],
  ["IVA que tienes que ingresar a Hacienda", cuota, "eur"],
  ["Comisiones totales", comis, "eur"],
  ["Lo que te queda tras IVA, comisiones y envío", queda, "eur"],
  ["Parte del precio que se lleva el marketplace", comis / v.p * 100, "pct"],
];
var m = 1 - v.com / 100 - v.pas / 100 - (1 - 1 / (1 + v.iva / 100));
if (m > 0) r.push(["Precio mínimo para no perder dinero (con IVA)", (v.fija + v.env + v.c) / m, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">precio sin IVA = precio / (1 + IVA)</code>
<code class="formula">comisiones = precio × (comisión + pasarela) + tarifa fija</code>
<code class="formula">beneficio = precio sin IVA − comisiones − envío − coste del producto</code>
<h2>Ejemplo</h2>
<p>Un producto vendido a 30 € con IVA incluido (24,79 € sin IVA): el marketplace cobra un 15 % sobre los 30 € más 0,50 €, en total 5 €. Si pagas 4 € de envío y el producto te cuesta 8 €, te quedan <strong>7,79 € de beneficio</strong>, un 31,4 % del precio sin IVA. Para no perder dinero tendrías que venderlo al menos a 18,48 €.</p>
<h2>Cómo interpretarlo</h2>
<p>La mayoría de marketplaces calculan la comisión sobre el precio total que paga el cliente, IVA incluido, así que el IVA también te cuesta comisión. Además, las comisiones suelen llevar su propio IVA, que una empresa o autónomo puede deducirse: por eso aquí no se suma. Revisa las tarifas de tu categoría, porque cambian mucho de un producto a otro.</p>
""",
        "faq": [
            ("¿La comisión se calcula con o sin IVA?", "En la mayoría de marketplaces, sobre el precio total que paga el cliente, IVA y a veces envío incluidos. Comprueba las condiciones de la tuya."),
            ("¿Y si el cliente paga el envío?", "Súmalo al precio de venta si la comisión también se cobra sobre él, y pon en el coste del envío lo que te cuesta a ti."),
        ],
        "relacionadas": ["precio-venta-amazon", "comision-tpv-pasarela", "precio-dropshipping", "coste-envio-por-pedido"],
    },
    {
        "slug": "factura-autonomo-retencion",
        "titulo": "Factura de autónomo con IVA y retención de IRPF",
        "titulo_seo": "Calculadora de factura de autónomo con IVA y retención de IRPF (15 % o 7 %)",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA, la retención de IRPF y el total a cobrar de una factura de autónomo con el 15 % o el 7 %, o la base a partir del total que quieres cobrar.",
        "palabras": ["factura autonomo", "factura con retencion", "retencion irpf factura", "factura 15 irpf", "factura 7 irpf nuevo autonomo", "calcular factura iva irpf", "base imponible factura"],
        "intro": "Escribe la base de la factura (o lo que quieres cobrar), el IVA y la retención. Te damos el desglose completo de la factura.",
        "campos": [
            {"id": "x", "etiqueta": "Importe", "valor": 1000, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "modo", "etiqueta": "El importe es…", "tipo": "opciones", "valor": "base",
             "opciones": [("base", "La base imponible (antes de IVA y retención)"), ("total", "El total que quiero cobrar (líquido)")]},
            {"id": "iva", "etiqueta": "IVA", "tipo": "opciones", "valor": "21",
             "opciones": [("21", "21 % (general)"), ("10", "10 % (reducido)"), ("4", "4 % (superreducido)"), ("0", "Sin IVA (exento o no sujeto)")]},
            {"id": "ret", "etiqueta": "Retención de IRPF", "tipo": "opciones", "valor": "15",
             "opciones": [("15", "15 % (profesionales, general)"), ("7", "7 % (nuevo autónomo: año de inicio y los dos siguientes)"), ("1", "1 % (actividades en módulos que retienen)"), ("0", "Sin retención (factura a particulares o actividad empresarial)")]},
        ],
        "calculo": r"""
var i = Number(v.iva) / 100, t = Number(v.ret) / 100;
if (!(v.x > 0)) return "Escribe un importe mayor que cero.";
var base = v.modo === "total" ? v.x / (1 + i - t) : v.x;
var cuota = base * i, rt = base * t;
return [
  ["Total a cobrar (líquido)", base + cuota - rt, "eur"],
  ["Base imponible", base, "eur"],
  ["IVA (" + v.iva + " %)", cuota, "eur"],
  ["Retención de IRPF (" + v.ret + " %)", rt, "eur"],
  ["Total de la factura (base + IVA)", base + cuota, "eur"],
  ["Lo que te queda tras ingresar el IVA", base - rt, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">total a cobrar = base + IVA − retención de IRPF</code>
<code class="formula">base a partir del total = total / (1 + IVA − retención)</code>
<p>Tipos de retención de 2026 según el cuadro de la Agencia Tributaria: <strong>15 %</strong> con carácter general para actividades profesionales, <strong>7 %</strong> para profesionales de nuevo inicio en el año de inicio y los dos siguientes, y <strong>1 %</strong> para determinadas actividades empresariales en estimación objetiva (módulos). El IVA general es del 21 %, el reducido del 10 % y el superreducido del 4 %.</p>
<h2>Ejemplo</h2>
<p>Una factura de 1.000 € de base con un 21 % de IVA y un 15 % de retención: IVA de 210 €, retención de 150 € y un total a cobrar de <strong>1.060 €</strong>. El IVA lo ingresas en el modelo 303 y la retención la ingresa tu cliente a cuenta de tu IRPF.</p>
<h2>Cómo interpretarlo</h2>
<p>La retención no es un gasto: es un adelanto de tu IRPF que se descuenta en la declaración de la renta. Solo se aplica cuando facturas a empresas o a otros autónomos por actividades profesionales; a los particulares no se les practica retención.</p>
<p>Fuente: <a href="https://sede.agenciatributaria.gob.es/static_files/Sede/Programas_ayuda/Retenciones/2026/CUADRO_TIPOS_RETENCION_IRPF_2026.pdf" rel="nofollow">Agencia Tributaria, cuadro de tipos de retención del IRPF de 2026</a>.</p>
""",
        "faq": [
            ("¿Cuándo puedo aplicar el 7 %?", "Si empiezas una actividad profesional y no la has ejercido en el año anterior, durante el año de inicio y los dos siguientes. Tienes que comunicárselo por escrito a tu cliente."),
            ("¿Tengo que poner retención si facturo a un particular?", "No: los particulares no practican retenciones. Tampoco se aplica, en general, a las actividades empresariales en estimación directa."),
            ("¿La retención se calcula sobre la base o sobre el total con IVA?", "Sobre la base imponible, sin el IVA."),
        ],
        "relacionadas": ["iva", "cuota-autonomo", "tarifa-freelance", "recargo-equivalencia"],
    },
    {
        "slug": "recargo-equivalencia",
        "titulo": "IVA con recargo de equivalencia",
        "titulo_seo": "Calculadora de recargo de equivalencia: 5,2 %, 1,4 %, 0,5 % y 1,75 %",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el IVA y el recargo de equivalencia de una factura de compra de un comercio minorista, y el margen que te queda al vender.",
        "palabras": ["recargo de equivalencia", "calcular recargo equivalencia", "recargo 5,2", "recargo equivalencia 1,4", "factura con recargo de equivalencia", "comercio minorista iva", "re iva"],
        "intro": "Escribe la base de la compra y elige el tipo de IVA. Te damos el IVA, el recargo de equivalencia y el total de la factura. Si quieres, añade el precio de venta para ver tu margen.",
        "campos": [
            {"id": "b", "etiqueta": "Base imponible de la compra", "valor": 1000, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "tipo", "etiqueta": "Tipo de IVA del producto", "tipo": "opciones", "valor": "21",
             "opciones": [("21", "IVA 21 % → recargo 5,2 %"), ("10", "IVA 10 % → recargo 1,4 %"), ("4", "IVA 4 % → recargo 0,5 %"), ("tabaco", "Labores del tabaco: IVA 21 % → recargo 1,75 %")]},
            {"id": "pvp", "etiqueta": "Lo que cobrarás al vender esa mercancía, IVA incluido (opcional)", "valor": 1800, "unidad": "€", "min": 0, "paso": 0.01},
        ],
        "calculo": r"""
var T = {"21": [21, 5.2], "10": [10, 1.4], "4": [4, 0.5], "tabaco": [21, 1.75]};
var t = T[v.tipo];
if (!t) return "Elige un tipo de IVA.";
if (!(v.b >= 0)) return "Escribe la base de la compra.";
var iva = v.b * t[0] / 100, re = v.b * t[1] / 100, tot = v.b + iva + re;
var r = [
  ["Total de la factura de compra", tot, "eur"],
  ["IVA (" + String(t[0]).replace(".", ",") + " %)", iva, "eur"],
  ["Recargo de equivalencia (" + String(t[1]).replace(".", ",") + " %)", re, "eur"],
];
if (v.pvp > 0) {
  r.push(["Beneficio bruto al vender", v.pvp - tot, "eur"]);
  r.push(["Margen sobre lo cobrado", (v.pvp - tot) / v.pvp * 100, "pct"]);
  r.push(["Precio de venta mínimo para no perder (con IVA)", tot, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En el régimen especial del recargo de equivalencia, el proveedor cobra al comerciante minorista el IVA y, además, un recargo. El comerciante no presenta declaraciones de IVA: no se deduce el IVA que paga ni ingresa el que cobra a sus clientes.</p>
<code class="formula">total de la factura = base + base × IVA + base × recargo</code>
<p>Tipos vigentes según la Agencia Tributaria: <strong>5,2 %</strong> para el IVA del 21 %, <strong>1,4 %</strong> para el del 10 %, <strong>0,5 %</strong> para el del 4 % y <strong>1,75 %</strong> para las labores del tabaco.</p>
<h2>Ejemplo</h2>
<p>Una compra de 1.000 € de base al 21 %: IVA de 210 €, recargo de 52 € y una factura de <strong>1.262 €</strong>. Si vendes esa mercancía por 1.800 € con IVA incluido, te quedan 538 € de beneficio bruto, porque el IVA que cobras al cliente no se ingresa: ya lo pagaste con el recargo.</p>
<h2>Cómo interpretarlo</h2>
<p>Para un minorista en este régimen, el coste de la mercancía es el total de la factura con IVA y recargo. Fija tus precios a partir de esa cifra. Ten en cuenta que, al vender, el ticket al cliente lleva el IVA incluido como cualquier otro comercio.</p>
<p>Fuente: <a href="https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-iva-2024/capitulo-06-regimenes-especiales-iva/regimen-especial-recargo-equivalencia/tipos-recargo-equivalencia.html" rel="nofollow">Agencia Tributaria, manual práctico de IVA: tipos del recargo de equivalencia</a>.</p>
""",
        "faq": [
            ("¿Quién está en recargo de equivalencia?", "Los comerciantes minoristas personas físicas (autónomos) y algunas entidades en atribución de rentas que venden a consumidores sin transformar los productos. Hay excepciones, como joyerías, concesionarios o venta de maquinaria industrial."),
            ("¿Tengo que presentar el modelo 303?", "No por las ventas de los productos en este régimen: el IVA y el recargo ya los ingresa tu proveedor. Sí si tienes otras actividades en régimen general o haces compras intracomunitarias."),
        ],
        "relacionadas": ["iva", "factura-autonomo-retencion", "margen-beneficio", "margen-vs-markup"],
    },
    {
        "slug": "ocupacion-hotel-revpar",
        "titulo": "Ocupación, ADR y RevPAR de un hotel",
        "titulo_seo": "Calculadora de ocupación hotelera, tarifa media (ADR) y RevPAR",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el porcentaje de ocupación, la tarifa media diaria (ADR) y el RevPAR de un hotel, hostal o apartamentos turísticos en un periodo.",
        "palabras": ["revpar", "adr hotel", "tarifa media diaria", "ocupacion hotelera", "calcular ocupacion hotel", "indicadores hoteleros", "ingreso por habitacion disponible"],
        "intro": "Escribe las habitaciones del establecimiento, los días del periodo, las noches vendidas y los ingresos por alojamiento. Te damos la ocupación, el ADR y el RevPAR.",
        "campos": [
            {"id": "hab", "etiqueta": "Habitaciones o apartamentos disponibles", "valor": 40, "unidad": "habitaciones", "min": 0, "paso": 1},
            {"id": "dias", "etiqueta": "Días del periodo", "valor": 30, "unidad": "días", "min": 1, "paso": 1},
            {"id": "ven", "etiqueta": "Noches de habitación vendidas", "valor": 900, "unidad": "noches", "min": 0, "paso": 1},
            {"id": "ing", "etiqueta": "Ingresos por alojamiento (sin IVA)", "valor": 81000, "unidad": "€", "min": 0, "paso": 10},
            {"id": "gop", "etiqueta": "Coste por habitación ocupada (opcional)", "valor": 25, "unidad": "€", "min": 0, "paso": 0.5, "ayuda": "Limpieza, lavandería, amenities, suministros por noche vendida."},
        ],
        "calculo": r"""
var disp = v.hab * v.dias;
if (!(disp > 0)) return "Escribe las habitaciones y los días del periodo.";
if (v.ven > disp) return "No puedes vender más noches (" + v.ven + ") de las disponibles (" + disp + ").";
var r = [
  ["Ocupación", v.ven / disp * 100, "pct"],
  ["Tarifa media diaria (ADR)", v.ven > 0 ? v.ing / v.ven : 0, "eur"],
  ["RevPAR (ingreso por habitación disponible)", v.ing / disp, "eur"],
  ["Noches disponibles", disp, "int"],
  ["Noches libres", disp - v.ven, "int"],
];
if (v.gop > 0) {
  var mg = v.ing - v.gop * v.ven;
  r.push(["Ingresos menos el coste de las habitaciones ocupadas", mg, "eur"]);
  r.push(["Margen por habitación disponible", mg / disp, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ocupación = noches vendidas / (habitaciones × días)</code>
<code class="formula">ADR = ingresos por alojamiento / noches vendidas</code>
<code class="formula">RevPAR = ingresos por alojamiento / noches disponibles = ADR × ocupación</code>
<h2>Ejemplo</h2>
<p>Un hotel de 40 habitaciones tiene 1.200 noches disponibles en un mes de 30 días. Si vende 900 noches por 81.000 €, su ocupación es del <strong>75 %</strong>, su tarifa media (ADR) de 90 € y su RevPAR de 67,50 €. Con 25 € de coste por habitación ocupada, le quedan 58.500 €, 48,75 € por habitación disponible.</p>
<h2>Cómo interpretarlo</h2>
<p>El RevPAR combina precio y ocupación en una sola cifra y es el indicador que más se usa para comparar hoteles y temporadas: subir el precio puede bajar la ocupación y viceversa. Si llenas con tarifas muy bajas, el RevPAR lo delata. Calcula siempre sin IVA y solo con los ingresos del alojamiento, sin desayunos ni otros servicios.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre ADR y RevPAR?", "El ADR es el precio medio de las habitaciones que vendes. El RevPAR reparte los ingresos entre todas las habitaciones, también las vacías, así que tiene en cuenta la ocupación."),
            ("¿Sirve para un piso turístico?", "Sí: con un solo apartamento, la ocupación es el porcentaje de noches alquiladas y el ADR el precio medio por noche."),
        ],
        "relacionadas": ["rentabilidad-airbnb", "utilizacion-capacidad-produccion", "ticket-medio", "break-even-restaurante"],
    },
    {
        "slug": "coste-total-propiedad",
        "titulo": "Calculadora del coste total de propiedad (TCO)",
        "titulo_seo": "Coste total de propiedad (TCO) de una máquina o un equipo: por año y por uso",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el coste total de tener una máquina, un ordenador o un vehículo durante su vida útil, con compra, mantenimiento, energía y valor de reventa.",
        "palabras": ["coste total de propiedad", "tco calculo", "total cost of ownership", "coste real de una maquina", "coste por uso equipo", "comparar coste total dos equipos"],
        "intro": "Pon lo que cuesta el equipo, los años que lo vas a usar, lo que esperas sacar al venderlo y los gastos de cada año. Sirve para comparar dos opciones: a veces la más barata al comprar es la más cara al final.",
        "campos": [
            {"id": "c", "etiqueta": "Precio de compra e instalación", "valor": 1200, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "n", "etiqueta": "Años de uso", "valor": 5, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "res", "etiqueta": "Valor de reventa al final", "valor": 200, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "m", "etiqueta": "Mantenimiento y reparaciones al año", "valor": 80, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "e", "etiqueta": "Energía, combustible y consumibles al año", "valor": 60, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "o", "etiqueta": "Otros gastos al año (seguro, licencias…)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "u", "etiqueta": "Usos, horas o kilómetros al año (opcional)", "valor": 250, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.c > 0)) return "Pon el precio de compra.";
if (!(v.n > 0)) return "Pon los años que vas a usar el equipo.";
var res = v.res > 0 ? v.res : 0, an = (v.m > 0 ? v.m : 0) + (v.e > 0 ? v.e : 0) + (v.o > 0 ? v.o : 0);
var tco = v.c - res + an * v.n;
var r = [["Coste total de propiedad", tco, "eur"], ["Coste por año", tco / v.n, "eur"], ["Coste por mes", tco / v.n / 12, "eur"], ["Pérdida de valor (compra − reventa)", v.c - res, "eur"], ["Gastos de uso en todos los años", an * v.n, "eur"], ["Parte del total que es la compra", (v.c - res) / tco * 100, "pct"]];
if (v.u > 0) r.splice(3, 0, ["Coste por uso, hora o km", tco / (v.u * v.n), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coste total de propiedad (en inglés, <em>total cost of ownership</em> o TCO) suma todo lo que pagas por tener un bien mientras lo usas, no solo el precio de compra:</p>
<code class="formula">TCO = precio de compra − valor de reventa + años × (mantenimiento + energía + otros gastos anuales)<br>coste por uso = TCO ÷ (usos al año × años)</code>
<p>Es un cálculo sencillo, sin inflación ni intereses. Si vas a financiar la compra, suma también los intereses del préstamo al precio.</p>
<h2>Ejemplo</h2>
<p>Una máquina de 1.200 € que se usa 5 años, se revende por 200 € y gasta 80 € de mantenimiento y 60 € de energía al año cuesta 1.200 − 200 + 5 × 140 = <strong>1.700 €</strong>: 340 € al año. Con 250 usos al año, cada uso sale a 1,36 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Haz el cálculo con cada opción que dudes y compara el coste por año o por uso. Un equipo más caro pero más eficiente, más duradero o que se revende mejor suele salir a cuenta cuando se usa mucho. Si el resultado por uso es alto, puede compensar más alquilar o contratar el servicio.</p>
""",
        "faq": [
            ("¿Qué incluye el coste total de propiedad?", "La compra y la instalación, el mantenimiento, las reparaciones, la energía o el combustible, los consumibles, los seguros y licencias, y se resta lo que recuperas al venderlo."),
            ("¿Para qué sirve el TCO?", "Para comparar opciones por lo que cuestan de verdad durante toda su vida, y no solo por el precio de la etiqueta."),
            ("¿Cómo estimo el valor de reventa?", "Mira lo que se paga en el mercado de segunda mano por equipos parecidos con los años que tendrá el tuyo. Si no lo vas a vender, pon 0."),
        ],
        "relacionadas": ["coste-unitario-produccion", "precio-hora-maquina", "periodo-recuperacion-payback", "coste-por-uso"],
    },
    {
        "slug": "alquilar-o-comprar-maquina",
        "titulo": "¿Alquilar o comprar una máquina o una herramienta?",
        "titulo_seo": "Alquilar o comprar una máquina: a partir de cuántos días de uso compensa comprarla",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula si te sale mejor alquilar o comprar una máquina, una herramienta o un equipo, y a partir de cuántos días de uso al año compensa comprarlo.",
        "palabras": ["alquilar o comprar maquina", "compensa comprar herramienta o alquilar", "alquiler maquinaria o compra", "cuantos dias compensa alquilar", "alquilar o comprar equipo empresa", "alquiler herramientas vs comprar"],
        "intro": "Pon lo que cuesta comprar la máquina, cuántos años la usarías, lo que sacarías al venderla y lo que gasta de mantenimiento al año. Después, el precio del alquiler por día y cuántos días al año la necesitas.",
        "campos": [
            {"id": "c", "etiqueta": "Precio de compra", "valor": 900, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "n", "etiqueta": "Años que la usarías", "valor": 5, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "res", "etiqueta": "Valor de reventa al final", "valor": 300, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "m", "etiqueta": "Mantenimiento, seguro y almacenaje al año", "valor": 40, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pd", "etiqueta": "Precio del alquiler por día", "valor": 45, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "d", "etiqueta": "Días de uso al año", "valor": 4, "paso": "any", "min": 0, "unidad": "días"},
        ],
        "calculo": r"""
if (!(v.c > 0)) return "Pon el precio de compra.";
if (!(v.n > 0)) return "Pon los años que usarías la máquina.";
if (!(v.pd > 0)) return "Pon el precio del alquiler por día.";
var res = v.res > 0 ? v.res : 0, m = v.m > 0 ? v.m : 0, d = v.d > 0 ? v.d : 0;
var ca = (v.c - res) / v.n + m, aa = d * v.pd, eq = ca / v.pd;
var dec = d == 0 ? "Pon los días de uso para comparar" : (ca < aa ? "Te sale mejor comprarla" : (ca > aa ? "Te sale mejor alquilarla" : "Sale lo mismo"));
return [["Conclusión", dec, "texto"], ["Coste de comprar, por año", ca, "eur"], ["Coste de alquilar, por año", aa, "eur"], ["Diferencia al año", Math.abs(ca - aa), "eur"], ["Diferencia en todos los años", Math.abs(ca - aa) * v.n, "eur"], ["Días al año a partir de los que compensa comprar", eq, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Comprar tiene un coste fijo al año, la pérdida de valor de la máquina repartida en los años de uso más el mantenimiento, la uses mucho o poco. Alquilar cuesta solo los días que la usas:</p>
<code class="formula">coste de comprar al año = (precio − reventa) ÷ años + mantenimiento anual<br>coste de alquilar al año = días de uso × precio por día<br>días para que compense comprar = coste de comprar al año ÷ precio por día</code>
<h2>Ejemplo</h2>
<p>Una máquina de 900 € que se revende por 300 € a los 5 años y gasta 40 € al año cuesta 600 ÷ 5 + 40 = 160 € al año. Alquilarla a 45 € el día durante 4 días son 180 €: <strong>sale mejor comprarla</strong>, por 20 € al año. Compensa comprar a partir de 160 ÷ 45 ≈ 3,6 días de uso al año.</p>
<h2>Cómo interpretarlo</h2>
<p>Si estás cerca del punto de equilibrio, piensa en lo que no sale en las cuentas: el alquiler suele incluir el transporte, el mantenimiento y máquinas más nuevas, y no ocupa espacio; tener la máquina propia te da disponibilidad inmediata. Si la vas a financiar, suma los intereses al precio de compra.</p>
""",
        "faq": [
            ("¿Cuándo compensa comprar una herramienta en vez de alquilarla?", "Cuando los días que la usas al año, multiplicados por el precio del alquiler, superan lo que pierde de valor cada año más su mantenimiento."),
            ("¿Qué gastos olvidamos al comprar una máquina?", "El mantenimiento, las piezas de desgaste, el seguro, el almacenaje y lo que pierde de valor con los años."),
            ("¿Y si solo la necesito una vez?", "Casi siempre compensa alquilarla, salvo que sea muy barata o que la puedas revender enseguida por casi lo mismo."),
        ],
        "relacionadas": ["coste-total-propiedad", "precio-hora-maquina", "periodo-recuperacion-payback", "plan-anual-o-mensual"],
    },
    {
        "slug": "coste-energia-motor-electrico",
        "titulo": "Calculadora del coste de la luz de un motor eléctrico",
        "titulo_seo": "Coste de la electricidad de un motor eléctrico según la potencia, el rendimiento y las horas",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánta electricidad gasta un motor eléctrico y cuánto cuesta al año según su potencia, la carga, el rendimiento y las horas de uso.",
        "palabras": ["coste energia motor electrico", "consumo motor electrico kwh", "cuanto gasta un motor electrico", "consumo motor trifasico", "ahorro motor eficiente ie3 ie4", "coste electricidad motor industrial"],
        "intro": "Pon la potencia de la placa del motor, a qué porcentaje de esa potencia trabaja de media, su rendimiento, las horas que funciona y el precio de la luz. Si quieres comparar con un motor más eficiente, pon también su rendimiento.",
        "campos": [
            {"id": "p", "etiqueta": "Potencia del motor (la de la placa)", "valor": 7.5, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la potencia", "tipo": "opciones", "valor": "kw", "opciones": [("kw", "kW"), ("cv", "CV"), ("hp", "HP")]},
            {"id": "carga", "etiqueta": "Carga media", "valor": 75, "paso": "any", "min": 0, "max": 150, "unidad": "%", "ayuda": "Qué parte de la potencia de la placa usa de media. Un motor bien elegido suele trabajar entre el 60 y el 100 %."},
            {"id": "ef", "etiqueta": "Rendimiento del motor", "valor": 90, "paso": "any", "min": 1, "max": 100, "unidad": "%", "ayuda": "Viene en la placa o en la ficha técnica (η)."},
            {"id": "h", "etiqueta": "Horas de funcionamiento al día", "valor": 8, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
            {"id": "d", "etiqueta": "Días de uso al año", "valor": 250, "paso": "any", "min": 0, "max": 366, "unidad": "días"},
            {"id": "pr", "etiqueta": "Precio de la electricidad", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "ef2", "etiqueta": "Rendimiento de un motor más eficiente (opcional)", "valor": 93, "paso": "any", "min": 0, "max": 100, "unidad": "%", "ayuda": "Déjalo en 0 si no quieres comparar."},
        ],
        "calculo": r"""
if (!(v.p > 0)) return "Pon la potencia del motor.";
if (!(v.ef > 0 && v.ef <= 100)) return "El rendimiento tiene que estar entre 1 y 100 %.";
if (!(v.carga > 0)) return "Pon la carga media del motor.";
var kw = v.u === "cv" ? v.p * 0.73549875 : (v.u === "hp" ? v.p * 0.745699872 : v.p);
var mec = kw * v.carga / 100, pel = mec / (v.ef / 100);
var horas = (v.h > 0 ? v.h : 0) * (v.d > 0 ? v.d : 0), kwh = pel * horas, pr = v.pr > 0 ? v.pr : 0;
var r = [["Coste de la electricidad al año", kwh * pr, "eur"], ["Potencia eléctrica que consume", pel, "num"], ["Energía al año (kWh)", kwh, "num"], ["Coste por hora de funcionamiento", pel * pr, "eur"], ["Pérdidas en calor al año (kWh)", kwh - mec * horas, "num"]];
if (v.ef2 > v.ef && v.ef2 <= 100) { var kwh2 = mec / (v.ef2 / 100) * horas; r.push(["Ahorro al año con el motor más eficiente", (kwh - kwh2) * pr, "eur"]); r.push(["kWh ahorrados al año", kwh - kwh2, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La potencia de la placa de un motor es la potencia <strong>mecánica</strong> que da en el eje a plena carga. Para darla, el motor toma de la red algo más, porque una parte se pierde en calor. Esa diferencia es el rendimiento (η):</p>
<code class="formula">potencia eléctrica (kW) = potencia de placa × carga ÷ rendimiento<br>energía al año (kWh) = potencia eléctrica × horas al día × días al año<br>coste = energía × precio del kWh</code>
<p>Si la potencia está en caballos, se pasa a kW: 1 CV = 0,7355 kW y 1 HP = 0,7457 kW.</p>
<h2>Ejemplo</h2>
<p>Un motor de 7,5 kW que trabaja al 75 % de carga con un rendimiento del 90 % toma 7,5 × 0,75 ÷ 0,90 = 6,25 kW. Durante 8 horas y 250 días son 12.500 kWh, que a 0,15 €/kWh cuestan <strong>1.875 € al año</strong>. Con un motor del 93 % consumiría 12.097 kWh: se ahorran unos 403 kWh y 60 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>En un motor que funciona muchas horas, la electricidad que gasta durante su vida suele costar bastante más que el propio motor. Por eso un motor de mayor rendimiento o un variador de frecuencia (que baja la velocidad cuando no hace falta toda la potencia) se pueden pagar solos en pocos años. El cálculo no incluye la energía reactiva ni el término de potencia de la factura.</p>
""",
        "faq": [
            ("¿Cuánto gasta un motor de 1 CV?", "Un CV son unos 0,74 kW mecánicos. Con un rendimiento del 80 % y a plena carga toma unos 0,92 kW de la red, así que gasta unos 0,92 kWh por hora de funcionamiento."),
            ("¿Qué es la carga del motor?", "La parte de su potencia nominal que usa de verdad. Un motor de 10 kW que mueve una máquina que solo pide 6 kW trabaja al 60 % de carga."),
            ("¿Dónde veo el rendimiento?", "En la placa de características o en la ficha técnica del fabricante, como η o «efficiency». Las clases IE1 a IE4 indican de menos a más eficiente."),
            ("¿Un motor grande trabajando poco gasta más?", "Un motor muy sobredimensionado trabaja con poca carga, y a menos de la mitad de carga su rendimiento baja. Elegir la potencia justa también ahorra."),
        ],
        "relacionadas": ["consumo-electrico", "precio-hora-maquina", "coste-total-propiedad", "periodo-recuperacion-payback"],
    },
    {
        "slug": "cajas-palet-contenedor",
        "titulo": "Calculadora de cajas por palet y palets por camión",
        "titulo_seo": "Cuántas cajas caben en un palet y cuántos palets en un camión o contenedor",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántas cajas caben en un europalet o un palet americano, por capa y en total, el peso del palet y cuántas cajas lleva un camión o contenedor.",
        "palabras": ["cajas por palet", "cuantas cajas caben en un palet", "paletizado calculadora", "cajas por europalet", "palets por camion", "palets en un contenedor"],
        "intro": "Elige el palet, pon las medidas exteriores de la caja, la altura máxima de la carga (con el palet) y los pesos. Al final, pon cuántos palets caben en el camión o el contenedor.",
        "campos": [
            {"id": "pal", "etiqueta": "Palet", "tipo": "opciones", "valor": "euro", "opciones": [("euro", "Europalet (120 × 80 cm)"), ("usa", "Palet americano o universal (120 × 100 cm)"), ("medio", "Medio palet (80 × 60 cm)")]},
            {"id": "l", "etiqueta": "Largo de la caja", "valor": 40, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "w", "etiqueta": "Ancho de la caja", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h", "etiqueta": "Alto de la caja", "valor": 25, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "hmax", "etiqueta": "Altura máxima de la carga, con el palet", "valor": 180, "paso": "any", "min": 0, "unidad": "cm", "ayuda": "La que admite el almacén, el transportista o la resistencia de las cajas. El palet mide unos 14,4 cm."},
            {"id": "pc", "etiqueta": "Peso de cada caja", "valor": 8, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "pmax", "etiqueta": "Peso máximo de la carga del palet", "valor": 1000, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "np", "etiqueta": "Palets por camión o contenedor", "valor": 33, "paso": 1, "min": 0, "ayuda": "Tráiler de 13,6 m: unos 33 europalets o 26 americanos. Contenedor de 20 pies: 11 europalets o 10 americanos; de 40 pies: 23-24 o 20-21."},
        ],
        "calculo": r"""
if (!(v.l > 0 && v.w > 0 && v.h > 0)) return "Pon las tres medidas de la caja.";
var P = {euro: [120, 80], usa: [120, 100], medio: [80, 60]}[v.pal] || [120, 80], hp = 14.4;
var c1 = Math.floor(P[0] / v.l) * Math.floor(P[1] / v.w), c2 = Math.floor(P[0] / v.w) * Math.floor(P[1] / v.l), capa = Math.max(c1, c2);
if (capa < 1) return "La caja es más grande que el palet.";
var capas = Math.floor((v.hmax - hp) / v.h + 1e-9);
if (capas < 1) return "Con esa altura máxima no cabe ni una capa de cajas.";
var tot = capa * capas, limit = "";
if (v.pc > 0 && v.pmax > 0 && tot * v.pc > v.pmax) { var cpp = Math.floor(v.pmax / v.pc + 1e-9); limit = "Sí: el peso limita a " + cpp + " cajas"; tot = cpp; }
var r = [["Cajas por palet", tot, "int"], ["Cajas por capa", capa, "int"], ["Capas", capas, "int"], ["Altura del palet cargado (cm)", hp + Math.ceil(tot / capa) * v.h, "num"]];
if (v.pc > 0) r.push(["Peso de la carga del palet (kg)", tot * v.pc, "num"]);
r.push(["¿Limita el peso?", limit || "No", "texto"]);
r.push(["Aprovechamiento de la superficie del palet", capa * v.l * v.w / (P[0] * P[1]) * 100, "pct"]);
if (v.np > 0) { r.push(["Cajas por camión o contenedor", tot * v.np, "int"]); if (v.pc > 0) r.push(["Peso de las cajas por camión (kg)", tot * v.np * v.pc, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se prueba a colocar las cajas en el palet de las dos formas posibles (a lo largo y girada 90°) y se elige la que más cajas mete por capa. Después se calcula cuántas capas caben en la altura:</p>
<code class="formula">cajas por capa = máx[(⌊L ÷ l⌋ × ⌊A ÷ a⌋), (⌊L ÷ a⌋ × ⌊A ÷ l⌋)]<br>capas = ⌊(altura máxima − 14,4 cm) ÷ alto de la caja⌋<br>cajas por palet = cajas por capa × capas, salvo que el peso limite antes</code>
<h2>Ejemplo</h2>
<p>Cajas de 40 × 30 × 25 cm en un europalet de 120 × 80: a lo largo caben 3 × 2 = 6, pero giradas caben 4 × 2 = <strong>8 por capa</strong>. Con 180 cm de altura máxima caben (180 − 14,4) ÷ 25 = 6 capas: <strong>48 cajas</strong>, 384 kg si pesan 8 kg. En un tráiler con 33 palets van 1.584 cajas.</p>
<h2>Cómo interpretarlo</h2>
<p>La calculadora usa un mosaico sencillo, con todas las cajas de una capa en la misma dirección. Con cajas que no encajan bien, un mosaico mixto (unas filas giradas) puede meter alguna caja más; si el aprovechamiento de la superficie sale bajo, merece la pena probarlo. No dejes que las cajas sobresalgan del palet. Comprueba también el peso máximo del camión y la resistencia de las cajas de abajo.</p>
""",
        "faq": [
            ("¿Cuánto mide un europalet?", "120 × 80 cm y unos 14,4 cm de alto. El palet americano o universal mide 120 × 100 cm."),
            ("¿Cuántos palets caben en un tráiler?", "En un semirremolque de 13,6 m caben unos 33 europalets o 26 palets de 120 × 100, en una sola altura."),
            ("¿Qué altura puede tener un palet cargado?", "Depende del almacén, de las estanterías y del transporte; se suele trabajar entre 1,2 y 2 m. Pregunta al transportista o al almacén."),
        ],
        "relacionadas": ["peso-volumetrico", "coste-envio-por-pedido", "coste-almacenamiento-inventario", "metros-cubicos-mudanza"],
    },
    {
        "slug": "alquiler-local-sobre-ventas",
        "titulo": "Calculadora del peso del alquiler de un local sobre las ventas",
        "titulo_seo": "Tasa de esfuerzo del alquiler de un local: porcentaje sobre ventas y precio por m²",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula qué porcentaje de las ventas se va en el alquiler del local, el precio por metro cuadrado y el alquiler máximo que te puedes permitir.",
        "palabras": ["alquiler local porcentaje ventas", "tasa de esfuerzo alquiler local", "cuanto alquiler puede pagar un negocio", "alquiler por metro cuadrado local", "precio alquiler local m2", "renta local sobre facturacion"],
        "intro": "Pon el alquiler mensual del local (sin IVA), las ventas mensuales sin IVA y los metros cuadrados. Si quieres, cambia el porcentaje máximo de las ventas que quieres dedicar al alquiler.",
        "campos": [
            {"id": "a", "etiqueta": "Alquiler mensual (con gastos de comunidad, sin IVA)", "valor": 2000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vn", "etiqueta": "Ventas mensuales sin IVA", "valor": 25000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "m2", "etiqueta": "Superficie del local", "valor": 80, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "obj", "etiqueta": "Porcentaje máximo de las ventas para el alquiler", "valor": 10, "paso": "any", "min": 0, "max": 100, "unidad": "%", "ayuda": "Es una referencia tuya: depende del margen del negocio."},
        ],
        "calculo": r"""
if (!(v.a > 0)) return "Pon el alquiler mensual.";
if (!(v.vn > 0)) return "Pon las ventas mensuales.";
var t = v.a / v.vn * 100, r = [["Alquiler sobre las ventas", t, "pct"]];
if (v.m2 > 0) { r.push(["Alquiler por m² al mes", v.a / v.m2, "eur"]); r.push(["Alquiler por m² al año", v.a * 12 / v.m2, "eur"]); r.push(["Ventas por m² al mes", v.vn / v.m2, "eur"]); }
if (v.obj > 0) { r.push(["Alquiler máximo con tu porcentaje", v.vn * v.obj / 100, "eur"]); r.push(["Ventas necesarias para ese alquiler con tu porcentaje", v.a / (v.obj / 100), "eur"]); r.push(["¿Está dentro de tu límite?", t <= v.obj ? "Sí" : "No: pasa en " + String(Math.round((t - v.obj) * 10) / 10).replace(".", ",") + " puntos", "texto"]); }
r.push(["Alquiler al año", v.a * 12, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La tasa de esfuerzo del alquiler mide qué parte de lo que vendes se va en pagar el local. Se calcula con importes sin IVA, porque el IVA no es un ingreso ni un gasto del negocio:</p>
<code class="formula">tasa de esfuerzo = alquiler ÷ ventas × 100<br>alquiler por m² = alquiler ÷ superficie · alquiler máximo = ventas × porcentaje objetivo</code>
<h2>Ejemplo</h2>
<p>Un local de 80 m² por 2.000 € al mes en un negocio que vende 25.000 € al mes supone un <strong>8 %</strong> de las ventas, 25 € por m² al mes (300 € al año). Con un límite del 10 %, el alquiler máximo sería de 2.500 €, y para pagar 2.000 € harían falta 20.000 € de ventas al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>No hay un porcentaje oficial: lo que un negocio puede pagar depende de su margen bruto. Un negocio de margen alto aguanta un alquiler más caro que uno de margen bajo, como un supermercado. Como orientación, muchos comercios y restaurantes procuran que el alquiler no pase de alrededor del 10 % de las ventas; si te sale bastante por encima, revisa el plan de negocio o negocia la renta. Usa las ventas de un mes normal o la media del año, no las de los meses fuertes.</p>
""",
        "faq": [
            ("¿Qué porcentaje de las ventas debería ser el alquiler?", "Depende del sector y del margen. Muchos negocios toman como referencia que no pase del 8 al 12 % de las ventas, pero lo importante es que, tras pagar el alquiler y el resto de gastos, quede beneficio."),
            ("¿Incluyo la comunidad y el IBI?", "Sí, si los pagas tú: cuenta todo lo que cuesta ocupar el local cada mes (renta, comunidad, IBI repercutido, seguro del local). Sin IVA."),
            ("¿Cómo comparo dos locales?", "Por el precio por m² y, sobre todo, por las ventas que esperas en cada uno: un local más caro en una calle con más paso puede tener una tasa de esfuerzo menor."),
        ],
        "relacionadas": ["ventas-por-metro-cuadrado", "punto-equilibrio", "break-even-restaurante", "margen-bruto-operativo-neto"],
    },
    {
        "slug": "defectos-por-millon-dpmo",
        "titulo": "Calculadora de defectos por millón (DPMO) y nivel sigma",
        "titulo_seo": "DPMO, DPU, rendimiento y nivel sigma de un proceso (Six Sigma)",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula los defectos por millón de oportunidades (DPMO), los defectos por unidad, el rendimiento del proceso y su nivel sigma.",
        "palabras": ["dpmo calculadora", "defectos por millon", "nivel sigma calculadora", "six sigma dpmo", "ppm defectos", "rendimiento proceso yield"],
        "intro": "Pon cuántas unidades has revisado, cuántos defectos has encontrado y cuántas oportunidades de defecto tiene cada unidad (los puntos en los que puede fallar). Si solo cuentas piezas buenas o malas, deja 1.",
        "campos": [
            {"id": "u", "etiqueta": "Unidades revisadas", "valor": 1000, "paso": "any", "min": 0},
            {"id": "d", "etiqueta": "Defectos encontrados", "valor": 27, "paso": "any", "min": 0},
            {"id": "o", "etiqueta": "Oportunidades de defecto por unidad", "valor": 5, "paso": "any", "min": 1},
        ],
        "calculo": r"""
if (!(v.u > 0)) return "Pon las unidades revisadas.";
var o = v.o >= 1 ? v.o : 1, d = v.d > 0 ? v.d : 0, dpo = d / (v.u * o);
if (dpo > 1) return "Hay más defectos que oportunidades: revisa los datos.";
function inv(p) {
  var a = [-39.69683028665376, 220.9460984245205, -275.9285104469687, 138.357751867269, -30.66479806614716, 2.506628277459239];
  var b = [-54.47609879822406, 161.5858368580409, -155.6989798598866, 66.80131188771972, -13.28068155288572];
  var c = [-0.007784894002430293, -0.3223964580411365, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783];
  var e = [0.007784695709041462, 0.3224671290700398, 2.445134137142996, 3.754408661907416], q, r;
  if (p < 0.02425) { q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((e[0] * q + e[1]) * q + e[2]) * q + e[3]) * q + 1); }
  if (p > 0.97575) { q = Math.sqrt(-2 * Math.log(1 - p)); return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((e[0] * q + e[1]) * q + e[2]) * q + e[3]) * q + 1); }
  q = p - 0.5; r = q * q; return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
}
var res = [["Defectos por millón de oportunidades (DPMO)", dpo * 1e6, "num"], ["Defectos por unidad (DPU)", d / v.u, "num"], ["Rendimiento del proceso", (1 - dpo) * 100, "pct"]];
if (dpo === 0) res.push(["Nivel sigma (con desplazamiento de 1,5)", "Sin defectos en la muestra: no se puede estimar", "texto"]);
else if (dpo >= 1) res.push(["Nivel sigma (con desplazamiento de 1,5)", "Todas las oportunidades tienen defecto", "texto"]);
else res.push(["Nivel sigma (con desplazamiento de 1,5)", inv(1 - dpo) + 1.5, "num"]);
res.push(["Unidades sin ningún defecto (estimación de Poisson)", Math.exp(-d / v.u) * 100, "pct"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En Six Sigma se cuentan las <strong>oportunidades</strong> de defecto: cada punto de una unidad que puede salir mal (una soldadura, un campo de un formulario, una medida). Así se pueden comparar procesos sencillos y complejos:</p>
<code class="formula">DPU = defectos ÷ unidades · DPO = defectos ÷ (unidades × oportunidades)<br>DPMO = DPO × 1.000.000 · rendimiento = 1 − DPO<br>nivel sigma = z(1 − DPO) + 1,5</code>
<p>z es el valor de la distribución normal estándar, y el 1,5 es el desplazamiento que el método Six Sigma supone que tiene un proceso a largo plazo.</p>
<h2>Ejemplo</h2>
<p>Se revisan 1.000 unidades con 5 oportunidades cada una y se encuentran 27 defectos: DPO = 27 ÷ 5.000 = 0,0054, es decir, <strong>5.400 DPMO</strong>. El rendimiento es del 99,46 % y el nivel sigma, unos 4,05.</p>
<h2>Cómo interpretarlo</h2>
<p>Un proceso de 6 sigma tiene 3,4 DPMO; uno de 4 sigma, unos 6.210; y uno de 3 sigma, unos 66.800. Define bien las oportunidades y no las infles: con más oportunidades por unidad, el DPMO baja aunque haya los mismos defectos. Si solo clasificas las piezas en buenas o malas, pon 1 oportunidad y el DPMO coincide con las piezas defectuosas por millón (ppm).</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre DPMO y ppm?", "El ppm cuenta unidades defectuosas por millón de unidades; el DPMO, defectos por millón de oportunidades. Con una sola oportunidad por unidad coinciden."),
            ("¿Qué significa 6 sigma?", "Un nivel de calidad de 3,4 defectos por millón de oportunidades, contando el desplazamiento de 1,5 sigma a largo plazo."),
            ("¿Qué es una oportunidad de defecto?", "Cada característica de la unidad que se comprueba y que puede no cumplir lo especificado. Una factura con 10 campos que pueden estar mal tiene 10 oportunidades."),
        ],
        "relacionadas": ["oee-eficiencia-produccion", "utilizacion-capacidad-produccion", "coste-unitario-produccion", "porcentaje-de-error"],
    },
    {
        "slug": "takt-time-produccion",
        "titulo": "Calculadora del takt time de producción",
        "titulo_seo": "Takt time: ritmo de producción para cubrir la demanda y operarios necesarios",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el takt time, el ritmo al que hay que producir para cubrir la demanda, y compáralo con tu tiempo de ciclo y los operarios o puestos necesarios.",
        "palabras": ["takt time", "calcular takt time", "takt time formula", "tiempo takt lean", "tiempo de ciclo vs takt time", "ritmo de produccion demanda"],
        "intro": "Pon cuánto dura cada turno, el tiempo de descansos y paradas previstas por turno, los turnos al día y la demanda diaria. Si quieres, añade tu tiempo de ciclo y el tiempo de trabajo total por unidad.",
        "campos": [
            {"id": "ht", "etiqueta": "Duración de cada turno", "valor": 8, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "desc", "etiqueta": "Descansos y paradas previstas por turno", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "nt", "etiqueta": "Turnos al día", "valor": 2, "paso": "any", "min": 0},
            {"id": "dem", "etiqueta": "Demanda diaria", "valor": 420, "paso": "any", "min": 0, "unidad": "unidades"},
            {"id": "ciclo", "etiqueta": "Tiempo de ciclo actual de la línea (opcional)", "valor": 110, "paso": "any", "min": 0, "unidad": "s", "ayuda": "Cada cuántos segundos sale una unidad del puesto más lento."},
            {"id": "tc", "etiqueta": "Tiempo total de trabajo por unidad (opcional)", "valor": 540, "paso": "any", "min": 0, "unidad": "s", "ayuda": "La suma de los tiempos de todas las operaciones de una unidad."},
        ],
        "calculo": r"""
if (!(v.ht > 0) || !(v.nt > 0)) return "Pon la duración del turno y los turnos al día.";
if (!(v.dem > 0)) return "Pon la demanda diaria.";
var disp = (v.ht * 60 - (v.desc > 0 ? v.desc : 0)) * v.nt * 60;
if (!(disp > 0)) return "Los descansos no pueden ocupar todo el turno.";
var takt = disp / v.dem, r = [["Takt time (segundos por unidad)", takt, "num"], ["Takt time (minutos por unidad)", takt / 60, "num"], ["Tiempo disponible al día (min)", disp / 60, "num"], ["Unidades por hora que hay que sacar", 3600 / takt, "num"]];
if (v.ciclo > 0) { var cap = disp / v.ciclo; r.push(["Producción posible con tu tiempo de ciclo", cap, "num"]); r.push(["¿Llegas a la demanda?", v.ciclo <= takt ? "Sí, con un margen del " + String(Math.round((1 - v.ciclo / takt) * 1000) / 10).replace(".", ",") + " %" : "No: faltan unas " + Math.ceil(v.dem - cap) + " unidades al día", "texto"]); }
if (v.tc > 0) { r.push(["Operarios o puestos mínimos", Math.ceil(v.tc / takt - 1e-9), "int"]); r.push(["Operarios exactos (sin redondear)", v.tc / takt, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El takt time (de la palabra alemana <em>Takt</em>, compás) es el ritmo al que tiene que salir cada unidad para fabricar justo lo que piden los clientes con el tiempo que hay:</p>
<code class="formula">tiempo disponible = (duración del turno − descansos) × turnos<br>takt time = tiempo disponible ÷ demanda<br>operarios mínimos = tiempo total de trabajo por unidad ÷ takt time (redondeado hacia arriba)</code>
<h2>Ejemplo</h2>
<p>Con 2 turnos de 8 horas y 60 minutos de descansos en cada uno hay 840 minutos al día. Para 420 unidades, el takt time es 840 ÷ 420 = <strong>2 minutos (120 s) por unidad</strong>. Con un tiempo de ciclo de 110 s se llega con un 8,3 % de margen y se podrían hacer unas 458 unidades. Si cada unidad lleva 540 s de trabajo en total, hacen falta al menos 540 ÷ 120 = 4,5, es decir, 5 operarios o puestos.</p>
<h2>Cómo interpretarlo</h2>
<p>El takt time lo marca la demanda, no la máquina. Si el tiempo de ciclo del puesto más lento (el cuello de botella) es mayor que el takt, no llegas y hay que mejorar ese puesto, repartir mejor las tareas o añadir tiempo. Si es mucho menor, hay capacidad de sobra. Conviene dejar algo de margen para averías, cambios y defectos.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre takt time y tiempo de ciclo?", "El takt time es el ritmo que necesita el cliente; el tiempo de ciclo, el ritmo al que de verdad produce el proceso. Para cubrir la demanda, el tiempo de ciclo tiene que ser igual o menor que el takt."),
            ("¿Se restan las paradas por averías?", "Se restan las paradas previstas, como descansos, reuniones o limpiezas. Las averías no se restan del takt: se tienen en cuenta dejando margen en el tiempo de ciclo."),
            ("¿Y si la demanda cambia cada semana?", "Recalcula el takt con la demanda prevista de cada periodo. Muchas fábricas lo revisan cada mes o cada vez que cambia el plan."),
        ],
        "relacionadas": ["utilizacion-capacidad-produccion", "oee-eficiencia-produccion", "coste-unitario-produccion", "turnos-rotativos-horas"],
    },
    {
        "slug": "precio-tarifa-descuento-margen",
        "titulo": "Calculadora del precio de tarifa para mantener el margen con descuento",
        "titulo_seo": "Precio de tarifa necesario para no perder margen al hacer un descuento",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula qué precio de tarifa poner para que, después de aplicar un descuento al cliente, sigas ganando el margen que quieres sobre el coste.",
        "palabras": ["precio tarifa con descuento", "precio para mantener margen", "calcular precio de lista con descuento", "precio antes del descuento margen", "margen despues de descuento", "inflar precio para descuento"],
        "intro": "Pon lo que te cuesta el producto, el margen que quieres ganar y el descuento que vas a dar. Te decimos el precio de tarifa (de lista) que tienes que poner para que, tras el descuento, sigas ganando ese margen.",
        "campos": [
            {"id": "c", "etiqueta": "Coste del producto", "valor": 60, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tipo", "etiqueta": "Cómo mides el margen", "tipo": "opciones", "valor": "venta", "opciones": [("venta", "Margen sobre el precio de venta"), ("coste", "Recargo sobre el coste (markup)")]},
            {"id": "m", "etiqueta": "Margen que quieres ganar", "valor": 40, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "d", "etiqueta": "Descuento que vas a dar", "valor": 20, "paso": "any", "min": 0, "max": 99.9, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.c > 0)) return "Pon el coste del producto.";
if (!(v.d >= 0 && v.d < 100)) return "El descuento tiene que estar entre 0 y 100 %.";
var m = v.m / 100, pf;
if (v.tipo === "coste") pf = v.c * (1 + m);
else { if (!(m < 1)) return "El margen sobre el precio de venta tiene que ser menor que el 100 %."; pf = v.c / (1 - m); }
var pt = pf / (1 - v.d / 100), sin = (pt - v.c) / pt * 100;
var pfviejo = pf * (1 - v.d / 100);
return [["Precio de tarifa (antes del descuento)", pt, "eur"], ["Precio final que paga el cliente", pf, "eur"], ["Beneficio por unidad tras el descuento", pf - v.c, "eur"], ["Subida necesaria sobre el precio sin descuento", (pt / pf - 1) * 100, "pct"], ["Margen sobre venta si no hay descuento", sin, "pct"], ["Precio final si aplicas el descuento sin subir la tarifa", pfviejo, "eur"], ["Beneficio por unidad en ese caso", pfviejo - v.c, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula el precio final que necesitas cobrar para ganar tu margen, y después se «deshace» el descuento:</p>
<code class="formula">precio final = coste ÷ (1 − margen sobre venta) &nbsp;o&nbsp; coste × (1 + markup)<br>precio de tarifa = precio final ÷ (1 − descuento)</code>
<h2>Ejemplo</h2>
<p>Un producto que cuesta 60 € y en el que quieres un 40 % de margen sobre la venta tiene que venderse a 60 ÷ 0,6 = 100 €. Si vas a hacer un 20 % de descuento, la tarifa tiene que ser 100 ÷ 0,8 = <strong>125 €</strong>. Si dejaras la tarifa en 100 € y descontaras el 20 %, venderías a 80 € y solo ganarías 20 € en lugar de 40 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Para compensar un descuento no basta con subir el mismo porcentaje: un 20 % de descuento obliga a subir la tarifa un 25 %, y uno del 50 %, a doblarla. Esta cuenta sirve para fijar tarifas y descuentos comerciales a clientes; si anuncias rebajas al público, el precio anterior que muestres tiene que ser uno que hayas aplicado de verdad.</p>
""",
        "faq": [
            ("¿Por qué no basta con subir el 20 % para dar un 20 % de descuento?", "Porque el descuento se calcula sobre un precio mayor. 100 × 1,2 = 120, y 120 menos un 20 % son 96, no 100."),
            ("¿Margen o markup?", "El margen se mide sobre el precio de venta; el markup, sobre el coste. Un 40 % de margen equivale a un 66,7 % de markup."),
            ("¿Sirve para descuentos a distribuidores?", "Sí: si das un descuento comercial fijo a un cliente, la tarifa calculada es la que te deja tu margen tras ese descuento."),
        ],
        "relacionadas": ["margen-vs-markup", "margen-beneficio", "descuento", "precio-original-descuento"],
    },
    {
        "slug": "ventas-metro-lineal-estanteria",
        "titulo": "Calculadora de ventas y margen por metro lineal de estantería",
        "titulo_seo": "Ventas y margen por metro lineal de lineal o estantería en una tienda",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula las ventas y el margen por metro lineal de una estantería o sección de tu tienda y compáralos con la media de la tienda.",
        "palabras": ["ventas por metro lineal", "metro lineal estanteria", "rentabilidad del lineal", "margen por metro lineal", "productividad del lineal", "gestion del lineal supermercado"],
        "intro": "Pon lo que vende una sección en un periodo, su margen bruto, el largo del mueble y cuántas baldas tiene. Si quieres compararla con la tienda, añade las ventas totales y los metros lineales de toda la tienda.",
        "campos": [
            {"id": "ventas", "etiqueta": "Ventas de la sección en el periodo", "valor": 36000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "margen", "etiqueta": "Margen bruto de la sección", "valor": 30, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "largo", "etiqueta": "Largo del mueble", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "baldas", "etiqueta": "Número de baldas (alturas)", "valor": 5, "paso": 1, "min": 1},
            {"id": "vt", "etiqueta": "Ventas totales de la tienda en el mismo periodo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mt", "etiqueta": "Metros lineales de balda de toda la tienda (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
if (!(v.ventas > 0) || !(v.largo > 0)) return "Pon las ventas y el largo del mueble.";
var b = Math.max(1, Math.round(v.baldas || 1)), ml = v.largo * b, mg = v.ventas * (v.margen || 0) / 100;
var r = [["Ventas por metro lineal de balda", v.ventas / ml, "eur"], ["Margen por metro lineal de balda", mg / ml, "eur"], ["Ventas por metro de mueble (suelo)", v.ventas / v.largo, "eur"], ["Margen bruto total de la sección", mg, "eur"], ["Metros lineales de balda", ml, "num"]];
if (v.vt > 0 && v.mt > 0) {
  var pv = v.ventas / v.vt * 100, pe = ml / v.mt * 100;
  r.push(["Peso de la sección en las ventas", pv, "pct"], ["Peso de la sección en el lineal", pe, "pct"], ["Índice de rendimiento (ventas ÷ espacio)", pv / pe, "num"], ["Ventas por metro lineal de la tienda", v.vt / v.mt, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En comercio se llama <em>lineal</em> al espacio de exposición de los productos. Un mueble de 4 m con 5 baldas tiene 4 m de lineal en el suelo, pero 20 m lineales de balda, que es la medida que suele usarse para comparar:</p>
<code class="formula">metros lineales = largo del mueble × número de baldas<br>ventas por metro lineal = ventas ÷ metros lineales<br>índice de rendimiento = % de las ventas ÷ % del lineal</code>
<h2>Ejemplo</h2>
<p>Una sección que vende 36.000 € al año en un mueble de 4 m con 5 baldas vende 36.000 ÷ 20 = <strong>1.800 € por metro lineal</strong>; con un 30 % de margen, deja 540 € por metro. Si la tienda vende 600.000 € con 400 m lineales, la sección tiene el 6 % de las ventas y el 5 % del lineal: un índice de 1,2.</p>
<h2>Cómo interpretarlo</h2>
<p>Un índice de rendimiento mayor que 1 indica que la sección vende más de lo que le correspondería por su espacio: puede merecer más metros. Si es menor que 1, ocupa más sitio del que rinde. Compara siempre secciones con el mismo periodo, y mira el margen además de las ventas: una sección con ventas bajas pero mucho margen puede ser más rentable.</p>
""",
        "faq": [
            ("¿Cuento el mueble o las baldas?", "Para comparar secciones con muebles de distinta altura, cuenta los metros de balda (largo × baldas). Para medir la superficie de la tienda, cuenta el largo en el suelo."),
            ("¿Qué periodo uso?", "El que quieras, pero el mismo para la sección y para la tienda. Un año evita que influyan las temporadas."),
            ("¿Qué hago si una sección tiene un índice bajo?", "Puedes reducir su espacio, cambiar los productos de sitio o revisar el surtido, y dar ese lineal a las secciones con índice mayor que 1."),
        ],
        "relacionadas": ["ventas-por-metro-cuadrado", "margen-bruto-operativo-neto", "rotacion-inventario", "alquiler-local-sobre-ventas"],
    },
    {
        "slug": "coste-rotura-stock",
        "titulo": "Calculadora del coste de una rotura de stock",
        "titulo_seo": "Ventas y margen perdidos por quedarse sin stock",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula las ventas y el margen que pierdes cuando un producto se queda sin existencias, según lo que vendes al día y los clientes que esperan.",
        "palabras": ["coste rotura de stock", "ventas perdidas por falta de stock", "rotura de stock calculo", "coste quedarse sin existencias", "stockout coste", "perdidas por falta de inventario"],
        "intro": "Pon lo que vendes al día de ese producto, cuántos días has estado (o estarás) sin existencias, el precio y el coste. Si algunos clientes esperan o vuelven a comprar después, indica qué parte.",
        "campos": [
            {"id": "u", "etiqueta": "Unidades vendidas al día normalmente", "valor": 20, "paso": "any", "min": 0},
            {"id": "dias", "etiqueta": "Días sin stock", "valor": 5, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio de venta por unidad", "valor": 15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "c", "etiqueta": "Coste por unidad", "valor": 9, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "rec", "etiqueta": "Clientes que esperan o compran más tarde", "valor": 30, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "x", "etiqueta": "Coste extra por cliente que se pierde (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€", "ayuda": "Por ejemplo, lo que dejaría de comprarte en el futuro o el coste de un envío urgente."},
        ],
        "calculo": r"""
if (!(v.u > 0) || !(v.dias > 0)) return "Pon las unidades al día y los días sin stock.";
if (!(v.p > 0)) return "Pon el precio de venta.";
var dem = v.u * v.dias, rec = Math.min(100, Math.max(0, v.rec || 0)) / 100, perd = dem * (1 - rec);
var mg = perd * (v.p - (v.c || 0)), extra = perd * (v.x || 0);
return [["Margen perdido", mg + extra, "eur"], ["Ventas perdidas", perd * v.p, "eur"], ["Unidades perdidas", perd, "num"], ["Unidades que se recuperan más tarde", dem * rec, "num"], ["Demanda total en esos días", dem, "num"], ["Margen perdido por cada día sin stock", (mg + extra) / v.dias, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Mientras no hay existencias, la demanda sigue llegando. Una parte de los clientes espera o vuelve más tarde, y el resto compra en otro sitio o se lleva otra cosa:</p>
<code class="formula">unidades perdidas = ventas diarias × días sin stock × (1 − % que espera)<br>ventas perdidas = unidades perdidas × precio<br>margen perdido = unidades perdidas × (precio − coste) + coste extra por cliente perdido</code>
<h2>Ejemplo</h2>
<p>Un producto que vende 20 unidades al día pasa 5 días sin stock: la demanda es de 100 unidades. Si un 30 % de los clientes espera, se pierden 70: 70 × 15 = <strong>1.050 €</strong> en ventas y 70 × 6 = <strong>420 €</strong> de margen.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo que de verdad pierdes es el margen, no las ventas: el producto que no vendes tampoco lo has comprado. Compara el margen perdido por día con lo que costaría tener más stock de seguridad o pedir antes. Si el producto es de los que hacen venir al cliente a la tienda, la pérdida real es mayor, porque además deja de comprar otras cosas: inclúyelo en el coste extra.</p>
""",
        "faq": [
            ("¿Cómo sé qué porcentaje de clientes espera?", "Depende del producto: en básicos con muchas alternativas casi nadie espera; en productos exclusivos o encargos, muchos. Si no lo sabes, prueba con 0 % para ver el peor caso."),
            ("¿Cómo evito las roturas de stock?", "Calcula un punto de pedido con stock de seguridad según lo que vendes y lo que tarda el proveedor en servir."),
            ("¿Cuento las ventas o el margen?", "El margen. Las ventas perdidas son útiles para dar la cifra, pero el dinero que dejas de ganar es la diferencia entre precio y coste."),
        ],
        "relacionadas": ["punto-pedido-stock-seguridad", "rotacion-inventario", "coste-almacenamiento-inventario", "margen-contribucion"],
    },
    {
        "slug": "coste-piezas-rechazadas",
        "titulo": "Calculadora del coste de las piezas rechazadas, el reproceso y la chatarra",
        "titulo_seo": "Coste de la mala calidad: piezas rechazadas, reproceso y chatarra",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto te cuestan las piezas defectuosas de una producción: reproceso, chatarra, valor recuperado y coste real por pieza buena.",
        "palabras": ["coste piezas rechazadas", "coste de la no calidad", "coste reproceso", "coste chatarra produccion", "coste por pieza buena", "tasa de rechazo coste"],
        "intro": "Pon cuántas piezas fabricas, qué porcentaje sale defectuoso y lo que cuesta cada una. Indica qué parte de las defectuosas se puede arreglar (reprocesar), lo que cuesta arreglar cada una y lo que te pagan por la chatarra.",
        "campos": [
            {"id": "n", "etiqueta": "Piezas fabricadas", "valor": 10000, "paso": 1, "min": 0},
            {"id": "p", "etiqueta": "Piezas rechazadas", "valor": 3, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "c", "etiqueta": "Coste de fabricar una pieza", "valor": 2, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "q", "etiqueta": "Rechazadas que se pueden reprocesar", "valor": 40, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "cr", "etiqueta": "Coste de reprocesar una pieza", "valor": 0.5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vch", "etiqueta": "Valor de una pieza como chatarra", "valor": 0.2, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.n > 0) || !(v.c > 0)) return "Pon las piezas fabricadas y el coste por pieza.";
var p = Math.min(100, Math.max(0, v.p || 0)) / 100, q = Math.min(100, Math.max(0, v.q || 0)) / 100;
var R = v.n * p, rep = R * q, ch = R - rep, crep = rep * (v.cr || 0), pch = ch * (v.c - (v.vch || 0));
var buenas = v.n - ch, total = v.n * v.c + crep - ch * (v.vch || 0);
if (!(buenas > 0)) return "Con esos datos no sale ninguna pieza buena.";
return [["Coste total de la mala calidad", crep + pch, "eur"], ["Coste del reproceso", crep, "eur"], ["Pérdida por chatarra (coste − valor recuperado)", pch, "eur"], ["Piezas rechazadas", R, "num"], ["Piezas reprocesadas", rep, "num"], ["Piezas a chatarra", ch, "num"], ["Piezas buenas al final", buenas, "num"], ["Coste real por pieza buena", total / buenas, "eur"], ["Sobrecoste por pieza buena", total / buenas - v.c, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>De las piezas rechazadas, unas se arreglan (reproceso) y otras se tiran. Las que se arreglan cuestan el reproceso; las que se tiran cuestan lo que costó fabricarlas menos lo que se recupera vendiéndolas como chatarra:</p>
<code class="formula">rechazadas = fabricadas × % de rechazo<br>coste del reproceso = reprocesadas × coste de reprocesar<br>pérdida por chatarra = piezas a chatarra × (coste − valor de chatarra)<br>coste por pieza buena = (coste de fabricar todo + reproceso − chatarra recuperada) ÷ piezas buenas</code>
<h2>Ejemplo</h2>
<p>De 10.000 piezas a 2 € salen un 3 % defectuosas: 300. Se reprocesan 120 a 0,50 € (60 €) y 180 van a chatarra, con una pérdida de 180 × 1,80 = 324 €. La mala calidad cuesta <strong>384 €</strong> y cada una de las 9.820 piezas buenas sale a unos <strong>2,04 €</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El sobrecoste por pieza buena es lo que encarecen los defectos tu producto. Compáralo con lo que costaría mejorar el proceso. Aquí se supone que las piezas reprocesadas quedan bien; si alguna vuelve a fallar, súmala a la chatarra. No incluye otros costes de la mala calidad, como las inspecciones, las devoluciones de clientes o el tiempo de máquina perdido.</p>
""",
        "faq": [
            ("¿Qué es el coste de la no calidad?", "Lo que cuesta hacer las cosas mal: reprocesos, desechos, garantías, devoluciones e inspecciones extra. Esta calculadora mide la parte de reproceso y chatarra."),
            ("¿Merece la pena reprocesar?", "Si el coste de reprocesar es menor que el coste de la pieza menos su valor como chatarra, sí. En el ejemplo, 0,50 € frente a 1,80 €."),
            ("¿Cómo paso el porcentaje a defectos por millón?", "Multiplica el porcentaje por 10.000: un 3 % de rechazo son 30.000 defectos por millón."),
        ],
        "relacionadas": ["defectos-por-millon-dpmo", "coste-unitario-produccion", "oee-eficiencia-produccion", "mermas-alimentacion"],
    },
    {
        "slug": "lote-economico-pedido-eoq",
        "titulo": "Calculadora del lote económico de pedido (EOQ)",
        "titulo_seo": "Lote económico de pedido (EOQ o fórmula de Wilson): cuántas unidades pedir",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el lote económico de pedido (EOQ), cuántos pedidos hacer al año, cada cuántos días y el coste anual de pedir y almacenar.",
        "palabras": ["lote economico de pedido", "eoq calculadora", "formula de wilson", "cantidad optima de pedido", "cuanto pedir al proveedor", "economic order quantity"],
        "intro": "Pon las unidades que vendes o consumes al año, lo que te cuesta hacer cada pedido (transporte, gestión) y lo que cuesta tener una unidad almacenada un año, en euros o como porcentaje de su precio.",
        "campos": [
            {"id": "D", "etiqueta": "Demanda anual", "valor": 12000, "paso": "any", "min": 0, "unidad": "unidades"},
            {"id": "S", "etiqueta": "Coste de hacer un pedido", "valor": 50, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "modo", "etiqueta": "Coste de almacenar", "tipo": "opciones", "valor": "eur", "opciones": [("eur", "En euros por unidad y año"), ("pct", "Como % del precio de la unidad")]},
            {"id": "H", "etiqueta": "Coste de almacenar una unidad un año", "valor": 3, "paso": "any", "min": 0, "unidad": "€", "segun": {"modo": {"eur": "Coste de almacenar una unidad un año", "pct": None}}},
            {"id": "precio", "etiqueta": "Precio de compra de una unidad", "valor": 15, "paso": "any", "min": 0, "unidad": "€", "segun": {"modo": {"eur": None, "pct": "Precio de compra de una unidad"}}},
            {"id": "i", "etiqueta": "Coste anual de almacenar sobre el precio", "valor": 20, "paso": "any", "min": 0, "unidad": "%", "segun": {"modo": {"eur": None, "pct": "Coste anual de almacenar sobre el precio"}}},
        ],
        "calculo": r"""
if (!(v.D > 0) || !(v.S > 0)) return "Pon la demanda anual y el coste de cada pedido.";
var H = v.modo === "pct" ? (v.precio || 0) * (v.i || 0) / 100 : v.H;
if (!(H > 0)) return "Pon el coste de almacenar (mayor que 0).";
var Q = Math.sqrt(2 * v.D * v.S / H), n = v.D / Q, cp = n * v.S, ca = Q / 2 * H;
return [["Lote económico (unidades por pedido)", Q, "num"], ["Pedidos al año", n, "num"], ["Días entre pedidos", 365 / n, "num"], ["Coste anual de hacer pedidos", cp, "eur"], ["Coste anual de almacenar", ca, "eur"], ["Coste total anual (pedir + almacenar)", cp + ca, "eur"], ["Stock medio", Q / 2, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Pedir mucho de una vez ahorra en pedidos pero llena el almacén; pedir poco cada vez hace lo contrario. El lote económico (fórmula de Wilson) es la cantidad que hace mínima la suma de los dos costes:</p>
<code class="formula">EOQ = √(2 · D · S ÷ H)<br>pedidos al año = D ÷ EOQ · coste total = (D ÷ Q) · S + (Q ÷ 2) · H</code>
<p>D es la demanda anual, S el coste de cada pedido y H el coste de almacenar una unidad durante un año (espacio, seguro, dinero inmovilizado, mermas). Si lo tienes como porcentaje, H = precio × porcentaje.</p>
<h2>Ejemplo</h2>
<p>Con 12.000 unidades al año, 50 € por pedido y 3 € por unidad y año: EOQ = √(2 × 12.000 × 50 ÷ 3) = √400.000 ≈ <strong>632 unidades</strong>. Son unos 19 pedidos al año, uno cada 19 días, y el coste anual de pedir y almacenar es de unos 1.897 €.</p>
<h2>Cómo interpretarlo</h2>
<p>En el lote económico, el coste de pedir y el de almacenar son iguales. El coste total cambia poco cerca del óptimo, así que puedes redondear al tamaño de caja o palé más cercano sin perder casi nada. La fórmula supone una demanda constante y que el pedido llega entero; no tiene en cuenta descuentos por volumen ni el stock de seguridad, que se calcula aparte.</p>
""",
        "faq": [
            ("¿Qué incluye el coste de hacer un pedido?", "Todo lo que cuesta cada pedido aunque sea pequeño: transporte fijo, tiempo de gestión, recepción y control en el almacén."),
            ("¿Qué porcentaje uso para el coste de almacenar?", "Suele estar entre el 15 % y el 30 % del valor del producto al año, sumando el coste del dinero, el espacio, el seguro y las mermas. Usa tus propios datos si los tienes."),
            ("¿Y si el proveedor me hace descuento por cantidad?", "Calcula el coste total (compra + pedir + almacenar) con el lote económico y con la cantidad del descuento, y quédate con el menor."),
        ],
        "relacionadas": ["punto-pedido-stock-seguridad", "coste-almacenamiento-inventario", "rotacion-inventario", "descuento-por-volumen"],
    },
    {
        "slug": "productividad-picking-almacen",
        "titulo": "Calculadora de personas necesarias para el picking del almacén",
        "titulo_seo": "Productividad del picking: líneas por hora, horas y personas necesarias en el almacén",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántas personas necesitas para preparar los pedidos del día en el almacén según las líneas por pedido y las líneas por hora, y el coste por pedido.",
        "palabras": ["productividad picking", "lineas por hora picking", "personas necesarias almacen", "preparacion de pedidos calculo", "coste picking por pedido", "productividad almacen"],
        "intro": "Pon cuántos pedidos preparas al día, cuántas líneas (referencias distintas) tiene de media cada pedido y cuántas líneas prepara una persona en una hora. Ajusta la jornada, el tiempo realmente productivo y el coste por hora.",
        "campos": [
            {"id": "ped", "etiqueta": "Pedidos al día", "valor": 400, "paso": "any", "min": 0},
            {"id": "lin", "etiqueta": "Líneas por pedido (media)", "valor": 3.5, "paso": "any", "min": 0},
            {"id": "lph", "etiqueta": "Líneas que prepara una persona por hora", "valor": 80, "paso": "any", "min": 0},
            {"id": "h", "etiqueta": "Horas de la jornada", "valor": 8, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "ef", "etiqueta": "Tiempo productivo de la jornada", "valor": 85, "paso": "any", "min": 1, "max": 100, "unidad": "%", "ayuda": "Lo que queda tras pausas, reuniones, esperas y otras tareas."},
            {"id": "ch", "etiqueta": "Coste de una hora de trabajo (opcional)", "valor": 18, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.ped > 0) || !(v.lin > 0) || !(v.lph > 0)) return "Pon los pedidos, las líneas por pedido y las líneas por hora.";
if (!(v.h > 0)) return "Pon las horas de la jornada.";
var ef = Math.min(100, Math.max(1, v.ef || 100)) / 100, L = v.ped * v.lin, hp = L / v.lph, hpag = hp / ef;
var per = hpag / v.h, perE = Math.ceil(per - 1e-9);
var r = [["Personas necesarias", perE, "int"], ["Personas (cálculo exacto)", per, "num"], ["Líneas que preparar al día", L, "num"], ["Horas de picking necesarias", hp, "num"], ["Horas de trabajo con el tiempo no productivo", hpag, "num"], ["Pedidos por persona y hora", v.lph / v.lin * ef, "num"], ["Ocupación del equipo con personas enteras", per / perE * 100, "pct"]];
if (v.ch > 0) r.push(["Coste de preparación por pedido", perE * v.h * v.ch / v.ped, "eur"], ["Coste por línea", perE * v.h * v.ch / L, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un almacén, una <em>línea</em> es cada referencia distinta de un pedido: un pedido con 3 productos distintos tiene 3 líneas, aunque lleve varias unidades de cada uno. La productividad se mide en líneas por hora:</p>
<code class="formula">líneas al día = pedidos × líneas por pedido<br>horas necesarias = líneas ÷ líneas por hora ÷ % de tiempo productivo<br>personas = horas necesarias ÷ horas de la jornada (redondeando hacia arriba)</code>
<h2>Ejemplo</h2>
<p>400 pedidos con 3,5 líneas de media son 1.400 líneas. A 80 líneas por hora hacen falta 17,5 horas de picking; con un 85 % de tiempo productivo, unas 20,6 horas de trabajo. Con jornadas de 8 horas salen 2,57 personas, es decir, <strong>3 personas</strong>. A 18 € la hora, la preparación cuesta 3 × 8 × 18 ÷ 400 = <strong>1,08 € por pedido</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>La productividad depende mucho de cómo esté organizado el almacén: las distancias, si se prepara por pedido o por oleadas y si hay ayudas como lectores o carros. Mide la tuya con unos días de datos reales. La ocupación con personas enteras indica cuánta capacidad sobra: si está muy por debajo del 100 %, ese tiempo puede dedicarse a reponer, ubicar o recibir mercancía. Si tienes picos, haz el cálculo con los pedidos del día más fuerte.</p>
""",
        "faq": [
            ("¿Cuántas líneas por hora es normal?", "Varía mucho: desde unas pocas decenas en almacenes con grandes distancias o productos voluminosos hasta varios cientos con sistemas automáticos. Lo mejor es medir la tuya."),
            ("¿Qué es el tiempo productivo?", "La parte de la jornada que se dedica de verdad a preparar pedidos. Las pausas, los desplazamientos sin carga, las esperas y otras tareas lo reducen."),
            ("¿Por qué cuento líneas y no unidades?", "Porque la mayor parte del tiempo se va en llegar a cada ubicación. Coger 1 o 5 unidades del mismo hueco cuesta casi lo mismo."),
        ],
        "relacionadas": ["capacidad-equipo-horas", "productividad-por-hora", "cajas-palet-contenedor", "coste-hora-real-empleado"],
    },
    {
        "slug": "coste-inventario-obsoleto",
        "titulo": "Calculadora de la pérdida por stock obsoleto",
        "titulo_seo": "Stock obsoleto: pérdida, valor neto realizable y provisión necesaria",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto pierdes con el stock obsoleto o de lenta rotación, su valor neto realizable y si te sale mejor liquidarlo ahora o seguir guardándolo.",
        "palabras": ["stock obsoleto", "inventario obsoleto calculo", "provision stock obsoleto", "deterioro existencias", "valor neto realizable inventario", "liquidar stock"],
        "intro": "Pon cuánto te costó el stock que no se vende, por cuánto podrías venderlo ahora (como saldo, a un liquidador o a otro canal) y los gastos de hacerlo. Si tienes la opción de esperar, añade cuánto te cuesta guardarlo y por cuánto esperas venderlo más adelante.",
        "campos": [
            {"id": "c", "etiqueta": "Coste del stock obsoleto", "valor": 20000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pv", "etiqueta": "Lo que pagarían por él ahora, sobre su coste", "valor": 30, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "g", "etiqueta": "Gastos de venderlo o retirarlo", "valor": 1000, "paso": "any", "min": 0, "unidad": "€", "ayuda": "Transporte, comisiones, reetiquetado o destrucción."},
            {"id": "ca", "etiqueta": "Coste anual de tenerlo almacenado", "valor": 20, "paso": "any", "min": 0, "unidad": "%", "ayuda": "Espacio, seguros, manipulación y deterioro, sobre su coste. Suele estar entre el 15 % y el 30 %."},
            {"id": "m", "etiqueta": "Meses que esperarías para venderlo mejor", "valor": 12, "paso": "any", "min": 0, "unidad": "meses"},
            {"id": "pf", "etiqueta": "Lo que pagarían por él entonces, sobre su coste", "valor": 40, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.c > 0)) return "Pon el coste del stock obsoleto.";
var c = +v.c, g = +v.g || 0, vnr = c * (+v.pv || 0) / 100 - g, perd = c - vnr;
var guard = c * (+v.ca || 0) / 100 * (+v.m || 0) / 12, vnrF = c * (+v.pf || 0) / 100 - g - guard;
var r = [["Pérdida si lo liquidas ahora", perd, "eur"], ["Valor neto realizable (lo que recuperas)", vnr, "eur"], ["Pérdida sobre el coste", perd / c * 100, "pct"], ["Deterioro que registrar en contabilidad", Math.min(c, Math.max(0, perd)), "eur"]];
if (v.m > 0) {
  r.push(["Coste de guardarlo " + (+v.m).toLocaleString("es-ES") + " meses más", guard, "eur"], ["Lo que recuperarías esperando, ya descontado el almacenaje", vnrF, "eur"]);
  r.push(["Qué conviene", vnrF > vnr ? "Esperar: recuperas " + (vnrF - vnr).toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " € más" : "Liquidarlo ahora: esperar te costaría " + (vnr - vnrF).toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " € más", "texto"]);
}
if (vnr < 0) r.push(["Aviso", "Los gastos superan lo que te pagarían: deshacerte del stock te cuesta dinero además de su valor.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El stock obsoleto vale lo que puedes sacar por él, no lo que te costó. Ese importe, descontados los gastos de venderlo, es el <em>valor neto realizable</em>:</p>
<code class="formula">valor neto realizable = coste × % que te pagarían − gastos de venta<br>pérdida = coste − valor neto realizable</code>
<p>Si piensas esperar a una temporada mejor, a lo que recuperarías más adelante hay que restarle lo que cuesta tenerlo guardado: coste × % de almacenaje anual × meses ÷ 12.</p>
<h2>Ejemplo</h2>
<p>Tienes 20.000 € de stock que hoy un liquidador te paga al 30 %, con 1.000 € de gastos: recuperas 5.000 € y pierdes <strong>15.000 €</strong> (el 75 %). Si esperas 12 meses podrías venderlo al 40 %, pero guardarlo cuesta 20.000 × 20 % = 4.000 €: recuperarías 8.000 − 1.000 − 4.000 = 3.000 €, así que <strong>conviene liquidarlo ahora</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo que pagaste por el stock ya está gastado: la decisión solo depende de lo que puedes recuperar a partir de hoy. En contabilidad, cuando el valor neto realizable de las existencias es menor que su coste, se registra un deterioro por la diferencia; consulta con tu asesor cómo aplicarlo en tu caso. Para que no se repita, revisa las referencias que llevan meses sin venderse y ajusta las compras.</p>
""",
        "faq": [
            ("¿Cuándo se considera obsoleto un stock?", "Cuando ya no se puede vender a su precio normal: productos de temporadas pasadas, modelos sustituidos, caducados o sin movimiento durante muchos meses. Cada empresa fija su criterio, por ejemplo más de 12 meses sin ventas."),
            ("¿Qué puedo hacer con el stock obsoleto?", "Venderlo con descuento o en lotes, a outlets o liquidadores, devolverlo al proveedor si lo acepta, usarlo como regalo promocional, donarlo o, como último recurso, reciclarlo o destruirlo."),
            ("¿Por qué no me conviene esperar si luego se vende más caro?", "Porque guardarlo también cuesta dinero y los productos suelen seguir perdiendo valor. Si el almacenaje se come la mejora del precio, sale mejor liquidar."),
        ],
        "relacionadas": ["coste-almacenamiento-inventario", "rotacion-inventario", "valoracion-inventario-fifo-pmp", "coste-financiar-stock"],
    },
    {
        "slug": "coste-transporte-por-palet",
        "titulo": "Calculadora del coste de transporte por palet, por kilo y por unidad",
        "titulo_seo": "Coste del transporte por palet, por kilo y por unidad de producto",
        "categoria": "compras-y-negocio",
        "descripcion": "Reparte el precio de un envío o un camión entre sus palets, kilos y unidades, y calcula cuánto pesa el transporte sobre el valor de la mercancía.",
        "palabras": ["coste transporte por palet", "precio por palet", "coste transporte por unidad", "coste por kilo transportado", "repercutir transporte en el precio", "coste logistico por unidad"],
        "intro": "Pon lo que pagas por el envío y cuántos palets van, con su peso y sus unidades. Si sabes el valor de cada unidad, te decimos qué porcentaje se lleva el transporte.",
        "campos": [
            {"id": "ct", "etiqueta": "Precio del envío o del camión", "valor": 900, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "rc", "etiqueta": "Recargos (combustible, peajes…)", "valor": 0, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "np", "etiqueta": "Palets que van en el envío", "valor": 26, "paso": "any", "min": 0},
            {"id": "kg", "etiqueta": "Peso de cada palet", "valor": 500, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "up", "etiqueta": "Unidades de producto por palet", "valor": 240, "paso": "any", "min": 0},
            {"id": "vu", "etiqueta": "Valor de cada unidad (opcional)", "valor": 5, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.ct > 0) || !(v.np > 0)) return "Pon el precio del envío y los palets que lleva.";
var T = v.ct * (1 + (+v.rc || 0) / 100), pp = T / v.np;
var r = [["Coste por palet", pp, "eur"], ["Coste total con recargos", T, "eur"]];
if (v.kg > 0) r.push(["Coste por kilo", pp / v.kg, "eur"], ["Coste por tonelada", pp / v.kg * 1000, "eur"], ["Peso total del envío", v.np * v.kg, "num"]);
if (v.up > 0) { r.push(["Coste por unidad de producto", pp / v.up, "eur"], ["Unidades en el envío", v.np * v.up, "num"]); if (v.vu > 0) r.push(["Peso del transporte sobre el valor de la mercancía", pp / v.up / v.vu * 100, "pct"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El precio total del envío, con sus recargos, se reparte entre lo que transporta:</p>
<code class="formula">coste por palet = precio con recargos ÷ número de palets<br>coste por kilo = coste por palet ÷ kilos por palet<br>coste por unidad = coste por palet ÷ unidades por palet</code>
<h2>Ejemplo</h2>
<p>Un camión completo cuesta 900 € y lleva 26 palets de 500 kg con 240 unidades cada uno. Cada palet sale a 900 ÷ 26 ≈ <strong>34,62 €</strong>, el kilo a unos 0,07 € y cada unidad a 34,62 ÷ 240 ≈ <strong>0,14 €</strong>. Si una unidad vale 5 €, el transporte supone un 2,9 % de su valor.</p>
<h2>Cómo interpretarlo</h2>
<p>El coste por unidad es lo que tienes que sumar al precio de compra para conocer el coste real del producto puesto en tu almacén, y para fijar bien el precio de venta. Un camión medio lleno reparte el mismo precio entre menos palets: llenarlo, agrupar pedidos o mejorar cómo se apila cada palet baja el coste por unidad. Si la agencia cobra por peso o por volumen, compara las dos formas de cálculo con sus tarifas.</p>
""",
        "faq": [
            ("¿Cuántos palets caben en un camión?", "En un tráiler estándar de 13,6 m caben unos 33 europalets (120 × 80 cm) en una sola altura, o unos 26 palets americanos (120 × 100 cm). Depende de la carga y del peso permitido."),
            ("¿Cómo repercuto el transporte si los productos pesan distinto?", "Reparte por kilos o por volumen en lugar de por unidades: a cada producto le toca la parte proporcional de lo que ocupa o pesa."),
            ("¿Qué porcentaje de transporte es normal?", "Depende del sector: en productos pesados y baratos puede superar el 10 % del valor, y en productos pequeños y caros, menos del 1 %."),
        ],
        "relacionadas": ["cajas-palet-contenedor", "productividad-picking-almacen", "coste-almacenamiento-inventario", "margen-beneficio"],
    },
    {
        "slug": "clasificacion-abc-inventario",
        "titulo": "Calculadora de la clasificación ABC del inventario",
        "titulo_seo": "Análisis ABC del inventario con la regla del 80/20 (Pareto)",
        "categoria": "compras-y-negocio",
        "descripcion": "Clasifica tus referencias en A, B y C según su valor anual con la regla de Pareto y dice qué parte del valor y de las referencias es de cada clase.",
        "palabras": ["clasificacion abc inventario", "analisis abc", "metodo abc inventarios", "pareto inventario 80 20", "clasificacion abc excel", "abc de existencias"],
        "intro": "Escribe el valor anual de cada referencia (unidades vendidas o consumidas al año por su coste), separados por espacios o saltos de línea y sin puntos de miles. Te decimos cuáles son A, B y C.",
        "campos": [
            {"id": "datos", "etiqueta": "Valor anual de cada referencia (€)", "tipo": "texto", "valor": "50000 30000 8000 5000 3000 1500 1000 700 500 300", "ejemplo": "Por ejemplo: 12000 800 4500 300 25000"},
            {"id": "ta", "etiqueta": "Límite de la clase A (valor acumulado)", "valor": 80, "paso": "any", "min": 1, "max": 99, "unidad": "%"},
            {"id": "tb", "etiqueta": "Límite de la clase B (valor acumulado)", "valor": 95, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var trozos = String(v.datos || "").trim().split(/[\s;]+/), xs = [];
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i].replace(/,$/, "").replace(/€/g, "");
  if (t === "") continue;
  var n = Number(t.replace(",", "."));
  if (!isFinite(n) || n < 0) return "No entiendo «" + trozos[i] + "». Escribe solo números positivos separados por espacios, sin puntos de miles.";
  xs.push(n);
}
if (xs.length < 3) return "Escribe al menos 3 referencias.";
var ta = +v.ta || 80, tb = +v.tb || 95;
if (tb <= ta) return "El límite de la clase B tiene que ser mayor que el de la A.";
var tot = 0; for (var k = 0; k < xs.length; k++) tot += xs[k];
if (!(tot > 0)) return "La suma de los valores tiene que ser mayor que 0.";
var idx = xs.map(function (x, j) { return j; }).sort(function (p, q) { return xs[q] - xs[p]; });
var acum = 0, cl = { A: [], B: [], C: [] }, val = { A: 0, B: 0, C: 0 };
for (var m = 0; m < idx.length; m++) {
  var j = idx[m], antes = acum / tot * 100; acum += xs[j];
  var c = (m === 0 || antes < ta - 1e-9) ? "A" : (antes < tb - 1e-9 ? "B" : "C");
  cl[c].push(j + 1); val[c] += xs[j];
}
var N = xs.length, lista = function (a) { return a.length ? a.slice().sort(function (p, q) { return p - q; }).join(", ") : "ninguna"; };
return [["Referencias A", cl.A.length + " (" + (cl.A.length / N * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " % de las referencias, " + (val.A / tot * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " % del valor)", "texto"], ["Referencias B", cl.B.length + " (" + (cl.B.length / N * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " % de las referencias, " + (val.B / tot * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " % del valor)", "texto"], ["Referencias C", cl.C.length + " (" + (cl.C.length / N * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " % de las referencias, " + (val.C / tot * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " % del valor)", "texto"], ["Posiciones de tu lista que son A", lista(cl.A), "texto"], ["Posiciones de tu lista que son B", lista(cl.B), "texto"], ["Posiciones de tu lista que son C", lista(cl.C), "texto"], ["Valor anual total", tot, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El análisis ABC aplica el principio de Pareto: unas pocas referencias concentran casi todo el valor del inventario. Se ordenan de mayor a menor valor anual y se va sumando el porcentaje acumulado:</p>
<code class="formula">valor anual = unidades al año × coste por unidad<br>clase A: hasta llegar al 80 % del valor acumulado<br>clase B: del 80 % al 95 %<br>clase C: el 5 % restante</code>
<p>La referencia que cruza un límite se queda en la clase de arriba. Puedes cambiar los límites: también es habitual usar 70 % y 90 %.</p>
<h2>Ejemplo</h2>
<p>Con 10 referencias que suman 100.000 € al año, las dos primeras (50.000 € y 30.000 €) ya hacen el 80 %: son <strong>clase A</strong>, el 20 % de las referencias con el 80 % del valor. Las tres siguientes (8.000, 5.000 y 3.000 €) llevan el acumulado al 96 %: son <strong>clase B</strong>. Las cinco últimas, que suman solo el 4 %, son <strong>clase C</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Las referencias A merecen el máximo cuidado: recuentos frecuentes, previsiones afinadas, poco stock de seguridad y buena negociación con el proveedor. Las C se pueden gestionar de forma sencilla, con pedidos más grandes y menos frecuentes. Las posiciones se refieren al orden en el que has escrito los valores, para que puedas localizar cada referencia en tu lista.</p>
""",
        "faq": [
            ("¿Qué valor uso para cada referencia?", "Lo normal es el consumo o las ventas anuales en unidades multiplicados por el coste unitario. También puedes clasificar por margen o por número de pedidos, según lo que quieras controlar."),
            ("¿Cada cuánto conviene repetir el análisis ABC?", "Al menos una vez al año, o cada trimestre si tus ventas cambian mucho por temporada."),
            ("¿Siempre sale el 80/20 exacto?", "No. Es una tendencia: en muchos negocios un 15-25 % de las referencias suma el 75-85 % del valor, pero depende de cada catálogo."),
        ],
        "relacionadas": ["rotacion-inventario", "punto-pedido-stock-seguridad", "lote-economico-pedido-eoq", "coste-almacenamiento-inventario"],
    },
    {
        "slug": "dias-cobertura-stock",
        "titulo": "Calculadora de los días de cobertura del stock",
        "titulo_seo": "Días de cobertura del stock: para cuántos días tienes y cuándo pedir",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula para cuántos días te llega el stock según tus ventas, qué día se acabaría y cuándo tienes que hacer el próximo pedido.",
        "palabras": ["dias de cobertura stock", "cobertura de inventario", "dias de stock", "cuanto me dura el stock", "cobertura de existencias formula", "cuando hacer pedido"],
        "intro": "Pon el stock que tienes, lo que vendes en un periodo y, si quieres, lo que tienes pedido, el plazo de entrega de tu proveedor y el stock de seguridad que quieres mantener.",
        "campos": [
            {"id": "s", "etiqueta": "Stock disponible ahora", "valor": 1200, "paso": "any", "min": 0, "unidad": "uds"},
            {"id": "pc", "etiqueta": "Unidades pedidas que están en camino", "valor": 0, "paso": "any", "min": 0, "unidad": "uds"},
            {"id": "vt", "etiqueta": "Ventas en el periodo", "valor": 900, "paso": "any", "min": 0, "unidad": "uds"},
            {"id": "per", "etiqueta": "Periodo de esas ventas", "tipo": "opciones", "valor": "30", "opciones": [("1", "Un día"), ("7", "Una semana"), ("30", "Un mes (30 días)"), ("365", "Un año")]},
            {"id": "lt", "etiqueta": "Plazo de entrega del proveedor", "valor": 15, "paso": "any", "min": 0, "unidad": "días"},
            {"id": "ss", "etiqueta": "Stock de seguridad que quieres tener", "valor": 150, "paso": "any", "min": 0, "unidad": "uds"},
            {"id": "f", "etiqueta": "Fecha de hoy", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
if (!(v.vt > 0)) return "Pon cuántas unidades vendes en el periodo.";
var d = v.vt / (+v.per || 30), s = +v.s || 0, pc = +v.pc || 0, lt = +v.lt || 0, ss = +v.ss || 0;
var cob = s / d, cobT = (s + pc) / d, pp = d * lt + ss, hasta = (s + pc - pp) / d;
var f0 = new Date(String(v.f || "") + "T12:00:00"); if (isNaN(f0)) f0 = new Date();
var fd = function (n) { var x = new Date(f0.getTime() + Math.floor(n) * 864e5); return x.toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" }); };
var r = [["Días de cobertura con el stock actual", cob, "dias"], ["Fecha en que se agotaría", fd(cob), "texto"], ["Ventas medias al día", d, "num"], ["Punto de pedido (stock al que hay que pedir)", pp, "num"]];
if (pc > 0) r.splice(1, 0, ["Días de cobertura contando lo que está en camino", cobT, "dias"]);
if (hasta <= 0) r.push(["Cuándo pedir", "Ya: estás por debajo del punto de pedido", "texto"]);
else r.push(["Días que quedan para tener que pedir", hasta, "dias"], ["Fecha del próximo pedido", fd(hasta), "texto"]);
if (cob < lt) r.push(["Aviso", "El stock se acaba antes de que llegue un pedido nuevo: si no tienes nada en camino, te quedarás sin existencias.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los días de cobertura dicen cuánto tiempo puedes seguir vendiendo con el stock que tienes si las ventas siguen al ritmo de siempre:</p>
<code class="formula">ventas diarias = ventas del periodo ÷ días del periodo<br>días de cobertura = stock ÷ ventas diarias<br>punto de pedido = ventas diarias × plazo de entrega + stock de seguridad</code>
<p>Lo que ya está pedido y en camino se suma al stock para saber cuándo tendrás que hacer el siguiente pedido.</p>
<h2>Ejemplo</h2>
<p>Tienes 1.200 unidades y vendes 900 al mes, 30 al día: te llega para <strong>40 días</strong>. Si el proveedor tarda 15 días y quieres 150 unidades de seguridad, tienes que pedir cuando te queden 30 × 15 + 150 = 600 unidades, es decir, dentro de (1.200 − 600) ÷ 30 = <strong>20 días</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Una cobertura muy alta significa dinero parado en el almacén; una muy baja, riesgo de rotura de stock. Lo ideal depende de tu plazo de reposición y de cada cuánto pides. Si tus ventas cambian por temporada, usa las del mismo periodo del año pasado o las previstas, no la media anual.</p>
""",
        "faq": [
            ("¿Qué diferencia hay con la rotación de inventario?", "Son dos caras de lo mismo: la rotación dice cuántas veces vendes el stock al año y la cobertura, cuántos días te dura. 365 ÷ rotación da los días de cobertura medios."),
            ("¿Cuenta los días que cierro?", "El cálculo usa días naturales. Si solo vendes de lunes a viernes, pon las ventas de una semana y tendrás una media por día natural, que ya tiene en cuenta los días cerrados."),
            ("¿Cuántos días de cobertura son razonables?", "Depende del producto y del proveedor: lo justo para cubrir el plazo de entrega, el tiempo entre pedidos y un margen de seguridad."),
        ],
        "relacionadas": ["punto-pedido-stock-seguridad", "rotacion-inventario", "coste-rotura-stock", "clasificacion-abc-inventario"],
    },
    {
        "slug": "nivel-servicio-pedidos-otif",
        "titulo": "Calculadora del OTIF y el fill rate",
        "titulo_seo": "OTIF y fill rate: pedidos entregados a tiempo y completos",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el OTIF (pedidos entregados a tiempo y completos), la puntualidad, los pedidos completos y el fill rate por líneas y por unidades.",
        "palabras": ["otif", "otif formula", "on time in full", "fill rate", "nivel de servicio pedidos", "indicador entregas a tiempo"],
        "intro": "Pon los pedidos de un periodo y cuántos llegaron a tiempo, cuántos completos y cuántos cumplieron las dos cosas. Si los tienes, añade las líneas y las unidades pedidas y servidas.",
        "campos": [
            {"id": "n", "etiqueta": "Pedidos entregados en el periodo", "valor": 500, "paso": "any", "min": 0},
            {"id": "ot", "etiqueta": "Pedidos entregados a tiempo", "valor": 460, "paso": "any", "min": 0},
            {"id": "inf", "etiqueta": "Pedidos entregados completos", "valor": 470, "paso": "any", "min": 0},
            {"id": "otif", "etiqueta": "Pedidos a tiempo y completos a la vez", "valor": 440, "paso": "any", "min": 0},
            {"id": "lp", "etiqueta": "Líneas pedidas (opcional)", "valor": 2000, "paso": "any", "min": 0},
            {"id": "ls", "etiqueta": "Líneas servidas completas (opcional)", "valor": 1950, "paso": "any", "min": 0},
            {"id": "up", "etiqueta": "Unidades pedidas (opcional)", "valor": 10000, "paso": "any", "min": 0},
            {"id": "us", "etiqueta": "Unidades servidas (opcional)", "valor": 9800, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var n = +v.n, ot = +v.ot || 0, inf = +v.inf || 0, oi = +v.otif || 0;
if (!(n > 0)) return "Pon cuántos pedidos se entregaron en el periodo.";
if (ot > n || inf > n) return "Los pedidos a tiempo y los completos no pueden ser más que el total.";
if (oi > Math.min(ot, inf)) return "Los pedidos a tiempo y completos no pueden ser más que los a tiempo ni que los completos.";
if (oi < ot + inf - n - 1e-9) return "Faltan pedidos a tiempo y completos: con esas cifras tendrían que ser al menos " + (ot + inf - n) + ".";
var r = [["OTIF (a tiempo y completos)", oi / n * 100, "pct"], ["Puntualidad (a tiempo)", ot / n * 100, "pct"], ["Pedidos completos (in full)", inf / n * 100, "pct"], ["Pedidos con algún fallo", n - oi, "int"]];
if (v.lp > 0) { if (v.ls > v.lp) return "Las líneas servidas no pueden ser más que las pedidas."; r.push(["Fill rate por líneas", v.ls / v.lp * 100, "pct"]); }
if (v.up > 0) { if (v.us > v.up) return "Las unidades servidas no pueden ser más que las pedidas."; r.push(["Fill rate por unidades", v.us / v.up * 100, "pct"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El OTIF (<em>on time in full</em>) mide el porcentaje de pedidos que llegan al cliente en la fecha acordada y con todo lo que pidió. Un pedido que llega a tiempo pero incompleto, o completo pero tarde, no cuenta:</p>
<code class="formula">OTIF = pedidos a tiempo y completos ÷ pedidos entregados × 100<br>fill rate = líneas (o unidades) servidas ÷ líneas (o unidades) pedidas × 100</code>
<p>El fill rate es más suave: mide qué parte de lo pedido se sirvió, aunque el pedido no llegara completo.</p>
<h2>Ejemplo</h2>
<p>De 500 pedidos, 460 llegaron a tiempo (92 %) y 470 completos (94 %), pero solo 440 cumplieron las dos cosas: el OTIF es 440 ÷ 500 = <strong>88 %</strong>. Se sirvieron 1.950 de 2.000 líneas, un fill rate del <strong>97,5 %</strong>, y 9.800 de 10.000 unidades, un 98 %.</p>
<h2>Cómo interpretarlo</h2>
<p>El OTIF siempre es menor o igual que la puntualidad y que el porcentaje de pedidos completos, porque exige las dos. Muchas empresas y grandes clientes piden un OTIF del 95 % o más a sus proveedores. Para mejorarlo, mira cuál de los dos falla más: si es la puntualidad, revisa los plazos de preparación y transporte; si son los pedidos incompletos, el stock y las previsiones.</p>
""",
        "faq": [
            ("¿Qué cuenta como «a tiempo»?", "Lo que hayas acordado con el cliente: el día exacto, una ventana de horas o un margen de un día. Usa siempre el mismo criterio para poder comparar."),
            ("¿Por qué el OTIF sale más bajo que los otros indicadores?", "Porque un pedido solo cuenta si cumple las dos condiciones a la vez. Los fallos de puntualidad y de cantidad se acumulan."),
            ("¿Qué diferencia hay entre fill rate por líneas y por unidades?", "Por líneas, una referencia servida a medias cuenta como fallo entera; por unidades, solo cuentan las unidades que faltaron. El de unidades suele salir más alto."),
        ],
        "relacionadas": ["coste-rotura-stock", "dias-cobertura-stock", "defectos-por-millon-dpmo", "productividad-picking-almacen"],
    },
    {
        "slug": "coste-total-compra-proveedor",
        "titulo": "Calculadora del coste total de compra para comparar proveedores",
        "titulo_seo": "Comparar proveedores por el coste total: precio, transporte, defectos y plazo de pago",
        "categoria": "compras-y-negocio",
        "descripcion": "Compara dos proveedores por el coste real de cada unidad buena: precio, descuento, transporte y otros gastos, piezas defectuosas y plazo de pago.",
        "palabras": ["comparar proveedores", "coste total de compra", "coste total de adquisicion", "tco proveedor", "comparativa ofertas proveedores", "precio real proveedor"],
        "intro": "El proveedor más barato no siempre es el que menos cuesta. Pon las condiciones de dos proveedores para un mismo pedido y te decimos cuánto te sale de verdad cada unidad que puedes usar o vender.",
        "campos": [
            {"id": "q", "etiqueta": "Unidades por pedido", "valor": 1000, "paso": "any", "min": 0},
            {"id": "tf", "etiqueta": "Coste anual de tu dinero (financiación)", "valor": 6, "paso": "any", "min": 0, "unidad": "%", "ayuda": "El interés de tu póliza de crédito o lo que te rinde el dinero. Sirve para valorar el plazo de pago."},
            {"id": "pa", "etiqueta": "Proveedor 1: precio por unidad", "valor": 10, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "da", "etiqueta": "Proveedor 1: descuento", "valor": 0, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "ga", "etiqueta": "Proveedor 1: transporte y otros gastos por pedido", "valor": 300, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ea", "etiqueta": "Proveedor 1: unidades defectuosas", "valor": 2, "paso": "any", "min": 0, "max": 99, "unidad": "%"},
            {"id": "ka", "etiqueta": "Proveedor 1: plazo de pago", "valor": 30, "paso": "any", "min": 0, "unidad": "días"},
            {"id": "pb", "etiqueta": "Proveedor 2: precio por unidad", "valor": 9.5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "db", "etiqueta": "Proveedor 2: descuento", "valor": 0, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "gb", "etiqueta": "Proveedor 2: transporte y otros gastos por pedido", "valor": 600, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "eb", "etiqueta": "Proveedor 2: unidades defectuosas", "valor": 4, "paso": "any", "min": 0, "max": 99, "unidad": "%"},
            {"id": "kb", "etiqueta": "Proveedor 2: plazo de pago", "valor": 0, "paso": "any", "min": 0, "unidad": "días"},
        ],
        "calculo": r"""
var q = +v.q, tf = (+v.tf || 0) / 100;
if (!(q > 0)) return "Pon las unidades por pedido.";
if (!(v.pa > 0) || !(v.pb > 0)) return "Pon el precio por unidad de los dos proveedores.";
var calc = function (p, d, g, e, k) {
  var pn = p * (1 - Math.min(100, d || 0) / 100), fin = pn * tf * (k || 0) / 365, cu = pn + (g || 0) / q - fin, e1 = Math.min(99, e || 0) / 100;
  return { pn: pn, fin: fin, cu: cu, cb: cu / (1 - e1), tot: cu * q };
};
var A = calc(+v.pa, +v.da, +v.ga, +v.ea, +v.ka), B = calc(+v.pb, +v.db, +v.gb, +v.eb, +v.kb);
var dif = Math.abs(A.cb - B.cb), mejor = A.cb < B.cb - 1e-9 ? "El proveedor 1" : (B.cb < A.cb - 1e-9 ? "El proveedor 2" : "Los dos cuestan lo mismo");
return [["Proveedor 1: coste real por unidad buena", A.cb, "eur"], ["Proveedor 2: coste real por unidad buena", B.cb, "eur"], ["Sale más barato", mejor === "Los dos cuestan lo mismo" ? mejor : mejor + ", por " + dif.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " € por unidad buena", "texto"], ["Diferencia por cada " + q.toLocaleString("es-ES") + " unidades buenas", dif * q, "eur"], ["Proveedor 1: coste total del pedido", A.tot, "eur"], ["Proveedor 2: coste total del pedido", B.tot, "eur"], ["Proveedor 1: ahorro financiero por el plazo de pago, por unidad", A.fin, "eur"], ["Proveedor 2: ahorro financiero por el plazo de pago, por unidad", B.fin, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada proveedor se suman el precio con descuento y los gastos del pedido repartidos por unidad, y se resta lo que ganas por pagar más tarde. Después se reparte entre las unidades que salen buenas:</p>
<code class="formula">precio neto = precio × (1 − descuento)<br>ahorro por plazo = precio neto × coste del dinero × días de plazo ÷ 365<br>coste por unidad = precio neto + gastos del pedido ÷ unidades − ahorro por plazo<br>coste por unidad buena = coste por unidad ÷ (1 − % defectuosas)</code>
<h2>Ejemplo</h2>
<p>El proveedor 1 vende a 10 € con 300 € de transporte por pedido de 1.000 unidades, un 2 % de defectos y pago a 30 días. Con un coste del dinero del 6 %, el plazo vale 10 × 6 % × 30 ÷ 365 ≈ 0,05 € por unidad: 10 + 0,30 − 0,05 = 10,25 €, que entre el 98 % de piezas buenas da <strong>10,46 €</strong>. El proveedor 2 cobra 9,50 €, pero con 600 € de transporte, un 4 % de defectos y pago al contado: 10,10 ÷ 0,96 = <strong>10,52 €</strong>. El más barato en precio acaba siendo el más caro.</p>
<h2>Cómo interpretarlo</h2>
<p>Se supone que las piezas defectuosas no se recuperan: si el proveedor te las cambia o abona, pon un porcentaje menor. Hay costes difíciles de medir que también cuentan, como los retrasos, la calidad del servicio o depender de un solo proveedor: úsalos para desempatar cuando la diferencia sea pequeña.</p>
""",
        "faq": [
            ("¿Qué gastos meto en «transporte y otros gastos»?", "Todo lo que pagas por pedido además del producto: portes, aduanas, seguros, inspecciones de calidad o el coste de gestionar el pedido."),
            ("¿Por qué el plazo de pago abarata la compra?", "Porque mientras no pagas puedes usar ese dinero o evitar pedirlo prestado. Si pagas 30 días más tarde, te ahorras los intereses de esos 30 días."),
            ("¿Qué coste del dinero pongo?", "El interés de tu financiación, como una póliza de crédito. Si no te endeudas, lo que te rendiría ese dinero en un depósito."),
        ],
        "relacionadas": ["coste-transporte-por-palet", "coste-confirming-proveedor", "descuento-pronto-pago", "lote-economico-pedido-eoq"],
    },
    {
        "slug": "precio-medio-ponderado-compras",
        "titulo": "Calculadora del precio medio ponderado de compra",
        "titulo_seo": "Precio medio ponderado de varias compras a distintos precios",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el precio medio de compra cuando compras un mismo producto en varias partidas a distintos precios, ponderado por las cantidades.",
        "palabras": ["precio medio ponderado", "precio medio de compra", "precio medio ponderado formula", "coste medio ponderado", "precio medio compras", "pmp compras"],
        "intro": "Escribe cada compra como cantidad × precio, separadas por punto y coma o en líneas distintas. Por ejemplo: 100 x 2,50; 250 x 2,30. Te damos el precio medio que has pagado de verdad.",
        "campos": [
            {"id": "datos", "etiqueta": "Compras (cantidad x precio)", "tipo": "texto", "valor": "100 x 2,50; 250 x 2,30; 50 x 2,80", "ejemplo": "Por ejemplo: 100 x 2,50; 250 x 2,30"},
        ],
        "calculo": r"""
var trozos = String(v.datos || "").split(/[;\n]+/), Q = 0, I = 0, ps = [], mn = Infinity, mx = -Infinity;
var num = function (t) { return Number(t.replace(",", ".")); };
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i].replace(/€/g, "").trim();
  if (t === "") continue;
  var m = t.match(/^(\d+(?:[.,]\d+)?)\s*(?:[x×*]|\s)\s*(\d+(?:[.,]\d+)?)$/i);
  if (!m) return "No entiendo «" + t + "». Escribe cada compra como cantidad x precio, por ejemplo 100 x 2,50.";
  var q = num(m[1]), p = num(m[2]);
  if (!(q > 0)) return "La cantidad de «" + t + "» tiene que ser mayor que 0.";
  Q += q; I += q * p; ps.push(p); mn = Math.min(mn, p); mx = Math.max(mx, p);
}
if (ps.length < 1) return "Escribe al menos una compra.";
var ms = 0; for (var k = 0; k < ps.length; k++) ms += ps[k];
return [["Precio medio ponderado", I / Q, "eur"], ["Cantidad total comprada", Q, "num"], ["Importe total pagado", I, "eur"], ["Media simple de los precios (sin ponderar)", ms / ps.length, "eur"], ["Precio más bajo", mn, "eur"], ["Precio más alto", mx, "eur"], ["Número de compras", ps.length, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El precio medio ponderado tiene en cuenta cuánto compraste a cada precio. Se divide todo lo que has pagado entre todas las unidades que has comprado:</p>
<code class="formula">precio medio ponderado = (q₁·p₁ + q₂·p₂ + … + qₙ·pₙ) ÷ (q₁ + q₂ + … + qₙ)</code>
<h2>Ejemplo</h2>
<p>Compras 100 unidades a 2,50 €, 250 a 2,30 € y 50 a 2,80 €. Has pagado 250 + 575 + 140 = 965 € por 400 unidades: el precio medio ponderado es 965 ÷ 400 = <strong>2,41 €</strong>. La media simple de los tres precios sería 2,53 €, pero no refleja que la mayor parte se compró a 2,30 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Este es el coste medio que debes usar para calcular el margen de tus ventas o el valor del stock con el método del precio medio. Si tus precios de compra suben, compáralo con el de la última compra: tu stock vale menos de lo que costaría reponerlo. Escribe los números sin puntos de miles; la coma sirve como decimal.</p>
""",
        "faq": [
            ("¿Por qué no sirve la media normal de los precios?", "Porque trata igual una compra de 10 unidades que una de 1.000. La ponderada da a cada precio el peso de las unidades que compraste a ese precio."),
            ("¿Incluyo el transporte en el precio?", "Sí, si quieres el coste real: suma a cada compra su parte de transporte y otros gastos antes de calcular la media."),
            ("¿Sirve también para acciones o criptomonedas?", "Sí, la fórmula es la misma: cantidad comprada y precio de cada compra. Ten en cuenta las comisiones si quieres el precio medio real."),
        ],
        "relacionadas": ["valoracion-inventario-fifo-pmp", "media-ponderada", "margen-beneficio", "coste-total-compra-proveedor"],
    },
    {
        "slug": "ocupacion-camion-peso-volumen",
        "titulo": "Calculadora de la ocupación de un camión o furgoneta por peso y volumen",
        "titulo_seo": "Porcentaje de carga de un camión o furgoneta por peso, por volumen y por palets",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula qué porcentaje de un camión o furgoneta ocupa tu carga por peso, por volumen y por palets, cuál de los tres te limita y cuánto margen queda.",
        "palabras": ["ocupacion camion", "porcentaje de carga camion", "capacidad de carga furgoneta", "carga util y volumen", "aprovechamiento camion", "cuanto cabe en un camion"],
        "intro": "Pon la carga útil y el volumen útil del vehículo (están en su ficha técnica) y el peso y el volumen de lo que vas a cargar. Si va paletizado, añade las plazas de palet.",
        "campos": [
            {"id": "cu", "etiqueta": "Carga útil máxima del vehículo", "valor": 24000, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "vu", "etiqueta": "Volumen útil de la caja", "valor": 90, "paso": "any", "min": 0, "unidad": "m³"},
            {"id": "pc", "etiqueta": "Peso de la mercancía", "valor": 15000, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "vc", "etiqueta": "Volumen de la mercancía", "valor": 70, "paso": "any", "min": 0, "unidad": "m³"},
            {"id": "pl", "etiqueta": "Plazas de palet del vehículo (opcional)", "valor": 33, "paso": 1, "min": 0},
            {"id": "pa", "etiqueta": "Palets que cargas (opcional)", "valor": 26, "paso": 1, "min": 0},
        ],
        "calculo": r"""
var cu = +v.cu, vu = +v.vu, pc = +v.pc || 0, vc = +v.vc || 0, pl = +v.pl || 0, pa = +v.pa || 0;
if (!(cu > 0) || !(vu > 0)) return "Pon la carga útil y el volumen útil del vehículo.";
if (!(pc > 0) && !(vc > 0)) return "Pon el peso o el volumen de la mercancía.";
var op = pc / cu * 100, ov = vc / vu * 100, r = [["Ocupación por peso", op, "pct"], ["Ocupación por volumen", ov, "pct"]];
var lim = [["el peso", op, "Te limita"], ["el volumen", ov, "Te limita"]], opl = 0;
if (pl > 0) { opl = pa / pl * 100; r.push(["Ocupación por plazas de palet", opl, "pct"]); lim.push(["las plazas de palet", opl, "Te limitan"]); }
lim.sort(function (x, y) { return y[1] - x[1]; });
var ex = lim.filter(function (x) { return x[1] > 100 + 1e-9; });
r.push(["Lo que te limita", ex.length ? "No cabe: se pasa por " + ex.map(function (x) { return x[0]; }).join(" y ") : lim[0][2] + " " + lim[0][0] + " (" + lim[0][1].toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " %)", "texto"]);
r.push([pc > cu ? "Peso que sobra (kg)" : "Peso que aún podrías cargar (kg)", Math.abs(cu - pc), "num"], [vc > vu ? "Volumen que sobra (m³)" : "Volumen que aún queda libre (m³)", Math.abs(vu - vc), "num"]);
if (pl > 0) r.push([pa > pl ? "Palets que no caben" : "Plazas de palet libres", Math.abs(pl - pa), "int"]);
if (pc > 0 && vc > 0) r.push(["Densidad de tu carga (kg/m³)", pc / vc, "num"], ["Densidad que llenaría el vehículo a la vez por peso y volumen (kg/m³)", cu / vu, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un vehículo se llena por lo primero que se agote: el peso, el volumen o el suelo (las plazas de palet). Cada ocupación es lo que cargas dividido entre lo que admite:</p>
<code class="formula">ocupación por peso = peso de la carga ÷ carga útil × 100<br>ocupación por volumen = volumen de la carga ÷ volumen útil × 100<br>ocupación por palets = palets cargados ÷ plazas de palet × 100</code>
<p>La más alta es la que limita. Comparar la densidad de la carga (kg por m³) con la del vehículo (carga útil ÷ volumen útil) dice de antemano qué se acabará antes: si tu carga es más densa, el peso; si es más ligera, el volumen.</p>
<h2>Ejemplo</h2>
<p>Un tráiler con 24.000 kg de carga útil, 90 m³ y 33 plazas de palet lleva 15.000 kg que ocupan 70 m³ en 26 palets. Va al <strong>62,5 %</strong> por peso, al <strong>77,8 %</strong> por volumen y al 78,8 % por palets: lo que limita son las plazas de palet. Su carga pesa unos 214 kg/m³, menos que los 267 kg/m³ que llenarían el tráiler a la vez por peso y por volumen, así que el espacio se acaba antes que el peso.</p>
<h2>Cómo interpretarlo</h2>
<p>La carga útil es lo que puedes llevar sin pasar la masa máxima autorizada (MMA menos la tara del vehículo), y la tienes en su ficha técnica o en el permiso de circulación. Si pasas del 100 % en peso, la carga no es legal aunque quepa. Si te sobra peso y te falta espacio, apilar mejor los palets o elegir un vehículo de más volumen te ahorra viajes.</p>
""",
        "faq": [
            ("¿Dónde veo la carga útil de mi furgoneta?", "En la ficha técnica: es la masa máxima autorizada menos la tara (el peso en vacío). Recuerda que el conductor y el combustible también cuentan."),
            ("¿Qué volumen tiene un tráiler normal?", "Una caja de 13,6 m de largo, unos 2,45 m de ancho y 2,7 m de alto ronda los 90 m³ y lleva 33 europalets en el suelo. Mira siempre las medidas de tu vehículo."),
            ("¿Qué pasa si voy al 100 % por volumen y al 50 % por peso?", "Que el vehículo está lleno aunque podría pesar más. Con cargas ligeras, lo que se paga es el espacio, y muchas agencias cobran por peso volumétrico."),
        ],
        "relacionadas": ["cajas-palet-contenedor", "coste-transporte-por-palet", "peso-volumetrico", "utilizacion-capacidad-produccion"],
    },
    {
        "slug": "huecos-palet-almacen",
        "titulo": "Calculadora de huecos de palet en las estanterías de un almacén",
        "titulo_seo": "Cuántos huecos de palet caben en las estanterías de un almacén (rack convencional)",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuántos huecos de palet caben en un almacén con estanterías convencionales según el largo de las filas, el ancho de los vanos y las alturas.",
        "palabras": ["huecos de palet almacen", "capacidad almacen palets", "cuantos palets caben en un almacen", "estanteria paletizacion convencional", "vanos estanteria palets", "posiciones de palet"],
        "intro": "Pon el largo de cada fila de estanterías, cuántas filas (caras) hay, el ancho de los vanos y cuántos palets van en cada uno. Las alturas las puedes poner directamente o calcularlas con la altura libre de la nave.",
        "campos": [
            {"id": "L", "etiqueta": "Largo disponible de cada fila de estanterías", "valor": 30, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "nf", "etiqueta": "Número de filas de estanterías (caras)", "valor": 4, "paso": 1, "min": 0},
            {"id": "va", "etiqueta": "Ancho libre de cada vano (entre puntales)", "valor": 2.7, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pu", "etiqueta": "Ancho de cada puntal", "valor": 0.1, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pv", "etiqueta": "Palets en cada vano y nivel", "valor": 3, "paso": 1, "min": 0},
            {"id": "modo", "etiqueta": "Niveles de altura", "tipo": "opciones", "valor": "n", "opciones": [("n", "Sé cuántos niveles hay (contando el suelo)"), ("h", "Calcularlos con la altura libre de la nave")]},
            {"id": "ni", "etiqueta": "Niveles de altura, contando el suelo", "valor": 4, "paso": 1, "min": 0, "segun": {"modo": {"n": "Niveles de altura, contando el suelo", "h": "Altura libre útil de la nave, en metros"}}},
            {"id": "hp", "etiqueta": "Altura del palet cargado", "valor": 1.5, "paso": "any", "min": 0, "unidad": "m", "segun": {"modo": {"n": None, "h": "Altura del palet cargado"}}},
            {"id": "ho", "etiqueta": "Palets que tienes que guardar (opcional)", "valor": 400, "paso": 1, "min": 0},
        ],
        "calculo": r"""
var L = +v.L, nf = Math.floor(+v.nf || 0), va = +v.va, pu = +v.pu || 0, pv = Math.floor(+v.pv || 0), ho = +v.ho || 0, ni;
if (!(L > 0) || !(nf > 0) || !(va > 0) || !(pv > 0)) return "Pon el largo de las filas, el número de filas, el ancho del vano y los palets por vano.";
if (v.modo === "h") { var H = +v.ni, hp = +v.hp; if (!(H > 0) || !(hp > 0)) return "Pon la altura libre de la nave y la del palet cargado."; ni = Math.floor(H / (hp + 0.25)); }
else ni = Math.floor(+v.ni || 0);
if (!(ni > 0)) return v.modo === "h" ? "Con esa altura no cabe ni un nivel de palets." : "Pon al menos 1 nivel (el del suelo).";
var nv = Math.floor((L - pu) / (va + pu) + 1e-9);
if (!(nv > 0)) return "En ese largo no cabe ni un vano completo.";
var porFila = nv * pv * ni, tot = porFila * nf;
var r = [["Huecos de palet en total", tot, "int"], ["Huecos por fila", porFila, "int"], ["Vanos por fila", nv, "int"], ["Niveles de altura", ni, "int"], ["Largo que ocupa cada fila (m)", nv * (va + pu) + pu, "num"], ["Largo sobrante en cada fila (m)", L - (nv * (va + pu) + pu), "num"]];
if (ho > 0) r.push(["Ocupación con tus palets", ho / tot * 100, "pct"], [ho > tot ? "Huecos que te faltan" : "Huecos libres", Math.abs(tot - ho), "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una estantería convencional para palets, cada fila se divide en vanos separados por puntales (los perfiles verticales). Los vanos que caben en una fila son:</p>
<code class="formula">vanos por fila = parte entera de ((largo − ancho de puntal) ÷ (ancho del vano + ancho de puntal))</code>
<p>Los huecos de palet salen de multiplicar los vanos por los palets de cada vano, por los niveles de altura (contando el suelo) y por las filas. Si calculas los niveles con la altura libre de la nave, reservamos 25 cm por nivel para la viga y la holgura que necesita la carretilla:</p>
<code class="formula">niveles = parte entera de (altura libre ÷ (altura del palet + 0,25 m))</code>
<h2>Ejemplo</h2>
<p>Con 4 filas de 30 m, vanos de 2,7 m, puntales de 10 cm, 3 europalets por vano y 4 niveles: caben (30 − 0,1) ÷ 2,8 ≈ 10,7, es decir, <strong>10 vanos</strong> por fila, y 10 × 3 × 4 = 120 huecos por fila. En total, <strong>480 huecos de palet</strong>. Con 400 palets que guardar, el almacén estaría al 83,3 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación para planificar: el número exacto lo da el proyecto del fabricante, que tiene en cuenta el peso por nivel, los rociadores, los pasillos de seguridad y la normativa. Un vano de 2,7 m suele llevar 3 europalets por el lado de 80 cm, o 2 palets americanos. Para la anchura de los pasillos, la referencia es la carretilla que uses.</p>
""",
        "faq": [
            ("¿Qué es un vano de estantería?", "El hueco entre dos puntales, donde se apoyan las vigas. Su ancho libre decide cuántos palets caben por nivel."),
            ("¿Cuenta el suelo como nivel?", "Sí: los palets que van apoyados en el suelo, debajo de la primera viga, son el primer nivel."),
            ("¿Qué ocupación es razonable?", "Por encima del 85-90 % cuesta encontrar huecos y mover la mercancía. Muchas empresas planifican para trabajar alrededor del 80-85 %."),
        ],
        "relacionadas": ["cajas-palet-contenedor", "productividad-picking-almacen", "coste-almacenamiento-inventario", "ocupacion-camion-peso-volumen"],
    },
    {
        "slug": "prevision-demanda-suavizado-exponencial",
        "titulo": "Calculadora de previsión de ventas con suavizado exponencial",
        "titulo_seo": "Previsión de la demanda con suavizado exponencial simple (alfa), con error MAD y MAPE",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula la previsión de ventas o de demanda del próximo periodo con suavizado exponencial simple y mide su error con el MAD y el MAPE.",
        "palabras": ["suavizado exponencial", "prevision de la demanda", "prevision de ventas", "suavizado exponencial simple alfa", "pronostico de ventas", "error mad mape"],
        "intro": "Escribe las ventas de cada periodo (meses, semanas…), de la más antigua a la más reciente, y elige el factor de suavizado alfa, entre 0 y 1.",
        "campos": [
            {"id": "datos", "etiqueta": "Ventas de cada periodo, de la más antigua a la más reciente", "tipo": "texto", "valor": "120 130 125 140 150", "ejemplo": "Por ejemplo: 120 130 125 140 150"},
            {"id": "al", "etiqueta": "Factor de suavizado (alfa)", "valor": 0.3, "paso": "any", "min": 0, "max": 1},
        ],
        "calculo": r"""
var trozos = String(v.datos || "").trim().split(/[\s;]+/), x = [];
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i].replace(/,$/, "");
  if (t === "") continue;
  var n = Number(t.replace(",", "."));
  if (!isFinite(n)) return "No entiendo «" + t + "». Escribe solo números separados por espacios.";
  x.push(n);
}
if (x.length < 2) return "Escribe al menos 2 periodos de ventas.";
var a = +v.al;
if (!(a > 0) || a > 1) return "Alfa tiene que estar entre 0 y 1 (por ejemplo, 0,3).";
var F = [x[0]], sa = 0, sp = 0, np = 0;
for (var k = 1; k < x.length; k++) { F.push(a * x[k - 1] + (1 - a) * F[k - 1]); var e = x[k] - F[k]; sa += Math.abs(e); if (x[k] !== 0) { sp += Math.abs(e / x[k]); np++; } }
var sig = a * x[x.length - 1] + (1 - a) * F[F.length - 1], fm = function (q) { return (Math.round(q * 100) / 100).toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
var r = [["Previsión para el próximo periodo", sig, "num"], ["Error medio absoluto (MAD)", sa / (x.length - 1), "num"]];
if (np) r.push(["Error porcentual medio (MAPE)", sp / np * 100, "pct"]);
r.push(["Previsiones de cada periodo", F.map(fm).join(" · ") + " → " + fm(sig), "texto"], ["Media simple de las ventas", x.reduce(function (s, q) { return s + q; }, 0) / x.length, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El suavizado exponencial simple hace cada previsión mezclando la venta real del último periodo con la previsión que se había hecho para él. El factor alfa (α) decide cuánto peso tiene lo último que ha pasado:</p>
<code class="formula">previsión siguiente = α × venta real + (1 − α) × previsión anterior</code>
<p>La primera previsión es la primera venta. El error medio absoluto (MAD) es la media de las diferencias, en valor absoluto, entre lo vendido y lo previsto; el MAPE es esa misma media en porcentaje de lo vendido.</p>
<h2>Ejemplo</h2>
<p>Con ventas de 120, 130, 125, 140 y 150 y α = 0,3, las previsiones salen 120, 120, 123, 123,6 y 128,52. La del próximo periodo es 0,3 × 150 + 0,7 × 128,52 ≈ <strong>134,96</strong>. Los errores son 10, 2, 16,4 y 21,48, así que el MAD es 49,88 ÷ 4 ≈ <strong>12,47</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Un alfa alto (0,5 a 0,9) reacciona rápido a los cambios, pero también al ruido; uno bajo (0,1 a 0,3) da previsiones más estables. Prueba varios y quédate con el que dé menos MAD. Este método va bien con ventas sin tendencia ni estacionalidad marcadas: si las ventas crecen sin parar, como en el ejemplo, se queda siempre por detrás, y entonces conviene un método con tendencia, como el de Holt.</p>
""",
        "faq": [
            ("¿Qué alfa pongo?", "Si no sabes, empieza con 0,2 o 0,3 y compara el MAD con otros valores. El que menos error dé con tus datos es el mejor."),
            ("¿Cuántos datos necesito?", "Funciona desde dos, pero con menos de 8 o 10 periodos la primera previsión pesa mucho y el error es poco fiable."),
            ("¿Qué diferencia hay con la media móvil?", "La media móvil da el mismo peso a los últimos N periodos y olvida los demás; el suavizado exponencial tiene en cuenta todos, cada vez con menos peso cuanto más antiguos."),
        ],
        "relacionadas": ["media-movil", "crecimiento-ventas-interanual", "punto-pedido-stock-seguridad", "regresion-lineal"],
    },
    {
        "slug": "coste-gestion-pedido-compra",
        "titulo": "Calculadora del coste de tramitar un pedido de compra",
        "titulo_seo": "Cuánto cuesta gestionar cada pedido de compra: coste por pedido del departamento de compras",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto cuesta tramitar cada pedido de compra con el sueldo del equipo, el tiempo que dedica y los demás gastos, y su peso sobre el importe.",
        "palabras": ["coste de un pedido de compra", "coste de emision de pedido", "coste por pedido compras", "coste de gestion de pedidos", "coste de pedido eoq", "coste del proceso de compras"],
        "intro": "Pon cuántas personas tramitan pedidos, lo que cuesta cada una a la empresa al año y qué parte de su tiempo dedica a ello. Suma los demás gastos del proceso (programa, banco, papeles) y los pedidos que hacéis al año.",
        "campos": [
            {"id": "np", "etiqueta": "Personas que tramitan pedidos", "valor": 2, "paso": "any", "min": 0},
            {"id": "cp", "etiqueta": "Coste anual de cada persona para la empresa", "valor": 32000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pt", "etiqueta": "Parte de su tiempo dedicada a los pedidos", "valor": 60, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "og", "etiqueta": "Otros gastos anuales del proceso (programa, banco, envíos…)", "valor": 6000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pa", "etiqueta": "Pedidos de compra al año", "valor": 2400, "paso": "any", "min": 0},
            {"id": "im", "etiqueta": "Importe medio de cada pedido (opcional)", "valor": 500, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var np = +v.np || 0, cp = +v.cp || 0, pt = +v.pt || 0, og = +v.og || 0, pa = +v.pa, im = +v.im || 0;
if (!(pa > 0)) return "Pon cuántos pedidos de compra hacéis al año.";
if (pt > 100) return "La parte del tiempo no puede pasar del 100 %.";
var cpers = np * cp * pt / 100, tot = cpers + og, cu = tot / pa;
var r = [["Coste de tramitar cada pedido", cu, "eur"], ["Coste anual del proceso", tot, "eur"], ["De ello, en personal", cpers, "eur"], ["De ello, otros gastos", og, "eur"]];
if (np > 0 && pt > 0) r.push(["Pedidos al año por persona a tiempo completo", pa / (np * pt / 100), "num"]);
if (im > 0) r.push(["Coste de gestión sobre el importe del pedido", cu / im * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coste de tramitar un pedido de compra reúne todo lo que cuesta el proceso en un año (pedir presupuestos, emitir el pedido, seguirlo, recibirlo y revisar la factura) y lo reparte entre los pedidos:</p>
<code class="formula">coste anual = personas × coste por persona × % de tiempo + otros gastos<br>coste por pedido = coste anual ÷ pedidos al año</code>
<p>El coste por persona es el coste para la empresa: el sueldo bruto más la cotización a la Seguridad Social que paga la empresa.</p>
<h2>Ejemplo</h2>
<p>Dos personas que cuestan 32.000 € cada una dedican el 60 % de su tiempo a los pedidos: 2 × 32.000 × 0,6 = 38.400 €. Con 6.000 € de otros gastos, el proceso cuesta 44.400 € al año. Con 2.400 pedidos, cada uno sale a <strong>18,50 €</strong>. Si un pedido medio es de 500 €, la gestión supone un 3,7 % de su importe.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el coste por pedido es alto frente al importe, agrupa pedidos pequeños, usa pedidos abiertos o catálogos con proveedores habituales, o automatiza la tramitación. Este coste es el «coste de pedido» que se usa en la fórmula del lote económico (EOQ) para decidir cuánto pedir cada vez.</p>
""",
        "faq": [
            ("¿Qué incluyo en otros gastos?", "La parte del programa de compras o del ERP, las comisiones bancarias de los pagos, los envíos de documentos y cualquier gasto que solo exista por tramitar pedidos."),
            ("¿Cómo sé qué parte del tiempo dedican?", "Pregunta al equipo o mide una semana normal. Una estimación razonable basta: el resultado es para tomar decisiones, no para la contabilidad."),
            ("¿Cuánto suele costar un pedido?", "Varía mucho según la empresa y lo automatizado que esté el proceso. Lo útil es calcular el tuyo y ver cómo cambia al agrupar pedidos o automatizar."),
        ],
        "relacionadas": ["lote-economico-pedido-eoq", "cantidad-economica-pedido", "coste-total-compra-proveedor", "precio-servicio-coste-hora"],
    },
    {
        "slug": "ahorro-negociacion-compras",
        "titulo": "Calculadora del ahorro conseguido en compras",
        "titulo_seo": "Ahorro en compras: cuánto ahorras al negociar frente al precio anterior o al presupuesto",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el ahorro de una negociación de compras frente al precio anterior o al presupuesto: por unidad, en porcentaje, al año y frente a lo que costó negociar.",
        "palabras": ["ahorro en compras", "calcular ahorro negociacion", "porcentaje de ahorro compras", "saving compras", "ahorro frente al presupuesto", "kpi departamento de compras"],
        "intro": "Pon el precio de referencia (lo que pagabas antes o lo que decía el presupuesto), el precio que has conseguido y cuántas unidades compras al año. Si quieres, añade lo que costó negociar.",
        "campos": [
            {"id": "pr", "etiqueta": "Precio de referencia por unidad (anterior o presupuestado)", "valor": 12.5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pn", "etiqueta": "Precio conseguido por unidad", "valor": 11.8, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "q", "etiqueta": "Unidades que compras al año", "valor": 10000, "paso": "any", "min": 0},
            {"id": "an", "etiqueta": "Años que dura el acuerdo", "valor": 1, "paso": "any", "min": 0},
            {"id": "cn", "etiqueta": "Coste de negociar (horas, viajes, licitación; opcional)", "valor": 1500, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var pr = +v.pr, pn = +v.pn, q = +v.q, an = +v.an || 1, cn = +v.cn || 0;
if (!(pr > 0) || !(pn >= 0) || !(q > 0)) return "Pon el precio de referencia, el conseguido y las unidades al año.";
var du = pr - pn, aa = du * q, tot = aa * an;
var r = [[du >= 0 ? "Ahorro por unidad" : "Sobrecoste por unidad", Math.abs(du), "eur"], [du >= 0 ? "Porcentaje de ahorro" : "Porcentaje de subida", Math.abs(du) / pr * 100, "pct"], [du >= 0 ? "Ahorro al año" : "Sobrecoste al año", Math.abs(aa), "eur"]];
if (an !== 1) r.push([du >= 0 ? "Ahorro en todo el acuerdo" : "Sobrecoste en todo el acuerdo", Math.abs(tot), "eur"]);
r.push(["Gasto anual al precio de referencia", pr * q, "eur"], ["Gasto anual al precio conseguido", pn * q, "eur"]);
if (cn > 0 && du > 0) r.push(["Ahorro neto descontando lo que costó negociar", tot - cn, "eur"], ["Rentabilidad de la negociación (ROI)", (tot - cn) / cn * 100, "pct"], ["Unidades compradas para recuperar lo que costó negociar", cn / du, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ahorro en compras compara lo que pagas ahora con un precio de referencia: el que pagabas antes o el que tenías presupuestado. Se calcula por unidad y se multiplica por lo que compras:</p>
<code class="formula">ahorro por unidad = precio de referencia − precio conseguido<br>% de ahorro = ahorro por unidad ÷ precio de referencia × 100<br>ahorro anual = ahorro por unidad × unidades al año</code>
<p>Si la negociación tuvo un coste (horas del equipo, viajes, una licitación), la rentabilidad es (ahorro − coste) ÷ coste × 100.</p>
<h2>Ejemplo</h2>
<p>Pagabas 12,50 € por unidad y consigues 11,80 €, con 10.000 unidades al año. Ahorras 0,70 € por unidad, un <strong>5,6 %</strong>, y <strong>7.000 € al año</strong>. Si negociar costó 1.500 €, el ahorro neto es de 5.500 € y la rentabilidad, del 366,7 %: lo recuperas con las primeras 2.143 unidades.</p>
<h2>Cómo interpretarlo</h2>
<p>Elige bien la referencia: frente al precio anterior mides el ahorro real; frente a la primera oferta del proveedor, el ahorro suele parecer mayor de lo que es. Si el proveedor nuevo tiene peores plazos, más devoluciones o un transporte más caro, compara mejor el coste total de compra y no solo el precio.</p>
""",
        "faq": [
            ("¿Qué precio de referencia uso?", "El que pagabas por lo mismo antes de negociar. Si es un producto nuevo, el del presupuesto o la media de las ofertas recibidas."),
            ("¿Cuenta como ahorro evitar una subida?", "Muchas empresas lo cuentan aparte, como «coste evitado»: pon como referencia el precio con la subida que pedía el proveedor y lo verás."),
            ("¿Y si el precio conseguido es mayor?", "La calculadora te muestra el sobrecoste por unidad, el porcentaje de subida y lo que supone al año."),
        ],
        "relacionadas": ["coste-total-compra-proveedor", "precio-medio-ponderado-compras", "coste-gestion-pedido-compra", "variacion-porcentual"],
    },
    {
        "slug": "rappel-proveedor-tramos",
        "titulo": "Calculadora del rappel por volumen de compras por tramos",
        "titulo_seo": "Rappel de un proveedor por tramos de compras anuales: cuánto te devuelve y cuánto te falta",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula el rappel que te paga un proveedor por tus compras anuales con una escala por tramos, y cuánto te falta comprar para llegar al siguiente.",
        "palabras": ["rappel por volumen", "calcular rappel", "rappel por tramos", "rappel proveedor", "descuento por volumen anual", "rappel sobre compras"],
        "intro": "Escribe la escala de rappel del proveedor como «desde importe: porcentaje», separando los tramos con punto y coma, y lo que llevas comprado (o prevés comprar) en el año.",
        "campos": [
            {"id": "tr", "etiqueta": "Escala de rappel (desde importe: % de rappel)", "tipo": "texto", "valor": "0: 0; 50000: 1; 100000: 2; 200000: 3,5", "ejemplo": "Por ejemplo: 0: 0; 50000: 1; 100000: 2"},
            {"id": "c", "etiqueta": "Compras del año (sin IVA)", "valor": 120000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "modo", "etiqueta": "Cómo se aplica el porcentaje", "tipo": "opciones", "valor": "todo", "opciones": [("todo", "Sobre todas las compras, al % del tramo alcanzado"), ("esc", "Escalonado: cada tramo a su porcentaje")]},
        ],
        "calculo": r"""
var c = +v.c, partes = String(v.tr || "").split(";"), t = [];
if (!(c >= 0)) return "Pon las compras del año.";
for (var i = 0; i < partes.length; i++) {
  var p = partes[i].trim(); if (!p) continue;
  var m = p.split(":"); if (m.length !== 2) return "No entiendo «" + p + "». Escribe cada tramo como «desde importe: porcentaje».";
  var d = Number(m[0].trim().replace(/\./g, "").replace(",", ".")), x = Number(m[1].trim().replace("%", "").replace(",", "."));
  if (!isFinite(d) || !isFinite(x) || d < 0 || x < 0) return "No entiendo «" + p + "». Usa números: por ejemplo, 50000: 1,5.";
  t.push([d, x]);
}
if (!t.length) return "Escribe al menos un tramo.";
t.sort(function (a, b) { return a[0] - b[0]; });
if (t[0][0] > 0) t.unshift([0, 0]);
var rap = function (q) {
  var k = 0; for (var j = 0; j < t.length; j++) if (q >= t[j][0]) k = j;
  if (v.modo !== "esc") return [q * t[k][1] / 100, k];
  var s = 0; for (var j2 = 0; j2 <= k; j2++) { var hasta = j2 < k ? t[j2 + 1][0] : q; s += (hasta - t[j2][0]) * t[j2][1] / 100; }
  return [s, k];
};
var R = rap(c), k = R[1], r = [["Rappel que te corresponde", R[0], "eur"], ["Rappel sobre tus compras", c > 0 ? R[0] / c * 100 : 0, "pct"], ["Tramo alcanzado", "Desde " + t[k][0].toLocaleString("es-ES") + " €: " + t[k][1].toLocaleString("es-ES") + " %", "texto"], ["Coste neto de tus compras", c - R[0], "eur"]];
if (k + 1 < t.length) {
  var sig = t[k + 1][0], Rs = rap(sig)[0];
  r.push(["Te falta comprar para el siguiente tramo", sig - c, "eur"], ["Rappel si llegas al siguiente tramo", Rs, "eur"], ["Rappel extra por llegar", Rs - R[0], "eur"], ["Rappel extra por cada euro de más que compres", sig - c > 0 ? (Rs - R[0]) / (sig - c) * 100 : 0, "pct"]);
} else r.push(["Siguiente tramo", "Ya estás en el tramo más alto", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El rappel es un descuento que el proveedor paga al final del periodo (normalmente el año) según el volumen total que le has comprado. Hay dos formas habituales de aplicarlo:</p>
<code class="formula">sobre todo: rappel = compras × % del tramo alcanzado<br>escalonado: rappel = Σ (parte de las compras dentro de cada tramo × % de ese tramo)</code>
<p>Con la primera forma, al pasar de tramo el porcentaje nuevo se aplica a todo lo comprado, así que cerca del límite compensa comprar un poco más. Con la escalonada, cada parte se queda con su porcentaje.</p>
<h2>Ejemplo</h2>
<p>Con la escala 0 %, 1 % desde 50.000 €, 2 % desde 100.000 € y 3,5 % desde 200.000 €, y 120.000 € comprados, el rappel sobre todo es 120.000 × 2 % = <strong>2.400 €</strong>. En escalonado sería 50.000 × 1 % + 20.000 × 2 % = 900 €. Para llegar al 3,5 % te faltan 80.000 €, que subirían el rappel a 7.000 € (sobre todo).</p>
<h2>Cómo interpretarlo</h2>
<p>Antes de adelantar compras para llegar al siguiente tramo, compara el rappel extra con lo que cuesta tener ese stock de más (almacén, financiación, riesgo de que se quede obsoleto). Revisa en el contrato si el rappel se calcula sobre compras con o sin IVA, si descuenta las devoluciones y cuándo se paga. Usamos los importes que escribes, sin IVA.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre rappel y descuento?", "El descuento se aplica en cada factura; el rappel se calcula al final del periodo, con el total comprado, y se paga en un abono o una factura aparte."),
            ("¿Cómo escribo la escala?", "Cada tramo como «desde importe: porcentaje», separados por punto y coma. Por ejemplo: 0: 0; 50000: 1; 100000: 2."),
            ("¿Cómo se contabiliza el rappel?", "En el Plan General Contable es un menor importe de las compras (cuenta 609, rappels por compras). Si tienes dudas, consúltalo con tu asesoría."),
        ],
        "relacionadas": ["descuento-por-volumen", "coste-total-compra-proveedor", "ahorro-negociacion-compras", "descuento-pronto-pago"],
    },
{
        "slug": "precio-carta-vino-restaurante",
        "titulo": "Precio de un vino en la carta del restaurante",
        "titulo_seo": "Calculadora del precio de un vino en carta: multiplicador, margen y precio por copa",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula a qué precio poner un vino en la carta según lo que te cuesta la botella, el multiplicador o el margen que quieres y el IVA. También por copa.",
        "palabras": ["precio vino carta restaurante", "cuanto cobrar una botella de vino", "multiplicador vino restaurante", "margen vino hosteleria", "precio copa de vino bar", "escandallo vino"],
        "intro": "Pon lo que te cuesta la botella al proveedor (sin IVA) y elige si quieres multiplicarlo o fijar un margen sobre el precio de venta. Te da el precio en carta con IVA y el de la copa.",
        "campos": [
            {"id": "c", "etiqueta": "Coste de la botella (sin IVA)", "valor": 8, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "met", "etiqueta": "Cómo fijas el precio", "tipo": "opciones", "valor": "mult", "opciones": [("mult", "Multiplicando el coste"), ("margen", "Con un margen sobre el precio de venta")]},
            {"id": "k", "etiqueta": "Multiplicador", "valor": 3, "paso": "any", "min": 1, "ayuda": "Lo habitual va de ×2 en vinos caros a ×3 o ×4 en vinos baratos.",
             "segun": {"met": {"margen": None}}},
            {"id": "m", "etiqueta": "Margen sobre el precio sin IVA", "valor": 65, "paso": "any", "min": 0, "max": 99, "unidad": "%",
             "segun": {"met": {"mult": None}}},
            {"id": "iva", "etiqueta": "IVA", "valor": 10, "paso": "any", "min": 0, "unidad": "%", "ayuda": "En España, la hostelería aplica el 10 %."},
            {"id": "copa", "etiqueta": "Tamaño de la copa", "valor": 150, "paso": "any", "min": 1, "unidad": "ml"},
            {"id": "rc", "etiqueta": "Recargo por servir por copas", "valor": 20, "paso": "any", "min": 0, "unidad": "%", "ayuda": "Cubre el vino que se pierde en botellas abiertas que no se acaban."},
        ],
        "calculo": r"""
var c = +v.c, iva = +v.iva / 100, sin;
if (!(c > 0)) return "Pon lo que te cuesta la botella.";
if (v.met === "mult") { if (!(+v.k >= 1)) return "El multiplicador tiene que ser 1 o más."; sin = c * v.k; }
else { var m = +v.m / 100; if (!(m >= 0 && m < 1)) return "El margen va de 0 a 99 %."; sin = c / (1 - m); }
var pvp = sin * (1 + iva), copas = 750 / v.copa, pc = pvp / copas * (1 + v.rc / 100);
return [["Precio en carta con IVA", pvp, "eur"], ["Precio sin IVA", sin, "eur"], ["Margen bruto por botella", sin - c, "eur"],
        ["Margen sobre el precio sin IVA", 100 * (sin - c) / sin, "pct"], ["Coste sobre el precio (coste de bebida)", 100 * c / sin, "pct"],
        ["Copas por botella de 75 cl", copas, "num"], ["Precio por copa con IVA", pc, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Hay dos formas habituales de poner precio a un vino. Multiplicando su coste, o fijando qué parte del precio de venta (sin IVA) quieres que sea margen:</p>
<code class="formula">precio sin IVA = coste × multiplicador · o · precio sin IVA = coste ÷ (1 − margen)<br>precio en carta = precio sin IVA × (1 + IVA)<br>precio por copa = precio en carta ÷ copas por botella × (1 + recargo)</code>
<p>El IVA de los servicios de hostelería y restauración en España es el tipo reducido del 10 % (Agencia Tributaria, tipos impositivos del IVA 2026; artículo 91 de la Ley 37/1992).</p>
<h2>Ejemplo</h2>
<p>Una botella que cuesta 8 € con un multiplicador de ×3 se vende a 24 € sin IVA, <strong>26,40 €</strong> en carta. El margen bruto es de 16 € por botella (un 66,7 %), y el vino supone el 33,3 % del precio. Con copas de 150 ml salen 5 copas; con un 20 % de recargo, la copa va a 26,40 ÷ 5 × 1,2 = 6,34 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Muchos restaurantes usan multiplicadores más altos en los vinos baratos y más bajos en los caros: así el margen en euros de una botella cara sigue siendo grande sin que el precio asuste. Un coste de bebida del 25 al 40 % es lo habitual en hostelería. Redondea el resultado a un precio de carta cómodo.</p>
""",
        "faq": [
            ("¿Cuánto se suele multiplicar el precio del vino en un restaurante?", "Entre 2 y 4 veces el coste, según el tipo de local y el precio del vino. Los vinos más baratos suelen llevar el multiplicador más alto."),
            ("¿Cuántas copas salen de una botella?", "Una botella de 75 cl da 5 copas de 150 ml o 6 de 125 ml."),
            ("¿Qué IVA lleva el vino en un restaurante?", "En España, el 10 %, porque se factura como un servicio de hostelería. Si vendes la botella para llevar, como en una tienda, lleva el 21 %."),
        ],
        "relacionadas": ["escandallo-coste-plato", "margen-vs-markup", "precio-menu-del-dia", "cantidad-vino-por-persona"],
    },
    {
        "slug": "coworking-o-alquilar-oficina",
        "titulo": "¿Coworking o alquilar una oficina?",
        "titulo_seo": "Coworking o alquilar oficina: comparador de coste por puesto al mes",
        "categoria": "compras-y-negocio",
        "descripcion": "Compara el coste de un coworking con el de alquilar una oficina propia según las personas del equipo: coste por puesto y a partir de cuántas compensa.",
        "palabras": ["coworking o oficina", "coste puesto coworking", "alquilar oficina coste mensual", "compensa coworking", "coste por puesto de trabajo", "oficina propia o coworking"],
        "intro": "Pon cuántas personas sois y el precio por puesto del coworking. Para la oficina, el alquiler, los gastos de cada mes y lo que tendrías que invertir al empezar (muebles, reforma), repartido en los meses que pienses quedarte.",
        "campos": [
            {"id": "n", "etiqueta": "Personas del equipo", "valor": 5, "paso": 1, "min": 1},
            {"id": "pc", "etiqueta": "Precio del coworking por puesto al mes", "valor": 200, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "alq", "etiqueta": "Alquiler de la oficina al mes", "valor": 900, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "gm", "etiqueta": "Gastos de la oficina al mes", "valor": 250, "paso": "any", "min": 0, "unidad": "€", "ayuda": "Luz, internet, limpieza, comunidad, seguro, café…"},
            {"id": "inv", "etiqueta": "Inversión inicial en la oficina", "valor": 6000, "paso": "any", "min": 0, "unidad": "€", "ayuda": "Muebles, reforma, equipos y alta de suministros. La fianza no cuenta: se devuelve."},
            {"id": "mes", "etiqueta": "Meses que pensáis quedaros", "valor": 36, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var n = Math.round(+v.n), pc = +v.pc, mes = +v.mes;
if (!(n >= 1)) return "Pon cuántas personas sois.";
if (!(mes >= 1)) return "Pon cuántos meses pensáis quedaros.";
var cw = n * pc, of = +v.alq + +v.gm + +v.inv / mes, dif = of - cw;
var res = [["Coworking al mes", cw, "eur"], ["Oficina propia al mes", of, "eur"], ["Coworking por puesto", pc, "eur"], ["Oficina por puesto", of / n, "eur"],
           [dif > 0 ? "El coworking os ahorra al año" : "La oficina os ahorra al año", Math.abs(dif) * 12, "eur"]];
res.push(["La oficina compensa a partir de", pc > 0 ? Math.floor(of / pc) + 1 + " personas" : "Nunca: el coworking es gratis", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coworking es un coste por persona; la oficina, un coste casi fijo que se reparte entre el equipo:</p>
<code class="formula">coworking = personas × precio por puesto<br>oficina = alquiler + gastos al mes + inversión inicial ÷ meses<br>compensa la oficina cuando personas × precio por puesto &gt; coste de la oficina</code>
<h2>Ejemplo</h2>
<p>Para 5 personas a 200 € el puesto, el coworking cuesta 1.000 € al mes. La oficina, 900 + 250 + 6.000 ÷ 36 = <strong>1.316,67 €</strong> al mes, 263,33 € por puesto: el coworking os ahorra 3.800 € al año. Con 1.316,67 ÷ 200 = 6,6, la oficina empieza a salir mejor con 7 personas, si caben.</p>
<h2>Cómo interpretarlo</h2>
<p>Además del dinero, cuenta la flexibilidad: el coworking se deja con un mes de aviso, mientras que un alquiler de oficina suele atar uno o varios años, con fianza y a veces avales. Mira también si el precio del coworking incluye salas de reuniones, domiciliación fiscal, taquillas o impresión, y si el de la oficina tiene sitio para crecer.</p>
""",
        "faq": [
            ("¿Cuánto cuesta un puesto de coworking?", "Depende mucho de la ciudad y del tipo de puesto: un puesto flexible suele costar bastante menos que uno fijo o que un despacho privado dentro del coworking."),
            ("¿Qué gastos tiene una oficina además del alquiler?", "Suministros, internet, limpieza, seguro, comunidad, mantenimiento y, al empezar, muebles, reforma y la fianza."),
            ("¿Cuántos metros hacen falta por persona?", "Para trabajar con comodidad se suele contar con unos 6 a 10 m² por persona, incluidas las zonas comunes."),
        ],
        "relacionadas": ["alquiler-local-sobre-ventas", "coste-total-propiedad", "punto-equilibrio", "precio-servicio-coste-hora"],
    },
    {
        "slug": "coste-buzoneo-folletos-por-cliente",
        "titulo": "Coste por cliente de un buzoneo de folletos",
        "titulo_seo": "Calculadora de buzoneo: coste por respuesta, por cliente y rentabilidad",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto te cuesta cada cliente captado con un buzoneo de folletos según la impresión, el reparto y la respuesta, y si sale rentable.",
        "palabras": ["coste buzoneo", "rentabilidad buzoneo", "tasa respuesta buzoneo", "coste por cliente folletos", "buzoneo merece la pena", "roi buzoneo", "precio buzoneo por mil"],
        "intro": "Pon cuántos folletos repartes, lo que cuesta imprimirlos y repartirlos por cada mil, la respuesta que esperas y lo que te deja cada cliente nuevo.",
        "campos": [
            {"id": "f", "etiqueta": "Folletos repartidos", "valor": 10000, "paso": 1, "min": 1},
            {"id": "imp", "etiqueta": "Impresión por cada 1.000 folletos", "valor": 40, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "rep", "etiqueta": "Reparto por cada 1.000 folletos", "valor": 50, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "dis", "etiqueta": "Diseño y otros costes fijos", "valor": 150, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tr", "etiqueta": "Tasa de respuesta (llaman, escriben o vienen)", "valor": 0.5, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "tc", "etiqueta": "De los que responden, se hacen clientes", "valor": 40, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "tk", "etiqueta": "Gasto medio por compra", "valor": 60, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mg", "etiqueta": "Margen sobre la venta", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "nc", "etiqueta": "Compras que hará cada cliente nuevo", "valor": 2, "paso": "any", "min": 1, "ayuda": "Pon 1 si solo cuentas la primera compra."},
        ],
        "calculo": r"""
var f = +v.f, coste = f / 1000 * (+v.imp + +v.rep) + +v.dis, tr = v.tr / 100, tc = v.tc / 100;
if (!(f > 0)) return "Pon cuántos folletos repartes.";
var resp = f * tr, cli = resp * tc, bc = v.tk * v.mg / 100 * v.nc, ben = cli * bc - coste;
var r = [["Coste total del buzoneo", coste, "eur"], ["Coste por folleto", coste / f, "eur"], ["Respuestas esperadas", resp, "num"], ["Clientes nuevos", cli, "num"]];
if (resp > 0) r.push(["Coste por respuesta", coste / resp, "eur"]);
if (cli > 0) r.push(["Coste por cliente captado", coste / cli, "eur"]);
r.push(["Beneficio (margen menos coste)", ben, "eur"], ["Rentabilidad (ROI)", coste > 0 ? 100 * ben / coste : 0, "pct"]);
if (bc > 0) { var cn = coste / bc; r.push(["Clientes necesarios para cubrir el coste", Math.ceil(cn), "int"]);
  if (tc > 0) r.push(["Tasa de respuesta necesaria", 100 * cn / tc / f, "pct"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">coste = folletos ÷ 1.000 × (impresión + reparto) + costes fijos<br>clientes = folletos × tasa de respuesta × conversión<br>coste por cliente = coste ÷ clientes<br>beneficio = clientes × gasto medio × margen × compras − coste</code>
<h2>Ejemplo</h2>
<p>10.000 folletos a 40 € de impresión y 50 € de reparto por mil, más 150 € de diseño, cuestan 1.050 €. Con un 0,5 % de respuesta salen 50 contactos, y si el 40 % compra, 20 clientes: <strong>52,50 € por cliente</strong>. Cada uno deja 60 × 50 % × 2 compras = 60 €, así que el beneficio es 20 × 60 − 1.050 = 150 € (un 14,3 %). Para cubrir el coste hacen falta 18 clientes, una respuesta del 0,44 %.</p>
<h2>Cómo interpretarlo</h2>
<p>La respuesta de un buzoneo suele ser baja, a menudo por debajo del 1 %, y depende mucho de la oferta, de la zona y de si el negocio está cerca. Lo importante es medirla: pon un código o una oferta exclusiva en el folleto para saber cuántos clientes llegan por él. Si los clientes repiten, el buzoneo puede salir rentable aunque la primera compra no lo cubra.</p>
""",
        "faq": [
            ("¿Qué tasa de respuesta tiene un buzoneo?", "Suele ser baja, muchas veces menos del 1 %. Una buena oferta, una zona bien elegida y repetir el buzoneo varias veces la mejoran."),
            ("¿Cómo sé cuántos clientes vienen por el folleto?", "Con un código de descuento, un cupón para recortar o un teléfono o una página exclusivos del folleto."),
            ("¿Cuenta solo la primera compra?", "Para ser prudente, sí. Pero si el cliente repite, lo que vale de verdad es todo lo que compra mientras sigue contigo."),
        ],
        "relacionadas": ["coste-adquisicion-cliente-cac", "roi-marketing", "valor-vida-cliente-ltv", "coste-por-lead-cpl"],
    },
    {
        "slug": "coste-stand-feria-por-contacto",
        "titulo": "Coste por contacto de un stand en una feria",
        "titulo_seo": "¿Compensa ir a una feria? Calculadora de coste por contacto y por venta de un stand",
        "categoria": "compras-y-negocio",
        "descripcion": "Calcula cuánto te cuesta cada contacto y cada venta que consigues con un stand en una feria, y cuántos contactos necesitas para que compense.",
        "palabras": ["coste stand feria", "compensa ir a una feria", "roi feria comercial", "coste por contacto feria", "presupuesto stand feria", "rentabilidad feria"],
        "intro": "Suma todo lo que cuesta ir a la feria: el espacio, el montaje, el viaje, el personal y el material. Luego pon los contactos que esperas, cuántos acabarán comprando y lo que deja cada venta.",
        "campos": [
            {"id": "esp", "etiqueta": "Espacio del stand (alquiler a la feria)", "valor": 2500, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mon", "etiqueta": "Diseño, montaje y transporte del stand", "valor": 3000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "via", "etiqueta": "Viaje, alojamiento y dietas", "valor": 1500, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "per", "etiqueta": "Personal (horas dedicadas, azafatas)", "valor": 1200, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mat", "etiqueta": "Material promocional y otros", "valor": 800, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ct", "etiqueta": "Contactos útiles que esperas", "valor": 300, "paso": 1, "min": 0},
            {"id": "cv", "etiqueta": "Contactos que acaban comprando", "valor": 5, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "tk", "etiqueta": "Venta media por cliente", "valor": 2000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mg", "etiqueta": "Margen sobre la venta", "valor": 40, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var coste = +v.esp + +v.mon + +v.via + +v.per + +v.mat, ct = +v.ct, cv = v.cv / 100, bv = v.tk * v.mg / 100;
if (!(coste > 0)) return "Pon lo que cuesta ir a la feria.";
var ventas = ct * cv, ben = ventas * bv - coste;
var r = [["Coste total de la feria", coste, "eur"]];
if (ct > 0) r.push(["Coste por contacto", coste / ct, "eur"]);
r.push(["Ventas esperadas", ventas, "num"]);
if (ventas > 0) r.push(["Coste por venta", coste / ventas, "eur"]);
r.push(["Facturación esperada", ventas * v.tk, "eur"], ["Beneficio (margen menos coste)", ben, "eur"], ["Rentabilidad (ROI)", 100 * ben / coste, "pct"]);
if (bv > 0) { r.push(["Ventas necesarias para cubrir el coste", Math.ceil(coste / bv), "int"]);
  if (cv > 0) r.push(["Contactos necesarios para cubrir el coste", Math.ceil(coste / bv / cv), "int"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">coste = espacio + montaje + viaje + personal + material<br>coste por contacto = coste ÷ contactos<br>ventas = contactos × conversión<br>beneficio = ventas × venta media × margen − coste</code>
<h2>Ejemplo</h2>
<p>Una feria que cuesta 2.500 + 3.000 + 1.500 + 1.200 + 800 = 9.000 € y da 300 contactos sale a <strong>30 € por contacto</strong>. Si compra el 5 %, son 15 ventas, a 600 € cada una. Con ventas de 2.000 € y un 40 % de margen, cada venta deja 800 €: 15 × 800 − 9.000 = 3.000 € de beneficio, un 33,3 %. Para cubrir el coste hacen falta 12 ventas, es decir, 225 contactos.</p>
<h2>Cómo interpretarlo</h2>
<p>Las ventas de una feria suelen llegar semanas o meses después, así que apunta los contactos y haz el seguimiento para saber la conversión real. Cuenta solo los contactos útiles (posibles clientes con interés), no todas las tarjetas recogidas. Una feria también da visibilidad, proveedores y contactos con la prensa, que no salen en este cálculo.</p>
""",
        "faq": [
            ("¿Cuánto cuesta un stand en una feria?", "Depende de la feria, de los metros y del tipo de stand. Además del espacio, el diseño y el montaje suelen costar tanto o más que el alquiler del suelo."),
            ("¿Cómo saco más contactos en una feria?", "Avisando antes a tus clientes y posibles clientes, pidiendo cita, y con un stand claro que diga qué ofreces en pocas palabras."),
            ("¿Qué gastos se olvidan al hacer el presupuesto?", "Las horas del personal que no está en la oficina, la luz, el wifi y la limpieza del stand, que muchas ferias cobran aparte, y el transporte del material."),
        ],
        "relacionadas": ["roi-marketing", "coste-por-lead-cpl", "coste-adquisicion-cliente-cac", "entradas-equilibrio-evento"],
    },
]

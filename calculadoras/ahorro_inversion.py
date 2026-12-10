CALCULADORAS = [
    {
        "slug": "interes-compuesto",
        "titulo": "Calculadora de interés compuesto",
        "titulo_seo": "Calculadora de interés compuesto con aportaciones mensuales",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto crecerá tu dinero con interés compuesto y aportaciones mensuales. Ve el capital final, lo aportado y los intereses.",
        "palabras": ["interes compuesto", "ahorro", "invertir", "rentabilidad"],
        "intro": "Pon cuánto tienes, cuánto añadirás cada mes y la rentabilidad que esperas. Verás al instante cuánto tendrás al final del plazo y cuánto viene solo de los intereses.",
        "campos": [
            {"id": "capital", "etiqueta": "Capital inicial", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "aportacion", "etiqueta": "Aportación mensual", "valor": 200, "unidad": "€", "min": 0, "paso": 10},
            {"id": "interes", "etiqueta": "Rentabilidad anual esperada", "valor": 6, "unidad": "%", "paso": 0.1},
            {"id": "anios", "etiqueta": "Plazo", "valor": 20, "unidad": "años", "min": 1, "paso": 1},
        ],
        "calculo": r"""
if (v.anios <= 0) return "El plazo tiene que ser mayor que 0.";
var i = v.interes / 100 / 12, m = Math.round(v.anios * 12);
var f = Math.pow(1 + i, m);
var fin = i === 0 ? v.capital + v.aportacion * m : v.capital * f + v.aportacion * (f - 1) / i;
var aportado = v.capital + v.aportacion * m;
return [
  ["Capital final", fin, "eur"],
  ["Total aportado", aportado, "eur"],
  ["Intereses generados", fin - aportado, "eur"],
  ["Parte que son intereses", fin > 0 ? (fin - aportado) / fin * 100 : 0, "pct"]
];
""",
        "explicacion": """
<h2>¿Qué es el interés compuesto?</h2>
<p>El interés compuesto consiste en que los intereses que ganas se suman al capital y, a partir de ese momento, también generan intereses. Por eso el dinero no crece en línea recta, sino cada vez más rápido: cuanto más tiempo lo dejas, mayor es el efecto.</p>
<p>Esta calculadora capitaliza los intereses cada mes y suma tu aportación mensual al final de cada mes, que es como funcionan la mayoría de planes de ahorro periódico y fondos indexados.</p>
<h2>Fórmula que usamos</h2>
<code class="formula">Capital final = C · (1 + i)<sup>n</sup> + A · ((1 + i)<sup>n</sup> − 1) / i</code>
<p>Donde <strong>C</strong> es el capital inicial, <strong>A</strong> la aportación mensual, <strong>i</strong> la rentabilidad anual dividida entre 12 y <strong>n</strong> el número de meses.</p>
<h2>Consejos para interpretar el resultado</h2>
<p>La rentabilidad real de una inversión varía cada año, así que el resultado es una estimación. Tampoco descuenta comisiones, impuestos ni inflación: si quieres ver el valor en dinero de hoy, usa la calculadora de inflación con el resultado.</p>
""",
        "faq": [
            ("¿Qué rentabilidad anual pongo?", "Depende del producto. Una cuenta remunerada puede dar entre un 1 % y un 3 %, mientras que la bolsa mundial ha dado históricamente alrededor de un 6-7 % anual a largo plazo, con años malos y buenos."),
            ("¿Incluye impuestos y comisiones?", "No. Para una estimación más realista, resta las comisiones anuales a la rentabilidad que introduces."),
            ("¿Qué diferencia hay con el interés simple?", "En el interés simple los intereses no se reinvierten, así que solo el capital inicial genera rendimiento. Con el compuesto, los intereses también generan intereses."),
        ],
        "relacionadas": ["interes-simple", "ahorro-objetivo", "inflacion", "regla-del-72"],
    },
    {
        "slug": "interes-simple",
        "titulo": "Calculadora de interés simple",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula los intereses de un capital con interés simple a partir del tipo anual y el tiempo. Fácil, gratis y al instante.",
        "palabras": ["interes simple", "intereses"],
        "intro": "Indica el capital, el tipo de interés anual y el tiempo para saber cuántos intereses genera sin reinvertirlos.",
        "campos": [
            {"id": "capital", "etiqueta": "Capital", "valor": 5000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "interes", "etiqueta": "Interés anual", "valor": 3, "unidad": "%", "paso": 0.1},
            {"id": "tiempo", "etiqueta": "Tiempo", "valor": 2, "min": 0, "paso": 1},
            {"id": "unidad", "etiqueta": "Unidad de tiempo", "tipo": "opciones", "valor": 1,
             "opciones": [(1, "Años"), (12, "Meses"), (365, "Días")]},
        ],
        "calculo": r"""
var anios = v.tiempo / v.unidad;
var intereses = v.capital * v.interes / 100 * anios;
return [["Intereses", intereses, "eur"], ["Capital final", v.capital + intereses, "eur"], ["Tiempo en años", anios, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula el interés simple</h2>
<p>En el interés simple los intereses se calculan siempre sobre el capital inicial y no se suman al capital. Es habitual en depósitos a plazo que pagan los intereses al vencimiento y en algunos préstamos entre particulares.</p>
<code class="formula">Intereses = Capital · (interés / 100) · tiempo en años</code>
<p>Si el plazo está en meses, se divide entre 12; si está en días, entre 365.</p>
""",
        "faq": [
            ("¿Cuándo se usa el interés simple?", "En operaciones a corto plazo, depósitos que pagan al vencimiento y cálculos rápidos. Para plazos largos con reinversión se usa el interés compuesto."),
            ("¿Por qué el compuesto da más dinero?", "Porque en el compuesto los intereses de cada periodo pasan a formar parte del capital y también generan intereses."),
        ],
        "relacionadas": ["interes-compuesto", "tae"],
    },
    {
        "slug": "ahorro-objetivo",
        "titulo": "Calculadora de ahorro mensual para un objetivo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Descubre cuánto tienes que ahorrar cada mes para llegar a una cantidad en una fecha. Para una entrada de piso, un coche o un viaje.",
        "palabras": ["ahorrar", "meta", "objetivo de ahorro", "entrada piso"],
        "intro": "Dinos cuánto quieres reunir, en cuánto tiempo y lo que ya tienes ahorrado. Te decimos cuánto apartar cada mes.",
        "campos": [
            {"id": "objetivo", "etiqueta": "Cantidad que quieres reunir", "valor": 30000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "actual", "etiqueta": "Lo que ya tienes ahorrado", "valor": 5000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "anios", "etiqueta": "Plazo", "valor": 5, "unidad": "años", "min": 0.1, "paso": 0.5},
            {"id": "interes", "etiqueta": "Rentabilidad anual del ahorro", "valor": 2, "unidad": "%", "paso": 0.1, "ayuda": "Pon 0 si lo guardas en una cuenta sin intereses."},
        ],
        "calculo": r"""
if (v.anios <= 0) return "El plazo tiene que ser mayor que 0.";
var i = v.interes / 100 / 12, m = Math.round(v.anios * 12);
var f = Math.pow(1 + i, m);
var falta = v.objetivo - v.actual * f;
var cuota = falta <= 0 ? 0 : (i === 0 ? falta / m : falta * i / (f - 1));
var aportado = v.actual + cuota * m;
return [
  ["Ahorro mensual necesario", cuota, "eur"],
  ["Meses de ahorro", m, "meses"],
  ["Total que aportarás", aportado, "eur"],
  ["Intereses que ganarás", Math.max(0, v.objetivo - aportado), "eur"]
];
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>La calculadora tiene en cuenta que lo que ya tienes ahorrado también crece con la rentabilidad que indiques. Luego calcula la aportación mensual fija que, sumada a esos intereses, te lleva exactamente a tu objetivo.</p>
<code class="formula">Cuota = (Objetivo − Ahorro actual · (1 + i)<sup>n</sup>) · i / ((1 + i)<sup>n</sup> − 1)</code>
<p>Si el resultado es 0 €, significa que con lo que ya tienes y la rentabilidad indicada llegarás al objetivo sin aportar más.</p>
""",
        "faq": [
            ("¿Qué pasa si no tengo nada ahorrado?", "Pon 0 en lo que ya tienes ahorrado y la calculadora repartirá todo el objetivo en cuotas mensuales."),
            ("¿Conviene poner rentabilidad?", "Solo si el dinero va a estar en un producto que la dé. Para objetivos de menos de 3 años es prudente poner 0 o una cifra baja."),
        ],
        "relacionadas": ["interes-compuesto", "independencia-financiera"],
    },
    {
        "slug": "regla-del-72",
        "titulo": "Calculadora de la regla del 72",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula en cuántos años se duplica tu dinero según la rentabilidad anual con la regla del 72 y con el cálculo exacto.",
        "palabras": ["duplicar dinero", "regla 72"],
        "intro": "Introduce una rentabilidad anual y descubre cuánto tarda tu dinero en duplicarse.",
        "campos": [
            {"id": "interes", "etiqueta": "Rentabilidad anual", "valor": 7, "unidad": "%", "min": 0.01, "paso": 0.1},
        ],
        "calculo": r"""
if (v.interes <= 0) return "La rentabilidad tiene que ser mayor que 0.";
var exacto = Math.log(2) / Math.log(1 + v.interes / 100);
return [["Años para duplicar (exacto)", exacto, "anios"], ["Según la regla del 72", 72 / v.interes, "anios"], ["Años para triplicar", Math.log(3) / Math.log(1 + v.interes / 100), "anios"]];
""",
        "explicacion": """
<h2>¿Qué es la regla del 72?</h2>
<p>Es un atajo mental: si divides 72 entre la rentabilidad anual, obtienes aproximadamente los años que tarda una inversión en duplicarse con interés compuesto. Con un 6 %, unos 12 años; con un 9 %, unos 8.</p>
<code class="formula">Años exactos = ln(2) / ln(1 + r)</code>
<p>La regla es muy precisa entre el 6 % y el 10 % y se desvía un poco con rentabilidades muy bajas o muy altas, por eso te mostramos también el cálculo exacto.</p>
""",
        "faq": [
            ("¿Sirve también para la inflación?", "Sí. Con una inflación del 3 %, los precios se duplican en unos 24 años, es decir, tu dinero pierde la mitad de su poder de compra."),
        ],
        "relacionadas": ["interes-compuesto", "inflacion"],
    },
    {
        "slug": "rentabilidad-inversion",
        "titulo": "Calculadora de rentabilidad de una inversión",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad total y anualizada (TAE o CAGR) de una inversión a partir del valor inicial, el final y los años.",
        "palabras": ["cagr", "rentabilidad anualizada", "roi", "ganancia"],
        "intro": "Pon cuánto invertiste, cuánto vale ahora y cuánto tiempo ha pasado. Verás la ganancia total y la rentabilidad media por año.",
        "campos": [
            {"id": "inicial", "etiqueta": "Valor inicial", "valor": 10000, "unidad": "€", "min": 0.01, "paso": 100},
            {"id": "final", "etiqueta": "Valor actual o final", "valor": 15000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "anios", "etiqueta": "Tiempo invertido", "valor": 5, "unidad": "años", "min": 0.1, "paso": 0.5},
        ],
        "calculo": r"""
if (v.inicial <= 0 || v.anios <= 0) return "El valor inicial y el tiempo tienen que ser mayores que 0.";
var total = (v.final / v.inicial - 1) * 100;
var anual = (Math.pow(v.final / v.inicial, 1 / v.anios) - 1) * 100;
return [["Rentabilidad anual media", anual, "pct"], ["Rentabilidad total", total, "pct"], ["Ganancia o pérdida", v.final - v.inicial, "eur"]];
""",
        "explicacion": """
<h2>Rentabilidad total y anualizada</h2>
<p>La rentabilidad total te dice cuánto has ganado en porcentaje desde el principio. La anualizada (también llamada CAGR) te dice qué rentabilidad fija cada año habría producido el mismo resultado, y es la que sirve para comparar inversiones de distinta duración.</p>
<code class="formula">Rentabilidad anual = (Valor final / Valor inicial)<sup>1/años</sup> − 1</code>
""",
        "faq": [
            ("¿Y si hice aportaciones por el camino?", "Esta calculadora supone una sola inversión inicial. Si añadiste dinero, la rentabilidad real será distinta y hay que calcularla con la TIR."),
            ("¿Incluye los dividendos?", "Solo si los sumas al valor final."),
        ],
        "relacionadas": ["interes-compuesto", "dividendos"],
    },
    {
        "slug": "inflacion",
        "titulo": "Calculadora de inflación y poder adquisitivo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto valdrá tu dinero en el futuro con la inflación y cuánto costará mañana lo que hoy cuesta una cantidad.",
        "palabras": ["ipc", "poder adquisitivo", "inflacion"],
        "intro": "Comprueba cómo la inflación se come el valor de tu dinero con el paso de los años.",
        "campos": [
            {"id": "cantidad", "etiqueta": "Cantidad de hoy", "valor": 1000, "unidad": "€", "min": 0, "paso": 50},
            {"id": "inflacion", "etiqueta": "Inflación media anual", "valor": 2.5, "unidad": "%", "paso": 0.1},
            {"id": "anios", "etiqueta": "Años", "valor": 10, "unidad": "años", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var f = Math.pow(1 + v.inflacion / 100, v.anios);
return [["Valor real dentro de " + v.anios + " años", v.cantidad / f, "eur"], ["Lo que costará lo mismo", v.cantidad * f, "eur"], ["Pérdida de poder de compra", (1 - 1 / f) * 100, "pct"]];
""",
        "explicacion": """
<h2>Qué significa cada resultado</h2>
<p><strong>Valor real</strong>: lo que podrás comprar en el futuro con el dinero de hoy, expresado en euros de hoy. <strong>Lo que costará lo mismo</strong>: el precio futuro de algo que hoy vale la cantidad introducida.</p>
<code class="formula">Valor real = Cantidad / (1 + inflación)<sup>años</sup></code>
<p>El objetivo del Banco Central Europeo es una inflación cercana al 2 % anual, aunque en algunos años ha sido bastante mayor.</p>
""",
        "faq": [
            ("¿Qué inflación pongo?", "Para el largo plazo, un 2-3 % es una estimación razonable en la zona euro. Para el pasado, usa el IPC publicado por el INE."),
        ],
        "relacionadas": ["interes-compuesto", "subida-salarial", "regla-del-72"],
    },
    {
        "slug": "dividendos",
        "titulo": "Calculadora de dividendos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto cobrarás en dividendos al año y al mes, en bruto y en neto tras la retención, según tu capital y la rentabilidad.",
        "palabras": ["dividendo", "acciones", "renta pasiva"],
        "intro": "Introduce el capital invertido, la rentabilidad por dividendo y la retención para ver tus ingresos netos.",
        "campos": [
            {"id": "capital", "etiqueta": "Capital invertido", "valor": 50000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "rentab", "etiqueta": "Rentabilidad por dividendo", "valor": 4, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "retencion", "etiqueta": "Retención o impuesto", "valor": 19, "unidad": "%", "min": 0, "max": 100, "paso": 1, "ayuda": "Cámbialo según tu país y tu caso."},
        ],
        "calculo": r"""
var bruto = v.capital * v.rentab / 100;
var neto = bruto * (1 - v.retencion / 100);
return [["Dividendo neto al año", neto, "eur"], ["Neto al mes", neto / 12, "eur"], ["Dividendo bruto al año", bruto, "eur"], ["Impuestos", bruto - neto, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El dividendo bruto es el capital por la rentabilidad por dividendo. Sobre él se aplica la retención fiscal para obtener lo que realmente llega a tu cuenta.</p>
<code class="formula">Neto = Capital · rentabilidad · (1 − retención)</code>
<p>Con acciones extranjeras puede haber además una retención en el país de origen. Consulta las normas fiscales vigentes de tu país para afinar el porcentaje.</p>
""",
        "faq": [
            ("¿Qué es la rentabilidad por dividendo?", "El dividendo anual por acción dividido entre el precio de la acción. Una rentabilidad del 4 % significa que cobras 4 € al año por cada 100 € invertidos."),
            ("¿Cuánto necesito para cobrar 1.000 € al mes?", "Depende de la rentabilidad y la retención. Prueba a cambiar el capital hasta que el neto mensual llegue a 1.000 €."),
        ],
        "relacionadas": ["rentabilidad-inversion", "independencia-financiera"],
    },
    {
        "slug": "independencia-financiera",
        "titulo": "Calculadora de independencia financiera (FIRE)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto dinero necesitas para vivir de tus inversiones y en cuántos años lo conseguirás con tu ahorro actual.",
        "palabras": ["fire", "jubilacion anticipada", "regla del 4", "libertad financiera"],
        "intro": "Usa la regla del 4 % para saber tu cifra de independencia financiera y cuánto tardarás en alcanzarla.",
        "campos": [
            {"id": "gastos", "etiqueta": "Gastos anuales", "valor": 24000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "retiro", "etiqueta": "Tasa de retiro segura", "valor": 4, "unidad": "%", "min": 0.5, "paso": 0.25},
            {"id": "actual", "etiqueta": "Inversiones actuales", "valor": 20000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "ahorro", "etiqueta": "Ahorro mensual", "valor": 800, "unidad": "€", "min": 0, "paso": 50},
            {"id": "rentab", "etiqueta": "Rentabilidad anual esperada", "valor": 5, "unidad": "%", "paso": 0.1},
        ],
        "calculo": r"""
if (v.retiro <= 0) return "La tasa de retiro tiene que ser mayor que 0.";
var objetivo = v.gastos / (v.retiro / 100);
var i = v.rentab / 100 / 12, saldo = v.actual, meses = 0;
while (saldo < objetivo && meses < 1200) { saldo = saldo * (1 + i) + v.ahorro; meses++; }
var tiempo = saldo >= objetivo ? meses / 12 : NaN;
return [["Capital necesario", objetivo, "eur0"], ["Tiempo hasta conseguirlo", isFinite(tiempo) ? tiempo : "Más de 100 años", "anios"], ["Te falta", Math.max(0, objetivo - v.actual), "eur0"]];
""",
        "explicacion": """
<h2>La regla del 4 %</h2>
<p>Según estudios históricos sobre carteras de acciones y bonos, retirar cada año un 4 % del capital inicial (ajustado por inflación) permitió que el dinero durase al menos 30 años en la gran mayoría de escenarios. Por eso la cifra objetivo suele ser 25 veces tus gastos anuales.</p>
<code class="formula">Capital necesario = Gastos anuales / tasa de retiro</code>
<p>Para plazos más largos o más seguridad, mucha gente usa un 3-3,5 %.</p>
""",
        "faq": [
            ("¿Está garantizado que funcione?", "No. Es una regla basada en datos del pasado; la rentabilidad futura puede ser peor. Tómala como orientación."),
            ("¿Incluye impuestos?", "No. Si tus retiradas pagan impuestos, súmalos a los gastos anuales."),
        ],
        "relacionadas": ["interes-compuesto", "dividendos", "ahorro-objetivo"],
    },
    {
        "slug": "rentabilidad-alquiler",
        "titulo": "Calculadora de rentabilidad de un piso en alquiler",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad bruta y neta de comprar un piso para alquilar, con gastos de compra, gastos anuales y meses vacíos.",
        "palabras": ["inversion inmobiliaria", "rentabilidad piso", "alquilar piso", "rentabilidad bruta", "rentabilidad neta"],
        "intro": "Pon lo que cuesta el piso, lo que cobrarás de alquiler y los gastos para saber cuánto rinde tu dinero.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de compra", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "gcompra", "etiqueta": "Gastos de compra y reforma", "valor": 18000, "unidad": "€", "min": 0, "paso": 500, "ayuda": "Impuestos, notaría, registro, agencia, reforma…"},
            {"id": "renta", "etiqueta": "Alquiler mensual", "valor": 750, "unidad": "€", "min": 0, "paso": 10},
            {"id": "ganual", "etiqueta": "Gastos anuales", "valor": 1500, "unidad": "€", "min": 0, "paso": 50, "ayuda": "IBI, comunidad, seguro, mantenimiento…"},
            {"id": "meses", "etiqueta": "Meses alquilado al año", "valor": 11, "min": 0, "max": 12, "paso": 1},
        ],
        "calculo": r"""
var inversion = v.precio + v.gcompra;
if (inversion <= 0) return "Pon el precio de compra.";
var ingresos = v.renta * v.meses;
return [["Rentabilidad neta", (ingresos - v.ganual) / inversion * 100, "pct"], ["Rentabilidad bruta", v.renta * 12 / v.precio * 100, "pct"], ["Beneficio anual antes de impuestos", ingresos - v.ganual, "eur"], ["Años para recuperar la inversión", ingresos - v.ganual > 0 ? inversion / (ingresos - v.ganual) : NaN, "anios"]];
""",
        "explicacion": """
<h2>Rentabilidad bruta y neta</h2>
<p>La <strong>bruta</strong> compara el alquiler de un año con el precio del piso. Es la que suelen anunciar los portales, pero se queda corta. La <strong>neta</strong> resta los gastos anuales y los meses vacíos, y suma a la inversión los gastos de compra: es la que de verdad importa.</p>
<code class="formula">Neta = (alquiler × meses alquilado − gastos anuales) / (precio + gastos de compra)</code>
<p>Se calcula sin hipoteca y antes de impuestos sobre la renta del alquiler.</p>
""",
        "faq": [
            ("¿Qué rentabilidad es buena?", "Depende de la ciudad y del riesgo, pero muchas personas buscan una rentabilidad neta por encima del 4-5 % para que compense frente a otras inversiones."),
        ],
        "relacionadas": ["hipoteca", "actualizacion-alquiler", "rentabilidad-inversion"],
    },
]

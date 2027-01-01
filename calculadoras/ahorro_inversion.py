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
<h2>Ejemplos resueltos</h2>
<table><tr><th>Capital inicial</th><th>Aportación al mes</th><th>Rentabilidad</th><th>Plazo</th><th>Capital final</th><th>De intereses</th></tr>
<tr><td>10.000 €</td><td>0 €</td><td>5 %</td><td>10 años</td><td>16.470,09 €</td><td>6.470,09 €</td></tr>
<tr><td>0 €</td><td>100 €</td><td>6 %</td><td>20 años</td><td>46.204,09 €</td><td>22.204,09 €</td></tr>
<tr><td>0 €</td><td>100 €</td><td>6 %</td><td>30 años</td><td>100.451,50 €</td><td>64.451,50 €</td></tr>
<tr><td>10.000 €</td><td>200 €</td><td>6 %</td><td>20 años</td><td>125.510,22 €</td><td>67.510,22 €</td></tr>
<tr><td>5.000 €</td><td>300 €</td><td>4 %</td><td>15 años</td><td>82.928,65 €</td><td>23.928,65 €</td></tr>
</table>
<p>Fíjate en la segunda y la tercera fila: con los mismos 100 € al mes, pasar de 20 a 30 años no suma un 50 % más, sino que más que duplica el resultado (de 46.204 € a 100.452 €). Esos 10 años extra solo añaden 12.000 € de aportaciones; el resto son intereses sobre intereses.</p>
<p>Con interés simple, 10.000 € al 5 % durante 10 años darían 5.000 € de intereses; con el compuesto mensual son 6.470,09 €.</p>
""",
        "faq": [
            ("¿Qué rentabilidad anual pongo?", "Depende del producto. Una cuenta remunerada puede dar entre un 1 % y un 3 %, mientras que la bolsa mundial ha dado históricamente alrededor de un 6-7 % anual a largo plazo, con años malos y buenos."),
            ("¿Incluye impuestos y comisiones?", "No. Para una estimación más realista, resta las comisiones anuales a la rentabilidad que introduces."),
            ("¿Qué diferencia hay con el interés simple?", "En el interés simple los intereses no se reinvierten, así que solo el capital inicial genera rendimiento. Con el compuesto, los intereses también generan intereses."),
            ("¿Cuánto tarda en duplicarse mi dinero?", "Una regla rápida es dividir 72 entre la rentabilidad anual: al 6 % se duplica en unos 12 años. Tienes el cálculo exacto en la calculadora de la regla del 72."),
            ("¿Es mejor empezar antes con poco o más tarde con más?", "Casi siempre, empezar antes. 100 € al mes al 6 % durante 30 años dan unos 100.000 €; para llegar a lo mismo en 20 años harían falta unos 217 € al mes."),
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
<h2>Ejemplos resueltos</h2>
<table><tr><th>Capital</th><th>Interés anual</th><th>Tiempo</th><th>Intereses</th><th>Capital final</th></tr>
<tr><td>5.000 €</td><td>3 %</td><td>2 años</td><td>300 €</td><td>5.300 €</td></tr>
<tr><td>10.000 €</td><td>2,5 %</td><td>18 meses</td><td>375 €</td><td>10.375 €</td></tr>
<tr><td>3.000 €</td><td>4 %</td><td>90 días</td><td>29,59 €</td><td>3.029,59 €</td></tr>
<tr><td>20.000 €</td><td>1,5 %</td><td>5 años</td><td>1.500 €</td><td>21.500 €</td></tr>
</table>
<p>Por ejemplo, 10.000 € al 2,5 % durante 18 meses: 10.000 × 0,025 × 18/12 = 375 €.</p>
<p>Comparado con el compuesto: 10.000 € al 3 % durante 10 años dan 3.000 € de interés simple, y 3.439,16 € si los intereses se reinvierten cada año. La diferencia crece con el tiempo.</p>
""",
        "faq": [
            ("¿Cuándo se usa el interés simple?", "En operaciones a corto plazo, depósitos que pagan al vencimiento y cálculos rápidos. Para plazos largos con reinversión se usa el interés compuesto."),
            ("¿Por qué el compuesto da más dinero?", "Porque en el compuesto los intereses de cada periodo pasan a formar parte del capital y también generan intereses."),
            ("¿Los intereses de un depósito son netos?", "No. Esta calculadora da los intereses brutos. El banco retiene una parte a cuenta de impuestos al pagarlos, así que lo que llega a tu cuenta es algo menos."),
            ("¿Cómo calculo el tipo de interés si sé los intereses?", "Despeja la fórmula: interés = intereses / (capital × años) × 100. Por ejemplo, 300 € sobre 5.000 € en 2 años son un 3 % anual."),
        ],
        "relacionadas": ["interes-compuesto", "tae"],
    },
    {
        "slug": "ahorro-objetivo",
        "titulo": "Calculadora de ahorro mensual para un objetivo",
        "titulo_seo": "Cuánto ahorrar al mes para llegar a tu objetivo",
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
<h2>Ejemplos resueltos</h2>
<table><tr><th>Objetivo</th><th>Ya ahorrado</th><th>Plazo</th><th>Rentabilidad</th><th>Ahorro al mes</th><th>Intereses ganados</th></tr>
<tr><td>6.000 € (un viaje o un coche usado)</td><td>0 €</td><td>2 años</td><td>0 %</td><td>250,00 €</td><td>0 €</td></tr>
<tr><td>10.000 € (fondo de emergencia)</td><td>2.000 €</td><td>3 años</td><td>1,5 %</td><td>214,90 €</td><td>263,65 €</td></tr>
<tr><td>20.000 €</td><td>0 €</td><td>4 años</td><td>3 %</td><td>392,69 €</td><td>1.151,05 €</td></tr>
<tr><td>30.000 € (entrada de un piso)</td><td>5.000 €</td><td>5 años</td><td>0 %</td><td>416,67 €</td><td>0 €</td></tr>
<tr><td>30.000 € (entrada de un piso)</td><td>5.000 €</td><td>5 años</td><td>2 %</td><td>388,19 €</td><td>1.708,36 €</td></tr>
</table>
<p>Las dos últimas filas muestran lo que aporta una rentabilidad modesta: con un 2 % anual te ahorras unos 28 € al mes durante 5 años, porque los intereses ponen 1.708,36 € del objetivo.</p>
<p>Sin intereses el cálculo es una simple división: (30.000 − 5.000) / 60 meses = 416,67 € al mes.</p>
""",
        "faq": [
            ("¿Qué pasa si no tengo nada ahorrado?", "Pon 0 en lo que ya tienes ahorrado y la calculadora repartirá todo el objetivo en cuotas mensuales."),
            ("¿Conviene poner rentabilidad?", "Solo si el dinero va a estar en un producto que la dé. Para objetivos de menos de 3 años es prudente poner 0 o una cifra baja."),
            ("¿Y si no llego a la cuota mensual?", "Alarga el plazo o baja el objetivo y vuelve a calcular. Por ejemplo, 25.000 € en 7 años en vez de 5 bajan la cuota sin intereses de 416,67 € a unos 297,62 € al mes."),
            ("¿Tengo en cuenta la inflación?", "Si el objetivo está lejos, sí: el precio de lo que quieres comprar probablemente subirá. Puedes estimar el precio futuro con la calculadora de inflación y poner esa cifra como objetivo."),
        ],
        "relacionadas": ["interes-compuesto", "independencia-financiera"],
    },
    {
        "slug": "regla-del-72",
        "titulo": "Calculadora de la regla del 72",
        "titulo_seo": "Regla del 72: en cuántos años se duplica tu dinero",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Regla del 72: calcula en cuántos años se duplica (o triplica) tu dinero con una rentabilidad anual, con el atajo y con el cálculo exacto. Ejemplos.",
        "palabras": ["duplicar dinero", "regla 72", "regla del 70", "regla del 115", "cuanto tarda en duplicarse"],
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
            ("¿Qué son la regla del 70 y la del 115?", "Son variantes del mismo atajo. Dividir 70 entre la rentabilidad se acerca más al resultado exacto con rentabilidades bajas (del 1 % al 4 %), y dividir 115 entre la rentabilidad da los años que tarda el dinero en triplicarse."),
            ("¿Cuánto tarda en duplicarse el dinero al 5 %?", "Según la regla del 72, unos 14,4 años (72 / 5). El cálculo exacto da 14,2 años: ln(2) / ln(1,05)."),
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
<h2>Ejemplo</h2>
<p>Con una inflación media del 3 % anual, 10.000 € de hoy equivalen dentro de 10 años a unos 7.441 € actuales: 10.000 ÷ 1,03<sup>10</sup>. Dicho al revés, lo que hoy cuesta 10.000 € costará unos 13.439 €.</p>
""",
        "faq": [
            ("¿Qué inflación pongo?", "Para el largo plazo, un 2-3 % es una estimación razonable en la zona euro. Para el pasado, usa el IPC publicado por el INE."),
            ('¿Dónde consulto la inflación de España?', 'El INE publica cada mes el IPC con su tasa anual. Para mirar muchos años hacia delante suele usarse una media, por ejemplo el objetivo del 2 % del BCE.'),
            ('¿Cómo sé si mi dinero gana o pierde frente a la inflación?', 'Compara la rentabilidad que te da con la inflación. Si la rentabilidad es menor, tu dinero pierde poder de compra aunque la cifra en euros crezca.'),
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
    {
        "slug": "alquilar-o-comprar",
        "titulo": "¿Alquilar o comprar vivienda? Calculadora",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Compara cuánto patrimonio tendrás si compras una vivienda con hipoteca o si alquilas e inviertes la diferencia, a los años que elijas.",
        "palabras": ["alquilar o comprar", "comprar piso", "alquiler", "vivienda", "hipoteca o alquiler"],
        "intro": "Compara dos caminos con el mismo dinero: comprar con hipoteca o alquilar e invertir lo que no gastas en la entrada y en la cuota.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la vivienda", "valor": 250000, "unidad": "€", "min": 0, "paso": 5000},
            {"id": "entrada", "etiqueta": "Entrada", "valor": 20, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "gcompra", "etiqueta": "Impuestos y gastos de compra", "valor": 10, "unidad": "%", "min": 0, "paso": 0.5, "ayuda": "ITP o IVA, notaría, registro y gestoría. En España suelen ser entre el 8 % y el 13 %."},
            {"id": "interes", "etiqueta": "Interés de la hipoteca", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "plazo", "etiqueta": "Plazo de la hipoteca", "valor": 30, "unidad": "años", "min": 1, "paso": 1},
            {"id": "gprop", "etiqueta": "Gastos anuales del propietario", "valor": 1, "unidad": "% del precio", "min": 0, "paso": 0.1, "ayuda": "IBI, comunidad, seguro y mantenimiento."},
            {"id": "alquiler", "etiqueta": "Alquiler mensual de una vivienda parecida", "valor": 950, "unidad": "€", "min": 0, "paso": 25},
            {"id": "subida", "etiqueta": "Subida anual del alquiler", "valor": 3, "unidad": "%", "paso": 0.5},
            {"id": "reval", "etiqueta": "Revalorización anual de la vivienda", "valor": 2, "unidad": "%", "paso": 0.5},
            {"id": "rentab", "etiqueta": "Rentabilidad anual de lo que inviertes", "valor": 4, "unidad": "%", "paso": 0.5},
            {"id": "anios", "etiqueta": "Años que vas a vivir allí", "valor": 15, "unidad": "años", "min": 1, "max": 50, "paso": 1},
        ],
        "calculo": r"""
if (!(v.precio > 0)) return "Pon el precio de la vivienda.";
var P = v.precio * (1 - v.entrada / 100), n = Math.round(v.plazo * 12), r = v.interes / 1200;
var cuota = P <= 0 ? 0 : r === 0 ? P / n : P * r / (1 - Math.pow(1 + r, -n));
var cartera = v.precio * (v.entrada + v.gcompra) / 100, saldo = P, alq = v.alquiler, pagadoAlq = 0;
var rm = Math.pow(1 + v.rentab / 100, 1 / 12) - 1, meses = Math.round(v.anios * 12);
for (var m = 1; m <= meses; m++) {
  var c = 0;
  if (m <= n && saldo > 0) { c = cuota; saldo = saldo * (1 + r) - cuota; if (saldo < 0.01) saldo = 0; }
  var comprar = c + v.precio * v.gprop / 1200;
  cartera = cartera * (1 + rm) + comprar - alq;
  pagadoAlq += alq;
  if (m % 12 === 0) alq *= 1 + v.subida / 100;
}
var valor = v.precio * Math.pow(1 + v.reval / 100, v.anios);
var pc = valor - saldo, pa = cartera, d = pc - pa;
return [["Sale mejor", d >= 0 ? "Comprar, por " + Math.round(d).toLocaleString("es-ES") + " €" : "Alquilar, por " + Math.round(-d).toLocaleString("es-ES") + " €", "texto"],
  ["Patrimonio si compras", pc, "eur0"], ["Patrimonio si alquilas e inviertes", pa, "eur0"],
  ["Cuota de la hipoteca", cuota, "eur"], ["Alquiler total pagado", pagadoAlq, "eur0"], ["Deuda pendiente al final", saldo, "eur0"]];
""",
        "explicacion": """
<h2>Cómo hacemos la comparación</h2>
<p>Partimos de la misma situación para los dos casos:</p>
<ul>
<li><strong>Si compras</strong>, pagas la entrada y los gastos de compra, la cuota de la hipoteca y los gastos anuales del propietario. Al final tienes la vivienda revalorizada menos lo que aún debas al banco.</li>
<li><strong>Si alquilas</strong>, inviertes el dinero de la entrada y los gastos. Cada mes, si comprar te costaría más que el alquiler, inviertes la diferencia; si te costaría menos, la sacas de la inversión. Al final tienes lo acumulado.</li>
</ul>
<code class="formula">Comprar: valor de la vivienda − deuda pendiente · Alquilar: inversión acumulada</code>
<p>Es una estimación antes de impuestos y sin los gastos de una posible venta. Las variables que más cambian el resultado son los años que vas a quedarte, la revalorización de la vivienda y la rentabilidad de la inversión: prueba escenarios prudentes.</p>
""",
        "faq": [
            ("¿A partir de cuántos años compensa comprar?", "Depende de los precios de tu zona, pero como los gastos de compra se pagan al principio, comprar suele compensar solo si vas a quedarte bastantes años. Cambia el campo de años para ver dónde está el punto de equilibrio en tu caso."),
            ("¿Por qué se cuenta la inversión del inquilino?", "Porque el dinero de la entrada no desaparece si alquilas: puede invertirse. Si no lo invirtieras, pon una rentabilidad del 0 %."),
        ],
        "relacionadas": ["hipoteca", "rentabilidad-alquiler", "interes-compuesto"],
    },
    {
        "slug": "plan-pensiones-ahorro-fiscal",
        "titulo": "Calculadora de ahorro fiscal del plan de pensiones",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto te ahorras en el IRPF por aportar a un plan de pensiones según tu sueldo, con los límites de aportación vigentes.",
        "palabras": ["plan de pensiones", "desgravar", "irpf", "ahorro fiscal", "aportacion", "reduccion base imponible"],
        "intro": "Pon tu sueldo bruto y lo que quieres aportar. Te decimos cuánto IRPF dejarías de pagar este año.",
        "campos": [
            {"id": "bruto", "etiqueta": "Sueldo bruto anual", "valor": 40000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "aport", "etiqueta": "Aportación al plan este año", "valor": 1500, "unidad": "€", "min": 0, "paso": 100},
            {"id": "plan", "etiqueta": "Tipo de plan", "tipo": "opciones", "valor": 1500,
             "opciones": [(1500, "Plan individual (límite 1.500 €)"), (10000, "Plan de empleo o de autónomos (límite conjunto 10.000 €)")]},
        ],
        "calculo": r"""
if (!(v.bruto > 0)) return "Pon tu sueldo bruto anual.";
var rnt = v.bruto - Math.min(v.bruto, 61214.40) * 0.065;
var red = rnt <= 14852 ? 7302 : rnt <= 17673.52 ? 7302 - 1.75 * (rnt - 14852) : rnt < 19747.5 ? 2364.34 - 1.14 * (rnt - 17673.52) : 0;
var base = Math.max(0, rnt - Math.min(2000, rnt) - red);
var esc = function (x) {
  var t = [[0, 0.19], [12450, 0.24], [20200, 0.30], [35200, 0.37], [60000, 0.45], [300000, 0.47]], c = 0;
  for (var i = 0; i < t.length; i++) { var hasta = i + 1 < t.length ? t[i + 1][0] : Infinity; if (x > t[i][0]) c += (Math.min(x, hasta) - t[i][0]) * t[i][1]; }
  return c;
};
var cuota = function (b) { return Math.max(0, esc(b) - esc(5550)); };
var deducible = Math.min(v.aport, v.plan, 0.3 * rnt, base);
var ahorro = cuota(base) - cuota(base - deducible);
return [["Ahorro en el IRPF", ahorro, "eur"], ["Aportación que reduce la base", deducible, "eur"], ["Ahorro por cada 100 € aportados", deducible > 0 ? ahorro / deducible * 100 : 0, "eur"], ["Base liquidable aproximada", base, "eur0"]];
""",
        "explicacion": """
<h2>Cómo desgrava un plan de pensiones</h2>
<p>Lo que aportas a un plan de pensiones se resta de tu base imponible general del IRPF (artículo 51 y 52 de la Ley del IRPF). El ahorro es el impuesto que dejas de pagar por esa parte de la base, así que depende de tu <strong>tipo marginal</strong>: cuanto más ganas, más ahorras por cada euro aportado.</p>
<p><strong>Límites:</strong> la reducción no puede superar el 30 % de tus rendimientos netos del trabajo y de actividades económicas, ni 1.500 € al año en planes individuales. Ese límite sube en 8.500 € para las contribuciones de la empresa a planes de empleo y para los planes de autónomos, hasta 10.000 € en total. Fuente: Agencia Tributaria, Manual práctico de Renta (reducciones por aportaciones a sistemas de previsión social).</p>
<code class="formula">Ahorro = impuesto sin aportar − impuesto restando la aportación de la base</code>
<p>Estimamos la base a partir del sueldo con los mismos pasos que el cálculo de retenciones y usamos la escala general, que combina la parte estatal y una escala autonómica media. Tu comunidad puede tener tipos algo distintos. Además, el ahorro no es gratis: cuando rescates el plan, lo que cobres tributará como rendimiento del trabajo.</p>
""",
        "faq": [
            ("¿Cuándo se nota el ahorro?", "En la declaración de la renta del año siguiente: te sale menos a pagar o más a devolver."),
            ("¿Merece la pena con un sueldo bajo?", "Menos. Con un tipo marginal del 19 % o del 24 % el ahorro es pequeño, y al rescatar el plan podrías tributar a un tipo parecido o mayor."),
            ("¿Puedo aportar más de 1.500 €?", "Puedes, pero lo que pase de 1.500 € en un plan individual no desgrava. Solo la parte que no puedas reducir por falta de base o por el límite del 30 % se puede aplicar en los cinco años siguientes."),
        ],
        "relacionadas": ["interes-compuesto", "independencia-financiera", "sueldo-neto-espana"],
    },
{
        "slug": "interes-plazo-fijo",
        "titulo": "Calculadora de intereses de un depósito a plazo fijo",
        "titulo_seo": "Intereses de un depósito a plazo fijo según la TAE y el plazo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto te da un depósito o plazo fijo según la TAE y los meses, con la retención del 19 % a cuenta del IRPF y lo que cobras neto.",
        "palabras": ["deposito", "plazo fijo", "intereses deposito", "tae", "retencion 19", "cuenta remunerada", "ahorro", "rentabilidad"],
        "intro": "Escribe cuánto dinero metes, la TAE que te ofrece el banco y el plazo en meses.",
        "campos": [
            {"id": "cap", "etiqueta": "Dinero que depositas", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "tae", "etiqueta": "TAE", "valor": 2.5, "min": 0, "paso": 0.05, "unidad": "%"},
            {"id": "meses", "etiqueta": "Plazo", "valor": 12, "min": 1, "paso": 1, "unidad": "meses"},
            {"id": "ret", "etiqueta": "Retención", "tipo": "opciones", "valor": 19, "opciones": [(19, "19 % (España, a cuenta del IRPF)"), (0, "Sin retención")]},
        ],
        "calculo": r"""
if (v.meses <= 0) return "El plazo tiene que ser de al menos un mes.";
var bruto = v.cap * (Math.pow(1 + v.tae / 100, v.meses / 12) - 1), ret = bruto * v.ret / 100;
return [["Intereses brutos", bruto, "eur"], ["Retención", ret, "eur"], ["Intereses netos", bruto - ret, "eur"], ["Total al vencimiento (neto)", v.cap + bruto - ret, "eur"], ["Intereses netos al mes", (bruto - ret) / v.meses, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calculan los intereses</h2>
<p>La TAE (tasa anual equivalente) ya incluye el efecto de la capitalización, así que sirve para calcular directamente lo que gana el depósito en cualquier plazo:</p>
<code class="formula">intereses = capital × ((1 + TAE)<sup>meses / 12</sup> − 1)</code>
<p>Por ejemplo, 10.000 € a un año con una TAE del 2,5 % generan 250 € brutos. En España el banco retiene el <strong>19 %</strong> a cuenta del IRPF (47,50 €), así que cobras 202,50 €. Esa retención no es lo que pagas al final: en la declaración de la renta los intereses tributan en la base del ahorro (del 19 % al 30 %, según la cantidad total de rendimientos del ahorro) y se descuenta lo ya retenido.</p>
<p>Con plazos de menos de un año, la TAE se aplica de forma proporcional en el tiempo: un depósito a 6 meses al 2,5 % TAE da algo menos de 125 €.</p>
<p>Fuente: Agencia Tributaria, tipo de retención del 19 % sobre rendimientos del capital mobiliario (artículo 101 de la Ley del IRPF), vigente en 2026.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre TIN y TAE en un depósito?", "El TIN es el interés nominal; la TAE añade el efecto de cobrar los intereses varias veces al año. Si los intereses se pagan solo al vencimiento de un depósito a un año, ambos coinciden."),
            ("¿Los depósitos están garantizados?", "En España, el Fondo de Garantía de Depósitos cubre hasta 100.000 € por titular y entidad."),
            ("¿Puedo sacar el dinero antes de tiempo?", "Depende del depósito: muchos lo permiten con una penalización que reduce los intereses; otros no permiten cancelarlo."),
        ],
        "relacionadas": ["interes-compuesto", "interes-simple", "inflacion", "ahorro-objetivo"],
    },
    {
        "slug": "regla-50-30-20",
        "titulo": "Calculadora de la regla 50/30/20 para repartir el sueldo",
        "titulo_seo": "Regla 50/30/20: cuánto gastar en necesidades, caprichos y ahorro",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Reparte tu sueldo neto con la regla 50/30/20: cuánto dedicar a gastos fijos, a caprichos y al ahorro cada mes y al año.",
        "palabras": ["regla 50 30 20", "presupuesto", "repartir sueldo", "ahorro mensual", "gastos fijos", "finanzas personales", "cuanto ahorrar"],
        "intro": "Escribe lo que cobras neto al mes. Si quieres, ajusta los porcentajes a tu caso (por ejemplo, 60/20/20 si vives en una ciudad cara).",
        "campos": [
            {"id": "neto", "etiqueta": "Sueldo neto mensual", "valor": 1800, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "pn", "etiqueta": "Necesidades", "valor": 50, "min": 0, "max": 100, "paso": 1, "unidad": "%"},
            {"id": "pd", "etiqueta": "Caprichos y ocio", "valor": 30, "min": 0, "max": 100, "paso": 1, "unidad": "%"},
            {"id": "pa", "etiqueta": "Ahorro y deudas", "valor": 20, "min": 0, "max": 100, "paso": 1, "unidad": "%"},
        ],
        "calculo": r"""
var s = v.pn + v.pd + v.pa;
if (Math.abs(s - 100) > 0.001) return "Los tres porcentajes tienen que sumar 100 (ahora suman " + s + ").";
return [["Necesidades (" + v.pn + " %)", v.neto * v.pn / 100, "eur"], ["Caprichos y ocio (" + v.pd + " %)", v.neto * v.pd / 100, "eur"], ["Ahorro y deudas (" + v.pa + " %)", v.neto * v.pa / 100, "eur"], ["Ahorro en un año", v.neto * v.pa / 100 * 12, "eur"], ["Ahorro en 5 años (sin intereses)", v.neto * v.pa / 100 * 60, "eur"]];
""",
        "explicacion": """
<h2>Cómo funciona la regla 50/30/20</h2>
<p>Es una forma sencilla de organizar el dinero que entra cada mes. Se parte del sueldo <strong>neto</strong> (lo que llega a la cuenta) y se reparte en tres bloques:</p>
<ul>
<li><strong>50 % para necesidades</strong>: alquiler o hipoteca, luz, agua, comida, transporte, seguros y las cuotas mínimas que no puedes dejar de pagar.</li>
<li><strong>30 % para caprichos</strong>: restaurantes, viajes, ropa que no necesitas, suscripciones, ocio.</li>
<li><strong>20 % para ahorro</strong>: fondo de emergencia, inversión, plan de pensiones o devolver deudas antes de tiempo.</li>
</ul>
<code class="formula">bloque = sueldo neto × porcentaje / 100</code>
<p>Con 1.800 € netos, serían 900 € para necesidades, 540 € para caprichos y 360 € para ahorrar, es decir, 4.320 € al año.</p>
<p>No es una ley fija: si el alquiler se lleva más de la mitad del sueldo, prueba con 60/20/20 o 70/10/20, pero intenta no bajar del 10 % de ahorro. Lo importante es apartar el ahorro al principio de mes, no esperar a ver qué sobra.</p>
""",
        "faq": [
            ("¿El 50/30/20 se calcula sobre el sueldo bruto o el neto?", "Sobre el neto, lo que cobras de verdad después de impuestos y cotizaciones."),
            ("¿Y si mis gastos fijos pasan del 50 %?", "Ajusta los porcentajes: reduce primero los caprichos y mantén al menos un 10 % de ahorro. A medio plazo, revisa los gastos fijos más grandes, como la vivienda o el coche."),
            ("¿Las deudas van en necesidades o en ahorro?", "La cuota mínima obligatoria va en necesidades. Lo que pagues de más para quitarte la deuda antes cuenta como ahorro."),
        ],
        "relacionadas": ["ahorro-objetivo", "interes-compuesto", "independencia-financiera", "sueldo-neto-espana"],
    },
    {
        "slug": "ahorro-mensual-jubilacion",
        "titulo": "Cuánto ahorrar al mes para la jubilación",
        "titulo_seo": "¿Cuánto tengo que ahorrar al mes para jubilarme? Calculadora",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto ahorrar cada mes para reunir un capital al jubilarte, según tu edad, lo que ya tienes, la rentabilidad y la inflación.",
        "palabras": ["ahorro jubilacion", "cuanto ahorrar al mes", "ahorrar para jubilarse", "capital jubilacion", "complementar pension", "inversion mensual", "plan de ahorro"],
        "intro": "Escribe tu edad, cuándo te quieres jubilar y el capital que te gustaría tener, en euros de hoy.",
        "campos": [
            {"id": "edad", "etiqueta": "Tu edad actual", "valor": 35, "unidad": "años", "min": 0, "paso": 1},
            {"id": "jub", "etiqueta": "Edad a la que te quieres jubilar", "valor": 67, "unidad": "años", "min": 1, "paso": 1},
            {"id": "obj", "etiqueta": "Capital que quieres tener (en euros de hoy)", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "ya", "etiqueta": "Lo que ya tienes ahorrado para esto", "valor": 10000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "rent", "etiqueta": "Rentabilidad anual esperada", "valor": 5, "unidad": "%", "paso": 0.1, "ayuda": "Una cartera indexada mixta o de renta variable ha rendido históricamente más que un depósito, pero sin garantía."},
            {"id": "inf", "etiqueta": "Inflación anual prevista", "valor": 2, "unidad": "%", "paso": 0.1, "ayuda": "Pon 0 si el capital objetivo ya está en euros del futuro."},
        ],
        "calculo": r"""
var anios = v.jub - v.edad;
if (!(anios > 0)) return "La edad de jubilación tiene que ser mayor que tu edad actual.";
if (!(v.obj > 0)) return "Escribe el capital que quieres tener.";
var n = Math.round(anios * 12), r = Math.pow(1 + v.rent / 100, 1 / 12) - 1;
var objN = v.obj * Math.pow(1 + v.inf / 100, anios);
var crece = Math.pow(1 + r, n), fvYa = v.ya * crece, falta = objN - fvYa;
var res = [];
if (falta <= 0) {
  res.push(["Ahorro mensual necesario", 0, "eur"]);
  res.push(["Aviso", "Con lo que ya tienes y esa rentabilidad llegarías al objetivo sin aportar más.", "texto"]);
} else {
  var cuota = r === 0 ? falta / n : falta * r / (crece - 1);
  res.push(["Ahorro mensual necesario", cuota, "eur"]);
  res.push(["Total que aportarás", cuota * n + v.ya, "eur0"]);
  res.push(["Rentabilidad generada", objN - cuota * n - v.ya, "eur0"]);
}
res.push(["Capital objetivo en euros del futuro", objN, "eur0"]);
res.push(["Años que quedan", anios, "anios"]);
res.push(["Lo que ya tienes valdrá", fvYa, "eur0"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula el ahorro mensual</h2>
<p>La calculadora busca la aportación mensual fija que, junto con lo que ya tienes ahorrado y la rentabilidad de la inversión, te permite llegar al capital objetivo el día que te jubilas.</p>
<ol>
<li>Pasa el objetivo a euros del futuro con la inflación: <code>objetivo × (1 + inflación)<sup>años</sup></code>. Así, 200.000 € de hoy a 32 años vista con un 2 % de inflación son unos 377.000 €.</li>
<li>Calcula cuánto valdrá lo que ya tienes: <code>ahorrado × (1 + rentabilidad)<sup>años</sup></code>.</li>
<li>Lo que falta se cubre con aportaciones mensuales (fórmula del valor futuro de una renta):</li>
</ol>
<code class="formula">aportación = falta × r / ((1 + r)<sup>n</sup> − 1)</code>
<p>donde r es la rentabilidad mensual equivalente y n el número de meses.</p>
<p>La rentabilidad es neta de comisiones y antes de impuestos. Es una estimación: los mercados no rinden lo mismo cada año y cuanto más tarde empieces, más tendrás que aportar cada mes.</p>
""",
        "faq": [
            ("¿Cuánto tengo que ahorrar al mes para tener 100.000 € en 20 años?", "Al 5 % anual y sin inflación, unos 246 € al mes; sin rentabilidad, 417 €."),
            ("¿Por qué se tiene en cuenta la inflación?", "Porque 200.000 € dentro de 30 años comprarán bastante menos que hoy. Si pones 0, el objetivo se toma tal cual."),
            ("¿Qué rentabilidad es realista?", "Depende de dónde inviertas: un depósito da poco y la bolsa, más a largo plazo pero con altibajos. Sé prudente al elegirla."),
        ],
        "relacionadas": ["ahorro-objetivo", "interes-compuesto", "plan-pensiones-ahorro-fiscal", "independencia-financiera"],
    },
    {
        "slug": "crecimiento-anual-cagr",
        "titulo": "Calculadora de CAGR (tasa de crecimiento anual compuesta)",
        "titulo_seo": "CAGR: tasa de crecimiento anual compuesta de una inversión o unas ventas",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la tasa de crecimiento anual compuesta (CAGR o TACC) entre un valor inicial y uno final en varios años: inversiones, ventas o usuarios.",
        "palabras": ["cagr", "tasa de crecimiento anual compuesta", "tacc", "crecimiento anual", "rentabilidad anualizada", "crecimiento medio anual", "tasa anual equivalente de crecimiento"],
        "intro": "Escribe el valor al principio, el valor al final y los años que han pasado. Sirve para dinero, ventas, usuarios o cualquier cantidad.",
        "campos": [
            {"id": "vi", "etiqueta": "Valor inicial", "valor": 10000, "min": 0, "paso": "any"},
            {"id": "vf", "etiqueta": "Valor final", "valor": 16000, "min": 0, "paso": "any"},
            {"id": "n", "etiqueta": "Años transcurridos", "valor": 5, "min": 0, "paso": "any", "unidad": "años"},
        ],
        "calculo": r"""
if (!(v.vi > 0) || !(v.vf >= 0) || !(v.n > 0)) return "Escribe un valor inicial mayor que 0, un valor final y un número de años mayor que 0.";
var c = Math.pow(v.vf / v.vi, 1 / v.n) - 1;
var r = [["CAGR (crecimiento anual compuesto)", c * 100, "pct"], ["Crecimiento total", (v.vf / v.vi - 1) * 100, "pct"], ["Media simple anual (sin componer)", (v.vf / v.vi - 1) / v.n * 100, "pct"]];
if (c > 0) r.push(["Años para duplicar a este ritmo", Math.log(2) / Math.log(1 + c), "anios"]);
r.push(["Valor dentro de un año más a este ritmo", v.vf * (1 + c), "num"]);
return r;
""",
        "explicacion": """
<h2>Qué es la CAGR</h2>
<p>La CAGR (<em>compound annual growth rate</em>), o TACC en español, es el porcentaje fijo que tendría que crecer algo cada año, con interés compuesto, para pasar del valor inicial al final en ese tiempo. Suaviza los altibajos y permite comparar inversiones o negocios de distinta duración.</p>
<code class="formula">CAGR = (valor final / valor inicial)^(1 / años) − 1</code>
<p>Ejemplo: una inversión de 10.000 € que vale 16.000 € a los 5 años ha crecido un 60 % en total. La CAGR es (16.000 / 10.000)^(1/5) − 1 = 1,6^0,2 − 1 = <strong>9,86 % anual</strong>. La media simple (60 % / 5 = 12 %) exagera el crecimiento porque no tiene en cuenta que cada año se crece sobre lo ganado antes.</p>
<p>La CAGR no dice nada de la volatilidad: dos inversiones con la misma CAGR pueden haber tenido caminos muy distintos. Tampoco tiene en cuenta aportaciones o retiradas intermedias.</p>
""",
        "faq": [
            ("¿Puedo usar meses?", "Sí: escribe los años con decimales. 18 meses son 1,5 años."),
            ("¿Puede ser negativa?", "Sí: si el valor final es menor que el inicial, la CAGR es negativa e indica cuánto se ha perdido de media cada año."),
            ("¿Es lo mismo que la rentabilidad anualizada?", "Sí, para una inversión sin aportaciones intermedias la CAGR es su rentabilidad anualizada."),
        ],
        "relacionadas": ["interes-compuesto", "rentabilidad-inversion", "regla-del-72", "variacion-porcentual"],
    },
    {
        "slug": "tasa-de-ahorro",
        "titulo": "Calculadora de tasa de ahorro",
        "titulo_seo": "Tasa de ahorro: qué porcentaje de tu sueldo ahorras y cuánto tendrás",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula qué porcentaje de tus ingresos ahorras al mes, cuánto juntarás en un año y en varios años, y cuántos meses de gastos cubre.",
        "palabras": ["tasa de ahorro", "porcentaje de ahorro", "cuanto ahorro", "cuanto deberia ahorrar", "ahorro mensual", "ahorrar del sueldo", "fondo de emergencia"],
        "intro": "Escribe lo que ingresas al mes después de impuestos y lo que consigues ahorrar. Si inviertes el ahorro, añade una rentabilidad; si no, deja un 0.",
        "campos": [
            {"id": "ing", "etiqueta": "Ingresos netos al mes", "valor": 2000, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "ah", "etiqueta": "Ahorro al mes", "valor": 300, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "anios", "etiqueta": "Años ahorrando", "valor": 10, "min": 1, "paso": 1, "unidad": "años"},
            {"id": "rent", "etiqueta": "Rentabilidad anual del ahorro", "valor": 0, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.ing > 0)) return "Escribe tus ingresos netos al mes.";
if (!(v.ah >= 0) || v.ah > v.ing) return "El ahorro tiene que estar entre 0 y tus ingresos.";
var gasto = v.ing - v.ah, n = Math.round(v.anios * 12), i = (v.rent || 0) / 100 / 12;
var fin = i > 0 ? v.ah * (Math.pow(1 + i, n) - 1) / i : v.ah * n;
var r = [["Tasa de ahorro", v.ah / v.ing * 100, "pct"], ["Gasto al mes", gasto, "eur"], ["Ahorro en un año", v.ah * 12, "eur"], ["Ahorro acumulado en " + v.anios + " años", fin, "eur"]];
if (i > 0) r.push(["De eso, intereses", fin - v.ah * n, "eur"]);
r.push(["Meses de gastos que cubre un año de ahorro", gasto > 0 ? v.ah * 12 / gasto : 0, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la tasa de ahorro</h2>
<p>La tasa de ahorro es la parte de tus ingresos netos que no gastas:</p>
<code class="formula">tasa de ahorro = ahorro mensual / ingresos netos mensuales × 100</code>
<p>Ejemplo: si ingresas 2.000 € al mes y ahorras 300 €, tu tasa de ahorro es del <strong>15 %</strong>. En un año juntas 3.600 € y en 10 años, sin contar intereses, 36.000 €. Como gastas 1.700 € al mes, un año de ahorro cubre algo más de 2 meses de gastos.</p>
<p>Si indicas una rentabilidad, el acumulado se calcula con interés compuesto mensual sobre cada aportación. Es una estimación: las rentabilidades reales varían y no están garantizadas, y no se descuentan impuestos ni inflación.</p>
<p>Una referencia muy usada es la regla 50/30/20, que propone ahorrar al menos el 20 % de los ingresos. Cuanto mayor sea la tasa, antes llegarás a un colchón de emergencia o a la independencia financiera.</p>
""",
        "faq": [
            ("¿Qué tasa de ahorro es buena?", "Como referencia orientativa, a partir de un 10-20 % ya es un buen ritmo; lo importante es que sea constante."),
            ("¿Cuento lo que meto en el plan de pensiones?", "Sí: todo lo que apartas para el futuro, en cuentas, fondos o planes, cuenta como ahorro."),
            ("¿Uso el sueldo bruto o el neto?", "El neto: lo que realmente entra en tu cuenta cada mes."),
        ],
        "relacionadas": ["regla-50-30-20", "ahorro-objetivo", "interes-compuesto", "independencia-financiera"],
    },
{
        "slug": "valor-actual-neto-van",
        "titulo": "Calculadora del VAN y la TIR de una inversión",
        "titulo_seo": "Calcular el VAN y la TIR de una inversión con sus flujos de caja",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el valor actual neto (VAN), la tasa interna de rentabilidad (TIR) y el plazo de recuperación de una inversión a partir de sus flujos de caja.",
        "palabras": ["van", "tir", "valor actual neto", "tasa interna de retorno", "tasa interna de rentabilidad", "flujos de caja", "payback", "evaluar inversion"],
        "intro": "Escribe lo que inviertes al principio, la tasa de descuento (la rentabilidad que exiges o el coste de financiarte) y el dinero neto que genera la inversión cada año, separado por espacios o punto y coma.",
        "campos": [
            {"id": "i0", "etiqueta": "Inversión inicial", "valor": 10000, "min": 0, "unidad": "€"},
            {"id": "k", "etiqueta": "Tasa de descuento", "valor": 5, "unidad": "%", "paso": "any"},
            {"id": "flujos", "etiqueta": "Flujos de caja de cada año (€)", "tipo": "texto", "valor": "3000; 4000; 5000", "ejemplo": "Por ejemplo: 3000; 4000; 5000 (año 1; año 2; año 3)"},
        ],
        "calculo": r"""
var trozos = String(v.flujos || "").replace(/€/g, " ").trim().split(/[\s;]+/), F = [];
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i];
  if (t === "") continue;
  if (/^[-+]?\d{1,3}(\.\d{3})+(,\d+)?$/.test(t)) t = t.replace(/\./g, "");
  var n = Number(t.replace(",", "."));
  if (!isFinite(n)) return "No entiendo «" + trozos[i] + "». Escribe los flujos de cada año separados por punto y coma.";
  F.push(n);
}
if (F.length === 0) return "Escribe el flujo de caja de al menos un año.";
if (!(v.i0 >= 0)) return "Escribe la inversión inicial.";
var k = v.k / 100;
if (!(k > -1)) return "La tasa de descuento tiene que ser mayor que −100 %.";
var van = function (r) { return F.reduce(function (a, x, t) { return a + x / Math.pow(1 + r, t + 1); }, -v.i0); };
var V = van(k);
var e = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €"; };
var tir = null, lo = -0.9999, hi = 100;
if (van(lo) * van(hi) < 0) {
  for (var it = 0; it < 300; it++) { var mid = (lo + hi) / 2; if (van(lo) * van(mid) <= 0) hi = mid; else lo = mid; }
  tir = (lo + hi) / 2;
}
var acum = -v.i0, rec = null;
for (var j = 0; j < F.length; j++) {
  if (acum < 0 && acum + F[j] >= 0 && F[j] > 0) { rec = j + (-acum) / F[j]; break; }
  acum += F[j];
}
if (v.i0 === 0) rec = 0;
return [["VAN (valor actual neto)", e(V), "texto"],
  ["Decisión", V > 0 ? "Conviene: gana más que la tasa exigida" : V < 0 ? "No conviene a esa tasa de descuento" : "Indiferente: rinde justo la tasa exigida", "texto"],
  ["TIR (tasa interna de rentabilidad)", tir === null ? "No se puede calcular con estos flujos" : (tir * 100).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " %", "texto"],
  ["Plazo de recuperación (sin descontar)", rec === null ? "No se recupera en el plazo indicado" : rec.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " años", "texto"],
  ["Suma de flujos sin descontar", e(F.reduce(function (a, b) { return a + b; }, 0) - v.i0), "texto"]];
""",
        "explicacion": """
<h2>Qué son el VAN y la TIR</h2>
<p>El <strong>valor actual neto (VAN)</strong> trae a hoy todo el dinero que generará una inversión, descontándolo con la rentabilidad que le exiges, y le resta lo que inviertes al principio:</p>
<code class="formula">VAN = −I₀ + F₁ ÷ (1 + k) + F₂ ÷ (1 + k)² + … + Fₙ ÷ (1 + k)ⁿ</code>
<p>donde I₀ es la inversión inicial, F₁…Fₙ los flujos netos de cada año y k la tasa de descuento. Si el VAN es positivo, la inversión rinde más que esa tasa; si es negativo, menos.</p>
<p>La <strong>tasa interna de rentabilidad (TIR)</strong> es la tasa de descuento que hace el VAN igual a cero: la rentabilidad anual de la propia inversión. Se calcula por tanteo, como hace la calculadora.</p>
<p>Ejemplo: invertir 10.000 € para recibir 3.000, 4.000 y 5.000 € en tres años, con una tasa del 5 %, da un VAN de 2.857,14 + 3.628,12 + 4.319,19 − 10.000 = <strong>804,45 €</strong>, y una TIR del 8,9 %.</p>
<p>El <strong>plazo de recuperación</strong> (payback) es el tiempo que tardas en recuperar la inversión sumando los flujos sin descontar. Si un año hay pérdidas, escribe el flujo en negativo. Con flujos que cambian de signo varias veces, la TIR puede no ser única.</p>
""",
        "faq": [
            ("¿Qué tasa de descuento pongo?", "La rentabilidad que podrías obtener con una alternativa de riesgo parecido, o lo que te cuesta financiarte. Para proyectos con riesgo se usan tasas más altas."),
            ("¿Qué es mejor, el VAN o la TIR?", "Para decidir entre proyectos de distinto tamaño manda el VAN, porque mide euros ganados. La TIR es útil para comparar con la rentabilidad que exiges."),
            ("¿Cómo pongo un año con pérdidas?", "Con el signo menos delante: por ejemplo, 3000; -500; 5000."),
        ],
        "relacionadas": ["rentabilidad-inversion", "interes-compuesto", "crecimiento-anual-cagr", "inflacion"],
    },
    {
        "slug": "interes-anual-a-mensual",
        "titulo": "Conversor de interés anual a mensual (TIN, TAE y tipo mensual)",
        "titulo_seo": "Pasar un tipo de interés anual a mensual (nominal y efectivo) y al revés",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Convierte un tipo de interés anual (TIN o TAE) en mensual, trimestral, semestral o diario, y al revés, con el interés nominal y el efectivo.",
        "palabras": ["interes anual a mensual", "tipo mensual", "tin a tae", "tae a tin", "interes efectivo", "interes nominal", "tasa mensual", "interes trimestral"],
        "intro": "Escribe el tipo de interés, di si es nominal anual (TIN), efectivo anual (TAE) o el de cada periodo, y elige cada cuánto se pagan o se cobran los intereses.",
        "campos": [
            {"id": "x", "etiqueta": "Tipo de interés", "valor": 6, "unidad": "%", "paso": "any"},
            {"id": "es", "etiqueta": "Ese tipo es", "tipo": "opciones", "valor": "tin", "opciones": [("tin", "Nominal anual (TIN)"), ("tae", "Efectivo anual (TAE)"), ("per", "El de cada periodo (por ejemplo, mensual)")]},
            {"id": "m", "etiqueta": "Los intereses se liquidan", "tipo": "opciones", "valor": "12", "opciones": [("12", "Cada mes"), ("4", "Cada trimestre"), ("2", "Cada semestre"), ("365", "Cada día")]},
        ],
        "calculo": r"""
var m = Number(v.m), x = v.x / 100, ip;
if (v.es === "tin") ip = x / m;
else if (v.es === "tae") { if (!(x > -1)) return "La TAE tiene que ser mayor que −100 %."; ip = Math.pow(1 + x, 1 / m) - 1; }
else ip = x;
if (!(ip > -1)) return "El tipo de cada periodo tiene que ser mayor que −100 %.";
var nom = { 12: "mensual", 4: "trimestral", 2: "semestral", 365: "diario" }[m];
var p = function (y) { return (y * 100).toLocaleString("es-ES", { maximumFractionDigits: 4 }) + " %"; };
return [["Tipo " + nom, p(ip), "texto"], ["TIN (nominal anual)", p(ip * m), "texto"], ["TAE (efectivo anual)", p(Math.pow(1 + ip, m) - 1), "texto"],
  ["Tipo " + nom + " si dividieras sin más la TAE", p((Math.pow(1 + ip, m) - 1) / m), "texto"]];
""",
        "explicacion": """
<h2>Cómo pasar un interés anual a mensual</h2>
<p>Hay dos formas de expresar un tipo anual, y por eso la conversión depende de cuál tengas:</p>
<ul>
<li>El <strong>TIN</strong> (tipo de interés nominal) es el que pone el contrato. El tipo de cada periodo es simplemente el TIN dividido entre el número de periodos del año.</li>
<li>La <strong>TAE</strong> (tasa anual equivalente) tiene en cuenta que los intereses de cada periodo también generan intereses. Para pasarla a mensual hay que usar una raíz, no una división.</li>
</ul>
<code class="formula">mensual = TIN ÷ 12 · TAE = (1 + mensual)¹² − 1 · mensual = (1 + TAE)^(1/12) − 1</code>
<p>Ejemplo: un préstamo al 6 % TIN con cuotas mensuales tiene un tipo mensual del 0,5 % y una TAE de (1,005)¹² − 1 = <strong>6,1678 %</strong>. Si lo que conoces es una TAE del 6 %, el tipo mensual es 0,4868 %, un poco menos que 6 ÷ 12.</p>
<p>Esta TAE solo incluye el efecto de capitalizar los intereses. La TAE de un préstamo real también suma comisiones y algunos gastos, por eso suele ser algo mayor.</p>
""",
        "faq": [
            ("¿El interés mensual es el anual entre 12?", "Solo si el anual es nominal (TIN). Si es una TAE o una rentabilidad efectiva, hay que hacer la raíz duodécima: (1 + TAE)^(1/12) − 1."),
            ("¿Qué TAE tiene un 1 % mensual?", "(1,01)¹² − 1 = 12,68 %, no un 12 %."),
            ("¿Qué tipo uso para calcular una cuota?", "El TIN dividido entre 12, que es el que aplican los bancos para calcular las cuotas mensuales."),
        ],
        "relacionadas": ["tae", "interes-compuesto", "cuadro-amortizacion-prestamo", "interes-plazo-fijo"],
    },
    {
        "slug": "fondo-de-emergencia",
        "titulo": "Calculadora de fondo de emergencia",
        "titulo_seo": "¿Cuánto fondo de emergencia necesito y cuándo lo tendré?",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto dinero deberías tener ahorrado para imprevistos según tus gastos y tu situación laboral, y en cuántos meses lo conseguirás.",
        "palabras": ["fondo de emergencia", "colchon financiero", "cuanto dinero ahorrado para emergencias", "fondo de seguridad", "ahorro para imprevistos", "cuantos meses de gastos ahorrar"],
        "intro": "Escribe tus gastos imprescindibles al mes (vivienda, comida, facturas, transporte, deudas), tu situación y lo que ya tienes ahorrado.",
        "campos": [
            {"id": "g", "etiqueta": "Gastos imprescindibles al mes", "valor": 1400, "unidad": "€", "min": 0, "paso": 50},
            {"id": "sit", "etiqueta": "Situación laboral", "tipo": "opciones", "valor": "fijo", "opciones": [("func", "Funcionario o empleo muy estable"), ("fijo", "Contrato indefinido"), ("temp", "Contrato temporal o fijo discontinuo"), ("auto", "Autónomo o ingresos variables")]},
            {"id": "ing", "etiqueta": "Sueldos en casa", "tipo": "opciones", "valor": "uno", "opciones": [("uno", "Un sueldo"), ("dos", "Dos sueldos o más")]},
            {"id": "dep", "etiqueta": "Hijos u otras personas a tu cargo", "valor": 0, "min": 0, "paso": 1},
            {"id": "ya", "etiqueta": "Ya tienes ahorrado", "valor": 2000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "ah", "etiqueta": "Puedes ahorrar al mes", "valor": 250, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
if (!(v.g > 0)) return "Escribe tus gastos imprescindibles al mes.";
var meses = { func: 3, fijo: 4, temp: 6, auto: 9 }[v.sit];
if (v.ing === "uno") meses += 1;
if (v.dep > 0) meses += 1;
meses = Math.min(meses, 12);
var obj = v.g * meses, falta = Math.max(0, obj - v.ya);
var r = [["Fondo de emergencia recomendado", obj, "eur0"], ["Equivale a", meses + " meses de gastos imprescindibles", "texto"], ["Te falta por ahorrar", falta, "eur0"]];
if (falta === 0) { r.push(["Veredicto", "Ya tienes tu fondo completo. Lo que ahorres de más puedes destinarlo a otros objetivos o a invertir", "texto"]); r.push(["Meses de gastos que cubres ahora", v.ya / v.g, "num"]); return r; }
if (!(v.ah > 0)) { r.push(["Veredicto", "Sin ahorrar nada al mes no llegarás al objetivo: intenta apartar aunque sea una cantidad pequeña", "texto"]); return r; }
var n = Math.ceil(falta / v.ah);
var hoy = new Date(); var fin = new Date(hoy.getFullYear(), hoy.getMonth() + n, 1);
var mesesTxt = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
r.push(["Lo tendrás en", n + (n === 1 ? " mes" : " meses") + " (hacia " + mesesTxt[fin.getMonth()] + " de " + fin.getFullYear() + ")", "texto"]);
r.push(["Meses de gastos que cubres ahora", v.ya / v.g, "num"]);
r.push(["Veredicto", v.ya >= v.g * 3 ? "Vas bien: ya cubres lo básico" : v.ya >= v.g ? "Tienes un primer colchón; sigue hasta completar el fondo" : "Prioridad: llega primero a un mes de gastos (" + Math.round(v.g).toLocaleString("es-ES") + " €)", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cuánto debe tener un fondo de emergencia</h2>
<p>El fondo de emergencia es el dinero apartado para imprevistos: perder el trabajo, una avería del coche, una reparación en casa o un gasto médico. Se mide en meses de <strong>gastos imprescindibles</strong> (no de sueldo), porque es lo que necesitarías para seguir adelante sin ingresos:</p>
<code class="formula">fondo = gastos imprescindibles al mes × meses según tu situación</code>
<p>La calculadora parte de 3 meses si tu empleo es muy estable, 4 con contrato indefinido, 6 si es temporal y 9 si eres autónomo, y suma un mes si en casa solo entra un sueldo y otro si tienes personas a tu cargo. Ejemplo: con 1.400 € de gastos, contrato indefinido y un sueldo, el objetivo son 5 meses, es decir, <strong>7.000 €</strong>.</p>
<h2>Dónde guardarlo</h2>
<ul>
<li>En un sitio seguro y del que puedas sacarlo en uno o dos días: una cuenta remunerada o un depósito sin penalización por cancelar.</li>
<li>Separado de la cuenta del día a día, para no gastarlo sin darte cuenta.</li>
<li>No en bolsa ni en productos que puedan bajar justo cuando lo necesites.</li>
</ul>
<p>Si tienes deudas caras, como tarjetas revolving, conviene reunir primero un mes de gastos, después pagar esas deudas y luego completar el fondo.</p>
""",
        "faq": [
            ("¿Cuántos meses de gastos debo ahorrar?", "Lo habitual es entre 3 y 6 meses de gastos imprescindibles; más si eres autónomo, tienes un empleo inestable o solo hay un sueldo en casa."),
            ("¿El fondo de emergencia es lo mismo que el ahorro?", "No: es solo la parte que reservas para imprevistos. Lo que ahorres para unas vacaciones, un coche o la jubilación va aparte."),
            ("¿Qué hago si uso el fondo?", "Vuelve a rellenarlo antes de destinar dinero a otros objetivos."),
        ],
        "relacionadas": ["ahorro-objetivo", "regla-50-30-20", "tasa-de-ahorro", "interes-plazo-fijo"],
    },
    {
        "slug": "reto-ahorro-52-semanas",
        "titulo": "Reto de ahorro de las 52 semanas",
        "titulo_seo": "Reto de ahorro de las 52 semanas: cuánto ahorrarás y cuánto toca cada semana",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto ahorrarás con el reto de las 52 semanas (1 €, 2 €, 3 €…), en versión normal, inversa o con tu propia cantidad, y cuánto toca apartar esta semana.",
        "palabras": ["reto 52 semanas", "reto ahorro", "ahorrar 52 semanas", "reto de ahorro 1378", "metodo ahorro semanal", "reto ahorro inverso", "tabla reto 52 semanas"],
        "intro": "Elige cuánto aumenta lo que apartas cada semana y la versión del reto. Si ya lo has empezado, escribe en qué semana vas.",
        "campos": [
            {"id": "paso", "etiqueta": "Aumento cada semana", "valor": 1, "unidad": "€", "min": 0.01, "paso": 0.5},
            {"id": "ver", "etiqueta": "Versión", "tipo": "opciones", "valor": "normal", "opciones": [("normal", "Normal: de menos a más (1, 2, 3…)"), ("inversa", "Inversa: de más a menos (52, 51, 50…)"), ("fija", "Cantidad fija cada semana (la media)")]},
            {"id": "sem", "etiqueta": "Semana en la que vas", "valor": 1, "min": 1, "max": 52, "paso": 1},
        ],
        "calculo": r"""
if (!(v.paso > 0)) return "Escribe cuánto aumenta cada semana.";
var k = Math.min(52, Math.max(1, Math.round(v.sem)));
var total = v.paso * 52 * 53 / 2, media = total / 52;
var semana = function (n) { return v.ver === "normal" ? v.paso * n : v.ver === "inversa" ? v.paso * (53 - n) : media; };
var llevas = 0; for (var n = 1; n <= k; n++) llevas += semana(n);
var meses = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
for (var n2 = 1; n2 <= 52; n2++) meses[Math.min(11, Math.floor((n2 - 1) / 52 * 12))] += semana(n2);
return [
  ["Ahorro total al acabar las 52 semanas", total, "eur"],
  ["Esta semana (" + k + ") toca apartar", semana(k), "eur"],
  ["Llevarás ahorrado al terminar la semana " + k, llevas, "eur"],
  ["Te faltará por ahorrar", total - llevas, "eur"],
  ["Semana más cara", (v.ver === "fija" ? media : v.paso * 52), "eur"],
  ["Lo que ahorras en enero / en diciembre", meses[0].toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " € / " + meses[11].toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " €", "texto"],
  ["Consejo", v.ver === "normal" ? "La versión inversa es más fácil de terminar: las semanas caras llegan al principio, cuando hay más motivación (pero coinciden con la cuesta de enero)" : v.ver === "inversa" ? "Empiezas con las semanas más caras: si enero se te hace cuesta arriba, puedes empezar en febrero" : "Con una cantidad fija, programa una transferencia automática cada semana", "texto"]
];
""",
        "explicacion": """
<h2>Cómo funciona el reto</h2>
<p>En el reto de las 52 semanas apartas cada semana un poco más que la anterior: 1 € la primera, 2 € la segunda, 3 € la tercera… hasta 52 € la última. Al final del año sumas:</p>
<code class="formula">total = aumento × (1 + 2 + … + 52) = aumento × 52 × 53 ÷ 2 = aumento × 1.378</code>
<p>Con aumentos de 1 € ahorras <strong>1.378 €</strong> en un año; con 2 €, 2.756 €; y con 5 €, 6.890 €.</p>
<h2>Versiones del reto</h2>
<ul>
<li><strong>Normal</strong>: de menos a más. Es fácil empezar, pero las últimas semanas (diciembre, con las fiestas) son las más caras.</li>
<li><strong>Inversa</strong>: de 52 € a 1 €. El esfuerzo está al principio y el final del año es más llevadero.</li>
<li><strong>Fija</strong>: apartas la media (26,50 € con aumentos de 1 €) todas las semanas. Ahorras lo mismo y es lo más fácil de automatizar.</li>
</ul>
<p>Guarda el dinero en una cuenta aparte o una hucha que no abras hasta el final, y apunta cada semana que cumples: tachar casillas ayuda a no abandonar.</p>
""",
        "faq": [
            ("¿Cuánto se ahorra con el reto de las 52 semanas?", "1.378 € si empiezas con 1 € y subes 1 € cada semana."),
            ("¿Cuánto hay que poner en la semana 30?", "30 € en la versión normal (con aumentos de 1 €) y 23 € en la inversa."),
            ("¿Puedo empezar en cualquier momento del año?", "Sí: lo importante son las 52 semanas seguidas, no que empiece en enero."),
        ],
        "relacionadas": ["ahorro-objetivo", "tasa-de-ahorro", "fondo-de-emergencia", "regla-50-30-20"],
    },
    {
        "slug": "periodo-de-recuperacion-inversion",
        "titulo": "Periodo de recuperación de una inversión (payback)",
        "titulo_seo": "Calculadora de payback: en cuántos años recupero una inversión",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el periodo de recuperación (payback) de una inversión: en cuántos años y meses la recuperas con sus flujos de caja, simple y descontado.",
        "palabras": ["payback", "periodo de recuperacion", "plazo de recuperacion", "recuperar inversion", "payback descontado", "cuanto tardo en recuperar", "amortizar inversion"],
        "intro": "Escribe lo que inviertes al principio y lo que te devuelve la inversión cada año. Si cada año es igual, basta con un número. Añade un tipo de descuento si quieres el payback descontado.",
        "campos": [
            {"id": "inv", "etiqueta": "Inversión inicial", "valor": 10000, "unidad": "€", "min": 0, "paso": "any"},
            {"id": "flujos", "etiqueta": "Dinero que recuperas cada año (€)", "tipo": "texto", "valor": "3000; 4000; 5000; 5000", "ejemplo": "Por ejemplo: 3000; 4000; 5000 (año 1; año 2; año 3) o un solo número si todos los años son iguales"},
            {"id": "tasa", "etiqueta": "Tipo de descuento anual (para el payback descontado)", "valor": 5, "unidad": "%", "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var t = String(v.flujos || "").replace(/;/g, " ").trim();
if (!t) return "Escribe lo que recuperas cada año, separado por punto y coma.";
var f = t.split(/\s+/).map(function (x) { return parseFloat(x.replace(/\./g, "").replace(",", ".")); });
if (f.some(function (x) { return !isFinite(x); })) return "Hay algún número que no se entiende en los flujos. Sepáralos con punto y coma.";
if (!(v.inv > 0)) return "Escribe una inversión inicial mayor que 0.";
if (f.length === 1) { var a = f[0]; f = []; for (var k = 0; k < 50; k++) f.push(a); }
var r = (v.tasa || 0) / 100;
var pb = function (desc) {
  var acum = 0;
  for (var i = 0; i < f.length; i++) {
    var c = desc ? f[i] / Math.pow(1 + r, i + 1) : f[i];
    if (c > 0 && acum + c >= v.inv) return i + (v.inv - acum) / c;
    acum += c;
  }
  return null;
};
var fa = function (x) {
  if (x === null) return "No se recupera en los años indicados";
  var a = Math.floor(x), m = Math.round((x - a) * 12);
  if (m === 12) { a++; m = 0; }
  if (!m) return a + (a === 1 ? " año" : " años");
  return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " años (" + a + (a === 1 ? " año" : " años") + (m ? " y " + m + (m === 1 ? " mes" : " meses") : "") + ")";
};
var s = pb(false), d = pb(true);
var tot = f.reduce(function (x, y) { return x + y; }, 0);
var out = [["Payback simple", fa(s), "texto"], ["Payback descontado al " + (v.tasa || 0).toLocaleString("es-ES") + " %", fa(d), "texto"]];
if (f.length < 50) { out.push(["Total recuperado en " + f.length + " años", tot, "eur"]); out.push(["Ganancia sin descontar", tot - v.inv, "eur"]); }
return out;
""",
        "explicacion": """
<h2>Qué es el periodo de recuperación</h2>
<p>El periodo de recuperación o <em>payback</em> es el tiempo que tarda una inversión en devolverte el dinero que pusiste. Se van sumando los flujos de caja de cada año hasta igualar la inversión inicial. Si se alcanza a mitad de un año, se calcula la parte proporcional, como si el dinero entrara de forma uniforme durante ese año.</p>
<code class="formula">Payback = años completos + (lo que falta por recuperar ÷ flujo del año siguiente)</code>
<p>El <strong>payback descontado</strong> hace lo mismo, pero antes divide cada flujo entre (1 + tipo)<sup>año</sup>. Así tiene en cuenta que un euro dentro de cuatro años vale menos que un euro hoy.</p>
<h2>Ejemplo</h2>
<p>Inviertes 10.000 € y recuperas 3.000, 4.000, 5.000 y 5.000 €. Tras dos años llevas 7.000 €. Faltan 3.000 €, que son 3.000 ÷ 5.000 = 0,6 del tercer año: el payback simple es de <strong>2,6 años</strong> (2 años y 7 meses). Descontando al 5 %, los flujos valen 2.857, 3.628 y 4.319 €, y el payback sube a unos <strong>2,81 años</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más corto, menos riesgo. Pero el payback no dice nada de lo que gana la inversión después de recuperarse. Para comparar inversiones completas, usa también el VAN y la TIR.</p>
""",
        "faq": [
            ("¿Qué es un buen payback?", "Depende del sector y del riesgo. En pequeños negocios se suele buscar recuperar la inversión en 2 o 3 años; en placas solares o inmuebles es normal hablar de 6 a 15 años."),
            ("¿Qué diferencia hay entre payback simple y descontado?", "El simple suma los flujos tal cual. El descontado los pasa a dinero de hoy con un tipo de interés, así que siempre da un plazo igual o más largo."),
            ("¿Qué tipo de descuento pongo?", "La rentabilidad que podrías conseguir con tu dinero en otra inversión de riesgo parecido, o el coste de pedir prestado ese dinero. Si no lo sabes, un 3-5 % es una referencia razonable."),
        ],
        "relacionadas": ["valor-actual-neto-van", "rentabilidad-inversion", "crecimiento-anual-cagr", "coste-placas-solares"],
    },
{
        "slug": "cuanto-tardo-en-ser-millonario",
        "titulo": "¿Cuánto tardo en ser millonario?",
        "titulo_seo": "Cuántos años tardo en tener un millón de euros ahorrando cada mes",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántos años tardarás en tener un millón de euros ahorrando cada mes y cuánto ahorrar para llegar en el plazo que quieras.",
        "palabras": ["cuanto tardo en ser millonario", "como llegar al millon", "ahorrar un millon de euros", "cuanto ahorrar para ser millonario", "un millon ahorrando", "interes compuesto millon"],
        "intro": "Escribe lo que tienes ahorrado, lo que puedes aportar cada mes y la rentabilidad anual que esperas. Por defecto, el objetivo es un millón de euros.",
        "campos": [
            {"id": "ini", "etiqueta": "Ahorro que ya tienes", "valor": 10000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "ap", "etiqueta": "Aportación mensual", "valor": 500, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "r", "etiqueta": "Rentabilidad anual esperada", "valor": 7, "min": -50, "max": 50, "paso": "any", "unidad": "%"},
            {"id": "obj", "etiqueta": "Objetivo", "valor": 1000000, "min": 1, "paso": "any", "unidad": "€"},
            {"id": "edad", "etiqueta": "Tu edad actual (opcional)", "valor": 30, "min": 0, "max": 120, "paso": 1, "unidad": "años"},
            {"id": "plazo", "etiqueta": "Plazo en el que te gustaría conseguirlo", "valor": 25, "min": 1, "max": 80, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var ini = Number(v.ini) || 0, ap = Number(v.ap) || 0, R = Number(v.r) / 100, obj = Number(v.obj), edad = Number(v.edad) || 0, T = Number(v.plazo);
if (!(obj > 0)) return "Escribe un objetivo mayor que 0.";
if (ini < 0 || ap < 0) return "El ahorro y la aportación no pueden ser negativos.";
if (!(R > -1)) return "La rentabilidad tiene que ser mayor que −100 %.";
var i = Math.pow(1 + R, 1 / 12) - 1, s = ini, m = 0;
while (s < obj && m < 1200) { s = s * (1 + i) + ap; m++; }
var r = [];
if (s < obj) r.push(["Tiempo hasta el objetivo", "Más de 100 años: con estos datos no llegas. Sube la aportación o el plazo.", "texto"]);
else {
  var a = Math.floor(m / 12), mm = m % 12;
  r.push(["Tiempo hasta el objetivo", (a ? a + (a === 1 ? " año" : " años") : "") + (a && mm ? " y " : "") + (mm ? mm + (mm === 1 ? " mes" : " meses") : "") || "Ya lo tienes", "texto"]);
  if (edad > 0) r.push(["Edad a la que lo conseguirías", edad + m / 12, "anios"]);
  r.push(["Dinero que habrás aportado tú", ini + ap * m, "eur0"]);
  r.push(["Ganado con la rentabilidad", Math.max(0, s - ini - ap * m), "eur0"]);
}
if (T > 0) {
  var n = Math.round(T * 12), f = Math.pow(1 + i, n);
  var falta = obj - ini * f;
  var nec = falta <= 0 ? 0 : (i === 0 ? falta / n : falta * i / (f - 1));
  r.push(["Aportación mensual para llegar en " + T + " años", nec, "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Simulamos tu ahorro mes a mes: cada mes el dinero acumulado crece con la rentabilidad y se suma tu aportación. Es el <strong>interés compuesto</strong>: los beneficios generan, a su vez, más beneficios.</p>
<code class="formula">Saldo del mes = saldo anterior × (1 + i) + aportación</code>
<p>donde <em>i</em> es la rentabilidad mensual equivalente: (1 + rentabilidad anual)<sup>1/12</sup> − 1. Para el plazo que eliges, la aportación necesaria sale de la fórmula de la renta:</p>
<code class="formula">Aportación = (objetivo − ahorro × (1 + i)ⁿ) × i ÷ ((1 + i)ⁿ − 1)</code>
<h2>Ejemplo</h2>
<p>Empezando con 10.000 € y ahorrando 500 € al mes al 7 % anual, llegas al millón en <strong>35 años y 7 meses</strong>: habrás aportado unos 223.500 € y el resto, más de 780.000 €, lo pone el interés compuesto. Para llegar en 25 años necesitarías unos 1.210 € al mes.</p>
<h2>Ten en cuenta</h2>
<ul>
<li>Un 7 % anual es una rentabilidad histórica aproximada de la bolsa mundial a largo plazo, pero no está garantizada: hay años con grandes caídas. Un depósito o una cuenta remunerada dan mucho menos.</li>
<li>No descontamos impuestos ni comisiones, que reducen el resultado.</li>
<li>Por la inflación, un millón dentro de 35 años valdrá bastante menos que hoy. Para verlo en dinero de hoy, resta la inflación a la rentabilidad (por ejemplo, 7 % − 2 % = 5 %).</li>
</ul>
<p>Esta calculadora es orientativa y no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Cuánto hay que ahorrar al mes para tener un millón?", "Depende del plazo y de la rentabilidad. Partiendo de cero y al 7 % anual, unos 1.280 € al mes durante 25 años o unos 585 € durante 35 años."),
            ("¿Y sin invertir, solo guardando el dinero?", "Pon una rentabilidad del 0 %: con 500 € al mes tardarías más de 160 años, y con la inflación ese dinero valdría cada vez menos."),
            ("¿Qué pesa más, aportar más o empezar antes?", "Empezar antes: con el interés compuesto, los primeros años de ahorro son los que más tiempo tienen para crecer."),
        ],
        "relacionadas": ["interes-compuesto", "ahorro-objetivo", "ahorro-mensual-jubilacion", "tasa-de-ahorro"],
    },
{
        "slug": "premio-loteria-navidad-neto",
        "titulo": "Premio de la Lotería de Navidad neto: cuánto se queda Hacienda",
        "titulo_seo": "Cuánto se queda Hacienda del premio de la Lotería de Navidad y del Niño",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto cobras de un premio de la Lotería de Navidad o del Niño después del gravamen del 20 % sobre lo que pasa de 40.000 €, por décimo o participación.",
        "palabras": ["premio loteria navidad neto", "cuanto se queda hacienda gordo", "gravamen especial loteria", "impuesto premio loteria", "gordo navidad neto", "premio niño hacienda", "participacion loteria premio", "40000 euros exentos loteria"],
        "intro": "Elige el premio, cuántos décimos tienes y, si es una participación o un décimo compartido, qué porcentaje te toca. Te decimos cuánto retiene Hacienda y cuánto cobras.",
        "campos": [
            {"id": "premio", "etiqueta": "Premio", "tipo": "opciones", "valor": "400000", "opciones": [
                ("400000", "Navidad: el Gordo (400.000 € por décimo)"),
                ("125000", "Navidad: segundo premio (125.000 € por décimo)"),
                ("50000", "Navidad: tercer premio (50.000 € por décimo)"),
                ("20000", "Navidad: cuarto premio (20.000 € por décimo)"),
                ("6000", "Navidad: quinto premio (6.000 € por décimo)"),
                ("200000", "El Niño: primer premio (200.000 € por décimo)"),
                ("75000", "El Niño: segundo premio (75.000 € por décimo)"),
                ("25000", "El Niño: tercer premio (25.000 € por décimo)"),
                ("otro", "Otro importe")]},
            {"id": "otro", "etiqueta": "Premio por décimo", "valor": 100000, "min": 0, "paso": "any", "unidad": "€",
             "segun": {"premio": {"400000": None, "125000": None, "50000": None, "20000": None, "6000": None, "200000": None, "75000": None, "25000": None, "otro": "Premio por décimo (de 20 €)"}}},
            {"id": "dec", "etiqueta": "Número de décimos premiados", "valor": 1, "min": 1, "paso": 1},
            {"id": "part", "etiqueta": "Tu parte (100 % si el décimo es solo tuyo)", "valor": 100, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var p = v.premio === "otro" ? Number(v.otro) : Number(v.premio);
var d = Math.floor(Number(v.dec)), part = Number(v.part) / 100;
if (!(p > 0)) return "Escribe el importe del premio por décimo.";
if (!(d >= 1)) return "Pon al menos 1 décimo.";
if (!(part > 0 && part <= 1)) return "Tu parte tiene que estar entre el 0 y el 100 %.";
var bruto = p * d * part;
var exento = 40000 * d * part;
var base = Math.max(0, bruto - exento);
var imp = base * 0.20;
var r = [
  ["Cobras (neto)", bruto - imp, "eur"],
  ["Premio bruto que te corresponde", bruto, "eur"],
  ["Parte exenta (40.000 € por décimo)", Math.min(bruto, exento), "eur"],
  ["Retención de Hacienda (20 %)", imp, "eur"],
  ["Porcentaje del premio que se queda Hacienda", bruto > 0 ? imp / bruto * 100 : 0, "pct"],
];
if (imp === 0) r.push(["Nota", "Este premio está exento: no pagas nada a Hacienda y no hay que declararlo en la renta", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo tributan los premios de lotería</h2>
<p>Los premios de la Lotería Nacional (Navidad, El Niño y los sorteos de los jueves y sábados) pagan un <strong>gravamen especial del 20 %</strong>, pero solo sobre la parte que supera los <strong>40.000 € por décimo</strong>. Lo que no pasa de 40.000 € está exento. El banco retiene el impuesto al cobrar y no hay que incluir el premio en la declaración de la renta.</p>
<code class="formula">Retención = 20 % × (premio − 40.000 €)</code>
<p>Si el décimo es compartido o juegas una participación, los 40.000 € exentos se reparten en la misma proporción que el premio. Fuente: <a href="https://sede.agenciatributaria.gob.es/Sede/todas-noticias/2025/diciembre/15/premios-sorteo-loteria-navidad.html" rel="nofollow">Agencia Tributaria, premios del sorteo de Navidad</a> (vigente en 2026).</p>
<h2>Ejemplos</h2>
<ul>
<li><strong>El Gordo</strong> (400.000 € por décimo): Hacienda retiene 20 % × 360.000 = 72.000 € y cobras <strong>328.000 €</strong>.</li>
<li><strong>Segundo premio</strong> (125.000 €): retención de 17.000 € y cobras 108.000 €.</li>
<li><strong>Tercer premio</strong> (50.000 €): retención de 2.000 € y cobras 48.000 €.</li>
<li>El cuarto y el quinto premio no pagan nada.</li>
<li>Una participación del 10 % de un décimo con el Gordo: 40.000 € brutos, 4.000 € exentos, 7.200 € de retención y cobras 32.800 €.</li>
</ul>
""",
        "faq": [
            ("¿Hay que declarar el premio de la lotería en la renta?", "No. Los premios de Loterías y Apuestas del Estado tributan con el gravamen especial, que se retiene al cobrar, y no se incluyen en la declaración del IRPF."),
            ("¿Cómo se cobra un décimo compartido sin pagar de más?", "Al cobrarlo en el banco hay que identificar a todos los ganadores y su porcentaje. Así cada uno aplica su parte de los 40.000 € exentos y el que cobra no tiene que justificar luego que repartió el dinero."),
            ("¿Las pedreas y el reintegro pagan impuestos?", "No: la pedrea de Navidad (100 € por décimo), las aproximaciones, las terminaciones y el reintegro están muy por debajo de 40.000 € y están exentos."),
            ("¿Y si vivo en el País Vasco o Navarra?", "Las haciendas forales tienen su propia normativa, que hoy aplica un gravamen equivalente. Si tienes dudas, confírmalo en la hacienda de tu territorio."),
        ],
        "relacionadas": ["probabilidad-loteria", "presupuesto-regalos-navidad", "interes-plazo-fijo", "cuanto-tardo-en-ser-millonario"],
    },
{
        "slug": "intereses-cuenta-remunerada",
        "titulo": "Intereses de una cuenta remunerada o un depósito",
        "titulo_seo": "Cuánto me da una cuenta remunerada al mes y al año (con retención)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántos intereses te da una cuenta remunerada o un depósito al mes y al año según la TAE, antes y después de la retención del 19 % a Hacienda.",
        "palabras": ["intereses cuenta remunerada", "cuanto me da una cuenta remunerada", "calcular intereses deposito", "intereses al mes 10000 euros", "retencion 19 intereses", "cuenta ahorro intereses", "rentabilidad cuenta remunerada"],
        "intro": "Escribe el dinero que tienes en la cuenta, la TAE que te ofrece el banco y durante cuánto tiempo. Te decimos los intereses brutos, la retención y lo que te queda.",
        "campos": [
            {"id": "cap", "etiqueta": "Dinero en la cuenta", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "tae", "etiqueta": "TAE", "valor": 2, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "meses", "etiqueta": "Tiempo", "valor": 12, "min": 1, "paso": 1, "unidad": "meses"},
            {"id": "max", "etiqueta": "Saldo máximo remunerado (0 si no hay límite)", "valor": 0, "min": 0, "paso": 100, "unidad": "€"},
        ],
        "calculo": r"""
var c = Number(v.cap), t = Number(v.tae) / 100, m = Number(v.meses), mx = Number(v.max) || 0;
if (!(c > 0)) return "Escribe el dinero que tienes en la cuenta.";
if (!(t >= 0)) return "La TAE no puede ser negativa.";
if (!(m >= 1)) return "Pon al menos 1 mes.";
var rem = mx > 0 ? Math.min(c, mx) : c;
var bruto = rem * (Math.pow(1 + t, m / 12) - 1);
var ret = bruto * 0.19;
var r = [
  ["Intereses netos (después de Hacienda)", bruto - ret, "eur"],
  ["Intereses brutos", bruto, "eur"],
  ["Retención del 19 %", ret, "eur"],
  ["Intereses netos al mes (de media)", (bruto - ret) / m, "eur"],
  ["Saldo final", c + bruto - ret, "eur"],
  ["Rentabilidad neta anual equivalente", (Math.pow(1 + (bruto - ret) / c, 12 / m) - 1) * 100, "pct"],
];
if (mx > 0 && c > mx) r.push(["Aviso", "Solo se remuneran " + mx.toLocaleString("es-ES") + " €: el resto no da intereses", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>La TAE ya incluye el efecto de cobrar los intereses cada mes y reinvertirlos, así que los intereses de un periodo son:</p>
<code class="formula">Intereses brutos = saldo × ((1 + TAE)<sup>meses ÷ 12</sup> − 1)</code>
<p>El banco retiene el <strong>19 %</strong> de los intereses y lo ingresa a Hacienda a cuenta de tu declaración de la renta. Es el tipo de retención de 2026 para los intereses de cuentas y depósitos, según el <a href="https://sede.agenciatributaria.gob.es/static_files/Sede/Programas_ayuda/Retenciones/2026/CUADRO_TIPOS_RETENCION_IRPF_2026.pdf" rel="nofollow">cuadro de retenciones de la Agencia Tributaria</a>. En la renta, si tus rendimientos del ahorro son altos, puede que tengas que pagar algo más.</p>
<h2>Ejemplo</h2>
<p>10.000 € al 2 % TAE durante un año dan <strong>200 €</strong> brutos. Hacienda retiene 38 € y te quedan <strong>162 €</strong>: unos 13,50 € al mes.</p>
<h2>Fíjate en la letra pequeña</h2>
<ul>
<li>Muchas cuentas solo remuneran hasta un saldo máximo o solo los primeros meses.</li>
<li>Algunas exigen domiciliar la nómina o recibos.</li>
<li>Si la inflación es mayor que la TAE, tu dinero pierde poder de compra aunque gane intereses.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto me dan 10.000 euros en una cuenta remunerada?", "Depende de la TAE: al 2 % son unos 200 € al año brutos y 162 € netos; al 3 %, 300 € brutos y 243 € netos."),
            ("¿Hay que declarar los intereses en la renta?", "Sí, son rendimientos del capital mobiliario. El banco ya ha retenido el 19 % y te envía los datos a Hacienda, así que aparecen en el borrador."),
            ("¿Qué diferencia hay entre TIN y TAE?", "El TIN es el interés nominal que paga el banco; la TAE incluye el efecto de cobrar los intereses varias veces al año y reinvertirlos. Para comparar cuentas, usa siempre la TAE."),
        ],
        "relacionadas": ["interes-plazo-fijo", "interes-compuesto", "inflacion", "interes-anual-a-mensual"],
    },
{
        "slug": "rentabilidad-letras-del-tesoro",
        "titulo": "Rentabilidad de las Letras del Tesoro",
        "titulo_seo": "Cuánto gano con Letras del Tesoro: rentabilidad según precio y plazo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto ganas con Letras del Tesoro de 3, 6, 9 o 12 meses según el precio de compra o el tipo de interés de la subasta, y su rentabilidad anual.",
        "palabras": ["letras del tesoro", "rentabilidad letras del tesoro", "cuanto gano con letras del tesoro", "letras del tesoro 12 meses", "precio letras tesoro", "calcular letras del tesoro", "letras tesoro 6 meses"],
        "intro": "Escribe cuánto quieres invertir, el plazo y el tipo de interés medio de la última subasta (o el precio, si lo sabes). Las Letras se compran por debajo de 1.000 € y al vencer te devuelven 1.000 € por cada una.",
        "campos": [
            {"id": "nom", "etiqueta": "Dinero que quieres invertir (valor nominal)", "valor": 10000, "min": 1000, "paso": 1000, "unidad": "€"},
            {"id": "plazo", "etiqueta": "Plazo", "tipo": "opciones", "valor": 364, "opciones": [(91, "3 meses"), (182, "6 meses"), (273, "9 meses"), (364, "12 meses")]},
            {"id": "modo", "etiqueta": "Dato que conoces", "tipo": "opciones", "valor": "tipo", "opciones": [("tipo", "El tipo de interés de la subasta"), ("precio", "El precio de compra")]},
            {"id": "dato", "etiqueta": "Tipo de interés", "valor": 2.2, "min": 0, "paso": "any", "unidad": "%",
             "segun": {"modo": {"tipo": "Tipo de interés medio (%)", "precio": "Precio por cada 100 € (por ejemplo, 97,85)"}}},
        ],
        "calculo": r"""
var nom = Math.floor(Number(v.nom) / 1000) * 1000, d = Number(v.plazo), x = Number(v.dato);
if (!(nom >= 1000)) return "La inversión mínima es una Letra de 1.000 €.";
var precio;
if (v.modo === "tipo") { if (!(x >= 0 && x < 50)) return "Escribe un tipo de interés válido."; precio = 100 / (1 + x / 100 * d / 360); }
else { if (!(x > 50 && x <= 100)) return "El precio por cada 100 € tiene que estar entre 50 y 100."; precio = x; }
var coste = nom * precio / 100;
var gan = nom - coste;
var r = [
  ["Ganancia al vencimiento", gan, "eur"],
  ["Pagas hoy", coste, "eur"],
  ["Recibes al vencer", nom, "eur"],
  ["Número de Letras (de 1.000 €)", nom / 1000, "int"],
  ["Precio por cada 100 €", precio, "num"],
  ["Tipo de interés (base 360)", (100 / precio - 1) * 360 / d * 100, "pct"],
  ["Rentabilidad anual equivalente (TAE)", (Math.pow(100 / precio, 365 / d) - 1) * 100, "pct"],
];
if (Number(v.nom) % 1000 !== 0) r.push(["Aviso", "Las Letras van de 1.000 en 1.000 €: hemos calculado con " + nom.toLocaleString("es-ES") + " €", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo funcionan las Letras</h2>
<p>Las Letras del Tesoro son deuda pública a corto plazo (3, 6, 9 o 12 meses). No pagan intereses periódicos: las compras <strong>al descuento</strong>, por menos de 1.000 €, y al vencer el Tesoro te devuelve 1.000 € por cada Letra. La ganancia es la diferencia.</p>
<p>El Tesoro calcula el tipo de interés con interés simple y año de 360 días:</p>
<code class="formula">Precio = 100 ÷ (1 + tipo × días ÷ 360)</code>
<code class="formula">Tipo = (100 ÷ precio − 1) × 360 ÷ días</code>
<p>Los plazos reales son de unos 91, 182, 273 y 364 días; cada emisión tiene sus días exactos. Consulta los resultados de las subastas en la web del <a href="https://www.tesoro.es/" rel="nofollow">Tesoro Público</a>.</p>
<h2>Ejemplo</h2>
<p>Con un tipo del 2,2 % a 12 meses (364 días), el precio es 100 ÷ (1 + 0,022 × 364 ÷ 360) = 97,82. Por 10.000 € nominales pagas unos 9.782 € y ganas unos <strong>218 €</strong> al vencer.</p>
<h2>Impuestos</h2>
<p>La ganancia de las Letras no tiene retención al cobrarla, pero tributa en la declaración de la renta como rendimiento del capital mobiliario, en la base del ahorro.</p>
""",
        "faq": [
            ("¿Cuánto es lo mínimo para comprar Letras del Tesoro?", "Una Letra de 1.000 € de valor nominal. Pagas algo menos, porque se compran al descuento."),
            ("¿Dónde se compran las Letras del Tesoro?", "Directamente en la web del Tesoro Público (con cuenta en el Banco de España, sin comisiones) o a través de tu banco o bróker, que puede cobrar comisiones."),
            ("¿Puedo venderlas antes de que venzan?", "Sí, en el mercado secundario a través de un banco, pero el precio dependerá de los tipos de ese momento y puedes ganar más o menos de lo previsto. Si las compraste en el Tesoro, primero hay que traspasarlas a una entidad."),
        ],
        "relacionadas": ["interes-plazo-fijo", "intereses-cuenta-remunerada", "interes-simple", "rentabilidad-inversion"],
    },
{
        "slug": "cuanto-me-dura-mi-ahorro",
        "titulo": "Cuánto me durarán los ahorros sacando dinero cada mes",
        "titulo_seo": "Cuántos años me durarán mis ahorros si saco una cantidad al mes",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántos años te durarán tus ahorros si sacas una cantidad cada mes, teniendo en cuenta la rentabilidad y la subida de precios.",
        "palabras": ["cuanto me duran mis ahorros", "cuanto tiempo me dura el dinero", "vivir de los ahorros", "retirar dinero cada mes", "ahorros jubilacion cuanto duran", "capital agotado años", "regla del 4 por ciento"],
        "intro": "Escribe cuánto tienes ahorrado, cuánto quieres sacar cada mes, la rentabilidad que esperas y la inflación. La cantidad que sacas sube cada año con la inflación para mantener tu poder de compra.",
        "campos": [
            {"id": "cap", "etiqueta": "Ahorros que tienes", "valor": 150000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "ret", "etiqueta": "Dinero que sacas al mes", "valor": 1000, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "rent", "etiqueta": "Rentabilidad anual de los ahorros", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "inf", "etiqueta": "Inflación anual (subida de lo que sacas)", "valor": 2, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var c = Number(v.cap), w = Number(v.ret), r = Number(v.rent) / 100, inf = Number(v.inf) / 100;
if (!(c > 0)) return "Escribe tus ahorros.";
if (!(w > 0)) return "Escribe cuánto sacas al mes.";
if (!(r > -1 && inf >= 0)) return "Revisa la rentabilidad y la inflación.";
var rm = Math.pow(1 + r, 1 / 12) - 1, saldo = c, mes = 0, total = 0, ww = w;
while (saldo > 0 && mes < 1200) {
  if (mes > 0 && mes % 12 === 0) ww *= 1 + inf;
  saldo = saldo * (1 + rm);
  var s = Math.min(ww, saldo); saldo -= s; total += s; mes++;
}
var res = [];
if (mes >= 1200) {
  res.push(["Duración", "Más de 100 años: los ahorros crecen más de lo que sacas", "texto"]);
} else {
  res.push(["Tus ahorros duran", Math.floor(mes / 12) + " años y " + (mes % 12) + " meses", "texto"]);
  res.push(["En años", mes / 12, "anios"]);
}
res.push(["Total que habrás sacado", total, "eur0"]);
res.push(["Lo que sacas al año el primer año", w * 12, "eur0"]);
res.push(["Porcentaje de retirada el primer año", w * 12 / c * 100, "pct"]);
var perp = c * (r - inf) / (1 + r) / 12;
if (r > inf) res.push(["Lo que podrías sacar al mes sin que se acaben nunca (aprox.)", perp, "eur0"]);
return res;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Simulamos mes a mes: los ahorros ganan su rentabilidad mensual, sacas la cantidad del mes y, cada 12 meses, esa cantidad sube con la inflación. Contamos los meses hasta que el saldo llega a cero.</p>
<code class="formula">Saldo del mes = saldo anterior × (1 + rentabilidad mensual) − retirada</code>
<p>Si la rentabilidad es mayor que la inflación, también te decimos cuánto podrías sacar al mes para que el capital, en euros de hoy, no se agote nunca.</p>
<h2>Ejemplo</h2>
<p>Con 150.000 € al 3 %, sacando 1.000 € al mes que suben un 2 % al año, los ahorros duran unos 13 años y medio. Sin rentabilidad ni inflación durarían 12 años y medio justos.</p>
<h2>La regla del 4 %</h2>
<p>Un estudio clásico de Estados Unidos (el estudio Trinity) concluyó que sacar el 4 % de una cartera de acciones y bonos el primer año, y subirlo luego con la inflación, aguantaba 30 años en la gran mayoría de los casos históricos. Es una referencia, no una garantía: las rentabilidades reales cambian cada año.</p>
""",
        "faq": [
            ("¿Cuánto dinero necesito para sacar 1.000 € al mes de por vida?", "Con la regla del 4 %, unos 300.000 € (12.000 € al año ÷ 0,04). Con una rentabilidad real más baja, necesitarás más."),
            ("¿Qué rentabilidad pongo?", "La que esperes de forma realista según dónde tengas el dinero: una cuenta remunerada, del 1 al 3 %; una cartera mixta de fondos indexados, históricamente del 4 al 6 % anual, con años malos."),
            ("¿Por qué importa la inflación?", "Porque con los años necesitarás más euros para comprar lo mismo. Si la ignoras, el cálculo parece mejor de lo que será."),
        ],
        "relacionadas": ["independencia-financiera", "ahorro-mensual-jubilacion", "inflacion", "interes-compuesto"],
    },
{
        "slug": "precio-medio-acciones",
        "titulo": "Precio medio de compra de acciones",
        "titulo_seo": "Calcular el precio medio de compra de acciones tras varias compras",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el precio medio de tus acciones, fondos o criptomonedas después de varias compras a distintos precios, y tu ganancia o pérdida con el precio actual.",
        "palabras": ["precio medio acciones", "calcular precio medio compra", "promediar a la baja", "precio medio ponderado acciones", "coste medio acciones", "precio medio cripto", "promediar acciones"],
        "intro": "Escribe cada compra como 'cantidad a precio', separadas por punto y coma. Por ejemplo: 100 a 10; 50 a 8,5. Si quieres, añade el precio actual para ver cómo vas.",
        "campos": [
            {"id": "compras", "etiqueta": "Compras (cantidad a precio)", "tipo": "texto", "valor": "100 a 10; 50 a 8,5; 25 a 12", "ejemplo": "Por ejemplo: 100 a 10; 50 a 8,5"},
            {"id": "com", "etiqueta": "Comisiones totales pagadas", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "actual", "etiqueta": "Precio actual (opcional)", "valor": 11, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var partes = String(v.compras || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(Boolean);
if (!partes.length) return "Escribe al menos una compra, por ejemplo: 100 a 10.";
var n = 0, inv = 0;
for (var i = 0; i < partes.length; i++) {
  var m = partes[i].replace(/\s+/g, " ").match(/^([\d.,]+)\s*(?:a|x|@|por|\*)\s*([\d.,]+)/i);
  if (!m) return "No entiendo la compra '" + partes[i] + "'. Escríbela como 'cantidad a precio', por ejemplo: 100 a 10.";
  var num = function (s) { return Number(s.indexOf(",") >= 0 || /^\d{1,3}(\.\d{3})+$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s); };
  var q = num(m[1]), p = num(m[2]);
  if (!(q > 0 && p >= 0)) return "Revisa la compra '" + partes[i] + "'.";
  n += q; inv += q * p;
}
var com = Number(v.com) || 0;
var r = [
  ["Precio medio de compra", inv / n, "eur"],
  ["Precio medio con comisiones", (inv + com) / n, "eur"],
  ["Cantidad total", n, "num"],
  ["Dinero invertido (con comisiones)", inv + com, "eur"],
];
var a = Number(v.actual);
if (a > 0) {
  var val = n * a, g = val - inv - com;
  r.push(["Valor actual", val, "eur"]);
  r.push([g >= 0 ? "Ganancia" : "Pérdida", Math.abs(g), "eur"]);
  r.push(["Rentabilidad", g / (inv + com) * 100, "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El precio medio es una <strong>media ponderada</strong>: cada precio pesa según cuántas acciones compraste a ese precio.</p>
<code class="formula">Precio medio = (cantidad₁ × precio₁ + cantidad₂ × precio₂ + …) ÷ cantidad total</code>
<p>Si sumas las comisiones al coste, obtienes el precio al que de verdad empiezas a ganar.</p>
<h2>Ejemplo</h2>
<p>Compras 100 acciones a 10 €, 50 a 8,50 € y 25 a 12 €: has invertido 1.000 + 425 + 300 = 1.725 € en 175 acciones. El precio medio es 1.725 ÷ 175 = <strong>9,86 €</strong>. Con la acción a 11 €, vas ganando 200 € (un 11,6 %).</p>
<h2>Promediar a la baja</h2>
<p>Comprar más cuando el precio baja reduce tu precio medio, así que necesitas menos subida para recuperar. Pero solo tiene sentido si sigues confiando en la inversión: promediar en algo que sigue cayendo aumenta la pérdida.</p>
<p>Para Hacienda, cuando vendes solo una parte, se considera que vendes primero las acciones más antiguas (método FIFO), no al precio medio.</p>
""",
        "faq": [
            ("¿Qué es promediar a la baja?", "Comprar más acciones de una empresa cuando su precio ha bajado, para que tu precio medio de compra sea más bajo."),
            ("¿Sirve para fondos y criptomonedas?", "Sí: pon las participaciones o las unidades de cripto como cantidad y el precio de cada compra. Admite decimales, por ejemplo 0,05 a 40000."),
            ("¿Hacienda usa el precio medio?", "No para las acciones: en la renta se aplica el criterio FIFO, que considera vendidas primero las que compraste antes. El precio medio te sirve para saber cómo va tu inversión."),
        ],
        "relacionadas": ["ganancia-perdida-acciones", "rentabilidad-inversion", "media-ponderada", "dividendos"],
    },
{
        "slug": "ganancia-perdida-acciones",
        "titulo": "Ganancia o pérdida al vender acciones",
        "titulo_seo": "Calcular la ganancia o pérdida de una compraventa de acciones con comisiones",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto ganas o pierdes al vender acciones, contando las comisiones y los dividendos, y la rentabilidad total y anual de la operación.",
        "palabras": ["ganancia acciones", "calcular beneficio acciones", "perdida acciones", "rentabilidad compraventa acciones", "beneficio venta acciones comisiones", "cuanto gano si vendo mis acciones", "plusvalia acciones"],
        "intro": "Escribe cuántas acciones tienes, el precio de compra y el de venta, las comisiones y los dividendos cobrados. Si pones cuánto tiempo las has tenido, te damos también la rentabilidad anual.",
        "campos": [
            {"id": "n", "etiqueta": "Número de acciones", "valor": 100, "min": 0, "paso": "any"},
            {"id": "pc", "etiqueta": "Precio de compra por acción", "valor": 20, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "pv", "etiqueta": "Precio de venta por acción", "valor": 25, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "com", "etiqueta": "Comisiones de compra y de venta (total)", "valor": 10, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "div", "etiqueta": "Dividendos netos cobrados", "valor": 60, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "anios", "etiqueta": "Tiempo que las has tenido", "valor": 2, "min": 0, "paso": "any", "unidad": "años"},
        ],
        "calculo": r"""
var n = Number(v.n), pc = Number(v.pc), pv = Number(v.pv), com = Number(v.com) || 0, div = Number(v.div) || 0, a = Number(v.anios) || 0;
if (!(n > 0 && pc > 0)) return "Escribe el número de acciones y el precio de compra.";
if (!(pv >= 0)) return "Escribe el precio de venta.";
var coste = n * pc, venta = n * pv;
var plusv = venta - coste - com;
var total = plusv + div;
var r = [
  [total >= 0 ? "Ganancia total" : "Pérdida total", Math.abs(total), "eur"],
  ["Rentabilidad total", total / coste * 100, "pct"],
  [plusv >= 0 ? "Ganancia por la venta (sin dividendos)" : "Pérdida por la venta (sin dividendos)", Math.abs(plusv), "eur"],
  ["Dinero invertido", coste, "eur"],
  ["Dinero que recibes al vender (sin comisiones)", venta, "eur"],
  ["Precio de venta para no perder dinero", (coste + com - div) / n, "eur"],
];
if (a > 0 && coste + total > 0) r.push(["Rentabilidad anual", (Math.pow((coste + total) / coste, 1 / a) - 1) * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Ganancia por la venta = acciones × (precio de venta − precio de compra) − comisiones</code>
<code class="formula">Ganancia total = ganancia por la venta + dividendos cobrados</code>
<code class="formula">Rentabilidad anual = (valor final ÷ invertido)<sup>1 ÷ años</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Compras 100 acciones a 20 € (2.000 €) y las vendes a 25 € (2.500 €), con 10 € de comisiones: ganas 490 € por la venta. Con 60 € de dividendos, la ganancia total es de <strong>550 €</strong>, un 27,5 %. Si las has tenido 2 años, son un 12,9 % anual.</p>
<h2>Impuestos</h2>
<p>La ganancia por la venta es una ganancia patrimonial: no tiene retención y se declara en la renta, en la base del ahorro. Las comisiones se restan del beneficio. Las pérdidas pueden compensar ganancias del mismo año o de los cuatro siguientes, con algunas limitaciones (por ejemplo, si recompras las mismas acciones en los dos meses anteriores o siguientes).</p>
""",
        "faq": [
            ("¿Las comisiones cuentan para Hacienda?", "Sí: las comisiones de compra aumentan el valor de adquisición y las de venta reducen el de transmisión, así que pagas impuestos por menos ganancia."),
            ("¿Los dividendos se suman a la ganancia?", "Para saber cuánto has ganado de verdad, sí. Para Hacienda van por separado: los dividendos ya tienen una retención del 19 % al cobrarlos."),
            ("¿Qué es el precio de venta para no perder dinero?", "Es el precio al que recuperas lo invertido contando comisiones y dividendos: si vendes por encima, ganas dinero."),
        ],
        "relacionadas": ["precio-medio-acciones", "rentabilidad-inversion", "dividendos", "crecimiento-anual-cagr"],
    },
{
        "slug": "recuperar-perdidas",
        "titulo": "Cuánto tiene que subir una inversión para recuperar una caída",
        "titulo_seo": "Si pierdo un 50 %, cuánto tiene que subir para recuperarme",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula qué porcentaje tiene que subir una acción, un fondo o una cripto para recuperar una caída, y cuántos años tardaría con una rentabilidad anual.",
        "palabras": ["recuperar perdidas", "cuanto tiene que subir para recuperar", "caida 50 por ciento recuperar", "perdida y ganancia porcentaje", "recuperar caida bolsa", "asimetria perdidas ganancias", "si pierdo un 30 cuanto debo ganar"],
        "intro": "Escribe cuánto ha caído tu inversión en porcentaje (o el valor antes y después). Te decimos cuánto tiene que subir para volver al punto de partida.",
        "campos": [
            {"id": "modo", "etiqueta": "Dato que tienes", "tipo": "opciones", "valor": "pct", "opciones": [("pct", "El porcentaje de caída"), ("val", "El valor antes y después")]},
            {"id": "caida", "etiqueta": "Caída", "valor": 30, "min": 0, "max": 99.99, "paso": "any", "unidad": "%",
             "segun": {"modo": {"pct": "Caída (%)", "val": None}}},
            {"id": "antes", "etiqueta": "Valor antes de caer", "valor": 10000, "min": 0, "paso": "any", "unidad": "€",
             "segun": {"modo": {"pct": None, "val": "Valor antes de caer"}}},
            {"id": "ahora", "etiqueta": "Valor ahora", "valor": 7000, "min": 0, "paso": "any", "unidad": "€",
             "segun": {"modo": {"pct": None, "val": "Valor ahora"}}},
            {"id": "rent", "etiqueta": "Rentabilidad anual que esperas a partir de ahora", "valor": 7, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var c;
if (v.modo === "val") {
  var a = Number(v.antes), b = Number(v.ahora);
  if (!(a > 0 && b > 0)) return "Escribe los dos valores, mayores que 0.";
  if (b >= a) return "El valor de ahora no es menor que el de antes: no hay pérdida que recuperar.";
  c = 1 - b / a;
} else {
  c = Number(v.caida) / 100;
  if (!(c > 0 && c < 1)) return "La caída tiene que estar entre 0 y 100 % (sin llegar a 100).";
}
var sube = 1 / (1 - c) - 1;
var r = [
  ["Subida necesaria para recuperarte", sube * 100, "pct"],
  ["Caída", c * 100, "pct"],
  ["Lo que tiene que multiplicarse", 1 / (1 - c), "num"],
];
var rt = Number(v.rent) / 100;
if (rt > 0) r.push(["Años para recuperarte a esa rentabilidad", Math.log(1 / (1 - c)) / Math.log(1 + rt), "anios"]);
return r;
""",
        "explicacion": """
<h2>Por qué no basta con subir lo mismo que has caído</h2>
<p>Las pérdidas y las ganancias se calculan sobre bases distintas. Si 100 € caen un 50 %, te quedan 50 €; subir un 50 % desde ahí solo te lleva a 75 €. Para volver a 100 € necesitas un <strong>100 %</strong>.</p>
<code class="formula">Subida necesaria = 1 ÷ (1 − caída) − 1</code>
<code class="formula">Años para recuperarte = ln(1 ÷ (1 − caída)) ÷ ln(1 + rentabilidad anual)</code>
<h2>Tabla rápida</h2>
<ul>
<li>Caída del 10 %: hay que subir un 11,1 %.</li>
<li>Caída del 20 %: un 25 %.</li>
<li>Caída del 30 %: un 42,9 %.</li>
<li>Caída del 50 %: un 100 %.</li>
<li>Caída del 75 %: un 300 %.</li>
<li>Caída del 90 %: un 900 %.</li>
</ul>
<h2>Ejemplo</h2>
<p>Si tu fondo cae un 30 %, necesita subir un 42,9 % para recuperarse. A un 7 % anual tardaría unos 5,3 años.</p>
<p>Por eso diversificar y evitar grandes caídas importa tanto: cuanto más profunda es la pérdida, más cuesta recuperarla.</p>
""",
        "faq": [
            ("Si pierdo un 50 %, ¿cuánto tengo que ganar?", "Un 100 %: tienes que duplicar lo que te queda para volver al valor inicial."),
            ("¿Cuánto tardó la bolsa en recuperarse de grandes caídas?", "Depende mucho del índice y de la crisis: algunas caídas se recuperaron en meses y otras tardaron más de una década, sobre todo sin contar los dividendos."),
            ("¿Sirve para criptomonedas o para un negocio?", "Sí: el cálculo es el mismo para cualquier cosa que pierda valor en porcentaje."),
        ],
        "relacionadas": ["variacion-porcentual", "rentabilidad-inversion", "ganancia-perdida-acciones", "crecimiento-anual-cagr"],
    },
{
        "slug": "comisiones-fondos-inversion",
        "titulo": "Cuánto te cuestan las comisiones de un fondo de inversión",
        "titulo_seo": "Cuánto me cuestan las comisiones de un fondo a largo plazo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto dinero pierdes a largo plazo por las comisiones de un fondo de inversión o plan de pensiones, y compáralo con un fondo indexado barato.",
        "palabras": ["comisiones fondos de inversion", "cuanto me cuestan las comisiones", "fondo indexado vs fondo gestionado", "ter fondo", "comision gestion fondo", "impacto comisiones largo plazo", "gastos corrientes fondo"],
        "intro": "Escribe lo que inviertes, la rentabilidad que esperas antes de gastos y las comisiones anuales (gastos corrientes o TER) de dos fondos para compararlos.",
        "campos": [
            {"id": "ini", "etiqueta": "Inversión inicial", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "mes", "etiqueta": "Aportación mensual", "valor": 200, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "anios", "etiqueta": "Años", "valor": 25, "min": 1, "max": 70, "paso": 1, "unidad": "años"},
            {"id": "rent", "etiqueta": "Rentabilidad anual antes de comisiones", "valor": 7, "paso": "any", "unidad": "%"},
            {"id": "c1", "etiqueta": "Comisiones anuales del fondo A (gastos corrientes)", "valor": 1.8, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "c2", "etiqueta": "Comisiones anuales del fondo B (por ejemplo, un indexado)", "valor": 0.2, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var ini = Number(v.ini) || 0, m = Number(v.mes) || 0, n = Math.floor(Number(v.anios)), r = Number(v.rent) / 100;
var c1 = Number(v.c1) / 100, c2 = Number(v.c2) / 100;
if (!(ini > 0 || m > 0)) return "Escribe una inversión inicial o una aportación mensual.";
if (!(n >= 1)) return "Pon al menos 1 año.";
if (!(c1 >= 0 && c2 >= 0)) return "Las comisiones no pueden ser negativas.";
var fv = function (rn) {
  var im = Math.pow(1 + rn, 1 / 12) - 1, s = ini;
  for (var i = 0; i < n * 12; i++) s = s * (1 + im) + m;
  return s;
};
var bruto = fv(r), a = fv((1 + r) * (1 - c1) - 1), b = fv((1 + r) * (1 - c2) - 1);
var aport = ini + m * 12 * n;
return [
  ["Diferencia final entre los dos fondos", Math.abs(b - a), "eur0"],
  ["Valor final con el fondo A", a, "eur0"],
  ["Valor final con el fondo B", b, "eur0"],
  ["Valor final sin ninguna comisión", bruto, "eur0"],
  ["Lo que te cuestan las comisiones del fondo A", bruto - a, "eur0"],
  ["Lo que te cuestan las comisiones del fondo B", bruto - b, "eur0"],
  ["Dinero que aportas en total", aport, "eur0"],
  ["Parte de la ganancia que se lleva el fondo A", bruto > aport ? (bruto - a) / (bruto - aport) * 100 : 0, "pct"],
];
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Las comisiones de un fondo (los <strong>gastos corrientes</strong> o TER) se cobran cada año sobre todo el dinero invertido, no solo sobre la ganancia, y se descuentan del valor liquidativo sin que lo veas. Simulamos mes a mes el crecimiento con la rentabilidad que pones, reducida por las comisiones de cada fondo:</p>
<code class="formula">Rentabilidad neta = (1 + rentabilidad bruta) × (1 − comisión) − 1</code>
<h2>Ejemplo</h2>
<p>10.000 € iniciales y 200 € al mes durante 25 años, con un 7 % bruto anual. Con un fondo con un 1,8 % de comisiones acabas con unos 153.000 €; con un indexado del 0,2 %, con unos 203.000 €. La diferencia supera los <strong>50.000 €</strong>: casi tres cuartas partes de los 70.000 € que has aportado.</p>
<h2>Dónde ver las comisiones</h2>
<p>En el documento de datos fundamentales (DFI o KID) del fondo aparecen los "gastos corrientes". Incluyen la comisión de gestión y la de depósito; no incluyen las de suscripción o reembolso, que algunos fondos cobran aparte.</p>
""",
        "faq": [
            ("¿Qué comisión es alta para un fondo?", "En renta variable, por encima del 1,5 % anual se considera cara. Los fondos y ETF indexados suelen cobrar entre el 0,05 % y el 0,5 %."),
            ("¿Un fondo caro puede compensar?", "Solo si su gestor consigue batir al mercado de forma constante por más de lo que cobra. Los estudios muestran que la mayoría de fondos de gestión activa no lo consiguen a largo plazo."),
            ("¿Esto sirve para planes de pensiones?", "Sí: pon sus comisiones de gestión y depósito sumadas. El cálculo es el mismo."),
        ],
        "relacionadas": ["interes-compuesto", "rentabilidad-inversion", "plan-pensiones-ahorro-fiscal", "independencia-financiera"],
    },
{
        "slug": "rentabilidad-real-inflacion",
        "titulo": "Rentabilidad real descontando la inflación",
        "titulo_seo": "Rentabilidad real: lo que ganas de verdad después de la inflación",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad real de un depósito, un fondo o un alquiler descontando la inflación y, si quieres, los impuestos: lo que de verdad gana tu dinero.",
        "palabras": ["rentabilidad real", "rentabilidad real inflacion", "ecuacion de fisher", "interes real", "rentabilidad neta inflacion", "pierdo dinero con la inflacion", "rentabilidad nominal y real"],
        "intro": "Escribe la rentabilidad anual que te da la inversión (nominal), la inflación del periodo y, si quieres, el porcentaje de impuestos sobre la ganancia.",
        "campos": [
            {"id": "nom", "etiqueta": "Rentabilidad nominal anual", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "inf", "etiqueta": "Inflación anual", "valor": 2.5, "paso": "any", "unidad": "%"},
            {"id": "imp", "etiqueta": "Impuestos sobre la ganancia (0 si no quieres contarlos)", "valor": 19, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "cap", "etiqueta": "Dinero invertido", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "anios", "etiqueta": "Años", "valor": 10, "min": 1, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var n = Number(v.nom) / 100, i = Number(v.inf) / 100, t = (Number(v.imp) || 0) / 100, c = Number(v.cap) || 0, a = Math.floor(Number(v.anios)) || 1;
if (!(i > -1 && n > -1)) return "Revisa la rentabilidad y la inflación.";
var real = (1 + n) / (1 + i) - 1;
var neta = n > 0 ? n * (1 - t) : n;
var realNeta = (1 + neta) / (1 + i) - 1;
var r = [
  ["Rentabilidad real (después de inflación)", real * 100, "pct"],
  ["Rentabilidad real después de impuestos", realNeta * 100, "pct"],
  ["Situación", realNeta > 0 ? "Tu dinero gana poder de compra" : realNeta < 0 ? "Tu dinero pierde poder de compra" : "Tu dinero mantiene su poder de compra", "texto"],
];
if (c > 0) {
  r.push(["Valor final en euros de cada año (nominal, tras impuestos)", c * Math.pow(1 + neta, a), "eur0"]);
  r.push(["Valor final en euros de hoy (poder de compra)", c * Math.pow(1 + realNeta, a), "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La rentabilidad <strong>nominal</strong> es la que te anuncian; la <strong>real</strong> es la que queda después de la subida de precios. Se calcula con la ecuación de Fisher:</p>
<code class="formula">Rentabilidad real = (1 + nominal) ÷ (1 + inflación) − 1</code>
<p>Una aproximación rápida es restar: nominal − inflación. Funciona bien con números pequeños.</p>
<p>Si cuentas los impuestos, primero restamos de la ganancia el porcentaje que pagas a Hacienda (en España, la base del ahorro empieza en el 19 %) y luego descontamos la inflación.</p>
<h2>Ejemplo</h2>
<p>Un depósito al 3 % con una inflación del 2,5 % da una rentabilidad real del 0,49 %. Después de pagar el 19 % de impuestos, la rentabilidad nominal neta es del 2,43 % y la real, del <strong>−0,07 %</strong>: tu dinero pierde un poco de poder de compra.</p>
""",
        "faq": [
            ("¿Qué inflación pongo?", "La que esperes para los próximos años o la del IPC si miras el pasado. El objetivo del Banco Central Europeo es una inflación del 2 % a medio plazo."),
            ("¿Por qué los impuestos empeoran la rentabilidad real?", "Porque Hacienda cobra sobre la ganancia nominal, aunque parte de ella solo compense la inflación. Con tipos bajos puedes pagar impuestos y aun así perder poder de compra."),
            ("¿Tener el dinero en la cuenta sin intereses es perder dinero?", "En poder de compra, sí: con un 2 % de inflación, 10.000 € compran en 10 años lo que hoy unos 8.200 €."),
        ],
        "relacionadas": ["inflacion", "perdida-poder-adquisitivo", "intereses-cuenta-remunerada", "rentabilidad-inversion"],
    },
{
        "slug": "capitalizacion-diaria-mensual-anual",
        "titulo": "Interés compuesto según la capitalización: diaria, mensual o anual",
        "titulo_seo": "Capitalización diaria, mensual, trimestral o anual: cuánto cambia el interés",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Compara cuánto crece tu dinero con el mismo interés nominal si los intereses se capitalizan cada día, cada mes, cada trimestre o cada año.",
        "palabras": ["capitalizacion diaria", "capitalizacion mensual", "interes compuesto mensual", "frecuencia de capitalizacion", "capitalizacion continua", "tin tae capitalizacion", "intereses diarios cuenta"],
        "intro": "Escribe el capital, el tipo de interés nominal anual (TIN) y los años. Te mostramos el resultado con cada frecuencia de capitalización.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "tin", "etiqueta": "Interés nominal anual (TIN)", "valor": 5, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Años", "valor": 10, "min": 0, "paso": "any", "unidad": "años"},
        ],
        "calculo": r"""
var c = Number(v.cap), j = Number(v.tin) / 100, a = Number(v.anios);
if (!(c > 0)) return "Escribe el capital.";
if (!(j >= 0)) return "El interés no puede ser negativo.";
if (!(a > 0)) return "Escribe los años.";
var f = function (m) { return c * Math.pow(1 + j / m, m * a); };
var cont = c * Math.exp(j * a);
var r = [
  ["Capitalización anual", f(1), "eur"],
  ["Semestral", f(2), "eur"],
  ["Trimestral", f(4), "eur"],
  ["Mensual", f(12), "eur"],
  ["Diaria", f(365), "eur"],
  ["Continua (límite teórico)", cont, "eur"],
  ["Diferencia entre diaria y anual", f(365) - f(1), "eur"],
  ["TAE con capitalización mensual", (Math.pow(1 + j / 12, 12) - 1) * 100, "pct"],
  ["TAE con capitalización diaria", (Math.pow(1 + j / 365, 365) - 1) * 100, "pct"],
];
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Capitalizar es sumar los intereses al capital para que generen más intereses. Cuantas más veces al año se hace, más crece el dinero con el mismo interés nominal:</p>
<code class="formula">Capital final = capital × (1 + TIN ÷ m)<sup>m × años</sup></code>
<p>Donde m es el número de capitalizaciones al año: 1 anual, 12 mensual, 365 diaria. Si m crece sin límite se llega a la capitalización continua: capital × e<sup>TIN × años</sup>.</p>
<h2>Ejemplo</h2>
<p>10.000 € al 5 % nominal durante 10 años: con capitalización anual llegan a 16.288,95 €; con mensual, a 16.470,09 €; con diaria, a 16.486,65 €. La diferencia entre diaria y anual es de unos 198 €.</p>
<h2>La TAE lo resume</h2>
<p>La TAE es el interés anual equivalente con capitalización anual: ya incluye la frecuencia. Un 5 % nominal con capitalización mensual es una TAE del 5,12 %. Por eso, para comparar productos, mira siempre la TAE.</p>
""",
        "faq": [
            ("¿Merece la pena una cuenta con capitalización diaria?", "La diferencia es pequeña frente a la mensual (unos céntimos o pocos euros al año en cantidades normales). Importa mucho más el tipo de interés."),
            ("¿Qué es mejor, más TIN o más frecuencia?", "Compara la TAE: ya incluye las dos cosas. Un TIN algo más alto con capitalización anual puede dar más que uno más bajo con capitalización diaria."),
            ("¿Esto también afecta a los préstamos?", "Sí, pero al revés: cuanto más frecuente es la capitalización de una deuda, más intereses pagas."),
        ],
        "relacionadas": ["interes-compuesto", "interes-anual-a-mensual", "intereses-cuenta-remunerada", "interes-simple"],
    },
{
        "slug": "valor-presente",
        "titulo": "Valor presente: cuánto vale hoy un dinero futuro",
        "titulo_seo": "Valor presente: cuánto vale hoy una cantidad que recibiré en el futuro",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el valor actual de una cantidad que recibirás dentro de unos años, o cuánto tienes que invertir hoy para tener una cifra en el futuro.",
        "palabras": ["valor presente", "valor actual", "cuanto invertir hoy para tener", "descontar flujo", "valor actual de un capital", "tasa de descuento", "cuanto vale hoy dinero futuro"],
        "intro": "Escribe la cantidad futura, los años que faltan y la rentabilidad o tasa de descuento anual. Te decimos cuánto vale hoy, o cuánto tendrías que invertir hoy para llegar a ella.",
        "campos": [
            {"id": "fut", "etiqueta": "Cantidad futura", "valor": 50000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "anios", "etiqueta": "Años que faltan", "valor": 15, "min": 0, "paso": "any", "unidad": "años"},
            {"id": "tasa", "etiqueta": "Rentabilidad o tasa de descuento anual", "valor": 5, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "inf", "etiqueta": "Inflación anual (opcional)", "valor": 2, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var F = Number(v.fut), a = Number(v.anios), r = Number(v.tasa) / 100, i = (Number(v.inf) || 0) / 100;
if (!(F > 0)) return "Escribe la cantidad futura.";
if (!(a >= 0)) return "Escribe los años.";
if (!(r >= 0)) return "La tasa no puede ser negativa.";
var vp = F / Math.pow(1 + r, a);
var res = [
  ["Valor presente (lo que tienes que invertir hoy)", vp, "eur"],
  ["Lo que ganarías por el camino", F - vp, "eur"],
  ["Factor de descuento", 1 / Math.pow(1 + r, a), "num"],
];
if (i > 0) res.push(["Poder de compra de esa cantidad en euros de hoy", F / Math.pow(1 + i, a), "eur"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un euro hoy vale más que un euro dentro de unos años, porque hoy lo puedes invertir. El valor presente "trae a hoy" una cantidad futura descontándola con una rentabilidad:</p>
<code class="formula">Valor presente = cantidad futura ÷ (1 + tasa)<sup>años</sup></code>
<p>Es la operación inversa del interés compuesto: si inviertes el valor presente a esa rentabilidad, tendrás la cantidad futura al final del plazo.</p>
<h2>Ejemplo</h2>
<p>Para tener 50.000 € dentro de 15 años con una rentabilidad del 5 % anual, hoy necesitas invertir 50.000 ÷ 1,05<sup>15</sup> = <strong>24.050,85 €</strong>. Y con una inflación del 2 %, esos 50.000 € futuros compran lo que hoy unos 37.150 €.</p>
<h2>Para qué sirve</h2>
<ul>
<li>Saber cuánto invertir hoy para un objetivo (estudios, jubilación, entrada de un piso).</li>
<li>Comparar cobrar una cantidad ahora o más dinero más tarde.</li>
<li>Valorar inversiones: es la base del VAN y del descuento de flujos.</li>
</ul>
""",
        "faq": [
            ("¿Qué tasa de descuento uso?", "La rentabilidad que podrías conseguir con ese dinero con un riesgo parecido: la de un depósito si es algo seguro, o la esperada de una cartera de fondos si es a largo plazo."),
            ("¿Qué prefiero, 10.000 € hoy o 12.000 € dentro de 4 años?", "Calcula el valor presente de los 12.000 €: con un 5 % anual son 9.872 €, menos que 10.000 €, así que te conviene cobrar hoy."),
            ("¿Qué diferencia hay con el VAN?", "El VAN suma los valores presentes de varios cobros y pagos a lo largo del tiempo, incluida la inversión inicial. El valor presente es el de una sola cantidad."),
        ],
        "relacionadas": ["valor-actual-neto-van", "interes-compuesto", "ahorro-objetivo", "inflacion"],
    },
{
        "slug": "ahorro-entrada-piso",
        "titulo": "Cuánto ahorrar para la entrada de un piso",
        "titulo_seo": "Cuánto dinero necesito ahorrar para la entrada de un piso y los gastos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto dinero necesitas para comprar un piso (entrada más gastos e impuestos) y cuánto tardarás en ahorrarlo con lo que guardas cada mes.",
        "palabras": ["ahorro entrada piso", "cuanto ahorrar para comprar un piso", "entrada piso 20 por ciento", "dinero necesario comprar vivienda", "ahorrar para la entrada", "cuanto necesito para comprar una casa", "entrada hipoteca"],
        "intro": "Escribe el precio del piso que quieres, la entrada que te pedirá el banco y el porcentaje de gastos de compra. Con lo que ya tienes y lo que ahorras cada mes, te decimos cuándo lo tendrás.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del piso", "valor": 220000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "ent", "etiqueta": "Entrada que no financia el banco", "valor": 20, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "gas", "etiqueta": "Impuestos y gastos de compra", "valor": 10, "min": 0, "max": 30, "paso": "any", "unidad": "%", "ayuda": "ITP o IVA, notaría, registro y gestoría: entre el 8 y el 13 % según la comunidad"},
            {"id": "tengo", "etiqueta": "Lo que ya tienes ahorrado", "valor": 15000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "mes", "etiqueta": "Lo que ahorras al mes", "valor": 600, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "rent", "etiqueta": "Rentabilidad anual de tus ahorros", "valor": 2, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var p = Number(v.precio), e = Number(v.ent) / 100, g = Number(v.gas) / 100, t = Number(v.tengo) || 0, m = Number(v.mes) || 0, r = (Number(v.rent) || 0) / 100;
if (!(p > 0)) return "Escribe el precio del piso.";
if (!(e >= 0 && g >= 0)) return "Revisa los porcentajes.";
var entrada = p * e, gastos = p * g, total = entrada + gastos;
var falta = Math.max(0, total - t);
var res = [
  ["Dinero que necesitas en total", total, "eur0"],
  ["Entrada", entrada, "eur0"],
  ["Impuestos y gastos", gastos, "eur0"],
  ["Hipoteca que pedirías", p - entrada, "eur0"],
  ["Te falta por ahorrar", falta, "eur0"],
];
if (falta === 0) { res.push(["Situación", "¡Ya tienes lo necesario para la entrada y los gastos!", "texto"]); return res; }
if (m <= 0) { res.push(["Situación", "Pon cuánto ahorras al mes para saber cuándo lo tendrás", "texto"]); return res; }
var rm = Math.pow(1 + r, 1 / 12) - 1, s = t, n = 0;
while (s < total && n < 1200) { s = s * (1 + rm) + m; n++; }
if (n >= 1200) res.push(["Tiempo", "Más de 100 años: necesitas ahorrar más", "texto"]);
else {
  res.push(["Tiempo para conseguirlo", Math.floor(n / 12) + " años y " + (n % 12) + " meses", "texto"]);
  var f = new Date(); f.setMonth(f.getMonth() + n);
  var meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
  res.push(["Lo tendrías hacia", meses[f.getMonth()] + " de " + f.getFullYear(), "texto"]);
}
return res;
""",
        "explicacion": """
<h2>Cuánto dinero hace falta</h2>
<p>Los bancos suelen financiar como máximo el <strong>80 % del precio</strong> (o del valor de tasación, si es menor), así que necesitas ahorrar el 20 % restante. Además hay que pagar los impuestos y gastos de la compra, que no entran en la hipoteca:</p>
<code class="formula">Dinero necesario = precio × % de entrada + precio × % de gastos</code>
<p>Los gastos dependen sobre todo del impuesto: en vivienda usada se paga el Impuesto de Transmisiones Patrimoniales (ITP), que fija cada comunidad autónoma, y en vivienda nueva el IVA del 10 % más el impuesto de actos jurídicos documentados. Súmale notaría, registro, gestoría y tasación. En total suelen ser entre un 8 y un 13 % del precio.</p>
<h2>Ejemplo</h2>
<p>Un piso de 220.000 € necesita 44.000 € de entrada y unos 22.000 € de gastos: <strong>66.000 €</strong>. Con 15.000 € ahorrados y 600 € al mes al 2 %, tardarías unos 6 años y 5 meses.</p>
<h2>Cómo llegar antes</h2>
<ul>
<li>Algunas comunidades tienen ITP reducido para jóvenes o familias numerosas.</li>
<li>Hay avales públicos (como la línea ICO para jóvenes) que permiten financiar hasta el 95 % en algunos casos.</li>
<li>Pon tus ahorros en una cuenta remunerada mientras tanto.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto se necesita ahorrado para comprar un piso de 200.000 €?", "Con una entrada del 20 % y un 10 % de gastos, unos 60.000 €: 40.000 de entrada y 20.000 de impuestos y gastos."),
            ("¿Se puede conseguir una hipoteca del 100 %?", "Es poco habitual. Algunos bancos la dan a perfiles muy solventes o para pisos de su cartera, y hay programas con aval público para jóvenes. Aun así, los gastos de compra hay que pagarlos."),
            ("¿Dónde guardo el dinero mientras ahorro?", "Si vas a comprar en pocos años, mejor algo sin riesgo de pérdidas: una cuenta remunerada, depósitos o Letras del Tesoro."),
        ],
        "relacionadas": ["cuanta-hipoteca-puedo-pagar", "hipoteca", "ahorro-objetivo", "alquilar-o-comprar"],
    },
{
        "slug": "gastos-hormiga",
        "titulo": "Gastos hormiga: cuánto suman los pequeños gastos diarios",
        "titulo_seo": "Gastos hormiga: cuánto gastas al año en cafés y caprichos y cuánto serían invertidos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto suman al mes, al año y en 10 años los pequeños gastos diarios (cafés, snacks, suscripciones) y cuánto tendrías si los invirtieras.",
        "palabras": ["gastos hormiga", "cuanto gasto en cafe al año", "efecto latte", "pequeños gastos diarios", "ahorrar en caprichos", "gasto diario al año", "suscripciones gasto anual"],
        "intro": "Escribe lo que gastas en cada pequeño capricho y cuántas veces a la semana. Te decimos cuánto suma y cuánto tendrías si invirtieras ese dinero.",
        "campos": [
            {"id": "cafe", "etiqueta": "Cafés fuera de casa (precio)", "valor": 1.8, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "cafen", "etiqueta": "Cafés a la semana", "valor": 7, "min": 0, "paso": 1},
            {"id": "snack", "etiqueta": "Snacks, bollería o refrescos (precio)", "valor": 2, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "snackn", "etiqueta": "Snacks a la semana", "valor": 4, "min": 0, "paso": 1},
            {"id": "otro", "etiqueta": "Otro gasto pequeño (comida a domicilio, lotería, tabaco…)", "valor": 15, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "otron", "etiqueta": "Veces a la semana", "valor": 1, "min": 0, "paso": "any"},
            {"id": "subs", "etiqueta": "Suscripciones que casi no usas (al mes)", "valor": 10, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "rent", "etiqueta": "Rentabilidad anual si lo inviertes", "valor": 6, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var n = function (k) { return Math.max(0, Number(v[k]) || 0); };
var semana = n("cafe") * n("cafen") + n("snack") * n("snackn") + n("otro") * n("otron");
var mes = semana * 52 / 12 + n("subs");
if (mes <= 0) return "Añade al menos un gasto.";
var r = n("rent") / 100, rm = Math.pow(1 + r, 1 / 12) - 1;
var fv = function (anios) { var s = 0; for (var i = 0; i < anios * 12; i++) s = s * (1 + rm) + mes; return s; };
return [
  ["Gasto al año", mes * 12, "eur0"],
  ["Gasto al mes", mes, "eur"],
  ["Gasto al día (de media)", mes * 12 / 365, "eur"],
  ["Gasto en 10 años", mes * 120, "eur0"],
  ["Invertido durante 10 años", fv(10), "eur0"],
  ["Invertido durante 30 años", fv(30), "eur0"],
];
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Los gastos hormiga son pequeños gastos que no notas uno a uno pero que se repiten mucho. Sumamos lo que gastas a la semana, lo pasamos a meses (52 semanas ÷ 12 meses) y añadimos las suscripciones:</p>
<code class="formula">Gasto al mes = gasto semanal × 52 ÷ 12 + suscripciones</code>
<p>Después calculamos cuánto tendrías si cada mes invirtieras ese dinero con interés compuesto a la rentabilidad que pongas.</p>
<h2>Ejemplo</h2>
<p>Un café diario de 1,80 €, cuatro snacks de 2 € a la semana, un pedido a domicilio de 15 € semanal y 10 € de suscripciones suman unos <strong>164 € al mes</strong>, casi 2.000 € al año. Invertidos al 6 % durante 30 años serían más de 160.000 €.</p>
<h2>No se trata de no darse caprichos</h2>
<p>La idea no es eliminarlos todos, sino saber cuánto cuestan y decidir cuáles merecen la pena. Recortar los que menos disfrutas suele ser la forma más fácil de empezar a ahorrar.</p>
""",
        "faq": [
            ("¿Qué son los gastos hormiga?", "Pequeños gastos frecuentes y casi automáticos (cafés, snacks, comisiones, suscripciones olvidadas) que al final del año suman mucho."),
            ("¿Cómo los detecto?", "Revisa los movimientos de tu tarjeta de un mes y marca los gastos pequeños que se repiten. Muchas apps bancarias los agrupan por categorías."),
            ("¿Qué rentabilidad pongo?", "Para un fondo indexado global a largo plazo se suele usar entre un 5 y un 7 % anual. Para una cuenta remunerada, entre un 1 y un 3 %."),
        ],
        "relacionadas": ["cuanto-cuesta-fumar", "interes-compuesto", "tasa-de-ahorro", "coste-oportunidad"],
    },
{
        "slug": "coste-oportunidad",
        "titulo": "Coste de oportunidad de un gasto",
        "titulo_seo": "Coste de oportunidad: cuánto te cuesta de verdad un gasto si lo invirtieras",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el coste de oportunidad de una compra: cuánto dinero tendrías dentro de unos años si en vez de gastarlo lo invirtieras.",
        "palabras": ["coste de oportunidad", "coste de oportunidad calcular", "cuanto valdria si lo invierto", "gastar o invertir", "precio real de un capricho", "coste oportunidad compra", "invertir en vez de gastar"],
        "intro": "Escribe el precio de lo que quieres comprar, si es un gasto único o mensual, la rentabilidad que podrías conseguir y en cuántos años.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del gasto", "valor": 1200, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "tipo", "etiqueta": "Tipo de gasto", "tipo": "opciones", "valor": "unico", "opciones": [("unico", "Un gasto único (un móvil, un viaje…)"), ("mes", "Un gasto cada mes (un coche mejor, una suscripción…)")]},
            {"id": "rent", "etiqueta": "Rentabilidad anual que podrías conseguir", "valor": 6, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Años", "valor": 20, "min": 1, "max": 70, "paso": 1, "unidad": "años"},
            {"id": "sueldo", "etiqueta": "Lo que ganas por hora (opcional)", "valor": 12, "min": 0, "paso": "any", "unidad": "€/h"},
        ],
        "calculo": r"""
var x = Number(v.imp), r = Number(v.rent) / 100, a = Math.floor(Number(v.anios)), h = Number(v.sueldo) || 0;
if (!(x > 0)) return "Escribe el importe del gasto.";
if (!(r >= 0 && a >= 1)) return "Revisa la rentabilidad y los años.";
var fv, gastado;
if (v.tipo === "mes") {
  var rm = Math.pow(1 + r, 1 / 12) - 1, s = 0;
  for (var i = 0; i < a * 12; i++) s = s * (1 + rm) + x;
  fv = s; gastado = x * 12 * a;
} else { fv = x * Math.pow(1 + r, a); gastado = x; }
var res = [
  ["Lo que tendrías invertido", fv, "eur0"],
  ["Dinero que gastas", gastado, "eur0"],
  ["Coste de oportunidad (lo que dejas de ganar)", fv - gastado, "eur0"],
  ["El gasto cuesta de verdad", (fv / gastado).toFixed(1).replace(".", ",") + " veces su precio", "texto"],
];
if (h > 0) res.push(["Horas de trabajo que te cuesta el gasto", gastado / h, "num"]);
return res;
""",
        "explicacion": """
<h2>Qué es el coste de oportunidad</h2>
<p>Cuando gastas dinero, no solo pierdes ese dinero: también pierdes lo que habría crecido si lo hubieras invertido. Eso es el <strong>coste de oportunidad</strong>.</p>
<code class="formula">Gasto único: valor futuro = importe × (1 + rentabilidad)<sup>años</sup></code>
<code class="formula">Gasto mensual: suma de cada cuota invertida con interés compuesto mensual</code>
<h2>Ejemplo</h2>
<p>Los 1.200 € de un móvil, invertidos al 6 % durante 20 años, serían unos <strong>3.850 €</strong>: el gasto te cuesta más de 3 veces su precio.</p>
<p>Si ganas 12 € la hora, ese móvil son 100 horas de trabajo.</p>
<h2>Úsalo con cabeza</h2>
<p>No sirve para dejar de gastar en todo, sino para decidir mejor en los gastos grandes o repetidos. Un gasto que te hace la vida mejor puede valer su coste de oportunidad; uno que apenas notas, seguramente no.</p>
""",
        "faq": [
            ("¿Qué rentabilidad uso?", "La de la alternativa realista: si no gastaras ese dinero, ¿dónde lo pondrías? Una cuenta remunerada (1 a 3 %) o un fondo indexado a largo plazo (históricamente, 5 a 7 % anual con altibajos)."),
            ("¿Tiene en cuenta la inflación?", "No: el resultado está en euros de dentro de unos años. Si quieres verlo en poder de compra de hoy, resta la inflación a la rentabilidad (por ejemplo, 6 % − 2 % = 4 %)."),
            ("¿Y si el gasto es una inversión, como un curso?", "Entonces compara su coste de oportunidad con lo que esperas ganar gracias a él: si un curso te sube el sueldo, puede compensar de sobra."),
        ],
        "relacionadas": ["gastos-hormiga", "interes-compuesto", "cuanto-gano-por-minuto", "coste-por-uso"],
    },
{
        "slug": "patrimonio-neto",
        "titulo": "Patrimonio neto: lo que tienes menos lo que debes",
        "titulo_seo": "Calcular mi patrimonio neto personal: activos menos deudas",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula tu patrimonio neto sumando lo que tienes (ahorros, inversiones, vivienda, coche) y restando lo que debes (hipoteca, préstamos, tarjetas).",
        "palabras": ["patrimonio neto", "calcular patrimonio neto", "patrimonio personal", "activos menos pasivos", "cuanto dinero tengo realmente", "net worth calculadora", "patrimonio neto por edad"],
        "intro": "Rellena lo que vale cada cosa que tienes y lo que te queda por pagar de cada deuda. Usa valores realistas: lo que te darían hoy si lo vendieras.",
        "campos": [
            {"id": "liq", "etiqueta": "Dinero en cuentas y efectivo", "valor": 12000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "inv", "etiqueta": "Inversiones (fondos, acciones, planes de pensiones)", "valor": 20000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "viv", "etiqueta": "Valor de tu vivienda", "valor": 200000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "otros", "etiqueta": "Otros bienes (otros inmuebles, coche, negocio)", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "hip", "etiqueta": "Hipoteca pendiente", "valor": 120000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "prest", "etiqueta": "Préstamos pendientes (coche, personales, estudios)", "valor": 8000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "tarj", "etiqueta": "Deuda de tarjetas y otras", "valor": 0, "min": 0, "paso": 100, "unidad": "€"},
        ],
        "calculo": r"""
var n = function (k) { return Math.max(0, Number(v[k]) || 0); };
var act = n("liq") + n("inv") + n("viv") + n("otros");
var pas = n("hip") + n("prest") + n("tarj");
if (act + pas === 0) return "Rellena al menos un valor.";
var pn = act - pas;
var r = [
  ["Patrimonio neto", pn, "eur0"],
  ["Lo que tienes (activos)", act, "eur0"],
  ["Lo que debes (deudas)", pas, "eur0"],
  ["Patrimonio sin contar la vivienda", pn - n("viv") + n("hip"), "eur0"],
  ["Patrimonio líquido (cuentas e inversiones menos deudas no hipotecarias)", n("liq") + n("inv") - n("prest") - n("tarj"), "eur0"],
];
if (act > 0) r.push(["Endeudamiento (deudas ÷ activos)", pas / act * 100, "pct"]);
if (pn < 0) r.push(["Situación", "Debes más de lo que tienes: prioriza reducir deudas, empezando por las de interés más alto", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Patrimonio neto = activos (lo que tienes) − pasivos (lo que debes)</code>
<p>Es la mejor foto de tu salud financiera: un sueldo alto no sirve de mucho si se va todo en deudas, y alguien con un sueldo modesto puede tener un buen patrimonio si ahorra e invierte.</p>
<h2>Ejemplo</h2>
<p>Con 12.000 € en cuentas, 20.000 € invertidos, una casa de 200.000 € y un coche de 10.000 €, y una hipoteca de 120.000 € y un préstamo de 8.000 €: el patrimonio neto es de <strong>114.000 €</strong>. Sin contar la vivienda (ni su hipoteca), son 34.000 €.</p>
<h2>Consejos</h2>
<ul>
<li>Valora la vivienda y el coche por lo que te darían hoy, no por lo que pagaste.</li>
<li>Calcúlalo una vez al año para ver cómo evoluciona: lo importante es que crezca.</li>
<li>El patrimonio sin la vivienda indica mejor cuánto dinero podrías usar si lo necesitaras.</li>
</ul>
""",
        "faq": [
            ("¿Cuenta la vivienda en el patrimonio neto?", "Sí, su valor de mercado cuenta como activo y la hipoteca como deuda. Pero como no se puede gastar sin venderla, conviene mirar también el patrimonio sin la vivienda."),
            ("¿Es malo tener patrimonio neto negativo?", "Es normal al principio, por ejemplo con un préstamo de estudios o recién comprada una casa con mucha financiación. Lo importante es que vaya subiendo con los años."),
            ("¿El plan de pensiones cuenta?", "Sí, aunque no lo puedas rescatar hasta la jubilación (salvo excepciones). Ten en cuenta que al rescatarlo pagarás impuestos."),
        ],
        "relacionadas": ["tasa-de-ahorro", "fondo-de-emergencia", "independencia-financiera", "plan-pagar-deudas"],
    },
{
        "slug": "dividendos-necesarios-vivir",
        "titulo": "Cuánto dinero necesito para vivir de dividendos",
        "titulo_seo": "Cuánto dinero invertido necesito para vivir de los dividendos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula qué cartera de acciones necesitas para cobrar una cantidad al mes en dividendos según su rentabilidad por dividendo y los impuestos.",
        "palabras": ["vivir de dividendos", "cuanto dinero para vivir de dividendos", "cartera dividendos 1000 euros al mes", "rentabilidad por dividendo", "dividend yield cartera", "ingresos pasivos dividendos", "dividendos al mes"],
        "intro": "Escribe cuánto quieres cobrar al mes, la rentabilidad por dividendo media de tu cartera y el porcentaje de impuestos. Si ya tienes algo invertido, te decimos cuánto te falta.",
        "campos": [
            {"id": "mes", "etiqueta": "Dinero que quieres cobrar al mes (neto)", "valor": 1000, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "yield", "etiqueta": "Rentabilidad por dividendo de la cartera", "valor": 4, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "imp", "etiqueta": "Impuestos sobre los dividendos", "valor": 19, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "tengo", "etiqueta": "Lo que ya tienes invertido", "valor": 50000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "aport", "etiqueta": "Lo que inviertes al mes", "valor": 500, "min": 0, "paso": 50, "unidad": "€"},
        ],
        "calculo": r"""
var m = Number(v.mes), y = Number(v.yield) / 100, t = (Number(v.imp) || 0) / 100, c = Number(v.tengo) || 0, ap = Number(v.aport) || 0;
if (!(m > 0)) return "Escribe cuánto quieres cobrar al mes.";
if (!(y > 0)) return "La rentabilidad por dividendo tiene que ser mayor que 0.";
if (!(t >= 0 && t < 1)) return "Los impuestos tienen que estar entre 0 y 100 %.";
var cart = m * 12 / (y * (1 - t));
var falta = Math.max(0, cart - c);
var r = [
  ["Cartera necesaria", cart, "eur0"],
  ["Dividendos brutos al año", cart * y, "eur0"],
  ["Impuestos al año", cart * y * t, "eur0"],
  ["Te falta invertir", falta, "eur0"],
  ["Dividendos netos que cobrarías hoy al mes", c * y * (1 - t) / 12, "eur"],
];
if (falta > 0 && ap > 0) {
  var rm = Math.pow(1 + y * (1 - t), 1 / 12) - 1, s = c, n = 0;
  while (s < cart && n < 1200) { s = s * (1 + rm) + ap; n++; }
  r.push(["Tiempo reinvirtiendo los dividendos (sin contar revalorización)", n >= 1200 ? "Más de 100 años" : Math.floor(n / 12) + " años y " + (n % 12) + " meses", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Cartera necesaria = dinero al año ÷ (rentabilidad por dividendo × (1 − impuestos))</code>
<p>La <strong>rentabilidad por dividendo</strong> (dividend yield) es el dividendo anual de una acción dividido entre su precio. Una cartera de empresas que reparten mucho suele estar entre el 3 y el 5 %.</p>
<p>En España, al cobrar los dividendos se retiene el 19 % según el <a href="https://sede.agenciatributaria.gob.es/static_files/Sede/Programas_ayuda/Retenciones/2026/CUADRO_TIPOS_RETENCION_IRPF_2026.pdf" rel="nofollow">cuadro de retenciones de 2026 de la Agencia Tributaria</a>. En la renta, la base del ahorro sube por tramos, así que con dividendos altos el tipo medio puede ser mayor. Las acciones extranjeras pueden tener además retención en su país de origen.</p>
<h2>Ejemplo</h2>
<p>Para cobrar 1.000 € netos al mes con un 4 % de dividendo y un 19 % de impuestos necesitas 12.000 ÷ (0,04 × 0,81) = <strong>370.370 €</strong> invertidos.</p>
<h2>Ten en cuenta</h2>
<p>Las empresas pueden recortar sus dividendos en una crisis, y un dividendo muy alto a veces es señal de problemas. Diversifica entre muchas empresas y sectores.</p>
""",
        "faq": [
            ("¿Cuánto hace falta para cobrar 500 € al mes en dividendos?", "Con un 4 % de rentabilidad por dividendo y un 19 % de impuestos, unos 185.000 €."),
            ("¿Es mejor vivir de dividendos o vender participaciones?", "Fiscalmente, en España vender participaciones de un fondo solo tributa por la ganancia, mientras que el dividendo tributa entero. Muchos inversores prefieren fondos de acumulación y vender poco a poco."),
            ("¿El tiempo calculado incluye la subida de las acciones?", "No: suponemos que solo reinviertes los dividendos y tus aportaciones. Si las acciones se revalorizan, llegarás antes."),
        ],
        "relacionadas": ["dividendos", "independencia-financiera", "cuanto-me-dura-mi-ahorro", "interes-compuesto"],
    },
{
        "slug": "coast-fire",
        "titulo": "Coast FIRE: cuánto necesito invertido para dejar de ahorrar",
        "titulo_seo": "Coast FIRE: cuánto necesito tener invertido para dejar de ahorrar para la jubilación",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula tu número Coast FIRE: el dinero que necesitas tener invertido hoy para que, sin aportar más, crezca hasta lo que necesitas para jubilarte.",
        "palabras": ["coast fire", "coast fire calculadora", "numero coast fire", "dejar de ahorrar jubilacion", "fire españa", "independencia financiera coast", "barista fire"],
        "intro": "Escribe tu edad, a qué edad quieres jubilarte, cuánto gastarás al año entonces (en euros de hoy) y lo que tienes invertido.",
        "campos": [
            {"id": "edad", "etiqueta": "Tu edad", "valor": 32, "min": 0, "max": 100, "paso": 1, "unidad": "años"},
            {"id": "jub", "etiqueta": "Edad a la que quieres jubilarte", "valor": 65, "min": 1, "max": 100, "paso": 1, "unidad": "años"},
            {"id": "gasto", "etiqueta": "Gasto anual que cubrirán tus inversiones (en euros de hoy)", "valor": 18000, "min": 0, "paso": 500, "unidad": "€"},
            {"id": "tasa", "etiqueta": "Tasa de retirada segura", "valor": 4, "min": 0.1, "paso": "any", "unidad": "%"},
            {"id": "rent", "etiqueta": "Rentabilidad real anual (descontada la inflación)", "valor": 4, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "tengo", "etiqueta": "Lo que ya tienes invertido", "valor": 60000, "min": 0, "paso": 1000, "unidad": "€"},
        ],
        "calculo": r"""
var e = Number(v.edad), j = Number(v.jub), g = Number(v.gasto), w = Number(v.tasa) / 100, r = Number(v.rent) / 100, c = Number(v.tengo) || 0;
if (!(j > e)) return "La edad de jubilación tiene que ser mayor que tu edad.";
if (!(g > 0)) return "Escribe el gasto anual.";
if (!(w > 0 && r >= 0)) return "Revisa la tasa de retirada y la rentabilidad.";
var fire = g / w, n = j - e;
var coast = fire / Math.pow(1 + r, n);
var res = [
  ["Tu número Coast FIRE (lo que necesitas hoy)", coast, "eur0"],
  ["Número FIRE a la jubilación (en euros de hoy)", fire, "eur0"],
  ["Lo que tienes ahora", c, "eur0"],
];
if (c >= coast) {
  res.push(["Situación", "¡Ya has llegado! Sin aportar más, tu dinero llegaría a " + Math.round(c * Math.pow(1 + r, n)).toLocaleString("es-ES") + " € a los " + j + " años", "texto"]);
} else {
  res.push(["Te falta", coast - c, "eur0"]);
  if (c > 0 && r > 0) {
    var edadCoast = Math.log(fire / c) / Math.log(1 + r);
    res.push(["Sin aportar más, llegarías al número FIRE a los", e + edadCoast, "anios"]);
  }
}
return res;
""",
        "explicacion": """
<h2>Qué es Coast FIRE</h2>
<p>FIRE (independencia financiera, jubilación anticipada) es tener invertido lo suficiente para vivir de ello. <strong>Coast FIRE</strong> es un paso intermedio: tener ya invertido lo necesario para que, sin aportar nada más, el interés compuesto lo haga crecer hasta tu número FIRE a la edad de jubilación. A partir de ahí solo necesitas ganar lo que gastas.</p>
<code class="formula">Número FIRE = gasto anual ÷ tasa de retirada</code>
<code class="formula">Número Coast FIRE = número FIRE ÷ (1 + rentabilidad real)<sup>años hasta la jubilación</sup></code>
<p>Trabajamos con rentabilidad <strong>real</strong> (descontada la inflación) para que todo esté en euros de hoy.</p>
<h2>Ejemplo</h2>
<p>Con 32 años, para cubrir 18.000 € al año a los 65 con la regla del 4 % necesitas 450.000 €. Con un 4 % real anual durante 33 años, te basta con tener hoy unos <strong>123.000 €</strong>. Si tienes 60.000 €, te faltan unos 63.000 €.</p>
<p>Recuerda que en España la pensión pública cubrirá parte de tus gastos: pon como gasto solo lo que quieras cubrir con tus inversiones.</p>
""",
        "faq": [
            ("¿Qué rentabilidad real pongo?", "Para una cartera de fondos indexados mayoritariamente en acciones se suele usar entre un 3 y un 5 % real anual. Cuanto más prudente, más seguro el resultado."),
            ("¿Qué es la tasa de retirada del 4 %?", "Es la regla que dice que sacando el 4 % de la cartera el primer año, y subiéndolo con la inflación, el dinero suele durar al menos 30 años. Para jubilaciones más largas, mejor un 3 o 3,5 %."),
            ("¿Y Barista FIRE?", "Es parecido: tienes suficiente invertido para cubrir parte de tus gastos y trabajas a tiempo parcial para el resto."),
        ],
        "relacionadas": ["independencia-financiera", "cuanto-me-dura-mi-ahorro", "ahorro-mensual-jubilacion", "interes-compuesto"],
    },
{
        "slug": "aportaciones-periodicas-dca",
        "titulo": "Inversión periódica (DCA): precio medio con aportaciones fijas",
        "titulo_seo": "Dollar cost averaging (DCA): cuánto compras invirtiendo lo mismo cada mes",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántas participaciones compras invirtiendo la misma cantidad cada mes a precios distintos, tu precio medio y tu ganancia con el precio actual.",
        "palabras": ["dca", "dollar cost averaging", "aportaciones periodicas", "invertir cada mes misma cantidad", "precio medio aportaciones", "promediar coste", "inversion periodica fondos"],
        "intro": "Escribe cuánto inviertes cada vez y los precios de cada compra, separados por punto y coma. Te decimos tu precio medio y cómo vas con el precio actual.",
        "campos": [
            {"id": "cuota", "etiqueta": "Cantidad que inviertes cada vez", "valor": 200, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "precios", "etiqueta": "Precios de cada compra", "tipo": "texto", "valor": "50; 45; 40; 42; 48; 55", "ejemplo": "Por ejemplo: 50; 45; 40; 42 (un precio por compra)"},
            {"id": "actual", "etiqueta": "Precio actual", "valor": 52, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var q = Number(v.cuota), a = Number(v.actual) || 0;
if (!(q > 0)) return "Escribe la cantidad que inviertes cada vez.";
var ps = String(v.precios || "").split(/[;\n]+/).map(function (s) { s = s.trim(); if (!s) return NaN; return Number(s.indexOf(",") >= 0 || /^\d{1,3}(\.\d{3})+$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s); }).filter(function (x) { return !isNaN(x); });
if (!ps.length) return "Escribe al menos un precio.";
for (var i = 0; i < ps.length; i++) if (!(ps[i] > 0)) return "Todos los precios tienen que ser mayores que 0.";
var part = 0; ps.forEach(function (p) { part += q / p; });
var inv = q * ps.length;
var media = ps.reduce(function (s, p) { return s + p; }, 0) / ps.length;
var r = [
  ["Tu precio medio de compra", inv / part, "eur"],
  ["Media simple de los precios", media, "eur"],
  ["Participaciones compradas", part, "num"],
  ["Dinero invertido", inv, "eur"],
];
if (a > 0) {
  var val = part * a;
  r.push(["Valor actual", val, "eur"]);
  r.push([val >= inv ? "Ganancia" : "Pérdida", Math.abs(val - inv), "eur"]);
  r.push(["Rentabilidad", (val - inv) / inv * 100, "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>Con el <strong>dollar cost averaging</strong> (DCA) inviertes la misma cantidad cada mes, pase lo que pase. Cuando el precio está bajo compras más participaciones y cuando está alto, menos. Por eso tu precio medio queda <strong>por debajo de la media de los precios</strong>.</p>
<code class="formula">Participaciones de cada compra = cantidad ÷ precio</code>
<code class="formula">Precio medio = total invertido ÷ participaciones totales</code>
<h2>Ejemplo</h2>
<p>Inviertes 200 € seis meses a 50, 45, 40, 42, 48 y 55 €. La media de los precios es 46,67 €, pero tu precio medio es de unos <strong>46,14 €</strong> porque compraste más cuando estaba barato. Con el precio a 52 €, vas ganando un 12,7 %.</p>
<h2>Ventajas</h2>
<ul>
<li>Quita la presión de acertar el mejor momento para entrar.</li>
<li>Crea el hábito de invertir y suaviza el efecto de las caídas.</li>
<li>Encaja con invertir una parte del sueldo cada mes.</li>
</ul>
""",
        "faq": [
            ("¿Es mejor el DCA que invertir todo de golpe?", "Si ya tienes el dinero, estadísticamente invertirlo de golpe suele dar más rentabilidad porque los mercados suben más veces de las que bajan. Pero el DCA reduce el riesgo de entrar justo antes de una caída y es más llevadero."),
            ("¿Cada cuánto debo aportar?", "Lo más habitual es cada mes, al cobrar el sueldo. Fíjate en que las comisiones por compra no se coman las aportaciones pequeñas."),
            ("¿Sirve para criptomonedas?", "Sí, el cálculo es el mismo. Pon los precios de cada compra en euros."),
        ],
        "relacionadas": ["precio-medio-acciones", "interes-compuesto", "rentabilidad-inversion", "comisiones-fondos-inversion"],
    },
{
        "slug": "rebalanceo-cartera",
        "titulo": "Rebalanceo de cartera: cuánto comprar o vender",
        "titulo_seo": "Rebalancear cartera: cuánto comprar o vender de cada fondo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto tienes que comprar o vender de cada fondo o activo para volver al reparto que quieres en tu cartera, con o sin dinero nuevo.",
        "palabras": ["rebalanceo cartera", "rebalancear cartera", "rebalanceo fondos indexados", "reparto cartera porcentajes", "cuanto comprar de cada fondo", "asset allocation rebalanceo", "cartera 80 20"],
        "intro": "Escribe el valor actual de cada parte de tu cartera, el porcentaje que quieres de cada una y, si vas a aportar, el dinero nuevo. Deja a 0 las que no uses.",
        "campos": [
            {"id": "a", "etiqueta": "Valor actual de la renta variable (acciones)", "valor": 42000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "pa", "etiqueta": "Porcentaje que quieres de renta variable", "valor": 70, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "b", "etiqueta": "Valor actual de la renta fija (bonos)", "valor": 12000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "pb", "etiqueta": "Porcentaje que quieres de renta fija", "valor": 25, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "c", "etiqueta": "Valor actual de otro activo (liquidez, oro…)", "valor": 1000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "pc", "etiqueta": "Porcentaje que quieres del otro activo", "valor": 5, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "nuevo", "etiqueta": "Dinero nuevo que vas a aportar", "valor": 0, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "modo", "etiqueta": "Forma de rebalancear", "tipo": "opciones", "valor": "todo", "opciones": [("todo", "Comprando y vendiendo lo necesario"), ("solo", "Solo con el dinero nuevo, sin vender")]},
        ],
        "calculo": r"""
var val = [Number(v.a) || 0, Number(v.b) || 0, Number(v.c) || 0], obj = [Number(v.pa) || 0, Number(v.pb) || 0, Number(v.pc) || 0];
var nom = ["Renta variable", "Renta fija", "Otro activo"], nuevo = Number(v.nuevo) || 0;
var sp = obj[0] + obj[1] + obj[2];
if (Math.abs(sp - 100) > 0.01) return "Los porcentajes que quieres tienen que sumar 100 (ahora suman " + sp + ").";
var tot = val[0] + val[1] + val[2] + nuevo;
if (!(tot > 0)) return "Escribe el valor de tu cartera.";
var r = [["Valor total de la cartera (con el dinero nuevo)", tot, "eur0"]];
var objE = obj.map(function (p) { return tot * p / 100; });
var dif = objE.map(function (x, i) { return x - val[i]; });
if (v.modo === "solo") {
  var falt = dif.map(function (d) { return Math.max(0, d); }), sf = falt[0] + falt[1] + falt[2];
  for (var i = 0; i < 3; i++) if (val[i] > 0 || obj[i] > 0) r.push([nom[i] + ": compra", sf > 0 ? falt[i] / sf * nuevo : 0, "eur0"]);
  if (nuevo < sf - 0.5) r.push(["Aviso", "Con el dinero nuevo no llegas al reparto exacto: te acercas todo lo posible sin vender", "texto"]);
} else {
  for (var k = 0; k < 3; k++) if (val[k] > 0 || obj[k] > 0) r.push([nom[k] + (dif[k] >= 0 ? ": compra" : ": vende"), Math.abs(dif[k]), "eur0"]);
}
for (var m = 0; m < 3; m++) if (val[m] > 0 || obj[m] > 0) r.push([nom[m] + ": porcentaje actual", (val[0] + val[1] + val[2]) > 0 ? val[m] / (val[0] + val[1] + val[2]) * 100 : 0, "pct"]);
return r;
""",
        "explicacion": """
<h2>Por qué rebalancear</h2>
<p>Con el tiempo, lo que más sube pesa cada vez más en tu cartera y el riesgo cambia sin que te des cuenta. <strong>Rebalancear</strong> es volver al reparto que elegiste: vender un poco de lo que ha subido y comprar lo que se ha quedado atrás.</p>
<code class="formula">Objetivo de cada activo = valor total × porcentaje objetivo</code>
<code class="formula">Compra o venta = objetivo − valor actual</code>
<p>Si eliges rebalancear solo con dinero nuevo, repartimos la aportación entre los activos que están por debajo de su objetivo, sin vender nada.</p>
<h2>Ejemplo</h2>
<p>Una cartera de 55.000 € con 42.000 en acciones (76 %), 12.000 en bonos (22 %) y 1.000 en liquidez (2 %), y un objetivo de 70/25/5: hay que vender 3.500 € de acciones y comprar 1.750 € de bonos y 1.750 € de liquidez.</p>
<h2>Cada cuánto</h2>
<p>Lo habitual es una vez al año, o cuando un activo se desvía más de 5 puntos de su objetivo. En España, traspasar entre fondos de inversión no tributa, pero vender ETF o acciones sí.</p>
""",
        "faq": [
            ("¿Rebalancear hace perder rentabilidad?", "A veces un poco, porque vendes lo que más sube. A cambio mantienes el nivel de riesgo que elegiste, que es el objetivo."),
            ("¿Cómo rebalanceo sin pagar impuestos?", "Con fondos de inversión, mediante traspasos, que no tributan en España. O usando solo las aportaciones nuevas para comprar lo que se ha quedado atrás."),
            ("¿Qué reparto elijo?", "Depende de tu edad, tu plazo y cuánto toleras las caídas. La calculadora de cartera por edad te da un punto de partida."),
        ],
        "relacionadas": ["cartera-por-edad", "rentabilidad-cartera", "porcentaje-de-un-total", "comisiones-fondos-inversion"],
    },
{
        "slug": "cartera-por-edad",
        "titulo": "Reparto de la cartera según la edad: acciones y bonos",
        "titulo_seo": "Qué porcentaje de acciones y bonos tener según tu edad",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula qué parte de tu cartera poner en acciones y en renta fija según tu edad y tu perfil de riesgo, con las reglas 100, 110 y 120 menos la edad.",
        "palabras": ["cartera por edad", "regla 100 menos edad", "porcentaje acciones bonos edad", "asset allocation edad", "cuanto invertir en renta variable", "regla 120 menos edad", "perfil de riesgo cartera"],
        "intro": "Escribe tu edad, cuánto vas a invertir y tu perfil. Es una regla orientativa para empezar, no un consejo personalizado.",
        "campos": [
            {"id": "edad", "etiqueta": "Tu edad", "valor": 35, "min": 0, "max": 110, "paso": 1, "unidad": "años"},
            {"id": "perfil", "etiqueta": "Perfil de riesgo", "tipo": "opciones", "valor": 110, "opciones": [(100, "Prudente (100 − edad)"), (110, "Moderado (110 − edad)"), (120, "Decidido (120 − edad)")]},
            {"id": "cap", "etiqueta": "Dinero que vas a invertir", "valor": 20000, "min": 0, "paso": 100, "unidad": "€"},
        ],
        "calculo": r"""
var e = Number(v.edad), base = Number(v.perfil), c = Number(v.cap) || 0;
if (!(e >= 0 && e <= 110)) return "Escribe una edad válida.";
var rv = Math.max(10, Math.min(100, base - e)), rf = 100 - rv;
var r = [
  ["Renta variable (acciones)", rv, "pct"],
  ["Renta fija (bonos, depósitos)", rf, "pct"],
];
if (c > 0) { r.push(["En acciones", c * rv / 100, "eur0"]); r.push(["En renta fija", c * rf / 100, "eur0"]); }
r.push(["Perfil de la cartera", rv >= 80 ? "Muy agresiva: grandes subidas y bajadas" : rv >= 60 ? "Dinámica" : rv >= 40 ? "Equilibrada" : "Conservadora", "texto"]);
r.push(["Caída posible en un año muy malo (orientativa)", rv * 0.5 + rf * 0.1, "pct"]);
return r;
""",
        "explicacion": """
<h2>La regla</h2>
<p>Una regla muy usada para empezar es restar tu edad a un número según tu perfil:</p>
<code class="formula">% en acciones = 100, 110 o 120 − edad</code>
<p>El resto va a renta fija. La idea es que cuanto más joven eres, más tiempo tienes para recuperarte de las caídas de la bolsa, y que conforme te acercas a necesitar el dinero conviene reducir el riesgo. Ponemos un mínimo del 10 % en acciones.</p>
<h2>Ejemplo</h2>
<p>Con 35 años y perfil moderado: 110 − 35 = <strong>75 % en acciones</strong> y 25 % en renta fija. Con 20.000 €, 15.000 en un fondo de acciones y 5.000 en renta fija.</p>
<h2>La caída posible</h2>
<p>Como referencia, en las peores crisis la bolsa mundial ha llegado a caer cerca de un 50 % y la renta fija de calidad, mucho menos. Calculamos una caída orientativa suponiendo un 50 % en acciones y un 10 % en renta fija. Si esa cifra en euros te quitaría el sueño, elige un perfil más prudente.</p>
""",
        "faq": [
            ("¿Qué regla me conviene?", "La de 100 es la más prudente y la de 120 la más agresiva. Hoy, con vidas más largas, muchos usan 110 o 120. Lo importante es poder aguantar las caídas sin vender."),
            ("¿Y el fondo de emergencia?", "Va aparte: antes de invertir, guarda de 3 a 6 meses de gastos en una cuenta. La regla se aplica al dinero que no vas a necesitar en años."),
            ("¿Cada cuánto cambio el reparto?", "Puedes revisarlo una vez al año al rebalancear la cartera, bajando un punto de acciones por año."),
        ],
        "relacionadas": ["rebalanceo-cartera", "rentabilidad-cartera", "fondo-de-emergencia", "interes-compuesto"],
    },
{
        "slug": "rentabilidad-cartera",
        "titulo": "Rentabilidad de una cartera con varios fondos",
        "titulo_seo": "Rentabilidad media ponderada de una cartera de fondos o acciones",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad total de tu cartera a partir del peso y la rentabilidad de cada fondo, acción o activo, y la ganancia en euros.",
        "palabras": ["rentabilidad cartera", "rentabilidad ponderada cartera", "rentabilidad media fondos", "calcular rentabilidad cartera", "rentabilidad total inversiones", "peso cartera rentabilidad", "rentabilidad media ponderada"],
        "intro": "Escribe cada activo como 'valor a rentabilidad %', separados por punto y coma. Por ejemplo: 10000 a 8; 5000 a 3; 2000 a -5.",
        "campos": [
            {"id": "act", "etiqueta": "Activos (valor invertido a rentabilidad %)", "tipo": "texto", "valor": "10000 a 8; 5000 a 3; 2000 a -5", "ejemplo": "Por ejemplo: 10000 a 8; 5000 a 3"},
        ],
        "calculo": r"""
var partes = String(v.act || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(Boolean);
if (!partes.length) return "Escribe al menos un activo, por ejemplo: 10000 a 8.";
var num = function (s) { return Number(s.indexOf(",") >= 0 || /^\d{1,3}(\.\d{3})+$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s); };
var tot = 0, gan = 0, mejor = null, peor = null;
for (var i = 0; i < partes.length; i++) {
  var m = partes[i].match(/^([\d.,]+)\s*(?:€)?\s*(?:a|al|x|@|:)\s*(-?[\d.,]+)\s*%?$/i);
  if (!m) return "No entiendo '" + partes[i] + "'. Escríbelo como 'valor a rentabilidad', por ejemplo: 10000 a 8.";
  var x = num(m[1]), rr = Number(m[2].replace(",", "."));
  if (!(x > 0) || isNaN(rr)) return "Revisa '" + partes[i] + "'.";
  tot += x; gan += x * rr / 100;
  if (mejor === null || rr > mejor[1]) mejor = [i + 1, rr];
  if (peor === null || rr < peor[1]) peor = [i + 1, rr];
}
return [
  ["Rentabilidad de la cartera", gan / tot * 100, "pct"],
  [gan >= 0 ? "Ganancia total" : "Pérdida total", Math.abs(gan), "eur"],
  ["Dinero invertido", tot, "eur"],
  ["Valor final", tot + gan, "eur"],
  ["Mejor activo", "El n.º " + mejor[0] + " (" + String(mejor[1]).replace(".", ",") + " %)", "texto"],
  ["Peor activo", "El n.º " + peor[0] + " (" + String(peor[1]).replace(".", ",") + " %)", "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La rentabilidad de una cartera no es la media simple de sus fondos, sino una <strong>media ponderada</strong>: cada rentabilidad pesa según el dinero que tienes en ese activo.</p>
<code class="formula">Rentabilidad de la cartera = Σ (valor del activo × su rentabilidad) ÷ valor total</code>
<h2>Ejemplo</h2>
<p>10.000 € que ganan un 8 %, 5.000 € que ganan un 3 % y 2.000 € que pierden un 5 %: ganas 800 + 150 − 100 = 850 € sobre 17.000 €, una rentabilidad del <strong>5 %</strong>. La media simple (2 %) te habría engañado.</p>
<h2>Ojo con las aportaciones</h2>
<p>Este cálculo sirve para un periodo en el que no has metido ni sacado dinero. Si has hecho aportaciones durante el año, la rentabilidad exacta se calcula con métodos como la TIR, que tienen en cuenta cuándo entró cada euro.</p>
""",
        "faq": [
            ("¿Pongo el valor inicial o el actual de cada activo?", "El valor al principio del periodo que mides, junto con la rentabilidad que ha tenido en ese periodo."),
            ("¿Puedo usar rentabilidades negativas?", "Sí: escribe el signo menos, por ejemplo 2000 a -5."),
            ("¿Cómo veo la rentabilidad de mis fondos?", "En la web o la app de tu banco o bróker suele aparecer la rentabilidad de cada fondo en el año o desde la compra."),
        ],
        "relacionadas": ["rebalanceo-cartera", "media-ponderada", "rentabilidad-inversion", "cartera-por-edad"],
    },
{
        "slug": "ganancia-criptomonedas",
        "titulo": "Ganancia o pérdida en criptomonedas",
        "titulo_seo": "Calculadora de ganancias de criptomonedas: bitcoin, ethereum y más",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto ganas o pierdes con bitcoin, ethereum u otra criptomoneda según lo invertido, el precio de compra y el de venta, con comisiones.",
        "palabras": ["calculadora cripto", "ganancia bitcoin", "cuanto gano con bitcoin", "beneficio criptomonedas", "calcular ganancias ethereum", "si hubiera invertido en bitcoin", "rentabilidad cripto"],
        "intro": "Escribe cuánto invertiste, el precio al que compraste y el precio actual o de venta. Las comisiones del exchange se descuentan al comprar y al vender.",
        "campos": [
            {"id": "inv", "etiqueta": "Dinero invertido", "valor": 1000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "pc", "etiqueta": "Precio de compra de 1 moneda", "valor": 40000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "pv", "etiqueta": "Precio actual o de venta", "valor": 80000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "com", "etiqueta": "Comisión del exchange por operación", "valor": 0.5, "min": 0, "max": 50, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var inv = Number(v.inv), pc = Number(v.pc), pv = Number(v.pv), c = (Number(v.com) || 0) / 100;
if (!(inv > 0 && pc > 0)) return "Escribe lo invertido y el precio de compra.";
if (!(pv >= 0)) return "Escribe el precio de venta.";
var monedas = inv * (1 - c) / pc;
var venta = monedas * pv * (1 - c);
var g = venta - inv;
return [
  [g >= 0 ? "Ganancia" : "Pérdida", Math.abs(g), "eur"],
  ["Rentabilidad", g / inv * 100, "pct"],
  ["Recibes al vender", venta, "eur"],
  ["Monedas compradas", monedas.toLocaleString("es-ES", { maximumFractionDigits: 8 }), "texto"],
  ["Comisiones pagadas", inv * c + monedas * pv * c, "eur"],
  ["Precio de venta para no perder dinero", pc / Math.pow(1 - c, 2), "eur"],
  ["Veces que se ha multiplicado tu dinero", venta / inv, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Monedas = invertido × (1 − comisión) ÷ precio de compra</code>
<code class="formula">Recibes = monedas × precio de venta × (1 − comisión)</code>
<code class="formula">Ganancia = lo que recibes − lo invertido</code>
<p>Las criptomonedas se pueden comprar en fracciones: no hace falta comprar un bitcoin entero.</p>
<h2>Ejemplo</h2>
<p>1.000 € en bitcoin a 40.000 €, con un 0,5 % de comisión, compran 0,024875 BTC. Si lo vendes a 80.000 €, recibes unos 1.980 €: ganas unos <strong>980 €</strong>, un 98 %.</p>
<h2>Impuestos en España</h2>
<p>La ganancia al vender (o al cambiar una cripto por otra) es una ganancia patrimonial que se declara en la renta, en la base del ahorro. Además, si tienes criptomonedas en exchanges extranjeros por más de 50.000 € puede que tengas que presentar el modelo 721. Las criptomonedas son muy volátiles: invierte solo lo que puedas permitirte perder.</p>
""",
        "faq": [
            ("¿Cambiar bitcoin por otra cripto tributa?", "Sí: para Hacienda, cambiar una criptomoneda por otra es vender una y comprar otra, y la ganancia se declara aunque no hayas pasado a euros."),
            ("¿Qué comisión cobran los exchanges?", "Depende de la plataforma y de cómo compres: desde menos del 0,1 % en las órdenes de mercado avanzadas hasta el 1 o 2 % en las compras rápidas con tarjeta."),
            ("¿Sirve para cualquier criptomoneda?", "Sí: pon el precio de compra y de venta de 1 unidad de la moneda en euros."),
        ],
        "relacionadas": ["satoshis-a-bitcoin", "ganancia-perdida-acciones", "precio-medio-acciones", "recuperar-perdidas"],
    },
{
        "slug": "satoshis-a-bitcoin",
        "titulo": "Satoshis a bitcoin y a euros",
        "titulo_seo": "Convertir satoshis a bitcoin y a euros (y al revés)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Convierte satoshis a bitcoin y a euros, o euros a satoshis, con el precio del bitcoin que tú indiques. 1 BTC son 100 millones de satoshis.",
        "palabras": ["satoshis a bitcoin", "satoshis a euros", "cuantos satoshis tiene un bitcoin", "convertir sats", "euros a satoshis", "sats a btc", "mbtc a btc"],
        "intro": "Elige lo que quieres convertir, escribe la cantidad y el precio actual de 1 bitcoin en euros (míralo en tu exchange o en una web de cotizaciones).",
        "campos": [
            {"id": "de", "etiqueta": "Convertir desde", "tipo": "opciones", "valor": "sat", "opciones": [("sat", "Satoshis"), ("btc", "Bitcoins"), ("eur", "Euros")]},
            {"id": "x", "etiqueta": "Cantidad", "valor": 100000, "min": 0, "paso": "any"},
            {"id": "precio", "etiqueta": "Precio de 1 bitcoin", "valor": 80000, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var x = Number(v.x), p = Number(v.precio);
if (!(x >= 0)) return "Escribe una cantidad.";
if (!(p > 0)) return "Escribe el precio del bitcoin.";
var btc = v.de === "sat" ? x / 1e8 : v.de === "btc" ? x : x / p;
var f = function (n, d) { return n.toLocaleString("es-ES", { maximumFractionDigits: d }); };
return [
  ["Bitcoins (BTC)", f(btc, 8) + " BTC", "texto"],
  ["Satoshis", f(btc * 1e8, 0) + " sats", "texto"],
  ["Euros", btc * p, "eur"],
  ["Milibitcoins (mBTC)", f(btc * 1000, 5) + " mBTC", "texto"],
  ["Valor de 1 satoshi", f(p / 1e8, 6) + " €", "texto"],
  ["Satoshis por 1 €", f(1e8 / p, 0) + " sats", "texto"],
];
""",
        "explicacion": """
<h2>Equivalencias</h2>
<p>El <strong>satoshi</strong> (sat) es la unidad más pequeña de bitcoin, llamada así por su creador, Satoshi Nakamoto.</p>
<code class="formula">1 BTC = 1.000 mBTC = 100.000.000 satoshis</code>
<code class="formula">Euros = bitcoins × precio del bitcoin</code>
<h2>Ejemplo</h2>
<p>Con el bitcoin a 80.000 €, 100.000 satoshis son 0,001 BTC, es decir, <strong>80 €</strong>. Un satoshi vale 0,0008 € y con 1 € compras 1.250 satoshis.</p>
<p>El precio del bitcoin cambia cada segundo: pon el del momento para que la conversión sea exacta.</p>
""",
        "faq": [
            ("¿Cuántos satoshis tiene un bitcoin?", "100 millones (100.000.000)."),
            ("¿Por qué se habla de satoshis?", "Porque con el precio del bitcoin tan alto es más cómodo hablar de cantidades pequeñas en satoshis: es más fácil decir 5.000 sats que 0,00005 BTC."),
            ("¿Cuál es la cantidad mínima de bitcoin que puedo comprar?", "Técnicamente 1 satoshi, pero cada exchange fija un mínimo de compra, normalmente de unos pocos euros."),
        ],
        "relacionadas": ["ganancia-criptomonedas", "notacion-cientifica", "precio-medio-acciones", "regla-de-tres"],
    },
{
        "slug": "valor-oro-gramos",
        "titulo": "Valor del oro por gramos y quilates",
        "titulo_seo": "Cuánto vale mi oro: precio según los gramos y los quilates",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto vale tu oro según los gramos y los quilates (24k, 22k, 18k, 14k o 9k) con el precio del gramo de oro puro que indiques.",
        "palabras": ["valor oro gramos", "cuanto vale mi oro", "precio oro 18 quilates gramo", "calcular valor oro", "oro 14k precio", "cuanto pagan por el oro", "quilates oro pureza"],
        "intro": "Escribe el peso de la pieza, sus quilates (vienen marcados: 750 es 18 k, 585 es 14 k) y el precio del gramo de oro puro (24 k) hoy.",
        "campos": [
            {"id": "g", "etiqueta": "Peso", "valor": 10, "min": 0, "paso": "any", "unidad": "g"},
            {"id": "k", "etiqueta": "Quilates", "tipo": "opciones", "valor": 18, "opciones": [(24, "24 k (999)"), (22, "22 k (916)"), (18, "18 k (750)"), (14, "14 k (585)"), (10, "10 k (417)"), (9, "9 k (375)")]},
            {"id": "precio", "etiqueta": "Precio del gramo de oro puro (24 k)", "valor": 100, "min": 0, "paso": "any", "unidad": "€/g"},
            {"id": "pago", "etiqueta": "Porcentaje que paga la tienda de compro oro", "valor": 75, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var g = Number(v.g), k = Number(v.k), p = Number(v.precio), pg = (Number(v.pago) || 0) / 100;
if (!(g > 0)) return "Escribe el peso en gramos.";
if (!(p > 0)) return "Escribe el precio del gramo de oro puro.";
var ley = { 24: 0.999, 22: 0.916, 18: 0.75, 14: 0.585, 10: 0.417, 9: 0.375 }[k];
var puro = g * ley, val = puro * p;
return [
  ["Valor del oro que contiene", val, "eur"],
  ["Gramos de oro puro", puro, "num"],
  ["Pureza", ley * 100, "pct"],
  ["Precio por gramo de tu pieza", p * ley, "eur"],
  ["Lo que te pagaría una tienda (aprox.)", val * pg, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las joyas no son de oro puro: llevan otros metales para ser más duras. Los <strong>quilates</strong> indican cuántas partes de 24 son oro.</p>
<code class="formula">Valor = gramos × pureza × precio del gramo de oro puro</code>
<p>Pureza: 24 k = 99,9 %, 22 k = 91,6 %, 18 k = 75 %, 14 k = 58,5 %, 10 k = 41,7 % y 9 k = 37,5 %. En España, la joyería de oro suele ser de 18 k (contraste 750).</p>
<h2>Ejemplo</h2>
<p>Una cadena de 10 g de 18 k con el oro a 100 €/g contiene 7,5 g de oro puro: vale <strong>750 €</strong> en oro. Una tienda de compro oro que pague el 75 % te daría unos 562 €.</p>
<h2>Consejos</h2>
<p>El precio del oro cambia cada día; búscalo en euros por gramo (no por onza: una onza troy son 31,1 g). Pide presupuesto en varias tiendas y pesa la pieza delante de ti. El valor de una joya de diseño o antigua puede ser mayor que el de su oro.</p>
""",
        "faq": [
            ("¿Cómo sé cuántos quilates tiene mi oro?", "Busca un número pequeño grabado: 750 es 18 k, 585 es 14 k, 916 es 22 k y 999 es 24 k."),
            ("¿Por qué las tiendas pagan menos del valor?", "Porque tienen que fundirlo y refinarlo, y ganan un margen. Suelen pagar entre el 60 y el 90 % del valor del oro."),
            ("¿Cuántos gramos tiene una onza de oro?", "Una onza troy, la que se usa para los metales preciosos, son 31,1035 gramos."),
        ],
        "relacionadas": ["onzas-gramos", "rentabilidad-inversion", "inflacion", "porcentaje"],
    },
{
        "slug": "per-acciones",
        "titulo": "PER de una acción y precio objetivo",
        "titulo_seo": "Calcular el PER de una acción, el BPA y el precio objetivo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el PER de una acción a partir de su precio y beneficio por acción, la rentabilidad del beneficio y un precio objetivo según el PER que consideres justo.",
        "palabras": ["per acciones", "calcular per", "que es el per", "bpa beneficio por accion", "precio objetivo accion", "per bajo alto", "earnings yield"],
        "intro": "Escribe el precio de la acción y el beneficio por acción (BPA) de los últimos 12 meses o el esperado. Si lo prefieres, usa la capitalización y el beneficio total de la empresa.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la acción", "valor": 50, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "bpa", "etiqueta": "Beneficio por acción (BPA)", "valor": 4, "paso": "any", "unidad": "€"},
            {"id": "crec", "etiqueta": "Crecimiento anual esperado del beneficio", "valor": 8, "paso": "any", "unidad": "%"},
            {"id": "justo", "etiqueta": "PER que consideras justo", "valor": 15, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var p = Number(v.precio), b = Number(v.bpa), g = Number(v.crec), j = Number(v.justo);
if (!(p > 0)) return "Escribe el precio de la acción.";
if (!b) return "Escribe el beneficio por acción.";
if (b < 0) return "Con beneficio negativo (pérdidas) el PER no tiene sentido.";
var per = p / b;
var r = [
  ["PER", per, "num"],
  ["Rentabilidad del beneficio (1 ÷ PER)", b / p * 100, "pct"],
  ["Años de beneficio actual para pagar el precio", per, "num"],
];
if (g > 0) r.push(["PEG (PER ÷ crecimiento)", per / g, "num"]);
if (j > 0) {
  var obj = b * j;
  r.push(["Precio objetivo con PER " + String(j).replace(".", ","), obj, "eur"]);
  r.push([obj >= p ? "Potencial de subida" : "Precio por encima del objetivo", Math.abs(obj / p - 1) * 100, "pct"]);
}
r.push(["Lectura orientativa", per < 10 ? "PER bajo: barata o con problemas, investiga por qué" : per <= 20 ? "PER moderado" : "PER alto: el mercado espera mucho crecimiento", "texto"]);
return r;
""",
        "explicacion": """
<h2>Qué es el PER</h2>
<p>El PER (<em>price to earnings ratio</em>) compara el precio de una acción con el beneficio que genera la empresa por cada acción:</p>
<code class="formula">PER = precio de la acción ÷ beneficio por acción (BPA)</code>
<p>Un PER de 12 significa que pagas 12 veces el beneficio anual. Su inverso es la <strong>rentabilidad del beneficio</strong>: con PER 12, la empresa gana un 8,3 % de lo que pagas por ella.</p>
<p>El <strong>PEG</strong> divide el PER entre el crecimiento esperado del beneficio (en %). Un PEG cerca de 1 o menor suele verse como razonable.</p>
<h2>Ejemplo</h2>
<p>Una acción a 50 € con un BPA de 4 € tiene un PER de 12,5 y una rentabilidad del beneficio del 8 %. Si crees que un PER justo es 15, su precio objetivo sería 60 €: un 20 % de potencial.</p>
<h2>Úsalo con cuidado</h2>
<p>El PER solo tiene sentido comparando empresas del mismo sector y con su propia historia: los bancos suelen tener PER bajos y las tecnológicas, altos. Un beneficio extraordinario de un año puede distorsionarlo.</p>
""",
        "faq": [
            ("¿Qué PER es bueno?", "No hay un número mágico. Históricamente, la bolsa estadounidense ha cotizado de media a un PER de unos 15 a 16, pero depende del sector, de los tipos de interés y del crecimiento de cada empresa."),
            ("¿Dónde encuentro el BPA?", "En los resultados de la empresa o en webs de información bursátil. Puedes usar el de los últimos 12 meses o el que esperan los analistas para el próximo año (PER adelantado)."),
            ("¿Qué pasa si la empresa tiene pérdidas?", "El PER no se puede usar. Para esas empresas se miran otras ratios, como precio sobre ventas."),
        ],
        "relacionadas": ["valor-intrinseco-graham", "dividendos", "rentabilidad-inversion", "ganancia-perdida-acciones"],
    },
{
        "slug": "valor-intrinseco-graham",
        "titulo": "Valor intrínseco de una acción con la fórmula de Graham",
        "titulo_seo": "Fórmula de Benjamin Graham: valor intrínseco y margen de seguridad",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el valor intrínseco de una acción con la fórmula de Benjamin Graham y el margen de seguridad frente a su precio actual.",
        "palabras": ["formula de graham", "valor intrinseco accion", "benjamin graham calculadora", "margen de seguridad", "numero de graham", "value investing calculadora", "valor razonable accion"],
        "intro": "Escribe el beneficio por acción, el crecimiento anual esperado para los próximos 7 a 10 años, la rentabilidad actual de los bonos corporativos de máxima calidad (AAA) y el precio de la acción.",
        "campos": [
            {"id": "bpa", "etiqueta": "Beneficio por acción (BPA)", "valor": 4, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "g", "etiqueta": "Crecimiento anual esperado del beneficio", "valor": 6, "min": 0, "max": 30, "paso": "any", "unidad": "%"},
            {"id": "y", "etiqueta": "Rentabilidad de los bonos corporativos AAA", "valor": 4.5, "min": 0.1, "paso": "any", "unidad": "%"},
            {"id": "precio", "etiqueta": "Precio actual de la acción", "valor": 70, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "vc", "etiqueta": "Valor contable por acción (opcional)", "valor": 25, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var e = Number(v.bpa), g = Number(v.g), y = Number(v.y), p = Number(v.precio), vc = Number(v.vc) || 0;
if (!(e > 0)) return "El beneficio por acción tiene que ser mayor que 0.";
if (!(g >= 0 && y > 0)) return "Revisa el crecimiento y la rentabilidad de los bonos.";
var val = e * (8.5 + 2 * g) * 4.4 / y;
var r = [
  ["Valor intrínseco (fórmula de Graham)", val, "eur"],
];
if (p > 0) {
  var ms = (val - p) / val * 100;
  r.push(["Margen de seguridad", ms, "pct"]);
  r.push(["Lectura", ms >= 30 ? "Por debajo de su valor con un buen margen (Graham pedía al menos un 30 %)" : ms > 0 ? "Algo por debajo de su valor, con poco margen" : "Cotiza por encima de su valor según la fórmula", "texto"]);
}
if (vc > 0) r.push(["Número de Graham (√(22,5 × BPA × valor contable))", Math.sqrt(22.5 * e * vc), "eur"]);
return r;
""",
        "explicacion": """
<h2>La fórmula</h2>
<p>Benjamin Graham, el maestro de Warren Buffett, propuso en <em>The Intelligent Investor</em> una forma rápida de estimar el valor de una acción. La versión revisada, que ajusta por los tipos de interés, es:</p>
<code class="formula">Valor = BPA × (8,5 + 2 × crecimiento) × 4,4 ÷ rentabilidad de los bonos AAA</code>
<p>8,5 es el PER que Graham consideraba justo para una empresa sin crecimiento, el crecimiento se pone en % anual esperado para 7 a 10 años, y 4,4 era la rentabilidad de los bonos AAA cuando publicó la fórmula.</p>
<p>El <strong>margen de seguridad</strong> es cuánto por debajo de ese valor está el precio. El <strong>número de Graham</strong> es otra fórmula, más conservadora, que usa también el valor contable.</p>
<h2>Ejemplo</h2>
<p>Con un BPA de 4 €, un crecimiento del 6 % y los bonos AAA al 4,5 %: 4 × (8,5 + 12) × 4,4 ÷ 4,5 = <strong>80,18 €</strong>. Si la acción cotiza a 70 €, el margen de seguridad es del 12,7 %.</p>
<p>Es una fórmula sencilla y muy sensible al crecimiento que pongas: úsala como punto de partida, no como verdad absoluta.</p>
""",
        "faq": [
            ("¿Dónde veo la rentabilidad de los bonos AAA?", "Se suele usar el índice de bonos corporativos AAA de Moody's de Estados Unidos, que publican webs como la de la Reserva Federal de St. Louis (FRED)."),
            ("¿Qué crecimiento pongo?", "Uno prudente: el crecimiento medio del beneficio de los últimos años o el que esperan los analistas, mejor rebajado. Con crecimientos altos la fórmula da valores poco realistas."),
            ("¿Sirve para cualquier empresa?", "Funciona mejor con empresas estables y con beneficios. No sirve para empresas con pérdidas ni para bancos o aseguradoras, que se valoran de otra forma."),
        ],
        "relacionadas": ["per-acciones", "valor-actual-neto-van", "dividendos", "rentabilidad-inversion"],
    },
{
        "slug": "rentabilidad-total-accion",
        "titulo": "Rentabilidad total de una acción con dividendos",
        "titulo_seo": "Rentabilidad total de una acción: revalorización más dividendos, total y anual",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad total de una acción sumando la subida del precio y los dividendos cobrados, en total y anualizada, por acción o por tu posición.",
        "palabras": ["rentabilidad total accion", "rentabilidad con dividendos", "total return accion", "revalorizacion mas dividendos", "rentabilidad anualizada accion", "rentabilidad historica accion", "cuanto ha rentado una accion"],
        "intro": "Escribe el precio al que compraste, el precio actual, los dividendos cobrados por acción en todo el periodo y los años que han pasado.",
        "campos": [
            {"id": "pc", "etiqueta": "Precio de compra", "valor": 30, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "pa", "etiqueta": "Precio actual", "valor": 36, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "div", "etiqueta": "Dividendos cobrados por acción en total", "valor": 4.5, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "anios", "etiqueta": "Años que la has tenido", "valor": 3, "min": 0, "paso": "any", "unidad": "años"},
            {"id": "n", "etiqueta": "Número de acciones (opcional)", "valor": 100, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var pc = Number(v.pc), pa = Number(v.pa), d = Number(v.div) || 0, a = Number(v.anios) || 0, n = Number(v.n) || 0;
if (!(pc > 0)) return "Escribe el precio de compra.";
if (!(pa >= 0)) return "Escribe el precio actual.";
var rev = (pa - pc) / pc, rd = d / pc, tot = rev + rd;
var r = [
  ["Rentabilidad total", tot * 100, "pct"],
  ["Por revalorización del precio", rev * 100, "pct"],
  ["Por dividendos", rd * 100, "pct"],
];
if (a > 0 && 1 + tot > 0) r.push(["Rentabilidad anual (anualizada)", (Math.pow(1 + tot, 1 / a) - 1) * 100, "pct"]);
if (a > 0) r.push(["Rentabilidad por dividendo media al año (sobre tu precio)", rd / a * 100, "pct"]);
if (n > 0) r.push([tot >= 0 ? "Ganancia de tu posición" : "Pérdida de tu posición", Math.abs(n * (pa - pc + d)), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La rentabilidad de una acción tiene dos partes: lo que sube (o baja) su precio y los dividendos que reparte. Mirar solo el precio subestima mucho lo que ganan las empresas que reparten dividendos.</p>
<code class="formula">Rentabilidad total = (precio actual − precio de compra + dividendos) ÷ precio de compra</code>
<code class="formula">Rentabilidad anual = (1 + rentabilidad total)<sup>1 ÷ años</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Compras a 30 €, ahora vale 36 € y has cobrado 4,50 € de dividendos en 3 años: la revalorización es del 20 %, los dividendos suman un 15 % y la rentabilidad total, un <strong>35 %</strong>, un 10,5 % anual. Con 100 acciones, has ganado 1.050 €.</p>
<p>Suponemos que los dividendos no se reinvierten. Si los reinviertes, la rentabilidad sería algo mayor (mira la calculadora de dividendos reinvertidos). Los dividendos cobrados suelen ser netos de la retención del 19 %; usa brutos o netos según quieras compararlo.</p>
""",
        "faq": [
            ("¿Qué es la rentabilidad sobre el precio de compra (yield on cost)?", "Es el dividendo anual dividido entre lo que pagaste por la acción. Si la empresa sube su dividendo con los años, tu rentabilidad sobre coste crece aunque compraras hace tiempo."),
            ("¿Cómo comparo con un índice?", "Usa la versión del índice con dividendos (índice de rentabilidad total o net return), no la del precio, que no incluye los dividendos."),
            ("¿Pongo los dividendos brutos o netos?", "Para comparar con otras inversiones, brutos. Para saber lo que te ha quedado en el bolsillo, netos."),
        ],
        "relacionadas": ["dividendos", "ganancia-perdida-acciones", "dividendos-reinvertidos", "crecimiento-anual-cagr"],
    },
{
        "slug": "dividendos-reinvertidos",
        "titulo": "Dividendos reinvertidos: cuánto crece tu inversión",
        "titulo_seo": "Reinvertir dividendos: cuánto crece la inversión con interés compuesto",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto crece una cartera de acciones si reinviertes los dividendos, con la subida del dividendo y del precio, frente a cobrarlos.",
        "palabras": ["reinvertir dividendos", "dividendos reinvertidos", "drip calculadora", "interes compuesto dividendos", "bola de nieve dividendos", "crecimiento dividendo", "cartera dividendos años"],
        "intro": "Escribe lo que inviertes, la rentabilidad por dividendo, cuánto sube el dividendo y el precio cada año, y si vas a aportar dinero cada año.",
        "campos": [
            {"id": "ini", "etiqueta": "Inversión inicial", "valor": 20000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "ap", "etiqueta": "Aportación anual", "valor": 3000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "y", "etiqueta": "Rentabilidad por dividendo", "valor": 4, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "gp", "etiqueta": "Subida anual del precio de las acciones", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "imp", "etiqueta": "Impuestos sobre los dividendos", "valor": 19, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Años", "valor": 20, "min": 1, "max": 70, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var ini = Number(v.ini) || 0, ap = Number(v.ap) || 0, y = Number(v.y) / 100, gp = Number(v.gp) / 100, t = (Number(v.imp) || 0) / 100, n = Math.floor(Number(v.anios));
if (!(ini > 0 || ap > 0)) return "Escribe una inversión inicial o una aportación anual.";
if (!(y >= 0 && n >= 1)) return "Revisa la rentabilidad por dividendo y los años.";
var a = ini, b = ini, cob = 0, divA = 0;
for (var i = 0; i < n; i++) {
  divA = a * y * (1 - t);
  a = a * (1 + gp) + divA + ap;
  var divB = b * y * (1 - t);
  cob += divB;
  b = b * (1 + gp) + ap;
}
var aport = ini + ap * n;
return [
  ["Valor final reinvirtiendo", a, "eur0"],
  ["Valor final cobrando los dividendos", b, "eur0"],
  ["Dividendos cobrados por el camino (sin reinvertir)", cob, "eur0"],
  ["Ventaja de reinvertir", a - b - cob, "eur0"],
  ["Dividendos netos del último año reinvirtiendo", divA, "eur0"],
  ["Al mes", divA / 12, "eur0"],
  ["Dinero aportado", aport, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Cada año la cartera sube con el precio de las acciones, cobra los dividendos (menos impuestos) y, si reinviertes, compra más acciones con ellos. Las nuevas acciones también reparten dividendos: es el interés compuesto.</p>
<code class="formula">Valor del año siguiente = valor × (1 + subida del precio) + dividendos netos + aportación</code>
<p>Como la rentabilidad por dividendo se mantiene constante, el dividendo de cada acción sube al mismo ritmo que su precio.</p>
<h2>Ejemplo</h2>
<p>20.000 € iniciales más 3.000 € al año durante 20 años, con un 4 % de dividendo, un 3 % de subida del precio y un 19 % de impuestos: reinvirtiendo acabas con unos 180.000 €; cobrando los dividendos, con unos 117.000 € más unos 40.000 € cobrados por el camino. Reinvertir te deja unos 24.000 € más, y unos 5.400 € netos al año en dividendos.</p>
<p>En España, los fondos de acumulación reinvierten los dividendos sin pagar impuestos hasta que vendes, así que la ventaja aún es mayor.</p>
""",
        "faq": [
            ("¿Hay que pagar impuestos si reinvierto los dividendos?", "Sí: los dividendos de acciones tributan al cobrarlos aunque los reinviertas. Con fondos de inversión de acumulación no, porque el fondo los reinvierte dentro."),
            ("¿Qué rentabilidad por dividendo es realista?", "Una cartera diversificada de empresas que reparten dividendos suele estar entre el 2,5 y el 5 % anual."),
            ("¿Qué subida de precio pongo?", "Algo prudente, entre el 2 y el 5 % anual. Con el dividendo, la rentabilidad total quedaría en el 6 a 9 % que ha dado la bolsa a largo plazo."),
        ],
        "relacionadas": ["dividendos", "dividendos-necesarios-vivir", "interes-compuesto", "rentabilidad-total-accion"],
    },
{
        "slug": "tamano-posicion-trading",
        "titulo": "Tamaño de posición según el riesgo (trading)",
        "titulo_seo": "Calcular el tamaño de posición en trading según el riesgo y el stop loss",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántas acciones o unidades comprar para no arriesgar más de un porcentaje de tu cuenta, según el precio de entrada y el stop loss.",
        "palabras": ["tamaño de posicion", "calcular tamaño posicion trading", "gestion del riesgo trading", "regla del 1 por ciento", "cuantas acciones comprar stop loss", "position size calculator", "riesgo por operacion"],
        "intro": "Escribe el capital de tu cuenta, el porcentaje que estás dispuesto a perder en la operación, el precio de entrada y el del stop loss.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital de la cuenta", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "riesgo", "etiqueta": "Riesgo máximo por operación", "valor": 1, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "ent", "etiqueta": "Precio de entrada", "valor": 50, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "stop", "etiqueta": "Precio del stop loss", "valor": 47, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var c = Number(v.cap), rg = Number(v.riesgo) / 100, e = Number(v.ent), s = Number(v.stop);
if (!(c > 0)) return "Escribe el capital de la cuenta.";
if (!(rg > 0)) return "Escribe el riesgo por operación.";
if (!(e > 0 && s > 0)) return "Escribe el precio de entrada y el del stop.";
if (e === s) return "El stop tiene que ser distinto del precio de entrada.";
var dist = Math.abs(e - s), maxPer = c * rg;
var n = Math.floor(maxPer / dist);
var r = [
  ["Acciones o unidades a comprar", n, "int"],
  ["Tamaño de la posición", n * e, "eur"],
  ["Pérdida máxima si salta el stop", n * dist, "eur"],
  ["Distancia al stop", dist / e * 100, "pct"],
  ["Operación", s < e ? "Larga (compras y el stop está debajo)" : "Corta (vendes y el stop está encima)", "texto"],
];
if (n * e > c) r.push(["Aviso", "La posición es mayor que tu capital: necesitarías apalancamiento. Aleja el stop o reduce el riesgo", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La gestión del riesgo empieza por decidir cuánto puedes perder en cada operación, no cuánto quieres ganar. Con eso y la distancia al stop loss sale el tamaño:</p>
<code class="formula">Pérdida máxima = capital × riesgo por operación</code>
<code class="formula">Unidades = pérdida máxima ÷ (precio de entrada − stop loss)</code>
<h2>Ejemplo</h2>
<p>Con 10.000 € y un riesgo del 1 % (100 €), entrando a 50 € con el stop en 47 € (3 € de distancia), puedes comprar 33 acciones: una posición de 1.650 €. Si salta el stop, pierdes 99 €.</p>
<h2>La regla del 1 o 2 %</h2>
<p>Muchos traders no arriesgan más del 1 o 2 % de la cuenta por operación. Así, una racha de 10 pérdidas seguidas solo les quita un 10 a 20 %. El trading es muy arriesgado y la mayoría de particulares pierde dinero: no operes con dinero que necesites.</p>
""",
        "faq": [
            ("¿El stop loss garantiza la pérdida máxima?", "No del todo: si el precio abre con un hueco (gap) por debajo del stop, la orden se ejecuta al primer precio disponible y la pérdida puede ser mayor."),
            ("¿Cuento las comisiones?", "Conviene: resta las comisiones de ida y vuelta del riesgo máximo antes de calcular, sobre todo en posiciones pequeñas."),
            ("¿Sirve para criptomonedas o divisas?", "Sí. En cripto admite decimales: usa el resultado como importe y divide entre el precio. En divisas, el cálculo se hace en pips y depende del tamaño del lote."),
        ],
        "relacionadas": ["ratio-riesgo-beneficio", "ganancia-perdida-acciones", "recuperar-perdidas", "porcentaje"],
    },
{
        "slug": "ratio-riesgo-beneficio",
        "titulo": "Ratio riesgo/beneficio de una operación",
        "titulo_seo": "Ratio riesgo beneficio en trading y porcentaje de aciertos necesario",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el ratio riesgo/beneficio de una operación con entrada, stop loss y objetivo, el porcentaje de aciertos que necesitas y la esperanza matemática.",
        "palabras": ["ratio riesgo beneficio", "riesgo beneficio trading", "take profit stop loss ratio", "porcentaje de aciertos necesario", "esperanza matematica trading", "risk reward ratio", "ratio 1 a 3"],
        "intro": "Escribe el precio de entrada, el stop loss y el objetivo (take profit). Si sabes tu porcentaje de aciertos, te decimos si tu sistema gana dinero a la larga.",
        "campos": [
            {"id": "ent", "etiqueta": "Precio de entrada", "valor": 100, "min": 0, "paso": "any"},
            {"id": "stop", "etiqueta": "Stop loss", "valor": 95, "min": 0, "paso": "any"},
            {"id": "obj", "etiqueta": "Objetivo (take profit)", "valor": 115, "min": 0, "paso": "any"},
            {"id": "acierto", "etiqueta": "Tu porcentaje de aciertos (opcional)", "valor": 40, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var e = Number(v.ent), s = Number(v.stop), o = Number(v.obj), w = (Number(v.acierto) || 0) / 100;
if (!(e > 0 && s > 0 && o > 0)) return "Escribe la entrada, el stop y el objetivo.";
var riesgo = Math.abs(e - s), ben = Math.abs(o - e);
if (riesgo === 0) return "El stop tiene que ser distinto de la entrada.";
if ((s < e) !== (o > e)) return "El stop y el objetivo tienen que estar a lados opuestos de la entrada.";
var ratio = ben / riesgo;
var r = [
  ["Ratio riesgo/beneficio", "1 : " + ratio.toFixed(2).replace(".", ","), "texto"],
  ["Ganas por cada euro que arriesgas", ratio, "num"],
  ["Aciertos mínimos para no perder dinero", 1 / (1 + ratio) * 100, "pct"],
  ["Riesgo (% sobre la entrada)", riesgo / e * 100, "pct"],
  ["Beneficio (% sobre la entrada)", ben / e * 100, "pct"],
];
if (w > 0) {
  var esp = w * ratio - (1 - w);
  r.push(["Esperanza por operación (en unidades de riesgo)", esp, "num"]);
  r.push(["Veredicto", esp > 0 ? "Con ese porcentaje de aciertos, el sistema gana a la larga" : "Con ese porcentaje de aciertos, el sistema pierde a la larga", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Ratio = (objetivo − entrada) ÷ (entrada − stop loss)</code>
<code class="formula">Aciertos mínimos = 1 ÷ (1 + ratio)</code>
<code class="formula">Esperanza = aciertos × ratio − fallos</code>
<p>La esperanza está en "unidades de riesgo" (R): una esperanza de 0,4 significa que de media ganas 0,4 veces lo que arriesgas en cada operación.</p>
<h2>Ejemplo</h2>
<p>Entrada a 100, stop en 95 y objetivo en 115: arriesgas 5 para ganar 15, un ratio de <strong>1:3</strong>. Te basta con acertar un 25 % de las veces para no perder. Si aciertas el 40 %, la esperanza es 0,4 × 3 − 0,6 = 0,6 R por operación.</p>
<p>Un ratio alto no sirve si el objetivo casi nunca se alcanza: lo que importa es la combinación de ratio y porcentaje de aciertos. No incluimos comisiones ni deslizamientos.</p>
""",
        "faq": [
            ("¿Qué ratio riesgo/beneficio es bueno?", "Muchos traders buscan al menos 1:2. Pero un sistema con ratio 1:1 y un 60 % de aciertos también gana dinero."),
            ("¿Sirve para operaciones cortas?", "Sí: en un corto el stop está por encima de la entrada y el objetivo por debajo. La calculadora lo detecta sola."),
            ("¿Qué es la esperanza matemática?", "Lo que ganarías o perderías de media por operación si repitieras muchas veces el mismo tipo de operación."),
        ],
        "relacionadas": ["tamano-posicion-trading", "probabilidad", "ganancia-perdida-acciones", "recuperar-perdidas"],
    },
{
        "slug": "precio-bono-tir",
        "titulo": "Precio de un bono y rentabilidad hasta el vencimiento (TIR)",
        "titulo_seo": "Calcular el precio de un bono y su TIR (rentabilidad al vencimiento)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el precio de un bono a partir de su cupón, plazo y rentabilidad de mercado, o su TIR a partir del precio, y la rentabilidad por cupón.",
        "palabras": ["precio de un bono", "tir bono", "rentabilidad al vencimiento", "yield to maturity", "calcular tir bono", "bono cupon precio", "bonos del estado rentabilidad"],
        "intro": "Escribe el nominal, el cupón anual, los años hasta el vencimiento y la frecuencia de pago. Luego elige si conoces la rentabilidad de mercado (para sacar el precio) o el precio (para sacar la TIR).",
        "campos": [
            {"id": "nom", "etiqueta": "Valor nominal", "valor": 1000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "cup", "etiqueta": "Cupón anual", "valor": 3, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Años hasta el vencimiento", "valor": 5, "min": 0.5, "paso": "any", "unidad": "años"},
            {"id": "freq", "etiqueta": "Pago de cupones", "tipo": "opciones", "valor": 1, "opciones": [(1, "Anual"), (2, "Semestral")]},
            {"id": "modo", "etiqueta": "Dato que conoces", "tipo": "opciones", "valor": "tir", "opciones": [("tir", "La rentabilidad de mercado (TIR)"), ("precio", "El precio del bono")]},
            {"id": "dato", "etiqueta": "Rentabilidad de mercado", "valor": 3.5, "paso": "any", "unidad": "%",
             "segun": {"modo": {"tir": "Rentabilidad de mercado (%)", "precio": "Precio (en % del nominal, por ejemplo 97,5)"}}},
        ],
        "calculo": r"""
var N = Number(v.nom), c = Number(v.cup) / 100, a = Number(v.anios), f = Number(v.freq), x = Number(v.dato);
if (!(N > 0 && a > 0)) return "Escribe el nominal y los años.";
if (!(c >= 0)) return "El cupón no puede ser negativo.";
var n = Math.max(1, Math.round(a * f)), cf = N * c / f;
var precioDe = function (y) { var p = 0, i = y / f; for (var k = 1; k <= n; k++) p += cf / Math.pow(1 + i, k); return p + N / Math.pow(1 + i, n); };
var P, Y;
if (v.modo === "tir") { if (!(x > -50)) return "Escribe una rentabilidad válida."; Y = x / 100; P = precioDe(Y); }
else {
  if (!(x > 0)) return "Escribe el precio en % del nominal.";
  P = N * x / 100;
  var lo = -0.5, hi = 1;
  for (var it = 0; it < 200; it++) { var mid = (lo + hi) / 2; if (precioDe(mid) > P) lo = mid; else hi = mid; }
  Y = (lo + hi) / 2;
}
return [
  ["Precio del bono", P, "eur"],
  ["Precio en % del nominal", P / N * 100, "num"],
  ["Rentabilidad hasta el vencimiento (TIR)", Y * 100, "pct"],
  ["Rentabilidad por cupón (cupón ÷ precio)", N * c / P * 100, "pct"],
  ["Cupones que cobrarás en total", cf * n, "eur"],
  ["Cotiza", P > N + 0.005 ? "Con prima (por encima del nominal)" : P < N - 0.005 ? "Al descuento (por debajo del nominal)" : "A la par", "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El precio de un bono es el valor presente de todo lo que vas a cobrar: los cupones y el nominal al vencimiento, descontados con la rentabilidad que pide el mercado.</p>
<code class="formula">Precio = Σ cupón ÷ (1 + TIR)<sup>t</sup> + nominal ÷ (1 + TIR)<sup>n</sup></code>
<p>La <strong>TIR</strong> (rentabilidad hasta el vencimiento) es la rentabilidad que hace que esa suma sea igual al precio. Si conoces el precio, la buscamos por aproximaciones sucesivas. Con cupones semestrales, se paga la mitad del cupón cada seis meses.</p>
<h2>Ejemplo</h2>
<p>Un bono de 1.000 € con un cupón del 3 % anual a 5 años, cuando el mercado pide un 3,5 %, vale unos <strong>977,42 €</strong> (97,74 %). Si lo compras a ese precio y lo mantienes hasta el vencimiento, ganarás un 3,5 % anual.</p>
<h2>Precio y tipos de interés</h2>
<p>Cuando los tipos de interés suben, el precio de los bonos ya emitidos baja, y al revés. Cuanto más largo es el plazo, más se mueve el precio.</p>
""",
        "faq": [
            ("¿Por qué un bono cotiza por debajo de 100?", "Porque su cupón es menor que la rentabilidad que pide hoy el mercado: el precio baja hasta que su rentabilidad total iguala la del mercado."),
            ("¿La TIR es lo que voy a ganar seguro?", "Solo si mantienes el bono hasta el vencimiento, el emisor paga todo y reinviertes los cupones a la misma rentabilidad. Si lo vendes antes, depende del precio de ese momento."),
            ("¿Esto sirve para Bonos y Obligaciones del Estado?", "Sí: pagan un cupón anual y se devuelven a 100 al vencimiento. Puedes ver los cupones y precios en la web del Tesoro Público."),
        ],
        "relacionadas": ["rentabilidad-letras-del-tesoro", "valor-presente", "valor-actual-neto-van", "interes-compuesto"],
    },
{
        "slug": "duracion-bono",
        "titulo": "Duración de un bono (Macaulay y modificada)",
        "titulo_seo": "Duración de Macaulay y duración modificada de un bono: sensibilidad a los tipos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la duración de Macaulay y la duración modificada de un bono, y cuánto cambiaría su precio si los tipos de interés suben o bajan.",
        "palabras": ["duracion bono", "duracion de macaulay", "duracion modificada", "sensibilidad bono tipos de interes", "riesgo de tipo de interes bono", "cuanto baja un bono si suben los tipos", "duration bono"],
        "intro": "Escribe el cupón, los años hasta el vencimiento, la rentabilidad de mercado y cuánto crees que pueden moverse los tipos.",
        "campos": [
            {"id": "cup", "etiqueta": "Cupón anual", "valor": 3, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Años hasta el vencimiento", "valor": 10, "min": 1, "max": 100, "paso": 1, "unidad": "años"},
            {"id": "tir", "etiqueta": "Rentabilidad de mercado (TIR)", "valor": 3.5, "min": -5, "paso": "any", "unidad": "%"},
            {"id": "mov", "etiqueta": "Subida de tipos que quieres simular", "valor": 1, "paso": "any", "unidad": "puntos"},
        ],
        "calculo": r"""
var c = Number(v.cup) / 100, n = Math.floor(Number(v.anios)), y = Number(v.tir) / 100, d = Number(v.mov) / 100;
if (!(c >= 0 && n >= 1)) return "Revisa el cupón y los años.";
if (!(y > -0.5)) return "Escribe una rentabilidad válida.";
var precio = function (yy) { var p = 0; for (var t = 1; t <= n; t++) p += (t === n ? 100 + c * 100 : c * 100) / Math.pow(1 + yy, t); return p; };
var P = precio(y), mac = 0;
for (var t = 1; t <= n; t++) mac += t * (t === n ? 100 + c * 100 : c * 100) / Math.pow(1 + y, t);
mac /= P;
var mod = mac / (1 + y);
var r = [
  ["Duración de Macaulay", mac, "anios"],
  ["Duración modificada", mod, "num"],
  ["Precio actual (por cada 100)", P, "num"],
];
if (d) {
  r.push(["Cambio de precio estimado con la duración", -mod * d * 100, "pct"]);
  r.push(["Cambio de precio exacto", (precio(y + d) / P - 1) * 100, "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Qué es la duración</h2>
<p>La <strong>duración de Macaulay</strong> es el plazo medio, en años, en que recibes el dinero de un bono, ponderando cada pago por su valor presente. La <strong>duración modificada</strong> indica cuánto cambia el precio del bono, en %, por cada punto que se muevan los tipos.</p>
<code class="formula">Macaulay = Σ (t × flujo descontado) ÷ precio</code>
<code class="formula">Duración modificada = Macaulay ÷ (1 + TIR)</code>
<code class="formula">Cambio de precio ≈ −duración modificada × cambio de tipos</code>
<h2>Ejemplo</h2>
<p>Un bono a 10 años con cupón del 3 % y una TIR del 3,5 % tiene una duración de Macaulay de unos 8,8 años y una modificada de 8,5. Si los tipos suben 1 punto, su precio bajaría alrededor de un 8,5 % (el cálculo exacto da un 8 %, algo menos, por la convexidad).</p>
<p>Es la medida clave para saber cuánto riesgo de tipos tiene un fondo de renta fija: su ficha suele indicar la duración media de la cartera.</p>
""",
        "faq": [
            ("¿Por qué la estimación no coincide con el cálculo exacto?", "Porque la relación entre precio y tipos no es una línea recta (se llama convexidad). Para movimientos pequeños la estimación es muy buena; para grandes, menos."),
            ("¿Un bono sin cupón qué duración tiene?", "Su duración de Macaulay es igual a su plazo, porque solo cobras al final."),
            ("¿Qué duración es poco arriesgada?", "Por debajo de 2 o 3 años el precio se mueve poco con los tipos. Los fondos de renta fija a largo plazo pueden tener duraciones de 7 a 15 años."),
        ],
        "relacionadas": ["precio-bono-tir", "rentabilidad-letras-del-tesoro", "valor-presente", "cartera-por-edad"],
    },
{
        "slug": "valoracion-dcf",
        "titulo": "Valoración de una empresa por descuento de flujos (DCF)",
        "titulo_seo": "Valorar una empresa por descuento de flujos de caja (DCF) paso a paso",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el valor de una empresa o de una acción descontando sus flujos de caja libres futuros y un valor terminal con crecimiento perpetuo.",
        "palabras": ["dcf", "descuento de flujos de caja", "valorar empresa", "valor terminal", "wacc valoracion", "flujo de caja libre", "valor de una accion dcf"],
        "intro": "Escribe el flujo de caja libre actual, cuánto crecerá los próximos años, el crecimiento a perpetuidad, la tasa de descuento y, para sacar el valor por acción, la deuda neta y el número de acciones.",
        "campos": [
            {"id": "fcf", "etiqueta": "Flujo de caja libre del último año", "valor": 100, "paso": "any", "unidad": "millones €"},
            {"id": "g1", "etiqueta": "Crecimiento anual los próximos años", "valor": 8, "paso": "any", "unidad": "%"},
            {"id": "n", "etiqueta": "Años de crecimiento", "valor": 5, "min": 1, "max": 30, "paso": 1, "unidad": "años"},
            {"id": "g2", "etiqueta": "Crecimiento a perpetuidad después", "valor": 2, "paso": "any", "unidad": "%"},
            {"id": "wacc", "etiqueta": "Tasa de descuento (WACC)", "valor": 9, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "deuda", "etiqueta": "Deuda neta (negativa si tiene más caja que deuda)", "valor": 300, "paso": "any", "unidad": "millones €"},
            {"id": "acc", "etiqueta": "Número de acciones", "valor": 100, "min": 0, "paso": "any", "unidad": "millones"},
        ],
        "calculo": r"""
var f = Number(v.fcf), g1 = Number(v.g1) / 100, n = Math.floor(Number(v.n)), g2 = Number(v.g2) / 100, w = Number(v.wacc) / 100, d = Number(v.deuda) || 0, a = Number(v.acc) || 0;
if (!(f > 0)) return "El flujo de caja libre tiene que ser positivo para usar este método.";
if (!(w > g2)) return "La tasa de descuento tiene que ser mayor que el crecimiento a perpetuidad.";
if (!(n >= 1)) return "Pon al menos 1 año de crecimiento.";
var vp = 0, ff = f;
for (var t = 1; t <= n; t++) { ff *= 1 + g1; vp += ff / Math.pow(1 + w, t); }
var vt = ff * (1 + g2) / (w - g2), vpt = vt / Math.pow(1 + w, n);
var ev = vp + vpt, eq = ev - d;
var r = [
  ["Valor de la empresa (enterprise value)", ev, "num"],
  ["Valor para los accionistas", eq, "num"],
  ["Valor presente de los flujos de los próximos años", vp, "num"],
  ["Valor presente del valor terminal", vpt, "num"],
  ["Peso del valor terminal", vpt / ev * 100, "pct"],
];
if (a > 0) r.push(["Valor por acción (€)", eq / a, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>Una empresa vale el dinero que generará en el futuro, traído a hoy. El método de descuento de flujos (DCF) estima los <strong>flujos de caja libres</strong> de los próximos años y un <strong>valor terminal</strong> para todo lo que viene después:</p>
<code class="formula">Valor = Σ flujo<sub>t</sub> ÷ (1 + WACC)<sup>t</sup> + valor terminal ÷ (1 + WACC)<sup>n</sup></code>
<code class="formula">Valor terminal = flujo del último año × (1 + g) ÷ (WACC − g)</code>
<p>Al valor de la empresa se le resta la deuda neta para obtener el valor de las acciones. Las cifras en millones se mantienen en millones; el valor por acción sale en euros.</p>
<h2>Ejemplo</h2>
<p>Con un flujo de 100 millones que crece un 8 % durante 5 años y luego un 2 %, y un WACC del 9 %, la empresa vale unos 1.880 millones. Restando 300 millones de deuda y con 100 millones de acciones, cada acción valdría unos 15,80 €.</p>
<p>El resultado depende muchísimo de las hipótesis: cambiar un punto la tasa de descuento o el crecimiento puede mover el valor un 20 % o más. Prueba varios escenarios.</p>
""",
        "faq": [
            ("¿Qué es el WACC?", "El coste medio ponderado del capital: la rentabilidad que exigen accionistas y acreedores. Para empresas grandes y estables se suele usar entre un 7 y un 10 %."),
            ("¿Qué crecimiento a perpetuidad pongo?", "Algo cercano a la inflación o al crecimiento de la economía a largo plazo: entre un 1,5 y un 3 %. Nunca más que el WACC."),
            ("¿Por qué el valor terminal pesa tanto?", "Porque recoge todos los años a partir del último que estimas. Es normal que sea el 60 a 80 % del valor, por eso conviene ser prudente con él."),
        ],
        "relacionadas": ["valor-actual-neto-van", "valor-intrinseco-graham", "per-acciones", "valor-presente"],
    },
{
        "slug": "ratio-sharpe",
        "titulo": "Ratio de Sharpe de una inversión",
        "titulo_seo": "Calcular el ratio de Sharpe: rentabilidad ajustada al riesgo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el ratio de Sharpe de un fondo o una cartera a partir de su rentabilidad, su volatilidad y el tipo sin riesgo, y compara dos inversiones.",
        "palabras": ["ratio de sharpe", "calcular ratio sharpe", "rentabilidad ajustada al riesgo", "sharpe fondo", "volatilidad y rentabilidad", "comparar fondos riesgo", "sharpe ratio"],
        "intro": "Escribe la rentabilidad anual y la volatilidad (desviación típica anual) de dos fondos y la rentabilidad sin riesgo (por ejemplo, la de las Letras del Tesoro).",
        "campos": [
            {"id": "r1", "etiqueta": "Rentabilidad anual del fondo A", "valor": 9, "paso": "any", "unidad": "%"},
            {"id": "s1", "etiqueta": "Volatilidad anual del fondo A", "valor": 16, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "r2", "etiqueta": "Rentabilidad anual del fondo B", "valor": 6, "paso": "any", "unidad": "%"},
            {"id": "s2", "etiqueta": "Volatilidad anual del fondo B", "valor": 8, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "rf", "etiqueta": "Rentabilidad sin riesgo", "valor": 2, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var r1 = Number(v.r1), s1 = Number(v.s1), r2 = Number(v.r2), s2 = Number(v.s2), rf = Number(v.rf) || 0;
if (!(s1 > 0)) return "Escribe la volatilidad del fondo A, mayor que 0.";
var sh1 = (r1 - rf) / s1;
var r = [["Ratio de Sharpe del fondo A", sh1, "num"]];
var lect = function (s) { return s < 0 ? "negativo: rinde menos que el activo sin riesgo" : s < 0.5 ? "bajo" : s < 1 ? "aceptable" : s < 2 ? "bueno" : "muy bueno"; };
r.push(["Lectura del fondo A", "Sharpe " + lect(sh1), "texto"]);
if (s2 > 0) {
  var sh2 = (r2 - rf) / s2;
  r.push(["Ratio de Sharpe del fondo B", sh2, "num"]);
  r.push(["Lectura del fondo B", "Sharpe " + lect(sh2), "texto"]);
  r.push(["Mejor rentabilidad por unidad de riesgo", sh1 > sh2 ? "Fondo A" : sh2 > sh1 ? "Fondo B" : "Empate", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ratio de Sharpe mide cuánta rentabilidad extra da una inversión por cada unidad de riesgo que asumes:</p>
<code class="formula">Sharpe = (rentabilidad − rentabilidad sin riesgo) ÷ volatilidad</code>
<p>La <strong>volatilidad</strong> es la desviación típica anual de la rentabilidad; la encontrarás en la ficha del fondo (a veces como "riesgo" o "desviación estándar a 3 años"). Como rentabilidad sin riesgo se suele usar la de las Letras del Tesoro.</p>
<h2>Ejemplo</h2>
<p>El fondo A rinde un 9 % con una volatilidad del 16 %: Sharpe = (9 − 2) ÷ 16 = 0,44. El fondo B rinde un 6 % con un 8 % de volatilidad: (6 − 2) ÷ 8 = 0,50. El B gana menos, pero da más rentabilidad por cada unidad de riesgo.</p>
<p>Compara siempre fondos con datos del mismo periodo. Un Sharpe alto en el pasado no garantiza que se repita.</p>
""",
        "faq": [
            ("¿Qué es un buen ratio de Sharpe?", "Por encima de 1 se considera bueno y por encima de 2, muy bueno. Los índices de bolsa a largo plazo suelen estar entre 0,3 y 0,6."),
            ("¿Dónde encuentro la volatilidad de un fondo?", "En su ficha o en webs de análisis de fondos, normalmente calculada a 1, 3 o 5 años."),
            ("¿Qué limitaciones tiene?", "Trata igual las subidas y las bajadas, y supone que las rentabilidades siguen una distribución normal. Para estrategias con caídas bruscas puede ser engañoso."),
        ],
        "relacionadas": ["riesgo-cartera-dos-activos", "desviacion-tipica", "rentabilidad-cartera", "comisiones-fondos-inversion"],
    },
{
        "slug": "riesgo-cartera-dos-activos",
        "titulo": "Rentabilidad y riesgo de una cartera de dos activos",
        "titulo_seo": "Rentabilidad y volatilidad de una cartera de dos activos con correlación",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad esperada y la volatilidad de una cartera con dos activos según sus pesos y su correlación, y el reparto de mínimo riesgo.",
        "palabras": ["riesgo cartera dos activos", "volatilidad cartera", "correlacion cartera", "diversificacion riesgo", "cartera minima varianza", "markowitz calculadora", "acciones y bonos riesgo"],
        "intro": "Escribe la rentabilidad esperada y la volatilidad de cada activo, el porcentaje que pones en el primero y la correlación entre ellos (de −1 a 1).",
        "campos": [
            {"id": "r1", "etiqueta": "Rentabilidad esperada del activo 1 (por ejemplo, acciones)", "valor": 8, "paso": "any", "unidad": "%"},
            {"id": "s1", "etiqueta": "Volatilidad del activo 1", "valor": 16, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "r2", "etiqueta": "Rentabilidad esperada del activo 2 (por ejemplo, bonos)", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "s2", "etiqueta": "Volatilidad del activo 2", "valor": 5, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "w", "etiqueta": "Porcentaje en el activo 1", "valor": 60, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "rho", "etiqueta": "Correlación entre los dos", "valor": 0.1, "min": -1, "max": 1, "paso": "any"},
        ],
        "calculo": r"""
var r1 = Number(v.r1), s1 = Number(v.s1), r2 = Number(v.r2), s2 = Number(v.s2), w = Number(v.w) / 100, p = Number(v.rho);
if (!(s1 >= 0 && s2 >= 0)) return "Las volatilidades no pueden ser negativas.";
if (!(w >= 0 && w <= 1)) return "El porcentaje tiene que estar entre 0 y 100.";
if (!(p >= -1 && p <= 1)) return "La correlación tiene que estar entre −1 y 1.";
var rp = w * r1 + (1 - w) * r2;
var sp = Math.sqrt(w * w * s1 * s1 + (1 - w) * (1 - w) * s2 * s2 + 2 * w * (1 - w) * p * s1 * s2);
var den = s1 * s1 + s2 * s2 - 2 * p * s1 * s2;
var wmin = den > 0 ? Math.max(0, Math.min(1, (s2 * s2 - p * s1 * s2) / den)) : 0.5;
var smin = Math.sqrt(wmin * wmin * s1 * s1 + (1 - wmin) * (1 - wmin) * s2 * s2 + 2 * wmin * (1 - wmin) * p * s1 * s2);
return [
  ["Rentabilidad esperada de la cartera", rp, "pct"],
  ["Volatilidad de la cartera", sp, "pct"],
  ["Volatilidad si no diversificara (media ponderada)", w * s1 + (1 - w) * s2, "pct"],
  ["Riesgo que te ahorras por diversificar", w * s1 + (1 - w) * s2 - sp, "pct"],
  ["Reparto de mínimo riesgo: % en el activo 1", wmin * 100, "pct"],
  ["Volatilidad mínima posible", smin, "pct"],
  ["Rango probable en un año (±2 volatilidades)", (rp - 2 * sp).toFixed(1).replace(".", ",") + " % a " + (rp + 2 * sp).toFixed(1).replace(".", ",") + " %", "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La rentabilidad de la cartera es la media ponderada de las dos, pero el riesgo no: depende de cómo se muevan juntas (la <strong>correlación</strong>).</p>
<code class="formula">Rentabilidad = w × r₁ + (1 − w) × r₂</code>
<code class="formula">Volatilidad = √(w²σ₁² + (1 − w)²σ₂² + 2w(1 − w)ρσ₁σ₂)</code>
<p>Si la correlación es menor que 1, la volatilidad de la cartera es menor que la media de las volatilidades: es el efecto de la diversificación, la base de la teoría de carteras de Markowitz.</p>
<h2>Ejemplo</h2>
<p>60 % en acciones (8 %, volatilidad 16 %) y 40 % en bonos (3 %, volatilidad 5 %) con correlación 0,1: rentabilidad esperada del 6 % y volatilidad del 10 %, frente al 11,6 % que darían sin diversificar.</p>
""",
        "faq": [
            ("¿Qué correlación tienen las acciones y los bonos?", "Ha cambiado con el tiempo: durante muchos años fue cercana a 0 o negativa, pero en épocas de inflación alta ha sido positiva. Un valor entre 0 y 0,3 es una hipótesis razonable."),
            ("¿Qué significa el rango probable?", "Si las rentabilidades fueran normales, en unos 19 de cada 20 años la rentabilidad estaría dentro de ese rango. En la realidad, los años muy malos son algo más frecuentes."),
            ("¿Por qué el mínimo riesgo no es todo en bonos?", "Porque añadir un poco de un activo poco correlacionado reduce el riesgo total, aunque ese activo sea más volátil."),
        ],
        "relacionadas": ["ratio-sharpe", "cartera-por-edad", "rebalanceo-cartera", "desviacion-tipica"],
    },
{
        "slug": "valor-esperado-escenarios",
        "titulo": "Rentabilidad esperada con escenarios",
        "titulo_seo": "Rentabilidad esperada de una inversión con escenarios optimista, base y pesimista",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad esperada de una inversión a partir de varios escenarios con su probabilidad, la ganancia esperada en euros y el riesgo.",
        "palabras": ["valor esperado inversion", "rentabilidad esperada", "escenarios inversion", "optimista pesimista inversion", "esperanza matematica inversion", "probabilidad escenarios", "analisis de escenarios"],
        "intro": "Escribe la probabilidad y la rentabilidad de cada escenario. Las probabilidades tienen que sumar 100 %.",
        "campos": [
            {"id": "cap", "etiqueta": "Dinero invertido", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "p1", "etiqueta": "Probabilidad del escenario optimista", "valor": 25, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "r1", "etiqueta": "Rentabilidad en el escenario optimista", "valor": 30, "paso": "any", "unidad": "%"},
            {"id": "p2", "etiqueta": "Probabilidad del escenario base", "valor": 50, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "r2", "etiqueta": "Rentabilidad en el escenario base", "valor": 8, "paso": "any", "unidad": "%"},
            {"id": "p3", "etiqueta": "Probabilidad del escenario pesimista", "valor": 25, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "r3", "etiqueta": "Rentabilidad en el escenario pesimista", "valor": -20, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var c = Number(v.cap) || 0;
var p = [Number(v.p1) || 0, Number(v.p2) || 0, Number(v.p3) || 0].map(function (x) { return x / 100; });
var r = [Number(v.r1) || 0, Number(v.r2) || 0, Number(v.r3) || 0];
var sp = p[0] + p[1] + p[2];
if (Math.abs(sp - 1) > 0.0001) return "Las probabilidades tienen que sumar 100 % (ahora suman " + Math.round(sp * 1000) / 10 + " %).";
var e = p[0] * r[0] + p[1] * r[1] + p[2] * r[2];
var varz = p[0] * Math.pow(r[0] - e, 2) + p[1] * Math.pow(r[1] - e, 2) + p[2] * Math.pow(r[2] - e, 2);
var perd = 0; for (var i = 0; i < 3; i++) if (r[i] < 0) perd += p[i];
var res = [
  ["Rentabilidad esperada", e, "pct"],
  ["Desviación típica (riesgo)", Math.sqrt(varz), "pct"],
  ["Probabilidad de perder dinero", perd * 100, "pct"],
];
if (c > 0) {
  res.push(["Ganancia esperada", c * e / 100, "eur"]);
  res.push(["En el mejor escenario", c * (1 + Math.max.apply(null, r) / 100), "eur0"]);
  res.push(["En el peor escenario", c * (1 + Math.min.apply(null, r) / 100), "eur0"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La rentabilidad esperada es la media de las rentabilidades de cada escenario, ponderada por su probabilidad:</p>
<code class="formula">Rentabilidad esperada = Σ probabilidad × rentabilidad</code>
<code class="formula">Riesgo = √(Σ probabilidad × (rentabilidad − esperada)²)</code>
<h2>Ejemplo</h2>
<p>Un 25 % de probabilidad de ganar un 30 %, un 50 % de ganar un 8 % y un 25 % de perder un 20 %: la rentabilidad esperada es 0,25 × 30 + 0,5 × 8 + 0,25 × (−20) = <strong>6,5 %</strong>, con un riesgo (desviación típica) del 17,7 % y una probabilidad del 25 % de perder dinero.</p>
<p>La rentabilidad esperada no es lo que vas a ganar: es la media si pudieras repetir la inversión muchas veces. Mira también el peor escenario y pregúntate si podrías soportarlo.</p>
""",
        "faq": [
            ("¿Cómo estimo las probabilidades?", "Con datos históricos, informes de analistas o tu propio criterio. Lo importante es ser honesto y no ponerle poca probabilidad al escenario malo."),
            ("¿Puedo usar solo dos escenarios?", "Sí: pon 0 % de probabilidad en el que no uses."),
            ("¿Para qué sirve el riesgo?", "Para comparar inversiones con rentabilidades esperadas parecidas: entre dos con el mismo valor esperado, suele preferirse la de menor riesgo."),
        ],
        "relacionadas": ["probabilidad", "ratio-riesgo-beneficio", "riesgo-cartera-dos-activos", "media-ponderada"],
    },
{
        "slug": "comparar-depositos",
        "titulo": "Comparar dos depósitos o cuentas: cuál rinde más",
        "titulo_seo": "Comparar depósitos a plazo fijo: qué depósito da más intereses netos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Compara dos depósitos o cuentas remuneradas con distinta TAE, plazo y saldo máximo, y descubre cuál te deja más intereses netos tras la retención del 19 %.",
        "palabras": ["comparar depositos", "que deposito es mejor", "comparador depositos plazo fijo", "deposito 6 meses o 12 meses", "comparar cuentas remuneradas", "mejor deposito intereses", "tae deposito comparar"],
        "intro": "Escribe el dinero que quieres colocar y los datos de los dos depósitos. Si un depósito es más corto, suponemos que al vencer reinviertes el dinero al tipo que indiques hasta completar el plazo del otro.",
        "campos": [
            {"id": "cap", "etiqueta": "Dinero a invertir", "valor": 20000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "t1", "etiqueta": "TAE del depósito A", "valor": 2.5, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "m1", "etiqueta": "Plazo del depósito A", "valor": 6, "min": 1, "paso": 1, "unidad": "meses"},
            {"id": "x1", "etiqueta": "Saldo máximo del depósito A (0 sin límite)", "valor": 0, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "t2", "etiqueta": "TAE del depósito B", "valor": 2.1, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "m2", "etiqueta": "Plazo del depósito B", "valor": 12, "min": 1, "paso": 1, "unidad": "meses"},
            {"id": "x2", "etiqueta": "Saldo máximo del depósito B (0 sin límite)", "valor": 0, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "rein", "etiqueta": "TAE a la que reinviertes al vencer el más corto", "valor": 1.8, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var c = Number(v.cap), ri = (Number(v.rein) || 0) / 100;
var d = [[Number(v.t1) / 100, Math.floor(Number(v.m1)), Number(v.x1) || 0], [Number(v.t2) / 100, Math.floor(Number(v.m2)), Number(v.x2) || 0]];
if (!(c > 0)) return "Escribe el dinero a invertir.";
for (var i = 0; i < 2; i++) if (!(d[i][0] >= 0 && d[i][1] >= 1)) return "Revisa la TAE y el plazo de los dos depósitos.";
var H = Math.max(d[0][1], d[1][1]);
var neto = function (k) {
  var t = d[k][0], m = d[k][1], mx = d[k][2], rem = mx > 0 ? Math.min(c, mx) : c;
  var g = rem * (Math.pow(1 + t, m / 12) - 1) * 0.81;
  if (m < H) { var s = c + g; g += s * (Math.pow(1 + ri, (H - m) / 12) - 1) * 0.81; }
  return g;
};
var a = neto(0), b = neto(1);
return [
  ["Mejor opción a " + H + " meses", a > b ? "Depósito A" : b > a ? "Depósito B" : "Empate", "texto"],
  ["Intereses netos con A", a, "eur"],
  ["Intereses netos con B", b, "eur"],
  ["Diferencia", Math.abs(a - b), "eur"],
  ["TAE neta equivalente de A", (Math.pow(1 + a / c, 12 / H) - 1) * 100, "pct"],
  ["TAE neta equivalente de B", (Math.pow(1 + b / c, 12 / H) - 1) * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo los comparamos</h2>
<p>Para comparar de forma justa, miramos los dos depósitos durante el mismo tiempo: el plazo del más largo. Cuando vence el más corto, suponemos que reinviertes el capital y los intereses al tipo que pongas.</p>
<code class="formula">Intereses netos = saldo remunerado × ((1 + TAE)<sup>meses ÷ 12</sup> − 1) × (1 − 0,19)</code>
<p>Restamos la retención del 19 % que aplica el banco a los intereses en 2026, según el <a href="https://sede.agenciatributaria.gob.es/static_files/Sede/Programas_ayuda/Retenciones/2026/CUADRO_TIPOS_RETENCION_IRPF_2026.pdf" rel="nofollow">cuadro de retenciones de la Agencia Tributaria</a>.</p>
<h2>Ejemplo</h2>
<p>20.000 € en un depósito a 6 meses al 2,5 % o en uno a 12 meses al 2,1 %. Si al vencer el de 6 meses reinviertes al 1,8 %, al cabo de un año el de 6 meses deja unos 347 € netos y el de 12 meses, 340 €: casi igual. Si los tipos bajan más, gana el de 12 meses.</p>
""",
        "faq": [
            ("¿Qué pasa si cancelo un depósito antes de tiempo?", "Muchos permiten cancelarlo con una penalización sobre los intereses; algunos no lo permiten. Mira las condiciones antes de contratarlo."),
            ("¿Está garantizado mi dinero?", "Los depósitos en bancos españoles están cubiertos por el Fondo de Garantía de Depósitos hasta 100.000 € por titular y entidad."),
            ("¿Qué TAE de reinversión pongo?", "La que creas que habrá cuando venza el depósito corto. Si esperas bajadas de tipos, pon una más baja que la actual."),
        ],
        "relacionadas": ["interes-plazo-fijo", "intereses-cuenta-remunerada", "escalera-depositos", "rentabilidad-letras-del-tesoro"],
    },
{
        "slug": "escalera-depositos",
        "titulo": "Escalera de depósitos: reparto y vencimientos",
        "titulo_seo": "Escalera de depósitos: cómo repartir el dinero en varios plazos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Reparte tu dinero en una escalera de depósitos a distintos plazos para tener liquidez periódica y calcula los intereses netos de cada escalón.",
        "palabras": ["escalera de depositos", "estrategia escalera depositos", "repartir dinero depositos", "depositos escalonados", "liquidez depositos", "ladder depositos", "escalera letras del tesoro"],
        "intro": "Escribe el dinero total, cuántos escalones quieres y cada cuántos meses vence uno. Pon la TAE del plazo más corto y del más largo; los intermedios se interpolan.",
        "campos": [
            {"id": "cap", "etiqueta": "Dinero total", "valor": 30000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "n", "etiqueta": "Número de escalones", "valor": 4, "min": 2, "max": 12, "paso": 1},
            {"id": "sep", "etiqueta": "Meses entre vencimientos", "valor": 3, "min": 1, "max": 24, "paso": 1, "unidad": "meses"},
            {"id": "tmin", "etiqueta": "TAE del plazo más corto", "valor": 1.8, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "tmax", "etiqueta": "TAE del plazo más largo", "valor": 2.4, "min": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var c = Number(v.cap), n = Math.floor(Number(v.n)), s = Math.floor(Number(v.sep)), a = Number(v.tmin) / 100, b = Number(v.tmax) / 100;
if (!(c > 0)) return "Escribe el dinero total.";
if (!(n >= 2 && n <= 12)) return "Pon entre 2 y 12 escalones.";
if (!(s >= 1)) return "Escribe los meses entre vencimientos.";
var parte = c / n, tot = 0, r = [["Dinero en cada escalón", parte, "eur0"]];
for (var i = 1; i <= n; i++) {
  var m = s * i, t = a + (b - a) * (i - 1) / (n - 1);
  var g = parte * (Math.pow(1 + t, m / 12) - 1) * 0.81;
  tot += g;
  r.push(["Escalón " + i + ": " + m + " meses al " + (t * 100).toFixed(2).replace(".", ",") + " %", g, "eur"]);
}
r.push(["Intereses netos de la primera vuelta", tot, "eur"]);
r.push(["Tendrás dinero disponible cada", s + " meses", "texto"]);
return r;
""",
        "explicacion": """
<h2>Qué es una escalera de depósitos</h2>
<p>En vez de meter todo el dinero en un solo depósito, lo repartes a partes iguales en varios con plazos escalonados (por ejemplo, 3, 6, 9 y 12 meses). Cada vez que vence uno, tienes dinero disponible; si no lo necesitas, lo vuelves a colocar al plazo más largo. Así combinas liquidez con los tipos más altos de los plazos largos.</p>
<code class="formula">Intereses netos de cada escalón = parte × ((1 + TAE)<sup>meses ÷ 12</sup> − 1) × 0,81</code>
<p>Descontamos la retención del 19 % de 2026. Las TAE intermedias se reparten en línea recta entre la más corta y la más larga; si conoces las reales, ajusta el resultado.</p>
<h2>Ejemplo</h2>
<p>30.000 € en 4 escalones de 7.500 € a 3, 6, 9 y 12 meses, del 1,8 % al 2,4 %: en la primera vuelta ganas unos 330 € netos y tienes 7.500 € disponibles cada 3 meses.</p>
""",
        "faq": [
            ("¿Para qué sirve una escalera?", "Para no tener todo el dinero bloqueado mucho tiempo y para repartir el riesgo de que cambien los tipos de interés."),
            ("¿Se puede hacer con Letras del Tesoro?", "Sí, es muy habitual: comprar Letras a 3, 6, 9 y 12 meses y renovar cada una al vencer."),
            ("¿Qué hago cuando vence un escalón?", "Si no necesitas el dinero, colócalo al plazo más largo de la escalera para mantener la estructura."),
        ],
        "relacionadas": ["comparar-depositos", "interes-plazo-fijo", "rentabilidad-letras-del-tesoro", "fondo-de-emergencia"],
    },
{
        "slug": "rentabilidad-airbnb",
        "titulo": "Rentabilidad de un piso turístico o alquiler vacacional",
        "titulo_seo": "Rentabilidad de un alquiler vacacional o piso turístico tipo Airbnb",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad de un piso turístico según el precio por noche, la ocupación, las comisiones de la plataforma, la limpieza y los gastos fijos.",
        "palabras": ["rentabilidad airbnb", "rentabilidad piso turistico", "alquiler vacacional rentabilidad", "cuanto gana un piso turistico", "ocupacion alquiler vacacional", "airbnb o alquiler tradicional", "ingresos airbnb"],
        "intro": "Escribe el precio por noche, la ocupación que esperas, las comisiones y los gastos. Comprueba antes que tu municipio y tu comunidad de vecinos permiten el uso turístico.",
        "campos": [
            {"id": "precio", "etiqueta": "Valor del piso (o precio de compra con gastos)", "valor": 200000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "noche", "etiqueta": "Precio medio por noche", "valor": 90, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "ocup", "etiqueta": "Ocupación media del año", "valor": 60, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "estancia", "etiqueta": "Estancia media", "valor": 3, "min": 1, "paso": "any", "unidad": "noches"},
            {"id": "com", "etiqueta": "Comisión de la plataforma y gestión", "valor": 18, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "limp", "etiqueta": "Coste de limpieza por estancia", "valor": 35, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "fijos", "etiqueta": "Gastos fijos al año (suministros, comunidad, IBI, seguro, wifi)", "valor": 3600, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "trad", "etiqueta": "Alquiler mensual en alquiler tradicional (para comparar)", "valor": 900, "min": 0, "paso": 10, "unidad": "€"},
        ],
        "calculo": r"""
var P = Number(v.precio), pn = Number(v.noche), o = Number(v.ocup) / 100, e = Number(v.estancia), c = Number(v.com) / 100, l = Number(v.limp) || 0, f = Number(v.fijos) || 0, t = Number(v.trad) || 0;
if (!(P > 0 && pn > 0)) return "Escribe el valor del piso y el precio por noche.";
if (!(o >= 0 && o <= 1 && e >= 1)) return "Revisa la ocupación y la estancia media.";
var noches = 365 * o, ing = noches * pn, est = noches / e;
var gastos = ing * c + est * l + f;
var neto = ing - gastos;
var r = [
  ["Rentabilidad neta", neto / P * 100, "pct"],
  ["Beneficio neto al año (antes de impuestos)", neto, "eur0"],
  ["Ingresos brutos al año", ing, "eur0"],
  ["Noches ocupadas", noches, "int"],
  ["Gastos totales", gastos, "eur0"],
  ["Ocupación mínima para cubrir gastos", f / (365 * (pn * (1 - c) - l / e)) * 100, "pct"],
];
if (t > 0) {
  var tn = t * 12 - f * 0.6;
  r.push(["Beneficio neto con alquiler tradicional (aprox.)", tn, "eur0"]);
  r.push(["Diferencia a favor del " + (neto > tn ? "alquiler turístico" : "alquiler tradicional"), Math.abs(neto - tn), "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<code class="formula">Ingresos = 365 × ocupación × precio por noche</code>
<code class="formula">Gastos = ingresos × comisión + estancias × limpieza + gastos fijos</code>
<code class="formula">Rentabilidad neta = (ingresos − gastos) ÷ valor del piso</code>
<p>Las estancias son las noches ocupadas divididas entre la estancia media. Para comparar con el alquiler tradicional suponemos que en ese caso pagarías alrededor del 60 % de los gastos fijos (sin suministros ni wifi, que paga el inquilino).</p>
<h2>Ejemplo</h2>
<p>Un piso de 200.000 € a 90 € la noche con un 60 % de ocupación ingresa unos 19.700 € al año. Con un 18 % de comisiones, 35 € de limpieza cada 3 noches y 3.600 € de gastos fijos, quedan unos 10.000 €: una rentabilidad neta del 5 %. En alquiler tradicional a 900 € al mes quedarían unos 8.640 €.</p>
<h2>Antes de lanzarte</h2>
<p>Muchas ciudades limitan o prohíben las nuevas licencias turísticas, las comunidades de vecinos pueden vetarlas y hay que registrar el piso. El alquiler turístico exige además mucha más gestión. Estos ingresos tributan en la renta.</p>
""",
        "faq": [
            ("¿Qué ocupación es realista?", "Depende muchísimo de la zona y la temporada: en ciudades turísticas puede superar el 70 %, y en zonas de playa con temporada corta, quedarse en el 40 %."),
            ("¿Hace falta licencia?", "Sí, en la mayoría de comunidades hay que inscribir la vivienda en el registro turístico autonómico y, desde 2025, también obtener el número de registro único estatal."),
            ("¿Es más rentable que el alquiler tradicional?", "Suele dar más ingresos brutos, pero con más gastos, trabajo, riesgo regulatorio y meses vacíos. La diferencia neta a veces es pequeña."),
        ],
        "relacionadas": ["rentabilidad-alquiler", "rentabilidad-con-hipoteca", "rentabilidad-plaza-garaje", "periodo-de-recuperacion-inversion"],
    },
{
        "slug": "rentabilidad-plaza-garaje",
        "titulo": "Rentabilidad de una plaza de garaje o un trastero",
        "titulo_seo": "Rentabilidad de comprar una plaza de garaje o un trastero para alquilar",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad bruta y neta de comprar una plaza de garaje o un trastero para alquilarlo, con impuestos de compra, gastos y meses vacía.",
        "palabras": ["rentabilidad plaza de garaje", "invertir en plaza de garaje", "rentabilidad trastero", "alquilar plaza garaje", "comprar garaje para alquilar", "plaza de parking inversion", "rentabilidad neta garaje"],
        "intro": "Escribe el precio, los impuestos y gastos de compra, el alquiler mensual y los gastos anuales (comunidad, IBI, seguro).",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de compra", "valor": 20000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "gc", "etiqueta": "Impuestos y gastos de compra", "valor": 10, "min": 0, "max": 30, "paso": "any", "unidad": "%"},
            {"id": "alq", "etiqueta": "Alquiler mensual", "valor": 90, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "gastos", "etiqueta": "Gastos al año (comunidad, IBI, seguro)", "valor": 250, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "vacio", "etiqueta": "Meses vacía al año", "valor": 1, "min": 0, "max": 12, "paso": "any", "unidad": "meses"},
        ],
        "calculo": r"""
var p = Number(v.precio), gc = Number(v.gc) / 100, a = Number(v.alq), g = Number(v.gastos) || 0, vac = Number(v.vacio) || 0;
if (!(p > 0 && a > 0)) return "Escribe el precio y el alquiler.";
if (!(vac >= 0 && vac <= 12)) return "Los meses vacía tienen que estar entre 0 y 12.";
var inv = p * (1 + gc), ing = a * (12 - vac), neto = ing - g;
return [
  ["Rentabilidad neta", neto / inv * 100, "pct"],
  ["Rentabilidad bruta (alquiler ÷ precio)", a * 12 / p * 100, "pct"],
  ["Beneficio neto al año (antes de impuestos)", neto, "eur0"],
  ["Inversión total con gastos", inv, "eur0"],
  ["Años para recuperar la inversión", neto > 0 ? inv / neto : 0, "anios"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Rentabilidad bruta = alquiler × 12 ÷ precio</code>
<code class="formula">Rentabilidad neta = (alquiler × meses alquilada − gastos) ÷ (precio + impuestos y gastos de compra)</code>
<p>En la compra de una plaza de garaje o un trastero de segunda mano se paga el Impuesto de Transmisiones Patrimoniales de tu comunidad, más notaría y registro; si es nueva, IVA del 21 % (salvo que vaya con una vivienda, que lleva el 10 %).</p>
<h2>Ejemplo</h2>
<p>Una plaza de 20.000 € (22.000 € con gastos) alquilada a 90 € al mes, vacía un mes al año y con 250 € de gastos, deja 740 € netos: una rentabilidad neta del 3,4 % y una bruta del 5,4 %.</p>
<p>Las plazas de garaje tienen pocos gastos y poco riesgo de impago, pero su precio depende mucho de la zona: en barrios con poco aparcamiento se alquilan enseguida; en otros pueden pasar meses vacías.</p>
""",
        "faq": [
            ("¿Qué rentabilidad da una plaza de garaje?", "Suele estar entre el 3 y el 6 % neto, según la ciudad y el barrio."),
            ("¿El alquiler de un garaje lleva IVA?", "Sí: el alquiler de plazas de garaje y trasteros que no van con una vivienda lleva un 21 % de IVA y retención si el inquilino es una empresa. Consulta tu caso con un asesor."),
            ("¿Tributa en la renta?", "Sí, como rendimiento del capital inmobiliario. Puedes deducir gastos como el IBI, la comunidad, el seguro y la amortización, pero no se aplica la reducción de la vivienda habitual."),
        ],
        "relacionadas": ["rentabilidad-alquiler", "rentabilidad-airbnb", "periodo-de-recuperacion-inversion", "rentabilidad-inversion"],
    },
{
        "slug": "rentabilidad-con-hipoteca",
        "titulo": "Rentabilidad de comprar para alquilar con hipoteca",
        "titulo_seo": "Rentabilidad de un piso para alquilar con hipoteca: apalancamiento y cash on cash",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad sobre el dinero que pones al comprar un piso para alquilar con hipoteca (cash on cash), con la cuota, los gastos y el flujo de caja.",
        "palabras": ["rentabilidad con hipoteca", "cash on cash", "comprar para alquilar con hipoteca", "apalancamiento inmobiliario", "flujo de caja alquiler", "rentabilidad sobre capital aportado", "inversion inmobiliaria hipoteca"],
        "intro": "Escribe el precio, el porcentaje que financia el banco, las condiciones de la hipoteca, el alquiler y los gastos del piso.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del piso", "valor": 150000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "gc", "etiqueta": "Impuestos y gastos de compra", "valor": 10, "min": 0, "max": 30, "paso": "any", "unidad": "%"},
            {"id": "fin", "etiqueta": "Porcentaje financiado por el banco", "valor": 70, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "tin", "etiqueta": "Interés de la hipoteca (TIN)", "valor": 3, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "plazo", "etiqueta": "Plazo de la hipoteca", "valor": 25, "min": 1, "max": 40, "paso": 1, "unidad": "años"},
            {"id": "alq", "etiqueta": "Alquiler mensual", "valor": 850, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "gastos", "etiqueta": "Gastos al año (comunidad, IBI, seguros, reparaciones, vacíos)", "valor": 1800, "min": 0, "paso": 100, "unidad": "€"},
        ],
        "calculo": r"""
var P = Number(v.precio), gc = Number(v.gc) / 100, f = Number(v.fin) / 100, i = Number(v.tin) / 100 / 12, n = Math.floor(Number(v.plazo)) * 12, a = Number(v.alq), g = Number(v.gastos) || 0;
if (!(P > 0)) return "Escribe el precio del piso.";
if (!(f >= 0 && f <= 1)) return "El porcentaje financiado tiene que estar entre 0 y 100.";
if (!(n >= 12)) return "Escribe el plazo de la hipoteca.";
var L = P * f, aport = P * (1 - f) + P * gc;
var cuota = L === 0 ? 0 : i === 0 ? L / n : L * i / (1 - Math.pow(1 + i, -n));
var intAnio = 0, s = L;
for (var k = 0; k < 12; k++) { var int = s * i; intAnio += int; s -= cuota - int; }
var noi = a * 12 - g, flujo = noi - cuota * 12, amort = cuota * 12 - intAnio;
return [
  ["Rentabilidad sobre tu dinero (cash on cash)", flujo / aport * 100, "pct"],
  ["Rentabilidad contando lo que amortizas", (flujo + amort) / aport * 100, "pct"],
  ["Rentabilidad neta sin hipoteca (para comparar)", noi / (P * (1 + gc)) * 100, "pct"],
  ["Dinero que pones tú", aport, "eur0"],
  ["Cuota mensual de la hipoteca", cuota, "eur"],
  ["Flujo de caja al mes (alquiler − gastos − cuota)", flujo / 12, "eur"],
  ["Capital que amortizas el primer año", amort, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con hipoteca pones menos dinero propio, así que la rentabilidad sobre ese dinero puede ser mayor que la del piso: es el <strong>apalancamiento</strong>.</p>
<code class="formula">Flujo de caja = alquiler anual − gastos − cuotas de la hipoteca</code>
<code class="formula">Cash on cash = flujo de caja ÷ dinero aportado (entrada + impuestos y gastos)</code>
<p>Parte de la cuota es amortización de capital: no es un gasto, es patrimonio que ganas. Por eso también damos la rentabilidad sumando lo amortizado el primer año.</p>
<h2>Ejemplo</h2>
<p>Un piso de 150.000 € con un 70 % financiado al 3 % a 25 años: pones 60.000 € y pagas unos 498 € al mes. Con 850 € de alquiler y 1.800 € de gastos, el flujo de caja es de unos 202 € al mes: un 4 % sobre tu dinero, y un 8,8 % contando lo que amortizas. Sin hipoteca, la rentabilidad neta sería del 5,1 %.</p>
<p>El apalancamiento funciona en los dos sentidos: si sube el tipo de interés o el piso queda vacío, tu rentabilidad baja más rápido.</p>
""",
        "faq": [
            ("¿Cuánto financian los bancos para un piso de inversión?", "Para segunda vivienda o inversión suelen financiar como máximo el 60 o 70 % del valor."),
            ("¿Es bueno un flujo de caja negativo?", "Significa que pones dinero cada mes. Puede compensar si esperas revalorización, pero aumenta el riesgo."),
            ("¿Y los impuestos?", "Los alquileres tributan en la renta, pero puedes deducir los intereses de la hipoteca, los gastos y la amortización del inmueble, lo que reduce mucho la factura fiscal."),
        ],
        "relacionadas": ["rentabilidad-alquiler", "hipoteca", "rentabilidad-airbnb", "alquilar-o-comprar"],
    },
{
        "slug": "rentabilidad-alquiler-habitaciones",
        "titulo": "Rentabilidad de alquilar un piso por habitaciones",
        "titulo_seo": "Rentabilidad de alquilar por habitaciones frente a alquilar el piso entero",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad de alquilar un piso por habitaciones, con ocupación, suministros y gastos, y compárala con alquilar el piso entero.",
        "palabras": ["rentabilidad alquiler por habitaciones", "alquilar por habitaciones", "alquiler habitaciones rentabilidad", "coliving rentabilidad", "piso por habitaciones o entero", "invertir alquiler habitaciones"],
        "intro": "Escribe el valor del piso, cuántas habitaciones alquilas y a qué precio, la ocupación que esperas y los gastos que pagas tú como propietario.",
        "campos": [
            {"id": "precio", "etiqueta": "Valor del piso (o precio de compra con gastos)", "valor": 180000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "hab", "etiqueta": "Número de habitaciones que alquilas", "valor": 4, "min": 1, "paso": 1},
            {"id": "alq", "etiqueta": "Alquiler medio por habitación al mes", "valor": 400, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "ocup", "etiqueta": "Ocupación media del año", "valor": 90, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "sumi", "etiqueta": "Suministros e internet que pagas tú al mes", "valor": 200, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "fijos", "etiqueta": "Gastos fijos al año (comunidad, IBI, seguro, reparaciones)", "valor": 1500, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "entero", "etiqueta": "Alquiler mensual del piso entero (para comparar)", "valor": 1000, "min": 0, "paso": 10, "unidad": "€"},
        ],
        "calculo": r"""
var P = Number(v.precio), h = Math.floor(Number(v.hab)), a = Number(v.alq), o = Number(v.ocup) / 100, s = Number(v.sumi) || 0, f = Number(v.fijos) || 0, e = Number(v.entero) || 0;
if (!(P > 0 && h >= 1 && a > 0)) return "Escribe el valor del piso, las habitaciones y el alquiler por habitación.";
if (!(o >= 0 && o <= 1)) return "La ocupación tiene que estar entre 0 y 100 %.";
var ing = h * a * 12 * o, gastos = s * 12 + f, neto = ing - gastos;
var r = [
  ["Rentabilidad neta por habitaciones", neto / P * 100, "pct"],
  ["Beneficio neto al año (antes de impuestos)", neto, "eur0"],
  ["Beneficio neto al mes", neto / 12, "eur"],
  ["Ingresos al año", ing, "eur0"],
  ["Gastos al año", gastos, "eur0"],
  ["Ocupación mínima para cubrir gastos", gastos / (h * a * 12) * 100, "pct"],
];
if (e > 0) {
  var ne = e * 12 - f;
  r.push(["Rentabilidad neta con el piso entero", ne / P * 100, "pct"]);
  r.push(["Diferencia al año a favor de " + (neto >= ne ? "las habitaciones" : "alquilar entero"), Math.abs(neto - ne), "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Ingresos = habitaciones × alquiler por habitación × 12 × ocupación</code>
<code class="formula">Gastos = suministros × 12 + gastos fijos</code>
<code class="formula">Rentabilidad neta = (ingresos − gastos) ÷ valor del piso</code>
<p>Al alquilar por habitaciones lo normal es que el propietario pague la luz, el agua, el gas e internet, y que haya más rotación. Al comparar con el piso entero suponemos que el inquilino paga los suministros y que el piso está ocupado todo el año.</p>
<h2>Ejemplo</h2>
<p>Un piso de 180.000 € con 4 habitaciones a 400 € y un 90 % de ocupación ingresa 17.280 € al año. Con 200 € al mes de suministros y 1.500 € de gastos fijos quedan 13.380 €: un 7,4 % neto. Alquilado entero a 1.000 € al mes quedarían 10.500 €, un 5,8 %.</p>
<h2>Lo que no sale en la cuenta</h2>
<p>Alquilar por habitaciones exige amueblar, buscar inquilinos más a menudo, mediar en la convivencia y dedicarle más tiempo. Además, el contrato de una habitación no es de vivienda habitual completa, así que su tratamiento legal y fiscal puede ser distinto: consúltalo antes.</p>
""",
        "faq": [
            ("¿Es más rentable alquilar por habitaciones?", "Casi siempre da más ingresos brutos que alquilar el piso entero, pero con más gastos, más rotación y más trabajo. La diferencia neta depende sobre todo de la ocupación."),
            ("¿Qué ocupación debo poner?", "En ciudades universitarias o con mucha demanda se puede rondar el 90-95 %; en zonas con menos demanda es prudente poner un 80 % o menos."),
            ("¿Quién paga los suministros?", "Lo habitual es que los pague el propietario y los incluya en el precio, o que se repartan a partes iguales entre los inquilinos. Si los paga cada inquilino, pon 0 en suministros."),
        ],
        "relacionadas": ["rentabilidad-alquiler", "rentabilidad-airbnb", "rentabilidad-con-hipoteca", "gastos-piso-compartido"],
    },
{
        "slug": "revalorizacion-vivienda",
        "titulo": "Cuánto valdrá mi casa dentro de unos años",
        "titulo_seo": "Revalorización de una vivienda: cuánto valdrá mi casa en el futuro",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto valdrá tu casa dentro de unos años según la subida anual de precios, y cuánto es esa ganancia descontando la inflación.",
        "palabras": ["cuanto valdra mi casa", "revalorizacion vivienda", "valor futuro piso", "subida precio vivienda", "cuanto se revaloriza un piso", "plusvalia vivienda calculadora"],
        "intro": "Escribe lo que vale hoy tu casa, la subida anual que esperas y dentro de cuántos años quieres saberlo. Si pones la inflación, verás también la ganancia real.",
        "campos": [
            {"id": "valor", "etiqueta": "Valor actual de la vivienda", "valor": 200000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "sube", "etiqueta": "Subida anual esperada del precio", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Dentro de", "valor": 10, "min": 1, "max": 60, "paso": 1, "unidad": "años"},
            {"id": "infl", "etiqueta": "Inflación media esperada", "valor": 2, "paso": "any", "unidad": "%"},
            {"id": "compra", "etiqueta": "Lo que pagaste por ella (opcional)", "valor": 0, "min": 0, "paso": 1000, "unidad": "€"},
        ],
        "calculo": r"""
var V = Number(v.valor), g = Number(v.sube) / 100, n = Math.floor(Number(v.anios)), inf = Number(v.infl) / 100 || 0, c = Number(v.compra) || 0;
if (!(V > 0)) return "Escribe el valor actual de la vivienda.";
if (!(n >= 1)) return "Escribe dentro de cuántos años.";
if (!(g > -1 && inf > -1)) return "Revisa los porcentajes.";
var fut = V * Math.pow(1 + g, n), real = fut / Math.pow(1 + inf, n);
var r = [
  ["Valor dentro de " + n + " años", fut, "eur0"],
  ["Ganancia sobre el valor actual", fut - V, "eur0"],
  ["Subida total", (fut / V - 1) * 100, "pct"],
  ["Valor futuro en euros de hoy (descontando la inflación)", real, "eur0"],
  ["Ganancia real (en euros de hoy)", real - V, "eur0"],
];
if (c > 0) r.push(["Ganancia sobre lo que pagaste", fut - c, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Valor futuro = valor actual × (1 + subida anual)<sup>años</sup></code>
<code class="formula">Valor en euros de hoy = valor futuro ÷ (1 + inflación)<sup>años</sup></code>
<p>Es interés compuesto aplicado al precio de la casa: cada año sube sobre lo que ya había subido. Como la inflación también sube el resto de cosas, el valor en euros de hoy te dice cuánto más rico eres de verdad.</p>
<h2>Ejemplo</h2>
<p>Una casa de 200.000 € que sube un 3 % al año valdrá unos 268.800 € dentro de 10 años. Con una inflación del 2 %, eso equivale a unos 220.500 € de hoy: la ganancia real es de unos 20.500 €, no de 68.800 €.</p>
<h2>Ojo con las previsiones</h2>
<p>Los precios de la vivienda no suben en línea recta: hay años de grandes subidas y otros de caídas, y cada barrio va a su ritmo. Usa varias subidas (por ejemplo, 0 %, 2 % y 4 %) para ver un rango. Al vender, recuerda que pagarás impuestos por la ganancia y gastos de venta.</p>
""",
        "faq": [
            ("¿Qué subida anual pongo?", "A largo plazo, la vivienda en España ha subido de media algo por encima de la inflación, pero con ciclos muy fuertes. Si no sabes qué poner, prueba con la inflación esperada más un 1 %."),
            ("¿El valor incluye las reformas?", "No. Si haces reformas importantes, el valor puede subir más, pero también has invertido más dinero."),
            ("¿Cuánto pagaré de impuestos al venderla?", "La ganancia tributa en el IRPF y además se paga la plusvalía municipal. Depende de tu caso y de tu municipio."),
        ],
        "relacionadas": ["inflacion", "rentabilidad-real-inflacion", "interes-compuesto", "alquilar-o-comprar"],
    },
{
        "slug": "anos-sueldo-comprar-piso",
        "titulo": "Cuántos años de sueldo cuesta un piso",
        "titulo_seo": "Cuántos años de sueldo necesito para comprar un piso",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántos años de sueldo cuesta un piso, cuánto tardarás en ahorrar la entrada y si el precio es asequible para tus ingresos.",
        "palabras": ["años de sueldo para comprar un piso", "esfuerzo compra vivienda", "cuantos años de salario cuesta una casa", "puedo permitirme este piso", "precio vivienda ingresos", "asequibilidad vivienda"],
        "intro": "Escribe el precio del piso, los ingresos netos al año de tu hogar y qué parte ahorras. Verás cuántos años de sueldo íntegro supone y cuánto tardarás en reunir la entrada.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del piso", "valor": 250000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "ing", "etiqueta": "Ingresos netos del hogar al año", "valor": 30000, "min": 0, "paso": 500, "unidad": "€"},
            {"id": "ahorro", "etiqueta": "Parte de los ingresos que ahorras", "valor": 20, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "entrada", "etiqueta": "Entrada más impuestos y gastos de compra", "valor": 30, "min": 0, "max": 100, "paso": "any", "unidad": "% del precio"},
            {"id": "tengo", "etiqueta": "Lo que ya tienes ahorrado", "valor": 0, "min": 0, "paso": 500, "unidad": "€"},
        ],
        "calculo": r"""
var P = Number(v.precio), I = Number(v.ing), a = Number(v.ahorro) / 100, e = Number(v.entrada) / 100, t = Number(v.tengo) || 0;
if (!(P > 0 && I > 0)) return "Escribe el precio del piso y tus ingresos.";
var anios = P / I, falta = Math.max(0, P * e - t);
var ver = anios <= 5 ? "asequible" : anios <= 7 ? "exigente" : anios <= 9 ? "muy exigente" : "fuera de alcance para la mayoría";
var r = [
  ["Años de sueldo íntegro", anios, "anios"],
  ["Veredicto", ver, "texto"],
  ["Dinero necesario para la entrada y los gastos", P * e, "eur0"],
  ["Te falta por ahorrar", falta, "eur0"],
];
if (falta > 0) r.push(["Años para ahorrar lo que falta", a > 0 ? falta / (I * a) : "nunca, sin ahorrar", a > 0 ? "anios" : "texto"]);
r.push(["Precio máximo con 5 años de ingresos", I * 5, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Años de sueldo = precio del piso ÷ ingresos netos anuales del hogar</code>
<code class="formula">Años para la entrada = (precio × % de entrada y gastos − ahorrado) ÷ (ingresos × % de ahorro)</code>
<p>Los bancos suelen financiar como máximo el 80 % del precio de la vivienda habitual, así que hay que poner un 20 % de entrada más alrededor de un 10 % de impuestos y gastos. Por eso proponemos un 30 %.</p>
<h2>Cómo interpretar el resultado</h2>
<ul>
<li><strong>Hasta 5 años:</strong> asequible; la cuota de la hipoteca no debería pasar de un tercio de tus ingresos.</li>
<li><strong>De 5 a 7 años:</strong> exigente, pero posible con una buena entrada.</li>
<li><strong>De 7 a 9 años:</strong> muy exigente; la hipoteca se llevaría gran parte del sueldo.</li>
<li><strong>Más de 9 años:</strong> fuera de alcance para la mayoría de hogares.</li>
</ul>
<p>Estos umbrales son orientativos: dependen también de los tipos de interés y del plazo de la hipoteca.</p>
<h2>Ejemplo</h2>
<p>Un piso de 250.000 € con 30.000 € netos al año cuesta 8,3 años de sueldo: muy exigente. La entrada y los gastos suman 75.000 €; ahorrando un 20 % (6.000 € al año) tardarías 12,5 años en reunirlos.</p>
""",
        "faq": [
            ("¿Por qué se usan ingresos netos?", "Porque es el dinero que de verdad tienes para pagar la hipoteca. Si comparas con estadísticas que usan ingresos brutos, el número de años será menor."),
            ("¿Cuántos años de sueldo es razonable?", "Se suele considerar razonable que un piso cueste entre 3 y 5 años de ingresos del hogar."),
            ("¿Cómo puedo reducir el tiempo de ahorro?", "Ahorrando un porcentaje mayor, buscando un piso más barato o en otra zona, o con hipotecas que financian más del 80 %, como las que tienen aval público para jóvenes."),
        ],
        "relacionadas": ["ahorro-entrada-piso", "cuanta-hipoteca-puedo-pagar", "hipoteca", "alquilar-o-comprar"],
    },
{
        "slug": "pagar-hipoteca-o-invertir",
        "titulo": "Amortizar hipoteca o invertir: qué sale mejor",
        "titulo_seo": "¿Amortizar hipoteca o invertir? Calculadora para comparar",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Compara qué te deja más dinero: usar unos ahorros para amortizar la hipoteca o invertirlos, con el interés, la rentabilidad y los impuestos.",
        "palabras": ["amortizar hipoteca o invertir", "que es mejor amortizar o invertir", "adelantar hipoteca o invertir", "amortizacion anticipada vs inversion", "pagar hipoteca antes o invertir", "invertir en vez de amortizar"],
        "intro": "Escribe el dinero que tienes, el interés de tu hipoteca y los años que le quedan, la rentabilidad que esperas de la inversión y los impuestos sobre las ganancias.",
        "campos": [
            {"id": "x", "etiqueta": "Dinero disponible", "valor": 20000, "min": 0, "paso": 500, "unidad": "€"},
            {"id": "tin", "etiqueta": "Interés de la hipoteca (TIN)", "valor": 3, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Años que le quedan a la hipoteca", "valor": 20, "min": 1, "max": 40, "paso": 1, "unidad": "años"},
            {"id": "r", "etiqueta": "Rentabilidad anual esperada de la inversión", "valor": 6, "paso": "any", "unidad": "%"},
            {"id": "imp", "etiqueta": "Impuesto sobre las ganancias de la inversión", "valor": 21, "min": 0, "max": 60, "paso": "any", "unidad": "%"},
            {"id": "com", "etiqueta": "Comisión por amortizar anticipadamente", "valor": 0, "min": 0, "max": 5, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var X = Number(v.x), i = Number(v.tin) / 100 / 12, n = Math.floor(Number(v.anios)) * 12, R = Number(v.r), t = Number(v.imp) / 100 || 0, cm = Number(v.com) / 100 || 0;
if (!(X > 0)) return "Escribe el dinero disponible.";
if (!(n >= 12)) return "Escribe los años que le quedan a la hipoteca.";
function cuota(L) { return i === 0 ? L / n : L * i / (1 - Math.pow(1 + i, -n)); }
function neto(fv, ap) { var g = fv - ap; return g > 0 ? fv - g * t : fv; }
function compara(rAnual) {
  var rm = Math.pow(1 + rAnual / 100, 1 / 12) - 1;
  var c = cuota(X * (1 - cm));
  var fa = rm === 0 ? c * n : c * (Math.pow(1 + rm, n) - 1) / rm;
  var fb = X * Math.pow(1 + rm, n);
  return [neto(fa, c * n), neto(fb, X), c];
}
var res = compara(R), A = res[0], B = res[1], c = res[2];
var lo = -50, hi = 100;
for (var k = 0; k < 80; k++) { var m = (lo + hi) / 2, q = compara(m); if (q[1] > q[0]) hi = m; else lo = m; }
return [
  ["Sale mejor", B > A ? "invertir" : "amortizar la hipoteca", "texto"],
  ["Diferencia al final del plazo", Math.abs(B - A), "eur0"],
  ["Invirtiendo el dinero hoy, tendrías (neto)", B, "eur0"],
  ["Amortizando e invirtiendo lo que baja la cuota, tendrías (neto)", A, "eur0"],
  ["Lo que baja la cuota al amortizar", c, "eur"],
  ["Intereses que te ahorras amortizando", c * n - X * (1 - cm), "eur0"],
  ["Rentabilidad mínima para que invertir salga mejor", (lo + hi) / 2, "pct"],
];
""",
        "explicacion": """
<h2>Cómo lo comparamos</h2>
<p>Para que la comparación sea justa, en los dos casos gastas lo mismo cada mes:</p>
<ul>
<li><strong>Amortizar:</strong> usas el dinero para reducir la cuota de la hipoteca y cada mes inviertes lo que te ahorras de cuota.</li>
<li><strong>Invertir:</strong> sigues pagando la misma cuota e inviertes todo el dinero hoy.</li>
</ul>
<code class="formula">Baja de cuota = cuota de un préstamo por el dinero amortizado, al TIN y plazo que quedan</code>
<code class="formula">Invertir hoy: X × (1 + r)<sup>meses</sup> &nbsp;·&nbsp; Amortizar: baja de cuota × ((1 + r)<sup>meses</sup> − 1) ÷ r</code>
<p>Al final del plazo la hipoteca está pagada en los dos casos, así que gana el que deja más dinero invertido, tras restar los impuestos sobre la ganancia. También calculamos la rentabilidad a partir de la cual invertir sale mejor.</p>
<h2>Ejemplo</h2>
<p>Con 20.000 €, una hipoteca al 3 % a la que le quedan 20 años y una inversión al 6 % con un 21 % de impuestos, invertir deja unos 54.900 € netos y amortizar unos 45.300 €. Invertir compensa a partir de una rentabilidad de alrededor del 3,6 %.</p>
<h2>Lo que la cuenta no ve</h2>
<p>Amortizar da un ahorro seguro; la inversión es una previsión y puede ir peor. Amortizar también reduce tu riesgo si pierdes ingresos. Los impuestos sobre las ganancias dependen de tu caso: en España tributan en la base del ahorro del IRPF, cuyos tipos puedes consultar en la Agencia Tributaria.</p>
""",
        "faq": [
            ("¿Cuándo conviene amortizar?", "Cuando el interés de la hipoteca es alto en comparación con lo que esperas ganar invirtiendo después de impuestos, o cuando prefieres un ahorro seguro y menos deuda."),
            ("¿Es mejor reducir cuota o plazo?", "Reducir plazo ahorra más intereses; reducir cuota da más margen cada mes. Aquí usamos reducir cuota para invertir la diferencia y comparar en igualdad de condiciones."),
            ("¿Qué rentabilidad es realista?", "Un fondo indexado global ha dado históricamente alrededor de un 6-8 % anual a largo plazo, con años muy negativos por el camino. Para comparar con prudencia, usa una cifra menor."),
        ],
        "relacionadas": ["amortizacion-anticipada", "hipoteca", "interes-compuesto", "coste-oportunidad"],
    },
{
        "slug": "coste-empezar-tarde-invertir",
        "titulo": "Lo que pierdes por empezar a invertir tarde",
        "titulo_seo": "Coste de empezar a invertir tarde: lo que pierdes por esperar",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto dinero pierdes por empezar a invertir unos años más tarde y cuánto tendrías que aportar al mes para compensarlo.",
        "palabras": ["coste de empezar a invertir tarde", "empezar a invertir joven", "coste de esperar para invertir", "cuanto pierdo por no invertir", "invertir a los 20 o a los 30", "interes compuesto tiempo"],
        "intro": "Escribe cuánto aportarías al mes, la rentabilidad que esperas, tu edad, la edad a la que quieres retirarte y cuántos años retrasarías el empezar.",
        "campos": [
            {"id": "ap", "etiqueta": "Aportación mensual", "valor": 200, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "r", "etiqueta": "Rentabilidad anual esperada", "valor": 7, "paso": "any", "unidad": "%"},
            {"id": "edad", "etiqueta": "Edad actual", "valor": 30, "min": 0, "max": 100, "paso": 1, "unidad": "años"},
            {"id": "fin", "etiqueta": "Edad a la que dejarás de invertir", "valor": 65, "min": 1, "max": 110, "paso": 1, "unidad": "años"},
            {"id": "retraso", "etiqueta": "Años que retrasas el empezar", "valor": 10, "min": 1, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var ap = Number(v.ap), r = Number(v.r) / 100, e = Math.floor(Number(v.edad)), f = Math.floor(Number(v.fin)), d = Math.floor(Number(v.retraso));
if (!(ap > 0)) return "Escribe la aportación mensual.";
if (!(f > e)) return "La edad final tiene que ser mayor que la actual.";
if (!(d >= 1 && d < f - e)) return "Los años de retraso tienen que ser menos que los años que te quedan.";
var rm = Math.pow(1 + r, 1 / 12) - 1;
function fv(meses) { return rm === 0 ? ap * meses : ap * (Math.pow(1 + rm, meses) - 1) / rm; }
var n1 = (f - e) * 12, n2 = (f - e - d) * 12, A = fv(n1), B = fv(n2);
var nec = rm === 0 ? A / n2 : A * rm / (Math.pow(1 + rm, n2) - 1);
return [
  ["Lo que pierdes por esperar " + d + " años", A - B, "eur0"],
  ["Empezando ya, tendrías a los " + f + " años", A, "eur0"],
  ["Empezando a los " + (e + d) + " años, tendrías", B, "eur0"],
  ["Aportación mensual necesaria para compensarlo", nec, "eur"],
  ["Dinero que habrías aportado de más empezando ya", ap * (n1 - n2), "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Capital final = aportación × ((1 + r)<sup>meses</sup> − 1) ÷ r</code>
<p>Calculamos el capital final empezando hoy y empezando más tarde, con la misma aportación y la misma rentabilidad (pasada a mensual). La diferencia es lo que te cuesta esperar. Después calculamos qué aportación mensual necesitarías, empezando tarde, para llegar al mismo capital.</p>
<h2>Ejemplo</h2>
<p>Invirtiendo 200 € al mes al 7 % desde los 30 hasta los 65 años llegarías a unos 342.000 €. Si empiezas a los 40, a unos 157.000 €: pierdes unos 186.000 € por esperar 10 años, aunque solo habrías aportado 24.000 € más. Para compensarlo tendrías que aportar unos 440 € al mes.</p>
<p>La razón es el interés compuesto: los primeros años son los que más tiempo tienen para crecer.</p>
""",
        "faq": [
            ("¿Por qué pierdo tanto si solo aporto unos miles de euros menos?", "Porque el dinero que aportas al principio es el que más años pasa generando rentabilidad sobre rentabilidad. Los últimos años de crecimiento son los más grandes."),
            ("¿Qué rentabilidad pongo?", "Es una previsión. Para una cartera de acciones global a largo plazo se suele usar entre un 5 y un 7 % nominal; para algo más conservador, entre un 2 y un 4 %."),
            ("¿Tiene en cuenta la inflación o los impuestos?", "No. Si quieres el resultado en euros de hoy, usa una rentabilidad real (restando la inflación esperada)."),
        ],
        "relacionadas": ["interes-compuesto", "ahorro-mensual-jubilacion", "cuanto-tardo-en-ser-millonario", "coste-oportunidad"],
    },
{
        "slug": "ahorro-estudios-hijos",
        "titulo": "Cuánto ahorrar para los estudios de los hijos",
        "titulo_seo": "Cuánto ahorrar al mes para la universidad de mis hijos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto dinero necesitarás para los estudios de tu hijo y cuánto tienes que ahorrar al mes desde hoy, con inflación y rentabilidad.",
        "palabras": ["ahorro estudios hijos", "cuanto ahorrar para la universidad", "ahorrar para la universidad de mi hijo", "coste universidad hijos", "plan de ahorro estudios", "ahorro educacion hijos"],
        "intro": "Escribe la edad de tu hijo, a qué edad empezará los estudios, cuánto cuestan hoy al año y cuántos años durarán. Añade la inflación, la rentabilidad del ahorro y lo que ya tengas.",
        "campos": [
            {"id": "edad", "etiqueta": "Edad actual del hijo o hija", "valor": 3, "min": 0, "max": 30, "paso": 1, "unidad": "años"},
            {"id": "inicio", "etiqueta": "Edad a la que empezará los estudios", "valor": 18, "min": 1, "max": 40, "paso": 1, "unidad": "años"},
            {"id": "coste", "etiqueta": "Coste anual de los estudios hoy (matrícula, alojamiento, material)", "valor": 6000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "dur", "etiqueta": "Duración de los estudios", "valor": 4, "min": 1, "max": 10, "paso": 1, "unidad": "años"},
            {"id": "inf", "etiqueta": "Subida anual de los costes (inflación)", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "r", "etiqueta": "Rentabilidad anual del ahorro", "valor": 4, "paso": "any", "unidad": "%"},
            {"id": "ya", "etiqueta": "Lo que ya tienes ahorrado para esto", "valor": 0, "min": 0, "paso": 100, "unidad": "€"},
        ],
        "calculo": r"""
var e = Math.floor(Number(v.edad)), s = Math.floor(Number(v.inicio)), c = Number(v.coste), d = Math.floor(Number(v.dur)), inf = Number(v.inf) / 100 || 0, r = Number(v.r) / 100 || 0, ya = Number(v.ya) || 0;
if (!(c > 0 && d >= 1)) return "Escribe el coste anual y la duración de los estudios.";
if (!(s > e)) return "La edad de inicio tiene que ser mayor que la edad actual.";
var t = s - e, obj = 0;
for (var k = 0; k < d; k++) obj += c * Math.pow(1 + inf, t + k);
var m = t * 12, rm = Math.pow(1 + r, 1 / 12) - 1;
var falta = obj - ya * Math.pow(1 + r, t);
var mes = falta <= 0 ? 0 : rm === 0 ? falta / m : falta * rm / (Math.pow(1 + rm, m) - 1);
return [
  ["Ahorro mensual necesario", mes, "eur"],
  ["Coste total de los estudios (con la inflación)", obj, "eur0"],
  ["Coste total a precios de hoy", c * d, "eur0"],
  ["Años para ahorrar", t, "int"],
  ["Lo que aportarás en total", mes * m, "eur0"],
  ["Lo que pondrá la rentabilidad", Math.max(0, obj - mes * m - ya), "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Coste de cada curso = coste de hoy × (1 + inflación)<sup>años hasta ese curso</sup></code>
<code class="formula">Ahorro mensual = (coste total − ahorrado × (1 + r)<sup>años</sup>) × r<sub>mes</sub> ÷ ((1 + r<sub>mes</sub>)<sup>meses</sup> − 1)</code>
<p>Sumamos lo que costará cada curso cuando llegue, con los precios subiendo cada año, y calculamos cuánto hay que ahorrar al mes hasta el primer curso para tener ese dinero. Suponemos, por prudencia, que el dinero ya no rinde durante los estudios.</p>
<h2>Ejemplo</h2>
<p>Para un niño de 3 años que empezará la universidad a los 18, con un coste de 6.000 € al año durante 4 años y una inflación del 3 %, harán falta unos 39.000 €. Ahorrando al 4 %, basta con unos 160 € al mes durante 15 años.</p>
<h2>Cuánto cuesta estudiar</h2>
<p>Una carrera en una universidad pública cuesta de matrícula entre unos 700 y 2.500 € al año según la comunidad y la carrera; si hay que vivir fuera de casa, el alojamiento y la manutención pueden sumar 8.000 € o más al año. Las universidades privadas cuestan bastante más.</p>
""",
        "faq": [
            ("¿Qué coste anual pongo?", "Suma la matrícula, los libros y, si estudiará fuera, el alojamiento, la comida y los viajes. Si no lo sabes, calcula dos escenarios: estudiando en casa y estudiando fuera."),
            ("¿Dónde guardo este ahorro?", "Si faltan muchos años, se suele usar una cartera con parte en renta variable y reducir el riesgo al acercarse la fecha. Si faltan pocos años, mejor depósitos o cuentas remuneradas."),
            ("¿Y si consigue una beca?", "Las becas del Ministerio de Educación cubren la matrícula y pueden dar una cuantía fija y otra por residencia. Lo que ahorres de más puede servir para un máster o la entrada de un piso."),
        ],
        "relacionadas": ["ahorro-objetivo", "interes-compuesto", "inflacion", "coste-bebe-primer-ano"],
    },
{
        "slug": "ahorro-en-pareja",
        "titulo": "Cuánto pone cada uno en pareja",
        "titulo_seo": "Gastos en pareja: cuánto aporta cada uno según sus ingresos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Reparte los gastos comunes de la pareja de forma proporcional a los ingresos, a partes iguales o para que a los dos os quede el mismo dinero libre.",
        "palabras": ["gastos en pareja", "cuanto pone cada uno en pareja", "repartir gastos pareja proporcional", "cuenta comun pareja", "pareja sueldos diferentes gastos", "reparto proporcional ingresos"],
        "intro": "Escribe los ingresos netos al mes de cada uno y los gastos comunes (alquiler o hipoteca, compra, suministros, ahorro común). Verás tres formas de repartirlos.",
        "campos": [
            {"id": "a", "etiqueta": "Ingresos netos al mes de la persona 1", "valor": 2000, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "b", "etiqueta": "Ingresos netos al mes de la persona 2", "valor": 1500, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "g", "etiqueta": "Gastos comunes al mes", "valor": 1800, "min": 0, "paso": 50, "unidad": "€"},
        ],
        "calculo": r"""
var A = Number(v.a) || 0, B = Number(v.b) || 0, G = Number(v.g);
if (!(A + B > 0 && G > 0)) return "Escribe los ingresos y los gastos comunes.";
if (G > A + B) return "Los gastos comunes superan los ingresos de los dos.";
var pa = G * A / (A + B), pb = G - pa;
var la = Math.min(G, Math.max(0, (G + A - B) / 2)), lb = G - la;
return [
  ["Proporcional: aporta la persona 1", pa, "eur"],
  ["Proporcional: aporta la persona 2", pb, "eur"],
  ["Porcentaje de los ingresos que aporta cada uno", G / (A + B) * 100, "pct"],
  ["A partes iguales: cada uno aporta", G / 2, "eur"],
  ["A partes iguales: % del sueldo de la persona 1", A > 0 ? G / 2 / A * 100 : 0, "pct"],
  ["A partes iguales: % del sueldo de la persona 2", B > 0 ? G / 2 / B * 100 : 0, "pct"],
  ["Mismo dinero libre: aporta la persona 1", la, "eur"],
  ["Mismo dinero libre: aporta la persona 2", lb, "eur"],
  ["Mismo dinero libre: a cada uno le queda", Math.min(A - la, B - lb), "eur"],
];
""",
        "explicacion": """
<h2>Tres formas de repartir</h2>
<ul>
<li><strong>Proporcional a los ingresos:</strong> cada uno pone el mismo porcentaje de su sueldo. <code>Aporta 1 = gastos × ingresos 1 ÷ (ingresos 1 + ingresos 2)</code></li>
<li><strong>A partes iguales:</strong> cada uno pone la mitad. Es sencillo, pero pesa más en quien gana menos.</li>
<li><strong>Mismo dinero libre:</strong> después de pagar los gastos comunes, a los dos os queda lo mismo. <code>Aporta 1 = (gastos + ingresos 1 − ingresos 2) ÷ 2</code></li>
</ul>
<h2>Ejemplo</h2>
<p>Con 2.000 € y 1.500 € de ingresos y 1.800 € de gastos comunes: en el reparto proporcional, la persona 1 pone 1.028,57 € y la 2, 771,43 € (el 51,4 % de cada sueldo). A partes iguales, 900 € cada uno. Para que a los dos os quede lo mismo, la persona 1 pondría 1.150 € y la 2, 650 €, y a cada uno le quedarían 850 €.</p>
<p>Ninguna fórmula es la correcta: lo importante es que los dos estéis de acuerdo. El reparto proporcional es el más habitual cuando los sueldos son distintos.</p>
""",
        "faq": [
            ("¿Qué gastos son comunes?", "Normalmente la vivienda, los suministros, la compra, el seguro del hogar, los gastos de los hijos y el ahorro común. Los gastos personales los paga cada uno."),
            ("¿Conviene tener una cuenta común?", "Es práctico: cada uno transfiere su parte cada mes y desde esa cuenta se pagan los recibos. Así es más fácil controlar los gastos compartidos."),
            ("¿Y si uno no tiene ingresos?", "Con el reparto proporcional, quien no tiene ingresos no aporta dinero. Muchas parejas compensan con el trabajo de casa o el cuidado de los hijos."),
        ],
        "relacionadas": ["dividir-cuenta", "regla-50-30-20", "gastos-piso-compartido", "tasa-de-ahorro"],
    },
{
        "slug": "ahorro-por-redondeo",
        "titulo": "Cuánto ahorro redondeando mis compras",
        "titulo_seo": "Ahorro por redondeo: cuánto ahorras redondeando cada compra",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto ahorras al mes y al año redondeando cada compra al euro (o a 2, 5 o 10 €), como hacen las apps de ahorro, y cuánto sería invertido.",
        "palabras": ["ahorro por redondeo", "redondeo de compras", "ahorrar redondeando", "redondeo al euro", "app redondeo ahorro", "cuanto ahorro con el redondeo"],
        "intro": "Escribe cuántas compras haces al mes con tarjeta y a cuánto redondeas. Si quieres un cálculo exacto, pega los importes de algunas compras tuyas.",
        "campos": [
            {"id": "n", "etiqueta": "Compras con tarjeta al mes", "valor": 40, "min": 0, "paso": 1},
            {"id": "u", "etiqueta": "Redondear a", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "1 € más cercano por arriba"), ("2", "2 €"), ("5", "5 €"), ("10", "10 €")]},
            {"id": "mult", "etiqueta": "Multiplicador del redondeo", "valor": 1, "min": 1, "max": 10, "paso": 1, "unidad": "×"},
            {"id": "imp", "etiqueta": "Importes de algunas compras tuyas (opcional)", "tipo": "texto", "valor": "", "ejemplo": "Por ejemplo: 3,45; 12,80; 27,10; 1,99"},
            {"id": "r", "etiqueta": "Rentabilidad anual si lo inviertes", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Durante", "valor": 5, "min": 1, "max": 50, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var n = Number(v.n), u = Number(v.u), mu = Math.max(1, Number(v.mult) || 1), r = Number(v.r) / 100 || 0, y = Math.floor(Number(v.anios));
if (!(n > 0)) return "Escribe cuántas compras haces al mes.";
if (!(y >= 1)) return "Escribe durante cuántos años.";
var medio = u / 2, txt = String(v.imp || "").trim(), cuenta = 0;
if (txt) {
  var lista = txt.replace(/,/g, ".").split(/[;\s]+/).filter(function (x) { return x !== ""; }).map(Number);
  if (lista.some(function (x) { return !(x >= 0); })) return "Revisa los importes: sepáralos con punto y coma.";
  var suma = 0;
  lista.forEach(function (x) { var c = Math.round(x * 100), uc = Math.round(u * 100), resto = c % uc; suma += resto === 0 ? 0 : (uc - resto) / 100; });
  medio = suma / lista.length; cuenta = lista.length;
}
var mes = n * medio * mu, rm = Math.pow(1 + r, 1 / 12) - 1, m = y * 12;
var fv = rm === 0 ? mes * m : mes * (Math.pow(1 + rm, m) - 1) / rm;
return [
  ["Ahorro al mes", mes, "eur"],
  ["Ahorro al año", mes * 12, "eur"],
  ["Redondeo medio por compra" + (cuenta ? " (de tus " + cuenta + " compras)" : " (estimado)"), medio * mu, "eur"],
  ["Ahorrado en " + y + " años sin invertir", mes * m, "eur0"],
  ["Invertido al " + (r * 100).toLocaleString("es-ES") + " % durante " + y + " años", fv, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El redondeo consiste en apartar la diferencia entre lo que pagas y el siguiente múltiplo de 1, 2, 5 o 10 €. Si pagas 3,45 € y redondeas al euro, ahorras 0,55 €.</p>
<code class="formula">Ahorro al mes = compras al mes × redondeo medio × multiplicador</code>
<p>Si no pegas tus compras, estimamos que el redondeo medio es la mitad de la unidad (0,50 € redondeando al euro), porque los céntimos de las compras se reparten de forma bastante uniforme. Si pegas tus importes, calculamos el redondeo exacto de cada uno y usamos la media. Las compras justas (por ejemplo, 3,00 €) no se redondean.</p>
<h2>Ejemplo</h2>
<p>Con 40 compras al mes redondeadas al euro, ahorras unos 20 € al mes y 240 € al año. En 5 años son 1.200 €, y unos 1.290 € si los inviertes al 3 %.</p>
<p>El multiplicador, que ofrecen algunas apps, multiplica cada redondeo: con un ×2, cada compra de 3,45 € aparta 1,10 €.</p>
""",
        "faq": [
            ("¿De verdad se ahorra algo con el redondeo?", "Son cantidades pequeñas, pero se apartan sin esfuerzo. Lo más útil es que crea el hábito; para ahorrar de verdad, combínalo con una transferencia fija al mes."),
            ("¿Qué bancos o apps lo ofrecen?", "Muchos bancos y apps de inversión permiten redondear las compras con tarjeta y mandar la diferencia a una hucha, una cuenta o un fondo. Mira si cobran comisiones, porque con importes tan pequeños se comen el ahorro."),
            ("¿Cuenta el redondeo si pago 5,00 € justos?", "Normalmente no: si el importe ya es un múltiplo exacto, no se aparta nada. Algunas apps sí suman el euro entero; en ese caso el ahorro es algo mayor."),
        ],
        "relacionadas": ["gastos-hormiga", "reto-ahorro-52-semanas", "interes-compuesto", "tasa-de-ahorro"],
    },
{
        "slug": "reto-ahorro-365-dias",
        "titulo": "Reto de ahorro de 365 días",
        "titulo_seo": "Reto de ahorro de 365 días: cuánto ahorras y cuánto toca hoy",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto ahorras con el reto de 365 días, cuánto toca apartar hoy y cuánto llevas, en orden creciente o decreciente.",
        "palabras": ["reto 365 dias ahorro", "reto de ahorro 365 dias", "reto ahorro diario", "ahorrar cada dia del año", "reto ahorro centimos", "cuanto se ahorra con el reto de 365 dias"],
        "intro": "Elige cuánto apartas el primer día y cuánto sube cada día. Si pones la fecha en que empezaste, verás cuánto toca hoy y cuánto llevas ahorrado.",
        "campos": [
            {"id": "base", "etiqueta": "Cantidad del día 1", "valor": 0.1, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "inc", "etiqueta": "Lo que sube cada día", "valor": 0.1, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "orden", "etiqueta": "Orden", "tipo": "opciones", "valor": "cre",
             "opciones": [("cre", "Creciente: de menos a más"), ("dec", "Decreciente: de más a menos")]},
            {"id": "ini", "etiqueta": "Fecha en que empezaste el reto", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var a = Number(v.base) || 0, d = Number(v.inc) || 0, dec = String(v.orden) === "dec";
if (!(a > 0 || d > 0)) return "Escribe la cantidad del día 1 o lo que sube cada día.";
function dia(k) { return dec ? a + (365 - k) * d : a + (k - 1) * d; }
function acum(k) { var s = 0; for (var j = 1; j <= k; j++) s += dia(j); return s; }
var total = acum(365);
var r = [
  ["Total ahorrado en 365 días", total, "eur"],
  ["Ahorro medio al día", total / 365, "eur"],
  ["Cantidad del día 365", dia(365), "eur"],
  ["Ahorro de los primeros 30 días", acum(30), "eur"],
];
if (v.ini) {
  var p = String(v.ini).split("-"), ini = Date.UTC(+p[0], +p[1] - 1, +p[2]), h = new Date(), hoy = Date.UTC(h.getFullYear(), h.getMonth(), h.getDate());
  var k = Math.floor((hoy - ini) / 86400000) + 1;
  if (k >= 1 && k <= 365) {
    r.push(["Hoy es el día", k, "int"]);
    r.push(["Hoy toca apartar", dia(k), "eur"]);
    r.push(["Llevas ahorrado (contando hoy)", acum(k), "eur"]);
    r.push(["Te falta por ahorrar", total - acum(k), "eur"]);
  } else if (k > 365) r.push(["Estado del reto", "terminado", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo funciona el reto</h2>
<p>Cada día del año apartas un poco más que el día anterior. En la versión más conocida, el día 1 apartas 0,10 €, el día 2, 0,20 €, y así hasta 36,50 € el día 365.</p>
<code class="formula">Cantidad del día n = cantidad del día 1 + (n − 1) × subida diaria</code>
<code class="formula">Total = 365 × cantidad del día 1 + subida × 365 × 364 ÷ 2</code>
<h2>Ejemplo</h2>
<p>Empezando con 0,10 € y subiendo 0,10 € al día, ahorras 6.679,50 € en un año: una media de 18,30 € al día. Con céntimos (0,01 € y subiendo 0,01 €), serían 667,95 €.</p>
<h2>¿Creciente o decreciente?</h2>
<p>En orden decreciente empiezas por la cantidad más alta y acabas por la más baja. Mucha gente lo prefiere así para que diciembre, con los gastos de Navidad, sea el mes más ligero.</p>
""",
        "faq": [
            ("¿Cuánto se ahorra con el reto de 365 días?", "Con 0,10 € el primer día y 0,10 € más cada día, 6.679,50 €. Con céntimos, 667,95 €. Con 1 € y 1 € más cada día, 66.795 €, una cantidad al alcance de pocos."),
            ("¿Puedo hacerlo en otro orden?", "Sí: hay quien tacha cada día el importe que le viene bien de una tabla con las 365 cantidades. El total al final del año es el mismo."),
            ("¿Dónde guardo el dinero?", "Para no tener monedas por casa, puedes hacer una transferencia semanal con la suma de los 7 días a una cuenta de ahorro o una cuenta remunerada."),
        ],
        "relacionadas": ["reto-ahorro-52-semanas", "reto-100-sobres", "ahorro-objetivo", "fondo-de-emergencia"],
    },
{
        "slug": "reto-100-sobres",
        "titulo": "Reto de los 100 sobres",
        "titulo_seo": "Reto de los 100 sobres: cuánto ahorras y cuánto tardas",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto ahorras con el reto de los 100 sobres, cuánto tardarás según los sobres que abras a la semana y cuánto te falta.",
        "palabras": ["reto 100 sobres", "reto de los 100 sobres", "100 envelope challenge", "reto sobres ahorro", "cuanto se ahorra con el reto de los sobres", "reto ahorro sobres numerados"],
        "intro": "Elige cuántos sobres usas, cuánto vale cada número (1 € por número en el reto clásico) y cuántos sobres abres a la semana.",
        "campos": [
            {"id": "n", "etiqueta": "Número de sobres", "valor": 100, "min": 1, "max": 1000, "paso": 1},
            {"id": "u", "etiqueta": "Dinero por cada número del sobre", "valor": 1, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "sem", "etiqueta": "Sobres que completas a la semana", "valor": 7, "min": 0, "paso": "any"},
            {"id": "hechos", "etiqueta": "Sobres que ya has completado", "valor": 0, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var n = Math.floor(Number(v.n)), u = Number(v.u), s = Number(v.sem), h = Math.floor(Number(v.hechos)) || 0;
if (!(n >= 1 && u > 0)) return "Escribe el número de sobres y el dinero por número.";
if (h > n || h < 0) return "Los sobres completados no pueden ser más que los sobres.";
var total = u * n * (n + 1) / 2, medio = total / n, quedan = n - h;
var r = [
  ["Total ahorrado al terminar", total, "eur"],
  ["Sobre más caro", u * n, "eur"],
  ["Media por sobre", medio, "eur"],
];
if (s > 0) {
  r.push(["Semanas para terminar", n / s, "num"]);
  r.push(["Ahorro medio a la semana", medio * s, "eur"]);
  r.push(["Ahorro medio al mes", medio * s * 52 / 12, "eur"]);
}
if (h > 0) {
  r.push(["Llevas ahorrado (estimado, si los sacas al azar)", medio * h, "eur"]);
  r.push(["Te falta (estimado)", medio * quedan, "eur"]);
  if (s > 0) r.push(["Semanas que te quedan", quedan / s, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo funciona el reto</h2>
<p>Numeras 100 sobres del 1 al 100 y los mezclas. Cada día (o cuando te toque) sacas uno al azar y metes dentro tantos euros como su número. Al terminar has metido 1 + 2 + 3 + … + 100 euros.</p>
<code class="formula">Total = dinero por número × n × (n + 1) ÷ 2</code>
<code class="formula">Media por sobre = total ÷ n</code>
<h2>Ejemplo</h2>
<p>Con los 100 sobres clásicos a 1 € por número ahorras 5.050 €, una media de 50,50 € por sobre. Abriendo uno al día (7 a la semana) terminas en unas 14 semanas y apartas de media 353,50 € a la semana. Abriendo dos a la semana, tardas 50 semanas y apartas unos 101 € a la semana.</p>
<p>Si el reto es demasiado exigente, prueba con 0,50 € por número (2.525 €) o con 50 sobres.</p>
""",
        "faq": [
            ("¿Cuánto se ahorra con el reto de los 100 sobres?", "5.050 € si cada sobre lleva tantos euros como su número. Con 0,50 € por número, 2.525 €."),
            ("¿Cuánto se tarda?", "Abriendo un sobre al día, 100 días. Mucha gente abre dos o tres a la semana para repartir el esfuerzo a lo largo del año."),
            ("¿Por qué lo que llevo es una estimación?", "Porque los sobres salen al azar: puede que te hayan tocado números altos o bajos. Si sumas los números de los sobres que has completado, tendrás la cifra exacta."),
        ],
        "relacionadas": ["reto-ahorro-52-semanas", "reto-ahorro-365-dias", "ahorro-objetivo", "fondo-de-emergencia"],
    },
{
        "slug": "tiempo-ahorrar-compra",
        "titulo": "Cuánto tardo en ahorrar para comprar algo",
        "titulo_seo": "Cuánto tiempo tardo en ahorrar para una compra",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántos meses tardarás en ahorrar para un móvil, un coche, un viaje o cualquier compra, y en qué fecha lo tendrás.",
        "palabras": ["cuanto tardo en ahorrar", "tiempo para ahorrar", "cuantos meses para ahorrar", "ahorrar para comprar", "cuando podre comprarlo", "calculadora ahorro compra"],
        "intro": "Escribe lo que cuesta, lo que ya tienes y lo que puedes apartar cada mes. Si lo guardas en una cuenta remunerada o el precio va a subir, añádelo.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de lo que quieres comprar", "valor": 1200, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "ya", "etiqueta": "Lo que ya tienes ahorrado", "valor": 200, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "mes", "etiqueta": "Lo que apartas cada mes", "valor": 150, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "r", "etiqueta": "Rentabilidad anual del ahorro (opcional)", "valor": 0, "paso": "any", "unidad": "%"},
            {"id": "sube", "etiqueta": "Subida anual del precio (opcional)", "valor": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var P = Number(v.precio), s = Number(v.ya) || 0, a = Number(v.mes) || 0, r = Number(v.r) / 100 || 0, g = Number(v.sube) / 100 || 0;
if (!(P > 0)) return "Escribe el precio.";
if (s >= P) return [["Ya puedes comprarlo", "sí, ya tienes el dinero", "texto"], ["Te sobra", s - P, "eur"]];
if (!(a > 0)) return "Escribe cuánto apartas cada mes.";
var rm = Math.pow(1 + r, 1 / 12) - 1, gm = Math.pow(1 + g, 1 / 12) - 1, k = 0, saldo = s, precio = P;
while (saldo < precio && k < 1200) { k++; saldo = saldo * (1 + rm) + a; precio = precio * (1 + gm); }
if (k >= 1200) return "Con ese ahorro no llegarías nunca: el precio sube más rápido.";
var f = new Date(); f.setMonth(f.getMonth() + k);
var meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
return [
  ["Meses que tardarás", k, "int"],
  ["Lo tendrás en", meses[f.getMonth()] + " de " + f.getFullYear(), "texto"],
  ["Precio en ese momento", precio, "eur"],
  ["Lo que tendrás ahorrado", saldo, "eur"],
  ["Para tenerlo en la mitad de tiempo, aparta al mes", Math.ceil(k / 2) > 0 ? (P - s) / Math.ceil(k / 2) : 0, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Meses = (precio − ahorrado) ÷ ahorro mensual</code>
<p>Esa es la cuenta básica, redondeada hacia arriba. Si pones una rentabilidad, cada mes sumamos los intereses del saldo; si pones una subida del precio, el objetivo también crece cada mes. Vamos mes a mes hasta que lo ahorrado alcanza el precio.</p>
<h2>Ejemplo</h2>
<p>Para un móvil de 1.200 € con 200 € ahorrados y apartando 150 € al mes te faltan 1.000 €: tardarás 7 meses (6,7 redondeado hacia arriba). Para tenerlo en 4 meses tendrías que apartar 250 € al mes.</p>
<h2>Consejos</h2>
<ul>
<li>Programa una transferencia automática a una cuenta aparte el día que cobras.</li>
<li>Antes de comprar a plazos, compara: financiar suele salir más caro que esperar unos meses.</li>
</ul>
""",
        "faq": [
            ("¿Merece la pena guardar el dinero en una cuenta remunerada?", "Para plazos cortos el efecto es pequeño, pero suma: con un 2 % y unos cientos de euros, ganarás unos pocos euros. Lo importante es apartarlo para no gastarlo."),
            ("¿Y si quiero pagarlo a plazos?", "Mira la TAE de la financiación: un 0 % TIN con comisión de apertura también tiene coste. Esperar unos meses y pagarlo al contado suele ser lo más barato."),
        ],
        "relacionadas": ["ahorro-objetivo", "tasa-de-ahorro", "coste-oportunidad", "presupuesto-mensual"],
    },
{
        "slug": "presupuesto-mensual",
        "titulo": "Presupuesto mensual personal",
        "titulo_seo": "Calculadora de presupuesto mensual personal por categorías",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Haz tu presupuesto mensual: escribe tus ingresos y gastos por categorías y mira cuánto te sobra, tu tasa de ahorro y cómo vas frente a la regla 50/30/20.",
        "palabras": ["presupuesto mensual", "presupuesto personal", "hacer un presupuesto", "presupuesto familiar mensual", "control de gastos mensual", "plantilla presupuesto mensual"],
        "intro": "Escribe tus ingresos netos del mes y lo que gastas en cada categoría. Verás cuánto te queda, qué parte de tus ingresos se lleva cada gasto y cómo se compara con la regla 50/30/20.",
        "campos": [
            {"id": "ing", "etiqueta": "Ingresos netos al mes", "valor": 2200, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "viv", "etiqueta": "Vivienda (alquiler o hipoteca, comunidad)", "valor": 750, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "sum", "etiqueta": "Suministros (luz, agua, gas, internet, móvil)", "valor": 120, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "ali", "etiqueta": "Alimentación y compra de casa", "valor": 350, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "tra", "etiqueta": "Transporte (gasolina, abono, coche)", "valor": 150, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "seg", "etiqueta": "Seguros y salud", "valor": 60, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "deu", "etiqueta": "Préstamos y tarjetas (sin la hipoteca)", "valor": 0, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "oci", "etiqueta": "Ocio, restaurantes y suscripciones", "valor": 200, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "otr", "etiqueta": "Otros gastos (ropa, regalos, imprevistos)", "valor": 150, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "aho", "etiqueta": "Ahorro e inversión que apartas", "valor": 300, "min": 0, "paso": 10, "unidad": "€"},
        ],
        "calculo": r"""
var n = function (x) { return Number(x) || 0; };
var I = n(v.ing);
if (!(I > 0)) return "Escribe tus ingresos netos.";
var nec = n(v.viv) + n(v.sum) + n(v.ali) + n(v.tra) + n(v.seg) + n(v.deu), des = n(v.oci) + n(v.otr), ah = n(v.aho);
var queda = I - nec - des - ah;
var r = [
  [queda >= 0 ? "Te sobra al mes" : "Te falta al mes", Math.abs(queda), "eur"],
  ["Tasa de ahorro (ahorro + lo que sobra)", (ah + Math.max(0, queda)) / I * 100, "pct"],
  ["Gastos totales (sin el ahorro)", nec + des, "eur"],
  ["Necesidades: % de los ingresos (objetivo: 50 %)", nec / I * 100, "pct"],
  ["Caprichos: % de los ingresos (objetivo: 30 %)", des / I * 100, "pct"],
  ["Vivienda: % de los ingresos", n(v.viv) / I * 100, "pct"],
  ["Gasto al año (sin el ahorro)", (nec + des) * 12, "eur0"],
];
if (queda < 0) r.push(["Aviso", "gastas más de lo que ingresas: recorta caprichos u otros gastos", "texto"]);
else if (nec / I > 0.6) r.push(["Aviso", "las necesidades se llevan más del 60 % de tus ingresos", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Lo que sobra = ingresos − gastos − ahorro</code>
<code class="formula">Tasa de ahorro = (ahorro + lo que sobra) ÷ ingresos</code>
<p>Agrupamos los gastos como en la regla 50/30/20: <strong>necesidades</strong> (vivienda, suministros, comida, transporte, seguros y deudas), <strong>caprichos</strong> (ocio y otros gastos) y <strong>ahorro</strong>. La regla propone dedicar como máximo un 50 % a necesidades, un 30 % a caprichos y al menos un 20 % al ahorro.</p>
<h2>Ejemplo</h2>
<p>Con 2.200 € de ingresos, 1.430 € de necesidades, 350 € de caprichos y 300 € de ahorro, te sobran 120 € al mes. Tu tasa de ahorro real es del 19,1 %, las necesidades son el 65 % y los caprichos el 15,9 %: la vivienda pesa mucho, pero lo compensas gastando poco en caprichos.</p>
<h2>Consejos</h2>
<ul>
<li>Revisa tus movimientos del banco de los últimos tres meses para poner cifras reales.</li>
<li>Los gastos anuales (seguros, IBI, regalos) divídelos entre 12 y súmalos aquí.</li>
<li>Aparta el ahorro al principio de mes, no lo que sobre al final.</li>
</ul>
""",
        "faq": [
            ("¿Qué porcentaje del sueldo debe ir a la vivienda?", "Se suele recomendar que la vivienda no pase del 30-35 % de los ingresos netos. En las grandes ciudades es frecuente superarlo."),
            ("¿Qué hago si me falta dinero?", "Empieza por los caprichos y las suscripciones que no usas, revisa las tarifas de luz, móvil y seguros, y busca alternativas más baratas para el transporte."),
            ("¿Cuánto debería ahorrar?", "La regla 50/30/20 propone el 20 %. Si no llegas, empieza por un 5 o 10 % y ve subiendo; lo importante es el hábito."),
        ],
        "relacionadas": ["regla-50-30-20", "tasa-de-ahorro", "gastos-hormiga", "fondo-de-emergencia"],
    },
{
        "slug": "ratio-endeudamiento",
        "titulo": "Ratio de endeudamiento",
        "titulo_seo": "Ratio de endeudamiento: qué parte de tus ingresos se va en deudas",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula tu ratio de endeudamiento: qué porcentaje de tus ingresos netos se va en cuotas de hipoteca y préstamos, con veredicto y margen disponible.",
        "palabras": ["ratio de endeudamiento", "tasa de endeudamiento", "porcentaje de endeudamiento", "nivel de endeudamiento", "cuanto puedo endeudarme", "endeudamiento maximo recomendado"],
        "intro": "Escribe tus ingresos netos al mes y las cuotas mensuales de todas tus deudas. Verás qué parte de tus ingresos se llevan y cuánto margen te queda.",
        "campos": [
            {"id": "ing", "etiqueta": "Ingresos netos al mes (de todos los titulares)", "valor": 2500, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "hip", "etiqueta": "Cuota de la hipoteca", "valor": 700, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "coche", "etiqueta": "Cuota del préstamo del coche", "valor": 200, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "pers", "etiqueta": "Otros préstamos personales", "valor": 0, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "tarj", "etiqueta": "Tarjetas de crédito y compras a plazos", "valor": 50, "min": 0, "paso": 10, "unidad": "€"},
        ],
        "calculo": r"""
var n = function (x) { return Number(x) || 0; };
var I = n(v.ing), D = n(v.hip) + n(v.coche) + n(v.pers) + n(v.tarj);
if (!(I > 0)) return "Escribe tus ingresos netos.";
var p = D / I * 100;
var ver = p <= 30 ? "saludable" : p <= 35 ? "en el límite recomendado" : p <= 40 ? "elevado" : "muy elevado: riesgo de no poder pagar";
return [
  ["Ratio de endeudamiento", p, "pct"],
  ["Veredicto", ver, "texto"],
  ["Total de cuotas al mes", D, "eur"],
  ["Te queda tras pagar las deudas", I - D, "eur"],
  ["Margen hasta el 35 % de tus ingresos", Math.max(0, I * 0.35 - D), "eur"],
  ["Cuánto tendrías que reducir las cuotas para bajar al 30 %", Math.max(0, D - I * 0.3), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Ratio de endeudamiento = cuotas mensuales de todas las deudas ÷ ingresos netos mensuales × 100</code>
<p>Cuenta todas las cuotas que pagas cada mes: hipoteca, préstamo del coche, préstamos personales, tarjetas de crédito y compras aplazadas. El alquiler no es una deuda, pero si lo pagas también reduce tu margen.</p>
<h2>Cómo interpretarlo</h2>
<ul>
<li><strong>Hasta el 30 %:</strong> saludable.</li>
<li><strong>Del 30 al 35 %:</strong> en el límite que suelen aceptar los bancos para conceder una hipoteca.</li>
<li><strong>Del 35 al 40 %:</strong> elevado; cualquier imprevisto o subida de tipos aprieta.</li>
<li><strong>Más del 40 %:</strong> muy elevado; conviene reducir deudas antes de pedir más.</li>
</ul>
<p>Estos umbrales son los criterios habituales de las entidades financieras; cada banco aplica los suyos.</p>
<h2>Ejemplo</h2>
<p>Con 2.500 € netos y cuotas de 700 € (hipoteca), 200 € (coche) y 50 € (tarjeta), pagas 950 € al mes: un ratio del 38 %, elevado. Para bajar al 30 % tendrías que reducir las cuotas en 200 €.</p>
""",
        "faq": [
            ("¿Cuál es el endeudamiento máximo recomendado?", "Se suele recomendar que las cuotas de todas las deudas no pasen del 30-35 % de los ingresos netos. Los bancos lo miran antes de conceder una hipoteca."),
            ("¿Cómo puedo bajar mi ratio?", "Pagando antes las deudas más caras (tarjetas y préstamos personales), alargando plazos con cuidado porque se pagan más intereses, o agrupando deudas en una con una cuota menor."),
            ("¿Se cuentan los ingresos de la pareja?", "Si la deuda es común o vais a pedir la hipoteca juntos, sí: suma los ingresos y las deudas de los dos."),
        ],
        "relacionadas": ["cuanta-hipoteca-puedo-pagar", "plan-pagar-deudas", "deuda-tarjeta", "presupuesto-mensual"],
    },
{
        "slug": "seguro-vida-capital",
        "titulo": "Capital del seguro de vida que necesito",
        "titulo_seo": "¿Cuánto capital de seguro de vida necesito? Calculadora",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula qué capital de seguro de vida necesitas para cubrir la hipoteca, las deudas y los ingresos de tu familia durante unos años.",
        "palabras": ["capital seguro de vida", "cuanto seguro de vida necesito", "calcular seguro de vida", "capital asegurado vida", "seguro de vida hipoteca cuanto", "cobertura seguro de vida"],
        "intro": "Escribe tus deudas, los ingresos que tu familia necesitaría reponer y durante cuántos años, otros gastos futuros y lo que ya tenéis ahorrado o asegurado.",
        "campos": [
            {"id": "hip", "etiqueta": "Hipoteca pendiente", "valor": 150000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "deu", "etiqueta": "Otras deudas pendientes", "valor": 10000, "min": 0, "paso": 500, "unidad": "€"},
            {"id": "ing", "etiqueta": "Tus ingresos netos al año", "valor": 30000, "min": 0, "paso": 500, "unidad": "€"},
            {"id": "pct", "etiqueta": "Parte de tus ingresos que habría que reponer", "valor": 70, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Durante cuántos años", "valor": 15, "min": 0, "max": 50, "paso": 1, "unidad": "años"},
            {"id": "est", "etiqueta": "Estudios de los hijos y otros gastos futuros", "valor": 40000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "fin", "etiqueta": "Gastos finales (sepelio, trámites)", "valor": 5000, "min": 0, "paso": 500, "unidad": "€"},
            {"id": "aho", "etiqueta": "Ahorros e inversiones disponibles", "valor": 20000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "ya", "etiqueta": "Seguros de vida que ya tienes", "valor": 0, "min": 0, "paso": 1000, "unidad": "€"},
        ],
        "calculo": r"""
var n = function (x) { return Number(x) || 0; };
var deudas = n(v.hip) + n(v.deu), rep = n(v.ing) * n(v.pct) / 100 * Math.floor(n(v.anios)), otros = n(v.est) + n(v.fin);
var nec = deudas + rep + otros, tiene = n(v.aho) + n(v.ya), cap = Math.max(0, nec - tiene);
if (!(nec > 0)) return "Escribe al menos una deuda, unos ingresos o un gasto que cubrir.";
return [
  ["Capital de seguro de vida recomendado", cap, "eur0"],
  ["Necesidades totales", nec, "eur0"],
  ["Para deudas", deudas, "eur0"],
  ["Para reponer ingresos", rep, "eur0"],
  ["Para estudios y gastos finales", otros, "eur0"],
  ["Ya cubierto con ahorros y seguros", Math.min(tiene, nec), "eur0"],
  ["Regla rápida: 10 veces tus ingresos anuales", n(v.ing) * 10, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Usamos el método de las necesidades: sumamos lo que tu familia tendría que pagar si faltaras y restamos lo que ya tenéis.</p>
<code class="formula">Capital = deudas + ingresos × % a reponer × años + estudios y otros gastos + gastos finales − ahorros − seguros que ya tienes</code>
<h2>Ejemplo</h2>
<p>Con 150.000 € de hipoteca, 10.000 € de otras deudas, 30.000 € de ingresos de los que habría que reponer el 70 % durante 15 años (315.000 €), 40.000 € para estudios y 5.000 € de gastos finales, las necesidades suman 520.000 €. Restando 20.000 € de ahorros, el capital recomendado es de 500.000 €.</p>
<h2>Qué tener en cuenta</h2>
<ul>
<li>Las pensiones de viudedad y orfandad de la Seguridad Social pueden cubrir parte de los ingresos: si las conoces, baja el porcentaje a reponer.</li>
<li>Si la hipoteca ya tiene un seguro de vida vinculado, súmalo en "Seguros de vida que ya tienes".</li>
<li>Revisa el capital cada pocos años: con la hipoteca más amortizada y los hijos mayores, necesitarás menos.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto seguro de vida necesito?", "Una regla rápida es entre 5 y 10 veces tus ingresos anuales, pero es mejor calcularlo según tus deudas y lo que tu familia necesitaría, como hace esta calculadora."),
            ("¿Qué porcentaje de ingresos hay que reponer?", "Suele bastar con el 60-80 %, porque algunos gastos desaparecen. Si tu pareja tiene ingresos altos, puede ser menos."),
            ("¿Necesito seguro de vida si no tengo hijos ni deudas?", "Probablemente no, o uno pequeño para los gastos finales. El seguro de vida protege a quien depende de tus ingresos."),
        ],
        "relacionadas": ["fondo-de-emergencia", "patrimonio-neto", "ahorro-estudios-hijos", "hipoteca"],
    },
{
        "slug": "cambio-divisa-comision",
        "titulo": "Cuánto pierdes al cambiar divisas",
        "titulo_seo": "Comisión al cambiar divisas: cuánto pierdes con el banco o la casa de cambio",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto te cuesta de verdad cambiar euros a otra moneda: el margen escondido en el tipo de cambio más las comisiones del banco o la casa de cambio.",
        "palabras": ["comision cambio divisa", "cuanto pierdo al cambiar dinero", "cambio de moneda comision", "tipo de cambio banco margen", "casa de cambio comision", "cambiar euros a dolares comision"],
        "intro": "Escribe los euros que cambias, el tipo de cambio real (el que sale en Google o en el BCE), el tipo que te ofrecen y las comisiones.",
        "campos": [
            {"id": "eur", "etiqueta": "Euros que cambias", "valor": 500, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "real", "etiqueta": "Tipo de cambio real (unidades de la otra moneda por 1 €)", "valor": 1.08, "min": 0, "paso": "any"},
            {"id": "ofr", "etiqueta": "Tipo de cambio que te ofrecen (por 1 €)", "valor": 1.03, "min": 0, "paso": "any"},
            {"id": "fija", "etiqueta": "Comisión fija", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "pct", "etiqueta": "Comisión en porcentaje", "valor": 0, "min": 0, "max": 50, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var E = Number(v.eur), R = Number(v.real), O = Number(v.ofr), F = Number(v.fija) || 0, p = Number(v.pct) / 100 || 0;
if (!(E > 0 && R > 0 && O > 0)) return "Escribe los euros y los dos tipos de cambio.";
var neto = E - F - E * p;
if (neto <= 0) return "Las comisiones superan el dinero que cambias.";
var recibes = neto * O, ideal = E * R, perdida = (ideal - recibes) / R;
return [
  ["Recibes (en la otra moneda)", recibes, "num"],
  ["Recibirías al tipo real", ideal, "num"],
  ["Lo que pierdes en euros", perdida, "eur"],
  ["Coste total del cambio", perdida / E * 100, "pct"],
  ["Margen escondido en el tipo de cambio", (R - O) / R * 100, "pct"],
  ["Comisiones cobradas", F + E * p, "eur"],
  ["Tipo de cambio efectivo (por 1 €)", recibes / E, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al cambiar dinero pagas de dos formas: con comisiones visibles y con un <strong>margen</strong> escondido en el tipo de cambio, que es peor que el real.</p>
<code class="formula">Recibes = (euros − comisión fija − euros × comisión %) × tipo ofrecido</code>
<code class="formula">Pérdida en euros = (euros × tipo real − lo que recibes) ÷ tipo real</code>
<p>El tipo real es el del mercado, el que publica el Banco Central Europeo cada día o el que ves en un buscador. El tipo efectivo resume todo: es lo que de verdad recibes por cada euro.</p>
<h2>Ejemplo</h2>
<p>Cambiando 500 € a dólares con un tipo real de 1,08 y un tipo ofrecido de 1,03, recibes 515 $ en lugar de 540 $. Aunque te digan "sin comisiones", pierdes unos 23 €: un 4,6 % del dinero.</p>
<h2>Cómo pagar menos</h2>
<ul>
<li>Las casas de cambio de aeropuertos y hoteles suelen tener los peores tipos.</li>
<li>Algunas tarjetas y cuentas aplican el tipo real o uno muy cercano sin comisión.</li>
<li>Si un cajero o datáfono en el extranjero te ofrece cobrar en euros, elige pagar en la moneda local: la conversión del comercio suele ser peor.</li>
</ul>
""",
        "faq": [
            ("¿Dónde veo el tipo de cambio real?", "En la web del Banco Central Europeo (tipos de referencia del euro) o en cualquier buscador o app financiera. Cambia a lo largo del día."),
            ("¿Qué margen es normal?", "Las mejores tarjetas y cuentas aplican menos del 1 %. Los bancos tradicionales suelen estar entre el 2 y el 4 %, y las casas de cambio de aeropuerto pueden pasar del 10 %."),
            ("¿Sirve para cambiar a euros?", "Sí, invirtiendo los papeles: pon como 'euros' la cantidad en la otra moneda y como tipos de cambio los euros que dan por cada unidad de esa moneda."),
        ],
        "relacionadas": ["rentabilidad-inversion", "presupuesto-viaje", "porcentaje", "comparar-depositos"],
    },
{
        "slug": "impuesto-ganancias-ahorro",
        "titulo": "Impuestos de las ganancias del ahorro (IRPF)",
        "titulo_seo": "Calculadora IRPF del ahorro 2025: impuestos de intereses, dividendos y ganancias",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto IRPF pagas por intereses, dividendos y ganancias de acciones o fondos con los tramos del ahorro (19 % al 30 %) y cuánto te queda por pagar.",
        "palabras": ["irpf ahorro", "impuestos ganancias patrimoniales", "tramos base del ahorro", "cuanto pago a hacienda por ganancias", "impuestos dividendos", "impuestos intereses deposito", "tributacion venta acciones"],
        "intro": "Escribe lo que has ganado en el año con intereses, dividendos y ventas de acciones o fondos (ya restadas las pérdidas) y la parte que ya tuvo retención. Verás el impuesto por tramos y lo que te queda por pagar en la renta.",
        "campos": [
            {"id": "base", "etiqueta": "Ganancias del ahorro en el año (base del ahorro)", "valor": 20000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "ret", "etiqueta": "Parte de esas ganancias que ya tuvo retención del 19 %", "valor": 5000, "min": 0, "paso": 100, "unidad": "€"},
        ],
        "calculo": r"""
var B = Number(v.base), R = Math.min(Number(v.ret) || 0, B);
if (!(B > 0)) return "Escribe las ganancias del ahorro del año.";
var tr = [[6000, 0.19], [50000, 0.21], [200000, 0.23], [300000, 0.27], [Infinity, 0.30]];
var cuota = 0, ant = 0, marg = 0;
for (var k = 0; k < tr.length; k++) {
  if (B > ant) { cuota += (Math.min(B, tr[k][0]) - ant) * tr[k][1]; marg = tr[k][1]; }
  ant = tr[k][0];
}
var retenido = R * 0.19;
return [
  ["Impuesto total (IRPF del ahorro)", cuota, "eur"],
  ["Tipo medio", cuota / B * 100, "pct"],
  ["Tipo del último tramo", marg * 100, "pct"],
  ["Ya retenido por el banco o la gestora", retenido, "eur"],
  ["Te queda por pagar en la renta", cuota - retenido, "eur"],
  ["Ganancia neta tras impuestos", B - cuota, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los intereses, los dividendos y las ganancias por vender acciones, fondos o criptomonedas forman la <strong>base del ahorro</strong> del IRPF. Se le aplica una escala por tramos: cada tramo paga su tipo solo por la parte que cae dentro de él.</p>
<table>
<tr><th>Base del ahorro</th><th>Tipo (estatal + autonómico)</th></tr>
<tr><td>Hasta 6.000 €</td><td>19 %</td></tr>
<tr><td>De 6.000 a 50.000 €</td><td>21 %</td></tr>
<tr><td>De 50.000 a 200.000 €</td><td>23 %</td></tr>
<tr><td>De 200.000 a 300.000 €</td><td>27 %</td></tr>
<tr><td>Más de 300.000 €</td><td>30 %</td></tr>
</table>
<p>Fuente: Agencia Tributaria, Manual práctico de Renta 2025, gravamen de la base liquidable del ahorro (la mitad estatal: 9,5 %, 10,5 %, 11,5 %, 13,5 % y 15 %; la otra mitad es la autonómica, igual en todas las comunidades). El tramo del 30 % lo añadió la Ley 7/2024 desde el 1 de enero de 2025.</p>
<p>Los bancos y gestoras suelen retener el 19 % de los intereses, los dividendos y las ganancias de los fondos. Esa retención se descuenta en la declaración: si tu impuesto es mayor, pagas la diferencia.</p>
<h2>Ejemplo</h2>
<p>Con 20.000 € de ganancias: 6.000 € al 19 % (1.140 €) y 14.000 € al 21 % (2.940 €). Impuesto: 4.080 €, un tipo medio del 20,4 %. Si 5.000 € ya tuvieron retención (950 €), te quedan 3.130 € por pagar.</p>
<h2>Qué no tiene en cuenta</h2>
<ul>
<li>La compensación de pérdidas de años anteriores: réstalas tú antes de escribir la base.</li>
<li>La parte del mínimo personal y familiar que se aplica a la base del ahorro cuando la base general es menor que el mínimo.</li>
<li>Los regímenes forales del País Vasco y Navarra, que tienen sus propios tipos.</li>
</ul>
""",
        "faq": [
            ("¿Las pérdidas se pueden restar?", "Sí. Las pérdidas por vender acciones o fondos se compensan con las ganancias del mismo año y, si sobran, con hasta el 25 % de los intereses y dividendos. Lo que siga sobrando se puede compensar en los cuatro años siguientes."),
            ("¿Por qué el banco me retiene el 19 % si pago más?", "La retención es un pago a cuenta con un tipo fijo. En la declaración se calcula el impuesto real por tramos y se paga la diferencia."),
            ("¿Tributa igual en todas las comunidades?", "Sí en régimen común: la escala del ahorro es la misma en todas. País Vasco y Navarra tienen la suya."),
        ],
        "relacionadas": ["ganancia-perdida-acciones", "intereses-cuenta-remunerada", "dividendos", "ganancia-criptomonedas"],
    },
{
        "slug": "deduccion-donaciones",
        "titulo": "Deducción por donativos a ONG en la renta",
        "titulo_seo": "Deducción por donativos a ONG en la renta 2025: cuánto te devuelve Hacienda",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto te devuelve Hacienda por tus donativos a ONG y fundaciones: el 80 % de los primeros 250 € y el 40 % o 45 % del resto.",
        "palabras": ["deduccion donativos", "desgravar donaciones ong", "cuanto desgrava donar", "donativos renta 80%", "deduccion donaciones fundaciones", "donar a ong hacienda"],
        "intro": "Escribe lo que has donado en el año a ONG, fundaciones u otras entidades acogidas a la Ley 49/2002, separando las donaciones que repites a la misma entidad desde hace al menos tres años.",
        "campos": [
            {"id": "nr", "etiqueta": "Donativos a entidades nuevas o no recurrentes", "valor": 150, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "r", "etiqueta": "Donativos recurrentes (misma entidad 3 años seguidos, sin bajar el importe)", "valor": 300, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "bl", "etiqueta": "Tu base liquidable en la renta (0 si no la sabes)", "valor": 0, "min": 0, "paso": 100, "unidad": "€"},
        ],
        "calculo": r"""
var NR = Number(v.nr) || 0, RC = Number(v.r) || 0, BL = Number(v.bl) || 0;
var tot = NR + RC;
if (!(tot > 0)) return "Escribe al menos un donativo.";
var f = 1;
if (BL > 0 && tot > BL * 0.10) f = BL * 0.10 / tot;
var nr = NR * f, rc = RC * f;
var tramo1 = Math.min(250, nr + rc);
var nr1 = Math.min(nr, tramo1), rc1 = tramo1 - nr1;
var ded = tramo1 * 0.80 + (nr - nr1) * 0.40 + (rc - rc1) * 0.45;
var res = [
  ["Te devuelve Hacienda (deducción estatal)", ded, "eur"],
  ["Coste real de tus donativos", tot - ded, "eur"],
  ["Porcentaje deducido", ded / tot * 100, "pct"],
  ["Deducción por los primeros 250 €", tramo1 * 0.80, "eur"],
  ["Deducción por el resto", ded - tramo1 * 0.80, "eur"],
];
if (f < 1) res.push(["Aviso", "Tus donativos superan el 10 % de la base liquidable: solo deduce hasta " + Math.round(BL * 0.10).toLocaleString("es-ES") + " €.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los donativos a entidades acogidas a la Ley 49/2002 (la mayoría de ONG y fundaciones) dan derecho a una deducción en la cuota del IRPF:</p>
<ul>
<li><strong>80 %</strong> de los primeros 250 € donados en el año, sumando todas las entidades.</li>
<li><strong>40 %</strong> de lo que pase de 250 €.</li>
<li><strong>45 %</strong> de lo que pase de 250 € si donas a la misma entidad al menos tres años seguidos (por ejemplo, en 2023, 2024 y 2025) y el importe de cada año es igual o mayor que el del año anterior.</li>
</ul>
<p>La base de la deducción no puede pasar del <strong>10 % de la base liquidable</strong>. Para las actividades prioritarias de mecenazgo los porcentajes suben 5 puntos y el límite llega al 15 %.</p>
<p>Fuente: Agencia Tributaria, Manual práctico de Renta 2025, deducciones por donativos (artículo 19 de la Ley 49/2002 y artículo 68.3 de la Ley del IRPF).</p>
<h2>Ejemplo</h2>
<p>Donas 150 € a una ONG por primera vez y 300 € a una fundación a la que donas desde hace tres años. Los primeros 250 € deducen el 80 % (200 €) y los 200 € restantes, recurrentes, el 45 % (90 €). Hacienda te devuelve 290 €: los 450 € te cuestan 160 €.</p>
<h2>Qué tener en cuenta</h2>
<ul>
<li>La entidad tiene que comunicar tu donativo a Hacienda con tu DNI; normalmente aparece ya en los datos fiscales.</li>
<li>Muchas comunidades autónomas tienen deducciones propias por donativos que se suman a esta.</li>
<li>La deducción reduce lo que pagas de IRPF: si tu cuota es cero, no la puedes aprovechar.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto desgrava donar 250 € a una ONG?", "El 80 %: Hacienda te devuelve 200 € y el donativo te cuesta 50 €, siempre que pagues al menos esa cantidad de IRPF."),
            ("¿Qué es un donativo recurrente?", "El que haces a la misma entidad al menos tres años seguidos, con un importe igual o mayor cada año. La parte que pasa de 250 € deduce el 45 % en vez del 40 %."),
            ("¿Desgravan las cuotas de socio?", "Sí, las cuotas de socio de entidades acogidas a la Ley 49/2002 cuentan como donativos."),
        ],
        "relacionadas": ["impuesto-ganancias-ahorro", "plan-pensiones-ahorro-fiscal", "presupuesto-mensual", "porcentaje"],
    },
{
        "slug": "rentabilidad-crowdfunding",
        "titulo": "Rentabilidad de crowdfunding y préstamos P2P",
        "titulo_seo": "Rentabilidad real del crowdfunding y préstamos P2P contando impagos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad real de invertir en crowdlending, crowdfunding inmobiliario o préstamos P2P descontando impagos, recobros y comisiones.",
        "palabras": ["rentabilidad crowdfunding", "rentabilidad crowdlending", "prestamos p2p rentabilidad", "crowdfunding inmobiliario rentabilidad real", "impagos crowdlending", "calculadora p2p"],
        "intro": "Escribe cuánto inviertes, el interés que prometen los préstamos, el porcentaje que suele impagarse cada año, cuánto se recupera de los impagos y la comisión de la plataforma.",
        "campos": [
            {"id": "cap", "etiqueta": "Dinero invertido", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "int", "etiqueta": "Interés anual prometido", "valor": 9, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "imp", "etiqueta": "Impagos al año (sobre el capital)", "valor": 3, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "rec", "etiqueta": "Parte que se recupera de los impagos", "valor": 40, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "com", "etiqueta": "Comisión anual de la plataforma", "valor": 1, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Años reinvirtiendo", "valor": 5, "min": 1, "max": 50, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var C = Number(v.cap), i = Number(v.int) / 100, p = Number(v.imp) / 100, rc = Number(v.rec) / 100, cm = Number(v.com) / 100 || 0, n = Math.round(Number(v.anios));
if (!(C > 0) || !(n >= 1)) return "Escribe el dinero invertido y los años.";
var perd = p * (1 - rc), r = i - perd - cm;
if (r <= -1) return "Con esos impagos perderías todo el capital.";
var fin = C * Math.pow(1 + r, n), finProm = C * Math.pow(1 + i, n);
return [
  ["Rentabilidad neta anual", r * 100, "pct"],
  ["Capital al final", fin, "eur0"],
  ["Ganancia neta", fin - C, "eur0"],
  ["Pérdida anual por impagos", perd * 100, "pct"],
  ["Capital si no hubiera impagos ni comisiones", finProm, "eur0"],
  ["Lo que se comen impagos y comisiones", finProm - fin, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El interés que anuncian las plataformas es bruto: parte de los préstamos no se devuelve. La rentabilidad real resta la pérdida por impagos (lo impagado menos lo que se recobra) y la comisión.</p>
<code class="formula">Rentabilidad neta = interés − impagos × (1 − recuperación) − comisión</code>
<code class="formula">Capital final = capital × (1 + rentabilidad neta)<sup>años</sup></code>
<p>Suponemos que reinviertes los intereses y lo devuelto cada año.</p>
<h2>Ejemplo</h2>
<p>Con 10.000 € al 9 %, un 3 % de impagos de los que se recupera el 40 % y un 1 % de comisión: la pérdida por impagos es del 1,8 % y la rentabilidad neta, del 6,2 %. En 5 años tendrías unos 13.509 €, frente a 15.386 € si todo se pagara.</p>
<h2>Riesgos</h2>
<ul>
<li>Los impagos se concentran en las crisis: usa una tasa prudente, no la de los años buenos.</li>
<li>El dinero no está cubierto por el Fondo de Garantía de Depósitos y puede quedar bloqueado hasta que venzan los préstamos.</li>
<li>Diversifica entre muchos préstamos pequeños para que un impago no pese demasiado.</li>
<li>Los intereses tributan en la base del ahorro del IRPF (del 19 % en adelante).</li>
</ul>
""",
        "faq": [
            ("¿Qué tasa de impago debo poner?", "Mira las estadísticas de la propia plataforma por año y tipo de préstamo, y usa una cifra conservadora. En préstamos a consumo o pymes es normal ver varios puntos de impago al año."),
            ("¿Qué es la tasa de recuperación?", "La parte del dinero impagado que la plataforma consigue recobrar, por ejemplo vendiendo el inmueble en garantía o con reclamaciones judiciales."),
            ("¿Es seguro el crowdlending?", "No es un depósito: puedes perder parte del capital. En España las plataformas deben estar autorizadas por la CNMV; compruébalo antes de invertir."),
        ],
        "relacionadas": ["interes-compuesto", "rentabilidad-real-inflacion", "valor-esperado-escenarios", "impuesto-ganancias-ahorro"],
    },
{
        "slug": "aportacion-creciente",
        "titulo": "Interés compuesto con aportaciones crecientes",
        "titulo_seo": "Interés compuesto con aportaciones que suben cada año",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto tendrás si inviertes cada mes y subes la aportación un porcentaje cada año, por ejemplo con tu subida de sueldo o con la inflación.",
        "palabras": ["interes compuesto aportaciones crecientes", "aportacion creciente", "aumentar aportacion cada año", "interes compuesto con inflacion aportaciones", "ahorro creciente calculadora"],
        "intro": "Escribe el capital inicial, lo que aportas al mes ahora, cuánto subirás la aportación cada año, la rentabilidad esperada y el plazo.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital inicial", "valor": 5000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "ap", "etiqueta": "Aportación mensual el primer año", "valor": 200, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "sub", "etiqueta": "Subida de la aportación cada año", "valor": 3, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "rent", "etiqueta": "Rentabilidad anual esperada", "valor": 6, "min": -50, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Plazo", "valor": 20, "min": 1, "max": 70, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var C = Number(v.cap) || 0, A = Number(v.ap) || 0, g = Number(v.sub) / 100 || 0, r = Number(v.rent) / 100 || 0, n = Math.round(Number(v.anios));
if (!(n >= 1)) return "El plazo tiene que ser de al menos un año.";
var i = r / 12, s = C, s0 = C, ap = A, apor = C;
for (var y = 0; y < n; y++) {
  for (var m = 0; m < 12; m++) { s = s * (1 + i) + ap; s0 = s0 * (1 + i) + A; apor += ap; }
  if (y < n - 1) ap = ap * (1 + g);
}
return [
  ["Capital final", s, "eur0"],
  ["Total aportado", apor, "eur0"],
  ["Intereses ganados", s - apor, "eur0"],
  ["Aportación mensual el último año", ap, "eur"],
  ["Capital final sin subir la aportación", s0, "eur0"],
  ["Lo que ganas subiendo la aportación", s - s0, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Simulamos mes a mes: cada mes el capital crece con la rentabilidad mensual (la anual entre 12) y se suma la aportación. Al empezar cada año, la aportación sube el porcentaje indicado.</p>
<code class="formula">Capital<sub>mes</sub> = capital<sub>mes anterior</sub> × (1 + rentabilidad ÷ 12) + aportación del año</code>
<code class="formula">Aportación del año k = aportación inicial × (1 + subida)<sup>k−1</sup></code>
<h2>Ejemplo</h2>
<p>Con 5.000 € iniciales, 200 € al mes que suben un 3 % cada año y una rentabilidad del 6 % durante 20 años, el último año aportarías unos 351 € al mes. Comparado con aportar siempre 200 €, terminas con bastante más dinero, y casi sin notarlo si la subida va con tu sueldo.</p>
<h2>Por qué subir la aportación</h2>
<p>Si aportas siempre lo mismo, la inflación hace que cada año ahorres menos en términos reales. Subir la aportación con la inflación o con tu sueldo mantiene el esfuerzo y acelera mucho el resultado.</p>
""",
        "faq": [
            ("¿Cuánto debería subir la aportación?", "Como mínimo la inflación (en torno al 2-3 %) para no perder poder adquisitivo. Si te suben el sueldo más, puedes destinar parte de la subida."),
            ("¿La rentabilidad es nominal o real?", "Es la que escribas. Si pones una rentabilidad real (descontada la inflación), el resultado estará en euros de hoy."),
            ("¿Cuándo se sube la aportación?", "Aquí, al principio de cada año a partir del segundo. Los primeros doce meses aportas la cantidad inicial."),
        ],
        "relacionadas": ["interes-compuesto", "aportaciones-periodicas-dca", "ahorro-mensual-jubilacion", "coste-empezar-tarde-invertir"],
    },
{
        "slug": "jubilacion-anticipada-puente",
        "titulo": "Dinero para jubilarte antes de cobrar la pensión",
        "titulo_seo": "¿Cuánto dinero necesito para jubilarme antes? Calculadora del puente hasta la pensión",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto dinero necesitas tener ahorrado para dejar de trabajar antes y vivir de tus ahorros hasta que empieces a cobrar la pensión.",
        "palabras": ["jubilacion anticipada ahorros", "cuanto dinero necesito para jubilarme antes", "dejar de trabajar antes de la jubilacion", "puente hasta la pension", "retirarse a los 55", "capital jubilacion anticipada"],
        "intro": "Escribe a qué edad quieres dejar de trabajar, a qué edad cobrarás la pensión, lo que gastarás al mes y la rentabilidad que dará el dinero mientras lo vas gastando.",
        "campos": [
            {"id": "e1", "etiqueta": "Edad a la que dejas de trabajar", "valor": 60, "min": 18, "max": 80, "paso": "any", "unidad": "años"},
            {"id": "e2", "etiqueta": "Edad a la que empiezas a cobrar la pensión", "valor": 67, "min": 18, "max": 80, "paso": "any", "unidad": "años"},
            {"id": "g", "etiqueta": "Gasto mensual durante esos años", "valor": 2000, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "ing", "etiqueta": "Otros ingresos mensuales en ese periodo", "valor": 0, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "r", "etiqueta": "Rentabilidad anual del dinero (descontada la inflación)", "valor": 2, "min": -20, "max": 30, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var e1 = Number(v.e1), e2 = Number(v.e2), G = (Number(v.g) || 0) - (Number(v.ing) || 0), r = Number(v.r) / 100 || 0;
if (!(e2 > e1)) return "La edad de la pensión tiene que ser mayor que la edad a la que dejas de trabajar.";
if (!(G > 0)) return "Con esos ingresos no necesitas ahorros para el puente.";
var m = Math.round((e2 - e1) * 12), i = Math.pow(1 + r, 1 / 12) - 1;
var cap = i === 0 ? G * m : G * (1 - Math.pow(1 + i, -m)) / i;
return [
  ["Capital que necesitas al dejar de trabajar", cap, "eur0"],
  ["Años sin pensión", m / 12, "anios"],
  ["Gasto total a cubrir", G * m, "eur0"],
  ["Lo que aporta la rentabilidad", G * m - cap, "eur0"],
  ["Retirada mensual de tus ahorros", G, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El capital necesario es el valor actual de todos los meses de gasto que tendrás que pagar con tus ahorros hasta cobrar la pensión. Mientras lo gastas, la parte que queda sigue invertida y rinde.</p>
<code class="formula">Capital = retirada mensual × (1 − (1 + i)<sup>−meses</sup>) ÷ i</code>
<p>donde <em>i</em> es la rentabilidad mensual equivalente a la anual y la retirada mensual es el gasto menos los otros ingresos. Al llegar a la edad de la pensión el capital queda a cero.</p>
<h2>Ejemplo</h2>
<p>Dejar de trabajar a los 60 y cobrar la pensión a los 67, con un gasto de 2.000 € al mes y una rentabilidad real del 2 %, exige unos 156.700 €, frente a los 168.000 € que gastarás en total.</p>
<h2>Qué tener en cuenta</h2>
<ul>
<li>Dejar de cotizar antes puede bajar tu pensión. Puedes seguir cotizando con un convenio especial con la Seguridad Social: suma su cuota al gasto mensual.</li>
<li>La edad ordinaria de jubilación depende de los años cotizados; puedes consultarla en la calculadora de días para la jubilación.</li>
<li>Usa una rentabilidad real (descontada la inflación) para que el gasto mensual se mantenga en euros de hoy.</li>
</ul>
""",
        "faq": [
            ("¿Qué rentabilidad debo poner?", "Para un periodo corto conviene ser prudente: un 0-3 % real, porque no puedes esperar a que se recupere una caída de la bolsa si necesitas el dinero ya."),
            ("¿Qué pasa con la pensión si dejo de trabajar antes?", "La pensión se calcula con las bases de cotización de los últimos años y con los años cotizados. Si dejas de cotizar, puede bajar. El convenio especial permite seguir cotizando por tu cuenta."),
            ("¿Y después de empezar a cobrar la pensión?", "Esta calculadora solo cubre el puente. Si la pensión no llega para tus gastos, calcula aparte cuánto necesitas con la calculadora de independencia financiera."),
        ],
        "relacionadas": ["dias-para-jubilacion", "independencia-financiera", "cuanto-me-dura-mi-ahorro", "coast-fire"],
    },
{
        "slug": "cuanto-ahorrar-por-edad",
        "titulo": "Cuánto debería tener ahorrado según mi edad",
        "titulo_seo": "¿Cuánto debería tener ahorrado a mi edad? Calculadora por edad y sueldo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Compara lo que tienes ahorrado con la referencia habitual según tu edad y tu sueldo: 1 vez el sueldo a los 30, 3 a los 40, 6 a los 50 y 10 a los 67.",
        "palabras": ["cuanto deberia tener ahorrado", "ahorro por edad", "cuanto dinero deberia tener a los 30", "ahorro ideal segun edad", "ahorros a los 40", "cuanto ahorrar segun sueldo"],
        "intro": "Escribe tu edad, tu sueldo bruto anual y lo que tienes ahorrado o invertido para la jubilación. Verás la referencia para tu edad y si vas por delante o por detrás.",
        "campos": [
            {"id": "edad", "etiqueta": "Tu edad", "valor": 40, "min": 18, "max": 90, "paso": 1, "unidad": "años"},
            {"id": "sueldo", "etiqueta": "Sueldo bruto anual", "valor": 30000, "min": 0, "paso": 500, "unidad": "€"},
            {"id": "aho", "etiqueta": "Lo que tienes ahorrado e invertido", "valor": 45000, "min": 0, "paso": 500, "unidad": "€"},
        ],
        "calculo": r"""
var e = Number(v.edad), S = Number(v.sueldo), A = Number(v.aho) || 0;
if (!(e >= 18) || !(S > 0)) return "Escribe tu edad (18 o más) y tu sueldo.";
var p = [[22, 0], [30, 1], [35, 2], [40, 3], [45, 4], [50, 6], [55, 7], [60, 8], [67, 10]];
var x = 10;
if (e < 67) for (var k = 1; k < p.length; k++) if (e <= p[k][0]) { x = p[k - 1][1] + (p[k][1] - p[k - 1][1]) * (e - p[k - 1][0]) / (p[k][0] - p[k - 1][0]); break; }
var obj = S * x, ver;
if (obj === 0) ver = "Todavía es pronto: empieza con un fondo de emergencia.";
else if (A >= obj) ver = "Vas por delante de la referencia.";
else if (A >= obj * 0.75) ver = "Cerca de la referencia.";
else ver = "Por detrás de la referencia: conviene ahorrar más.";
return [
  ["Referencia para tu edad", obj, "eur0"],
  ["Veces tu sueldo anual", x, "num"],
  ["Lo que tienes", A, "eur0"],
  ["Diferencia", A - obj, "eur0"],
  ["Tus ahorros equivalen a", S > 0 ? A / S : 0, "num"],
  ["Veredicto", ver, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Usamos una referencia muy extendida entre las gestoras de fondos para saber si vas bien encaminado para la jubilación: tener ahorrado un múltiplo de tu sueldo anual que crece con la edad.</p>
<table>
<tr><th>Edad</th><th>Ahorro de referencia</th></tr>
<tr><td>30 años</td><td>1 vez el sueldo anual</td></tr>
<tr><td>35 años</td><td>2 veces</td></tr>
<tr><td>40 años</td><td>3 veces</td></tr>
<tr><td>45 años</td><td>4 veces</td></tr>
<tr><td>50 años</td><td>6 veces</td></tr>
<tr><td>55 años</td><td>7 veces</td></tr>
<tr><td>60 años</td><td>8 veces</td></tr>
<tr><td>67 años</td><td>10 veces</td></tr>
</table>
<p>Entre dos edades interpolamos en línea recta; antes de los 30 la referencia baja hasta cero a los 22 años.</p>
<h2>Ejemplo</h2>
<p>Con 40 años y 30.000 € de sueldo, la referencia es de 90.000 € (3 veces el sueldo). Si tienes 45.000 €, vas por detrás: la mitad de lo recomendado.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una guía, no una regla: supone ahorrar en torno al 15 % del sueldo desde los 25 años e invertirlo. En España la pensión pública cubre una parte importante de los ingresos de jubilación, así que mucha gente puede necesitar menos. Lo importante es la tendencia: que el múltiplo vaya subiendo con los años.</p>
""",
        "faq": [
            ("¿Cuánto debería tener ahorrado a los 30?", "La referencia habitual es el equivalente a un año de sueldo bruto. Si ganas 25.000 €, unos 25.000 € entre ahorros e inversiones."),
            ("¿Cuenta la casa en la que vivo?", "No. La referencia se refiere a ahorros e inversiones que puedan darte ingresos en la jubilación; la vivienda habitual no se suele contar."),
            ("¿Y si voy muy por detrás?", "Sube tu tasa de ahorro poco a poco, empieza a invertir lo que no vayas a necesitar a corto plazo y revisa los gastos fijos. Unos pocos puntos más al año marcan mucha diferencia."),
        ],
        "relacionadas": ["tasa-de-ahorro", "ahorro-mensual-jubilacion", "patrimonio-neto", "coast-fire"],
    },
{
        "slug": "contar-monedas-hucha",
        "titulo": "Contar el dinero de la hucha",
        "titulo_seo": "Contador de monedas y billetes: cuánto dinero hay en la hucha",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Escribe cuántas monedas y billetes de euro tienes de cada tipo y calcula el total de la hucha, cuántas monedas son y cuánto pesan.",
        "palabras": ["contar monedas", "contador de monedas euro", "cuanto dinero hay en la hucha", "contar dinero billetes", "peso monedas euro", "calculadora monedas"],
        "intro": "Cuenta las monedas y billetes de cada valor y escribe cuántos tienes. Deja a 0 los que no tengas.",
        "campos": [
            {"id": "c1", "etiqueta": "Monedas de 1 céntimo", "valor": 40, "min": 0, "paso": 1},
            {"id": "c2", "etiqueta": "Monedas de 2 céntimos", "valor": 30, "min": 0, "paso": 1},
            {"id": "c5", "etiqueta": "Monedas de 5 céntimos", "valor": 25, "min": 0, "paso": 1},
            {"id": "c10", "etiqueta": "Monedas de 10 céntimos", "valor": 20, "min": 0, "paso": 1},
            {"id": "c20", "etiqueta": "Monedas de 20 céntimos", "valor": 15, "min": 0, "paso": 1},
            {"id": "c50", "etiqueta": "Monedas de 50 céntimos", "valor": 10, "min": 0, "paso": 1},
            {"id": "e1", "etiqueta": "Monedas de 1 €", "valor": 12, "min": 0, "paso": 1},
            {"id": "e2", "etiqueta": "Monedas de 2 €", "valor": 8, "min": 0, "paso": 1},
            {"id": "b5", "etiqueta": "Billetes de 5 €", "valor": 2, "min": 0, "paso": 1},
            {"id": "b10", "etiqueta": "Billetes de 10 €", "valor": 1, "min": 0, "paso": 1},
            {"id": "b20", "etiqueta": "Billetes de 20 €", "valor": 0, "min": 0, "paso": 1},
            {"id": "b50", "etiqueta": "Billetes de 50 € o más (en euros)", "valor": 0, "min": 0, "paso": 1, "unidad": "€"},
        ],
        "calculo": r"""
var n = function (x) { return Math.max(0, Math.round(Number(x) || 0)); };
var mon = [["c1", 0.01, 2.30], ["c2", 0.02, 3.06], ["c5", 0.05, 3.92], ["c10", 0.10, 4.10], ["c20", 0.20, 5.74], ["c50", 0.50, 7.80], ["e1", 1, 7.50], ["e2", 2, 8.50]];
var tm = 0, num = 0, peso = 0, cent = 0;
for (var k = 0; k < mon.length; k++) { var q = n(v[mon[k][0]]); tm += q * mon[k][1]; num += q; peso += q * mon[k][2]; if (k < 3) cent += q * mon[k][1]; }
var bil = n(v.b5) * 5 + n(v.b10) * 10 + n(v.b20) * 20 + (Number(v.b50) > 0 ? Number(v.b50) : 0);
var tot = Math.round((tm + bil) * 100) / 100;
if (!(tot > 0)) return "Escribe cuántas monedas o billetes tienes.";
return [
  ["Total de la hucha", tot, "eur"],
  ["En monedas", Math.round(tm * 100) / 100, "eur"],
  ["En billetes", bil, "eur"],
  ["Número de monedas", num, "int"],
  ["Peso de las monedas (kg)", Math.round(peso) / 1000, "num"],
  ["De ello, en monedas de 1, 2 y 5 céntimos", Math.round(cent * 100) / 100, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Multiplicamos el número de monedas o billetes de cada tipo por su valor y lo sumamos. El peso de las monedas, en kilos, se calcula con el peso oficial de cada moneda de euro.</p>
<table>
<tr><th>Moneda</th><th>Peso</th></tr>
<tr><td>1 céntimo</td><td>2,30 g</td></tr>
<tr><td>2 céntimos</td><td>3,06 g</td></tr>
<tr><td>5 céntimos</td><td>3,92 g</td></tr>
<tr><td>10 céntimos</td><td>4,10 g</td></tr>
<tr><td>20 céntimos</td><td>5,74 g</td></tr>
<tr><td>50 céntimos</td><td>7,80 g</td></tr>
<tr><td>1 euro</td><td>7,50 g</td></tr>
<tr><td>2 euros</td><td>8,50 g</td></tr>
</table>
<p>Fuente de los pesos: especificaciones de las monedas de euro del Banco Central Europeo.</p>
<h2>Ejemplo</h2>
<p>Con los valores de ejemplo (40 de 1 céntimo, 30 de 2, 25 de 5, 20 de 10, 15 de 20, 10 de 50, 12 de 1 €, 8 de 2 €, dos billetes de 5 € y uno de 10 €), la hucha tiene 60,25 €: 40,25 € en 160 monedas que pesan unos 0,69 kg y 20 € en billetes.</p>
<h2>Trucos para contar más rápido</h2>
<ul>
<li>Haz montones de 10 monedas iguales: es más fácil contar montones que monedas sueltas.</li>
<li>Si tienes muchas monedas de un tipo, pésalas y divide entre el peso de una moneda.</li>
<li>Muchos bancos cobran comisión por ingresar monedas sueltas: pregunta antes o usa sus cajeros que las aceptan.</li>
</ul>
""",
        "faq": [
            ("¿Puedo contar las monedas por peso?", "Sí. Pesa las monedas de un mismo tipo y divide entre su peso: por ejemplo, 750 g de monedas de 1 € son unas 100 monedas."),
            ("¿Dónde cambio las monedas de la hucha?", "En tu banco, aunque algunos cobran comisión o solo aceptan monedas en cartuchos, y en algunas máquinas de supermercados que cobran un porcentaje."),
            ("¿Qué pongo en billetes de 50 € o más?", "Los euros totales en billetes grandes. Por ejemplo, un billete de 50 € y uno de 100 € son 150."),
        ],
        "relacionadas": ["reto-ahorro-52-semanas", "reto-100-sobres", "ahorro-por-redondeo", "calculadora-basica"],
    },
{
        "slug": "renta-perpetua",
        "titulo": "Valor de una renta perpetua",
        "titulo_seo": "Calculadora de renta perpetua (constante y creciente)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto vale hoy una renta perpetua: un pago que se repite para siempre, constante o creciente, con la fórmula C ÷ (r − g).",
        "palabras": ["renta perpetua", "valor actual renta perpetua", "perpetuidad creciente", "formula renta perpetua", "modelo de gordon", "valor perpetuidad"],
        "intro": "Escribe el pago de cada periodo, la tasa de descuento anual, si el pago crece cada año y cuándo se cobra el primero.",
        "campos": [
            {"id": "c", "etiqueta": "Pago de cada periodo", "valor": 1000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "per", "etiqueta": "Frecuencia de los pagos", "tipo": "opciones", "valor": 1, "opciones": [(1, "Anual"), (12, "Mensual")]},
            {"id": "r", "etiqueta": "Tasa de descuento anual", "valor": 5, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "g", "etiqueta": "Crecimiento anual del pago", "valor": 0, "min": -50, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "mom", "etiqueta": "Primer pago", "tipo": "opciones", "valor": 0, "opciones": [(0, "Al final del primer periodo (pospagable)"), (1, "Hoy (prepagable)")]},
        ],
        "calculo": r"""
var C = Number(v.c), p = Number(v.per) || 1, r = Number(v.r) / 100, g = Number(v.g) / 100 || 0, pre = Number(v.mom) === 1;
if (!(C > 0)) return "Escribe el pago.";
if (!(r > g)) return "La tasa de descuento tiene que ser mayor que el crecimiento: si no, la renta valdría infinito.";
var rp = Math.pow(1 + r, 1 / p) - 1, gp = Math.pow(1 + g, 1 / p) - 1;
var va = C / (rp - gp);
if (pre) va = va * (1 + rp);
return [
  ["Valor actual de la renta", va, "eur"],
  ["Tasa de descuento por periodo", rp * 100, "pct"],
  ["Pagos que equivale a cobrar de golpe", va / C, "num"],
  ["Rentabilidad que da ese valor", C * p / va * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una renta perpetua es un pago que se cobra para siempre. Aunque son infinitos pagos, su valor hoy es finito porque los pagos lejanos valen muy poco descontados.</p>
<code class="formula">Valor actual = C ÷ (r − g)</code>
<p>donde <em>C</em> es el primer pago, <em>r</em> la tasa de descuento por periodo y <em>g</em> el crecimiento del pago por periodo. Si el primer pago se cobra hoy (prepagable), se multiplica por (1 + r). Para pagos mensuales usamos las tasas mensuales equivalentes a las anuales.</p>
<h2>Ejemplo</h2>
<p>Cobrar 1.000 € al año para siempre con una tasa del 5 % vale hoy 20.000 €: invirtiendo 20.000 € al 5 % obtendrías esos 1.000 € al año sin tocar el capital. Si el pago creciera un 2 % al año, valdría 1.000 ÷ (0,05 − 0,02) = 33.333 €.</p>
<h2>Para qué sirve</h2>
<ul>
<li>Valorar acciones que pagan dividendos crecientes (modelo de Gordon).</li>
<li>Calcular el valor residual en una valoración por descuento de flujos.</li>
<li>Saber cuánto capital necesitas para cobrar una renta sin consumirlo.</li>
</ul>
""",
        "faq": [
            ("¿Por qué el crecimiento tiene que ser menor que la tasa?", "Si los pagos crecen igual o más rápido que la tasa de descuento, cada pago futuro vale lo mismo o más que el anterior, y la suma infinita no tiene límite."),
            ("¿Qué tasa de descuento uso?", "La rentabilidad que podrías obtener con una inversión de riesgo parecido. Cuanto más arriesgado sea el pago, más alta debe ser."),
            ("¿Qué diferencia hay entre prepagable y pospagable?", "En la prepagable el primer pago se cobra hoy, así que vale un periodo de intereses más que la pospagable."),
        ],
        "relacionadas": ["valor-presente", "valoracion-dcf", "dividendos-necesarios-vivir", "valor-actual-neto-van"],
    },
{
        "slug": "retiro-mensual-capital",
        "titulo": "Cuánto puedo sacar al mes de mis ahorros",
        "titulo_seo": "¿Cuánto puedo retirar al mes de un capital durante X años? Calculadora",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto dinero puedes sacar cada mes de un capital invertido para que te dure un número de años, gastándolo entero o dejando una parte.",
        "palabras": ["cuanto puedo sacar al mes", "retirada mensual capital", "renta mensual de un capital", "cuanto puedo gastar de mis ahorros al mes", "renta temporal capital", "sacar dinero jubilacion mensual"],
        "intro": "Escribe el capital que tienes, la rentabilidad que dará mientras lo vas sacando, durante cuántos años y cuánto quieres que quede al final.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital disponible", "valor": 200000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "r", "etiqueta": "Rentabilidad anual", "valor": 4, "min": -20, "max": 50, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Durante cuántos años", "valor": 25, "min": 1, "max": 80, "paso": "any", "unidad": "años"},
            {"id": "fin", "etiqueta": "Capital que quieres que quede al final", "valor": 0, "min": 0, "paso": 1000, "unidad": "€"},
        ],
        "calculo": r"""
var C = Number(v.cap), r = Number(v.r) / 100 || 0, F = Number(v.fin) || 0, m = Math.round(Number(v.anios) * 12);
if (!(C > 0) || !(m >= 1)) return "Escribe el capital y los años.";
var i = Math.pow(1 + r, 1 / 12) - 1, d = Math.pow(1 + i, -m);
var vf = F * d;
if (vf >= C) return "El capital no llega ni para dejar esa cantidad al final.";
var w = i === 0 ? (C - F) / m : (C - vf) * i / (1 - d);
return [
  ["Puedes sacar al mes", w, "eur"],
  ["Al año", w * 12, "eur0"],
  ["Total que cobrarás", w * m, "eur0"],
  ["De ello, intereses ganados", w * m + F - C, "eur0"],
  ["Retirada anual sobre el capital inicial", w * 12 / C * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Es una renta temporal: cada mes sacas la misma cantidad y lo que queda sigue invertido. La fórmula reparte el capital y sus intereses en pagos iguales para que al final quede justo la cantidad que quieres.</p>
<code class="formula">Retirada mensual = (capital − final × (1 + i)<sup>−meses</sup>) × i ÷ (1 − (1 + i)<sup>−meses</sup>)</code>
<p>donde <em>i</em> es la rentabilidad mensual equivalente a la anual.</p>
<h2>Ejemplo</h2>
<p>Con 200.000 € al 4 % durante 25 años, puedes sacar unos 1.048 € al mes y acabar con el capital a cero. En total cobrarías unos 314.000 €: más de 114.000 € son intereses.</p>
<h2>Qué tener en cuenta</h2>
<ul>
<li>La retirada es fija: con inflación, cada año compra menos. Usa una rentabilidad real (descontada la inflación) para tener el resultado en euros de hoy.</li>
<li>Las rentabilidades no son constantes: si los primeros años la bolsa cae, el capital dura menos. Por eso conviene un margen.</li>
<li>Lo que ganes tributa en la base del ahorro del IRPF al rescatarlo.</li>
</ul>
""",
        "faq": [
            ("¿Qué pasa si quiero que el capital no se acabe nunca?", "Pon como capital final el mismo que tienes ahora: solo sacarás los intereses. Es la renta perpetua."),
            ("¿Es lo mismo que la regla del 4 %?", "No exactamente. La regla del 4 % saca el 4 % del capital el primer año y lo sube con la inflación, buscando que dure unos 30 años. Aquí la retirada es fija y el plazo lo eliges tú."),
            ("¿Y si quiero saber cuánto me dura el dinero?", "Usa la calculadora de cuánto me duran mis ahorros: tú pones la retirada y te dice los años."),
        ],
        "relacionadas": ["cuanto-me-dura-mi-ahorro", "jubilacion-anticipada-puente", "renta-perpetua", "independencia-financiera"],
    },
{
        "slug": "rentabilidad-necesaria",
        "titulo": "Qué rentabilidad necesito para llegar a mi objetivo",
        "titulo_seo": "¿Qué rentabilidad necesito para llegar a mi objetivo de ahorro? Calculadora",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula qué rentabilidad anual necesitas para llegar a una cantidad en unos años, con lo que tienes ahora y lo que aportas cada mes.",
        "palabras": ["rentabilidad necesaria", "que rentabilidad necesito", "rentabilidad para llegar a objetivo", "tasa necesaria ahorro", "calcular interes necesario", "rentabilidad requerida"],
        "intro": "Escribe lo que tienes, lo que aportarás cada mes, la cantidad a la que quieres llegar y en cuántos años.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital inicial", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "ap", "etiqueta": "Aportación mensual", "valor": 300, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "obj", "etiqueta": "Objetivo", "valor": 150000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "anios", "etiqueta": "Plazo", "valor": 20, "min": 1, "max": 80, "paso": "any", "unidad": "años"},
        ],
        "calculo": r"""
var C = Number(v.cap) || 0, A = Number(v.ap) || 0, O = Number(v.obj), m = Math.round(Number(v.anios) * 12);
if (!(O > 0) || !(m >= 1)) return "Escribe el objetivo y el plazo.";
if (!(C > 0 || A > 0)) return "Escribe un capital inicial o una aportación.";
var fv = function (r) { var i = Math.pow(1 + r, 1 / 12) - 1; return i === 0 ? C + A * m : C * Math.pow(1 + i, m) + A * (Math.pow(1 + i, m) - 1) / i; };
var lo = -0.99, hi = 10;
if (fv(hi) < O) return "Necesitarías una rentabilidad de más del 1.000 % anual: aumenta las aportaciones o el plazo.";
if (fv(lo) > O) return "Llegarías al objetivo aunque perdieras casi todo cada año.";
for (var k = 0; k < 200; k++) { var mid = (lo + hi) / 2; if (fv(mid) < O) lo = mid; else hi = mid; }
var r = (lo + hi) / 2, apor = C + A * m, ver;
if (r <= 0) ver = "Llegas solo con tus aportaciones.";
else if (r <= 0.03) ver = "Asequible con depósitos, letras o renta fija.";
else if (r <= 0.07) ver = "Exige invertir buena parte en renta variable a largo plazo.";
else ver = "Muy exigente: difícil de conseguir de forma sostenida. Ajusta el objetivo, el plazo o las aportaciones.";
return [
  ["Rentabilidad anual necesaria", r * 100, "pct"],
  ["Total que aportarás", apor, "eur0"],
  ["Intereses que tendrías que ganar", O - apor, "eur0"],
  ["Valoración", ver, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Buscamos la rentabilidad anual <em>r</em> que hace que el valor futuro de tu capital y tus aportaciones sea igual al objetivo:</p>
<code class="formula">Objetivo = capital × (1 + i)<sup>n</sup> + aportación × ((1 + i)<sup>n</sup> − 1) ÷ i</code>
<p>donde <em>i</em> es la rentabilidad mensual equivalente a <em>r</em> y <em>n</em> el número de meses. Como no se puede despejar, la calculadora prueba valores hasta dar con el exacto.</p>
<h2>Ejemplo</h2>
<p>Con 10.000 € iniciales y 300 € al mes durante 20 años aportas 82.000 €. Para llegar a 150.000 € necesitas una rentabilidad cercana al 5,1 % anual.</p>
<h2>Cómo interpretarlo</h2>
<ul>
<li>Hasta un 2-3 %: alcanzable con productos de poco riesgo, aunque apenas supera la inflación.</li>
<li>Entre un 4 y un 7 %: lo que históricamente ha dado una cartera con mucha renta variable a largo plazo, con caídas por el camino.</li>
<li>Por encima del 8-10 %: muy difícil de mantener muchos años. Mejor subir las aportaciones o alargar el plazo.</li>
</ul>
""",
        "faq": [
            ("¿La rentabilidad es antes o después de impuestos y comisiones?", "Es la neta que necesitas. Si tu fondo cobra un 1 % de comisiones, necesitas que el mercado dé un punto más."),
            ("¿Tiene en cuenta la inflación?", "No. Si quieres el objetivo en euros de hoy, súmale la inflación a la rentabilidad necesaria, o pon el objetivo ya inflado."),
            ("¿Qué hago si sale demasiado alta?", "Aumenta la aportación mensual, alarga el plazo o baja el objetivo. Subir el riesgo para buscar más rentabilidad puede salir caro."),
        ],
        "relacionadas": ["ahorro-objetivo", "interes-compuesto", "crecimiento-anual-cagr", "aportacion-creciente"],
    },
{
        "slug": "cuanto-tarda-en-multiplicarse",
        "titulo": "Cuánto tarda en multiplicarse mi dinero",
        "titulo_seo": "¿Cuántos años tarda en duplicarse, triplicarse o multiplicarse por 10 mi dinero?",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántos años tarda tu dinero en duplicarse, triplicarse o multiplicarse por 10 con una rentabilidad anual, y compáralo con la regla del 72.",
        "palabras": ["cuanto tarda en duplicarse el dinero", "años para duplicar inversion", "triplicar dinero", "multiplicar por 10 inversion", "tiempo para duplicar capital", "regla del 72 calculadora"],
        "intro": "Elige por cuánto quieres multiplicar el dinero y escribe la rentabilidad anual que esperas. Si quieres, añade el capital inicial para ver la cifra final.",
        "campos": [
            {"id": "f", "etiqueta": "Multiplicar el dinero por", "tipo": "opciones", "valor": 2, "opciones": [(2, "2 (duplicar)"), (3, "3 (triplicar)"), (4, "4"), (5, "5"), (10, "10")]},
            {"id": "r", "etiqueta": "Rentabilidad anual", "valor": 7, "min": 0, "max": 1000, "paso": "any", "unidad": "%"},
            {"id": "cap", "etiqueta": "Capital inicial (opcional)", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
        ],
        "calculo": r"""
var F = Number(v.f), r = Number(v.r) / 100, C = Number(v.cap) || 0;
if (!(r > 0)) return "La rentabilidad tiene que ser mayor que 0.";
if (!(F > 1)) return "Elige por cuánto multiplicar.";
var t = Math.log(F) / Math.log(1 + r), t2 = Math.log(2) / Math.log(1 + r);
var res = [
  ["Años necesarios", t, "anios"],
  ["Años para duplicar", t2, "anios"],
  ["Regla del 72 (estimación para duplicar)", 72 / (r * 100), "anios"],
  ["Años para multiplicar por 10", Math.log(10) / Math.log(1 + r), "anios"],
];
if (C > 0) res.push(["Capital al final", C * F, "eur0"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con interés compuesto, el dinero se multiplica por (1 + r) cada año. Para saber cuántos años hacen falta para multiplicarlo por un factor F, despejamos con logaritmos:</p>
<code class="formula">Años = ln(F) ÷ ln(1 + r)</code>
<p>La <strong>regla del 72</strong> es un atajo mental para duplicar: 72 entre la rentabilidad en porcentaje. Funciona bien entre el 5 y el 10 %.</p>
<h2>Ejemplo</h2>
<p>Al 7 % anual el dinero se duplica en 10,2 años (la regla del 72 da 10,3), se triplica en 16,2 años y se multiplica por 10 en 34 años. 10.000 € se convierten en 100.000 € sin aportar nada más.</p>
<h2>Qué tener en cuenta</h2>
<ul>
<li>El resultado está en euros nominales: con inflación, el poder de compra crece menos. Usa una rentabilidad real si quieres verlo en euros de hoy.</li>
<li>Supone reinvertir todos los beneficios y que la rentabilidad sea la misma todos los años.</li>
</ul>
""",
        "faq": [
            ("¿En cuánto tiempo se duplica el dinero al 5 %?", "En unos 14,2 años. La regla del 72 da 14,4."),
            ("¿Cuánto tarda en multiplicarse por 10?", "Depende de la rentabilidad: al 4 % unos 59 años, al 7 % unos 34 y al 10 % unos 24."),
            ("¿Y si aporto dinero cada mes?", "Entonces llegas antes. Para ese caso usa la calculadora de interés compuesto o la de cuánto tardo en ser millonario."),
        ],
        "relacionadas": ["regla-del-72", "interes-compuesto", "cuanto-tardo-en-ser-millonario", "crecimiento-anual-cagr"],
    },
{
        "slug": "inversion-unica-o-periodica",
        "titulo": "Invertir todo de golpe o poco a poco",
        "titulo_seo": "¿Invertir todo de golpe o poco a poco? Comparador de inversión única y periódica",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Compara cuánto tendrías si inviertes todo tu dinero hoy o si lo vas metiendo poco a poco durante unos meses, con el resto esperando en una cuenta.",
        "palabras": ["invertir de golpe o poco a poco", "lump sum vs dca", "inversion unica o periodica", "invertir todo de una vez", "meter el dinero poco a poco", "promediar inversion"],
        "intro": "Escribe el dinero que quieres invertir, la rentabilidad que esperas, en cuántos meses lo repartirías, lo que da la cuenta donde espera el resto y el plazo total.",
        "campos": [
            {"id": "cap", "etiqueta": "Dinero a invertir", "valor": 12000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "r", "etiqueta": "Rentabilidad anual esperada de la inversión", "valor": 7, "min": -50, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "k", "etiqueta": "Meses en que lo repartirías", "valor": 12, "min": 1, "max": 120, "paso": 1, "unidad": "meses"},
            {"id": "c", "etiqueta": "Rentabilidad de la cuenta mientras espera", "valor": 2, "min": 0, "max": 50, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Plazo total", "valor": 10, "min": 1, "max": 60, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var C = Number(v.cap), r = Number(v.r) / 100 || 0, k = Math.round(Number(v.k)), c = Number(v.c) / 100 || 0, T = Math.round(Number(v.anios) * 12);
if (!(C > 0)) return "Escribe el dinero a invertir.";
if (!(k >= 1) || !(T >= k)) return "Los meses de reparto tienen que ser al menos 1 y no más que el plazo total.";
var rm = Math.pow(1 + r, 1 / 12) - 1, cm = Math.pow(1 + c, 1 / 12) - 1;
var golpe = C * Math.pow(1 + rm, T), cash = C, inv = 0;
for (var m = 0; m < T; m++) {
  if (m < k) { cash -= C / k; inv += C / k; }
  inv *= 1 + rm; cash *= 1 + cm;
}
var poco = inv + cash, dif = golpe - poco;
return [
  ["Sale mejor", dif > 0.005 ? "Invertir todo de golpe" : (dif < -0.005 ? "Invertir poco a poco" : "Da lo mismo"), "texto"],
  ["Invirtiendo todo hoy", golpe, "eur0"],
  ["Invirtiendo poco a poco", poco, "eur0"],
  ["Diferencia", Math.abs(dif), "eur0"],
  ["Aportación mensual durante el reparto", C / k, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Comparamos dos caminos con el mismo dinero y el mismo plazo:</p>
<ul>
<li><strong>De golpe:</strong> todo se invierte hoy y crece con la rentabilidad esperada durante todo el plazo.</li>
<li><strong>Poco a poco:</strong> se invierte la misma parte cada mes durante los meses de reparto, empezando hoy. Lo que aún no está invertido espera en una cuenta remunerada.</li>
</ul>
<code class="formula">De golpe = capital × (1 + r)<sup>años</sup></code>
<h2>Ejemplo</h2>
<p>Con 12.000 €, una rentabilidad esperada del 7 %, el reparto en 12 meses y la cuenta al 2 %, a 10 años invertir de golpe da unos 23.600 € y poco a poco unos 23.000 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Si esperas que la inversión rinda más que la cuenta, invertir de golpe siempre sale mejor en esta cuenta, porque el dinero pasa más tiempo invertido. Estudios de gestoras como Vanguard con datos históricos encontraron que invertir de golpe ganó en torno a dos de cada tres veces.</p>
<p>Invertir poco a poco tiene otra ventaja: reduce el riesgo de meterlo todo justo antes de una caída y el disgusto que eso provoca. Si te quita el sueño invertir todo de una vez, repartirlo en pocos meses es una opción razonable.</p>
""",
        "faq": [
            ("¿Qué es mejor, invertir de golpe o poco a poco?", "En promedio, de golpe, porque los mercados suben más años de los que bajan. Poco a poco reduce el riesgo de mala suerte en el momento de entrada a cambio de una rentabilidad esperada algo menor."),
            ("¿Es lo mismo que aportar cada mes de mi sueldo?", "No. Aportar de tu sueldo cada mes es invertir el dinero en cuanto lo tienes. Esta calculadora es para cuando ya tienes una cantidad grande, por ejemplo una herencia."),
            ("¿En cuántos meses conviene repartirlo?", "Si decides repartirlo, mejor en pocos meses (de 3 a 12): cuanto más lo alargas, más tiempo tiene el dinero sin invertir."),
        ],
        "relacionadas": ["aportaciones-periodicas-dca", "interes-compuesto", "coste-empezar-tarde-invertir", "intereses-cuenta-remunerada"],
    },
{
        "slug": "apalancamiento-rentabilidad",
        "titulo": "Efecto del apalancamiento en la rentabilidad",
        "titulo_seo": "Calculadora de apalancamiento: rentabilidad y riesgo de invertir con deuda",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cómo el apalancamiento multiplica tu rentabilidad y tus pérdidas al invertir con dinero prestado, y qué caída te dejaría sin capital.",
        "palabras": ["apalancamiento", "calculadora apalancamiento", "rentabilidad apalancada", "invertir con deuda", "efecto apalancamiento financiero", "apalancamiento x3 perdida"],
        "intro": "Escribe tu dinero, el apalancamiento (cuántas veces tu dinero inviertes en total), la rentabilidad del activo y el coste del préstamo.",
        "campos": [
            {"id": "cap", "etiqueta": "Tu dinero (capital propio)", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "l", "etiqueta": "Apalancamiento (inversión total ÷ tu dinero)", "valor": 3, "min": 1, "max": 500, "paso": "any", "unidad": "x"},
            {"id": "r", "etiqueta": "Rentabilidad del activo en el periodo", "valor": 10, "min": -100, "max": 1000, "paso": "any", "unidad": "%"},
            {"id": "c", "etiqueta": "Coste del préstamo en el periodo", "valor": 5, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var E = Number(v.cap), L = Number(v.l), r = Number(v.r) / 100, c = Number(v.c) / 100 || 0;
if (!(E > 0)) return "Escribe tu dinero.";
if (!(L >= 1)) return "El apalancamiento tiene que ser 1 o más.";
var tot = E * L, deuda = tot - E, gan = tot * r - deuda * c, roe = gan / E;
var cero = (E - deuda * c) / tot;
return [
  ["Tu rentabilidad con apalancamiento", roe * 100, "pct"],
  ["Rentabilidad sin apalancamiento", r * 100, "pct"],
  ["Ganancia o pérdida", gan, "eur"],
  ["Inversión total", tot, "eur0"],
  ["Dinero prestado", deuda, "eur0"],
  ["Caída del activo que te deja sin capital", Math.max(0, cero) * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Apalancarse es invertir más dinero del que tienes, pidiendo prestada la diferencia. Las ganancias y las pérdidas se calculan sobre toda la inversión, pero se comparan con tu dinero.</p>
<code class="formula">Rentabilidad apalancada = r + (L − 1) × (r − coste de la deuda)</code>
<code class="formula">Caída que te deja a cero = (tu dinero − intereses) ÷ inversión total ≈ 1 ÷ L</code>
<h2>Ejemplo</h2>
<p>Con 10.000 € y un apalancamiento de 3 inviertes 30.000 € (20.000 € prestados). Si el activo sube un 10 % y el préstamo cuesta un 5 %, ganas 3.000 − 1.000 = 2.000 €: un 20 % sobre tu dinero. Si el activo baja un 10 %, pierdes 4.000 €: un 40 %. Una caída de alrededor del 30 % te deja sin nada.</p>
<h2>Riesgos</h2>
<ul>
<li>El apalancamiento solo mejora la rentabilidad si el activo rinde más que lo que cuesta la deuda.</li>
<li>En bolsa, con CFD o futuros, el bróker puede cerrar tu posición (llamada de margen) antes de que se recupere.</li>
<li>La deuda hay que devolverla aunque la inversión pierda.</li>
</ul>
""",
        "faq": [
            ("¿Qué significa apalancamiento x5?", "Que inviertes 5 veces tu dinero: con 1.000 € controlas 5.000 €. Un movimiento del 1 % del activo es un 5 % de tu capital, y una caída del 20 % te deja a cero."),
            ("¿Una hipoteca es apalancamiento?", "Sí. Si compras un piso de 200.000 € poniendo 40.000 €, tu apalancamiento es de 5: la revalorización o la caída del precio se multiplica sobre tu entrada."),
            ("¿Qué es una llamada de margen?", "El aviso del bróker para que añadas dinero cuando tus pérdidas se acercan a tu capital. Si no lo haces, cierra la posición y la pérdida queda fijada."),
        ],
        "relacionadas": ["rentabilidad-con-hipoteca", "tamano-posicion-trading", "ratio-riesgo-beneficio", "rentabilidad-inversion"],
    },
{
        "slug": "opciones-call-put",
        "titulo": "Beneficio de una opción call o put",
        "titulo_seo": "Calculadora de opciones call y put: beneficio al vencimiento y punto muerto",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el beneficio o la pérdida de comprar o vender una opción call o put al vencimiento, su punto muerto y la ganancia y pérdida máximas.",
        "palabras": ["calculadora opciones", "beneficio opcion call", "opcion put calculadora", "punto muerto opciones", "vender call put", "payoff opciones"],
        "intro": "Elige el tipo de opción y si la compras o la vendes, y escribe el precio de ejercicio (strike), la prima, el precio del subyacente al vencimiento y el número de contratos.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de opción", "tipo": "opciones", "valor": "call", "opciones": [("call", "Call (derecho a comprar)"), ("put", "Put (derecho a vender)")]},
            {"id": "pos", "etiqueta": "Posición", "tipo": "opciones", "valor": 1, "opciones": [(1, "Compro la opción"), (-1, "Vendo la opción")]},
            {"id": "k", "etiqueta": "Precio de ejercicio (strike)", "valor": 100, "min": 0, "paso": "any"},
            {"id": "p", "etiqueta": "Prima por acción", "valor": 5, "min": 0, "paso": "any"},
            {"id": "s", "etiqueta": "Precio del subyacente al vencimiento", "valor": 115, "min": 0, "paso": "any"},
            {"id": "n", "etiqueta": "Número de contratos", "valor": 1, "min": 1, "paso": 1},
            {"id": "mult", "etiqueta": "Acciones por contrato", "valor": 100, "min": 1, "paso": 1},
        ],
        "calculo": r"""
var call = v.tipo === "call", pos = Number(v.pos) || 1, K = Number(v.k), P = Number(v.p) || 0, S = Number(v.s), q = Math.round(Number(v.n)) * Math.round(Number(v.mult));
if (!(K > 0) || !(S >= 0) || !(q > 0)) return "Escribe el strike, el precio al vencimiento y los contratos.";
var intr = call ? Math.max(S - K, 0) : Math.max(K - S, 0);
var res1 = (intr - P) * pos, tot = res1 * q, pm = call ? K + P : K - P;
var maxG, maxP;
if (pos === 1) { maxP = P * q; maxG = call ? "Ilimitada" : (K - P) * q; }
else { maxG = P * q; maxP = call ? "Ilimitada" : (K - P) * q; }
var fm = function (x) { return typeof x === "string" ? x : Math.round(x).toLocaleString("es-ES"); };
return [
  ["Beneficio o pérdida total", tot, "num"],
  ["Por acción", res1, "num"],
  ["Valor intrínseco al vencimiento", intr, "num"],
  ["Punto muerto (precio de equilibrio)", pm, "num"],
  ["Ganancia máxima", fm(maxG), "texto"],
  ["Pérdida máxima", fm(maxP), "texto"],
  ["Prima total " + (pos === 1 ? "pagada" : "cobrada"), P * q, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al vencimiento, una opción vale su <strong>valor intrínseco</strong>:</p>
<code class="formula">Call: máx(precio − strike, 0) · Put: máx(strike − precio, 0)</code>
<p>Quien compra la opción paga la prima y gana el valor intrínseco; quien la vende cobra la prima y paga el valor intrínseco.</p>
<code class="formula">Resultado del comprador = (valor intrínseco − prima) × acciones</code>
<p>El <strong>punto muerto</strong> es el precio en el que no se gana ni se pierde: strike + prima en una call y strike − prima en una put.</p>
<h2>Ejemplo</h2>
<p>Compras 1 call con strike 100 y prima 5 (100 acciones por contrato). Si al vencimiento la acción vale 115, la opción vale 15 y ganas (15 − 5) × 100 = 1.000. Si vale 100 o menos, pierdes la prima: 500. Empiezas a ganar por encima de 105.</p>
<h2>Riesgos</h2>
<ul>
<li>Comprar opciones limita la pérdida a la prima, pero muchas vencen sin valor.</li>
<li>Vender una call sin tener las acciones tiene pérdida potencial ilimitada.</li>
<li>No tiene en cuenta comisiones ni el valor temporal antes del vencimiento.</li>
</ul>
""",
        "faq": [
            ("¿Qué diferencia hay entre una call y una put?", "La call da derecho a comprar al strike: ganas si el precio sube. La put da derecho a vender al strike: ganas si el precio baja."),
            ("¿Cuántas acciones tiene un contrato?", "En las opciones sobre acciones de EE. UU. suelen ser 100. En MEFF, las de acciones españolas también suelen ser 100. Compruébalo en las especificaciones del contrato."),
            ("¿Qué pasa si la opción vence sin valor?", "El comprador pierde la prima pagada y el vendedor se queda con la prima cobrada."),
        ],
        "relacionadas": ["ganancia-perdida-acciones", "ratio-riesgo-beneficio", "apalancamiento-rentabilidad", "tamano-posicion-trading"],
    },
{
        "slug": "rentabilidad-otra-moneda",
        "titulo": "Rentabilidad de una inversión en otra moneda",
        "titulo_seo": "Rentabilidad en euros de una inversión en dólares u otra moneda",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad en euros de una inversión en dólares u otra divisa: lo que gana la inversión y lo que ganas o pierdes por el tipo de cambio.",
        "palabras": ["rentabilidad en euros inversion en dolares", "efecto divisa inversion", "riesgo tipo de cambio", "invertir en dolares rentabilidad", "rentabilidad divisa", "fondo en dolares euros"],
        "intro": "Escribe los euros que inviertes, el tipo de cambio al comprar y al vender (unidades de la otra moneda por cada euro) y la rentabilidad de la inversión en su moneda.",
        "campos": [
            {"id": "e", "etiqueta": "Euros invertidos", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "t1", "etiqueta": "Tipo de cambio al comprar (por 1 €)", "valor": 1.08, "min": 0, "paso": "any"},
            {"id": "r", "etiqueta": "Rentabilidad de la inversión en su moneda", "valor": 10, "min": -100, "max": 10000, "paso": "any", "unidad": "%"},
            {"id": "t2", "etiqueta": "Tipo de cambio al vender (por 1 €)", "valor": 1.20, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var E = Number(v.e), T1 = Number(v.t1), T2 = Number(v.t2), r = Number(v.r) / 100;
if (!(E > 0 && T1 > 0 && T2 > 0)) return "Escribe los euros y los dos tipos de cambio.";
if (!(r >= -1)) return "La rentabilidad no puede ser menor que −100 %.";
var ext = E * T1, extFin = ext * (1 + r), fin = extFin / T2;
return [
  ["Rentabilidad en euros", (fin / E - 1) * 100, "pct"],
  ["Euros al final", fin, "eur"],
  ["Ganancia o pérdida en euros", fin - E, "eur"],
  ["Efecto del tipo de cambio", (T1 / T2 - 1) * 100, "pct"],
  ["Valor en la otra moneda al comprar", ext, "num"],
  ["Valor en la otra moneda al vender", extFin, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cuando inviertes en otra moneda, tu rentabilidad en euros depende de dos cosas: lo que gana la inversión y cómo cambia la divisa frente al euro.</p>
<code class="formula">Rentabilidad en euros = (1 + rentabilidad en divisa) × tipo al comprar ÷ tipo al vender − 1</code>
<p>Los tipos de cambio se escriben como unidades de la otra moneda por cada euro (por ejemplo, 1,08 dólares por euro). Si el euro se aprecia (el número sube), pierdes al volver a euros; si se deprecia, ganas.</p>
<h2>Ejemplo</h2>
<p>Inviertes 10.000 € en un fondo en dólares cuando el euro vale 1,08 $. El fondo sube un 10 %, pero al vender el euro vale 1,20 $. Recibes 9.900 €: pierdes un 1 % porque el dólar se ha depreciado un 10 % frente al euro.</p>
<h2>Cómo reducir el riesgo de divisa</h2>
<ul>
<li>Los fondos y ETF con cobertura de divisa (clase "EUR hedged") eliminan buena parte de este efecto, a cambio de un pequeño coste.</li>
<li>A largo plazo y con carteras diversificadas, el efecto de las divisas tiende a pesar menos que la rentabilidad de los activos.</li>
</ul>
""",
        "faq": [
            ("¿Si invierto en un fondo en euros que compra acciones de EE. UU. tengo riesgo de divisa?", "Sí, salvo que el fondo esté cubierto. Que el fondo cotice en euros solo significa que su valor se expresa en euros; los activos siguen estando en dólares."),
            ("¿Cómo escribo el tipo de cambio?", "Como unidades de la otra moneda por 1 euro, que es como lo publica el Banco Central Europeo: por ejemplo 1,08 dólares o 0,85 libras."),
            ("¿Hacienda cuenta la ganancia en euros?", "Sí. La ganancia o pérdida se calcula en euros con los tipos de cambio de la compra y de la venta, así que el efecto de la divisa también tributa."),
        ],
        "relacionadas": ["cambio-divisa-comision", "rentabilidad-inversion", "rentabilidad-real-inflacion", "ganancia-perdida-acciones"],
    },
    {
        "slug": "coste-broker-anual",
        "titulo": "Calculadora de comisiones del bróker al año",
        "titulo_seo": "Cuánto pago al año en comisiones del bróker: compraventa, custodia y cambio de divisa",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto te cuesta al año tu bróker: comisiones por operación con mínimo, custodia, cuota fija y cambio de divisa, y qué parte de tu cartera se lleva.",
        "palabras": ["comisiones broker al año", "coste broker", "comparar brokers comisiones", "comision por operacion bolsa", "comision custodia acciones", "cuanto cobra un broker"],
        "intro": "Escribe cuántas operaciones haces al año, su importe medio y las tarifas de tu bróker. Verás cuánto pagas al año en total y qué porcentaje de tu cartera supone.",
        "campos": [
            {"id": "ops", "etiqueta": "Operaciones al año (compras y ventas)", "valor": 24, "min": 0, "paso": 1},
            {"id": "imp", "etiqueta": "Importe medio de cada operación", "valor": 1000, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "fija", "etiqueta": "Comisión fija por operación", "valor": 2, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "var", "etiqueta": "Comisión variable por operación", "valor": 0.1, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "minimo", "etiqueta": "Comisión mínima por operación", "valor": 3, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "div", "etiqueta": "Operaciones en otra moneda", "valor": 50, "min": 0, "max": 100, "paso": 1, "unidad": "%"},
            {"id": "cambio", "etiqueta": "Comisión de cambio de divisa", "valor": 0.25, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "cartera", "etiqueta": "Valor de la cartera", "valor": 20000, "min": 0, "paso": 500, "unidad": "€"},
            {"id": "cust", "etiqueta": "Comisión de custodia anual", "valor": 0, "min": 0, "paso": "any", "unidad": "%"},
            {"id": "cuota", "etiqueta": "Cuota fija mensual de la cuenta", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var n = Number(v.ops) || 0, I = Number(v.imp) || 0, F = Number(v.fija) || 0, P = (Number(v.var) || 0) / 100;
var M = Number(v.minimo) || 0, D = (Number(v.div) || 0) / 100, C = (Number(v.cambio) || 0) / 100;
var K = Number(v.cartera) || 0, S = (Number(v.cust) || 0) / 100, Q = Number(v.cuota) || 0;
if (n < 0 || I < 0) return "Las operaciones y el importe no pueden ser negativos.";
if (D > 1) return "El porcentaje de operaciones en otra moneda no puede pasar del 100 %.";
var porOp = Math.max(F + I * P, M);
var compraventa = porOp * n, divisa = n * D * I * C, custodia = K * S, fija = Q * 12;
var total = compraventa + divisa + custodia + fija;
var r = [
  ["Total de comisiones al año", total, "eur"],
  ["Comisión de cada operación", porOp, "eur"],
  ["Comisiones de compraventa al año", compraventa, "eur"],
  ["Cambio de divisa al año", divisa, "eur"],
  ["Custodia al año", custodia, "eur"],
  ["Cuotas fijas al año", fija, "eur"],
];
if (I > 0) r.push(["Coste por operación sobre su importe", (porOp + I * D * C) / I * 100, "pct"]);
if (K > 0) r.push(["Coste anual sobre el valor de la cartera", total / K * 100, "pct"]);
r.push(["Total en 10 años (sin cambios)", total * 10, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada operación paga la comisión fija más la variable, pero nunca menos que la mínima:</p>
<code class="formula">Comisión por operación = máx(fija + importe × % variable, mínima)</code>
<p>A eso se suma el cambio de divisa en las operaciones en otra moneda (importe × % de cambio), la custodia anual sobre el valor de la cartera y las cuotas fijas de la cuenta.</p>
<code class="formula">Total anual = compraventa + cambio de divisa + custodia + cuotas</code>
<h2>Ejemplo</h2>
<p>Con 24 operaciones de 1.000 €, una tarifa de 2 € + 0,1 % y mínimo de 3 €, cada operación cuesta 3 € (2 + 1 = 3 €, igual al mínimo): 72 € al año. Si la mitad son en dólares con un 0,25 % de cambio, se añaden 30 €. Total: 102 € al año, un 0,51 % de una cartera de 20.000 €.</p>
<h2>Cómo interpretarlo</h2>
<ul>
<li>Si el coste por operación supera el 0,5 % del importe, te conviene hacer menos compras y más grandes, o buscar un bróker con mínimos más bajos.</li>
<li>La custodia pesa más cuanto mayor es la cartera; las comisiones por operación, cuanto más operas.</li>
<li>No incluye impuestos como la tasa a las transacciones financieras ni los gastos de los propios fondos o ETF.</li>
</ul>
""",
        "faq": [
            ("¿Qué es la comisión de custodia?", "Es lo que cobra el bróker por guardar tus valores. Se expresa como un porcentaje anual del valor de la cartera o como una cantidad fija por valor y mes. Muchos brókeres ya no la cobran."),
            ("¿Por qué importa la comisión mínima?", "Porque en operaciones pequeñas manda la mínima: con un mínimo de 3 €, una compra de 100 € cuesta un 3 %, mientras que una de 3.000 € solo un 0,1 %."),
            ("¿Cuenta el cambio de divisa aunque el bróker no lo llame comisión?", "Sí. Muchos aplican un margen sobre el tipo de cambio. Escribe ese margen en la comisión de cambio para ver su efecto real."),
        ],
        "relacionadas": ["comisiones-fondos-inversion", "cambio-divisa-comision", "ganancia-perdida-acciones", "precio-medio-acciones"],
    },
    {
        "slug": "depreciacion-activo",
        "titulo": "Calculadora de amortización de un bien (depreciación)",
        "titulo_seo": "Amortización lineal, degresiva y por suma de dígitos de un activo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la amortización de un bien año a año: cuota, amortización acumulada y valor neto contable con el método lineal, degresivo o de suma de dígitos.",
        "palabras": ["amortizacion lineal", "depreciacion de activos", "amortizacion degresiva", "suma de digitos amortizacion", "valor neto contable", "calcular amortizacion inmovilizado"],
        "intro": "Escribe lo que costó el bien, lo que valdrá al final de su vida útil y cuántos años lo usarás. Elige el método y el año que quieres ver.",
        "campos": [
            {"id": "coste", "etiqueta": "Precio de compra del bien", "valor": 12000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "res", "etiqueta": "Valor residual al final", "valor": 2000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "vida", "etiqueta": "Vida útil", "valor": 5, "min": 1, "max": 100, "paso": 1, "unidad": "años"},
            {"id": "met", "etiqueta": "Método", "tipo": "opciones", "valor": "lin",
             "opciones": [("lin", "Lineal (cuota constante)"), ("deg", "Degresivo (doble saldo decreciente)"), ("dig", "Suma de dígitos")]},
            {"id": "anio", "etiqueta": "Año que quieres ver", "valor": 1, "min": 1, "paso": 1},
        ],
        "calculo": r"""
var V = Number(v.coste), R = Number(v.res) || 0, n = Math.round(Number(v.vida)), k = Math.round(Number(v.anio)), m = String(v.met);
if (!(V > 0)) return "Escribe el precio de compra del bien.";
if (R < 0 || R >= V) return "El valor residual tiene que ser menor que el precio de compra.";
if (!(n >= 1 && n <= 100)) return "La vida útil tiene que estar entre 1 y 100 años.";
if (!(k >= 1 && k <= n)) return "El año tiene que estar entre 1 y " + n + ".";
var base = V - R, cuotas = [], vnc = V, sd = n * (n + 1) / 2;
for (var j = 1; j <= n; j++) {
  var q;
  if (m === "deg") q = j === n ? vnc - R : Math.max(Math.min(vnc * 2 / n, vnc - R), 0);
  else if (m === "dig") q = base * (n - j + 1) / sd;
  else q = base / n;
  cuotas.push(q); vnc -= q;
}
var acum = 0; for (var i = 0; i < k; i++) acum += cuotas[i];
return [
  ["Cuota de amortización del año " + k, cuotas[k - 1], "eur"],
  ["Amortización acumulada al final del año " + k, acum, "eur"],
  ["Valor neto contable al final del año " + k, V - acum, "eur"],
  ["Cuota del primer año", cuotas[0], "eur"],
  ["Cuota del último año", cuotas[n - 1], "eur"],
  ["Base amortizable (precio − residual)", base, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La <strong>base amortizable</strong> es el precio de compra menos el valor residual. Cada método la reparte de forma distinta entre los años de vida útil:</p>
<ul>
<li><strong>Lineal</strong>: la misma cuota cada año.<br><code class="formula">Cuota = (precio − residual) ÷ años</code></li>
<li><strong>Suma de dígitos</strong>: cuotas decrecientes. En el año k:<br><code class="formula">Cuota = (precio − residual) × (n − k + 1) ÷ (1 + 2 + … + n)</code></li>
<li><strong>Degresivo de doble saldo</strong>: cada año se amortiza 2/n del valor pendiente, sin bajar del residual; en el último año se amortiza lo que falte hasta el residual.</li>
</ul>
<h2>Ejemplo</h2>
<p>Un equipo de 12.000 € con 2.000 € de valor residual y 5 años de vida: con el método lineal, 2.000 € al año. Con suma de dígitos, el primer año 10.000 × 5/15 = 3.333,33 € y el último 666,67 €.</p>
<h2>Importante</h2>
<p>Este cálculo es contable y orientativo. A efectos fiscales, en España la amortización deducible tiene coeficientes máximos y periodos según las tablas de la normativa del Impuesto sobre Sociedades y del IRPF; consúltalas o pregunta a tu asesor antes de aplicar una cuota en tu declaración.</p>
""",
        "faq": [
            ("¿Qué método me conviene?", "El lineal es el más sencillo y el más usado. Los métodos decrecientes reflejan mejor los bienes que pierden mucho valor al principio, como los ordenadores o los coches."),
            ("¿Qué es el valor neto contable?", "Es lo que vale el bien en la contabilidad: el precio de compra menos toda la amortización acumulada hasta ese momento."),
            ("¿Y si no sé el valor residual?", "Pon 0. Es lo habitual cuando el bien no tendrá valor de venta al final de su vida útil."),
        ],
        "relacionadas": ["revalorizacion-vivienda", "periodo-de-recuperacion-inversion", "valor-actual-neto-van", "patrimonio-neto"],
    },
    {
        "slug": "presupuesto-diario-fin-de-mes",
        "titulo": "¿Cuánto puedo gastar al día hasta fin de mes?",
        "titulo_seo": "Calculadora de cuánto puedo gastar al día hasta final de mes",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto puedes gastar cada día hasta final de mes con el dinero que te queda, después de los pagos pendientes y lo que quieres ahorrar.",
        "palabras": ["cuanto puedo gastar al dia", "llegar a fin de mes", "presupuesto diario", "dinero al dia hasta fin de mes", "cuanto me queda al dia", "gasto diario"],
        "intro": "Escribe el dinero que tienes ahora, los pagos que aún te quedan este mes y lo que quieres apartar para ahorrar. Te decimos cuánto puedes gastar al día y a la semana.",
        "campos": [
            {"id": "dinero", "etiqueta": "Dinero que tienes ahora", "valor": 600, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "pagos", "etiqueta": "Pagos que aún te quedan este mes (recibos, alquiler…)", "valor": 150, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "ahorro", "etiqueta": "Lo que quieres ahorrar este mes", "valor": 50, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "hoy", "etiqueta": "Fecha de hoy", "tipo": "fecha", "valor": "hoy"},
            {"id": "inc", "etiqueta": "¿Cuenta el día de hoy?", "tipo": "opciones", "valor": "si",
             "opciones": [("si", "Sí, aún voy a gastar hoy"), ("no", "No, empiezo mañana")]},
        ],
        "calculo": r"""
var D = Number(v.dinero) || 0, P = Number(v.pagos) || 0, A = Number(v.ahorro) || 0;
if (!v.hoy) return "Escribe la fecha de hoy.";
var p = String(v.hoy).split("-"), y = +p[0], mo = +p[1], d = +p[2];
if (!(y > 0 && mo >= 1 && mo <= 12 && d >= 1)) return "La fecha no es válida.";
var ult = new Date(Date.UTC(y, mo, 0)).getUTCDate();
var dias = ult - d + (String(v.inc) === "no" ? 0 : 1);
if (dias <= 0) return "Hoy es el último día del mes: elige que cuente el día de hoy.";
var libre = D - P - A;
if (libre < 0) return "Te faltan " + (-libre).toLocaleString("es-ES", {minimumFractionDigits: 2, maximumFractionDigits: 2}) + " € para cubrir los pagos y el ahorro: no hay margen para gastos este mes.";
return [
  ["Puedes gastar al día", libre / dias, "eur"],
  ["Puedes gastar a la semana", libre / dias * Math.min(7, dias), "eur"],
  ["Dinero libre para gastar", libre, "eur"],
  ["Días que quedan", dias, "dias"],
  ["Último día del mes", ult + "/" + (mo < 10 ? "0" : "") + mo + "/" + y, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se aparta lo que ya está comprometido: los pagos que quedan este mes y lo que quieres ahorrar. Lo que sobra se reparte entre los días que faltan para acabar el mes.</p>
<code class="formula">Gasto diario = (dinero − pagos pendientes − ahorro) ÷ días que quedan</code>
<h2>Ejemplo</h2>
<p>Tienes 600 € el día 20 de un mes de 31 días. Te quedan 150 € de recibos y quieres ahorrar 50 €. Te quedan 400 € libres para 12 días (contando hoy): puedes gastar 33,33 € al día.</p>
<h2>Consejos</h2>
<ul>
<li>Vuelve a calcularlo cada pocos días: si un día gastas menos, el presupuesto de los siguientes sube.</li>
<li>Aparta el ahorro al principio, como si fuera un recibo más; así no depende de lo que sobre.</li>
<li>Si el resultado es muy bajo, revisa los gastos fijos del mes que viene con la calculadora de presupuesto mensual.</li>
</ul>
""",
        "faq": [
            ("¿Incluyo la compra del supermercado en los pagos pendientes?", "No, salvo que ya tengas un importe fijo apartado. La compra diaria es justo lo que tiene que salir del presupuesto diario."),
            ("¿Qué hago si me sale negativo?", "Significa que los pagos y el ahorro superan lo que tienes. Reduce el ahorro de este mes o busca qué pago se puede aplazar."),
            ("¿Y si cobro antes de fin de mes?", "Pon como fecha final la del cobro haciendo el cálculo a mano: divide el dinero libre entre los días que faltan para cobrar."),
        ],
        "relacionadas": ["presupuesto-mensual", "regla-50-30-20", "gastos-hormiga", "tasa-de-ahorro"],
    },
    {
        "slug": "cashback-anual",
        "titulo": "Calculadora de cashback al año",
        "titulo_seo": "Cuánto ahorro al año con el cashback de tarjetas y apps",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuánto te devuelven al año el cashback de tu tarjeta y de las apps de compras, con límites mensuales y cuota de la tarjeta, y si compensa.",
        "palabras": ["cashback anual", "cuanto ahorro con cashback", "tarjeta cashback compensa", "devolucion compras tarjeta", "cashback apps", "porcentaje cashback"],
        "intro": "Escribe cuánto pagas con la tarjeta al mes, el porcentaje de cashback y su límite, y lo que te devuelven las apps. Verás el ahorro neto al año descontando la cuota.",
        "campos": [
            {"id": "gasto", "etiqueta": "Gasto mensual con la tarjeta", "valor": 800, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "pct", "etiqueta": "Cashback de la tarjeta", "valor": 1, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "lim", "etiqueta": "Límite de cashback al mes (0 si no hay)", "valor": 0, "min": 0, "paso": 1, "unidad": "€"},
            {"id": "apps", "etiqueta": "Cashback de apps y webs al mes", "valor": 5, "min": 0, "paso": 1, "unidad": "€"},
            {"id": "bono", "etiqueta": "Bono de bienvenida (una vez)", "valor": 0, "min": 0, "paso": 5, "unidad": "€"},
            {"id": "cuota", "etiqueta": "Cuota anual de la tarjeta", "valor": 0, "min": 0, "paso": 1, "unidad": "€"},
        ],
        "calculo": r"""
var G = Number(v.gasto) || 0, p = (Number(v.pct) || 0) / 100, L = Number(v.lim) || 0;
var Ap = Number(v.apps) || 0, B = Number(v.bono) || 0, C = Number(v.cuota) || 0;
if (G < 0 || p < 0) return "El gasto y el porcentaje no pueden ser negativos.";
var mes = G * p; if (L > 0) mes = Math.min(mes, L);
var tarjeta = mes * 12, apps = Ap * 12, bruto = tarjeta + apps + B, neto = bruto - C;
var r = [
  ["Ahorro neto el primer año", neto, "eur"],
  ["Ahorro neto los años siguientes", tarjeta + apps - C, "eur"],
  ["Cashback de la tarjeta al año", tarjeta, "eur"],
  ["Cashback de apps al año", apps, "eur"],
  ["Cashback de la tarjeta al mes", mes, "eur"],
];
if (G > 0) r.push(["Devolución efectiva sobre lo que gastas", (tarjeta + apps - C) / (G * 12) * 100, "pct"]);
if (L > 0 && G * p > L) r.push(["Gasto a partir del cual llegas al límite", L / p, "eur"]);
if (p > 0 && C > 0) r.push(["Gasto mensual para cubrir la cuota", C / 12 / p, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El cashback de la tarjeta es un porcentaje de lo que pagas, normalmente con un tope mensual. Se suma lo que devuelven las apps y se resta la cuota anual de la tarjeta:</p>
<code class="formula">Cashback mensual = mín(gasto × %, límite)</code>
<code class="formula">Ahorro neto anual = cashback mensual × 12 + apps × 12 − cuota</code>
<h2>Ejemplo</h2>
<p>Con 800 € al mes y un 1 % sin límite, la tarjeta devuelve 8 € al mes: 96 € al año. Con 5 € al mes de apps, el total sube a 156 €. Si la tarjeta costara 40 € al año, el ahorro neto sería de 116 €.</p>
<h2>Para que compense de verdad</h2>
<ul>
<li>No gastes más por conseguir cashback: un 1 % de devolución no compensa una compra que no ibas a hacer.</li>
<li>Paga siempre el total de la tarjeta a fin de mes. Los intereses de una tarjeta revolving superan con mucho cualquier cashback.</li>
<li>Lee las condiciones: muchas tarjetas excluyen recibos, gasolina o transferencias del cashback.</li>
</ul>
""",
        "faq": [
            ("¿Compensa pagar cuota por una tarjeta con cashback?", "Solo si gastas lo suficiente. La calculadora te dice el gasto mensual mínimo para que el cashback cubra la cuota."),
            ("¿Qué pasa si supero el límite mensual?", "A partir del límite no te devuelven más. Si sueles superarlo, el porcentaje efectivo que recibes es menor que el anunciado."),
            ("¿El bono de bienvenida cuenta todos los años?", "No: solo se cobra una vez. Por eso la calculadora separa el primer año de los siguientes."),
        ],
        "relacionadas": ["gastos-hormiga", "ahorro-por-redondeo", "presupuesto-mensual", "deuda-tarjeta"],
    },
    {
        "slug": "tir-inversion",
        "titulo": "Calculadora de TIR con fechas (flujos irregulares)",
        "titulo_seo": "Calculadora de TIR con fechas: rentabilidad anual de aportaciones y retiradas irregulares (TIR.NO.PER)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la TIR anual de una inversión con aportaciones y cobros en fechas irregulares, como la función TIR.NO.PER (XIRR) de Excel.",
        "palabras": ["tir con fechas", "xirr", "tir no per", "tir flujos irregulares", "rentabilidad anualizada aportaciones", "tasa interna de retorno fechas", "rentabilidad real cartera aportaciones"],
        "intro": "Escribe cada movimiento con su fecha y su importe: lo que pones, en negativo, y lo que recibes o vale la inversión al final, en positivo. Separa los movimientos con punto y coma.",
        "campos": [
            {"id": "mov", "etiqueta": "Movimientos (fecha importe; fecha importe…)", "tipo": "texto", "valor": "01/01/2024 -10000; 01/07/2024 -5000; 31/12/2025 17500",
             "ejemplo": "Por ejemplo: 01/01/2024 -10000; 01/07/2024 -5000; 31/12/2025 17500"},
        ],
        "calculo": r"""
var partes = String(v.mov || "").split(/;|\n/), M = [];
for (var i = 0; i < partes.length; i++) {
  var s = partes[i].trim(); if (s === "") continue;
  var m = s.match(/^(\d{1,2})[\/\-.](\d{1,2})[\/\-.](\d{4})\s+(.+)$/) || s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})\s+(.+)$/);
  if (!m) return "No entiendo «" + s + "». Escribe la fecha (dd/mm/aaaa), un espacio y el importe.";
  var dd, mm, yy;
  if (m[1].length === 4) { yy = +m[1]; mm = +m[2]; dd = +m[3]; } else { dd = +m[1]; mm = +m[2]; yy = +m[3]; }
  var t = m[4].replace(/€/g, "").replace(/\s/g, "");
  if (/^[-+]?\d{1,3}(\.\d{3})+(,\d+)?$/.test(t)) t = t.replace(/\./g, "");
  var x = Number(t.replace(",", "."));
  var f = Date.UTC(yy, mm - 1, dd);
  if (!isFinite(x) || !(mm >= 1 && mm <= 12 && dd >= 1 && dd <= 31)) return "Revisa el movimiento «" + s + "».";
  M.push([f, x]);
}
if (M.length < 2) return "Escribe al menos dos movimientos.";
M.sort(function (a, b) { return a[0] - b[0]; });
var neg = 0, pos = 0;
M.forEach(function (z) { if (z[1] < 0) neg -= z[1]; else pos += z[1]; });
if (neg === 0 || pos === 0) return "Hace falta al menos un importe negativo (lo que pones) y uno positivo (lo que recibes).";
var d0 = M[0][0], dias = (M[M.length - 1][0] - d0) / 86400000;
if (dias <= 0) return "Los movimientos tienen que tener fechas distintas.";
function vn(r) { return M.reduce(function (a, z) { return a + z[1] / Math.pow(1 + r, (z[0] - d0) / 86400000 / 365); }, 0); }
var lo = -0.9999, hi = 10;
while (vn(lo) * vn(hi) > 0 && hi < 1e6) hi *= 10;
if (vn(lo) * vn(hi) > 0) return "No se encuentra una TIR con estos movimientos.";
for (var it = 0; it < 300; it++) { var mid = (lo + hi) / 2; if (vn(lo) * vn(mid) <= 0) hi = mid; else lo = mid; }
var tir = (lo + hi) / 2;
return [
  ["TIR anual", tir * 100, "pct"],
  ["Ganancia neta", pos - neg, "eur"],
  ["Total aportado", neg, "eur"],
  ["Total recibido", pos, "eur"],
  ["Plazo del primer al último movimiento", dias / 365, "anios"],
  ["Ganancia sobre lo aportado (sin anualizar)", (pos - neg) / neg * 100, "pct"],
];
""",
        "explicacion": """
<h2>Qué es la TIR con fechas</h2>
<p>La TIR (tasa interna de rentabilidad) es la rentabilidad anual que hace que todos los movimientos, llevados a la misma fecha, sumen cero. Cuando las aportaciones y los cobros no llegan a intervalos regulares, cada uno se descuenta por los días exactos que han pasado. Es lo que hace la función TIR.NO.PER de Excel (XIRR en inglés).</p>
<code class="formula">Σ importe ÷ (1 + TIR)<sup>(días desde el primer movimiento ÷ 365)</sup> = 0</code>
<h2>Ejemplo</h2>
<p>Inviertes 10.000 € el 1/1/2024 y otros 5.000 € el 1/7/2024. El 31/12/2025 la inversión vale 17.500 €. Has ganado 2.500 € (un 16,7 % sobre lo aportado), pero el dinero no ha estado invertido todo el tiempo: la TIR anual es de alrededor del 8,8 %.</p>
<h2>Cómo usarla con tu cartera</h2>
<ul>
<li>Cada aportación va en negativo con su fecha; cada retirada o dividendo cobrado, en positivo.</li>
<li>Para saber cómo vas, añade al final el valor actual de la cartera con la fecha de hoy, en positivo.</li>
<li>Así comparas tu rentabilidad real con la de un fondo o un índice, aunque hayas ido aportando a ratos.</li>
</ul>
""",
        "faq": [
            ("¿En qué se diferencia de la TIR normal?", "La TIR normal supone que los flujos llegan a intervalos iguales (por ejemplo, uno al año). La TIR con fechas usa los días reales entre movimientos, así que sirve para aportaciones irregulares."),
            ("¿Por qué la TIR es menor que lo que he ganado?", "Porque está anualizada. Si has ganado un 16 % en casi dos años, la rentabilidad por año es menor que ese 16 %."),
            ("¿Qué formato de fecha uso?", "Día/mes/año (31/12/2025) o año-mes-día (2025-12-31), seguido de un espacio y el importe. Separa los movimientos con punto y coma."),
        ],
        "relacionadas": ["valor-actual-neto-van", "crecimiento-anual-cagr", "rentabilidad-inversion", "aportaciones-periodicas-dca"],
    },
    {
        "slug": "yield-on-cost",
        "titulo": "Calculadora de yield on cost (rentabilidad sobre el precio de compra)",
        "titulo_seo": "Yield on cost: rentabilidad por dividendo sobre tu precio de compra",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el yield on cost de tus acciones: el dividendo anual dividido entre lo que pagaste, y cómo crecerá si la empresa sube el dividendo.",
        "palabras": ["yield on cost", "rentabilidad por dividendo sobre coste", "yoc acciones", "rentabilidad dividendo precio compra", "crecimiento dividendo", "dividend growth"],
        "intro": "Escribe tu precio medio de compra, cuántas acciones tienes, el dividendo anual por acción y el precio actual. Si quieres, añade cuánto crece el dividendo cada año.",
        "campos": [
            {"id": "compra", "etiqueta": "Precio medio de compra por acción", "valor": 20, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "acc", "etiqueta": "Número de acciones", "valor": 500, "min": 0, "paso": 1},
            {"id": "div", "etiqueta": "Dividendo anual por acción (bruto)", "valor": 1.2, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "precio", "etiqueta": "Precio actual de la acción", "valor": 30, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "g", "etiqueta": "Crecimiento anual del dividendo", "valor": 5, "min": -100, "paso": "any", "unidad": "%"},
            {"id": "n", "etiqueta": "Dentro de cuántos años", "valor": 10, "min": 0, "max": 100, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var C = Number(v.compra), N = Number(v.acc) || 0, D = Number(v.div) || 0, P = Number(v.precio) || 0;
var g = (Number(v.g) || 0) / 100, n = Math.round(Number(v.n) || 0);
if (!(C > 0)) return "Escribe el precio medio de compra.";
if (g < -1) return "El crecimiento no puede ser menor que −100 %.";
var Dn = D * Math.pow(1 + g, n);
var r = [
  ["Yield on cost actual", D / C * 100, "pct"],
  ["Dividendos brutos al año", D * N, "eur"],
];
if (P > 0) r.push(["Rentabilidad por dividendo al precio actual", D / P * 100, "pct"]);
r.push(["Yield on cost dentro de " + n + " años", Dn / C * 100, "pct"]);
r.push(["Dividendo por acción dentro de " + n + " años", Dn, "eur"]);
r.push(["Dividendos brutos al año dentro de " + n + " años", Dn * N, "eur"]);
r.push(["Dinero invertido", C * N, "eur"]);
return r;
""",
        "explicacion": """
<h2>Qué es el yield on cost</h2>
<p>La rentabilidad por dividendo normal divide el dividendo entre el precio de hoy. El <strong>yield on cost</strong> (YOC) lo divide entre lo que tú pagaste. Si la empresa sube el dividendo con los años, tu YOC crece aunque no compres más acciones.</p>
<code class="formula">Yield on cost = dividendo anual por acción ÷ precio medio de compra</code>
<code class="formula">Dividendo dentro de n años = dividendo actual × (1 + crecimiento)<sup>n</sup></code>
<h2>Ejemplo</h2>
<p>Compraste a 20 € y la acción paga 1,20 € al año: tu YOC es del 6 %, aunque al precio actual de 30 € la rentabilidad por dividendo sea del 4 %. Si el dividendo sube un 5 % al año, dentro de 10 años será de 1,95 € y tu YOC, del 9,8 %.</p>
<h2>Cuidado al interpretarlo</h2>
<ul>
<li>El YOC mide lo bien que compraste, no si la acción es buena compra hoy: para decidir, mira la rentabilidad al precio actual.</li>
<li>El crecimiento del dividendo no está garantizado; las empresas pueden recortarlo.</li>
<li>Los importes son brutos: Hacienda retiene una parte de cada dividendo.</li>
</ul>
""",
        "faq": [
            ("¿Un yield on cost alto significa que debo comprar más?", "No. Solo dice que compraste barato respecto al dividendo actual. Si compras hoy, tu rentabilidad será la del precio actual."),
            ("¿Qué precio de compra uso si compré varias veces?", "El precio medio ponderado de todas las compras. Puedes calcularlo con la calculadora de precio medio de acciones."),
            ("¿Incluyo las comisiones en el precio de compra?", "Sí, si quieres ser exacto: suma las comisiones al coste total y divide entre el número de acciones."),
        ],
        "relacionadas": ["dividendos", "dividendos-reinvertidos", "precio-medio-acciones", "dividendos-necesarios-vivir"],
    },
    {
        "slug": "regla-del-4-por-ciento",
        "titulo": "Calculadora de la regla del 4 %",
        "titulo_seo": "Regla del 4 %: cuánto puedo retirar al año de mis ahorros con la inflación",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Simula la regla del 4 %: retiras un porcentaje del capital el primer año, lo subes con la inflación cada año y ves si el dinero aguanta el plazo.",
        "palabras": ["regla del 4", "regla del 4 por ciento", "tasa de retiro segura", "cuanto retirar jubilacion", "retirada segura fire", "safe withdrawal rate"],
        "intro": "Escribe tu capital, el porcentaje que retirarás el primer año, la inflación y la rentabilidad que esperas. Verás cuánto retiras cada año y cuánto te queda al final.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital invertido al empezar", "valor": 500000, "min": 0, "paso": 1000, "unidad": "€"},
            {"id": "tasa", "etiqueta": "Retirada del primer año", "valor": 4, "min": 0, "max": 100, "paso": 0.1, "unidad": "%"},
            {"id": "inf", "etiqueta": "Inflación anual", "valor": 2, "paso": 0.1, "unidad": "%"},
            {"id": "rent", "etiqueta": "Rentabilidad anual de la cartera", "valor": 5, "paso": 0.1, "unidad": "%"},
            {"id": "anios", "etiqueta": "Años que quieres que dure", "valor": 30, "min": 1, "max": 100, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var K = Number(v.cap), t = (Number(v.tasa) || 0) / 100, f = (Number(v.inf) || 0) / 100, r = (Number(v.rent) || 0) / 100, N = Math.round(Number(v.anios));
if (!(K > 0)) return "Escribe el capital invertido.";
if (!(N >= 1 && N <= 100)) return "Los años tienen que estar entre 1 y 100.";
if (f <= -1 || r <= -1) return "La inflación y la rentabilidad tienen que ser mayores que −100 %.";
var W0 = K * t, c = K, w = W0, dura = null, total = 0;
for (var a = 1; a <= N; a++) {
  w = W0 * Math.pow(1 + f, a - 1);
  if (c < w) { total += c; c = 0; dura = a - 1; break; }
  c = (c - w) * (1 + r); total += w;
}
var res = [
  ["Retirada del primer año", W0, "eur"],
  ["Retirada al mes el primer año", W0 / 12, "eur"],
  ["Retirada del último año (año " + N + ")", W0 * Math.pow(1 + f, N - 1), "eur"],
];
if (dura === null) {
  res.push(["Capital al final del año " + N, c, "eur"]);
  res.push(["Capital final en euros de hoy", c / Math.pow(1 + f, N), "eur"]);
  res.push(["¿Aguanta el plazo?", "Sí, el dinero dura los " + N + " años", "texto"]);
} else {
  res.push(["¿Aguanta el plazo?", "No: se acaba durante el año " + (dura + 1), "texto"]);
  res.push(["Años completos que dura", dura, "anios"]);
}
res.push(["Total retirado", total, "eur"]);
return res;
""",
        "explicacion": """
<h2>Qué es la regla del 4 %</h2>
<p>Es una regla práctica para la jubilación o la independencia financiera: el primer año retiras el 4 % de tu cartera y, cada año siguiente, la misma cantidad subida con la inflación, sin mirar cómo va el mercado. Viene de estudios con datos históricos de bolsa y bonos de EE. UU. (el más conocido, el de William Bengen en 1994), en los que esa retirada aguantó al menos 30 años en casi todos los periodos.</p>
<h2>Cómo se calcula</h2>
<code class="formula">Retirada del año a = capital inicial × % × (1 + inflación)<sup>a − 1</sup></code>
<code class="formula">Capital al final del año = (capital − retirada) × (1 + rentabilidad)</code>
<p>La calculadora retira al principio de cada año y aplica después la rentabilidad. Usa una rentabilidad constante, así que no recoge el riesgo de que los peores años lleguen justo al principio.</p>
<h2>Ejemplo</h2>
<p>Con 500.000 €, el 4 % son 20.000 € el primer año (1.666,67 € al mes). Con una inflación del 2 %, el año 30 retirarás unos 35.500 €. Si la cartera rinde un 5 % al año, el dinero aguanta y todavía queda capital al final.</p>
<h2>Cómo interpretarlo</h2>
<ul>
<li>Si te sale muy justo, prueba con un 3 % o un 3,5 %: da mucho más margen.</li>
<li>Los estudios usan rentabilidades de EE. UU. y plazos de 30 años; para jubilaciones más largas suele recomendarse una tasa menor.</li>
<li>No tiene en cuenta impuestos ni comisiones, que reducen lo que puedes gastar.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto capital necesito con la regla del 4 %?", "Multiplica tu gasto anual por 25 (que es 1 ÷ 0,04). Para gastar 20.000 € al año necesitarías 500.000 €."),
            ("¿Es segura la regla del 4 %?", "No hay garantías. Funcionó en la mayoría de los periodos históricos de EE. UU., pero con rentabilidades futuras más bajas o plazos más largos puede quedarse corta."),
            ("¿Por qué se sube la retirada con la inflación?", "Para mantener el mismo poder de compra cada año. Si retiraras siempre la misma cantidad, cada año podrías comprar menos cosas."),
        ],
        "relacionadas": ["independencia-financiera", "cuanto-me-dura-mi-ahorro", "retiro-mensual-capital", "coast-fire"],
    },
    {
        "slug": "fondo-indexado-vs-gestionado",
        "titulo": "Fondo indexado o de gestión activa: diferencia por comisiones",
        "titulo_seo": "Fondo indexado vs fondo de gestión activa: cuánto pierdes por las comisiones a largo plazo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Compara un fondo indexado con uno de gestión activa: cuánto dinero tendrás con cada uno según sus comisiones y cuánto tendría que batir el gestor al mercado.",
        "palabras": ["fondo indexado vs gestion activa", "fondo indexado o gestionado", "comparar comisiones fondos", "ter fondo indexado", "diferencia comisiones fondos largo plazo", "indexado vs activo"],
        "intro": "Escribe lo que inviertes, la rentabilidad del mercado y la comisión total (TER) de cada fondo. Si crees que el gestor batirá al mercado, pon cuánto en «rentabilidad extra del gestor».",
        "campos": [
            {"id": "ini", "etiqueta": "Inversión inicial", "valor": 10000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "ap", "etiqueta": "Aportación mensual", "valor": 200, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "mer", "etiqueta": "Rentabilidad anual del mercado (antes de comisiones)", "valor": 7, "paso": 0.1, "unidad": "%"},
            {"id": "ti", "etiqueta": "Comisión anual del fondo indexado (TER)", "valor": 0.2, "min": 0, "paso": 0.01, "unidad": "%"},
            {"id": "tg", "etiqueta": "Comisión anual del fondo de gestión activa (TER)", "valor": 1.6, "min": 0, "paso": 0.01, "unidad": "%"},
            {"id": "alfa", "etiqueta": "Rentabilidad extra del gestor antes de comisiones", "valor": 0, "paso": 0.1, "unidad": "%"},
            {"id": "anios", "etiqueta": "Plazo", "valor": 25, "min": 1, "max": 80, "paso": 1, "unidad": "años"},
        ],
        "calculo": r"""
var I = Number(v.ini) || 0, A = Number(v.ap) || 0, R = (Number(v.mer) || 0) / 100;
var Ti = (Number(v.ti) || 0) / 100, Tg = (Number(v.tg) || 0) / 100, Al = (Number(v.alfa) || 0) / 100, N = Math.round(Number(v.anios));
if (!(N >= 1 && N <= 80)) return "El plazo tiene que estar entre 1 y 80 años.";
if (I <= 0 && A <= 0) return "Escribe la inversión inicial o la aportación mensual.";
function fin(anual) {
  if (anual <= -1) return 0;
  var i = Math.pow(1 + anual, 1 / 12) - 1, m = N * 12, f = Math.pow(1 + i, m);
  return i === 0 ? I + A * m : I * f + A * (f - 1) / i;
}
var ri = R - Ti, rg = R + Al - Tg, Fi = fin(ri), Fg = fin(rg), ap = I + A * N * 12;
return [
  ["Diferencia a favor del indexado", Fi - Fg, "eur"],
  ["Capital final con el fondo indexado", Fi, "eur"],
  ["Capital final con el fondo de gestión activa", Fg, "eur"],
  ["Total aportado", ap, "eur"],
  ["Rentabilidad neta anual del indexado", ri * 100, "pct"],
  ["Rentabilidad neta anual del gestionado", rg * 100, "pct"],
  ["Lo que el gestor tiene que batir al mercado para empatar", (Tg - Ti) * 100, "pct"],
  ["Capital final perdido con el gestionado", Fi > 0 ? (Fi - Fg) / Fi * 100 : 0, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las comisiones de un fondo se descuentan cada año de su rentabilidad. Por eso, la rentabilidad neta de cada fondo es:</p>
<code class="formula">Indexado: mercado − TER del indexado</code>
<code class="formula">Gestión activa: mercado + rentabilidad extra del gestor − TER del gestionado</code>
<p>Con cada rentabilidad neta se calcula el interés compuesto de la inversión inicial y de las aportaciones mensuales durante el plazo. La diferencia entre los dos capitales finales es lo que te cuestan las comisiones (o lo que ganas si el gestor bate al mercado lo suficiente).</p>
<h2>Ejemplo</h2>
<p>Con 10.000 € iniciales, 200 € al mes, un mercado al 7 % y 25 años, el indexado con un 0,2 % de comisión deja unos 203.800 €. El gestionado con un 1,6 % y sin batir al mercado se queda en unos 161.300 €: unos 42.500 € menos por 1,4 puntos de comisión al año.</p>
<h2>Cómo interpretarlo</h2>
<ul>
<li>Para empatar, el gestor tiene que ganar al mercado, cada año, al menos la diferencia de comisiones.</li>
<li>Los estudios de largo plazo, como los informes SPIVA de S&amp;P, muestran que la mayoría de los fondos de gestión activa no consiguen batir a su índice durante 10 o 15 años.</li>
<li>El TER no incluye todos los costes: los gastos de compraventa dentro del fondo suelen ser mayores en la gestión activa.</li>
</ul>
""",
        "faq": [
            ("¿Qué es el TER?", "Son los gastos corrientes anuales del fondo: la comisión de gestión, la de depósito y otros gastos. Viene en el documento de datos fundamentales (DFI) del fondo."),
            ("¿Un fondo de gestión activa nunca compensa?", "Puede compensar si el gestor bate al mercado de forma sostenida por más de la diferencia de comisiones. Pon esa rentabilidad extra en la calculadora para ver el efecto."),
            ("¿Cambiar de un fondo a otro tributa?", "En España, los traspasos entre fondos de inversión no tributan si cumplen los requisitos de la ley del IRPF. Los ETF, en cambio, no tienen esa ventaja."),
        ],
        "relacionadas": ["comisiones-fondos-inversion", "interes-compuesto", "coste-broker-anual", "aportaciones-periodicas-dca"],
    },
    {
        "slug": "valor-futuro-renta",
        "titulo": "Calculadora del valor futuro de una renta",
        "titulo_seo": "Valor futuro y valor actual de una renta: prepagable o pospagable",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el valor futuro y el valor actual de una serie de pagos iguales (renta), prepagable o pospagable, mensual, trimestral o anual.",
        "palabras": ["valor futuro renta", "renta prepagable", "renta pospagable", "valor final renta", "anualidad valor futuro", "valor actual renta", "matematicas financieras rentas"],
        "intro": "Escribe el importe de cada pago, el tipo de interés nominal anual, los años y la frecuencia. Elige si los pagos son al principio (prepagable) o al final (pospagable) de cada periodo.",
        "campos": [
            {"id": "c", "etiqueta": "Importe de cada pago", "valor": 100, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "tin", "etiqueta": "Tipo de interés nominal anual (TIN)", "valor": 4, "paso": "any", "unidad": "%"},
            {"id": "anios", "etiqueta": "Duración", "valor": 10, "min": 0, "max": 100, "paso": "any", "unidad": "años"},
            {"id": "frec", "etiqueta": "Frecuencia de los pagos", "tipo": "opciones", "valor": 12,
             "opciones": [(12, "Mensual"), (4, "Trimestral"), (2, "Semestral"), (1, "Anual")]},
            {"id": "tipo", "etiqueta": "Momento del pago", "tipo": "opciones", "valor": "pos",
             "opciones": [("pos", "Pospagable: al final de cada periodo"), ("pre", "Prepagable: al principio de cada periodo")]},
            {"id": "k", "etiqueta": "Capital inicial (opcional)", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var C = Number(v.c) || 0, m = Number(v.frec) || 12, i = (Number(v.tin) || 0) / 100 / m;
var n = Math.round((Number(v.anios) || 0) * m), K = Number(v.k) || 0, pre = String(v.tipo) === "pre";
if (!(n >= 1)) return "La duración tiene que dar al menos un pago.";
if (i <= -1) return "El tipo de interés no es válido.";
var f = Math.pow(1 + i, n), adj = pre ? 1 + i : 1;
var sn = i === 0 ? n : (f - 1) / i, an = i === 0 ? n : (1 - 1 / f) / i;
var VF = C * sn * adj + K * f, VA = C * an * adj + K;
var ap = C * n + K;
return [
  ["Valor futuro", VF, "eur"],
  ["Total aportado", ap, "eur"],
  ["Intereses ganados", VF - ap, "eur"],
  ["Valor actual de la renta", VA, "eur"],
  ["Número de pagos", n, "int"],
  ["Tipo de interés por periodo", i * 100, "pct"],
];
""",
        "explicacion": """
<h2>Fórmulas</h2>
<p>Una renta es una serie de pagos iguales a intervalos regulares. Con un interés por periodo i (TIN ÷ pagos al año) y n pagos:</p>
<code class="formula">Valor futuro pospagable = C × ((1 + i)<sup>n</sup> − 1) ÷ i</code>
<code class="formula">Valor actual pospagable = C × (1 − (1 + i)<sup>−n</sup>) ÷ i</code>
<p>Si la renta es <strong>prepagable</strong> (cada pago se hace al principio del periodo), cada pago gana un periodo más de intereses: los dos valores se multiplican por (1 + i). Si añades un capital inicial, su valor futuro es capital × (1 + i)<sup>n</sup>.</p>
<h2>Ejemplo</h2>
<p>100 € al mes durante 10 años al 4 % nominal (0,333 % al mes), pagando a final de mes: 120 pagos, 12.000 € aportados y un valor futuro de 14.725 €. Si pagas a principio de mes, el valor futuro sube a unos 14.774 €.</p>
<h2>Para qué sirve</h2>
<ul>
<li>El valor futuro te dice cuánto tendrás al final ahorrando una cantidad fija.</li>
<li>El valor actual te dice cuánto vale hoy esa serie de pagos; es la base para calcular préstamos y pensiones.</li>
</ul>
""",
        "faq": [
            ("¿Qué diferencia hay entre prepagable y pospagable?", "En la pospagable cada pago llega al final del periodo (como la cuota de un préstamo); en la prepagable, al principio (como un alquiler o un ahorro que haces nada más cobrar)."),
            ("¿Por qué uso el TIN y no la TAE?", "Porque el interés por periodo se obtiene dividiendo el TIN entre el número de pagos al año. La TAE ya incluye el efecto de la capitalización."),
            ("¿Es lo mismo que el interés compuesto con aportaciones?", "Sí, es la misma idea expresada con las fórmulas de las rentas financieras, que permite elegir la frecuencia y el momento del pago."),
        ],
        "relacionadas": ["interes-compuesto", "valor-presente", "renta-perpetua", "ahorro-objetivo"],
    },
    {
        "slug": "valoracion-gordon-dividendos",
        "titulo": "Valor de una acción por sus dividendos (modelo de Gordon)",
        "titulo_seo": "Modelo de Gordon: valor de una acción según sus dividendos y su crecimiento",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el valor teórico de una acción con el modelo de Gordon a partir del dividendo, su crecimiento y la rentabilidad que exiges.",
        "palabras": ["modelo de gordon", "gordon shapiro", "valor accion dividendos", "modelo de descuento de dividendos", "ddm calculadora", "precio justo accion dividendo"],
        "intro": "Escribe el dividendo anual por acción, cuánto crecerá cada año, la rentabilidad que exiges y el precio actual. Verás el valor teórico de la acción y si cotiza por encima o por debajo.",
        "campos": [
            {"id": "D", "etiqueta": "Dividendo anual por acción (último pagado)", "valor": 2, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "g", "etiqueta": "Crecimiento anual del dividendo", "valor": 4, "unidad": "%", "paso": 0.1},
            {"id": "k", "etiqueta": "Rentabilidad que exiges", "valor": 8, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "P", "etiqueta": "Precio actual de la acción", "valor": 45, "unidad": "€", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var D = Number(v.D), g = (Number(v.g) || 0) / 100, k = (Number(v.k) || 0) / 100, P = Number(v.P) || 0;
if (!(D > 0)) return "Escribe el dividendo.";
if (!(k > g)) return "La rentabilidad exigida tiene que ser mayor que el crecimiento del dividendo; si no, el modelo no sirve.";
var D1 = D * (1 + g), V = D1 / (k - g);
var r = [
  ["Valor teórico de la acción", V, "eur"],
  ["Dividendo del próximo año", D1, "eur"],
];
if (P > 0) {
  r.push(["Diferencia con el precio actual", V - P, "eur"]);
  r.push(["Margen de seguridad", (V - P) / V * 100, "pct"]);
  r.push(["Rentabilidad por dividendo al precio actual", D1 / P * 100, "pct"]);
  r.push(["Rentabilidad esperada al precio actual (dividendo + crecimiento)", (D1 / P + g) * 100, "pct"]);
  r.push(["Veredicto", V > P ? "Cotiza por debajo de su valor teórico" : (V < P ? "Cotiza por encima de su valor teórico" : "Cotiza en su valor teórico"), "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>modelo de Gordon</strong> (o de Gordon-Shapiro) supone que el valor de una acción es lo que valen hoy todos sus dividendos futuros, si crecen siempre al mismo ritmo:</p>
<code class="formula">valor = D × (1 + g) ÷ (k − g)</code>
<p>donde D es el último dividendo anual, g su crecimiento anual y k la rentabilidad que exiges a la inversión. Al revés, con el precio actual se obtiene la rentabilidad que esperas: dividendo del próximo año ÷ precio + g.</p>
<h2>Ejemplo</h2>
<p>Una acción que paga 2 € al año, con dividendos que crecen un 4 % y una rentabilidad exigida del 8 %: el valor teórico es 2,08 ÷ 0,04 = <strong>52 €</strong>. Si cotiza a 45 €, tiene un margen de seguridad del 13,5 % y una rentabilidad esperada del 8,6 %.</p>
<h2>Ten en cuenta</h2>
<p>El resultado es muy sensible a la diferencia entre k y g: un punto más de crecimiento puede disparar el valor. Sirve para empresas maduras con dividendos estables (eléctricas, utilities, grandes consumo), no para empresas que no pagan dividendo o crecen muy rápido.</p>
""",
        "faq": [
            ("¿Qué rentabilidad exigida pongo?", "La que quieras obtener por el riesgo de esa acción. Muchos inversores usan entre un 7 % y un 10 % para acciones grandes y estables."),
            ("¿Por qué no funciona si el crecimiento es mayor que la rentabilidad exigida?", "Porque los dividendos crecerían más deprisa de lo que se descuentan y el valor sería infinito. El modelo solo vale para crecimientos moderados y sostenibles."),
            ("¿Qué crecimiento del dividendo pongo?", "Uno que la empresa pueda mantener muchos años. Se suele mirar el crecimiento medio de los últimos 5 o 10 años y no pasar del crecimiento de la economía a largo plazo."),
        ],
        "relacionadas": ["valoracion-dcf", "valor-intrinseco-graham", "dividendos", "yield-on-cost"],
    },
    {
        "slug": "apr-a-apy",
        "titulo": "APR a APY: interés nominal a rentabilidad anual",
        "titulo_seo": "APR a APY (y al revés): rentabilidad anual con interés compuesto",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Convierte el APR (interés nominal) en APY (rentabilidad anual efectiva) según la capitalización, y al revés. Útil para staking, cuentas y depósitos.",
        "palabras": ["apr a apy", "apy a apr", "apr vs apy", "apy staking", "tin a tae", "rentabilidad anual efectiva"],
        "intro": "Elige qué conviertes, escribe el porcentaje y cada cuánto se capitalizan los intereses. Verás el equivalente y lo que ganarías con un capital.",
        "campos": [
            {"id": "dir", "etiqueta": "Qué quieres convertir", "tipo": "opciones", "valor": "apr", "opciones": [("apr", "APR (nominal) a APY (efectiva)"), ("apy", "APY (efectiva) a APR (nominal)")]},
            {"id": "x", "etiqueta": "Porcentaje", "valor": 10, "unidad": "%", "min": 0, "paso": 0.1, "segun": {"dir": {"apr": "APR (interés nominal anual)", "apy": "APY (rentabilidad anual efectiva)"}}},
            {"id": "m", "etiqueta": "Capitalización", "tipo": "opciones", "valor": 365, "opciones": [(365, "Diaria"), (52, "Semanal"), (12, "Mensual"), (4, "Trimestral"), (1, "Anual"), (8760, "Cada hora")]},
            {"id": "C", "etiqueta": "Capital (opcional)", "valor": 1000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var x = (Number(v.x) || 0) / 100, m = Number(v.m) || 365, C = Number(v.C) || 0;
if (!(x >= 0)) return "Escribe el porcentaje.";
var apr, apy;
if (v.dir === "apy") { apy = x; apr = m * (Math.pow(1 + apy, 1 / m) - 1); }
else { apr = x; apy = Math.pow(1 + apr / m, m) - 1; }
var r = [
  [v.dir === "apy" ? "APR equivalente" : "APY equivalente", (v.dir === "apy" ? apr : apy) * 100, "pct"],
  ["Diferencia entre APY y APR", (apy - apr) * 100, "pct"],
  ["Interés de cada periodo de capitalización", apr / m * 100, "pct"],
];
if (C > 0) {
  r.push(["Ganancia en un año con capitalización", C * apy, "eur"]);
  r.push(["Ganancia en un año sin capitalizar (APR)", C * apr, "eur"]);
  r.push(["Capital al cabo de un año", C * (1 + apy), "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>APR</strong> (<em>annual percentage rate</em>) es el interés nominal anual, sin contar que los intereses generan más intereses. El <strong>APY</strong> (<em>annual percentage yield</em>) es la rentabilidad real en un año cuando los intereses se capitalizan m veces:</p>
<code class="formula">APY = (1 + APR ÷ m)<sup>m</sup> − 1 · APR = m × ((1 + APY)<sup>1/m</sup> − 1)</code>
<p>En España se usan los equivalentes TIN (nominal) y TAE (efectiva).</p>
<h2>Ejemplo</h2>
<p>Un 10 % de APR con capitalización diaria equivale a un <strong>10,52 % de APY</strong>: 1.000 € se convierten en 1.105,16 € en un año, frente a 1.100 € sin capitalizar.</p>
<h2>Ten en cuenta</h2>
<p>En el <em>staking</em> de criptomonedas y en las plataformas de inversión el APY supone que reinviertes las recompensas cada periodo y que el porcentaje no cambia. Si no reinviertes, ganas el APR. Además, en criptomonedas la rentabilidad se cobra en la propia moneda, cuyo precio puede variar.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre APR y APY?", "El APR no tiene en cuenta el interés compuesto; el APY sí. Con capitalización anual son iguales; cuanto más frecuente es la capitalización, más supera el APY al APR."),
            ("¿Es lo mismo que TIN y TAE?", "Sí, en esencia: el TIN equivale al APR y la TAE al APY. La TAE española además incluye comisiones."),
            ("¿Por qué un exchange anuncia el APY?", "Porque sale más alto. Para comparar ofertas, pasa todas a la misma medida."),
        ],
        "relacionadas": ["capitalizacion-diaria-mensual-anual", "interes-anual-a-mensual", "interes-compuesto", "ganancia-criptomonedas"],
    },
    {
        "slug": "payout-ratio-dividendos",
        "titulo": "Payout: ¿es sostenible el dividendo?",
        "titulo_seo": "Payout ratio: porcentaje del beneficio que se reparte en dividendos y si es sostenible",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el payout de una acción, la cobertura del dividendo con el beneficio y el flujo de caja libre, y la rentabilidad por dividendo, con veredicto.",
        "palabras": ["payout ratio", "payout dividendo", "calcular payout", "cobertura del dividendo", "dividendo sostenible", "payout flujo de caja libre"],
        "intro": "Escribe el dividendo por acción, el beneficio por acción, el flujo de caja libre por acción y el precio. Verás qué parte del beneficio se reparte y si el dividendo parece sostenible.",
        "campos": [
            {"id": "D", "etiqueta": "Dividendo anual por acción", "valor": 1.2, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "B", "etiqueta": "Beneficio por acción (BPA)", "valor": 2, "unidad": "€", "paso": 0.05},
            {"id": "F", "etiqueta": "Flujo de caja libre por acción (0 si no lo sabes)", "valor": 1.6, "unidad": "€", "paso": 0.05},
            {"id": "P", "etiqueta": "Precio de la acción", "valor": 30, "unidad": "€", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var D = Number(v.D), B = Number(v.B), F = Number(v.F) || 0, P = Number(v.P) || 0;
if (!(D > 0)) return "Escribe el dividendo por acción.";
if (!isFinite(B)) return "Escribe el beneficio por acción.";
var r = [];
if (B > 0) {
  var po = D / B * 100;
  var ver = po <= 60 ? "Holgado: queda beneficio para crecer" : (po <= 80 ? "Exigente: poco margen si bajan los beneficios" : (po <= 100 ? "Arriesgado: reparte casi todo el beneficio" : "No cubierto: reparte más de lo que gana"));
  r.push(["Payout sobre el beneficio", po, "pct"]);
  r.push(["Veredicto", ver, "texto"]);
  r.push(["Cobertura del dividendo (veces)", B / D, "num"]);
  r.push(["Beneficio que se queda la empresa", (B - D) / B * 100, "pct"]);
} else {
  r.push(["Veredicto", "La empresa tiene pérdidas: el dividendo no lo paga el beneficio", "texto"]);
}
if (F > 0) r.push(["Payout sobre el flujo de caja libre", D / F * 100, "pct"]);
if (P > 0) {
  r.push(["Rentabilidad por dividendo", D / P * 100, "pct"]);
  if (B > 0) r.push(["PER", P / B, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>payout</strong> es la parte del beneficio que una empresa reparte como dividendo. La <strong>cobertura</strong> es la inversa: cuántas veces cabe el dividendo en el beneficio.</p>
<code class="formula">payout = dividendo por acción ÷ BPA × 100 · cobertura = BPA ÷ dividendo</code>
<p>El payout sobre el flujo de caja libre usa el dinero que de verdad genera la empresa después de inversiones, que a veces es más fiable que el beneficio contable.</p>
<h2>Ejemplo</h2>
<p>Una acción que reparte 1,20 € con un beneficio de 2 € por acción tiene un payout del <strong>60 %</strong> y una cobertura de 1,67 veces. Sobre un flujo de caja libre de 1,60 €, el payout es del 75 %. A 30 € la acción, la rentabilidad por dividendo es del 4 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Como orientación general: hasta un 60 % es holgado, entre el 60 % y el 80 % es exigente y por encima del 80 % el dividendo es vulnerable a una caída de beneficios. Por encima del 100 % la empresa reparte más de lo que gana, con deuda o reservas. Algunos sectores, como las socimis y las eléctricas, tienen payouts altos por su modelo de negocio.</p>
""",
        "faq": [
            ("¿Qué payout es bueno?", "Depende del sector, pero un payout por debajo del 60 % suele dejar margen para mantener el dividendo y seguir creciendo."),
            ("¿Por qué miro también el flujo de caja libre?", "Porque el dividendo se paga con dinero, no con beneficio contable. Si el flujo de caja libre no cubre el dividendo, la empresa se endeuda para pagarlo."),
            ("¿Un payout alto es malo?", "No siempre. Empresas maduras y estables pueden repartir mucho. El riesgo está en un payout alto con beneficios que bajan o con mucha deuda."),
        ],
        "relacionadas": ["dividendos", "per-acciones", "rentabilidad-total-accion", "dividendos-necesarios-vivir"],
    },
    {
        "slug": "maximo-drawdown",
        "titulo": "Máximo drawdown: la mayor caída de una inversión",
        "titulo_seo": "Máximo drawdown: calcula la mayor caída de una cartera o un fondo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el máximo drawdown (la mayor caída desde un máximo) de una cartera, un fondo o una acción y cuánto tiene que subir para recuperarse.",
        "palabras": ["maximo drawdown", "max drawdown calculadora", "caida maxima cartera", "drawdown fondo de inversion", "como calcular drawdown", "perdida maxima desde maximos"],
        "intro": "Escribe los valores de tu cartera o del fondo en orden (por ejemplo, a final de cada mes). Verás la mayor caída desde un máximo, cuándo pasó y si ya se ha recuperado.",
        "campos": [
            {"id": "vals", "etiqueta": "Valores en orden, separados por espacios", "tipo": "texto", "valor": "10000 10800 9500 9900 8700 10200 11000", "ejemplo": "Por ejemplo: 10000 10800 9500 9900 8700 10200 11000"},
        ],
        "calculo": r"""
var x = String(v.vals || "").replace(/;/g, " ").trim().split(/\s+/).map(function (s) { return Number(/^\d{1,3}(\.\d{3})+(,\d+)?$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s.replace(",", ".")); });
if (x.length < 2 || x.some(function (a) { return !(a > 0); })) return "Escribe al menos dos valores positivos separados por espacios.";
var pico = x[0], ip = 0, dd = 0, a = 0, b = 0;
for (var t = 1; t < x.length; t++) {
  if (x[t] > pico) { pico = x[t]; ip = t; }
  var d = (pico - x[t]) / pico;
  if (d > dd) { dd = d; a = ip; b = t; }
}
if (dd === 0) return [["Máximo drawdown", 0, "pct"], ["Veredicto", "No ha habido ninguna caída desde un máximo", "texto"], ["Rentabilidad total", (x[x.length - 1] / x[0] - 1) * 100, "pct"]];
var rec = -1;
for (var t = b + 1; t < x.length; t++) if (x[t] >= x[a]) { rec = t; break; }
var maxAct = Math.max.apply(null, x), ddAct = (maxAct - x[x.length - 1]) / maxAct;
return [
  ["Máximo drawdown", dd * 100, "pct"],
  ["Valor en el máximo anterior", x[a], "num"],
  ["Valor en el mínimo", x[b], "num"],
  ["Pérdida desde el máximo", x[a] - x[b], "num"],
  ["Periodos desde el máximo hasta el mínimo", b - a, "int"],
  ["Subida necesaria desde el mínimo para recuperarse", dd / (1 - dd) * 100, "pct"],
  ["¿Se ha recuperado?", rec >= 0 ? "Sí, " + (rec - b) + " periodos después del mínimo" : "Todavía no", "texto"],
  ["Caída actual desde el máximo", ddAct * 100, "pct"],
  ["Rentabilidad total", (x[x.length - 1] / x[0] - 1) * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>drawdown</strong> es lo que ha caído una inversión desde el máximo anterior. El <strong>máximo drawdown</strong> es la mayor de esas caídas en todo el periodo:</p>
<code class="formula">drawdown = (máximo anterior − valor) ÷ máximo anterior</code>
<p>Para recuperar una caída hace falta una subida mayor que la propia caída: <code>subida = caída ÷ (1 − caída)</code>.</p>
<h2>Ejemplo</h2>
<p>Con los valores 10.000, 10.800, 9.500, 9.900, 8.700, 10.200 y 11.000, el máximo es 10.800 y el mínimo posterior 8.700: un máximo drawdown del <strong>19,44 %</strong>. Para recuperarse hacía falta subir un 24,14 %, y se recuperó 2 periodos después del mínimo.</p>
<h2>Para qué sirve</h2>
<p>El máximo drawdown mide el peor momento que habría vivido un inversor. Es una buena forma de saber si podrías aguantar una cartera sin vender en plena caída: si una caída del 20 % te haría vender, esa cartera tiene demasiado riesgo para ti.</p>
""",
        "faq": [
            ("¿Qué valores escribo?", "El valor de la inversión o el precio de la participación en fechas sucesivas: diarios, semanales o mensuales. Con datos mensuales se ven menos caídas que con diarios."),
            ("¿El drawdown incluye las aportaciones?", "Si escribes el valor total de tu cartera con aportaciones, estas tapan parte de las caídas. Para medir el riesgo, usa el valor liquidativo o el precio."),
            ("¿Qué es un drawdown normal?", "En la bolsa mundial se han visto caídas de más del 50 % (2008) y de más del 30 % (2020). En renta fija suelen ser mucho menores."),
        ],
        "relacionadas": ["recuperar-perdidas", "ratio-sharpe", "rentabilidad-cartera", "riesgo-cartera-dos-activos"],
    },
    {
        "slug": "beta-accion",
        "titulo": "Beta de una acción frente al índice",
        "titulo_seo": "Calcular la beta de una acción con sus rentabilidades y las del índice",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la beta de una acción o un fondo frente a un índice a partir de sus rentabilidades, con la correlación, el R² y el alfa por periodo.",
        "palabras": ["beta de una accion", "calcular beta", "beta bolsa", "beta frente al indice", "coeficiente beta", "beta y correlacion", "riesgo sistematico", "alfa y beta"],
        "intro": "Escribe las rentabilidades de la acción y las del índice en los mismos periodos (por ejemplo, mensuales), en %, separadas por punto y coma o espacios. Tienen que ir en el mismo orden.",
        "campos": [
            {"id": "a", "etiqueta": "Rentabilidades de la acción (%)", "tipo": "texto", "valor": "2,5; -0,6; 3,1; 1,9; -3,0; 0,8; 2,4; -1,7; 3,3; 0,2; -0,9; 2,8", "ejemplo": "2,5; -1,8; 4,1"},
            {"id": "m", "etiqueta": "Rentabilidades del índice (%)", "tipo": "texto", "valor": "1,8; -1,0; 2,9; 0,5; -2,1; 1,5; 1,0; -0,4; 2,2; -0,8; 0,2; 1,9", "ejemplo": "1,8; -1,0; 2,9"},
        ],
        "calculo": r"""
var leer = function (t) { return String(t || "").replace(/%/g, " ").trim().split(/[;\s]+/).filter(Boolean).map(function (x) { return Number(x.replace(",", ".")); }); };
var a = leer(v.a), m = leer(v.m);
if (a.some(isNaN) || m.some(isNaN)) return "Escribe solo números separados por punto y coma o espacios (usa la coma para los decimales).";
if (a.length !== m.length) return "Hay " + a.length + " rentabilidades de la acción y " + m.length + " del índice: tienen que ser las mismas.";
if (a.length < 3) return "Escribe al menos 3 periodos (mejor 24 o más).";
var n = a.length, ma = 0, mm = 0;
for (var i = 0; i < n; i++) { ma += a[i] / n; mm += m[i] / n; }
var cov = 0, va = 0, vm = 0;
for (i = 0; i < n; i++) { cov += (a[i] - ma) * (m[i] - mm); va += Math.pow(a[i] - ma, 2); vm += Math.pow(m[i] - mm, 2); }
if (vm === 0) return "Las rentabilidades del índice no pueden ser todas iguales.";
var beta = cov / vm, corr = va > 0 ? cov / Math.sqrt(va * vm) : 0;
var lect = beta < 0 ? "se mueve al contrario que el índice" : beta < 0.8 ? "más defensiva que el índice" : beta <= 1.2 ? "se mueve de forma parecida al índice" : "más agresiva que el índice: amplifica sus subidas y bajadas";
return [["Beta", beta, "num"], ["Lectura", lect, "texto"], ["Correlación con el índice", corr, "num"],
  ["R² (parte del movimiento explicada por el índice)", Math.round(corr * corr * 100) + " %", "texto"],
  ["Alfa por periodo (%)", ma - beta * mm, "num"], ["Rentabilidad media de la acción por periodo (%)", ma, "num"],
  ["Rentabilidad media del índice por periodo (%)", mm, "num"], ["Periodos", n, "int"]];
""",
        "explicacion": """
<h2>Qué es la beta</h2>
<p>La beta mide cuánto se mueve una acción cuando se mueve el mercado. Una beta de 1,3 significa que, de media, si el índice sube un 1 % la acción sube un 1,3 %, y si baja un 1 %, baja un 1,3 %. Mide el riesgo de mercado (sistemático), el que no se elimina diversificando.</p>
<h2>La fórmula</h2>
<code class="formula">β = covarianza(acción, índice) ÷ varianza(índice)</code>
<p>Es la pendiente de la recta de regresión de las rentabilidades de la acción frente a las del índice. La calculadora también da:</p>
<ul>
<li><strong>Correlación</strong>: de −1 a 1, lo parecido que es el movimiento de las dos.</li>
<li><strong>R²</strong>: el cuadrado de la correlación. Si es bajo, la beta es poco fiable, porque la acción se mueve sobre todo por motivos propios.</li>
<li><strong>Alfa</strong>: la rentabilidad media por periodo que no explica el índice (media de la acción − β × media del índice).</li>
</ul>
<h2>Cómo leerla</h2>
<ul>
<li>β &gt; 1: más volátil que el mercado (tecnológicas, bancos, constructoras).</li>
<li>β entre 0 y 1: más estable (eléctricas, alimentación, farmacéuticas).</li>
<li>β &lt; 0: tiende a subir cuando el mercado baja (algunos activos refugio).</li>
</ul>
<p>Lo habitual es usar de 2 a 5 años de rentabilidades mensuales o semanales y como índice el de referencia de la acción (por ejemplo, el Ibex 35 o el MSCI World). La beta cambia con el tiempo y depende del periodo elegido.</p>
""",
        "faq": [
            ("¿Dónde saco las rentabilidades?", "Descarga los precios de cierre mensuales de la acción y del índice (muchas webs de bolsa permiten exportarlos) y calcula la variación de cada mes: (precio final − precio inicial) ÷ precio inicial × 100."),
            ("¿Para qué sirve la beta?", "Para saber cuánto riesgo de mercado añade una acción a la cartera y para calcular la rentabilidad que se le debería exigir con el modelo CAPM."),
            ("¿Una beta baja significa que la acción es segura?", "No. Solo dice que se mueve poco con el mercado. Puede tener mucho riesgo propio (una mala noticia de la empresa), y eso lo refleja un R² bajo, no la beta."),
        ],
        "relacionadas": ["rentabilidad-exigida-capm", "ratio-sharpe", "volatilidad-anualizada", "ratio-sortino"],
    },
    {
        "slug": "ratio-sortino",
        "titulo": "Ratio de Sortino de una inversión",
        "titulo_seo": "Calcular el ratio de Sortino: rentabilidad frente a la volatilidad a la baja",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el ratio de Sortino de un fondo o una cartera a partir de sus rentabilidades, con la desviación a la baja, y compáralo con el ratio de Sharpe.",
        "palabras": ["ratio de sortino", "calcular sortino", "sortino ratio", "desviacion a la baja", "downside deviation", "sortino vs sharpe", "riesgo a la baja fondo"],
        "intro": "Escribe las rentabilidades de cada periodo en % (separadas por punto y coma o espacios), cada cuánto son y la rentabilidad mínima que quieres superar.",
        "campos": [
            {"id": "r", "etiqueta": "Rentabilidades de cada periodo (%)", "tipo": "texto", "valor": "1,2; -0,8; 2,5; 0,9; -2,4; 1,7; 0,6; -1,1; 2,0; 0,4; -0,3; 1,5", "ejemplo": "1,2; -0,8; 2,5"},
            {"id": "per", "etiqueta": "Periodicidad", "tipo": "opciones", "valor": "12",
             "opciones": [("12", "Mensual"), ("4", "Trimestral"), ("52", "Semanal"), ("252", "Diaria (días de bolsa)"), ("1", "Anual")]},
            {"id": "mar", "etiqueta": "Rentabilidad mínima aceptable (anual)", "valor": 0, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var x = String(v.r || "").replace(/%/g, " ").trim().split(/[;\s]+/).filter(Boolean).map(function (s) { return Number(s.replace(",", ".")); });
if (x.some(isNaN)) return "Escribe solo números separados por punto y coma o espacios (usa la coma para los decimales).";
if (x.length < 3) return "Escribe al menos 3 rentabilidades.";
var k = Number(v.per) || 12, n = x.length, marP = (Number(v.mar) || 0) / k;
var media = x.reduce(function (s, y) { return s + y; }, 0) / n;
var dd = Math.sqrt(x.reduce(function (s, y) { return s + Math.pow(Math.min(0, y - marP), 2); }, 0) / n);
var sd = Math.sqrt(x.reduce(function (s, y) { return s + Math.pow(y - media, 2); }, 0) / (n - 1));
var mA = media * k, ddA = dd * Math.sqrt(k), sdA = sd * Math.sqrt(k), mar = Number(v.mar) || 0;
var r = [];
if (ddA > 0) {
  var so = (mA - mar) / ddA;
  r.push(["Ratio de Sortino (anualizado)", so, "num"], ["Lectura", so < 0 ? "negativo: no supera la rentabilidad mínima" : so < 1 ? "bajo" : so < 2 ? "bueno" : "muy bueno", "texto"]);
} else r.push(["Ratio de Sortino", "Sin caídas por debajo del mínimo: el ratio no se puede calcular (sería infinito)", "texto"]);
r.push(["Rentabilidad media anualizada (%)", mA, "num"], ["Desviación a la baja anualizada (%)", ddA, "num"],
  ["Volatilidad total anualizada (%)", sdA, "num"]);
if (sdA > 0) r.push(["Ratio de Sharpe con el mismo mínimo", (mA - mar) / sdA, "num"]);
r.push(["Periodos por debajo del mínimo", x.filter(function (y) { return y < marP; }).length + " de " + n, "texto"]);
return r;
""",
        "explicacion": """
<h2>Qué mide</h2>
<p>El ratio de Sortino es como el de Sharpe, pero solo penaliza la volatilidad <strong>a la baja</strong>. A un inversor no le preocupa que su fondo suba mucho algunos meses, sino que baje. Por eso Sortino solo cuenta los periodos en los que la rentabilidad queda por debajo de un mínimo aceptable (MAR).</p>
<h2>La fórmula</h2>
<code class="formula">Sortino = (rentabilidad media − mínimo aceptable) ÷ desviación a la baja</code>
<code class="formula">desviación a la baja = √( Σ min(0, r<sub>i</sub> − MAR)² ÷ N )</code>
<p>Se suman los cuadrados solo de los periodos por debajo del mínimo, pero se divide entre todos los periodos (N). La calculadora anualiza multiplicando la media por el número de periodos al año y la desviación por su raíz cuadrada (√12 si son mensuales).</p>
<h2>Ejemplo</h2>
<p>Con las 12 rentabilidades mensuales de ejemplo, la media es 0,52 % al mes (6,2 % al año). Hay 4 meses negativos; la suma de sus cuadrados es 0,64 + 5,76 + 1,21 + 0,09 = 7,70, y la desviación a la baja es √(7,70 ÷ 12) = 0,80 % al mes, 2,77 % al año. Sortino = 6,2 ÷ 2,77 = 2,23.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más alto, mejor: más rentabilidad por cada unidad de riesgo de pérdidas. Por encima de 2 se considera muy bueno. Si el Sortino es mucho mayor que el Sharpe, la volatilidad del fondo viene sobre todo de las subidas. Compara siempre fondos con datos del mismo periodo y la misma periodicidad.</p>
""",
        "faq": [
            ("¿Qué pongo como rentabilidad mínima aceptable?", "Lo más habitual es 0 % (no perder dinero) o la rentabilidad sin riesgo, como la de las Letras del Tesoro. También puedes poner la inflación o el objetivo de tu plan."),
            ("¿Por qué se divide entre todos los periodos y no solo entre los negativos?", "Así se tiene en cuenta lo frecuentes que son las caídas: un fondo que cae poco y pocas veces debe tener menos riesgo que uno que cae lo mismo pero todos los meses."),
            ("¿Cuántos datos hacen falta?", "Cuantos más, mejor. Con menos de 24 rentabilidades mensuales el resultado depende mucho de un par de meses concretos."),
        ],
        "relacionadas": ["ratio-sharpe", "volatilidad-anualizada", "beta-accion", "maximo-drawdown"],
    },
    {
        "slug": "volatilidad-anualizada",
        "titulo": "Volatilidad anualizada de una inversión",
        "titulo_seo": "Calcular la volatilidad anualizada a partir de precios o rentabilidades",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la volatilidad anualizada de una acción, un fondo o una cartera a partir de sus precios o rentabilidades diarias, semanales o mensuales.",
        "palabras": ["volatilidad anualizada", "calcular volatilidad", "volatilidad de una accion", "desviacion tipica rentabilidades", "volatilidad fondo", "volatilidad diaria a anual", "riesgo inversion"],
        "intro": "Pega los precios de cierre en orden (del más antiguo al más reciente) o las rentabilidades en %, separados por punto y coma o espacios, y di cada cuánto son.",
        "campos": [
            {"id": "tipo", "etiqueta": "Qué datos tienes", "tipo": "opciones", "valor": "precios",
             "opciones": [("precios", "Precios de cierre"), ("rent", "Rentabilidades en %")]},
            {"id": "d", "etiqueta": "Datos", "tipo": "texto", "valor": "100; 102,5; 101,2; 104,8; 103,1; 106,0; 107,4; 105,2; 108,9; 110,3; 109,1; 112,6; 114,0", "ejemplo": "100; 102,5; 101,2"},
            {"id": "per", "etiqueta": "Periodicidad", "tipo": "opciones", "valor": "12",
             "opciones": [("252", "Diaria (días de bolsa)"), ("52", "Semanal"), ("12", "Mensual"), ("4", "Trimestral")]},
        ],
        "calculo": r"""
var x = String(v.d || "").replace(/[%€$]/g, " ").trim().split(/[;\s]+/).filter(Boolean).map(function (s) { return Number(s.replace(/\.(?=\d{3}(\D|$))/g, "").replace(",", ".")); });
if (x.some(isNaN)) return "Escribe solo números separados por punto y coma o espacios (usa la coma para los decimales).";
var rs = [];
if (v.tipo === "precios") {
  if (x.some(function (p) { return p <= 0; })) return "Los precios tienen que ser mayores que 0.";
  for (var i = 1; i < x.length; i++) rs.push((x[i] / x[i - 1] - 1) * 100);
} else rs = x;
if (rs.length < 3) return "Hacen falta al menos 3 rentabilidades (4 precios). Para que sea fiable, mejor 20 o más.";
var k = Number(v.per) || 12, n = rs.length;
var media = rs.reduce(function (s, y) { return s + y; }, 0) / n;
var sd = Math.sqrt(rs.reduce(function (s, y) { return s + Math.pow(y - media, 2); }, 0) / (n - 1));
var vol = sd * Math.sqrt(k), nom = { 252: "diaria", 52: "semanal", 12: "mensual", 4: "trimestral" }[k];
var lect = vol < 5 ? "muy baja (como un fondo monetario o de renta fija a corto)" : vol < 10 ? "baja (renta fija o fondo mixto conservador)" : vol < 15 ? "media (fondo mixto o índice de bolsa en calma)" : vol < 25 ? "alta (bolsa)" : "muy alta (acciones sueltas, sectores o criptomonedas)";
var r = [["Volatilidad anualizada (%)", vol, "num"], ["Nivel", lect, "texto"], ["Volatilidad " + nom + " (%)", sd, "num"],
  ["Rentabilidad media " + nom + " (%)", media, "num"], ["Rentabilidad media anualizada (%)", media * k, "num"],
  ["Mayor subida y mayor bajada en un periodo", Math.max.apply(null, rs).toFixed(2).replace(".", ",") + " % y " + Math.min.apply(null, rs).toFixed(2).replace(".", ",") + " %", "texto"],
  ["Rango habitual en un año (±1 desviación)", (media * k - vol).toFixed(1).replace(".", ",") + " % a " + (media * k + vol).toFixed(1).replace(".", ",") + " %", "texto"],
  ["Rentabilidades usadas", n, "int"]];
return r;
""",
        "explicacion": """
<h2>Qué es la volatilidad</h2>
<p>La volatilidad mide cuánto se alejan las rentabilidades de una inversión de su media. Es la <strong>desviación típica</strong> de las rentabilidades, y se usa como medida del riesgo: cuanto mayor, más sube y baja el valor.</p>
<h2>Cómo se calcula</h2>
<ol>
<li>Si tienes precios, se calcula la rentabilidad de cada periodo: (precio − precio anterior) ÷ precio anterior.</li>
<li>Se calcula la desviación típica muestral de esas rentabilidades (dividiendo entre n − 1).</li>
<li>Se anualiza multiplicando por la raíz del número de periodos que hay en un año:</li>
</ol>
<code class="formula">volatilidad anual = desviación típica × √(periodos al año)</code>
<p>√252 ≈ 15,9 para datos diarios, √52 ≈ 7,2 para semanales y √12 ≈ 3,46 para mensuales. Así, una volatilidad diaria del 1 % equivale a casi un 16 % anual.</p>
<h2>Cómo leer el resultado</h2>
<p>Si las rentabilidades siguieran una distribución normal, en unos dos de cada tres años la rentabilidad quedaría dentro de la media ± 1 volatilidad, y en el 95 % de los años, dentro de ± 2. En la práctica las caídas fuertes son más frecuentes de lo que dice la normal, así que tómalo como una referencia.</p>
<p>Como orientación, los índices de bolsa amplios suelen tener entre un 15 % y un 20 % de volatilidad anual, la renta fija a medio plazo entre un 3 % y un 7 %, y una acción concreta, del 20 % al 40 %.</p>
""",
        "faq": [
            ("¿Por qué √252 y no √365?", "Porque la bolsa solo cotiza unos 252 días al año. Si tus datos incluyen fines de semana (como las criptomonedas), usa 365: multiplica la volatilidad diaria por 19,1."),
            ("¿Es lo mismo que el indicador de riesgo de 1 a 7 de los fondos?", "Está relacionado: el indicador de los fondos combina el riesgo de mercado, calculado a partir de la volatilidad, con el riesgo de crédito. Esta calculadora te da el número de volatilidad, no el indicador."),
            ("¿Cuántos datos debo usar?", "Para que sea representativa, al menos un año de datos diarios o semanales, o tres años de datos mensuales."),
        ],
        "relacionadas": ["ratio-sharpe", "ratio-sortino", "beta-accion", "maximo-drawdown"],
    },
    {
        "slug": "rentabilidad-exigida-capm",
        "titulo": "Rentabilidad exigida a una acción con el modelo CAPM",
        "titulo_seo": "CAPM: calcular la rentabilidad exigida (coste del capital) de una acción",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula con el modelo CAPM la rentabilidad que se debería exigir a una acción según su beta, el tipo sin riesgo y la prima de mercado, y su valor teórico.",
        "palabras": ["capm", "modelo capm", "rentabilidad exigida", "coste del capital", "coste de los recursos propios", "ke capm", "prima de riesgo de mercado", "rentabilidad esperada accion"],
        "intro": "Pon el tipo sin riesgo (por ejemplo, la rentabilidad del bono a 10 años), la beta de la acción y la rentabilidad que esperas del mercado. Si añades el dividendo y su crecimiento, verás un valor teórico.",
        "campos": [
            {"id": "rf", "etiqueta": "Tipo sin riesgo", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "b", "etiqueta": "Beta de la acción", "valor": 1.2, "paso": "any"},
            {"id": "rm", "etiqueta": "Rentabilidad esperada del mercado", "valor": 8, "paso": "any", "unidad": "%"},
            {"id": "d", "etiqueta": "Dividendo por acción del próximo año (0 si no)", "valor": 2, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "g", "etiqueta": "Crecimiento anual del dividendo", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "p", "etiqueta": "Precio actual de la acción (0 si no)", "valor": 30, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var rf = Number(v.rf), b = Number(v.b), rm = Number(v.rm), d = Number(v.d), g = Number(v.g), p = Number(v.p);
if (isNaN(rf) || isNaN(b) || isNaN(rm)) return "Escribe el tipo sin riesgo, la beta y la rentabilidad del mercado.";
var ke = rf + b * (rm - rf);
var r = [["Rentabilidad exigida (%)", ke, "num"], ["Prima de riesgo del mercado (%)", rm - rf, "num"],
  ["Prima de riesgo de esta acción (%)", b * (rm - rf), "num"]];
if (d > 0) {
  if (ke > g) {
    var val = d / ((ke - g) / 100);
    r.push(["Valor teórico por dividendos (€)", val, "eur"]);
    if (p > 0) r.push(["Frente al precio actual", p < val ? "Cotiza un " + ((1 - p / val) * 100).toFixed(1).replace(".", ",") + " % por debajo del valor teórico" : "Cotiza un " + ((p / val - 1) * 100).toFixed(1).replace(".", ",") + " % por encima del valor teórico", "texto"],
      ["Rentabilidad que se espera al precio actual (%)", d / p * 100 + g, "num"]);
  } else r.push(["Valor teórico", "No se puede calcular: el crecimiento del dividendo tiene que ser menor que la rentabilidad exigida", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>El modelo CAPM</h2>
<p>El CAPM (Capital Asset Pricing Model) dice qué rentabilidad debería dar una acción para compensar su riesgo de mercado. Parte del tipo sin riesgo y le suma una prima proporcional a la beta:</p>
<code class="formula">rentabilidad exigida = R<sub>f</sub> + β × (R<sub>m</sub> − R<sub>f</sub>)</code>
<ul>
<li><strong>R<sub>f</sub></strong>: el tipo sin riesgo. Se suele usar la rentabilidad del bono del Estado a 10 años de la moneda en la que inviertes.</li>
<li><strong>β</strong>: la beta de la acción frente al mercado (una beta de 1 se mueve igual que el índice).</li>
<li><strong>R<sub>m</sub> − R<sub>f</sub></strong>: la prima de riesgo del mercado, lo que se espera que la bolsa rinda por encima del activo sin riesgo. Muchos analistas usan entre un 4 % y un 6 %.</li>
</ul>
<h2>Ejemplo</h2>
<p>Con un tipo sin riesgo del 3 %, una beta de 1,2 y una rentabilidad esperada del mercado del 8 %: 3 + 1,2 × (8 − 3) = 9 %. Esa es la rentabilidad mínima que debería ofrecer la acción.</p>
<h2>Valor teórico por dividendos</h2>
<p>Si la empresa reparte dividendos que crecen a un ritmo estable, se puede estimar su valor con el modelo de Gordon usando la rentabilidad del CAPM como tasa de descuento:</p>
<code class="formula">valor = dividendo del próximo año ÷ (rentabilidad exigida − crecimiento)</code>
<p>Con un dividendo de 2 € que crece un 3 % al año: 2 ÷ (0,09 − 0,03) = 33,33 €. Si cotiza a 30 €, el precio da una rentabilidad esperada de 2 ÷ 30 + 3 % = 9,67 %, por encima de la exigida.</p>
<p>Son modelos teóricos: el resultado cambia mucho con pequeñas variaciones de la beta, la prima o el crecimiento. Úsalos para comparar, no como precio exacto.</p>
""",
        "faq": [
            ("¿Para qué sirve la rentabilidad del CAPM?", "Como tasa de descuento para valorar la empresa (coste de los recursos propios, Ke) y como referencia para saber si una acción ofrece suficiente rentabilidad por su riesgo."),
            ("¿Qué prima de riesgo de mercado uso?", "No hay un valor oficial. Los estudios con datos históricos y las encuestas a analistas suelen dar entre un 4 % y un 6 % para mercados desarrollados. Prueba varios valores para ver cuánto cambia el resultado."),
            ("¿Dónde encuentro la beta de una acción?", "En muchas webs de bolsa y fichas de análisis, o calculándola tú con sus rentabilidades y las del índice."),
        ],
        "relacionadas": ["beta-accion", "ratio-sharpe", "per-acciones", "valoracion-gordon-dividendos"],
    },
    {
        "slug": "participaciones-fondo",
        "titulo": "Calculadora de participaciones de un fondo de inversión según el valor liquidativo",
        "titulo_seo": "Participaciones de un fondo: cuántas compro y cuánto valen",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántas participaciones de un fondo compras con tu dinero según el valor liquidativo, y cuánto valen y cuánto ganas con el valor liquidativo actual.",
        "palabras": ["participaciones fondo inversion", "valor liquidativo calcular", "cuantas participaciones compro", "valor participaciones fondo", "ganancia fondo valor liquidativo"],
        "intro": "Pon el dinero que inviertes, el valor liquidativo del día de compra y el valor liquidativo de hoy (o el que quieras simular).",
        "campos": [
            {"id": "inv", "etiqueta": "Dinero invertido", "valor": 5000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vl1", "etiqueta": "Valor liquidativo al comprar", "valor": 12.3456, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vl2", "etiqueta": "Valor liquidativo actual", "valor": 13.5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "com", "etiqueta": "Comisión de suscripción (si la hay)", "valor": 0, "paso": "any", "min": 0, "max": 10, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.inv > 0) || !(v.vl1 > 0)) return "Pon el dinero invertido y el valor liquidativo de compra.";
var c = (v.com > 0 ? v.com : 0) / 100, neto = v.inv * (1 - c), p = neto / v.vl1;
var res = [["Participaciones compradas", p.toLocaleString("es-ES", {minimumFractionDigits: 4, maximumFractionDigits: 4}), "texto"]];
if (c > 0) res.push(["Comisión de suscripción (€)", v.inv * c, "eur"]);
if (v.vl2 > 0) { var val = p * v.vl2;
  res.push(["Valor actual de tus participaciones", val, "eur"], ["Ganancia o pérdida", val - v.inv, "eur"],
           ["Rentabilidad sobre lo invertido", (val / v.inv - 1) * 100, "pct"], ["Variación del valor liquidativo", (v.vl2 / v.vl1 - 1) * 100, "pct"]); }
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El valor liquidativo es el precio de una participación del fondo, que la gestora calcula cada día dividiendo el patrimonio del fondo entre las participaciones. Al invertir compras participaciones a ese precio:</p>
<code class="formula">participaciones = dinero invertido · (1 − comisión de suscripción) / valor liquidativo de compra<br>valor actual = participaciones · valor liquidativo actual</code>
<h2>Ejemplo</h2>
<p>Con 5.000 € y un valor liquidativo de 12,3456 €, compras 5.000 / 12,3456 = <strong>405,0026 participaciones</strong>. Si el valor liquidativo sube a 13,50 €, valen 405,0026 · 13,50 = 5.467,54 €: ganas 467,54 €, un 9,35 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Las comisiones de gestión y depósito ya están descontadas del valor liquidativo, así que la variación del valor liquidativo es tu rentabilidad real (salvo comisiones de suscripción o reembolso, que se cobran aparte y son poco habituales). La ganancia tributa como rendimiento del ahorro solo cuando reembolsas, y en España puedes traspasar entre fondos sin pagar impuestos.</p>
""",
        "faq": [
            ("¿Por qué no sé el valor liquidativo al dar la orden?", "Porque los fondos se compran a un precio desconocido: si das la orden antes de la hora de corte, se aplica el valor liquidativo de ese día, que se publica después del cierre de los mercados."),
            ("¿Puedo comprar participaciones con decimales?", "Sí. Los fondos admiten fracciones de participación, normalmente con varios decimales, así que siempre se invierte el importe exacto."),
            ("¿Un valor liquidativo bajo es más barato?", "No. El número de participaciones que compras no importa; lo que importa es cuánto sube o baja el valor liquidativo en porcentaje."),
        ],
        "relacionadas": ["comisiones-fondos-inversion", "precio-medio-acciones", "ganancia-perdida-acciones", "fondo-indexado-vs-gestionado"],
    },
    {
        "slug": "rentabilidad-anualizada-dias",
        "titulo": "Calculadora de rentabilidad anualizada de una inversión de días o meses",
        "titulo_seo": "Rentabilidad anualizada entre dos fechas (TAE de una inversión)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Convierte la rentabilidad de una inversión mantenida unos días o meses en rentabilidad anual equivalente, compuesta y simple, a partir de las fechas.",
        "palabras": ["rentabilidad anualizada", "anualizar rentabilidad", "rentabilidad anual equivalente", "rentabilidad entre dos fechas", "anualizar rentabilidad dias", "rentabilidad anualizada formula"],
        "intro": "Pon cuánto invertiste, cuánto tienes ahora (o cuánto recuperaste al vender) y las fechas de compra y venta.",
        "campos": [
            {"id": "ini", "etiqueta": "Valor inicial", "valor": 10000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "fin", "etiqueta": "Valor final", "valor": 10400, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "f1", "etiqueta": "Fecha de compra", "tipo": "fecha", "valor": "2026-01-02"},
            {"id": "f2", "etiqueta": "Fecha de venta o de hoy", "tipo": "fecha", "valor": "2026-07-01"},
        ],
        "calculo": r"""
if (!(v.ini > 0) || !(v.fin >= 0)) return "Pon el valor inicial y el final.";
var fe = function (s) { var p = String(s || "").split("-"); return p.length === 3 ? Date.UTC(+p[0], +p[1] - 1, +p[2]) : NaN; };
var d = Math.round((fe(v.f2) - fe(v.f1)) / 86400000);
if (!(d > 0)) return "La fecha de venta tiene que ser posterior a la de compra.";
var r = v.fin / v.ini - 1, ac = Math.pow(v.fin / v.ini, 365 / d) - 1;
var res = [["Rentabilidad anualizada (compuesta)", ac * 100, "pct"], ["Rentabilidad del periodo", r * 100, "pct"],
           ["Rentabilidad anualizada simple", r * 365 / d * 100, "pct"], ["Días de inversión", d, "int"],
           ["Ganancia o pérdida", v.fin - v.ini, "eur"]];
if (d < 365) res.push(["Aviso", "Con menos de un año, anualizar supone repetir el resultado todo el año; tómalo solo como referencia para comparar.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Anualizar es traducir lo que has ganado en un plazo cualquiera a lo que ganarías en un año al mismo ritmo, para poder comparar inversiones de duraciones distintas. Lo correcto es hacerlo con interés compuesto:</p>
<code class="formula">anualizada = (valor final / valor inicial)<sup>365 / días</sup> − 1<br>simple = (valor final / valor inicial − 1) · 365 / días</code>
<h2>Ejemplo</h2>
<p>Inviertes 10.000 € el 2 de enero y el 1 de julio tienes 10.400 €: son 180 días y un 4 % de ganancia. Anualizado: 1,04<sup>365/180</sup> − 1 = <strong>8,28 %</strong>. La anualizada simple da 4 % · 365 / 180 = 8,11 %.</p>
<h2>Cómo interpretarlo</h2>
<p>La compuesta es la que usan la TAE y los fondos de inversión para plazos de más de un año. Con plazos cortos, cualquier subida o bajada se magnifica: ganar un 2 % en una semana da una anualizada de más del 180 %, que no significa que vayas a ganarlo en un año. Por eso las rentabilidades de menos de un año se suelen dar sin anualizar.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre compuesta y simple?", "La compuesta supone que las ganancias se reinvierten y generan a su vez rentabilidad; la simple, que no. Para menos de un año la compuesta sale mayor si ganas y menos negativa si pierdes."),
            ("¿Y si he hecho aportaciones por el camino?", "Entonces esta fórmula no vale: usa la TIR o la rentabilidad ponderada por tiempo, que tienen en cuenta cuándo entra y sale el dinero."),
            ("¿Incluyo los dividendos?", "Sí: súmalos al valor final si los cobraste, para medir la rentabilidad total."),
        ],
        "relacionadas": ["crecimiento-anual-cagr", "rentabilidad-inversion", "tir-inversion", "apr-a-apy"],
    },
    {
        "slug": "ahorro-varios-objetivos",
        "titulo": "Calculadora de ahorro para varios objetivos a la vez",
        "titulo_seo": "Cuánto ahorrar al mes para varios objetivos con plazos distintos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Escribe tus objetivos de ahorro con su importe y su plazo en meses: te dice cuánto apartar cada mes para cada uno y en total.",
        "palabras": ["ahorro varios objetivos", "cuanto ahorrar al mes", "planificar ahorro metas", "objetivos de ahorro plazos", "ahorro vacaciones coche entrada", "presupuesto ahorro mensual"],
        "intro": "Escribe cada objetivo como «importe en meses», separados por punto y coma (por ejemplo, unas vacaciones de 3.000 € en 12 meses). Si el dinero estará en una cuenta remunerada, pon su rentabilidad.",
        "campos": [
            {"id": "obj", "etiqueta": "Objetivos (importe en meses)", "tipo": "texto", "valor": "3000 en 12; 10000 en 36; 1500 en 6", "ejemplo": "Por ejemplo: 3000 en 12; 10000 en 36; 1500 en 6"},
            {"id": "r", "etiqueta": "Rentabilidad anual del dinero ahorrado", "valor": 0, "paso": "any", "min": 0, "max": 20, "unidad": "%"},
            {"id": "ya", "etiqueta": "Ya ahorrado para estos objetivos", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var partes = String(v.obj || "").split(";"), L = [];
for (var i = 0; i < partes.length; i++) {
  var s = partes[i].trim(); if (!s) continue;
  var m = /^([\d.,\s]+?)\s*(?:€|eur|euros)?\s*(?:en|a)\s*(\d+)\s*(?:meses|mes|m)?$/i.exec(s);
  if (!m) return "No entiendo «" + s + "». Escribe cada objetivo como «3000 en 12».";
  var imp = Number(m[1].replace(/[\s.]/g, "").replace(",", ".")), n = Number(m[2]);
  if (!(imp > 0) || !(n >= 1)) return "Revisa «" + s + "»: el importe y los meses tienen que ser mayores que cero.";
  L.push([imp, n]);
}
if (!L.length) return "Escribe al menos un objetivo, por ejemplo «3000 en 12».";
var rm = (v.r > 0 ? v.r : 0) / 1200, tot = 0; for (var i = 0; i < L.length; i++) tot += L[i][0];
var ya = v.ya > 0 ? v.ya : 0, res = [], suma = 0, maxn = 0, aport = 0;
for (var i = 0; i < L.length; i++) {
  var falta = L[i][0] - ya * L[i][0] / tot, n = L[i][1];
  var c = falta <= 0 ? 0 : (rm > 0 ? (falta - ya * L[i][0] / tot * (Math.pow(1 + rm, n) - 1)) * rm / (Math.pow(1 + rm, n) - 1) : falta / n);
  if (c < 0) c = 0; suma += c; aport += c * n; if (n > maxn) maxn = n;
  res.push(["Objetivo " + (i + 1) + ": " + L[i][0].toLocaleString("es-ES") + " € en " + n + " meses", c, "eur"]);
}
res.unshift(["Total a ahorrar al mes (mientras siguen todos)", suma, "eur"]);
res.push(["Suma de los objetivos", tot, "eur"], ["Total que aportarás", aport, "eur"], ["Plazo del objetivo más lejano", maxn, "meses"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada objetivo tiene su propia cuota mensual: lo que falta dividido entre los meses que quedan. Si el dinero ahorrado da intereses, la cuota sale algo menor, con la fórmula de una renta que alcanza un valor futuro:</p>
<code class="formula">sin intereses: cuota = importe / meses<br>con intereses: cuota = importe · i / ((1 + i)<sup>n</sup> − 1), con i = rentabilidad anual / 12</code>
<p>Lo que ya tengas ahorrado se reparte entre los objetivos en proporción a su importe.</p>
<h2>Ejemplo</h2>
<p>Vacaciones de 3.000 € en 12 meses (250 €/mes), la entrada de un coche de 10.000 € en 36 meses (277,78 €/mes) y un ordenador de 1.500 € en 6 meses (250 €/mes): al principio tienes que apartar <strong>777,78 € al mes</strong>. A los 6 meses, al cumplir el primero, bajas a 527,78 €, y al año, a 277,78 €.</p>
<h2>Cómo usarlo</h2>
<p>Si el total mensual no te cabe en el presupuesto, alarga el plazo del objetivo menos urgente o rebaja su importe. Guardar cada objetivo en una cuenta o un «apartado» distinto ayuda a no gastar el dinero de uno en otro.</p>
""",
        "faq": [
            ("¿Por qué la cuota total baja con el tiempo?", "Porque cuando cumples un objetivo deja de sumar su cuota. El total del principio es el máximo que tendrás que apartar."),
            ("¿Qué rentabilidad pongo?", "La de la cuenta o el depósito donde guardes el dinero, después de impuestos si quieres afinar. Para plazos cortos lo prudente es no contar con rentabilidad de la bolsa."),
            ("¿Puedo poner importes con decimales?", "Sí: escribe 1500,50 en 10. Los puntos de los miles se ignoran."),
        ],
        "relacionadas": ["ahorro-objetivo", "tiempo-ahorrar-compra", "presupuesto-mensual", "fondo-de-emergencia"],
    },
    {
        "slug": "ganancia-venta-fifo",
        "titulo": "Calculadora FIFO: ganancia al vender parte de tus acciones o fondos",
        "titulo_seo": "Ganancia patrimonial con el método FIFO al vender parte de unas acciones",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la ganancia o pérdida al vender parte de unas acciones o fondos comprados en varias veces con el método FIFO, el que aplica Hacienda, y lo que te queda.",
        "palabras": ["calculadora fifo acciones", "fifo hacienda acciones", "ganancia patrimonial fifo", "vender parte de acciones compradas en varias veces", "fifo fondos de inversion", "metodo fifo renta"],
        "intro": "En cada compra escribe tres números: las acciones o participaciones, el precio por unidad y, si quieres, los gastos de esa compra (comisión, cánones). Por ejemplo, «100 10 5». Ponlas en orden, de la más antigua a la más reciente, y después los datos de la venta.",
        "campos": [
            {"id": "c1", "etiqueta": "Compra 1, la más antigua (unidades, precio, gastos)", "tipo": "texto", "valor": "100 10 5", "ejemplo": "100 10 5"},
            {"id": "c2", "etiqueta": "Compra 2 (unidades, precio, gastos)", "tipo": "texto", "valor": "50 14 5", "ejemplo": "50 14 5"},
            {"id": "c3", "etiqueta": "Compra 3 (unidades, precio, gastos)", "tipo": "texto", "valor": "100 8 5", "ejemplo": "100 8 5"},
            {"id": "c4", "etiqueta": "Compra 4 (unidades, precio, gastos)", "tipo": "texto", "valor": "", "ejemplo": "20 12,5 3"},
            {"id": "c5", "etiqueta": "Compra 5 (unidades, precio, gastos)", "tipo": "texto", "valor": "", "ejemplo": "20 12,5 3"},
            {"id": "vu", "etiqueta": "Unidades que vendes", "valor": 120, "paso": "any", "min": 0},
            {"id": "vp", "etiqueta": "Precio de venta por unidad", "valor": 15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vg", "etiqueta": "Gastos de la venta", "valor": 8, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var L = [], tu = 0, tc = 0;
var ids = ["c1", "c2", "c3", "c4", "c5"];
for (var k = 0; k < ids.length; k++) {
  var s = String(v[ids[k]] || "").trim(); if (!s) continue;
  var x = (s.match(/\d+(?:[.,]\d+)?/g) || []).map(function (y) { return Number(y.replace(",", ".")); });
  if (x.length < 2 || !(x[0] > 0)) return "En la compra " + (k + 1) + " escribe al menos las unidades y el precio.";
  var c = x[0] * x[1] + (x[2] || 0); L.push([k + 1, x[0], c]); tu += x[0]; tc += c;
}
if (!L.length) return "Escribe al menos una compra.";
if (!(v.vu > 0)) return "Pon cuántas unidades vendes.";
if (v.vu > tu + 1e-9) return "Vendes más unidades (" + v.vu + ") de las que compraste (" + tu + ").";
if (isNaN(v.vp) || v.vp < 0) return "Pon el precio de venta.";
var queda = v.vu, coste = 0, det = [];
for (var i = 0; i < L.length && queda > 1e-9; i++) {
  var u = Math.min(queda, L[i][1]), cu = L[i][2] * u / L[i][1];
  coste += cu; queda -= u; det.push(["Sale de la compra " + L[i][0], u + " unidades, coste " + cu.toFixed(2).replace(".", ",") + " €", "texto"]);
}
var vt = v.vu * v.vp - (v.vg > 0 ? v.vg : 0), g = vt - coste, gm = vt - tc / tu * v.vu, ru = tu - v.vu, rc = tc - coste;
var out = [[g >= 0 ? "Ganancia (FIFO)" : "Pérdida (FIFO)", Math.abs(g), "eur"], ["Valor de transmisión (venta − gastos)", vt, "eur"],
           ["Valor de adquisición de lo vendido (FIFO)", coste, "eur"],
           ["Resultado con el precio medio (solo comparación)", gm, "eur"],
           ["Unidades que te quedan", ru, "num"]];
if (ru > 1e-9) out.push(["Coste medio de lo que te queda (por unidad)", rc / ru, "eur"]);
return out.concat(det);
""",
        "explicacion": """
<h2>El criterio FIFO</h2>
<p>Cuando tienes valores homogéneos (las mismas acciones, o participaciones del mismo fondo) comprados en distintas fechas y vendes una parte, la Ley del IRPF (Ley 35/2006, artículo 37.2) considera que vendes primero los que compraste antes: <em>first in, first out</em>. La Agencia Tributaria lo explica en su manual práctico de Renta, en el capítulo de ganancias y pérdidas patrimoniales.</p>
<code class="formula">ganancia = (unidades vendidas · precio − gastos de venta) − coste de las compras más antiguas</code>
<p>El coste de cada compra incluye sus gastos, y si una compra se vende solo en parte, se toma la parte proporcional de su coste y de sus gastos.</p>
<h2>Ejemplo</h2>
<p>Compras 100 acciones a 10 € (5 € de gastos), luego 50 a 14 € (5 €) y luego 100 a 8 € (5 €). Vendes 120 a 15 € con 8 € de gastos: valor de transmisión 1.800 − 8 = 1.792 €. Por FIFO salen las 100 primeras (1.005 €) y 20 de la segunda compra (280 € + 2 € de gastos): 1.287 €. <strong>Ganancia: 505 €</strong>. Con el precio medio te habría salido 584,80 €, pero Hacienda no lo acepta para esto.</p>
<h2>Cómo interpretarlo</h2>
<p>La ganancia o la pérdida se declara en la base del ahorro. Si vendes con pérdidas y vuelves a comprar los mismos valores en los dos meses anteriores o posteriores (un año si no cotizan), la pérdida no se puede compensar hasta que vendas esos valores.</p>
""",
        "faq": [
            ("¿El FIFO va por bróker o por todas mis cuentas?", "Por todas: Hacienda mira todas las acciones iguales que tengas, aunque estén en bancos o brókeres distintos. La compra más antigua puede estar en otra cuenta."),
            ("¿Se aplica también a los fondos de inversión?", "Sí, a las participaciones del mismo fondo. Si traspasas de un fondo a otro sin tributar, las participaciones nuevas conservan las fechas y los valores de compra originales."),
            ("¿Qué pasa con las acciones liberadas o los splits?", "Las acciones recibidas en un split o una ampliación liberada reparten el coste de las antiguas y conservan su antigüedad. Ajusta las unidades y el precio de las compras antes de usar la calculadora."),
        ],
        "relacionadas": ["ganancia-perdida-acciones", "precio-medio-acciones", "impuesto-ganancias-ahorro"],
    },
    {
        "slug": "rentabilidad-ponderada-tiempo",
        "titulo": "Calculadora de rentabilidad ponderada por tiempo (TWR)",
        "titulo_seo": "Rentabilidad ponderada por tiempo (TWR) de una cartera con aportaciones y retiradas",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad ponderada por tiempo (TWR) de tu cartera aunque hayas aportado o retirado dinero, y la rentabilidad anualizada.",
        "palabras": ["rentabilidad ponderada por tiempo", "twr calculadora", "time weighted return", "rentabilidad cartera con aportaciones", "rentabilidad real de mi cartera", "twr fondos"],
        "intro": "Escribe lo que valía la cartera al empezar y, en cada movimiento, dos números separados por un espacio: lo que valía la cartera justo antes del movimiento y el dinero que metiste (en positivo) o sacaste (en negativo). Por ejemplo, «11000 5000». Al final, el valor de hoy.",
        "campos": [
            {"id": "v0", "etiqueta": "Valor de la cartera al empezar", "valor": 10000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "m1", "etiqueta": "Movimiento 1 (valor antes, aportación o retirada)", "tipo": "texto", "valor": "11000 5000", "ejemplo": "11000 5000"},
            {"id": "m2", "etiqueta": "Movimiento 2 (valor antes, aportación o retirada)", "tipo": "texto", "valor": "15200 -2000", "ejemplo": "15200 -2000"},
            {"id": "m3", "etiqueta": "Movimiento 3 (valor antes, aportación o retirada)", "tipo": "texto", "valor": "", "ejemplo": "14000 1000"},
            {"id": "m4", "etiqueta": "Movimiento 4 (valor antes, aportación o retirada)", "tipo": "texto", "valor": "", "ejemplo": "14000 1000"},
            {"id": "m5", "etiqueta": "Movimiento 5 (valor antes, aportación o retirada)", "tipo": "texto", "valor": "", "ejemplo": "14000 1000"},
            {"id": "vf", "etiqueta": "Valor de la cartera hoy", "valor": 14520, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "an", "etiqueta": "Tiempo total transcurrido", "valor": 2, "paso": "any", "min": 0, "unidad": "años", "ayuda": "Para anualizar la rentabilidad. Pon 0 si no te interesa."},
        ],
        "calculo": r"""
function num(t) { t = t.replace(/,$/, ""); if (/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(t)) t = t.replace(/\./g, ""); return Number(t.replace(",", ".")); }
if (!(v.v0 > 0)) return "Pon el valor de la cartera al empezar.";
if (isNaN(v.vf) || v.vf < 0) return "Pon el valor de la cartera hoy.";
var ini = v.v0, f = 1, aport = 0, det = [], n = 0, ids = ["m1", "m2", "m3", "m4", "m5"];
for (var k = 0; k < ids.length; k++) {
  var s = String(v[ids[k]] || "").trim(); if (!s) continue;
  var x = s.split(/[\s;]+/).map(num);
  if (x.length < 2 || isNaN(x[0]) || isNaN(x[1]) || x[0] < 0) return "En el movimiento " + (k + 1) + " escribe el valor antes del movimiento y la aportación (o la retirada en negativo), separados por un espacio.";
  var r = x[0] / ini - 1; f *= 1 + r; n++;
  det.push(["Tramo " + n + " (hasta el movimiento " + (k + 1) + ")", r * 100, "pct"]);
  ini = x[0] + x[1]; aport += x[1];
  if (!(ini > 0)) return "Después del movimiento " + (k + 1) + " la cartera se queda a cero o en negativo: empieza el cálculo después de ese momento.";
}
var rl = v.vf / ini - 1; f *= 1 + rl; n++;
det.push(["Tramo " + n + " (hasta hoy)", rl * 100, "pct"]);
var out = [["Rentabilidad ponderada por tiempo (TWR)", (f - 1) * 100, "pct"]];
if (v.an > 0) out.push(["TWR anualizada", (Math.pow(f, 1 / v.an) - 1) * 100, "pct"]);
out.push(["Ganancia en euros (valor final − inicial − aportaciones netas)", v.vf - v.v0 - aport, "eur"], ["Aportaciones netas", aport, "eur"]);
return out.concat(det);
""",
        "explicacion": """
<h2>Qué es la rentabilidad ponderada por tiempo</h2>
<p>Si metes o sacas dinero de una cartera, comparar el valor final con el inicial no sirve: parte de la subida es dinero tuyo. La TWR (<em>time-weighted return</em>) corta el periodo en tramos en cada movimiento, calcula la rentabilidad de cada tramo y las encadena. Así mide solo lo que han hecho las inversiones, sin que influya cuándo ni cuánto aportaste. Es la medida que usan las gestoras para comparar fondos.</p>
<code class="formula">r<sub>i</sub> = valor antes del movimiento / (valor al empezar el tramo) − 1<br>TWR = (1 + r<sub>1</sub>) · (1 + r<sub>2</sub>) · … · (1 + r<sub>n</sub>) − 1<br>anualizada = (1 + TWR)<sup>1/años</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Empiezas con 10.000 €. Cuando la cartera vale 11.000 € (+10 %) aportas 5.000 € y pasas a 16.000 €. Cuando vale 15.200 € (−5 %) sacas 2.000 € y te quedan 13.200 €. Hoy vale 14.520 € (+10 %). La TWR es 1,10 · 0,95 · 1,10 − 1 = <strong>14,95 %</strong>; en dos años, un 7,22 % anual. En euros has ganado 14.520 − 10.000 − 3.000 = 1.520 €.</p>
<h2>Cómo interpretarlo</h2>
<p>La TWR sirve para comparar tu gestión con un índice o con un fondo. Si quieres saber cuánto ha rendido tu dinero teniendo en cuenta cuándo lo metiste, usa la TIR (rentabilidad ponderada por dinero): puede salir muy distinta si aportaste mucho justo antes de una caída o de una subida.</p>
""",
        "faq": [
            ("¿Qué valor pongo «antes del movimiento»?", "El valor de mercado de la cartera justo antes de meter o sacar el dinero, sin contar ese dinero. Lo ves en el extracto del bróker del día de la aportación."),
            ("¿Por qué la TWR no coincide con la rentabilidad que me da mi bróker?", "Muchos brókeres muestran la rentabilidad ponderada por dinero (TIR) o una simple ganancia entre lo invertido. Si aportaste mucho antes de una subida, la TIR sale más alta que la TWR, y al revés."),
            ("¿Y los dividendos?", "Si se reinvierten o se quedan en la cuenta de la cartera, no son un movimiento: forman parte del valor. Solo cuenta como retirada el dinero que sacas fuera."),
        ],
        "relacionadas": ["tir-inversion", "rentabilidad-cartera", "crecimiento-anual-cagr", "rentabilidad-inversion"],
    },
    {
        "slug": "ratio-calmar",
        "titulo": "Calculadora del ratio de Calmar",
        "titulo_seo": "Ratio de Calmar: rentabilidad anual frente a la máxima caída (drawdown)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el ratio de Calmar de un fondo o una estrategia: la rentabilidad anual compuesta dividida entre la mayor caída (máximo drawdown).",
        "palabras": ["ratio de calmar", "calmar ratio calculadora", "rentabilidad drawdown", "ratio rentabilidad riesgo drawdown", "calmar fondo inversion"],
        "intro": "Pon la rentabilidad anual compuesta (o el valor al principio y al final y los años) y la mayor caída desde un máximo que haya tenido la inversión en ese periodo.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué rentabilidad tienes?", "tipo": "opciones", "valor": "cagr",
             "opciones": [("cagr", "La rentabilidad anual compuesta"), ("val", "El valor inicial, el final y los años")]},
            {"id": "cagr", "etiqueta": "Rentabilidad anual compuesta", "valor": 12, "paso": "any", "unidad": "%",
             "segun": {"modo": {"cagr": "Rentabilidad anual compuesta", "val": None}}},
            {"id": "vi", "etiqueta": "Valor inicial", "valor": 10000, "paso": "any", "min": 0, "unidad": "€",
             "segun": {"modo": {"cagr": None, "val": "Valor inicial"}}},
            {"id": "vf", "etiqueta": "Valor final", "valor": 17623, "paso": "any", "min": 0, "unidad": "€",
             "segun": {"modo": {"cagr": None, "val": "Valor final"}}},
            {"id": "an", "etiqueta": "Años", "valor": 5, "paso": "any", "min": 0, "unidad": "años",
             "segun": {"modo": {"cagr": None, "val": "Años"}}},
            {"id": "dd", "etiqueta": "Máxima caída (drawdown)", "valor": 30, "paso": "any", "min": 0, "max": 100, "unidad": "%", "ayuda": "Escríbela en positivo: una caída del 30 % es 30."},
        ],
        "calculo": r"""
var c;
if (v.modo === "val") {
  if (!(v.vi > 0) || !(v.vf > 0) || !(v.an > 0)) return "Pon el valor inicial, el final y los años.";
  c = Math.pow(v.vf / v.vi, 1 / v.an) - 1;
} else { if (isNaN(v.cagr)) return "Pon la rentabilidad anual."; c = v.cagr / 100; }
var d = Math.abs(v.dd) / 100;
if (!(d > 0) || d >= 1) return "La máxima caída tiene que estar entre 0 y 100 %.";
var cal = c / d, txt;
if (cal < 0) txt = "Negativo: la inversión ha perdido dinero en el periodo.";
else if (cal < 0.5) txt = "Bajo: mucha caída para la rentabilidad que da.";
else if (cal < 1) txt = "Aceptable: lo habitual en renta variable a largo plazo.";
else if (cal < 3) txt = "Bueno: la rentabilidad anual supera la peor caída.";
else txt = "Muy alto: comprueba que el periodo sea lo bastante largo.";
var out = [["Ratio de Calmar", cal, "num"], ["Valoración", txt, "texto"], ["Rentabilidad anual compuesta", c * 100, "pct"],
           ["Subida necesaria para recuperar la caída", d / (1 - d) * 100, "pct"]];
if (c > 0) out.push(["Años para recuperar la caída al ritmo medio", Math.log(1 / (1 - d)) / Math.log(1 + c), "anios"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ratio de Calmar compara lo que gana una inversión al año con lo peor que lo ha pasado quien la tenía: la mayor caída desde un máximo hasta el mínimo siguiente (el máximo <em>drawdown</em>).</p>
<code class="formula">Calmar = rentabilidad anual compuesta / |máxima caída|<br>subida para recuperar = caída / (1 − caída)</code>
<p>En su versión original se calcula con los últimos 36 meses, pero puedes usar cualquier periodo, siempre el mismo para todas las inversiones que compares.</p>
<h2>Ejemplo</h2>
<p>Un fondo que gana un 12 % anual y llegó a caer un 30 %: Calmar = 12 / 30 = <strong>0,40</strong>. Para recuperar una caída del 30 % hace falta subir un 42,86 %, y al 12 % anual eso son unos 3,1 años.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más alto, mejor: más rentabilidad por cada punto de caída que has tenido que aguantar. A diferencia del ratio de Sharpe, que mide la volatilidad, el de Calmar se fija en la peor racha, que es lo que hace que mucha gente venda en mal momento. Un periodo corto sin grandes caídas da ratios engañosamente altos.</p>
""",
        "faq": [
            ("¿De dónde saco la máxima caída?", "De la ficha del fondo (a veces aparece como «máximo drawdown» o «pérdida máxima») o calculándola con los valores liquidativos con la calculadora de máximo drawdown."),
            ("¿Qué es un buen ratio de Calmar?", "Para un fondo de bolsa, por encima de 0,5 está bien y por encima de 1 es muy bueno. Lo importante es comparar inversiones parecidas en el mismo periodo."),
            ("¿En qué se diferencia del ratio de Sterling?", "El de Sterling usa la media de las peores caídas de cada año en lugar de la peor de todas, y suele restarle un 10 %. El de Calmar es más sencillo y más exigente."),
        ],
        "relacionadas": ["maximo-drawdown", "ratio-sharpe", "ratio-sortino", "crecimiento-anual-cagr"],
    },
    {
        "slug": "ampliacion-capital-derechos",
        "titulo": "Calculadora del valor del derecho de suscripción en una ampliación de capital",
        "titulo_seo": "Valor teórico del derecho de suscripción y precio tras una ampliación de capital",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el valor teórico del derecho de suscripción, el precio de la acción tras la ampliación y cuántas acciones nuevas puedes suscribir con tus derechos.",
        "palabras": ["valor teorico derecho de suscripcion", "ampliacion de capital calculadora", "derechos de suscripcion cuanto valen", "precio ex derecho", "acudir a ampliacion de capital", "ampliacion liberada"],
        "intro": "Pon el precio de la acción antes de la ampliación, el precio al que se emiten las nuevas (0 si es una ampliación liberada) y la proporción: cuántas acciones nuevas se dan por cada tantas antiguas.",
        "campos": [
            {"id": "p", "etiqueta": "Precio de la acción antes de la ampliación", "valor": 10, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "e", "etiqueta": "Precio de emisión de las acciones nuevas", "valor": 7, "paso": "any", "min": 0, "unidad": "€", "ayuda": "0 si es una ampliación liberada (gratis)."},
            {"id": "n", "etiqueta": "Acciones nuevas…", "valor": 1, "paso": "any", "min": 0},
            {"id": "a", "etiqueta": "…por cada tantas acciones antiguas", "valor": 4, "paso": "any", "min": 0},
            {"id": "mias", "etiqueta": "Acciones que tienes", "valor": 1000, "paso": 1, "min": 0},
        ],
        "calculo": r"""
if (!(v.p > 0)) return "Pon el precio de la acción.";
if (!(v.n > 0) || !(v.a > 0)) return "Pon la proporción de la ampliación, por ejemplo 1 nueva por cada 4 antiguas.";
if (isNaN(v.e) || v.e < 0) return "Pon el precio de emisión (0 si es liberada).";
if (v.e >= v.p) return "El precio de emisión es igual o mayor que el de la acción: el derecho no tiene valor teórico y no compensa acudir.";
var d = (v.p - v.e) * v.n / (v.a + v.n), ex = (v.a * v.p + v.n * v.e) / (v.a + v.n);
var m = v.mias > 0 ? v.mias : 0, nuevas = Math.floor(m * v.n / v.a + 1e-9), sobran = m - nuevas * v.a / v.n;
return [["Valor teórico del derecho", d, "eur"], ["Precio teórico de la acción tras la ampliación", ex, "eur"],
        ["Derechos que recibes (uno por acción)", m, "int"], ["Derechos necesarios por acción nueva", v.a / v.n, "num"],
        ["Acciones nuevas que puedes suscribir", nuevas, "int"], ["Lo que pagas por ellas", nuevas * v.e, "eur"],
        ["Derechos que te sobran", Math.round(sobran * 1e6) / 1e6, "num"],
        ["Si vendes todos los derechos, cobras (teórico)", m * d, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una ampliación de capital, la empresa emite acciones nuevas, normalmente por debajo del precio de mercado. Para que los accionistas no pierdan, cada acción antigua recibe un derecho de suscripción. Su valor teórico es la parte de la acción que se «diluye»:</p>
<code class="formula">derecho = (P − E) · N / (A + N)<br>precio tras la ampliación = (A · P + N · E) / (A + N)</code>
<p>P es el precio antes de la ampliación, E el de emisión, y se dan N acciones nuevas por cada A antiguas.</p>
<h2>Ejemplo</h2>
<p>La acción cotiza a 10 € y se emite 1 nueva a 7 € por cada 4 antiguas. El derecho vale (10 − 7) · 1 / 5 = <strong>0,60 €</strong> y la acción queda en (4 · 10 + 7) / 5 = 9,40 €. Con 1.000 acciones recibes 1.000 derechos y puedes suscribir 250 acciones nuevas pagando 1.750 €, o vender los derechos por unos 600 €.</p>
<h2>Cómo interpretarlo</h2>
<p>En teoría, acudir o vender los derechos da lo mismo: lo que pierde tu acción lo compensa el derecho. Lo que no debes hacer es no hacer nada, porque los derechos caducan. En la práctica, el derecho cotiza en bolsa durante el periodo de suscripción y su precio puede apartarse del teórico.</p>
<h2>Impuestos en España</h2>
<p>Según el manual de la Renta de la Agencia Tributaria, el importe de la venta de derechos de suscripción de valores cotizados es una ganancia patrimonial del año en que los vendes, sin valor de adquisición, y el banco o el bróker practica una retención del 19 % sobre lo que cobras.</p>
""",
        "faq": [
            ("¿Qué es una ampliación liberada?", "Una en la que las acciones nuevas se dan gratis (precio de emisión 0), con cargo a reservas. Pon 0 en el precio de emisión: el derecho vale P · N / (A + N)."),
            ("¿Qué hago con los derechos que me sobran?", "Puedes venderlos en bolsa o comprar los que te falten para completar una acción nueva más. Si no haces nada, el banco suele venderlos al final del periodo, pero no siempre."),
            ("¿Cómo tributa la venta de derechos?", "Desde 2017, como ganancia patrimonial en la base del ahorro, con una retención del 19 % que aplica la entidad depositaria (manual práctico de la Renta de la Agencia Tributaria)."),
        ],
        "relacionadas": ["split-acciones", "precio-medio-acciones", "ganancia-perdida-acciones", "per-acciones"],
    },
    {
        "slug": "split-acciones",
        "titulo": "Calculadora de split y contrasplit de acciones",
        "titulo_seo": "Split o contrasplit: cuántas acciones tendrás y a qué precio",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántas acciones tendrás y a qué precio tras un split (desdoblamiento) o un contrasplit (agrupación), y tu nuevo precio medio de compra.",
        "palabras": ["split acciones calculadora", "contrasplit calculadora", "reverse split", "desdoblamiento de acciones", "agrupacion de acciones", "split 4 por 1", "precio despues del split"],
        "intro": "Pon cuántas acciones tienes, su precio y la proporción del split: cuántas acciones nuevas se dan por cada tantas antiguas. Un split 4 por 1 es «4 por cada 1»; un contrasplit 1 por 10 es «1 por cada 10».",
        "campos": [
            {"id": "acc", "etiqueta": "Acciones que tienes", "valor": 30, "paso": "any", "min": 0},
            {"id": "pr", "etiqueta": "Precio de la acción antes", "valor": 150, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pm", "etiqueta": "Tu precio medio de compra (opcional)", "valor": 120, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "n", "etiqueta": "Acciones nuevas…", "valor": 3, "paso": "any", "min": 0},
            {"id": "a", "etiqueta": "…por cada tantas acciones antiguas", "valor": 1, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.acc > 0) || !(v.pr > 0)) return "Pon las acciones que tienes y su precio.";
if (!(v.n > 0) || !(v.a > 0)) return "Pon la proporción, por ejemplo 4 nuevas por cada 1 antigua.";
var f = v.n / v.a, tot = v.acc * f, ent = Math.floor(tot + 1e-9), fr = tot - ent, np = v.pr / f;
var out = [["Acciones después", ent, "int"], ["Precio teórico después", np, "eur"],
           ["Valor de tu posición (no cambia)", v.acc * v.pr, "eur"],
           ["Tipo de operación", f > 1 ? "Split: más acciones, más baratas" : (f < 1 ? "Contrasplit: menos acciones, más caras" : "Sin cambio"), "texto"]];
if (fr > 1e-6) out.push(["Fracción de acción que sobra", Math.round(fr * 1e6) / 1e6, "num"], ["Se suele pagar en efectivo, aprox.", fr * np, "eur"]);
if (v.pm > 0) out.push(["Tu nuevo precio medio de compra", v.pm / f, "eur"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un split la empresa divide cada acción en varias; en un contrasplit junta varias en una. Tu dinero no cambia: cambian el número de acciones y el precio en la misma proporción.</p>
<code class="formula">factor = acciones nuevas / acciones antiguas<br>acciones después = acciones · factor<br>precio después = precio / factor &nbsp;·&nbsp; precio medio después = precio medio / factor</code>
<h2>Ejemplos</h2>
<p>Tienes 30 acciones a 150 € y hay un split 3 por 1: pasas a <strong>90 acciones a 50 €</strong>, y tu precio medio de 120 € queda en 40 €. En un contrasplit 1 por 10 con 125 acciones a 0,50 €, tendrías 12,5 acciones: te dan 12 acciones a 5 € y la media acción que sobra se suele pagar en efectivo (unos 2,50 €).</p>
<h2>Cómo interpretarlo</h2>
<p>Un split no te hace ganar ni perder: solo abarata la acción para que sea más fácil comprarla. Un contrasplit suele hacerse cuando la cotización ha caído mucho. Para Hacienda, las acciones que tienes después conservan la fecha de compra y el coste total de las originales.</p>
""",
        "faq": [
            ("¿Tengo que pagar impuestos por un split?", "No: no hay venta. Solo se reparte el coste de compra entre más (o menos) acciones. Si en un contrasplit te pagan en efectivo la fracción sobrante, eso sí es una venta de esa parte."),
            ("¿Por qué después del split la cotización no es exactamente la teórica?", "Porque el mercado sigue moviéndose. El precio teórico es el de cierre dividido por el factor; a partir de ahí cotiza libremente."),
            ("¿Cómo pongo un split 3 por 2?", "Escribe 3 nuevas por cada 2 antiguas: factor 1,5. Con 100 acciones a 30 € tendrías 150 a 20 €."),
        ],
        "relacionadas": ["precio-medio-acciones", "ampliacion-capital-derechos", "ganancia-perdida-acciones", "per-acciones"],
    },
    {
        "slug": "rentabilidad-bono-cupon-corrido",
        "titulo": "Calculadora del cupón corrido y el precio sucio de un bono",
        "titulo_seo": "Cupón corrido y precio sucio de un bono entre dos fechas de cupón",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el cupón corrido de un bono o una obligación entre dos fechas de cupón y el precio sucio que pagas al comprarlo, con varias bases de cálculo.",
        "palabras": ["cupon corrido calculadora", "precio sucio bono", "precio limpio y precio sucio", "intereses devengados bono", "comprar bono entre cupones", "cupon corrido bonos del estado"],
        "intro": "Pon el nominal que compras, el cupón anual, cada cuánto paga, la fecha del último cupón, la fecha de compra (liquidación) y el precio limpio en porcentaje del nominal que ves en la cotización.",
        "campos": [
            {"id": "nom", "etiqueta": "Nominal que compras", "valor": 1000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "cup", "etiqueta": "Cupón anual", "valor": 3, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "fr", "etiqueta": "Pago del cupón", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Anual"), ("2", "Semestral"), ("4", "Trimestral"), ("12", "Mensual")]},
            {"id": "f0", "etiqueta": "Fecha del último cupón pagado", "tipo": "fecha", "valor": "2026-06-15"},
            {"id": "fl", "etiqueta": "Fecha de compra (liquidación)", "tipo": "fecha", "valor": "2026-10-01"},
            {"id": "pl", "etiqueta": "Precio limpio (cotización)", "valor": 98.5, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "base", "etiqueta": "Base de cálculo", "tipo": "opciones", "valor": "aa",
             "opciones": [("aa", "Real/real (bonos del Estado y la mayoría de bonos en euros)"), ("365", "Real/365"), ("360", "Real/360"), ("30", "30/360")]},
        ],
        "calculo": r"""
if (!(v.nom > 0)) return "Pon el nominal.";
if (isNaN(v.cup) || v.cup < 0) return "Pon el cupón anual.";
if (!v.f0 || !v.fl) return "Pon las dos fechas.";
var a = new Date(v.f0 + "T00:00:00Z"), b = new Date(v.fl + "T00:00:00Z");
if (isNaN(a) || isNaN(b)) return "Revisa las fechas.";
var fr = Number(v.fr), m = 12 / fr, nx = new Date(a.getTime()); nx.setUTCMonth(nx.getUTCMonth() + m);
if (b < a) return "La fecha de compra tiene que ser posterior al último cupón.";
if (b >= nx) return "Entre el último cupón y la compra ya se ha pagado otro cupón: pon la fecha del cupón más reciente.";
var dia = 864e5, d = Math.round((b - a) / dia), per = Math.round((nx - a) / dia), cpn = v.nom * v.cup / 100 / fr, cc;
if (v.base === "aa") cc = cpn * d / per;
else if (v.base === "365") cc = v.nom * v.cup / 100 * d / 365;
else if (v.base === "360") cc = v.nom * v.cup / 100 * d / 360;
else {
  var d1 = Math.min(a.getUTCDate(), 30), d2 = b.getUTCDate(); if (d2 === 31 && d1 === 30) d2 = 30;
  var d30 = 360 * (b.getUTCFullYear() - a.getUTCFullYear()) + 30 * (b.getUTCMonth() - a.getUTCMonth()) + (d2 - d1);
  cc = v.nom * v.cup / 100 * d30 / 360; d = d30;
}
var limpio = v.nom * v.pl / 100;
return [["Cupón corrido", cc, "eur"], ["Precio sucio (lo que pagas)", limpio + cc, "eur"], ["Precio limpio", limpio, "eur"],
        ["Precio sucio en % del nominal", (limpio + cc) / v.nom * 100, "pct"],
        ["Días desde el último cupón", d, "dias"], ["Próximo cupón", nx.toISOString().slice(0, 10).split("-").reverse().join("/"), "texto"],
        ["Importe del próximo cupón", cpn, "eur"]];
""",
        "explicacion": """
<h2>Precio limpio, cupón corrido y precio sucio</h2>
<p>Los bonos cotizan a precio <em>limpio</em>, en porcentaje del nominal y sin los intereses acumulados. Pero quien vende tiene derecho a la parte del cupón que se ha generado desde el último pago, así que el comprador se la paga aparte: es el cupón corrido. Lo que pagas en total es el precio sucio.</p>
<code class="formula">cupón corrido = cupón del periodo · días desde el último cupón / días del periodo (real/real)<br>precio sucio = nominal · precio limpio / 100 + cupón corrido</code>
<p>Con otras bases se usa el cupón anual · días / 365, / 360 o con meses de 30 días (30/360).</p>
<h2>Ejemplo</h2>
<p>Compras 1.000 € nominales de un bono al 3 % anual que pagó el último cupón el 15/06/2026, con liquidación el 01/10/2026 y precio limpio del 98,50 %. Han pasado 108 días de un periodo de 365: cupón corrido = 30 · 108 / 365 = <strong>8,88 €</strong>. Pagas 985 + 8,88 = 993,88 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El cupón corrido no es un coste: lo recuperas en el próximo cupón, que cobras entero. Fíjate en la fecha de liquidación, que suele ser uno o dos días hábiles después de la orden, y en la base de cálculo que indique el folleto de emisión.</p>
""",
        "faq": [
            ("¿Qué base de cálculo uso?", "La que diga el folleto del bono. Los bonos y obligaciones del Estado español y la mayoría de bonos en euros usan real/real; muchos bonos de empresas de EE. UU. usan 30/360."),
            ("¿Qué pasa si compro justo antes del pago del cupón?", "Pagas casi un cupón entero como cupón corrido y unos días después cobras el cupón completo: te sale igual. Por eso el momento de compra no importa en sí, solo el precio."),
            ("¿Por qué el precio limpio y no el sucio?", "Porque el sucio da un salto cada vez que se paga un cupón aunque el bono no haya cambiado de valor. El limpio permite comparar precios entre días."),
        ],
        "relacionadas": ["precio-bono-tir", "duracion-bono", "rentabilidad-letras-del-tesoro"],
    },
{
        "slug": "ratio-treynor",
        "titulo": "Ratio de Treynor de un fondo o una cartera",
        "titulo_seo": "Calcular el ratio de Treynor: rentabilidad extra por unidad de beta",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el ratio de Treynor de un fondo o una cartera con su rentabilidad, la beta y el tipo sin riesgo, y compáralo con el del índice.",
        "palabras": ["ratio de treynor", "indice de treynor", "calcular treynor", "treynor formula", "treynor fondo de inversion", "rentabilidad ajustada al riesgo beta", "treynor vs sharpe"],
        "intro": "Pon la rentabilidad anual del fondo o la cartera, su beta frente al índice y la rentabilidad de un activo sin riesgo (por ejemplo, las Letras del Tesoro). Si pones la del índice, te decimos si lo ha batido.",
        "campos": [
            {"id": "rp", "etiqueta": "Rentabilidad anual de la cartera", "valor": 10, "paso": "any", "unidad": "%"},
            {"id": "rf", "etiqueta": "Rentabilidad sin riesgo", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "b", "etiqueta": "Beta de la cartera", "valor": 1.2, "paso": "any"},
            {"id": "rm", "etiqueta": "Rentabilidad anual del índice (opcional)", "valor": 8, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var rp = +v.rp, rf = +v.rf, b = +v.b, rm = v.rm === "" ? NaN : +v.rm;
if (!(b > 0)) return "Pon una beta mayor que cero. Con beta cero o negativa el ratio de Treynor no tiene sentido.";
var t = (rp - rf) / b, r = [["Ratio de Treynor", t, "num"], ["Rentabilidad por encima del activo sin riesgo", rp - rf, "pct"]];
if (isFinite(rm)) {
  var tm = rm - rf;
  r.push(["Ratio de Treynor del índice (beta 1)", tm, "num"]);
  r.push(["Resultado", t > tm ? "La cartera compensa mejor su riesgo de mercado que el índice" : (t < tm ? "El índice compensa mejor el riesgo de mercado que la cartera" : "Igual que el índice"), "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ratio de Treynor mide cuánta rentabilidad extra (por encima de un activo sin riesgo) consigue una cartera por cada unidad de riesgo de mercado, medido con la beta. Se parece al ratio de Sharpe, pero en lugar de la volatilidad total usa solo la parte del riesgo que no se puede eliminar diversificando:</p>
<code class="formula">Treynor = (rentabilidad de la cartera − rentabilidad sin riesgo) ÷ beta<br>Treynor del índice = rentabilidad del índice − rentabilidad sin riesgo</code>
<h2>Ejemplo</h2>
<p>Un fondo que ha ganado un 10 % con una beta de 1,2, cuando las Letras daban un 3 %, tiene un Treynor de (10 − 3) ÷ 1,2 = <strong>5,83</strong>. Si el índice ganó un 8 %, su Treynor es 5. El fondo ha compensado mejor el riesgo de mercado que ha asumido.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más alto, mejor. Sirve sobre todo para comparar fondos o carteras bien diversificadas, porque ignora el riesgo propio de cada empresa; para una cartera con pocas acciones es mejor el ratio de Sharpe. Usa rentabilidades y betas del mismo periodo y frente al mismo índice, y ten en cuenta que la rentabilidad pasada no garantiza la futura.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre el ratio de Treynor y el de Sharpe?", "Los dos miden la rentabilidad extra por unidad de riesgo, pero Sharpe usa la volatilidad total y Treynor solo la beta, el riesgo de mercado."),
            ("¿Qué es un buen ratio de Treynor?", "No hay una cifra fija: se compara con el del índice de referencia y con el de otros fondos del mismo tipo y periodo. Mejor cuanto más alto."),
            ("¿Qué tipo sin riesgo uso?", "Lo habitual es la rentabilidad de las Letras del Tesoro o de un depósito a corto plazo en la misma moneda y periodo."),
        ],
        "relacionadas": ["ratio-sharpe", "beta-accion", "rentabilidad-exigida-capm", "ratio-sortino"],
    },
    {
        "slug": "alfa-de-jensen",
        "titulo": "Alfa de Jensen de un fondo o una acción",
        "titulo_seo": "Calcular el alfa de Jensen: cuánto bate un fondo a lo que pide el CAPM",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el alfa de Jensen: la rentabilidad de un fondo o una acción por encima de la que le correspondería por su beta según el modelo CAPM.",
        "palabras": ["alfa de jensen", "alpha de jensen", "calcular alfa fondo", "alfa capm", "alfa de un fondo de inversion", "jensen alpha", "rentabilidad anormal"],
        "intro": "Pon la rentabilidad anual del fondo, la del índice de referencia, la del activo sin riesgo y la beta del fondo frente a ese índice, todas del mismo periodo.",
        "campos": [
            {"id": "rp", "etiqueta": "Rentabilidad anual del fondo", "valor": 10, "paso": "any", "unidad": "%"},
            {"id": "rm", "etiqueta": "Rentabilidad anual del índice", "valor": 8, "paso": "any", "unidad": "%"},
            {"id": "rf", "etiqueta": "Rentabilidad sin riesgo", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "b", "etiqueta": "Beta del fondo", "valor": 1.2, "paso": "any"},
        ],
        "calculo": r"""
var rp = +v.rp, rm = +v.rm, rf = +v.rf, b = +v.b;
if (![rp, rm, rf, b].every(isFinite)) return "Rellena las cuatro casillas.";
var esp = rf + b * (rm - rf), a = rp - esp;
return [["Alfa de Jensen", a, "pct"], ["Rentabilidad esperada según el CAPM", esp, "pct"], ["Rentabilidad real del fondo", rp, "pct"],
        ["Resultado", a > 0 ? "El fondo ha ganado más de lo que le corresponde por su riesgo de mercado" : (a < 0 ? "El fondo ha ganado menos de lo que le corresponde por su riesgo de mercado" : "El fondo ha ganado justo lo que le corresponde"), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El alfa de Jensen compara lo que ha ganado un fondo con lo que debería haber ganado según su riesgo de mercado. Esa rentabilidad «justa» la da el modelo CAPM: la rentabilidad sin riesgo más la beta multiplicada por la prima del mercado. La diferencia es el alfa, lo que el gestor ha aportado (o restado):</p>
<code class="formula">rentabilidad esperada = sin riesgo + beta × (índice − sin riesgo)<br>alfa = rentabilidad del fondo − rentabilidad esperada</code>
<h2>Ejemplo</h2>
<p>Un fondo con beta 1,2 ha ganado un 10 % en un año en el que el índice ganó un 8 % y las Letras, un 3 %. Según el CAPM le correspondía un 3 + 1,2 × (8 − 3) = 9 %. Su alfa es de <strong>+1 punto</strong>: ha ganado un punto más de lo que explica su riesgo.</p>
<h2>Cómo interpretarlo</h2>
<p>Un alfa positivo indica que el fondo ha batido lo que pedía su riesgo; uno negativo, que se ha quedado corto. Usa la rentabilidad del fondo después de comisiones, que es la que recibes tú. Un alfa de un solo año puede ser suerte: es más fiable mirar periodos de 3 a 5 años y compararlo con otros fondos de la misma categoría.</p>
""",
        "faq": [
            ("¿Qué significa un alfa negativo?", "Que el fondo ha ganado menos de lo que le correspondía por el riesgo de mercado que ha asumido. Muchos fondos de gestión activa tienen alfa negativo después de comisiones."),
            ("¿Qué diferencia hay entre el alfa y la beta?", "La beta mide cuánto se mueve el fondo con el mercado; el alfa, lo que gana o pierde por encima de lo que explica esa beta."),
            ("¿Se usa la rentabilidad antes o después de comisiones?", "Para saber lo que te aporta el fondo a ti, después de comisiones."),
        ],
        "relacionadas": ["rentabilidad-exigida-capm", "beta-accion", "ratio-sharpe", "fondo-indexado-vs-gestionado"],
    },
    {
        "slug": "tracking-error-ratio-informacion",
        "titulo": "Tracking error y ratio de información de un fondo",
        "titulo_seo": "Calcular el tracking error y el ratio de información de un fondo frente a su índice",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el tracking error de un fondo frente a su índice de referencia, la rentabilidad diferencial anual y el ratio de información.",
        "palabras": ["tracking error", "calcular tracking error", "ratio de informacion", "information ratio", "error de seguimiento fondo", "tracking error fondo indexado", "tracking difference"],
        "intro": "Escribe las rentabilidades del fondo y las del índice en los mismos periodos, en %, separadas por punto y coma o espacios, y elige cada cuánto son (mensuales, semanales…).",
        "campos": [
            {"id": "f", "etiqueta": "Rentabilidades del fondo (%)", "tipo": "texto", "valor": "1,2; -0,5; 2,0; 0,8; -1,4; 1,6; 0,9; -0,2; 2,3; 0,4; -0,7; 1,5", "ejemplo": "1,2; -0,5; 2,0"},
            {"id": "i", "etiqueta": "Rentabilidades del índice (%)", "tipo": "texto", "valor": "1,0; -0,8; 1,9; 0,5; -1,2; 1,4; 1,1; -0,4; 2,0; 0,5; -0,9; 1,2", "ejemplo": "1,0; -0,8; 1,9"},
            {"id": "k", "etiqueta": "Cada rentabilidad es", "tipo": "opciones", "valor": 12, "opciones": [(12, "Mensual"), (52, "Semanal"), (252, "Diaria (días de bolsa)"), (4, "Trimestral"), (1, "Anual")]},
        ],
        "calculo": r"""
var leer = function (t) { return String(t || "").replace(/%/g, " ").trim().split(/[;\s]+/).filter(Boolean).map(function (x) { return Number(x.replace(",", ".")); }); };
var f = leer(v.f), ix = leer(v.i), k = +v.k;
if (f.some(isNaN) || ix.some(isNaN)) return "Escribe solo números separados por punto y coma o espacios (usa la coma para los decimales).";
if (f.length !== ix.length) return "Hay " + f.length + " rentabilidades del fondo y " + ix.length + " del índice: tienen que ser las mismas.";
if (f.length < 3) return "Escribe al menos 3 periodos (mejor 12 o más).";
var n = f.length, d = [], m = 0, s = 0;
for (var j = 0; j < n; j++) { d.push(f[j] - ix[j]); m += (f[j] - ix[j]) / n; }
for (j = 0; j < n; j++) s += Math.pow(d[j] - m, 2);
var sd = Math.sqrt(s / (n - 1)), te = sd * Math.sqrt(k), act = m * k;
var r = [["Tracking error anualizado", te, "pct"], ["Tracking error por periodo", sd, "pct"], ["Diferencia media por periodo", m, "pct"], ["Diferencia anual aproximada", act, "pct"]];
if (te > 0) r.push(["Ratio de información", act / te, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tracking error (error de seguimiento) mide cuánto se separa un fondo de su índice de un periodo a otro: es la desviación típica de la diferencia entre la rentabilidad del fondo y la del índice. Se anualiza multiplicando por la raíz del número de periodos del año. El ratio de información divide la diferencia media anual entre ese tracking error, y dice si apartarse del índice ha merecido la pena:</p>
<code class="formula">diferencia = rentabilidad del fondo − rentabilidad del índice (cada periodo)<br>tracking error anual = desviación típica de las diferencias × √periodos al año<br>ratio de información = diferencia media × periodos al año ÷ tracking error anual</code>
<h2>Ejemplo</h2>
<p>Con las 12 rentabilidades mensuales de ejemplo, el fondo gana de media 0,133 puntos al mes más que el índice (1,6 al año) y la diferencia varía con una desviación de 0,192 puntos al mes. El tracking error anual es 0,192 × √12 = <strong>0,67 %</strong> y el ratio de información, 1,6 ÷ 0,67 ≈ 2,4.</p>
<h2>Cómo interpretarlo</h2>
<p>En un fondo indexado o un ETF, el tracking error debería ser muy bajo (por debajo de 0,5 % suele considerarse bueno) y la diferencia media, cercana a las comisiones con signo negativo. En un fondo de gestión activa se espera más tracking error; un ratio de información por encima de 0,5 se considera bueno, y por encima de 1, excelente. Usa siempre rentabilidades del mismo periodo y del mismo índice que el fondo dice seguir.</p>
""",
        "faq": [
            ("¿Qué es un buen tracking error para un fondo indexado?", "Cuanto más bajo, mejor: los buenos fondos indexados y ETF sobre índices grandes suelen estar por debajo del 0,5 % anual."),
            ("¿Qué diferencia hay entre tracking error y tracking difference?", "La tracking difference es cuánto rinde el fondo de más o de menos que el índice en total; el tracking error, cuánto varía esa diferencia de un periodo a otro."),
            ("¿Qué indica el ratio de información?", "Cuánta rentabilidad extra consigue el gestor por cada punto que se aparta del índice. Por encima de 0,5 se considera bueno."),
        ],
        "relacionadas": ["fondo-indexado-vs-gestionado", "beta-accion", "ratio-sharpe", "comisiones-fondos-inversion"],
    },
    {
        "slug": "precio-valor-contable",
        "titulo": "Precio/valor contable (P/VC) de una acción",
        "titulo_seo": "Calcular el ratio precio/valor contable (P/VC o P/B) y el valor contable por acción",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el valor contable por acción y el ratio precio/valor contable (P/VC) de una empresa, con su capitalización y, si quieres, el ROE y el PER.",
        "palabras": ["precio valor contable", "ratio p/vc", "price to book", "p/b ratio", "valor contable por accion", "valor en libros accion", "calcular pvc", "precio sobre valor en libros"],
        "intro": "Pon la cotización de la acción, el patrimonio neto de la empresa (sus fondos propios, en el balance) y el número de acciones. Si añades el beneficio neto, también te damos el ROE y el PER.",
        "campos": [
            {"id": "p", "etiqueta": "Precio de la acción", "valor": 12, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pn", "etiqueta": "Patrimonio neto de la empresa", "valor": 500, "paso": "any", "unidad": "millones de €"},
            {"id": "n", "etiqueta": "Número de acciones", "valor": 50, "paso": "any", "min": 0, "unidad": "millones"},
            {"id": "bn", "etiqueta": "Beneficio neto anual (opcional)", "valor": 60, "paso": "any", "unidad": "millones de €"},
        ],
        "calculo": r"""
var p = +v.p, pn = +v.pn, n = +v.n, bn = v.bn === "" ? NaN : +v.bn;
if (!(p > 0 && n > 0)) return "Pon el precio de la acción y el número de acciones.";
if (!(pn > 0)) return "Con un patrimonio neto negativo o nulo, el ratio P/VC no tiene sentido.";
var vc = pn / n, r = [["Ratio precio/valor contable (P/VC)", p / vc, "num"], ["Valor contable por acción", vc, "eur"], ["Capitalización (millones de €)", p * n, "num"]];
if (isFinite(bn) && bn !== 0) { r.push(["ROE (rentabilidad sobre fondos propios)", bn / pn * 100, "pct"]); if (bn > 0) r.push(["PER", p * n / bn, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El valor contable es lo que vale la empresa según su balance: el patrimonio neto, lo que queda de sus activos después de restar todas sus deudas. El ratio precio/valor contable (P/VC, o P/B en inglés) compara lo que paga la bolsa por cada acción con ese valor:</p>
<code class="formula">valor contable por acción = patrimonio neto ÷ número de acciones<br>P/VC = precio de la acción ÷ valor contable por acción<br>ROE = beneficio neto ÷ patrimonio neto · PER = capitalización ÷ beneficio neto</code>
<h2>Ejemplo</h2>
<p>Una empresa con 500 millones de patrimonio neto y 50 millones de acciones tiene un valor contable de 10 € por acción. Si cotiza a 12 €, su P/VC es <strong>1,2</strong>: la bolsa paga un 20 % más que su valor en libros. Con 60 millones de beneficio, su ROE es del 12 % y su PER, de 10.</p>
<h2>Cómo interpretarlo</h2>
<p>Un P/VC por debajo de 1 significa que la acción cotiza por menos de su valor en libros: puede ser una oportunidad o una señal de que el mercado duda de sus activos o de su rentabilidad. El ratio es útil para bancos, aseguradoras y empresas con muchos activos físicos, y poco para tecnológicas o empresas cuyo valor está en marcas y patentes que no aparecen en el balance. Compáralo con el ROE: un P/VC alto suele estar justificado si la empresa saca mucha rentabilidad a sus fondos propios.</p>
""",
        "faq": [
            ("¿Qué significa un P/VC menor que 1?", "Que la acción cotiza por debajo de su valor contable. Puede estar barata o el mercado puede pensar que sus activos valen menos de lo que dice el balance."),
            ("¿Dónde encuentro el patrimonio neto de una empresa?", "En su balance, en las cuentas anuales o los informes trimestrales, como «patrimonio neto» o «fondos propios» atribuidos a la sociedad dominante."),
            ("¿Qué es un buen ratio P/VC?", "Depende del sector y del ROE. Se compara con empresas parecidas y con el histórico de la propia empresa."),
        ],
        "relacionadas": ["per-acciones", "valor-intrinseco-graham", "rentabilidad-total-accion", "valoracion-dcf"],
    },
{
        "slug": "ev-ebitda-valoracion",
        "titulo": "Valor de empresa (EV) y múltiplo EV/EBITDA",
        "titulo_seo": "Calcular el valor de empresa (EV) y el múltiplo EV/EBITDA, con el precio por acción según un múltiplo",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el valor de empresa (EV) con la capitalización, la deuda y la caja, el múltiplo EV/EBITDA y el precio por acción que saldría con otro múltiplo.",
        "palabras": ["ev/ebitda", "enterprise value", "valor de empresa", "calcular ev ebitda", "multiplo ebitda", "valorar empresa por ebitda", "deuda neta y capitalizacion", "valor empresa formula"],
        "intro": "Pon la capitalización bursátil, la deuda financiera, la caja y el EBITDA anual, todo en millones. Si pones un múltiplo objetivo y el número de acciones, te decimos el precio por acción que saldría.",
        "campos": [
            {"id": "cap", "etiqueta": "Capitalización bursátil", "valor": 600, "paso": "any", "min": 0, "unidad": "millones de €"},
            {"id": "deu", "etiqueta": "Deuda financiera", "valor": 300, "paso": "any", "min": 0, "unidad": "millones de €"},
            {"id": "caja", "etiqueta": "Caja y equivalentes", "valor": 100, "paso": "any", "min": 0, "unidad": "millones de €"},
            {"id": "min", "etiqueta": "Intereses minoritarios (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "millones de €"},
            {"id": "e", "etiqueta": "EBITDA anual", "valor": 100, "paso": "any", "unidad": "millones de €"},
            {"id": "mo", "etiqueta": "Múltiplo EV/EBITDA objetivo (opcional)", "valor": 10, "paso": "any", "min": 0},
            {"id": "acc", "etiqueta": "Número de acciones (opcional)", "valor": 50, "paso": "any", "min": 0, "unidad": "millones"},
        ],
        "calculo": r"""
var cap = +v.cap, deu = +v.deu || 0, caja = +v.caja || 0, mi = +v.min || 0, e = +v.e, mo = +v.mo || 0, acc = +v.acc || 0;
if (!(cap > 0)) return "Pon la capitalización bursátil.";
var dn = deu - caja, ev = cap + dn + mi, r = [["Valor de empresa (EV, millones)", ev, "num"], ["Deuda neta (millones)", dn, "num"]];
if (!(e > 0)) { r.push(["Aviso", "Con un EBITDA negativo o nulo el múltiplo EV/EBITDA no tiene sentido", "texto"]); return r; }
r.push(["Múltiplo EV/EBITDA", ev / e, "num"]);
if (mo > 0) {
  var capo = mo * e - dn - mi;
  r.push(["Capitalización con el múltiplo objetivo (millones)", capo, "num"]);
  r.push(["Subida o bajada respecto a la cotización", (capo / cap - 1) * 100, "pct"]);
  if (acc > 0) { r.push(["Precio por acción actual", cap / acc, "eur"]); r.push(["Precio por acción con el múltiplo objetivo", capo / acc, "eur"]); }
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El valor de empresa (EV, enterprise value) es lo que costaría comprar la empresa entera: sus acciones y también su deuda, menos la caja que trae dentro. Al dividirlo entre el EBITDA (el resultado antes de intereses, impuestos, amortizaciones y depreciaciones) sale un múltiplo que permite comparar empresas con distinta deuda:</p>
<code class="formula">deuda neta = deuda financiera − caja<br>EV = capitalización + deuda neta + minoritarios<br>múltiplo = EV ÷ EBITDA<br>capitalización con un múltiplo = múltiplo × EBITDA − deuda neta − minoritarios</code>
<h2>Ejemplo</h2>
<p>Una empresa que vale 600 millones en bolsa, con 300 millones de deuda y 100 de caja, tiene un EV de 600 + 200 = 800 millones. Con un EBITDA de 100 millones, cotiza a <strong>8 veces EBITDA</strong>. Si empresas parecidas cotizan a 10 veces, su EV sería de 1.000 millones y su capitalización, de 800: un 33 % más, 16 € por acción en lugar de 12 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El múltiplo EV/EBITDA solo tiene sentido comparado con empresas del mismo sector y con el histórico de la propia empresa: los sectores que crecen mucho o tienen márgenes altos cotizan a múltiplos mayores. Un múltiplo bajo puede indicar que la empresa está barata o que el mercado espera que su EBITDA baje. El EBITDA no tiene en cuenta las inversiones que necesita el negocio, así que conviene mirarlo junto al flujo de caja libre.</p>
""",
        "faq": [
            ("¿Qué es un buen múltiplo EV/EBITDA?", "Depende del sector y del crecimiento. Muchas empresas maduras cotizan entre 6 y 12 veces EBITDA, pero lo importante es compararlo con empresas parecidas."),
            ("¿Por qué se suma la deuda y se resta la caja?", "Porque quien compra la empresa entera asume su deuda, pero también se queda con su caja, que puede usar para pagar parte de esa deuda."),
            ("¿Qué diferencia hay entre EV/EBITDA y PER?", "El PER compara la capitalización con el beneficio neto, que depende de la deuda y los impuestos; el EV/EBITDA compara el valor de todo el negocio con su resultado operativo, y sirve mejor para empresas con distinta deuda."),
        ],
        "relacionadas": ["per-acciones", "valoracion-dcf", "precio-valor-contable", "valor-intrinseco-graham"],
    },
    {
        "slug": "ratio-peg-acciones",
        "titulo": "Ratio PEG de una acción (PER entre crecimiento)",
        "titulo_seo": "Calcular el ratio PEG de una acción: PER dividido entre el crecimiento del beneficio",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el PER y el ratio PEG de una acción con su precio, el beneficio por acción y el crecimiento esperado, y el PEGY si reparte dividendo.",
        "palabras": ["ratio peg", "peg ratio", "calcular peg", "per entre crecimiento", "pegy", "peg acciones", "per y crecimiento beneficio", "peter lynch peg"],
        "intro": "Pon la cotización, el beneficio por acción (BPA) y el crecimiento anual del beneficio que esperas para los próximos años. Si reparte dividendo, añade la rentabilidad por dividendo.",
        "campos": [
            {"id": "p", "etiqueta": "Precio de la acción", "valor": 30, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "bpa", "etiqueta": "Beneficio por acción (BPA)", "valor": 1.5, "paso": "any", "unidad": "€"},
            {"id": "g", "etiqueta": "Crecimiento anual esperado del beneficio", "valor": 15, "paso": "any", "unidad": "%"},
            {"id": "dy", "etiqueta": "Rentabilidad por dividendo (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var p = +v.p, bpa = +v.bpa, g = +v.g, dy = +v.dy || 0;
if (!(p > 0)) return "Pon el precio de la acción.";
if (!(bpa > 0)) return "Con un beneficio por acción negativo o nulo, el PER y el PEG no tienen sentido.";
if (!(g > 0)) return "El PEG solo tiene sentido con un crecimiento esperado mayor que cero.";
var per = p / bpa, peg = per / g, r = [["Ratio PEG", peg, "num"], ["PER", per, "num"]];
if (dy > 0) r.push(["Ratio PEGY (con dividendo)", per / (g + dy), "num"]);
r.push(["Lectura", peg < 1 ? "PEG por debajo de 1: el PER es bajo para el crecimiento esperado" : (peg <= 2 ? "PEG entre 1 y 2: precio razonable o algo exigente para ese crecimiento" : "PEG por encima de 2: el precio descuenta mucho crecimiento"), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El PER dice cuántos años de beneficio actual paga el mercado por una acción, pero no tiene en cuenta si ese beneficio va a crecer. El ratio PEG, popularizado por el gestor Peter Lynch, divide el PER entre el crecimiento anual esperado del beneficio (en puntos porcentuales), para comparar empresas que crecen a ritmos distintos. El PEGY suma también la rentabilidad por dividendo:</p>
<code class="formula">PER = precio ÷ beneficio por acción<br>PEG = PER ÷ crecimiento anual esperado (%)<br>PEGY = PER ÷ (crecimiento + rentabilidad por dividendo)</code>
<h2>Ejemplo</h2>
<p>Una acción a 30 € con un beneficio por acción de 1,50 € tiene un PER de 20. Si se espera que su beneficio crezca un 15 % al año, su PEG es 20 ÷ 15 = <strong>1,33</strong>. Si además paga un 2 % de dividendo, el PEGY es 20 ÷ 17 = 1,18.</p>
<h2>Cómo interpretarlo</h2>
<p>Como regla clásica, un PEG por debajo de 1 sugiere que la acción no está cara para lo que crece, y uno muy por encima de 1, que el precio ya descuenta mucho crecimiento. El punto débil es el dato del crecimiento: es una previsión, y si no se cumple, el PEG engaña. Usa previsiones prudentes (por ejemplo, la media de los analistas para los próximos 3 a 5 años) y compáralo con empresas del mismo sector.</p>
""",
        "faq": [
            ("¿Qué es un buen ratio PEG?", "Por la regla de Peter Lynch, un PEG de 1 o menos se considera atractivo. Por encima de 2 suele indicar que la acción es cara para su crecimiento."),
            ("¿Qué crecimiento uso para el PEG?", "El crecimiento anual esperado del beneficio por acción para los próximos años, en porcentaje. Si usas el pasado, ten en cuenta que puede no repetirse."),
            ("¿Sirve el PEG para empresas que no crecen?", "No: con un crecimiento cero o negativo el ratio no tiene sentido. En ese caso es mejor mirar el PER, la rentabilidad por dividendo o el flujo de caja."),
        ],
        "relacionadas": ["per-acciones", "valor-intrinseco-graham", "precio-valor-contable", "valoracion-gordon-dividendos"],
    },
    {
        "slug": "criterio-de-kelly",
        "titulo": "Criterio de Kelly: cuánto arriesgar en cada operación",
        "titulo_seo": "Calculadora del criterio de Kelly: qué parte del capital arriesgar según la probabilidad y la ganancia",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula con el criterio de Kelly qué parte del capital arriesgar en una operación según la probabilidad de acertar y lo que ganas, con medio Kelly.",
        "palabras": ["criterio de kelly", "formula de kelly", "kelly criterion", "cuanto arriesgar por operacion", "gestion del capital kelly", "medio kelly", "kelly trading", "kelly apuestas"],
        "intro": "Pon la probabilidad de acertar y lo que ganas por cada euro arriesgado si aciertas (o la cuota decimal). Elige si quieres usar el Kelly completo o una fracción, que es lo prudente.",
        "campos": [
            {"id": "p", "etiqueta": "Probabilidad de acertar", "valor": 60, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "modo", "etiqueta": "Cómo das la ganancia", "tipo": "opciones", "valor": "r", "opciones": [("r", "Ganancia neta por cada euro arriesgado"), ("c", "Cuota decimal (por ejemplo, 2,10)")]},
            {"id": "x", "etiqueta": "Ganancia neta por cada euro arriesgado", "valor": 1, "paso": "any", "min": 0, "segun": {"modo": {"r": "Ganancia neta por cada euro arriesgado", "c": "Cuota decimal"}}},
            {"id": "fr", "etiqueta": "Fracción de Kelly", "tipo": "opciones", "valor": 0.5, "opciones": [(1, "Kelly completo"), (0.5, "Medio Kelly"), (0.25, "Un cuarto de Kelly")]},
            {"id": "cap", "etiqueta": "Capital disponible (opcional)", "valor": 1000, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var p = +v.p / 100, q = 1 - p, x = +v.x, fr = +v.fr, cap = +v.cap || 0;
if (!(p > 0 && p < 1)) return "Pon una probabilidad entre 0 y 100 %, sin llegar a los extremos.";
var b = v.modo === "c" ? x - 1 : x;
if (!(b > 0)) return v.modo === "c" ? "La cuota decimal tiene que ser mayor que 1." : "Pon una ganancia mayor que cero.";
var k = p - q / b, ev = p * b - q;
var r = [["Ganancia esperada por cada euro arriesgado", ev, "eur"]];
if (k <= 0) { r.unshift(["Parte del capital a arriesgar", 0, "pct"]); r.push(["Resultado", "La ventaja es nula o negativa: Kelly dice que no arriesgues nada", "texto"]); return r; }
r.unshift(["Parte del capital a arriesgar", k * fr * 100, "pct"]);
r.push(["Kelly completo", k * 100, "pct"]);
if (cap > 0) r.push(["Importe a arriesgar", cap * k * fr, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El criterio de Kelly, publicado por el matemático John L. Kelly en 1956, da la parte del capital que hay que arriesgar en cada operación para que el capital crezca lo más rápido posible a largo plazo, si conoces de verdad tu probabilidad de acertar y lo que ganas cuando aciertas. Si la ventaja es nula o negativa, la fórmula dice que no arriesgues nada:</p>
<code class="formula">Kelly = p − (1 − p) ÷ b<br>p = probabilidad de acertar · b = ganancia neta por cada euro arriesgado (cuota decimal − 1)<br>ganancia esperada = p × b − (1 − p)</code>
<h2>Ejemplo</h2>
<p>Con un 60 % de probabilidad de acertar y una ganancia de 1 € por cada euro arriesgado, Kelly es 0,6 − 0,4 ÷ 1 = 20 %. Con medio Kelly arriesgarías el <strong>10 %</strong> del capital: 100 € de 1.000 €. La ganancia esperada es de 0,20 € por cada euro arriesgado.</p>
<h2>Cómo interpretarlo</h2>
<p>El Kelly completo es muy agresivo: provoca caídas grandes del capital y, si sobrestimas tu probabilidad de acertar, acabas arriesgando demasiado. Por eso casi todo el mundo usa medio Kelly o un cuarto, que crecen algo más despacio pero con mucho menos riesgo. La fórmula supone que pierdes todo lo arriesgado cuando fallas; en trading, si usas stop loss, el «euro arriesgado» es lo que pierdes al saltar el stop. En las apuestas, las cuotas de las casas suelen dejar una ventaja negativa al jugador: si el juego deja de ser un entretenimiento, pide ayuda.</p>
""",
        "faq": [
            ("¿Qué es el medio Kelly?", "Arriesgar la mitad de lo que dice la fórmula de Kelly. Se consigue cerca de tres cuartas partes del crecimiento con mucha menos volatilidad, y protege de errores al estimar la probabilidad."),
            ("¿Qué pasa si el Kelly sale negativo?", "Que la operación no tiene ventaja: a la larga perderías dinero, así que lo correcto es no arriesgar nada."),
            ("¿Sirve el criterio de Kelly para invertir en bolsa?", "Sirve como orientación para el tamaño de cada operación, pero en bolsa es difícil conocer la probabilidad real de acertar. Por eso se usa una fracción pequeña."),
        ],
        "relacionadas": ["tamano-posicion-trading", "ratio-riesgo-beneficio", "valor-esperado-escenarios", "maximo-drawdown"],
    },
    {
        "slug": "ratio-precio-ventas",
        "titulo": "Ratio precio/ventas (P/S) de una acción",
        "titulo_seo": "Calculadora del ratio precio/ventas (P/S): capitalización sobre facturación",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el ratio precio/ventas (P/S) de una empresa: su capitalización entre la facturación anual, las ventas por acción y el PER que implica su margen.",
        "palabras": ["ratio precio ventas", "price to sales", "ratio p/s", "capitalizacion sobre ventas", "precio sobre ventas accion", "ps ratio", "valorar empresa por ventas"],
        "intro": "Pon el precio de la acción, cuántas acciones tiene la empresa y lo que factura al año. Si conoces su margen neto, verás también el PER que implica ese ratio.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la acción", "valor": 25, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "acc", "etiqueta": "Número de acciones", "valor": 400, "paso": "any", "min": 0, "unidad": "millones"},
            {"id": "ven", "etiqueta": "Ventas anuales (últimos 12 meses)", "valor": 5000, "paso": "any", "min": 0, "unidad": "millones de €"},
            {"id": "mar", "etiqueta": "Margen neto (opcional)", "valor": 10, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var p = +v.precio, n = +v.acc, s = +v.ven, m = +v.mar || 0;
if (!(p > 0) || !(n > 0)) return "Pon el precio de la acción y el número de acciones.";
if (!(s > 0)) return "Pon las ventas anuales de la empresa.";
var cap = p * n, ps = cap / s;
var r = [["Ratio precio/ventas (P/S)", ps, "num"],
         ["Capitalización bursátil (millones de €)", cap, "num"],
         ["Ventas por acción", s / n, "eur"],
         ["Rentabilidad de las ventas (ventas ÷ capitalización)", s / cap * 100, "pct"]];
if (m > 0) r.push(["PER implícito con ese margen", ps / (m / 100), "num"]);
else if (m < 0) r.push(["PER implícito", "Con un margen negativo la empresa pierde dinero y no hay PER", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ratio precio/ventas (en inglés, <em>price to sales</em> o P/S) compara lo que vale la empresa en bolsa con lo que factura en un año. Se puede calcular con la empresa entera o por acción, y sale lo mismo:</p>
<code class="formula">capitalización = precio × número de acciones<br>P/S = capitalización ÷ ventas anuales = precio ÷ ventas por acción<br>PER implícito = P/S ÷ margen neto</code>
<h2>Ejemplo</h2>
<p>Una acción a 25 € con 400 millones de acciones capitaliza 10.000 millones. Si la empresa factura 5.000 millones al año, su P/S es <strong>2</strong>: el mercado paga 2 € por cada euro de ventas. Con un margen neto del 10 %, gana 500 millones, así que su PER es 10.000 ÷ 500 = 20, que coincide con 2 ÷ 0,10.</p>
<h2>Cómo interpretarlo</h2>
<p>El P/S es útil para empresas que todavía no ganan dinero o cuyo beneficio cambia mucho de un año a otro, porque las ventas son más estables. Su punto débil es que no mira la rentabilidad: un P/S de 2 es caro para un supermercado con un margen del 3 % (PER de 67) y barato para una empresa de software con un margen del 25 % (PER de 8). Compáralo siempre con empresas del mismo sector y junto al margen.</p>
""",
        "faq": [
            ("¿Qué es un buen ratio precio/ventas?", "Depende del sector. En distribución o fabricación, con márgenes bajos, son normales valores por debajo de 1. En tecnología o farmacia, con márgenes altos, se ven P/S de 5 o más."),
            ("¿Qué ventas uso?", "Las de los últimos doce meses (la suma de los cuatro últimos trimestres) o las previstas para el año en curso. Usa siempre el mismo criterio al comparar empresas."),
            ("¿Por qué se usa el P/S en empresas con pérdidas?", "Porque si el beneficio es negativo el PER no sirve. El P/S permite al menos comparar cuánto se paga por cada euro que factura la empresa."),
        ],
        "relacionadas": ["per-acciones", "ev-ebitda-valoracion", "precio-valor-contable", "ratio-peg-acciones"],
    },
    {
        "slug": "flujo-caja-libre-acciones",
        "titulo": "Flujo de caja libre por acción y FCF yield",
        "titulo_seo": "Calculadora del flujo de caja libre (FCF) por acción y la rentabilidad del flujo de caja",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el flujo de caja libre de una empresa, el flujo por acción, la rentabilidad del flujo de caja (FCF yield) y el precio sobre el flujo de caja libre.",
        "palabras": ["flujo de caja libre por accion", "fcf yield", "free cash flow", "rentabilidad flujo de caja", "precio flujo de caja libre", "p/fcf", "flujo de caja libre empresa"],
        "intro": "Pon el flujo de caja de las operaciones y las inversiones en inmovilizado (capex) del último año, el número de acciones y el precio. Los datos están en el estado de flujos de efectivo de las cuentas anuales.",
        "campos": [
            {"id": "fco", "etiqueta": "Flujo de caja de las operaciones", "valor": 1200, "paso": "any", "unidad": "millones de €"},
            {"id": "capex", "etiqueta": "Inversiones en inmovilizado (capex)", "valor": 400, "paso": "any", "min": 0, "unidad": "millones de €"},
            {"id": "acc", "etiqueta": "Número de acciones", "valor": 200, "paso": "any", "min": 0, "unidad": "millones"},
            {"id": "precio", "etiqueta": "Precio de la acción", "valor": 50, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var fco = +v.fco, cx = Math.abs(+v.capex || 0), n = +v.acc, p = +v.precio;
if (!isFinite(fco)) return "Pon el flujo de caja de las operaciones.";
if (!(n > 0) || !(p > 0)) return "Pon el número de acciones y el precio de la acción.";
var fcf = fco - cx, cap = p * n, porAcc = fcf / n;
var r = [["Rentabilidad del flujo de caja libre (FCF yield)", fcf / cap * 100, "pct"],
         ["Flujo de caja libre (millones de €)", fcf, "num"],
         ["Flujo de caja libre por acción", porAcc, "eur"],
         ["Capitalización bursátil (millones de €)", cap, "num"]];
if (fcf > 0) r.push(["Precio sobre flujo de caja libre (P/FCF)", cap / fcf, "num"]);
else r.push(["Aviso", "El flujo de caja libre es negativo: la empresa invierte más de lo que genera", "texto"]);
if (fco > 0) r.push(["Parte del flujo operativo que se va en capex", cx / fco * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El flujo de caja libre (<em>free cash flow</em>, FCF) es el dinero que le queda a la empresa después de pagar su actividad y las inversiones necesarias para mantenerla y crecer. Es lo que puede repartir en dividendos, usar para recomprar acciones o para pagar deuda:</p>
<code class="formula">flujo de caja libre = flujo de caja de las operaciones − capex<br>FCF por acción = flujo de caja libre ÷ número de acciones<br>FCF yield = flujo de caja libre ÷ capitalización · P/FCF = capitalización ÷ flujo de caja libre</code>
<h2>Ejemplo</h2>
<p>Una empresa genera 1.200 millones con sus operaciones e invierte 400 millones en inmovilizado: su flujo de caja libre es 800 millones. Con 200 millones de acciones, son 4 € por acción. A 50 € la acción capitaliza 10.000 millones, así que su FCF yield es del <strong>8 %</strong> y su P/FCF, de 12,5.</p>
<h2>Cómo interpretarlo</h2>
<p>El FCF yield es como la rentabilidad que tendrías si la empresa te diera todo el dinero que genera. Muchos inversores lo prefieren al PER porque el flujo de caja es más difícil de maquillar que el beneficio contable. Un FCF yield alto puede indicar una acción barata, pero mira varios años: un año puede salir alto porque la empresa ha recortado inversiones o ha cobrado algo extraordinario.</p>
""",
        "faq": [
            ("¿Dónde encuentro el flujo de caja de las operaciones y el capex?", "En el estado de flujos de efectivo de las cuentas anuales o de los resultados trimestrales. El capex suele aparecer como «pagos por inversiones en inmovilizado material e intangible»."),
            ("¿Qué es un buen FCF yield?", "Como orientación, por encima del 5 % suele considerarse atractivo y por debajo del 2 % indica que el mercado espera mucho crecimiento. Compáralo con el de empresas parecidas y con el tipo de interés de la deuda pública."),
            ("¿Qué diferencia hay entre el FCF yield y la rentabilidad por dividendo?", "El dividendo es la parte del dinero que la empresa decide repartir. El flujo de caja libre es todo lo que podría repartir; si es mucho mayor que el dividendo, el dividendo está bien cubierto."),
        ],
        "relacionadas": ["valoracion-dcf", "per-acciones", "payout-ratio-dividendos", "ev-ebitda-valoracion"],
    },
    {
        "slug": "ratio-cobertura-intereses",
        "titulo": "Ratio de cobertura de intereses de una empresa",
        "titulo_seo": "Calculadora del ratio de cobertura de intereses: cuántas veces el EBIT paga la deuda",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula cuántas veces cubre el EBIT (o el EBITDA) los intereses de la deuda de una empresa y cuánto podría caer el beneficio antes de no poder pagarlos.",
        "palabras": ["ratio cobertura intereses", "interest coverage ratio", "cobertura de intereses ebit", "ebit entre intereses", "ebitda gastos financieros", "solvencia empresa intereses"],
        "intro": "Pon el resultado de explotación (EBIT) y los gastos por intereses del mismo año, que están en la cuenta de pérdidas y ganancias. El EBITDA es opcional.",
        "campos": [
            {"id": "ebit", "etiqueta": "Resultado de explotación (EBIT)", "valor": 600, "paso": "any", "unidad": "miles de €"},
            {"id": "int", "etiqueta": "Gastos por intereses", "valor": 120, "paso": "any", "min": 0, "unidad": "miles de €"},
            {"id": "ebitda", "etiqueta": "EBITDA (opcional)", "valor": 800, "paso": "any", "unidad": "miles de €"},
        ],
        "calculo": r"""
var e = +v.ebit, i = Math.abs(+v.int || 0), d = +v.ebitda || 0;
if (!isFinite(e)) return "Pon el resultado de explotación (EBIT).";
if (!(i > 0)) return "Pon los gastos por intereses. Si la empresa no paga intereses, no tiene deuda que cubrir.";
var c = e / i, lect;
if (c < 1) lect = "El EBIT no llega para pagar los intereses: riesgo alto";
else if (c < 1.5) lect = "Cobertura muy justa: una caída pequeña del beneficio la deja sin margen";
else if (c < 3) lect = "Cobertura ajustada";
else if (c < 8) lect = "Cobertura holgada";
else lect = "Cobertura muy holgada: la deuda pesa poco";
var r = [["Cobertura de intereses (EBIT ÷ intereses)", c, "num"], ["Lectura", lect, "texto"]];
if (e > 0) r.push(["Caída del EBIT que aguanta antes de no cubrir los intereses", Math.max(0, (1 - i / e) * 100), "pct"]);
if (d) r.push(["Cobertura con el EBITDA", d / i, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ratio de cobertura de intereses mide cuántas veces el beneficio de la actividad paga los intereses de la deuda. Se usa el resultado de explotación (EBIT), que es el beneficio antes de intereses e impuestos. También se calcula con el EBITDA, que no resta las amortizaciones y da un resultado más alto:</p>
<code class="formula">cobertura = EBIT ÷ gastos por intereses<br>caída que aguanta = 1 − intereses ÷ EBIT</code>
<h2>Ejemplo</h2>
<p>Una empresa con un EBIT de 600.000 € y 120.000 € de intereses tiene una cobertura de <strong>5</strong>: gana cinco veces lo que paga de intereses. Su beneficio de explotación podría caer un 80 % antes de no llegar para pagarlos. Con un EBITDA de 800.000 €, la cobertura sería de 6,67.</p>
<h2>Cómo interpretarlo</h2>
<p>Los bancos y las agencias de calificación lo usan para medir la solvencia. Como orientación general, por debajo de 1,5 la empresa tiene poco margen y por encima de 3 se considera cómoda; en sectores muy estables (electricidad, autopistas) se aceptan coberturas más bajas que en sectores cíclicos. Míralo junto con la deuda sobre EBITDA y la evolución de varios años: si los tipos de interés suben, la cobertura baja aunque el negocio vaya igual.</p>
""",
        "faq": [
            ("¿Qué es un buen ratio de cobertura de intereses?", "Por encima de 3 suele considerarse sano, y por encima de 8, muy holgado. Por debajo de 1,5 es una señal de alerta, y por debajo de 1 la empresa no genera bastante con su actividad para pagar los intereses."),
            ("¿Uso el EBIT o el EBITDA?", "El EBIT es más prudente porque descuenta el desgaste de los activos. El EBITDA se acerca más al dinero que genera la empresa y se usa mucho en préstamos bancarios. Lo mejor es mirar los dos."),
            ("¿Dónde encuentro los gastos por intereses?", "En la cuenta de pérdidas y ganancias, en el apartado de gastos financieros. Si la empresa tiene también ingresos financieros, el ratio se puede calcular con los gastos financieros netos."),
        ],
        "relacionadas": ["ratio-cobertura-deuda-dscr", "deuda-ebitda-empresa", "roe-roa-rentabilidad", "ev-ebitda-valoracion"],
    },
    {
        "slug": "roic-rentabilidad-capital",
        "titulo": "ROIC: rentabilidad sobre el capital invertido",
        "titulo_seo": "Calculadora del ROIC: rentabilidad sobre el capital invertido y valor creado frente al WACC",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el ROIC de una empresa: el beneficio operativo después de impuestos sobre el capital invertido, y si crea valor frente a su coste de capital (WACC).",
        "palabras": ["roic", "rentabilidad capital invertido", "return on invested capital", "calcular roic", "nopat capital invertido", "roic wacc", "creacion de valor empresa"],
        "intro": "Pon el resultado de explotación (EBIT), el tipo del impuesto de sociedades que paga la empresa y su balance: patrimonio neto, deuda financiera y caja. El WACC es opcional.",
        "campos": [
            {"id": "ebit", "etiqueta": "Resultado de explotación (EBIT)", "valor": 1000, "paso": "any", "unidad": "miles de €"},
            {"id": "t", "etiqueta": "Tipo efectivo del impuesto de sociedades", "valor": 25, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "pn", "etiqueta": "Patrimonio neto", "valor": 3000, "paso": "any", "unidad": "miles de €"},
            {"id": "deuda", "etiqueta": "Deuda financiera", "valor": 2500, "paso": "any", "min": 0, "unidad": "miles de €"},
            {"id": "caja", "etiqueta": "Caja y equivalentes", "valor": 500, "paso": "any", "min": 0, "unidad": "miles de €"},
            {"id": "wacc", "etiqueta": "Coste medio del capital, WACC (opcional)", "valor": 8, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var e = +v.ebit, t = (+v.t || 0) / 100, cap = (+v.pn || 0) + (+v.deuda || 0) - (+v.caja || 0), w = (+v.wacc || 0) / 100;
if (!isFinite(e)) return "Pon el resultado de explotación (EBIT).";
if (t < 0 || t >= 1) return "Pon un tipo impositivo entre 0 y 100 %.";
if (!(cap > 0)) return "El capital invertido (patrimonio neto + deuda − caja) tiene que ser positivo.";
var nopat = e * (1 - t), roic = nopat / cap;
var r = [["ROIC", roic * 100, "pct"],
         ["Beneficio operativo después de impuestos, NOPAT (miles de €)", nopat, "num"],
         ["Capital invertido (miles de €)", cap, "num"]];
if (w > 0) {
  r.push(["Diferencia ROIC − WACC", (roic - w) * 100, "pct"]);
  r.push(["Valor económico creado al año, EVA (miles de €)", (roic - w) * cap, "num"]);
  r.push(["Lectura", roic > w ? "La empresa gana más de lo que le cuesta su capital: crea valor" : "La empresa gana menos de lo que le cuesta su capital: destruye valor", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ROIC (<em>return on invested capital</em>) mide cuánto gana una empresa con todo el dinero que tiene invertido en el negocio, venga de los accionistas o de los bancos. Se usa el beneficio operativo después de impuestos (NOPAT), que no depende de cómo se financia la empresa:</p>
<code class="formula">NOPAT = EBIT × (1 − tipo impositivo)<br>capital invertido = patrimonio neto + deuda financiera − caja<br>ROIC = NOPAT ÷ capital invertido<br>valor creado (EVA) = (ROIC − WACC) × capital invertido</code>
<h2>Ejemplo</h2>
<p>Una empresa con un EBIT de 1.000.000 € y un impuesto del 25 % tiene un NOPAT de 750.000 €. Con 3.000.000 € de patrimonio neto, 2.500.000 € de deuda y 500.000 € de caja, su capital invertido es de 5.000.000 € y su ROIC, del <strong>15 %</strong>. Si su coste de capital es del 8 %, crea 7 puntos de valor: 350.000 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>Una empresa solo crea valor para sus dueños si su ROIC supera el coste de su capital (WACC). Un ROIC alto y estable durante muchos años suele indicar una ventaja competitiva: una marca, una patente o una posición difícil de copiar. A diferencia del ROE, no se infla al endeudarse más. Usa el capital medio del año (la media del balance inicial y el final) si ha cambiado mucho.</p>
""",
        "faq": [
            ("¿Qué es un buen ROIC?", "El que supera de forma estable el coste del capital, que en empresas cotizadas suele estar entre el 7 % y el 10 %. Un ROIC por encima del 15 % durante años es propio de empresas de mucha calidad."),
            ("¿Qué diferencia hay entre el ROIC y el ROE?", "El ROE mide el beneficio sobre el dinero de los accionistas y sube al endeudarse. El ROIC mide la rentabilidad del negocio sobre todo el capital, con deuda incluida, así que compara mejor empresas con distinta financiación."),
            ("¿Qué tipo impositivo uso?", "El tipo efectivo que paga la empresa: el impuesto sobre beneficios dividido entre el beneficio antes de impuestos, que sale de su cuenta de resultados."),
        ],
        "relacionadas": ["roe-roa-rentabilidad", "rentabilidad-exigida-capm", "valoracion-dcf", "ev-ebitda-valoracion"],
    },
    {
        "slug": "rentabilidad-reits-socimi",
        "titulo": "Rentabilidad de una socimi o REIT: dividendo, FFO y descuento sobre NAV",
        "titulo_seo": "Calculadora de socimis y REIT: rentabilidad por dividendo, P/FFO y descuento sobre el valor de los activos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la rentabilidad por dividendo de una socimi o REIT, su precio sobre FFO, el payout y el descuento o la prima sobre el valor de sus activos (NAV).",
        "palabras": ["rentabilidad socimi", "reit rentabilidad", "ffo reit", "p/ffo", "descuento nav socimi", "valor neto activos reit", "invertir en socimis", "affo"],
        "intro": "Pon el precio de la acción, el dividendo anual, el FFO por acción y el valor neto de los activos (NAV o EPRA NTA) por acción. Estos datos salen en los informes de resultados de la socimi o del REIT.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la acción", "valor": 10, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "div", "etiqueta": "Dividendo anual por acción", "valor": 0.45, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ffo", "etiqueta": "FFO por acción (anual)", "valor": 0.6, "paso": "any", "unidad": "€"},
            {"id": "nav", "etiqueta": "Valor neto de los activos (NAV) por acción", "valor": 13, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var p = +v.precio, d = +v.div || 0, f = +v.ffo || 0, nav = +v.nav || 0;
if (!(p > 0)) return "Pon el precio de la acción.";
var r = [["Rentabilidad por dividendo", d / p * 100, "pct"]];
if (f > 0) {
  r.push(["Precio sobre FFO (P/FFO)", p / f, "num"]);
  r.push(["Rentabilidad del FFO", f / p * 100, "pct"]);
  r.push(["Dividendo sobre el FFO (payout)", d / f * 100, "pct"]);
} else if (v.ffo !== "" && f <= 0) r.push(["Aviso", "Con un FFO nulo o negativo, el dividendo no sale del negocio recurrente", "texto"]);
if (nav > 0) {
  var dif = (p / nav - 1) * 100;
  r.push([dif < 0 ? "Descuento sobre el NAV" : "Prima sobre el NAV", Math.abs(dif), "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las socimis (en España) y los REIT (en otros países) son sociedades que invierten en inmuebles para alquilarlos y reparten buena parte de lo que ganan. Su beneficio contable no sirve mucho para valorarlas, porque incluye amortizaciones y revalorizaciones de los inmuebles. Por eso se usan el FFO (<em>funds from operations</em>), que es el beneficio recurrente del alquiler, y el NAV, el valor de los inmuebles menos la deuda:</p>
<code class="formula">rentabilidad por dividendo = dividendo ÷ precio<br>P/FFO = precio ÷ FFO por acción · payout = dividendo ÷ FFO<br>descuento o prima = precio ÷ NAV − 1</code>
<h2>Ejemplo</h2>
<p>Una socimi cotiza a 10 €, paga 0,45 € de dividendo y tiene un FFO de 0,60 € y un NAV de 13 € por acción. Su rentabilidad por dividendo es del <strong>4,5 %</strong>, su P/FFO de 16,67 y reparte el 75 % de su FFO. Cotiza un 23,08 % por debajo del valor de sus activos.</p>
<h2>Cómo interpretarlo</h2>
<p>Un P/FFO bajo y un descuento grande sobre el NAV pueden indicar una oportunidad, pero también que el mercado duda de las valoraciones de los inmuebles o teme por su deuda. Si el payout sobre el FFO pasa del 100 %, el dividendo no sale del negocio y puede recortarse. Compara con socimis del mismo tipo de inmueble (oficinas, logística, residencial) y mira el endeudamiento (LTV). La fiscalidad de los dividendos depende de tu país de residencia.</p>
""",
        "faq": [
            ("¿Qué es el FFO de un REIT?", "Es el beneficio neto sin las amortizaciones de los inmuebles ni las ganancias o pérdidas por venderlos o revalorizarlos. Se acerca al dinero que genera el alquiler. El AFFO resta además las inversiones para mantener los edificios."),
            ("¿Por qué una socimi cotiza con descuento sobre el NAV?", "Porque el mercado cree que los inmuebles valen menos de lo que dicen las tasaciones, porque los tipos de interés han subido o porque la acción tiene poca liquidez. Los descuentos grandes suelen darse cuando suben los tipos."),
            ("¿Qué NAV uso?", "Las socimis y REIT europeos publican el EPRA NTA (valor neto de los activos tangibles) por acción, que es la medida más usada para comparar."),
        ],
        "relacionadas": ["dividendos", "rentabilidad-alquiler", "precio-valor-contable", "yield-on-cost"],
    },
{
        "slug": "puntos-pivote-trading",
        "titulo": "Puntos pivote: soportes y resistencias",
        "titulo_seo": "Calculadora de puntos pivote (pivot points): soportes y resistencias clásicos y Fibonacci",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el punto pivote y los soportes y resistencias del día a partir del máximo, el mínimo y el cierre de la sesión anterior. Clásicos y Fibonacci.",
        "palabras": ["puntos pivote", "pivot points calculadora", "soportes y resistencias", "punto pivote trading", "pivot fibonacci", "r1 s1 pivot", "analisis tecnico pivotes"],
        "intro": "Pon el máximo, el mínimo y el precio de cierre de la sesión anterior (del día, la semana o el mes) y elige el método.",
        "campos": [
            {"id": "h", "etiqueta": "Máximo de la sesión anterior", "valor": 110, "paso": "any", "min": 0},
            {"id": "l", "etiqueta": "Mínimo de la sesión anterior", "valor": 100, "paso": "any", "min": 0},
            {"id": "c", "etiqueta": "Cierre de la sesión anterior", "valor": 105, "paso": "any", "min": 0},
            {"id": "m", "etiqueta": "Método", "tipo": "opciones", "valor": "clasico", "opciones": [("clasico", "Clásico (floor trader)"), ("fibo", "Fibonacci")]},
        ],
        "calculo": r"""
var h = +v.h, l = +v.l, c = +v.c;
if (!(h > 0 && l > 0 && c > 0)) return "Pon el máximo, el mínimo y el cierre.";
if (l > h) return "El mínimo no puede ser mayor que el máximo.";
if (c > h || c < l) return "El cierre tiene que estar entre el mínimo y el máximo.";
var p = (h + l + c) / 3, rg = h - l, r1, r2, r3, s1, s2, s3;
if (v.m === "clasico") { r1 = 2 * p - l; s1 = 2 * p - h; r2 = p + rg; s2 = p - rg; r3 = h + 2 * (p - l); s3 = l - 2 * (h - p); }
else { r1 = p + 0.382 * rg; r2 = p + 0.618 * rg; r3 = p + rg; s1 = p - 0.382 * rg; s2 = p - 0.618 * rg; s3 = p - rg; }
return [["Punto pivote (P)", p, "num"], ["Resistencia 3 (R3)", r3, "num"], ["Resistencia 2 (R2)", r2, "num"], ["Resistencia 1 (R1)", r1, "num"],
        ["Soporte 1 (S1)", s1, "num"], ["Soporte 2 (S2)", s2, "num"], ["Soporte 3 (S3)", s3, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El punto pivote es la media del máximo, el mínimo y el cierre de la sesión anterior. A partir de él se calculan niveles por encima (resistencias) y por debajo (soportes):</p>
<code class="formula">P = (máximo + mínimo + cierre) ÷ 3<br>Clásico: R1 = 2P − mínimo · S1 = 2P − máximo · R2 = P + rango · S2 = P − rango<br>R3 = máximo + 2 (P − mínimo) · S3 = mínimo − 2 (máximo − P)<br>Fibonacci: R = P + rango × 0,382 / 0,618 / 1 · S = P − rango × 0,382 / 0,618 / 1</code>
<p>El rango es el máximo menos el mínimo.</p>
<h2>Ejemplo</h2>
<p>Con máximo 110, mínimo 100 y cierre 105: P = 315 ÷ 3 = <strong>105</strong>. Con el método clásico, R1 = 110, R2 = 115 y R3 = 120; S1 = 100, S2 = 95 y S3 = 90. Con Fibonacci, R1 = 108,82 y S1 = 101,18.</p>
<h2>Cómo interpretarlo</h2>
<p>Muchos operadores miran si el precio está por encima o por debajo del pivote para ver el sesgo del día, y usan los soportes y las resistencias como zonas donde el precio podría frenarse. Son niveles orientativos, no predicciones: funcionan en parte porque mucha gente los mira. Con datos semanales o mensuales salen pivotes para plazos más largos. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué datos uso para los pivotes diarios?", "El máximo, el mínimo y el cierre de la sesión del día anterior. Para los semanales, los de la semana anterior."),
            ("¿Qué diferencia hay entre los pivotes clásicos y los de Fibonacci?", "El punto pivote es el mismo. Cambia la distancia de los soportes y las resistencias: en Fibonacci se toman el 38,2 %, el 61,8 % y el 100 % del rango anterior."),
            ("¿Sirven para cualquier mercado?", "Se usan en acciones, índices, divisas y criptomonedas. En mercados que no cierran, como las criptomonedas, hay que elegir una hora de corte para la sesión."),
        ],
        "relacionadas": ["retroceso-fibonacci-trading", "ratio-riesgo-beneficio", "tamano-posicion-trading"],
    },
    {
        "slug": "retroceso-fibonacci-trading",
        "titulo": "Retrocesos y extensiones de Fibonacci",
        "titulo_seo": "Calculadora de retrocesos de Fibonacci: niveles 38,2 %, 50 % y 61,8 % y extensiones",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula los niveles de retroceso de Fibonacci (23,6 %, 38,2 %, 50 %, 61,8 % y 78,6 %) y las extensiones de un movimiento al alza o a la baja.",
        "palabras": ["retroceso fibonacci", "niveles fibonacci trading", "fibonacci 61.8", "extension fibonacci", "fibonacci acciones calcular", "retrocesos fibonacci bolsa"],
        "intro": "Pon el máximo y el mínimo del movimiento y di si fue una subida (el precio fue del mínimo al máximo) o una bajada.",
        "campos": [
            {"id": "hi", "etiqueta": "Máximo del movimiento", "valor": 150, "paso": "any", "min": 0},
            {"id": "lo", "etiqueta": "Mínimo del movimiento", "valor": 100, "paso": "any", "min": 0},
            {"id": "t", "etiqueta": "Tendencia", "tipo": "opciones", "valor": "sube", "opciones": [("sube", "Subida: del mínimo al máximo"), ("baja", "Bajada: del máximo al mínimo")]},
        ],
        "calculo": r"""
var hi = +v.hi, lo = +v.lo;
if (!(hi > 0 && lo >= 0)) return "Pon el máximo y el mínimo del movimiento.";
if (!(hi > lo)) return "El máximo tiene que ser mayor que el mínimo.";
var rg = hi - lo, up = v.t === "sube", niv = [23.6, 38.2, 50, 61.8, 78.6], ext = [127.2, 161.8, 261.8], r = [];
for (var i = 0; i < niv.length; i++) r.push(["Retroceso del " + niv[i].toLocaleString("es-ES") + " %", up ? hi - rg * niv[i] / 100 : lo + rg * niv[i] / 100, "num"]);
for (var j = 0; j < ext.length; j++) { var e = up ? lo + rg * ext[j] / 100 : hi - rg * ext[j] / 100;
  if (e >= 0) r.push(["Extensión del " + ext[j].toLocaleString("es-ES") + " %", e, "num"]); }
r.push(["Recorrido del movimiento", rg, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los retrocesos marcan hasta dónde podría corregir el precio una parte del movimiento anterior. Los porcentajes salen de la sucesión de Fibonacci (61,8 % es la razón áurea inversa, 38,2 % su complemento) y el 50 % se añade por costumbre:</p>
<code class="formula">Subida: nivel = máximo − (máximo − mínimo) × % · extensión = mínimo + recorrido × %<br>Bajada: nivel = mínimo + (máximo − mínimo) × % · extensión = máximo − recorrido × %</code>
<h2>Ejemplo</h2>
<p>Una acción sube de 100 a 150 (50 de recorrido). Los retrocesos quedan en 138,20 (23,6 %), 130,90 (38,2 %), 125 (50 %), <strong>119,10 (61,8 %)</strong> y 110,70 (78,6 %). Si después sigue subiendo, las extensiones del 127,2 % y del 161,8 % están en 163,60 y 180,90.</p>
<h2>Cómo interpretarlo</h2>
<p>Los niveles de 38,2 %, 50 % y 61,8 % son los más vigilados: si el precio corrige y rebota en ellos, muchos lo ven como señal de que la tendencia sigue. Si rompe el 78,6 %, el movimiento anterior suele darse por terminado. Son herramientas de análisis técnico, no garantías, y funcionan mejor junto con otros indicios. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué máximo y mínimo elijo?", "Los extremos del último movimiento claro: en una subida, el mínimo de donde arrancó y el máximo al que llegó antes de corregir."),
            ("¿Por qué se usa el 50 % si no es de Fibonacci?", "Por tradición: muchos operadores ven que el precio suele corregir la mitad de un movimiento, y se incluye junto a los niveles de Fibonacci."),
            ("¿Qué son las extensiones?", "Posibles objetivos si el precio supera el máximo (o el mínimo, en una bajada): el 127,2 % y el 161,8 % del recorrido anterior son los más usados."),
        ],
        "relacionadas": ["puntos-pivote-trading", "ratio-riesgo-beneficio", "sucesion-fibonacci"],
    },
    {
        "slug": "per-ajustado-cape-shiller",
        "titulo": "PER ajustado al ciclo (CAPE de Shiller)",
        "titulo_seo": "Calculadora del CAPE de Shiller (PER ajustado al ciclo de 10 años)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el CAPE o PER de Shiller de un índice o una acción: el precio dividido entre la media de los beneficios reales de los últimos 10 años.",
        "palabras": ["cape shiller", "per ajustado al ciclo", "cape ratio calcular", "per shiller", "pe10", "bolsa cara o barata cape", "per ciclico"],
        "intro": "Pon el precio actual y los beneficios por acción de cada uno de los últimos 10 años, ya ajustados por la inflación (en euros o dólares de hoy), separados por espacios.",
        "campos": [
            {"id": "p", "etiqueta": "Precio actual (de la acción o del índice)", "valor": 5000, "paso": "any", "min": 0},
            {"id": "bpa", "etiqueta": "Beneficios por acción de los últimos años, ajustados por inflación", "tipo": "texto", "valor": "180 190 200 160 210 220 230 200 240 250", "ejemplo": "Por ejemplo: 180 190 200 160 210 220 230 200 240 250"},
        ],
        "calculo": r"""
var p = +v.p, xs = String(v.bpa || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!(p > 0)) return "Pon el precio actual.";
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los beneficios por acción separados por espacios.";
var m = xs.reduce(function (a, b) { return a + b; }, 0) / xs.length;
if (!(m > 0)) return "La media de los beneficios tiene que ser positiva.";
var cape = p / m, r = [["CAPE (PER ajustado al ciclo)", cape, "num"], ["Media de los beneficios", m, "num"],
  ["Rentabilidad por beneficios (1 ÷ CAPE)", 100 / cape, "pct"], ["PER con el último beneficio", xs[xs.length - 1] > 0 ? p / xs[xs.length - 1] : "Beneficio negativo", xs[xs.length - 1] > 0 ? "num" : "texto"],
  ["Años usados", xs.length, "int"]];
if (xs.length !== 10) r.push(["Aviso", "El CAPE clásico usa 10 años; has puesto " + xs.length, "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El PER normal divide el precio entre el beneficio del último año, que puede estar muy inflado en una buena racha o hundido en una crisis. El economista Robert Shiller propuso usar la media de los beneficios de 10 años, ajustados por la inflación, para suavizar el ciclo económico:</p>
<code class="formula">CAPE = precio actual ÷ media de los beneficios reales de los últimos 10 años<br>rentabilidad por beneficios = 1 ÷ CAPE</code>
<h2>Ejemplo</h2>
<p>Un índice a 5.000 puntos con unos beneficios reales de 180, 190, 200, 160, 210, 220, 230, 200, 240 y 250 tiene una media de 208: CAPE = 5.000 ÷ 208 = <strong>24,0</strong>. Su rentabilidad por beneficios es del 4,16 %. Con solo el último año (250), el PER sería 20.</p>
<h2>Cómo interpretarlo</h2>
<p>Un CAPE alto indica que el mercado está caro en relación con sus beneficios históricos, y suele ir seguido de rentabilidades más bajas a 10 años vista, aunque no sirve para saber cuándo va a caer. En los datos de Shiller para el S&P 500 desde finales del siglo XIX, la media está por debajo de 20. Compara cada mercado consigo mismo: unos países y sectores cotizan siempre a CAPE más altos que otros. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Cómo ajusto los beneficios por la inflación?", "Multiplica el beneficio de cada año por el IPC de hoy y divídelo entre el IPC de ese año. Así todos quedan en dinero de hoy."),
            ("¿Qué es un CAPE alto?", "Depende del mercado, pero en el S&P 500 un CAPE por encima de 30 solo se ha visto en 1929, en la burbuja de las puntocom de 2000 y en los últimos años."),
            ("¿Sirve para una acción concreta?", "Sí, aunque se usa sobre todo con índices. En una empresa, los cambios de negocio en 10 años pueden hacer que la media de beneficios diga poco."),
        ],
        "relacionadas": ["per-acciones", "ratio-peg-acciones", "valor-intrinseco-graham", "rentabilidad-real-inflacion"],
    },
    {
        "slug": "bandas-bollinger-calcular",
        "titulo": "Calculadora de bandas de Bollinger",
        "titulo_seo": "Calculadora de bandas de Bollinger: media de 20 sesiones, bandas superior e inferior y %B",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula las bandas de Bollinger a partir de una lista de cierres: media móvil, banda superior e inferior, ancho de banda y %B del último precio.",
        "palabras": ["bandas de bollinger", "bollinger bands calculadora", "bandas bollinger 20 2", "calcular bandas de bollinger", "%b bollinger", "ancho de banda bollinger", "analisis tecnico volatilidad"],
        "intro": "Pega los precios de cierre, del más antiguo al más reciente, separados por espacios. Se usan las últimas sesiones del periodo que elijas (20 por defecto).",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "100 101 102 101 103 104 103 105 106 105 107 108 107 109 110 109 111 112 111 113", "ejemplo": "Por ejemplo: 100 101 102 101 103 ..."},
            {"id": "n", "etiqueta": "Periodo de la media", "valor": 20, "unidad": "sesiones", "min": 2, "paso": 1},
            {"id": "k", "etiqueta": "Número de desviaciones típicas", "valor": 2, "min": 0.1, "paso": 0.1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
var n = Math.round(+v.n), k = +v.k;
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
if (!(n >= 2)) return "El periodo tiene que ser de al menos 2 sesiones.";
if (xs.length < n) return "Hacen falta al menos " + n + " cierres; has puesto " + xs.length + ".";
if (!(k > 0)) return "El número de desviaciones tiene que ser mayor que 0.";
var u = xs.slice(-n), m = u.reduce(function (a, b) { return a + b; }, 0) / n;
var s = Math.sqrt(u.reduce(function (a, b) { return a + (b - m) * (b - m); }, 0) / n);
var sup = m + k * s, inf = m - k * s, ult = xs[xs.length - 1], pb = sup > inf ? (ult - inf) / (sup - inf) : 0.5;
var lect = ult > sup ? "Por encima de la banda superior" : ult < inf ? "Por debajo de la banda inferior" : pb >= 0.8 ? "Cerca de la banda superior" : pb <= 0.2 ? "Cerca de la banda inferior" : "Dentro de las bandas, lejos de los extremos";
return [["Banda superior", sup, "num"], ["Media móvil (banda central)", m, "num"], ["Banda inferior", inf, "num"],
  ["Desviación típica", s, "num"], ["Ancho de banda", m !== 0 ? (sup - inf) / m * 100 : 0, "pct"],
  ["%B del último cierre", pb * 100, "pct"], ["Último cierre", ult, "num"], ["Dónde está el precio", lect, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las bandas de Bollinger, que creó John Bollinger en los años ochenta, rodean el precio con una media móvil y dos líneas a una distancia que depende de la volatilidad reciente:</p>
<code class="formula">media = suma de los últimos n cierres ÷ n<br>σ = √( Σ (cierre − media)² ÷ n )<br>banda superior = media + k·σ · banda inferior = media − k·σ<br>%B = (último cierre − banda inferior) ÷ (banda superior − banda inferior)<br>ancho de banda = (superior − inferior) ÷ media</code>
<p>Lo habitual es n = 20 sesiones y k = 2. La desviación se calcula sobre la población (dividiendo entre n), como hace Bollinger.</p>
<h2>Ejemplo</h2>
<p>Con los 20 cierres del ejemplo (de 100 a 113), la media es 106,35 y la desviación típica 3,86. La banda superior queda en <strong>114,08</strong> y la inferior en <strong>98,62</strong>. El último cierre, 113, tiene un %B del 93,0 %: está cerca de la banda superior.</p>
<h2>Cómo interpretarlo</h2>
<p>Un %B por encima del 100 % significa que el precio ha salido por arriba de la banda; por debajo de 0 %, que ha salido por abajo. Tocar una banda no es por sí solo una señal de compra o venta: en tendencias fuertes el precio puede "caminar" pegado a la banda. Un ancho de banda muy estrecho indica poca volatilidad, que a menudo precede a un movimiento brusco. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Por qué 20 sesiones y 2 desviaciones?", "Son los valores que propuso Bollinger. Con 2 desviaciones, en la mayoría de las sesiones el precio queda dentro de las bandas. Para plazos más cortos se usan a veces 10 sesiones y 1,5 desviaciones."),
            ("¿Qué es el %B?", "Dice dónde está el precio respecto a las bandas: 0 % es la banda inferior, 50 % la media y 100 % la banda superior."),
            ("¿Qué indica que las bandas se estrechen?", "Que la volatilidad ha bajado. A ese estrechamiento se le llama squeeze y suele ir seguido de un aumento de la volatilidad, aunque no dice hacia qué lado."),
        ],
        "relacionadas": ["media-movil", "volatilidad-anualizada", "desviacion-tipica", "puntos-pivote-trading"],
    },
    {
        "slug": "rsi-indice-fuerza-relativa",
        "titulo": "Calculadora del RSI (índice de fuerza relativa)",
        "titulo_seo": "Calculadora del RSI de 14 sesiones: sobrecompra y sobreventa con el método de Wilder",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el RSI (índice de fuerza relativa) de una lista de cierres con el suavizado de Wilder y dice si hay sobrecompra (más de 70) o sobreventa (menos de 30).",
        "palabras": ["rsi calculadora", "indice de fuerza relativa", "rsi 14", "calcular rsi", "rsi sobrecompra sobreventa", "relative strength index", "rsi wilder"],
        "intro": "Pega los precios de cierre, del más antiguo al más reciente, separados por espacios. Para un RSI de 14 sesiones hacen falta al menos 15 cierres; con más, el resultado es más fiable.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "44 44.5 43.8 44.6 45.2 45.6 46 45.4 46.2 46.8 46.4 47 47.6 47.2 48 47.5 48.2", "ejemplo": "Por ejemplo: 44 44.5 43.8 44.6 ..."},
            {"id": "n", "etiqueta": "Periodo del RSI", "valor": 14, "unidad": "sesiones", "min": 2, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
var n = Math.round(+v.n);
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
if (!(n >= 2)) return "El periodo tiene que ser de al menos 2 sesiones.";
if (xs.length < n + 1) return "Hacen falta al menos " + (n + 1) + " cierres; has puesto " + xs.length + ".";
var g = 0, p = 0, i, d;
for (i = 1; i <= n; i++) { d = xs[i] - xs[i - 1]; if (d > 0) g += d; else p -= d; }
g /= n; p /= n;
for (i = n + 1; i < xs.length; i++) { d = xs[i] - xs[i - 1]; g = (g * (n - 1) + (d > 0 ? d : 0)) / n; p = (p * (n - 1) + (d < 0 ? -d : 0)) / n; }
var rsi = p === 0 ? 100 : 100 - 100 / (1 + g / p);
var z = rsi >= 70 ? "Sobrecompra (70 o más)" : rsi <= 30 ? "Sobreventa (30 o menos)" : rsi >= 50 ? "Neutral, con más fuerza compradora" : "Neutral, con más fuerza vendedora";
return [["RSI", rsi, "num"], ["Zona", z, "texto"], ["Ganancia media (suavizada)", g, "num"], ["Pérdida media (suavizada)", p, "num"],
  ["Fuerza relativa (RS)", p === 0 ? "Sin pérdidas en el periodo" : (g / p).toLocaleString("es-ES", { maximumFractionDigits: 3 }), "texto"], ["Cierres usados", xs.length, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El RSI lo creó J. Welles Wilder en 1978. Compara el tamaño de las subidas con el de las bajadas de las últimas sesiones y lo pone en una escala de 0 a 100:</p>
<code class="formula">ganancia y pérdida media inicial = media de subidas y de bajadas de las primeras n sesiones<br>después: media nueva = (media anterior × (n − 1) + movimiento de hoy) ÷ n<br>RS = ganancia media ÷ pérdida media<br>RSI = 100 − 100 ÷ (1 + RS)</code>
<p>Este suavizado de Wilder es el que usan la mayoría de las plataformas de gráficos. Como arrastra los datos anteriores, el RSI cambia un poco según cuántos cierres le des: con 100 o más ya casi no varía.</p>
<h2>Ejemplo</h2>
<p>Con los 17 cierres del ejemplo (de 44 a 48,2) y periodo 14, la ganancia media suavizada es 0,426 y la pérdida media 0,163. RS = 2,62 y el RSI sale <strong>72,4</strong>: en zona de sobrecompra.</p>
<h2>Cómo interpretarlo</h2>
<p>Por encima de 70 se habla de sobrecompra y por debajo de 30 de sobreventa. Eso no significa que el precio vaya a girarse ya: en una tendencia fuerte el RSI puede pasar semanas en esas zonas. Muchos operadores miran también las divergencias (el precio marca un máximo nuevo y el RSI no). Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Por qué mi RSI no coincide exactamente con el de mi plataforma?", "Porque el suavizado de Wilder depende de todos los cierres anteriores. Si la plataforma usa más historia que tú, el resultado cambia en unas décimas. Pon más cierres para acercarte."),
            ("¿Qué periodo uso?", "14 sesiones es el estándar. Con periodos cortos (7 o 9) el RSI es más nervioso y toca más veces 70 y 30; con periodos largos (21 o 25) es más suave."),
            ("¿Sirve con datos semanales?", "Sí. Pon los cierres semanales y obtendrás el RSI semanal, que se usa para ver la tendencia de fondo."),
        ],
        "relacionadas": ["bandas-bollinger-calcular", "media-movil", "puntos-pivote-trading", "retroceso-fibonacci-trading"],
    },
    {
        "slug": "atr-volatilidad-stop-loss",
        "titulo": "Calculadora del ATR y del stop loss por volatilidad",
        "titulo_seo": "Calculadora del ATR (Average True Range) y del stop loss según la volatilidad",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el ATR (rango verdadero medio) a partir de máximos, mínimos y cierres, y dónde poner el stop loss a un número de ATR del precio de entrada.",
        "palabras": ["atr calculadora", "average true range", "rango verdadero medio", "stop loss atr", "calcular atr", "stop loss volatilidad", "atr 14"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon máximo, mínimo y cierre separados por espacios, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "52 50 51; 53 50.5 52.5; 54 52 53; 53.5 51.5 52; 53 51 52.5; 54.5 52 54; 55 53 54.5; 56 54 55.5; 55.5 53.5 54; 55 53 54.5; 56.5 54 56; 57 55 56.5; 57.5 55.5 57; 58 56 57.5; 58.5 56.5 58", "ejemplo": "Por ejemplo: 52 50 51; 53 50.5 52.5; 54 52 53"},
            {"id": "n", "etiqueta": "Periodo del ATR", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "e", "etiqueta": "Precio de entrada", "valor": 58, "paso": "any", "min": 0},
            {"id": "k", "etiqueta": "Distancia del stop", "valor": 2, "unidad": "× ATR", "min": 0.1, "paso": 0.1},
            {"id": "d", "etiqueta": "Posición", "tipo": "opciones", "valor": "largo", "opciones": [("largo", "Compra (largo)"), ("corto", "Venta (corto)")]},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var S = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " no tiene tres números: máximo, mínimo y cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  S.push(t);
}
var n = Math.round(+v.n), e = +v.e, k = +v.k;
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (S.length < n) return "Hacen falta al menos " + n + " sesiones; has puesto " + S.length + ".";
if (!(e > 0)) return "Pon el precio de entrada.";
if (!(k > 0)) return "Pon a cuántos ATR quieres el stop.";
var tr = S.map(function (s, j) { if (j === 0) return s[0] - s[1]; var c = S[j - 1][2]; return Math.max(s[0] - s[1], Math.abs(s[0] - c), Math.abs(s[1] - c)); });
var atr = 0;
for (i = 0; i < n; i++) atr += tr[i];
atr /= n;
for (i = n; i < tr.length; i++) atr = (atr * (n - 1) + tr[i]) / n;
var dist = k * atr, stop = v.d === "largo" ? e - dist : e + dist;
var r = [["ATR", atr, "num"], ["Stop loss", stop, "num"], ["Distancia al stop", dist, "num"], ["Distancia al stop en %", dist / e * 100, "pct"],
  ["ATR respecto al último cierre", atr / S[S.length - 1][2] * 100, "pct"], ["Rango verdadero de la última sesión", tr[tr.length - 1], "num"]];
if (stop <= 0) r.push(["Aviso", "El stop sale en cero o negativo: reduce la distancia", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ATR (Average True Range), de J. Welles Wilder, mide cuánto se mueve de media el precio en cada sesión, contando también los huecos entre un cierre y la apertura siguiente:</p>
<code class="formula">rango verdadero = el mayor de: máximo − mínimo, |máximo − cierre anterior|, |mínimo − cierre anterior|<br>ATR inicial = media de los n primeros rangos verdaderos<br>después: ATR = (ATR anterior × (n − 1) + rango de hoy) ÷ n<br>stop en compra = entrada − k × ATR · stop en venta = entrada + k × ATR</code>
<p>En la primera sesión no hay cierre anterior y se usa solo máximo − mínimo.</p>
<h2>Ejemplo</h2>
<p>Con las 15 sesiones del ejemplo y periodo 14, el ATR sale <strong>2,10</strong>. Si compras a 58 y pones el stop a 2 ATR, queda en 58 − 4,20 = <strong>53,80</strong>, un 7,2 % por debajo de la entrada.</p>
<h2>Cómo interpretarlo</h2>
<p>Un stop a una distancia fija en ATR se adapta al valor: en una acción tranquila queda cerca y en una muy volátil queda lejos, para que el ruido normal del día no lo salte. Entre 1,5 y 3 ATR es lo más habitual. Con la distancia al stop puedes calcular cuántas acciones comprar para arriesgar una cantidad fija. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿El ATR dice hacia dónde irá el precio?", "No. Solo mide cuánto se mueve, no en qué dirección. Un ATR alto indica más volatilidad."),
            ("¿Cuántas sesiones tengo que poner?", "Al menos tantas como el periodo (14). Con más sesiones el suavizado se estabiliza y el resultado se parece más al de las plataformas de gráficos."),
            ("¿A cuántos ATR pongo el stop?", "Depende de tu estrategia: los operadores a corto plazo suelen usar entre 1 y 2 ATR, y los de tendencia entre 2 y 4. Cuanto más lejos, menos saltos falsos, pero mayor pérdida si salta."),
        ],
        "relacionadas": ["tamano-posicion-trading", "ratio-riesgo-beneficio", "trailing-stop-dinamico", "volatilidad-anualizada"],
    },
    {
        "slug": "trailing-stop-dinamico",
        "titulo": "Calculadora de trailing stop (stop dinámico)",
        "titulo_seo": "Calculadora de trailing stop: dónde queda el stop dinámico y cuánto beneficio asegura",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula dónde queda un trailing stop según el máximo (o el mínimo) alcanzado y la distancia, y cuánto beneficio o pérdida asegura si salta.",
        "palabras": ["trailing stop", "stop dinamico", "trailing stop calculadora", "stop loss dinamico", "stop movil", "trailing stop porcentaje", "asegurar beneficios bolsa"],
        "intro": "Pon el precio al que entraste, el mejor precio alcanzado desde entonces y la distancia del stop, en porcentaje o en precio.",
        "campos": [
            {"id": "d", "etiqueta": "Posición", "tipo": "opciones", "valor": "largo", "opciones": [("largo", "Compra (largo)"), ("corto", "Venta (corto)")]},
            {"id": "e", "etiqueta": "Precio de entrada", "valor": 50, "paso": "any", "min": 0},
            {"id": "x", "etiqueta": "Máximo alcanzado desde la entrada", "valor": 65, "paso": "any", "min": 0,
             "segun": {"d": {"corto": "Mínimo alcanzado desde la entrada"}}},
            {"id": "t", "etiqueta": "Tipo de distancia", "tipo": "opciones", "valor": "pct", "opciones": [("pct", "Porcentaje"), ("abs", "Importe fijo")]},
            {"id": "dist", "etiqueta": "Distancia del stop (%)", "valor": 10, "paso": "any", "min": 0,
             "segun": {"t": {"abs": "Distancia del stop (en precio)"}}},
            {"id": "q", "etiqueta": "Número de acciones o unidades", "valor": 100, "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var e = +v.e, x = +v.x, dist = +v.dist, q = +v.q, lg = v.d === "largo";
if (!(e > 0 && x > 0)) return "Pon el precio de entrada y el mejor precio alcanzado.";
if (!(dist > 0)) return "Pon la distancia del stop.";
if (lg && x < e) return "En una compra, el máximo alcanzado no puede ser menor que el precio de entrada.";
if (!lg && x > e) return "En una venta a corto, el mínimo alcanzado no puede ser mayor que el precio de entrada.";
if (v.t === "pct" && dist >= 100 && lg) return "La distancia en porcentaje tiene que ser menor del 100 %.";
var stop = v.t === "pct" ? (lg ? x * (1 - dist / 100) : x * (1 + dist / 100)) : (lg ? x - dist : x + dist);
if (stop <= 0) return "Con esa distancia el stop queda en cero o negativo.";
var bu = lg ? stop - e : e - stop;
return [["Precio del stop", stop, "num"], [bu >= 0 ? "Beneficio asegurado por unidad" : "Pérdida máxima por unidad", Math.abs(bu), "num"],
  [bu >= 0 ? "Beneficio asegurado en total" : "Pérdida máxima en total", Math.abs(bu) * q, "num"], ["Resultado si salta, sobre la entrada", bu / e * 100, "pct"],
  ["Beneficio máximo que llegaste a tener", Math.abs(x - e) * q, "num"], ["Parte del beneficio máximo que se conserva", x !== e ? bu / Math.abs(x - e) * 100 : 0, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un trailing stop sigue al precio a una distancia fija. En una compra, sube cada vez que el precio marca un máximo nuevo y nunca baja; en una venta a corto, baja con cada mínimo nuevo:</p>
<code class="formula">compra: stop = máximo alcanzado × (1 − distancia %) o máximo − distancia<br>venta a corto: stop = mínimo alcanzado × (1 + distancia %) o mínimo + distancia<br>beneficio asegurado = stop − entrada (en corto, entrada − stop)</code>
<h2>Ejemplo</h2>
<p>Compras 100 acciones a 50 € y suben hasta 65 €. Con un trailing stop del 10 %, el stop está en 65 × 0,9 = <strong>58,50 €</strong>. Si salta, ganas 8,50 € por acción, 850 € en total (un 17 % sobre la entrada), y conservas el 56,7 % de los 1.500 € de beneficio que llegaste a tener.</p>
<h2>Cómo interpretarlo</h2>
<p>Una distancia corta protege más beneficio, pero salta con cualquier corrección normal. Una distancia larga deja respirar al precio, pero devuelve más ganancia. Muchos operadores la fijan según la volatilidad (por ejemplo, 2 o 3 veces el ATR). Recuerda que, si el precio abre con un hueco por debajo del stop, la orden se ejecuta al precio que haya, que puede ser peor. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿El trailing stop baja si el precio baja?", "No. En una compra solo se mueve hacia arriba. Si el precio cae, el stop se queda donde estaba hasta que salta."),
            ("¿Qué distancia es mejor, en porcentaje o en precio?", "En porcentaje se adapta al precio de cada valor; en precio fijo es más fácil de controlar. Para valores muy volátiles se suele usar una distancia basada en el ATR."),
            ("¿Se ejecuta exactamente al precio del stop?", "No siempre. Normalmente se convierte en una orden a mercado y, si hay un hueco o el mercado se mueve rápido, se puede vender algo más abajo."),
        ],
        "relacionadas": ["atr-volatilidad-stop-loss", "tamano-posicion-trading", "ratio-riesgo-beneficio"],
    },
    {
        "slug": "coste-spread-compraventa",
        "titulo": "Calculadora del coste del spread",
        "titulo_seo": "Calculadora del spread: cuánto cuesta el diferencial entre precio de compra y de venta",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el spread entre el precio de compra y el de venta, cuánto te cuesta en cada operación y al año, y cuánto tiene que subir el precio para no perder.",
        "palabras": ["spread", "coste del spread", "diferencial compra venta", "spread bid ask", "calcular spread", "spread criptomonedas", "spread forex", "horquilla de precios"],
        "intro": "Pon el precio al que puedes vender (bid) y el precio al que puedes comprar (ask) en ese momento, la cantidad que operas y cuántas operaciones de ida y vuelta haces al año.",
        "campos": [
            {"id": "bid", "etiqueta": "Precio de venta (bid)", "valor": 99.8, "paso": "any", "min": 0},
            {"id": "ask", "etiqueta": "Precio de compra (ask)", "valor": 100.2, "paso": "any", "min": 0},
            {"id": "q", "etiqueta": "Cantidad que compras (acciones, unidades o monedas)", "valor": 50, "min": 0, "paso": "any"},
            {"id": "ops", "etiqueta": "Operaciones de compra y venta al año", "valor": 12, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var b = +v.bid, a = +v.ask, q = +v.q, o = +v.ops;
if (!(b > 0 && a > 0)) return "Pon los dos precios.";
if (a < b) return "El precio de compra (ask) no puede ser menor que el de venta (bid).";
if (!(q > 0)) return "Pon la cantidad que operas.";
var s = a - b, mid = (a + b) / 2;
return [["Spread", s, "num"], ["Spread sobre el precio medio", s / mid * 100, "pct"], ["Coste del spread en cada compra y venta", s * q, "eur"],
  ["Coste solo al entrar (frente al precio medio)", s / 2 * q, "eur"], ["Subida necesaria para no perder", s / b * 100, "pct"],
  ["Coste del spread al año", s * q * o, "eur"], ["Importe de cada compra", a * q, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En cualquier mercado hay dos precios a la vez: el que te pagan si vendes (bid) y el que pagas si compras (ask). La diferencia es el spread o horquilla, y es un coste aunque no aparezca como comisión:</p>
<code class="formula">spread = ask − bid<br>spread % = spread ÷ ((ask + bid) ÷ 2)<br>coste de comprar y volver a vender = spread × cantidad<br>subida necesaria para no perder = spread ÷ bid</code>
<p>Si compras y vendieras al instante, perderías justo el spread. La mitad se paga al entrar y la otra mitad al salir, respecto al precio medio.</p>
<h2>Ejemplo</h2>
<p>Con un bid de 99,80 y un ask de 100,20, el spread es 0,40 (un 0,4 % del precio medio). Si compras 50 unidades, el spread te cuesta <strong>20 €</strong> por cada compra y venta, y el bid tiene que subir un 0,40 % para que salgas sin perder. Con 12 operaciones al año, son 240 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Las acciones grandes y las divisas principales tienen spreads muy pequeños; los valores poco negociados, algunas criptomonedas y las aplicaciones "sin comisiones" pueden tener spreads mucho mayores. Si operas a menudo, el spread pesa más que la comisión. Súmale la comisión del bróker para ver el coste total.</p>
""",
        "faq": [
            ("¿Qué es el bid y qué es el ask?", "El bid es el mejor precio al que alguien está dispuesto a comprarte (tu precio de venta) y el ask, el mejor precio al que alguien te vende (tu precio de compra)."),
            ("¿Por qué el spread cambia durante el día?", "Depende de cuánta gente esté comprando y vendiendo. En la apertura, el cierre o con noticias, y en mercados poco líquidos, el spread suele ensancharse."),
            ("¿El spread se suma a la comisión?", "Sí. La comisión se cobra aparte y el spread va dentro del precio. Las plataformas que anuncian cero comisiones suelen ganar con el spread o con el cambio de divisa."),
        ],
        "relacionadas": ["coste-broker-anual", "cambio-divisa-comision", "ganancia-criptomonedas"],
    },
    {
        "slug": "macd-indicador-calcular",
        "titulo": "Calculadora del MACD (12, 26, 9)",
        "titulo_seo": "Calculadora del MACD: línea MACD, línea de señal e histograma a partir de los cierres",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el MACD de una lista de cierres: línea MACD, línea de señal, histograma y si hay un cruce alcista o bajista en la última sesión.",
        "palabras": ["macd", "calcular macd", "macd 12 26 9", "indicador macd", "linea de señal macd", "histograma macd", "cruce macd", "macd formula"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente, separados por espacios. Con los periodos clásicos (12, 26 y 9) hacen falta al menos 34 cierres.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "100.4 101.1 102.2 103.6 105.1 106.6 108 109.2 110.1 110.6 110.7 110.4 109.8 109 108.2 107.4 106.8 106.5 106.5 106.9 107.7 108.8 110.2 111.7 113.2 114.6 115.8 116.6 117.1 117.2 116.9 116.3 115.5 114.7 113.9 113.3 113 113.1 113.6 114.5", "ejemplo": "Por ejemplo: 100.4 101.1 102.2 103.6 ..."},
            {"id": "f", "etiqueta": "Periodo de la media rápida", "valor": 12, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "l", "etiqueta": "Periodo de la media lenta", "valor": 26, "unidad": "sesiones", "min": 2, "paso": 1},
            {"id": "s", "etiqueta": "Periodo de la línea de señal", "valor": 9, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
var f = Math.round(+v.f), l = Math.round(+v.l), s = Math.round(+v.s);
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
if (!(f >= 1 && l >= 2 && s >= 1)) return "Los periodos tienen que ser números enteros positivos.";
if (f >= l) return "La media rápida tiene que tener un periodo menor que la lenta.";
if (xs.length < l + s) return "Hacen falta al menos " + (l + s) + " cierres para ver la señal de hoy y la de ayer; has puesto " + xs.length + ".";
function ema(a, n) { var r = [], k = 2 / (n + 1), m = 0, i; for (i = 0; i < a.length; i++) { if (i < n - 1) { r.push(null); m += a[i]; } else if (i === n - 1) { m = (m + a[i]) / n; r.push(m); } else { m = a[i] * k + m * (1 - k); r.push(m); } } return r; }
var ef = ema(xs, f), el = ema(xs, l), md = [], i;
for (i = l - 1; i < xs.length; i++) md.push(ef[i] - el[i]);
var sg = ema(md, s), u = md.length - 1;
var mac = md[u], sen = sg[u], his = mac - sen, mac0 = md[u - 1], sen0 = sg[u - 1], his0 = mac0 - sen0;
var z;
if (his0 <= 0 && his > 0) z = "Cruce alcista: el MACD acaba de cruzar por encima de la señal";
else if (his0 >= 0 && his < 0) z = "Cruce bajista: el MACD acaba de cruzar por debajo de la señal";
else if (his > 0) z = his > his0 ? "MACD por encima de la señal, con fuerza creciente" : "MACD por encima de la señal, perdiendo fuerza";
else z = his < his0 ? "MACD por debajo de la señal, con fuerza bajista creciente" : "MACD por debajo de la señal, perdiendo fuerza bajista";
return [["Línea MACD", mac, "num"], ["Línea de señal", sen, "num"], ["Histograma", his, "num"], ["Situación", z, "texto"],
  ["MACD por encima o debajo de cero", mac >= 0 ? "Por encima de cero: la media rápida va por encima de la lenta" : "Por debajo de cero: la media rápida va por debajo de la lenta", "texto"],
  ["Histograma de la sesión anterior", his0, "num"], ["Media exponencial rápida", ef[xs.length - 1], "num"], ["Media exponencial lenta", el[xs.length - 1], "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El MACD (Moving Average Convergence Divergence), creado por Gerald Appel, compara dos medias móviles exponenciales del precio:</p>
<code class="formula">línea MACD = EMA de 12 sesiones − EMA de 26 sesiones<br>línea de señal = EMA de 9 sesiones de la línea MACD<br>histograma = línea MACD − línea de señal<br>EMA de hoy = cierre × k + EMA de ayer × (1 − k), con k = 2 ÷ (n + 1)</code>
<p>Cada media exponencial arranca con la media simple de sus n primeros datos. Por eso las plataformas pueden dar valores algo distintos si usan un histórico más largo: cuantos más cierres pongas, más se parecerá el resultado.</p>
<h2>Ejemplo</h2>
<p>Con los 40 cierres del ejemplo, la EMA de 12 sesiones queda en 113,94 y la de 26 en 112,40, así que la línea MACD sale <strong>1,54</strong>. La señal es <strong>2,07</strong> y el histograma, <strong>−0,53</strong>. El MACD sigue por encima de cero, pero por debajo de su señal: el impulso alcista se ha frenado. Como el histograma de la sesión anterior era −0,60, la caída pierde fuerza.</p>
<h2>Cómo interpretarlo</h2>
<p>Un cruce del MACD por encima de la señal se lee como impulso alcista y por debajo, como impulso bajista. Que el MACD esté por encima de cero indica que la tendencia de corto plazo va por encima de la de medio plazo. El histograma muestra si ese impulso crece o se agota. Es un indicador que va con retraso y da muchas señales falsas en mercados laterales; úsalo junto a otros. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué significan los números 12, 26 y 9?", "Son los periodos de las tres medias: la exponencial rápida de 12 sesiones, la lenta de 26 y la de 9 sesiones que se aplica al propio MACD para hacer la línea de señal."),
            ("¿Por qué no me sale igual que en mi plataforma?", "Las medias exponenciales dependen de todo el histórico. Si tu plataforma usa cientos de sesiones y tú pones 40, habrá pequeñas diferencias que se reducen al poner más cierres."),
            ("¿Sirve con velas semanales u horarias?", "Sí. Pon los cierres del marco temporal que uses: el cálculo es el mismo y las señales se refieren a ese marco."),
        ],
        "relacionadas": ["media-movil-exponencial-ema-trading", "rsi-indice-fuerza-relativa", "bandas-bollinger-calcular", "media-movil"],
    },
    {
        "slug": "media-movil-exponencial-ema-trading",
        "titulo": "Calculadora de la media móvil exponencial (EMA)",
        "titulo_seo": "Calculadora de la media móvil exponencial (EMA) y cruce con la media simple",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la media móvil exponencial (EMA) de una lista de cierres, la compara con la media simple y te dice si el precio o las medias se han cruzado.",
        "palabras": ["media movil exponencial", "ema", "calcular ema", "ema trading", "media exponencial formula", "ema 20", "cruce ema sma", "exponential moving average"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente y elige el periodo. Verás la EMA de hoy y de ayer, la media simple del mismo periodo y si hay un cruce.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "20.1 20.4 20.2 20.8 21.1 21 21.5 21.9 21.6 22 22.4 22.1 21.8 21.5 21.9 22.3 22.8 23.1 22.9 23.4", "ejemplo": "Por ejemplo: 20.1 20.4 20.2 20.8 ..."},
            {"id": "n", "etiqueta": "Periodo de la media", "valor": 10, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
var n = Math.round(+v.n);
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (xs.length < n + 1) return "Hacen falta al menos " + (n + 1) + " cierres; has puesto " + xs.length + ".";
var k = 2 / (n + 1), e = 0, i, E = [];
for (i = 0; i < n; i++) e += xs[i];
e /= n; E[n - 1] = e;
for (i = n; i < xs.length; i++) { e = xs[i] * k + e * (1 - k); E[i] = e; }
function sma(j) { var m = 0; for (var t = j - n + 1; t <= j; t++) m += xs[t]; return m / n; }
var u = xs.length - 1, c = xs[u], s1 = sma(u), s0 = sma(u - 1), e1 = E[u], e0 = E[u - 1], c0 = xs[u - 1];
var cr;
if (e0 <= s0 && e1 > s1) cr = "Cruce alcista: la EMA acaba de pasar por encima de la media simple";
else if (e0 >= s0 && e1 < s1) cr = "Cruce bajista: la EMA acaba de pasar por debajo de la media simple";
else cr = e1 > s1 ? "La EMA sigue por encima de la media simple (sin cruce hoy)" : "La EMA sigue por debajo de la media simple (sin cruce hoy)";
var cp;
if (c0 <= e0 && c > e1) cp = "El precio acaba de cruzar la EMA hacia arriba";
else if (c0 >= e0 && c < e1) cp = "El precio acaba de cruzar la EMA hacia abajo";
else cp = c > e1 ? "El precio está por encima de la EMA" : "El precio está por debajo de la EMA";
return [["Media móvil exponencial (EMA) de hoy", e1, "num"], ["EMA de la sesión anterior", e0, "num"], ["Media móvil simple (SMA) de hoy", s1, "num"],
  ["EMA frente a la media simple", cr, "texto"], ["Precio frente a la EMA", cp, "texto"], ["Distancia del último cierre a la EMA", (c - e1) / e1 * 100, "pct"],
  ["Factor de suavizado k", k, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La media móvil exponencial da más peso a los precios recientes que la media simple, así que reacciona antes a los cambios:</p>
<code class="formula">k = 2 ÷ (n + 1)<br>EMA inicial = media simple de los n primeros cierres<br>EMA de hoy = cierre de hoy × k + EMA de ayer × (1 − k)<br>media simple (SMA) = suma de los n últimos cierres ÷ n</code>
<h2>Ejemplo</h2>
<p>Con los 20 cierres del ejemplo y periodo 10, k = 2 ÷ 11 = 0,18. La EMA de hoy sale <strong>22,47</strong> (23,4 × 0,18 + 22,27 × 0,82) y la media simple de las 10 últimas sesiones, <strong>22,42</strong>. Ayer la EMA iba por debajo de la media simple y hoy por encima: hay un cruce alcista. El último cierre, 23,4, está un 4,1 % por encima de la EMA.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el precio está por encima de su EMA y la EMA sube, la tendencia de ese plazo es alcista. Como la EMA se mueve antes que la media simple, que la EMA cruce por encima de la SMA suele indicar que los precios recientes empujan hacia arriba. Las EMA de 9, 20, 50 y 200 sesiones son las más usadas. Con pocos datos el resultado depende mucho del arranque: pon bastantes más cierres que el periodo. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre la EMA y la media simple?", "La media simple da el mismo peso a todos los días del periodo; la exponencial pesa más los últimos y sigue arrastrando un poco de todos los anteriores. Por eso la EMA reacciona antes."),
            ("¿Cuántos cierres tengo que poner?", "Como mínimo uno más que el periodo, pero para que coincida con las plataformas de gráficos conviene poner tres o cuatro veces el periodo."),
            ("¿Qué EMA se usa más?", "Para corto plazo, la de 9 o 20 sesiones; para medio plazo, la de 50; y para la tendencia de fondo, la de 200."),
        ],
        "relacionadas": ["media-movil", "macd-indicador-calcular", "bandas-bollinger-calcular", "rsi-indice-fuerza-relativa"],
    },
    {
        "slug": "oscilador-estocastico-calcular",
        "titulo": "Calculadora del oscilador estocástico (%K y %D)",
        "titulo_seo": "Calculadora del oscilador estocástico: %K y %D a partir de máximos, mínimos y cierres",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el oscilador estocástico %K y su media %D a partir de los máximos, mínimos y cierres, y te dice si está en sobrecompra o sobreventa.",
        "palabras": ["oscilador estocastico", "estocastico", "calcular estocastico", "%k %d", "stochastic oscillator", "estocastico 14 3", "estocastico lento", "sobrecompra sobreventa"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon máximo, mínimo y cierre separados por espacios, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "52 50 51; 53 50.5 52.5; 54 52 53; 53.5 51.5 52; 53 51 52.5; 54.5 52 54; 55 53 54.5; 56 54 55.5; 55.5 53.5 54; 55 53 54.5; 56.5 54 56; 57 55 56.5; 57.5 55.5 57; 58 56 57.5; 58.5 56.5 58; 58 56 56.5; 57 55 55.5; 56 54.5 55; 56.5 54.5 56", "ejemplo": "Por ejemplo: 52 50 51; 53 50.5 52.5; 54 52 53"},
            {"id": "n", "etiqueta": "Periodo de %K", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "m", "etiqueta": "Periodo de %D", "valor": 3, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "t", "etiqueta": "Tipo", "tipo": "opciones", "valor": "rapido", "opciones": [("rapido", "Rápido (%K sin suavizar)"), ("lento", "Lento (%K suavizado con %D)")]},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var S = [], i, j;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " no tiene tres números: máximo, mínimo y cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  S.push(t);
}
var n = Math.round(+v.n), m = Math.round(+v.m), lento = v.t === "lento";
if (!(n >= 1 && m >= 1)) return "Los periodos tienen que ser de al menos 1 sesión.";
var hace = n + (lento ? 2 * m - 1 : m - 1);
if (S.length < hace) return "Hacen falta al menos " + hace + " sesiones; has puesto " + S.length + ".";
var K = [];
for (i = n - 1; i < S.length; i++) {
  var hh = -Infinity, ll = Infinity;
  for (j = i - n + 1; j <= i; j++) { if (S[j][0] > hh) hh = S[j][0]; if (S[j][1] < ll) ll = S[j][1]; }
  K.push(hh > ll ? (S[i][2] - ll) / (hh - ll) * 100 : 50);
}
function media(a, p) { var r = []; for (var x = p - 1; x < a.length; x++) { var s = 0; for (var y = x - p + 1; y <= x; y++) s += a[y]; r.push(s / p); } return r; }
var k = lento ? media(K, m) : K, d = media(k, m), kh = k[k.length - 1], dh = d[d.length - 1];
var z = kh >= 80 ? "Sobrecompra (80 o más)" : kh <= 20 ? "Sobreventa (20 o menos)" : "Zona neutral (entre 20 y 80)";
var r = [["%K", kh, "num"], ["%D", dh, "num"], ["Zona", z, "texto"]];
if (d.length >= 2) {
  var k0 = k[k.length - 2], d0 = d[d.length - 2];
  r.push(["Cruce", k0 <= d0 && kh > dh ? "%K acaba de cruzar %D hacia arriba" : k0 >= d0 && kh < dh ? "%K acaba de cruzar %D hacia abajo" : kh > dh ? "%K sigue por encima de %D" : "%K sigue por debajo de %D", "texto"]);
}
r.push(["%K sin suavizar de la última sesión", K[K.length - 1], "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El oscilador estocástico, popularizado por George Lane, mide dónde está el cierre dentro del rango de máximos y mínimos de las últimas n sesiones:</p>
<code class="formula">%K = (cierre − mínimo de n sesiones) ÷ (máximo de n sesiones − mínimo de n sesiones) × 100<br>%D = media simple de los m últimos %K<br>estocástico lento: el %K se suaviza primero con una media de m sesiones y %D es la media de ese %K suavizado</code>
<h2>Ejemplo</h2>
<p>Con las 19 sesiones del ejemplo, en la última el máximo de las 14 últimas sesiones es 58,5 y el mínimo, 52. El cierre de 56 da %K = (56 − 52) ÷ (58,5 − 52) × 100 = <strong>61,5</strong>. Los tres últimos %K son 60, 53,3 y 61,5, y su media es %D = <strong>58,3</strong>. Como %K acaba de pasar por encima de %D en zona neutral, el precio recupera algo de impulso.</p>
<h2>Cómo interpretarlo</h2>
<p>Por encima de 80 se suele hablar de sobrecompra y por debajo de 20, de sobreventa. El cruce de %K por encima de %D se lee como señal de compra, sobre todo si ocurre en sobreventa, y el cruce hacia abajo en sobrecompra, como señal de venta. En tendencias fuertes el estocástico puede pasar mucho tiempo en los extremos sin que el precio se dé la vuelta. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre el estocástico rápido y el lento?", "El rápido usa el %K tal cual y es muy nervioso. El lento suaviza el %K con una media de 3 sesiones, lo que reduce las señales falsas. Es el que muestran por defecto muchas plataformas (14, 3, 3)."),
            ("¿Es lo mismo que el RSI?", "No. Los dos oscilan entre 0 y 100, pero el RSI compara subidas y bajadas de los cierres y el estocástico mira dónde está el cierre dentro del rango de máximos y mínimos."),
            ("¿Por qué hacen falta máximos y mínimos?", "Porque el rango de cada sesión forma parte de la fórmula. Si solo tienes cierres, puedes poner el cierre como máximo y mínimo, pero el resultado será menos fiable."),
        ],
        "relacionadas": ["rsi-indice-fuerza-relativa", "macd-indicador-calcular", "atr-volatilidad-stop-loss", "bandas-bollinger-calcular"],
    },
    {
        "slug": "vwap-precio-medio-ponderado-volumen",
        "titulo": "Calculadora del VWAP (precio medio ponderado por volumen)",
        "titulo_seo": "Calculadora del VWAP: precio medio ponderado por volumen de tus operaciones o velas",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el VWAP, el precio medio ponderado por volumen, de una lista de operaciones o velas, y lo compara con el último precio y con la media simple.",
        "palabras": ["vwap", "calcular vwap", "precio medio ponderado por volumen", "volume weighted average price", "vwap formula", "vwap trading", "precio medio ponderado acciones"],
        "intro": "Pega las operaciones o velas en orden, separadas por punto y coma. En cada una pon el precio y el volumen; si usas velas, puedes poner máximo, mínimo, cierre y volumen.",
        "campos": [
            {"id": "t", "etiqueta": "Qué datos pones", "tipo": "opciones", "valor": "pv", "opciones": [("pv", "Precio y volumen de cada operación"), ("vela", "Velas: máximo, mínimo, cierre y volumen")]},
            {"id": "ops", "etiqueta": "Operaciones: precio volumen; …", "tipo": "texto", "valor": "25.10 1200; 25.25 800; 25.18 1500; 25.40 600; 25.32 2000; 25.50 900",
             "ejemplo": "Por ejemplo: 25.10 1200; 25.25 800; 25.18 1500",
             "segun": {"t": {"vela": "Velas: máximo mínimo cierre volumen; …"}}},
        ],
        "calculo": r"""
var filas = String(v.ops || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var vela = v.t === "vela", nn = vela ? 4 : 2, pv = 0, vol = 0, sp = 0, i, ult = 0;
if (!filas.length) return "Escribe al menos una operación.";
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== nn || t.some(function (x) { return !isFinite(x); })) return "La fila " + (i + 1) + " tiene que tener " + nn + " números: " + (vela ? "máximo, mínimo, cierre y volumen." : "precio y volumen.");
  if (t[nn - 1] < 0) return "El volumen de la fila " + (i + 1) + " no puede ser negativo.";
  if (vela && t[1] > t[0]) return "En la fila " + (i + 1) + " el mínimo es mayor que el máximo.";
  var p = vela ? (t[0] + t[1] + t[2]) / 3 : t[0];
  pv += p * t[nn - 1]; vol += t[nn - 1]; sp += p; ult = vela ? t[2] : t[0];
}
if (!(vol > 0)) return "El volumen total tiene que ser mayor que 0.";
var w = pv / vol;
return [["VWAP", w, "num"], ["Volumen total", vol, "num"], ["Importe total negociado", pv, "num"], ["Precio medio simple (sin ponderar)", sp / filas.length, "num"],
  ["Último precio", ult, "num"], ["Último precio respecto al VWAP", (ult - w) / w * 100, "pct"],
  ["Lectura", ult > w ? "El precio está por encima del VWAP" : ult < w ? "El precio está por debajo del VWAP" : "El precio coincide con el VWAP", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El VWAP es el precio medio al que se ha negociado un valor, dando más peso a los precios en los que se movió más volumen:</p>
<code class="formula">VWAP = Σ (precio × volumen) ÷ Σ volumen<br>con velas: precio típico = (máximo + mínimo + cierre) ÷ 3</code>
<p>Normalmente se calcula desde la apertura de la sesión y se reinicia cada día.</p>
<h2>Ejemplo</h2>
<p>Con las 6 operaciones del ejemplo se negocian 7.000 acciones por un importe de 176.920 €. El VWAP es 176.920 ÷ 7.000 = <strong>25,27</strong>. La media simple de los seis precios es 25,29, algo más alta porque mucho volumen se negoció en los precios más bajos. El último precio, 25,50, queda un 0,89 % por encima del VWAP.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el precio está por encima del VWAP, quien compró durante el día va de media en ganancias, y muchos lo leen como fuerza compradora. Los gestores lo usan para medir si han comprado o vendido bien: comprar por debajo del VWAP es comprar mejor que la media del mercado. También sirve para calcular el precio medio de tus propias compras en varias órdenes. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre el VWAP y una media móvil?", "La media móvil promedia los cierres de varias sesiones sin mirar el volumen. El VWAP pondera cada precio por lo que se negoció en él y suele calcularse dentro de un mismo día."),
            ("¿Puedo usarlo para mi precio medio de compra?", "Sí. Pon el precio y el número de acciones de cada compra y el VWAP será tu precio medio, sin contar comisiones."),
            ("¿Por qué se usa el precio típico con velas?", "Porque una vela no dice a qué precio exacto se hizo cada operación. La media de máximo, mínimo y cierre es la aproximación habitual."),
        ],
        "relacionadas": ["media-movil-exponencial-ema-trading", "coste-spread-compraventa", "media-movil", "macd-indicador-calcular"],
    },
    {
        "slug": "williams-r-indicador",
        "titulo": "Calculadora del Williams %R",
        "titulo_seo": "Calculadora del Williams %R: sobrecompra y sobreventa a partir de máximos, mínimos y cierres",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el indicador Williams %R de las últimas sesiones a partir de máximos, mínimos y cierres, y te dice si está en sobrecompra o sobreventa.",
        "palabras": ["williams r", "williams %r", "calcular williams r", "indicador williams", "williams percent range", "williams r 14", "oscilador williams"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon máximo, mínimo y cierre separados por espacios, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "52 50 51; 53 50.5 52.5; 54 52 53; 53.5 51.5 52; 53 51 52.5; 54.5 52 54; 55 53 54.5; 56 54 55.5; 55.5 53.5 54; 55 53 54.5; 56.5 54 56; 57 55 56.5; 57.5 55.5 57; 58 56 57.5; 58.5 56.5 58", "ejemplo": "Por ejemplo: 52 50 51; 53 50.5 52.5; 54 52 53"},
            {"id": "n", "etiqueta": "Periodo", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var S = [], i, j;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " no tiene tres números: máximo, mínimo y cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  S.push(t);
}
var n = Math.round(+v.n);
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (S.length < n) return "Hacen falta al menos " + n + " sesiones; has puesto " + S.length + ".";
function wr(k) { var hh = -Infinity, ll = Infinity; for (var x = k - n + 1; x <= k; x++) { if (S[x][0] > hh) hh = S[x][0]; if (S[x][1] < ll) ll = S[x][1]; } return [hh > ll ? (hh - S[k][2]) / (hh - ll) * -100 : -50, hh, ll]; }
var u = S.length - 1, w = wr(u);
var z = w[0] >= -20 ? "Sobrecompra (entre −20 y 0)" : w[0] <= -80 ? "Sobreventa (entre −80 y −100)" : "Zona neutral (entre −80 y −20)";
var r = [["Williams %R", w[0], "num"], ["Zona", z, "texto"], ["Máximo del periodo", w[1], "num"], ["Mínimo del periodo", w[2], "num"], ["Último cierre", S[u][2], "num"]];
if (u >= n) r.push(["Williams %R de la sesión anterior", wr(u - 1)[0], "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Williams %R, de Larry Williams, mide a qué distancia está el cierre del máximo de las últimas n sesiones. Va de 0 a −100:</p>
<code class="formula">%R = (máximo de n sesiones − cierre) ÷ (máximo de n sesiones − mínimo de n sesiones) × (−100)</code>
<p>Es el mismo cálculo que el %K del oscilador estocástico, pero medido desde arriba: %R = %K − 100.</p>
<h2>Ejemplo</h2>
<p>Con las 15 sesiones del ejemplo y periodo 14, el máximo del periodo es 58,5 y el mínimo, 50,5. El último cierre, 58, da %R = (58,5 − 58) ÷ (58,5 − 50,5) × (−100) = <strong>−6,25</strong>: el precio cierra muy cerca del máximo, en zona de sobrecompra.</p>
<h2>Cómo interpretarlo</h2>
<p>Entre 0 y −20 se habla de sobrecompra y entre −80 y −100, de sobreventa. Muchos operadores esperan a que el %R salga de la zona extrema (por ejemplo, que baje de −20 después de estar por encima) antes de considerarlo una señal, porque en una tendencia fuerte puede quedarse mucho tiempo en sobrecompra mientras el precio sigue subiendo. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Por qué el Williams %R es negativo?", "Porque mide la distancia desde el máximo hacia abajo. Un −10 significa que el cierre está al 10 % del rango por debajo del máximo."),
            ("¿Qué diferencia hay con el estocástico?", "El %R es el %K rápido del estocástico desplazado 100 puntos hacia abajo. El estocástico añade además la línea %D, una media del %K."),
            ("¿Qué periodo se usa?", "El más habitual es 14 sesiones. Larry Williams también usaba periodos de 10 sesiones o de 20 a 28 para ver ciclos más largos."),
        ],
        "relacionadas": ["oscilador-estocastico-calcular", "rsi-indice-fuerza-relativa", "macd-indicador-calcular", "atr-volatilidad-stop-loss"],
    },
    {
        "slug": "obv-on-balance-volume",
        "titulo": "Calculadora del OBV (On Balance Volume)",
        "titulo_seo": "Calculadora del On Balance Volume (OBV): volumen acumulado y divergencias con el precio",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el On Balance Volume (OBV) a partir de los cierres y volúmenes de cada sesión y te dice si el volumen confirma la tendencia del precio.",
        "palabras": ["obv", "on balance volume", "calcular obv", "indicador obv", "volumen en balance", "obv trading", "divergencia obv"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el cierre y el volumen separados por un espacio, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: cierre volumen; …", "tipo": "texto", "valor": "54.16 15000; 54.75 26000; 55.91 25000; 55.75 12000; 55.2 19000; 56.27 27000; 56.77 23000; 57.29 28000; 58.02 26000; 58.84 10000; 60.07 27000; 61.25 8000; 60.54 23000; 61.39 16000; 62.64 25000; 62.9 15000; 64.13 14000; 65.28 30000; 66.18 23000; 65.85 25000", "ejemplo": "Por ejemplo: 54.16 15000; 54.75 26000; 55.91 25000"},
            {"id": "n", "etiqueta": "Sesiones para medir la tendencia", "valor": 10, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var S = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 2 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " no tiene dos números: cierre y volumen.";
  if (t[1] < 0) return "En la sesión " + (i + 1) + " el volumen es negativo.";
  S.push(t);
}
if (S.length < 2) return "Hacen falta al menos 2 sesiones.";
var n = Math.round(+v.n);
if (!(n >= 1)) return "Las sesiones para la tendencia tienen que ser al menos 1.";
if (n > S.length - 1) n = S.length - 1;
var obv = [0], sube = 0, baja = 0;
for (i = 1; i < S.length; i++) {
  var d = S[i][0] > S[i - 1][0] ? S[i][1] : S[i][0] < S[i - 1][0] ? -S[i][1] : 0;
  if (d > 0) sube++; else if (d < 0) baja++;
  obv.push(obv[i - 1] + d);
}
var u = S.length - 1, dO = obv[u] - obv[u - n], dP = S[u][0] - S[u - n][0];
var lect = dP > 0 && dO > 0 ? "El volumen confirma la subida" : dP < 0 && dO < 0 ? "El volumen confirma la bajada" :
  dP > 0 && dO <= 0 ? "Divergencia bajista: el precio sube pero el OBV no" : dP < 0 && dO >= 0 ? "Divergencia alcista: el precio baja pero el OBV no" : "Precio sin cambios en el periodo";
return [["OBV actual", obv[u], "int"], ["Cambio del OBV en las últimas " + n + " sesiones", dO, "int"],
  ["Cambio del precio en las últimas " + n + " sesiones", dP, "num"], ["Lectura", lect, "texto"],
  ["Sesiones al alza (suman volumen)", sube, "int"], ["Sesiones a la baja (restan volumen)", baja, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El On Balance Volume, de Joseph Granville, acumula el volumen sesión a sesión con el signo del movimiento del precio:</p>
<code class="formula">si el cierre sube: OBV = OBV anterior + volumen<br>si el cierre baja: OBV = OBV anterior − volumen<br>si el cierre no cambia: OBV = OBV anterior</code>
<p>La calculadora empieza el OBV en 0 en la primera sesión. El valor absoluto no importa: lo que cuenta es hacia dónde se mueve.</p>
<h2>Ejemplo</h2>
<p>Con las 20 sesiones del ejemplo, el precio sube en 15 sesiones y baja en 4. El OBV termina en <strong>244.000</strong>. En las últimas 10 sesiones el OBV ha subido 110.000 y el precio, 7,01: el volumen confirma la subida.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el precio y el OBV suben juntos, la subida viene acompañada de volumen comprador. Una divergencia (el precio marca máximos y el OBV no) puede avisar de que la tendencia pierde fuerza. Es una señal más, nunca una garantía, y en valores con poco volumen se distorsiona con facilidad. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Por qué mi OBV no coincide con el de mi plataforma?", "Porque el OBV depende de la sesión desde la que se empieza a acumular. Compara la dirección y las divergencias, no el número exacto."),
            ("¿Qué es una divergencia del OBV?", "Que el precio y el OBV se mueven en sentidos distintos. Si el precio sube y el OBV baja, la subida tiene poco volumen detrás."),
            ("¿Sirve el OBV para criptomonedas?", "Se puede calcular igual con cualquier activo que tenga volumen, pero el volumen de las criptomonedas varía mucho entre plataformas."),
        ],
        "relacionadas": ["vwap-precio-medio-ponderado-volumen", "rsi-indice-fuerza-relativa", "macd-indicador-calcular", "media-movil"],
    },
    {
        "slug": "cci-indice-canal-commodities",
        "titulo": "Calculadora del CCI (Commodity Channel Index)",
        "titulo_seo": "Calculadora del CCI (Commodity Channel Index) a partir de máximos, mínimos y cierres",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el CCI de la última sesión con el precio típico, su media y la desviación media, y te dice si está por encima de +100 o por debajo de −100.",
        "palabras": ["cci", "commodity channel index", "calcular cci", "indicador cci", "cci 20", "cci trading", "indice canal de mercancias"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon máximo, mínimo y cierre separados por espacios, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 51.74 50.8 51.12; 51.59 50.75 51.37"},
            {"id": "n", "etiqueta": "Periodo", "valor": 20, "unidad": "sesiones", "min": 2, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var T = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " no tiene tres números: máximo, mínimo y cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  T.push((t[0] + t[1] + t[2]) / 3);
}
var n = Math.round(+v.n);
if (!(n >= 2)) return "El periodo tiene que ser de al menos 2 sesiones.";
if (T.length < n) return "Hacen falta al menos " + n + " sesiones; has puesto " + T.length + ".";
function cci(k) {
  var m = 0, d = 0, x;
  for (x = k - n + 1; x <= k; x++) m += T[x];
  m /= n;
  for (x = k - n + 1; x <= k; x++) d += Math.abs(T[x] - m);
  d /= n;
  return [d > 0 ? (T[k] - m) / (0.015 * d) : 0, m, d];
}
var u = T.length - 1, c = cci(u);
var z = c[0] > 100 ? "Por encima de +100: fuerza alcista o sobrecompra" : c[0] < -100 ? "Por debajo de −100: fuerza bajista o sobreventa" : "Entre −100 y +100: zona normal";
var r = [["CCI", c[0], "num"], ["Zona", z, "texto"], ["Precio típico de la última sesión", T[u], "num"], ["Media del precio típico", c[1], "num"], ["Desviación media", c[2], "num"]];
if (u >= n) r.push(["CCI de la sesión anterior", cci(u - 1)[0], "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El CCI, de Donald Lambert (1980), mide cuánto se aleja el precio de su media en unidades de desviación media:</p>
<code class="formula">precio típico (PT) = (máximo + mínimo + cierre) ÷ 3<br>media = media simple del PT en n sesiones<br>desviación media = media de |PT − media| en esas n sesiones<br>CCI = (PT − media) ÷ (0,015 × desviación media)</code>
<p>La constante 0,015 la eligió Lambert para que la mayoría de los valores, entre el 70 y el 80 %, cayeran entre −100 y +100.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo y periodo 20, el precio típico de la última sesión es 65,76, la media del periodo es 59,66 y la desviación media, 3,33. El CCI sale <strong>122</strong>: el precio está muy por encima de su media, en zona de fuerza alcista.</p>
<h2>Cómo interpretarlo</h2>
<p>Por encima de +100 el precio está inusualmente alto respecto a su media: unos lo leen como sobrecompra y otros como el inicio de una tendencia alcista. Por debajo de −100, al revés. Como no tiene límites, en tendencias fuertes puede llegar a ±200 o más. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en el CCI?", "Lambert usaba 20 sesiones, que es el valor más habitual. Con 14 es más rápido y con 50 o más sigue tendencias largas."),
            ("¿El CCI solo sirve para materias primas?", "No. Nació para materias primas, de ahí su nombre, pero se usa igual con acciones, índices o divisas."),
            ("¿Por qué el CCI puede pasar de 100?", "Porque no está acotado como el RSI. Mide desviaciones, así que en movimientos fuertes puede llegar a valores muy altos."),
        ],
        "relacionadas": ["rsi-indice-fuerza-relativa", "bandas-bollinger-calcular", "williams-r-indicador", "oscilador-estocastico-calcular"],
    },
    {
        "slug": "adx-indice-direccional-medio",
        "titulo": "Calculadora del ADX, +DI y −DI",
        "titulo_seo": "Calculadora del ADX (índice direccional medio), +DI y −DI: fuerza de la tendencia",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el ADX, el +DI y el −DI de Wilder a partir de máximos, mínimos y cierres, y te dice si hay tendencia y hacia dónde va.",
        "palabras": ["adx", "calcular adx", "indicador adx", "average directional index", "indice direccional medio", "dmi", "+di -di", "adx 14"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon máximo, mínimo y cierre separados por espacios, y separa las sesiones con punto y coma. Con periodo 14 hacen falta al menos 28 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 51.74 50.8 51.12; 51.59 50.75 51.37"},
            {"id": "n", "etiqueta": "Periodo", "valor": 14, "unidad": "sesiones", "min": 2, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var S = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " no tiene tres números: máximo, mínimo y cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  S.push(t);
}
var n = Math.round(+v.n);
if (!(n >= 2)) return "El periodo tiene que ser de al menos 2 sesiones.";
if (S.length < 2 * n) return "Con periodo " + n + " hacen falta al menos " + (2 * n) + " sesiones; has puesto " + S.length + ".";
var tr = 0, pm = 0, mm = 0, pdi = 0, mdi = 0, dx = [], adx = null, adxPrev = null;
for (i = 1; i < S.length; i++) {
  var h = S[i][0], l = S[i][1], cp = S[i - 1][2];
  var TR = Math.max(h - l, Math.abs(h - cp), Math.abs(l - cp));
  var up = h - S[i - 1][0], dn = S[i - 1][1] - l;
  var P = up > dn && up > 0 ? up : 0, M = dn > up && dn > 0 ? dn : 0;
  if (i <= n) { tr += TR; pm += P; mm += M; } else { tr = tr - tr / n + TR; pm = pm - pm / n + P; mm = mm - mm / n + M; }
  if (i >= n) {
    pdi = tr > 0 ? 100 * pm / tr : 0; mdi = tr > 0 ? 100 * mm / tr : 0;
    var d = pdi + mdi > 0 ? 100 * Math.abs(pdi - mdi) / (pdi + mdi) : 0;
    dx.push(d);
    if (dx.length === n) adx = dx.reduce(function (a, b) { return a + b; }, 0) / n;
    else if (dx.length > n) { adxPrev = adx; adx = (adx * (n - 1) + d) / n; }
  }
}
var f = adx < 20 ? "Sin tendencia clara (ADX menor de 20)" : adx < 25 ? "Tendencia débil o incipiente (ADX entre 20 y 25)" : adx < 40 ? "Tendencia fuerte (ADX entre 25 y 40)" : "Tendencia muy fuerte (ADX de 40 o más)";
var r = [["ADX", adx, "num"], ["+DI", pdi, "num"], ["−DI", mdi, "num"], ["Fuerza", f, "texto"],
  ["Dirección", pdi > mdi ? "Alcista: +DI por encima de −DI" : pdi < mdi ? "Bajista: −DI por encima de +DI" : "Sin dirección: +DI igual a −DI", "texto"], ["DX de la última sesión", dx[dx.length - 1], "num"]];
if (adxPrev !== null) r.push(["ADX de la sesión anterior", adxPrev, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El sistema direccional de J. Welles Wilder (1978) compara cuánto sube el máximo y cuánto baja el mínimo de cada sesión respecto a la anterior:</p>
<code class="formula">rango verdadero (TR) = mayor de: máximo − mínimo, |máximo − cierre anterior|, |mínimo − cierre anterior|<br>+DM = máximo − máximo anterior, si es mayor que el −DM y positivo; si no, 0<br>−DM = mínimo anterior − mínimo, si es mayor que el +DM y positivo; si no, 0<br>+DI = 100 × +DM suavizado ÷ TR suavizado · −DI = 100 × −DM suavizado ÷ TR suavizado<br>DX = 100 × |+DI − −DI| ÷ (+DI + −DI)<br>ADX = media suavizada del DX</code>
<p>El suavizado es el de Wilder: la primera vez se suman n valores y después, suavizado = anterior − anterior ÷ n + valor nuevo. El primer ADX es la media de los n primeros DX, y luego ADX = (ADX anterior × (n − 1) + DX) ÷ n. Por eso hacen falta unas 2n sesiones, y el valor se estabiliza con más historia.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo y periodo 14, el +DI sale 51,4 y el −DI, 10,4. El ADX es <strong>68,2</strong>: una tendencia alcista muy fuerte.</p>
<h2>Cómo interpretarlo</h2>
<p>El ADX mide la fuerza de la tendencia, no su dirección: sube igual en una caída fuerte que en una subida fuerte. La dirección la dan el +DI y el −DI. Por debajo de 20 suele hablarse de mercado lateral, y por encima de 25, de tendencia. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Por qué mi ADX no coincide con el de mi plataforma?", "Porque el suavizado de Wilder arrastra toda la historia: con más sesiones anteriores, el valor cambia un poco. Pega más sesiones para acercarte."),
            ("¿Un ADX alto significa que el precio va a subir?", "No. Significa que hay una tendencia fuerte, hacia arriba o hacia abajo. Mira si el +DI o el −DI está por encima."),
            ("¿Qué es el cruce de +DI y −DI?", "Cuando el +DI cruza por encima del −DI, muchos lo leen como señal alcista, y al revés. Wilder lo combinaba con un ADX alto para filtrar señales falsas."),
        ],
        "relacionadas": ["atr-volatilidad-stop-loss", "macd-indicador-calcular", "rsi-indice-fuerza-relativa", "cci-indice-canal-commodities"],
    },
    {
        "slug": "ichimoku-kinko-hyo-calcular",
        "titulo": "Calculadora del Ichimoku Kinko Hyo",
        "titulo_seo": "Calculadora del Ichimoku: Tenkan-sen, Kijun-sen, Senkou Span A y B y la nube",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula las líneas del Ichimoku (Tenkan, Kijun, Senkou A y B) a partir de máximos, mínimos y cierres, y te dice si el precio está sobre la nube.",
        "palabras": ["ichimoku", "calcular ichimoku", "tenkan sen", "kijun sen", "senkou span", "nube ichimoku", "ichimoku kinko hyo", "kumo"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon máximo, mínimo y cierre separados por espacios, y separa las sesiones con punto y coma. Con los periodos 9, 26 y 52 hacen falta al menos 52 sesiones, y 77 para ver la nube de hoy.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "50.06 49.02 49.74; 49.54 48.42 48.91; 48.65 47.81 48.04; 48.3 47.77 48.04; 48.88 47.72 48.02; 48.23 46.57 47.53; 48.38 46.88 47.86; 47.86 46.54 46.97; 46.59 45.85 46.3; 47.52 46.51 47.18; 48.15 47.01 47.65; 47.04 46.43 46.79; 47.89 46.9 47.35; 48.26 47.26 47.7; 49.29 48.13 48.53; 49.47 47.95 48.85; 49.96 48.55 49.53; 49.33 47.99 48.8; 48.74 47.92 48.15; 49.5 48.03 48.69; 50.15 48.94 49.7; 50.73 49.51 50.07; 51.96 50.42 51.0; 51.78 50.77 51.53; 53.01 51.16 52.02; 52.18 50.94 51.67; 51.29 50.39 50.72; 50.24 49.18 49.99; 49.69 48.78 49.29; 50.55 49.73 50.29; 51.46 49.69 50.55; 51.96 51.01 51.54; 52.28 50.4 51.37; 51.06 50.33 50.72; 50.85 49.59 50.26; 50.06 49.32 49.86; 50.36 48.75 49.71; 50.91 49.61 50.3; 51.1 49.94 50.86; 52.55 50.81 51.65; 52.07 51.27 51.55; 52.26 51.76 52.01; 51.82 51.02 51.49; 50.81 50.29 50.61; 50.33 49.62 49.84; 51.54 50.53 50.85; 50.91 49.94 50.43; 50.59 48.72 49.71; 50.37 49.51 49.78; 49.49 48.61 49.02; 50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 50.06 49.02 49.74; 49.54 48.42 48.91"},
            {"id": "a", "etiqueta": "Periodo de la Tenkan-sen", "valor": 9, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "b", "etiqueta": "Periodo de la Kijun-sen y desplazamiento", "valor": 26, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "c", "etiqueta": "Periodo de la Senkou Span B", "valor": 52, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var S = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " no tiene tres números: máximo, mínimo y cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  S.push(t);
}
var a = Math.round(+v.a), b = Math.round(+v.b), c = Math.round(+v.c);
if (!(a >= 1 && b >= 1 && c >= 1)) return "Los periodos tienen que ser de al menos 1 sesión.";
var mx = Math.max(a, b, c);
if (S.length < mx) return "Hacen falta al menos " + mx + " sesiones; has puesto " + S.length + ".";
function med(k, p) { var hh = -Infinity, ll = Infinity; for (var x = k - p + 1; x <= k; x++) { if (S[x][0] > hh) hh = S[x][0]; if (S[x][1] < ll) ll = S[x][1]; } return (hh + ll) / 2; }
var u = S.length - 1, ten = med(u, a), kij = med(u, b), sa = (ten + kij) / 2, sb = med(u, c), p = S[u][2];
var r = [["Tenkan-sen", ten, "num"], ["Kijun-sen", kij, "num"], ["Senkou Span A (se dibuja " + b + " sesiones adelante)", sa, "num"],
  ["Senkou Span B (se dibuja " + b + " sesiones adelante)", sb, "num"], ["Nube futura", sa > sb ? "Alcista (A por encima de B)" : sa < sb ? "Bajista (B por encima de A)" : "Plana (A igual a B)", "texto"],
  ["Último cierre (Chikou Span, se dibuja " + b + " sesiones atrás)", p, "num"],
  ["Tenkan frente a Kijun", ten > kij ? "Tenkan por encima: impulso alcista" : ten < kij ? "Tenkan por debajo: impulso bajista" : "Iguales", "texto"]];
var k = u - b;
if (k >= mx - 1) {
  var na = (med(k, a) + med(k, b)) / 2, nb = med(k, c), top = Math.max(na, nb), bot = Math.min(na, nb);
  r.push(["Nube de hoy: parte alta", top, "num"], ["Nube de hoy: parte baja", bot, "num"],
    ["Precio frente a la nube de hoy", p > top ? "Por encima de la nube: tendencia alcista" : p < bot ? "Por debajo de la nube: tendencia bajista" : "Dentro de la nube: sin tendencia clara", "texto"]);
} else {
  r.push(["Nube de hoy", "Hacen falta " + (mx + b) + " sesiones para calcularla", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Ichimoku, creado por Goichi Hosoda, usa puntos medios entre el máximo y el mínimo de varios periodos:</p>
<code class="formula">Tenkan-sen = (máximo + mínimo de las últimas 9 sesiones) ÷ 2<br>Kijun-sen = (máximo + mínimo de las últimas 26 sesiones) ÷ 2<br>Senkou Span A = (Tenkan + Kijun) ÷ 2, dibujada 26 sesiones adelante<br>Senkou Span B = (máximo + mínimo de las últimas 52 sesiones) ÷ 2, dibujada 26 sesiones adelante<br>Chikou Span = cierre de hoy, dibujado 26 sesiones atrás</code>
<p>La nube (kumo) es el espacio entre la Senkou A y la Senkou B. La nube que está debajo del precio de hoy se calculó hace 26 sesiones; la calculadora la obtiene si pegas suficientes sesiones.</p>
<h2>Ejemplo</h2>
<p>Con las 80 sesiones del ejemplo, la Tenkan-sen es 63,08 y la Kijun-sen, 59,22. La Senkou A sale 61,15 y la Senkou B, 57,58: la nube futura es alcista. La nube de hoy va de 49,68 a 51,06 y el último cierre, 65,85, está <strong>por encima de la nube</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El precio por encima de la nube indica tendencia alcista, y por debajo, bajista. El cruce de la Tenkan por encima de la Kijun se considera señal alcista, más fuerte si ocurre sobre la nube. Una nube gruesa actúa como soporte o resistencia más sólida que una fina. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Por qué los periodos son 9, 26 y 52?", "Hosoda los diseñó cuando en Japón se trabajaba seis días a la semana: 9 sesiones es semana y media, 26 un mes y 52 dos meses. Algunos operadores los adaptan, por ejemplo a 10, 30 y 60 en criptomonedas."),
            ("¿Qué es la Chikou Span?", "Es el cierre de hoy dibujado 26 sesiones atrás. Si queda por encima del precio de entonces, confirma la fuerza alcista."),
            ("¿Qué significa que el precio esté dentro de la nube?", "Que no hay una tendencia clara. Muchos operadores esperan a que salga por arriba o por abajo."),
        ],
        "relacionadas": ["media-movil-exponencial-ema-trading", "macd-indicador-calcular", "adx-indice-direccional-medio", "retroceso-fibonacci-trading"],
    },
    {
        "slug": "trix-indicador-triple-ema",
        "titulo": "Calculadora del TRIX",
        "titulo_seo": "Calculadora del TRIX: tasa de cambio de la triple media exponencial y línea de señal",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el TRIX (variación porcentual de una triple EMA) y su línea de señal a partir de una lista de cierres, y te dice si hay cruce alcista o bajista.",
        "palabras": ["trix", "indicador trix", "calcular trix", "triple ema", "trix 15", "trix señal", "triple exponential average", "trix trading"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente, separados por espacios. Con el periodo 15 y la señal de 9 hacen falta al menos 52 cierres.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "49.7 50.07 51.0 51.53 52.02 51.67 50.72 49.99 49.29 50.29 50.55 51.54 51.37 50.72 50.26 49.86 49.71 50.3 50.86 51.65 51.55 52.01 51.49 50.61 49.84 50.85 50.43 49.71 49.78 49.02 49.93 51.12 51.37 52.62 52.22 53.0 52.76 54.03 54.91 55.1 54.16 54.75 55.91 55.75 55.2 56.27 56.77 57.29 58.02 58.84 60.07 61.25 60.54 61.39 62.64 62.9 64.13 65.28 66.18 65.85", "ejemplo": "Por ejemplo: 49.7 50.07 51.0 51.53 ..."},
            {"id": "n", "etiqueta": "Periodo de cada media exponencial", "valor": 15, "unidad": "sesiones", "min": 2, "paso": 1},
            {"id": "s", "etiqueta": "Periodo de la línea de señal", "valor": 9, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (x) { return x !== ""; }).map(function (x) { return parseFloat(x.replace(",", ".")); });
if (xs.some(function (x) { return !isFinite(x) || x <= 0; })) return "Escribe solo precios positivos separados por espacios.";
var n = Math.round(+v.n), s = Math.round(+v.s);
if (!(n >= 2)) return "El periodo tiene que ser de al menos 2 sesiones.";
if (!(s >= 1)) return "El periodo de la señal tiene que ser de al menos 1 sesión.";
if (xs.length < 3 * n - 1) return "Con periodo " + n + " hacen falta al menos " + (3 * n - 1) + " cierres; has puesto " + xs.length + ".";
function ema(a, p) { var r = [], k = 2 / (p + 1), m = 0, i; for (i = 0; i < a.length; i++) { if (i < p - 1) { m += a[i]; } else if (i === p - 1) { m = (m + a[i]) / p; r.push(m); } else { m = a[i] * k + m * (1 - k); r.push(m); } } return r; }
var e3 = ema(ema(ema(xs, n), n), n), tx = [], i;
for (i = 1; i < e3.length; i++) tx.push(100 * (e3[i] - e3[i - 1]) / e3[i - 1]);
var u = tx.length - 1, t = tx[u];
var r = [["TRIX", t, "num"]];
if (tx.length >= s) {
  var sg = ema(tx, s), g = sg[sg.length - 1], h = t - g;
  r.push(["Línea de señal", g, "num"], ["Diferencia TRIX − señal", h, "num"]);
  if (sg.length >= 2) { var gp = sg[sg.length - 2], tp = tx[u - 1];
    r.push(["Cruce", tp <= gp && t > g ? "Cruce alcista en la última sesión: el TRIX pasa por encima de la señal" : tp >= gp && t < g ? "Cruce bajista en la última sesión: el TRIX pasa por debajo de la señal" : (t > g ? "Sin cruce: el TRIX sigue por encima de la señal" : "Sin cruce: el TRIX sigue por debajo de la señal"), "texto"]); }
}
r.push(["Tendencia de la triple media", t > 0 ? "Sube (TRIX positivo)" : t < 0 ? "Baja (TRIX negativo)" : "Plana (TRIX en cero)", "texto"], ["Triple media exponencial", e3[e3.length - 1], "num"]);
if (u >= 1) r.push(["TRIX de la sesión anterior", tx[u - 1], "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El TRIX, de Jack Hutson (1983), suaviza el precio tres veces con una media exponencial y mide cuánto cambia esa triple media de una sesión a otra:</p>
<code class="formula">EMA1 = EMA(cierres, n) · EMA2 = EMA(EMA1, n) · EMA3 = EMA(EMA2, n)<br>TRIX = 100 × (EMA3 de hoy − EMA3 de ayer) ÷ EMA3 de ayer<br>señal = EMA(TRIX, periodo de la señal)</code>
<p>Cada media exponencial empieza con la media simple de sus n primeros valores y después sigue con EMA = valor × k + EMA anterior × (1 − k), con k = 2 ÷ (n + 1). Por eso hacen falta unas 3n sesiones antes del primer TRIX, y más para la señal.</p>
<h2>Ejemplo</h2>
<p>Con los 60 cierres del ejemplo, periodo 15 y señal de 9, el TRIX sale <strong>0,72</strong> y la señal, 0,59: la triple media sube un 0,72 % por sesión y el TRIX está por encima de su señal, una lectura alcista.</p>
<h2>Cómo interpretarlo</h2>
<p>Un TRIX por encima de cero indica que la tendencia suavizada sube, y por debajo, que baja. El triple suavizado filtra el ruido de los movimientos pequeños, así que da menos señales que el MACD, pero llega más tarde. Muchos operadores miran el cruce del TRIX con su señal y los cruces de la línea del cero. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en el TRIX?", "El más habitual es 15 sesiones, con una señal de 9. Algunas plataformas usan 12, 14 o 18; un periodo más corto reacciona antes pero da más señales falsas."),
            ("¿Por qué mi TRIX no coincide con el de mi plataforma?", "Las medias exponenciales arrastran toda la historia y cada plataforma las arranca de una forma. Con más cierres anteriores, el resultado se acerca."),
            ("¿En qué se diferencia el TRIX del MACD?", "Los dos miden el impulso con medias exponenciales, pero el TRIX suaviza tres veces y se expresa en porcentaje, así que es más lento y filtra más el ruido."),
        ],
        "relacionadas": ["macd-indicador-calcular", "media-movil-exponencial-ema-trading", "rsi-indice-fuerza-relativa", "adx-indice-direccional-medio"],
    },
    {
        "slug": "momentum-tasa-cambio-roc",
        "titulo": "Calculadora del momentum y la tasa de cambio (ROC)",
        "titulo_seo": "Calculadora del momentum y del ROC (rate of change) de una lista de cierres",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el momentum (diferencia de precio) y la tasa de cambio ROC en porcentaje respecto a hace n sesiones, a partir de una lista de cierres.",
        "palabras": ["momentum", "indicador momentum", "roc", "rate of change", "tasa de cambio", "calcular roc", "momentum trading", "roc 12"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente, separados por espacios, y el número de sesiones hacia atrás con el que quieres comparar.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "52.62 52.22 53.0 52.76 54.03 54.91 55.1 54.16 54.75 55.91 55.75 55.2 56.27 56.77 57.29 58.02 58.84 60.07 61.25 60.54", "ejemplo": "Por ejemplo: 52.62 52.22 53.0 ..."},
            {"id": "n", "etiqueta": "Periodo", "valor": 10, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (x) { return x !== ""; }).map(function (x) { return parseFloat(x.replace(",", ".")); });
if (xs.some(function (x) { return !isFinite(x) || x <= 0; })) return "Escribe solo precios positivos separados por espacios.";
var n = Math.round(+v.n), u = xs.length - 1;
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (xs.length < n + 1) return "Con periodo " + n + " hacen falta al menos " + (n + 1) + " cierres; has puesto " + xs.length + ".";
var c = xs[u], a = xs[u - n], mo = c - a, roc = 100 * (c / a - 1);
var r = [["ROC (tasa de cambio)", roc, "pct"], ["Momentum (diferencia de precio)", mo, "num"], ["Momentum como cociente (× 100)", 100 * c / a, "num"],
  ["Cierre de hoy", c, "num"], ["Cierre de hace " + n + " sesiones", a, "num"]];
if (xs.length >= n + 2) {
  var rp = 100 * (xs[u - 1] / xs[u - 1 - n] - 1);
  r.push(["ROC de la sesión anterior", rp, "pct"], ["Impulso", roc > 0 && roc > rp ? "Alcista y acelerando" : roc > 0 ? "Alcista pero frenando" : roc < 0 && roc < rp ? "Bajista y acelerando" : roc < 0 ? "Bajista pero frenando" : "Neutro", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los dos indicadores comparan el cierre de hoy con el de hace n sesiones:</p>
<code class="formula">momentum = cierre de hoy − cierre de hace n sesiones<br>ROC = (cierre de hoy ÷ cierre de hace n sesiones − 1) × 100</code>
<p>Algunas plataformas muestran el momentum como cociente, cierre de hoy ÷ cierre de hace n × 100, donde 100 es la línea neutra. La calculadora te da las tres versiones.</p>
<h2>Ejemplo</h2>
<p>Con los 20 cierres del ejemplo y periodo 10, el cierre de hoy es 60,54 y el de hace 10 sesiones, 55,91. El momentum es 4,63 y el ROC, (60,54 ÷ 55,91 − 1) × 100 = <strong>8,28 %</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Un ROC positivo indica que el precio está más alto que hace n sesiones, y negativo, más bajo. Más que el valor en sí, se mira si sube o baja: un ROC positivo que se reduce indica que la subida pierde fuerza. El ROC, al ir en porcentaje, permite comparar valores de precios muy distintos; el momentum en euros, no. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa para el ROC?", "Es habitual usar 12 o 14 sesiones para el corto plazo, y 25 o más para tendencias largas. En gráficos semanales, 52 semanas da la variación anual."),
            ("¿En qué se diferencian el momentum y el ROC?", "Miden lo mismo: el momentum en unidades de precio y el ROC en porcentaje. El ROC sirve para comparar acciones con precios distintos."),
            ("¿Qué es una divergencia en el momentum?", "Cuando el precio marca un máximo nuevo pero el ROC no, la subida pierde fuerza. Muchos lo leen como aviso de un posible giro."),
        ],
        "relacionadas": ["rsi-indice-fuerza-relativa", "macd-indicador-calcular", "rentabilidad-inversion", "williams-r-indicador"],
    },
    {
        "slug": "parabolic-sar-indicador",
        "titulo": "Calculadora del Parabolic SAR",
        "titulo_seo": "Calculadora del Parabolic SAR de Wilder: stop dinámico con factor de aceleración",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Parabolic SAR de Wilder a partir de máximos y mínimos, con el factor de aceleración, la tendencia y el SAR para la próxima sesión.",
        "palabras": ["parabolic sar", "sar parabolico", "calcular parabolic sar", "indicador sar", "stop and reverse", "factor de aceleracion sar", "sar wilder"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo y el mínimo separados por un espacio (si añades el cierre, se ignora), y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo; …", "tipo": "texto", "valor": "50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 51.74 50.8; 51.59 50.75"},
            {"id": "a0", "etiqueta": "Factor de aceleración inicial", "valor": 0.02, "paso": "any", "min": 0},
            {"id": "st", "etiqueta": "Incremento del factor", "valor": 0.02, "paso": "any", "min": 0},
            {"id": "mx", "etiqueta": "Factor de aceleración máximo", "valor": 0.2, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length < 2 || t.length > 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo y el mínimo.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  H.push(t[0]); L.push(t[1]);
}
var a0 = +v.a0, st = +v.st, mx = +v.mx;
if (!(a0 > 0 && mx >= a0 && st >= 0 && mx <= 1)) return "El factor inicial tiene que ser positivo, el máximo no menor que el inicial y no mayor que 1.";
var N = H.length;
if (N < 3) return "Hacen falta al menos 3 sesiones.";
var up = H[1] + L[1] >= H[0] + L[0], sar = up ? L[0] : H[0], ep = up ? H[1] : L[1], af = a0, ult = 1, giros = 0;
for (i = 2; i < N; i++) {
  sar = sar + af * (ep - sar);
  if (up) {
    sar = Math.min(sar, L[i - 1], L[i - 2]);
    if (L[i] < sar) { up = false; sar = ep; ep = L[i]; af = a0; ult = i; giros++; }
    else if (H[i] > ep) { ep = H[i]; af = Math.min(af + st, mx); }
  } else {
    sar = Math.max(sar, H[i - 1], H[i - 2]);
    if (H[i] > sar) { up = true; sar = ep; ep = H[i]; af = a0; ult = i; giros++; }
    else if (L[i] < ep) { ep = L[i]; af = Math.min(af + st, mx); }
  }
}
var nx = sar + af * (ep - sar);
nx = up ? Math.min(nx, L[N - 1], L[N - 2]) : Math.max(nx, H[N - 1], H[N - 2]);
return [["SAR para la próxima sesión", nx, "num"], ["SAR de la última sesión", sar, "num"], ["Tendencia", up ? "Alcista: el SAR va por debajo del precio" : "Bajista: el SAR va por encima del precio", "texto"],
  ["Punto extremo (EP)", ep, "num"], ["Factor de aceleración actual", af, "num"], ["Sesiones desde el último giro", N - 1 - ult, "int"], ["Giros en el periodo", giros, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Parabolic SAR («stop and reverse») de J. Welles Wilder (1978) es un stop que se acerca al precio cada sesión, cada vez más deprisa:</p>
<code class="formula">SAR de mañana = SAR de hoy + FA × (EP − SAR de hoy)</code>
<p>El punto extremo (EP) es el máximo más alto de la tendencia alcista, o el mínimo más bajo de la bajista. El factor de aceleración (FA) empieza en 0,02 y sube 0,02 cada vez que hay un EP nuevo, hasta 0,20. En tendencia alcista, el SAR nunca puede quedar por encima de los mínimos de las dos últimas sesiones (y al revés en la bajista). Cuando el precio toca el SAR, la tendencia se da la vuelta: el nuevo SAR es el EP anterior y el factor vuelve a 0,02. La tendencia inicial se toma de comparar las dos primeras sesiones.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo, la tendencia es alcista desde la primera sesión, el punto extremo es 66,55 y el factor ya está en el máximo de 0,20. El SAR de la última sesión sale 63,36 y el de la próxima, 63,36 + 0,20 × (66,55 − 63,36) = <strong>64,00</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Mientras el SAR está por debajo del precio, la tendencia se considera alcista y el SAR sirve como stop de protección que sube cada día. Si el precio lo cruza, el sistema da la vuelta. Funciona bien con tendencias claras y da muchas señales falsas en mercados laterales; por eso se suele combinar con el ADX. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué valores se usan en el Parabolic SAR?", "Los de Wilder: factor inicial 0,02, incremento 0,02 y máximo 0,20. Con valores más altos el SAR se acerca antes al precio y gira más a menudo."),
            ("¿Por qué mi SAR no coincide con el de mi plataforma?", "Porque depende de dónde empieza la serie: cada plataforma arranca con más o menos historia y elige la tendencia inicial a su manera. Tras unos cuantos giros, los valores coinciden."),
            ("¿Sirve el Parabolic SAR como stop loss?", "Muchos lo usan como stop dinámico: se sigue la posición mientras el precio no toque el SAR. En mercados sin tendencia salta a menudo."),
        ],
        "relacionadas": ["atr-volatilidad-stop-loss", "adx-indice-direccional-medio", "trailing-stop-dinamico", "media-movil-exponencial-ema-trading"],
    },
    {
        "slug": "canales-keltner-calcular",
        "titulo": "Calculadora de los canales de Keltner",
        "titulo_seo": "Calculadora de los canales de Keltner: EMA central y bandas con el ATR",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula los canales de Keltner (media exponencial y bandas a k veces el ATR) a partir de máximos, mínimos y cierres, y dónde está el último cierre.",
        "palabras": ["canales de keltner", "keltner channel", "calcular keltner", "bandas keltner", "keltner atr", "keltner ema 20", "indicador keltner"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon máximo, mínimo y cierre separados por espacios, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 51.74 50.8 51.12; 51.59 50.75 51.37"},
            {"id": "n", "etiqueta": "Periodo de la media exponencial", "valor": 20, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "m", "etiqueta": "Periodo del ATR", "valor": 10, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "k", "etiqueta": "Multiplicador del ATR", "valor": 2, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var S = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " no tiene tres números: máximo, mínimo y cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  S.push(t);
}
var n = Math.round(+v.n), m = Math.round(+v.m), k = +v.k;
if (!(n >= 1 && m >= 1)) return "Los periodos tienen que ser de al menos 1 sesión.";
if (!(k >= 0)) return "El multiplicador no puede ser negativo.";
var need = Math.max(n, m + 1);
if (S.length < need) return "Con estos periodos hacen falta al menos " + need + " sesiones; has puesto " + S.length + ".";
var kk = 2 / (n + 1), e = 0;
for (i = 0; i < S.length; i++) { if (i < n) { e += S[i][2]; if (i === n - 1) e = e / n; } else e = S[i][2] * kk + e * (1 - kk); }
var atr = 0;
for (i = 1; i < S.length; i++) {
  var tr = Math.max(S[i][0] - S[i][1], Math.abs(S[i][0] - S[i - 1][2]), Math.abs(S[i][1] - S[i - 1][2]));
  if (i <= m) { atr += tr; if (i === m) atr = atr / m; } else atr = (atr * (m - 1) + tr) / m;
}
var up = e + k * atr, lo = e - k * atr, c = S[S.length - 1][2];
var pos = c > up ? "Por encima de la banda superior: impulso alcista fuerte" : c < lo ? "Por debajo de la banda inferior: impulso bajista fuerte" : c >= e ? "Dentro del canal, en la mitad de arriba" : "Dentro del canal, en la mitad de abajo";
var r = [["Banda superior", up, "num"], ["Línea central (EMA)", e, "num"], ["Banda inferior", lo, "num"], ["ATR", atr, "num"], ["Ancho del canal", up - lo, "num"], ["Último cierre", c, "num"], ["Posición del cierre", pos, "texto"]];
if (up > lo) r.push(["Posición dentro del canal (0 % abajo, 100 % arriba)", (c - lo) / (up - lo) * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La versión moderna de los canales de Keltner, popularizada por Linda Bradford Raschke, rodea una media exponencial con dos bandas a una distancia proporcional a la volatilidad:</p>
<code class="formula">línea central = EMA de los cierres (n sesiones)<br>banda superior = línea central + k × ATR<br>banda inferior = línea central − k × ATR</code>
<p>El ATR es la media de Wilder del rango verdadero: el mayor de máximo − mínimo, |máximo − cierre anterior| y |mínimo − cierre anterior|. La EMA empieza con la media simple de los n primeros cierres, y el ATR, con la media de los m primeros rangos. Los valores más habituales son EMA de 20, ATR de 10 y k = 2.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo, la EMA de 20 sale 60,26 y el ATR de 10, 1,45. Las bandas quedan en <strong>63,17 y 57,36</strong>, y el último cierre, 65,85, está por encima de la banda superior.</p>
<h2>Cómo interpretarlo</h2>
<p>Un cierre por encima de la banda superior suele leerse como señal de fuerza en una tendencia alcista, y por debajo de la inferior, de debilidad. En mercados laterales, el precio tiende a moverse entre las bandas. Los canales de Keltner se parecen a las bandas de Bollinger, pero usan el ATR en lugar de la desviación típica, así que se ensanchan y estrechan de forma más suave. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre Keltner y Bollinger?", "Bollinger mide la volatilidad con la desviación típica de los cierres y Keltner con el ATR, que tiene en cuenta los máximos, los mínimos y los huecos. Keltner suele ser más estable."),
            ("¿Qué valores se usan en los canales de Keltner?", "Lo más habitual es una EMA de 20 sesiones, un ATR de 10 y un multiplicador de 2. Algunos usan 1,5 para un canal más estrecho."),
            ("¿Qué era el canal de Keltner original?", "Chester Keltner, en 1960, usaba una media simple de 10 sesiones del precio típico y el rango medio diario. La versión con EMA y ATR es la que usan hoy casi todas las plataformas."),
        ],
        "relacionadas": ["bandas-bollinger-calcular", "atr-volatilidad-stop-loss", "media-movil-exponencial-ema-trading", "canales-donchian-calcular"],
    },
    {
        "slug": "canales-donchian-calcular",
        "titulo": "Calculadora de los canales de Donchian",
        "titulo_seo": "Calculadora de los canales de Donchian: máximo, mínimo y media de n sesiones",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula los canales de Donchian (máximo y mínimo de las últimas n sesiones y su punto medio) y si la última sesión rompe el canal anterior.",
        "palabras": ["canales de donchian", "donchian channel", "calcular donchian", "donchian 20", "ruptura donchian", "tortugas trading donchian", "indicador donchian"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon máximo, mínimo y cierre separados por espacios, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 51.74 50.8 51.12; 51.59 50.75 51.37"},
            {"id": "n", "etiqueta": "Periodo", "valor": 20, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var S = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " no tiene tres números: máximo, mínimo y cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  S.push(t);
}
var n = Math.round(+v.n), N = S.length;
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (N < n) return "Con periodo " + n + " hacen falta al menos " + n + " sesiones; has puesto " + N + ".";
function canal(fin) { var a = -Infinity, b = Infinity; for (var j = fin - n + 1; j <= fin; j++) { a = Math.max(a, S[j][0]); b = Math.min(b, S[j][1]); } return [a, b]; }
var c = canal(N - 1), up = c[0], lo = c[1], md = (up + lo) / 2, cl = S[N - 1][2];
var r = [["Banda superior (máximo de " + n + " sesiones)", up, "num"], ["Línea media", md, "num"], ["Banda inferior (mínimo de " + n + " sesiones)", lo, "num"],
  ["Ancho del canal", up - lo, "num"], ["Ancho respecto a la media", md > 0 ? (up - lo) / md * 100 : 0, "pct"]];
if (up > lo) r.push(["Posición del cierre en el canal (0 % abajo, 100 % arriba)", (cl - lo) / (up - lo) * 100, "pct"]);
if (N >= n + 1) {
  var p = canal(N - 2);
  r.push(["Ruptura en la última sesión", S[N - 1][0] > p[0] ? "Alcista: el máximo supera el canal anterior (" + p[0] + ")" : S[N - 1][1] < p[1] ? "Bajista: el mínimo perfora el canal anterior (" + p[1] + ")" : "Sin ruptura: la sesión queda dentro del canal anterior", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los canales de Donchian, de Richard Donchian, son los más sencillos de todos:</p>
<code class="formula">banda superior = máximo más alto de las últimas n sesiones<br>banda inferior = mínimo más bajo de las últimas n sesiones<br>línea media = (banda superior + banda inferior) ÷ 2</code>
<p>Las n sesiones incluyen la última. Para ver si hay ruptura, la calculadora compara la última sesión con el canal de las n sesiones anteriores: si su máximo supera aquel máximo, hay ruptura alcista; si su mínimo queda por debajo de aquel mínimo, bajista.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo y periodo 20, el máximo de las últimas 20 sesiones es 66,55 y el mínimo, 53,75. La línea media es <strong>60,15</strong> y el canal mide 12,80. La última sesión, con máximo 66,24, no supera el máximo anterior de 66,55, así que no hay ruptura.</p>
<h2>Cómo interpretarlo</h2>
<p>El sistema de las «tortugas» de Richard Dennis compraba al superar el máximo de 20 o 55 sesiones y vendía al perforar el mínimo de 10 o 20. Un canal que se estrecha indica poca volatilidad, a menudo antes de un movimiento fuerte. Como las bandas solo cambian cuando entra o sale un máximo o un mínimo, el canal se mueve a escalones. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en los canales de Donchian?", "El clásico es 20 sesiones, que es aproximadamente un mes de bolsa. Para tendencias largas se usa 55, y 10 para salidas rápidas."),
            ("¿Qué diferencia hay con las bandas de Bollinger?", "Donchian usa solo el máximo y el mínimo del periodo; Bollinger, la desviación típica alrededor de una media. Donchian marca niveles que el precio ha tocado de verdad."),
            ("¿Cuenta la sesión de hoy en el canal?", "En esta calculadora sí, como en la mayoría de plataformas. Para buscar rupturas se compara la sesión de hoy con el canal de las sesiones anteriores."),
        ],
        "relacionadas": ["canales-keltner-calcular", "bandas-bollinger-calcular", "puntos-pivote-trading", "atr-volatilidad-stop-loss"],
    },
    {
        "slug": "aroon-indicador-calcular",
        "titulo": "Calculadora del Aroon",
        "titulo_seo": "Calculadora del indicador Aroon: Aroon arriba, Aroon abajo y oscilador Aroon",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Aroon arriba, el Aroon abajo y el oscilador Aroon a partir de máximos y mínimos: cuánto hace del último máximo y del último mínimo.",
        "palabras": ["aroon", "indicador aroon", "calcular aroon", "aroon up", "aroon down", "oscilador aroon", "aroon 25", "aroon chande"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo y el mínimo separados por un espacio (si añades el cierre, se ignora), y separa las sesiones con punto y coma. Con periodo 25 hacen falta al menos 26 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo; …", "tipo": "texto", "valor": "50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 51.74 50.8; 51.59 50.75"},
            {"id": "n", "etiqueta": "Periodo", "valor": 25, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length < 2 || t.length > 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo y el mínimo.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  H.push(t[0]); L.push(t[1]);
}
var n = Math.round(+v.n), N = H.length;
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (N < n + 1) return "Con periodo " + n + " hacen falta al menos " + (n + 1) + " sesiones; has puesto " + N + ".";
function aroon(fin) {
  var ih = fin - n, il = fin - n;
  for (var j = fin - n; j <= fin; j++) { if (H[j] >= H[ih]) ih = j; if (L[j] <= L[il]) il = j; }
  return [fin - ih, fin - il, H[ih], L[il]];
}
var a = aroon(N - 1), up = 100 * (n - a[0]) / n, dn = 100 * (n - a[1]) / n, os = up - dn;
var lec = up >= 70 && dn <= 30 ? "Tendencia alcista fuerte" : dn >= 70 && up <= 30 ? "Tendencia bajista fuerte" : up > dn ? "Predominio alcista, sin tendencia fuerte" : dn > up ? "Predominio bajista, sin tendencia fuerte" : "Sin dirección clara";
var r = [["Aroon arriba", up, "num"], ["Aroon abajo", dn, "num"], ["Oscilador Aroon", os, "num"], ["Lectura", lec, "texto"],
  ["Sesiones desde el máximo (" + a[2] + ")", a[0], "int"], ["Sesiones desde el mínimo (" + a[3] + ")", a[1], "int"]];
if (N >= n + 2) {
  var b = aroon(N - 2), up0 = 100 * (n - b[0]) / n, dn0 = 100 * (n - b[1]) / n;
  if (up0 <= dn0 && up > dn) r.push(["Cruce", "Alcista en la última sesión: el Aroon arriba pasa por encima del Aroon abajo", "texto"]);
  else if (up0 >= dn0 && up < dn) r.push(["Cruce", "Bajista en la última sesión: el Aroon abajo pasa por encima del Aroon arriba", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Aroon, de Tushar Chande (1995), mide cuánto tiempo ha pasado desde el último máximo y desde el último mínimo del periodo:</p>
<code class="formula">Aroon arriba = 100 × (n − sesiones desde el máximo más alto) ÷ n<br>Aroon abajo = 100 × (n − sesiones desde el mínimo más bajo) ÷ n<br>oscilador Aroon = Aroon arriba − Aroon abajo</code>
<p>Se miran la última sesión y las n anteriores. Si el máximo es de hoy, el Aroon arriba vale 100; si es de hace n sesiones, vale 0. Si el máximo se repite, cuenta el más reciente.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo y periodo 25, el máximo más alto (66,55) es de hace 1 sesión y el mínimo más bajo (51,89) es de hace 25. El Aroon arriba es 100 × 24 ÷ 25 = <strong>96</strong>, el Aroon abajo, 0, y el oscilador, 96: una tendencia alcista fuerte.</p>
<h2>Cómo interpretarlo</h2>
<p>Un Aroon arriba por encima de 70 con el Aroon abajo por debajo de 30 indica una tendencia alcista fuerte, y al revés, bajista. Cuando los dos están bajos, el mercado no marca máximos ni mínimos nuevos: está lateral. El oscilador va de −100 a 100 y resume las dos líneas en una. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en el Aroon?", "Chande propuso 25 sesiones, que es el valor por defecto en casi todas las plataformas. Con 14 reacciona antes."),
            ("¿Qué significa que el Aroon arriba esté en 100?", "Que la sesión de hoy ha marcado el máximo más alto del periodo. Si se mantiene cerca de 100, el precio sigue marcando máximos nuevos."),
            ("¿Qué es el cruce del Aroon?", "Cuando el Aroon arriba pasa por encima del Aroon abajo, los máximos son más recientes que los mínimos, y se lee como posible inicio de tendencia alcista."),
        ],
        "relacionadas": ["adx-indice-direccional-medio", "canales-donchian-calcular", "oscilador-estocastico-calcular", "parabolic-sar-indicador"],
    },
    {
        "slug": "ultimate-oscillator-indicador",
        "titulo": "Calculadora del Ultimate Oscillator",
        "titulo_seo": "Calculadora del Ultimate Oscillator de Larry Williams (7, 14 y 28 sesiones)",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Ultimate Oscillator de Larry Williams con tres periodos (7, 14 y 28 sesiones) a partir de máximos, mínimos y cierres, y si hay sobrecompra.",
        "palabras": ["ultimate oscillator", "oscilador ultimate", "oscilador definitivo", "ultimate oscillator larry williams", "calcular ultimate oscillator", "uo indicador", "ultimate oscillator 7 14 28"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo, el mínimo y el cierre separados por espacios, y separa las sesiones con punto y coma. Con los periodos 7, 14 y 28 hacen falta al menos 29 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 51.74 50.8 51.12; 51.59 50.75 51.37"},
            {"id": "a", "etiqueta": "Periodo corto", "valor": 7, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "b", "etiqueta": "Periodo medio", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "c", "etiqueta": "Periodo largo", "valor": 28, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], C = [], V = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo, el mínimo y el cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (3 >= 3 && (t[2] > t[0] || t[2] < t[1])) return "En la sesión " + (i + 1) + " el cierre no está entre el mínimo y el máximo.";
  if (3 === 4 && t[3] < 0) return "En la sesión " + (i + 1) + " el volumen es negativo.";
  H.push(t[0]); L.push(t[1]); C.push(t[2]); V.push(t[3]);
}
var N = H.length;

var a = Math.round(+v.a), b = Math.round(+v.b), c = Math.round(+v.c);
if (!(a >= 1 && b > a && c > b)) return "Los periodos tienen que ir de menor a mayor: corto < medio < largo.";
if (N < c + 1) return "Con periodo largo " + c + " hacen falta al menos " + (c + 1) + " sesiones; has puesto " + N + ".";
var BP = [], TR = [];
for (i = 1; i < N; i++) { var lo = Math.min(L[i], C[i - 1]), hi = Math.max(H[i], C[i - 1]); BP[i] = C[i] - lo; TR[i] = hi - lo; }
function med(n, fin) { var sb = 0, st = 0; for (var j = fin - n + 1; j <= fin; j++) { sb += BP[j]; st += TR[j]; } return st > 0 ? sb / st : 0.5; }
function uo(fin) { return 100 * (4 * med(a, fin) + 2 * med(b, fin) + med(c, fin)) / 7; }
var u = N - 1, x = uo(u), A = med(a, u), B = med(b, u), Cc = med(c, u);
var lec = x >= 70 ? "Sobrecompra (70 o más)" : x <= 30 ? "Sobreventa (30 o menos)" : x > 50 ? "Zona neutra con sesgo alcista" : "Zona neutra con sesgo bajista";
var r = [["Ultimate Oscillator", x, "num"], ["Lectura", lec, "texto"],
  ["Media del periodo corto (presión compradora ÷ rango)", A, "num"], ["Media del periodo medio", B, "num"], ["Media del periodo largo", Cc, "num"],
  ["Presión compradora de la última sesión", BP[u], "num"], ["Rango verdadero de la última sesión", TR[u], "num"]];
if (N >= c + 2) r.push(["Ultimate Oscillator de la sesión anterior", uo(u - 1), "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Larry Williams creó en 1976 este oscilador para evitar las señales falsas de los osciladores de un solo periodo: mezcla tres periodos con más peso en el corto. En cada sesión se calculan la presión compradora (BP) y el rango verdadero (TR):</p>
<code class="formula">BP = cierre − mínimo(mínimo de hoy, cierre de ayer)<br>TR = máximo(máximo de hoy, cierre de ayer) − mínimo(mínimo de hoy, cierre de ayer)<br>media del periodo = suma de BP ÷ suma de TR<br>UO = 100 × (4 × media de 7 + 2 × media de 14 + media de 28) ÷ 7</code>
<p>Como cada media va de 0 a 1, el oscilador va de 0 a 100. La primera sesión solo sirve para tener el cierre de ayer.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo, las medias de 7, 14 y 28 sesiones salen 0,652, 0,605 y 0,567. El oscilador es 100 × (4 × 0,652 + 2 × 0,605 + 0,567) ÷ 7 = <strong>62,6</strong>: zona neutra con sesgo alcista, sin llegar a la sobrecompra.</p>
<h2>Cómo interpretarlo</h2>
<p>Por encima de 70 se habla de sobrecompra y por debajo de 30, de sobreventa. Williams no proponía operar solo por esos niveles, sino por divergencias: una señal de compra aparece cuando el precio marca un mínimo más bajo y el oscilador no, con ese mínimo del oscilador por debajo de 30, y se confirma cuando el oscilador supera el máximo que hizo entre los dos mínimos. En una tendencia fuerte puede quedarse mucho tiempo en sobrecompra. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodos usa el Ultimate Oscillator?", "Los originales son 7, 14 y 28 sesiones, cada uno el doble del anterior, con pesos 4, 2 y 1. Puedes cambiarlos, pero conviene mantener la proporción."),
            ("¿Por qué mezcla tres periodos?", "Porque un oscilador de un solo periodo corto da muchas señales falsas. Al combinar tres, un movimiento tiene que notarse en varios plazos a la vez para llevar el oscilador a los extremos."),
            ("¿Qué es la presión compradora?", "Lo que ha subido el cierre desde el punto más bajo entre el mínimo de hoy y el cierre de ayer. Si el cierre queda arriba del rango, la presión compradora es alta."),
        ],
        "relacionadas": ["oscilador-estocastico-calcular", "williams-r-indicador", "rsi-indice-fuerza-relativa", "atr-volatilidad-stop-loss"],
    },
    {
        "slug": "chaikin-money-flow-cmf",
        "titulo": "Calculadora del Chaikin Money Flow (CMF)",
        "titulo_seo": "Calculadora del Chaikin Money Flow (CMF): flujo de dinero con máximos, mínimos, cierres y volumen",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Chaikin Money Flow (CMF) de 20 o 21 sesiones a partir de máximos, mínimos, cierres y volumen, y si domina la compra o la venta.",
        "palabras": ["chaikin money flow", "cmf", "calcular cmf", "indicador chaikin", "flujo de dinero chaikin", "cmf 20", "money flow chaikin trading"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo, el mínimo, el cierre y el volumen separados por espacios, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre volumen; …", "tipo": "texto", "valor": "50.26 49.71 49.93 18000; 51.74 50.8 51.12 22000; 51.59 50.75 51.37 15000; 53.51 51.86 52.62 26000; 52.71 51.89 52.22 25000; 53.63 52.18 53.0 12000; 53.14 51.91 52.76 19000; 54.91 53.19 54.03 27000; 55.7 54.53 54.91 23000; 55.58 54.88 55.1 28000; 54.58 53.75 54.16 26000; 55.72 54.19 54.75 10000; 56.9 54.95 55.91 27000; 56.13 55.37 55.75 8000; 55.56 54.5 55.2 23000; 57.14 55.69 56.27 16000; 57.61 56.5 56.77 25000; 58.22 56.46 57.29 15000; 58.6 57.68 58.02 14000; 59.31 58.0 58.84 30000; 60.59 59.55 60.07 23000; 62.03 60.91 61.25 25000; 60.86 59.62 60.54 21000; 61.71 60.53 61.39 17000; 63.37 62.16 62.64 29000; 63.2 62.69 62.9 13000; 64.85 63.51 64.13 24000; 65.83 64.38 65.28 22000; 66.55 65.78 66.18 20000; 66.24 65.18 65.85 18000", "ejemplo": "Por ejemplo: 51.74 50.8 51.12 22000; 51.59 50.75 51.37 15000"},
            {"id": "n", "etiqueta": "Periodo", "valor": 20, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], C = [], V = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 4 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo, el mínimo, el cierre y el volumen.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (4 >= 3 && (t[2] > t[0] || t[2] < t[1])) return "En la sesión " + (i + 1) + " el cierre no está entre el mínimo y el máximo.";
  if (4 === 4 && t[3] < 0) return "En la sesión " + (i + 1) + " el volumen es negativo.";
  H.push(t[0]); L.push(t[1]); C.push(t[2]); V.push(t[3]);
}
var N = H.length;

var n = Math.round(+v.n);
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (N < n) return "Con periodo " + n + " hacen falta al menos " + n + " sesiones; has puesto " + N + ".";
var M = [];
for (i = 0; i < N; i++) M[i] = H[i] > L[i] ? ((C[i] - L[i]) - (H[i] - C[i])) / (H[i] - L[i]) : 0;
function cmf(fin) { var sm = 0, sv = 0; for (var j = fin - n + 1; j <= fin; j++) { sm += M[j] * V[j]; sv += V[j]; } return sv > 0 ? sm / sv : 0; }
var u = N - 1, x = cmf(u), sv = 0, sm = 0;
for (i = u - n + 1; i <= u; i++) { sv += V[i]; sm += M[i] * V[i]; }
var lec = x >= 0.25 ? "Presión compradora fuerte" : x > 0.05 ? "Predomina la compra" : x <= -0.25 ? "Presión vendedora fuerte" : x < -0.05 ? "Predomina la venta" : "Equilibrio entre compra y venta";
function f3(z) { return z.toFixed(3).replace(".", ","); }
var r = [["Chaikin Money Flow", f3(x), "texto"], ["Lectura", lec, "texto"], ["Volumen de flujo de dinero del periodo", sm, "num"], ["Volumen total del periodo", sv, "int"],
  ["Multiplicador de la última sesión", f3(M[u]), "texto"]];
if (N >= n + 1) { var x0 = cmf(u - 1); r.push(["CMF de la sesión anterior", f3(x0), "texto"]);
  if (x0 <= 0 && x > 0) r.push(["Cruce", "Pasa a positivo en la última sesión", "texto"]); else if (x0 >= 0 && x < 0) r.push(["Cruce", "Pasa a negativo en la última sesión", "texto"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Marc Chaikin parte de una idea sencilla: si una sesión cierra cerca del máximo, ha dominado la compra; si cierra cerca del mínimo, la venta. Ese «dónde cierra» se pondera con el volumen:</p>
<code class="formula">multiplicador = [(cierre − mínimo) − (máximo − cierre)] ÷ (máximo − mínimo)<br>volumen de flujo = multiplicador × volumen<br>CMF = suma del volumen de flujo de n sesiones ÷ suma del volumen de n sesiones</code>
<p>El multiplicador vale +1 si cierra en el máximo, −1 si cierra en el mínimo y 0 si cierra justo en medio. Si el máximo y el mínimo coinciden, se toma 0. El CMF va de −1 a +1.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo y periodo 20, la suma del volumen de flujo de las últimas 20 sesiones es 787 y el volumen total, 406.000. El CMF es 787 ÷ 406.000 = <strong>0,002</strong>: prácticamente equilibrio entre compra y venta, aunque en la última sesión pasa a positivo.</p>
<h2>Cómo interpretarlo</h2>
<p>Un CMF positivo indica acumulación (se compra más de lo que se vende) y uno negativo, distribución. Cuanto más lejos de cero, más clara es la presión; por encima de +0,25 o por debajo de −0,25 se considera fuerte. Un precio que sube con el CMF bajando es una divergencia: la subida tiene poco apoyo del volumen. El indicador no mira los huecos entre sesiones, solo dónde cierra cada una dentro de su rango. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en el Chaikin Money Flow?", "Lo más habitual es 20 o 21 sesiones, aproximadamente un mes de bolsa."),
            ("¿Qué diferencia hay entre el CMF y la línea de acumulación/distribución?", "Usan el mismo volumen de flujo, pero la línea A/D lo acumula desde el principio y el CMF lo suma solo en un periodo y lo divide por el volumen, así que siempre queda entre −1 y +1."),
            ("¿Qué diferencia hay con el OBV?", "El OBV suma o resta todo el volumen según el cierre suba o baje respecto a ayer. El CMF reparte el volumen según dónde cierra la sesión dentro de su rango."),
        ],
        "relacionadas": ["obv-on-balance-volume", "mfi-money-flow-index", "vwap-precio-medio-ponderado-volumen", "rsi-indice-fuerza-relativa"],
    },
    {
        "slug": "mfi-money-flow-index",
        "titulo": "Calculadora del Money Flow Index (MFI)",
        "titulo_seo": "Calculadora del Money Flow Index (MFI): el RSI ponderado por volumen",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Money Flow Index (MFI) de 14 sesiones con el precio típico y el volumen, y si el valor está en sobrecompra o sobreventa.",
        "palabras": ["money flow index", "mfi", "calcular mfi", "indice de flujo de dinero", "mfi 14", "mfi indicador", "rsi con volumen"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo, el mínimo, el cierre y el volumen separados por espacios, y separa las sesiones con punto y coma. Con periodo 14 hacen falta al menos 15 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre volumen; …", "tipo": "texto", "valor": "50.26 49.71 49.93 18000; 51.74 50.8 51.12 22000; 51.59 50.75 51.37 15000; 53.51 51.86 52.62 26000; 52.71 51.89 52.22 25000; 53.63 52.18 53.0 12000; 53.14 51.91 52.76 19000; 54.91 53.19 54.03 27000; 55.7 54.53 54.91 23000; 55.58 54.88 55.1 28000; 54.58 53.75 54.16 26000; 55.72 54.19 54.75 10000; 56.9 54.95 55.91 27000; 56.13 55.37 55.75 8000; 55.56 54.5 55.2 23000; 57.14 55.69 56.27 16000; 57.61 56.5 56.77 25000; 58.22 56.46 57.29 15000; 58.6 57.68 58.02 14000; 59.31 58.0 58.84 30000; 60.59 59.55 60.07 23000; 62.03 60.91 61.25 25000; 60.86 59.62 60.54 21000; 61.71 60.53 61.39 17000; 63.37 62.16 62.64 29000; 63.2 62.69 62.9 13000; 64.85 63.51 64.13 24000; 65.83 64.38 65.28 22000; 66.55 65.78 66.18 20000; 66.24 65.18 65.85 18000", "ejemplo": "Por ejemplo: 51.74 50.8 51.12 22000; 51.59 50.75 51.37 15000"},
            {"id": "n", "etiqueta": "Periodo", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], C = [], V = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 4 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo, el mínimo, el cierre y el volumen.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (4 >= 3 && (t[2] > t[0] || t[2] < t[1])) return "En la sesión " + (i + 1) + " el cierre no está entre el mínimo y el máximo.";
  if (4 === 4 && t[3] < 0) return "En la sesión " + (i + 1) + " el volumen es negativo.";
  H.push(t[0]); L.push(t[1]); C.push(t[2]); V.push(t[3]);
}
var N = H.length;

var n = Math.round(+v.n);
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (N < n + 1) return "Con periodo " + n + " hacen falta al menos " + (n + 1) + " sesiones; has puesto " + N + ".";
var TP = [];
for (i = 0; i < N; i++) TP[i] = (H[i] + L[i] + C[i]) / 3;
function mfi(fin) { var p = 0, q = 0; for (var j = fin - n + 1; j <= fin; j++) { var f = TP[j] * V[j]; if (TP[j] > TP[j - 1]) p += f; else if (TP[j] < TP[j - 1]) q += f; }
  return [q === 0 ? (p === 0 ? 50 : 100) : 100 - 100 / (1 + p / q), p, q]; }
var u = N - 1, m = mfi(u), x = m[0];
var lec = x >= 80 ? "Sobrecompra (80 o más)" : x <= 20 ? "Sobreventa (20 o menos)" : x > 50 ? "Zona neutra con sesgo alcista" : x < 50 ? "Zona neutra con sesgo bajista" : "Neutro";
var r = [["Money Flow Index", x, "num"], ["Lectura", lec, "texto"], ["Flujo de dinero positivo", m[1], "num"], ["Flujo de dinero negativo", m[2], "num"],
  ["Ratio de flujo (positivo ÷ negativo)", m[2] > 0 ? m[1] / m[2] : "Sin flujo negativo", m[2] > 0 ? "num" : "texto"], ["Precio típico de la última sesión", TP[u], "num"]];
if (N >= n + 2) r.push(["MFI de la sesión anterior", mfi(u - 1)[0], "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El MFI, de Gene Quong y Avrum Soudack, es como el RSI pero con volumen: no solo mira si el precio sube o baja, sino cuánto dinero se mueve en cada sesión.</p>
<code class="formula">precio típico = (máximo + mínimo + cierre) ÷ 3<br>flujo de dinero = precio típico × volumen<br>flujo positivo = suma del flujo de las sesiones en que el precio típico sube<br>flujo negativo = suma del flujo de las sesiones en que baja<br>MFI = 100 − 100 ÷ (1 + flujo positivo ÷ flujo negativo)</code>
<p>Se suman las últimas n sesiones; cada una se compara con la anterior. Si el precio típico no cambia, esa sesión no cuenta.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo y periodo 14, el flujo positivo de las últimas 14 sesiones es 15.749.827 y el negativo, 2.450.760. La relación es 6,43 y el MFI, 100 − 100 ÷ (1 + 6,43) = <strong>86,5</strong>: sobrecompra, con el flujo positivo más de seis veces mayor que el negativo.</p>
<h2>Cómo interpretarlo</h2>
<p>El MFI va de 0 a 100. Por encima de 80 se considera sobrecompra y por debajo de 20, sobreventa (algunos usan 90 y 10 para tener menos señales). Lo más útil son las divergencias: si el precio marca un máximo nuevo y el MFI no, la subida se hace con menos dinero. En tendencias fuertes puede quedarse mucho tiempo en los extremos. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿En qué se diferencia el MFI del RSI?", "El RSI solo usa los cierres. El MFI usa el precio típico de la sesión y lo multiplica por el volumen, así que una subida con mucho volumen pesa más que una con poco."),
            ("¿Qué niveles se usan en el MFI?", "Lo habitual es 80 para la sobrecompra y 20 para la sobreventa. El periodo más usado es 14 sesiones."),
            ("¿Qué pasa si no hay ninguna sesión bajista en el periodo?", "El flujo negativo es cero y el MFI vale 100, el máximo posible."),
        ],
        "relacionadas": ["rsi-indice-fuerza-relativa", "chaikin-money-flow-cmf", "obv-on-balance-volume", "oscilador-estocastico-calcular"],
    },
    {
        "slug": "awesome-oscillator-ao",
        "titulo": "Calculadora del Awesome Oscillator (AO)",
        "titulo_seo": "Calculadora del Awesome Oscillator de Bill Williams: medias de 5 y 34 del precio medio",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Awesome Oscillator de Bill Williams con las medias simples de 5 y 34 sesiones del precio medio, el color de la barra y el cruce de la línea cero.",
        "palabras": ["awesome oscillator", "oscilador asombroso", "ao bill williams", "calcular awesome oscillator", "awesome oscillator formula", "ao 5 34", "oscilador impresionante"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo y el mínimo separados por un espacio (si añades el cierre, se ignora), y separa las sesiones con punto y coma. Con 5 y 34 sesiones hacen falta al menos 34 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo; …", "tipo": "texto", "valor": "49.8 49.1; 50.2 49.4; 49.9 49.2; 50.5 49.7; 50.1 49.5; 50.6 49.9; 50.26 49.71; 51.74 50.8; 51.59 50.75; 53.51 51.86; 52.71 51.89; 53.63 52.18; 53.14 51.91; 54.91 53.19; 55.7 54.53; 55.58 54.88; 54.58 53.75; 55.72 54.19; 56.9 54.95; 56.13 55.37; 55.56 54.5; 57.14 55.69; 57.61 56.5; 58.22 56.46; 58.6 57.68; 59.31 58.0; 60.59 59.55; 62.03 60.91; 60.86 59.62; 61.71 60.53; 63.37 62.16; 63.2 62.69; 64.85 63.51; 65.83 64.38; 66.55 65.78; 66.24 65.18", "ejemplo": "Por ejemplo: 51.74 50.8; 51.59 50.75"},
            {"id": "a", "etiqueta": "Media rápida", "valor": 5, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "b", "etiqueta": "Media lenta", "valor": 34, "unidad": "sesiones", "min": 2, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var P = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length < 2 || t.length > 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo y el mínimo.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  P.push((t[0] + t[1]) / 2);
}
var a = Math.round(+v.a), b = Math.round(+v.b), N = P.length;
if (!(a >= 1 && b > a)) return "La media rápida tiene que tener menos sesiones que la lenta.";
if (N < b) return "Con media lenta de " + b + " hacen falta al menos " + b + " sesiones; has puesto " + N + ".";
function sma(n, fin) { var s = 0; for (var j = fin - n + 1; j <= fin; j++) s += P[j]; return s / n; }
function ao(fin) { return sma(a, fin) - sma(b, fin); }
var u = N - 1, x = ao(u), r = [["Awesome Oscillator", x, "num"], ["Media de " + a + " sesiones del precio medio", sma(a, u), "num"], ["Media de " + b + " sesiones del precio medio", sma(b, u), "num"]];
if (N >= b + 1) {
  var x0 = ao(u - 1);
  r.push(["AO de la sesión anterior", x0, "num"], ["Barra", x > x0 ? "Verde: sube respecto a la anterior" : x < x0 ? "Roja: baja respecto a la anterior" : "Igual que la anterior", "texto"]);
  if (x0 <= 0 && x > 0) r.push(["Cruce de la línea cero", "Alcista: pasa de negativo a positivo", "texto"]);
  else if (x0 >= 0 && x < 0) r.push(["Cruce de la línea cero", "Bajista: pasa de positivo a negativo", "texto"]);
  else r.push(["Cruce de la línea cero", "No hay cruce en la última sesión", "texto"]);
}
r.push(["Lectura", x > 0 ? "Por encima de cero: el impulso a corto plazo es alcista" : x < 0 ? "Por debajo de cero: el impulso a corto plazo es bajista" : "En cero", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Awesome Oscillator, de Bill Williams, compara el impulso de las últimas 5 sesiones con el de las últimas 34. No usa el cierre, sino el punto medio de cada sesión:</p>
<code class="formula">precio medio = (máximo + mínimo) ÷ 2<br>AO = media simple de 5 sesiones del precio medio − media simple de 34 sesiones del precio medio</code>
<p>Cada valor se dibuja como una barra: verde si es mayor que la anterior y roja si es menor.</p>
<h2>Ejemplo</h2>
<p>Con las 36 sesiones del ejemplo, la media de 5 sesiones del precio medio es 64,82 y la de 34, 56,47. El AO es 64,82 − 56,47 = <strong>8,35</strong>, y la barra es verde, porque la anterior era 8,23.</p>
<h2>Cómo interpretarlo</h2>
<p>Un AO positivo indica que el precio medio de los últimos días está por encima del de las últimas semanas: impulso alcista. Williams describió tres señales: el cruce de la línea cero, el «platillo» (dos barras que bajan y una que sube, todo por encima de cero, o al revés por debajo) y los «dos picos» (dos mínimos por debajo de cero con el segundo menos profundo). Como todas las medias, va con retraso respecto al precio. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre el Awesome Oscillator y el MACD?", "Los dos restan una media corta de una larga. El MACD usa medias exponenciales de 12 y 26 cierres; el AO, medias simples de 5 y 34 precios medios, y no tiene línea de señal."),
            ("¿Qué significan las barras verdes y rojas?", "Una barra verde es mayor que la anterior y una roja, menor. No indican si el AO es positivo o negativo, sino si el impulso aumenta o disminuye."),
            ("¿Por qué usa el precio medio y no el cierre?", "Williams consideraba que el punto medio del rango refleja mejor dónde se ha negociado la sesión que el cierre, que puede ser un precio aislado."),
        ],
        "relacionadas": ["macd-indicador-calcular", "momentum-tasa-cambio-roc", "media-movil", "media-movil-exponencial-ema-trading"],
    },
    {
        "slug": "media-movil-hull-hma",
        "titulo": "Calculadora de la media móvil de Hull (HMA)",
        "titulo_seo": "Calculadora de la media móvil de Hull (HMA): fórmula, pendiente y comparación con la media simple",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la media móvil de Hull (HMA) de una lista de cierres con las medias ponderadas WMA, su pendiente y si el precio está por encima o por debajo.",
        "palabras": ["media movil de hull", "hull moving average", "hma", "calcular hma", "hma formula", "media hull trading", "hma 9", "media movil ponderada wma"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente y elige el periodo. Con periodo n hacen falta n + √n − 1 cierres (11 con periodo 9).",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "20.1 20.4 20.2 20.8 21.1 21 21.5 21.9 21.6 22 22.4 22.1 21.8 21.5 21.9 22.3 22.8 23.1 22.9 23.4", "ejemplo": "Por ejemplo: 20.1 20.4 20.2 20.8 ..."},
            {"id": "n", "etiqueta": "Periodo de la media", "valor": 9, "unidad": "sesiones", "min": 2, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
var n = Math.round(+v.n);
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
if (!(n >= 2)) return "El periodo tiene que ser de al menos 2 sesiones.";
var h = Math.floor(n / 2), q = Math.floor(Math.sqrt(n)), N = xs.length, need = n + q - 1;
if (N < need) return "Con periodo " + n + " hacen falta al menos " + need + " cierres; has puesto " + N + ".";
function wma(arr, k, fin) { var s = 0, w = 0; for (var j = 0; j < k; j++) { s += arr[fin - j] * (k - j); w += k - j; } return s / w; }
var D = [];
for (var i = n - 1; i < N; i++) D[i] = 2 * wma(xs, h, i) - wma(xs, n, i);
function hma(fin) { return wma(D, q, fin); }
var u = N - 1, x = hma(u), c = xs[u], s = 0;
for (i = u - n + 1; i <= u; i++) s += xs[i];
var r = [["Media de Hull (HMA)", x, "num"], ["Media ponderada de " + h + " sesiones", wma(xs, h, u), "num"], ["Media ponderada de " + n + " sesiones", wma(xs, n, u), "num"],
  ["Media simple de " + n + " sesiones, para comparar", s / n, "num"], ["Último cierre", c, "num"],
  ["Precio frente a la HMA", c > x ? "Por encima" : c < x ? "Por debajo" : "Igual", "texto"]];
if (N >= need + 1) { var x0 = hma(u - 1); r.push(["HMA de la sesión anterior", x0, "num"], ["Pendiente", x > x0 ? "Sube: tendencia alcista" : x < x0 ? "Baja: tendencia bajista" : "Plana", "texto"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Alan Hull diseñó en 2005 esta media para que siga al precio casi sin retraso y siendo suave. Usa medias móviles ponderadas (WMA), en las que el cierre más reciente pesa n, el anterior n − 1 y así hasta 1:</p>
<code class="formula">D = 2 × WMA(n ÷ 2) − WMA(n)<br>HMA = WMA de los últimos √n valores de D</code>
<p>n ÷ 2 y √n se redondean hacia abajo: con periodo 9 se usan WMA de 4 y de 9 cierres, y la WMA final es de 3 valores. Restar la media larga del doble de la corta compensa el retraso, y la última media suaviza el resultado.</p>
<h2>Ejemplo</h2>
<p>Con los 20 cierres del ejemplo y periodo 9, la WMA de 4 sesiones del último día es 23,13 y la de 9, 22,70. Haciendo lo mismo en los tres últimos días y ponderando 3, 2 y 1, la HMA sale <strong>23,39</strong>, frente a una media simple de 9 sesiones de 22,42: la de Hull va mucho más pegada al último cierre (23,4).</p>
<h2>Cómo interpretarlo</h2>
<p>Lo más habitual es mirar la pendiente: si la HMA sube, la tendencia es alcista, y si baja, bajista. Al reaccionar tan rápido, en mercados laterales cambia de dirección a menudo y da señales falsas. Por la forma en que compensa el retraso, puede pasarse de los precios: en una subida fuerte puede quedar incluso por encima del último cierre. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en la media de Hull?", "Hull sugería periodos más cortos para operar a corto plazo y más largos para tendencias. Los más usados son 9, 16, 20 y 55 sesiones; 9 es el valor por defecto en muchas plataformas."),
            ("¿Qué es una media móvil ponderada (WMA)?", "Una media en la que cada cierre pesa según lo reciente que es: con 4 sesiones, el último cuenta 4 veces, el anterior 3, luego 2 y el más antiguo 1, y se divide entre 10."),
            ("¿Es mejor la HMA que la EMA?", "Reacciona antes que la EMA del mismo periodo, pero también se gira más con el ruido. Ninguna es mejor en todos los casos."),
        ],
        "relacionadas": ["media-movil-exponencial-ema-trading", "media-movil", "macd-indicador-calcular", "trix-indicador-triple-ema"],
    },
    {
        "slug": "elder-ray-bull-bear-power",
        "titulo": "Calculadora del Elder Ray (Bull Power y Bear Power)",
        "titulo_seo": "Calculadora del Elder Ray: Bull Power y Bear Power con la EMA de 13 sesiones",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Elder Ray de Alexander Elder: la fuerza compradora (Bull Power) y vendedora (Bear Power) frente a la EMA de 13 sesiones.",
        "palabras": ["elder ray", "bull power", "bear power", "elder ray index", "calcular elder ray", "fuerza compradora vendedora", "indicador alexander elder"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo, el mínimo y el cierre separados por espacios, y separa las sesiones con punto y coma. Con periodo 13 hacen falta al menos 13 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 51.74 50.8 51.12; 51.59 50.75 51.37"},
            {"id": "n", "etiqueta": "Periodo de la EMA", "valor": 13, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], C = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length < 3 || t.length > 4 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo, el mínimo y el cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (t[2] > t[0] || t[2] < t[1]) return "En la sesión " + (i + 1) + " el cierre no está entre el mínimo y el máximo.";
  H.push(t[0]); L.push(t[1]); C.push(t[2]);
}
var N = H.length, n = Math.round(+v.n);
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (N < n) return "Con periodo " + n + " hacen falta al menos " + n + " sesiones; has puesto " + N + ".";

function emaSerie(xs, n, ini) { var k = 2 / (n + 1), out = [], s = 0, j;
  for (j = ini; j < ini + n; j++) s += xs[j];
  out[ini + n - 1] = s / n;
  for (j = ini + n; j < xs.length; j++) out[j] = xs[j] * k + out[j - 1] * (1 - k);
  return out; }

var E = emaSerie(C, n, 0), u = N - 1, bu = H[u] - E[u], be = L[u] - E[u];
var r = [["Bull Power (fuerza compradora)", bu, "num"], ["Bear Power (fuerza vendedora)", be, "num"], ["EMA de " + n + " sesiones", E[u], "num"]];
if (N >= n + 1) {
  var bu0 = H[u - 1] - E[u - 1], be0 = L[u - 1] - E[u - 1], sube = E[u] > E[u - 1];
  r.push(["Bull Power de la sesión anterior", bu0, "num"], ["Bear Power de la sesión anterior", be0, "num"],
    ["Pendiente de la EMA", sube ? "Sube: tendencia alcista" : E[u] < E[u - 1] ? "Baja: tendencia bajista" : "Plana", "texto"]);
  var s = "Sin señal según las reglas de Elder";
  if (sube && be < 0 && be > be0) s = "Posible compra: EMA al alza y Bear Power negativo pero subiendo";
  else if (E[u] < E[u - 1] && bu > 0 && bu < bu0) s = "Posible venta: EMA a la baja y Bull Power positivo pero bajando";
  r.push(["Señal", s, "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Alexander Elder presentó este indicador en su libro <em>Vivir del trading</em> (1993). Toma la media móvil exponencial de 13 cierres como el «valor de consenso» y mide cuánto se alejan de ella los compradores y los vendedores:</p>
<code class="formula">EMA de 13 = media móvil exponencial de los cierres (k = 2 ÷ 14)<br>Bull Power = máximo de la sesión − EMA<br>Bear Power = mínimo de la sesión − EMA</code>
<p>La EMA arranca con la media simple de los 13 primeros cierres.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo, la EMA de 13 de la última sesión es 62,19. El máximo fue 66,24 y el mínimo 65,18, así que el Bull Power es 66,24 − 62,19 = <strong>4,05</strong> y el Bear Power, 65,18 − 62,19 = <strong>2,99</strong>. Los dos son positivos: incluso el mínimo del día quedó por encima del consenso, una tendencia alcista muy marcada.</p>
<h2>Cómo interpretarlo</h2>
<p>El Bull Power mide hasta dónde han podido subir los compradores por encima del consenso, y el Bear Power hasta dónde han podido bajar los vendedores. Elder lo combinaba con la pendiente de la EMA: compraba con la EMA subiendo y el Bear Power negativo pero recuperándose, y vendía con la EMA bajando y el Bull Power positivo pero debilitándose. Las divergencias (precio en máximos y Bull Power cada vez más bajo) avisan de que la tendencia pierde fuerza. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Por qué se usa la EMA de 13 sesiones?", "Es el periodo que proponía Elder para gráficos diarios: lo bastante corto para seguir el precio y lo bastante largo para filtrar el ruido. Se puede cambiar."),
            ("¿Puede el Bear Power ser positivo?", "Sí. Si incluso el mínimo de la sesión está por encima de la EMA, el Bear Power sale positivo, algo típico de subidas fuertes. Del mismo modo, el Bull Power puede ser negativo en caídas fuertes."),
            ("¿Qué diferencia hay entre el Elder Ray y el Force Index?", "Los dos son de Elder. El Elder Ray compara el máximo y el mínimo con la EMA; el Force Index multiplica el cambio del cierre por el volumen."),
        ],
        "relacionadas": ["media-movil-exponencial-ema-trading", "macd-indicador-calcular", "force-index-elder", "adx-indice-direccional-medio"],
    },
    {
        "slug": "force-index-elder",
        "titulo": "Calculadora del Force Index de Elder",
        "titulo_seo": "Calculadora del Force Index de Elder: cambio del cierre por el volumen y su EMA de 2 y 13",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Force Index de Alexander Elder con el cambio del cierre por el volumen, su EMA de 13 y la de 2 sesiones, y qué lado domina.",
        "palabras": ["force index", "indice de fuerza", "force index elder", "calcular force index", "indice de fuerza elder", "efi", "force index 13"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el cierre y el volumen separados por un espacio, y separa las sesiones con punto y coma. Con la EMA de 13 hacen falta al menos 14 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: cierre volumen; …", "tipo": "texto", "valor": "49.93 18000; 51.12 22000; 51.37 15000; 52.62 26000; 52.22 25000; 53.0 12000; 52.76 19000; 54.03 27000; 54.91 23000; 55.1 28000; 54.16 26000; 54.75 10000; 55.91 27000; 55.75 8000; 55.2 23000; 56.27 16000; 56.77 25000; 57.29 15000; 58.02 14000; 58.84 30000; 60.07 23000; 61.25 25000; 60.54 21000; 61.39 17000; 62.64 29000; 62.9 13000; 64.13 24000; 65.28 22000; 66.18 20000; 65.85 18000", "ejemplo": "Por ejemplo: 51.12 22000; 51.37 15000"},
            {"id": "n", "etiqueta": "Periodo de la EMA larga", "valor": 13, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "m", "etiqueta": "Periodo de la EMA corta", "valor": 2, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var C = [], V = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 2 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el cierre y el volumen.";
  if (t[1] < 0) return "En la sesión " + (i + 1) + " el volumen es negativo.";
  C.push(t[0]); V.push(t[1]);
}
var N = C.length, n = Math.round(+v.n), m = Math.round(+v.m);
if (!(n >= 1 && m >= 1)) return "Los periodos tienen que ser de al menos 1 sesión.";
var need = Math.max(n, m) + 1;
if (N < need) return "Con estos periodos hacen falta al menos " + need + " sesiones; has puesto " + N + ".";
var F = [];
for (i = 1; i < N; i++) F[i] = (C[i] - C[i - 1]) * V[i];

function emaSerie(xs, n, ini) { var k = 2 / (n + 1), out = [], s = 0, j;
  for (j = ini; j < ini + n; j++) s += xs[j];
  out[ini + n - 1] = s / n;
  for (j = ini + n; j < xs.length; j++) out[j] = xs[j] * k + out[j - 1] * (1 - k);
  return out; }

var El = emaSerie(F, n, 1), Ec = emaSerie(F, m, 1), u = N - 1, x = El[u];
var r = [["Force Index (EMA de " + n + ")", x, "num"], ["Force Index (EMA de " + m + ")", Ec[u], "num"], ["Force Index de la última sesión (sin suavizar)", F[u], "num"]];
if (N >= n + 2) { var x0 = El[u - 1]; r.push(["Force Index (EMA de " + n + ") de la sesión anterior", x0, "num"]);
  if (x0 <= 0 && x > 0) r.push(["Cruce de la línea cero", "Pasa a positivo: toman el control los compradores", "texto"]);
  else if (x0 >= 0 && x < 0) r.push(["Cruce de la línea cero", "Pasa a negativo: toman el control los vendedores", "texto"]); }
r.push(["Lectura", x > 0 ? "Dominan los compradores" : x < 0 ? "Dominan los vendedores" : "Equilibrio", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Force Index, de Alexander Elder, junta en un número las tres cosas que mueven el mercado: la dirección del precio, cuánto se mueve y con cuánto volumen:</p>
<code class="formula">Force Index de una sesión = (cierre de hoy − cierre de ayer) × volumen de hoy<br>Force Index de n = media móvil exponencial de n sesiones de esos valores (k = 2 ÷ (n + 1))</code>
<p>La EMA arranca con la media simple de los n primeros valores. Elder usaba dos versiones: la EMA de 2 sesiones para buscar entradas y la de 13 para la tendencia.</p>
<h2>Ejemplo</h2>
<p>En la última sesión del ejemplo el cierre baja de 66,18 a 65,85 con 18.000 títulos: (65,85 − 66,18) × 18.000 = <strong>−5.940</strong>. Aun así, la EMA de 13 sesiones sigue en <strong>14.034</strong> (venía de 17.363) y la de 2, en 2.783: los compradores siguen dominando, aunque con menos fuerza.</p>
<h2>Cómo interpretarlo</h2>
<p>Un Force Index positivo indica que dominan los compradores y uno negativo, los vendedores. El de 13 sesiones cruzando la línea cero marca cambios de tendencia. Elder compraba cuando, con la tendencia al alza, el de 2 sesiones se volvía negativo (un retroceso), y vendía en el caso contrario. El valor depende del precio y del volumen de cada acción, así que no se comparan valores entre acciones distintas. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en el Force Index?", "Elder proponía la EMA de 2 sesiones para el corto plazo y la de 13 para la tendencia intermedia."),
            ("¿Por qué el Force Index da números tan grandes?", "Porque multiplica un cambio de precio por el volumen. Lo que importa es el signo, la tendencia y los máximos o mínimos respecto a sus propios valores pasados, no la cifra."),
            ("¿Qué diferencia hay con el OBV?", "El OBV suma o resta todo el volumen según suba o baje el cierre. El Force Index también tiene en cuenta cuánto ha cambiado el precio."),
        ],
        "relacionadas": ["elder-ray-bull-bear-power", "obv-on-balance-volume", "media-movil-exponencial-ema-trading", "momentum-tasa-cambio-roc"],
    },
    {
        "slug": "curva-coppock-indicador",
        "titulo": "Calculadora de la curva de Coppock",
        "titulo_seo": "Calculadora de la curva de Coppock: ROC de 14 y 11 meses y media ponderada de 10",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la curva de Coppock con los cierres mensuales: suma de las ROC de 14 y 11 meses suavizada con una media ponderada de 10 meses.",
        "palabras": ["curva de coppock", "coppock curve", "indicador coppock", "calcular coppock", "coppock formula", "coppock mensual", "senal compra coppock"],
        "intro": "Pega los cierres mensuales (el último precio de cada mes) del más antiguo al más reciente. Con 14, 11 y 10 meses hacen falta al menos 24 cierres.",
        "campos": [
            {"id": "xs", "etiqueta": "Cierres mensuales (del más antiguo al más reciente)", "tipo": "texto", "valor": "3800 3920 4050 4180 4120 4280 4390 4510 4460 4600 4720 4650 4480 4210 3980 3850 3790 3700 3820 3950 4060 4150 4280 4370 4450 4590 4680 4800", "ejemplo": "Por ejemplo: 3800 3920 4050 4180 ..."},
            {"id": "a", "etiqueta": "ROC larga", "valor": 14, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "b", "etiqueta": "ROC corta", "valor": 11, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "w", "etiqueta": "Media ponderada", "valor": 10, "unidad": "meses", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!xs.length || xs.some(function (x) { return !isFinite(x) || x <= 0; })) return "Escribe los cierres mensuales separados por espacios; tienen que ser mayores que cero.";
var a = Math.round(+v.a), b = Math.round(+v.b), w = Math.round(+v.w), N = xs.length;
if (!(a >= 1 && b >= 1 && w >= 1)) return "Los periodos tienen que ser de al menos 1 mes.";
var L = Math.max(a, b), need = L + w;
if (N < need) return "Con estos periodos hacen falta al menos " + need + " cierres mensuales; has puesto " + N + ".";
var S = [], i;
for (i = L; i < N; i++) S[i] = (xs[i] / xs[i - a] - 1) * 100 + (xs[i] / xs[i - b] - 1) * 100;
function cop(fin) { var s = 0, p = 0; for (var j = 0; j < w; j++) { s += S[fin - j] * (w - j); p += w - j; } return s / p; }
var u = N - 1, x = cop(u);
var r = [["Curva de Coppock", x, "num"], ["ROC de " + a + " meses", (xs[u] / xs[u - a] - 1) * 100, "pct"], ["ROC de " + b + " meses", (xs[u] / xs[u - b] - 1) * 100, "pct"]];
if (N >= need + 1) { var x0 = cop(u - 1); r.push(["Curva del mes anterior", x0, "num"]);
  var s = "Sin señal";
  if (x < 0 && x > x0) s = "Señal de compra: la curva está por debajo de cero y se ha girado al alza";
  else if (x0 <= 0 && x > 0) s = "Cruza a positivo: confirma la subida";
  else if (x > 0 && x < x0) s = "Por encima de cero pero bajando: la subida pierde fuerza";
  else if (x < 0) s = "Por debajo de cero y bajando: todavía no hay señal";
  else s = "Por encima de cero y subiendo";
  r.push(["Lectura", s, "texto"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Edwin Coppock publicó este indicador en 1962 para detectar el final de las caídas largas de la bolsa. Se calcula con cierres mensuales:</p>
<code class="formula">ROC de 14 = (cierre de este mes ÷ cierre de hace 14 meses − 1) × 100<br>ROC de 11 = (cierre de este mes ÷ cierre de hace 11 meses − 1) × 100<br>curva de Coppock = media ponderada de 10 meses de (ROC 14 + ROC 11)</code>
<p>En la media ponderada el mes más reciente pesa 10, el anterior 9 y así hasta 1, y se divide entre 55.</p>
<h2>Ejemplo</h2>
<p>Con los 28 cierres mensuales del ejemplo, el último (4.800) está un 14,0 % por encima del de hace 14 meses (4.210) y un 26,6 % por encima del de hace 11 (3.790). Suavizando la suma de los últimos 10 meses, la curva sale <strong>8,17</strong>, cuando el mes anterior estaba en −0,82: después de la caída, la curva acaba de cruzar a positivo y confirma la subida.</p>
<h2>Cómo interpretarlo</h2>
<p>La señal clásica de compra es que la curva, estando por debajo de cero, gire hacia arriba. Coppock la pensó solo para comprar en índices amplios (como el S&amp;P 500) y en gráfico mensual; no da señales de venta. Da pocas señales, y algunas llegan tarde o fallan en mercados laterales. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Por qué 14 y 11 meses?", "Según contó Coppock, un sacerdote le dijo que el duelo por una pérdida dura entre 11 y 14 meses, y pensó que el mercado se recupera de las caídas en un plazo parecido."),
            ("¿Se puede usar con datos diarios o semanales?", "Se puede calcular, pero la curva se diseñó para cierres mensuales de índices. Con datos diarios da muchas más señales y menos fiables."),
            ("¿La curva de Coppock da señales de venta?", "En su versión original, no: solo la de compra cuando gira al alza por debajo de cero. Algunos usan el giro a la baja por encima de cero como aviso, pero no es parte del método."),
        ],
        "relacionadas": ["momentum-tasa-cambio-roc", "macd-indicador-calcular", "media-movil", "per-ajustado-cape-shiller"],
    },
    {
        "slug": "media-adaptativa-kaufman-kama",
        "titulo": "Calculadora de la media móvil adaptativa de Kaufman (KAMA)",
        "titulo_seo": "Calculadora de la media adaptativa de Kaufman (KAMA) con el ratio de eficiencia",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la media móvil adaptativa de Kaufman (KAMA) con el ratio de eficiencia de 10 sesiones y las constantes de 2 y 30, y su pendiente.",
        "palabras": ["kama", "media adaptativa kaufman", "kaufman adaptive moving average", "calcular kama", "ratio de eficiencia", "kama 10 2 30", "media movil adaptativa"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente. Con el ratio de eficiencia de 10 sesiones hacen falta al menos 11 cierres; cuantos más pongas, menos depende el resultado del arranque.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "20.1 20.4 20.2 20.8 21.1 21 21.5 21.9 21.6 22 22.4 22.1 21.8 21.5 21.9 22.3 22.8 23.1 22.9 23.4", "ejemplo": "Por ejemplo: 20.1 20.4 20.2 20.8 ..."},
            {"id": "n", "etiqueta": "Periodo del ratio de eficiencia", "valor": 10, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "f", "etiqueta": "Media rápida", "valor": 2, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "s", "etiqueta": "Media lenta", "valor": 30, "unidad": "sesiones", "min": 2, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
var n = Math.round(+v.n), f = Math.round(+v.f), s = Math.round(+v.s), N = xs.length, i;
if (!(n >= 1)) return "El periodo del ratio de eficiencia tiene que ser de al menos 1 sesión.";
if (!(f >= 1 && s > f)) return "La media rápida tiene que tener menos sesiones que la lenta.";
if (N < n + 1) return "Con periodo " + n + " hacen falta al menos " + (n + 1) + " cierres; has puesto " + N + ".";
var fs = 2 / (f + 1), ss = 2 / (s + 1), K = [], ER = [], SC = [], sm = 0;
for (i = 0; i < n; i++) sm += xs[i];
K[n - 1] = sm / n;
for (i = n; i < N; i++) {
  var cambio = Math.abs(xs[i] - xs[i - n]), vol = 0;
  for (var j = i - n + 1; j <= i; j++) vol += Math.abs(xs[j] - xs[j - 1]);
  ER[i] = vol > 0 ? cambio / vol : 0;
  SC[i] = Math.pow(ER[i] * (fs - ss) + ss, 2);
  K[i] = K[i - 1] + SC[i] * (xs[i] - K[i - 1]);
}
var u = N - 1, x = K[u], c = xs[u];
var r = [["Media adaptativa de Kaufman (KAMA)", x, "num"], ["Ratio de eficiencia", ER[u].toFixed(3).replace(".", ","), "texto"],
  ["Constante de suavizado", SC[u].toFixed(4).replace(".", ","), "texto"], ["KAMA de la sesión anterior", K[u - 1], "num"], ["Último cierre", c, "num"],
  ["Precio frente a la KAMA", c > x ? "Por encima" : c < x ? "Por debajo" : "Igual", "texto"],
  ["Pendiente", x > K[u - 1] ? "Sube" : x < K[u - 1] ? "Baja" : "Plana", "texto"],
  ["Lectura del mercado", ER[u] >= 0.6 ? "Tendencia clara: la KAMA sigue de cerca al precio" : ER[u] <= 0.3 ? "Mucho ruido: la KAMA casi no se mueve" : "Tendencia moderada", "texto"]];
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Perry Kaufman presentó en 1995 una media que se acelera cuando el precio va en una dirección clara y se frena cuando solo hay ruido. Para eso mide la eficiencia del movimiento:</p>
<code class="formula">ratio de eficiencia (ER) = |cierre de hoy − cierre de hace 10 sesiones| ÷ suma de los 10 cambios diarios en valor absoluto<br>constante (SC) = [ER × (2 ÷ 3 − 2 ÷ 31) + 2 ÷ 31]²<br>KAMA de hoy = KAMA de ayer + SC × (cierre de hoy − KAMA de ayer)</code>
<p>2 ÷ 3 y 2 ÷ 31 son las constantes de una media exponencial de 2 y de 30 sesiones. La KAMA arranca con la media simple de los 10 primeros cierres.</p>
<h2>Ejemplo</h2>
<p>Con los 20 cierres del ejemplo, en las últimas 10 sesiones el precio pasa de 22 a 23,4 (1,4 de cambio), pero recorre 3,6 sumando cada subida y bajada: el ratio de eficiencia es 1,4 ÷ 3,6 = 0,389 y la constante, 0,0892. Así, la KAMA sube de 21,85 a <strong>21,99</strong>, todavía por debajo del último cierre: tendencia moderada.</p>
<h2>Cómo interpretarlo</h2>
<p>El ratio de eficiencia va de 0 (todo es ruido) a 1 (el precio va en línea recta). Con un ER alto, la KAMA se comporta casi como una media de 2 sesiones; con uno bajo, como una de 30 o incluso más lenta, porque la constante se eleva al cuadrado. Kaufman la usaba como filtro de tendencia: comprar cuando la KAMA gira al alza y vender cuando gira a la baja. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué parámetros usa la KAMA?", "Los que propuso Kaufman son 10 sesiones para el ratio de eficiencia, 2 para la media rápida y 30 para la lenta: KAMA(10, 2, 30)."),
            ("¿Qué es el ratio de eficiencia?", "El cambio neto del precio dividido entre todo lo que se ha movido arriba y abajo en el mismo periodo. Un 1 significa que ha ido en línea recta y un valor cerca de 0, que ha ido y vuelto."),
            ("¿Por qué la KAMA casi no se mueve en mercados laterales?", "Porque con un ratio de eficiencia bajo la constante de suavizado es muy pequeña, y cada día solo recorre una fracción mínima de la distancia hasta el precio."),
        ],
        "relacionadas": ["media-movil-exponencial-ema-trading", "media-movil-hull-hma", "media-movil", "adx-indice-direccional-medio"],
    },
    {
        "slug": "linea-acumulacion-distribucion-ad",
        "titulo": "Calculadora de la línea de acumulación/distribución (A/D)",
        "titulo_seo": "Calculadora de la línea de acumulación/distribución de Chaikin y del oscilador de Chaikin",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la línea de acumulación/distribución (A/D) de Chaikin con máximos, mínimos, cierres y volumen, el oscilador de Chaikin y si diverge del precio.",
        "palabras": ["linea de acumulacion distribucion", "acumulacion distribucion", "a/d line", "accumulation distribution", "adl", "oscilador de chaikin", "calcular acumulacion distribucion"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo, el mínimo, el cierre y el volumen separados por espacios, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre volumen; …", "tipo": "texto", "valor": "50.26 49.71 49.93 18000; 51.74 50.8 51.12 22000; 51.59 50.75 51.37 15000; 53.51 51.86 52.62 26000; 52.71 51.89 52.22 25000; 53.63 52.18 53.0 12000; 53.14 51.91 52.76 19000; 54.91 53.19 54.03 27000; 55.7 54.53 54.91 23000; 55.58 54.88 55.1 28000; 54.58 53.75 54.16 26000; 55.72 54.19 54.75 10000; 56.9 54.95 55.91 27000; 56.13 55.37 55.75 8000; 55.56 54.5 55.2 23000; 57.14 55.69 56.27 16000; 57.61 56.5 56.77 25000; 58.22 56.46 57.29 15000; 58.6 57.68 58.02 14000; 59.31 58.0 58.84 30000; 60.59 59.55 60.07 23000; 62.03 60.91 61.25 25000; 60.86 59.62 60.54 21000; 61.71 60.53 61.39 17000; 63.37 62.16 62.64 29000; 63.2 62.69 62.9 13000; 64.85 63.51 64.13 24000; 65.83 64.38 65.28 22000; 66.55 65.78 66.18 20000; 66.24 65.18 65.85 18000", "ejemplo": "Por ejemplo: 51.74 50.8 51.12 22000; 51.59 50.75 51.37 15000"},
            {"id": "n", "etiqueta": "Sesiones para comparar con el precio", "valor": 20, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], C = [], V = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 4 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo, el mínimo, el cierre y el volumen.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (t[2] > t[0] || t[2] < t[1]) return "En la sesión " + (i + 1) + " el cierre no está entre el mínimo y el máximo.";
  if (t[3] < 0) return "En la sesión " + (i + 1) + " el volumen es negativo.";
  H.push(t[0]); L.push(t[1]); C.push(t[2]); V.push(t[3]);
}
var N = H.length;

var n = Math.round(+v.n);
if (!(n >= 1)) return "El número de sesiones para comparar tiene que ser al menos 1.";
if (N < n + 1) return "Para comparar " + n + " sesiones hacen falta al menos " + (n + 1) + "; has puesto " + N + ".";
var A = [], ac = 0;
for (i = 0; i < N; i++) { var mf = H[i] > L[i] ? ((C[i] - L[i]) - (H[i] - C[i])) / (H[i] - L[i]) : 0; ac += mf * V[i]; A[i] = ac; }
var u = N - 1, dA = A[u] - A[u - n], dP = C[u] - C[u - n];
var r = [["Línea de acumulación/distribución", A[u], "num"], ["Cambio de la línea en " + n + " sesiones", dA, "num"], ["Cambio del cierre en " + n + " sesiones", dP, "num"]];
var d = dP > 0 && dA < 0 ? "Divergencia bajista: el precio sube pero la línea A/D baja" : dP < 0 && dA > 0 ? "Divergencia alcista: el precio baja pero la línea A/D sube" : dP > 0 && dA > 0 ? "Confirmación: el precio y la línea A/D suben" : dP < 0 && dA < 0 ? "Confirmación: el precio y la línea A/D bajan" : "Sin dirección clara";
r.push(["Precio frente a la línea A/D", d, "texto"]);
if (N >= 11) {

function emaSerie(xs, n, ini) { var k = 2 / (n + 1), out = [], s = 0, j;
  for (j = ini; j < ini + n; j++) s += xs[j];
  out[ini + n - 1] = s / n;
  for (j = ini + n; j < xs.length; j++) out[j] = xs[j] * k + out[j - 1] * (1 - k);
  return out; }

  var e3 = emaSerie(A, 3, 0), e10 = emaSerie(A, 10, 0), co = e3[u] - e10[u];
  r.push(["Oscilador de Chaikin (EMA 3 − EMA 10)", co, "num"]);
  var co0 = e3[u - 1] - e10[u - 1];
  if (co0 <= 0 && co > 0) r.push(["Cruce del oscilador", "Pasa a positivo", "texto"]); else if (co0 >= 0 && co < 0) r.push(["Cruce del oscilador", "Pasa a negativo", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Marc Chaikin creó la línea de acumulación/distribución para ver si el volumen acompaña al precio. En cada sesión mira dónde cierra dentro de su rango y le asigna esa parte del volumen:</p>
<code class="formula">multiplicador = [(cierre − mínimo) − (máximo − cierre)] ÷ (máximo − mínimo)<br>volumen de flujo = multiplicador × volumen<br>línea A/D de hoy = línea A/D de ayer + volumen de flujo de hoy<br>oscilador de Chaikin = EMA de 3 de la línea A/D − EMA de 10 de la línea A/D</code>
<p>La línea empieza en cero con la primera sesión que pongas, así que lo que cuenta no es su valor sino hacia dónde va.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo, la línea A/D acaba en <strong>−19.873</strong>. En las últimas 20 sesiones sube 787 mientras el cierre pasa de 55,10 a 65,85: los dos suben, así que el volumen confirma la subida, aunque con poca fuerza. El oscilador de Chaikin sale 2.770, positivo.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la línea A/D sube, se está acumulando (comprando) y si baja, distribuyendo (vendiendo). Lo más útil son las divergencias: un precio que marca máximos con la línea A/D bajando indica que la subida no tiene el respaldo del volumen. El indicador no tiene en cuenta los huecos entre sesiones: una acción que abre muy arriba y cierra en mínimos cuenta como distribución aunque haya subido. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre la línea A/D y el OBV?", "El OBV suma o resta todo el volumen según el cierre suba o baje respecto a ayer. La línea A/D reparte el volumen según dónde cierra la sesión dentro de su rango, sin mirar el cierre anterior."),
            ("¿Qué diferencia hay con el Chaikin Money Flow?", "Usan el mismo volumen de flujo. La línea A/D lo acumula desde el principio; el CMF lo suma solo en un periodo (20 o 21 sesiones) y lo divide por el volumen."),
            ("¿Por qué la línea A/D da un número negativo si el precio sube?", "Porque empieza en cero con la primera sesión y arrastra todo lo anterior. Lo que importa es su dirección y si acompaña al precio, no si es positiva o negativa."),
        ],
        "relacionadas": ["chaikin-money-flow-cmf", "obv-on-balance-volume", "mfi-money-flow-index", "force-index-elder"],
    },
    {
        "slug": "indicador-vortex-vi",
        "titulo": "Calculadora del indicador Vortex (VI+ y VI−)",
        "titulo_seo": "Calculadora del indicador Vortex: VI+ y VI− de 14 sesiones y sus cruces",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el indicador Vortex (VI+ y VI−) con máximos, mínimos y cierres, y te dice si hay cruce alcista o bajista entre las dos líneas.",
        "palabras": ["indicador vortex", "vortex indicator", "vi+ vi-", "calcular vortex", "vortex 14", "cruce vortex", "movimiento vortex"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo, el mínimo y el cierre separados por espacios, y separa las sesiones con punto y coma. Con periodo 14 hacen falta al menos 15 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "50.26 49.71 49.93; 51.74 50.8 51.12; 51.59 50.75 51.37; 53.51 51.86 52.62; 52.71 51.89 52.22; 53.63 52.18 53.0; 53.14 51.91 52.76; 54.91 53.19 54.03; 55.7 54.53 54.91; 55.58 54.88 55.1; 54.58 53.75 54.16; 55.72 54.19 54.75; 56.9 54.95 55.91; 56.13 55.37 55.75; 55.56 54.5 55.2; 57.14 55.69 56.27; 57.61 56.5 56.77; 58.22 56.46 57.29; 58.6 57.68 58.02; 59.31 58.0 58.84; 60.59 59.55 60.07; 62.03 60.91 61.25; 60.86 59.62 60.54; 61.71 60.53 61.39; 63.37 62.16 62.64; 63.2 62.69 62.9; 64.85 63.51 64.13; 65.83 64.38 65.28; 66.55 65.78 66.18; 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 51.74 50.8 51.12; 51.59 50.75 51.37"},
            {"id": "n", "etiqueta": "Periodo", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], C = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo, el mínimo y el cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (t[2] > t[0] || t[2] < t[1]) return "En la sesión " + (i + 1) + " el cierre no está entre el mínimo y el máximo.";
  H.push(t[0]); L.push(t[1]); C.push(t[2]);
}
var N = H.length, n = Math.round(+v.n);
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (N < n + 1) return "Con periodo " + n + " hacen falta al menos " + (n + 1) + " sesiones; has puesto " + N + ".";
var P = [], M = [], T = [];
for (i = 1; i < N; i++) {
  P[i] = Math.abs(H[i] - L[i - 1]); M[i] = Math.abs(L[i] - H[i - 1]);
  T[i] = Math.max(H[i] - L[i], Math.abs(H[i] - C[i - 1]), Math.abs(L[i] - C[i - 1]));
}
function vi(fin) { var sp = 0, sm = 0, st = 0; for (var j = fin - n + 1; j <= fin; j++) { sp += P[j]; sm += M[j]; st += T[j]; }
  return st > 0 ? [sp / st, sm / st] : null; }
var u = N - 1, a = vi(u);
if (!a) return "En esas sesiones no hay rango: el precio no se ha movido.";
var r = [["VI+ (movimiento alcista)", a[0].toFixed(3).replace(".", ","), "texto"], ["VI− (movimiento bajista)", a[1].toFixed(3).replace(".", ","), "texto"],
  ["Diferencia VI+ − VI−", a[0] - a[1], "num"]];
if (N >= n + 2) { var b = vi(u - 1);
  if (b) { r.push(["VI+ de la sesión anterior", b[0].toFixed(3).replace(".", ","), "texto"], ["VI− de la sesión anterior", b[1].toFixed(3).replace(".", ","), "texto"]);
    if (b[0] <= b[1] && a[0] > a[1]) r.push(["Cruce", "Cruce alcista: VI+ pasa por encima de VI−", "texto"]);
    else if (b[0] >= b[1] && a[0] < a[1]) r.push(["Cruce", "Cruce bajista: VI− pasa por encima de VI+", "texto"]); } }
r.push(["Lectura", a[0] > a[1] ? "Domina el movimiento alcista" : a[0] < a[1] ? "Domina el movimiento bajista" : "Equilibrio", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Etienne Botes y Douglas Siepman presentaron el indicador Vortex en 2010. Compara cuánto sube el máximo de hoy respecto al mínimo de ayer con cuánto baja el mínimo de hoy respecto al máximo de ayer:</p>
<code class="formula">VM+ = |máximo de hoy − mínimo de ayer|<br>VM− = |mínimo de hoy − máximo de ayer|<br>TR = rango verdadero = el mayor de (máximo − mínimo, |máximo − cierre de ayer|, |mínimo − cierre de ayer|)<br>VI+ = suma de 14 VM+ ÷ suma de 14 TR<br>VI− = suma de 14 VM− ÷ suma de 14 TR</code>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo, en las últimas 14 los VM+ suman 25,61, los VM− 9,56 y los rangos verdaderos 20,76. Así, VI+ = 25,61 ÷ 20,76 = <strong>1,234</strong> y VI− = 9,56 ÷ 20,76 = <strong>0,461</strong>. VI+ está muy por encima: domina el movimiento alcista.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuando VI+ está por encima de VI−, domina el movimiento alcista, y al revés. La señal más usada es el cruce: VI+ cruzando por encima de VI− indica el posible inicio de una subida y el cruce contrario, de una bajada. Cuanto más separadas estén las dos líneas, más fuerte es la tendencia. En mercados laterales las líneas se cruzan a menudo y dan señales falsas. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en el indicador Vortex?", "Sus autores probaron entre 14 y 30 sesiones; el más usado es 14. Con más sesiones las líneas son más suaves y se cruzan menos."),
            ("¿Por qué VI+ y VI− pueden ser mayores que 1?", "Porque el movimiento entre el mínimo de ayer y el máximo de hoy puede ser mayor que el rango verdadero de la sesión. Valores por encima de 1 indican una tendencia muy marcada."),
            ("¿Qué se parece al indicador Vortex?", "El sistema direccional de Welles Wilder (+DI y −DI del ADX), que también separa el movimiento alcista del bajista y lo divide por el rango verdadero."),
        ],
        "relacionadas": ["adx-indice-direccional-medio", "atr-volatilidad-stop-loss", "aroon-indicador-calcular", "macd-indicador-calcular"],
    },
    {
        "slug": "chande-momentum-oscillator-cmo",
        "titulo": "Calculadora del oscilador de momento de Chande (CMO)",
        "titulo_seo": "Calculadora del oscilador de momento de Chande (CMO): sobrecompra en +50 y sobreventa en −50",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el oscilador de momento de Chande (CMO) con los cierres: suma de subidas y bajadas, valor entre −100 y +100 y si hay sobrecompra.",
        "palabras": ["chande momentum oscillator", "cmo", "oscilador de chande", "calcular cmo", "cmo indicador", "momento de chande", "tushar chande"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente, separados por espacios. Con periodo 14 hacen falta al menos 15 cierres.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "49.93 51.12 51.37 52.62 52.22 53.0 52.76 54.03 54.91 55.1 54.16 54.75 55.91 55.75 55.2 56.27 56.77 57.29 58.02 58.84 60.07 61.25 60.54 61.39 62.64 62.9 64.13 65.28 66.18 65.85", "ejemplo": "Por ejemplo: 49.93 51.12 51.37 52.62 ..."},
            {"id": "n", "etiqueta": "Periodo", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "lim", "etiqueta": "Nivel de sobrecompra (y de sobreventa en negativo)", "valor": 50, "min": 1, "max": 100, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
var n = Math.round(+v.n), N = xs.length, lim = +v.lim;
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (!(lim > 0 && lim <= 100)) return "El nivel de sobrecompra tiene que estar entre 1 y 100.";
if (N < n + 1) return "Con periodo " + n + " hacen falta al menos " + (n + 1) + " cierres; has puesto " + N + ".";
function cmo(fin) { var su = 0, sd = 0; for (var j = fin - n + 1; j <= fin; j++) { var d = xs[j] - xs[j - 1]; if (d > 0) su += d; else sd -= d; }
  return [su, sd, su + sd > 0 ? 100 * (su - sd) / (su + sd) : 0]; }
var u = N - 1, a = cmo(u), x = a[2];
var r = [["Oscilador de Chande (CMO)", x, "num"], ["Suma de las subidas", a[0], "num"], ["Suma de las bajadas", a[1], "num"]];
if (N >= n + 2) r.push(["CMO de la sesión anterior", cmo(u - 1)[2], "num"]);
r.push(["Lectura", x >= lim ? "Sobrecompra: el momento alcista es muy fuerte" : x <= -lim ? "Sobreventa: el momento bajista es muy fuerte" : x > 0 ? "Momento alcista, sin sobrecompra" : x < 0 ? "Momento bajista, sin sobreventa" : "Neutro", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Tushar Chande presentó este oscilador en su libro <em>The New Technical Trader</em> (1994). Suma por separado lo que el precio ha subido y lo que ha bajado en las últimas sesiones:</p>
<code class="formula">Su = suma de las subidas de cierre a cierre en n sesiones<br>Sd = suma de las bajadas (en positivo) en n sesiones<br>CMO = 100 × (Su − Sd) ÷ (Su + Sd)</code>
<p>El resultado va de −100 (todas las sesiones bajan) a +100 (todas suben).</p>
<h2>Ejemplo</h2>
<p>Con los 30 cierres del ejemplo, en las últimas 14 sesiones el precio sube en total 10,62 y baja 1,04. El CMO es 100 × (10,62 − 1,04) ÷ (10,62 + 1,04) = <strong>82,2</strong>, por encima de +50: sobrecompra, con un momento alcista muy fuerte.</p>
<h2>Cómo interpretarlo</h2>
<p>Chande tomaba +50 como sobrecompra y −50 como sobreventa. Un CMO cerca de cero indica que no hay tendencia; cuanto más lejos de cero, más fuerte es el movimiento. También se usan los cruces de la línea cero y las divergencias con el precio. A diferencia del RSI, no suaviza los datos, así que reacciona antes y muestra mejor los extremos. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre el CMO y el RSI?", "Los dos comparan subidas y bajadas, pero el RSI usa medias suavizadas y va de 0 a 100, mientras que el CMO usa sumas simples y va de −100 a +100. Con los mismos datos, el CMO llega antes a los extremos."),
            ("¿Qué periodo se usa?", "Los más habituales son 9, 14 y 20 sesiones. Con menos sesiones el oscilador es más rápido y da más señales, también más falsas."),
            ("¿Qué niveles indican sobrecompra y sobreventa?", "Los de Chande son +50 y −50. Hay quien usa niveles más exigentes, como +70 y −70, para tener menos señales."),
        ],
        "relacionadas": ["rsi-indice-fuerza-relativa", "momentum-tasa-cambio-roc", "oscilador-estocastico-calcular", "williams-r-indicador"],
    },
    {
        "slug": "ulcer-index-indicador",
        "titulo": "Calculadora del Ulcer Index",
        "titulo_seo": "Calculadora del Ulcer Index: profundidad y duración de las caídas desde máximos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Ulcer Index de Peter Martin con los cierres: mide lo profundas y largas que son las caídas desde el último máximo.",
        "palabras": ["ulcer index", "indice de ulcera", "calcular ulcer index", "ulcer index peter martin", "riesgo caidas", "drawdown medio", "martin ratio"],
        "intro": "Pega los precios de cierre (o los valores liquidativos de un fondo) del más antiguo al más reciente, separados por espacios. Con periodo 14 hacen falta al menos 27 cierres.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "100 102 101 104 106 105 103 99 97 98 101 103 102 100 96 94 95 97 99 101 100 98 97 99 102 104 103 101 100 102", "ejemplo": "Por ejemplo: 100 102 101 104 ..."},
            {"id": "n", "etiqueta": "Periodo", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!xs.length || xs.some(function (x) { return !isFinite(x) || x <= 0; })) return "Escribe los cierres separados por espacios; tienen que ser mayores que cero.";
var n = Math.round(+v.n), N = xs.length, i, j;
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
var need = 2 * n - 1;
if (N < need) return "Con periodo " + n + " hacen falta al menos " + need + " cierres; has puesto " + N + ".";
var R = [];
for (i = n - 1; i < N; i++) { var mx = -Infinity; for (j = i - n + 1; j <= i; j++) mx = Math.max(mx, xs[j]); R[i] = 100 * (xs[i] - mx) / mx; }
function ui(fin) { var s = 0, peor = 0; for (var k = fin - n + 1; k <= fin; k++) { s += R[k] * R[k]; peor = Math.min(peor, R[k]); } return [Math.sqrt(s / n), peor]; }
var u = N - 1, a = ui(u);
var r = [["Ulcer Index", a[0], "num"], ["Caída actual desde el máximo de " + n + " sesiones", R[u], "pct"], ["Peor caída del periodo", a[1], "pct"]];
if (N >= need + 1) r.push(["Ulcer Index de la sesión anterior", ui(u - 1)[0], "num"]);
r.push(["Lectura", a[0] < 1 ? "Caídas muy pequeñas" : a[0] < 5 ? "Caídas moderadas" : a[0] < 10 ? "Caídas importantes" : "Caídas muy fuertes", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Peter Martin y Byron McCann presentaron el Ulcer Index en 1987 para medir el riesgo que de verdad molesta al inversor: las caídas desde el último máximo y el tiempo que tarda en recuperarse. Para cada sesión se mira cuánto está por debajo del máximo de las últimas n sesiones y luego se hace la raíz de la media de los cuadrados:</p>
<code class="formula">caída de la sesión = 100 × (cierre − máximo de n sesiones) ÷ máximo de n sesiones<br>Ulcer Index = √(media de las n últimas caídas al cuadrado)</code>
<p>Las sesiones en máximos cuentan como caída cero. Al elevar al cuadrado, las caídas grandes pesan mucho más que las pequeñas.</p>
<h2>Ejemplo</h2>
<p>Con los 30 cierres del ejemplo y periodo 14, la peor de las últimas 14 caídas es del −10,4 % (96 frente al máximo de 106) y la última, del −1,9 % (102 frente a 104). La raíz de la media de las 14 caídas al cuadrado da un Ulcer Index de <strong>4,83</strong>, algo menos que el 5,67 de la sesión anterior: el precio se está recuperando.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más alto, más profundas o más largas han sido las caídas. Un valor que sube anticipa más tensión para el inversor aunque el precio no caiga de golpe. Martin lo usaba también para comparar fondos: la rentabilidad extra dividida entre el Ulcer Index es el «Martin ratio» o índice de rendimiento de la úlcera. A diferencia de la desviación típica, no castiga las subidas fuertes. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre el Ulcer Index y la volatilidad?", "La volatilidad (desviación típica) cuenta igual las subidas que las bajadas. El Ulcer Index solo mide las caídas desde máximos y su duración."),
            ("¿Qué periodo se usa?", "Martin lo calculaba con 14 periodos en gráficos diarios o semanales. Para comparar fondos se usa a veces con varios años de datos mensuales."),
            ("¿Qué es un Ulcer Index bueno?", "No hay un valor universal: depende del activo y del periodo. Sirve para comparar activos entre sí o ver si un mismo activo está pasando por una racha peor de lo normal."),
        ],
        "relacionadas": ["maximo-drawdown", "ratio-sortino", "ratio-sharpe", "atr-volatilidad-stop-loss"],
    },
    {
        "slug": "mass-index-dorsey",
        "titulo": "Calculadora del Mass Index de Dorsey",
        "titulo_seo": "Calculadora del Mass Index de Donald Dorsey: rango de las sesiones y abultamiento de giro",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Mass Index de Donald Dorsey con los máximos y mínimos: EMA de 9 del rango, suma de 25 sesiones y si hay abultamiento de giro.",
        "palabras": ["mass index", "indice de masa trading", "mass index dorsey", "calcular mass index", "reversal bulge", "abultamiento de giro", "mass index 25"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo y el mínimo separados por un espacio, y separa las sesiones con punto y coma. Con los periodos de 9 y 25 sesiones hacen falta al menos 41 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo; …", "tipo": "texto", "valor": "40.42 39.78; 40.56 39.94; 40.8 40.1; 40.99 40.38; 41.31 40.63; 41.61 40.95; 41.92 41.31; 42.3 41.62; 42.61 42.0; 42.98 42.32; 43.28 42.67; 43.59 42.97; 43.88 43.22; 44.14 43.42; 44.27 43.65; 44.41 43.78; 44.53 43.84; 44.59 43.85; 44.55 43.86; 44.48 43.83; 44.44 43.69; 44.25 43.64; 44.17 43.45; 43.98 43.34; 43.82 43.2; 43.68 43.06; 43.57 42.93; 43.52 42.8; 43.41 42.79; 43.43 42.74; 43.41 42.81; 43.8 42.58; 44.21 42.44; 44.61 42.39; 44.98 42.47; 45.29 42.69; 45.54 43.04; 45.72 43.5; 45.84 44.07; 45.91 44.69; 45.95 45.35; 46.33 45.64; 46.63 45.97; 46.92 46.24; 47.13 46.52; 47.34 46.73; 47.5 46.87; 47.65 46.94; 47.68 47.02; 47.68 47.04", "ejemplo": "Por ejemplo: 40.42 39.78; 40.56 39.94"},
            {"id": "e", "etiqueta": "Periodo de las medias exponenciales", "valor": 9, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "s", "etiqueta": "Sesiones que se suman", "valor": 25, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var R = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 2 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo y el mínimo.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  R.push(t[0] - t[1]);
}
var N = R.length, e = Math.round(+v.e), s = Math.round(+v.s);
if (!(e >= 1 && s >= 1)) return "Los periodos tienen que ser de al menos 1 sesión.";
var need = 2 * e - 1 + s;
if (N < need) return "Con estos periodos hacen falta al menos " + need + " sesiones; has puesto " + N + ".";

function emaSerie(xs, n, ini) { var k = 2 / (n + 1), out = [], sm = 0, j;
  for (j = ini; j < ini + n; j++) sm += xs[j];
  out[ini + n - 1] = sm / n;
  for (j = ini + n; j < xs.length; j++) out[j] = xs[j] * k + out[j - 1] * (1 - k);
  return out; }

var E1 = emaSerie(R, e, 0), E2 = emaSerie(E1, e, e - 1), Q = [], MI = [], ini = 2 * e - 2;
for (i = ini; i < N; i++) { if (!(E2[i] > 0)) return "El rango de las sesiones es cero: el precio no se ha movido."; Q[i] = E1[i] / E2[i]; }
for (i = ini + s - 1; i < N; i++) { var sm = 0; for (var j = i - s + 1; j <= i; j++) sm += Q[j]; MI[i] = sm; }
var u = N - 1, x = MI[u], armado = false, senal = -1, maxMI = -Infinity;
for (i = ini + s - 1; i < N; i++) { maxMI = Math.max(maxMI, MI[i]); if (MI[i] > 27) armado = true; else if (armado && MI[i] < 26.5) { senal = i; armado = false; } }
var r = [["Mass Index", x, "num"], ["Rango de la última sesión", R[u], "num"], ["Mass Index máximo de los datos", maxMI, "num"]];
if (N >= need + 1) r.push(["Mass Index de la sesión anterior", MI[u - 1], "num"]);
var lect;
if (senal >= 0) lect = senal === u ? "Abultamiento de giro: acaba de bajar de 26,5 tras pasar de 27" : "Hubo abultamiento de giro hace " + (u - senal) + " sesiones";
else if (armado) lect = "Por encima de 27: atento a que baje de 26,5";
else lect = "Sin abultamiento de giro";
r.push(["Lectura", lect, "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Donald Dorsey presentó el Mass Index en 1992. No mira hacia dónde va el precio, sino si el rango de las sesiones (máximo − mínimo) se ensancha, algo que suele pasar antes de un giro:</p>
<code class="formula">EMA simple = media exponencial de 9 sesiones del rango (máximo − mínimo)<br>EMA doble = media exponencial de 9 sesiones de la EMA simple<br>cociente = EMA simple ÷ EMA doble<br>Mass Index = suma de los últimos 25 cocientes</code>
<p>Cada media arranca con la media simple de sus 9 primeros valores. Si el rango no cambia, el cociente vale 1 y el Mass Index, 25.</p>
<h2>Ejemplo</h2>
<p>Con las 50 sesiones del ejemplo, el rango pasa de unos 0,6 a 2,6 en la sesión 36 y después vuelve a estrecharse. El Mass Index llega a 28,31, por encima de 27, y en la última sesión baja a <strong>26,32</strong>, por debajo de 26,5 (la anterior estaba en 26,53): es un abultamiento de giro.</p>
<h2>Cómo interpretarlo</h2>
<p>La señal de Dorsey es el «abultamiento de giro» (reversal bulge): el Mass Index sube por encima de 27 y después baja de 26,5. Indica que la volatilidad se ha disparado y vuelve a calmarse, y que la tendencia actual puede girarse. El indicador no dice hacia dónde: hay que mirar la tendencia del precio o una media móvil para saber si el giro sería al alza o a la baja. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué es el abultamiento de giro del Mass Index?", "Que el Mass Index pase de 27 y luego baje de 26,5. Dorsey lo usaba como aviso de que la tendencia puede cambiar."),
            ("¿El Mass Index dice si el precio subirá o bajará?", "No. Solo avisa de un posible giro porque el rango de las sesiones se ha ensanchado. La dirección hay que sacarla de la tendencia del precio."),
            ("¿Por qué hacen falta tantas sesiones?", "Porque la media doble necesita 17 sesiones para arrancar y después se suman 25 cocientes: en total, 41 sesiones con los valores de Dorsey."),
        ],
        "relacionadas": ["atr-volatilidad-stop-loss", "bandas-bollinger-calcular", "media-movil-exponencial-ema-trading", "canales-keltner-calcular"],
    },
    {
        "slug": "oscilador-precio-sin-tendencia-dpo",
        "titulo": "Calculadora del oscilador de precio sin tendencia (DPO)",
        "titulo_seo": "Calculadora del DPO (Detrended Price Oscillator): precio sin tendencia para ver ciclos",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el oscilador de precio sin tendencia (DPO): el cierre desplazado menos la media simple de 20 sesiones, para ver los ciclos del precio.",
        "palabras": ["dpo", "detrended price oscillator", "oscilador sin tendencia", "calcular dpo", "dpo indicador", "ciclos del precio", "oscilador de precio sin tendencia"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente, separados por espacios. Con periodo 20 hacen falta al menos 20 cierres.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "49.93 51.12 51.37 52.62 52.22 53.0 52.76 54.03 54.91 55.1 54.16 54.75 55.91 55.75 55.2 56.27 56.77 57.29 58.02 58.84 60.07 61.25 60.54 61.39 62.64 62.9 64.13 65.28 66.18 65.85", "ejemplo": "Por ejemplo: 49.93 51.12 51.37 52.62 ..."},
            {"id": "n", "etiqueta": "Periodo de la media", "valor": 20, "unidad": "sesiones", "min": 2, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
var n = Math.round(+v.n), N = xs.length;
if (!(n >= 2)) return "El periodo tiene que ser de al menos 2 sesiones.";
if (N < n) return "Con periodo " + n + " hacen falta al menos " + n + " cierres; has puesto " + N + ".";
var d = Math.floor(n / 2) + 1;
function dpo(fin) { var s = 0; for (var j = fin - n + 1; j <= fin; j++) s += xs[j]; return [xs[fin - d] - s / n, s / n]; }
var u = N - 1, a = dpo(u);
var r = [["DPO", a[0], "num"], ["Media simple de " + n + " sesiones", a[1], "num"], ["Cierre de hace " + d + " sesiones", xs[u - d], "num"], ["Desplazamiento", d, "int"]];
if (N >= n + 1) r.push(["DPO de la sesión anterior", dpo(u - 1)[0], "num"]);
r.push(["Lectura", a[0] > 0 ? "El precio estaba por encima de su media: parte alta del ciclo" : a[0] < 0 ? "El precio estaba por debajo de su media: parte baja del ciclo" : "En la media", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El DPO quita la tendencia al precio para que se vean sus ciclos. Compara un cierre pasado con la media simple centrada en esa fecha:</p>
<code class="formula">desplazamiento = n ÷ 2 + 1 sesiones (redondeando n ÷ 2 hacia abajo)<br>DPO = cierre de hace (n ÷ 2 + 1) sesiones − media simple de los últimos n cierres</code>
<p>Con n = 20 se compara el cierre de hace 11 sesiones con la media de los últimos 20 cierres. Por eso el DPO describe el pasado reciente, no la sesión de hoy.</p>
<h2>Ejemplo</h2>
<p>Con los 30 cierres del ejemplo y periodo 20, la media de los últimos 20 cierres es 59,66 y el cierre de hace 11 sesiones, 58,02. El DPO es 58,02 − 59,66 = <strong>−1,64</strong>: en ese momento el precio estaba por debajo de su media, en la parte baja del ciclo.</p>
<h2>Cómo interpretarlo</h2>
<p>El DPO oscila alrededor de cero: positivo cuando el precio estaba por encima de su media y negativo cuando estaba por debajo. Midiendo la distancia entre sus máximos (o sus mínimos) se estima la duración de los ciclos, y con eso cuándo podría llegar el siguiente. No sirve como señal de compra o venta en tiempo real precisamente porque está desplazado hacia atrás. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Por qué el DPO está desplazado hacia atrás?", "Porque una media simple de 20 sesiones refleja el precio de mitad del periodo. Comparándola con el cierre de hace 11 sesiones, la tendencia se cancela y queda solo el ciclo."),
            ("¿Para qué sirve el DPO?", "Para ver ciclos: cada cuántas sesiones hace el precio un mínimo o un máximo, quitando la tendencia de fondo. No está pensado para dar señales en el momento."),
            ("¿Qué periodo se usa?", "Uno algo mayor que la mitad del ciclo que se busca. El más habitual es 20 sesiones."),
        ],
        "relacionadas": ["media-movil", "momentum-tasa-cambio-roc", "macd-indicador-calcular", "bandas-bollinger-calcular"],
    },
    {
        "slug": "kst-know-sure-thing",
        "titulo": "Calculadora del indicador KST (Know Sure Thing)",
        "titulo_seo": "Calculadora del KST (Know Sure Thing) de Martin Pring con cuatro ROC suavizadas y su señal",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el KST de Martin Pring: cuatro tasas de cambio (10, 15, 20 y 30 sesiones) suavizadas y ponderadas, con su línea de señal de 9.",
        "palabras": ["kst", "know sure thing", "indicador kst", "calcular kst", "kst martin pring", "kst trading", "kst señal"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente, separados por espacios. Con los periodos diarios de Pring hacen falta al menos 45 cierres, y 53 para la línea de señal.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "100.17 101.08 101.57 102.61 103.72 103.47 103.11 104.72 104.94 105.1 107.09 107.82 109.43 110.17 111.3 111.26 112.39 114.07 114.93 116.31 117.52 117.27 118.69 119.71 120.03 119.71 121.38 122.12 123.44 125.15 126.47 128.28 128.83 130.35 131.01 132.86 134.57 134.4 132.63 131.05 131.27 130.21 129.62 128.24 127.36 126.18 124.93 124.23 123.53 123.6 123.14 123.27 123.22 123.5 123.01 121.31 121.27 121.49 121.56 120.82", "ejemplo": "Por ejemplo: 100.17 101.08 101.57 ..."},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!xs.length || xs.some(function (x) { return !isFinite(x) || x <= 0; })) return "Escribe los cierres separados por espacios; tienen que ser mayores que cero.";
var N = xs.length, R = [10, 15, 20, 30], M = [10, 10, 10, 15], P = [1, 2, 3, 4], i, k;
if (N < 45) return "Hacen falta al menos 45 cierres; has puesto " + N + ".";
function rcma(k, fin) { var s = 0; for (var j = fin - M[k] + 1; j <= fin; j++) s += (xs[j] / xs[j - R[k]] - 1) * 100; return s / M[k]; }
var K = [];
for (i = 44; i < N; i++) { var s = 0; for (k = 0; k < 4; k++) s += P[k] * rcma(k, i); K[i] = s; }
var u = N - 1, x = K[u];
var r = [["KST", x, "num"]];
if (N >= 53) { var sg = function (fin) { var t = 0; for (var j = fin - 8; j <= fin; j++) t += K[j]; return t / 9; };
  var g = sg(u); r.push(["Línea de señal (media de 9)", g, "num"]);
  if (N >= 54) { var g0 = sg(u - 1), x0 = K[u - 1];
    if (x0 <= g0 && x > g) r.push(["Cruce", "Cruce alcista: el KST pasa por encima de la señal", "texto"]);
    else if (x0 >= g0 && x < g) r.push(["Cruce", "Cruce bajista: el KST pasa por debajo de la señal", "texto"]); }
  r.push(["KST frente a la señal", x > g ? "Por encima: momento alcista" : x < g ? "Por debajo: momento bajista" : "Igual", "texto"]); }
if (N >= 46) r.push(["KST de la sesión anterior", K[u - 1], "num"]);
for (k = 0; k < 4; k++) r.push(["ROC de " + R[k] + " sesiones suavizada (media de " + M[k] + ")", rcma(k, u), "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Martin Pring creó el KST («Know Sure Thing») para juntar en una sola línea el momento del precio a corto, medio y largo plazo. Con los periodos que propuso para gráficos diarios:</p>
<code class="formula">ROC de n = (cierre de hoy ÷ cierre de hace n sesiones − 1) × 100<br>RCMA1 = media simple de 10 de la ROC de 10<br>RCMA2 = media simple de 10 de la ROC de 15<br>RCMA3 = media simple de 10 de la ROC de 20<br>RCMA4 = media simple de 15 de la ROC de 30<br>KST = RCMA1 × 1 + RCMA2 × 2 + RCMA3 × 3 + RCMA4 × 4<br>señal = media simple de 9 del KST</code>
<p>Las ROC más largas pesan más porque marcan la tendencia de fondo.</p>
<h2>Ejemplo</h2>
<p>Con los 60 cierres del ejemplo, el precio sube hasta 134,57 y luego cae hasta 120,82. Las ROC suavizadas de 10, 15 y 20 sesiones ya son negativas (−3,6 %, −6,8 % y −6,7 %), mientras que la de 30 sigue en +4,2 %. Ponderándolas, el KST es −3,6 × 1 − 6,8 × 2 − 6,7 × 3 + 4,2 × 4 ≈ <strong>−20,6</strong>, muy por debajo de su señal (14,4): el momento se ha vuelto bajista.</p>
<h2>Cómo interpretarlo</h2>
<p>Un KST por encima de cero indica momento alcista y por debajo, bajista. Pring usaba sobre todo el cruce con la línea de señal: el KST cruzando por encima es una señal de compra y por debajo, de venta. Las señales más fiables llegan cuando el cruce coincide con la tendencia del precio o con un giro desde valores extremos. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodos usa el KST?", "Para gráficos diarios, Pring propuso ROC de 10, 15, 20 y 30 sesiones suavizadas con medias de 10, 10, 10 y 15, y una señal de 9. Para gráficos mensuales usaba otros periodos más largos."),
            ("¿Por qué hacen falta tantos cierres?", "Porque la ROC de 30 sesiones se suaviza con una media de 15: el primer KST sale con 45 cierres y la señal necesita 8 más."),
            ("¿Qué diferencia hay entre el KST y la ROC?", "La ROC mide el cambio en un solo plazo. El KST suma cuatro plazos suavizados, así que da menos señales falsas que una ROC sola."),
        ],
        "relacionadas": ["momentum-tasa-cambio-roc", "macd-indicador-calcular", "curva-coppock-indicador", "trix-indicador-triple-ema"],
    },
    {
        "slug": "ppo-oscilador-porcentual-precios",
        "titulo": "Calculadora del oscilador porcentual de precios (PPO)",
        "titulo_seo": "Calculadora del PPO (Percentage Price Oscillator): el MACD en porcentaje, con señal e histograma",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el oscilador porcentual de precios (PPO): diferencia entre la EMA de 12 y la de 26 en porcentaje, su señal de 9 y el histograma.",
        "palabras": ["ppo", "percentage price oscillator", "oscilador porcentual de precios", "calcular ppo", "ppo indicador", "macd porcentaje", "ppo 12 26 9"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente, separados por espacios. Con 12, 26 y 9 sesiones hacen falta al menos 26 cierres, y 34 para la señal.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "100.17 101.08 101.57 102.61 103.72 103.47 103.11 104.72 104.94 105.1 107.09 107.82 109.43 110.17 111.3 111.26 112.39 114.07 114.93 116.31 117.52 117.27 118.69 119.71 120.03 119.71 121.38 122.12 123.44 125.15 126.47 128.28 128.83 130.35 131.01 132.86 134.57 134.4 132.63 131.05 131.27 130.21 129.62 128.24 127.36 126.18 124.93 124.23 123.53 123.6", "ejemplo": "Por ejemplo: 100.17 101.08 101.57 ..."},
            {"id": "a", "etiqueta": "EMA rápida", "valor": 12, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "b", "etiqueta": "EMA lenta", "valor": 26, "unidad": "sesiones", "min": 2, "paso": 1},
            {"id": "c", "etiqueta": "Línea de señal", "valor": 9, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!xs.length || xs.some(function (x) { return !isFinite(x) || x <= 0; })) return "Escribe los cierres separados por espacios; tienen que ser mayores que cero.";
var a = Math.round(+v.a), b = Math.round(+v.b), c = Math.round(+v.c), N = xs.length, i;
if (!(a >= 1 && c >= 1 && b > a)) return "La EMA rápida tiene que tener menos sesiones que la lenta.";
if (N < b) return "Con la EMA lenta de " + b + " sesiones hacen falta al menos " + b + " cierres; has puesto " + N + ".";

function emaSerie(xs, n, ini) { var k = 2 / (n + 1), out = [], s = 0, j;
  for (j = ini; j < ini + n; j++) s += xs[j];
  out[ini + n - 1] = s / n;
  for (j = ini + n; j < xs.length; j++) out[j] = xs[j] * k + out[j - 1] * (1 - k);
  return out; }

var Ea = emaSerie(xs, a, 0), Eb = emaSerie(xs, b, 0), P = [];
for (i = b - 1; i < N; i++) P[i] = (Ea[i] - Eb[i]) / Eb[i] * 100;
var u = N - 1, x = P[u];
var r = [["PPO", x, "pct"], ["EMA de " + a, Ea[u], "num"], ["EMA de " + b, Eb[u], "num"]];
if (N >= b + c - 1) { var S = emaSerie(P, c, b - 1), h = x - S[u];
  r.push(["Línea de señal (EMA de " + c + " del PPO)", S[u], "pct"], ["Histograma", h, "pct"]);
  if (N >= b + c) { var h0 = P[u - 1] - S[u - 1];
    if (h0 <= 0 && h > 0) r.push(["Cruce", "Cruce alcista: el PPO pasa por encima de la señal", "texto"]);
    else if (h0 >= 0 && h < 0) r.push(["Cruce", "Cruce bajista: el PPO pasa por debajo de la señal", "texto"]);
    r.push(["Histograma de la sesión anterior", h0, "pct"]); } }
r.push(["Lectura", x > 0 ? "EMA rápida por encima de la lenta: tendencia alcista" : x < 0 ? "EMA rápida por debajo de la lenta: tendencia bajista" : "Las dos medias coinciden", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El PPO es el MACD expresado en porcentaje del precio. Así se pueden comparar acciones de precios muy distintos o la misma acción en épocas en que valía mucho más o mucho menos:</p>
<code class="formula">PPO = (EMA de 12 − EMA de 26) ÷ EMA de 26 × 100<br>señal = EMA de 9 del PPO<br>histograma = PPO − señal</code>
<p>Cada EMA arranca con la media simple de sus primeros cierres y luego usa k = 2 ÷ (n + 1).</p>
<h2>Ejemplo</h2>
<p>Con los 50 cierres del ejemplo, la EMA de 12 es 126,43 y la de 26, 124,84. El PPO es (126,43 − 124,84) ÷ 124,84 × 100 = <strong>1,28 %</strong>: la tendencia aún es alcista. Pero la señal está en 2,73 % y el histograma, en −1,45 %: el momento se está frenando desde hace unas sesiones.</p>
<h2>Cómo interpretarlo</h2>
<p>Se lee igual que el MACD: un PPO positivo indica que la media rápida va por encima de la lenta (tendencia alcista) y uno negativo, lo contrario. Los cruces con la línea de señal y el cambio de signo del histograma marcan cambios de momento. La ventaja es que un PPO del 2 % significa lo mismo en una acción de 5 € que en una de 500 €. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre el PPO y el MACD?", "El MACD resta las dos medias y da un valor en euros (o en la moneda del precio). El PPO divide esa diferencia entre la media lenta y la da en porcentaje. Los cruces salen en los mismos días."),
            ("¿Cuándo es mejor usar el PPO?", "Cuando quieres comparar varias acciones entre sí o ver un gráfico de muchos años en el que el precio ha cambiado mucho."),
            ("¿Qué parámetros se usan?", "Los mismos que en el MACD: EMA de 12 y de 26 sesiones y señal de 9."),
        ],
        "relacionadas": ["macd-indicador-calcular", "media-movil-exponencial-ema-trading", "kst-know-sure-thing", "trix-indicador-triple-ema"],
    },
    {
        "slug": "tsi-true-strength-index",
        "titulo": "Calculadora del True Strength Index (TSI)",
        "titulo_seo": "Calculadora del True Strength Index (TSI): momento con doble suavizado de 25 y 13 y su señal",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el True Strength Index (TSI) de William Blau con doble suavizado exponencial (25 y 13 sesiones) del momento y su línea de señal.",
        "palabras": ["tsi", "true strength index", "indice de fuerza verdadera", "calcular tsi", "tsi indicador", "tsi william blau", "tsi 25 13"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente, separados por espacios. Con 25 y 13 sesiones hacen falta al menos 38 cierres, y unos cuantos más para la señal.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "100.17 101.08 101.57 102.61 103.72 103.47 103.11 104.72 104.94 105.1 107.09 107.82 109.43 110.17 111.3 111.26 112.39 114.07 114.93 116.31 117.52 117.27 118.69 119.71 120.03 119.71 121.38 122.12 123.44 125.15 126.47 128.28 128.83 130.35 131.01 132.86 134.57 134.4 132.63 131.05 131.27 130.21 129.62 128.24 127.36 126.18 124.93 124.23 123.53 123.6 123.14 123.27 123.22 123.5 123.01 121.31 121.27 121.49 121.56 120.82", "ejemplo": "Por ejemplo: 100.17 101.08 101.57 ..."},
            {"id": "a", "etiqueta": "Primer suavizado", "valor": 25, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "b", "etiqueta": "Segundo suavizado", "valor": 13, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "c", "etiqueta": "Línea de señal", "valor": 7, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
var a = Math.round(+v.a), b = Math.round(+v.b), c = Math.round(+v.c), N = xs.length, i;
if (!(a >= 1 && b >= 1 && c >= 1)) return "Los periodos tienen que ser de al menos 1 sesión.";
var need = a + b;
if (N < need) return "Con estos periodos hacen falta al menos " + need + " cierres; has puesto " + N + ".";

function emaSerie(xs, n, ini) { var k = 2 / (n + 1), out = [], s = 0, j;
  for (j = ini; j < ini + n; j++) s += xs[j];
  out[ini + n - 1] = s / n;
  for (j = ini + n; j < xs.length; j++) out[j] = xs[j] * k + out[j - 1] * (1 - k);
  return out; }

var m = [], am = [];
for (i = 1; i < N; i++) { m[i] = xs[i] - xs[i - 1]; am[i] = Math.abs(m[i]); }
var m1 = emaSerie(m, a, 1), a1 = emaSerie(am, a, 1), m2 = emaSerie(m1, b, a), a2 = emaSerie(a1, b, a), T = [], ini = a + b - 1;
for (i = ini; i < N; i++) T[i] = a2[i] > 0 ? 100 * m2[i] / a2[i] : 0;
var u = N - 1, x = T[u];
var r = [["TSI", x, "num"]];
if (N >= ini + c) { var S = emaSerie(T, c, ini), d = x - S[u];
  r.push(["Línea de señal (EMA de " + c + ")", S[u], "num"]);
  if (N >= ini + c + 1) { var d0 = T[u - 1] - S[u - 1];
    if (d0 <= 0 && d > 0) r.push(["Cruce", "Cruce alcista: el TSI pasa por encima de la señal", "texto"]);
    else if (d0 >= 0 && d < 0) r.push(["Cruce", "Cruce bajista: el TSI pasa por debajo de la señal", "texto"]); }
  r.push(["TSI frente a la señal", d > 0 ? "Por encima" : d < 0 ? "Por debajo" : "Igual", "texto"]); }
if (N >= need + 1) r.push(["TSI de la sesión anterior", T[u - 1], "num"]);
r.push(["Lectura", x >= 25 ? "Momento alcista fuerte" : x <= -25 ? "Momento bajista fuerte" : x > 0 ? "Momento alcista" : x < 0 ? "Momento bajista" : "Neutro", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>William Blau presentó el TSI en 1991. Suaviza dos veces el cambio diario del precio y lo divide entre el cambio en valor absoluto suavizado igual, así que el resultado va de −100 a +100:</p>
<code class="formula">momento = cierre de hoy − cierre de ayer<br>doble suavizado = EMA de 13 de la EMA de 25<br>TSI = 100 × doble suavizado del momento ÷ doble suavizado del momento en valor absoluto<br>señal = EMA de 7 del TSI</code>
<p>Cada EMA arranca con la media simple de sus primeros valores. Hay quien usa una señal de 13 sesiones en lugar de 7.</p>
<h2>Ejemplo</h2>
<p>Con los 60 cierres del ejemplo, el precio sube durante 37 sesiones y luego cae. El TSI sale <strong>−11,3</strong>, por debajo de su señal (−1,7) y de la sesión anterior (−8,5): el momento se ha vuelto bajista y se acentúa.</p>
<h2>Cómo interpretarlo</h2>
<p>Un TSI positivo indica que dominan las subidas y uno negativo, las bajadas. Las señales más usadas son el cruce con la línea de señal, el cruce de la línea cero y las divergencias con el precio. Muchos toman valores por encima de +25 como momento alcista fuerte y por debajo de −25 como bajista fuerte, aunque los extremos dependen de cada activo. Gracias al doble suavizado tiene poco ruido, pero reacciona con algo de retraso. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodos usa el TSI?", "Los habituales son 25 sesiones para el primer suavizado y 13 para el segundo, con una señal de 7 a 13 sesiones."),
            ("¿Qué diferencia hay entre el TSI y el RSI?", "Los dos miden el equilibrio entre subidas y bajadas. El TSI usa un doble suavizado exponencial y va de −100 a +100, así que tiene menos ruido y deja ver mejor la línea cero."),
            ("¿Qué niveles indican sobrecompra en el TSI?", "No hay unos fijos. Se suelen mirar los máximos y mínimos que ha marcado antes el propio activo; hay quien usa +25 y −25."),
        ],
        "relacionadas": ["rsi-indice-fuerza-relativa", "chande-momentum-oscillator-cmo", "macd-indicador-calcular", "momentum-tasa-cambio-roc"],
    },
    {
        "slug": "qstick-indicador-chande",
        "titulo": "Calculadora del indicador QStick de Chande",
        "titulo_seo": "Calculadora del QStick de Tushar Chande: media de cierre menos apertura",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el QStick de Tushar Chande: la media de (cierre − apertura) de las últimas sesiones, para ver si dominan las velas alcistas o las bajistas.",
        "palabras": ["qstick", "q stick", "indicador qstick", "qstick chande", "calcular qstick", "velas alcistas bajistas", "cierre menos apertura"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon la apertura y el cierre separados por un espacio (o apertura, máximo, mínimo y cierre), y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: apertura cierre; … (o apertura máximo mínimo cierre)", "tipo": "texto", "valor": "49.9 50.26 49.71 49.93; 50.8 51.74 50.8 51.12; 51.36 51.59 50.75 51.37; 51.86 53.51 51.86 52.62; 52.71 52.71 51.89 52.22; 52.56 53.63 52.18 53.0; 52.62 53.14 51.91 52.76; 53.19 54.91 53.19 54.03; 54.53 55.7 54.53 54.91; 55.03 55.58 54.88 55.1; 54.58 54.58 53.75 54.16; 54.19 55.72 54.19 54.75; 54.95 56.9 54.95 55.91; 55.71 56.13 55.37 55.75; 55.56 55.56 54.5 55.2; 55.69 57.14 55.69 56.27; 56.5 57.61 56.5 56.77; 56.54 58.22 56.46 57.29; 57.68 58.6 57.68 58.02; 58.35 59.31 58.0 58.84; 59.55 60.59 59.55 60.07; 60.91 62.03 60.91 61.25; 60.86 60.86 59.62 60.54; 60.53 61.71 60.53 61.39; 62.16 63.37 62.16 62.64; 62.69 63.2 62.69 62.9; 63.51 64.85 63.51 64.13; 64.43 65.83 64.38 65.28; 65.78 66.55 65.78 66.18; 65.95 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 50.8 51.12; 51.36 51.37"},
            {"id": "n", "etiqueta": "Periodo", "valor": 8, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var D = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if ((t.length !== 2 && t.length !== 4) || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener la apertura y el cierre (o apertura, máximo, mínimo y cierre).";
  D.push(t[t.length - 1] - t[0]);
}
var N = D.length, n = Math.round(+v.n);
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (N < n) return "Con periodo " + n + " hacen falta al menos " + n + " sesiones; has puesto " + N + ".";
function q(fin) { var s = 0, al = 0; for (var j = fin - n + 1; j <= fin; j++) { s += D[j]; if (D[j] > 0) al++; } return [s / n, al]; }
var u = N - 1, a = q(u);
var r = [["QStick", a[0], "num"], ["Velas alcistas en el periodo", a[1] + " de " + n, "texto"], ["Cierre − apertura de la última sesión", D[u], "num"]];
if (N >= n + 1) { var x0 = q(u - 1)[0]; r.push(["QStick de la sesión anterior", x0, "num"]);
  if (x0 <= 0 && a[0] > 0) r.push(["Cruce de la línea cero", "Pasa a positivo", "texto"]); else if (x0 >= 0 && a[0] < 0) r.push(["Cruce de la línea cero", "Pasa a negativo", "texto"]); }
r.push(["Lectura", a[0] > 0 ? "Dominan las velas alcistas: cierra por encima de la apertura" : a[0] < 0 ? "Dominan las velas bajistas: cierra por debajo de la apertura" : "Equilibrio", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Tushar Chande propuso el QStick para resumir en un número el color de las velas japonesas recientes:</p>
<code class="formula">QStick = media simple de n sesiones de (cierre − apertura)</code>
<p>Una vela alcista (cierre por encima de la apertura) suma y una bajista resta. Si pones las cuatro cifras de la sesión, solo se usan la primera (apertura) y la última (cierre).</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo y periodo 8, seis de las últimas ocho velas son alcistas. La media de cierre − apertura da un QStick de <strong>0,375</strong>: dominan las velas alcistas, aunque la última sesión (abre en 65,95 y cierra en 65,85) es bajista.</p>
<h2>Cómo interpretarlo</h2>
<p>Un QStick positivo indica que en las últimas sesiones se ha comprado durante el día y uno negativo, que se ha vendido. Los cruces de la línea cero se usan como señal de cambio de presión, y las divergencias con el precio avisan de que la tendencia pierde fuerza. El valor está en la misma unidad que el precio, así que no se compara entre acciones de precios muy distintos. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en el QStick?", "Los más habituales son 8 y 14 sesiones. Con menos sesiones reacciona antes y da más señales falsas."),
            ("¿Por qué el QStick puede ser negativo con el precio subiendo?", "Porque solo mira lo que pasa dentro de cada sesión. Si el precio abre cada día más arriba que el cierre anterior pero luego baja, el QStick es negativo aunque la tendencia sea alcista."),
            ("¿Qué diferencia hay entre el QStick y el Balance of Power?", "El QStick promedia cierre − apertura en unidades de precio. El Balance of Power lo divide entre el rango de la sesión, así que va de −1 a +1."),
        ],
        "relacionadas": ["balance-of-power-bop", "chande-momentum-oscillator-cmo", "media-movil", "rsi-indice-fuerza-relativa"],
    },
    {
        "slug": "balance-of-power-bop",
        "titulo": "Calculadora del Balance of Power (BOP)",
        "titulo_seo": "Calculadora del Balance of Power (BOP): fuerza de compradores frente a vendedores",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Balance of Power (BOP) con apertura, máximo, mínimo y cierre: de −1 a +1, quién ha dominado la sesión y su media de 14.",
        "palabras": ["balance of power", "bop", "indicador bop", "calcular balance of power", "bop igor livshin", "equilibrio de poder trading", "fuerza compradores vendedores"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon la apertura, el máximo, el mínimo y el cierre separados por espacios, y separa las sesiones con punto y coma.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: apertura máximo mínimo cierre; …", "tipo": "texto", "valor": "49.9 50.26 49.71 49.93; 50.8 51.74 50.8 51.12; 51.36 51.59 50.75 51.37; 51.86 53.51 51.86 52.62; 52.71 52.71 51.89 52.22; 52.56 53.63 52.18 53.0; 52.62 53.14 51.91 52.76; 53.19 54.91 53.19 54.03; 54.53 55.7 54.53 54.91; 55.03 55.58 54.88 55.1; 54.58 54.58 53.75 54.16; 54.19 55.72 54.19 54.75; 54.95 56.9 54.95 55.91; 55.71 56.13 55.37 55.75; 55.56 55.56 54.5 55.2; 55.69 57.14 55.69 56.27; 56.5 57.61 56.5 56.77; 56.54 58.22 56.46 57.29; 57.68 58.6 57.68 58.02; 58.35 59.31 58.0 58.84; 59.55 60.59 59.55 60.07; 60.91 62.03 60.91 61.25; 60.86 60.86 59.62 60.54; 60.53 61.71 60.53 61.39; 62.16 63.37 62.16 62.64; 62.69 63.2 62.69 62.9; 63.51 64.85 63.51 64.13; 64.43 65.83 64.38 65.28; 65.78 66.55 65.78 66.18; 65.95 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 50.8 51.74 50.8 51.12; 51.36 51.59 50.75 51.37"},
            {"id": "n", "etiqueta": "Periodo de la media", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var B = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 4 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener la apertura, el máximo, el mínimo y el cierre.";
  if (t[2] > t[1]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (t[0] > t[1] || t[0] < t[2] || t[3] > t[1] || t[3] < t[2]) return "En la sesión " + (i + 1) + " la apertura o el cierre no están entre el mínimo y el máximo.";
  B.push(t[1] > t[2] ? (t[3] - t[0]) / (t[1] - t[2]) : 0);
}
var N = B.length, n = Math.round(+v.n);
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (N < n) return "Con periodo " + n + " hacen falta al menos " + n + " sesiones; has puesto " + N + ".";
function m(fin) { var s = 0; for (var j = fin - n + 1; j <= fin; j++) s += B[j]; return s / n; }
var u = N - 1, x = m(u), f = function (z) { return z.toFixed(3).replace(".", ","); };
var r = [["Balance of Power (media de " + n + ")", f(x), "texto"], ["BOP de la última sesión", f(B[u]), "texto"]];
if (N >= n + 1) r.push(["Media de la sesión anterior", f(m(u - 1)), "texto"]);
r.push(["Lectura", x > 0.25 ? "Dominan claramente los compradores" : x > 0 ? "Dominan algo los compradores" : x < -0.25 ? "Dominan claramente los vendedores" : x < 0 ? "Dominan algo los vendedores" : "Equilibrio", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Balance of Power, presentado por Igor Livshin en 2001, mide qué parte del rango de la sesión han conseguido llevarse los compradores o los vendedores:</p>
<code class="formula">BOP de la sesión = (cierre − apertura) ÷ (máximo − mínimo)<br>BOP suavizado = media simple de n sesiones</code>
<p>Va de −1 (abre en el máximo y cierra en el mínimo) a +1 (abre en el mínimo y cierra en el máximo). Una sesión sin rango cuenta como 0.</p>
<h2>Ejemplo</h2>
<p>En la última sesión del ejemplo el precio abre en 65,95, cierra en 65,85 y se mueve entre 65,18 y 66,24: BOP = (65,85 − 65,95) ÷ (66,24 − 65,18) = −0,094. Pero la media de las últimas 14 sesiones es <strong>0,355</strong>: los compradores siguen dominando con claridad.</p>
<h2>Cómo interpretarlo</h2>
<p>Un BOP positivo indica que los compradores han llevado el precio hacia arriba durante las sesiones y uno negativo, que lo han hecho los vendedores. Se mira sobre todo la media: los cruces de la línea cero y las divergencias con el precio (precio en máximos con un BOP cada vez más bajo) son las señales más usadas. Como el QStick, solo mira lo que pasa dentro de cada sesión, no los huecos entre una y otra. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en el Balance of Power?", "Lo habitual es suavizarlo con una media de 14 sesiones. La línea de cada sesión suelta tiene mucho ruido."),
            ("¿Qué significa un BOP de 0,5?", "Que, de media, el precio ha cerrado medio rango por encima de donde abrió: los compradores han dominado con claridad."),
            ("¿Qué diferencia hay con la línea de acumulación/distribución?", "La línea A/D mira dónde cierra la sesión dentro de su rango y lo multiplica por el volumen. El BOP compara el cierre con la apertura y no usa el volumen."),
        ],
        "relacionadas": ["qstick-indicador-chande", "linea-acumulacion-distribucion-ad", "elder-ray-bull-bear-power", "chaikin-money-flow-cmf"],
    },
    {
        "slug": "ease-of-movement-emv",
        "titulo": "Calculadora del Ease of Movement (EMV)",
        "titulo_seo": "Calculadora del Ease of Movement (EMV) de Richard Arms con su media de 14 sesiones",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Ease of Movement de Richard Arms con máximos, mínimos y volumen: cuánto se mueve el precio por unidad de volumen y su media de 14.",
        "palabras": ["ease of movement", "emv", "facilidad de movimiento", "calcular ease of movement", "emv richard arms", "eom indicador", "ease of movement 14"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo, el mínimo y el volumen separados por espacios, y separa las sesiones con punto y coma. Con periodo 14 hacen falta al menos 15 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo volumen; …", "tipo": "texto", "valor": "50.26 49.71 18000; 51.74 50.8 22000; 51.59 50.75 15000; 53.51 51.86 26000; 52.71 51.89 25000; 53.63 52.18 12000; 53.14 51.91 19000; 54.91 53.19 27000; 55.7 54.53 23000; 55.58 54.88 28000; 54.58 53.75 26000; 55.72 54.19 10000; 56.9 54.95 27000; 56.13 55.37 8000; 55.56 54.5 23000; 57.14 55.69 16000; 57.61 56.5 25000; 58.22 56.46 15000; 58.6 57.68 14000; 59.31 58.0 30000; 60.59 59.55 23000; 62.03 60.91 25000; 60.86 59.62 21000; 61.71 60.53 17000; 63.37 62.16 29000; 63.2 62.69 13000; 64.85 63.51 24000; 65.83 64.38 22000; 66.55 65.78 20000; 66.24 65.18 18000", "ejemplo": "Por ejemplo: 51.74 50.8 22000; 51.59 50.75 15000"},
            {"id": "n", "etiqueta": "Periodo de la media", "valor": 14, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "esc", "etiqueta": "Escala del volumen", "valor": 10000, "min": 1, "paso": "any", "ayuda": "Divide el volumen para que el resultado tenga un tamaño cómodo. Solo cambia la escala, no las señales. Para acciones con millones de títulos se suele usar 100.000.000."},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], V = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 3 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo, el mínimo y el volumen.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (!(t[2] > 0)) return "En la sesión " + (i + 1) + " el volumen tiene que ser mayor que cero.";
  H.push(t[0]); L.push(t[1]); V.push(t[2]);
}
var N = H.length, n = Math.round(+v.n), esc = +v.esc;
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (!(esc > 0)) return "La escala del volumen tiene que ser mayor que cero.";
if (N < n + 1) return "Con periodo " + n + " hacen falta al menos " + (n + 1) + " sesiones; has puesto " + N + ".";
var E = [];
for (i = 1; i < N; i++) { var dm = (H[i] + L[i]) / 2 - (H[i - 1] + L[i - 1]) / 2, rg = H[i] - L[i]; E[i] = rg > 0 ? dm * rg / (V[i] / esc) : 0; }
function m(fin) { var s = 0; for (var j = fin - n + 1; j <= fin; j++) s += E[j]; return s / n; }
var u = N - 1, x = m(u);
var r = [["Ease of Movement (media de " + n + ")", x, "num"], ["EMV de la última sesión", E[u], "num"]];
if (N >= n + 2) { var x0 = m(u - 1); r.push(["Media de la sesión anterior", x0, "num"]);
  if (x0 <= 0 && x > 0) r.push(["Cruce de la línea cero", "Pasa a positivo", "texto"]); else if (x0 >= 0 && x < 0) r.push(["Cruce de la línea cero", "Pasa a negativo", "texto"]); }
r.push(["Lectura", x > 0 ? "El precio sube con facilidad (con poco volumen)" : x < 0 ? "El precio baja con facilidad" : "Sin movimiento", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Richard Arms creó el Ease of Movement para ver cuánto le cuesta al precio moverse: si sube mucho con poco volumen, se mueve «con facilidad».</p>
<code class="formula">distancia = (máximo + mínimo) ÷ 2 de hoy − (máximo + mínimo) ÷ 2 de ayer<br>ratio de caja = (volumen ÷ escala) ÷ (máximo − mínimo)<br>EMV de la sesión = distancia ÷ ratio de caja<br>EMV suavizado = media simple de 14 sesiones</code>
<p>La escala solo sirve para que el número no salga diminuto: con volúmenes de millones se usa 100.000.000.</p>
<h2>Ejemplo</h2>
<p>En la última sesión del ejemplo el punto medio baja de 66,165 a 65,71 (−0,455), con un rango de 1,06 y 18.000 títulos. Con escala 10.000, el ratio de caja es 1,8 ÷ 1,06 = 1,70 y el EMV de la sesión, −0,455 ÷ 1,70 = −0,27. La media de 14 sesiones sigue en <strong>0,34</strong>: el precio ha subido con facilidad.</p>
<h2>Cómo interpretarlo</h2>
<p>Un EMV positivo indica que el precio sube con facilidad y uno negativo, que baja con facilidad. Cuanto más lejos de cero, menos volumen hace falta para moverlo. Cerca de cero, o el precio apenas se mueve o necesita mucho volumen para hacerlo. Se usan los cruces de la línea cero como señales. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué escala de volumen uso?", "Cualquiera sirve, porque solo cambia el tamaño del número. Lo habitual es 100.000.000 para acciones con mucho volumen y 10.000 para valores con poco."),
            ("¿Qué periodo se usa en el EMV?", "Lo más habitual es una media de 14 sesiones."),
            ("¿Por qué usa el punto medio y no el cierre?", "Arms quería medir el movimiento de toda la sesión, así que compara el punto medio entre máximo y mínimo de un día con el del día anterior."),
        ],
        "relacionadas": ["obv-on-balance-volume", "force-index-elder", "mfi-money-flow-index", "chaikin-money-flow-cmf"],
    },
    {
        "slug": "relative-vigor-index-rvi",
        "titulo": "Calculadora del Relative Vigor Index (RVI)",
        "titulo_seo": "Calculadora del Relative Vigor Index (RVI) con su línea de señal",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Relative Vigor Index (RVI) de John Ehlers con apertura, máximo, mínimo y cierre, su línea de señal y si hay cruce.",
        "palabras": ["relative vigor index", "rvi", "indice de vigor relativo", "calcular rvi", "rvi ehlers", "rvi señal", "vigor relativo trading"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon la apertura, el máximo, el mínimo y el cierre separados por espacios, y separa las sesiones con punto y coma. Con periodo 10 hacen falta al menos 13 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: apertura máximo mínimo cierre; …", "tipo": "texto", "valor": "49.9 50.26 49.71 49.93; 50.8 51.74 50.8 51.12; 51.36 51.59 50.75 51.37; 51.86 53.51 51.86 52.62; 52.71 52.71 51.89 52.22; 52.56 53.63 52.18 53.0; 52.62 53.14 51.91 52.76; 53.19 54.91 53.19 54.03; 54.53 55.7 54.53 54.91; 55.03 55.58 54.88 55.1; 54.58 54.58 53.75 54.16; 54.19 55.72 54.19 54.75; 54.95 56.9 54.95 55.91; 55.71 56.13 55.37 55.75; 55.56 55.56 54.5 55.2; 55.69 57.14 55.69 56.27; 56.5 57.61 56.5 56.77; 56.54 58.22 56.46 57.29; 57.68 58.6 57.68 58.02; 58.35 59.31 58.0 58.84; 59.55 60.59 59.55 60.07; 60.91 62.03 60.91 61.25; 60.86 60.86 59.62 60.54; 60.53 61.71 60.53 61.39; 62.16 63.37 62.16 62.64; 62.69 63.2 62.69 62.9; 63.51 64.85 63.51 64.13; 64.43 65.83 64.38 65.28; 65.78 66.55 65.78 66.18; 65.95 66.24 65.18 65.85", "ejemplo": "Por ejemplo: 50.8 51.74 50.8 51.12; 51.36 51.59 50.75 51.37"},
            {"id": "n", "etiqueta": "Periodo", "valor": 10, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var A = [], B = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 4 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener la apertura, el máximo, el mínimo y el cierre.";
  if (t[2] > t[1]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  A.push(t[3] - t[0]); B.push(t[1] - t[2]);
}
var N = A.length, n = Math.round(+v.n);
if (!(n >= 1)) return "El periodo tiene que ser de al menos 1 sesión.";
if (N < n + 3) return "Con periodo " + n + " hacen falta al menos " + (n + 3) + " sesiones; has puesto " + N + ".";
function sw(X, j) { return (X[j] + 2 * X[j - 1] + 2 * X[j - 2] + X[j - 3]) / 6; }
function rvi(fin) { var a = 0, b = 0; for (var j = fin - n + 1; j <= fin; j++) { a += sw(A, j); b += sw(B, j); } return b > 0 ? a / b : 0; }
var R = [];
for (i = n + 2; i < N; i++) R[i] = rvi(i);
var u = N - 1, x = R[u], f = function (z) { return z.toFixed(3).replace(".", ","); };
var r = [["RVI", f(x), "texto"]];
if (N >= n + 6) { var sg = function (j) { return (R[j] + 2 * R[j - 1] + 2 * R[j - 2] + R[j - 3]) / 6; }, g = sg(u);
  r.push(["Línea de señal", f(g), "texto"]);
  if (N >= n + 7) { var d0 = R[u - 1] - sg(u - 1), d = x - g;
    if (d0 <= 0 && d > 0) r.push(["Cruce", "Cruce alcista: el RVI pasa por encima de la señal", "texto"]);
    else if (d0 >= 0 && d < 0) r.push(["Cruce", "Cruce bajista: el RVI pasa por debajo de la señal", "texto"]); }
  r.push(["RVI frente a la señal", x > g ? "Por encima" : x < g ? "Por debajo" : "Igual", "texto"]); }
if (N >= n + 4) r.push(["RVI de la sesión anterior", f(R[u - 1]), "texto"]);
r.push(["Lectura", x > 0 ? "Vigor alcista: cierra por encima de la apertura" : x < 0 ? "Vigor bajista: cierra por debajo de la apertura" : "Neutro", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>John Ehlers presentó el Relative Vigor Index en 2002. Parte de la idea de que en una subida el precio tiende a cerrar por encima de la apertura y en una bajada, por debajo. Compara ese recorrido con el rango de la sesión, suavizando con pesos 1-2-2-1:</p>
<code class="formula">numerador = [(C − A) + 2 × (C − A de ayer) + 2 × (C − A de anteayer) + (C − A de hace 3)] ÷ 6<br>denominador = lo mismo con (máximo − mínimo)<br>RVI = suma de 10 numeradores ÷ suma de 10 denominadores<br>señal = (RVI + 2 × RVI de ayer + 2 × RVI de anteayer + RVI de hace 3) ÷ 6</code>
<p>C es el cierre y A la apertura de cada sesión.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo, las velas suavizadas recorren de la apertura al cierre algo más de un tercio de su rango: el RVI de 10 sesiones es <strong>0,382</strong>, por encima de su señal (0,366). El vigor sigue siendo alcista.</p>
<h2>Cómo interpretarlo</h2>
<p>Un RVI positivo indica que las sesiones cierran por encima de su apertura (vigor alcista) y uno negativo, lo contrario. La señal habitual es el cruce del RVI con su línea de señal, que se confirma mejor si va a favor de la tendencia. Las divergencias con el precio avisan de un posible giro. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodo se usa en el RVI?", "El más habitual es 10 sesiones."),
            ("¿Entre qué valores se mueve el RVI?", "Entre −1 y +1, aunque en la práctica rara vez pasa de ±0,5, porque el cierre casi nunca está justo en el extremo del rango."),
            ("¿Qué diferencia hay entre el RVI y el RSI?", "El RSI compara cierres de días distintos. El RVI compara el cierre con la apertura del mismo día y lo divide entre el rango de la sesión."),
        ],
        "relacionadas": ["rsi-indice-fuerza-relativa", "oscilador-estocastico-calcular", "balance-of-power-bop", "macd-indicador-calcular"],
    },
    {
        "slug": "volatilidad-chaikin",
        "titulo": "Calculadora de la volatilidad de Chaikin",
        "titulo_seo": "Calculadora de la volatilidad de Chaikin: cambio de la EMA de 10 del rango de las sesiones",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula la volatilidad de Chaikin con los máximos y mínimos: cuánto ha cambiado en porcentaje la media exponencial del rango en 10 sesiones.",
        "palabras": ["volatilidad de chaikin", "chaikin volatility", "calcular volatilidad chaikin", "indicador volatilidad chaikin", "volatilidad rango", "chaikin 10 10", "volatilidad trading"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo y el mínimo separados por un espacio, y separa las sesiones con punto y coma. Con 10 y 10 sesiones hacen falta al menos 20.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo; …", "tipo": "texto", "valor": "50.26 49.71; 51.74 50.8; 51.59 50.75; 53.51 51.86; 52.71 51.89; 53.63 52.18; 53.14 51.91; 54.91 53.19; 55.7 54.53; 55.58 54.88; 54.58 53.75; 55.72 54.19; 56.9 54.95; 56.13 55.37; 55.56 54.5; 57.14 55.69; 57.61 56.5; 58.22 56.46; 58.6 57.68; 59.31 58.0; 60.59 59.55; 62.03 60.91; 60.86 59.62; 61.71 60.53; 63.37 62.16; 63.2 62.69; 64.85 63.51; 65.83 64.38; 66.55 65.78; 66.24 65.18", "ejemplo": "Por ejemplo: 51.74 50.8; 51.59 50.75"},
            {"id": "e", "etiqueta": "Periodo de la media exponencial", "valor": 10, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "c", "etiqueta": "Sesiones para medir el cambio", "valor": 10, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var R = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length < 2 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo y el mínimo.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  R.push(t[0] - t[1]);
}
var N = R.length, e = Math.round(+v.e), c = Math.round(+v.c);
if (!(e >= 1 && c >= 1)) return "Los periodos tienen que ser de al menos 1 sesión.";
if (N < e + c) return "Con estos periodos hacen falta al menos " + (e + c) + " sesiones; has puesto " + N + ".";

function emaSerie(xs, n, ini) { var k = 2 / (n + 1), out = [], s = 0, j;
  for (j = ini; j < ini + n; j++) s += xs[j];
  out[ini + n - 1] = s / n;
  for (j = ini + n; j < xs.length; j++) out[j] = xs[j] * k + out[j - 1] * (1 - k);
  return out; }

var E = emaSerie(R, e, 0), u = N - 1;
if (!(E[u - c] > 0)) return "El rango de las sesiones es cero: el precio no se ha movido.";
var x = (E[u] - E[u - c]) / E[u - c] * 100;
var r = [["Volatilidad de Chaikin", x, "pct"], ["EMA del rango hoy", E[u], "num"], ["EMA del rango hace " + c + " sesiones", E[u - c], "num"]];
if (N >= e + c + 1 && E[u - 1 - c] > 0) r.push(["Volatilidad de la sesión anterior", (E[u - 1] - E[u - 1 - c]) / E[u - 1 - c] * 100, "pct"]);
r.push(["Lectura", x >= 25 ? "La volatilidad se está disparando" : x > 0 ? "La volatilidad sube" : x <= -25 ? "La volatilidad cae con fuerza: mercado muy tranquilo" : x < 0 ? "La volatilidad baja" : "Sin cambios", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Marc Chaikin propuso medir la volatilidad como el cambio del rango medio de las sesiones:</p>
<code class="formula">EMA del rango = media exponencial de 10 sesiones de (máximo − mínimo)<br>volatilidad de Chaikin = (EMA de hoy − EMA de hace 10 sesiones) ÷ EMA de hace 10 sesiones × 100</code>
<p>La media exponencial arranca con la media simple de sus 10 primeros rangos.</p>
<h2>Ejemplo</h2>
<p>Con las 30 sesiones del ejemplo, la media exponencial de 10 del rango es 1,099 hoy y era 1,247 hace 10 sesiones. La volatilidad de Chaikin es (1,099 − 1,247) ÷ 1,247 × 100 = <strong>−11,9 %</strong>: las sesiones se están estrechando.</p>
<h2>Cómo interpretarlo</h2>
<p>Un valor positivo indica que las sesiones son cada vez más amplias y uno negativo, más estrechas. Chaikin observaba que los suelos de mercado suelen llegar con subidas bruscas de volatilidad (pánico) y que los techos suelen formarse con una volatilidad que va bajando. No dice hacia dónde irá el precio: se usa junto a un indicador de tendencia. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodos usa la volatilidad de Chaikin?", "Lo habitual es una media exponencial de 10 sesiones y medir su cambio respecto a hace 10 sesiones."),
            ("¿Qué diferencia hay con el ATR?", "El ATR da el rango medio en unidades de precio e incluye los huecos entre sesiones. La volatilidad de Chaikin dice cuánto ha cambiado en porcentaje el rango medio, sin mirar los huecos."),
            ("¿Una volatilidad alta es mala señal?", "No necesariamente. Indica movimiento fuerte, que puede ser de pánico (a menudo cerca de suelos) o de euforia."),
        ],
        "relacionadas": ["atr-volatilidad-stop-loss", "mass-index-dorsey", "bandas-bollinger-calcular", "canales-keltner-calcular"],
    },
    {
        "slug": "klinger-volume-oscillator",
        "titulo": "Calculadora del oscilador de volumen de Klinger (KVO)",
        "titulo_seo": "Calculadora del oscilador de Klinger (KVO): fuerza de volumen con EMA de 34 y 55 y su señal de 13",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el oscilador de volumen de Klinger con máximos, mínimos, cierres y volumen: la EMA de 34 menos la de 55 de la fuerza de volumen y su señal.",
        "palabras": ["oscilador de klinger", "klinger volume oscillator", "kvo", "calcular klinger", "klinger 34 55 13", "fuerza de volumen", "indicador klinger"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo, el mínimo, el cierre y el volumen separados por espacios, y separa las sesiones con punto y coma. Con 34 y 55 sesiones hacen falta al menos 56, y 68 para la señal.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre volumen; …", "tipo": "texto", "valor": "30.76 30.02 30.2 22000; 30.69 29.78 30.4 24000; 30.87 30.1 30.63 22000; 31.0 30.55 30.68 30000; 31.4 30.64 31.06 22000; 31.69 30.92 31.46 8000; 32.14 31.7 32.04 15000; 32.73 31.86 32.39 26000; 33.4 32.69 32.98 23000; 33.0 32.55 32.73 21000; 34.18 33.18 33.48 30000; 33.92 33.07 33.48 8000; 33.68 32.82 33.3 17000; 34.13 33.16 33.44 8000; 33.62 32.66 33.4 20000; 34.29 33.65 34.13 28000; 34.4 33.6 34.08 17000; 34.8 33.82 34.16 11000; 34.21 33.39 34.04 22000; 34.86 34.35 34.59 22000; 35.5 34.51 34.85 21000; 35.46 34.99 35.24 14000; 35.71 34.79 34.99 26000; 35.35 34.42 35.04 20000; 36.2 35.44 35.79 9000; 36.72 36.19 36.53 27000; 36.75 36.17 36.61 10000; 36.73 35.95 36.57 19000; 37.21 36.54 36.69 23000; 37.48 37.0 37.27 28000; 37.83 36.88 37.17 15000; 37.93 37.43 37.65 25000; 38.3 37.33 37.6 27000; 37.54 37.11 37.43 24000; 38.48 37.94 38.14 16000; 38.78 37.84 38.31 24000; 38.44 37.61 38.24 15000; 38.92 38.13 38.47 10000; 38.81 37.86 38.5 8000; 38.55 37.9 38.32 9000; 38.58 37.96 38.25 12000; 38.32 37.84 38.09 18000; 38.95 38.14 38.5 12000; 39.3 38.35 38.84 19000; 39.5 38.52 39.29 28000; 38.59 38.15 38.41 12000; 38.69 38.24 38.46 9000; 38.93 38.09 38.41 18000; 38.41 37.6 37.81 21000; 38.01 37.59 37.8 8000; 37.82 37.19 37.47 27000; 36.71 36.26 36.59 16000; 36.88 36.04 36.52 30000; 36.62 35.96 36.15 10000; 35.99 35.28 35.72 10000; 35.58 35.04 35.25 23000; 35.47 34.67 35.08 8000; 34.77 34.28 34.5 24000; 34.28 33.34 33.72 22000; 33.51 32.97 33.27 16000; 32.97 32.31 32.52 14000; 32.8 32.17 32.45 18000; 31.91 31.43 31.71 9000; 31.83 30.86 31.47 13000; 31.15 30.47 30.63 21000; 30.49 29.78 30.06 30000; 30.42 29.43 29.95 10000; 30.15 29.58 29.83 29000; 29.87 29.13 29.59 26000; 28.89 28.41 28.66 8000", "ejemplo": "Por ejemplo: 30.76 30.02 30.2 22000; 30.69 29.78 30.4 24000"},
            {"id": "a", "etiqueta": "EMA rápida", "valor": 34, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "b", "etiqueta": "EMA lenta", "valor": 55, "unidad": "sesiones", "min": 2, "paso": 1},
            {"id": "c", "etiqueta": "Línea de señal", "valor": 13, "unidad": "sesiones", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], C = [], V = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length !== 4 || t.some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo, el mínimo, el cierre y el volumen.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (t[2] > t[0] || t[2] < t[1]) return "En la sesión " + (i + 1) + " el cierre no está entre el mínimo y el máximo.";
  if (t[3] < 0) return "En la sesión " + (i + 1) + " el volumen es negativo.";
  H.push(t[0]); L.push(t[1]); C.push(t[2]); V.push(t[3]);
}
var N = H.length, a = Math.round(+v.a), b = Math.round(+v.b), c = Math.round(+v.c);
if (!(a >= 1 && c >= 1 && b > a)) return "La EMA rápida tiene que tener menos sesiones que la lenta.";
if (N < b + 1) return "Con la EMA lenta de " + b + " sesiones hacen falta al menos " + (b + 1) + " sesiones; has puesto " + N + ".";
var F = [], tr = [], dm = [], cm = [];
for (i = 0; i < N; i++) dm[i] = H[i] - L[i];
for (i = 1; i < N; i++) {
  tr[i] = H[i] + L[i] + C[i] > H[i - 1] + L[i - 1] + C[i - 1] ? 1 : -1;
  cm[i] = i === 1 ? dm[i] : (tr[i] === tr[i - 1] ? cm[i - 1] + dm[i] : dm[i - 1] + dm[i]);
  F[i] = cm[i] > 0 ? V[i] * Math.abs(2 * (dm[i] / cm[i] - 1)) * tr[i] * 100 : 0;
}

function emaSerie(xs, n, ini) { var k = 2 / (n + 1), out = [], s = 0, j;
  for (j = ini; j < ini + n; j++) s += xs[j];
  out[ini + n - 1] = s / n;
  for (j = ini + n; j < xs.length; j++) out[j] = xs[j] * k + out[j - 1] * (1 - k);
  return out; }

var Ea = emaSerie(F, a, 1), Eb = emaSerie(F, b, 1), K = [];
for (i = b; i < N; i++) K[i] = Ea[i] - Eb[i];
var u = N - 1, x = K[u];
var r = [["Oscilador de Klinger (KVO)", x, "num"]];
if (N >= b + c) { var S = emaSerie(K, c, b), d = x - S[u];
  r.push(["Línea de señal (EMA de " + c + ")", S[u], "num"]);
  if (N >= b + c + 1) { var d0 = K[u - 1] - S[u - 1];
    if (d0 <= 0 && d > 0) r.push(["Cruce", "Cruce alcista: el KVO pasa por encima de la señal", "texto"]);
    else if (d0 >= 0 && d < 0) r.push(["Cruce", "Cruce bajista: el KVO pasa por debajo de la señal", "texto"]); }
  r.push(["KVO frente a la señal", d > 0 ? "Por encima" : d < 0 ? "Por debajo" : "Igual", "texto"]); }
if (N >= b + 2) r.push(["KVO de la sesión anterior", K[u - 1], "num"]);
r.push(["Lectura", x > 0 ? "El volumen acompaña a las subidas: acumulación" : x < 0 ? "El volumen acompaña a las bajadas: distribución" : "Neutro", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Stephen Klinger diseñó este oscilador para medir el flujo de dinero a largo plazo sin perder sensibilidad a corto. Cada sesión recibe una «fuerza de volumen» según la tendencia y el rango:</p>
<code class="formula">tendencia = +1 si (máximo + mínimo + cierre) sube respecto a ayer; −1 si no<br>dm = máximo − mínimo<br>cm = cm de ayer + dm si la tendencia no cambia; dm de ayer + dm si cambia<br>fuerza de volumen = volumen × |2 × (dm ÷ cm − 1)| × tendencia × 100<br>KVO = EMA de 34 − EMA de 55 de la fuerza de volumen<br>señal = EMA de 13 del KVO</code>
<p>Cada media exponencial arranca con la media simple de sus primeros valores.</p>
<h2>Ejemplo</h2>
<p>Con las 70 sesiones del ejemplo, el precio sube durante unas 45 sesiones y luego cae con fuerza. El KVO sale <strong>−1.095.889</strong>, por debajo de su señal (−1.086.386): el volumen se concentra en las sesiones bajistas, aunque el KVO ha dejado de caer respecto a la sesión anterior (−1.149.499).</p>
<h2>Cómo interpretarlo</h2>
<p>Un KVO positivo indica que el volumen se concentra en las sesiones alcistas y uno negativo, en las bajistas. Klinger usaba sobre todo el cruce con la línea de señal a favor de la tendencia principal y las divergencias con el precio. El valor depende del volumen de cada activo, así que no se compara entre activos distintos. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué periodos usa el oscilador de Klinger?", "Los originales son 34 y 55 sesiones para el oscilador y 13 para la línea de señal."),
            ("¿Por qué hacen falta tantas sesiones?", "Porque la media lenta es de 55 sesiones y la señal se calcula después sobre el oscilador: con los valores de Klinger hacen falta 68 sesiones para ver la señal."),
            ("¿Qué diferencia hay entre el Klinger y el OBV?", "El OBV suma o resta todo el volumen según el cierre. El Klinger pondera el volumen según el rango de la sesión y compara dos medias exponenciales, así que oscila alrededor de cero."),
        ],
        "relacionadas": ["obv-on-balance-volume", "chaikin-money-flow-cmf", "force-index-elder", "macd-indicador-calcular"],
    },
    {
        "slug": "schaff-trend-cycle-stc",
        "titulo": "Calculadora del Schaff Trend Cycle (STC)",
        "titulo_seo": "Calculadora del Schaff Trend Cycle (STC): MACD de 23 y 50 pasado por un estocástico doble",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Schaff Trend Cycle (STC) con los cierres: MACD de 23 y 50 sesiones pasado dos veces por un estocástico de 10, de 0 a 100.",
        "palabras": ["schaff trend cycle", "stc", "indicador stc", "calcular schaff", "stc doug schaff", "stc 23 50 10", "ciclo de tendencia schaff"],
        "intro": "Pega los precios de cierre del más antiguo al más reciente, separados por espacios. Con 23, 50 y 10 sesiones hacen falta al menos 68 cierres.",
        "campos": [
            {"id": "xs", "etiqueta": "Precios de cierre (del más antiguo al más reciente)", "tipo": "texto", "valor": "49.95 50.53 51.04 51.36 51.37 52.07 52.79 53.16 53.51 53.55 53.3 53.5 53.95 53.78 54.48 54.51 54.54 54.34 55.29 55.93 56.73 57.22 57.01 57.15 57.5 57.39 58.28 58.47 58.41 59.14 59.04 59.9 60.2 60.61 60.77 61.1 61.08 60.87 61.66 61.69 62.38 62.38 63.29 64.11 64.77 65.43 65.88 66.51 66.4 66.72 66.72 65.96 66.07 66.13 65.62 65.06 64.6 64.07 64.26 63.72 62.76 61.87 61.73 61.92 61.52 61.11 60.77 60.66 59.93 59.66 59.33 59.08 58.29 57.5 56.91 57.03 56.44 56.16 55.53 54.65 53.73 53.71 53.64 53.09 52.91 53.57 54.5 55.5", "ejemplo": "Por ejemplo: 49.95 50.53 51.04 ..."},
            {"id": "a", "etiqueta": "EMA rápida del MACD", "valor": 23, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "b", "etiqueta": "EMA lenta del MACD", "valor": 50, "unidad": "sesiones", "min": 2, "paso": 1},
            {"id": "k", "etiqueta": "Periodo del estocástico", "valor": 10, "unidad": "sesiones", "min": 2, "paso": 1},
        ],
        "calculo": r"""
var xs = String(v.xs || "").trim().split(/[\s;]+/).filter(function (t) { return t !== ""; }).map(function (t) { return parseFloat(t.replace(",", ".")); });
if (!xs.length || xs.some(function (x) { return !isFinite(x); })) return "Escribe los cierres separados por espacios.";
var a = Math.round(+v.a), b = Math.round(+v.b), k = Math.round(+v.k), N = xs.length, i, j;
if (!(a >= 1 && b > a)) return "La EMA rápida tiene que tener menos sesiones que la lenta.";
if (!(k >= 2)) return "El periodo del estocástico tiene que ser de al menos 2 sesiones.";
var need = b + 2 * (k - 1);
if (N < need) return "Con estos periodos hacen falta al menos " + need + " cierres; has puesto " + N + ".";

function emaSerie(xs, n, ini) { var kk = 2 / (n + 1), out = [], s = 0, q;
  for (q = ini; q < ini + n; q++) s += xs[q];
  out[ini + n - 1] = s / n;
  for (q = ini + n; q < xs.length; q++) out[q] = xs[q] * kk + out[q - 1] * (1 - kk);
  return out; }

var Ea = emaSerie(xs, a, 0), Eb = emaSerie(xs, b, 0), M = [], i0 = b - 1;
for (i = i0; i < N; i++) M[i] = Ea[i] - Eb[i];
function esto(X, ini, prevF) { var out = [], pf = [], f = 0;
  for (var t = ini + k - 1; t < N; t++) { var lo = Infinity, hi = -Infinity;
    for (j = t - k + 1; j <= t; j++) { lo = Math.min(lo, X[j]); hi = Math.max(hi, X[j]); }
    if (hi > lo) f = (X[t] - lo) / (hi - lo) * 100; else if (t > ini + k - 1) f = out[t - 1];
    out[t] = f; pf[t] = t === ini + k - 1 ? f : pf[t - 1] + 0.5 * (f - pf[t - 1]); }
  return pf; }
var P1 = esto(M, i0), P2 = esto(P1, i0 + k - 1);
var u = N - 1, x = P2[u];
var r = [["Schaff Trend Cycle (STC)", x, "num"], ["MACD (EMA " + a + " − EMA " + b + ")", M[u], "num"]];
if (N >= need + 1) { var x0 = P2[u - 1]; r.push(["STC de la sesión anterior", x0, "num"]);
  if (x0 <= 25 && x > 25) r.push(["Señal", "Sube por encima de 25: posible compra", "texto"]);
  else if (x0 >= 75 && x < 75) r.push(["Señal", "Baja por debajo de 75: posible venta", "texto"]); }
r.push(["Lectura", x >= 75 ? "Zona alta: tendencia alcista madura" : x <= 25 ? "Zona baja: tendencia bajista madura" : "Zona intermedia", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Doug Schaff creó el STC a finales de los años noventa para que el MACD girase antes. Pasa el MACD dos veces por un estocástico y suaviza cada paso a la mitad:</p>
<code class="formula">MACD = EMA de 23 − EMA de 50 de los cierres<br>%K1 = (MACD − mínimo del MACD en 10) ÷ (máximo − mínimo) × 100<br>PF1 = PF1 de ayer + 0,5 × (%K1 − PF1 de ayer)<br>%K2 = el mismo estocástico de 10 aplicado a PF1<br>STC = STC de ayer + 0,5 × (%K2 − STC de ayer)</code>
<p>Si en un tramo el valor no cambia (máximo igual al mínimo), se mantiene el estocástico anterior. El resultado va de 0 a 100.</p>
<h2>Ejemplo</h2>
<p>Con los 88 cierres del ejemplo, el precio sube, cae durante unas 35 sesiones y empieza a recuperarse en las últimas. El MACD todavía es negativo (−1,38), pero acaba de girarse al alza: el STC pasa de <strong>0 a 50</strong> en la última sesión y cruza por encima de 25, una posible señal de compra que el MACD todavía no da.</p>
<h2>Cómo interpretarlo</h2>
<p>El STC pasa casi todo el tiempo cerca de los extremos. Las señales habituales son que suba por encima de 25 (posible compra) o que baje por debajo de 75 (posible venta). Gira antes que el MACD, pero por eso también da señales falsas cuando no hay tendencia clara. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué parámetros usa el STC?", "Los originales son un MACD con medias de 23 y 50 sesiones y un estocástico de 10 sesiones con un factor de suavizado de 0,5."),
            ("¿Qué diferencia hay entre el STC y el MACD?", "El STC parte del MACD, pero lo convierte en un oscilador de 0 a 100 con dos estocásticos. Así gira antes en los cambios de tendencia."),
            ("¿Por qué el STC se queda plano en 0 o en 100?", "Porque, en una tendencia fuerte, el MACD marca un máximo (o un mínimo) tras otro y el estocástico se queda en el extremo."),
        ],
        "relacionadas": ["macd-indicador-calcular", "oscilador-estocastico-calcular", "ppo-oscilador-porcentual-precios", "trix-indicador-triple-ema"],
    },
    {
        "slug": "supertrend-indicador",
        "titulo": "Calculadora del indicador Supertrend",
        "titulo_seo": "Calculadora del Supertrend: línea de stop con el ATR de 10 y multiplicador 3 y la tendencia",
        "categoria": "ahorro-e-inversion",
        "descripcion": "Calcula el Supertrend con máximos, mínimos y cierres: el ATR, las bandas, la línea de stop actual y si la tendencia es alcista o bajista.",
        "palabras": ["supertrend", "indicador supertrend", "calcular supertrend", "supertrend 10 3", "supertrend atr", "stop supertrend", "super trend"],
        "intro": "Pega las sesiones de la más antigua a la más reciente. En cada una pon el máximo, el mínimo y el cierre separados por espacios, y separa las sesiones con punto y coma. Con ATR de 10 hacen falta al menos 12 sesiones.",
        "campos": [
            {"id": "ses", "etiqueta": "Sesiones: máximo mínimo cierre; …", "tipo": "texto", "valor": "30.76 30.02 30.2; 30.69 29.78 30.4; 30.87 30.1 30.63; 31.0 30.55 30.68; 31.4 30.64 31.06; 31.69 30.92 31.46; 32.14 31.7 32.04; 32.73 31.86 32.39; 33.4 32.69 32.98; 33.0 32.55 32.73; 34.18 33.18 33.48; 33.92 33.07 33.48; 33.68 32.82 33.3; 34.13 33.16 33.44; 33.62 32.66 33.4; 34.29 33.65 34.13; 34.4 33.6 34.08; 34.8 33.82 34.16; 34.21 33.39 34.04; 34.86 34.35 34.59; 35.5 34.51 34.85; 35.46 34.99 35.24; 35.71 34.79 34.99; 35.35 34.42 35.04; 36.2 35.44 35.79; 36.72 36.19 36.53; 36.75 36.17 36.61; 36.73 35.95 36.57; 37.21 36.54 36.69; 37.48 37.0 37.27; 37.83 36.88 37.17; 37.93 37.43 37.65; 38.3 37.33 37.6; 37.54 37.11 37.43; 38.48 37.94 38.14; 38.78 37.84 38.31; 38.44 37.61 38.24; 38.92 38.13 38.47; 38.81 37.86 38.5; 38.55 37.9 38.32; 38.58 37.96 38.25; 38.32 37.84 38.09; 38.95 38.14 38.5; 39.3 38.35 38.84; 39.5 38.52 39.29; 38.59 38.15 38.41; 38.69 38.24 38.46; 38.93 38.09 38.41; 38.41 37.6 37.81; 38.01 37.59 37.8; 37.82 37.19 37.47; 36.71 36.26 36.59; 36.88 36.04 36.52; 36.62 35.96 36.15; 35.99 35.28 35.72; 35.58 35.04 35.25; 35.47 34.67 35.08; 34.77 34.28 34.5; 34.28 33.34 33.72; 33.51 32.97 33.27; 32.97 32.31 32.52; 32.8 32.17 32.45; 31.91 31.43 31.71; 31.83 30.86 31.47; 31.15 30.47 30.63; 30.49 29.78 30.06; 30.42 29.43 29.95; 30.15 29.58 29.83; 29.87 29.13 29.59; 28.89 28.41 28.66", "ejemplo": "Por ejemplo: 30.76 30.02 30.2; 30.69 29.78 30.4"},
            {"id": "n", "etiqueta": "Periodo del ATR", "valor": 10, "unidad": "sesiones", "min": 1, "paso": 1},
            {"id": "m", "etiqueta": "Multiplicador del ATR", "valor": 3, "min": 0.1, "paso": "any"},
        ],
        "calculo": r"""
var filas = String(v.ses || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
var H = [], L = [], C = [], i;
for (i = 0; i < filas.length; i++) {
  var t = filas[i].split(/\s+/).map(function (x) { return parseFloat(x.replace(",", ".")); });
  if (t.length < 3 || t.length > 4 || t.slice(0, 3).some(function (x) { return !isFinite(x); })) return "La sesión " + (i + 1) + " tiene que tener el máximo, el mínimo y el cierre.";
  if (t[1] > t[0]) return "En la sesión " + (i + 1) + " el mínimo es mayor que el máximo.";
  if (t[2] > t[0] || t[2] < t[1]) return "En la sesión " + (i + 1) + " el cierre no está entre el mínimo y el máximo.";
  H.push(t[0]); L.push(t[1]); C.push(t[2]);
}
var N = H.length, n = Math.round(+v.n), m = +v.m;
if (!(n >= 1)) return "El periodo del ATR tiene que ser de al menos 1 sesión.";
if (!(m > 0)) return "El multiplicador tiene que ser mayor que cero.";
if (N < n + 2) return "Con ATR de " + n + " hacen falta al menos " + (n + 2) + " sesiones; has puesto " + N + ".";
var TR = [], A = [];
for (i = 1; i < N; i++) TR[i] = Math.max(H[i] - L[i], Math.abs(H[i] - C[i - 1]), Math.abs(L[i] - C[i - 1]));
var s = 0; for (i = 1; i <= n; i++) s += TR[i]; A[n] = s / n;
for (i = n + 1; i < N; i++) A[i] = (A[i - 1] * (n - 1) + TR[i]) / n;
var FU = [], FL = [], up = [], cambio = -1;
for (i = n; i < N; i++) {
  var mid = (H[i] + L[i]) / 2, bu = mid + m * A[i], bl = mid - m * A[i];
  if (i === n) { FU[i] = bu; FL[i] = bl; up[i] = C[i] >= mid; continue; }
  FU[i] = (bu < FU[i - 1] || C[i - 1] > FU[i - 1]) ? bu : FU[i - 1];
  FL[i] = (bl > FL[i - 1] || C[i - 1] < FL[i - 1]) ? bl : FL[i - 1];
  up[i] = up[i - 1] ? !(C[i] < FL[i]) : C[i] > FU[i];
  if (up[i] !== up[i - 1]) cambio = i;
}
var u = N - 1, st = up[u] ? FL[u] : FU[u];
var r = [["Supertrend (línea de stop)", st, "num"], ["Tendencia", up[u] ? "Alcista: el stop va por debajo del precio" : "Bajista: el stop va por encima del precio", "texto"],
  ["Último cierre", C[u], "num"], ["Distancia del cierre al stop", Math.abs(C[u] - st) / C[u] * 100, "pct"], ["ATR de " + n + " sesiones", A[u], "num"]];
if (cambio === u) r.push(["Señal", up[u] ? "Cambio a tendencia alcista en esta sesión" : "Cambio a tendencia bajista en esta sesión", "texto"]);
else if (cambio > 0) r.push(["Último cambio de tendencia", "Hace " + (u - cambio) + " sesiones", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Supertrend, popularizado por Olivier Seban, es una línea de stop que sigue al precio a una distancia de varios ATR y cambia de lado cuando el cierre la cruza:</p>
<code class="formula">ATR = media de Wilder de 10 sesiones del rango verdadero<br>banda superior = (máximo + mínimo) ÷ 2 + 3 × ATR<br>banda inferior = (máximo + mínimo) ÷ 2 − 3 × ATR</code>
<p>La banda inferior solo puede subir y la superior solo puede bajar, salvo que el cierre anterior las haya cruzado. Con tendencia alcista, el Supertrend es la banda inferior; si un cierre queda por debajo, la tendencia pasa a bajista y el Supertrend pasa a ser la banda superior, y al revés.</p>
<h2>Ejemplo</h2>
<p>Con las 70 sesiones del ejemplo, el ATR de 10 sesiones es 0,87. La tendencia pasó a bajista hace 17 sesiones, cuando el precio cerró por debajo de la banda inferior. Ahora la línea de stop está en <strong>31,26</strong>, un 9,1 % por encima del último cierre (28,66): mientras el precio no cierre por encima, la tendencia sigue siendo bajista.</p>
<h2>Cómo interpretarlo</h2>
<p>Mientras el precio esté por encima de la línea, la tendencia es alcista y la línea sirve como stop dinámico; cuando el precio cierra por debajo, la tendencia cambia. Un multiplicador más alto deja el stop más lejos y da menos señales; uno más bajo lo acerca y da más. Funciona bien con tendencias claras y mal en mercados laterales, donde cambia de lado a menudo. Esto no es una recomendación de inversión.</p>
""",
        "faq": [
            ("¿Qué parámetros usa el Supertrend?", "Los más habituales son un ATR de 10 sesiones y un multiplicador de 3. Para operar a corto plazo hay quien usa 7 y 3 o 10 y 2."),
            ("¿Para qué sirve el Supertrend?", "Para seguir la tendencia y colocar un stop que se mueve solo a favor: sube con el precio en las subidas y no baja hasta que la tendencia cambia."),
            ("¿Qué diferencia hay con el Parabolic SAR?", "Los dos son stops que cambian de lado. El SAR se acelera con el tiempo; el Supertrend mantiene una distancia basada en la volatilidad (el ATR)."),
        ],
        "relacionadas": ["atr-volatilidad-stop-loss", "parabolic-sar-indicador", "trailing-stop-dinamico", "canales-keltner-calcular"],
    },
]

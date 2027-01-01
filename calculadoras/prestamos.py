CALCULADORAS = [
    {
        "slug": "hipoteca",
        "titulo": "Calculadora de hipoteca",
        "titulo_seo": "Calculadora de hipoteca: cuota mensual e intereses",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota mensual de tu hipoteca, los intereses totales y lo que pagarás en total según importe, tipo de interés y plazo.",
        "palabras": ["hipoteca", "cuota", "prestamo hipotecario", "piso", "casa"],
        "intro": "Introduce el precio de la vivienda, lo que aportas de entrada, el tipo de interés y los años. Verás la cuota mensual y cuánto pagarás en intereses.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la vivienda", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "entrada", "etiqueta": "Ahorro que aportas (entrada)", "valor": 40000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "interes", "etiqueta": "Tipo de interés anual (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
        ],
        "calculo": r"""
var P = v.precio - v.entrada;
if (P <= 0) return "La entrada cubre todo el precio: no necesitas hipoteca.";
if (v.anios <= 0) return "El plazo tiene que ser mayor que 0.";
var i = v.interes / 100 / 12, m = Math.round(v.anios * 12);
var cuota = i === 0 ? P / m : P * i / (1 - Math.pow(1 + i, -m));
return [
  ["Cuota mensual", cuota, "eur"],
  ["Importe de la hipoteca", P, "eur0"],
  ["Intereses totales", cuota * m - P, "eur"],
  ["Total a devolver", cuota * m, "eur"],
  ["Porcentaje financiado", P / v.precio * 100, "pct"]
];
""",
        "explicacion": """
<h2>Cómo se calcula la cuota de una hipoteca</h2>
<p>En España casi todas las hipotecas usan el sistema francés: pagas la misma cuota cada mes, pero al principio la mayor parte son intereses y al final casi todo es capital.</p>
<code class="formula">Cuota = P · i / (1 − (1 + i)<sup>−n</sup>)</code>
<p><strong>P</strong> es el importe prestado, <strong>i</strong> el TIN anual entre 12 y <strong>n</strong> el número de cuotas.</p>
<h2>Lo que no incluye</h2>
<p>Los bancos suelen financiar como máximo el 80 % del valor de tasación. Además del 20 % de entrada, cuenta con los impuestos y gastos de compra, que pueden sumar un 10-12 % más del precio según la comunidad. Tampoco incluye seguros vinculados.</p>
<h2>Ejemplos resueltos</h2>
<p>Cuota de una hipoteca de 160.000 € (una vivienda de 200.000 € con 40.000 € de entrada) según el plazo y el tipo de interés:</p>
<table><tr><th>Plazo y TIN</th><th>Cuota mensual</th><th>Intereses totales</th><th>Total a devolver</th></tr>
<tr><td>30 años al 3 %</td><td>674,57 €</td><td>82.843,92 €</td><td>242.843,92 €</td></tr>
<tr><td>25 años al 3 %</td><td>758,74 €</td><td>67.621,43 €</td><td>227.621,43 €</td></tr>
<tr><td>20 años al 3 %</td><td>887,36 €</td><td>52.965,48 €</td><td>212.965,48 €</td></tr>
<tr><td>30 años al 2 %</td><td>591,39 €</td><td>52.900,82 €</td><td>212.900,82 €</td></tr>
<tr><td>30 años al 4 %</td><td>763,86 €</td><td>114.991,21 €</td><td>274.991,21 €</td></tr>
</table>
<p>Pasar de 30 a 20 años sube la cuota en unos 213 € al mes, pero ahorra casi 30.000 € de intereses. Y un punto más de interés a 30 años (del 3 % al 4 %) encarece la hipoteca en más de 32.000 €.</p>
<p>En la primera cuota del ejemplo a 30 años al 3 %, 400 € son intereses (160.000 × 0,03 / 12) y solo 274,57 € amortizan capital. Con los años la proporción se invierte.</p>
""",
        "faq": [
            ("¿Cuánto tengo que tener ahorrado para comprar un piso?", "Normalmente alrededor del 30 % del precio: un 20 % de entrada y un 10 % de impuestos y gastos."),
            ("¿Qué diferencia hay entre TIN y TAE?", "El TIN es el interés puro del préstamo. La TAE incluye además comisiones y la frecuencia de pago, y sirve para comparar ofertas."),
            ("¿Vale para hipotecas variables?", "Sirve para calcular la cuota con el tipo actual (euríbor más diferencial). Si el euríbor cambia, la cuota cambiará en la siguiente revisión."),
            ("¿Qué me conviene más, bajar el plazo o la cuota al amortizar?", "Si puedes seguir pagando la misma cuota, reducir el plazo ahorra más intereses, porque el capital pendiente baja antes. Reducir la cuota da más margen cada mes, pero el ahorro total es menor."),
            ("¿Por qué al principio pago tantos intereses?", "Porque los intereses de cada mes se calculan sobre lo que aún debes, y al principio debes casi todo. A medida que devuelves capital, la parte de intereses de cada cuota va bajando."),
        ],
        "relacionadas": ["cuanta-hipoteca-puedo-pagar", "amortizacion-anticipada", "tae"],
    },
    {
        "slug": "cuanta-hipoteca-puedo-pagar",
        "titulo": "Calculadora de cuánta hipoteca puedo pagar",
        "titulo_seo": "Cuánta hipoteca puedo pagar según mis ingresos",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el precio máximo de vivienda y la hipoteca que te puedes permitir según tus ingresos, deudas y ahorro.",
        "palabras": ["cuanto me prestan", "hipoteca maxima", "endeudamiento"],
        "intro": "Los bancos no suelen aceptar que la cuota supere el 30-35 % de tus ingresos netos. Calcula hasta dónde llegas.",
        "campos": [
            {"id": "ingresos", "etiqueta": "Ingresos netos mensuales (del hogar)", "valor": 3000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "deudas", "etiqueta": "Otras cuotas que ya pagas", "valor": 0, "unidad": "€/mes", "min": 0, "paso": 50},
            {"id": "limite", "etiqueta": "Endeudamiento máximo", "valor": 35, "unidad": "%", "min": 1, "max": 100, "paso": 1},
            {"id": "ahorro", "etiqueta": "Ahorro disponible", "valor": 50000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "interes", "etiqueta": "Tipo de interés anual", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var cuota = v.ingresos * v.limite / 100 - v.deudas;
if (cuota <= 0) return "Con estas deudas no queda margen para una cuota de hipoteca.";
var i = v.interes / 100 / 12, m = Math.round(v.anios * 12);
var prestamo = i === 0 ? cuota * m : cuota * (1 - Math.pow(1 + i, -m)) / i;
// el banco suele financiar el 80 % y hay que pagar ~10 % de gastos con ahorro
var porPrestamo = prestamo / 0.8;
var porAhorro = v.ahorro / 0.3;
var precio = Math.min(porPrestamo, porAhorro);
return [
  ["Precio máximo de vivienda", precio, "eur0"],
  ["Cuota máxima", cuota, "eur"],
  ["Hipoteca máxima por ingresos", prestamo, "eur0"],
  ["Lo que te limita", porAhorro < porPrestamo ? "Tu ahorro" : "Tus ingresos", "texto"]
];
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Primero calculamos la cuota máxima: tus ingresos netos por el porcentaje de endeudamiento, menos lo que ya pagas en otros préstamos. Con esa cuota, el tipo y el plazo obtenemos el préstamo máximo.</p>
<p>Después tenemos en cuenta que el banco suele financiar el 80 % del precio y que necesitas en torno a un 30 % en ahorro (20 % de entrada y 10 % de gastos). El precio máximo es el menor de los dos límites.</p>
<h2>Ejemplos resueltos</h2>
<p>Con un tipo del 3 % y un endeudamiento máximo del 35 %:</p>
<table><tr><th>Situación</th><th>Cuota máxima</th><th>Hipoteca máxima</th><th>Precio máximo</th><th>Lo que limita</th></tr>
<tr><td>3.000 €/mes netos, sin deudas, 50.000 € ahorrados, 30 años</td><td>1.050 €</td><td>249.049 €</td><td>166.667 €</td><td>El ahorro</td></tr>
<tr><td>3.000 €/mes netos, 300 €/mes de otro préstamo, 50.000 € ahorrados, 30 años</td><td>750 €</td><td>177.892 €</td><td>166.667 €</td><td>El ahorro</td></tr>
<tr><td>2.000 €/mes netos, sin deudas, 40.000 € ahorrados, 30 años</td><td>700 €</td><td>166.033 €</td><td>133.333 €</td><td>El ahorro</td></tr>
<tr><td>4.000 €/mes netos, sin deudas, 90.000 € ahorrados, 25 años</td><td>1.400 €</td><td>295.227 €</td><td>300.000 €</td><td>El ahorro</td></tr>
</table>
<p>En la mayoría de casos el límite real es el ahorro: por cada 10.000 € ahorrados puedes optar a unos 33.300 € más de precio, porque hay que cubrir el 20 % de entrada y alrededor de un 10 % de gastos. Con 50.000 € ahorrados, el tope ronda los 166.667 € aunque tus ingresos permitirían una hipoteca mayor.</p>
""",
        "faq": [
            ("¿Por qué el 35 %?", "Es el límite que aplican muchas entidades para considerar que la cuota es asumible. Algunas aceptan hasta el 40 % con ingresos altos."),
            ("¿Cuentan las pagas extra?", "Muchos bancos usan los ingresos netos anuales divididos entre 12, así que las pagas extra sí suelen contar."),
            ("¿Qué pasa si tengo menos del 30 % ahorrado?", "Algunas entidades financian más del 80 % con avales o en casos concretos, pero lo habitual es pedir ese 20 % de entrada más los gastos. Con menos ahorro el precio que puedes pagar baja, como muestra el resultado «Tu ahorro»."),
            ("¿Cuentan las deudas que ya tengo?", "Sí. Las cuotas de otros préstamos o tarjetas se restan de la cuota máxima, así que reducen la hipoteca que te pueden dar. Liquidar un préstamo pequeño antes de pedir la hipoteca puede subir bastante la cantidad."),
        ],
        "relacionadas": ["hipoteca", "ahorro-objetivo"],
    },
    {
        "slug": "prestamo-personal",
        "titulo": "Calculadora de préstamo personal",
        "titulo_seo": "Calculadora de préstamo personal: cuota e intereses",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota mensual de un préstamo personal o para el coche, los intereses y el coste total con comisión de apertura.",
        "palabras": ["credito", "prestamo coche", "financiacion"],
        "intro": "Comprueba cuánto pagarás al mes y cuánto te cuesta realmente un préstamo antes de firmarlo.",
        "campos": [
            {"id": "importe", "etiqueta": "Importe solicitado", "valor": 12000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "interes", "etiqueta": "Tipo de interés anual (TIN)", "valor": 7, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "meses", "etiqueta": "Plazo", "valor": 60, "unidad": "meses", "min": 1, "paso": 6},
            {"id": "comision", "etiqueta": "Comisión de apertura", "valor": 1, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
if (v.meses <= 0) return "El plazo tiene que ser mayor que 0.";
var P = v.importe, i = v.interes / 100 / 12, m = Math.round(v.meses);
var cuota = i === 0 ? P / m : P * i / (1 - Math.pow(1 + i, -m));
var com = P * v.comision / 100;
return [
  ["Cuota mensual", cuota, "eur"],
  ["Intereses totales", cuota * m - P, "eur"],
  ["Comisión de apertura", com, "eur"],
  ["Coste total del préstamo", cuota * m - P + com, "eur"],
  ["Total a pagar", cuota * m + com, "eur"]
];
""",
        "explicacion": """
<h2>El coste real de un préstamo</h2>
<p>Además de los intereses, muchos préstamos cobran una comisión de apertura al principio. Sumando las dos cosas ves cuánto te cuesta de verdad pedir el dinero.</p>
<code class="formula">Cuota = P · i / (1 − (1 + i)<sup>−n</sup>)</code>
<p>Cuanto más largo es el plazo, menor es la cuota pero más intereses pagas en total.</p>
<h2>Ejemplos resueltos</h2>
<table><tr><th>Préstamo</th><th>Cuota mensual</th><th>Intereses</th><th>Comisión</th><th>Coste total</th></tr>
<tr><td>12.000 € a 36 meses, 7 %, 1 % de comisión</td><td>370,53 €</td><td>1.338,91 €</td><td>120 €</td><td>1.458,91 €</td></tr>
<tr><td>12.000 € a 60 meses, 7 %, 1 % de comisión</td><td>237,61 €</td><td>2.256,86 €</td><td>120 €</td><td>2.376,86 €</td></tr>
<tr><td>12.000 € a 84 meses, 7 %, 1 % de comisión</td><td>181,11 €</td><td>3.213,42 €</td><td>120 €</td><td>3.333,42 €</td></tr>
<tr><td>6.000 € a 24 meses, 9 %, sin comisión</td><td>274,11 €</td><td>578,60 €</td><td>0 €</td><td>578,60 €</td></tr>
<tr><td>20.000 € a 96 meses, 6 %, 2 % de comisión</td><td>262,83 €</td><td>5.231,55 €</td><td>400 €</td><td>5.631,55 €</td></tr>
</table>
<p>Con los mismos 12.000 € al 7 %, alargar el plazo de 3 a 7 años baja la cuota casi a la mitad, pero los intereses se multiplican por 2,4.</p>
""",
        "faq": [
            ("¿Es mejor un plazo corto o largo?", "Un plazo corto ahorra intereses; uno largo deja más margen cada mes. Elige la cuota más alta que puedas pagar con comodidad."),
            ("¿Qué es la comisión de apertura?", "Un pago único que cobra la entidad al conceder el préstamo, normalmente entre el 0 % y el 3 % del importe."),
            ("¿Cómo comparo dos préstamos con distinto tipo y comisión?", "Mira el coste total (intereses más comisiones) con el mismo importe y plazo, o la TAE de cada oferta, que ya incluye las comisiones. El que tenga el coste total más bajo es el más barato."),
            ("¿La cuota cambia si es a tipo fijo?", "No. Con un tipo fijo y el sistema francés, la cuota es la misma todos los meses hasta el final; solo cambia el reparto entre intereses y capital."),
        ],
        "relacionadas": ["tae", "deuda-tarjeta", "hipoteca"],
    },
    {
        "slug": "amortizacion-anticipada",
        "titulo": "Calculadora de amortización anticipada",
        "titulo_seo": "Amortizar hipoteca: ¿reducir cuota o plazo? Calculadora",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara si te conviene más reducir cuota o reducir plazo al adelantar dinero de tu hipoteca o préstamo, y cuánto ahorras.",
        "palabras": ["amortizar", "adelantar hipoteca", "reducir plazo", "reducir cuota"],
        "intro": "Si vas a adelantar dinero de tu préstamo, mira cuánto ahorras en intereses con cada opción.",
        "campos": [
            {"id": "pendiente", "etiqueta": "Capital pendiente", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "interes", "etiqueta": "Tipo de interés anual", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Años que quedan", "valor": 25, "unidad": "años", "min": 1, "paso": 1},
            {"id": "extra", "etiqueta": "Dinero que vas a adelantar", "valor": 10000, "unidad": "€", "min": 0, "paso": 500},
        ],
        "calculo": r"""
var P = v.pendiente, i = v.interes / 100 / 12, m = Math.round(v.anios * 12);
if (v.extra >= P) return "Con esa cantidad cancelas el préstamo entero.";
var cuotaDe = function (cap, meses) { return i === 0 ? cap / meses : cap * i / (1 - Math.pow(1 + i, -meses)); };
var c = cuotaDe(P, m), P2 = P - v.extra;
var interesesAntes = c * m - P;
var c2 = cuotaDe(P2, m);
var ahorroCuota = interesesAntes - (c2 * m - P2);
var m2 = i === 0 ? P2 / c : -Math.log(1 - P2 * i / c) / Math.log(1 + i);
var ahorroPlazo = interesesAntes - (c * m2 - P2);
return [
  ["Ahorro reduciendo plazo", ahorroPlazo, "eur"],
  ["Ahorro reduciendo cuota", ahorroCuota, "eur"],
  ["Cuota actual", c, "eur"],
  ["Nueva cuota (si reduces cuota)", c2, "eur"],
  ["Meses que te quitas (si reduces plazo)", m - m2, "meses"]
];
""",
        "explicacion": """
<h2>¿Reducir cuota o reducir plazo?</h2>
<p><strong>Reducir plazo</strong> mantiene la cuota y acorta los años: es la opción que más intereses ahorra. <strong>Reducir cuota</strong> mantiene los años y baja lo que pagas cada mes: ahorras menos, pero ganas margen mensual.</p>
<p>Ten en cuenta que algunos préstamos cobran una comisión por amortización anticipada; réstala del ahorro.</p>
<h2>Ejemplos resueltos</h2>
<table><tr><th>Capital pendiente</th><th>Interés</th><th>Años que quedan</th><th>Adelantas</th><th>Ahorro reduciendo plazo</th><th>Ahorro reduciendo cuota</th><th>Nueva cuota</th></tr>
<tr><td>150.000 €</td><td>3 %</td><td>25</td><td>10.000 €</td><td>10.426,50 € (28,7 meses menos)</td><td>4.226,34 €</td><td>663,90 € (antes 711,32 €)</td></tr>
<tr><td>100.000 €</td><td>2,5 %</td><td>20</td><td>5.000 €</td><td>3.117,13 € (15,3 meses menos)</td><td>1.358,83 €</td><td>503,41 € (antes 529,90 €)</td></tr>
<tr><td>200.000 €</td><td>3,5 %</td><td>28</td><td>20.000 €</td><td>29.301,84 € (52,8 meses menos)</td><td>11.402,55 €</td><td>841,14 € (antes 934,60 €)</td></tr>
<tr><td>60.000 €</td><td>4 %</td><td>10</td><td>6.000 €</td><td>2.746,95 € (14,4 meses menos)</td><td>1.289,65 €</td><td>546,72 € (antes 607,47 €)</td></tr>
</table>
<p>En todos los casos reducir plazo ahorra más del doble de intereses que reducir cuota. La diferencia es mayor cuanto más alto es el interés y más años quedan, porque el dinero adelantado deja de generar intereses durante más tiempo.</p>
<p>Reducir cuota puede compensar si necesitas liquidez cada mes o si crees que vas a invertir esa diferencia con una rentabilidad mayor que el interés del préstamo.</p>
""",
        "faq": [
            ("¿Siempre conviene amortizar?", "No siempre. Si tienes otras deudas más caras o no tienes un fondo de emergencia, suele ser mejor resolver eso primero."),
            ("¿Por qué reducir plazo ahorra más?", "Porque mantienes la cuota alta y el capital baja más deprisa: dejas de pagar intereses de los últimos años del préstamo. Al reducir cuota, pagas menos cada mes pero durante los mismos años."),
            ("¿Cuándo es mejor amortizar, al principio o al final?", "Cuanto antes, más ahorras. Al principio del préstamo la mayor parte de cada cuota son intereses, así que cada euro adelantado evita más intereses futuros."),
        ],
        "relacionadas": ["hipoteca", "prestamo-personal"],
    },
    {
        "slug": "tae",
        "titulo": "Calculadora de TAE a partir del TIN",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Convierte el TIN a TAE según la frecuencia de pago o liquidación de intereses. Compara préstamos y cuentas fácilmente.",
        "palabras": ["tin", "tae", "tasa anual equivalente"],
        "intro": "Pon el TIN y cada cuánto se pagan o cobran los intereses. Te damos la TAE equivalente (sin comisiones).",
        "campos": [
            {"id": "tin", "etiqueta": "TIN anual", "valor": 3, "unidad": "%", "paso": 0.05},
            {"id": "periodos", "etiqueta": "Frecuencia de liquidación", "tipo": "opciones", "valor": 12,
             "opciones": [(12, "Mensual"), (4, "Trimestral"), (2, "Semestral"), (1, "Anual")]},
        ],
        "calculo": r"""
var tae = (Math.pow(1 + v.tin / 100 / v.periodos, v.periodos) - 1) * 100;
return [["TAE", tae, "pct"], ["Diferencia con el TIN", tae - v.tin, "pct"]];
""",
        "explicacion": """
<h2>TIN y TAE</h2>
<p>El TIN es el tipo de interés nominal. La TAE expresa lo que realmente se paga o se cobra en un año teniendo en cuenta que los intereses se liquidan varias veces. Esta calculadora no incluye comisiones, que en una TAE oficial también se suman.</p>
<code class="formula">TAE = (1 + TIN / f)<sup>f</sup> − 1</code>
<h2>Ejemplos</h2>
<table><tr><th>TIN</th><th>Liquidación</th><th>TAE</th></tr>
<tr><td>3 %</td><td>Mensual (12 veces)</td><td>3,04 %</td></tr>
<tr><td>4 %</td><td>Trimestral (4 veces)</td><td>4,06 %</td></tr>
<tr><td>5 %</td><td>Mensual (12 veces)</td><td>5,12 %</td></tr>
</table>
<p>Cuantas más veces al año se liquidan los intereses, más se separa la TAE del TIN, porque los intereses empiezan antes a generar intereses.</p>
""",
        "faq": [
            ("¿Por qué la TAE es mayor que el TIN?", "Porque al liquidar intereses varias veces al año, cada liquidación se acumula sobre la anterior."),
            ('¿Qué TAE me conviene?', 'En un préstamo o una hipoteca, cuanto más baja mejor, porque es lo que pagas. En una cuenta o un depósito, cuanto más alta mejor, porque es lo que cobras.'),
            ('¿Por qué la TAE de un préstamo puede ser mucho mayor que su TIN?', 'Porque la TAE de un préstamo también suma las comisiones y algunos gastos obligatorios. Esta calculadora solo convierte el TIN, sin comisiones, así que sirve para comparar tipos de interés.'),
        ],
        "relacionadas": ["prestamo-personal", "interes-compuesto"],
    },
    {
        "slug": "deuda-tarjeta",
        "titulo": "Calculadora de deuda de tarjeta de crédito",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuántos meses tardarás en pagar la deuda de tu tarjeta revolving y cuántos intereses pagarás según tu pago mensual.",
        "palabras": ["revolving", "tarjeta credito", "deuda"],
        "intro": "Las tarjetas revolving tienen intereses muy altos. Mira cuánto tardarás en salir de la deuda con lo que pagas cada mes.",
        "campos": [
            {"id": "deuda", "etiqueta": "Deuda actual", "valor": 3000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "interes", "etiqueta": "Interés anual", "valor": 20, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "pago", "etiqueta": "Pago mensual", "valor": 100, "unidad": "€", "min": 1, "paso": 10},
        ],
        "calculo": r"""
var i = v.interes / 100 / 12;
if (v.pago <= v.deuda * i) return "Con ese pago no cubres ni los intereses: la deuda nunca se termina de pagar. Sube el pago mensual por encima de " + (v.deuda * i).toFixed(2).replace(".", ",") + " €.";
var meses = i === 0 ? v.deuda / v.pago : -Math.log(1 - v.deuda * i / v.pago) / Math.log(1 + i);
var n = Math.ceil(meses);
return [["Tiempo para pagarla", n, "meses"], ["Intereses totales", v.pago * meses - v.deuda, "eur"], ["Total pagado", v.pago * meses, "eur"]];
""",
        "explicacion": """
<h2>Cómo funciona una deuda revolving</h2>
<p>Cada mes se suman intereses al saldo pendiente y tu pago se resta. Si el pago es pequeño, la mayor parte se va en intereses y la deuda baja muy despacio.</p>
<p>Si la cuota no supera los intereses del mes, la deuda no baja nunca. Subir un poco el pago mensual suele recortar muchos meses y mucho dinero.</p>
""",
        "faq": [
            ("¿Cómo salgo antes de una revolving?", "Aumenta la cuota mensual todo lo que puedas o cambia el pago a una modalidad de plazo fijo. Si los intereses son abusivos, consulta a una asociación de consumidores."),
        ],
        "relacionadas": ["prestamo-personal", "tae"],
    },
    {
        "slug": "hipoteca-fija-vs-variable",
        "titulo": "Hipoteca fija o variable: calculadora para comparar",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara una hipoteca a tipo fijo con una variable según el euríbor que esperas: cuotas, intereses totales y el euríbor a partir del cual conviene la fija.",
        "palabras": ["hipoteca fija", "hipoteca variable", "euribor", "comparar hipotecas", "diferencial"],
        "intro": "Pon el importe, el plazo y las dos ofertas del banco. Elige el euríbor medio que esperas para los próximos años y verás cuál sale más barata.",
        "campos": [
            {"id": "capital", "etiqueta": "Importe de la hipoteca", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 2, "max": 40, "paso": 1},
            {"id": "fijo", "etiqueta": "Interés de la hipoteca fija", "valor": 2.6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "inicial", "etiqueta": "Interés de la variable el primer año", "valor": 2.2, "unidad": "%", "min": 0, "paso": 0.05, "ayuda": "Casi todas las variables tienen un tipo fijo los primeros 6 o 12 meses."},
            {"id": "dif", "etiqueta": "Diferencial de la variable (euríbor +)", "valor": 0.6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "euribor", "etiqueta": "Euríbor medio que esperas", "valor": 2.3, "unidad": "%", "paso": 0.05, "ayuda": "Nadie sabe cómo evolucionará. Prueba varios valores para ver el riesgo."},
        ],
        "calculo": r"""
var n = Math.round(v.anios * 12), P = v.capital;
if (!(P > 0) || n < 13) return "Pon un importe y un plazo de al menos 2 años.";
var cuota = function (C, tasa, m) { var r = tasa / 1200; return r === 0 ? C / m : C * r / (1 - Math.pow(1 + r, -m)); };
var cf = cuota(P, v.fijo, n), totalFija = cf * n;
var variable = function (eur) {
  var c1 = cuota(P, v.inicial, n), s = P, r = v.inicial / 1200;
  for (var i = 0; i < 12; i++) s = s * (1 + r) - c1;
  var c2 = cuota(s, eur + v.dif, n - 12);
  return {c2: c2, total: 12 * c1 + (n - 12) * c2};
};
var va = variable(v.euribor);
var lo = -3, hi = 20;
for (var k = 0; k < 60; k++) { var mid = (lo + hi) / 2; if (variable(mid).total < totalFija) lo = mid; else hi = mid; }
var dif = va.total - totalFija;
return [["Sale más barata", dif > 0 ? "La fija, por " + Math.round(dif).toLocaleString("es-ES") + " €" : "La variable, por " + Math.round(-dif).toLocaleString("es-ES") + " €", "texto"],
  ["Cuota de la fija", cf, "eur"], ["Cuota de la variable (desde el 2.º año)", va.c2, "eur"],
  ["Intereses totales con la fija", totalFija - P, "eur0"], ["Intereses totales con la variable", va.total - P, "eur0"],
  ["Euríbor medio a partir del cual conviene la fija", lo, "pct"]];
""",
        "explicacion": """
<h2>Cómo comparamos las dos hipotecas</h2>
<p>En la <strong>hipoteca fija</strong> la cuota no cambia nunca. En la <strong>variable</strong>, tras un primer año a tipo fijo, el interés pasa a ser el euríbor más un diferencial, y la cuota se recalcula cada vez que se revisa.</p>
<p>Como nadie sabe qué hará el euríbor, suponemos que se mantiene en la media que tú elijas durante toda la vida del préstamo. Con eso calculamos lo que pagarías en total con cada opción y el <strong>euríbor de equilibrio</strong>: si el euríbor medio acaba por encima de esa cifra, la fija habrá salido más barata.</p>
<code class="formula">Cuota = C · r / (1 − (1 + r)^−n), con r = interés anual / 12</code>
<p>El Banco de España publica cada mes el valor oficial del euríbor a un año. Ten en cuenta también las comisiones y los productos vinculados que exija cada banco: pueden cambiar mucho el coste real.</p>
""",
        "faq": [
            ("¿Qué es mejor ahora, fija o variable?", "Depende de cuánto riesgo puedas asumir. La fija da tranquilidad; la variable suele empezar más barata, pero si el euríbor sube tu cuota subirá. Mira el euríbor de equilibrio y pregúntate si podrías pagar la cuota con un euríbor 2 o 3 puntos más alto."),
            ("¿Y las hipotecas mixtas?", "Tienen un tipo fijo varios años y luego pasan a variable. Puedes aproximarlas con esta calculadora, aunque aquí el tramo fijo de la variable dura solo el primer año."),
        ],
        "relacionadas": ["hipoteca", "cuanta-hipoteca-puedo-pagar", "amortizacion-anticipada"],
    },
{
        "slug": "cuota-prestamo-coche",
        "titulo": "Calculadora de préstamo para comprar un coche",
        "titulo_seo": "Cuota de financiación de un coche: con entrada y cuota final",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota mensual de la financiación de un coche con entrada, comisión de apertura y cuota final (multiopción o PCP), y cuánto pagas de más.",
        "palabras": ["financiar coche", "prestamo coche", "cuota coche", "entrada", "cuota final", "multiopcion", "pcp", "financiacion concesionario"],
        "intro": "Escribe el precio del coche, la entrada que das y las condiciones de la financiación. Si es un plan con cuota final (multiopción), pon también esa cuota.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del coche", "valor": 25000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "entrada", "etiqueta": "Entrada", "valor": 5000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "tin", "etiqueta": "Tipo de interés anual (TIN)", "valor": 7.5, "min": 0, "paso": 0.1, "unidad": "%"},
            {"id": "meses", "etiqueta": "Plazo", "valor": 60, "min": 1, "paso": 6, "unidad": "meses"},
            {"id": "com", "etiqueta": "Comisión de apertura", "valor": 3, "min": 0, "paso": 0.1, "unidad": "%", "ayuda": "Si se financia junto con el préstamo, súmala al importe."},
            {"id": "finan", "etiqueta": "La comisión", "tipo": "opciones", "valor": "fin", "opciones": [("fin", "Se financia (se suma a lo que pides)"), ("pago", "La pago al firmar")]},
            {"id": "final", "etiqueta": "Cuota final (valor futuro garantizado)", "valor": 0, "min": 0, "paso": 100, "unidad": "€", "ayuda": "Pon 0 si es un préstamo normal sin cuota final."},
        ],
        "calculo": r"""
var cap = v.precio - v.entrada;
if (cap <= 0) return "La entrada cubre todo el precio: no necesitas financiación.";
var m = Math.round(v.meses); if (m < 1) return "El plazo tiene que ser de al menos un mes.";
var com = cap * v.com / 100, P = v.finan === "fin" ? cap + com : cap, i = v.tin / 100 / 12, B = v.final;
if (B >= P) return "La cuota final no puede ser mayor que lo que financias.";
var cuota = i === 0 ? (P - B) / m : (P - B / Math.pow(1 + i, m)) * i / (1 - Math.pow(1 + i, -m));
var total = v.entrada + cuota * m + B + (v.finan === "fin" ? 0 : com);
var r = [["Cuota mensual", cuota, "eur"], ["Importe financiado", P, "eur"], ["Intereses totales", cuota * m + B - P, "eur"], ["Comisión de apertura", com, "eur"], ["Coste total del coche", total, "eur"], ["Pagas de más sobre el precio", total - v.precio, "eur"]];
if (B > 0) r.splice(1, 0, ["Cuota final al acabar", B, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la cuota</h2>
<p>Al precio del coche se le resta la entrada; lo que queda es lo que pides prestado. Si la comisión de apertura se financia, se suma a ese importe y también genera intereses. La cuota se calcula con el sistema francés, el habitual en España: todas las cuotas son iguales y al principio pagas sobre todo intereses.</p>
<code class="formula">cuota = (P − C / (1 + i)<sup>n</sup>) × i / (1 − (1 + i)<sup>−n</sup>)</code>
<p>P es el importe financiado, i el interés mensual (TIN / 12), n el número de meses y C la cuota final. En los planes con cuota final (multiopción o PCP), esa última cuota no se amortiza durante el préstamo: al final la pagas, la refinancias o devuelves el coche. Así la cuota mensual baja, pero pagas intereses sobre esa parte todo el tiempo.</p>
<p>Ejemplo: un coche de 25.000 € con 5.000 € de entrada, un 7,5 % de TIN a 60 meses y un 3 % de comisión financiada. Se piden 20.600 €, la cuota es de unos 412,78 € y el coche acaba costando unos 29.767 €.</p>
""",
        "faq": [
            ("¿Es mejor financiar en el concesionario o pedir un préstamo al banco?", "Compara la TAE y el coste total, no la cuota. Algunas ofertas del concesionario hacen descuento solo si financias, pero con más interés o comisiones."),
            ("¿Qué pasa con la cuota final al acabar?", "Puedes pagarla y quedarte el coche, refinanciarla con otro préstamo o devolver el coche si cumple las condiciones de kilómetros y estado."),
            ("¿Me conviene dar más entrada?", "Si tienes ahorros que no necesitas, sí: cada euro de entrada es un euro que no paga intereses."),
        ],
        "relacionadas": ["prestamo-personal", "tae", "coste-coche-al-ano", "amortizacion-anticipada"],
    },
    {
        "slug": "euribor-revision-hipoteca",
        "titulo": "Calculadora de revisión de la hipoteca variable por el euríbor",
        "titulo_seo": "Revisión de la hipoteca: cuánto sube o baja la cuota con el nuevo euríbor",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto sube o baja la cuota de tu hipoteca variable en la revisión según el euríbor anterior, el nuevo y tu diferencial.",
        "palabras": ["euribor", "revision hipoteca", "hipoteca variable", "diferencial", "subida cuota", "bajada cuota", "euribor hoy"],
        "intro": "Escribe lo que te queda por pagar, los años que faltan, tu diferencial y el euríbor de la revisión anterior y de la nueva.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital pendiente", "valor": 150000, "min": 0, "paso": 1000, "unidad": "€", "ayuda": "Lo que debes hoy al banco, no lo que pediste al principio."},
            {"id": "anios", "etiqueta": "Años que quedan", "valor": 22, "min": 1, "max": 40, "paso": 1, "unidad": "años"},
            {"id": "dif", "etiqueta": "Diferencial", "valor": 0.9, "min": 0, "paso": 0.05, "unidad": "%", "ayuda": "Lo que se suma al euríbor, por ejemplo 'euríbor + 0,90 %'."},
            {"id": "e0", "etiqueta": "Euríbor de la revisión anterior", "valor": 3.5, "min": -1, "paso": 0.001, "unidad": "%"},
            {"id": "e1", "etiqueta": "Euríbor de la nueva revisión", "valor": 2.2, "min": -1, "paso": 0.001, "unidad": "%", "ayuda": "El que fija tu escritura, normalmente el euríbor a 12 meses de uno o dos meses antes de la revisión."},
            {"id": "rev", "etiqueta": "Revisión", "tipo": "opciones", "valor": "12", "opciones": [("12", "Anual"), ("6", "Semestral")]},
        ],
        "calculo": r"""
var n = v.anios * 12;
var cuota = function (tipo) { var t = Math.max(tipo, 0); var i = t / 100 / 12; return i === 0 ? v.cap / n : v.cap * i / (1 - Math.pow(1 + i, -n)); };
if (!(v.cap > 0)) return "Escribe el capital pendiente.";
var c0 = cuota(v.e0 + v.dif), c1 = cuota(v.e1 + v.dif), d = c1 - c0, meses = Number(v.rev);
return [["Nueva cuota mensual", c1, "eur"], ["Cuota anterior (recalculada)", c0, "eur"], [d >= 0 ? "Sube cada mes" : "Baja cada mes", Math.abs(d), "eur"], [d >= 0 ? "Pagas de más hasta la próxima revisión" : "Ahorras hasta la próxima revisión", Math.abs(d) * meses, "eur"], ["Nuevo tipo aplicado", Math.max(v.e1 + v.dif, 0), "pct"], ["Intereses del primer mes con el nuevo tipo", v.cap * Math.max(v.e1 + v.dif, 0) / 100 / 12, "eur"]];
""",
        "explicacion": """
<h2>Cómo se recalcula la cuota</h2>
<p>En una hipoteca variable, el tipo de interés es <strong>euríbor + diferencial</strong>. En cada revisión (cada 6 o 12 meses) el banco toma el euríbor que dice tu escritura y recalcula la cuota con el sistema francés, sobre el capital que debes y los meses que quedan:</p>
<code class="formula">cuota = capital × i / (1 − (1 + i)<sup>−n</sup>) · i = (euríbor + diferencial) / 12 / 100</code>
<p>Con 150.000 € pendientes a 22 años y un diferencial del 0,90 %, si el euríbor pasa del 3,5 % al 2,2 %, el tipo baja del 4,40 % al 3,10 % y la cuota pasa de unos 888 € a unos 784 € al mes.</p>
<p>La "cuota anterior" se recalcula con el capital y el plazo de hoy, así que puede diferir en unos euros de la que pagabas, porque ya has amortizado algo desde la última revisión. Si el euríbor más el diferencial queda por debajo de cero, se toma un tipo del 0 %, porque en España la hipoteca no puede generar intereses a favor del cliente.</p>
<p>El valor oficial del euríbor de cada mes lo publica el Banco de España entre sus tipos de referencia oficiales. Mira en tu escritura qué mes se usa para tu revisión.</p>
""",
        "faq": [
            ("¿Qué euríbor se usa en mi revisión?", "El que diga la escritura. Lo habitual es el euríbor a 12 meses publicado uno o dos meses antes de la fecha de revisión."),
            ("¿Cuánto baja la cuota si el euríbor baja un punto?", "En una hipoteca de 150.000 € a 22 años, unos 75 a 80 € al mes. Cuanto más capital y más plazo quedan, más se nota."),
            ("¿Puede bajar el tipo de mi hipoteca por debajo de 0?", "No. Si el euríbor más el diferencial es negativo, se aplica un 0 % y pagas solo capital."),
        ],
        "relacionadas": ["hipoteca", "hipoteca-fija-vs-variable", "amortizacion-anticipada", "cuanta-hipoteca-puedo-pagar"],
    },
    {
        "slug": "cuota-hipoteca-por-plazo",
        "titulo": "Hipoteca a 15, 20, 25 o 30 años: comparador de plazos",
        "titulo_seo": "Hipoteca a 15, 20, 25 o 30 años: cuota e intereses de cada plazo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara la cuota mensual y los intereses totales de una hipoteca a 15, 20, 25, 30 y 35 años con el mismo importe y tipo de interés.",
        "palabras": ["hipoteca 15 o 30 años", "plazo hipoteca", "comparar plazos", "cuota hipoteca", "intereses totales", "hipoteca 20 años", "hipoteca 25 años"],
        "intro": "Escribe el importe que te prestan y el tipo de interés. Verás lo que pagarías cada mes y en intereses con cada plazo.",
        "campos": [
            {"id": "P", "etiqueta": "Importe de la hipoteca", "valor": 160000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "interes", "etiqueta": "Tipo de interés anual (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
        ],
        "calculo": r"""
if (!(v.P > 0)) return "Escribe el importe de la hipoteca.";
if (!(v.interes >= 0)) return "Escribe un tipo de interés válido.";
var i = v.interes / 100 / 12, r = [], f = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €"; };
var base = null;
[15, 20, 25, 30, 35].forEach(function (a) {
  var n = a * 12, c = i === 0 ? v.P / n : v.P * i / (1 - Math.pow(1 + i, -n)), int = c * n - v.P;
  if (base === null) base = int;
  r.push(["A " + a + " años", "cuota " + f(c) + " · intereses " + f(int), "texto"]);
});
var c15 = i === 0 ? v.P / 180 : v.P * i / (1 - Math.pow(1 + i, -180)), c30 = i === 0 ? v.P / 360 : v.P * i / (1 - Math.pow(1 + i, -360));
r.push(["Diferencia de cuota entre 15 y 30 años", c15 - c30, "eur"]);
r.push(["Intereses que te ahorras a 15 años frente a 30", (c30 * 360 - v.P) - (c15 * 180 - v.P), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo cambia la hipoteca según el plazo</h2>
<p>Con el mismo importe y el mismo tipo de interés, un plazo más largo baja la <strong>cuota mensual</strong>, pero hace que pagues muchos más <strong>intereses</strong> en total, porque debes el dinero durante más tiempo.</p>
<p>La cuota se calcula con el sistema francés, el habitual en España (cuota constante):</p>
<code class="formula">cuota = P × i / (1 − (1 + i)<sup>−n</sup>) · intereses = cuota × n − P</code>
<p>donde P es el importe, i el tipo de interés mensual (TIN / 12) y n el número de cuotas.</p>
<p>Ejemplo con 160.000 € al 3 %: a 15 años pagas unos 1.105 € al mes y 38.900 € de intereses; a 30 años, unos 675 € al mes pero más de 82.800 € de intereses.</p>
<p>Al elegir plazo, ten en cuenta que los bancos suelen pedir que la cuota no supere el 30-35 % de tus ingresos netos y que la hipoteca acabe antes de los 70-75 años. No incluye seguros ni comisiones.</p>
""",
        "faq": [
            ("¿Es mejor una hipoteca a 15 o a 30 años?", "A 15 años pagas muchos menos intereses, pero la cuota es bastante más alta. Lo importante es que la cuota sea cómoda para tu sueldo."),
            ("¿Puedo pedirla a 30 años y amortizar antes?", "Sí. Así tienes una cuota baja y, si te sobra dinero, puedes hacer amortizaciones anticipadas para ahorrar intereses."),
            ("¿Incluye seguros y comisiones?", "No: es solo la cuota de capital e intereses."),
        ],
        "relacionadas": ["hipoteca", "cuanta-hipoteca-puedo-pagar", "amortizacion-anticipada", "hipoteca-fija-vs-variable"],
    },
{
        "slug": "cuadro-amortizacion-prestamo",
        "titulo": "Cuadro de amortización de un préstamo (sistema francés)",
        "titulo_seo": "Cuadro de amortización de un préstamo o hipoteca mes a mes y por años",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Genera el cuadro de amortización de un préstamo o hipoteca con cuota fija (sistema francés): intereses, capital y deuda pendiente por años o mes a mes.",
        "palabras": ["cuadro de amortizacion", "tabla de amortizacion", "sistema frances", "amortizacion prestamo", "intereses y capital", "capital pendiente", "cuota mensual"],
        "intro": "Escribe cuánto pides, el tipo de interés nominal (TIN) y el plazo. Puedes ver el resumen año por año o el detalle de cada mes de un año concreto.",
        "campos": [
            {"id": "c", "etiqueta": "Importe del préstamo", "valor": 20000, "min": 0, "unidad": "€"},
            {"id": "tin", "etiqueta": "Interés nominal anual (TIN)", "valor": 6, "min": 0, "unidad": "%", "paso": "any"},
            {"id": "n", "etiqueta": "Plazo", "valor": 5, "min": 1, "unidad": "años"},
            {"id": "ver", "etiqueta": "Mostrar", "tipo": "opciones", "valor": "anio", "opciones": [("anio", "Resumen por años"), ("mes", "Mes a mes de un año")]},
            {"id": "y", "etiqueta": "Año que quieres ver", "valor": 1, "min": 1, "segun": {"ver": {"anio": None, "mes": "Año que quieres ver"}}},
        ],
        "calculo": r"""
if (!(v.c > 0)) return "Escribe el importe del préstamo.";
if (!(v.tin >= 0)) return "Escribe el tipo de interés (0 o más).";
if (!(v.n > 0 && v.n <= 50)) return "El plazo tiene que estar entre 1 y 50 años.";
var N = Math.round(v.n * 12), i = v.tin / 100 / 12;
var cuota = i === 0 ? v.c / N : v.c * i / (1 - Math.pow(1 + i, -N));
var e = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €"; };
var pend = v.c, filas = [], totInt = 0;
for (var k = 1; k <= N; k++) {
  var im = pend * i, cap = cuota - im;
  if (k === N) cap = pend;
  pend = Math.max(0, pend - cap); totInt += im;
  filas.push({ k: k, im: im, cap: cap, pend: pend });
}
var r = [["Cuota mensual", e(cuota), "texto"], ["Total de intereses", e(totInt), "texto"], ["Total a pagar", e(v.c + totInt), "texto"]];
if (v.ver === "mes") {
  var Y = Math.round(v.y), anios = Math.ceil(N / 12);
  if (!(Y >= 1 && Y <= anios)) return "El año que quieres ver tiene que estar entre 1 y " + anios + ".";
  filas.slice((Y - 1) * 12, Y * 12).forEach(function (f) {
    r.push(["Mes " + f.k, "Intereses " + e(f.im) + " · Capital " + e(f.cap) + " · Pendiente " + e(f.pend), "texto"]);
  });
} else {
  for (var a = 0; a * 12 < N; a++) {
    var tr = filas.slice(a * 12, a * 12 + 12);
    var si = tr.reduce(function (s, f) { return s + f.im; }, 0), sc = tr.reduce(function (s, f) { return s + f.cap; }, 0);
    r.push(["Año " + (a + 1), "Intereses " + e(si) + " · Capital " + e(sc) + " · Pendiente " + e(tr[tr.length - 1].pend), "texto"]);
  }
}
return r;
""",
        "explicacion": """
<h2>Cómo funciona el cuadro de amortización</h2>
<p>En el <strong>sistema francés</strong>, el que usan casi todos los préstamos personales e hipotecas en España, pagas siempre la misma cuota. Cada mes, una parte son intereses sobre lo que aún debes y el resto devuelve capital:</p>
<code class="formula">cuota = C × i ÷ (1 − (1 + i)^−n) · intereses del mes = pendiente × i · capital del mes = cuota − intereses</code>
<p>donde C es el importe prestado, i el tipo mensual (TIN ÷ 12) y n el número de cuotas.</p>
<p>Ejemplo: 20.000 € al 6 % a 5 años dan una cuota de <strong>386,66 €</strong>. El primer mes pagas 100 € de intereses (20.000 × 0,005) y 286,66 € de capital; el último, apenas 1,92 € de intereses. En total pagas unos 3.199 € de intereses.</p>
<p>Por eso, al principio del préstamo la cuota es sobre todo intereses y la deuda baja despacio, y al final ocurre lo contrario. Si amortizas por adelantado en los primeros años, el ahorro en intereses es mayor. Los importes pueden diferir unos céntimos de los del banco por el redondeo.</p>
""",
        "faq": [
            ("¿Por qué al principio pago casi todo intereses?", "Porque los intereses se calculan sobre la deuda pendiente, que al principio es la más alta. A medida que la deuda baja, crece la parte de capital."),
            ("¿Este cuadro sirve para una hipoteca variable?", "Sirve para el periodo con el tipo actual. En cada revisión, el banco recalcula la cuota con el nuevo tipo sobre el capital pendiente."),
            ("¿Qué es el capital pendiente?", "Lo que todavía debes al banco después de pagar esa cuota. Es la cantidad que tendrías que devolver para cancelar el préstamo, más las posibles comisiones."),
        ],
        "relacionadas": ["prestamo-personal", "hipoteca", "amortizacion-anticipada", "interes-anual-a-mensual"],
    },
    {
        "slug": "prestamo-cuota-capital-constante",
        "titulo": "Calculadora de préstamo con amortización constante (sistema alemán)",
        "titulo_seo": "Préstamo con amortización de capital constante (sistema alemán) frente al sistema francés",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula las cuotas de un préstamo con amortización de capital constante (sistema alemán) y compáralas con la cuota fija del sistema francés.",
        "palabras": ["sistema aleman", "amortizacion constante", "cuota decreciente", "sistema frances vs aleman", "prestamo cuota decreciente", "amortizacion lineal", "metodo aleman prestamo"],
        "intro": "Escribe el capital del préstamo, el interés nominal anual (TIN) y el plazo. Se calculan cuotas mensuales en los dos sistemas.",
        "campos": [
            {"id": "c", "etiqueta": "Capital del préstamo", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés nominal anual (TIN)", "valor": 6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 5, "unidad": "años", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var n = Math.round(v.anios * 12), i = v.tin / 1200;
if (!(v.c > 0 && n >= 1)) return "Escribe el capital y un plazo de al menos un mes.";
var am = v.c / n;
var primera = am + v.c * i, ultima = am * (1 + i);
var intA = v.c * i * (n + 1) / 2;
var cuotaF = i === 0 ? v.c / n : v.c * i / (1 - Math.pow(1 + i, -n));
var intF = cuotaF * n - v.c;
return [
  ["Primera cuota (sistema alemán)", primera, "eur"],
  ["Última cuota (sistema alemán)", ultima, "eur"],
  ["Capital que se amortiza cada mes", am, "eur"],
  ["La cuota baja cada mes", am * i, "eur"],
  ["Intereses totales (sistema alemán)", intA, "eur"],
  ["Cuota fija (sistema francés)", cuotaF, "eur"],
  ["Intereses totales (sistema francés)", intF, "eur"],
  ["Ahorro de intereses con el sistema alemán", intF - intA, "eur"]
];
""",
        "explicacion": """
<h2>Cómo funciona el sistema alemán</h2>
<p>En el sistema de amortización constante (llamado a menudo sistema alemán o lineal) se devuelve cada mes la misma parte del capital. Los intereses se calculan sobre lo que queda pendiente, así que la cuota es más alta al principio y baja un poco cada mes:</p>
<code class="formula">amortización = capital ÷ meses · cuota k = amortización + capital pendiente × i · intereses totales = capital × i × (meses + 1) ÷ 2</code>
<p>donde i es el interés mensual (TIN ÷ 12). Ejemplo: 20.000 € al 6 % a 5 años (60 meses) amortizan 333,33 € al mes. La primera cuota es 333,33 + 20.000 × 0,005 = <strong>433,33 €</strong> y la última, 335 €. En total se pagan <strong>3.050 €</strong> de intereses.</p>
<h2>Frente al sistema francés</h2>
<p>En el sistema francés, el habitual en hipotecas y préstamos en España, la cuota es fija (386,66 € en el ejemplo) y al principio casi todo son intereses. Como en el sistema alemán el capital baja más rápido, se pagan menos intereses (3.199,36 € frente a 3.050 €), a cambio de cuotas iniciales más altas.</p>
<p>Ojo con los nombres: en algunos textos se llama «sistema alemán» a otro método con intereses cobrados por adelantado. Aquí se usa la amortización de capital constante con intereses vencidos, que es la más común.</p>
""",
        "faq": [
            ("¿Qué es mejor, el sistema francés o el alemán?", "El alemán hace pagar menos intereses en total, pero exige cuotas más altas al principio. El francés da una cuota estable, más fácil de planificar."),
            ("¿Los bancos españoles ofrecen el sistema alemán?", "Es poco frecuente en préstamos a particulares; casi todos usan el francés. Puedes conseguir un efecto parecido haciendo amortizaciones anticipadas."),
            ("¿Cuánto baja la cuota cada mes?", "Siempre lo mismo: la amortización mensual por el interés mensual. En el ejemplo, 333,33 × 0,005 = 1,67 € al mes."),
        ],
        "relacionadas": ["cuadro-amortizacion-prestamo", "prestamo-personal", "amortizacion-anticipada", "hipoteca"],
    },
    {
        "slug": "plan-pagar-deudas",
        "titulo": "Plan para pagar deudas: bola de nieve o avalancha",
        "titulo_seo": "Plan para salir de deudas: método bola de nieve o avalancha, con fecha y orden de pago",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Crea un plan para pagar varias deudas a la vez con el método bola de nieve o avalancha: en qué orden pagarlas, cuándo quedarás libre y cuánto interés ahorras.",
        "palabras": ["plan pagar deudas", "metodo bola de nieve", "metodo avalancha deudas", "salir de deudas", "pagar varias deudas", "orden pagar deudas", "liquidar deudas"],
        "intro": "Escribe cada deuda con su nombre, lo que debes, el interés anual (TIN) y la cuota mínima al mes, separadas por punto y coma. Añade cuánto dinero extra puedes dedicar cada mes.",
        "campos": [
            {"id": "deudas", "etiqueta": "Deudas: nombre, saldo, TIN % y cuota mínima", "tipo": "texto", "valor": "Tarjeta 3000 20 90; Préstamo coche 8000 7 200; Préstamo personal 4000 10 130", "ejemplo": "Por ejemplo: Tarjeta 3000 20 90; Coche 8000 7 200"},
            {"id": "extra", "etiqueta": "Dinero extra al mes, además de las cuotas mínimas", "valor": 150, "unidad": "€", "min": 0, "paso": 10},
            {"id": "met", "etiqueta": "Método", "tipo": "opciones", "valor": "avalancha", "opciones": [("avalancha", "Avalancha: primero la de más interés"), ("bola", "Bola de nieve: primero la más pequeña")]},
        ],
        "calculo": r"""
var d = [];
var trozos = String(v.deudas || "").split(/[;\n]/).map(function (s) { return s.trim(); }).filter(Boolean);
for (var i = 0; i < trozos.length; i++) {
  var m = trozos[i].match(/^(.*?)\s+([\d.,]+)\s*€?\s+([\d.,]+)\s*%?\s+([\d.,]+)\s*€?$/);
  if (!m) return "No entiendo «" + trozos[i] + "». Escribe: nombre saldo interés cuota (por ejemplo, Tarjeta 3000 20 90).";
  var num = function (s) { return parseFloat(s.replace(/\.(?=\d{3}(\D|$))/g, "").replace(",", ".")); };
  d.push({ n: m[1] || "Deuda " + (i + 1), s: num(m[2]), i: num(m[3]) / 1200, c: num(m[4]) });
}
if (!d.length) return "Escribe al menos una deuda.";
var simula = function (met, extra) {
  var x = d.map(function (o) { return { n: o.n, s: o.s, i: o.i, c: o.c, fin: 0 }; });
  var presu = x.reduce(function (a, o) { return a + o.c; }, 0) + extra;
  var mes = 0, intereses = 0;
  while (x.some(function (o) { return o.s > 0.005; }) && mes < 600) {
    mes++;
    x.forEach(function (o) { if (o.s > 0) { var it = o.s * o.i; intereses += it; o.s += it; } });
    var disp = presu;
    x.forEach(function (o) { if (o.s > 0) { var p = Math.min(o.c, o.s); o.s -= p; disp -= p; } });
    var vivas = x.filter(function (o) { return o.s > 0.005; }).sort(met === "bola" ? function (a, b) { return a.s - b.s; } : function (a, b) { return b.i - a.i || a.s - b.s; });
    for (var k = 0; k < vivas.length && disp > 0.005; k++) { var q = Math.min(disp, vivas[k].s); vivas[k].s -= q; disp -= q; }
    x.forEach(function (o) { if (o.s <= 0.005 && !o.fin) { o.s = 0; o.fin = mes; } });
  }
  return { meses: mes, int: intereses, x: x, ok: mes < 600 };
};
var a = simula(v.met, Math.max(0, v.extra || 0));
if (!a.ok) return "Con estas cuotas las deudas no se terminan de pagar nunca: los intereses superan lo que pagas. Sube la cuota o el dinero extra.";
var otro = simula(v.met === "bola" ? "avalancha" : "bola", Math.max(0, v.extra || 0));
var minimo = simula(v.met, 0);
var t = function (m) { var y = Math.floor(m / 12), r = m % 12; return (y ? y + (y === 1 ? " año" : " años") : "") + (y && r ? " y " : "") + (r ? r + (r === 1 ? " mes" : " meses") : ""); };
var orden = a.x.slice().sort(function (p, q) { return p.fin - q.fin; });
var r = [["Quedas libre de deudas en", t(a.meses), "texto"], ["Intereses que pagarás", a.int, "eur"]];
orden.forEach(function (o, k) { r.push([(k + 1) + "º. " + o.n, "pagada en el mes " + o.fin, "texto"]); });
r.push(["Pago total al mes", d.reduce(function (s, o) { return s + o.c; }, 0) + Math.max(0, v.extra || 0), "eur"]);
if (minimo.ok && v.extra > 0) r.push(["Ahorro frente a pagar solo los mínimos", Math.max(0, minimo.int - a.int), "eur"]);
r.push([v.met === "bola" ? "Con el método avalancha" : "Con el método bola de nieve", t(otro.meses) + ", con " + otro.int.toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " € de intereses", "texto"]);
return r;
""",
        "explicacion": """
<h2>Bola de nieve o avalancha</h2>
<p>Los dos métodos funcionan igual: pagas la cuota mínima de todas las deudas y todo el dinero extra va a una sola. Cuando la terminas, su cuota se suma al extra y pasa a la siguiente, como una bola que crece. Lo que cambia es el orden:</p>
<ul>
<li><strong>Avalancha</strong>: primero la deuda con el interés más alto. Es la que menos intereses paga en total.</li>
<li><strong>Bola de nieve</strong>: primero la deuda más pequeña. Pagas algo más de intereses, pero liquidas deudas antes y eso motiva a seguir.</li>
</ul>
<code class="formula">cada mes: intereses = saldo × TIN ÷ 12 · se pagan los mínimos · el extra (y las cuotas de las deudas ya pagadas) va a la deuda prioritaria</code>
<p>Ejemplo: con una tarjeta de 3.000 € al 20 %, un préstamo de coche de 8.000 € al 7 % y otro de 4.000 € al 10 %, pagando las cuotas mínimas más 150 € extra al mes, el método avalancha ataca primero la tarjeta.</p>
<p>El plan supone que no contraes deudas nuevas y que el interés no cambia. Si alguna deuda tiene comisión por amortizar antes, tenla en cuenta. Si no llegas a pagar los mínimos, habla con tu banco antes de dejar de pagar.</p>
""",
        "faq": [
            ("¿Qué método ahorra más dinero?", "El método avalancha, porque reduce antes la deuda que más intereses genera. La diferencia suele ser pequeña si los intereses son parecidos."),
            ("¿Por qué alguien elegiría la bola de nieve?", "Porque ver deudas terminadas pronto motiva. Si te cuesta mantener el plan, puede ser la mejor opción aunque pagues algo más."),
            ("¿Cómo escribo las deudas?", "Una por bloque, separadas por punto y coma: nombre, saldo pendiente, interés anual y cuota mínima. Por ejemplo: Tarjeta 3000 20 90; Coche 8000 7 200."),
        ],
        "relacionadas": ["deuda-tarjeta", "amortizacion-anticipada", "prestamo-personal", "cuadro-amortizacion-prestamo"],
    },
    {
        "slug": "cuanto-me-queda-de-hipoteca",
        "titulo": "¿Cuánto me queda por pagar de hipoteca?",
        "titulo_seo": "Calculadora de capital pendiente de la hipoteca y cuotas que quedan",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el capital pendiente de tu hipoteca, las cuotas que te quedan y los intereses que aún pagarás según el importe, el interés y las cuotas pagadas.",
        "palabras": ["cuanto me queda de hipoteca", "capital pendiente hipoteca", "deuda pendiente hipoteca", "cuotas que quedan hipoteca", "cuanto debo de hipoteca", "capital vivo hipoteca"],
        "intro": "Escribe el importe que te prestaron, el tipo de interés, el plazo total y cuántas cuotas has pagado ya. Verás lo que debes hoy y lo que te queda por pagar.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe inicial de la hipoteca", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Tipo de interés anual (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "plazo", "etiqueta": "Plazo total", "valor": 25, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "pag", "etiqueta": "Cuotas mensuales ya pagadas", "valor": 84, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 100 / 12, n = Math.round(Number(v.plazo) * 12), k = Math.round(Number(v.pag) || 0);
if (!(P > 0)) return "Escribe el importe de la hipoteca.";
if (!(n >= 1)) return "Escribe el plazo total.";
if (k < 0 || k > n) return "Las cuotas pagadas tienen que estar entre 0 y " + n + ".";
var C = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var f = Math.pow(1 + i, k);
var pend = i === 0 ? P - C * k : P * f - C * (f - 1) / i;
if (pend < 0.005) pend = 0;
var quedan = n - k, porPagar = C * quedan;
return [
  ["Capital pendiente", pend, "eur"],
  ["Cuota mensual", C, "eur"],
  ["Cuotas que quedan", quedan, "int"],
  ["Tiempo que queda", quedan / 12, "anios"],
  ["Total que te queda por pagar", porPagar, "eur"],
  ["Intereses que te quedan por pagar", porPagar - pend, "eur"],
  ["Capital ya amortizado", P - pend, "eur"],
  ["Intereses ya pagados", C * k - (P - pend), "eur"],
  ["Parte del préstamo devuelta", (P - pend) / P * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Casi todas las hipotecas en España usan el sistema francés: la cuota es fija y, al principio, la mayor parte son intereses. Con el interés mensual i (TIN ÷ 12) y n cuotas, la cuota es:</p>
<code class="formula">Cuota = importe × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>Después de pagar k cuotas, el capital pendiente es:</p>
<code class="formula">Pendiente = importe × (1 + i)<sup>k</sup> − cuota × ((1 + i)<sup>k</sup> − 1) ÷ i</code>
<h2>Ejemplo</h2>
<p>Una hipoteca de 150.000 € a 25 años al 3 % tiene una cuota de 711,32 €. Tras 7 años (84 cuotas) has pagado 59.751 €, pero solo 31.392 € eran capital: aún debes unos 118.608 € y te quedan 216 cuotas.</p>
<h2>Ten en cuenta</h2>
<ul>
<li>Si tu hipoteca es variable o mixta, el resultado es aproximado: pon el tipo actual y recuerda que la cuota cambia en cada revisión. El dato exacto está en tu cuadro de amortización o en la app del banco.</li>
<li>Si has hecho amortizaciones anticipadas, el capital pendiente será menor.</li>
</ul>
""",
        "faq": [
            ("¿Por qué debo tanto si llevo años pagando?", "Porque en el sistema francés las primeras cuotas son sobre todo intereses. La parte de capital de cada cuota va creciendo con el tiempo."),
            ("¿Dónde veo el dato exacto?", "En el cuadro de amortización que te dio el banco o en el certificado de deuda pendiente, que puedes pedir en tu oficina o en la banca online."),
            ("¿Me conviene amortizar lo que queda?", "Depende del interés de la hipoteca y de lo que podrías ganar con ese dinero. La calculadora de amortización anticipada te dice cuánto ahorras."),
        ],
        "relacionadas": ["hipoteca", "amortizacion-anticipada", "cuadro-amortizacion-prestamo", "euribor-revision-hipoteca"],
    },
    {
        "slug": "hipoteca-carencia",
        "titulo": "Calculadora de préstamo o hipoteca con carencia",
        "titulo_seo": "Cuota de un préstamo o hipoteca con periodo de carencia parcial o total",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de un préstamo o hipoteca con carencia: lo que pagas durante la carencia, la cuota después y cuántos intereses de más te cuesta.",
        "palabras": ["hipoteca con carencia", "prestamo con carencia", "carencia de capital", "carencia total", "periodo de carencia cuota", "calcular carencia hipoteca"],
        "intro": "Escribe el importe, el interés, el plazo total y los meses de carencia. En la carencia parcial solo pagas intereses; en la total no pagas nada y los intereses se suman a la deuda.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Tipo de interés anual (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "plazo", "etiqueta": "Plazo total (incluida la carencia)", "valor": 25, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "car", "etiqueta": "Meses de carencia", "valor": 24, "unidad": "meses", "min": 0, "paso": 1},
            {"id": "tipo", "etiqueta": "Tipo de carencia", "tipo": "opciones", "valor": "parcial",
             "opciones": [("parcial", "Parcial: solo pago intereses"), ("total", "Total: no pago nada")]},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 100 / 12, n = Math.round(Number(v.plazo) * 12), c = Math.round(Number(v.car) || 0), tot = String(v.tipo) === "total";
if (!(P > 0)) return "Escribe el importe del préstamo.";
if (!(n >= 1)) return "Escribe el plazo total.";
if (c < 0 || c >= n) return "La carencia tiene que ser menor que el plazo total (" + n + " meses).";
function cuota(cap, m) { return i === 0 ? cap / m : cap * i / (1 - Math.pow(1 + i, -m)); }
var qCar = tot ? 0 : P * i;
var capFin = tot ? P * Math.pow(1 + i, c) : P;
var resto = n - c, q = cuota(capFin, resto);
var pagado = qCar * c + q * resto, intereses = pagado - P;
var q0 = cuota(P, n), int0 = q0 * n - P;
return [
  ["Cuota durante la carencia", qCar, "eur"],
  ["Cuota después de la carencia", q, "eur"],
  ["Deuda al acabar la carencia", capFin, "eur"],
  ["Intereses totales", intereses, "eur"],
  ["Total pagado", pagado, "eur"],
  ["Cuota sin carencia (mismo plazo)", q0, "eur"],
  ["Intereses de más por la carencia", intereses - int0, "eur"],
];
""",
        "explicacion": """
<h2>Cómo funciona la carencia</h2>
<p>Durante la carencia no devuelves capital. Hay dos tipos:</p>
<ul>
<li><strong>Parcial</strong> (de capital): pagas solo los intereses. Cuota = deuda × TIN ÷ 12. La deuda no baja.</li>
<li><strong>Total</strong>: no pagas nada y los intereses se suman a la deuda: deuda final = importe × (1 + i)<sup>meses de carencia</sup>.</li>
</ul>
<p>Al terminar, la deuda que queda se devuelve en los meses restantes con el sistema francés:</p>
<code class="formula">Cuota = deuda × i ÷ (1 − (1 + i)<sup>−meses restantes</sup>)</code>
<h2>Ejemplo</h2>
<p>150.000 € a 25 años al 3 % con 2 años de carencia parcial: pagas 375 € al mes durante 24 meses y después 753,02 € durante 23 años. Sin carencia la cuota sería de 711,32 €, y la carencia te cuesta unos 3.440 € más de intereses.</p>
<h2>Cuándo tiene sentido</h2>
<ul>
<li>En obras, autopromoción o negocios que aún no generan ingresos.</li>
<li>Para aliviar unos meses difíciles; pero la cuota posterior sube y pagas más intereses en total.</li>
<li>La carencia total es la más cara, porque pagas intereses sobre intereses.</li>
</ul>
""",
        "faq": [
            ("¿La carencia alarga el plazo?", "Depende de lo que pactes con el banco. Esta calculadora supone que el plazo total no cambia, así que la deuda se devuelve en menos meses y la cuota posterior sube."),
            ("¿Qué es mejor, carencia parcial o total?", "La parcial sale más barata, porque la deuda no crece. La total solo tiene sentido si de verdad no puedes pagar nada durante esos meses."),
            ("¿El banco cobra comisión por dar carencia?", "Puede cobrar una comisión por modificar el préstamo. Revisa tu contrato o pregunta antes de pedirla."),
        ],
        "relacionadas": ["hipoteca", "cuota-hipoteca-por-plazo", "cuadro-amortizacion-prestamo", "prestamo-personal"],
    },
    {
        "slug": "coste-minicredito",
        "titulo": "Calculadora del coste de un minicrédito",
        "titulo_seo": "Coste real y TAE de un minicrédito o préstamo rápido",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto te cuesta de verdad un minicrédito o préstamo rápido: intereses y comisiones, coste por día y la TAE equivalente.",
        "palabras": ["coste minicredito", "tae minicredito", "prestamo rapido coste", "minicreditos interes", "cuanto cuesta un minicredito", "credito rapido tae"],
        "intro": "Escribe el dinero que te prestan, el total que tienes que devolver y en cuántos días. Verás el coste en euros y la TAE, para compararlo con otros préstamos.",
        "campos": [
            {"id": "rec", "etiqueta": "Dinero que te prestan", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
            {"id": "dev", "etiqueta": "Total que tienes que devolver", "valor": 360, "unidad": "€", "min": 0, "paso": 1},
            {"id": "dias", "etiqueta": "Plazo para devolverlo", "valor": 30, "unidad": "días", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var R = Number(v.rec), D = Number(v.dev), d = Number(v.dias);
if (!(R > 0)) return "Escribe el dinero que te prestan.";
if (!(D > 0)) return "Escribe el total que tienes que devolver.";
if (!(d >= 1)) return "El plazo tiene que ser de al menos 1 día.";
if (D < R) return "Si devuelves menos de lo que te prestan, no hay coste.";
var coste = D - R, tae = Math.pow(D / R, 365 / d) - 1;
var r = [
  ["Coste del minicrédito", coste, "eur"],
  ["Coste sobre lo prestado", coste / R * 100, "pct"],
  ["Coste por día", coste / d, "eur"],
];
r.push(isFinite(tae) && tae < 1e9 ? ["TAE equivalente", tae * 100, "pct"] : ["TAE equivalente", "Más de mil millones %", "texto"]);
r.push(["Interés anual simple (sin capitalizar)", coste / R * 365 / d * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coste es todo lo que devuelves por encima de lo que te prestan: intereses y comisiones. Para compararlo con un préstamo normal se pasa a <strong>TAE</strong>, la tasa anual equivalente, suponiendo que repites el préstamo durante todo un año:</p>
<code class="formula">TAE = (total a devolver ÷ dinero prestado)<sup>365 ÷ días</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Te prestan 300 € y devuelves 360 € a los 30 días. Pagas 60 € (un 20 % en un mes, 2 € al día). La TAE equivalente es de alrededor del 819 %: muchísimo más que un préstamo personal o incluso una tarjeta de crédito.</p>
<h2>Antes de pedir uno</h2>
<ul>
<li>Si no devuelves a tiempo, las prórrogas y los intereses de demora disparan el coste.</li>
<li>Compara con alternativas: adelanto de nómina, descubierto en cuenta, préstamo personal o pedir un aplazamiento del pago que tienes pendiente.</li>
<li>La ley obliga al prestamista a informarte de la TAE antes de firmar; compárala con la que te sale aquí.</li>
</ul>
""",
        "faq": [
            ("¿Por qué la TAE de un minicrédito es tan alta?", "Porque el coste se paga en pocos días. Un 20 % en un mes, repetido cada mes durante un año con intereses sobre intereses, da una tasa anual enorme."),
            ("¿Hay minicréditos gratis?", "Algunas empresas ofrecen el primero sin intereses como promoción. Si devuelves lo mismo que te prestan, el coste es 0; lee bien las condiciones de retraso."),
            ("¿Qué pasa si no puedo devolverlo a tiempo?", "Se suelen cobrar comisiones por impago e intereses de demora, y pueden incluirte en un fichero de morosos. Habla con la empresa antes de la fecha de vencimiento."),
        ],
        "relacionadas": ["tae", "prestamo-personal", "deuda-tarjeta", "plan-pagar-deudas"],
    },
    {
        "slug": "financiar-compra-a-plazos",
        "titulo": "¿Cuánto cuesta comprar a plazos?",
        "titulo_seo": "Calculadora de compra a plazos: coste real y TAE de financiar una compra",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto pagas de más al financiar una compra a plazos y su TAE real, contando la entrada, las cuotas y la comisión de apertura.",
        "palabras": ["comprar a plazos", "financiar compra", "tae compra a plazos", "financiacion sin intereses comision", "cuanto pago de mas a plazos", "pagar a plazos coste"],
        "intro": "Escribe el precio al contado, la entrada, cuántas cuotas pagarás y de cuánto, y la comisión de apertura si la hay. Verás el sobrecoste y la TAE de la financiación.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio al contado", "valor": 1200, "unidad": "€", "min": 0, "paso": 10},
            {"id": "ent", "etiqueta": "Entrada que pagas al comprar", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
            {"id": "n", "etiqueta": "Número de cuotas mensuales", "valor": 12, "min": 1, "max": 600, "paso": 1},
            {"id": "cuota", "etiqueta": "Importe de cada cuota", "valor": 100, "unidad": "€", "min": 0, "paso": "any"},
            {"id": "ap", "etiqueta": "Comisión de apertura", "valor": 36, "unidad": "€", "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var Pr = Number(v.precio), E = Number(v.ent) || 0, n = Math.round(Number(v.n)), C = Number(v.cuota), A = Number(v.ap) || 0;
if (!(Pr > 0)) return "Escribe el precio al contado.";
if (!(n >= 1)) return "Escribe el número de cuotas.";
if (!(C > 0)) return "Escribe el importe de cada cuota.";
var fin = Pr - E;
if (!(fin > 0)) return "La entrada tiene que ser menor que el precio.";
var neto = fin - A;
if (!(neto > 0)) return "La comisión de apertura no puede ser mayor que lo financiado.";
var total = E + A + C * n, extra = total - Pr;
function va(i) { return Math.abs(i) < 1e-12 ? C * n : C * (1 - Math.pow(1 + i, -n)) / i; }
var lo = -0.99, hi = 10, i;
if ((va(lo) - neto) * (va(hi) - neto) > 0) return "No se puede calcular la TAE con estos datos.";
for (var it = 0; it < 300; it++) { var mid = (lo + hi) / 2; if ((va(lo) - neto) * (va(mid) - neto) <= 0) hi = mid; else lo = mid; }
i = (lo + hi) / 2;
return [
  ["Pagas de más por financiar", extra, "eur"],
  ["Total pagado", total, "eur"],
  ["TAE de la financiación", (Math.pow(1 + i, 12) - 1) * 100, "pct"],
  ["Tipo de interés nominal (TIN) equivalente", i * 12 * 100, "pct"],
  ["Sobrecoste sobre el precio", extra / Pr * 100, "pct"],
  ["Importe financiado", fin, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El sobrecoste es todo lo que pagas por encima del precio al contado: entrada + comisión + cuotas − precio. Para la TAE se busca el interés mensual i que iguala lo que realmente recibes financiado (precio − entrada − comisión) con el valor actual de las cuotas:</p>
<code class="formula">Precio − entrada − comisión = cuota × (1 − (1 + i)<sup>−n</sup>) ÷ i</code>
<code class="formula">TAE = (1 + i)<sup>12</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Un portátil de 1.200 € en 12 cuotas de 100 € «sin intereses», pero con 36 € de comisión de apertura. Pagas 1.236 €: 36 € de más, un 3 % del precio. Como la comisión se paga al principio, la TAE real es de alrededor del 5,8 %.</p>
<h2>Cuidado con la financiación «sin intereses»</h2>
<ul>
<li>Un TIN del 0 % no significa coste 0: la comisión de apertura o un seguro obligatorio también son coste.</li>
<li>Comprueba si te obligan a abrir una tarjeta de crédito: muchas financiaciones se convierten en crédito revolving al terminar la promoción.</li>
<li>Compara la TAE con la de un préstamo personal o con esperar y ahorrar para pagar al contado.</li>
</ul>
""",
        "faq": [
            ("¿Por qué la TAE es mayor que el sobrecoste?", "Porque la TAE es anual y tiene en cuenta que vas devolviendo el dinero poco a poco. De media, solo debes la mitad del importe durante el plazo."),
            ("¿Si me descuentan por pagar al contado cuenta?", "Sí. Pon como precio al contado el precio con descuento: la diferencia también es coste de financiar."),
            ("¿Y si no hay comisión ni intereses?", "Entonces la TAE es 0 % y financiar no cuesta nada, siempre que pagues todas las cuotas a tiempo."),
        ],
        "relacionadas": ["tae", "prestamo-personal", "coste-minicredito", "deuda-tarjeta"],
    },
    {
        "slug": "reunificar-deudas",
        "titulo": "Calculadora para reunificar deudas",
        "titulo_seo": "Reunificar deudas: cuota y coste total antes y después",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara lo que pagas por tus deudas ahora con un único préstamo de reunificación: cuota mensual, intereses y coste total de cada opción.",
        "palabras": ["reunificar deudas", "reunificacion de deudas", "agrupar prestamos", "unificar deudas calculadora", "consolidar deudas", "juntar prestamos en uno"],
        "intro": "Escribe hasta tres deudas con lo que debes, su interés y la cuota que pagas. Después, las condiciones del préstamo de reunificación. Verás si te baja la cuota y cuánto pagas en total.",
        "campos": [
            {"id": "s1", "etiqueta": "Deuda 1: lo que debes", "valor": 8000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "t1", "etiqueta": "Deuda 1: interés anual (TIN)", "valor": 9, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "c1", "etiqueta": "Deuda 1: cuota mensual", "valor": 250, "unidad": "€", "min": 0, "paso": 1},
            {"id": "s2", "etiqueta": "Deuda 2: lo que debes", "valor": 3000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "t2", "etiqueta": "Deuda 2: interés anual (TIN)", "valor": 20, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "c2", "etiqueta": "Deuda 2: cuota mensual", "valor": 120, "unidad": "€", "min": 0, "paso": 1},
            {"id": "s3", "etiqueta": "Deuda 3: lo que debes (0 si no hay)", "valor": 0, "unidad": "€", "min": 0, "paso": 100},
            {"id": "t3", "etiqueta": "Deuda 3: interés anual (TIN)", "valor": 0, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "c3", "etiqueta": "Deuda 3: cuota mensual", "valor": 0, "unidad": "€", "min": 0, "paso": 1},
            {"id": "tn", "etiqueta": "Préstamo nuevo: interés anual (TIN)", "valor": 8, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "pn", "etiqueta": "Préstamo nuevo: plazo", "valor": 6, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "gn", "etiqueta": "Préstamo nuevo: comisiones y gastos", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var S = 0, Cact = 0, Tact = 0, mx = 0;
for (var k = 1; k <= 3; k++) {
  var s = Number(v["s" + k]) || 0, i = (Number(v["t" + k]) || 0) / 100 / 12, c = Number(v["c" + k]) || 0;
  if (s <= 0) continue;
  if (c <= s * i) return "Con la cuota de la deuda " + k + " no llegas a pagar ni los intereses: súbela.";
  var b = s, m = 0, pag = 0;
  while (b > 0.005 && m < 1200) { b *= 1 + i; var p = Math.min(c, b); b -= p; pag += p; m++; }
  S += s; Cact += c; Tact += pag; if (m > mx) mx = m;
}
if (S <= 0) return "Escribe al menos una deuda.";
var G = Number(v.gn) || 0, j = (Number(v.tn) || 0) / 100 / 12, n = Math.round(Number(v.pn) * 12);
if (!(n >= 1)) return "Escribe el plazo del préstamo nuevo.";
var cap = S + G, Cn = j === 0 ? cap / n : cap * j / (1 - Math.pow(1 + j, -n)), Tn = Cn * n;
return [
  ["Cuota mensual ahora", Cact, "eur"],
  ["Cuota mensual reunificando", Cn, "eur"],
  ["Ahorro (o subida) en la cuota", Cact - Cn, "eur"],
  ["Total que pagarás ahora", Tact, "eur"],
  ["Total que pagarás reunificando", Tn, "eur"],
  ["Diferencia en el coste total", Tn - Tact, "eur"],
  ["Meses hasta acabar ahora", mx, "meses"],
  ["Meses hasta acabar reunificando", n, "meses"],
  ["Deuda total que reunificas", S, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para la situación actual, se simula cada deuda mes a mes: se suman los intereses y se resta la cuota hasta que queda en cero. Así se obtiene cuánto pagarás en total y cuándo acabarás.</p>
<p>El préstamo de reunificación suma todo lo que debes más las comisiones y gastos, y se devuelve con cuota fija (sistema francés):</p>
<code class="formula">Cuota nueva = (deudas + gastos) × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<h2>Ejemplo</h2>
<p>Debes 8.000 € al 9 % pagando 250 € al mes y 3.000 € de una tarjeta al 20 % pagando 120 €. Pagas 370 € al mes. Si lo reúnes todo en un préstamo a 6 años al 8 % con 300 € de gastos, la cuota baja a unos 198 €, pero acabas pagando más en total porque alargas el plazo.</p>
<h2>Cómo decidir</h2>
<ul>
<li>Si la cuota baja pero el coste total sube, estás pagando el alivio mensual con más intereses.</li>
<li>Reunificar compensa sobre todo cuando cambias deudas caras (tarjetas, revolving) por un interés más bajo sin alargar mucho el plazo.</li>
<li>Si reunificas con hipoteca, hay gastos de notaría, registro y tasación: inclúyelos en los gastos.</li>
</ul>
""",
        "faq": [
            ("¿Reunificar deudas siempre baja la cuota?", "Casi siempre, porque se alarga el plazo. Pero eso no significa que pagues menos: mira el coste total."),
            ("¿Qué gastos tiene una reunificación?", "Comisión de apertura, a veces comisiones de cancelación de las deudas antiguas y, si es con garantía hipotecaria, tasación, notaría y registro."),
            ("¿Y si una deuda es una tarjeta revolving?", "Pon lo que debes, su TIN y la cuota que pagas. Si la cuota apenas cubre los intereses, la calculadora te avisará."),
        ],
        "relacionadas": ["plan-pagar-deudas", "prestamo-personal", "deuda-tarjeta", "tae"],
    },
    {
        "slug": "hipoteca-bonificada-compensa",
        "titulo": "¿Compensa la hipoteca bonificada?",
        "titulo_seo": "Hipoteca bonificada o sin bonificar: ¿compensan los seguros y la nómina?",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula si compensa contratar los seguros y productos que pide el banco para bonificar la hipoteca, comparando el ahorro en intereses con su coste.",
        "palabras": ["hipoteca bonificada compensa", "bonificaciones hipoteca", "hipoteca con o sin bonificar", "seguros hipoteca compensa", "vinculacion hipoteca", "diferencial bonificado"],
        "intro": "Escribe el importe y el plazo de la hipoteca, el interés sin bonificar y el bonificado, y lo que te cuestan al año los productos que exige el banco por encima de lo que pagarías por tu cuenta.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la hipoteca", "valor": 180000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "plazo", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "t0", "etiqueta": "Interés sin bonificar (TIN)", "valor": 3.2, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "t1", "etiqueta": "Interés bonificado (TIN)", "valor": 2.4, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "coste", "etiqueta": "Coste extra al año de los productos vinculados", "valor": 600, "unidad": "€", "min": 0, "paso": 10},
            {"id": "sube", "etiqueta": "Subida anual de ese coste", "valor": 2, "unidad": "%", "paso": 0.5},
        ],
        "calculo": r"""
var P = Number(v.imp), n = Math.round(Number(v.plazo) * 12), a = (Number(v.t0) || 0) / 1200, b = (Number(v.t1) || 0) / 1200;
var K = Number(v.coste) || 0, g = (Number(v.sube) || 0) / 100, Y = Math.round(Number(v.plazo));
if (!(P > 0)) return "Escribe el importe de la hipoteca.";
if (!(n >= 12)) return "El plazo tiene que ser de al menos 1 año.";
function cuota(i) { return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var q0 = cuota(a), q1 = cuota(b), ahorroInt = (q0 - q1) * n;
var fac = 0; for (var y = 0; y < Y; y++) fac += Math.pow(1 + g, y);
var prod = K * fac;
var neto = ahorroInt - prod;
return [
  ["¿Compensa bonificar?", neto > 0 ? "Sí: ahorras " + neto.toLocaleString("es-ES", {maximumFractionDigits: 0}) + " € en total" : "No: pierdes " + (-neto).toLocaleString("es-ES", {maximumFractionDigits: 0}) + " € en total", "texto"],
  ["Cuota sin bonificar", q0, "eur"],
  ["Cuota bonificada", q1, "eur"],
  ["Ahorro en cuotas al año", (q0 - q1) * 12, "eur"],
  ["Coste de los productos el primer año", K, "eur"],
  ["Ahorro total en intereses", ahorroInt, "eur"],
  ["Coste total de los productos", prod, "eur"],
  ["Coste anual máximo para que compense", ahorroInt / fac, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calcula la cuota con cada tipo de interés (sistema francés) y se compara el ahorro en cuotas durante toda la hipoteca con lo que cuestan los productos vinculados durante el mismo tiempo:</p>
<code class="formula">Ahorro en intereses = (cuota sin bonificar − cuota bonificada) × número de cuotas</code>
<code class="formula">Compensa si ahorro en intereses &gt; coste total de los productos</code>
<p>En el coste de los productos pon solo lo que pagas <strong>de más</strong>: si ya tendrías un seguro de hogar por 200 € y el del banco cuesta 350 €, el coste extra es 150 €.</p>
<h2>Ejemplo</h2>
<p>180.000 € a 30 años: al 3,2 % la cuota es de 778,44 € y al 2,4 %, de 701,90 €. Ahorras unos 918 € al año. Si los seguros te cuestan 600 € más al año y suben un 2 % anual, en 30 años pagas unos 24.300 € frente a unos 27.600 € de ahorro: compensa, pero por poco.</p>
<h2>Ten en cuenta</h2>
<ul>
<li>El seguro de vida suele encarecerse con la edad, aunque el capital pendiente baje. Si no sabes cuánto subirá, pon una subida anual prudente.</li>
<li>Muchos bancos permiten quitar bonificaciones más adelante; entonces se aplica el interés sin bonificar.</li>
<li>Domiciliar la nómina normalmente no cuesta nada: si es la única condición, casi siempre compensa.</li>
</ul>
""",
        "faq": [
            ("¿Qué productos suelen pedir para bonificar?", "Domiciliar la nómina, un seguro de hogar, un seguro de vida, una tarjeta o un plan de pensiones. Cada uno rebaja el interés unas décimas."),
            ("¿Puedo contratar los seguros fuera del banco?", "Sí, pero entonces pierdes esa bonificación. La calculadora te ayuda a ver si el ahorro en intereses compensa la diferencia de precio."),
            ("¿Y si mi hipoteca es variable?", "Pon el tipo actual (euríbor más diferencial) con y sin bonificar. El resultado es orientativo, porque el euríbor cambiará."),
        ],
        "relacionadas": ["hipoteca", "hipoteca-fija-vs-variable", "cuanto-me-queda-de-hipoteca", "euribor-revision-hipoteca"],
    },
    {
        "slug": "plazo-prestamo-segun-cuota",
        "titulo": "¿En cuánto tiempo pago un préstamo con la cuota que elijo?",
        "titulo_seo": "Plazo de un préstamo según la cuota: cuántos meses tardo en pagarlo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuántos meses tardarás en devolver un préstamo pagando la cuota que tú elijas, cuánto pagarás de intereses y cuánto será la última cuota.",
        "palabras": ["plazo prestamo segun cuota", "en cuanto tiempo pago un prestamo", "cuantos meses tardo en pagar", "numero de cuotas prestamo", "plazo segun cuota mensual", "cuanto tardo en pagar una deuda"],
        "intro": "Escribe lo que pides o lo que debes, el interés anual y la cuota que puedes pagar cada mes. Verás cuántas cuotas necesitas y cuánto pagarás en total.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo o deuda pendiente", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 6, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "cuota", "etiqueta": "Cuota que quieres pagar al mes", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, C = Number(v.cuota);
if (!(P > 0)) return "Escribe el importe del préstamo.";
if (!(C > 0)) return "Escribe la cuota mensual.";
if (C <= P * i) return "Con esa cuota no llegas a pagar ni los intereses del primer mes (" + (P * i).toLocaleString("es-ES", {maximumFractionDigits: 2}) + " €): la deuda no bajaría nunca.";
var b = P, m = 0, tot = 0, ult = 0;
while (b > 0.005 && m < 1200) { b = b * (1 + i); ult = Math.min(C, b); b -= ult; tot += ult; m++; }
var a = Math.floor(m / 12), r = m % 12;
return [
  ["Número de cuotas", m, "meses"],
  ["Plazo", a + (a === 1 ? " año" : " años") + (r ? " y " + r + (r === 1 ? " mes" : " meses") : ""), "texto"],
  ["Total que pagarás", tot, "eur"],
  ["Intereses totales", tot - P, "eur"],
  ["Última cuota", ult, "eur"],
  ["Intereses del primer mes", P * i, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada mes se suman los intereses de lo que debes y se resta la cuota. Se repite hasta que la deuda llega a cero. La última cuota suele ser algo menor, porque solo queda un resto. El número de cuotas sale también de esta fórmula del sistema francés:</p>
<code class="formula">n = −ln(1 − P × i ÷ C) ÷ ln(1 + i)</code>
<p>donde P es el importe, C la cuota e i el interés mensual (TIN ÷ 12).</p>
<h2>Ejemplo</h2>
<p>Debes 10.000 € al 6 % y pagas 300 € al mes. El interés mensual es del 0,5 %: n = −ln(1 − 50 ÷ 300) ÷ ln(1,005) ≈ 36,6. Necesitas 37 cuotas, poco más de 3 años, y pagas unos 950 € de intereses.</p>
<h2>Cómo usarla</h2>
<ul>
<li>Prueba varias cuotas: subir un poco la cuota acorta mucho el plazo cuando el interés es alto.</li>
<li>Si la cuota apenas supera los intereses del primer mes, tardarás muchísimo en pagar. Es lo que pasa con las tarjetas revolving.</li>
</ul>
""",
        "faq": [
            ("¿Por qué la última cuota es más pequeña?", "Porque el préstamo no suele acabar justo en una cuota entera. La última solo paga lo que queda."),
            ("¿Sirve para una tarjeta de crédito?", "Sí. Pon lo que debes, el TIN de la tarjeta y lo que pagas al mes. Si no hay compras nuevas, verás cuándo terminas."),
            ("¿Y si el banco me pide un plazo fijo?", "Usa la calculadora de préstamo personal con ese plazo. Esta sirve para saber el plazo cuando tú decides la cuota."),
        ],
        "relacionadas": ["prestamo-personal", "deuda-tarjeta", "plan-pagar-deudas", "interes-prestamo-segun-cuota"],
    },
    {
        "slug": "interes-prestamo-segun-cuota",
        "titulo": "¿Qué interés me cobran? Calcula el TIN y la TAE según la cuota",
        "titulo_seo": "Qué interés me cobran según la cuota: TIN y TAE de un préstamo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Descubre el TIN y la TAE reales de un préstamo a partir del importe, la cuota mensual y el número de cuotas, con la comisión de apertura si la hay.",
        "palabras": ["que interes me cobran", "calcular tin segun cuota", "interes de un prestamo segun cuota", "tae real prestamo", "calcular tipo de interes prestamo", "interes oculto financiacion"],
        "intro": "Escribe cuánto te prestan, la cuota mensual y cuántas cuotas pagas. Si te cobran comisión de apertura, añádela. Verás el interés que te están aplicando de verdad.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe que te prestan", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "cuota", "etiqueta": "Cuota mensual", "valor": 304.22, "unidad": "€", "min": 0, "paso": 1},
            {"id": "n", "etiqueta": "Número de cuotas", "valor": 36, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "com", "etiqueta": "Comisión de apertura y gastos al firmar", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var P = Number(v.imp), C = Number(v.cuota), n = Math.round(Number(v.n)), G = Number(v.com) || 0;
if (!(P > 0) || !(C > 0) || !(n >= 1)) return "Escribe el importe, la cuota y el número de cuotas.";
if (C * n < P) return "Con esas cuotas devuelves menos de lo que te prestan: revisa los datos.";
function tasa(cap) {
  if (C * n <= cap) return 0;
  var lo = 0, hi = 1;
  for (var k = 0; k < 200; k++) { var mid = (lo + hi) / 2; var pv = C * (1 - Math.pow(1 + mid, -n)) / mid; if (pv > cap) lo = mid; else hi = mid; }
  return (lo + hi) / 2;
}
var i = tasa(P), j = tasa(P - G);
if (G >= P) return "La comisión no puede ser mayor que el importe.";
return [
  ["TIN (interés nominal anual)", i * 1200, "pct"],
  ["TAE (con la comisión)", (Math.pow(1 + j, 12) - 1) * 100, "pct"],
  ["Total que pagarás en cuotas", C * n, "eur"],
  ["Intereses totales", C * n - P, "eur"],
  ["Coste total con la comisión", C * n - P + G, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un préstamo de cuota fija (sistema francés), el importe, la cuota, el número de cuotas y el interés están unidos por esta fórmula:</p>
<code class="formula">Importe = Cuota × (1 − (1 + i)<sup>−n</sup>) ÷ i</code>
<p>Como no se puede despejar el interés i directamente, la calculadora lo busca por aproximaciones sucesivas hasta que la fórmula cuadra. El TIN es i × 12. Para la TAE se repite el cálculo restando del importe la comisión de apertura (lo que recibes de verdad) y se anualiza: TAE = (1 + i)<sup>12</sup> − 1.</p>
<h2>Ejemplo</h2>
<p>Te prestan 10.000 € y pagas 36 cuotas de 304,22 €. El TIN que cuadra es del 6 %. Si además te cobraron 200 € de comisión, la TAE sube a cerca del 7,5 %.</p>
<h2>Para qué sirve</h2>
<ul>
<li>Saber el interés real de una financiación de tienda o concesionario que solo te dice la cuota.</li>
<li>Comprobar que la TAE que anuncia el banco coincide con la cuota que te ofrece.</li>
</ul>
""",
        "faq": [
            ("¿Por qué no coincide con la TAE del contrato?", "La TAE oficial puede incluir otros gastos obligatorios, como un seguro. Súmalos a la comisión para acercarte a ella."),
            ("¿Qué diferencia hay entre TIN y TAE?", "El TIN es el interés que se aplica a la deuda. La TAE incluye además las comisiones y la frecuencia de pago, así que sirve para comparar ofertas."),
            ("¿Y si la última cuota es distinta?", "La calculadora supone cuotas iguales. Si la última es muy diferente, el resultado será solo aproximado."),
        ],
        "relacionadas": ["tae", "prestamo-personal", "financiar-compra-a-plazos", "plazo-prestamo-segun-cuota"],
    },
    {
        "slug": "comparar-prestamos",
        "titulo": "Comparador de dos préstamos",
        "titulo_seo": "Comparar dos préstamos: cuota, intereses, TAE y coste total",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara dos ofertas de préstamo con su interés, plazo y comisión de apertura: cuota mensual, intereses, TAE y cuál te sale más barato.",
        "palabras": ["comparar prestamos", "comparador de prestamos", "que prestamo es mejor", "comparar dos prestamos", "comparar ofertas de financiacion", "prestamo mas barato"],
        "intro": "Escribe cuánto necesitas y las condiciones de cada oferta. Verás la cuota, la TAE y el coste total de las dos, y cuál te sale más barata.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe que necesitas", "valor": 15000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "ta", "etiqueta": "Préstamo A: interés anual (TIN)", "valor": 6.5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "pa", "etiqueta": "Préstamo A: plazo", "valor": 5, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "ca", "etiqueta": "Préstamo A: comisión de apertura", "valor": 0, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "tb", "etiqueta": "Préstamo B: interés anual (TIN)", "valor": 5.5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "pb", "etiqueta": "Préstamo B: plazo", "valor": 5, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "cb", "etiqueta": "Préstamo B: comisión de apertura", "valor": 2, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var P = Number(v.imp);
if (!(P > 0)) return "Escribe el importe que necesitas.";
function cuota(i, n) { return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
function tasa(cap, C, n) {
  if (C * n <= cap) return 0;
  var lo = 0, hi = 1;
  for (var k = 0; k < 200; k++) { var mid = (lo + hi) / 2; var pv = C * (1 - Math.pow(1 + mid, -n)) / mid; if (pv > cap) lo = mid; else hi = mid; }
  return (lo + hi) / 2;
}
function oferta(t, p, c) {
  var i = (Number(t) || 0) / 1200, n = Math.round(Number(p) * 12), com = P * (Number(c) || 0) / 100;
  var q = cuota(i, n);
  return {q: q, n: n, com: com, intereses: q * n - P, coste: q * n - P + com, tae: (Math.pow(1 + tasa(P - com, q, n), 12) - 1) * 100};
}
if (!(Number(v.pa) >= 1) || !(Number(v.pb) >= 1)) return "El plazo tiene que ser de al menos 1 año.";
var A = oferta(v.ta, v.pa, v.ca), B = oferta(v.tb, v.pb, v.cb);
var d = A.coste - B.coste, f = function (x) { return Math.abs(x).toLocaleString("es-ES", {maximumFractionDigits: 0}); };
var ver = Math.abs(d) < 0.5 ? "Cuestan lo mismo" : (d > 0 ? "B es más barato: ahorras " + f(d) + " €" : "A es más barato: ahorras " + f(d) + " €");
return [
  ["¿Cuál sale más barato?", ver, "texto"],
  ["Cuota A", A.q, "eur"],
  ["Cuota B", B.q, "eur"],
  ["TAE A", A.tae, "pct"],
  ["TAE B", B.tae, "pct"],
  ["Intereses A", A.intereses, "eur"],
  ["Intereses B", B.intereses, "eur"],
  ["Comisión A", A.com, "eur"],
  ["Comisión B", B.com, "eur"],
  ["Coste total A (intereses + comisión)", A.coste, "eur"],
  ["Coste total B (intereses + comisión)", B.coste, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada oferta se calcula la cuota con el sistema francés y se suman los intereses de todas las cuotas y la comisión de apertura. Eso es lo que te cuesta el préstamo:</p>
<code class="formula">Cuota = Importe × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<code class="formula">Coste total = cuota × n − importe + comisión</code>
<p>La TAE se obtiene buscando el interés que iguala lo que recibes de verdad (importe menos comisión) con las cuotas que pagas.</p>
<h2>Ejemplo</h2>
<p>Necesitas 15.000 € a 5 años. La oferta A es al 6,5 % sin comisión: cuota de 293,49 € y 2.609 € de intereses. La B es al 5,5 % con un 2 % de comisión (300 €): cuota de 286,52 €, 2.191 € de intereses y 2.491 € de coste total. B sale unos 118 € más barata.</p>
<h2>Ten en cuenta</h2>
<ul>
<li>Si los plazos son distintos, el más largo casi siempre tiene la cuota más baja pero más intereses.</li>
<li>Si alguna oferta exige seguros o abrir una cuenta con comisiones, suma ese coste a la comisión.</li>
</ul>
""",
        "faq": [
            ("¿Me fijo en la TAE o en el coste total?", "Con el mismo plazo, la TAE más baja es la más barata. Con plazos distintos, mira el coste total y si puedes asumir la cuota."),
            ("¿La comisión se paga aparte?", "Aquí se supone que la pagas al firmar o que te la descuentan del dinero que recibes. Por eso sube la TAE."),
            ("¿Sirve para hipotecas?", "Sí, para comparar dos ofertas de tipo fijo. Para tipo variable, el resultado es orientativo porque el euríbor cambiará."),
        ],
        "relacionadas": ["prestamo-personal", "tae", "interes-prestamo-segun-cuota", "hipoteca-bonificada-compensa"],
    },
    {
        "slug": "ampliar-plazo-hipoteca",
        "titulo": "¿Cuánto baja la cuota si amplío el plazo de la hipoteca?",
        "titulo_seo": "Ampliar el plazo de la hipoteca: nueva cuota y cuánto más pagas",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto baja la cuota al alargar el plazo de tu hipoteca y cuántos intereses de más pagarás por ello, contando los gastos de la novación.",
        "palabras": ["ampliar plazo hipoteca", "alargar hipoteca", "ampliacion plazo hipoteca cuota", "novacion hipoteca plazo", "bajar cuota hipoteca alargando", "cuanto baja la cuota si alargo la hipoteca"],
        "intro": "Escribe lo que te queda por pagar, el interés y los años que quedan. Después, los años que tendrías si amplías el plazo. Verás la nueva cuota y cuánto te cuesta ese alivio.",
        "campos": [
            {"id": "pend", "etiqueta": "Capital pendiente", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "quedan", "etiqueta": "Años que quedan ahora", "valor": 20, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "nuevo", "etiqueta": "Años que quedarían al ampliar", "valor": 30, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "gastos", "etiqueta": "Gastos de la ampliación (notaría, registro, comisión)", "valor": 600, "unidad": "€", "min": 0, "paso": 50},
        ],
        "calculo": r"""
var P = Number(v.pend), i = (Number(v.tin) || 0) / 1200, n0 = Math.round(Number(v.quedan) * 12), n1 = Math.round(Number(v.nuevo) * 12), G = Number(v.gastos) || 0;
if (!(P > 0)) return "Escribe el capital pendiente.";
if (!(n0 >= 1) || !(n1 >= 1)) return "Escribe los años.";
if (n1 <= n0) return "El plazo nuevo tiene que ser mayor que el actual para ampliar.";
function cuota(n) { return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var q0 = cuota(n0), q1 = cuota(n1), I0 = q0 * n0 - P, I1 = q1 * n1 - P;
return [
  ["Cuota actual", q0, "eur"],
  ["Cuota con el plazo ampliado", q1, "eur"],
  ["Lo que baja la cuota al mes", q0 - q1, "eur"],
  ["Intereses que te quedan ahora", I0, "eur"],
  ["Intereses con el plazo ampliado", I1, "eur"],
  ["Coste extra de ampliar (intereses + gastos)", I1 - I0 + G, "eur"],
  ["Coste extra por cada euro que baja la cuota", (I1 - I0 + G) / ((q0 - q1) * n0), "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calcula la cuota de lo que te queda por pagar con los años actuales y con los nuevos, con la fórmula del sistema francés:</p>
<code class="formula">Cuota = Pendiente × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>Los intereses que te quedan son la suma de todas las cuotas menos el capital pendiente. La diferencia entre las dos opciones, más los gastos de la novación, es lo que te cuesta ampliar.</p>
<p>La última línea dice cuántos euros extra pagas por cada euro de alivio en la cuota durante los años que te quedaban: si sale 0,8, cada euro que te ahorras ahora te cuesta 0,80 € más adelante.</p>
<h2>Ejemplo</h2>
<p>Te quedan 150.000 € a 20 años al 3 %: la cuota es de 831,90 €. Si amplías a 30 años, baja a 632,41 €, casi 200 € menos al mes. A cambio, pagas unos 27.900 € más de intereses.</p>
<h2>Antes de ampliar</h2>
<ul>
<li>Pregunta al banco si la novación tiene comisión y quién paga notaría y registro.</li>
<li>Muchos bancos limitan la edad al final del préstamo (por ejemplo, 75 años).</li>
<li>Si después te sobra dinero, puedes amortizar para recuperar parte de esos intereses.</li>
</ul>
""",
        "faq": [
            ("¿Ampliar el plazo baja el interés?", "No. El interés es el mismo; lo que cambia es que devuelves el capital más despacio y por eso pagas intereses durante más años."),
            ("¿Cuánto cuesta ampliar el plazo?", "Es una novación del préstamo: suele haber gastos de notaría y registro y, según el contrato, una comisión. Pide el detalle al banco y ponlo en gastos."),
            ("¿Es mejor ampliar o reunificar deudas?", "Si solo tienes la hipoteca, ampliar es más sencillo. Si tienes otras deudas caras, mira también la calculadora de reunificar deudas."),
        ],
        "relacionadas": ["cuota-hipoteca-por-plazo", "cuanto-me-queda-de-hipoteca", "hipoteca", "reunificar-deudas"],
    },
    {
        "slug": "comision-amortizacion-anticipada",
        "titulo": "Comisión por amortización anticipada de la hipoteca",
        "titulo_seo": "Comisión por amortizar la hipoteca: límites legales y cuánto pagas",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la comisión máxima por amortizar o cancelar tu hipoteca antes de tiempo según los límites legales de la Ley 5/2019 para tipo fijo y variable.",
        "palabras": ["comision amortizacion anticipada", "comision cancelacion hipoteca", "compensacion reembolso anticipado", "cuanto cobra el banco por amortizar", "comision amortizar hipoteca fija", "ley 5/2019 comision"],
        "intro": "Elige el tipo de hipoteca, los años que han pasado desde que la firmaste y cuánto vas a adelantar. Si tu contrato fija una comisión más baja, escríbela.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de hipoteca", "tipo": "opciones", "valor": "fijo", "opciones": [("fijo", "Tipo fijo"), ("var3", "Tipo variable (límite de 3 años)"), ("var5", "Tipo variable (límite de 5 años)"), ("nov", "Variable pasada a fijo por novación o subrogación")]},
            {"id": "anios", "etiqueta": "Años desde la firma", "valor": 4, "unidad": "años", "min": 0, "paso": 0.5},
            {"id": "imp", "etiqueta": "Dinero que vas a amortizar", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "pact", "etiqueta": "Comisión de tu contrato (opcional)", "valor": "", "unidad": "%", "min": 0, "paso": 0.05},
        ],
        "calculo": r"""
var t = v.tipo, a = Number(v.anios), A = Number(v.imp);
if (!(a >= 0)) return "Escribe los años desde la firma.";
if (!(A > 0)) return "Escribe cuánto vas a amortizar.";
var lim, tramo;
if (t === "fijo") { lim = a < 10 ? 2 : 1.5; tramo = a < 10 ? "2 % en los 10 primeros años" : "1,5 % a partir del año 10"; }
else if (t === "var3") { lim = a < 3 ? 0.25 : 0; tramo = a < 3 ? "0,25 % en los 3 primeros años" : "0 % pasados los 3 primeros años"; }
else if (t === "var5") { lim = a < 5 ? 0.15 : 0; tramo = a < 5 ? "0,15 % en los 5 primeros años" : "0 % pasados los 5 primeros años"; }
else { lim = a < 3 ? 0.05 : 0; tramo = a < 3 ? "0,05 % en los 3 primeros años tras el cambio" : "0 % pasados 3 años desde el cambio"; }
var p = v.pact === "" || v.pact === null || v.pact === undefined ? NaN : Number(v.pact);
var apl = isFinite(p) ? Math.min(p, lim) : lim;
return [
  ["Comisión máxima", A * apl / 100, "eur"],
  ["Porcentaje que se aplica", apl, "pct"],
  ["Límite legal en tu caso", tramo, "texto"],
  ["Lo que pagas en total (amortización + comisión)", A * (1 + apl / 100), "eur"],
];
""",
        "explicacion": """
<h2>Límites legales</h2>
<p>Para las hipotecas sobre vivienda firmadas (o subrogadas o novadas) desde el 16 de junio de 2019, la Ley 5/2019 de contratos de crédito inmobiliario (artículo 23) limita lo que el banco puede cobrar por amortizar antes de tiempo, total o parcialmente. Según el Banco de España, los límites son:</p>
<ul>
<li><strong>Tipo fijo:</strong> 2 % de lo amortizado durante los 10 primeros años y 1,5 % después.</li>
<li><strong>Tipo variable:</strong> el contrato elige una de dos opciones: 0,25 % durante los 3 primeros años o 0,15 % durante los 5 primeros años. Después, 0 %.</li>
<li><strong>Cambio de variable a fijo</strong> por novación o subrogación: 0,05 % durante los 3 primeros años. Después, 0 %.</li>
</ul>
<p>Además, la compensación nunca puede superar la pérdida financiera real que sufre el banco. Si tu contrato fija un porcentaje más bajo, se aplica el del contrato.</p>
<code class="formula">Comisión = dinero amortizado × porcentaje aplicable</code>
<h2>Ejemplo</h2>
<p>Hipoteca fija firmada hace 4 años: amortizas 20.000 €. Como estás dentro de los 10 primeros años, la comisión máxima es el 2 %: 400 €.</p>
<p>Fuente: Ley 5/2019, de 15 de marzo, reguladora de los contratos de crédito inmobiliario (BOE), y Portal del Cliente Bancario del Banco de España, consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Y si mi hipoteca es anterior a junio de 2019?", "Se aplica lo que diga tu contrato con los límites de la ley anterior (Ley 41/2007). Esta calculadora no cubre esos casos: revisa tu escritura."),
            ("¿Cómo sé qué opción de tipo variable tengo?", "Lo dice la escritura y la Ficha Europea de Información Normalizada (FEIN): busca «compensación por reembolso anticipado»."),
            ("¿Compensa amortizar pagando comisión?", "Casi siempre, si el interés de la hipoteca es alto. Compara la comisión con el ahorro en intereses de la calculadora de amortización anticipada."),
        ],
        "relacionadas": ["amortizacion-anticipada", "cuanto-me-queda-de-hipoteca", "hipoteca-fija-vs-variable", "hipoteca"],
    },
    {
        "slug": "hipoteca-mixta",
        "titulo": "Calculadora de hipoteca mixta",
        "titulo_seo": "Hipoteca mixta: cuota en el tramo fijo y en el variable",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de una hipoteca mixta en los años a tipo fijo y después con euríbor más diferencial, y cuánto pagarás de intereses en total.",
        "palabras": ["hipoteca mixta", "calculadora hipoteca mixta", "cuota hipoteca mixta", "hipoteca mixta tramo fijo variable", "simulador hipoteca mixta", "hipoteca mixta euribor"],
        "intro": "Escribe el importe y el plazo, cuántos años tiene el tramo fijo y su interés, y el euríbor que esperas para después junto con tu diferencial.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la hipoteca", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "plazo", "etiqueta": "Plazo total", "valor": 30, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "af", "etiqueta": "Años a tipo fijo", "valor": 10, "unidad": "años", "min": 0, "max": 50, "paso": 1},
            {"id": "tf", "etiqueta": "Interés del tramo fijo (TIN)", "valor": 2.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "eur", "etiqueta": "Euríbor que esperas en el tramo variable", "valor": 2.5, "unidad": "%", "min": -1, "paso": 0.05},
            {"id": "dif", "etiqueta": "Diferencial del tramo variable", "valor": 0.8, "unidad": "%", "min": 0, "paso": 0.05},
        ],
        "calculo": r"""
var P = Number(v.imp), n = Math.round(Number(v.plazo) * 12), nf = Math.round(Number(v.af) * 12);
var a = (Number(v.tf) || 0) / 1200, b = ((Number(v.eur) || 0) + (Number(v.dif) || 0)) / 1200;
if (!(P > 0)) return "Escribe el importe de la hipoteca.";
if (!(n >= 12)) return "El plazo tiene que ser de al menos 1 año.";
if (!(nf >= 1) || nf >= n) return "Los años a tipo fijo tienen que ser más de 0 y menos que el plazo total.";
function cuota(cap, i, m) { return i === 0 ? cap / m : cap * i / (1 - Math.pow(1 + i, -m)); }
var q1 = cuota(P, a, n);
var pend = a === 0 ? P - q1 * nf : P * Math.pow(1 + a, nf) - q1 * (Math.pow(1 + a, nf) - 1) / a;
var q2 = cuota(pend, b, n - nf);
var tot = q1 * nf + q2 * (n - nf);
return [
  ["Cuota en el tramo fijo", q1, "eur"],
  ["Cuota en el tramo variable", q2, "eur"],
  ["Diferencia de cuota al pasar a variable", q2 - q1, "eur"],
  ["Capital pendiente al acabar el tramo fijo", pend, "eur"],
  ["Interés del tramo variable", (b * 1200), "pct"],
  ["Intereses totales", tot - P, "eur"],
  ["Total que pagarás", tot, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Durante el tramo fijo, la cuota se calcula como si toda la hipoteca fuera a ese interés, con el sistema francés:</p>
<code class="formula">Cuota fija = Importe × i<sub>f</sub> ÷ (1 − (1 + i<sub>f</sub>)<sup>−n</sup>)</code>
<p>Al acabar el tramo fijo, se calcula lo que queda por pagar y la cuota se recalcula para los años restantes con el interés variable (euríbor + diferencial):</p>
<code class="formula">Cuota variable = Pendiente × i<sub>v</sub> ÷ (1 − (1 + i<sub>v</sub>)<sup>−(n − n<sub>f</sub>)</sup>)</code>
<h2>Ejemplo</h2>
<p>200.000 € a 30 años, 10 años al 2,5 % y después euríbor del 2,5 % + 0,8 %. La cuota del tramo fijo es de 790,24 €. Al cabo de 10 años quedan unos 149.100 € y, con un 3,3 %, la cuota sube a unos 850 €.</p>
<h2>Ten en cuenta</h2>
<ul>
<li>Nadie sabe qué euríbor habrá dentro de 10 años: prueba un escenario bajo y uno alto.</li>
<li>En el tramo variable la cuota se revisa cada 6 o 12 meses. Aquí se supone un euríbor constante.</li>
</ul>
""",
        "faq": [
            ("¿Qué es una hipoteca mixta?", "Una hipoteca con un interés fijo los primeros años (normalmente de 5 a 15) y variable el resto, con el euríbor más un diferencial."),
            ("¿Me interesa una mixta o una fija?", "La mixta suele tener un fijo inicial más bajo, pero después dependes del euríbor. Compara las dos con el mismo plazo y varios euríbor."),
            ("¿Puedo amortizar durante el tramo fijo?", "Sí, pero la comisión por amortizar en ese tramo puede ser la de tipo fijo. Revisa tu contrato."),
        ],
        "relacionadas": ["hipoteca-fija-vs-variable", "euribor-revision-hipoteca", "hipoteca", "comision-amortizacion-anticipada"],
    },
    {
        "slug": "cambiar-hipoteca-de-banco",
        "titulo": "¿Compensa cambiar la hipoteca de banco?",
        "titulo_seo": "Cambiar la hipoteca de banco (subrogación): ¿compensa?",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto ahorras al llevar tu hipoteca a otro banco con un interés más bajo, restando los gastos del cambio, y en cuántos meses los recuperas.",
        "palabras": ["cambiar hipoteca de banco", "subrogacion hipoteca compensa", "mejorar hipoteca otro banco", "subrogacion acreedor", "cambiar hipoteca ahorro", "llevar hipoteca a otro banco"],
        "intro": "Escribe lo que te queda por pagar, los años que faltan, tu interés actual, el que te ofrece el otro banco y lo que te costaría el cambio.",
        "campos": [
            {"id": "pend", "etiqueta": "Capital pendiente", "valor": 140000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "anios", "etiqueta": "Años que quedan", "valor": 22, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "t0", "etiqueta": "Interés actual (TIN)", "valor": 3.6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "t1", "etiqueta": "Interés del banco nuevo (TIN)", "valor": 2.6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "gastos", "etiqueta": "Gastos del cambio (comisión, tasación, notaría…)", "valor": 1500, "unidad": "€", "min": 0, "paso": 50},
        ],
        "calculo": r"""
var P = Number(v.pend), n = Math.round(Number(v.anios) * 12), a = (Number(v.t0) || 0) / 1200, b = (Number(v.t1) || 0) / 1200, G = Number(v.gastos) || 0;
if (!(P > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe los años que quedan.";
function cuota(i) { return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var q0 = cuota(a), q1 = cuota(b), ah = (q0 - q1) * n, neto = ah - G;
var f = function (x) { return Math.abs(x).toLocaleString("es-ES", {maximumFractionDigits: 0}); };
var r = [
  ["¿Compensa?", neto > 0 ? "Sí: ahorras " + f(neto) + " € netos" : "No: pierdes " + f(neto) + " €", "texto"],
  ["Cuota actual", q0, "eur"],
  ["Cuota en el banco nuevo", q1, "eur"],
  ["Ahorro al mes", q0 - q1, "eur"],
  ["Ahorro total en intereses", ah, "eur"],
  ["Gastos del cambio", G, "eur"],
];
if (q0 > q1) r.push(["Meses para recuperar los gastos", Math.ceil(G / (q0 - q1)), "meses"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calcula la cuota de lo que te queda por pagar con tu interés y con el del banco nuevo, para los mismos años (sistema francés). La diferencia de cuota por el número de cuotas es lo que ahorras en intereses; a eso se le restan los gastos del cambio.</p>
<code class="formula">Ahorro neto = (cuota actual − cuota nueva) × meses que quedan − gastos</code>
<code class="formula">Meses para recuperar = gastos ÷ ahorro al mes</code>
<h2>Ejemplo</h2>
<p>Te quedan 140.000 € a 22 años al 3,6 % (cuota de unos 768 €). Otro banco te ofrece un 2,6 % (unos 697 €). Ahorras unos 72 € al mes, casi 19.000 € en total. Con 1.500 € de gastos, los recuperas en unos 21 meses.</p>
<h2>Qué gastos hay</h2>
<ul>
<li>La compensación por reembolso anticipado que cobre tu banco actual, con los límites legales (mira la calculadora de comisión por amortización anticipada).</li>
<li>Tasación y, según el caso, notaría y registro. En hipotecas firmadas desde junio de 2019, buena parte de los gastos de formalización los paga el banco.</li>
<li>Seguros o productos vinculados que te pida el banco nuevo: si cuestan más que los actuales, súmalos a los gastos.</li>
</ul>
""",
        "faq": [
            ("¿Qué es la subrogación de acreedor?", "Llevar tu hipoteca a otro banco que mejora las condiciones. Tu banco actual tiene la opción de igualar la oferta antes de que te vayas."),
            ("¿Merece la pena por pocas décimas?", "Depende de lo que debas y de los años que quedan. Con poco capital pendiente o pocos años, los gastos pueden comerse el ahorro."),
            ("¿Y si el banco nuevo me obliga a contratar seguros?", "Suma su coste extra durante los años que quedan a los gastos, o usa la calculadora de hipoteca bonificada."),
        ],
        "relacionadas": ["comision-amortizacion-anticipada", "hipoteca-bonificada-compensa", "cuanto-me-queda-de-hipoteca", "hipoteca-fija-vs-variable"],
    },
    {
        "slug": "prestamo-americano",
        "titulo": "Calculadora de préstamo americano",
        "titulo_seo": "Préstamo americano: cuota de solo intereses y pago final del capital",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula un préstamo americano, en el que pagas solo intereses y devuelves todo el capital al final, y compáralo con un préstamo francés de cuota fija.",
        "palabras": ["prestamo americano", "sistema americano amortizacion", "prestamo solo intereses", "prestamo bullet", "amortizacion americana", "hipoteca solo intereses"],
        "intro": "Escribe el importe, el interés y el plazo. Verás la cuota de intereses, el pago final y cuánto tendrías que ahorrar cada mes para devolver el capital.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 50000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "anios", "etiqueta": "Plazo", "valor": 5, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "rent", "etiqueta": "Rentabilidad de lo que ahorras para devolverlo", "valor": 2, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), r = (Number(v.rent) || 0) / 1200;
if (!(P > 0)) return "Escribe el importe del préstamo.";
if (!(n >= 1)) return "Escribe el plazo.";
var qi = P * i, Ia = qi * n;
var qf = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)), If = qf * n - P;
var ah = r === 0 ? P / n : P * r / (Math.pow(1 + r, n) - 1);
return [
  ["Cuota mensual (solo intereses)", qi, "eur"],
  ["Pago final (capital + última cuota)", P + qi, "eur"],
  ["Intereses totales (americano)", Ia, "eur"],
  ["Cuota del mismo préstamo francés", qf, "eur"],
  ["Intereses totales (francés)", If, "eur"],
  ["Intereses de más con el americano", Ia - If, "eur"],
  ["Ahorro al mes para reunir el capital", ah, "eur"],
  ["Cuota más ahorro al mes", qi + ah, "eur"],
];
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>En un préstamo americano no devuelves capital durante el plazo: cada mes pagas solo los intereses y, al final, devuelves todo el importe de golpe.</p>
<code class="formula">Cuota = Importe × TIN ÷ 12</code>
<code class="formula">Intereses totales = Importe × TIN ÷ 12 × meses</code>
<p>Para devolver el capital al final, lo normal es ir apartando dinero. La cantidad mensual necesaria, si ese ahorro rinde una rentabilidad r mensual, es:</p>
<code class="formula">Ahorro al mes = Importe × r ÷ ((1 + r)<sup>n</sup> − 1)</code>
<h2>Ejemplo</h2>
<p>50.000 € al 5 % a 5 años: pagas 208,33 € al mes de intereses y 50.208,33 € el último mes. En total, 12.500 € de intereses, frente a unos 6.613 € con un préstamo francés de cuota fija (943,56 € al mes).</p>
<h2>Cuándo se usa</h2>
<ul>
<li>Préstamos puente, financiación de empresas o inversores que esperan un ingreso grande al final (vender un piso, cobrar un proyecto).</li>
<li>Siempre pagas más intereses que con un francés, porque debes todo el capital durante todo el plazo.</li>
</ul>
""",
        "faq": [
            ("¿Por qué se paga más intereses?", "Porque la deuda no baja nunca hasta el final. En un préstamo francés, cada cuota devuelve algo de capital y los intereses van bajando."),
            ("¿Qué pasa si no tengo el dinero al final?", "Es el gran riesgo: tendrías que refinanciar o vender lo que compraste. Por eso conviene ahorrar el capital mes a mes."),
            ("¿Es lo mismo que un préstamo con carencia?", "Se parece: en la carencia de capital también pagas solo intereses, pero solo unos meses, y después empiezas a devolver capital."),
        ],
        "relacionadas": ["prestamo-personal", "hipoteca-carencia", "prestamo-cuota-capital-constante", "cuadro-amortizacion-prestamo"],
    },
    {
        "slug": "financiacion-cuota-final-coche",
        "titulo": "Financiación de coche con cuota final",
        "titulo_seo": "Coche con cuota final (valor futuro garantizado): cuota y coste real",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de un coche financiado con cuota final o valor futuro garantizado, cuánto pagas en total y la TAE real de la financiación.",
        "palabras": ["cuota final coche", "valor futuro garantizado", "financiacion coche cuota final", "multiopcion coche", "pcp coche", "ultima cuota coche"],
        "intro": "Escribe el precio al contado, la entrada, el interés, los meses y la cuota final que te proponen. Verás la cuota mensual, el coste total y la TAE.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del coche al contado", "valor": 25000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "ent", "etiqueta": "Entrada", "valor": 4000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 7.5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "n", "etiqueta": "Número de cuotas", "valor": 36, "unidad": "meses", "min": 1, "max": 120, "paso": 1},
            {"id": "vf", "etiqueta": "Cuota final (valor futuro garantizado)", "valor": 11000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "com", "etiqueta": "Comisión de apertura", "valor": 3, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var P = Number(v.precio) - (Number(v.ent) || 0), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.n)), F = Number(v.vf) || 0;
var G = P * (Number(v.com) || 0) / 100;
if (!(P > 0)) return "La entrada cubre todo el precio: no necesitas financiación.";
if (!(n >= 1)) return "Escribe el número de cuotas.";
if (F >= P) return "La cuota final no puede ser igual o mayor que lo que financias.";
var d = Math.pow(1 + i, -n);
var q = i === 0 ? (P - F) / n : (P - F * d) * i / (1 - d);
var qs = i === 0 ? P / n : P * i / (1 - d);
var tot = (Number(v.ent) || 0) + q * n + F + G;
function vp(j) { return j === 0 ? q * n + F : q * (1 - Math.pow(1 + j, -n)) / j + F * Math.pow(1 + j, -n); }
var lo = 0, hi = 1, cap = P - G;
if (vp(0) <= cap) { lo = hi = 0; } else { for (var k = 0; k < 200; k++) { var m = (lo + hi) / 2; if (vp(m) > cap) lo = m; else hi = m; } }
return [
  ["Cuota mensual", q, "eur"],
  ["Cuota final", F, "eur"],
  ["Cuota sin cuota final (préstamo normal)", qs, "eur"],
  ["Total pagado si te quedas el coche", tot, "eur"],
  ["Coste de la financiación (intereses + comisión)", tot - Number(v.precio), "eur"],
  ["Intereses", q * n + F - P, "eur"],
  ["TAE", (Math.pow(1 + (lo + hi) / 2, 12) - 1) * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En la financiación con cuota final (también llamada multiopción o valor futuro garantizado), una parte del préstamo se deja para el final. Durante el plazo solo devuelves la diferencia, pero pagas intereses de todo:</p>
<code class="formula">Cuota = (Financiado − Cuota final × (1 + i)<sup>−n</sup>) × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>La TAE es el interés que iguala lo que recibes (lo financiado menos la comisión) con todas las cuotas y la cuota final.</p>
<h2>Ejemplo</h2>
<p>Coche de 25.000 € con 4.000 € de entrada: financias 21.000 € al 7,5 % en 36 cuotas con una cuota final de 11.000 €. La cuota mensual es de unos 380 €, frente a unos 653 € de un préstamo normal. Si te quedas el coche, pagas en total unos 29.300 €, más de 4.300 € por encima del precio al contado.</p>
<h2>Al final del plazo puedes</h2>
<ul>
<li>Pagar la cuota final y quedarte el coche (o refinanciarla, con más intereses).</li>
<li>Devolver el coche, si cumple los kilómetros y el estado pactados, y no pagar la cuota final.</li>
<li>Cambiarlo por otro coche y usar su valor para la cuota final.</li>
</ul>
""",
        "faq": [
            ("¿Por qué la cuota es tan baja?", "Porque una parte grande del préstamo se aplaza al final. Sigues pagando intereses por esa parte durante todo el plazo."),
            ("¿Qué pasa si me paso de kilómetros?", "Si devuelves el coche, suelen cobrar una penalización por kilómetro extra o por daños. Revisa el contrato antes de firmar."),
            ("¿Compensa frente a un préstamo normal?", "Si te vas a quedar el coche, casi siempre pagas más intereses. Compensa si piensas cambiar de coche al final del plazo."),
        ],
        "relacionadas": ["cuota-prestamo-coche", "financiar-compra-a-plazos", "tae", "cuota-leasing"],
    },
    {
        "slug": "cuota-leasing",
        "titulo": "Calculadora de cuota de leasing",
        "titulo_seo": "Cuota de leasing: cuota mensual con IVA, valor residual e intereses",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota mensual de un leasing de coche, maquinaria o equipos, con el valor residual de la opción de compra, el IVA y los intereses totales.",
        "palabras": ["cuota leasing", "calculadora leasing", "leasing coche empresa", "valor residual leasing", "leasing autonomo", "arrendamiento financiero cuota"],
        "intro": "Escribe el precio sin IVA del bien, el interés, los meses y el valor residual de la opción de compra. Verás la cuota con y sin IVA y lo que pagarás en total.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del bien sin IVA", "valor": 30000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 6, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "n", "etiqueta": "Número de cuotas", "valor": 48, "unidad": "meses", "min": 1, "max": 120, "paso": 1},
            {"id": "vr", "etiqueta": "Valor residual (opción de compra)", "valor": 2, "unidad": "% del precio", "min": 0, "max": 100, "paso": 0.5},
            {"id": "pago", "etiqueta": "Las cuotas se pagan", "tipo": "opciones", "valor": "ant", "opciones": [("ant", "Al principio de cada mes (lo habitual)"), ("pos", "Al final de cada mes")]},
            {"id": "iva", "etiqueta": "IVA", "valor": 21, "unidad": "%", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.precio), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.n)), VR = P * (Number(v.vr) || 0) / 100, t = (Number(v.iva) || 0) / 100;
if (!(P > 0)) return "Escribe el precio del bien.";
if (!(n >= 1)) return "Escribe el número de cuotas.";
if (VR >= P) return "El valor residual tiene que ser menor que el precio.";
var d = Math.pow(1 + i, -n);
var q = i === 0 ? (P - VR) / n : (P - VR * d) * i / (1 - d);
if (v.pago === "ant") q = q / (1 + i);
var tot = q * n + VR;
return [
  ["Cuota sin IVA", q, "eur"],
  ["IVA de cada cuota", q * t, "eur"],
  ["Cuota con IVA", q * (1 + t), "eur"],
  ["Valor residual (sin IVA)", VR, "eur"],
  ["Intereses totales", tot - P, "eur"],
  ["Total pagado sin IVA (cuotas + residual)", tot, "eur"],
  ["Total pagado con IVA", tot * (1 + t), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El leasing es un alquiler con opción de compra: pagas cuotas durante el plazo y al final puedes quedarte el bien pagando el valor residual. La cuota devuelve el precio menos el valor residual, más los intereses de todo:</p>
<code class="formula">Cuota = (Precio − Residual × (1 + i)<sup>−n</sup>) × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>Si las cuotas se pagan al principio de cada mes, como es habitual en el leasing, la cuota se divide entre (1 + i). A cada cuota y al valor residual se les suma el IVA.</p>
<h2>Ejemplo</h2>
<p>Una furgoneta de 30.000 € sin IVA al 6 % en 48 cuotas, con un valor residual del 2 % (600 €) y cuotas al principio de mes. La cuota sin IVA es de unos 690 € y con el 21 % de IVA, de unos 835 €.</p>
<h2>Ten en cuenta</h2>
<ul>
<li>El tipo general del IVA en España es el 21 % (Ley 37/1992 del IVA, artículo 90). Si el bien tiene otro tipo, cámbialo.</li>
<li>Las empresas y autónomos pueden deducir el IVA y gastos del leasing si el bien se usa en la actividad; consulta los límites con tu asesor o en la Agencia Tributaria.</li>
</ul>
""",
        "faq": [
            ("¿Qué diferencia hay entre leasing y renting?", "En el leasing al final puedes comprar el bien por el valor residual y los gastos de mantenimiento son tuyos. En el renting no hay opción de compra y la cuota suele incluir seguro y mantenimiento."),
            ("¿Qué es el valor residual?", "Lo que pagas al final si quieres quedarte el bien. Suele ser igual a una cuota o un porcentaje pequeño del precio."),
            ("¿Por qué se paga al principio de mes?", "Es lo habitual en el leasing: la primera cuota se paga al firmar. Eso hace la cuota algo más baja que si se pagara al final de mes."),
        ],
        "relacionadas": ["financiacion-cuota-final-coche", "cuota-prestamo-coche", "renting-o-comprar-coche", "tae"],
    },
    {
        "slug": "intereses-poliza-credito",
        "titulo": "Intereses de una póliza de crédito",
        "titulo_seo": "Póliza o línea de crédito: intereses, comisión de no disponibilidad y coste real",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula lo que cuesta una póliza o línea de crédito: intereses por lo dispuesto, comisión por lo no dispuesto, comisión de apertura y coste real anual.",
        "palabras": ["poliza de credito intereses", "linea de credito calculadora", "comision de no disponibilidad", "coste poliza de credito", "intereses cuenta de credito", "credito empresa autonomo"],
        "intro": "Escribe el límite de la póliza, lo que tienes dispuesto de media, el interés y las comisiones. Verás lo que pagas en cada liquidación y en un año.",
        "campos": [
            {"id": "lim", "etiqueta": "Límite de la póliza", "valor": 30000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "disp", "etiqueta": "Saldo medio dispuesto", "valor": 12000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés anual por lo dispuesto (TIN)", "valor": 7, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "nd", "etiqueta": "Comisión anual por lo no dispuesto", "valor": 0.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "ap", "etiqueta": "Comisión de apertura o renovación (al año)", "valor": 1, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "per", "etiqueta": "Liquidación", "tipo": "opciones", "valor": 3, "opciones": [(1, "Mensual"), (3, "Trimestral"), (6, "Semestral"), (12, "Anual")]},
        ],
        "calculo": r"""
var L = Number(v.lim), D = Number(v.disp), t = (Number(v.tin) || 0) / 100, c = (Number(v.nd) || 0) / 100, a = (Number(v.ap) || 0) / 100, m = Number(v.per) || 3;
if (!(L > 0)) return "Escribe el límite de la póliza.";
if (!(D >= 0) || D > L) return "El saldo dispuesto tiene que estar entre 0 y el límite.";
var I = D * t, ND = (L - D) * c, AP = L * a, T = I + ND + AP;
var r = [
  ["Intereses por liquidación", I * m / 12, "eur"],
  ["Comisión de no disponibilidad por liquidación", ND * m / 12, "eur"],
  ["Intereses al año", I, "eur"],
  ["Comisión de no disponibilidad al año", ND, "eur"],
  ["Comisión de apertura al año", AP, "eur"],
  ["Coste total al año", T, "eur"],
];
if (D > 0) r.push(["Coste real sobre lo dispuesto", T / D * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una póliza de crédito el banco te deja disponer de dinero hasta un límite. Pagas intereses solo por lo que usas y, normalmente, una pequeña comisión por lo que no usas:</p>
<code class="formula">Intereses = saldo medio dispuesto × TIN × meses ÷ 12</code>
<code class="formula">No disponibilidad = (límite − saldo medio dispuesto) × comisión × meses ÷ 12</code>
<p>A eso se suma la comisión de apertura o de renovación, que se cobra sobre el límite cada vez que se firma o renueva (normalmente cada año). El coste real divide todo lo que pagas en un año entre lo que has usado de media.</p>
<h2>Ejemplo</h2>
<p>Póliza de 30.000 € con 12.000 € dispuestos de media al 7 %: 840 € de intereses al año. La no disponibilidad del 0,5 % sobre 18.000 € suma 90 € y la apertura del 1 %, 300 €. En total, 1.230 € al año: un 10,25 % sobre lo que has usado.</p>
<h2>Ten en cuenta</h2>
<ul>
<li>Si te pasas del límite, el banco cobra intereses y comisiones por excedido, mucho más caros.</li>
<li>Si usas poco la póliza, la comisión de apertura pesa mucho: quizá te baste un límite más bajo.</li>
</ul>
""",
        "faq": [
            ("¿Qué diferencia hay entre una póliza de crédito y un préstamo?", "En el préstamo recibes todo el dinero de golpe y pagas intereses por todo. En la póliza dispones de lo que necesitas y pagas intereses solo por eso."),
            ("¿Qué es el saldo medio dispuesto?", "La media de lo que has usado cada día durante el periodo. Si usaste 20.000 € la mitad del trimestre y nada el resto, el saldo medio es 10.000 €."),
            ("¿Los intereses de la póliza son gasto deducible?", "Para empresas y autónomos, los intereses de financiar la actividad suelen ser gasto deducible. Consulta tu caso con tu asesor."),
        ],
        "relacionadas": ["prestamo-personal", "comparar-prestamos", "interes-simple", "tae"],
    },
    {
        "slug": "porcentaje-financiacion-hipoteca",
        "titulo": "¿Qué porcentaje me financia el banco? (LTV)",
        "titulo_seo": "Porcentaje de financiación de la hipoteca (LTV) y ahorro necesario",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula qué porcentaje del precio y de la tasación supone tu hipoteca (LTV), si supera el 80 % que suelen financiar los bancos y cuánto ahorro necesitas.",
        "palabras": ["porcentaje financiacion hipoteca", "ltv hipoteca", "loan to value", "hipoteca 80 por ciento", "cuanto financia el banco", "financiacion valor de tasacion"],
        "intro": "Escribe el precio de compra, el valor de tasación, lo que quieres pedir y los gastos de la compra. Verás el porcentaje que te financian y cuánto tienes que poner tú.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de compra", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tas", "etiqueta": "Valor de tasación", "valor": 210000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "hip", "etiqueta": "Hipoteca que quieres pedir", "valor": 170000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "gastos", "etiqueta": "Gastos e impuestos de la compra", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
        ],
        "calculo": r"""
var P = Number(v.precio), T = Number(v.tas), H = Number(v.hip), G = Number(v.gastos) || 0;
if (!(P > 0) || !(T > 0)) return "Escribe el precio y el valor de tasación.";
if (!(H >= 0)) return "Escribe la hipoteca que quieres pedir.";
var M = Math.min(P, T), ltv = H / M * 100;
var ver = ltv <= 80 ? "Dentro del 80 % habitual" : (ltv <= 100 ? "Por encima del 80 %: pocos bancos lo financian" : "Por encima del 100 %: muy difícil de conseguir");
return [
  ["Financiación sobre el valor menor (LTV)", ltv, "pct"],
  ["Veredicto", ver, "texto"],
  ["Financiación sobre el precio", H / P * 100, "pct"],
  ["Financiación sobre la tasación", H / T * 100, "pct"],
  ["Hipoteca máxima al 80 %", 0.8 * M, "eur"],
  ["Ahorro que necesitas con tu hipoteca", Math.max(0, P + G - H), "eur"],
  ["Ahorro que necesitas con una hipoteca del 80 %", P + G - 0.8 * M, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El LTV (del inglés <em>loan to value</em>) es el porcentaje que representa la hipoteca sobre el valor de la vivienda. Los bancos suelen tomar el valor más bajo entre el precio de compra y la tasación:</p>
<code class="formula">LTV = hipoteca ÷ mínimo(precio, tasación) × 100</code>
<p>El ahorro que necesitas es todo lo que no cubre la hipoteca: el resto del precio más los gastos e impuestos de la compra.</p>
<code class="formula">Ahorro = precio + gastos − hipoteca</code>
<h2>Ejemplo</h2>
<p>Compras por 200.000 € un piso tasado en 210.000 € y pides 170.000 €. El valor menor es el precio, así que el LTV es del 85 %. Con una hipoteca del 80 % (160.000 €), necesitarías 60.000 € de ahorro contando 20.000 € de gastos.</p>
<h2>El 80 %</h2>
<ul>
<li>Para vivienda habitual, la mayoría de bancos financia hasta el 80 % del valor menor; para segunda vivienda, suele ser menos (60–70 %).</li>
<li>Financiar más del 80 % es posible en algunos casos: jóvenes con aval público, perfiles muy solventes o pisos del propio banco.</li>
<li>Los gastos e impuestos de la compra casi nunca se financian: cuenta con pagarlos de tu bolsillo.</li>
</ul>
""",
        "faq": [
            ("¿Por qué el banco usa el valor más bajo?", "Para protegerse: si la tasación es mayor que el precio, el riesgo real es el precio pagado; si es menor, el piso vale menos de lo que pagas."),
            ("¿Cuánto son los gastos de comprar un piso?", "Dependen del impuesto de tu comunidad y de si es nuevo o de segunda mano. Como orientación, suelen estar entre el 8 % y el 12 % del precio."),
            ("¿Un LTV más bajo da mejor interés?", "A menudo sí: con más ahorro aportado el banco asume menos riesgo y puede ofrecer un diferencial o un fijo más bajos."),
        ],
        "relacionadas": ["cuanta-hipoteca-puedo-pagar", "ahorro-entrada-piso", "hipoteca", "cuota-hipoteca-por-plazo"],
    },
    {
        "slug": "intereses-hipoteca-por-anio",
        "titulo": "Intereses y capital de la hipoteca en un año concreto",
        "titulo_seo": "Cuánto pago de intereses y de capital en un año de la hipoteca",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuántos intereses y cuánto capital pagas en un año concreto de tu hipoteca o préstamo, y cuánto te quedará por pagar al acabar ese año.",
        "palabras": ["intereses hipoteca por año", "cuanto pago de intereses este año", "intereses pagados hipoteca año", "capital amortizado año hipoteca", "intereses hipoteca declaracion", "desglose cuota hipoteca"],
        "intro": "Escribe el importe inicial, el interés, el plazo y el año del préstamo que quieres ver (1 es el primer año). Verás cómo se reparten las cuotas de ese año.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe inicial del préstamo", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "plazo", "etiqueta": "Plazo total", "valor": 25, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "anio", "etiqueta": "Año del préstamo que quieres ver", "valor": 1, "unidad": "º año", "min": 1, "max": 50, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.plazo) * 12), k = Math.round(Number(v.anio));
if (!(P > 0)) return "Escribe el importe del préstamo.";
if (!(n >= 1)) return "Escribe el plazo.";
if (!(k >= 1) || (k - 1) * 12 >= n) return "El año tiene que estar entre 1 y " + Math.ceil(n / 12) + ".";
var q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
function saldo(m) { if (m >= n) return 0; return i === 0 ? P - q * m : P * Math.pow(1 + i, m) - q * (Math.pow(1 + i, m) - 1) / i; }
var m0 = (k - 1) * 12, m1 = Math.min(k * 12, n), b0 = saldo(m0), b1 = saldo(m1);
var pag = q * (m1 - m0), cap = b0 - b1, inte = pag - cap;
return [
  ["Intereses pagados ese año", inte, "eur"],
  ["Capital devuelto ese año", cap, "eur"],
  ["Total pagado ese año", pag, "eur"],
  ["Parte de las cuotas que son intereses", pag > 0 ? inte / pag * 100 : 0, "pct"],
  ["Pendiente al empezar el año", b0, "eur"],
  ["Pendiente al acabar el año", b1, "eur"],
  ["Cuota mensual", q, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con cuota fija (sistema francés), cada cuota paga primero los intereses del mes sobre lo que debes y el resto devuelve capital. Al principio casi todo son intereses; al final, casi todo es capital.</p>
<p>Lo que queda por pagar después de m cuotas es:</p>
<code class="formula">Pendiente = P × (1 + i)<sup>m</sup> − cuota × ((1 + i)<sup>m</sup> − 1) ÷ i</code>
<p>El capital devuelto en un año es la diferencia entre lo pendiente al empezar y al acabar el año, y los intereses son lo que pagaste ese año menos ese capital.</p>
<h2>Ejemplo</h2>
<p>150.000 € al 3 % a 25 años: la cuota es de 711,32 €. En el primer año pagas 8.535,80 €, de los que unos 4.444 € son intereses y unos 4.092 € capital. En el año 20, los intereses bajan a unos 1.306 €.</p>
<h2>Para qué sirve</h2>
<ul>
<li>Ver cuánto de lo que pagas es interés y cuánto reduce de verdad tu deuda.</li>
<li>Saber qué años conviene más amortizar: cuanto antes, más intereses te ahorras.</li>
</ul>
""",
        "faq": [
            ("¿Por qué al principio pago tantos intereses?", "Porque los intereses se calculan sobre lo que debes, y al principio debes casi todo. Según devuelves capital, los intereses bajan."),
            ("¿Coincide con lo que dice mi banco?", "Será muy parecido si tu préstamo es de cuota fija mensual. Puede haber pequeñas diferencias por redondeos o por la fecha exacta de cada cuota."),
            ("¿Y si mi hipoteca es variable?", "Usa el interés actual y lo que te queda: pon como importe el pendiente tras la última revisión y como año el 1."),
        ],
        "relacionadas": ["cuadro-amortizacion-prestamo", "cuanto-me-queda-de-hipoteca", "hipoteca", "amortizacion-anticipada"],
    },
    {
        "slug": "intereses-prestamo-por-dias",
        "titulo": "Intereses de un préstamo por días",
        "titulo_seo": "Intereses por días de un préstamo o deuda (base 360 o 365)",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula los intereses de un préstamo, deuda o pagaré entre dos fechas según los días exactos, con base 360 o 365, y el interés que genera cada día.",
        "palabras": ["intereses por dias", "calcular intereses entre dos fechas", "intereses diarios prestamo", "base 360 365", "intereses de una deuda por dias", "interes diario"],
        "intro": "Escribe el capital, el interés anual, las fechas de inicio y fin y la base de cálculo. Verás los días, los intereses y lo que hay que devolver.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital prestado o deuda", "valor": 5000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "ini", "etiqueta": "Fecha de inicio", "tipo": "fecha", "valor": "2026-01-15"},
            {"id": "fin", "etiqueta": "Fecha de fin o de pago", "tipo": "fecha", "valor": "hoy"},
            {"id": "base", "etiqueta": "Base de cálculo", "tipo": "opciones", "valor": 365, "opciones": [(365, "365 días (año natural)"), (360, "360 días (año comercial)")]},
        ],
        "calculo": r"""
function d(s) { var p = String(s).split("-"); return Date.UTC(+p[0], +p[1] - 1, +p[2]); }
var C = Number(v.cap), t = (Number(v.tin) || 0) / 100, B = Number(v.base) || 365;
if (!(C > 0)) return "Escribe el capital.";
var a = d(v.ini), b = d(v.fin);
if (!isFinite(a) || !isFinite(b)) return "Escribe las dos fechas.";
var dias = Math.round((b - a) / 86400000);
if (dias <= 0) return "La fecha de fin tiene que ser posterior a la de inicio.";
var I = C * t * dias / B;
return [
  ["Intereses", I, "eur"],
  ["Días", dias, "dias"],
  ["Total a devolver", C + I, "eur"],
  ["Interés de cada día", C * t / B, "eur"],
  ["Interés equivalente en base 365", C * t * dias / 365, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para plazos cortos o deudas que se pagan de una vez se usa el interés simple, contando los días exactos entre las dos fechas:</p>
<code class="formula">Intereses = Capital × TIN × días ÷ base</code>
<p>La base es el número de días que se considera que tiene el año: 365 (año natural) o 360 (año comercial, muy usado por los bancos). Con base 360 los intereses salen algo más altos, porque cada día pesa más.</p>
<h2>Ejemplo</h2>
<p>5.000 € al 5 % durante 90 días: con base 365 son 61,64 € de intereses; con base 360, 62,50 €.</p>
<h2>Cuándo se usa</h2>
<ul>
<li>Préstamos entre particulares o familiares que se devuelven de una vez.</li>
<li>Intereses de un descubierto, un pagaré o una factura pagada tarde (para el interés de demora legal, usa su calculadora).</li>
<li>Comprobar la liquidación de intereses que te pasa el banco.</li>
</ul>
""",
        "faq": [
            ("¿Qué base usan los bancos?", "Muchos contratos usan base 360 para los intereses, aunque la TAE se calcula siempre con el año natural. Lo dice tu contrato."),
            ("¿Se cuenta el primer día y el último?", "Se cuentan los días transcurridos entre las dos fechas: del 1 al 31 de enero son 30 días."),
            ("¿Y si los intereses se capitalizan?", "Entonces hay que usar interés compuesto. Para plazos de menos de un año la diferencia es pequeña."),
        ],
        "relacionadas": ["interes-simple", "interes-de-demora", "prestamo-personal", "intereses-poliza-credito"],
    },
    {
        "slug": "cuanto-me-prestan-segun-cuota",
        "titulo": "¿Cuánto dinero puedo pedir según la cuota?",
        "titulo_seo": "Cuánto puedo pedir prestado según la cuota que puedo pagar",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el importe máximo de un préstamo según la cuota mensual que puedes pagar, el interés y el plazo, y cuánto pagarás de intereses.",
        "palabras": ["cuanto me prestan", "cuanto puedo pedir prestado", "importe prestamo segun cuota", "prestamo maximo segun cuota", "cuanto dinero puedo pedir", "capital segun cuota mensual"],
        "intro": "Escribe la cuota que puedes pagar cada mes, el interés y el plazo. Verás cuánto dinero puedes pedir y lo que te costará.",
        "campos": [
            {"id": "cuota", "etiqueta": "Cuota que puedes pagar al mes", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 7, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "anios", "etiqueta": "Plazo", "valor": 5, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "com", "etiqueta": "Comisión de apertura", "valor": 0, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var C = Number(v.cuota), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), c = (Number(v.com) || 0) / 100;
if (!(C > 0)) return "Escribe la cuota.";
if (!(n >= 1)) return "Escribe el plazo.";
var P = i === 0 ? C * n : C * (1 - Math.pow(1 + i, -n)) / i;
var P2 = i === 0 ? C * (n + 24) : C * (1 - Math.pow(1 + i, -(n + 24))) / i;
return [
  ["Importe que puedes pedir", P, "eur"],
  ["Dinero que recibes tras la comisión", P * (1 - c), "eur"],
  ["Total que pagarás", C * n, "eur"],
  ["Intereses totales", C * n - P, "eur"],
  ["Importe con 2 años más de plazo", P2, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Es la fórmula de la cuota del sistema francés al revés: en lugar de calcular la cuota a partir del importe, se calcula el importe que se devuelve con una cuota dada:</p>
<code class="formula">Importe = Cuota × (1 − (1 + i)<sup>−n</sup>) ÷ i</code>
<p>donde i es el interés mensual (TIN ÷ 12) y n el número de cuotas. Si hay comisión de apertura y te la descuentan, recibes algo menos.</p>
<h2>Ejemplo</h2>
<p>Puedes pagar 300 € al mes durante 5 años al 7 %. Puedes pedir unos 15.150 €. Pagarás 18.000 € en total, unos 2.850 € de intereses. Con 7 años de plazo podrías pedir unos 19.900 €, pero pagarías más intereses.</p>
<h2>Cuánta cuota es razonable</h2>
<ul>
<li>Una regla habitual es que todas tus deudas juntas no pasen del 35–40 % de tus ingresos netos.</li>
<li>Deja margen para imprevistos: que te den el préstamo no significa que te convenga pedirlo entero.</li>
</ul>
""",
        "faq": [
            ("¿El banco me prestará esa cantidad?", "Depende de tus ingresos, tus otras deudas y tu historial. Esta calculadora dice cuánto se devuelve con esa cuota, no lo que aprobará el banco."),
            ("¿Por qué alargar el plazo no da mucho más?", "Porque los años extra se pagan en gran parte en intereses. Cuanto más alto es el interés, menos capital añade cada año de plazo."),
            ("¿Sirve para hipotecas?", "Sí, la fórmula es la misma. Para ver cuánta hipoteca puedes pagar según tu sueldo, usa su calculadora específica."),
        ],
        "relacionadas": ["prestamo-personal", "cuanta-hipoteca-puedo-pagar", "ratio-endeudamiento", "plazo-prestamo-segun-cuota"],
    },
    {
        "slug": "cuota-hipoteca-segun-sueldo-pareja",
        "titulo": "Hipoteca en pareja: cuánto paga cada uno",
        "titulo_seo": "Hipoteca en pareja: cuánto paga cada uno según sueldo y propiedad",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Reparte la cuota de una hipoteca en pareja según el porcentaje de propiedad de cada uno o según sus ingresos, y mira qué parte del sueldo se lleva.",
        "palabras": ["hipoteca en pareja", "cuanto paga cada uno hipoteca", "repartir cuota hipoteca", "hipoteca segun ingresos pareja", "porcentaje propiedad hipoteca", "hipoteca a medias"],
        "intro": "Escribe el importe de la hipoteca, el interés, el plazo, el sueldo neto de cada uno y qué parte del piso es de cada uno. Verás la cuota de cada uno con los dos repartos.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la hipoteca", "valor": 180000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "inga", "etiqueta": "Sueldo neto mensual de la persona 1", "valor": 2000, "unidad": "€", "min": 0, "paso": 50},
            {"id": "ingb", "etiqueta": "Sueldo neto mensual de la persona 2", "valor": 1500, "unidad": "€", "min": 0, "paso": 50},
            {"id": "propa", "etiqueta": "Parte del piso de la persona 1", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12);
var a = Number(v.inga) || 0, b = Number(v.ingb) || 0, pa = (Number(v.propa) || 0) / 100;
if (!(P > 0)) return "Escribe el importe de la hipoteca.";
if (!(n >= 1)) return "Escribe el plazo.";
if (!(a + b > 0)) return "Escribe el sueldo de al menos una persona.";
if (pa < 0 || pa > 1) return "La parte del piso tiene que estar entre 0 y 100 %.";
var c = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var r = [
  ["Cuota mensual total", c, "eur"],
  ["Persona 1 según su parte del piso", c * pa, "eur"],
  ["Persona 2 según su parte del piso", c * (1 - pa), "eur"],
  ["Persona 1 según sus ingresos", c * a / (a + b), "eur"],
  ["Persona 2 según sus ingresos", c * b / (a + b), "eur"],
  ["Parte de los ingresos de los dos", c / (a + b) * 100, "pct"],
];
if (a > 0) r.push(["Esfuerzo de la persona 1 pagando según el piso", c * pa / a * 100, "pct"]);
if (b > 0) r.push(["Esfuerzo de la persona 2 pagando según el piso", c * (1 - pa) / b * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula la cuota con el sistema francés:</p>
<code class="formula">Cuota = Importe × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>donde i es el TIN mensual y n el número de cuotas. Después se reparte de dos formas:</p>
<ul>
<li><strong>Según la propiedad:</strong> cada uno paga el porcentaje del piso que figura a su nombre en la escritura. Es lo más coherente si algún día os separáis.</li>
<li><strong>Según los ingresos:</strong> cada uno paga en proporción a lo que gana. Así a los dos os pesa igual en el sueldo.</li>
</ul>
<h2>Ejemplo</h2>
<p>Hipoteca de 180.000 € al 3 % a 30 años: cuota de 758,89 €. Si el piso es al 50 %, cada uno paga 379,44 €. Según los ingresos (2.000 € y 1.500 €), la persona 1 pagaría 433,65 € y la persona 2, 325,24 €. Entre los dos dedicáis el 21,7 % de los ingresos.</p>
<h2>Cómo interpretarlo</h2>
<p>Los bancos suelen pedir que la cuota no pase del 30–35 % de los ingresos netos. Si pagáis según el sueldo pero el piso es al 50 %, quien más pone está aportando más a un bien que es de los dos: conviene dejarlo por escrito o ajustar los porcentajes de la escritura.</p>
""",
        "faq": [
            ("¿Ante el banco quién debe la hipoteca?", "Normalmente los dos titulares responden de toda la deuda (solidariamente), aunque entre vosotros paguéis porcentajes distintos."),
            ("¿Podemos tener el piso al 60 % y al 40 %?", "Sí. Se indica en la escritura de compraventa, y lo lógico es que cada uno aporte a la entrada y a la cuota en esa proporción."),
            ("¿Y los gastos de la casa?", "Para los gastos comunes del día a día puedes usar la calculadora de gastos en pareja, que reparte también según ingresos."),
        ],
        "relacionadas": ["hipoteca", "ahorro-en-pareja", "cuanta-hipoteca-puedo-pagar", "ratio-endeudamiento"],
    },
    {
        "slug": "coste-total-hipoteca",
        "titulo": "Coste total de una hipoteca",
        "titulo_seo": "Coste total de una hipoteca: intereses, seguros y gastos",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula lo que cuesta de verdad una hipoteca en toda su vida: intereses, seguros, tasación y otros gastos, el coste mensual real y la TAE resultante.",
        "palabras": ["coste total hipoteca", "cuanto cuesta una hipoteca", "coste real hipoteca", "hipoteca con seguros", "tae real hipoteca", "cuanto pagare en total por mi hipoteca"],
        "intro": "Escribe el importe, el interés y el plazo, lo que pagas de gastos al firmar y los seguros que te exige el banco. Verás lo que cuesta la hipoteca de principio a fin.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la hipoteca", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "gastos", "etiqueta": "Gastos al firmar que pagas tú (tasación, comisión de apertura…)", "valor": 500, "unidad": "€", "min": 0, "paso": 50},
            {"id": "hogar", "etiqueta": "Seguro de hogar al año", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
            {"id": "vida", "etiqueta": "Seguro de vida al año", "valor": 400, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12);
var G = Number(v.gastos) || 0, S = (Number(v.hogar) || 0) + (Number(v.vida) || 0);
if (!(P > 0)) return "Escribe el importe de la hipoteca.";
if (!(n >= 1)) return "Escribe el plazo.";
if (G >= P) return "Los gastos no pueden ser mayores que el importe.";
var c = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var pago = c + S / 12;
function va(r) { return r === 0 ? pago * n : pago * (1 - Math.pow(1 + r, -n)) / r; }
var lo = 0, hi = 1, neto = P - G;
if (va(0) < neto) return "Con esos datos no se puede calcular la TAE.";
for (var k = 0; k < 200; k++) { var m = (lo + hi) / 2; if (va(m) > neto) lo = m; else hi = m; }
var tae = (Math.pow(1 + lo, 12) - 1) * 100;
var I = c * n - P, segT = S * n / 12;
return [
  ["Coste total (intereses + seguros + gastos)", I + segT + G, "eur"],
  ["Intereses", I, "eur"],
  ["Seguros en toda la vida del préstamo", segT, "eur"],
  ["Gastos al firmar", G, "eur"],
  ["Cuota de la hipoteca", c, "eur"],
  ["Coste mensual real con seguros", pago, "eur"],
  ["Total que pagarás", c * n + segT + G, "eur"],
  ["TAE con seguros y gastos (aprox.)", tae, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cuota sale del sistema francés con el TIN. A los intereses se suman los seguros de todos los años y los gastos que pagas al firmar:</p>
<code class="formula">Coste total = (Cuota × n − Importe) + Seguros anuales × años + Gastos</code>
<p>La TAE aproximada es el tipo de interés que iguala el dinero que recibes de verdad (importe menos gastos) con todo lo que pagas cada mes (cuota más la parte mensual de los seguros). Se calcula por tanteo y se anualiza.</p>
<h2>Ejemplo</h2>
<p>150.000 € al 2,8 % a 25 años: cuota de 695,81 € e intereses de unos 58.740 €. Con 700 € al año de seguros (17.500 € en 25 años) y 500 € de tasación, el coste total ronda los 76.740 €, y la TAE con seguros sube a algo más del 3,6 %.</p>
<h2>Qué gastos paga cada uno</h2>
<p>Desde la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2019-3814" rel="nofollow">Ley 5/2019 de crédito inmobiliario</a> (artículo 14), el banco paga la notaría de la hipoteca, el registro y la gestoría; tú pagas la tasación (y las copias de la escritura que pidas). Por eso aquí solo se cuentan como gastos los que te tocan a ti.</p>
""",
        "faq": [
            ("¿Por qué la TAE oficial del banco es distinta?", "La TAE oficial incluye los seguros solo si son obligatorios y con el precio que estima el banco. Aquí se incluyen los que escribas, para ver el coste real."),
            ("¿Los seguros suben con los años?", "El de vida suele subir con la edad, aunque baja el capital asegurado. Esta calculadora usa un importe fijo, así que es una aproximación."),
            ("¿Merece la pena aceptar seguros para bajar el interés?", "Depende de lo que cuesten. Compara con la calculadora de hipoteca bonificada."),
        ],
        "relacionadas": ["hipoteca", "hipoteca-bonificada-compensa", "tae", "intereses-hipoteca-por-anio"],
    },
    {
        "slug": "hipoteca-cuota-anual-semestral",
        "titulo": "Cuota de un préstamo trimestral, semestral o anual",
        "titulo_seo": "Cuota de un préstamo con pagos trimestrales, semestrales o anuales",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de un préstamo o hipoteca que se paga cada trimestre, semestre o año, y compara los intereses con el pago mensual.",
        "palabras": ["cuota trimestral prestamo", "cuota semestral", "cuota anual prestamo", "prestamo pago anual", "hipoteca cuota trimestral", "periodicidad de pago prestamo"],
        "intro": "Escribe el importe, el interés, el plazo y cada cuánto pagas. Verás la cuota, los intereses y la diferencia con pagar cada mes.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 6, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "anios", "etiqueta": "Plazo", "valor": 5, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "f", "etiqueta": "Frecuencia de pago", "tipo": "opciones", "valor": 2, "opciones": [(12, "Mensual"), (4, "Trimestral"), (2, "Semestral"), (1, "Anual")]},
        ],
        "calculo": r"""
var P = Number(v.imp), t = (Number(v.tin) || 0) / 100, A = Number(v.anios), f = Number(v.f) || 12;
if (!(P > 0)) return "Escribe el importe del préstamo.";
if (!(A > 0)) return "Escribe el plazo.";
function cuota(fr) { var i = t / fr, n = Math.round(A * fr); return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var n = Math.round(A * f), c = cuota(f), cm = cuota(12), nm = Math.round(A * 12);
return [
  ["Cuota de cada pago", c, "eur"],
  ["Número de pagos", n, "int"],
  ["Intereses totales", c * n - P, "eur"],
  ["Total a devolver", c * n, "eur"],
  ["Equivalente al mes", c * f / 12, "eur"],
  ["Cuota si pagaras cada mes", cm, "eur"],
  ["Intereses de más frente al pago mensual", (c * n - P) - (cm * nm - P), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Es la fórmula del sistema francés, pero con el interés y el número de pagos del periodo elegido:</p>
<code class="formula">Cuota = Importe × i ÷ (1 − (1 + i)<sup>−n</sup>), con i = TIN ÷ pagos al año y n = años × pagos al año</code>
<h2>Ejemplo</h2>
<p>20.000 € al 6 % a 5 años con pagos semestrales: 10 cuotas de 2.344,61 € y 3.446 € de intereses. Pagando cada mes, la cuota sería de 386,66 € y los intereses, 3.200 €: unos 246 € menos.</p>
<h2>Por qué pagar menos a menudo sale más caro</h2>
<p>Con pagos espaciados, el capital tarda más en bajar, así que durante más tiempo pagas intereses sobre una deuda mayor. A cambio, tienes menos pagos que atender, algo útil si cobras por campañas o tienes ingresos estacionales (agricultura, turismo, autónomos).</p>
""",
        "faq": [
            ("¿El TIN cambia con la frecuencia?", "El TIN es el mismo, pero la TAE no: con pagos mensuales los intereses se pagan antes y la TAE es algo mayor que con pagos anuales para un mismo TIN."),
            ("¿Qué préstamos se pagan así?", "Préstamos agrarios, algunos préstamos a empresas o autónomos y préstamos entre particulares. Las hipotecas de particulares suelen ser mensuales."),
            ("¿Puedo cambiar la frecuencia más adelante?", "Solo si el banco acepta una novación del préstamo, que puede tener costes."),
        ],
        "relacionadas": ["prestamo-personal", "tae", "cuadro-amortizacion-prestamo", "hipoteca"],
    },
    {
        "slug": "tarjeta-revolving-coste",
        "titulo": "Coste de una tarjeta revolving pagando el mínimo",
        "titulo_seo": "Tarjeta revolving: cuánto cuesta pagando el mínimo cada mes",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Descubre cuántos años tardas en pagar una tarjeta revolving si pagas solo el mínimo (un % de la deuda) y cuántos intereses pagas, frente a una cuota fija.",
        "palabras": ["tarjeta revolving", "pagar el minimo tarjeta", "coste revolving", "cuanto cuesta una revolving", "pago minimo tarjeta credito", "deuda revolving interminable"],
        "intro": "Escribe la deuda, el interés y el pago mínimo de tu tarjeta (un porcentaje de la deuda con un importe mínimo). Verás cuánto tardas en pagarla y lo que te cuesta.",
        "campos": [
            {"id": "deuda", "etiqueta": "Deuda de la tarjeta", "valor": 3000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 20, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "pct", "etiqueta": "Pago mínimo: porcentaje de la deuda", "valor": 3, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "minimo", "etiqueta": "Pago mínimo: importe mínimo", "valor": 25, "unidad": "€", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var D = Number(v.deuda), i = (Number(v.tin) || 0) / 1200, p = (Number(v.pct) || 0) / 100, m = Number(v.minimo) || 0;
if (!(D > 0)) return "Escribe la deuda.";
if (!(p > 0) && !(m > 0)) return "Escribe el pago mínimo.";
var s = D, mes = 0, I = 0, pagado = 0, primera = 0;
while (s > 0.005 && mes < 1200) {
  var int = s * i, pago = Math.max(s * p, m);
  if (pago > s + int) pago = s + int;
  if (mes === 0) { primera = pago; if (pago <= int) return "Con ese pago mínimo la deuda no baja nunca: solo cubres los intereses."; }
  s = s + int - pago; I += int; pagado += pago; mes++;
}
if (s > 0.005) return "Con ese pago mínimo tardarías más de 100 años en pagar la deuda.";
var nf = i === 0 ? D / primera : -Math.log(1 - D * i / primera) / Math.log(1 + i);
var nfr = Math.ceil(nf), If = primera * nf - D;
return [
  ["Meses hasta pagarla pagando el mínimo", mes, "meses"],
  ["Años", mes / 12, "anios"],
  ["Intereses pagando el mínimo", I, "eur"],
  ["Total pagado", pagado, "eur"],
  ["Primer pago mínimo", primera, "eur"],
  ["Meses si mantienes fijo el primer pago", nfr, "meses"],
  ["Intereses con ese pago fijo", If, "eur"],
  ["Ahorro pagando siempre el primer importe", I - If, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se simula la tarjeta mes a mes. Cada mes se suman los intereses a la deuda y se resta el pago mínimo, que es un porcentaje de la deuda pendiente con un importe mínimo:</p>
<code class="formula">Pago = máx(Deuda × %, mínimo) · Deuda nueva = Deuda × (1 + TIN ÷ 12) − Pago</code>
<p>Como el pago es un porcentaje de lo que debes, cada mes pagas un poco menos y la deuda baja cada vez más despacio. Es la trampa de las revolving.</p>
<h2>Ejemplo</h2>
<p>3.000 € al 20 % pagando el 3 % (mínimo 25 €): el primer pago es de 90 €, pero acabas tardando unos 12 años y pagando más de 3.100 € de intereses. Si mantienes los 90 € fijos cada mes, la pagas en 50 meses y ahorras unos 1.700 €.</p>
<h2>Cómo salir antes</h2>
<ul>
<li>Cambia la modalidad de pago a una cuota fija lo más alta posible (puedes pedirlo al banco).</li>
<li>Si encuentras un préstamo personal más barato, úsalo para cancelar la tarjeta.</li>
<li>No sigas usando la tarjeta mientras la pagas.</li>
</ul>
""",
        "faq": [
            ("¿Qué es una tarjeta revolving?", "Una tarjeta de crédito en la que la deuda no se paga de golpe a fin de mes, sino con pagos aplazados que generan intereses, y el crédito se va recargando a medida que pagas."),
            ("¿Por qué no baja la deuda?", "Porque gran parte de cada pago se va en intereses. Si el pago mínimo es bajo, la deuda baja muy poco cada mes."),
            ("¿Y si pago una cantidad fija?", "Usa la calculadora de deuda de tarjeta de crédito, que calcula los meses con un pago fijo."),
        ],
        "relacionadas": ["deuda-tarjeta", "reunificar-deudas", "plan-pagar-deudas", "prestamo-personal"],
    },
    {
        "slug": "amortizar-o-ahorrar",
        "titulo": "¿Amortizar el préstamo o guardar el dinero?",
        "titulo_seo": "Amortizar un préstamo o guardar el dinero en una cuenta remunerada",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara cuánto ahorras en intereses adelantando dinero de un préstamo personal con lo que ganarías dejándolo en una cuenta remunerada o un depósito.",
        "palabras": ["amortizar o ahorrar", "adelantar prestamo o cuenta remunerada", "amortizar prestamo personal compensa", "pagar prestamo antes o invertir", "amortizacion anticipada prestamo personal"],
        "intro": "Escribe lo que debes, el interés y lo que queda del préstamo, el dinero que tienes y lo que te daría una cuenta remunerada. Verás qué opción te deja más dinero.",
        "campos": [
            {"id": "pend", "etiqueta": "Capital pendiente del préstamo", "valor": 12000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés del préstamo (TIN)", "valor": 8, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "meses", "etiqueta": "Meses que quedan", "valor": 48, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "extra", "etiqueta": "Dinero que podrías adelantar", "valor": 5000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "com", "etiqueta": "Comisión por amortizar", "valor": 1, "unidad": "%", "min": 0, "max": 5, "paso": 0.25},
            {"id": "tae", "etiqueta": "Rentabilidad de la cuenta o depósito (TAE)", "valor": 2, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "irpf", "etiqueta": "Impuesto sobre los intereses", "valor": 19, "unidad": "%", "min": 0, "max": 30, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.pend), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.meses)), X = Number(v.extra) || 0;
var co = (Number(v.com) || 0) / 100, r = (Number(v.tae) || 0) / 100, t = (Number(v.irpf) || 0) / 100;
if (!(P > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe los meses que quedan.";
if (!(X > 0)) return "Escribe el dinero que podrías adelantar.";
if (X >= P) return "Con ese dinero cancelas el préstamo: compara con el capital pendiente completo.";
var c = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var A = X / (1 + co), comision = X - A;
var P2 = P - A, n2 = i === 0 ? P2 / c : -Math.log(1 - P2 * i / c) / Math.log(1 + i);
var ahorroI = (c * n - P) - (c * n2 - P2);
var ganC = X * (Math.pow(1 + r, n / 12) - 1) * (1 - t);
return [
  [ahorroI - comision > ganC ? "Te conviene más amortizar" : "Te conviene más guardar el dinero", Math.abs(ahorroI - comision - ganC), "eur"],
  ["Intereses que te ahorras amortizando", ahorroI, "eur"],
  ["Comisión por amortizar", comision, "eur"],
  ["Meses que te quitas del préstamo", n - n2, "meses"],
  ["Intereses netos que ganarías en la cuenta", ganC, "eur"],
  ["Cuota actual", c, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p><strong>Si amortizas:</strong> el dinero (menos la comisión) reduce el capital y mantienes la cuota, así que acabas antes. El ahorro es la diferencia de intereses entre el préstamo actual y el que queda.</p>
<p><strong>Si lo guardas:</strong> el mismo dinero rinde en la cuenta durante los meses que quedan de préstamo, con interés compuesto y descontando el impuesto:</p>
<code class="formula">Ganancia = Dinero × ((1 + TAE)<sup>meses ÷ 12</sup> − 1) × (1 − impuesto)</code>
<h2>Ejemplo</h2>
<p>Debes 12.000 € al 8 % con 48 meses por delante y tienes 5.000 €. Amortizando (con un 1 % de comisión) te ahorras unos 1.400 € de intereses y acabas unos 21 meses antes. En una cuenta al 2 % ganarías unos 330 € netos. Amortizar sale mejor.</p>
<h2>Datos legales</h2>
<ul>
<li>En los préstamos al consumo, la comisión por amortizar solo se puede cobrar en periodos de tipo fijo y no puede pasar del 1 % de lo amortizado si queda más de un año, ni del 0,5 % si queda menos (<a href="https://www.boe.es/buscar/act.php?id=BOE-A-2011-10970" rel="nofollow">artículo 30 de la Ley 16/2011</a>).</li>
<li>Los intereses de cuentas y depósitos tributan en la base del ahorro del IRPF: un 19 % hasta 6.000 € (después, tramos más altos; mira la calculadora del IRPF del ahorro).</li>
</ul>
<p>Antes de amortizar, deja un fondo de emergencia: el dinero que metes en el préstamo ya no lo puedes recuperar.</p>
""",
        "faq": [
            ("¿Es mejor reducir cuota o plazo?", "Reducir plazo ahorra más intereses. Reducir cuota da más margen cada mes. Aquí se calcula reduciendo plazo; para comparar las dos, usa la calculadora de amortización anticipada."),
            ("¿Qué regla rápida sirve?", "Si el interés del préstamo es mayor que la rentabilidad neta que conseguirías sin riesgo, suele compensar amortizar."),
            ("¿Y si es una hipoteca?", "La idea es la misma, pero la comisión la regula la Ley 5/2019. Mira la calculadora de amortizar hipoteca o invertir."),
        ],
        "relacionadas": ["amortizacion-anticipada", "comision-amortizacion-anticipada", "intereses-cuenta-remunerada", "pagar-hipoteca-o-invertir"],
    },
    {
        "slug": "descuento-pagare",
        "titulo": "Descuento de un pagaré o una factura",
        "titulo_seo": "Descuento de pagarés y facturas: cuánto cobro al adelantarlo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto cobras al descontar un pagaré, letra o factura en el banco antes de su vencimiento: intereses de descuento, comisión y coste anual equivalente.",
        "palabras": ["descuento de pagare", "descontar pagare banco", "descuento comercial", "anticipo de facturas", "cuanto cobro si descuento un pagare", "descuento de efectos"],
        "intro": "Escribe el importe del pagaré, los días que faltan para su vencimiento, el tipo de descuento y la comisión del banco. Verás lo que cobras hoy y lo que te cuesta.",
        "campos": [
            {"id": "nom", "etiqueta": "Importe del pagaré o factura", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "dias", "etiqueta": "Días hasta el vencimiento", "valor": 90, "unidad": "días", "min": 1, "paso": 1},
            {"id": "tipo", "etiqueta": "Tipo de descuento anual", "valor": 5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "com", "etiqueta": "Comisión del banco", "valor": 0.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "cmin", "etiqueta": "Comisión mínima", "valor": 10, "unidad": "€", "min": 0, "paso": 1},
            {"id": "base", "etiqueta": "Base de cálculo", "tipo": "opciones", "valor": 360, "opciones": [(360, "360 días (la habitual)"), (365, "365 días")]},
        ],
        "calculo": r"""
var N = Number(v.nom), d = Number(v.dias), t = (Number(v.tipo) || 0) / 100, B = Number(v.base) || 360;
if (!(N > 0)) return "Escribe el importe.";
if (!(d >= 1)) return "Escribe los días hasta el vencimiento.";
var I = N * t * d / B, C = Math.max(N * (Number(v.com) || 0) / 100, Number(v.cmin) || 0);
var E = N - I - C;
if (!(E > 0)) return "Con esos datos los costes se comen todo el pagaré.";
return [
  ["Dinero que cobras hoy", E, "eur"],
  ["Intereses de descuento", I, "eur"],
  ["Comisión", C, "eur"],
  ["Coste total", I + C, "eur"],
  ["Coste sobre el importe", (I + C) / N * 100, "pct"],
  ["Coste anual equivalente (TAE)", (Math.pow(N / E, 365 / d) - 1) * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El banco te adelanta hoy el dinero de un pagaré que vence más adelante y te cobra intereses por los días que faltan (descuento comercial) más una comisión:</p>
<code class="formula">Intereses = Importe × tipo × días ÷ base · Cobras = Importe − Intereses − Comisión</code>
<p>La comisión suele ser un porcentaje del importe con un mínimo por documento. El coste anual equivalente compara lo que pagas con lo que recibes y lo pasa a un año, para comparar con otros préstamos:</p>
<code class="formula">TAE = (Importe ÷ Cobras)<sup>365 ÷ días</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Pagaré de 10.000 € a 90 días, descuento del 5 % y comisión del 0,5 % (mínimo 10 €): 125 € de intereses y 50 € de comisión. Cobras hoy 9.825 €, y el coste anual equivalente es del 7,4 %.</p>
<h2>Cómo interpretarlo</h2>
<p>El tipo de descuento parece bajo, pero con comisiones y plazos cortos el coste real sube mucho. Cuanto más corto es el plazo, más pesa una comisión mínima. Si el pagaré resulta impagado, el banco te lo cargará de nuevo (descuento con recurso), con gastos.</p>
""",
        "faq": [
            ("¿Qué diferencia hay con el factoring?", "En el factoring vendes las facturas a una entidad, que a menudo asume también el riesgo de impago (sin recurso). En el descuento, si el cliente no paga, lo pagas tú."),
            ("¿Por qué se usa base 360?", "Es la costumbre bancaria en el descuento comercial. Con base 360 los intereses salen algo más altos que con 365."),
            ("¿El IVA de la factura cambia algo?", "No. Se descuenta el importe total del documento, con IVA incluido si lo lleva."),
        ],
        "relacionadas": ["intereses-prestamo-por-dias", "descuento-pronto-pago", "intereses-poliza-credito", "tae"],
    },
    {
        "slug": "hipoteca-segunda-vivienda",
        "titulo": "Hipoteca para una segunda vivienda",
        "titulo_seo": "Hipoteca para segunda vivienda: entrada, gastos y cuota",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el ahorro que necesitas para comprar una segunda vivienda con hipoteca (entrada, impuestos y gastos), la cuota y el peso de tus deudas.",
        "palabras": ["hipoteca segunda vivienda", "comprar segunda residencia", "entrada segunda vivienda", "financiacion segunda vivienda", "cuanto necesito para una segunda vivienda", "hipoteca casa de vacaciones"],
        "intro": "Escribe el precio, el porcentaje que te financia el banco, los impuestos de la compra, el interés, el plazo, tus ingresos y lo que ya pagas de hipoteca. Verás el ahorro que necesitas y si tus deudas siguen en un nivel razonable.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la vivienda", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "fin", "etiqueta": "Porcentaje que financia el banco", "valor": 70, "unidad": "%", "min": 0, "max": 100, "paso": 5},
            {"id": "imp", "etiqueta": "Impuesto de la compra (ITP o IVA)", "valor": 10, "unidad": "%", "min": 0, "max": 25, "paso": 0.5},
            {"id": "gastos", "etiqueta": "Notaría, registro y gestoría de la compraventa", "valor": 1500, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 3.2, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "ing", "etiqueta": "Ingresos netos mensuales del hogar", "valor": 3500, "unidad": "€", "min": 0, "paso": 50},
            {"id": "otra", "etiqueta": "Cuotas que ya pagas (primera hipoteca, préstamos)", "valor": 600, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var Pr = Number(v.precio), f = (Number(v.fin) || 0) / 100, i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12);
var ing = Number(v.ing) || 0, otra = Number(v.otra) || 0;
if (!(Pr > 0)) return "Escribe el precio de la vivienda.";
if (!(n >= 1)) return "Escribe el plazo.";
if (f < 0 || f > 1) return "El porcentaje financiado tiene que estar entre 0 y 100 %.";
var H = Pr * f, T = Pr * (Number(v.imp) || 0) / 100, G = Number(v.gastos) || 0;
var c = H === 0 ? 0 : (i === 0 ? H / n : H * i / (1 - Math.pow(1 + i, -n)));
var r = [
  ["Ahorro que necesitas", Pr - H + T + G, "eur"],
  ["Entrada", Pr - H, "eur"],
  ["Impuesto de la compra", T, "eur"],
  ["Importe de la hipoteca", H, "eur"],
  ["Cuota mensual", c, "eur"],
  ["Intereses totales", c * n - H, "eur"],
];
if (ing > 0) {
  var e = (c + otra) / ing * 100;
  r.push(["Deudas sobre los ingresos con las dos cuotas", e, "pct"]);
  r.push(["Valoración", e <= 35 ? "Dentro del 35 % que suelen aceptar los bancos" : (e <= 40 ? "Justo: entre el 35 y el 40 %, el banco puede ponerte pegas" : "Alto: más del 40 % de tus ingresos se iría en deudas"), "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para una segunda vivienda los bancos suelen financiar menos que para la habitual: es habitual que presten entre el 60 y el 70 % del precio de compra o de tasación (el menor), así que la entrada es mayor. El ahorro necesario es:</p>
<code class="formula">Ahorro = Precio × (1 − % financiado) + Impuesto + Gastos de la compraventa</code>
<p>La cuota se calcula con el sistema francés. Después se suman todas tus cuotas y se comparan con tus ingresos netos.</p>
<h2>Ejemplo</h2>
<p>Vivienda de 150.000 € financiada al 70 %, con un 10 % de impuesto y 1.500 € de gastos: necesitas 61.500 € ahorrados. La hipoteca de 105.000 € al 3,2 % a 25 años sale a 508,91 € al mes. Con 600 € de otra hipoteca y 3.500 € de ingresos, las deudas suponen el 31,7 %.</p>
<h2>Qué tener en cuenta</h2>
<ul>
<li>El impuesto depende de la comunidad: en vivienda usada se paga el ITP de tu comunidad autónoma, y en vivienda nueva, el 10 % de IVA más el AJD. Escribe el tipo que te corresponda.</li>
<li>Una segunda vivienda no tiene las deducciones ni las ventajas de la habitual, y paga IBI e IRPF por imputación de rentas si no la alquilas.</li>
<li>Los gastos de la hipoteca (notaría de la hipoteca, registro y gestoría) los paga el banco desde la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2019-3814" rel="nofollow">Ley 5/2019</a>; tú pagas la tasación.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto financian los bancos en una segunda vivienda?", "No hay un límite legal: cada banco decide. Lo más común es entre el 60 y el 70 %, y algo más si tienes un buen perfil."),
            ("¿Tengo que haber terminado de pagar la primera?", "No, pero el banco sumará las dos cuotas para ver si puedes pagarlas."),
            ("¿Y si la alquilo?", "Para ver si la inversión compensa, usa la calculadora de rentabilidad comprando con hipoteca."),
        ],
        "relacionadas": ["hipoteca", "porcentaje-financiacion-hipoteca", "rentabilidad-con-hipoteca", "ratio-endeudamiento"],
    },
    {
        "slug": "pagar-mas-cada-mes-hipoteca",
        "titulo": "¿Cuánto ahorro pagando más cada mes en la hipoteca?",
        "titulo_seo": "Pagar más cada mes en la hipoteca: años e intereses que ahorras",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuántos años antes terminas la hipoteca o el préstamo y cuántos intereses ahorras si pagas una cantidad extra cada mes además de la cuota.",
        "palabras": ["pagar mas cada mes hipoteca", "aportacion extra mensual hipoteca", "terminar hipoteca antes", "amortizar cada mes", "cuanto ahorro pagando mas", "pagar 100 euros mas hipoteca"],
        "intro": "Escribe lo que debes, el interés, los años que quedan y la cantidad extra que puedes pagar cada mes. Verás cuándo terminas y cuánto te ahorras.",
        "campos": [
            {"id": "pend", "etiqueta": "Capital pendiente", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Años que quedan", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "extra", "etiqueta": "Pago extra cada mes", "valor": 100, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var P = Number(v.pend), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), X = Number(v.extra) || 0;
if (!(P > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe los años que quedan.";
if (!(X > 0)) return "Escribe el pago extra.";
var c = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)), p = c + X;
var s = P, m = 0, I2 = 0;
while (s > 0.005 && m < 1000) { var it = s * i; I2 += it; s = s + it - Math.min(p, s + it); m++; }
var I1 = c * n - P;
return [
  ["Intereses que te ahorras", I1 - I2, "eur"],
  ["Meses que te quitas", n - m, "meses"],
  ["Nuevo plazo", m / 12, "anios"],
  ["Cuota actual", c, "eur"],
  ["Pago mensual con el extra", p, "eur"],
  ["Intereses sin pagar más", I1, "eur"],
  ["Intereses pagando el extra", I2, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se simula el préstamo mes a mes: cada mes se calculan los intereses sobre lo que queda y se resta la cuota más el pago extra. Todo el extra va a capital, así que la deuda baja más rápido y cada mes pagas menos intereses.</p>
<code class="formula">Deuda nueva = Deuda × (1 + TIN ÷ 12) − (Cuota + Extra)</code>
<h2>Ejemplo</h2>
<p>Quedan 150.000 € al 3 % a 25 años (cuota de 711,32 €). Pagando 100 € más al mes terminas en algo menos de 21 años, unos 51 meses antes, y te ahorras cerca de 11.800 € de intereses.</p>
<h2>Cómo hacerlo en la práctica</h2>
<ul>
<li>Muchos bancos no permiten subir la cuota, pero sí hacer amortizaciones parciales. Puedes ir guardando el extra y amortizarlo una o dos veces al año: el resultado es muy parecido.</li>
<li>Pregunta si cobran comisión por amortizar y si hay un importe mínimo. En las hipotecas, los límites de la comisión están en el <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2019-3814" rel="nofollow">artículo 23 de la Ley 5/2019</a>.</li>
</ul>
""",
        "faq": [
            ("¿Compensa más que invertir ese dinero?", "Depende del interés de la hipoteca y de lo que podrías ganar invirtiendo. Compáralo con la calculadora de amortizar hipoteca o invertir."),
            ("¿Y si quiero bajar la cuota en vez del plazo?", "Entonces el ahorro de intereses es menor. Usa la calculadora de amortización anticipada para comparar las dos opciones."),
            ("¿Cuenta en la renta?", "Solo si tienes derecho a la antigua deducción por vivienda habitual (hipotecas anteriores a 2013)."),
        ],
        "relacionadas": ["amortizacion-anticipada", "pagar-hipoteca-o-invertir", "cuanto-me-queda-de-hipoteca", "hipoteca"],
    },
    {
        "slug": "tae-prestamo-comisiones",
        "titulo": "TAE de un préstamo con comisiones",
        "titulo_seo": "Calcular la TAE de un préstamo con comisión de apertura y gastos",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la TAE real de un préstamo a partir del TIN, la comisión de apertura, los gastos iniciales y los gastos mensuales, como el seguro.",
        "palabras": ["calcular tae prestamo", "tae con comision de apertura", "tae real prestamo", "tin y comisiones a tae", "coste efectivo prestamo", "tae prestamo personal"],
        "intro": "Escribe el importe, el TIN, el plazo, la comisión de apertura y los demás gastos. Verás la TAE, que es el coste real del préstamo en un año.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 7, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "meses", "etiqueta": "Plazo", "valor": 60, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "com", "etiqueta": "Comisión de apertura", "valor": 2, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "gini", "etiqueta": "Otros gastos al firmar", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
            {"id": "gmes", "etiqueta": "Gastos fijos cada mes (seguro obligatorio…)", "valor": 0, "unidad": "€", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.meses));
var G = P * (Number(v.com) || 0) / 100 + (Number(v.gini) || 0), gm = Number(v.gmes) || 0;
if (!(P > 0)) return "Escribe el importe.";
if (!(n >= 1)) return "Escribe el plazo.";
if (G >= P) return "Los gastos no pueden ser mayores que el importe.";
var c = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)), pago = c + gm, neto = P - G;
function va(r) { return r === 0 ? pago * n : pago * (1 - Math.pow(1 + r, -n)) / r; }
var lo = 0, hi = 1;
for (var k = 0; k < 200; k++) { var m = (lo + hi) / 2; if (va(m) > neto) lo = m; else hi = m; }
return [
  ["TAE", (Math.pow(1 + lo, 12) - 1) * 100, "pct"],
  ["TAE sin comisiones ni gastos", (Math.pow(1 + i, 12) - 1) * 100, "pct"],
  ["Cuota mensual", c, "eur"],
  ["Dinero que recibes de verdad", neto, "eur"],
  ["Total que pagarás", pago * n + G, "eur"],
  ["Coste total del préstamo", pago * n + G - P, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La TAE es el tipo de interés anual que iguala el dinero que recibes de verdad (el importe menos la comisión y los gastos iniciales) con el valor actual de todo lo que pagas cada mes:</p>
<code class="formula">Importe − Gastos = Σ Pago ÷ (1 + r)<sup>k</sup> · TAE = (1 + r)<sup>12</sup> − 1</code>
<p>El tipo mensual r no tiene fórmula directa: se busca por tanteo hasta que los dos lados coinciden.</p>
<h2>Ejemplo</h2>
<p>10.000 € al 7 % a 60 meses con un 2 % de comisión de apertura: la cuota es de 198,01 € y recibes 9.800 €. Sin comisión, la TAE sería del 7,23 %; con ella sube al 8,1 % aproximadamente.</p>
<h2>Cómo interpretarla</h2>
<p>La TAE sirve para comparar préstamos con distintas comisiones y plazos: el más barato es el de TAE más baja. Una comisión pesa más cuanto más corto es el plazo. La TAE que publica el banco debe incluir los gastos obligatorios; si te exigen un seguro, inclúyelo en los gastos mensuales.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre TIN y TAE?", "El TIN es solo el interés. La TAE incluye además la frecuencia de pago, las comisiones y los gastos obligatorios, así que mide el coste real."),
            ("¿Por qué mi TAE es diferente de la del banco?", "El banco puede incluir gastos que no has escrito (seguros, comisiones de mantenimiento) o calcular con fechas exactas. La diferencia suele ser pequeña."),
            ("¿Y si no hay comisiones?", "Entonces la TAE solo depende del TIN y de la frecuencia de pago. Puedes verla en la calculadora de TAE a partir del TIN."),
        ],
        "relacionadas": ["tae", "prestamo-personal", "comparar-prestamos", "coste-total-hipoteca"],
    },
    {
        "slug": "coste-aval-bancario",
        "titulo": "Coste de un aval bancario",
        "titulo_seo": "Cuánto cuesta un aval bancario: comisión de apertura y de riesgo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula lo que pagas por un aval bancario para un alquiler, una obra o un contrato: comisión de apertura y comisión de riesgo trimestral con sus mínimos.",
        "palabras": ["coste aval bancario", "cuanto cuesta un aval", "comision aval bancario", "aval bancario alquiler", "comision de riesgo aval", "precio aval banco"],
        "intro": "Escribe el importe avalado, cuánto tiempo durará y las comisiones que te ofrece el banco. Verás lo que te cuesta en total y al año.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe avalado", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "meses", "etiqueta": "Duración del aval", "valor": 12, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "ap", "etiqueta": "Comisión de apertura o formalización", "valor": 0.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "apmin", "etiqueta": "Mínimo de la comisión de apertura", "valor": 60, "unidad": "€", "min": 0, "paso": 5},
            {"id": "riesgo", "etiqueta": "Comisión de riesgo anual", "valor": 1.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "rmin", "etiqueta": "Mínimo de la comisión de riesgo por trimestre", "valor": 30, "unidad": "€", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var A = Number(v.imp), m = Math.round(Number(v.meses));
if (!(A > 0)) return "Escribe el importe avalado.";
if (!(m >= 1)) return "Escribe la duración del aval.";
var ap = Math.max(A * (Number(v.ap) || 0) / 100, Number(v.apmin) || 0);
var q = Math.ceil(m / 3), rq = Math.max(A * (Number(v.riesgo) || 0) / 400, Number(v.rmin) || 0);
var tot = ap + rq * q;
return [
  ["Coste total del aval", tot, "eur"],
  ["Comisión de apertura", ap, "eur"],
  ["Comisión de riesgo por trimestre", rq, "eur"],
  ["Trimestres que pagas", q, "int"],
  ["Coste medio al año", tot / m * 12, "eur"],
  ["Coste al año sobre lo avalado", tot / m * 12 / A * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un aval bancario no es un préstamo: el banco se compromete a pagar si tú no cumples. Por ese riesgo cobra dos comisiones:</p>
<ul>
<li><strong>Apertura o formalización:</strong> un porcentaje del importe avalado, una sola vez, con un mínimo.</li>
<li><strong>Riesgo:</strong> un porcentaje anual que se cobra por trimestres empezados mientras el aval está vivo, también con un mínimo.</li>
</ul>
<code class="formula">Coste = máx(Importe × % apertura, mínimo) + trimestres × máx(Importe × % riesgo ÷ 4, mínimo)</code>
<h2>Ejemplo</h2>
<p>Aval de 20.000 € durante un año, con un 0,5 % de apertura (mínimo 60 €) y un 1,5 % anual de riesgo: 100 € de apertura y 75 € cada trimestre. En total, 400 € al año, un 2 % de lo avalado.</p>
<h2>Cómo interpretarlo</h2>
<p>Las comisiones dependen de cada banco y de tu perfil; muchos piden además que bloquees parte del dinero en una cuenta como garantía. Si el aval es para un alquiler, compara con un seguro de impago o un depósito adicional, que a veces sale más barato.</p>
""",
        "faq": [
            ("¿Se paga aunque no se use el aval?", "Sí. Las comisiones se pagan por tener el aval disponible, aunque nunca se ejecute."),
            ("¿Qué pasa si se ejecuta?", "El banco paga al beneficiario y tú pasas a deberle ese dinero al banco, con los intereses de demora que diga el contrato."),
            ("¿Cuándo deja de cobrarse?", "Cuando devuelves al banco el documento original del aval o el beneficiario lo cancela. Si te olvidas, se sigue cobrando cada trimestre."),
        ],
        "relacionadas": ["intereses-poliza-credito", "prestamo-personal", "descuento-pagare", "tae"],
    },
    {
        "slug": "prestamo-familiar",
        "titulo": "Préstamo entre familiares",
        "titulo_seo": "Préstamo entre familiares: cuota, intereses y qué pide Hacienda",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de un préstamo entre familiares o amigos, los intereses que declara quien presta y qué pasa si es sin intereses, con el modelo 600.",
        "palabras": ["prestamo entre familiares", "prestamo familiar hacienda", "prestamo a un hijo", "prestamo sin intereses familiar", "prestamo entre particulares modelo 600", "contrato prestamo familiar"],
        "intro": "Escribe cuánto prestas, el interés que habéis pactado (puede ser 0) y el plazo. Verás la cuota, los intereses y lo que tiene que hacer cada uno con Hacienda.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe prestado", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés pactado (0 si es sin intereses)", "valor": 0, "unidad": "%", "min": 0, "paso": 0.25},
            {"id": "anios", "etiqueta": "Plazo para devolverlo", "valor": 5, "unidad": "años", "min": 1, "max": 30, "paso": 1},
            {"id": "irpf", "etiqueta": "Tipo del IRPF del ahorro de quien presta", "valor": 19, "unidad": "%", "min": 0, "max": 30, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), t = (Number(v.tin) || 0) / 100, n = Math.round(Number(v.anios) * 12), irpf = (Number(v.irpf) || 0) / 100;
if (!(P > 0)) return "Escribe el importe prestado.";
if (!(n >= 1)) return "Escribe el plazo.";
function cuota(r) { var i = r / 12; return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
function int1(r) { var i = r / 12, c = cuota(r), s = P, I = 0; for (var k = 0; k < Math.min(12, n); k++) { var x = s * i; I += x; s -= c - x; } return I; }
var c = cuota(t), legal = 0.0325;
var r = [
  ["Cuota mensual", c, "eur"],
  ["Intereses totales", c * n - P, "eur"],
  ["Intereses del primer año (los declara quien presta)", int1(t), "eur"],
  ["IRPF aproximado de quien presta el primer año", int1(t) * irpf, "eur"],
  ["Impuesto de transmisiones (ITP)", 0, "eur"],
];
if (t < legal) r.push(["Intereses del primer año al interés legal (3,25 %), si Hacienda no acepta el pacto", int1(legal), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El préstamo se devuelve con cuotas mensuales iguales (sistema francés). Si es sin intereses, la cuota es simplemente el importe dividido entre el número de meses:</p>
<code class="formula">Cuota = Importe × i ÷ (1 − (1 + i)<sup>−n</sup>) · sin intereses: Cuota = Importe ÷ n</code>
<h2>Ejemplo</h2>
<p>Prestas 20.000 € a tu hijo sin intereses a 5 años: devuelve 333,33 € al mes. Si Hacienda considerara que el préstamo debía tener intereses y aplicara el interés legal (3,25 %), el primer año serían unos 595 € de intereses para quien presta.</p>
<h2>Qué pide Hacienda</h2>
<ul>
<li><strong>Contrato por escrito</strong> con importe, plazo, interés (o que es gratuito) y forma de devolución, y los pagos por transferencia. Sin papeles, Hacienda puede tratarlo como una donación, que paga el Impuesto de Donaciones.</li>
<li><strong>Modelo 600:</strong> los préstamos entre particulares están sujetos pero exentos del Impuesto de Transmisiones Patrimoniales (artículo 45.I.B.15 del <a href="https://www.boe.es/buscar/act.php?id=BOE-A-1993-25359" rel="nofollow">Real Decreto Legislativo 1/1993</a>), así que no se paga nada, pero se presenta el modelo 600 en la comunidad autónoma. Así el contrato queda fechado.</li>
<li><strong>IRPF:</strong> los intereses que cobra quien presta son rendimientos del capital mobiliario y tributan en la base del ahorro (19 % hasta 6.000 €). La <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764" rel="nofollow">Ley del IRPF</a> presume que los préstamos son retribuidos salvo prueba en contrario (artículo 6.5): el contrato que dice que es gratuito sirve como esa prueba.</li>
</ul>
<p>El interés legal del dinero es el 3,25 %, el de la Ley 31/2022 de Presupuestos para 2023, prorrogado en 2026 según el <a href="https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/guia-principales-novedades/otras-cuestiones-interes.html" rel="nofollow">manual de la Agencia Tributaria</a>.</p>
""",
        "faq": [
            ("¿Puedo prestar dinero a mi hijo sin intereses?", "Sí, siempre que se haga por escrito y se devuelva de verdad. Si no se devuelve, Hacienda puede considerarlo una donación."),
            ("¿Quien recibe el dinero tiene que declararlo?", "No es un ingreso para él, porque lo tiene que devolver. Los intereses que pague no le desgravan, salvo casos concretos como la antigua deducción por vivienda."),
            ("¿Dónde se presenta el modelo 600?", "En la oficina o sede electrónica de tributos de la comunidad autónoma donde vive quien recibe el préstamo, normalmente en los 30 días hábiles siguientes a firmarlo."),
        ],
        "relacionadas": ["prestamo-personal", "intereses-prestamo-por-dias", "cuadro-amortizacion-prestamo", "interes-de-demora"],
    },
    {
        "slug": "gastos-constitucion-hipoteca",
        "titulo": "Gastos de una hipoteca: quién paga qué",
        "titulo_seo": "Gastos de constitución de una hipoteca: qué pagas tú y qué el banco",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula los gastos de firmar una hipoteca (tasación, notaría, registro, gestoría e impuesto AJD) y qué parte pagas tú y cuál el banco según la ley.",
        "palabras": ["gastos hipoteca quien paga", "gastos de constitucion hipoteca", "gastos notaria hipoteca", "ajd hipoteca quien paga", "tasacion hipoteca quien paga", "ley 5/2019 gastos"],
        "intro": "Escribe el importe de la hipoteca y lo que te han presupuestado de cada gasto. Verás el total y cuánto te toca pagar a ti.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la hipoteca", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tas", "etiqueta": "Tasación", "valor": 350, "unidad": "€", "min": 0, "paso": 10},
            {"id": "copias", "etiqueta": "Copias de la escritura que pides tú", "valor": 30, "unidad": "€", "min": 0, "paso": 5},
            {"id": "not", "etiqueta": "Notaría de la hipoteca", "valor": 800, "unidad": "€", "min": 0, "paso": 10},
            {"id": "reg", "etiqueta": "Registro de la propiedad", "valor": 500, "unidad": "€", "min": 0, "paso": 10},
            {"id": "ges", "etiqueta": "Gestoría", "valor": 350, "unidad": "€", "min": 0, "paso": 10},
            {"id": "resp", "etiqueta": "Responsabilidad hipotecaria (veces el importe)", "valor": 1.5, "unidad": "veces", "min": 1, "max": 3, "paso": 0.05},
            {"id": "ajd", "etiqueta": "Tipo del AJD en tu comunidad", "valor": 1.5, "unidad": "%", "min": 0, "max": 3, "paso": 0.1},
        ],
        "calculo": r"""
var H = Number(v.imp);
if (!(H > 0)) return "Escribe el importe de la hipoteca.";
var tu = (Number(v.tas) || 0) + (Number(v.copias) || 0);
var AJD = H * (Number(v.resp) || 1) * (Number(v.ajd) || 0) / 100;
var banco = (Number(v.not) || 0) + (Number(v.reg) || 0) + (Number(v.ges) || 0) + AJD;
return [
  ["Lo que pagas tú", tu, "eur"],
  ["Lo que paga el banco", banco, "eur"],
  ["Impuesto AJD (lo paga el banco)", AJD, "eur"],
  ["Total de gastos de la hipoteca", tu + banco, "eur"],
  ["Tus gastos sobre el importe", tu / H * 100, "pct"],
];
""",
        "explicacion": """
<h2>Quién paga cada gasto</h2>
<ul>
<li><strong>Tasación:</strong> tú. Puedes aportar una tasación válida que ya tengas, y el banco no puede rechazarla si está homologada y vigente.</li>
<li><strong>Notaría de la hipoteca:</strong> el banco. Las copias que pidas tú, tú.</li>
<li><strong>Registro de la propiedad:</strong> el banco.</li>
<li><strong>Gestoría:</strong> el banco.</li>
<li><strong>Impuesto de Actos Jurídicos Documentados (AJD) de la hipoteca:</strong> el banco.</li>
</ul>
<p>El reparto lo fija el artículo 14.1.e) de la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2019-3814" rel="nofollow">Ley 5/2019 de crédito inmobiliario</a>, y el AJD lo paga el banco desde el <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2018-15344" rel="nofollow">Real Decreto-ley 17/2018</a>, que lo convirtió en sujeto pasivo del impuesto.</p>
<h2>Cómo se calcula el AJD</h2>
<code class="formula">AJD = Importe × responsabilidad hipotecaria × tipo de la comunidad</code>
<p>La base es la responsabilidad hipotecaria total (capital, intereses, costas…), que suele estar entre 1,3 y 1,6 veces el importe. El tipo lo fija cada comunidad autónoma, normalmente entre el 0,5 y el 1,5 %.</p>
<h2>Ejemplo</h2>
<p>Hipoteca de 150.000 €: tú pagas 380 € (tasación y copias). El banco paga unos 5.025 €, de los que 3.375 € son AJD.</p>
<p>Ojo: son los gastos de la <em>hipoteca</em>. Los de la <em>compraventa</em> (ITP o IVA, notaría y registro de la compra) los pagas tú.</p>
""",
        "faq": [
            ("¿Desde cuándo paga el banco estos gastos?", "El AJD desde el 10 de noviembre de 2018 y el resto desde el 16 de junio de 2019, cuando entró en vigor la Ley 5/2019."),
            ("¿Puedo reclamar los gastos de una hipoteca anterior?", "Si firmaste antes y pagaste gastos que hoy corresponden al banco, los tribunales han declarado abusivas muchas de esas cláusulas. Consulta a una asociación de consumidores o a un abogado."),
            ("¿El banco puede cobrarme estos gastos de otra forma?", "No puede repercutírtelos, pero sí cobrar una comisión de apertura, que debe incluir todos sus gastos de estudio y tramitación."),
        ],
        "relacionadas": ["coste-total-hipoteca", "hipoteca", "cambiar-hipoteca-de-banco", "hipoteca-segunda-vivienda"],
    },
    {
        "slug": "hipoteca-cuota-creciente",
        "titulo": "Préstamo con cuota creciente",
        "titulo_seo": "Hipoteca o préstamo con cuota creciente: cuota de cada año",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota inicial de una hipoteca o préstamo cuya cuota sube un porcentaje cada año, la del último año y los intereses frente a una cuota fija.",
        "palabras": ["cuota creciente", "hipoteca cuota creciente", "prestamo cuota progresiva", "cuota que sube cada año", "sistema de cuota creciente geometrica", "hipoteca para jovenes cuota baja al principio"],
        "intro": "Escribe el importe, el interés, el plazo y cuánto sube la cuota cada año. Verás con qué cuota empiezas, con cuál terminas y cuánto pagas de intereses.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "g", "etiqueta": "Subida de la cuota cada año", "valor": 2, "unidad": "%", "min": 0, "max": 10, "paso": 0.5},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, A = Math.round(Number(v.anios)), g = (Number(v.g) || 0) / 100;
if (!(P > 0)) return "Escribe el importe.";
if (!(A >= 1)) return "Escribe el plazo.";
var a12 = i === 0 ? 12 : (1 - Math.pow(1 + i, -12)) / i, f = 0, tot = 0;
for (var y = 0; y < A; y++) { f += Math.pow(1 + g, y) * a12 * Math.pow(1 + i, -12 * y); tot += Math.pow(1 + g, y) * 12; }
var c0 = P / f, n = A * 12;
var cf = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var s = P, neg = false;
for (var k = 0; k < n; k++) { s = s * (1 + i) - c0 * Math.pow(1 + g, Math.floor(k / 12)); if (k < 12 && s > P) neg = true; }
var r = [
  ["Cuota del primer año", c0, "eur"],
  ["Cuota del último año", c0 * Math.pow(1 + g, A - 1), "eur"],
  ["Intereses totales", c0 * tot - P, "eur"],
  ["Cuota fija equivalente", cf, "eur"],
  ["Intereses con cuota fija", cf * n - P, "eur"],
  ["Intereses de más por la cuota creciente", c0 * tot - cf * n, "eur"],
];
if (neg) r.push(["Aviso", "Al principio la cuota no cubre los intereses y la deuda crece", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un préstamo de cuota creciente, las 12 cuotas de cada año son iguales y cada año suben un porcentaje fijo g. La cuota inicial C se elige para que el valor actual de todas las cuotas sea igual al importe:</p>
<code class="formula">Importe = C × a<sub>12</sub> × Σ (1 + g)<sup>año</sup> ÷ (1 + i)<sup>12 × año</sup></code>
<p>donde i es el interés mensual y a<sub>12</sub> = (1 − (1 + i)<sup>−12</sup>) ÷ i es el valor de 12 cuotas de 1 €.</p>
<h2>Ejemplo</h2>
<p>150.000 € al 3 % a 25 años con una subida del 2 % anual: se empieza con unos 573 € al mes y se termina con unos 921 €. Con cuota fija serían 711,32 € todo el tiempo. La cuota creciente cuesta unos 6.700 € más de intereses, porque al principio se amortiza menos capital.</p>
<h2>Para quién tiene sentido</h2>
<p>Para quien espera que sus ingresos suban con los años (por ejemplo, al empezar a trabajar). Si los ingresos no suben, la cuota puede acabar siendo una carga. Si la subida es muy alta, las primeras cuotas pueden no cubrir los intereses y la deuda crece al principio.</p>
""",
        "faq": [
            ("¿Los bancos ofrecen cuota creciente?", "Hoy es poco habitual en hipotecas para particulares, pero se puede negociar y se usa en algunos préstamos a empresas y en financiación pública."),
            ("¿Es lo mismo que una hipoteca variable?", "No. En la variable la cuota cambia según el euríbor; en la creciente sube un porcentaje fijado desde el principio."),
            ("¿Puedo amortizar antes?", "Sí, igual que en cualquier préstamo, con la comisión que diga el contrato."),
        ],
        "relacionadas": ["hipoteca", "aportacion-creciente", "hipoteca-carencia", "cuadro-amortizacion-prestamo"],
    },
    {
        "slug": "financiar-coche-o-pagar-al-contado",
        "titulo": "¿Financiar el coche o pagarlo al contado?",
        "titulo_seo": "Financiar el coche o pagar al contado: qué sale más barato",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara pagar un coche al contado con aceptar la financiación del concesionario a cambio de un descuento: intereses, comisión y coste real de cada opción.",
        "palabras": ["financiar coche o pagar al contado", "descuento por financiar coche", "financiacion concesionario compensa", "comprar coche financiado o contado", "precio financiado coche"],
        "intro": "Escribe el precio al contado, el descuento que te hacen si financias, cuánto financias y las condiciones del préstamo. Verás qué opción te sale más barata.",
        "campos": [
            {"id": "pc", "etiqueta": "Precio pagando al contado", "valor": 20000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "desc", "etiqueta": "Descuento extra si financias", "valor": 1500, "unidad": "€", "min": 0, "paso": 100},
            {"id": "fin", "etiqueta": "Importe que financias", "valor": 15000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés de la financiación (TIN)", "valor": 8, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "meses", "etiqueta": "Plazo", "valor": 60, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "com", "etiqueta": "Comisión de apertura", "valor": 3, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "rent", "etiqueta": "Rentabilidad neta de tus ahorros", "valor": 2, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var Pc = Number(v.pc), D = Number(v.desc) || 0, F = Number(v.fin) || 0, i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.meses));
var com = F * (Number(v.com) || 0) / 100, r = Math.pow(1 + (Number(v.rent) || 0) / 100, 1 / 12) - 1;
if (!(Pc > 0)) return "Escribe el precio al contado.";
if (!(F > 0)) return "Escribe el importe que financias.";
if (!(n >= 1)) return "Escribe el plazo.";
var E = Pc - D - F;
if (E < 0) return "Financias más que el precio con descuento: revisa los importes.";
var c = i === 0 ? F / n : F * i / (1 - Math.pow(1 + i, -n));
var totF = E + com + c * n;
var vaF = E + com + (r === 0 ? c * n : c * (1 - Math.pow(1 + r, -n)) / r);
return [
  [vaF < Pc ? "Sale más barato financiar" : "Sale más barato pagar al contado", Math.abs(Pc - vaF), "eur"],
  ["Total pagado financiando", totF, "eur"],
  ["Diferencia con el precio al contado", totF - Pc, "eur"],
  ["Intereses", c * n - F, "eur"],
  ["Comisión de apertura", com, "eur"],
  ["Entrada que pagas hoy", E, "eur"],
  ["Cuota mensual", c, "eur"],
  ["Coste financiando en dinero de hoy", vaF, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Si financias, el coche cuesta menos (el precio al contado menos el descuento), pero pagas intereses y comisión. Se suma todo lo que pagarías:</p>
<code class="formula">Total financiando = Entrada + Comisión + Cuota × meses</code>
<p>Para comparar de forma justa, las cuotas futuras se pasan a dinero de hoy con la rentabilidad que sacarías a tus ahorros si no los gastaras: así se tiene en cuenta que el dinero que no pagas hoy puede seguir rindiendo.</p>
<h2>Ejemplo</h2>
<p>Coche de 20.000 € al contado, o 18.500 € financiando 15.000 € al 8 % a 5 años con un 3 % de comisión. Cuota de 304,15 €, 3.249 € de intereses y 450 € de comisión: pagas en total unos 22.200 €, 2.200 € más que al contado. Ni con un 2 % de rentabilidad en tus ahorros compensa.</p>
<h2>El truco de financiar y cancelar</h2>
<p>Algunos compradores aceptan la financiación para conseguir el descuento y la cancelan a los pocos meses. Antes, lee si el contrato obliga a mantener el préstamo un mínimo de tiempo y cuánto es la comisión por cancelar: en préstamos al consumo a tipo fijo no puede pasar del 1 % de lo amortizado si queda más de un año (<a href="https://www.boe.es/buscar/act.php?id=BOE-A-2011-10970" rel="nofollow">artículo 30 de la Ley 16/2011</a>).</p>
""",
        "faq": [
            ("¿Por qué los concesionarios descuentan si financias?", "Porque ganan una comisión con el préstamo. Ese descuento suele recuperarse con creces en intereses, comisión y seguros asociados."),
            ("¿Me pueden obligar a contratar un seguro?", "Pueden ofrecerlo, pero si es obligatorio su coste debe estar en la TAE. Pide siempre la TAE y el coste total por escrito."),
            ("¿Y si no tengo el dinero?", "Entonces compara la financiación del concesionario con un préstamo personal de tu banco usando la calculadora para comparar préstamos."),
        ],
        "relacionadas": ["cuota-prestamo-coche", "financiacion-cuota-final-coche", "renting-o-comprar-coche", "comparar-prestamos"],
    },
    {
        "slug": "coste-factoring",
        "titulo": "Coste del factoring",
        "titulo_seo": "Coste del factoring: cuánto cobro al anticipar mis facturas",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto cobras al ceder tus facturas a una entidad de factoring: anticipo, intereses, comisión de factoring y coste anual equivalente.",
        "palabras": ["coste factoring", "calcular factoring", "factoring sin recurso", "anticipar facturas coste", "comision factoring", "financiar facturas autonomo"],
        "intro": "Escribe el importe de las facturas, los días hasta que paga el cliente, el porcentaje que te anticipan, el interés y la comisión. Verás lo que cobras hoy y lo que te cuesta.",
        "campos": [
            {"id": "nom", "etiqueta": "Importe de las facturas", "valor": 20000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "dias", "etiqueta": "Días hasta el cobro", "valor": 60, "unidad": "días", "min": 1, "paso": 1},
            {"id": "ant", "etiqueta": "Porcentaje que te anticipan", "valor": 80, "unidad": "%", "min": 1, "max": 100, "paso": 5},
            {"id": "tipo", "etiqueta": "Interés anual sobre el anticipo", "valor": 6, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "com", "etiqueta": "Comisión de factoring sobre las facturas", "valor": 1, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var N = Number(v.nom), d = Number(v.dias), a = (Number(v.ant) || 0) / 100, t = (Number(v.tipo) || 0) / 100;
if (!(N > 0)) return "Escribe el importe de las facturas.";
if (!(d >= 1)) return "Escribe los días hasta el cobro.";
if (!(a > 0) || a > 1) return "El anticipo tiene que estar entre 1 y 100 %.";
var A = N * a, I = A * t * d / 360, C = N * (Number(v.com) || 0) / 100, hoy = A - I - C;
if (!(hoy > 0)) return "Con esos datos los costes se comen todo el anticipo.";
return [
  ["Dinero que cobras hoy", hoy, "eur"],
  ["Resto que cobras cuando paga el cliente", N - A, "eur"],
  ["Intereses", I, "eur"],
  ["Comisión de factoring", C, "eur"],
  ["Coste total", I + C, "eur"],
  ["Coste sobre las facturas", (I + C) / N * 100, "pct"],
  ["Coste anual equivalente (TAE)", (Math.pow(A / hoy, 365 / d) - 1) * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En el factoring cedes tus facturas a una entidad, que te adelanta una parte (el anticipo) y te paga el resto cuando cobra al cliente. Cobra intereses solo sobre el dinero anticipado y una comisión sobre el total de las facturas:</p>
<code class="formula">Intereses = Anticipo × interés × días ÷ 360 · Cobras hoy = Anticipo − Intereses − Comisión</code>
<p>El coste anual equivalente compara el anticipo con lo que recibes de verdad y lo pasa a un año:</p>
<code class="formula">TAE = (Anticipo ÷ Cobras hoy)<sup>365 ÷ días</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Facturas de 20.000 € a 60 días, con un 80 % de anticipo al 6 % y un 1 % de comisión: te adelantan 16.000 €, pagas 160 € de intereses y 200 € de comisión, cobras hoy 15.640 € y otros 4.000 € cuando pague el cliente. El coste anual equivalente es de casi el 15 %, porque la comisión pesa mucho en un plazo corto.</p>
<h2>Con recurso o sin recurso</h2>
<p>En el factoring <strong>sin recurso</strong>, si el cliente no paga por insolvencia, la pérdida es de la entidad: es más caro pero te protege. <strong>Con recurso</strong>, si el cliente no paga, tienes que devolver el anticipo, igual que en el descuento de pagarés.</p>
""",
        "faq": [
            ("¿Qué diferencia hay con el descuento de pagarés?", "El descuento adelanta un documento de cobro concreto y siempre es con recurso. El factoring gestiona tus facturas de forma continuada y puede incluir el cobro y la cobertura del impago."),
            ("¿El IVA de las facturas cuenta?", "Sí, se cede el importe total de la factura, IVA incluido. La comisión de factoring lleva IVA; los intereses, no."),
            ("¿Merece la pena para un autónomo?", "Si necesitas liquidez y tus clientes pagan a 60 o 90 días, puede ayudar. Compara su coste con una póliza de crédito."),
        ],
        "relacionadas": ["descuento-pagare", "intereses-poliza-credito", "descuento-pronto-pago", "coste-aval-bancario"],
    },
{
        "slug": "clausula-suelo-hipoteca",
        "titulo": "Calculadora de cláusula suelo y techo de una hipoteca",
        "titulo_seo": "Cláusula suelo: cuánto pagas de más en tu hipoteca variable",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de tu hipoteca variable con cláusula suelo o techo y cuánto pagas de más al mes y al año por culpa del suelo.",
        "palabras": ["clausula suelo", "calcular clausula suelo", "clausula techo hipoteca", "cuanto pago de mas clausula suelo", "devolucion clausula suelo", "suelo hipoteca euribor"],
        "intro": "Escribe lo que te queda por pagar, los años que faltan, el euríbor, el diferencial y el suelo y el techo de tu contrato. Verás qué interés te aplican y cuánto te cuesta el suelo.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital pendiente", "valor": 120000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "anios", "etiqueta": "Años que quedan", "valor": 20, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "eur", "etiqueta": "Euríbor", "valor": 2.2, "unidad": "%", "paso": 0.01},
            {"id": "dif", "etiqueta": "Diferencial", "valor": 0.75, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "suelo", "etiqueta": "Suelo del contrato", "valor": 3.5, "unidad": "%", "min": 0, "paso": 0.05, "ayuda": "Pon 0 si no tienes suelo."},
            {"id": "techo", "etiqueta": "Techo del contrato", "valor": 0, "unidad": "%", "min": 0, "paso": 0.05, "ayuda": "Pon 0 si no tienes techo."},
        ],
        "calculo": r"""
var C = Number(v.cap), n = Math.round(Number(v.anios) * 12), e = Number(v.eur) || 0, d = Number(v.dif) || 0, s = Number(v.suelo) || 0, t = Number(v.techo) || 0;
if (!(C > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe los años que quedan.";
if (t > 0 && s > t) return "El suelo no puede ser mayor que el techo.";
var libre = e + d, apl = libre;
if (s > 0 && apl < s) apl = s;
if (t > 0 && apl > t) apl = t;
var cuota = function (r) { var i = r / 1200; return Math.abs(i) < 1e-12 ? C / n : C * i / (1 - Math.pow(1 + i, -n)); };
var cA = cuota(apl), cL = cuota(Math.max(libre, 0)), dm = cA - cL;
var est = apl > libre ? "Se aplica el suelo" : (apl < libre ? "Se aplica el techo" : "No se aplica ni suelo ni techo");
return [
  ["Cuota que pagas", cA, "eur"],
  ["Interés aplicado", apl, "pct"],
  ["Interés sin suelo ni techo (euríbor + diferencial)", libre, "pct"],
  ["Cuota sin suelo ni techo", cL, "eur"],
  [dm >= 0 ? "Pagas de más al mes" : "Te ahorras al mes", Math.abs(dm), "eur"],
  [dm >= 0 ? "Pagas de más al año" : "Te ahorras al año", Math.abs(dm) * 12, "eur"],
  ["Situación", est, "texto"],
];
""",
        "explicacion": """
<h2>Cómo funciona la cláusula suelo</h2>
<p>En una hipoteca variable el interés es el euríbor más el diferencial. La cláusula suelo fija un mínimo: aunque el euríbor baje, nunca pagas menos de ese interés. La cláusula techo es lo contrario: un máximo que te protege si el euríbor sube mucho.</p>
<code class="formula">Interés aplicado = mín(máx(euríbor + diferencial, suelo), techo)</code>
<p>La cuota se calcula con el sistema francés sobre el capital pendiente y los meses que quedan. La diferencia entre la cuota con suelo y la cuota con el interés libre es lo que te cuesta la cláusula.</p>
<h2>Ejemplo</h2>
<p>120.000 € pendientes a 20 años, euríbor del 2,2 % y diferencial del 0,75 %: el interés libre sería del 2,95 %, pero con un suelo del 3,5 % pagas 695,95 € en lugar de 662,52 €. Son 33,43 € más al mes, unos 401 € al año.</p>
<h2>¿Se puede reclamar?</h2>
<p>El Tribunal Supremo declaró nulas en 2013 las cláusulas suelo que no se explicaron con transparencia, y el Tribunal de Justicia de la Unión Europea dijo en diciembre de 2016 que hay que devolver todo lo cobrado de más desde el principio. El <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2017-653" rel="nofollow">Real Decreto-ley 1/2017</a> regula cómo reclamarlo al banco antes de ir a juicio. Cada caso depende del contrato y de cómo se firmó: consulta con un abogado o una asociación de consumidores.</p>
""",
        "faq": [
            ("¿Cómo sé si mi hipoteca tiene cláusula suelo?", "Búscalo en la escritura, en el apartado de intereses variables: suele aparecer como «límite a la variación del tipo de interés» o «tipo mínimo»."),
            ("¿Cuánto me devolverían si la anulan?", "La diferencia entre lo que pagaste con el suelo y lo que habrías pagado sin él en cada revisión, más los intereses legales. Esta calculadora te da la diferencia del periodo actual."),
            ("¿El techo también es abusivo?", "Un techo muy alto apenas protege y suele ir de la mano de un suelo para aparentar equilibrio. Lo que se valora es si el banco te informó con claridad."),
        ],
        "relacionadas": ["euribor-revision-hipoteca", "hipoteca-fija-vs-variable", "cambiar-hipoteca-de-banco", "hipoteca"],
    },
    {
        "slug": "hipoteca-variable-escenarios-euribor",
        "titulo": "Cuota de la hipoteca variable con varios euríbor",
        "titulo_seo": "Cuota de mi hipoteca variable si el euríbor sube o baja: varios escenarios",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara de un vistazo la cuota de tu hipoteca variable con varios valores del euríbor: cuánto subiría o bajaría al mes y al año en cada escenario.",
        "palabras": ["cuota hipoteca si sube el euribor", "simulador euribor hipoteca", "escenarios euribor", "cuanto sube mi hipoteca", "hipoteca variable euribor 1 2 3 4", "subida euribor cuota"],
        "intro": "Escribe el capital que te queda, los años, tu diferencial, el euríbor de tu última revisión y los valores del euríbor que quieres probar.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital pendiente", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "anios", "etiqueta": "Años que quedan", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "dif", "etiqueta": "Diferencial", "valor": 0.8, "unidad": "%", "paso": 0.05},
            {"id": "act", "etiqueta": "Euríbor de tu última revisión", "valor": 2.2, "unidad": "%", "paso": 0.01},
            {"id": "esc", "etiqueta": "Euríbor que quieres probar (separados por espacios)", "tipo": "texto", "valor": "0 1 2 3 4 5", "ejemplo": "Por ejemplo: 0 1 2 3 4 5"},
        ],
        "calculo": r"""
var C = Number(v.cap), n = Math.round(Number(v.anios) * 12), d = Number(v.dif) || 0, a = Number(v.act) || 0;
if (!(C > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe los años que quedan.";
var esc = String(v.esc).split(/[\s;]+/).filter(function (x) { return x !== ""; }).map(function (x) { return parseFloat(x.replace(",", ".")); });
if (!esc.length || esc.some(function (x) { return !isFinite(x); })) return "Escribe los valores del euríbor separados por espacios, por ejemplo: 0 1 2 3 4.";
if (esc.length > 15) return "Prueba como máximo 15 valores.";
var cuota = function (r) { var i = Math.max(r, 0) / 1200; return i === 0 ? C / n : C * i / (1 - Math.pow(1 + i, -n)); };
var e = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €"; };
var p = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 3 }) + " %"; };
var c0 = cuota(a + d);
var r = [["Cuota actual (euríbor " + p(a) + ")", c0, "eur"]];
esc.forEach(function (x) {
  var c = cuota(x + d), df = c - c0;
  r.push(["Con euríbor al " + p(x) + " (interés " + p(Math.max(x + d, 0)) + ")", e(c) + " al mes · " + (df >= 0 ? "+" : "−") + e(Math.abs(df)) + " al mes · " + (df >= 0 ? "+" : "−") + e(Math.abs(df) * 12) + " al año", "texto"]);
});
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En cada revisión, el banco recalcula la cuota con el nuevo interés (euríbor + diferencial) sobre el capital que queda y los meses que faltan, con el sistema francés:</p>
<code class="formula">Cuota = C · i / (1 − (1 + i)<sup>−n</sup>)</code>
<p>donde <strong>C</strong> es el capital pendiente, <strong>i</strong> el interés anual entre 12 y <strong>n</strong> los meses que quedan. Si el euríbor más el diferencial queda por debajo de 0, se toma 0 %, porque la mayoría de contratos no permiten intereses negativos.</p>
<h2>Ejemplo</h2>
<p>150.000 € a 25 años con un diferencial del 0,8 % y el euríbor al 2,2 %: la cuota es de 711,32 €. Si el euríbor subiera al 4 %, la cuota pasaría a 859,50 €, unos 148 € más al mes. Si bajara al 1 %, quedaría en 621,28 €.</p>
<h2>Para qué sirve</h2>
<p>Para saber si tu presupuesto aguantaría una subida fuerte del euríbor y decidir si te conviene pasarte a tipo fijo o amortizar antes. Ten en cuenta que entre revisiones también baja el capital pendiente, así que las cifras reales serán algo menores en las próximas revisiones.</p>
""",
        "faq": [
            ("¿Qué euríbor se usa en la revisión?", "Normalmente el euríbor a 12 meses publicado uno o dos meses antes de la fecha de revisión. Lo dice tu escritura."),
            ("¿Cada cuánto cambia la cuota?", "Cada 6 o 12 meses, según el contrato. Entre revisiones la cuota no cambia aunque el euríbor se mueva."),
            ("¿Y si tengo cláusula suelo?", "Usa la calculadora de cláusula suelo: el interés nunca baja del suelo aunque el euríbor caiga."),
        ],
        "relacionadas": ["euribor-revision-hipoteca", "clausula-suelo-hipoteca", "hipoteca-fija-vs-variable", "hipoteca-mixta"],
    },
    {
        "slug": "prestamo-pagos-extra",
        "titulo": "Hipoteca o préstamo con pagos extra en las pagas",
        "titulo_seo": "Amortizar la hipoteca con las pagas extra de junio y diciembre: cuánto ahorro",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto antes terminas tu hipoteca o préstamo y cuántos intereses ahorras si haces pagos extra en junio y diciembre, cada trimestre o una vez al año.",
        "palabras": ["amortizar con pagas extra", "pagos extra hipoteca", "amortizar hipoteca cada año", "aportaciones extraordinarias prestamo", "reducir plazo hipoteca pagas extra", "amortizacion parcial periodica"],
        "intro": "Escribe el préstamo, el interés, el plazo y cuánto quieres pagar de más en ciertos meses. Verás en cuántos años lo terminas y cuánto te ahorras en intereses.",
        "campos": [
            {"id": "imp", "etiqueta": "Capital pendiente", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo que queda", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "extra", "etiqueta": "Pago extra cada vez", "valor": 1000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "cuando", "etiqueta": "Cuándo haces el pago extra", "tipo": "opciones", "valor": "6",
             "opciones": [("6", "Dos veces al año (junio y diciembre)"), ("12", "Una vez al año (diciembre)"), ("3", "Cada trimestre"), ("1", "Todos los meses")]},
            {"id": "com", "etiqueta": "Comisión por amortizar", "valor": 0, "unidad": "%", "min": 0, "paso": 0.05, "ayuda": "Lo que cobra el banco sobre cada pago extra. Pon 0 si no cobra."},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), X = Number(v.extra) || 0, k = Math.round(Number(v.cuando)) || 6, cm = (Number(v.com) || 0) / 100;
if (!(P > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe el plazo.";
var c = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var intBase = c * n - P;
var d = P, m = 0, intT = 0, extraT = 0, comT = 0;
while (d > 0.005 && m < n) {
  m++;
  var im = d * i; intT += im;
  var cap = Math.min(c - im, d); d -= cap;
  if (d > 0.005 && m % k === 0 && X > 0) { var x = Math.min(X, d); d -= x; extraT += x; comT += x * cm; }
}
var ah = intBase - intT - comT;
return [
  ["Intereses que te ahorras", ah, "eur"],
  ["Plazo con los pagos extra", m / 12, "anios"],
  ["Tiempo que acortas", (n - m) / 12, "anios"],
  ["Cuota mensual (no cambia)", c, "eur"],
  ["Intereses sin pagos extra", intBase, "eur"],
  ["Intereses con pagos extra", intT, "eur"],
  ["Total aportado en pagos extra", extraT, "eur"],
  ["Comisiones pagadas", comT, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se simula el préstamo mes a mes con el sistema francés. Cada mes pagas la cuota normal; en los meses elegidos haces además un pago extra que se descuenta directamente del capital. La cuota se mantiene, así que el préstamo se acaba antes:</p>
<code class="formula">Intereses del mes = deuda pendiente × TIN ÷ 12</code>
<p>El ahorro es la diferencia entre los intereses del préstamo original y los del préstamo con pagos extra, menos las comisiones que cobre el banco por amortizar.</p>
<h2>Ejemplo</h2>
<p>150.000 € al 3 % a 25 años (cuota de 711,32 €) con 1.000 € extra en junio y diciembre: terminas en 18 años y 8 meses en lugar de 25, y te ahorras unos 17.200 € de intereses.</p>
<h2>Comisiones</h2>
<p>En hipotecas firmadas desde junio de 2019, la comisión por amortizar parcialmente está limitada por la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2019-3814" rel="nofollow">Ley 5/2019</a>: en tipo variable, como máximo un 0,25 % los 3 primeros años o un 0,15 % los 5 primeros, y nada después; en tipo fijo, un 2 % los 10 primeros años y un 1,5 % después. Muchos bancos no cobran nada.</p>
""",
        "faq": [
            ("¿Es mejor reducir plazo o cuota?", "Reducir plazo ahorra más intereses. Reducir cuota te deja más dinero cada mes. Esta calculadora supone que mantienes la cuota y acortas el plazo."),
            ("¿Tengo que avisar al banco?", "Sí. Cada amortización anticipada se pide al banco, normalmente desde la banca online, indicando si quieres reducir plazo o cuota."),
            ("¿Y si en vez de amortizar invierto ese dinero?", "Depende de si la inversión rinde más que el interés de tu hipoteca después de impuestos. Compáralo con la calculadora de amortizar o invertir."),
        ],
        "relacionadas": ["amortizacion-anticipada", "pagar-mas-cada-mes-hipoteca", "pagar-hipoteca-o-invertir", "comision-amortizacion-anticipada"],
    },
    {
        "slug": "coste-real-prestamo-inflacion",
        "titulo": "Coste real de un préstamo descontando la inflación",
        "titulo_seo": "Interés real de un préstamo o hipoteca descontando la inflación",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el interés real de tu préstamo o hipoteca después de la inflación y cuánto te cuestan de verdad los intereses en dinero de hoy.",
        "palabras": ["interes real prestamo", "inflacion hipoteca", "coste real prestamo", "tipo de interes real", "deuda e inflacion", "hipoteca con inflacion alta"],
        "intro": "Escribe el préstamo, el interés, el plazo y la inflación que esperas. Verás el interés real y lo que pagas de verdad, en euros de hoy.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 6, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "anios", "etiqueta": "Plazo", "valor": 5, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "inf", "etiqueta": "Inflación media esperada", "valor": 2.5, "unidad": "%", "paso": 0.1},
        ],
        "calculo": r"""
var P = Number(v.imp), t = (Number(v.tin) || 0) / 100, n = Math.round(Number(v.anios) * 12), pi = (Number(v.inf) || 0) / 100;
if (!(P > 0)) return "Escribe el importe del préstamo.";
if (!(n >= 1)) return "Escribe el plazo.";
if (!(pi > -1)) return "La inflación no puede ser −100 % o menos.";
var i = t / 12, c = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var q = Math.pow(1 + pi, 1 / 12) - 1;
var vr = q === 0 ? c * n : c * (1 - Math.pow(1 + q, -n)) / q;
var tae = Math.pow(1 + i, 12) - 1, real = (1 + tae) / (1 + pi) - 1;
return [
  ["Interés real anual", real * 100, "pct"],
  ["Cuota mensual", c, "eur"],
  ["Intereses que pagas (en euros de cada momento)", c * n - P, "eur"],
  ["Lo que devuelves en euros de hoy", vr, "eur"],
  ["Coste real en euros de hoy", vr - P, "eur"],
  ["Valor de la última cuota en euros de hoy", c / Math.pow(1 + q, n), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con inflación, cada euro que devuelves en el futuro vale menos que un euro de hoy. Por eso el coste real de un préstamo es menor que los intereses que pagas. El interés real se obtiene con la fórmula de Fisher, a partir del interés efectivo anual del préstamo:</p>
<code class="formula">Interés real = (1 + interés efectivo) ÷ (1 + inflación) − 1</code>
<p>Para el coste en euros de hoy, cada cuota se divide por la inflación acumulada hasta el mes en que se paga, y se suman todas.</p>
<h2>Ejemplo</h2>
<p>20.000 € al 6 % a 5 años: la cuota es de 386,66 € y pagas 3.199 € de intereses. Con una inflación media del 2,5 %, lo que devuelves equivale a unos 21.800 € de hoy: el coste real se queda en unos 1.800 €, y el interés real es de alrededor del 3,6 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el interés real es negativo, la inflación «se come» la deuda: devuelves menos poder adquisitivo del que te prestaron. Esto solo te favorece si tus ingresos suben con la inflación; si tu sueldo se queda igual, la cuota pesa lo mismo cada mes.</p>
""",
        "faq": [
            ("¿Qué inflación pongo?", "Una media razonable para el plazo del préstamo. El objetivo del Banco Central Europeo es el 2 % a medio plazo."),
            ("¿Con hipoteca variable también funciona?", "Solo como aproximación, porque el interés cambia en cada revisión y suele moverse con la inflación."),
            ("¿Por qué uso la TAE y no el TIN?", "Porque la inflación es una tasa anual efectiva. Se compara con el interés efectivo anual del préstamo, que incluye el pago mensual."),
        ],
        "relacionadas": ["rentabilidad-real-inflacion", "inflacion", "prestamo-personal", "perdida-poder-adquisitivo"],
    },
    {
        "slug": "hipoteca-o-alquiler-cuota",
        "titulo": "¿Qué piso podría comprar pagando lo mismo que de alquiler?",
        "titulo_seo": "Cuota de hipoteca frente a alquiler: qué piso compro pagando lo mismo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula qué precio de vivienda podrías pagar con una cuota de hipoteca igual a tu alquiler y cuánto ahorro necesitas para la entrada y los gastos.",
        "palabras": ["cuota hipoteca vs alquiler", "pago lo mismo de alquiler que de hipoteca", "que piso puedo comprar con mi alquiler", "hipoteca o alquiler", "cuota hipoteca igual alquiler"],
        "intro": "Escribe el alquiler que pagas, las condiciones de la hipoteca y, si quieres, el precio de un piso que te interese. Verás qué vivienda podrías comprar y cuánto ahorro te haría falta.",
        "campos": [
            {"id": "alq", "etiqueta": "Alquiler que pagas al mes", "valor": 900, "unidad": "€", "min": 0, "paso": 10},
            {"id": "tin", "etiqueta": "Interés de la hipoteca (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "fin", "etiqueta": "Porcentaje del precio que financia el banco", "valor": 80, "unidad": "%", "min": 1, "max": 100, "paso": 5},
            {"id": "gas", "etiqueta": "Impuestos y gastos de compra", "valor": 10, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "precio", "etiqueta": "Precio de un piso que te interesa (opcional)", "valor": 0, "unidad": "€", "min": 0, "paso": 1000},
        ],
        "calculo": r"""
var A = Number(v.alq), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), f = (Number(v.fin) || 0) / 100, g = (Number(v.gas) || 0) / 100, Pr = Number(v.precio) || 0;
if (!(A > 0)) return "Escribe el alquiler que pagas.";
if (!(n >= 1)) return "Escribe el plazo.";
if (!(f > 0 && f <= 1)) return "El porcentaje financiado tiene que estar entre 1 y 100 %.";
var factor = i === 0 ? n : (1 - Math.pow(1 + i, -n)) / i;
var L = A * factor, precio = L / f;
var r = [
  ["Precio de vivienda con cuota igual a tu alquiler", precio, "eur0"],
  ["Hipoteca que pedirías", L, "eur0"],
  ["Entrada", precio - L, "eur0"],
  ["Impuestos y gastos", precio * g, "eur0"],
  ["Ahorro que necesitas", precio - L + precio * g, "eur0"],
];
if (Pr > 0) {
  var c = Pr * f / factor;
  r.push(["Cuota del piso que te interesa", c, "eur"]);
  r.push([c > A ? "Pagarías más que de alquiler" : "Pagarías menos que de alquiler", Math.abs(c - A), "eur"]);
  r.push(["Ahorro necesario para ese piso", Pr * (1 - f + g), "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se busca el préstamo cuya cuota, con el sistema francés, es igual a tu alquiler. Es la fórmula de la cuota al revés:</p>
<code class="formula">Préstamo = Alquiler × (1 − (1 + i)<sup>−n</sup>) ÷ i · Precio = Préstamo ÷ % financiado</code>
<p>donde <strong>i</strong> es el TIN entre 12 y <strong>n</strong> los meses del plazo. La entrada es la parte del precio que no financia el banco, y a ella se suman los impuestos y gastos de la compra.</p>
<h2>Ejemplo</h2>
<p>Con un alquiler de 900 € y una hipoteca al 2,8 % a 30 años, la cuota de 900 € corresponde a un préstamo de unos 219.000 €. Si el banco financia el 80 %, podrías comprar un piso de unos 274.000 €, pero necesitarías unos 82.000 € ahorrados entre la entrada y un 10 % de gastos.</p>
<h2>Lo que no se ve en la cuota</h2>
<p>Ser propietario tiene gastos que el inquilino no paga: IBI, comunidad, seguro de hogar, derramas y reparaciones, que pueden sumar un 1-2 % del valor de la vivienda al año. Para una comparación completa, usa la calculadora de alquilar o comprar.</p>
""",
        "faq": [
            ("¿Cuánto financian los bancos?", "Normalmente hasta el 80 % del valor de tasación o del precio, el menor de los dos. Más solo con avales o programas para jóvenes."),
            ("¿Qué gastos tiene comprar un piso?", "El ITP o el IVA según sea de segunda mano o nuevo, más notaría, registro y gestoría. En total, entre un 8 y un 12 % del precio según la comunidad."),
            ("¿El banco me dará esa hipoteca?", "Los bancos suelen pedir que la cuota no pase del 30-35 % de tus ingresos netos. Compruébalo con la calculadora de cuánta hipoteca puedo pagar."),
        ],
        "relacionadas": ["alquilar-o-comprar", "cuanta-hipoteca-puedo-pagar", "ahorro-entrada-piso", "hipoteca"],
    },
{
        "slug": "aplazamiento-deuda-hacienda",
        "titulo": "Intereses de aplazar o fraccionar una deuda con Hacienda",
        "titulo_seo": "Intereses de un aplazamiento o fraccionamiento con Hacienda 2026",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula los intereses y el importe de cada plazo si fraccionas una deuda con la Agencia Tributaria, con el interés de demora o el legal si das aval.",
        "palabras": ["fraccionar deuda hacienda", "aplazamiento hacienda intereses", "fraccionamiento agencia tributaria", "aplazar pago renta intereses", "aplazamiento sin garantia 50000", "calculadora aplazamiento aeat"],
        "intro": "Escribe la deuda, en cuántos plazos mensuales quieres pagarla y cuándo vence el primero. Verás los intereses y cuánto pagarás en cada plazo.",
        "campos": [
            {"id": "deuda", "etiqueta": "Deuda con Hacienda", "valor": 6000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "n", "etiqueta": "Número de plazos mensuales", "valor": 12, "unidad": "plazos", "min": 1, "max": 72, "paso": 1},
            {"id": "m0", "etiqueta": "Meses desde el fin del plazo voluntario hasta el primer pago", "valor": 1, "unidad": "meses", "min": 0, "paso": 1},
            {"id": "gar", "etiqueta": "Garantía", "tipo": "opciones", "valor": "4.0625",
             "opciones": [("4.0625", "Sin garantía u otra garantía: interés de demora (4,0625 %)"), ("3.25", "Aval bancario o seguro de caución: interés legal (3,25 %)")]},
        ],
        "calculo": r"""
var D = Number(v.deuda), n = Math.round(Number(v.n)), m0 = Math.max(0, Math.round(Number(v.m0) || 0)), r = Number(v.gar) / 100;
if (!(D > 0)) return "Escribe la deuda.";
if (!(n >= 1 && n <= 72)) return "El número de plazos tiene que estar entre 1 y 72.";
var fr = D / n, tot = 0, pri = 0, ult = 0;
for (var k = 1; k <= n; k++) {
  var it = fr * r * (m0 + k - 1) / 12; tot += it;
  if (k === 1) pri = fr + it;
  if (k === n) ult = fr + it;
}
var r2 = [
  ["Intereses totales", tot, "eur"],
  ["Total a pagar", D + tot, "eur"],
  ["Principal de cada plazo", fr, "eur"],
  ["Primer plazo (con intereses)", pri, "eur"],
  ["Último plazo (con intereses)", ult, "eur"],
  ["Interés aplicado", r * 100, "pct"],
];
if (D > 50000 && r > 0.04) r2.push(["Aviso", "Por encima de 50.000 € Hacienda suele pedir garantía", "texto"]);
return r2;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cuando fraccionas una deuda con la Agencia Tributaria, cada plazo paga una parte igual de la deuda más los intereses de esa parte, contados desde el día siguiente al fin del plazo voluntario hasta el día en que vence ese plazo:</p>
<code class="formula">Intereses del plazo k = (Deuda ÷ n) × interés × meses hasta su vencimiento ÷ 12</code>
<p>Por eso los últimos plazos llevan más intereses que los primeros. Hacienda calcula por días, así que sus cifras pueden diferir unos céntimos.</p>
<h2>Qué interés se aplica</h2>
<p>Según el <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2003-23186#a65" rel="nofollow">artículo 65 de la Ley General Tributaria</a>, el aplazamiento devenga el interés de demora (4,0625 %), salvo que se garantice con aval de un banco o sociedad de garantía recíproca o con seguro de caución: entonces se aplica el interés legal del dinero (3,25 %). Son los tipos vigentes en 2026, los de la Ley de Presupuestos de 2023 prorrogada, según la <a href="https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/guia-principales-novedades/otras-cuestiones-interes.html" rel="nofollow">Agencia Tributaria</a>. Desde la Orden HFP/311/2023, las deudas de hasta 50.000 € se pueden aplazar sin aportar garantía (<a href="https://sede.agenciatributaria.gob.es/Sede/deudas-apremios-embargos-subastas/pagar-aplazar-consultar.html" rel="nofollow">sede de la Agencia Tributaria</a>).</p>
<h2>Ejemplo</h2>
<p>6.000 € en 12 plazos mensuales, el primero un mes después del fin del plazo voluntario, sin garantía: cada plazo devuelve 500 € y los intereses suman unos 132 €. El primer plazo es de 501,69 € y el último de 520,31 €.</p>
""",
        "faq": [
            ("¿Puedo fraccionar la declaración de la renta?", "Si sale a pagar, puedes pagarla en dos plazos sin intereses (60 % y 40 %). Si necesitas más plazos, pides un aplazamiento o fraccionamiento y pagas intereses."),
            ("¿Qué pasa si no pago un plazo?", "Hacienda puede dar por vencido el fraccionamiento y reclamar lo que quede en periodo ejecutivo, con recargos."),
            ("¿Se pueden aplazar todas las deudas?", "No. Por ejemplo, las retenciones e ingresos a cuenta que debe ingresar una empresa no se pueden aplazar salvo excepciones."),
        ],
        "relacionadas": ["interes-de-demora", "intereses-prestamo-por-dias", "impuesto-ganancias-ahorro", "prestamo-personal"],
    },
{
        "slug": "financiacion-sin-intereses-tae",
        "titulo": "TAE real de una financiación «sin intereses»",
        "titulo_seo": "Financiación al 0 % con comisión: cuál es la TAE real",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la TAE real de una compra a plazos «sin intereses» o al 0 % TIN que cobra comisión de apertura o gastos, y cuánto pagas de más.",
        "palabras": ["financiacion sin intereses tae", "0 % tin tae", "financiacion 0 comision apertura", "compra a plazos sin intereses", "tae real financiacion", "pagar en 12 meses sin intereses"],
        "intro": "Escribe el precio, los meses, el TIN (0 si dicen «sin intereses») y las comisiones. Verás la cuota, cuánto pagas de más y la TAE real.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe que financias", "valor": 1000, "unidad": "€", "min": 0, "paso": 10},
            {"id": "n", "etiqueta": "Número de cuotas mensuales", "valor": 12, "unidad": "meses", "min": 1, "max": 120, "paso": 1},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 0, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "com", "etiqueta": "Comisión de apertura", "valor": 3, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "fijo", "etiqueta": "Otros gastos al firmar", "valor": 0, "unidad": "€", "min": 0, "paso": 1},
            {"id": "cm", "etiqueta": "Gasto o seguro mensual obligatorio", "valor": 0, "unidad": "€", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var P = Number(v.imp), n = Math.round(Number(v.n)), i = (Number(v.tin) || 0) / 1200;
var G = P * (Number(v.com) || 0) / 100 + (Number(v.fijo) || 0), m = Number(v.cm) || 0;
if (!(P > 0)) return "Escribe el importe que financias.";
if (!(n >= 1)) return "Escribe el número de cuotas.";
if (G >= P) return "Los gastos iniciales no pueden ser mayores que el importe.";
var c = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)), pago = c + m, neto = P - G;
var va = function (r) { return r === 0 ? pago * n : pago * (1 - Math.pow(1 + r, -n)) / r; };
var lo = 0, hi = 1;
if (va(0) <= neto) lo = hi = 0;
else for (var k = 0; k < 200; k++) { var mid = (lo + hi) / 2; if (va(mid) > neto) lo = mid; else hi = mid; }
var tae = (Math.pow(1 + (lo + hi) / 2, 12) - 1) * 100, tot = pago * n + G;
return [
  ["TAE real", tae, "pct"],
  ["Cuota mensual", pago, "eur"],
  ["Total que pagas", tot, "eur"],
  ["Pagas de más sobre el precio", tot - P, "eur"],
  ["Comisión y gastos al firmar", G, "eur"],
  ["Intereses", c * n - P, "eur"],
];
""",
        "explicacion": """
<h2>Por qué «sin intereses» no siempre es gratis</h2>
<p>Muchas tiendas financian «al 0 %», pero cobran una comisión de apertura o gastos de gestión. Aunque el TIN sea 0, pagas más de lo que te prestan, y eso tiene un coste que la TAE recoge. La TAE es el interés anual que hace que lo que recibes neto valga lo mismo que todas las cuotas:</p>
<code class="formula">Importe − gastos iniciales = Σ cuota ÷ (1 + r)<sup>k</sup> · TAE = (1 + r)<sup>12</sup> − 1</code>
<p>El tipo mensual <strong>r</strong> se busca por tanteo, igual que hacen los bancos.</p>
<h2>Ejemplo</h2>
<p>1.000 € en 12 cuotas al 0 % TIN con un 3 % de comisión de apertura: pagas 12 cuotas de 83,33 € y 30 € al firmar, en total 1.030 €. Como en la práctica te prestan 970 €, la TAE real es de casi el 5,8 %.</p>
<h2>Fíjate en la TAE</h2>
<p>En los créditos al consumo, la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2011-10970" rel="nofollow">Ley 16/2011</a> obliga a informar de la TAE, que debe incluir las comisiones y los gastos obligatorios, como un seguro que te exijan para darte la financiación. Pídela siempre por escrito antes de firmar.</p>
""",
        "faq": [
            ("¿Qué es mejor, 0 % TIN con comisión o un pequeño interés sin comisión?", "Compara la TAE de las dos: la que tenga la TAE más baja es la más barata a igualdad de plazo."),
            ("¿La comisión es mayor si el plazo es corto?", "La comisión cuesta lo mismo en euros, pero en un plazo corto pesa más por año, así que la TAE sube."),
            ("¿Y si pago antes de tiempo?", "La comisión de apertura no se devuelve, así que la financiación te sale aún más cara en proporción."),
        ],
        "relacionadas": ["financiar-compra-a-plazos", "tae-prestamo-comisiones", "tae", "coste-minicredito"],
    },
    {
        "slug": "hipoteca-mas-prestamo-entrada",
        "titulo": "Hipoteca más préstamo personal para la entrada",
        "titulo_seo": "Pedir un préstamo personal para la entrada del piso: cuota total y coste",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto pagarías al mes si pides una hipoteca del 80 % y un préstamo personal para la entrada y los gastos que no cubren tus ahorros.",
        "palabras": ["prestamo personal para la entrada", "financiar la entrada del piso", "hipoteca y prestamo personal", "no tengo ahorros para la entrada", "pagar entrada piso con prestamo", "cuota hipoteca mas prestamo"],
        "intro": "Escribe el precio del piso, tus ahorros y las condiciones de la hipoteca y del préstamo personal. Verás cuánto tendrías que pedir y la cuota total al mes.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la vivienda", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "ah", "etiqueta": "Ahorros que aportas", "valor": 25000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "gas", "etiqueta": "Impuestos y gastos de compra", "valor": 10, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "fin", "etiqueta": "Porcentaje que financia la hipoteca", "valor": 80, "unidad": "%", "min": 1, "max": 100, "paso": 5},
            {"id": "th", "etiqueta": "Interés de la hipoteca (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "ah2", "etiqueta": "Plazo de la hipoteca", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "tp", "etiqueta": "Interés del préstamo personal (TIN)", "valor": 7, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "ap", "etiqueta": "Plazo del préstamo personal", "valor": 8, "unidad": "años", "min": 1, "max": 10, "paso": 1},
        ],
        "calculo": r"""
var Pr = Number(v.precio), A = Number(v.ah) || 0, g = (Number(v.gas) || 0) / 100, f = (Number(v.fin) || 0) / 100;
if (!(Pr > 0)) return "Escribe el precio de la vivienda.";
if (!(f > 0 && f <= 1)) return "El porcentaje financiado tiene que estar entre 1 y 100 %.";
var cuota = function (P, t, a) { var i = t / 1200, n = Math.round(a * 12); return P <= 0 ? 0 : (i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n))); };
var H = Pr * f, nec = Pr * (1 - f) + Pr * g, L = Math.max(nec - A, 0);
var ch = cuota(H, Number(v.th) || 0, Number(v.ah2)), cp = cuota(L, Number(v.tp) || 0, Number(v.ap));
var r = [
  ["Cuota total al mes", ch + cp, "eur"],
  ["Préstamo personal que necesitas", L, "eur0"],
  ["Hipoteca", H, "eur0"],
  ["Cuota de la hipoteca", ch, "eur"],
  ["Cuota del préstamo personal", cp, "eur"],
  ["Intereses del préstamo personal", cp * Math.round(Number(v.ap) * 12) - L, "eur"],
  ["Entrada y gastos que hay que pagar", nec, "eur0"],
];
if (L === 0) r.push(["Aviso", "Tus ahorros cubren la entrada y los gastos: no necesitas préstamo personal", "texto"]);
else r.push(["Cuota a partir del año " + (Math.round(Number(v.ap)) + 1) + " (solo hipoteca)", ch, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La hipoteca suele cubrir como máximo el 80 % del precio. El resto del precio, más los impuestos y gastos de la compra, tiene que salir de tus ahorros; lo que falte lo pedirías con un préstamo personal:</p>
<code class="formula">Préstamo personal = precio × (1 − % financiado) + gastos − ahorros</code>
<p>Las dos cuotas se calculan con el sistema francés y se suman. Cuando terminas el préstamo personal, solo queda la cuota de la hipoteca.</p>
<h2>Ejemplo</h2>
<p>Piso de 200.000 € con 25.000 € de ahorro y un 10 % de gastos: la hipoteca es de 160.000 € y te faltan 35.000 €. Con la hipoteca al 2,8 % a 30 años (657,43 €) y el préstamo al 7 % a 8 años (477,18 €), pagarías unos 1.135 € al mes los primeros 8 años.</p>
<h2>Antes de hacerlo</h2>
<p>Los bancos miran tu endeudamiento total: con las dos cuotas juntas, es fácil pasar del 35 % de los ingresos y que te denieguen la hipoteca. Además, algunos bancos no conceden la hipoteca si la entrada sale de otro préstamo. Pregúntalo antes y compara con opciones como los avales públicos para jóvenes.</p>
""",
        "faq": [
            ("¿El banco sabrá que la entrada es un préstamo?", "Normalmente sí, porque consulta la CIRBE y tus movimientos. Ocultarlo no suele funcionar y puede hacer que te denieguen la hipoteca."),
            ("¿No es mejor una hipoteca del 100 %?", "Si te la conceden, suele tener mejor interés que un préstamo personal. Pero el banco solo la da con avales o perfiles muy solventes."),
            ("¿Qué gastos tiene comprar un piso?", "El ITP o el IVA, más notaría, registro y gestoría: entre un 8 y un 12 % del precio según la comunidad."),
        ],
        "relacionadas": ["hipoteca", "ahorro-entrada-piso", "porcentaje-financiacion-hipoteca", "prestamo-personal"],
    },
    {
        "slug": "precio-maximo-vivienda-ahorros",
        "titulo": "¿Qué piso puedo comprar con mis ahorros y mi sueldo?",
        "titulo_seo": "Qué precio de piso puedo comprar con mis ahorros y mis ingresos",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el precio máximo de vivienda que puedes comprar según tus ahorros para la entrada y los gastos y según la cuota que te permiten tus ingresos.",
        "palabras": ["que piso puedo comprar", "precio maximo vivienda ahorros", "cuanto piso puedo comprar con mi sueldo", "cuanto ahorro necesito para comprar un piso", "piso que me puedo permitir"],
        "intro": "Escribe tus ahorros, tus ingresos netos al mes y las condiciones de la hipoteca. Verás el precio máximo que te permiten los ahorros y el que te permite el sueldo.",
        "campos": [
            {"id": "ah", "etiqueta": "Ahorros para la compra", "valor": 50000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "ing", "etiqueta": "Ingresos netos al mes (de todos los compradores)", "valor": 2500, "unidad": "€", "min": 0, "paso": 50},
            {"id": "pct", "etiqueta": "Porcentaje máximo de los ingresos para la cuota", "valor": 35, "unidad": "%", "min": 1, "max": 60, "paso": 1},
            {"id": "deu", "etiqueta": "Otras deudas que pagas al mes", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
            {"id": "tin", "etiqueta": "Interés de la hipoteca (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "fin", "etiqueta": "Porcentaje que financia el banco", "valor": 80, "unidad": "%", "min": 1, "max": 100, "paso": 5},
            {"id": "gas", "etiqueta": "Impuestos y gastos de compra", "valor": 10, "unidad": "%", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var A = Number(v.ah) || 0, I = Number(v.ing) || 0, p = (Number(v.pct) || 0) / 100, D = Number(v.deu) || 0;
var i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), f = (Number(v.fin) || 0) / 100, g = (Number(v.gas) || 0) / 100;
if (!(A > 0)) return "Escribe tus ahorros.";
if (!(I > 0)) return "Escribe tus ingresos netos.";
if (!(n >= 1)) return "Escribe el plazo.";
if (!(f > 0 && f <= 1)) return "El porcentaje financiado tiene que estar entre 1 y 100 %.";
if (1 - f + g <= 0) return "Con un 100 % de financiación y sin gastos, los ahorros no ponen límite: escribe los gastos de compra.";
var porAh = A / (1 - f + g);
var cmax = Math.max(I * p - D, 0), fac = i === 0 ? n : (1 - Math.pow(1 + i, -n)) / i, porIng = cmax * fac / f;
var pr = Math.min(porAh, porIng), H = pr * f;
var cuota = H / fac;
return [
  ["Precio máximo de vivienda", pr, "eur0"],
  ["Precio máximo según tus ahorros", porAh, "eur0"],
  ["Precio máximo según tus ingresos", porIng, "eur0"],
  ["Lo que te limita", porAh <= porIng ? "Los ahorros" : "Los ingresos", "texto"],
  ["Hipoteca", H, "eur0"],
  ["Cuota mensual", cuota, "eur"],
  ["Cuota máxima que te permiten los ingresos", cmax, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para comprar un piso hacen falta dos cosas: ahorros para la parte que no financia el banco más los gastos, e ingresos suficientes para pagar la cuota. Cada una pone un límite al precio:</p>
<code class="formula">Por ahorros: precio = ahorros ÷ (1 − % financiado + % gastos)</code>
<code class="formula">Por ingresos: precio = (ingresos × % máximo − otras deudas) × (1 − (1 + i)<sup>−n</sup>) ÷ i ÷ % financiado</code>
<p>El precio que te puedes permitir es el menor de los dos.</p>
<h2>Ejemplo</h2>
<p>Con 50.000 € ahorrados, 2.500 € netos al mes y una hipoteca al 2,8 % a 30 años: los ahorros dan para un piso de 166.667 € (con un 20 % de entrada y un 10 % de gastos), y los ingresos, con una cuota del 35 %, para uno de unos 266.000 €. El límite son los ahorros: piso de 166.667 € con una cuota de 547,86 €.</p>
<h2>Qué porcentaje de los ingresos usar</h2>
<p>Muchos bancos no conceden la hipoteca si las cuotas de todas tus deudas superan el 30-40 % de tus ingresos netos. El Banco de España recomienda tener en cuenta también posibles subidas del interés si la hipoteca es variable.</p>
""",
        "faq": [
            ("¿Cuánto tengo que tener ahorrado?", "Como regla general, alrededor del 30 % del precio: un 20 % de entrada y un 10 % de impuestos y gastos."),
            ("¿Cuentan las pagas extra en los ingresos?", "Usa los ingresos netos anuales divididos entre 12, así las pagas extra quedan repartidas."),
            ("¿Y si somos dos?", "Suma los ingresos netos de los dos y los ahorros de los dos. El banco valorará la solvencia conjunta."),
        ],
        "relacionadas": ["cuanta-hipoteca-puedo-pagar", "ahorro-entrada-piso", "hipoteca-o-alquiler-cuota", "anos-sueldo-comprar-piso"],
    },
    {
        "slug": "deuda-sin-pagar-crecimiento",
        "titulo": "¿Cuánto crece una deuda si no la pago?",
        "titulo_seo": "Cuánto crece una deuda con intereses si no pago nada",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto crece una deuda si dejas de pagar y se acumulan los intereses, con interés simple o compuesto, y en cuántos años se duplica.",
        "palabras": ["cuanto crece una deuda", "deuda sin pagar intereses", "intereses acumulados deuda", "deuda tarjeta sin pagar", "cuanto se duplica una deuda", "interes compuesto deuda"],
        "intro": "Escribe lo que debes, el interés anual y el tiempo sin pagar. Verás cuánto deberás y cuánto son intereses.",
        "campos": [
            {"id": "d", "etiqueta": "Deuda actual", "valor": 3000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "t", "etiqueta": "Interés anual (TIN)", "valor": 20, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "anios", "etiqueta": "Tiempo sin pagar", "valor": 3, "unidad": "años", "min": 0, "paso": 0.5},
            {"id": "cap", "etiqueta": "Cómo se acumulan los intereses", "tipo": "opciones", "valor": "12",
             "opciones": [("12", "Compuesto, cada mes (tarjetas y préstamos)"), ("1", "Compuesto, cada año"), ("0", "Interés simple (no se suman a la deuda)")]},
        ],
        "calculo": r"""
var D = Number(v.d), t = (Number(v.t) || 0) / 100, a = Number(v.anios) || 0, k = Number(v.cap);
if (!(D > 0)) return "Escribe la deuda.";
if (!(a > 0)) return "Escribe el tiempo sin pagar.";
var F = k === 0 ? D * (1 + t * a) : D * Math.pow(1 + t / k, k * a);
var dup = t <= 0 ? null : (k === 0 ? 1 / t : Math.log(2) / (k * Math.log(1 + t / k)));
var r = [
  ["Deuda al final", F, "eur"],
  ["Intereses acumulados", F - D, "eur"],
  ["La deuda crece un", (F / D - 1) * 100, "pct"],
  ["Intereses del primer mes", D * t / 12, "eur"],
];
if (dup) r.push(["Años hasta que la deuda se duplica", dup, "anios"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Si no pagas, los intereses se van sumando. Con interés compuesto, los intereses de cada periodo se añaden a la deuda y generan a su vez intereses:</p>
<code class="formula">Compuesto: deuda final = D × (1 + TIN ÷ k)<sup>k × años</sup> · Simple: deuda final = D × (1 + TIN × años)</code>
<p>donde <strong>k</strong> es el número de veces al año que se suman los intereses (12 si es cada mes).</p>
<h2>Ejemplo</h2>
<p>3.000 € al 20 % que se capitalizan cada mes: en 3 años debes unos 5.439 €, es decir, 2.439 € de intereses. A ese ritmo, la deuda se duplica en menos de 3 años y medio.</p>
<h2>Lo que no incluye</h2>
<p>Si dejas de pagar, además de los intereses ordinarios suelen aplicarse intereses de demora y comisiones por impago, y la deuda puede acabar en un fichero de morosos. En las hipotecas sobre la vivienda, el interés de demora está limitado a tres puntos más que el ordinario. Si no puedes pagar, habla cuanto antes con el acreedor para pactar un plan.</p>
""",
        "faq": [
            ("¿Pueden cobrarme intereses sobre los intereses?", "Sí, si el contrato lo dice: es la capitalización de intereses, habitual en tarjetas de crédito y préstamos."),
            ("¿Prescribe una deuda?", "Las deudas personales sin plazo especial prescriben a los 5 años en el derecho común, pero cualquier reclamación interrumpe el plazo."),
            ("¿Qué deudas pago primero?", "Las de interés más alto. Usa el plan para pagar deudas con el método avalancha."),
        ],
        "relacionadas": ["plan-pagar-deudas", "deuda-tarjeta", "tarjeta-revolving-coste", "interes-compuesto"],
    },
    {
        "slug": "adelanto-nomina-coste",
        "titulo": "Coste de un adelanto de nómina",
        "titulo_seo": "Adelanto de nómina: cuánto cuesta y cuál es su TAE",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto te cuesta un adelanto de nómina del banco, la empresa o una app, con comisión e intereses, y cuál es su TAE equivalente.",
        "palabras": ["adelanto de nomina", "anticipo de nomina coste", "adelanto nomina tae", "anticipo nomina comision", "adelantar sueldo app", "anticipo de nomina banco"],
        "intro": "Escribe cuánto te adelantan, la comisión, el interés si lo hay y los días hasta que cobras la nómina. Verás lo que pagas y la TAE equivalente.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del adelanto", "valor": 600, "unidad": "€", "min": 0, "paso": 10},
            {"id": "comp", "etiqueta": "Comisión en porcentaje", "valor": 2, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "come", "etiqueta": "Comisión fija", "valor": 0, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 0, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "dias", "etiqueta": "Días hasta cobrar la nómina", "valor": 20, "unidad": "días", "min": 1, "max": 365, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), d = Number(v.dias);
if (!(P > 0)) return "Escribe el importe del adelanto.";
if (!(d >= 1)) return "Escribe los días hasta la nómina.";
var C = P * (Number(v.comp) || 0) / 100 + (Number(v.come) || 0), I = P * (Number(v.tin) || 0) / 100 * d / 365, tot = C + I;
if (tot >= P) return "El coste no puede ser mayor que el adelanto.";
return [
  ["Coste del adelanto", tot, "eur"],
  ["TAE equivalente", (Math.pow(P / (P - C), 365 / d) * Math.pow(1 + (Number(v.tin) || 0) / 100 * d / 365, 365 / d) - 1) * 100, "pct"],
  ["Comisión", C, "eur"],
  ["Intereses", I, "eur"],
  ["Te descuentan de la nómina", P + I, "eur"],
  ["Coste sobre lo adelantado", tot / P * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El adelanto se devuelve de una vez, cuando cobras la nómina. El coste es la comisión (fija o en porcentaje) más los intereses de los días que pasan:</p>
<code class="formula">Coste = comisión + importe × TIN × días ÷ 365</code>
<p>Para compararlo con otros préstamos se pasa a TAE: se mira lo que recibes de verdad (el importe menos la comisión que pagas al principio) frente a lo que devuelves, y se lleva a un año.</p>
<code class="formula">TAE = (importe ÷ (importe − comisión))<sup>365 ÷ días</sup> × (1 + TIN × días ÷ 365)<sup>365 ÷ días</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Un adelanto de 600 € con un 2 % de comisión, sin intereses, a 20 días: pagas 12 € de comisión. Parece poco, pero como el plazo es tan corto, la TAE equivalente es de casi el 45 %.</p>
<h2>Cuándo tiene sentido</h2>
<p>Para un imprevisto puntual puede ser más barato que entrar en descubierto o usar la tarjeta revolving. Si lo necesitas cada mes, es señal de que hace falta ajustar el presupuesto o tener un pequeño fondo de emergencia. Si es la empresa quien te adelanta la nómina, el <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430#a29" rel="nofollow">artículo 29 del Estatuto de los Trabajadores</a> te da derecho a pedir anticipos de lo ya trabajado, y normalmente sin coste.</p>
""",
        "faq": [
            ("¿Mi empresa me puede adelantar la nómina?", "Sí: el Estatuto de los Trabajadores te permite pedir un anticipo a cuenta del trabajo ya hecho, sin esperar al día de pago."),
            ("¿Los bancos cobran por adelantar la nómina?", "Algunos lo ofrecen gratis a clientes con la nómina domiciliada; otros cobran comisión o intereses. Mira las condiciones."),
            ("¿Por qué la TAE es tan alta si la comisión es pequeña?", "Porque la comisión se paga por pocos días. Si repitieras ese coste todo el año, sería ese porcentaje."),
        ],
        "relacionadas": ["coste-minicredito", "fondo-de-emergencia", "intereses-prestamo-por-dias", "presupuesto-diario-fin-de-mes"],
    },
{
        "slug": "prestamo-estudios",
        "titulo": "Préstamo para estudios o máster con carencia",
        "titulo_seo": "Préstamo para estudios o un máster: cuota durante y después de estudiar",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de un préstamo para estudios o un máster con carencia mientras estudias: lo que pagas durante los estudios, la cuota después y los intereses.",
        "palabras": ["prestamo para estudios", "prestamo master", "prestamo universitario carencia", "financiar un master", "prestamo estudiantes cuota", "prestamo estudios carencia"],
        "intro": "Escribe cuánto pides, el interés, los años que dura la carencia mientras estudias y el plazo para devolverlo después. Verás qué pagas en cada etapa.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 12000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "car", "etiqueta": "Carencia mientras estudias", "valor": 2, "unidad": "años", "min": 0, "max": 6, "paso": 0.5},
            {"id": "tipo", "etiqueta": "Durante la carencia", "tipo": "opciones", "valor": "parcial",
             "opciones": [("parcial", "Pago solo los intereses"), ("total", "No pago nada (los intereses se suman)")]},
            {"id": "dev", "etiqueta": "Plazo para devolverlo después", "valor": 6, "unidad": "años", "min": 1, "max": 20, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, c = Math.round((Number(v.car) || 0) * 12), n = Math.round(Number(v.dev) * 12), tot = v.tipo === "total";
if (!(P > 0)) return "Escribe el importe.";
if (!(n >= 1)) return "Escribe el plazo para devolverlo.";
var D = tot ? P * Math.pow(1 + i, c) : P, cc = tot ? 0 : P * i;
var q = i === 0 ? D / n : D * i / (1 - Math.pow(1 + i, -n));
var pagado = cc * c + q * n;
return [
  ["Cuota después de estudiar", q, "eur"],
  ["Cuota mientras estudias", cc, "eur"],
  ["Deuda al terminar la carencia", D, "eur"],
  ["Intereses totales", pagado - P, "eur"],
  ["Total que devuelves", pagado, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Muchos préstamos para estudios tienen una carencia mientras estudias. En la <strong>carencia parcial</strong> pagas solo los intereses y la deuda no cambia. En la <strong>carencia total</strong> no pagas nada, pero los intereses se suman a la deuda cada mes:</p>
<code class="formula">Deuda tras carencia total = P × (1 + i)<sup>meses de carencia</sup></code>
<p>Después, la deuda se devuelve con cuota fija (sistema francés) en el plazo elegido.</p>
<h2>Ejemplo</h2>
<p>12.000 € al 5 % con 2 años de carencia parcial y 6 años para devolverlo: pagas 50 € al mes mientras estudias y luego 193,26 € al mes. Con carencia total, la deuda llega a unos 13.259 € y la cuota sube a 213,54 €.</p>
<h2>Antes de pedirlo</h2>
<p>Mira primero las becas del Ministerio y de tu comunidad, y si tu universidad o escuela ofrece pago fraccionado sin intereses. Compara siempre la TAE de los préstamos y si exigen avalista.</p>
""",
        "faq": [
            ("¿Necesito avalista?", "Muchos bancos lo piden a estudiantes sin ingresos. Algunos préstamos con acuerdos con universidades no lo exigen."),
            ("¿Es mejor carencia parcial o total?", "La parcial sale más barata en total, porque los intereses no crecen. La total solo compensa si de verdad no puedes pagar nada mientras estudias."),
            ("¿Puedo devolverlo antes?", "Sí. En préstamos al consumo la comisión por amortizar antes tiene un máximo legal del 1 % (o del 0,5 % si queda menos de un año)."),
        ],
        "relacionadas": ["hipoteca-carencia", "prestamo-personal", "ahorro-estudios-hijos", "amortizacion-anticipada"],
    },
    {
        "slug": "tarjeta-credito-pago-aplazado",
        "titulo": "Aplazar una compra con la tarjeta de crédito",
        "titulo_seo": "Aplazar un pago con tarjeta de crédito: cuotas, intereses y TAE",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto pagas si aplazas una compra con la tarjeta de crédito en varias cuotas: cuota mensual, intereses, comisión y TAE real.",
        "palabras": ["aplazar pago tarjeta credito", "fraccionar compra tarjeta", "pago aplazado tarjeta intereses", "aplazar compra en cuotas", "tarjeta credito cuotas tae", "fraccionar recibo tarjeta"],
        "intro": "Escribe el importe de la compra, en cuántas cuotas la aplazas, el interés y la comisión que cobra el banco por aplazar.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la compra", "valor": 900, "unidad": "€", "min": 0, "paso": 10},
            {"id": "n", "etiqueta": "Número de cuotas", "valor": 6, "unidad": "meses", "min": 1, "max": 60, "paso": 1},
            {"id": "tin", "etiqueta": "Interés del aplazamiento (TIN)", "valor": 18, "unidad": "%", "min": 0, "paso": 0.5},
            {"id": "com", "etiqueta": "Comisión por aplazar", "valor": 1.5, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var P = Number(v.imp), n = Math.round(Number(v.n)), i = (Number(v.tin) || 0) / 1200, C = P * (Number(v.com) || 0) / 100;
if (!(P > 0)) return "Escribe el importe de la compra.";
if (!(n >= 1)) return "Escribe el número de cuotas.";
if (C >= P) return "La comisión no puede ser mayor que la compra.";
var q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)), neto = P - C;
var va = function (r) { return r === 0 ? q * n : q * (1 - Math.pow(1 + r, -n)) / r; };
var lo = 0, hi = 1;
if (va(0) <= neto) hi = 0;
else for (var k = 0; k < 200; k++) { var m = (lo + hi) / 2; if (va(m) > neto) lo = m; else hi = m; }
return [
  ["Cuota mensual", q, "eur"],
  ["Intereses", q * n - P, "eur"],
  ["Comisión", C, "eur"],
  ["Coste total del aplazamiento", q * n - P + C, "eur"],
  ["Total que pagas", q * n + C, "eur"],
  ["TAE real", (Math.pow(1 + (lo + hi) / 2, 12) - 1) * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al aplazar una compra, el banco la convierte en un pequeño préstamo con cuota fija (sistema francés) y suele cobrar una comisión que se carga en el primer recibo:</p>
<code class="formula">Cuota = P · i / (1 − (1 + i)<sup>−n</sup>)</code>
<p>La TAE real tiene en cuenta la comisión: es el interés anual que iguala lo que te financian, menos la comisión, con todas las cuotas.</p>
<h2>Ejemplo</h2>
<p>Una compra de 900 € aplazada en 6 cuotas al 18 % con un 1,5 % de comisión: pagas 157,98 € al mes, 47,90 € de intereses y 13,50 € de comisión. Son 61,40 € de coste y una TAE real de alrededor del 26 %.</p>
<h2>Aplazar no es lo mismo que revolving</h2>
<p>Al aplazar una compra concreta sabes la cuota y cuándo terminas. En el pago revolving pagas una cuota fija o un porcentaje de toda la deuda de la tarjeta, y cada compra nueva alarga la deuda: es mucho más caro y difícil de controlar. Si tu tarjeta está en modo revolving, compruébalo con la calculadora de tarjeta revolving.</p>
""",
        "faq": [
            ("¿Es mejor aplazar con la tarjeta o pedir un préstamo?", "Para importes pequeños y pocos meses, aplazar puede ser cómodo. Para importes grandes, un préstamo personal suele tener mejor TAE."),
            ("¿Puedo cancelar el aplazamiento antes?", "Normalmente sí, desde la app del banco, pagando lo pendiente. La comisión de aplazamiento ya pagada no se devuelve."),
            ("¿Las compras en 3 plazos sin intereses son gratis?", "Solo si no hay comisión. Con comisión tienen coste: compruébalo con la calculadora de TAE de una financiación sin intereses."),
        ],
        "relacionadas": ["tarjeta-revolving-coste", "financiacion-sin-intereses-tae", "deuda-tarjeta", "financiar-compra-a-plazos"],
    },
    {
        "slug": "seguro-vida-hipoteca-coste",
        "titulo": "Seguro de vida de la hipoteca: prima única o prima anual",
        "titulo_seo": "Seguro de vida de la hipoteca: prima única financiada o prima anual, qué sale mejor",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara el coste del seguro de vida de la hipoteca pagado con prima única financiada en el préstamo o con prima anual, contando los intereses.",
        "palabras": ["seguro de vida hipoteca prima unica", "prima unica o anual seguro vida", "seguro vida hipoteca coste", "prima unica financiada hipoteca", "seguro vinculado hipoteca"],
        "intro": "Escribe la prima única que te ofrecen, cuántos años cubre y si la financias en la hipoteca, y la prima anual de la alternativa. Verás cuál te sale más barata.",
        "campos": [
            {"id": "pu", "etiqueta": "Prima única", "valor": 4000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "anios", "etiqueta": "Años que cubre la prima única", "valor": 10, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "finan", "etiqueta": "La prima única", "tipo": "opciones", "valor": "si", "opciones": [("si", "Se financia en la hipoteca"), ("no", "La pago al contado")]},
            {"id": "tin", "etiqueta": "Interés de la hipoteca (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "plazo", "etiqueta": "Plazo de la hipoteca", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "pa", "etiqueta": "Prima anual de la alternativa (primer año)", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
            {"id": "var", "etiqueta": "Variación anual de la prima anual", "valor": 0, "unidad": "%", "paso": 0.5, "ayuda": "Positiva si sube con la edad, negativa si baja con el capital pendiente."},
        ],
        "calculo": r"""
var PU = Number(v.pu), a = Math.round(Number(v.anios)), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.plazo) * 12), PA = Number(v.pa) || 0, g = (Number(v.var) || 0) / 100;
if (!(PU > 0)) return "Escribe la prima única.";
if (!(a >= 1)) return "Escribe los años que cubre.";
if (!(n >= 1)) return "Escribe el plazo de la hipoteca.";
var cu = 0, extra = 0;
if (v.finan === "si") { extra = i === 0 ? PU / n : PU * i / (1 - Math.pow(1 + i, -n)); cu = extra * n; } else cu = PU;
var ca = 0;
for (var k = 0; k < a; k++) ca += PA * Math.pow(1 + g, k);
var r = [
  [cu <= ca ? "Sale más barata la prima única" : "Sale más barata la prima anual", Math.abs(ca - cu), "eur"],
  ["Coste real de la prima única", cu, "eur"],
  ["Coste de las primas anuales en esos años", ca, "eur"],
];
if (v.finan === "si") {
  r.push(["Intereses por financiar la prima", cu - PU, "eur"]);
  r.push(["Sube la cuota de la hipoteca", extra, "eur"]);
  if (n > a * 12) r.push(["Años pagando la prima tras acabar la cobertura", (n - a * 12) / 12, "anios"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con <strong>prima única</strong> pagas de una vez el seguro de varios años. Si se financia en la hipoteca, se suma al préstamo y la pagas con intereses durante todo el plazo, aunque la cobertura acabe mucho antes:</p>
<code class="formula">Coste prima única financiada = cuota extra × meses de la hipoteca</code>
<p>Con <strong>prima anual</strong> pagas cada año. Se suman las primas de los años que cubriría la prima única, con la subida o bajada anual que indiques.</p>
<h2>Ejemplo</h2>
<p>Una prima única de 4.000 € para 10 años, financiada en una hipoteca al 2,8 % a 30 años, sube la cuota 16,44 € y acaba costando unos 5.917 €, de los que 1.917 € son intereses. Diez primas anuales de 300 € suman 3.000 €: la prima anual sale unos 2.900 € más barata.</p>
<h2>Lo que conviene saber</h2>
<p>El banco puede ofrecerte un interés más bajo si contratas su seguro, pero no puede obligarte a contratarlo con él: puedes presentar una póliza de otra aseguradora con coberturas equivalentes, según la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2019-3814" rel="nofollow">Ley 5/2019 de crédito inmobiliario</a>. Si amortizas o cambias la hipoteca de banco, pregunta por la devolución de la parte de prima única no consumida.</p>
""",
        "faq": [
            ("¿Es obligatorio el seguro de vida en la hipoteca?", "No es obligatorio por ley, pero el banco puede exigirlo o bonificar el interés si lo contratas. Si lo exige, puedes elegir la aseguradora."),
            ("¿Por qué la prima única sale tan cara?", "Porque al financiarla pagas intereses durante todo el plazo de la hipoteca, a menudo muchos años después de que el seguro haya terminado."),
            ("¿La prima anual sube cada año?", "Depende de la póliza: en unas sube con la edad y en otras baja porque el capital asegurado es el pendiente de la hipoteca."),
        ],
        "relacionadas": ["hipoteca-bonificada-compensa", "seguro-vida-capital", "coste-total-hipoteca", "gastos-constitucion-hipoteca"],
    },
    {
        "slug": "hipoteca-autopromocion",
        "titulo": "Hipoteca de autopromoción: intereses durante la obra",
        "titulo_seo": "Hipoteca autopromotor: intereses durante la construcción y cuota final",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula los intereses que pagas mientras se construye tu casa con una hipoteca de autopromoción por certificaciones, y la cuota al terminar la obra.",
        "palabras": ["hipoteca autopromocion", "hipoteca autopromotor", "prestamo construccion vivienda", "intereses durante la obra", "hipoteca por certificaciones", "construir casa hipoteca"],
        "intro": "Escribe el importe de la hipoteca, el interés, cuánto dura la obra, en cuántas entregas se cobra y el plazo para devolverla. Verás cuánto pagas durante la obra y después.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe total de la hipoteca", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "obra", "etiqueta": "Duración de la obra", "valor": 12, "unidad": "meses", "min": 1, "max": 60, "paso": 1},
            {"id": "ent", "etiqueta": "Número de entregas (certificaciones de obra)", "valor": 4, "min": 1, "max": 24, "paso": 1},
            {"id": "anios", "etiqueta": "Plazo para devolverla después de la obra", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, M = Math.round(Number(v.obra)), E = Math.round(Number(v.ent)), n = Math.round(Number(v.anios) * 12);
if (!(P > 0)) return "Escribe el importe.";
if (!(M >= 1)) return "Escribe la duración de la obra.";
if (!(E >= 1 && E <= M)) return "Las entregas tienen que ser entre 1 y los meses de obra.";
if (!(n >= 1)) return "Escribe el plazo.";
var t = P / E, I = 0, dis = 0, pmax = 0;
for (var m = 0; m < M; m++) {
  if (m % Math.round(M / E) === 0 && dis < P - 1e-6) dis = Math.min(P, dis + t);
  if (m === M - 1) dis = P;
  I += dis * i;
  pmax = Math.max(pmax, dis * i);
}
var q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
return [
  ["Intereses durante la obra", I, "eur"],
  ["Cuota al terminar la obra", q, "eur"],
  ["Cuota de intereses en el último mes de obra", pmax, "eur"],
  ["Importe de cada entrega", t, "eur"],
  ["Intereses si cobraras todo al principio", P * i * M, "eur"],
  ["Ahorro por cobrar por certificaciones", P * i * M - I, "eur"],
];
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>En una hipoteca de autopromoción el banco no te da todo el dinero al principio. Lo entrega por partes, a medida que el arquitecto certifica que la obra avanza. Mientras dura la obra sueles pagar solo los intereses del dinero ya entregado:</p>
<code class="formula">Intereses del mes = dinero entregado × TIN ÷ 12</code>
<p>Al terminar la obra empieza la amortización normal, con cuota fija sobre el importe total. Esta calculadora reparte las entregas a partes iguales y a intervalos regulares, y supone que la última llega como tarde en el último mes de obra.</p>
<h2>Ejemplo</h2>
<p>200.000 € al 3 % en una obra de 12 meses con 4 entregas de 50.000 € (meses 1, 4, 7 y 10): pagas unos 3.750 € de intereses durante la obra, frente a 6.000 € si recibieras todo al principio. Después, la cuota a 30 años es de 843,21 €.</p>
<h2>Antes de firmar</h2>
<p>Los bancos suelen financiar un porcentaje del coste de la obra y del valor del terreno, y piden el proyecto, la licencia de obras y el presupuesto. Ten en cuenta que cada certificación puede llevar una tasación, que también tiene coste.</p>
""",
        "faq": [
            ("¿Qué es una certificación de obra?", "Un documento del arquitecto o del director de obra que acredita lo que se ha construido. El banco entrega dinero según esas certificaciones."),
            ("¿Necesito tener el terreno pagado?", "Normalmente sí, o al menos una parte. El terreno sirve como garantía y como tu aportación inicial."),
            ("¿Puedo pedir carencia durante la obra?", "Es lo habitual: durante la construcción solo pagas intereses, como en una carencia parcial."),
        ],
        "relacionadas": ["hipoteca-carencia", "hipoteca", "coste-total-hipoteca", "metros-cubicos-hormigon"],
    },
    {
        "slug": "hipoteca-inversa",
        "titulo": "Calculadora de hipoteca inversa (orientativa)",
        "titulo_seo": "Hipoteca inversa: renta mensual y deuda que quedaría (cálculo orientativo)",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula de forma orientativa la renta mensual de una hipoteca inversa según el valor de tu casa, y la deuda que quedaría para los herederos.",
        "palabras": ["hipoteca inversa", "calculadora hipoteca inversa", "renta hipoteca inversa", "hipoteca inversa mayores 65", "cuanto me dan por hipoteca inversa", "hipoteca inversa herederos"],
        "intro": "Escribe el valor de la vivienda, el porcentaje que te prestaría el banco, el interés y los años que quieres cobrar la renta. Verás la renta mensual y la deuda que se acumularía.",
        "campos": [
            {"id": "val", "etiqueta": "Valor de tasación de la vivienda", "valor": 250000, "unidad": "€", "min": 0, "paso": 5000},
            {"id": "pct", "etiqueta": "Porcentaje que presta el banco", "valor": 30, "unidad": "%", "min": 1, "max": 80, "paso": 1, "ayuda": "Depende sobre todo de tu edad: cuanto mayor eres, más alto. Pide la cifra a la entidad."},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "anios", "etiqueta": "Años cobrando la renta", "valor": 15, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "rev", "etiqueta": "Revalorización anual de la vivienda", "valor": 2, "unidad": "%", "paso": 0.5},
        ],
        "calculo": r"""
var V = Number(v.val), p = (Number(v.pct) || 0) / 100, i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), g = (Number(v.rev) || 0) / 100;
if (!(V > 0)) return "Escribe el valor de la vivienda.";
if (!(p > 0 && p < 1)) return "El porcentaje tiene que estar entre 1 y 80 %.";
if (!(n >= 1)) return "Escribe los años cobrando la renta.";
var L = V * p, R = i === 0 ? L / n : L * i / (Math.pow(1 + i, n) - 1);
var Vf = V * Math.pow(1 + g, n / 12);
return [
  ["Renta mensual", R, "eur"],
  ["Total que cobras", R * n, "eur0"],
  ["Deuda al final (lo cobrado más intereses)", L, "eur0"],
  ["Intereses acumulados", L - R * n, "eur0"],
  ["Valor estimado de la vivienda entonces", Vf, "eur0"],
  ["Lo que quedaría para los herederos", Vf - L, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>En una hipoteca inversa, una persona mayor recibe dinero del banco con la garantía de su vivienda, sin dejar de vivir en ella y sin pagar cuotas. La deuda (lo cobrado más los intereses) crece con los años y la pagan los herederos al fallecer el titular, vendiendo la casa o con su propio dinero. Está regulada en la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2007-20910" rel="nofollow">disposición adicional primera de la Ley 41/2007</a>, para mayores de 65 años o personas con dependencia severa o gran dependencia.</p>
<h2>Cómo se calcula aquí</h2>
<p>Se supone que el banco presta como máximo un porcentaje del valor de tasación y que la renta mensual es la que, con los intereses acumulados, llega justo a ese máximo al final del periodo:</p>
<code class="formula">Renta = máximo × i ÷ ((1 + i)<sup>n</sup> − 1)</code>
<h2>Ejemplo</h2>
<p>Una casa de 250.000 € en la que el banco presta el 30 % (75.000 €) al 5 %, cobrando durante 15 años: la renta es de unos 280 € al mes. En total cobras unos 50.500 € y el resto de la deuda son intereses. Si la casa se revaloriza un 2 % al año, valdría unos 336.000 € y quedarían unos 261.000 € para los herederos.</p>
<h2>Importante</h2>
<p>Es un cálculo orientativo: las entidades usan tablas de esperanza de vida, a veces combinan la hipoteca con un seguro de renta vitalicia, y cobran comisiones y tasación. La ley exige que recibas asesoramiento independiente antes de firmar. Compárala con otras opciones, como la venta de la nuda propiedad o una renta vitalicia.</p>
""",
        "faq": [
            ("¿Pierdo la casa con una hipoteca inversa?", "No: sigues siendo el propietario y puedes vivir en ella. La deuda se salda al fallecer, con la venta de la casa o con dinero de los herederos."),
            ("¿Y si vivo más años que la renta pactada?", "Si la renta es temporal, deja de cobrarse al terminar el plazo, pero sigues en tu casa. Por eso algunas se combinan con una renta vitalicia."),
            ("¿Qué pasa si la deuda supera el valor de la casa?", "Los herederos pueden aceptar la herencia a beneficio de inventario: responden de la deuda solo con los bienes heredados."),
        ],
        "relacionadas": ["retiro-mensual-capital", "revalorizacion-vivienda", "jubilacion-anticipada-puente", "valor-futuro-renta"],
    },
    {
        "slug": "tasa-de-usura-prestamo",
        "titulo": "¿Es usurario mi préstamo o mi tarjeta revolving?",
        "titulo_seo": "Calculadora de usura: ¿es usurario el interés de mi tarjeta revolving o préstamo?",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara la TAE de tu tarjeta revolving o préstamo con el tipo medio del Banco de España y mira si supera el criterio de usura del Tribunal Supremo.",
        "palabras": ["usura", "tarjeta revolving usura", "interes usurario", "calculadora usura", "tipo medio banco de españa", "reclamar revolving", "ley de usura"],
        "intro": "Elige el tipo de crédito, escribe la TAE de tu contrato y el tipo medio del Banco de España del mes en que lo firmaste. Verás la diferencia y si supera el criterio del Supremo.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de crédito", "tipo": "opciones", "valor": "rev", "opciones": [("rev", "Tarjeta de crédito revolving"), ("con", "Otro crédito al consumo o préstamo personal")]},
            {"id": "tae", "etiqueta": "TAE de tu contrato", "valor": 27, "unidad": "%", "min": 0, "paso": 0.01},
            {"id": "media", "etiqueta": "Tipo medio del Banco de España cuando firmaste", "valor": 20, "unidad": "%", "min": 0, "paso": 0.01, "ayuda": "Búscalo en las estadísticas de tipos de interés del Banco de España para tu tipo de crédito y el mes de la firma. El valor por defecto es solo un ejemplo."},
            {"id": "deuda", "etiqueta": "Deuda media pendiente (opcional)", "valor": 3000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var t = Number(v.tae), m = Number(v.media), d = Number(v.deuda) || 0;
if (!(t >= 0)) return "Escribe la TAE de tu contrato.";
if (!(m > 0)) return "Escribe el tipo medio del Banco de España.";
var dif = t - m, ver;
if (v.tipo === "rev") {
  ver = dif > 6 ? "Supera en más de 6 puntos el tipo medio: según el criterio del Tribunal Supremo podría ser usurario" : "No supera en más de 6 puntos el tipo medio: con el criterio del Supremo no se consideraría usurario";
} else {
  ver = dif <= 0 ? "Tu interés no supera el tipo medio" : "Tu interés es " + (t / m).toLocaleString("es-ES", {maximumFractionDigits: 2}) + " veces el tipo medio. Para estos créditos no hay un margen fijo: el juez valora si es notablemente superior y desproporcionado";
}
var r = [
  ["Veredicto orientativo", ver, "texto"],
  ["Diferencia con el tipo medio", dif.toLocaleString("es-ES", {maximumFractionDigits: 2}) + " puntos", "texto"],
];
if (v.tipo === "rev") r.push(["TAE a partir de la que podría ser usurario", m + 6, "pct"]);
r.push(["Veces el tipo medio", t / m, "num"]);
if (d > 0) r.push(["Intereses de más al año sobre esa deuda (aprox.)", Math.max(0, d * dif / 100), "eur"]);
return r;
""",
        "explicacion": """
<h2>Qué es un interés usurario</h2>
<p>La <strong>Ley de Represión de la Usura</strong> de 23 de julio de 1908 (Ley Azcárate) declara nulo el préstamo con un interés "notablemente superior al normal del dinero y manifiestamente desproporcionado con las circunstancias del caso". Si un juez lo declara usurario, solo tienes que devolver el capital prestado: lo pagado de más en intereses y comisiones se te devuelve.</p>
<h2>El criterio para las tarjetas revolving</h2>
<p>En su sentencia de Pleno 258/2023, de 15 de febrero, el Tribunal Supremo fijó que en las tarjetas revolving el interés es notablemente superior al normal cuando la diferencia con el tipo medio de mercado <strong>supera los 6 puntos porcentuales</strong>. El tipo medio de referencia es el que publica el Banco de España para las tarjetas de crédito y revolving en el momento de firmar el contrato.</p>
<code class="formula">Podría ser usurario si TAE del contrato − tipo medio > 6 puntos</code>
<p>Para otros préstamos y créditos al consumo no hay un margen fijo: el juez compara con el tipo medio de esa clase de operación y valora las circunstancias.</p>
<h2>Ejemplo</h2>
<p>Una tarjeta revolving con una TAE del 27 % firmada cuando el tipo medio era del 20 % lo supera en 7 puntos: según el criterio del Supremo, podría ser usuraria. Con una TAE del 25 %, no.</p>
<h2>Importante</h2>
<p>Es una orientación, no un asesoramiento legal. Antes de reclamar, pide tu contrato y busca el tipo medio exacto del mes de la firma. Una asociación de consumidores o un abogado pueden decirte si tu caso tiene opciones; aunque no sea usurario, el contrato puede anularse por falta de transparencia.</p>
""",
        "faq": [
            ("¿Dónde encuentro el tipo medio del Banco de España?", "En las estadísticas de tipos de interés del Banco de España, que publican cada mes los tipos medios de los créditos al consumo y de las tarjetas de crédito y revolving."),
            ("¿Qué pasa si mi tarjeta es usuraria?", "El contrato es nulo: solo debes el dinero que realmente dispusiste. Todo lo pagado por encima, en intereses y comisiones, te lo tienen que devolver."),
            ("¿Y si firmé antes de 2010?", "El Banco de España empezó a publicar el tipo de las revolving en 2010. Para contratos anteriores, el Supremo toma como referencia el dato más próximo en el tiempo."),
        ],
        "relacionadas": ["tarjeta-revolving-coste", "deuda-tarjeta", "tae-prestamo-comisiones", "coste-minicredito"],
    },
    {
        "slug": "sistema-frances-vs-aleman",
        "titulo": "Sistema francés o alemán: comparar amortizaciones",
        "titulo_seo": "Amortización francesa vs alemana: cuotas e intereses comparados",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara un préstamo con cuota fija (sistema francés) y con amortización constante (sistema alemán): cuotas, intereses totales y diferencia.",
        "palabras": ["sistema frances vs aleman", "amortizacion francesa o alemana", "cuota fija o cuota decreciente", "diferencia sistema frances y aleman", "metodo aleman prestamo", "cuota decreciente hipoteca"],
        "intro": "Escribe el importe, el interés y el plazo. Verás la cuota fija del sistema francés, la primera y la última cuota del alemán, y cuánto pagas de intereses con cada uno.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 25, "unidad": "años", "min": 1, "max": 50, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12);
if (!(P > 0)) return "Escribe el importe.";
if (!(n >= 1)) return "Escribe el plazo.";
var q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var a = P / n, IF = q * n - P, IA = P * i * (n + 1) / 2;
return [
  ["Cuota fija (sistema francés)", q, "eur"],
  ["Primera cuota (sistema alemán)", a + P * i, "eur"],
  ["Última cuota (sistema alemán)", a + a * i, "eur"],
  ["Intereses con el sistema francés", IF, "eur"],
  ["Intereses con el sistema alemán", IA, "eur"],
  ["Ahorro de intereses con el alemán", IF - IA, "eur"],
];
""",
        "explicacion": """
<h2>Las dos formas de devolver un préstamo</h2>
<p>En el <strong>sistema francés</strong>, el más usado en hipotecas y préstamos en España, pagas siempre la misma cuota. Al principio casi toda es interés y al final casi toda es capital:</p>
<code class="formula">Cuota = P × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>En el <strong>sistema alemán</strong> (o de amortización constante) devuelves cada mes la misma parte de capital, P ÷ n, más los intereses del capital pendiente. La cuota empieza alta y va bajando:</p>
<code class="formula">Cuota del mes k = P ÷ n + (P − (k − 1) × P ÷ n) × i</code>
<p>Con el alemán devuelves el capital antes, así que pagas menos intereses en total: P × i × (n + 1) ÷ 2. A cambio, las primeras cuotas son más altas.</p>
<h2>Ejemplo</h2>
<p>150.000 € al 3 % a 25 años: con el sistema francés la cuota es de 711,32 € y pagas unos 63.400 € de intereses. Con el alemán la primera cuota es de 875 €, la última de 501,25 € y los intereses bajan a unos 56.400 €: ahorras unos 7.000 €.</p>
<h2>¿Cuál me conviene?</h2>
<p>El francés da cuotas estables y más bajas al principio, cuando suele haber menos ingresos. El alemán es más barato si puedes asumir las primeras cuotas. Con el francés también puedes ahorrar intereses amortizando anticipadamente.</p>
""",
        "faq": [
            ("¿Por qué el sistema francés paga más intereses?", "Porque al principio devuelves poco capital, así que la deuda baja más despacio y generas intereses sobre una cantidad mayor durante más tiempo."),
            ("¿Los bancos ofrecen el sistema alemán?", "Es poco habitual en hipotecas, pero puedes pedirlo. Se usa más en préstamos a empresas y en algunos préstamos de cuota decreciente."),
            ("¿Y si amortizo con el sistema francés?", "Cada amortización anticipada reduce capital y te acerca al ahorro del alemán, sin comprometerte a cuotas altas desde el principio."),
        ],
        "relacionadas": ["prestamo-cuota-capital-constante", "cuadro-amortizacion-prestamo", "hipoteca", "amortizacion-anticipada"],
    },
    {
        "slug": "hipoteca-pagos-quincenales",
        "titulo": "Pagar la hipoteca cada quince días: cuánto ahorro",
        "titulo_seo": "Hipoteca con pagos quincenales: años e intereses que ahorras",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto antes acabas la hipoteca y cuántos intereses ahorras si pagas media cuota cada dos semanas en lugar de una cuota al mes.",
        "palabras": ["hipoteca pagos quincenales", "pagar hipoteca cada dos semanas", "pago quincenal prestamo", "media cuota cada 15 dias", "acortar hipoteca", "ahorrar intereses hipoteca"],
        "intro": "Escribe lo que te queda de hipoteca, el interés y los años que faltan. Verás qué pasa si pagas la mitad de la cuota cada dos semanas: 26 medias cuotas al año, una cuota más.",
        "campos": [
            {"id": "imp", "etiqueta": "Capital pendiente de la hipoteca", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Años que faltan", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12);
if (!(P > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe los años que faltan.";
var q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var r = Math.pow(1 + i, 12 / 26) - 1, B = P, k = 0, pag = 0;
while (B > 0.005 && k < 3000) { B = B * (1 + r); var c = Math.min(q / 2, B); B -= c; pag += c; k++; }
var Io = q * n - P, In = pag - P;
return [
  ["Años hasta acabar pagando cada quince días", k / 26, "anios"],
  ["Años que te ahorras", n / 12 - k / 26, "anios"],
  ["Intereses que te ahorras", Io - In, "eur"],
  ["Pago cada dos semanas", q / 2, "eur"],
  ["Cuota mensual actual", q, "eur"],
  ["Intereses pagando cada mes", Io, "eur"],
  ["Intereses pagando cada quince días", In, "eur"],
];
""",
        "explicacion": """
<h2>Por qué se ahorra</h2>
<p>Un año tiene 52 semanas: si pagas media cuota cada dos semanas haces 26 pagos, que equivalen a <strong>13 cuotas en lugar de 12</strong>. Esa cuota de más va entera a reducir capital, y además el capital baja un poco antes cada mes. Por eso la hipoteca se acaba años antes.</p>
<h2>Cómo se calcula</h2>
<p>Se calcula la cuota mensual del sistema francés y después se simula el pago de media cuota cada dos semanas, con el interés equivalente para ese periodo:</p>
<code class="formula">i quincenal = (1 + TIN ÷ 12)<sup>12 ÷ 26</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Con 150.000 € al 3 % a 25 años, la cuota es de 711,32 €. Pagando 355,66 € cada dos semanas acabarías en unos 22 años y ahorrarías más de 7.000 € de intereses.</p>
<h2>Cómo hacerlo en la práctica</h2>
<p>En España casi ningún banco cobra la hipoteca cada quince días. Puedes conseguir el mismo efecto apartando cada mes una doceava parte de la cuota y haciendo una amortización anticipada al año. Antes, mira si tu hipoteca tiene comisión por amortizar.</p>
""",
        "faq": [
            ("¿Es lo mismo que pagar una cuota extra al año?", "Casi: el ahorro es muy parecido. La diferencia es que con pagos quincenales el capital baja un poco antes."),
            ("¿Mi banco me deja pagar cada quince días?", "Lo normal es que no. Lo práctico es ahorrar ese dinero aparte y amortizar una vez al año, reduciendo plazo."),
            ("¿Tiene comisión?", "Si lo haces con amortizaciones anticipadas, puede haberla según tu contrato. Calcula si el ahorro de intereses la compensa."),
        ],
        "relacionadas": ["pagar-mas-cada-mes-hipoteca", "amortizacion-anticipada", "comision-amortizacion-anticipada", "cuanto-me-queda-de-hipoteca"],
    },
    {
        "slug": "prestamo-puente-vivienda",
        "titulo": "Préstamo puente: coste mientras vendes tu casa",
        "titulo_seo": "Hipoteca puente: cuota, intereses y deuda tras vender tu casa",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto pagas con una hipoteca puente mientras vendes tu casa para comprar otra, y la cuota que te queda cuando la vendes.",
        "palabras": ["prestamo puente", "hipoteca puente", "comprar casa antes de vender", "hipoteca cambio de vivienda", "prestamo puente vivienda calculadora", "carencia hipoteca puente"],
        "intro": "Escribe lo que debes de tu casa actual, lo que te hace falta para la nueva, el interés y cuántos meses crees que tardarás en vender. Verás el coste hasta la venta y la cuota después.",
        "campos": [
            {"id": "deu", "etiqueta": "Hipoteca pendiente de tu casa actual", "valor": 80000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "nue", "etiqueta": "Dinero que necesitas para la casa nueva", "valor": 250000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés del préstamo puente (TIN)", "valor": 3.2, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "mes", "etiqueta": "Meses hasta vender tu casa (carencia)", "valor": 12, "unidad": "meses", "min": 0, "max": 60, "paso": 1},
            {"id": "venta", "etiqueta": "Precio de venta de tu casa actual", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "gv", "etiqueta": "Gastos de la venta (inmobiliaria, impuestos…)", "valor": 5, "unidad": "%", "min": 0, "max": 30, "paso": 0.5},
            {"id": "anios", "etiqueta": "Plazo de la hipoteca después de vender", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
        ],
        "calculo": r"""
var D = Number(v.deu) || 0, N = Number(v.nue) || 0, i = (Number(v.tin) || 0) / 1200, m = Math.round(Number(v.mes) || 0), V = Number(v.venta) || 0, g = (Number(v.gv) || 0) / 100, n = Math.round(Number(v.anios) * 12);
var P = D + N;
if (!(P > 0)) return "Escribe lo que debes y lo que necesitas.";
if (!(n >= 1)) return "Escribe el plazo.";
var neto = V * (1 - g), R = P - neto;
var r = [
  ["Importe del préstamo puente", P, "eur0"],
  ["Cuota mientras no vendes (solo intereses)", P * i, "eur"],
  ["Intereses pagados hasta vender", P * i * m, "eur"],
  ["Dinero neto de la venta", neto, "eur0"],
];
if (R <= 0) { r.push(["Deuda tras la venta", 0, "eur0"]); r.push(["Te sobra tras cancelar el préstamo", -R, "eur0"]); return r; }
var q = i === 0 ? R / n : R * i / (1 - Math.pow(1 + i, -n));
r.push(["Deuda tras la venta", R, "eur0"]);
r.push(["Cuota después de vender", q, "eur"]);
r.push(["Coste de cada mes de más sin vender", P * i, "eur"]);
return r;
""",
        "explicacion": """
<h2>Qué es un préstamo puente</h2>
<p>Es una hipoteca para comprar una casa nueva antes de haber vendido la actual. El banco suma lo que te queda de la hipoteca vieja y lo que necesitas para la nueva, y te da un periodo de <strong>carencia</strong> mientras vendes, en el que normalmente solo pagas intereses:</p>
<code class="formula">Cuota en carencia = (deuda actual + dinero nuevo) × TIN ÷ 12</code>
<p>Cuando vendes, el dinero de la venta se usa para amortizar el préstamo y la cuota se recalcula sobre lo que queda, con el sistema francés.</p>
<h2>Ejemplo</h2>
<p>Debes 80.000 € de tu casa y necesitas 250.000 € para la nueva: el préstamo puente es de 330.000 €. Al 3,2 %, pagas 880 € al mes de intereses mientras vendes; en 12 meses, 10.560 €. Si vendes por 200.000 € con un 5 % de gastos, amortizas 190.000 € y te quedan 140.000 €, con una cuota de unos 605 € a 30 años.</p>
<h2>El riesgo</h2>
<p>Si la venta tarda más o sale por menos, pagas más intereses y te queda más deuda. Pide una carencia suficiente, sé prudente con el precio de venta y comprueba que podrías pagar la cuota completa si no vendieras a tiempo.</p>
""",
        "faq": [
            ("¿Cuánto dura la carencia de un préstamo puente?", "Suele ser de 1 a 3 años, según el banco. Durante ese tiempo pagas solo intereses o una cuota reducida."),
            ("¿Qué pasa si no vendo la casa a tiempo?", "Al acabar la carencia empiezas a pagar la cuota completa sobre toda la deuda. Algunos bancos permiten ampliar la carencia, a veces con comisión."),
            ("¿Tiene gastos?", "Sí: es una hipoteca nueva, con tasación, notaría y gestoría; además puede haber comisión por cancelar la hipoteca anterior."),
        ],
        "relacionadas": ["hipoteca-carencia", "vender-piso-con-hipoteca", "cambiar-hipoteca-de-banco", "hipoteca"],
    },
    {
        "slug": "vender-piso-con-hipoteca",
        "titulo": "Vender un piso con hipoteca: cuánto me queda",
        "titulo_seo": "Vender piso con hipoteca pendiente: cuánto dinero te queda",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto dinero te queda al vender un piso con hipoteca pendiente, restando la deuda, la comisión de cancelación y los gastos de la venta.",
        "palabras": ["vender piso con hipoteca", "vender casa con hipoteca pendiente", "cuanto me queda al vender mi casa", "cancelar hipoteca al vender", "gastos vender piso", "comision cancelacion hipoteca"],
        "intro": "Escribe el precio de venta, lo que te queda de hipoteca y los gastos. Verás cuánto dinero te queda limpio después de cancelar la hipoteca.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de venta", "valor": 220000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "deu", "etiqueta": "Hipoteca pendiente", "valor": 120000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "com", "etiqueta": "Comisión por cancelar la hipoteca", "valor": 0.25, "unidad": "%", "min": 0, "max": 5, "paso": 0.05, "ayuda": "Mira tu escritura. Con la Ley 5/2019, como máximo un 0,25 % o 0,15 % en variable y un 2 % o 1,5 % en fija, según los años."},
            {"id": "inmo", "etiqueta": "Comisión de la inmobiliaria", "valor": 3, "unidad": "%", "min": 0, "max": 10, "paso": 0.5, "ayuda": "Pon 0 si vendes sin agencia. Añade el IVA si no está incluido."},
            {"id": "otros", "etiqueta": "Otros gastos (cancelación registral, plusvalía municipal, certificado energético…)", "valor": 3000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var V = Number(v.precio), D = Number(v.deu) || 0, c = (Number(v.com) || 0) / 100, a = (Number(v.inmo) || 0) / 100, o = Number(v.otros) || 0;
if (!(V > 0)) return "Escribe el precio de venta.";
var C = D * c, A = V * a, G = C + A + o, Q = V - D - G;
var r = [
  ["Dinero que te queda", Q, "eur0"],
  ["Para cancelar la hipoteca", D, "eur0"],
  ["Comisión de cancelación", C, "eur"],
  ["Comisión de la inmobiliaria", A, "eur"],
  ["Gastos totales de la venta", G, "eur0"],
  ["Gastos sobre el precio", V > 0 ? G / V * 100 : 0, "pct"],
];
if (Q < 0) r.unshift(["Atención", "La venta no cubre la deuda y los gastos: tendrías que poner " + Math.round(-Q).toLocaleString("es-ES") + " € de tu bolsillo", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al vender un piso con hipoteca, lo normal es cancelarla en la misma notaría el día de la firma: parte del dinero del comprador va directamente al banco. Lo que te queda es:</p>
<code class="formula">Te queda = precio − hipoteca pendiente − comisión de cancelación − inmobiliaria − otros gastos</code>
<h2>La comisión de cancelación</h2>
<p>La <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2019-3814" rel="nofollow">Ley 5/2019 de crédito inmobiliario</a> (artículo 23) limita esta comisión en las hipotecas firmadas desde junio de 2019: en las variables, como máximo un 0,25 % del capital durante los 3 primeros años o un 0,15 % durante los 5 primeros, según el contrato, y después nada; en las fijas, un 2 % los 10 primeros años y un 1,5 % después. En hipotecas anteriores manda lo que diga tu escritura.</p>
<h2>Ejemplo</h2>
<p>Vendes por 220.000 € y debes 120.000 €, con una comisión del 0,25 % (300 €), un 3 % de inmobiliaria (6.600 €) y 3.000 € de otros gastos: te quedan unos 90.100 €.</p>
<h2>No te olvides de Hacienda</h2>
<p>Si vendes por más de lo que te costó, la ganancia tributa en el IRPF del año siguiente, salvo que reinviertas en otra vivienda habitual o tengas más de 65 años y sea tu vivienda habitual. También pagas la plusvalía municipal si el suelo se ha revalorizado. Incluye en "otros gastos" lo que calcules por esos conceptos.</p>
""",
        "faq": [
            ("¿Puedo vender un piso que tiene hipoteca?", "Sí. Lo habitual es cancelarla en la firma con el dinero del comprador. También se puede subrogar el comprador, si el banco lo acepta."),
            ("¿Quién paga la cancelación registral?", "La cancelación de la hipoteca es cosa del vendedor, salvo que se pacte otra cosa. Incluye notaría, registro y, si la usas, gestoría."),
            ("¿Qué pasa si vendo por menos de lo que debo?", "Tendrás que poner la diferencia para cancelar la hipoteca o negociar con el banco antes de vender."),
        ],
        "relacionadas": ["cuanto-me-queda-de-hipoteca", "comision-amortizacion-anticipada", "revalorizacion-vivienda", "prestamo-puente-vivienda"],
    },
    {
        "slug": "prestamo-reforma-o-ampliar-hipoteca",
        "titulo": "Préstamo para reforma o ampliar la hipoteca",
        "titulo_seo": "¿Préstamo para la reforma o ampliar la hipoteca? Comparativa de coste",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara pagar una reforma con un préstamo personal o ampliando la hipoteca: cuota, intereses y gastos de cada opción, y cuál sale más barata.",
        "palabras": ["prestamo reforma", "ampliar hipoteca reforma", "ampliacion de hipoteca", "financiar reforma casa", "prestamo reforma o hipoteca", "novacion ampliar capital"],
        "intro": "Escribe lo que cuesta la reforma y las condiciones del préstamo personal y de la ampliación de hipoteca. Verás la cuota y el coste total de cada opción.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la reforma", "valor": 30000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tp", "etiqueta": "Interés del préstamo personal (TIN)", "valor": 7, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "ap", "etiqueta": "Plazo del préstamo personal", "valor": 8, "unidad": "años", "min": 1, "max": 15, "paso": 1},
            {"id": "cp", "etiqueta": "Comisión de apertura del préstamo", "valor": 1, "unidad": "%", "min": 0, "max": 5, "paso": 0.1},
            {"id": "th", "etiqueta": "Interés de la ampliación de hipoteca (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "ah", "etiqueta": "Años que quedan de hipoteca", "valor": 22, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "gh", "etiqueta": "Gastos de la ampliación (tasación, notaría, registro…)", "valor": 1500, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
function cuota(P, t, n) { var i = t / 1200; return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var P = Number(v.imp), np = Math.round(Number(v.ap) * 12), nh = Math.round(Number(v.ah) * 12);
if (!(P > 0)) return "Escribe el importe de la reforma.";
if (!(np >= 1 && nh >= 1)) return "Escribe los plazos.";
var qp = cuota(P, Number(v.tp) || 0, np), qh = cuota(P, Number(v.th) || 0, nh);
var Ip = qp * np - P, Gp = P * (Number(v.cp) || 0) / 100, Ih = qh * nh - P, Gh = Number(v.gh) || 0;
var Cp = Ip + Gp, Ch = Ih + Gh, dif = Cp - Ch;
return [
  ["Sale más barato", dif > 0 ? "Ampliar la hipoteca, por " + Math.round(dif).toLocaleString("es-ES") + " €" : "El préstamo personal, por " + Math.round(-dif).toLocaleString("es-ES") + " €", "texto"],
  ["Cuota del préstamo personal", qp, "eur"],
  ["Coste del préstamo (intereses y comisión)", Cp, "eur0"],
  ["Cuota extra de la hipoteca", qh, "eur"],
  ["Coste de la ampliación (intereses y gastos)", Ch, "eur0"],
];
""",
        "explicacion": """
<h2>Las dos opciones</h2>
<p>Un <strong>préstamo personal</strong> tiene un interés más alto, pero se devuelve en pocos años y casi no tiene gastos aparte de la comisión de apertura. <strong>Ampliar la hipoteca</strong> (una novación con ampliación de capital) tiene un interés más bajo, pero la reforma se paga durante todos los años que le quedan a la hipoteca y hay que pagar tasación, notaría y registro.</p>
<h2>Cómo se calcula</h2>
<p>Para cada opción se calcula la cuota con el sistema francés y su coste total:</p>
<code class="formula">Coste = cuota × meses − importe + comisiones o gastos</code>
<h2>Ejemplo</h2>
<p>Una reforma de 30.000 €: con un préstamo al 7 % a 8 años y un 1 % de apertura, pagas 409 € al mes y unos 9.600 € de intereses y comisión. Ampliando la hipoteca al 3 % por 22 años, la cuota sube solo 155 €, pero pagas unos 11.000 € de intereses y 1.500 € de gastos: el préstamo personal sale más barato aunque su cuota sea más alta.</p>
<h2>Qué tener en cuenta</h2>
<p>El plazo pesa tanto como el interés: una deuda pequeña a 20 años puede salir más cara que a un interés alto durante pocos. Si eliges la ampliación, puedes acortar el coste amortizando anticipadamente cuando puedas.</p>
""",
        "faq": [
            ("¿Siempre se puede ampliar la hipoteca?", "Depende del banco y del valor de la casa: suele exigir una nueva tasación y que la deuda total no supere un porcentaje del valor."),
            ("¿Hay préstamos específicos para reformas?", "Sí, muchos bancos tienen préstamos de reforma con algo menos de interés. También hay ayudas públicas para mejorar la eficiencia energética."),
            ("¿Qué cuenta más, el interés o el plazo?", "Los dos. A igualdad de interés, más plazo significa más intereses totales; por eso una ampliación barata puede salir cara."),
        ],
        "relacionadas": ["prestamo-personal", "comparar-prestamos", "ampliar-plazo-hipoteca", "tae-prestamo-comisiones"],
    },
    {
        "slug": "plazo-maximo-hipoteca-edad",
        "titulo": "Plazo máximo de la hipoteca según tu edad",
        "titulo_seo": "Plazo máximo de hipoteca según la edad y cuota resultante",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el plazo máximo de hipoteca que te pueden dar según tu edad y el límite de edad del banco, y la cuota que pagarías con ese plazo.",
        "palabras": ["plazo maximo hipoteca edad", "hipoteca a los 50 años", "edad maxima hipoteca", "hipoteca 40 años plazo", "cuantos años de hipoteca me dan", "hipoteca mayores de 45"],
        "intro": "Escribe tu edad, la edad máxima a la que el banco quiere que termines de pagar y el plazo máximo que ofrece. Verás el plazo que te pueden dar y la cuota.",
        "campos": [
            {"id": "edad", "etiqueta": "Tu edad (la del titular mayor)", "valor": 45, "unidad": "años", "min": 18, "max": 85, "paso": 1},
            {"id": "emax", "etiqueta": "Edad máxima al acabar de pagar", "tipo": "opciones", "valor": "75", "opciones": [("70", "70 años"), ("75", "75 años (lo más habitual)"), ("80", "80 años")]},
            {"id": "pmax", "etiqueta": "Plazo máximo que ofrece el banco", "valor": 30, "unidad": "años", "min": 5, "max": 40, "paso": 1},
            {"id": "imp", "etiqueta": "Importe de la hipoteca", "valor": 180000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
        ],
        "calculo": r"""
var e = Number(v.edad), em = Number(v.emax), pm = Math.round(Number(v.pmax)), P = Number(v.imp), i = (Number(v.tin) || 0) / 1200;
if (!(e >= 18)) return "Escribe tu edad.";
if (!(pm >= 1)) return "Escribe el plazo máximo del banco.";
var a = Math.min(pm, em - e);
if (a < 1) return "Con esa edad no quedaría plazo antes de la edad máxima del banco.";
var r = [
  ["Plazo máximo que te pueden dar", a, "anios"],
  ["Edad al terminar de pagar", e + a, "anios"],
  ["Lo que te limita", a < pm ? "Tu edad" : "El plazo máximo del banco", "texto"],
];
if (P > 0) {
  var n = a * 12, q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
  r.push(["Cuota con ese plazo", q, "eur"]);
  r.push(["Intereses totales", q * n - P, "eur0"]);
  r.push(["Ingresos netos al mes recomendados (cuota ≤ 35 %)", q / 0.35, "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>No hay una ley que fije una edad máxima, pero los bancos suelen exigir que la hipoteca esté pagada antes de que el titular de más edad cumpla unos <strong>75 años</strong> (algunos 70 y otros hasta 80), y además tienen un plazo máximo, normalmente 30 años para vivienda habitual. El plazo que te pueden dar es el menor de los dos:</p>
<code class="formula">Plazo = mínimo(plazo máximo del banco, edad máxima − tu edad)</code>
<p>Con ese plazo se calcula la cuota con el sistema francés.</p>
<h2>Ejemplo</h2>
<p>Con 45 años y un límite de 75, te pueden dar hasta 30 años. Con 50 años, solo 25: una hipoteca de 180.000 € al 2,8 % pasa de unos 740 € de cuota a unos 835 €. Para que la cuota no supere el 35 % de tus ingresos, necesitarías unos 2.390 € netos al mes.</p>
<h2>Si eres mayor de 45</h2>
<p>Un plazo más corto sube la cuota. Te puede ayudar aportar más entrada, sumar un segundo titular más joven (aunque el banco suele mirar la edad del mayor) o elegir una vivienda más barata.</p>
""",
        "faq": [
            ("¿Hasta qué edad me dan una hipoteca?", "Depende del banco, pero lo habitual es que tengas que terminar de pagar antes de los 75 años. Por eso a los 50 suelen dar un máximo de 25 años."),
            ("¿Qué edad cuenta si somos dos titulares?", "Normalmente la del mayor de los dos, aunque algunas entidades tienen en cuenta la media o los ingresos de cada uno."),
            ("¿Puedo pedir más de 30 años?", "Algunos bancos dan hasta 35 o 40 años a jóvenes, sobre todo con avales públicos. Pagarás menos cuota, pero bastantes más intereses."),
        ],
        "relacionadas": ["cuanta-hipoteca-puedo-pagar", "cuota-hipoteca-por-plazo", "hipoteca", "ampliar-plazo-hipoteca"],
    },
    {
        "slug": "cuota-pagar-tarjeta-en-meses",
        "titulo": "Cuánto pagar al mes para liquidar la tarjeta",
        "titulo_seo": "Cuota para pagar la deuda de la tarjeta de crédito en X meses",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto tienes que pagar al mes para liquidar la deuda de tu tarjeta de crédito en los meses que elijas, y los intereses que te ahorras.",
        "palabras": ["pagar tarjeta de credito", "liquidar deuda tarjeta", "cuanto pagar al mes tarjeta", "salir de la deuda de la tarjeta", "cuota tarjeta credito meses", "pagar revolving"],
        "intro": "Escribe la deuda, el interés de la tarjeta, en cuántos meses quieres liquidarla y lo que pagas ahora cada mes. Verás la cuota necesaria y lo que ahorras frente a seguir igual.",
        "campos": [
            {"id": "deu", "etiqueta": "Deuda de la tarjeta", "valor": 4000, "unidad": "€", "min": 0, "paso": 50},
            {"id": "tin", "etiqueta": "Interés de la tarjeta (TIN anual)", "valor": 20, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "mes", "etiqueta": "Meses en los que quieres liquidarla", "valor": 12, "unidad": "meses", "min": 1, "max": 120, "paso": 1},
            {"id": "act", "etiqueta": "Lo que pagas ahora cada mes", "valor": 100, "unidad": "€", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var D = Number(v.deu), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.mes)), a = Number(v.act) || 0;
if (!(D > 0)) return "Escribe la deuda.";
if (!(n >= 1)) return "Escribe los meses.";
var q = i === 0 ? D / n : D * i / (1 - Math.pow(1 + i, -n)), I = q * n - D;
var r = [
  ["Cuota mensual necesaria", q, "eur"],
  ["Intereses que pagarás", I, "eur"],
  ["Total que pagarás", q * n, "eur"],
];
if (a > 0) {
  if (a <= D * i) { r.push(["Pagando lo de ahora", "No llegas a cubrir los intereses: la deuda no baja nunca", "texto"]); return r; }
  var m = i === 0 ? D / a : -Math.log(1 - D * i / a) / Math.log(1 + i);
  var Ia = Math.max(0, a * m - D);
  r.push(["Meses pagando lo de ahora", Math.ceil(m), "meses"]);
  r.push(["Intereses pagando lo de ahora", Ia, "eur"]);
  r.push(["Intereses que te ahorras con el nuevo plan", Ia - I, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para liquidar la deuda en un número fijo de meses, la cuota se calcula como la de un préstamo, con el sistema francés:</p>
<code class="formula">Cuota = deuda × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>donde <em>i</em> es el interés mensual (TIN ÷ 12) y <em>n</em> los meses. Para saber cuánto tardarías pagando lo de ahora:</p>
<code class="formula">Meses = −ln(1 − deuda × i ÷ pago) ÷ ln(1 + i)</code>
<p>Si el pago no supera los intereses del mes (deuda × i), la deuda no baja nunca.</p>
<h2>Ejemplo</h2>
<p>4.000 € al 20 %: para liquidarlos en 12 meses hay que pagar unos 370,54 € al mes, y pagas unos 447 € de intereses. Pagando 100 € al mes tardarías 67 meses y pagarías unos 2.650 € de intereses: el plan de 12 meses te ahorra unos 2.200 €.</p>
<h2>Consejos</h2>
<p>Cambia la tarjeta a pago a fin de mes para no generar más deuda, y no la uses mientras la liquidas. Si el interés es muy alto, un préstamo personal más barato para cancelarla puede ahorrarte dinero.</p>
""",
        "faq": [
            ("¿Por qué no baja mi deuda si pago todos los meses?", "Porque con una cuota baja casi todo el pago se va en intereses. Si además sigues usando la tarjeta, la deuda puede no bajar nunca."),
            ("¿Puedo pagar más de la cuota de la tarjeta?", "Sí: puedes cambiar la cuota o hacer ingresos extra en cualquier momento. Todo lo que pagas de más reduce la deuda."),
            ("¿Me conviene un préstamo para pagar la tarjeta?", "Si su TAE es claramente más baja y no vuelves a usar la tarjeta, sí. Compara el coste total de las dos opciones."),
        ],
        "relacionadas": ["deuda-tarjeta", "tarjeta-revolving-coste", "plan-pagar-deudas", "reunificar-deudas"],
    },
    {
        "slug": "entrada-hipoteca-cuanto-aportar",
        "titulo": "Cuánto poner de entrada en la hipoteca",
        "titulo_seo": "Entrada de la hipoteca: cuota e intereses según lo que aportes",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara dos entradas para comprar un piso: cuánto pides de hipoteca, la cuota, los intereses y los ahorros que te quedan con cada una.",
        "palabras": ["entrada hipoteca", "cuanto dar de entrada piso", "entrada 20 o 30 por ciento", "aportar mas entrada hipoteca", "ahorros para comprar piso", "cuanto pagar de entrada"],
        "intro": "Escribe el precio del piso, tus ahorros, los gastos de compra y dos entradas que quieras comparar. Verás la hipoteca, la cuota y el colchón que te queda con cada una.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del piso", "valor": 250000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "aho", "etiqueta": "Ahorros que tienes", "valor": 90000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "gas", "etiqueta": "Gastos de compra (impuestos, notaría, registro…)", "valor": 10, "unidad": "%", "min": 0, "max": 20, "paso": 0.5},
            {"id": "ea", "etiqueta": "Entrada A", "valor": 20, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "eb", "etiqueta": "Entrada B", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "tin", "etiqueta": "Interés de la hipoteca (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
        ],
        "calculo": r"""
var V = Number(v.precio), S = Number(v.aho) || 0, G = V * (Number(v.gas) || 0) / 100, i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12);
if (!(V > 0)) return "Escribe el precio del piso.";
if (!(n >= 1)) return "Escribe el plazo.";
function op(p) { var E = V * p / 100, P = V - E, q = P <= 0 ? 0 : (i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n))); return {E: E, P: P, q: q, I: q * n - Math.max(P, 0), col: S - E - G}; }
var A = op(Number(v.ea) || 0), B = op(Number(v.eb) || 0);
var r = [
  ["Hipoteca con la entrada A", A.P, "eur0"],
  ["Cuota con la entrada A", A.q, "eur"],
  ["Ahorros que te quedan con A", A.col, "eur0"],
  ["Hipoteca con la entrada B", B.P, "eur0"],
  ["Cuota con la entrada B", B.q, "eur"],
  ["Ahorros que te quedan con B", B.col, "eur0"],
  ["Diferencia de cuota al mes", Math.abs(A.q - B.q), "eur"],
  ["Diferencia de intereses en total", Math.abs(A.I - B.I), "eur0"],
];
if (A.col < 0 || B.col < 0) r.unshift(["Atención", "Con " + (A.col < 0 && B.col < 0 ? "las dos entradas" : (A.col < 0 ? "la entrada A" : "la entrada B")) + " tus ahorros no cubren la entrada y los gastos", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada entrada se calcula lo que pides al banco y la cuota con el sistema francés:</p>
<code class="formula">Hipoteca = precio − entrada · Ahorros que quedan = ahorros − entrada − gastos</code>
<p>Los gastos de compra (impuestos, notaría, registro y gestoría) no los financia el banco, así que salen también de tus ahorros. Suelen ser entre un 8 % y un 12 % del precio, según la comunidad y si la vivienda es nueva o usada.</p>
<h2>Ejemplo</h2>
<p>Un piso de 250.000 € con 90.000 € ahorrados y un 10 % de gastos: con un 20 % de entrada pides 200.000 €, pagas unos 822 € al mes y te quedan 15.000 € de colchón. Con un 30 % pides 175.000 €, la cuota baja a unos 719 €, pero te faltarían 10.000 € para cubrir la entrada y los gastos.</p>
<h2>¿Más entrada o más colchón?</h2>
<p>Más entrada significa menos cuota y menos intereses. Pero conviene no quedarse sin ahorros: guarda un fondo de emergencia de varios meses de gastos para imprevistos, muebles o reformas. La mayoría de bancos financian como máximo el 80 % del valor de tasación en vivienda habitual.</p>
""",
        "faq": [
            ("¿Cuánto hay que tener ahorrado para comprar un piso?", "Normalmente el 20 % del precio para la entrada más un 10 % aproximado de gastos: alrededor del 30 % del precio."),
            ("¿Es mejor poner más entrada?", "Ahorras intereses, pero no a costa de quedarte sin colchón. Primero asegura un fondo de emergencia y luego aporta el resto."),
            ("¿Y si no tengo el 20 %?", "Algunos bancos financian más con avales públicos para jóvenes o con garantías adicionales, como un avalista o una segunda vivienda."),
        ],
        "relacionadas": ["ahorro-entrada-piso", "porcentaje-financiacion-hipoteca", "fondo-de-emergencia", "hipoteca"],
    },
    {
        "slug": "hipoteca-al-jubilarse",
        "titulo": "Hipoteca al jubilarse: cuánto me quedará",
        "titulo_seo": "¿Cuánta hipoteca me quedará al jubilarme? Deuda y cuota sobre la pensión",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto te quedará por pagar de hipoteca cuando te jubiles, cuántos años seguirás pagando y qué parte de tu pensión se llevará la cuota.",
        "palabras": ["hipoteca jubilacion", "hipoteca al jubilarse", "pagar hipoteca con la pension", "jubilarme con hipoteca", "deuda hipoteca al jubilarme", "hipoteca despues de jubilarse"],
        "intro": "Escribe tu edad, la de jubilación, lo que debes de hipoteca, el interés, los años que faltan y la pensión que esperas. Verás la deuda al jubilarte y el peso de la cuota.",
        "campos": [
            {"id": "edad", "etiqueta": "Tu edad", "valor": 52, "unidad": "años", "min": 18, "max": 90, "paso": 1},
            {"id": "jub", "etiqueta": "Edad a la que te jubilarás", "valor": 67, "unidad": "años", "min": 50, "max": 75, "paso": 1},
            {"id": "deu", "etiqueta": "Capital pendiente de la hipoteca", "valor": 140000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Años que faltan de hipoteca", "valor": 22, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "pen", "etiqueta": "Pensión neta mensual que esperas", "valor": 1600, "unidad": "€", "min": 0, "paso": 50},
        ],
        "calculo": r"""
var e = Number(v.edad), j = Number(v.jub), P = Number(v.deu), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), pen = Number(v.pen) || 0;
if (!(P > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe los años que faltan.";
var q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var k = Math.max(0, Math.round((j - e) * 12));
if (k >= n) return [["Resultado", "Acabarás de pagar la hipoteca a los " + (e + n / 12).toLocaleString("es-ES", {maximumFractionDigits: 1}) + " años, antes de jubilarte", "texto"], ["Cuota actual", q, "eur"]];
var B = i === 0 ? P - q * k : P * Math.pow(1 + i, k) - q * (Math.pow(1 + i, k) - 1) / i;
var r = [
  ["Deuda pendiente al jubilarte", B, "eur0"],
  ["Años que seguirás pagando jubilado", (n - k) / 12, "anios"],
  ["Edad al terminar de pagar", e + n / 12, "anios"],
  ["Cuota mensual", q, "eur"],
];
if (pen > 0) {
  var p = q / pen * 100;
  r.push(["Parte de la pensión que se lleva la cuota", p, "pct"]);
  r.push(["Te queda de pensión tras la cuota", pen - q, "eur"]);
  r.push(["Valoración", p > 35 ? "La cuota pesa demasiado: plantéate amortizar antes de jubilarte" : (p > 25 ? "Asumible, pero ajustada" : "Asumible"), "texto"]);
}
r.push(["Para acabar al jubilarte, pagarías al mes", i === 0 ? P / Math.max(k, 1) : P * i / (1 - Math.pow(1 + i, -Math.max(k, 1))), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calcula la cuota de tu hipoteca con el sistema francés y lo que quedará por pagar en la fecha de jubilación:</p>
<code class="formula">Deuda tras k meses = P × (1 + i)<sup>k</sup> − cuota × ((1 + i)<sup>k</sup> − 1) ÷ i</code>
<p>Después se compara la cuota con la pensión que esperas cobrar. Como orientación, se suele recomendar que las deudas no superen el 30-35 % de los ingresos netos.</p>
<h2>Ejemplo</h2>
<p>Con 52 años, 140.000 € pendientes al 2,8 % y 22 años de hipoteca, la cuota es de unos 711 €. Al jubilarte a los 67 te quedarán unos 54.200 € por pagar durante 7 años más. Con una pensión de 1.600 €, la cuota se llevaría un 44 %: demasiado. Para acabarla al jubilarte, la cuota tendría que subir a unos 950 €.</p>
<h2>Qué puedes hacer</h2>
<p>Amortizar anticipadamente reduciendo plazo en los años de más ingresos, destinar parte de los ahorros a cancelarla al jubilarte o revisar si te compensa acortar el plazo ahora. Calcula tu pensión estimada en el simulador de la Seguridad Social.</p>
""",
        "faq": [
            ("¿Puedo tener hipoteca jubilado?", "Sí. El banco ya calculó la edad máxima al firmarla. Lo importante es que la cuota no se coma una parte excesiva de la pensión."),
            ("¿Es mejor cancelar la hipoteca antes de jubilarse?", "Suele dar tranquilidad y reduce gastos fijos, pero no a costa de quedarte sin ahorros. Compara el interés de la hipoteca con lo que te rinden los ahorros."),
            ("¿Qué pasa si no puedo pagarla?", "Habla pronto con el banco: puede alargar el plazo o pactar una carencia. Vender y mudarse a una vivienda más pequeña es otra opción."),
        ],
        "relacionadas": ["cuanto-me-queda-de-hipoteca", "plazo-maximo-hipoteca-edad", "amortizacion-anticipada", "dias-para-jubilacion"],
    },
    {
        "slug": "cuota-por-cada-mil-euros",
        "titulo": "Cuota por cada 1.000 € prestados",
        "titulo_seo": "Cuota mensual por cada 1.000 euros de préstamo o hipoteca",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto pagas al mes por cada 1.000 € de préstamo o hipoteca según el interés y el plazo, y cuánto cuesta cada 1.000 € de más que pidas.",
        "palabras": ["cuota por cada 1000 euros", "cuanto se paga por 1000 euros de hipoteca", "cuota por mil euros prestamo", "cuanto sube la cuota por 10000 euros", "factor cuota hipoteca"],
        "intro": "Escribe el interés y el plazo. Verás la cuota por cada 1.000 € y, si pones el importe, la cuota total y lo que sube por cada 10.000 € de más.",
        "campos": [
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "imp", "etiqueta": "Importe del préstamo (opcional)", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
        ],
        "calculo": r"""
var i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), P = Number(v.imp) || 0;
if (!(n >= 1)) return "Escribe el plazo.";
var f = i === 0 ? 1000 / n : 1000 * i / (1 - Math.pow(1 + i, -n));
var r = [
  ["Cuota por cada 1.000 €", f, "eur"],
  ["Intereses por cada 1.000 €", f * n - 1000, "eur"],
  ["Cuota extra por cada 10.000 € de más", f * 10, "eur"],
];
if (P > 0) { r.push(["Cuota de tu préstamo", f * P / 1000, "eur"]); r.push(["Intereses totales de tu préstamo", (f * n - 1000) * P / 1000, "eur0"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con el sistema francés, la cuota es proporcional al importe: si pides el doble, pagas el doble. Por eso basta con calcular la cuota de 1.000 € y multiplicar:</p>
<code class="formula">Cuota por 1.000 € = 1.000 × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>donde <em>i</em> es el interés mensual (TIN ÷ 12) y <em>n</em> el número de cuotas.</p>
<h2>Ejemplo</h2>
<p>Al 3 % a 30 años, cada 1.000 € cuestan 4,22 € al mes. Una hipoteca de 200.000 € tiene una cuota de 843,21 €, y cada 10.000 € de más la suben 42,16 €. A 20 años, cada 1.000 € costarían 5,55 € al mes.</p>
<h2>Para qué sirve</h2>
<p>Es una forma rápida de ver cuánto te cuesta pedir algo más (por ejemplo, para muebles o reformas) o de comparar el efecto del plazo y del interés sin hacer toda la cuenta.</p>
""",
        "faq": [
            ("¿Cuánto sube la cuota por pedir 10.000 € más?", "Depende del interés y del plazo: al 3 % a 30 años, unos 42 € al mes; a 20 años, unos 55 €."),
            ("¿Sirve para préstamos personales?", "Sí, para cualquier préstamo con cuota fija. Solo cambia el interés y el plazo."),
            ("¿Incluye seguros o comisiones?", "No: es la cuota del préstamo. Los seguros vinculados y las comisiones se pagan aparte."),
        ],
        "relacionadas": ["hipoteca", "prestamo-personal", "cuota-hipoteca-por-plazo", "cuanto-me-prestan-segun-cuota"],
    },
    {
        "slug": "vender-coche-financiado",
        "titulo": "Vender un coche financiado: cuánto debo y qué me queda",
        "titulo_seo": "Vender coche financiado: deuda pendiente, cancelación y dinero que queda",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto te queda por pagar del préstamo de tu coche, cuánto cuesta cancelarlo y si al venderlo te sobra dinero o tienes que poner la diferencia.",
        "palabras": ["vender coche financiado", "cancelar prestamo coche", "cuanto debo del coche", "vender coche con prestamo", "reserva de dominio coche", "deuda coche al venderlo"],
        "intro": "Escribe las condiciones de tu préstamo, cuántas cuotas has pagado y por cuánto vas a vender el coche. Verás la deuda pendiente, el coste de cancelar y lo que te queda.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe financiado al principio", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 8, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "plazo", "etiqueta": "Plazo total", "valor": 72, "unidad": "meses", "min": 1, "max": 120, "paso": 1},
            {"id": "pag", "etiqueta": "Cuotas ya pagadas", "valor": 24, "unidad": "meses", "min": 0, "paso": 1},
            {"id": "com", "etiqueta": "Comisión por cancelación anticipada", "valor": 1, "unidad": "%", "min": 0, "max": 5, "paso": 0.1, "ayuda": "Mira el porcentaje en tu contrato."},
            {"id": "venta", "etiqueta": "Precio por el que vendes el coche", "valor": 13000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.plazo)), k = Math.round(Number(v.pag) || 0), c = (Number(v.com) || 0) / 100, V = Number(v.venta) || 0;
if (!(P > 0)) return "Escribe el importe financiado.";
if (!(n >= 1)) return "Escribe el plazo.";
if (k >= n) return "Si ya has pagado todas las cuotas, no debes nada: pide la carta de pago para levantar la reserva de dominio.";
var q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var B = i === 0 ? P - q * k : P * Math.pow(1 + i, k) - q * (Math.pow(1 + i, k) - 1) / i;
var C = B * c, T = B + C, Q = V - T;
return [
  ["Deuda pendiente", B, "eur"],
  ["Comisión de cancelación", C, "eur"],
  ["Total para cancelar el préstamo", T, "eur"],
  [Q >= 0 ? "Te queda tras la venta" : "Tienes que poner de tu bolsillo", Math.abs(Q), "eur"],
  ["Cuota mensual que dejas de pagar", q, "eur"],
  ["Intereses que te ahorras al cancelar", q * (n - k) - B, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con la cuota fija del sistema francés, la deuda pendiente tras <em>k</em> cuotas es:</p>
<code class="formula">Deuda = P × (1 + i)<sup>k</sup> − cuota × ((1 + i)<sup>k</sup> − 1) ÷ i</code>
<p>A esa deuda se suma la comisión por cancelación anticipada de tu contrato. Lo que te queda es el precio de venta menos el total para cancelar.</p>
<h2>Ejemplo</h2>
<p>Financiaste 20.000 € al 8 % a 72 meses (cuota de unos 351 €) y llevas 24 cuotas: debes unos 14.360 €. Con un 1 % de comisión, cancelar cuesta unos 14.510 €. Si vendes el coche por 13.000 €, tendrías que poner unos 1.510 € de tu bolsillo, pero dejas de pagar unos 2.470 € de intereses.</p>
<h2>La reserva de dominio</h2>
<p>Muchos coches financiados tienen una <strong>reserva de dominio</strong> a favor de la financiera inscrita en el Registro de Bienes Muebles: hasta que no cancelas el préstamo y la levantas, no puedes transferir el coche a otra persona. Lo habitual es cancelar el préstamo con el dinero del comprador o de la venta al concesionario, que muchas veces se encarga del trámite.</p>
""",
        "faq": [
            ("¿Puedo vender un coche que no he terminado de pagar?", "Sí, pero si tiene reserva de dominio primero hay que cancelar el préstamo y levantarla. Muchos concesionarios lo gestionan al aceptarlo como parte del pago."),
            ("¿Por qué debo más de lo que vale el coche?", "Porque un coche pierde valor muy rápido los primeros años, más deprisa de lo que baja la deuda con plazos largos."),
            ("¿Cómo sé si mi coche tiene reserva de dominio?", "Pide una nota informativa al Registro de Bienes Muebles o un informe del vehículo en la DGT."),
        ],
        "relacionadas": ["cuota-prestamo-coche", "financiacion-cuota-final-coche", "amortizacion-anticipada", "financiar-coche-o-pagar-al-contado"],
    },
    {
        "slug": "sueldo-necesario-hipoteca",
        "titulo": "Sueldo necesario para una hipoteca",
        "titulo_seo": "Sueldo necesario para una hipoteca: cuánto tengo que ganar",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el sueldo neto que necesitas para que el banco te dé una hipoteca de un importe, según el interés, el plazo y tus otras deudas.",
        "palabras": ["sueldo necesario hipoteca", "cuanto tengo que ganar para una hipoteca", "sueldo minimo hipoteca", "ingresos necesarios hipoteca", "cuanto hay que cobrar para hipoteca de 200000"],
        "intro": "Escribe cuánto quieres pedir, el interés y el plazo. Verás la cuota y el sueldo neto mínimo para que no supere el porcentaje de ingresos que suelen aceptar los bancos.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la hipoteca", "valor": 180000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "deu", "etiqueta": "Otras deudas al mes (préstamos, tarjetas)", "valor": 150, "unidad": "€", "min": 0, "paso": 10},
            {"id": "pct", "etiqueta": "Máximo de ingresos para deudas", "valor": 35, "unidad": "%", "min": 10, "max": 60, "paso": 1, "ayuda": "Los bancos suelen pedir que todas las deudas no pasen del 30-40 % del sueldo neto."},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), d = Number(v.deu) || 0, p = Number(v.pct) / 100;
if (!(P > 0)) return "Escribe el importe de la hipoteca.";
if (!(n >= 1)) return "Escribe el plazo.";
if (!(p > 0)) return "Escribe el porcentaje máximo de ingresos.";
var q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
var s = (q + d) / p;
return [
  ["Sueldo neto mensual necesario (12 pagas)", s, "eur"],
  ["En 14 pagas", s * 12 / 14, "eur"],
  ["Sueldo neto anual necesario", s * 12, "eur0"],
  ["Cuota de la hipoteca", q, "eur"],
  ["Total de deudas al mes", q + d, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula la cuota con el sistema francés. Después se suman tus otras deudas y se divide entre el porcentaje máximo de ingresos que quieres dedicar a pagarlas:</p>
<code class="formula">Sueldo neto necesario = (cuota + otras deudas) ÷ porcentaje máximo</code>
<p>Si en pareja pedís la hipoteca juntos, el resultado es la suma de los dos sueldos netos.</p>
<h2>Ejemplo</h2>
<p>Una hipoteca de 180.000 € al 2,8 % a 30 años tiene una cuota de 739,61 €. Con 150 € de otras deudas y un máximo del 35 %, necesitas ganar unos 2.541,74 € netos al mes en 12 pagas (unos 2.178,64 € en 14 pagas), es decir, unos 30.500 € netos al año.</p>
<h2>Qué más mira el banco</h2>
<p>Además del sueldo, el banco valora la estabilidad del empleo (contrato indefinido, antigüedad), que tengas ahorrado el 20 % del precio y los gastos, y tu historial en los ficheros de morosidad. El porcentaje del 30-40 % es una referencia habitual, no una norma legal.</p>
""",
        "faq": [
            ("¿Cuánto tengo que ganar para una hipoteca de 200.000 €?", "Al 2,8 % a 30 años la cuota es de unos 822 €. Sin otras deudas y con un máximo del 35 %, necesitarías unos 2.350 € netos al mes."),
            ("¿Cuenta el sueldo bruto o el neto?", "El neto: lo que cobras en la cuenta. Los bancos lo comprueban con las nóminas y la declaración de la renta."),
            ("¿Y si somos dos?", "Se suman los ingresos netos de los dos titulares, y también las deudas de los dos."),
        ],
        "relacionadas": ["cuanta-hipoteca-puedo-pagar", "hipoteca", "cuanto-me-prestan-segun-cuota", "cuota-hipoteca-segun-sueldo-pareja"],
    },
    {
        "slug": "novacion-hipoteca-ahorro",
        "titulo": "Novación de hipoteca: cuánto ahorro bajando el interés",
        "titulo_seo": "Novación de hipoteca: ahorro al bajar el interés con tu banco",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto bajas la cuota y cuánto ahorras en intereses al negociar con tu banco un interés más bajo, y si compensan los gastos de la novación.",
        "palabras": ["novacion hipoteca", "ahorro novacion hipoteca", "bajar interes hipoteca mismo banco", "renegociar hipoteca", "compensa novacion hipoteca", "gastos novacion hipoteca"],
        "intro": "Escribe lo que te queda por pagar, los años que faltan, el interés actual y el que te ofrece tu banco. Verás la nueva cuota, el ahorro y cuándo recuperas los gastos.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital pendiente", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "anios", "etiqueta": "Años que faltan", "valor": 20, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "act", "etiqueta": "Interés actual (TIN)", "valor": 3.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "nue", "etiqueta": "Nuevo interés (TIN)", "valor": 2.6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "gas", "etiqueta": "Gastos de la novación", "valor": 1200, "unidad": "€", "min": 0, "paso": 50, "ayuda": "Notaría, registro, gestoría y la comisión de novación si la hay."},
        ],
        "calculo": r"""
var P = Number(v.cap), n = Math.round(Number(v.anios) * 12), a = (Number(v.act) || 0) / 1200, b = (Number(v.nue) || 0) / 1200, g = Number(v.gas) || 0;
if (!(P > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe los años que faltan.";
function cuota(i) { return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var q1 = cuota(a), q2 = cuota(b), ah = q1 - q2, tot = ah * n;
var r = [
  ["Ahorro en la cuota al mes", ah, "eur"],
  ["Cuota actual", q1, "eur"],
  ["Nueva cuota", q2, "eur"],
  ["Ahorro total en intereses", tot, "eur0"],
  ["Ahorro neto tras los gastos", tot - g, "eur0"],
];
if (ah > 0) r.push(["Meses para recuperar los gastos", Math.ceil(g / ah), "meses"]);
r.push(["Veredicto", ah <= 0 ? "El nuevo interés no es más bajo: no hay ahorro" : (tot > g ? "Compensa: ahorras más de lo que cuesta la novación" : "No compensa: los gastos superan el ahorro"), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calcula la cuota con el sistema francés con el interés actual y con el nuevo, manteniendo el capital pendiente y el plazo que falta:</p>
<code class="formula">Cuota = P × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>La diferencia por el número de cuotas que quedan es el ahorro en intereses. Restando los gastos de la novación sabes si compensa, y dividiendo los gastos entre el ahorro mensual, cuántos meses tardas en recuperarlos.</p>
<h2>Ejemplo</h2>
<p>Con 150.000 € pendientes a 20 años, pasar del 3,5 % al 2,6 % baja la cuota de 869,94 € a 802,18 €: 67,76 € al mes. En 20 años ahorras unos 16.260 € de intereses; con 1.200 € de gastos, el ahorro neto es de unos 15.060 € y los gastos se recuperan en 18 meses.</p>
<h2>Novación o subrogación</h2>
<p>La novación se firma con tu propio banco. Si otro banco te ofrece mejores condiciones, puedes cambiar la hipoteca de banco (subrogación), y tu banco tiene derecho a igualar la oferta. En la novación también se puede cambiar el plazo o pasar de interés variable a fijo.</p>
""",
        "faq": [
            ("¿Qué gastos tiene una novación?", "Notaría y registro, la gestoría y, si el contrato la prevé, una comisión de novación. Pide al banco el desglose antes de firmar."),
            ("¿Puedo negociar sin cambiar de banco?", "Sí. Llevar una oferta de otro banco por escrito suele ayudar a conseguir una rebaja."),
            ("¿Cambian los seguros vinculados?", "Puede que el banco pida contratar o mantener productos a cambio del nuevo interés. Súmalos para ver el ahorro real."),
        ],
        "relacionadas": ["cambiar-hipoteca-de-banco", "hipoteca-bonificada-compensa", "hipoteca", "ampliar-plazo-hipoteca"],
    },
    {
        "slug": "prestamo-pagos-semanales",
        "titulo": "Préstamo con cuotas semanales o quincenales",
        "titulo_seo": "Préstamo con pagos semanales o quincenales: cuota e intereses",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de un préstamo que se paga cada semana, cada quincena o cada mes, el número de pagos y los intereses totales.",
        "palabras": ["prestamo pagos semanales", "cuota semanal prestamo", "prestamo quincenal", "calcular pago semanal", "prestamo cuotas quincenales", "credito pagos semanales"],
        "intro": "Escribe el importe, el interés anual y el plazo, y elige cada cuánto pagas. Verás la cuota de cada pago y lo que pagarás en intereses comparado con pagar al mes.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés anual (TIN)", "valor": 9, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "anios", "etiqueta": "Plazo", "valor": 5, "unidad": "años", "min": 0.25, "max": 30, "paso": 0.25},
            {"id": "f", "etiqueta": "Frecuencia de pago", "tipo": "opciones", "valor": "52", "opciones": [("52", "Semanal (52 pagos al año)"), ("26", "Cada dos semanas (26 al año)"), ("24", "Quincenal (24 al año)"), ("12", "Mensual (12 al año)")]},
        ],
        "calculo": r"""
var P = Number(v.imp), t = (Number(v.tin) || 0) / 100, A = Number(v.anios), f = Number(v.f);
if (!(P > 0)) return "Escribe el importe del préstamo.";
if (!(A > 0)) return "Escribe el plazo.";
function cuota(fr) { var n = Math.round(A * fr), r = t / fr; return [r === 0 ? P / n : P * r / (1 - Math.pow(1 + r, -n)), n]; }
var x = cuota(f), m = cuota(12);
return [
  ["Cuota de cada pago", x[0], "eur"],
  ["Número de pagos", x[1], "int"],
  ["Intereses totales", x[0] * x[1] - P, "eur"],
  ["Total a devolver", x[0] * x[1], "eur"],
  ["Cuota si pagaras al mes", m[0], "eur"],
  ["Intereses pagando al mes", m[0] * m[1] - P, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Es el sistema francés con cuotas fijas, pero el interés de cada periodo es el interés anual dividido entre el número de pagos del año:</p>
<code class="formula">Cuota = P × r ÷ (1 − (1 + r)<sup>−n</sup>), con r = TIN ÷ pagos al año</code>
<p>donde <em>n</em> es el número total de pagos (años × pagos al año).</p>
<h2>Ejemplo</h2>
<p>Un préstamo de 10.000 € al 9 % a 5 años con pagos semanales tiene 260 cuotas de 47,79 € y unos intereses de 2.426,69 €. Pagando al mes serían 60 cuotas de 207,58 € y 2.455,01 € de intereses: pagar más a menudo ahorra unos 28 €, porque el capital baja antes.</p>
<h2>Cuándo interesa</h2>
<p>Los pagos semanales o quincenales encajan con quien cobra por semanas o quincenas y prefiere cuotas pequeñas. El ahorro de intereses es pequeño; lo importante es comparar la TAE, que incluye las comisiones.</p>
""",
        "faq": [
            ("¿Se pagan menos intereses con cuotas semanales?", "Un poco menos con el mismo interés anual, porque devuelves capital antes. La diferencia suele ser pequeña."),
            ("¿Es lo mismo cada dos semanas que quincenal?", "No del todo: cada dos semanas son 26 pagos al año y quincenal son 24 (dos al mes)."),
            ("¿Qué interés uso?", "El TIN anual del contrato. Para comparar préstamos entre sí, usa la TAE."),
        ],
        "relacionadas": ["prestamo-personal", "hipoteca-pagos-quincenales", "cuadro-amortizacion-prestamo", "tae"],
    },
    {
        "slug": "ratio-cobertura-deuda-dscr",
        "titulo": "Ratio de cobertura de la deuda (DSCR)",
        "titulo_seo": "Ratio de cobertura del servicio de la deuda (DSCR): calculadora",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el DSCR de una empresa o un inmueble en alquiler: cuántas veces cubren sus ingresos las cuotas del préstamo y el préstamo máximo.",
        "palabras": ["dscr", "ratio cobertura servicio deuda", "debt service coverage ratio", "ratio cobertura deuda", "dscr inmueble alquiler", "calcular dscr"],
        "intro": "Escribe los ingresos netos de explotación al año y las condiciones del préstamo. Verás el DSCR, si el banco lo vería bien y cuánto podrías pedir como máximo.",
        "campos": [
            {"id": "noi", "etiqueta": "Ingresos netos de explotación al año", "valor": 60000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "Ingresos menos gastos de funcionamiento, antes de pagar el préstamo y los impuestos (en empresas, se suele usar el EBITDA)."},
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 500000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 4, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 20, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "obj", "etiqueta": "DSCR que pide el banco", "valor": 1.25, "min": 1, "max": 3, "paso": 0.05},
        ],
        "calculo": r"""
var N = Number(v.noi), P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), o = Number(v.obj);
if (!(N > 0)) return "Escribe los ingresos netos de explotación.";
if (!(n >= 1)) return "Escribe el plazo.";
if (!(o > 0)) return "Escribe el DSCR objetivo.";
var q = P > 0 ? (i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n))) : 0;
var S = q * 12, cm = N / o / 12, Pmax = i === 0 ? cm * n : cm * (1 - Math.pow(1 + i, -n)) / i;
var r = [];
if (S > 0) {
  var d = N / S;
  r.push(["DSCR", d, "num"]);
  r.push(["Servicio de la deuda al año", S, "eur0"]);
  r.push(["Valoración", d < 1 ? "Los ingresos no cubren las cuotas" : (d < o ? "Cubre las cuotas, pero por debajo de lo que pide el banco" : "Buena cobertura: cumple el ratio que pide el banco"), "texto"]);
}
r.push(["Cuota mensual máxima para el ratio objetivo", cm, "eur"]);
r.push(["Préstamo máximo para el ratio objetivo", Pmax, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El DSCR (<em>debt service coverage ratio</em>) compara lo que genera el negocio o el inmueble con lo que hay que pagar del préstamo en un año, sumando intereses y capital:</p>
<code class="formula">DSCR = ingresos netos de explotación ÷ servicio anual de la deuda</code>
<p>Un DSCR de 1 significa que los ingresos cubren justo las cuotas. Los bancos suelen pedir 1,2-1,3 o más para tener margen. El préstamo máximo se obtiene buscando la cuota que deja el ratio exacto que pide el banco.</p>
<h2>Ejemplo</h2>
<p>Un local que genera 60.000 € netos al año, con un préstamo de 500.000 € al 4 % a 20 años, paga unas cuotas de 36.358,82 € al año: el DSCR es de 1,65. Con un ratio exigido de 1,25, la cuota máxima sería de 4.000 € al mes y el préstamo máximo, de unos 660.087 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Por debajo de 1, el negocio necesita poner dinero de otra parte para pagar el préstamo. Entre 1 y el ratio exigido, es ajustado: una bajada de ingresos o una subida de tipos lo deja sin cubrir.</p>
""",
        "faq": [
            ("¿Qué es un buen DSCR?", "A partir de 1,25 se considera cómodo en la mayoría de préstamos a empresas e inmobiliarios. Por debajo de 1 los ingresos no llegan para pagar."),
            ("¿Qué ingresos se usan?", "Los ingresos de explotación menos los gastos de funcionamiento, sin restar las cuotas del préstamo ni los impuestos. En empresas se usa a menudo el EBITDA."),
            ("¿En qué se diferencia de deuda/EBITDA?", "El DSCR mira si se pueden pagar las cuotas de cada año; la deuda/EBITDA mira cuántos años de beneficio harían falta para devolver toda la deuda."),
        ],
        "relacionadas": ["rentabilidad-con-hipoteca", "prestamo-personal", "cuanto-me-prestan-segun-cuota", "cuadro-amortizacion-prestamo"],
    },
    {
        "slug": "pagos-vivienda-sobre-plano",
        "titulo": "Pagos de una vivienda sobre plano",
        "titulo_seo": "Comprar vivienda sobre plano: reserva, pagos durante la obra y entrega",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto pagas al reservar, al firmar el contrato, cada mes durante la obra y en la entrega al comprar una vivienda nueva sobre plano, con IVA.",
        "palabras": ["pagos vivienda sobre plano", "comprar piso sobre plano pagos", "cuanto se paga al reservar piso obra nueva", "entrada piso obra nueva", "pagos a cuenta promotora", "iva vivienda nueva"],
        "intro": "Escribe el precio sin IVA, la reserva y los porcentajes que pide la promotora. Verás cada pago con IVA y lo que tendrás que pagar o financiar en la entrega.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la vivienda sin IVA", "valor": 250000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "iva", "etiqueta": "IVA", "valor": 10, "unidad": "%", "min": 0, "max": 21, "paso": 0.5, "ayuda": "En España, la vivienda nueva tributa al 10 % (4 % solo en vivienda de protección oficial de régimen especial). En Canarias se aplica el IGIC."},
            {"id": "res", "etiqueta": "Reserva (con IVA)", "valor": 6000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "con", "etiqueta": "Pago al firmar el contrato (incluida la reserva)", "valor": 10, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "obra", "etiqueta": "Pagos durante la obra", "valor": 10, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "meses", "etiqueta": "Meses de obra con pagos", "valor": 18, "unidad": "meses", "min": 1, "max": 60, "paso": 1},
        ],
        "calculo": r"""
var p = Number(v.precio), iva = (Number(v.iva) || 0) / 100, R = Number(v.res) || 0, c = (Number(v.con) || 0) / 100, o = (Number(v.obra) || 0) / 100, m = Math.round(Number(v.meses));
if (!(p > 0)) return "Escribe el precio de la vivienda.";
if (!(m >= 1)) return "Escribe los meses de obra.";
if (c + o > 1) return "Los porcentajes de contrato y obra suman más del 100 %.";
var T = p * (1 + iva), C = T * c;
if (R > C) return "La reserva es mayor que el pago al firmar el contrato: sube el porcentaje del contrato.";
var O = T * o, E = T - C - O;
return [
  ["Precio total con IVA", T, "eur"],
  ["IVA", T - p, "eur"],
  ["Reserva", R, "eur"],
  ["Resto al firmar el contrato", C - R, "eur"],
  ["Cuota mensual durante la obra", O / m, "eur"],
  ["Total pagado antes de la entrega", C + O, "eur"],
  ["Pago en la entrega (escritura)", E, "eur"],
  ["Porcentaje que queda para la entrega", E / T * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El precio con IVA se reparte en los pagos que fija la promotora:</p>
<code class="formula">Precio con IVA = precio × (1 + IVA)</code>
<p>Al firmar el contrato de compraventa pagas el porcentaje acordado, del que se descuenta la reserva. Durante la obra pagas otro porcentaje en cuotas mensuales, y el resto se paga al firmar la escritura en la entrega, normalmente con la hipoteca.</p>
<h2>Ejemplo</h2>
<p>Un piso de 250.000 € más el 10 % de IVA cuesta 275.000 €. Con 6.000 € de reserva, un 10 % al contrato y un 10 % en 18 meses de obra, pagas 21.500 € al firmar, 1.527,78 € al mes durante la obra y 55.000 € antes de la entrega. En la entrega quedan 220.000 € (el 80 %), que es lo que se suele financiar con la hipoteca.</p>
<h2>El IVA y tus cantidades a cuenta</h2>
<p>La vivienda nueva tributa al tipo reducido del IVA del 10 % (artículo 91 de la Ley 37/1992 del IVA; fuente: Agencia Tributaria, 2026). Cada pago a cuenta lleva su IVA. Por la Ley de Ordenación de la Edificación, la promotora debe garantizar las cantidades entregadas antes de la entrega con un aval o un seguro: pide el certificado de cada pago.</p>
""",
        "faq": [
            ("¿Cuánto se paga al reservar un piso sobre plano?", "Depende de la promotora: suele ser una cantidad fija de entre 3.000 y 10.000 € que luego se descuenta del pago al firmar el contrato."),
            ("¿Qué IVA tiene una vivienda nueva?", "El 10 % en la península y Baleares. En Canarias se aplica el IGIC. Además, hay que pagar el impuesto de actos jurídicos documentados de la escritura, que depende de la comunidad."),
            ("¿Y si la promotora no termina la obra?", "Las cantidades entregadas a cuenta deben estar garantizadas por un aval bancario o un seguro, y puedes reclamarlas con sus intereses."),
        ],
        "relacionadas": ["hipoteca", "gastos-constitucion-hipoteca", "porcentaje-financiacion-hipoteca", "ahorro-entrada-piso"],
    },
    {
        "slug": "cuota-real-hipoteca-con-seguros",
        "titulo": "Cuota real de la hipoteca con seguros",
        "titulo_seo": "Cuota real de la hipoteca sumando los seguros vinculados",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula lo que pagas de verdad cada mes por tu hipoteca sumando a la cuota los seguros de hogar y vida y los demás productos vinculados.",
        "palabras": ["cuota real hipoteca", "hipoteca con seguros", "coste seguros vinculados hipoteca", "cuota hipoteca mas seguro vida y hogar", "cuanto pago de verdad por la hipoteca"],
        "intro": "Escribe las condiciones de la hipoteca y lo que pagas por los seguros y otros productos que te pide el banco. Verás la cuota real al mes y el interés que equivale a pagarlo todo.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la hipoteca", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 2.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "hog", "etiqueta": "Seguro de hogar al año", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
            {"id": "vida", "etiqueta": "Seguro de vida al año", "valor": 400, "unidad": "€", "min": 0, "paso": 10},
            {"id": "otros", "etiqueta": "Otros productos al mes (alarma, tarjeta, cuenta)", "valor": 15, "unidad": "€", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.imp), t = Number(v.tin) || 0, n = Math.round(Number(v.anios) * 12);
var s = (Number(v.hog) || 0) / 12 + (Number(v.vida) || 0) / 12 + (Number(v.otros) || 0);
if (!(P > 0)) return "Escribe el importe de la hipoteca.";
if (!(n >= 1)) return "Escribe el plazo.";
function cuota(tt) { var i = tt / 1200; return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var q = cuota(t), Q = q + s, lo = 0, hi = 100;
for (var k = 0; k < 100; k++) { var mid = (lo + hi) / 2; if (cuota(mid) < Q) lo = mid; else hi = mid; }
return [
  ["Cuota real al mes", Q, "eur"],
  ["Cuota de la hipoteca", q, "eur"],
  ["Seguros y productos al mes", s, "eur"],
  ["Coste de los seguros en todo el plazo", s * n, "eur0"],
  ["Interés que equivale a pagarlo todo", (lo + hi) / 2, "pct"],
  ["Parte de la cuota real que son seguros", s / Q * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cuota de la hipoteca se calcula con el sistema francés. A ella se suman los seguros pasados a mes y los demás productos:</p>
<code class="formula">Cuota real = cuota + (seguro de hogar + seguro de vida) ÷ 12 + otros productos al mes</code>
<p>El <strong>interés equivalente</strong> es el tipo al que tendrías que pagar una hipoteca sin seguros para que la cuota fuera igual que tu cuota real. Sirve para comparar una oferta bonificada con otra sin productos.</p>
<h2>Ejemplo</h2>
<p>Una hipoteca de 200.000 € al 2,5 % a 30 años tiene una cuota de 790,24 €. Con 300 € de seguro de hogar, 400 € de seguro de vida al año y 15 € de otros productos, pagas 73,33 € más: la cuota real es de 863,58 €. Es como pagar una hipoteca sin seguros al 3,19 %.</p>
<h2>Ten en cuenta</h2>
<p>El seguro de hogar (al menos de daños) es obligatorio en una hipoteca, pero no tienes por qué contratarlo con el banco salvo que lo exija para la bonificación. El seguro de vida suele encarecerse con la edad, así que el coste real a largo plazo puede ser mayor que el calculado.</p>
""",
        "faq": [
            ("¿Son obligatorios los seguros de la hipoteca?", "Solo el seguro de daños del inmueble. El de vida y los demás productos son voluntarios, aunque el banco puede bajar el interés si los contratas."),
            ("¿Puedo cambiar de seguro sin perder la bonificación?", "Depende del contrato. Algunos bancos aceptan seguros de otra compañía con las mismas coberturas; otros pierden la bonificación."),
            ("¿Qué es el interés equivalente?", "El tipo de una hipoteca sin productos con la misma cuota que tu cuota real. Si una oferta sin vinculación tiene un interés menor, te sale más barata."),
        ],
        "relacionadas": ["hipoteca-bonificada-compensa", "seguro-vida-hipoteca-coste", "hipoteca", "coste-total-hipoteca"],
    },
    {
        "slug": "coste-descubierto-cuenta",
        "titulo": "Coste de un descubierto en la cuenta",
        "titulo_seo": "Cuánto cuesta un descubierto en cuenta: intereses, comisión y límite legal",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto te cobra el banco por quedarte en números rojos: intereses, comisión por descubierto, TAE y si supera el límite legal para consumidores.",
        "palabras": ["coste descubierto cuenta", "numeros rojos cuenta", "comision descubierto", "intereses descubierto", "limite legal descubierto", "descubierto tacito tae"],
        "intro": "Escribe cuánto dinero has dejado en negativo, cuántos días y lo que dice tu contrato. Verás lo que te cobran y si la TAE supera el límite legal.",
        "campos": [
            {"id": "imp", "etiqueta": "Saldo en negativo", "valor": 500, "unidad": "€", "min": 0, "paso": 10},
            {"id": "dias", "etiqueta": "Días en descubierto", "valor": 10, "unidad": "días", "min": 1, "max": 365, "paso": 1},
            {"id": "int", "etiqueta": "Interés anual del descubierto", "valor": 7, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "com", "etiqueta": "Comisión por descubierto", "valor": 4.5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "min", "etiqueta": "Comisión mínima", "valor": 15, "unidad": "€", "min": 0, "paso": 1},
            {"id": "legal", "etiqueta": "Interés legal del dinero", "valor": 3.25, "unidad": "%", "min": 0, "paso": 0.05, "ayuda": "3,25 % en 2026 (Ley de Presupuestos prorrogada)."},
        ],
        "calculo": r"""
var I = Number(v.imp), D = Math.round(Number(v.dias)), t = (Number(v.int) || 0) / 100, c = (Number(v.com) || 0) / 100, mn = Number(v.min) || 0, L = (Number(v.legal) || 0) * 2.5;
if (!(I > 0)) return "Escribe el saldo en negativo.";
if (!(D >= 1)) return "Escribe los días en descubierto.";
var it = I * t * D / 365, cm = c > 0 || mn > 0 ? Math.max(I * c, mn) : 0, C = it + cm;
var tae = (Math.pow(1 + C / I, 365 / D) - 1) * 100;
var tope = I * (Math.pow(1 + L / 100, D / 365) - 1);
var r = [
  ["Coste total del descubierto", C, "eur"],
  ["Intereses", it, "eur"],
  ["Comisión", cm, "eur"],
  ["TAE del descubierto", tae, "pct"],
  ["TAE máxima legal (2,5 × interés legal)", L, "pct"],
  ["Coste máximo legal para este descubierto", tope, "eur"],
];
r.push(["Valoración", tae > L ? "Supera el límite legal para consumidores: puedes reclamar al banco lo cobrado de más" : "Dentro del límite legal", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los intereses se calculan por días sobre el saldo negativo, y la comisión es un porcentaje del saldo con un mínimo:</p>
<code class="formula">Intereses = saldo × interés × días ÷ 365</code>
<p>Con el coste total se calcula la TAE: <code>TAE = (1 + coste ÷ saldo)<sup>365 ÷ días</sup> − 1</code>.</p>
<h2>El límite legal</h2>
<p>En los descubiertos tácitos en cuentas de consumidores, los intereses más las comisiones no pueden dar una TAE superior a <strong>2,5 veces el interés legal del dinero</strong> (artículo 20.4 de la Ley 16/2011 de contratos de crédito al consumo; fuente: Banco de España, Portal del Cliente Bancario). Con el interés legal del 3,25 % vigente en 2026, el tope es una TAE del 8,125 %.</p>
<h2>Ejemplo</h2>
<p>Quedarse 500 € en negativo 10 días con un 7 % de interés y una comisión del 4,5 % (mínimo 15 €) supondría 0,96 € de intereses y 22,50 € de comisión: 23,46 €. Eso equivale a una TAE de más del 400 %, muy por encima del 8,125 %: con el límite legal, ese descubierto no podría costar más de unos 1,07 €.</p>
""",
        "faq": [
            ("¿Me pueden cobrar comisión por un descubierto?", "Sí, si está en el contrato, pero si eres consumidor la suma de intereses y comisiones no puede superar una TAE de 2,5 veces el interés legal del dinero."),
            ("¿Qué hago si me han cobrado de más?", "Reclama primero al servicio de atención al cliente del banco. Si no te responde en el plazo legal o no te da la razón, puedes acudir al Banco de España."),
            ("¿Se aplica también a empresas y autónomos?", "No. El límite de la Ley 16/2011 protege a los consumidores. Para empresas rige lo pactado en el contrato."),
        ],
        "relacionadas": ["tasa-de-usura-prestamo", "deuda-tarjeta", "intereses-prestamo-por-dias", "tae"],
    },
    {
        "slug": "comparar-ofertas-hipoteca",
        "titulo": "Comparar tres ofertas de hipoteca",
        "titulo_seo": "Comparar ofertas de hipoteca con bonificaciones y gastos",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara tres ofertas de hipoteca con su interés, los gastos iniciales y el coste de los productos vinculados, y descubre cuál te sale más barata en total.",
        "palabras": ["comparar ofertas hipoteca", "comparar hipotecas", "que hipoteca es mejor", "comparador hipotecas bonificaciones", "hipoteca mas barata coste total"],
        "intro": "Escribe el importe y el plazo, y para cada oferta el interés, los gastos al firmar y lo que pagas al año por seguros y otros productos. Verás el coste total de cada una.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe de la hipoteca", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "t1", "etiqueta": "Oferta A: interés (TIN)", "valor": 2.3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "g1", "etiqueta": "Oferta A: gastos al firmar", "valor": 1500, "unidad": "€", "min": 0, "paso": 50},
            {"id": "p1", "etiqueta": "Oferta A: productos vinculados al año", "valor": 600, "unidad": "€", "min": 0, "paso": 10},
            {"id": "t2", "etiqueta": "Oferta B: interés (TIN)", "valor": 2.6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "g2", "etiqueta": "Oferta B: gastos al firmar", "valor": 800, "unidad": "€", "min": 0, "paso": 50},
            {"id": "p2", "etiqueta": "Oferta B: productos vinculados al año", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
            {"id": "t3", "etiqueta": "Oferta C: interés (TIN)", "valor": 2.45, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "g3", "etiqueta": "Oferta C: gastos al firmar", "valor": 0, "unidad": "€", "min": 0, "paso": 50},
            {"id": "p3", "etiqueta": "Oferta C: productos vinculados al año", "valor": 350, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var P = Number(v.imp), A = Number(v.anios), n = Math.round(A * 12);
if (!(P > 0)) return "Escribe el importe de la hipoteca.";
if (!(n >= 1)) return "Escribe el plazo.";
function cuota(t) { var i = t / 1200; return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var L = ["A", "B", "C"], tot = [], r = [];
for (var k = 1; k <= 3; k++) {
  var q = cuota(Number(v["t" + k]) || 0), T = q * n + (Number(v["g" + k]) || 0) + (Number(v["p" + k]) || 0) * A;
  tot.push(T);
  r.push(["Oferta " + L[k - 1] + ": cuota + productos al mes", q + (Number(v["p" + k]) || 0) / 12, "eur"]);
  r.push(["Oferta " + L[k - 1] + ": coste total", T, "eur0"]);
}
var b = tot.indexOf(Math.min.apply(null, tot)), s = tot.slice().sort(function (x, y) { return x - y; });
r.unshift(["Diferencia con la segunda más barata", s[1] - s[0], "eur0"]);
r.unshift(["La más barata", "Oferta " + L[b], "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada oferta se calcula la cuota con el sistema francés y se suma todo lo que pagarás durante el plazo:</p>
<code class="formula">Coste total = cuota × meses + gastos al firmar + productos vinculados al año × años</code>
<p>Los gastos al firmar incluyen la tasación, la comisión de apertura si la hay y cualquier otro pago que te toque (por ley, el banco paga la notaría, el registro, la gestoría y el impuesto de la escritura de la hipoteca).</p>
<h2>Ejemplo</h2>
<p>Para 200.000 € a 30 años: la oferta A (2,30 %, 1.500 € de gastos y 600 € al año en productos) cuesta unos 296.557 €; la B (2,60 % sin productos y 800 € de gastos), unos 289.045 €; y la C (2,45 % y 350 € al año), unos 293.119 €. La más barata es la B, aunque tiene el interés más alto, porque no obliga a contratar productos.</p>
<h2>Consejos para comparar</h2>
<p>Pide a cada banco la FEIN (Ficha Europea de Información Normalizada), que recoge la TAE y el coste de los productos. Comprueba qué pasa si dejas un producto: cuánto sube el interés. Y ten en cuenta que el precio de los seguros puede cambiar con los años.</p>
""",
        "faq": [
            ("¿Basta con comparar la TAE?", "Es un buen punto de partida, pero la TAE de las ofertas bonificadas no siempre incluye todo el coste de los seguros a lo largo de los años. Sumar el coste total lo deja más claro."),
            ("¿Qué gastos paga el cliente al firmar una hipoteca?", "Con la Ley 5/2019, el cliente paga la tasación y las copias de la escritura que pida; el banco paga notaría, registro, gestoría y el impuesto de actos jurídicos documentados."),
            ("¿Puedo comparar una hipoteca fija con una variable?", "Aquí se supone que el interés no cambia. Para una variable, usa la calculadora de escenarios del euríbor."),
        ],
        "relacionadas": ["hipoteca-bonificada-compensa", "cuota-real-hipoteca-con-seguros", "comparar-prestamos", "coste-total-hipoteca"],
    },
    {
        "slug": "deuda-ebitda-empresa",
        "titulo": "Ratio deuda neta / EBITDA",
        "titulo_seo": "Ratio deuda neta/EBITDA: calculadora y años para devolver la deuda",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el ratio deuda neta/EBITDA de una empresa, cuántos años de beneficio harían falta para devolver la deuda y la cobertura de intereses.",
        "palabras": ["deuda neta ebitda", "ratio deuda ebitda", "calcular deuda neta", "apalancamiento empresa", "cobertura de intereses", "endeudamiento empresa ratio"],
        "intro": "Escribe la deuda financiera, la caja, el EBITDA anual y lo que paga la empresa en intereses. Verás el ratio, una valoración y la cobertura de intereses.",
        "campos": [
            {"id": "deu", "etiqueta": "Deuda financiera (préstamos, créditos, bonos)", "valor": 900000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "caja", "etiqueta": "Caja e inversiones líquidas", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "ebitda", "etiqueta": "EBITDA anual", "valor": 300000, "unidad": "€", "paso": 1000, "ayuda": "Beneficio antes de intereses, impuestos, amortizaciones y depreciaciones."},
            {"id": "gf", "etiqueta": "Gastos financieros al año (opcional)", "valor": 40000, "unidad": "€", "min": 0, "paso": 500},
        ],
        "calculo": r"""
var D = Number(v.deu) || 0, C = Number(v.caja) || 0, E = Number(v.ebitda), G = Number(v.gf) || 0;
if (!(E > 0)) return "Con un EBITDA cero o negativo el ratio no tiene sentido: la empresa no genera beneficio de explotación para pagar la deuda.";
var N = D - C, x = N / E;
var r = [
  ["Deuda neta / EBITDA", x, "num"],
  ["Deuda neta", N, "eur0"],
  ["Valoración", x <= 0 ? "Sin deuda neta: la caja supera la deuda" : (x < 2 ? "Endeudamiento bajo" : (x < 3 ? "Endeudamiento moderado" : (x < 4 ? "Endeudamiento elevado" : "Endeudamiento muy alto: a los bancos les costará prestar más"))), "texto"],
];
if (N > 0) r.push(["Años de EBITDA para devolver la deuda neta", x, "anios"]);
if (G > 0) r.push(["Cobertura de intereses (EBITDA / gastos financieros)", E / G, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La deuda neta es la deuda con coste (préstamos, pólizas, bonos, leasing) menos el dinero en caja. Se compara con el EBITDA, que es lo que genera el negocio antes de intereses, impuestos y amortizaciones:</p>
<code class="formula">Ratio = (deuda financiera − caja) ÷ EBITDA</code>
<p>El resultado se lee como los años que tardaría la empresa en devolver la deuda si dedicara todo su EBITDA a ello. La <strong>cobertura de intereses</strong> (EBITDA ÷ gastos financieros) indica cuántas veces cubre el negocio los intereses que paga.</p>
<h2>Ejemplo</h2>
<p>Una empresa con 900.000 € de deuda, 150.000 € en caja y 300.000 € de EBITDA tiene una deuda neta de 750.000 € y un ratio de 2,5: endeudamiento moderado. Si paga 40.000 € de intereses, su cobertura es de 7,5 veces.</p>
<h2>Cómo interpretarlo</h2>
<p>Como referencia general, por debajo de 2 se considera un endeudamiento bajo, entre 2 y 3 moderado y por encima de 3-4 elevado, aunque depende mucho del sector: las empresas con ingresos muy estables (energía, infraestructuras) suelen soportar ratios más altos.</p>
""",
        "faq": [
            ("¿Qué es un buen ratio deuda/EBITDA?", "Por debajo de 2-3 suele considerarse sano. Muchos préstamos a empresas incluyen una cláusula que obliga a mantenerlo por debajo de 3 o 3,5."),
            ("¿Por qué se usa la deuda neta?", "Porque la caja podría usarse para devolver parte de la deuda. Dos empresas con la misma deuda no están igual si una tiene mucho más dinero en el banco."),
            ("¿Qué pasa si el ratio es negativo?", "Significa que la empresa tiene más caja que deuda financiera: no tiene deuda neta."),
        ],
        "relacionadas": ["ratio-cobertura-deuda-dscr", "coste-factoring", "intereses-poliza-credito", "valoracion-dcf"],
    },
    {
        "slug": "prestamo-personal-por-plazos",
        "titulo": "Préstamo personal a distintos plazos",
        "titulo_seo": "Préstamo personal: cuota e intereses a 1, 2, 3, 5 u 8 años",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara de un vistazo la cuota mensual y los intereses de un préstamo personal a 12, 24, 36, 48, 60, 72, 84 y 96 meses.",
        "palabras": ["prestamo personal plazos", "cuota prestamo segun plazo", "prestamo 12 24 36 48 60 meses", "cuanto pago al mes por un prestamo de 12000", "tabla cuotas prestamo"],
        "intro": "Escribe el importe, el interés y la comisión de apertura. Verás en una tabla la cuota y lo que pagas de intereses con cada plazo.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 12000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 7.5, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "ap", "etiqueta": "Comisión de apertura", "valor": 0, "unidad": "%", "min": 0, "max": 5, "paso": 0.1},
        ],
        "calculo": r"""
var P = Number(v.imp), i = (Number(v.tin) || 0) / 1200, a = (Number(v.ap) || 0) / 100;
if (!(P > 0)) return "Escribe el importe del préstamo.";
function e(x) { return x.toLocaleString("es-ES", {minimumFractionDigits: 2, maximumFractionDigits: 2}) + " €"; }
var r = [], ps = [12, 24, 36, 48, 60, 72, 84, 96];
for (var k = 0; k < ps.length; k++) {
  var n = ps[k], q = i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
  r.push(["A " + n + " meses (" + n / 12 + (n === 12 ? " año" : " años") + ")", "cuota " + e(q) + " · intereses " + e(q * n - P), "texto"]);
}
if (a > 0) r.push(["Comisión de apertura (se paga aparte)", P * a, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada plazo se calcula la cuota con el sistema francés y los intereses que pagas en total:</p>
<code class="formula">Cuota = P × i ÷ (1 − (1 + i)<sup>−n</sup>); intereses = cuota × n − P</code>
<p>donde <em>i</em> es el interés mensual (TIN ÷ 12) y <em>n</em> el número de meses.</p>
<h2>Ejemplo</h2>
<p>Un préstamo de 12.000 € al 7,5 %:</p>
<ul>
<li>A 12 meses: cuota de 1.041,09 € e intereses de 493,07 €.</li>
<li>A 36 meses: cuota de 373,27 € e intereses de 1.437,89 €.</li>
<li>A 60 meses: cuota de 240,46 € e intereses de 2.427,32 €.</li>
<li>A 96 meses: cuota de 166,61 € e intereses de 3.994,22 €.</li>
</ul>
<h2>Qué plazo elegir</h2>
<p>Alargar el plazo baja la cuota pero dispara los intereses: pasar de 5 a 8 años baja la cuota unos 74 € y te cuesta unos 1.567 € más. Lo ideal es el plazo más corto con una cuota que puedas pagar con holgura (que tus deudas no pasen del 30-35 % de tus ingresos).</p>
""",
        "faq": [
            ("¿Qué plazo me conviene?", "El más corto que puedas pagar con comodidad. Cuanto más largo, más intereses pagas en total."),
            ("¿Puedo devolverlo antes?", "Sí. En préstamos al consumo la comisión por amortización anticipada no puede superar el 1 % de lo que devuelves (0,5 % si queda menos de un año)."),
            ("¿El interés cambia según el plazo?", "A veces sí: algunos bancos ofrecen un TIN distinto según el plazo. Pruébalo cambiando el interés."),
        ],
        "relacionadas": ["prestamo-personal", "comparar-prestamos", "tae-prestamo-comisiones", "plazo-prestamo-segun-cuota"],
    },
    {
        "slug": "hipoteca-100-financiacion",
        "titulo": "Hipoteca al 100 %: cuota y ahorro necesario",
        "titulo_seo": "Hipoteca al 100 %: cuota, gastos y cuánto cuesta financiar la entrada",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de una hipoteca que financia todo el precio de la vivienda, el ahorro que necesitas para los gastos y lo que te cuesta no poner entrada.",
        "palabras": ["hipoteca 100", "hipoteca 100 financiacion", "hipoteca sin entrada", "hipoteca sin ahorros", "hipoteca al 100 por cien cuota", "financiar el 100 de la vivienda"],
        "intro": "Escribe el precio de la vivienda, los gastos de compra y las condiciones de la hipoteca. Verás la cuota financiando el 100 %, el ahorro que necesitas igualmente y cuánto pagas de más frente a financiar el 80 %.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la vivienda", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "gas", "etiqueta": "Gastos e impuestos de la compra", "valor": 10, "unidad": "%", "min": 0, "max": 20, "paso": 0.5, "ayuda": "El impuesto de la compra (ITP o IVA y AJD) depende de la comunidad; con notaría, registro y tasación suelen sumar entre un 8 y un 14 % del precio."},
            {"id": "fin", "etiqueta": "Porcentaje que financia el banco", "valor": 100, "unidad": "%", "min": 1, "max": 110, "paso": 1},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
        ],
        "calculo": r"""
var p = Number(v.precio), g = (Number(v.gas) || 0) / 100, f = Number(v.fin) / 100, i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12);
if (!(p > 0)) return "Escribe el precio de la vivienda.";
if (!(n >= 1)) return "Escribe el plazo.";
if (!(f > 0)) return "Escribe el porcentaje financiado.";
function cuota(P) { return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var P = p * f, q = cuota(P), P8 = p * 0.8, q8 = cuota(P8);
var aho = Math.max(0, p * (1 + g) - P);
var r = [
  ["Cuota mensual", q, "eur"],
  ["Importe de la hipoteca", P, "eur0"],
  ["Ahorro que necesitas igualmente (entrada y gastos)", aho, "eur0"],
  ["Intereses totales", q * n - P, "eur0"],
];
if (f > 0.8) {
  r.push(["Cuota si financiaras el 80 %", q8, "eur"]);
  r.push(["Cuota de más por no poner entrada", q - q8, "eur"]);
  r.push(["Intereses de más frente al 80 %", (q * n - P) - (q8 * n - P8), "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El importe de la hipoteca es el precio por el porcentaje que financia el banco, y la cuota se calcula con el sistema francés:</p>
<code class="formula">Cuota = P × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>Aunque el banco financie el 100 % del precio, los gastos e impuestos de la compra se pagan aparte: ese es el ahorro mínimo que necesitas. Para ver lo que cuesta no poner entrada, se compara con una hipoteca del 80 %, lo habitual en los bancos.</p>
<h2>Ejemplo</h2>
<p>Un piso de 200.000 € financiado al 100 % al 3 % a 30 años tiene una cuota de 843,21 € y unos 103.555 € de intereses. Aun así necesitas unos 20.000 € para los gastos (un 10 %). Financiando el 80 %, la cuota sería de 674,57 €: no poner entrada cuesta 168,64 € más al mes y unos 20.711 € más de intereses.</p>
<h2>Quién puede conseguirla</h2>
<p>Los bancos solo dan hipotecas del 100 % en casos concretos: pisos de su propiedad, perfiles con sueldos altos y estables, avales con otra vivienda o la línea de avales públicos para jóvenes y familias con hijos. Comprueba que la cuota no supera el 30-35 % de tus ingresos netos.</p>
""",
        "faq": [
            ("¿Se puede pedir una hipoteca sin ahorros?", "Es muy difícil: aunque financien el 100 % del precio, los impuestos y gastos de la compra (un 8-14 %) se pagan con ahorros."),
            ("¿Cuánto encarece no poner entrada?", "Además de una cuota más alta, pagas intereses por ese 20 % durante todo el plazo, y el banco puede aplicar un interés algo mayor por el riesgo."),
            ("¿Qué es una hipoteca de más del 100 %?", "La que financia también parte de los gastos. Es poco habitual y suele exigir garantías adicionales."),
        ],
        "relacionadas": ["porcentaje-financiacion-hipoteca", "hipoteca-mas-prestamo-entrada", "entrada-hipoteca-cuanto-aportar", "hipoteca"],
    },
    {
        "slug": "seguro-proteccion-pagos-prestamo",
        "titulo": "Seguro de protección de pagos de un préstamo",
        "titulo_seo": "Seguro de protección de pagos: cuánto encarece tu préstamo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto encarece un préstamo personal o de coche el seguro de protección de pagos, ya sea con prima única financiada o con pago mensual.",
        "palabras": ["seguro proteccion de pagos", "seguro prestamo personal coste", "prima unica seguro prestamo", "seguro de amortizacion prestamo", "cuanto cuesta el seguro del prestamo", "seguro vinculado prestamo coche"],
        "intro": "Escribe el préstamo y lo que cuesta el seguro. Verás la cuota con y sin seguro, lo que pagas de más en total y el interés que equivale a pagarlo todo.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 8, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "meses", "etiqueta": "Plazo", "valor": 60, "unidad": "meses", "min": 1, "max": 120, "paso": 1},
            {"id": "tipo", "etiqueta": "Cómo se paga el seguro", "tipo": "opciones", "valor": "unica", "opciones": [("unica", "Prima única que se suma al préstamo"), ("mes", "Prima mensual")]},
            {"id": "prima", "etiqueta": "Prima del seguro", "valor": 900, "unidad": "€", "min": 0, "paso": 10, "segun": {"tipo": {"unica": "Prima única del seguro", "mes": "Prima mensual del seguro"}}},
        ],
        "calculo": r"""
var P = Number(v.imp), t = Number(v.tin) || 0, n = Math.round(Number(v.meses)), s = Number(v.prima) || 0, u = v.tipo === "unica";
if (!(P > 0)) return "Escribe el importe del préstamo.";
if (!(n >= 1)) return "Escribe el plazo.";
function cuota(C, tt) { var i = tt / 1200; return i === 0 ? C / n : C * i / (1 - Math.pow(1 + i, -n)); }
var q0 = cuota(P, t), q1 = u ? cuota(P + s, t) : q0 + s, extra = (q1 - q0) * n, lo = 0, hi = 200;
for (var k = 0; k < 100; k++) { var mid = (lo + hi) / 2; if (cuota(P, mid) < q1) lo = mid; else hi = mid; }
var r = [
  ["Cuota con seguro", q1, "eur"],
  ["Cuota sin seguro", q0, "eur"],
  ["Coste total del seguro", extra, "eur"],
];
if (u) r.push(["De ello, intereses por financiar la prima", extra - s, "eur"]);
r.push(["Interés que equivale a pagarlo todo", (lo + hi) / 2, "pct"]);
r.push(["El seguro encarece el préstamo un", extra / (q0 * n) * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con <strong>prima única financiada</strong>, el precio del seguro se suma a lo que pides, así que pagas intereses también por él. Con <strong>prima mensual</strong>, se suma a cada cuota:</p>
<code class="formula">Cuota con prima única = (P + prima) × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>El interés equivalente es el tipo al que tendrías que pedir solo el préstamo para pagar la misma cuota que con el seguro. Permite comparar con otra oferta sin seguro.</p>
<h2>Ejemplo</h2>
<p>Un préstamo de 10.000 € al 8 % a 60 meses tiene una cuota de 202,76 €. Si te añaden un seguro con prima única de 900 € financiada, la cuota sube a 221,01 €: pagas 1.094,93 € más en total (194,93 € son intereses de la prima). Es como pedir el préstamo a más del 11,7 % sin seguro.</p>
<h2>Tus derechos</h2>
<p>El seguro de protección de pagos cubre las cuotas si pierdes el empleo, enfermas o fallece el titular, pero tiene exclusiones y carencias. Es voluntario salvo que el banco lo exija para concederte unas condiciones, y en ese caso debe incluirse en la TAE. Si cancelas el préstamo antes, puedes pedir la devolución de la parte de la prima no consumida.</p>
""",
        "faq": [
            ("¿Es obligatorio el seguro de un préstamo personal?", "No por ley. El banco puede ofrecerte mejores condiciones si lo contratas, pero entonces su coste debe estar en la TAE."),
            ("¿Qué es mejor, prima única o mensual?", "La prima mensual suele salir más barata porque no pagas intereses por ella y puedes darla de baja. La prima única financiada encarece más el préstamo."),
            ("¿Me devuelven la prima si cancelo el préstamo antes?", "Sí, la parte proporcional del tiempo que no ha estado cubierto, salvo que el contrato diga otra cosa. Pídela al cancelar."),
        ],
        "relacionadas": ["prestamo-personal", "tae-prestamo-comisiones", "cuota-prestamo-coche", "seguro-vida-hipoteca-coste"],
    },
    {
        "slug": "retraso-cuota-prestamo",
        "titulo": "Coste de retrasarse en una cuota",
        "titulo_seo": "Cuánto cuesta retrasarse en una cuota: intereses de demora y comisión",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula lo que te cuesta pagar tarde una cuota del préstamo o la hipoteca: intereses de demora por días y comisión por reclamación de impagados.",
        "palabras": ["retraso cuota prestamo", "intereses de demora prestamo", "impago cuota hipoteca", "comision reclamacion posiciones deudoras", "que pasa si pago tarde la hipoteca", "recibo prestamo devuelto"],
        "intro": "Escribe la cuota que no has pagado, los días de retraso y lo que dice tu contrato. Verás los intereses de demora, la comisión y el total.",
        "campos": [
            {"id": "q", "etiqueta": "Cuota impagada", "valor": 600, "unidad": "€", "min": 0, "paso": 10},
            {"id": "dias", "etiqueta": "Días de retraso", "valor": 20, "unidad": "días", "min": 1, "max": 365, "paso": 1},
            {"id": "dem", "etiqueta": "Interés de demora anual", "valor": 6, "unidad": "%", "min": 0, "paso": 0.1, "ayuda": "En hipotecas de vivienda a particulares es el interés del préstamo más 3 puntos. En otros préstamos, mira tu contrato."},
            {"id": "com", "etiqueta": "Comisión por reclamación del impago", "valor": 35, "unidad": "€", "min": 0, "paso": 1},
            {"id": "num", "etiqueta": "Cuotas impagadas", "valor": 1, "min": 1, "max": 24, "paso": 1},
        ],
        "calculo": r"""
var q = Number(v.q), D = Math.round(Number(v.dias)), t = (Number(v.dem) || 0) / 100, c = Number(v.com) || 0, k = Math.round(Number(v.num) || 1);
if (!(q > 0)) return "Escribe la cuota impagada.";
if (!(D >= 1)) return "Escribe los días de retraso.";
var it = q * k * t * D / 365, cm = c * k, T = it + cm;
return [
  ["Coste total del retraso", T, "eur"],
  ["Intereses de demora", it, "eur"],
  ["Comisiones por reclamación", cm, "eur"],
  ["Total a pagar para ponerte al día", q * k + T, "eur"],
  ["El retraso encarece la deuda un", T / (q * k) * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los intereses de demora se calculan sobre la cantidad vencida y no pagada, por los días de retraso:</p>
<code class="formula">Intereses de demora = cuotas impagadas × interés de demora × días ÷ 365</code>
<p>A eso se suma la comisión por reclamación de posiciones deudoras, si tu contrato la prevé.</p>
<h2>Ejemplo</h2>
<p>Pagar una cuota de 600 € con 20 días de retraso y un 6 % de interés de demora supone 1,97 € de intereses. Si el banco cobra 35 € de comisión por reclamación, el retraso te cuesta 36,97 €: más de un 6 % de la cuota en menos de un mes.</p>
<h2>Qué dice la ley</h2>
<p>En los préstamos hipotecarios sobre vivienda a personas físicas, el interés de demora es el interés del préstamo más tres puntos (artículo 25 de la Ley 5/2019 de crédito inmobiliario). Según los criterios del Banco de España, la comisión por reclamación solo puede cobrarse si el banco hace gestiones reales para reclamar la deuda, una sola vez por cada impago y no de forma automática. Además, los impagos pueden acabar en ficheros de morosos: si no puedes pagar, habla con el banco cuanto antes.</p>
""",
        "faq": [
            ("¿Me pueden cobrar comisión por cada día de retraso?", "No. La comisión por reclamación solo se justifica por gestiones reales de reclamación y una vez por cada cuota impagada."),
            ("¿Cuándo me incluyen en un fichero de morosos?", "La deuda tiene que ser cierta, vencida y exigible, y el acreedor debe haberte avisado antes. Con la normativa de protección de datos, el importe mínimo es de 50 €."),
            ("¿Qué hago si no puedo pagar la hipoteca?", "Habla con el banco antes de dejar de pagar: puede ofrecerte una carencia o ampliar el plazo. Si estás en situación vulnerable, consulta el Código de Buenas Prácticas bancarias."),
        ],
        "relacionadas": ["deuda-sin-pagar-crecimiento", "coste-descubierto-cuenta", "ampliar-plazo-hipoteca", "intereses-prestamo-por-dias"],
    },
    {
        "slug": "tarjeta-o-prestamo-personal",
        "titulo": "¿Tarjeta de crédito o préstamo personal?",
        "titulo_seo": "Financiar una compra con tarjeta o con préstamo personal: qué sale más barato",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara cuánto pagas por financiar una compra con la tarjeta de crédito a plazos o con un préstamo personal, con sus intereses y comisiones.",
        "palabras": ["tarjeta o prestamo personal", "financiar con tarjeta o prestamo", "que es mejor tarjeta de credito o prestamo", "pagar a plazos con tarjeta intereses", "comparar tarjeta prestamo"],
        "intro": "Escribe el importe, en cuántos meses lo quieres pagar y las condiciones de la tarjeta y del préstamo. Verás la cuota y el coste de cada opción.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe a financiar", "valor": 3000, "unidad": "€", "min": 0, "paso": 50},
            {"id": "meses", "etiqueta": "Meses para pagarlo", "valor": 12, "unidad": "meses", "min": 1, "max": 96, "paso": 1},
            {"id": "tt", "etiqueta": "Tarjeta: interés (TIN)", "valor": 21, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "tc", "etiqueta": "Tarjeta: comisión por aplazar", "valor": 0, "unidad": "%", "min": 0, "max": 10, "paso": 0.1},
            {"id": "pt", "etiqueta": "Préstamo: interés (TIN)", "valor": 8, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "pc", "etiqueta": "Préstamo: comisión de apertura", "valor": 1, "unidad": "%", "min": 0, "max": 10, "paso": 0.1},
        ],
        "calculo": r"""
var P = Number(v.imp), n = Math.round(Number(v.meses));
if (!(P > 0)) return "Escribe el importe a financiar.";
if (!(n >= 1)) return "Escribe los meses.";
function cuota(tt) { var i = tt / 1200; return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var qt = cuota(Number(v.tt) || 0), qp = cuota(Number(v.pt) || 0);
var ct = qt * n - P + P * (Number(v.tc) || 0) / 100, cp = qp * n - P + P * (Number(v.pc) || 0) / 100;
return [
  ["Sale más barato", ct < cp ? "La tarjeta" : (cp < ct ? "El préstamo personal" : "Cuestan lo mismo"), "texto"],
  ["Ahorro con la opción más barata", Math.abs(ct - cp), "eur"],
  ["Tarjeta: cuota mensual", qt, "eur"],
  ["Tarjeta: intereses y comisiones", ct, "eur"],
  ["Préstamo: cuota mensual", qp, "eur"],
  ["Préstamo: intereses y comisiones", cp, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para las dos opciones se calcula la cuota fija con el sistema francés al mismo plazo, y se suman los intereses y las comisiones:</p>
<code class="formula">Coste = cuota × meses − importe + comisión</code>
<p>En la tarjeta se usa el interés del pago aplazado; en el préstamo, su TIN y la comisión de apertura.</p>
<h2>Ejemplo</h2>
<p>Financiar 3.000 € en 12 meses con una tarjeta al 21 % supone una cuota de 279,34 € y 352,10 € de intereses. Con un préstamo personal al 8 % y un 1 % de apertura, la cuota es de 260,97 € y el coste, de 161,58 €: el préstamo ahorra unos 190 €.</p>
<h2>Cuándo conviene cada uno</h2>
<p>La tarjeta es cómoda para importes pequeños y plazos cortos, sobre todo si se paga a fin de mes sin intereses. Para importes altos o plazos largos, un préstamo personal suele ser más barato. Evita el pago mínimo en tarjetas revolving: el plazo se alarga mucho y los intereses se disparan.</p>
""",
        "faq": [
            ("¿Por qué la tarjeta es más cara?", "Porque los intereses de los aplazamientos con tarjeta suelen estar entre el 15 y el 25 % TAE, mientras que un préstamo personal suele estar entre el 6 y el 12 %."),
            ("¿Y si pago la tarjeta a final de mes?", "En la modalidad de fin de mes normalmente no pagas intereses: si puedes, es la opción más barata."),
            ("¿Qué pasa con la tarjeta revolving?", "Se paga una cuota fija pequeña y la deuda tarda años en bajar. Compruébalo con la calculadora de tarjeta revolving."),
        ],
        "relacionadas": ["tarjeta-revolving-coste", "tarjeta-credito-pago-aplazado", "prestamo-personal", "financiar-compra-a-plazos"],
    },
    {
        "slug": "comprar-parte-piso-expareja",
        "titulo": "Quedarte el piso tras la separación: cuánto pagar a tu expareja",
        "titulo_seo": "Comprar la parte del piso a tu expareja con hipoteca: cuánto pagar",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto tienes que pagar a tu expareja para quedarte el piso común con hipoteca, y la nueva cuota si lo financias todo tú.",
        "palabras": ["comprar parte piso expareja", "quedarme el piso divorcio hipoteca", "extincion de condominio calculo", "cuanto pagar a mi ex por el piso", "separacion piso hipoteca", "liquidar piso en comun"],
        "intro": "Escribe lo que vale hoy el piso, lo que queda de hipoteca y vuestro reparto de la propiedad. Verás lo que debes pagar a tu expareja y la cuota si asumes toda la deuda.",
        "campos": [
            {"id": "val", "etiqueta": "Valor actual del piso", "valor": 240000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "deu", "etiqueta": "Hipoteca pendiente", "valor": 120000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "pct", "etiqueta": "Tu parte de la propiedad", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "gas", "etiqueta": "Gastos e impuestos de la operación", "valor": 3000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Notaría, registro, gestoría e impuesto (la extinción de condominio suele tributar por actos jurídicos documentados con el tipo de tu comunidad)."},
            {"id": "tin", "etiqueta": "Interés de la nueva hipoteca (TIN)", "valor": 2.8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo de la nueva hipoteca", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
        ],
        "calculo": r"""
var V = Number(v.val), D = Number(v.deu) || 0, p = (Number(v.pct) || 0) / 100, G = Number(v.gas) || 0, i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12);
if (!(V > 0)) return "Escribe el valor del piso.";
if (!(n >= 1)) return "Escribe el plazo.";
var E = V - D, pago = E * (1 - p), N = D + Math.max(pago, 0) + G;
function cuota(P) { return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var r = [
  ["Pago a tu expareja", pago, "eur"],
  ["Valor neto del piso (valor menos deuda)", E, "eur0"],
  ["Lo que necesitas en total (pago + gastos)", Math.max(pago, 0) + G, "eur"],
  ["Nueva hipoteca si lo financias todo", N, "eur0"],
  ["Cuota de la nueva hipoteca", cuota(N), "eur"],
  ["Cuota si solo asumes la deuda actual", cuota(D), "eur"],
  ["Porcentaje de financiación sobre el valor", N / V * 100, "pct"],
];
if (E < 0) r.unshift(["Aviso", "El piso vale menos que la hipoteca: tu expareja tendría que aportar su parte de la diferencia", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo que se reparte es el valor neto del piso: lo que vale hoy menos lo que queda de hipoteca. Tu expareja recibe su parte de ese valor neto, y tú te quedas con toda la deuda:</p>
<code class="formula">Pago a la expareja = (valor − hipoteca pendiente) × parte de tu expareja</code>
<p>Si pides una hipoteca nueva para pagar la deuda actual, la parte de tu expareja y los gastos, la cuota se calcula con el sistema francés.</p>
<h2>Ejemplo</h2>
<p>Un piso que vale 240.000 € con 120.000 € de hipoteca, al 50 %, tiene un valor neto de 120.000 €: debes pagar 60.000 € a tu expareja. Con 3.000 € de gastos, necesitas 63.000 €. Si lo financias todo, la nueva hipoteca sería de 183.000 € (un 76 % del valor), con una cuota de 848,89 € al 2,8 % a 25 años. Asumir solo la deuda actual supondría 556,65 € al mes.</p>
<h2>Ten en cuenta</h2>
<p>El banco tiene que aceptar que tu expareja salga de la hipoteca (novación) y estudiará si puedes pagarla solo. La operación suele hacerse como extinción de condominio ante notario, que tributa por actos jurídicos documentados con el tipo de cada comunidad. Pide asesoramiento legal, sobre todo si hay régimen de gananciales o hijos.</p>
""",
        "faq": [
            ("¿Cómo se valora el piso?", "Con una tasación oficial o de mutuo acuerdo. Lo habitual es usar el valor de mercado actual, no lo que costó."),
            ("¿Mi expareja deja de deber la hipoteca al venderme su parte?", "Solo si el banco acepta liberarla con una novación. Si no, sigue siendo deudora frente al banco aunque ya no sea propietaria."),
            ("¿Qué pasa si aportamos cantidades distintas?", "Cuenta lo que diga la escritura de propiedad. Si las aportaciones fueron desiguales, podéis pactar otro reparto, con ayuda de un abogado."),
        ],
        "relacionadas": ["vender-piso-con-hipoteca", "cuota-hipoteca-segun-sueldo-pareja", "cambiar-hipoteca-de-banco", "sueldo-necesario-hipoteca"],
    },
{
        "slug": "interes-equivalente-periodos",
        "titulo": "Convertir un interés mensual, trimestral, anual o diario",
        "titulo_seo": "Interés equivalente: pasar de mensual a anual, trimestral o diario",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Convierte un tipo de interés mensual, diario, trimestral, semestral o anual en su equivalente en los demás periodos, con interés compuesto o simple.",
        "palabras": ["interes mensual a anual", "tasa equivalente", "interes anual a mensual", "convertir tasa de interes", "interes diario a anual", "tasa efectiva periodica", "interes trimestral a anual"],
        "intro": "Escribe el tipo de interés, a qué periodo corresponde y si se acumula (compuesto) o no (simple). Verás su equivalente al día, al mes, al trimestre, al semestre y al año.",
        "campos": [
            {"id": "tasa", "etiqueta": "Tipo de interés", "valor": 1, "unidad": "%", "min": 0, "paso": 0.01},
            {"id": "per", "etiqueta": "Ese interés es", "tipo": "opciones", "valor": 12, "opciones": [(365, "Diario"), (12, "Mensual"), (4, "Trimestral"), (2, "Semestral"), (1, "Anual")]},
            {"id": "modo", "etiqueta": "Cómo se aplica", "tipo": "opciones", "valor": "comp", "opciones": [("comp", "Compuesto: los intereses generan intereses"), ("simp", "Simple: proporcional, sin acumular")]},
        ],
        "calculo": r"""
var r = (Number(v.tasa) || 0) / 100, m = Number(v.per);
if (!(r >= 0) || !(m > 0)) return "Escribe el tipo de interés.";
var comp = v.modo === "comp";
var anual = comp ? Math.pow(1 + r, m) - 1 : r * m;
function eq(k) { return comp ? Math.pow(1 + anual, 1 / k) - 1 : anual / k; }
return [
  ["Equivalente anual", anual * 100, "pct"],
  ["Equivalente semestral", eq(2) * 100, "pct"],
  ["Equivalente trimestral", eq(4) * 100, "pct"],
  ["Equivalente mensual", eq(12) * 100, "pct"],
  ["Equivalente diario", eq(365) * 100, "pct"],
  ["Interés nominal anual (mensual × 12)", eq(12) * 12 * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Dos tipos de interés son <strong>equivalentes</strong> si, aplicados al mismo dinero durante el mismo tiempo, dan el mismo resultado. Con interés compuesto, los intereses de cada periodo se suman al capital y generan intereses a su vez:</p>
<code class="formula">anual = (1 + tipo del periodo)^(periodos por año) − 1 · tipo de otro periodo = (1 + anual)^(1 / k) − 1</code>
<p>Con interés simple, los tipos son proporcionales: el anual es el mensual por 12, el trimestral es el anual entre 4, etc.</p>
<h2>Ejemplo</h2>
<p>Un 1 % mensual compuesto equivale a un <strong>12,68 % anual</strong>, un 6,15 % semestral, un 3,03 % trimestral y un 0,0327 % diario. Con interés simple, el mismo 1 % mensual sería un 12 % anual: esa cifra es el interés nominal (TIN) que aparece en muchos contratos.</p>
<h2>Para qué sirve</h2>
<p>Para comparar ofertas que expresan el interés en periodos distintos: un préstamo rápido al 0,8 % diario, una tarjeta al 2 % mensual o un depósito al 3 % anual. La cifra anual compuesta es la que se acerca a la TAE (sin contar comisiones).</p>
""",
        "faq": [
            ("¿Por qué el 1 % mensual no es el 12 % anual?", "Porque cada mes los intereses se suman al capital y al mes siguiente también generan intereses. Sin esa acumulación (interés simple) sí sería el 12 %."),
            ("¿Qué diferencia hay entre TIN y TAE?", "El TIN es el interés nominal anual, proporcional al del periodo. La TAE tiene en cuenta la acumulación de intereses y, en los préstamos, también las comisiones."),
            ("¿Qué año uso para el interés diario?", "Esta calculadora usa 365 días. Algunos bancos usan 360 días para calcular intereses, lo que encarece un poco el préstamo."),
        ],
        "relacionadas": ["tae", "intereses-prestamo-por-dias", "coste-minicredito", "tae-prestamo-comisiones"],
    },
    {
        "slug": "hipoteca-local-comercial",
        "titulo": "Hipoteca para un local comercial o una nave",
        "titulo_seo": "Hipoteca para local comercial o nave: cuota, entrada y rentabilidad",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de una hipoteca para un local o nave, el ahorro que necesitas con menos financiación y si el alquiler cubre la cuota.",
        "palabras": ["hipoteca local comercial", "hipoteca nave industrial", "financiacion local comercial", "cuanto financian un local", "hipoteca local para alquilar", "prestamo compra local"],
        "intro": "Escribe el precio del local, el porcentaje que financia el banco, el interés y el plazo. Verás la cuota, el dinero que tienes que poner tú y, si lo alquilas, qué parte de la cuota cubre el alquiler.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del local o nave", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "fin", "etiqueta": "Porcentaje que financia el banco", "valor": 60, "unidad": "%", "min": 0, "max": 100, "paso": 5, "ayuda": "En locales y naves los bancos suelen financiar entre el 50 y el 70 % del valor, menos que en una vivienda habitual."},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 4.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo", "valor": 15, "unidad": "años", "min": 1, "max": 30, "paso": 1},
            {"id": "gas", "etiqueta": "Impuestos y gastos de la compra", "valor": 10, "unidad": "%", "min": 0, "paso": 0.5, "ayuda": "ITP o IVA y AJD según el caso y tu comunidad, más notaría, registro y gestoría. Consulta el tipo de tu comunidad."},
            {"id": "alq", "etiqueta": "Alquiler mensual que cobrarías (0 si es para ti)", "valor": 900, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var V = Number(v.precio), f = (Number(v.fin) || 0) / 100, i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), g = (Number(v.gas) || 0) / 100, A = Number(v.alq) || 0;
if (!(V > 0)) return "Escribe el precio del local.";
if (!(n >= 1)) return "Escribe el plazo.";
var P = V * f, c = P === 0 ? 0 : (i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)));
var r = [
  ["Cuota mensual", c, "eur"],
  ["Importe de la hipoteca", P, "eur0"],
  ["Dinero que pones tú (entrada + gastos)", V - P + V * g, "eur0"],
  ["Intereses totales", c * n - P, "eur"],
  ["Coste total del local (precio + gastos + intereses)", V + V * g + c * n - P, "eur0"],
];
if (A > 0 && c > 0) {
  r.push(["Parte de la cuota que cubre el alquiler", A / c * 100, "pct"]);
  r.push(["Diferencia mensual (alquiler − cuota)", A - c, "eur"]);
  r.push(["Rentabilidad bruta del alquiler sobre el precio", A * 12 / V * 100, "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El banco presta un porcentaje del precio (o de la tasación, si es menor) y la cuota se calcula con el sistema francés, igual que en una hipoteca de vivienda:</p>
<code class="formula">cuota = préstamo × i ÷ (1 − (1 + i)^−n) · i = TIN ÷ 12 · n = meses</code>
<p>El resto del precio y todos los impuestos y gastos los pones tú.</p>
<h2>Ejemplo</h2>
<p>Un local de 150.000 € financiado al 60 % (90.000 €) al 4,5 % a 15 años tiene una cuota de <strong>688,49 €</strong> y 33.928,91 € de intereses. Con un 10 % de impuestos y gastos, necesitas 75.000 € de ahorro. Si lo alquilas por 900 € al mes, el alquiler cubre el 130,7 % de la cuota y la rentabilidad bruta es del 7,2 %.</p>
<h2>Diferencias con una hipoteca de vivienda</h2>
<p>En locales y naves los bancos financian menos, cobran más interés y dan plazos más cortos, porque son inmuebles más difíciles de vender. Además, en un local nuevo o comprado a una empresa suele pagarse IVA en lugar de ITP. Pide a tu gestor el impuesto exacto antes de firmar.</p>
""",
        "faq": [
            ("¿Cuánto financian los bancos para un local?", "Lo habitual es entre el 50 y el 70 % del precio o de la tasación. Con buenos ingresos o garantías adicionales a veces se consigue algo más."),
            ("¿El alquiler cuenta para conseguir la hipoteca?", "Muchos bancos tienen en cuenta una parte de la renta del alquiler si ya hay un inquilino con contrato, pero sobre todo miran tus ingresos."),
            ("¿Puedo pedir una hipoteca de vivienda para un local?", "No. El préstamo depende del uso del inmueble, y un local o nave tiene condiciones propias de financiación comercial."),
        ],
        "relacionadas": ["hipoteca", "hipoteca-segunda-vivienda", "rentabilidad-con-hipoteca", "porcentaje-financiacion-hipoteca"],
    },
    {
        "slug": "leasing-o-prestamo-empresa",
        "titulo": "Leasing o préstamo para una empresa: qué sale mejor",
        "titulo_seo": "Leasing o préstamo para maquinaria o vehículo de empresa: comparativa",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara el leasing y el préstamo para comprar maquinaria o un vehículo de empresa: cuota, opción de compra y coste total de cada uno.",
        "palabras": ["leasing o prestamo", "leasing vs prestamo empresa", "comparar leasing prestamo", "leasing maquinaria", "financiar vehiculo empresa", "leasing autonomo o prestamo"],
        "intro": "Escribe el precio sin IVA del bien, el plazo y las condiciones de cada opción. Verás la cuota del leasing y la del préstamo, y cuál cuesta menos en total.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del bien sin IVA", "valor": 40000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "meses", "etiqueta": "Plazo", "valor": 60, "unidad": "meses", "min": 1, "max": 180, "paso": 1},
            {"id": "til", "etiqueta": "Interés del leasing", "valor": 5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "vr", "etiqueta": "Opción de compra (valor residual)", "valor": 800, "unidad": "€", "min": 0, "paso": 50, "ayuda": "Lo que pagas al final para quedarte el bien. Suele ser igual a una cuota."},
            {"id": "tip", "etiqueta": "Interés del préstamo (TIN)", "valor": 6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "com", "etiqueta": "Comisión de apertura del préstamo", "valor": 1, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var P = Number(v.precio), n = Math.round(Number(v.meses)), il = (Number(v.til) || 0) / 1200, VR = Number(v.vr) || 0, ip = (Number(v.tip) || 0) / 1200, com = (Number(v.com) || 0) / 100;
if (!(P > 0)) return "Escribe el precio del bien.";
if (!(n >= 1)) return "Escribe el plazo.";
if (VR >= P) return "La opción de compra tiene que ser menor que el precio.";
var ad = il === 0 ? n : (1 - Math.pow(1 + il, -n)) / il * (1 + il);
var cl = (P - VR / Math.pow(1 + il, n)) / ad;
var tl = cl * n + VR;
var cp = ip === 0 ? P / n : P * ip / (1 - Math.pow(1 + ip, -n));
var tp = cp * n + P * com;
return [
  ["Opción más barata", tl < tp ? "Leasing" : (tp < tl ? "Préstamo" : "Iguales"), "texto"],
  ["Cuota mensual del leasing (sin IVA)", cl, "eur"],
  ["Total pagado con el leasing (con opción de compra)", tl, "eur"],
  ["Cuota mensual del préstamo", cp, "eur"],
  ["Total pagado con el préstamo (con comisión)", tp, "eur"],
  ["Diferencia de coste", Math.abs(tl - tp), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En el <strong>leasing</strong> las cuotas se pagan al principio de cada mes y al final pagas la opción de compra. La cuota es la que hace que, descontadas al interés del leasing, las cuotas y la opción de compra sumen el precio del bien:</p>
<code class="formula">cuota leasing = (precio − opción de compra ÷ (1 + i)^n) ÷ [(1 − (1 + i)^−n) ÷ i × (1 + i)]</code>
<p>El <strong>préstamo</strong> se calcula con el sistema francés, sumando la comisión de apertura.</p>
<h2>Ejemplo</h2>
<p>Una máquina de 40.000 € a 60 meses: con un leasing al 5 % y 800 € de opción de compra, la cuota es de 740,00 € y pagas en total 45.200,14 €. Con un préstamo al 6 % y un 1 % de comisión, la cuota es de 773,31 € y pagas 46.798,72 €. Aquí el leasing sale <strong>1.598,58 € más barato</strong>.</p>
<h2>Lo que no está en el cálculo</h2>
<p>Las cuotas del leasing llevan IVA, que una empresa o autónomo con derecho a deducirlo recupera. Además, el leasing tiene un tratamiento fiscal propio en el impuesto sobre sociedades y en el IRPF de los autónomos, que puede adelantar el gasto deducible. Consulta con tu asesor cómo te afecta antes de decidir.</p>
""",
        "faq": [
            ("¿Qué es la opción de compra del leasing?", "Es el pago final para quedarte en propiedad el bien. Si no la ejerces, lo devuelves a la entidad."),
            ("¿El bien es mío con el leasing?", "No hasta que pagas la opción de compra: mientras tanto es de la entidad de leasing. Con el préstamo, el bien es tuyo desde el principio."),
            ("¿Qué diferencia hay con el renting?", "En el renting no hay opción de compra y la cuota suele incluir mantenimiento y seguro. Es un alquiler, no una financiación."),
        ],
        "relacionadas": ["cuota-leasing", "prestamo-personal", "comparar-prestamos", "coste-factoring"],
    },
    {
        "slug": "subrogacion-hipoteca-promotor",
        "titulo": "Subrogarse en la hipoteca del promotor o pedir una nueva",
        "titulo_seo": "Subrogación de la hipoteca del promotor: cuota y comparación con una hipoteca nueva",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara la cuota y el coste de subrogarte en la hipoteca del promotor con los de pedir una hipoteca nueva en otro banco.",
        "palabras": ["subrogacion hipoteca promotor", "subrogarse hipoteca promotora", "subrogacion o hipoteca nueva", "obra nueva hipoteca promotor", "conviene subrogarse", "comparar subrogacion"],
        "intro": "Escribe lo que vas a financiar y las condiciones de la hipoteca del promotor y de la hipoteca nueva que te ofrecen. Verás cuál te cuesta menos.",
        "campos": [
            {"id": "cap", "etiqueta": "Importe a financiar", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "t1", "etiqueta": "Interés de la hipoteca del promotor (TIN)", "valor": 3.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "a1", "etiqueta": "Plazo de la hipoteca del promotor", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "g1", "etiqueta": "Gastos de la subrogación", "valor": 600, "unidad": "€", "min": 0, "paso": 50},
            {"id": "t2", "etiqueta": "Interés de la hipoteca nueva (TIN)", "valor": 2.6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "a2", "etiqueta": "Plazo de la hipoteca nueva", "valor": 25, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "g2", "etiqueta": "Gastos de la hipoteca nueva para ti", "valor": 1200, "unidad": "€", "min": 0, "paso": 50, "ayuda": "Tasación, comisión de apertura y, si los hay, los gastos de cancelar la del promotor que te repercutan."},
        ],
        "calculo": r"""
var P = Number(v.cap);
if (!(P > 0)) return "Escribe el importe a financiar.";
function cuota(t, a) { var i = (Number(t) || 0) / 1200, n = Math.round(Number(a) * 12); return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var n1 = Math.round(Number(v.a1) * 12), n2 = Math.round(Number(v.a2) * 12);
if (!(n1 >= 1) || !(n2 >= 1)) return "Escribe los plazos.";
var c1 = cuota(v.t1, v.a1), c2 = cuota(v.t2, v.a2);
var k1 = c1 * n1 - P + (Number(v.g1) || 0), k2 = c2 * n2 - P + (Number(v.g2) || 0);
return [
  ["Opción más barata", k1 < k2 ? "Subrogarte en la del promotor" : (k2 < k1 ? "Hipoteca nueva" : "Iguales"), "texto"],
  ["Cuota con la subrogación", c1, "eur"],
  ["Cuota con la hipoteca nueva", c2, "eur"],
  ["Coste total de la subrogación (intereses + gastos)", k1, "eur"],
  ["Coste total de la hipoteca nueva (intereses + gastos)", k2, "eur"],
  ["Ahorro de la opción más barata", Math.abs(k1 - k2), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada opción se calcula la cuota con el sistema francés y el coste total, que es la suma de los intereses de todo el plazo y los gastos que pagas tú:</p>
<code class="formula">coste total = cuota × meses − importe + gastos</code>
<p>La opción con menor coste total es la más barata, aunque la cuota mensual también importa si vas justo.</p>
<h2>Ejemplo</h2>
<p>Para 150.000 € a 25 años, la hipoteca del promotor al 3,5 % tiene una cuota de 750,94 € y un coste de 75.880,61 € con 600 € de gastos. Una hipoteca nueva al 2,6 % tiene una cuota de 680,50 € y cuesta 55.351,28 € con 1.200 € de gastos: te ahorras <strong>20.529,33 €</strong>.</p>
<h2>Qué mirar antes de decidir</h2>
<p>Subrogarte suele ser más rápido y barato de entrada, pero las condiciones las negoció el promotor, no tú. Desde la Ley 5/2019 de crédito inmobiliario y el Real Decreto-ley 17/2018, en una hipoteca nueva el banco paga la notaría, el registro, la gestoría y el impuesto de actos jurídicos documentados; tú pagas la tasación. Pide siempre la oferta vinculante (FEIN) de las dos opciones y compara la TAE.</p>
""",
        "faq": [
            ("¿Estoy obligado a subrogarme en la hipoteca del promotor?", "No. Puedes pagar el piso con una hipoteca de otro banco; el promotor cancela entonces su préstamo sobre esa vivienda."),
            ("¿Puedo negociar las condiciones de la subrogación?", "Sí. Antes de firmar, el banco del promotor estudia tu solvencia y puedes pedirle que mejore el interés o quite vinculaciones."),
            ("¿Y si luego quiero cambiar de banco?", "Siempre puedes llevar la hipoteca a otro banco más adelante, pagando la comisión que marque el contrato y la ley."),
        ],
        "relacionadas": ["cambiar-hipoteca-de-banco", "comparar-ofertas-hipoteca", "pagos-vivienda-sobre-plano", "gastos-constitucion-hipoteca"],
    },
    {
        "slug": "prestamo-empeno-joyas",
        "titulo": "Coste de empeñar joyas u oro",
        "titulo_seo": "Empeñar oro o joyas: cuánto te prestan y cuánto pagas para recuperarlas",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto te prestan por empeñar joyas de oro según el peso y los quilates, los intereses y lo que pagas para recuperarlas.",
        "palabras": ["empeñar oro", "empeñar joyas cuanto dan", "prestamo empeño oro", "casa de empeño intereses", "monte de piedad calculadora", "recuperar joyas empeñadas"],
        "intro": "Escribe el peso del oro, los quilates, el precio del gramo de oro puro y las condiciones de la casa de empeño. Verás cuánto te prestan y lo que pagarás para recuperar tus joyas.",
        "campos": [
            {"id": "g", "etiqueta": "Peso de las joyas de oro", "valor": 20, "unidad": "g", "min": 0, "paso": 0.5},
            {"id": "k", "etiqueta": "Quilates", "tipo": "opciones", "valor": 18, "opciones": [(24, "24 quilates (oro puro)"), (22, "22 quilates"), (18, "18 quilates (el más habitual)"), (14, "14 quilates"), (9, "9 quilates")]},
            {"id": "pg", "etiqueta": "Precio del gramo de oro puro (24 k)", "valor": 110, "unidad": "€", "min": 0, "paso": 1, "ayuda": "Búscalo el mismo día: cambia cada día en los mercados."},
            {"id": "pct", "etiqueta": "Porcentaje del valor que te prestan", "valor": 70, "unidad": "%", "min": 0, "max": 100, "paso": 5},
            {"id": "im", "etiqueta": "Interés mensual", "valor": 3, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "m", "etiqueta": "Meses hasta recuperarlas", "valor": 6, "unidad": "meses", "min": 1, "max": 36, "paso": 1},
            {"id": "fija", "etiqueta": "Gastos fijos (apertura, custodia, tasación)", "valor": 0, "unidad": "€", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var g = Number(v.g), k = Number(v.k), pg = Number(v.pg), p = (Number(v.pct) || 0) / 100, im = (Number(v.im) || 0) / 100, m = Math.round(Number(v.m)), F = Number(v.fija) || 0;
if (!(g > 0) || !(pg > 0)) return "Escribe el peso y el precio del oro.";
if (!(p > 0)) return "Escribe el porcentaje que te prestan.";
if (!(m >= 1)) return "Escribe los meses.";
var val = g * k / 24 * pg, P = val * p, I = P * im * m, T = P + I + F;
return [
  ["Dinero que te prestan", P, "eur"],
  ["Valor del oro de tus joyas", val, "eur"],
  ["Intereses", I, "eur"],
  ["Total para recuperarlas", T, "eur"],
  ["Coste total (intereses + gastos)", I + F, "eur"],
  ["TAE aproximada", (Math.pow(T / P, 12 / m) - 1) * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula el oro puro que tienen tus joyas: el oro de 18 quilates tiene 18 partes de oro de cada 24. Después, la casa de empeño te presta un porcentaje de su valor y te cobra un interés por cada mes:</p>
<code class="formula">valor = gramos × quilates ÷ 24 × precio del gramo · préstamo = valor × % · intereses = préstamo × interés mensual × meses</code>
<p>La TAE aproximada convierte el coste total en un tipo anual para compararlo con otros préstamos.</p>
<h2>Ejemplo</h2>
<p>20 gramos de oro de 18 quilates con el oro puro a 110 € el gramo valen 1.650 €. Si te prestan el 70 %, recibes <strong>1.155 €</strong>. Al 3 % mensual durante 6 meses pagas 207,90 € de intereses: para recuperar las joyas tienes que devolver 1.362,90 €, una TAE aproximada del 39,2 %.</p>
<h2>Ten en cuenta</h2>
<p>Si no devuelves el préstamo a tiempo, la casa de empeño puede subastar o quedarse las joyas. Lee bien el contrato: algunos cobran custodia, renovaciones o intereses de demora. Los montes de piedad de algunas fundaciones bancarias suelen tener intereses más bajos que las casas de empeño privadas.</p>
""",
        "faq": [
            ("¿Cuánto me dan por empeñar oro?", "Normalmente entre el 50 y el 80 % del valor del oro puro de las joyas, según la casa de empeño. El diseño o las piedras rara vez se pagan."),
            ("¿Qué pasa si no puedo devolverlo?", "Suele poder renovarse pagando los intereses. Si no, la joya sale a subasta y, si se vende por más de la deuda, en algunos casos te devuelven la diferencia."),
            ("¿Empeñar o vender el oro?", "Empeñar solo compensa si vas a recuperar las joyas pronto. Si no, al venderlas obtienes más dinero que el préstamo y no pagas intereses."),
        ],
        "relacionadas": ["valor-oro-gramos", "coste-minicredito", "interes-equivalente-periodos", "adelanto-nomina-coste"],
    },
{
        "slug": "tasacion-hipoteca-financiacion",
        "titulo": "Si la tasación sale por debajo del precio: cuánto presta el banco",
        "titulo_seo": "Tasación por debajo del precio de compra: cuánto financia el banco y cuánto pones tú",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto te presta el banco si la tasación del piso sale por debajo del precio de compra y cuánto ahorro extra necesitas.",
        "palabras": ["tasacion por debajo del precio", "tasacion inferior precio compra hipoteca", "cuanto financia el banco tasacion", "hipoteca valor de tasacion", "tasacion baja hipoteca", "80 por ciento tasacion"],
        "intro": "Escribe el precio de compra, el valor de tasación y el porcentaje que financia el banco. Verás el préstamo, el dinero que tienes que poner y cuánto más te cuesta la tasación baja.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de compra", "valor": 250000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tas", "etiqueta": "Valor de tasación", "valor": 230000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "pct", "etiqueta": "Porcentaje que financia el banco", "valor": 80, "unidad": "%", "min": 0, "max": 100, "paso": 5},
            {"id": "gas", "etiqueta": "Impuestos y gastos de la compra", "valor": 10, "unidad": "% del precio", "min": 0, "paso": 0.5, "ayuda": "ITP o IVA, notaría, registro y gestoría de la compraventa. Depende de tu comunidad."},
        ],
        "calculo": r"""
var V = Number(v.precio), T = Number(v.tas), p = (Number(v.pct) || 0) / 100, g = (Number(v.gas) || 0) / 100;
if (!(V > 0) || !(T > 0)) return "Escribe el precio y la tasación.";
var base = Math.min(V, T), L = base * p, extra = (V - base) * p;
return [
  ["Préstamo máximo", L, "eur0"],
  ["Entrada que pones tú", V - L, "eur0"],
  ["Ahorro total necesario (entrada + gastos)", V - L + V * g, "eur0"],
  ["Ahorro extra por la tasación baja", extra, "eur0"],
  ["Porcentaje real financiado sobre el precio", L / V * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La mayoría de bancos aplican su porcentaje de financiación sobre el <strong>menor</strong> de dos valores: el precio de compra y el valor de tasación. Si la tasación sale baja, el préstamo baja y la diferencia la pones tú:</p>
<code class="formula">préstamo = mínimo(precio, tasación) × % de financiación · entrada = precio − préstamo</code>
<h2>Ejemplo</h2>
<p>Compras un piso por 250.000 € y la tasación sale en 230.000 €. Con un 80 %, el banco presta 184.000 € en lugar de 200.000 €: tienes que poner 66.000 € de entrada, <strong>16.000 € más</strong> de lo previsto. Con un 10 % de gastos, necesitas 91.000 € de ahorro, y el banco financia en realidad el 73,6 % del precio.</p>
<h2>Qué puedes hacer</h2>
<p>Puedes negociar una rebaja del precio con el vendedor usando la tasación, pedir otra tasación a una sociedad homologada (tienes derecho a aportar la tuya y el banco debe aceptarla si es válida), buscar un banco que financie más o aportar una garantía adicional, como un aval.</p>
""",
        "faq": [
            ("¿Por qué el banco usa el valor más bajo?", "Porque la vivienda es la garantía del préstamo: si tuviera que venderla, solo contaría con su valor de mercado según la tasación."),
            ("¿Puedo elegir la tasadora?", "Sí. El banco puede proponerte una, pero debe aceptar una tasación que aportes tú si la ha hecho una sociedad homologada por el Banco de España y no ha caducado."),
            ("¿Cuánto cuesta una tasación?", "Suele estar entre 250 y 600 € según el valor y el tipo de vivienda. La paga el comprador."),
        ],
        "relacionadas": ["porcentaje-financiacion-hipoteca", "entrada-hipoteca-cuanto-aportar", "hipoteca-100-financiacion", "precio-maximo-vivienda-ahorros"],
    },
    {
        "slug": "prestamo-pignoraticio-fondos",
        "titulo": "Préstamo con mis fondos como garantía o venderlos",
        "titulo_seo": "Préstamo pignoraticio con fondos o vender: qué sale mejor",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara pedir un préstamo con tus fondos o inversiones como garantía con venderlos y pagar impuestos: qué patrimonio tendrás al final.",
        "palabras": ["prestamo pignoraticio", "pignorar fondos de inversion", "prestamo con garantia de fondos", "vender fondos o pedir prestamo", "prestamo sobre inversiones", "pignoracion deposito"],
        "intro": "Escribe el dinero que necesitas, el valor de tus fondos y lo que te costaron, la rentabilidad que esperas y las condiciones del préstamo. Verás qué opción te deja más patrimonio.",
        "campos": [
            {"id": "x", "etiqueta": "Dinero que necesitas", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "val", "etiqueta": "Valor actual de tus fondos", "valor": 100000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "cos", "etiqueta": "Lo que te costaron (precio de compra)", "valor": 70000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "r", "etiqueta": "Rentabilidad anual esperada de los fondos", "valor": 6, "unidad": "%", "paso": 0.5},
            {"id": "tin", "etiqueta": "Interés del préstamo (TIN)", "valor": 4, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo del préstamo", "valor": 5, "unidad": "años", "min": 1, "max": 15, "paso": 1},
        ],
        "calculo": r"""
var X = Number(v.x), V = Number(v.val), C = Number(v.cos) || 0, r = (Number(v.r) || 0) / 100, ip = (Number(v.tin) || 0) / 1200, a = Number(v.anios), m = Math.round(a * 12);
if (!(X > 0) || !(V > 0)) return "Escribe el dinero que necesitas y el valor de los fondos.";
if (!(m >= 1)) return "Escribe el plazo.";
var tr = [[6000, 0.19], [50000, 0.21], [200000, 0.23], [300000, 0.27], [Infinity, 0.30]];
function imp(G) { var t = 0, prev = 0; for (var k = 0; k < tr.length; k++) { if (G > prev) t += (Math.min(G, tr[k][0]) - prev) * tr[k][1]; prev = tr[k][0]; } return t; }
var g = Math.max(0, 1 - C / V);
if (V - imp(V * g) < X) return "Aunque vendieras todos los fondos no llegarías a esa cantidad después de impuestos.";
var lo = X, hi = V;
for (var it = 0; it < 100; it++) { var mid = (lo + hi) / 2; if (mid - imp(mid * g) < X) lo = mid; else hi = mid; }
var S = hi, T = imp(S * g);
var c = ip === 0 ? X / m : X * ip / (1 - Math.pow(1 + ip, -m));
var rm = Math.pow(1 + r, 1 / 12) - 1;
var fvc = rm === 0 ? c * m : c * (Math.pow(1 + rm, m) - 1) / rm;
var A = (V - S) * Math.pow(1 + r, a) + fvc;
var B = V * Math.pow(1 + r, a);
return [
  ["Opción que deja más patrimonio", B > A ? "Pedir el préstamo" : (A > B ? "Vender los fondos" : "Iguales"), "texto"],
  ["Diferencia de patrimonio al final", Math.abs(B - A), "eur"],
  ["Fondos que tendrías que vender", S, "eur"],
  ["Impuesto por la venta", T, "eur"],
  ["Cuota mensual del préstamo", c, "eur"],
  ["Intereses del préstamo", c * m - X, "eur"],
  ["Patrimonio final si vendes (invirtiendo lo que no pagas de cuota)", A, "eur0"],
  ["Patrimonio final con el préstamo", B, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p><strong>Si vendes</strong>, tienes que vender algo más de lo que necesitas, porque la parte que es ganancia paga IRPF del ahorro. Lo que queda invertido sigue rentando, y como no pagas cuotas, se supone que inviertes cada mes lo que habría sido la cuota.</p>
<p><strong>Si pides el préstamo</strong>, todos los fondos siguen invertidos y pagas la cuota del préstamo con tus ingresos.</p>
<code class="formula">vendiendo = (fondos − venta) × (1 + r)^años + cuotas invertidas · con préstamo = fondos × (1 + r)^años</code>
<p>El impuesto usa la escala del ahorro vigente en 2026 (19 % hasta 6.000 €, 21 % hasta 50.000 €, 23 % hasta 200.000 €, 27 % hasta 300.000 € y 30 % a partir de ahí), según la Ley 35/2006 del IRPF y la Agencia Tributaria. Se supone que no tienes otras ganancias en el año.</p>
<h2>Ejemplo</h2>
<p>Necesitas 20.000 € y tienes 100.000 € en fondos que te costaron 70.000 €. Para cobrar 20.000 € netos tendrías que vender 21.216,65 € y pagar 1.216,65 € de impuesto. Un préstamo al 4 % a 5 años tiene una cuota de 368,33 € y 2.099,83 € de intereses. Si los fondos rinden un 6 % al año, con el préstamo terminas con <strong>2.798,93 € más</strong>.</p>
<h2>Ten en cuenta</h2>
<p>La rentabilidad de los fondos no está garantizada: si caen, el banco puede pedirte más garantías. El préstamo solo compensa si la rentabilidad esperada supera claramente su interés. Con el préstamo los impuestos de la ganancia se aplazan, pero se pagarán cuando vendas.</p>
""",
        "faq": [
            ("¿Qué es un préstamo pignoraticio?", "Un préstamo en el que dejas como garantía un depósito, unos fondos o unas acciones. Al tener esa garantía, el interés suele ser más bajo que el de un préstamo personal."),
            ("¿Puedo seguir moviendo los fondos pignorados?", "Normalmente no puedes venderlos ni traspasarlos mientras dure el préstamo sin permiso del banco."),
            ("¿Y si los fondos caen mucho?", "Si su valor baja de un nivel pactado, el banco puede pedirte que aportes más garantías o vender parte de ellos para cubrir la deuda."),
        ],
        "relacionadas": ["impuesto-ganancias-ahorro", "prestamo-personal", "pagar-hipoteca-o-invertir", "amortizar-o-ahorrar"],
    },
    {
        "slug": "que-prestamo-amortizar-primero",
        "titulo": "Qué préstamo amortizar primero con un dinero extra",
        "titulo_seo": "Tengo varios préstamos: cuál amortizar primero y cuánto ahorro",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara hasta tres préstamos y calcula cuánto ahorras en intereses si usas un dinero extra para amortizar cada uno, y cuál conviene primero.",
        "palabras": ["que prestamo amortizar primero", "amortizar hipoteca o prestamo personal", "cual deuda pagar primero", "amortizar prestamo coche o hipoteca", "ahorro amortizar varios prestamos", "dinero extra amortizar"],
        "intro": "Escribe el dinero que quieres adelantar y los datos de cada préstamo (lo que te queda por pagar, el interés y los meses que faltan). Deja en 0 el que no tengas.",
        "campos": [
            {"id": "e", "etiqueta": "Dinero extra para amortizar", "valor": 5000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "s1", "etiqueta": "Préstamo 1: pendiente", "valor": 12000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "t1", "etiqueta": "Préstamo 1: interés (TIN)", "valor": 7.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "n1", "etiqueta": "Préstamo 1: meses que faltan", "valor": 48, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "c1", "etiqueta": "Préstamo 1: comisión por amortizar", "valor": 0, "unidad": "%", "min": 0, "paso": 0.25},
            {"id": "s2", "etiqueta": "Préstamo 2: pendiente", "valor": 150000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "t2", "etiqueta": "Préstamo 2: interés (TIN)", "valor": 2.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "n2", "etiqueta": "Préstamo 2: meses que faltan", "valor": 300, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "c2", "etiqueta": "Préstamo 2: comisión por amortizar", "valor": 0.5, "unidad": "%", "min": 0, "paso": 0.25},
            {"id": "s3", "etiqueta": "Préstamo 3: pendiente", "valor": 4000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "t3", "etiqueta": "Préstamo 3: interés (TIN)", "valor": 22, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "n3", "etiqueta": "Préstamo 3: meses que faltan", "valor": 24, "unidad": "meses", "min": 1, "paso": 1},
            {"id": "c3", "etiqueta": "Préstamo 3: comisión por amortizar", "valor": 0, "unidad": "%", "min": 0, "paso": 0.25},
        ],
        "calculo": r"""
var E = Number(v.e) || 0;
if (!(E > 0)) return "Escribe el dinero extra.";
var res = [], mejor = null;
for (var k = 1; k <= 3; k++) {
  var S = Number(v["s" + k]) || 0, t = Number(v["t" + k]) || 0, n = Math.round(Number(v["n" + k])), com = (Number(v["c" + k]) || 0) / 100;
  if (!(S > 0)) continue;
  if (!(n >= 1)) return "Escribe los meses del préstamo " + k + ".";
  var i = t / 1200, c = i === 0 ? S / n : S * i / (1 - Math.pow(1 + i, -n));
  var A = Math.min(E / (1 + com), S), fee = A * com, B = S - A, I = 0, m = 0;
  while (B > 0.005 && m < 1200) { var it = B * i; I += it; B = B + it - c; m++; }
  var ahorro = (c * n - S) - I - fee;
  var neto = t - com * 100 / Math.max(n / 12, 1);
  if (!mejor || neto > mejor.neto) mejor = {k: k, neto: neto};
  res.push(["Préstamo " + k + ": intereses que te ahorras", ahorro, "eur"]);
  res.push(["Préstamo " + k + ": meses que dejas de pagar", n - m, "meses"]);
  if (E / (1 + com) > S) res.push(["Préstamo " + k + ": dinero que te sobra tras cancelarlo", E - S - fee, "eur"]);
}
if (!mejor) return "Escribe al menos un préstamo.";
res.unshift(["Conviene amortizar primero", "El préstamo " + mejor.k + " (el de mayor interés)", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada préstamo se simula, mes a mes, qué pasaría si usaras todo el dinero extra en amortizarlo manteniendo la cuota: el préstamo se acaba antes y pagas menos intereses. Al ahorro se le resta la comisión por amortización anticipada.</p>
<code class="formula">ahorro = intereses sin amortizar − intereses tras amortizar − comisión</code>
<h2>Por qué conviene el de mayor interés</h2>
<p>Cada euro que adelantas deja de generar el interés de ese préstamo: amortizar equivale a conseguir una rentabilidad igual a su TIN, sin riesgo. Por eso conviene empezar por el préstamo más caro. Un préstamo largo puede mostrar más ahorro total porque los intereses se acumulan durante muchos años, pero cada euro rinde menos al año.</p>
<h2>Ejemplo</h2>
<p>Con 5.000 € extra: en un préstamo de coche de 12.000 € al 7,5 % con 48 meses ahorras 1.315,57 € y 21 meses. En una hipoteca de 150.000 € al 2,5 % con 300 meses y un 0,5 % de comisión ahorras 4.167,03 € repartidos en 25 años. En una tarjeta de 4.000 € al 22 % la cancelas entera, ahorras 980,30 € en solo 2 años y te sobran 1.000 €. Lo más rentable es <strong>cancelar la tarjeta</strong> y usar el resto en el préstamo del coche.</p>
""",
        "faq": [
            ("¿Reducir cuota o reducir plazo?", "Reducir plazo ahorra más intereses; reducir cuota da más margen cada mes. Esta calculadora muestra el ahorro reduciendo plazo."),
            ("¿Y si tengo una hipoteca con deducción?", "Algunas hipotecas anteriores a 2013 tienen deducción en el IRPF por vivienda habitual, lo que reduce su coste real. Tenlo en cuenta al compararla."),
            ("¿Es mejor amortizar o invertir?", "Si la rentabilidad que esperas invirtiendo, después de impuestos, es menor que el interés del préstamo, amortizar suele ser mejor. Compruébalo con la calculadora de pagar hipoteca o invertir."),
        ],
        "relacionadas": ["amortizacion-anticipada", "plan-pagar-deudas", "pagar-hipoteca-o-invertir", "comision-amortizacion-anticipada"],
    },
    {
        "slug": "hipoteca-cuota-constante-plazo-variable",
        "titulo": "Hipoteca con cuota fija y plazo que se alarga si sube el euríbor",
        "titulo_seo": "Hipoteca de cuota constante y plazo variable: cuánto se alarga el plazo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuántos meses se alarga una hipoteca de cuota constante si sube el interés, y compáralo con subir la cuota manteniendo el plazo.",
        "palabras": ["hipoteca cuota constante plazo variable", "hipoteca cuota fija plazo variable", "cuanto se alarga la hipoteca si sube el euribor", "alargar plazo hipoteca euribor", "hipoteca plazo variable", "cuota constante euribor"],
        "intro": "Escribe el préstamo inicial, el interés y el plazo, y el nuevo interés tras la revisión. Verás cuánto se alarga el plazo si mantienes la cuota y qué cuota pagarías si mantienes el plazo.",
        "campos": [
            {"id": "cap", "etiqueta": "Importe inicial de la hipoteca", "valor": 180000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "t1", "etiqueta": "Interés inicial (TIN)", "valor": 3, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo inicial", "valor": 30, "unidad": "años", "min": 1, "max": 40, "paso": 1},
            {"id": "rev", "etiqueta": "Años hasta la revisión", "valor": 1, "unidad": "años", "min": 0, "paso": 1},
            {"id": "t2", "etiqueta": "Nuevo interés tras la revisión (TIN)", "valor": 4.5, "unidad": "%", "min": 0, "paso": 0.05},
        ],
        "calculo": r"""
var P = Number(v.cap), i1 = (Number(v.t1) || 0) / 1200, n = Math.round(Number(v.anios) * 12), k = Math.round((Number(v.rev) || 0) * 12), i2 = (Number(v.t2) || 0) / 1200;
if (!(P > 0)) return "Escribe el importe de la hipoteca.";
if (!(n >= 1)) return "Escribe el plazo.";
if (k >= n) return "La revisión tiene que ser antes del final del plazo.";
var c = i1 === 0 ? P / n : P * i1 / (1 - Math.pow(1 + i1, -n));
var S = P;
for (var m = 0; m < k; m++) S = S * (1 + i1) - c;
var rest = n - k;
var c2 = i2 === 0 ? S / rest : S * i2 / (1 - Math.pow(1 + i2, -rest));
var iB = c2 * rest - S;
var r = [["Cuota que mantienes", c, "eur"], ["Capital pendiente en la revisión", S, "eur0"]];
if (i2 > 0 && S * i2 >= c) {
  r.unshift(["Aviso", "Con ese interés la cuota no cubre ni los intereses: la deuda no bajaría nunca. El banco tendría que subir la cuota.", "texto"]);
} else {
  var nr = i2 === 0 ? S / c : -Math.log(1 - S * i2 / c) / Math.log(1 + i2);
  var iA = c * nr - S;
  r.push(["Meses que se alarga el plazo", nr - rest, "meses"]);
  r.push(["Nuevo plazo total", (k + nr) / 12, "anios"]);
  r.push(["Intereses desde la revisión manteniendo la cuota", iA, "eur"]);
  r.push(["Intereses extra por alargar el plazo", iA - iB, "eur"]);
}
r.push(["Cuota si se mantiene el plazo", c2, "eur"]);
r.push(["Subida de cuota si se mantiene el plazo", c2 - c, "eur"]);
r.push(["Intereses desde la revisión manteniendo el plazo", iB, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una hipoteca de <strong>cuota constante y plazo variable</strong>, cuando sube el interés no sube la cuota: se alargan los meses que faltan. Primero se calcula lo que queda por pagar en la revisión y después cuántos meses hacen falta para pagarlo con la misma cuota al nuevo interés:</p>
<code class="formula">meses = −ln(1 − pendiente × i ÷ cuota) ÷ ln(1 + i) · i = nuevo TIN ÷ 12</code>
<h2>Ejemplo</h2>
<p>Una hipoteca de 180.000 € al 3 % a 30 años tiene una cuota de 758,89 €. Si al año el interés sube al 4,5 %, quedan 176.241,96 €. Manteniendo la cuota, el plazo se alarga <strong>198,9 meses</strong> (más de 16 años) y pagas 99.189,15 € más de intereses. Manteniendo el plazo, la cuota subiría 148,75 €, hasta 907,63 €.</p>
<h2>Ten en cuenta</h2>
<p>Alargar el plazo protege tu economía mensual, pero encarece mucho la hipoteca, sobre todo al principio del préstamo. Muchos contratos ponen un límite al plazo máximo o a la edad al terminar de pagar; si se alcanza, la cuota sube igualmente.</p>
""",
        "faq": [
            ("¿Qué pasa si después baja el interés?", "El plazo vuelve a acortarse: con la misma cuota pagas más capital cada mes."),
            ("¿Puedo pedir que se mantenga la cuota?", "Depende del contrato. Si no lo prevé, puedes negociar con el banco una novación para ampliar el plazo."),
            ("¿Por qué se alarga tanto el plazo?", "Porque con más interés una parte mayor de la cuota se va en intereses y el capital baja muy despacio. Cerca del límite en que la cuota solo cubre intereses, el plazo se dispara."),
        ],
        "relacionadas": ["euribor-revision-hipoteca", "ampliar-plazo-hipoteca", "hipoteca-variable-escenarios-euribor", "novacion-hipoteca-ahorro"],
    },
    {
        "slug": "linea-credito-vs-prestamo-empresa",
        "titulo": "Línea de crédito o préstamo para una empresa",
        "titulo_seo": "Línea de crédito o préstamo para empresa: qué cuesta menos según el uso",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara el coste de una línea o póliza de crédito y de un préstamo para tu empresa según cuánto uses el dinero de media.",
        "palabras": ["linea de credito o prestamo", "poliza de credito vs prestamo", "linea de credito empresa coste", "comision de no disponibilidad", "financiacion circulante empresa", "credito o prestamo autonomo"],
        "intro": "Escribe el importe, cuánto usarás de media, el plazo y las condiciones de cada opción. Verás qué cuesta menos y a partir de qué uso medio conviene el préstamo.",
        "campos": [
            {"id": "L", "etiqueta": "Importe (límite de la línea o del préstamo)", "valor": 50000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "u", "etiqueta": "Uso medio de la línea", "valor": 40, "unidad": "%", "min": 0, "max": 100, "paso": 5, "ayuda": "Qué parte del límite tendrás dispuesta de media durante el plazo."},
            {"id": "meses", "etiqueta": "Plazo", "valor": 12, "unidad": "meses", "min": 1, "max": 120, "paso": 1},
            {"id": "tl", "etiqueta": "Interés de la línea sobre lo dispuesto", "valor": 6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "nd", "etiqueta": "Comisión de no disponibilidad (anual)", "valor": 0.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "al", "etiqueta": "Comisión de apertura de la línea", "valor": 0.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "tp", "etiqueta": "Interés del préstamo (TIN)", "valor": 5.5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "ap", "etiqueta": "Comisión de apertura del préstamo", "valor": 1, "unidad": "%", "min": 0, "paso": 0.05},
        ],
        "calculo": r"""
var L = Number(v.L), u = (Number(v.u) || 0) / 100, n = Math.round(Number(v.meses)), tl = (Number(v.tl) || 0) / 100, nd = (Number(v.nd) || 0) / 100, al = (Number(v.al) || 0) / 100, ip = (Number(v.tp) || 0) / 1200, ap = (Number(v.ap) || 0) / 100;
if (!(L > 0)) return "Escribe el importe.";
if (!(n >= 1)) return "Escribe el plazo.";
var anios = n / 12;
var cl = (L * u * tl + L * (1 - u) * nd) * anios + L * al;
var cp = ip === 0 ? L / n : L * ip / (1 - Math.pow(1 + ip, -n));
var kp = cp * n - L + L * ap;
var r = [
  ["Opción más barata", cl < kp ? "Línea de crédito" : (kp < cl ? "Préstamo" : "Iguales"), "texto"],
  ["Coste de la línea de crédito", cl, "eur"],
  ["Coste del préstamo (intereses + apertura)", kp, "eur"],
  ["Diferencia", Math.abs(cl - kp), "eur"],
  ["Cuota mensual del préstamo", cp, "eur"],
];
if (tl > nd) {
  var ue = ((kp - L * al) / anios - L * nd) / (L * (tl - nd)) * 100;
  r.push(["Uso medio a partir del que conviene el préstamo", Math.min(Math.max(ue, 0), 100), "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una <strong>línea o póliza de crédito</strong> solo pagas intereses por lo que tienes dispuesto, más una comisión de no disponibilidad por el resto del límite y la comisión de apertura:</p>
<code class="formula">coste línea = (dispuesto × interés + no dispuesto × comisión de no disponibilidad) × años + límite × apertura</code>
<p>El <strong>préstamo</strong> se recibe entero y se devuelve con cuotas mensuales (sistema francés); su coste son los intereses y la comisión de apertura.</p>
<h2>Ejemplo</h2>
<p>Para 50.000 € a 12 meses: una línea al 6 % con un uso medio del 40 %, un 0,5 % de no disponibilidad y un 0,5 % de apertura cuesta <strong>1.600 €</strong>. Un préstamo al 5,5 % con un 1 % de apertura cuesta 2.002,07 €. La línea sale más barata mientras el uso medio no supere el 54,6 %.</p>
<h2>Cuándo conviene cada uno</h2>
<p>La línea de crédito es para necesidades de tesorería que suben y bajan (pagar a proveedores antes de cobrar a clientes). El préstamo es mejor para una inversión concreta, como una máquina o una reforma, que vas a usar entera desde el primer día. Ten en cuenta que en el préstamo el capital baja cada mes, mientras que la línea mantiene el límite disponible.</p>
""",
        "faq": [
            ("¿Qué es la comisión de no disponibilidad?", "Lo que cobra el banco por la parte del límite que no usas, porque la tiene reservada para ti."),
            ("¿Hay que devolver la línea de crédito al final?", "Sí. Al vencimiento tienes que dejarla a cero o renovarla. Muchos bancos la renuevan cada año cobrando de nuevo la apertura."),
            ("¿Qué pasa si me paso del límite?", "Se cobra un interés de excedido mucho más alto y a veces una comisión. Conviene pedir un límite con margen."),
        ],
        "relacionadas": ["intereses-poliza-credito", "leasing-o-prestamo-empresa", "coste-factoring", "descuento-pagare"],
    },
    {
        "slug": "hipoteca-en-divisas",
        "titulo": "Hipoteca en divisas: cuota según el tipo de cambio",
        "titulo_seo": "Hipoteca en divisas (francos suizos, dólares): cuánto sube la cuota en euros",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de una hipoteca en francos suizos, dólares u otra moneda y cuánto cambia en euros y la deuda si se mueve el tipo de cambio.",
        "palabras": ["hipoteca en divisas", "hipoteca multidivisa", "hipoteca en francos suizos", "hipoteca en yenes", "prestamo en dolares cuota en euros", "riesgo tipo de cambio hipoteca"],
        "intro": "Escribe lo que debes en la otra moneda, el interés, el plazo que queda y el tipo de cambio al firmar y ahora. Verás cuánto pagas cada mes en euros y cuánto ha cambiado tu deuda.",
        "campos": [
            {"id": "C", "etiqueta": "Capital pendiente en la otra moneda", "valor": 150000, "min": 0, "paso": 1000, "ayuda": "En francos suizos, dólares, yenes… la moneda en que está la hipoteca."},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 2, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "anios", "etiqueta": "Plazo que queda", "valor": 20, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "t0", "etiqueta": "Tipo de cambio al firmar (unidades de la otra moneda por 1 €)", "valor": 1.20, "min": 0, "paso": 0.01, "ayuda": "Por ejemplo, 1,20 si 1 € valía 1,20 francos."},
            {"id": "t1", "etiqueta": "Tipo de cambio actual (unidades por 1 €)", "valor": 0.94, "min": 0, "paso": 0.01},
        ],
        "calculo": r"""
var C = Number(v.C), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.anios) * 12), t0 = Number(v.t0), t1 = Number(v.t1);
if (!(C > 0)) return "Escribe el capital pendiente.";
if (!(n >= 1)) return "Escribe el plazo.";
if (!(t0 > 0) || !(t1 > 0)) return "Escribe los dos tipos de cambio.";
var c = i === 0 ? C / n : C * i / (1 - Math.pow(1 + i, -n));
var e0 = c / t0, e1 = c / t1;
return [
  ["Cuota en euros al cambio actual", e1, "eur"],
  ["Cuota en la otra moneda", c, "num"],
  ["Cuota en euros al cambio de la firma", e0, "eur"],
  ["Diferencia de cuota al mes", e1 - e0, "eur"],
  ["Variación de la cuota en euros", (e1 / e0 - 1) * 100, "pct"],
  ["Deuda en euros al cambio de la firma", C / t0, "eur"],
  ["Deuda en euros al cambio actual", C / t1, "eur"],
  ["Diferencia de deuda en euros", C / t1 - C / t0, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cuota se calcula en la moneda de la hipoteca con el sistema francés, igual que una hipoteca normal. Después se pasa a euros dividiendo por el tipo de cambio (unidades de la otra moneda que te dan por cada euro):</p>
<code class="formula">cuota en divisa = C × i ÷ (1 − (1 + i)<sup>−n</sup>) · cuota en € = cuota en divisa ÷ tipo de cambio</code>
<p>Con la deuda pasa lo mismo: lo que debes en euros cambia cada día con la cotización, aunque en la otra moneda vaya bajando.</p>
<h2>Ejemplo</h2>
<p>Debes 150.000 francos suizos al 2 % a 20 años: la cuota es de 758,83 francos. Al firmar, con 1,20 francos por euro, eran <strong>632,35 €</strong>; si el euro baja a 0,94 francos, la cuota pasa a <strong>807,26 €</strong>, un 27,7 % más. La deuda, que eran 125.000 €, sube a 159.574,47 €.</p>
<h2>Ten en cuenta</h2>
<p>Las hipotecas en divisas suelen tener un interés más bajo, pero el riesgo de cambio puede comerse ese ahorro y más. Si cobras en euros, una caída del euro sube a la vez la cuota y la deuda. Algunos contratos permiten pasar la hipoteca a euros; conviene mirar la comisión y el cambio que aplica el banco.</p>
""",
        "faq": [
            ("¿Por qué sube mi deuda si pago todos los meses?", "Porque la deuda está en otra moneda. Si el euro pierde valor frente a ella, necesitas más euros para devolver la misma cantidad, aunque en la otra moneda haya bajado."),
            ("¿Cómo se expresa el tipo de cambio?", "Aquí, como unidades de la otra moneda por 1 €, que es como lo publica el Banco Central Europeo (por ejemplo, 0,94 francos por euro)."),
            ("¿Me conviene pasar la hipoteca a euros?", "Elimina el riesgo de cambio, pero fija la pérdida si el euro está bajo y suele subir el interés. Compara la cuota en euros de las dos opciones con esta calculadora y con la de hipoteca."),
        ],
        "relacionadas": ["hipoteca", "cambio-divisa-comision", "rentabilidad-otra-moneda", "novacion-hipoteca-ahorro"],
    },
    {
        "slug": "alquiler-con-opcion-a-compra",
        "titulo": "Alquiler con opción a compra",
        "titulo_seo": "Alquiler con opción a compra: cuánto pagas y cuánto se descuenta del precio",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto pagas en un alquiler con opción a compra, cuánto se descuenta del precio y cuánto te queda por pagar al comprar.",
        "palabras": ["alquiler con opcion a compra", "alquiler con derecho a compra", "prima opcion de compra", "cuanto se descuenta del alquiler", "rent to own", "opcion de compra vivienda calculadora"],
        "intro": "Escribe el precio pactado, el alquiler, cuántos meses pasarán hasta comprar, qué parte del alquiler se descuenta y la prima inicial. Verás lo que te queda por pagar y lo que pierdes si no compras.",
        "campos": [
            {"id": "P", "etiqueta": "Precio de compra pactado", "valor": 200000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "R", "etiqueta": "Alquiler mensual", "valor": 900, "unidad": "€", "min": 0, "paso": 10},
            {"id": "m", "etiqueta": "Meses hasta ejercer la opción", "valor": 36, "unidad": "meses", "min": 0, "max": 600, "paso": 1},
            {"id": "d", "etiqueta": "Parte del alquiler que se descuenta del precio", "valor": 70, "unidad": "%", "min": 0, "max": 100, "paso": 5},
            {"id": "prima", "etiqueta": "Prima de la opción (pago inicial)", "valor": 6000, "unidad": "€", "min": 0, "paso": 500, "ayuda": "Lo que pagas al firmar por el derecho a comprar. Normalmente se descuenta del precio si compras y se pierde si no."},
            {"id": "dp", "etiqueta": "¿La prima se descuenta del precio?", "tipo": "opciones", "valor": "si", "opciones": [("si", "Sí"), ("no", "No")]},
        ],
        "calculo": r"""
var P = Number(v.P), R = Number(v.R) || 0, m = Math.round(Number(v.m) || 0), d = (Number(v.d) || 0) / 100, pr = Number(v.prima) || 0;
if (!(P > 0)) return "Escribe el precio de compra.";
var alq = R * m, desc = alq * d, dprima = v.dp === "si" ? pr : 0;
var pend = Math.max(P - desc - dprima, 0);
var total = pr + alq + pend;
return [
  ["Te queda por pagar al comprar", pend, "eur"],
  ["Total pagado en alquiler", alq, "eur"],
  ["Alquiler que se descuenta del precio", desc, "eur"],
  ["Descuento total sobre el precio", desc + dprima, "eur"],
  ["Coste total si compras (prima + alquiler + resto)", total, "eur"],
  ["Pagado de más sobre el precio pactado", total - P, "eur"],
  ["Lo que pierdes si no compras (prima + alquiler)", pr + alq, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un alquiler con opción a compra pagas una <strong>prima</strong> al firmar y un alquiler cada mes. Si al final compras, el contrato suele descontar del precio la prima y una parte de los alquileres pagados:</p>
<code class="formula">pendiente = precio − prima − alquiler mensual × meses × % que se descuenta</code>
<p>El coste total es todo lo que pagas: prima, alquileres y lo pendiente. La diferencia con el precio pactado es lo que te cuesta vivir en la casa mientras decides, que corresponde a la parte del alquiler que no se descuenta.</p>
<h2>Ejemplo</h2>
<p>Piso a 200.000 € con una prima de 6.000 € y 900 € de alquiler durante 36 meses, del que se descuenta el 70 %. Pagas 32.400 € de alquiler y se descuentan 22.680 €. Al comprar te quedan <strong>171.320 €</strong>. En total pagas 209.720 €, 9.720 € más que el precio. Si no compras, pierdes 38.400 €.</p>
<h2>Ten en cuenta</h2>
<p>Al comprar se pagan los impuestos y gastos de cualquier compraventa sobre el precio de la escritura. El banco suele financiar un porcentaje del valor de tasación, no del pendiente, así que tendrás que tener ahorros igualmente. Revisa en el contrato el plazo para ejercer la opción y qué pasa con la prima si no compras.</p>
""",
        "faq": [
            ("¿Qué es la prima de la opción de compra?", "Un pago al firmar a cambio de que el dueño te reserve la casa a un precio fijo durante un plazo. Suele descontarse del precio si compras y perderse si no."),
            ("¿Se descuenta todo el alquiler?", "Depende del contrato. Lo habitual es descontar una parte, entre el 50 % y el 100 %, y a veces solo de los primeros años."),
            ("¿Me pueden subir el precio al final?", "No, si el precio está fijado en el contrato de opción. Por eso conviene escribirlo con claridad, junto con el plazo y lo que se descuenta."),
        ],
        "relacionadas": ["hipoteca-o-alquiler-cuota", "precio-maximo-vivienda-ahorros", "entrada-hipoteca-cuanto-aportar", "hipoteca"],
    },
    {
        "slug": "coste-confirming-proveedor",
        "titulo": "Coste del confirming para el proveedor",
        "titulo_seo": "Coste del confirming: cuánto cobras si adelantas una factura y su TAE",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto cobras si adelantas una factura con confirming, cuánto te cuesta en intereses y comisión y el coste anual equivalente.",
        "palabras": ["coste confirming", "confirming proveedor calculadora", "anticipo confirming intereses", "descuento confirming", "confirming tae", "adelantar factura confirming"],
        "intro": "Escribe el importe de la factura, los días que faltan para el vencimiento, el tipo de descuento y la comisión. Verás cuánto cobras hoy y cuánto te cuesta adelantarla.",
        "campos": [
            {"id": "F", "etiqueta": "Importe de la factura", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "d", "etiqueta": "Días hasta el vencimiento", "valor": 90, "unidad": "días", "min": 1, "max": 720, "paso": 1},
            {"id": "t", "etiqueta": "Tipo de descuento anual", "valor": 5, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "com", "etiqueta": "Comisión de anticipo", "valor": 0.25, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "base", "etiqueta": "Año comercial", "tipo": "opciones", "valor": 360, "opciones": [(360, "360 días (lo habitual)"), (365, "365 días")]},
        ],
        "calculo": r"""
var F = Number(v.F), d = Number(v.d), t = (Number(v.t) || 0) / 100, com = (Number(v.com) || 0) / 100, b = Number(v.base) || 360;
if (!(F > 0)) return "Escribe el importe de la factura.";
if (!(d > 0)) return "Escribe los días hasta el vencimiento.";
var int = F * t * d / b, cm = F * com, rec = F - int - cm;
if (!(rec > 0)) return "Con esos datos el coste supera el importe de la factura.";
var tae = (Math.pow(F / rec, 365 / d) - 1) * 100;
return [
  ["Cobras hoy", rec, "eur"],
  ["Intereses del anticipo", int, "eur"],
  ["Comisión", cm, "eur"],
  ["Coste total", int + cm, "eur"],
  ["Coste sobre la factura", (int + cm) / F * 100, "pct"],
  ["Coste anual equivalente (TAE)", tae, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con el <strong>confirming</strong>, tu cliente encarga al banco el pago de sus facturas. Si no quieres esperar al vencimiento, el banco te adelanta el dinero descontando intereses por los días que faltan y, a veces, una comisión:</p>
<code class="formula">intereses = factura × tipo × días ÷ 360 · cobras = factura − intereses − comisión</code>
<p>El coste anual equivalente compara lo que cobras hoy con lo que cobrarías al vencimiento: <code>TAE = (factura ÷ cobrado)<sup>365/días</sup> − 1</code>.</p>
<h2>Ejemplo</h2>
<p>Una factura de 10.000 € que vence en 90 días, al 5 % con un 0,25 % de comisión: los intereses son 125 € y la comisión 25 €. Cobras hoy <strong>9.850 €</strong>. El coste es el 1,5 % de la factura, que equivale a una TAE del <strong>6,3 %</strong>.</p>
<h2>Ten en cuenta</h2>
<p>En muchos contratos de confirming el cliente paga el servicio y al proveedor solo le cuesta el anticipo, si lo pide. Compara la TAE con la de otras formas de financiar el circulante, como el factoring, el descuento de pagarés o una póliza de crédito.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre confirming y factoring?", "En el confirming es el cliente (el que paga) quien contrata el servicio con el banco; en el factoring es el proveedor quien cede sus facturas para cobrarlas antes."),
            ("¿Estoy obligado a adelantar el cobro?", "No. Si esperas al vencimiento cobras la factura entera sin coste. El anticipo es opcional."),
            ("¿Por qué se usa un año de 360 días?", "Es la costumbre bancaria en operaciones de descuento. Con 360 días el interés sale algo más alto que con 365."),
        ],
        "relacionadas": ["coste-factoring", "descuento-pagare", "intereses-poliza-credito", "linea-credito-vs-prestamo-empresa"],
    },
    {
        "slug": "prestamo-cuota-prepagable",
        "titulo": "Préstamo con cuota prepagable",
        "titulo_seo": "Cuota prepagable de un préstamo: pagos al principio de cada mes",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de un préstamo que se paga al principio de cada periodo (prepagable) y compárala con la cuota normal pospagable.",
        "palabras": ["cuota prepagable", "renta prepagable prestamo", "prestamo pagos anticipados", "anualidad prepagable", "prepagable vs pospagable", "cuota al principio de mes"],
        "intro": "Escribe el importe, el interés y el plazo. Verás la cuota si pagas al principio de cada mes, la cuota normal si pagas al final y los intereses de cada caso.",
        "campos": [
            {"id": "C", "etiqueta": "Importe del préstamo", "valor": 10000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "n", "etiqueta": "Número de cuotas mensuales", "valor": 36, "unidad": "meses", "min": 1, "max": 600, "paso": 1},
        ],
        "calculo": r"""
var C = Number(v.C), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.n));
if (!(C > 0)) return "Escribe el importe del préstamo.";
if (!(n >= 1)) return "Escribe el número de cuotas.";
var pos = i === 0 ? C / n : C * i / (1 - Math.pow(1 + i, -n));
var pre = pos / (1 + i);
return [
  ["Cuota prepagable (al principio de cada mes)", pre, "eur"],
  ["Cuota pospagable (al final de cada mes)", pos, "eur"],
  ["Diferencia de cuota", pos - pre, "eur"],
  ["Intereses con cuota prepagable", pre * n - C, "eur"],
  ["Intereses con cuota pospagable", pos * n - C, "eur"],
  ["Dinero que recibes de verdad (importe − primera cuota)", C - pre, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo normal es pagar la cuota al final de cada mes (<strong>pospagable</strong>). En una renta <strong>prepagable</strong> la primera cuota se paga el mismo día en que recibes el dinero, y cada pago llega un mes antes. Por eso la cuota es la normal dividida por (1 + i):</p>
<code class="formula">cuota prepagable = C × i ÷ [(1 − (1 + i)<sup>−n</sup>) × (1 + i)] · i = TIN ÷ 12</code>
<h2>Ejemplo</h2>
<p>Un préstamo de 10.000 € al 6 % en 36 cuotas: la cuota normal es de 304,22 € y la prepagable de <strong>302,71 €</strong>. Con la prepagable pagas 897,41 € de intereses en lugar de 951,90 €, pero como la primera cuota se paga al firmar, en realidad solo dispones de 9.697,29 €.</p>
<h2>Ten en cuenta</h2>
<p>El tipo de interés efectivo es el mismo en los dos casos: pagas menos intereses porque devuelves el dinero antes. Las cuotas prepagables son habituales en el renting, el leasing y los alquileres, donde se paga al principio del periodo.</p>
""",
        "faq": [
            ("¿Qué es una renta prepagable?", "Una serie de pagos que se hacen al principio de cada periodo, como un alquiler que se paga a principio de mes."),
            ("¿Sale más barato un préstamo prepagable?", "Pagas menos intereses en euros, pero porque adelantas cada pago un mes. El coste efectivo anual es el mismo."),
            ("¿Dónde se usan las cuotas prepagables?", "Sobre todo en el leasing, el renting y los alquileres. En los préstamos y las hipotecas lo habitual es la cuota pospagable."),
        ],
        "relacionadas": ["prestamo-personal", "cuota-leasing", "cuadro-amortizacion-prestamo", "interes-equivalente-periodos"],
    },
    {
        "slug": "intereses-regla-78",
        "titulo": "Regla del 78: reparto de los intereses de un préstamo",
        "titulo_seo": "Regla del 78: intereses de cada mes y cuánto pierdes al cancelar antes",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Reparte los intereses de un préstamo con la regla del 78 (suma de dígitos) y calcula cuánto pagas de más si lo cancelas antes de tiempo.",
        "palabras": ["regla del 78", "regla 78 prestamo", "suma de digitos intereses", "rule of 78", "cancelacion anticipada regla 78", "intereses precalculados prestamo"],
        "intro": "Escribe lo que te prestaron, los intereses totales del contrato, el plazo y el mes en que quieres cancelar. Verás los intereses que se cobran hasta ese mes con la regla del 78 y con un reparto lineal.",
        "campos": [
            {"id": "C", "etiqueta": "Importe prestado", "valor": 6000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "I", "etiqueta": "Intereses totales del préstamo", "valor": 780, "unidad": "€", "min": 0, "paso": 10, "ayuda": "Los intereses que figuran en el contrato para todo el plazo."},
            {"id": "n", "etiqueta": "Plazo", "valor": 12, "unidad": "meses", "min": 1, "max": 600, "paso": 1},
            {"id": "k", "etiqueta": "Meses pagados al cancelar", "valor": 3, "unidad": "meses", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var C = Number(v.C) || 0, I = Number(v.I), n = Math.round(Number(v.n)), k = Math.round(Number(v.k) || 0);
if (!(I >= 0)) return "Escribe los intereses totales.";
if (!(n >= 1)) return "Escribe el plazo.";
if (k < 0 || k > n) return "Los meses pagados tienen que estar entre 0 y el plazo.";
var S = n * (n + 1) / 2;
var pend = I * (n - k) * (n - k + 1) / 2 / S;
var pag = I - pend, lin = I * k / n;
var r = [
  ["Intereses cobrados hasta ese mes (regla del 78)", pag, "eur"],
  ["Intereses con reparto lineal", lin, "eur"],
  ["Pagas de más por la regla del 78", pag - lin, "eur"],
  ["Intereses que te ahorras al cancelar", pend, "eur"],
  ["Suma de dígitos", S, "int"],
  ["Intereses del primer mes", I * n / S, "eur"],
  ["Intereses del último mes", I / S, "eur"],
  ["Cuota mensual (capital + intereses)", (C + I) / n, "eur"],
];
if (C > 0) r.push(["Para cancelar debes (capital pendiente lineal)", C * (n - k) / n, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La <strong>regla del 78</strong> reparte unos intereses ya calculados dando más peso a los primeros meses. Se suman los números de los meses (en un año, 1 + 2 + … + 12 = 78, de ahí el nombre). El primer mes se cobra 12/78 de los intereses, el segundo 11/78 y así hasta el último, 1/78:</p>
<code class="formula">suma = n × (n + 1) ÷ 2 · intereses del mes m = intereses × (n − m + 1) ÷ suma</code>
<h2>Ejemplo</h2>
<p>Un préstamo a 12 meses con 780 € de intereses: el primer mes se cobran 120 € y el último 10 €. Si lo cancelas tras pagar 3 cuotas, con la regla del 78 ya has pagado <strong>330 €</strong> de intereses, frente a 195 € con un reparto lineal: 135 € más. Te ahorras los 450 € restantes.</p>
<h2>Ten en cuenta</h2>
<p>Este método se usa sobre todo en créditos al consumo con intereses fijados desde el principio (frecuentes en Estados Unidos). Perjudica a quien cancela antes, porque la mayor parte de los intereses ya está cobrada. En los préstamos con sistema francés los intereses se calculan cada mes sobre lo que queda por pagar. El capital pendiente que se muestra supone que el capital se devuelve a partes iguales.</p>
""",
        "faq": [
            ("¿Por qué se llama regla del 78?", "Porque en un préstamo de 12 meses la suma de los números del 1 al 12 es 78, y los intereses de cada mes se reparten en 78 partes."),
            ("¿Es legal la regla del 78?", "Depende del país y del tipo de préstamo. En muchos sitios se ha limitado para préstamos largos porque penaliza la cancelación anticipada."),
            ("¿Se parece al sistema francés?", "Los dos cobran más intereses al principio, pero el sistema francés los calcula sobre la deuda real de cada mes, mientras que la regla del 78 reparte unos intereses fijados de antemano."),
        ],
        "relacionadas": ["amortizacion-anticipada", "cuadro-amortizacion-prestamo", "financiar-compra-a-plazos", "comision-amortizacion-anticipada"],
    },
    {
        "slug": "prestamo-tipo-escalonado",
        "titulo": "Préstamo con tipo de interés escalonado",
        "titulo_seo": "Préstamo o hipoteca con tipo escalonado: cuota de cada tramo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de cada tramo de un préstamo o hipoteca cuyo interés cambia por tramos de años y los intereses totales que pagarás.",
        "palabras": ["prestamo tipo escalonado", "hipoteca tipo escalonado", "interes por tramos prestamo", "hipoteca tramos de interes", "cuota por tramos", "prestamo interes creciente"],
        "intro": "Escribe el importe, el plazo y los tramos: cuántos años dura cada uno y su interés. Verás la cuota de cada tramo, lo que queda por pagar al cambiar y los intereses totales.",
        "campos": [
            {"id": "C", "etiqueta": "Importe del préstamo", "valor": 150000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "anios", "etiqueta": "Plazo total", "valor": 25, "unidad": "años", "min": 1, "max": 50, "paso": 1},
            {"id": "tr", "etiqueta": "Tramos: años e interés de cada uno", "tipo": "texto", "valor": "2 1,5; 3 3; 20 4", "ejemplo": "Por ejemplo: 2 1,5; 3 3; 20 4 (2 años al 1,5 %, 3 al 3 % y 20 al 4 %)", "ayuda": "Separa los tramos con punto y coma. Si los tramos suman menos años que el plazo, el último interés se mantiene hasta el final."},
        ],
        "calculo": r"""
var C = Number(v.C), N = Math.round(Number(v.anios) * 12);
if (!(C > 0)) return "Escribe el importe del préstamo.";
if (!(N >= 1)) return "Escribe el plazo.";
var partes = String(v.tr || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s; });
if (!partes.length) return "Escribe al menos un tramo.";
var tramos = [];
for (var k = 0; k < partes.length; k++) {
  var p = partes[k].replace(/,/g, ".").split(/\s+/);
  var a = Number(p[0]), t = Number(p[1]);
  if (p.length < 2 || !(a > 0) || !(t >= 0)) return "Revisa el tramo " + (k + 1) + ": escribe los años y el interés.";
  tramos.push([Math.round(a * 12), t]);
}
var tot = tramos.reduce(function (s, x) { return s + x[0]; }, 0);
if (tot > N) return "Los tramos suman más años que el plazo.";
if (tot < N) tramos[tramos.length - 1][0] += N - tot;
var saldo = C, quedan = N, mes = 0, intereses = 0, r = [], cuotas = [];
for (var k = 0; k < tramos.length; k++) {
  var m = tramos[k][0], i = tramos[k][1] / 1200;
  var c = i === 0 ? saldo / quedan : saldo * i / (1 - Math.pow(1 + i, -quedan));
  var ini = saldo;
  for (var j = 0; j < m; j++) { var it = saldo * i; intereses += it; saldo -= c - it; }
  r.push(["Cuota del tramo " + (k + 1) + " (años " + (mes / 12 + 1).toLocaleString("es-ES", {maximumFractionDigits: 1}) + " a " + ((mes + m) / 12).toLocaleString("es-ES", {maximumFractionDigits: 1}) + ", " + tramos[k][1].toLocaleString("es-ES") + " %)", c, "eur"]);
  r.push(["Pendiente al empezar el tramo " + (k + 1), ini, "eur"]);
  cuotas.push(c);
  mes += m; quedan -= m;
}
r.unshift(["Intereses totales", intereses, "eur"]);
r.push(["Total pagado", C + intereses, "eur"]);
r.push(["Diferencia entre la cuota más alta y la más baja", Math.max.apply(null, cuotas) - Math.min.apply(null, cuotas), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un préstamo con <strong>tipo escalonado</strong> el interés cambia en fechas fijadas en el contrato. Al empezar cada tramo, la cuota se recalcula con el sistema francés sobre lo que queda por pagar, los meses que faltan y el nuevo interés:</p>
<code class="formula">cuota = pendiente × i ÷ (1 − (1 + i)<sup>−meses que faltan</sup>) · i = interés del tramo ÷ 12</code>
<p>Después se suman los intereses de todos los meses.</p>
<h2>Ejemplo</h2>
<p>150.000 € a 25 años: 2 años al 1,5 %, 3 al 3 % y 20 al 4 %. La cuota empieza en 599,90 €, sube a 702,62 € y acaba en 767,71 €. Pagas en total <strong>73.942,69 €</strong> de intereses.</p>
<h2>Ten en cuenta</h2>
<p>Los tipos escalonados se usan como gancho: un interés bajo los primeros años que luego sube. Compara siempre el coste total y la cuota más alta, no solo la del primer año. Si los tramos son de euríbor más diferencial, prueba varios euríbor con la calculadora de escenarios.</p>
""",
        "faq": [
            ("¿Cómo escribo los tramos?", "Cada tramo es un número de años y un interés separados por un espacio, y los tramos se separan con punto y coma: «2 1,5; 3 3; 20 4»."),
            ("¿Qué pasa si los tramos no llegan al plazo?", "Se supone que el interés del último tramo se mantiene hasta el final."),
            ("¿Es lo mismo que una hipoteca mixta?", "Una hipoteca mixta es un caso concreto con dos tramos: unos años a tipo fijo y el resto a variable. Aquí puedes poner tantos tramos como quieras."),
        ],
        "relacionadas": ["hipoteca-mixta", "hipoteca-variable-escenarios-euribor", "hipoteca", "cuadro-amortizacion-prestamo"],
    },
    {
        "slug": "hipoteca-cuota-globo",
        "titulo": "Préstamo o hipoteca con cuota globo",
        "titulo_seo": "Cuota globo: préstamo o hipoteca con un pago final grande",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota de un préstamo o hipoteca con un pago final grande (cuota globo) y cuántos intereses de más pagas frente a uno normal.",
        "palabras": ["cuota globo", "prestamo cuota globo", "hipoteca con cuota final", "pago balloon", "prestamo con valor residual", "cuota final prestamo calculadora"],
        "intro": "Escribe el importe, el interés, el plazo y qué parte se deja para el pago final. Verás la cuota mensual, el pago final y la comparación con un préstamo sin cuota globo.",
        "campos": [
            {"id": "C", "etiqueta": "Importe del préstamo", "valor": 100000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 4, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "n", "etiqueta": "Número de cuotas mensuales", "valor": 120, "unidad": "meses", "min": 1, "max": 600, "paso": 1},
            {"id": "g", "etiqueta": "Cuota globo (parte del importe que se paga al final)", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 5},
        ],
        "calculo": r"""
var C = Number(v.C), i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.n)), g = (Number(v.g) || 0) / 100;
if (!(C > 0)) return "Escribe el importe del préstamo.";
if (!(n >= 1)) return "Escribe el número de cuotas.";
var B = C * g;
var f = i === 0 ? 1 / n : i / (1 - Math.pow(1 + i, -n));
var c = (C - B * Math.pow(1 + i, -n)) * f;
var c0 = C * f;
var ig = c * n + B - C, i0 = c0 * n - C;
return [
  ["Cuota mensual con cuota globo", c, "eur"],
  ["Pago final (cuota globo)", B, "eur"],
  ["Cuota mensual sin cuota globo", c0, "eur"],
  ["Rebaja de la cuota al mes", c0 - c, "eur"],
  ["Intereses con cuota globo", ig, "eur"],
  ["Intereses sin cuota globo", i0, "eur"],
  ["Intereses de más por la cuota globo", ig - i0, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un préstamo con <strong>cuota globo</strong> (o <em>balloon</em>) una parte del capital no se devuelve en las cuotas, sino en un pago único al final. Durante el plazo pagas intereses por esa parte, pero no la amortizas:</p>
<code class="formula">cuota = (C − B × (1 + i)<sup>−n</sup>) × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>
<p>donde C es el importe, B el pago final, i el TIN mensual y n el número de cuotas.</p>
<h2>Ejemplo</h2>
<p>100.000 € al 4 % en 120 cuotas, dejando un 30 % para el final: la cuota baja de 1.012,45 € a <strong>808,72 €</strong>, pero al final hay que pagar 30.000 € de golpe. Los intereses suben de 21.494,17 € a 27.045,92 €: <strong>5.551,75 €</strong> más.</p>
<h2>Ten en cuenta</h2>
<p>La cuota globo abarata cada mes a costa de un pago final que tendrás que tener ahorrado o refinanciar, quizá a un interés peor. Se usa mucho en la financiación de coches (la cuota final o valor futuro garantizado) y en préstamos a empresas.</p>
""",
        "faq": [
            ("¿Qué pasa si no puedo pagar la cuota globo?", "Tendrás que refinanciarla con otro préstamo o vender el bien. Conviene planificar desde el principio cómo vas a pagarla."),
            ("¿Por qué pago más intereses?", "Porque la parte que dejas para el final no baja en todo el plazo y genera intereses todos los meses."),
            ("¿Es lo mismo que un préstamo americano?", "El préstamo americano es el caso extremo: todo el capital se paga al final y las cuotas son solo intereses. Equivale a poner aquí un 100 %."),
        ],
        "relacionadas": ["financiacion-cuota-final-coche", "prestamo-americano", "prestamo-personal", "hipoteca"],
    },
    {
        "slug": "coste-efectivo-prestamo-tir",
        "titulo": "Coste efectivo (TIR) de un préstamo con pagos irregulares",
        "titulo_seo": "TIR de un préstamo con pagos irregulares: coste efectivo y TAE",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el interés efectivo (TIR) y la TAE de un préstamo con cuotas distintas, carencias o pagos extra, a partir de lo que recibes y lo que pagas.",
        "palabras": ["tir prestamo", "coste efectivo prestamo", "tae pagos irregulares", "tasa interna de retorno prestamo", "calcular interes real prestamo", "tae con carencia"],
        "intro": "Escribe el dinero que recibes de verdad y la lista de pagos en orden. Para repetir un pago usa una x: «300x12» son doce pagos de 300 €. Verás el interés efectivo y la TAE.",
        "campos": [
            {"id": "R", "etiqueta": "Dinero que recibes (importe menos comisiones y gastos)", "valor": 9800, "unidad": "€", "min": 0, "paso": 100},
            {"id": "pagos", "etiqueta": "Pagos en orden, uno por periodo", "tipo": "texto", "valor": "50x3 460x21 1000", "ejemplo": "Por ejemplo: 50x3 460x21 1000 (3 pagos de 50 €, 21 de 460 € y uno de 1.000 €)", "ayuda": "Separa los pagos con espacios. Un 0 es un periodo sin pago."},
            {"id": "p", "etiqueta": "Cada cuánto se paga", "tipo": "opciones", "valor": 12, "opciones": [(12, "Cada mes"), (4, "Cada trimestre"), (2, "Cada semestre"), (1, "Cada año")]},
        ],
        "calculo": r"""
var R = Number(v.R), p = Number(v.p) || 12;
if (!(R > 0)) return "Escribe el dinero que recibes.";
var toks = String(v.pagos || "").replace(/;/g, " ").trim().split(/\s+/), F = [];
for (var k = 0; k < toks.length; k++) {
  if (!toks[k]) continue;
  var m = toks[k].split(/[x×*]/i).map(function (s) { return /^\d{1,3}(\.\d{3})+(,\d+)?$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s.replace(",", "."); });
  var a = Number(m[0]), veces = m.length > 1 ? Math.round(Number(m[1])) : 1;
  if (!(a >= 0) || !(veces >= 1) || veces > 2000) return "Revisa el pago «" + toks[k] + "».";
  for (var j = 0; j < veces; j++) F.push(a);
}
if (!F.length) return "Escribe los pagos.";
if (F.length > 2000) return "Demasiados pagos.";
var tot = F.reduce(function (s, x) { return s + x; }, 0);
if (!(tot > R)) return "Los pagos tienen que sumar más que el dinero recibido.";
function vp(r) { var s = 0; for (var t = 0; t < F.length; t++) s += F[t] / Math.pow(1 + r, t + 1); return s; }
var lo = 0, hi = 1;
while (vp(hi) > R && hi < 1e6) hi *= 2;
for (var it = 0; it < 200; it++) { var mid = (lo + hi) / 2; if (vp(mid) > R) lo = mid; else hi = mid; }
var r = (lo + hi) / 2;
return [
  ["TAE (coste efectivo anual)", (Math.pow(1 + r, p) - 1) * 100, "pct"],
  ["Interés por periodo (TIR)", r * 100, "pct"],
  ["Interés nominal anual equivalente (TIN)", r * p * 100, "pct"],
  ["Total que pagas", tot, "eur"],
  ["Coste total (pagos − recibido)", tot - R, "eur"],
  ["Número de pagos", F.length, "int"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coste efectivo de un préstamo es el interés que iguala lo que recibes con el valor actual de todo lo que pagas. Es la <strong>tasa interna de rentabilidad (TIR)</strong> de la operación:</p>
<code class="formula">recibido = Σ pago<sub>t</sub> ÷ (1 + r)<sup>t</sup> · TAE = (1 + r)<sup>periodos al año</sup> − 1</code>
<p>La calculadora busca ese interés r por aproximaciones sucesivas. Sirve para préstamos con carencia, cuotas que cambian, pagos extra o un pago final grande, donde las fórmulas normales no valen.</p>
<h2>Ejemplo</h2>
<p>Recibes 9.800 € (10.000 € menos 200 € de comisión) y pagas 3 cuotas de 50 €, 21 de 460 € y una final de 1.000 €. En total pagas 10.810 €. El interés mensual efectivo es del 0,67 % y la <strong>TAE, del 8,34 %</strong>.</p>
<h2>Ten en cuenta</h2>
<p>Pon como dinero recibido lo que llega de verdad a tu cuenta: el importe menos comisiones de apertura, gastos de estudio y otros cobros al firmar. Si hay gastos que se pagan con cada cuota, como un seguro obligatorio, súmalos a los pagos.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre TIR y TAE?", "La TIR es el interés efectivo de cada periodo (por ejemplo, mensual). La TAE es ese mismo interés pasado a un año con capitalización compuesta."),
            ("¿Cómo pongo una carencia?", "Escribe los pagos de esos meses: si solo pagas intereses, su importe; si no pagas nada, un 0. Por ejemplo, «0x6 300x30»."),
            ("¿Coincide con la TAE del banco?", "Debería ser muy parecida si incluyes los mismos gastos. La TAE oficial puede diferir algo por los días exactos de cada mes."),
        ],
        "relacionadas": ["tae-prestamo-comisiones", "tae", "hipoteca-carencia", "interes-prestamo-segun-cuota"],
    },
    {
        "slug": "compensa-refinanciar-prestamo",
        "titulo": "¿Compensa refinanciar un préstamo?",
        "titulo_seo": "¿Compensa refinanciar un préstamo? Ahorro real restando gastos",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara seguir con tu préstamo o refinanciarlo con otro a distinto interés y plazo, contando la comisión de cancelación y los gastos.",
        "palabras": ["compensa refinanciar prestamo", "refinanciar prestamo personal", "cambiar prestamo a otro banco", "subrogar prestamo personal", "refinanciacion ahorro", "comision cancelacion prestamo"],
        "intro": "Escribe lo que te queda por pagar, el interés y los meses de tu préstamo, y las condiciones del nuevo. Verás la cuota de cada opción, lo que pagarás en total y si compensa.",
        "campos": [
            {"id": "D", "etiqueta": "Lo que te queda por pagar", "valor": 12000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "t1", "etiqueta": "Interés del préstamo actual (TIN)", "valor": 9, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "m1", "etiqueta": "Meses que te quedan", "valor": 48, "unidad": "meses", "min": 1, "max": 600, "paso": 1},
            {"id": "t2", "etiqueta": "Interés del préstamo nuevo (TIN)", "valor": 6, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "m2", "etiqueta": "Plazo del préstamo nuevo", "valor": 48, "unidad": "meses", "min": 1, "max": 600, "paso": 1},
            {"id": "cc", "etiqueta": "Comisión por cancelar el préstamo actual", "valor": 1, "unidad": "%", "min": 0, "paso": 0.1, "ayuda": "Sobre lo que te queda por pagar. Mira tu contrato."},
            {"id": "g", "etiqueta": "Gastos del préstamo nuevo (apertura, estudio…)", "valor": 150, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var D = Number(v.D), i1 = (Number(v.t1) || 0) / 1200, n1 = Math.round(Number(v.m1)), i2 = (Number(v.t2) || 0) / 1200, n2 = Math.round(Number(v.m2)), cc = (Number(v.cc) || 0) / 100, g = Number(v.g) || 0;
if (!(D > 0)) return "Escribe lo que te queda por pagar.";
if (!(n1 >= 1) || !(n2 >= 1)) return "Escribe los plazos.";
function cuota(C, i, n) { return i === 0 ? C / n : C * i / (1 - Math.pow(1 + i, -n)); }
var c1 = cuota(D, i1, n1), c2 = cuota(D, i2, n2);
var gastos = D * cc + g;
var tot1 = c1 * n1, tot2 = c2 * n2 + gastos;
var ah = tot1 - tot2;
var r = [
  ["¿Compensa refinanciar?", ah > 0 ? "Sí: ahorras dinero en total" : (ah < 0 ? "No: pagarías más en total" : "Da igual"), "texto"],
  ["Ahorro total (negativo si pierdes)", ah, "eur"],
  ["Cuota actual", c1, "eur"],
  ["Cuota con el préstamo nuevo", c2, "eur"],
  ["Diferencia de cuota al mes", c1 - c2, "eur"],
  ["Total que pagarás si sigues", tot1, "eur"],
  ["Total que pagarás si refinancias (con gastos)", tot2, "eur"],
  ["Gastos del cambio", gastos, "eur"],
];
if (c2 < c1 && gastos > 0) r.push(["Meses para recuperar los gastos con la rebaja de cuota", gastos / (c1 - c2), "meses"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calcula la cuota de cada opción con el sistema francés sobre lo que te queda por pagar y se compara todo lo que pagarás hasta el final. A la opción de refinanciar se le suman la comisión de cancelación del préstamo actual y los gastos del nuevo:</p>
<code class="formula">ahorro = cuota actual × meses que quedan − (cuota nueva × plazo nuevo + comisión de cancelación + gastos)</code>
<h2>Ejemplo</h2>
<p>Te quedan 12.000 € al 9 % durante 48 meses (cuota de 298,62 €). Un préstamo nuevo al 6 % a 48 meses tiene una cuota de 281,82 €. Con un 1 % de cancelación (120 €) y 150 € de gastos, pagas en total 13.797,38 € en lugar de 14.333,78 €: <strong>ahorras 536,41 €</strong> y recuperas los gastos en 16 meses.</p>
<h2>Ten en cuenta</h2>
<p>Alargar el plazo baja la cuota pero suele subir el total pagado, aunque el interés sea menor: la calculadora te lo muestra. Revisa en tu contrato la comisión por amortización anticipada; en los préstamos al consumo la ley la limita, y en muchos contratos no se cobra.</p>
""",
        "faq": [
            ("¿Compensa refinanciar si solo baja la cuota?", "No necesariamente. Si la cuota baja porque alargas el plazo, puedes acabar pagando más en total. Mira el ahorro total, no solo la cuota."),
            ("¿Qué gastos tiene refinanciar?", "La comisión de cancelación del préstamo actual y los gastos del nuevo: apertura, estudio y, a veces, un seguro vinculado."),
            ("¿Y si refinancio para pagar varias deudas?", "Usa la calculadora de reunificar deudas, que compara varias deudas con un solo préstamo."),
        ],
        "relacionadas": ["reunificar-deudas", "cambiar-hipoteca-de-banco", "comision-amortizacion-anticipada", "comparar-prestamos"],
    },
    {
        "slug": "prestamo-moto-cuota",
        "titulo": "Cuota de un préstamo para una moto",
        "titulo_seo": "Financiar una moto: cuota, intereses, TAE y coste al mes con el seguro",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota mensual de financiar una moto, los intereses, la TAE con la comisión de apertura y lo que te cuesta al mes contando el seguro.",
        "palabras": ["financiar moto", "cuota prestamo moto", "financiacion moto calculadora", "prestamo para moto", "cuanto pago al mes por una moto", "financiar scooter"],
        "intro": "Escribe el precio de la moto, la entrada, el interés, el plazo, la comisión y el seguro. Verás la cuota, lo que pagas de intereses y lo que te cuesta la moto cada mes.",
        "campos": [
            {"id": "P", "etiqueta": "Precio de la moto", "valor": 8000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "E", "etiqueta": "Entrada", "valor": 1000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "tin", "etiqueta": "Interés (TIN)", "valor": 8, "unidad": "%", "min": 0, "paso": 0.05},
            {"id": "n", "etiqueta": "Plazo", "valor": 48, "unidad": "meses", "min": 1, "max": 120, "paso": 1},
            {"id": "ap", "etiqueta": "Comisión de apertura", "valor": 2, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "seg", "etiqueta": "Seguro de la moto al año", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var P = Number(v.P), E = Number(v.E) || 0, i = (Number(v.tin) || 0) / 1200, n = Math.round(Number(v.n)), ap = (Number(v.ap) || 0) / 100, seg = Number(v.seg) || 0;
if (!(P > 0)) return "Escribe el precio de la moto.";
if (!(n >= 1)) return "Escribe el plazo.";
var C = P - E;
if (!(C > 0)) return "La entrada cubre el precio: no hace falta financiar.";
function cuota(C, i, n) { return i === 0 ? C / n : C * i / (1 - Math.pow(1 + i, -n)); }
var c = cuota(C, i, n), com = C * ap;
var lo = 0, hi = 1, R = C - com;
for (var k = 0; k < 200; k++) { var mid = (lo + hi) / 2; var vp = mid === 0 ? c * n : c * (1 - Math.pow(1 + mid, -n)) / mid; if (vp > R) lo = mid; else hi = mid; }
var tae = (Math.pow(1 + (lo + hi) / 2, 12) - 1) * 100;
return [
  ["Cuota mensual", c, "eur"],
  ["Coste al mes con el seguro", c + seg / 12, "eur"],
  ["Importe financiado", C, "eur"],
  ["Intereses", c * n - C, "eur"],
  ["Comisión de apertura", com, "eur"],
  ["TAE aproximada", tae, "pct"],
  ["Total pagado por la moto (entrada + cuotas + comisión)", E + c * n + com, "eur"],
  ["Sobrecoste frente a pagar al contado", c * n + com - C, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se financia el precio menos la entrada. La cuota se calcula con el sistema francés, igual que la de cualquier préstamo:</p>
<code class="formula">cuota = financiado × i ÷ (1 − (1 + i)<sup>−n</sup>) · i = TIN ÷ 12</code>
<p>La TAE tiene en cuenta que la comisión de apertura se paga al firmar: es el interés anual con el que lo que recibes de verdad (financiado menos comisión) iguala a las cuotas.</p>
<h2>Ejemplo</h2>
<p>Una moto de 8.000 € con 1.000 € de entrada, al 8 % a 48 meses y con un 2 % de comisión: financias 7.000 € y la cuota es de <strong>170,89 €</strong>. Con un seguro de 300 € al año, la moto te cuesta 195,89 € al mes. Pagas 1.202,74 € de intereses y 140 € de comisión; la TAE es del 9,4 %.</p>
<h2>Ten en cuenta</h2>
<p>Muchos concesionarios ofrecen financiación con un TIN bajo pero con comisiones o un seguro obligatorio que suben la TAE. Compara siempre la TAE y el total pagado, y pregunta si puedes amortizar antes sin comisión.</p>
""",
        "faq": [
            ("¿Es mejor financiar la moto en el concesionario o con un préstamo personal?", "Depende de la TAE y de las condiciones. La del concesionario a veces lleva descuentos en el precio, pero también comisiones o seguros vinculados. Compara el total pagado."),
            ("¿El seguro entra en la cuota?", "No, salvo que lo financies. Aquí lo sumamos aparte para que veas lo que te cuesta la moto cada mes."),
            ("¿Cuánta entrada conviene dar?", "Cuanta más entrada, menos intereses. Pero no te quedes sin colchón para imprevistos."),
        ],
        "relacionadas": ["cuota-prestamo-coche", "financiar-coche-o-pagar-al-contado", "tae-prestamo-comisiones", "prestamo-personal"],
    },
    {
        "slug": "compra-ahora-paga-despues",
        "titulo": "Compra ahora, paga después: coste real de pagar a plazos",
        "titulo_seo": "Compra ahora, paga después (BNPL): coste real, TAE y recargos por retraso",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto pagas de verdad al dividir una compra en plazos con «compra ahora, paga después»: comisiones, recargos por retraso y TAE.",
        "palabras": ["compra ahora paga despues", "bnpl coste", "pagar en 3 plazos", "pagar en 4 plazos coste", "fraccionar compra online", "recargo por retraso pago aplazado"],
        "intro": "Escribe el precio, en cuántos plazos lo pagas, cada cuánto, la comisión y los recargos por retraso. Verás cuánto es cada plazo, cuánto pagas en total y la TAE.",
        "campos": [
            {"id": "P", "etiqueta": "Precio de la compra", "valor": 300, "unidad": "€", "min": 0, "paso": 10},
            {"id": "n", "etiqueta": "Número de plazos", "valor": 4, "min": 2, "max": 60, "paso": 1},
            {"id": "dias", "etiqueta": "Cada cuánto se paga", "tipo": "opciones", "valor": 30, "opciones": [(30, "Cada mes"), (14, "Cada dos semanas"), (7, "Cada semana")]},
            {"id": "com", "etiqueta": "Comisión o intereses sobre el precio", "valor": 3, "unidad": "%", "min": 0, "paso": 0.5, "ayuda": "Pon 0 si es sin intereses."},
            {"id": "pri", "etiqueta": "El primer plazo se paga", "tipo": "opciones", "valor": "ya", "opciones": [("ya", "Al comprar"), ("luego", "Al cabo de un periodo")]},
            {"id": "rec", "etiqueta": "Recargo por cada pago con retraso", "valor": 5, "unidad": "€", "min": 0, "paso": 1},
            {"id": "ret", "etiqueta": "Pagos que se retrasan", "valor": 1, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var P = Number(v.P), n = Math.round(Number(v.n)), d = Number(v.dias) || 30, com = (Number(v.com) || 0) / 100, rec = Number(v.rec) || 0, ret = Math.round(Number(v.ret) || 0);
if (!(P > 0)) return "Escribe el precio.";
if (!(n >= 2)) return "Escribe al menos 2 plazos.";
if (ret < 0 || ret > n) return "Los pagos con retraso tienen que estar entre 0 y el número de plazos.";
var c = P * (1 + com) / n, ya = v.pri === "ya";
var tae = 0;
if (com > 0) {
  var R = ya ? P - c : P, m = ya ? n - 1 : n;
  var lo = 0, hi = 1;
  for (var k = 0; k < 200; k++) { var mid = (lo + hi) / 2; var vp = c * (1 - Math.pow(1 + mid, -m)) / mid; if (vp > R) lo = mid; else hi = mid; }
  tae = (Math.pow(1 + (lo + hi) / 2, 365 / d) - 1) * 100;
}
var recs = rec * ret, tot = P * (1 + com) + recs;
return [
  ["Importe de cada plazo", c, "eur"],
  ["Total pagado (con recargos)", tot, "eur"],
  ["Comisión o intereses", P * com, "eur"],
  ["Recargos por retraso", recs, "eur"],
  ["Sobrecoste sobre el precio", (tot - P) / P * 100, "pct"],
  ["TAE sin retrasos", tae, "pct"],
  ["Último pago a los", (ya ? n - 1 : n) * d, "dias"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con «compra ahora, paga después» el precio, más la comisión si la hay, se divide en plazos iguales:</p>
<code class="formula">plazo = precio × (1 + comisión) ÷ número de plazos</code>
<p>Cada pago que se retrasa suma un recargo fijo. La TAE se calcula como en cualquier préstamo: el interés anual con el que el dinero que te adelantan iguala a los pagos. Si el primer plazo se paga al comprar, solo te financian el resto.</p>
<h2>Ejemplo</h2>
<p>Una compra de 300 € en 4 plazos mensuales, con un 3 % de comisión y el primero al comprar: cada plazo es de <strong>77,25 €</strong>. Pagas 9 € de comisión y, si un pago se retrasa, 5 € más: 314 € en total, un 4,7 % más que el precio. La TAE de ese 3 % es del <strong>27,3 %</strong>, porque el plazo es muy corto.</p>
<h2>Ten en cuenta</h2>
<p>Muchos servicios son gratis si pagas a tiempo, pero los recargos por retraso pueden ser altos en proporción a una compra pequeña. Acumular varias compras aplazadas a la vez hace fácil perder la cuenta de lo que debes cada mes.</p>
""",
        "faq": [
            ("¿Es gratis pagar en 3 o 4 plazos?", "Muchas veces sí, si pagas cada plazo a tiempo. Mira si hay comisión por fraccionar y cuánto cobran por cada retraso."),
            ("¿Por qué la TAE sale tan alta?", "Porque la comisión se paga por pocas semanas o meses. Un 3 % por financiar unos meses equivale a mucho más en un año."),
            ("¿Afecta a mi historial de crédito?", "Puede afectar: los impagos se pueden comunicar a ficheros de morosos y algunos servicios consultan tu solvencia antes de aprobar el pago."),
        ],
        "relacionadas": ["financiar-compra-a-plazos", "financiacion-sin-intereses-tae", "tarjeta-credito-pago-aplazado", "retraso-cuota-prestamo"],
    },
    {
        "slug": "interes-flat-a-tae",
        "titulo": "Interés flat o sobre el capital inicial: convertirlo a TIN y TAE",
        "titulo_seo": "Interés flat a TAE: cuánto cuesta de verdad un préstamo con interés plano",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Convierte el interés flat (plano, sobre el capital inicial) de un préstamo en su TIN y su TAE reales, con la cuota, los intereses y la comisión.",
        "palabras": ["interes flat", "interes flat a tae", "tasa flat prestamo", "interes plano prestamo", "interes sobre capital inicial", "tasa flat vs tasa efectiva"],
        "intro": "Algunas financieras, tiendas y préstamos entre particulares calculan los intereses sobre todo el capital inicial durante todo el plazo, aunque cada mes debas menos. Pon el importe, el interés flat anual y el plazo y verás cuánto es en realidad.",
        "campos": [
            {"id": "c", "etiqueta": "Importe del préstamo", "valor": 10000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "f", "etiqueta": "Interés flat anual", "valor": 5, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "m", "etiqueta": "Plazo", "valor": 36, "paso": 1, "min": 1, "unidad": "meses"},
            {"id": "com", "etiqueta": "Comisión de apertura (se descuenta al recibir el dinero)", "valor": 0, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var c = +v.c, f = +v.f / 100, n = Math.round(+v.m), com = +v.com / 100;
if (!(c > 0)) return "Pon el importe del préstamo.";
if (!(f >= 0)) return "El interés no puede ser negativo.";
if (!(n >= 1)) return "Pon el plazo en meses.";
if (!(com >= 0 && com < 1)) return "La comisión tiene que estar entre 0 y 100 %.";
var interes = c * f * n / 12, cuota = (c + interes) / n, neto = c * (1 - com);
function va(i) { return i === 0 ? cuota * n : cuota * (1 - Math.pow(1 + i, -n)) / i; }
function tasa(p) { if (cuota * n <= p) return 0; var lo = 0, hi = 1; for (var k = 0; k < 200; k++) { var mid = (lo + hi) / 2; if (va(mid) > p) lo = mid; else hi = mid; } return (lo + hi) / 2; }
var i = tasa(c), ic = tasa(neto);
return [["Cuota mensual", cuota, "eur"], ["Intereses totales", interes, "eur"], ["Total a pagar", cuota * n, "eur"],
        ["TIN real equivalente", i * 12 * 100, "pct"], ["TAE (sin comisión)", (Math.pow(1 + i, 12) - 1) * 100, "pct"],
        ["TAE con la comisión", (Math.pow(1 + ic, 12) - 1) * 100, "pct"], ["Veces que el TIN supera el interés flat", f > 0 ? i * 12 / f : 0, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con un interés flat (también llamado plano o sobre el capital inicial), los intereses se calculan siempre sobre todo el importe prestado, durante todo el plazo, y se reparten en cuotas iguales:</p>
<code class="formula">intereses = importe × interés flat × años<br>cuota = (importe + intereses) ÷ número de cuotas</code>
<p>Pero cada mes devuelves parte del capital, así que en realidad pagas intereses por dinero que ya no debes. Para saber el coste real se busca el tipo de interés mensual <em>i</em> que iguala lo que recibes con el valor actual de las cuotas (el método de un préstamo francés normal):</p>
<code class="formula">importe recibido = cuota × [1 − (1 + i)<sup>−n</sup>] ÷ i<br>TIN = i × 12 · TAE = (1 + i)<sup>12</sup> − 1</code>
<h2>Ejemplo</h2>
<p>10.000 € a un 5 % flat durante 36 meses suponen 1.500 € de intereses y una cuota de 319,44 €. Con esa cuota, un préstamo normal tendría un <strong>TIN del 9,31 %</strong> y una <strong>TAE del 9,72 %</strong>: casi el doble de lo que parecía.</p>
<h2>Cómo interpretarlo</h2>
<p>Como regla rápida, el TIN real de un préstamo flat es casi el doble del interés flat anunciado, y se acerca más al doble cuanto más largo es el plazo. Para comparar con otros préstamos, fíjate siempre en la TAE, que en España las entidades tienen que indicar en las ofertas de crédito al consumo. Si te ofrecen un interés "sobre el capital inicial", pide la TAE por escrito.</p>
""",
        "faq": [
            ("¿Qué es el interés flat?", "Un interés que se calcula sobre el capital inicial durante todo el préstamo, aunque la deuda vaya bajando. Por eso parece más barato de lo que es."),
            ("¿Cómo paso un interés flat a TAE?", "Calcula la cuota (importe más intereses flat, dividido entre las cuotas) y busca el tipo que hace que esas cuotas equivalgan al importe recibido; esta calculadora lo hace por ti."),
            ("¿Un 5 % flat es mucho?", "Equivale a una TAE de cerca del 10 % a 3 años, que es un interés alto para un préstamo personal con buen perfil."),
        ],
        "relacionadas": ["tae", "tae-prestamo-comisiones", "coste-efectivo-prestamo-tir", "comparar-prestamos"],
    },
    {
        "slug": "financiar-placas-solares-cuota",
        "titulo": "Financiar placas solares: cuota del préstamo frente al ahorro en la factura",
        "titulo_seo": "¿Compensa financiar las placas solares? Cuota frente a ahorro en la luz",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara la cuota de un préstamo para placas solares con el ahorro en la factura de la luz: cuánto pagas o ganas cada mes y cuándo se recuperan.",
        "palabras": ["financiar placas solares", "prestamo placas solares", "cuota placas solares", "compensa financiar placas solares", "placas solares a plazos", "autoconsumo financiado"],
        "intro": "Pon lo que cuesta la instalación, las ayudas y lo que pagas al contado, las condiciones del préstamo y cuánto calculas ahorrar al año en la luz (te lo dice el instalador o la calculadora de placas solares).",
        "campos": [
            {"id": "p", "etiqueta": "Precio de la instalación", "valor": 6000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "sub", "etiqueta": "Ayudas o subvenciones que recibes", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "e", "etiqueta": "Lo que pagas al contado", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tin", "etiqueta": "Interés del préstamo (TIN)", "valor": 6, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "a", "etiqueta": "Plazo del préstamo", "valor": 7, "paso": 1, "min": 1, "max": 30, "unidad": "años"},
            {"id": "ah", "etiqueta": "Ahorro en la factura el primer año", "valor": 900, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "g", "etiqueta": "Subida anual del precio de la luz", "valor": 2, "paso": "any", "unidad": "%"},
            {"id": "mt", "etiqueta": "Mantenimiento al año", "valor": 50, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vida", "etiqueta": "Años de vida de las placas", "valor": 25, "paso": 1, "min": 1, "max": 40, "unidad": "años"},
        ],
        "calculo": r"""
var p = +v.p, sub = +v.sub, e = +v.e, r = +v.tin / 1200, A = Math.round(+v.a), n = A * 12, ah = +v.ah, g = +v.g / 100, mt = +v.mt, vida = Math.round(+v.vida);
if (!(p > 0)) return "Pon el precio de la instalación.";
if (!(sub >= 0 && e >= 0)) return "Las ayudas y lo que pagas al contado no pueden ser negativos.";
if (!(r >= 0)) return "El interés no puede ser negativo.";
if (!(A >= 1 && vida >= 1)) return "Pon el plazo y los años de vida.";
var cap = Math.max(0, p - sub - e);
var cuota = cap === 0 ? 0 : (r === 0 ? cap / n : cap * r / (1 - Math.pow(1 + r, -n)));
var acum = -e, rec = 0, total = 0;
for (var y = 1; y <= vida; y++) {
  var neto = ah * Math.pow(1 + g, y - 1) - mt - (y <= A ? cuota * 12 : 0);
  acum += neto; total += ah * Math.pow(1 + g, y - 1);
  if (!rec && acum >= 0) rec = y;
}
var mes1 = (ah - mt) / 12 - cuota;
return [["Cuota mensual del préstamo", cuota, "eur"], ["Ahorro mensual en la luz (primer año, menos mantenimiento)", (ah - mt) / 12, "eur"],
        [mes1 >= 0 ? "Te sobra cada mes mientras pagas el préstamo" : "Pones de tu bolsillo cada mes mientras pagas el préstamo", Math.abs(mes1), "eur"],
        ["Importe financiado", cap, "eur"], ["Intereses del préstamo", cuota * n - cap, "eur"],
        ["Año en que el ahorro acumulado supera lo pagado", rec ? rec + "º año" : "No se recupera en la vida de las placas", "texto"],
        ["Ganancia neta en " + vida + " años", acum, "eur0"], ["Ahorro total en la luz en " + vida + " años", total, "eur0"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calcula la cuota del préstamo con el sistema francés (cuota fija) sobre lo que no cubren las ayudas ni lo que pagas al contado:</p>
<code class="formula">importe financiado = precio − ayudas − pago al contado<br>cuota = importe × i ÷ [1 − (1 + i)<sup>−meses</sup>], con i = TIN ÷ 12</code>
<p>Cada año se suma el ahorro en la factura, que sube con el precio de la luz, y se resta el mantenimiento y, mientras dura el préstamo, las cuotas. El año de recuperación es el primero en que lo ahorrado ya supera todo lo pagado, incluido el pago al contado.</p>
<h2>Ejemplo</h2>
<p>Una instalación de 6.000 € financiada entera a un 6 % en 7 años tiene una cuota de <strong>87,65 €</strong> al mes. Si ahorra 900 € al año en la luz (75 € al mes) y el mantenimiento cuesta 50 € al año, durante el préstamo pones unos 16,82 € al mes de tu bolsillo. Al acabar el préstamo todo el ahorro es para ti: con una subida de la luz del 2 % anual, el ahorro acumulado supera lo pagado en el 9º año y en 25 años ganas unos 20.200 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el ahorro mensual cubre la cuota, la instalación se paga sola desde el primer mes. Si no, puedes alargar el plazo (pagarás más intereses) o aportar algo al contado. El ahorro real depende de cuánta energía consumas mientras producen las placas y de lo que te compensen por los excedentes, así que pide al instalador un estudio con tu consumo. Las ayudas y deducciones fiscales cambian según la comunidad y el año: compruébalas en la web oficial de tu comunidad autónoma antes de contar con ellas.</p>
""",
        "faq": [
            ("¿Compensa pedir un préstamo para poner placas solares?", "Compensa si el ahorro en la factura cubre la mayor parte de la cuota y el interés no es muy alto. Con el ejemplo de esta página, durante el préstamo se ponen unos 17 € al mes y después todo es ahorro."),
            ("¿A cuántos años se suelen financiar las placas solares?", "Lo habitual es entre 5 y 10 años. A más plazo, la cuota es más baja pero se pagan más intereses."),
            ("¿Cuántos años duran las placas solares?", "Los paneles suelen tener garantía de producción de 25 años o más; el inversor suele durar menos, unos 10-15 años, y puede que haya que cambiarlo una vez."),
        ],
        "relacionadas": ["coste-placas-solares", "prestamo-personal", "prestamo-reforma-o-ampliar-hipoteca", "tae"],
    },
    {
        "slug": "hipoteca-aportacion-desigual-pareja",
        "titulo": "Porcentaje de propiedad de un piso si cada uno aporta distinto",
        "titulo_seo": "Comprar un piso en pareja aportando distinto: porcentaje de cada uno y compensación",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula qué porcentaje del piso corresponde a cada uno si la entrada y la hipoteca no se pagan a medias, y cuánto compensar para quedar al 50 %.",
        "palabras": ["comprar piso en pareja aportando distinto", "porcentaje propiedad vivienda pareja", "uno pone mas entrada que otro", "hipoteca a medias entrada desigual", "proindiviso porcentaje aportacion", "compensar entrada pareja"],
        "intro": "Pon lo que aporta cada uno al comprar (entrada y gastos), el importe de la hipoteca y qué parte de las cuotas pagará cada uno. Te dice el porcentaje de la vivienda que corresponde a lo que pone cada uno.",
        "campos": [
            {"id": "a", "etiqueta": "Aportación inicial de la persona 1 (entrada y gastos)", "valor": 40000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "b", "etiqueta": "Aportación inicial de la persona 2 (entrada y gastos)", "valor": 10000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "h", "etiqueta": "Importe de la hipoteca", "valor": 200000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pa", "etiqueta": "Parte de la hipoteca que paga la persona 1", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var a = +v.a, b = +v.b, h = +v.h, pa = +v.pa / 100;
if (!(a >= 0 && b >= 0 && h >= 0)) return "Las cantidades no pueden ser negativas.";
if (!(pa >= 0 && pa <= 1)) return "La parte de la hipoteca tiene que estar entre 0 y 100 %.";
var t = a + b + h;
if (!(t > 0)) return "Pon las aportaciones o la hipoteca.";
var A = a + h * pa, B = b + h * (1 - pa), comp = Math.abs(A - B) / 2;
return [["Propiedad de la persona 1", A / t * 100, "pct"], ["Propiedad de la persona 2", B / t * 100, "pct"],
        ["Total que pone la persona 1 (con su parte de hipoteca)", A, "eur"], ["Total que pone la persona 2 (con su parte de hipoteca)", B, "eur"],
        ["Para quedar al 50 %, " + (A >= B ? "la persona 2 compensa a la 1 con" : "la persona 1 compensa a la 2 con"), comp, "eur"],
        ["O bien, " + (A >= B ? "la persona 2" : "la persona 1") + " paga esta parte de la hipoteca para quedar al 50 %", h > 0 ? Math.min(100, Math.max(0, ((t / 2) - (A >= B ? b : a)) / h * 100)) : 0, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo que pone cada uno es su aportación inicial más la parte de la hipoteca que se compromete a pagar. El porcentaje de propiedad que corresponde a cada uno es su parte del total:</p>
<code class="formula">total de cada uno = aportación inicial + hipoteca × parte que paga<br>propiedad = total de cada uno ÷ (aportaciones + hipoteca)<br>compensación para quedar al 50 % = diferencia entre los dos totales ÷ 2</code>
<p>La última línea dice qué parte de la hipoteca tendría que pagar quien ha aportado menos para que, al final, los dos hayan puesto lo mismo.</p>
<h2>Ejemplo</h2>
<p>Si una persona aporta 40.000 € y la otra 10.000 €, y la hipoteca de 200.000 € se paga a medias, la primera pone 140.000 € y la segunda 110.000 €: <strong>56 % y 44 %</strong>. Para quedar al 50 %, la segunda tendría que compensar a la primera con 15.000 €, o pagar el 57,5 % de la hipoteca.</p>
<h2>Cómo interpretarlo</h2>
<p>El porcentaje de cada uno se hace constar en la escritura de compraventa, y es lo que cuenta si un día se vende el piso o la pareja se separa. Si los porcentajes no coinciden con lo que ha puesto cada uno, la diferencia puede considerarse una donación entre ellos, con sus consecuencias fiscales según la comunidad. Por eso conviene hablarlo antes de firmar y preguntar al notario cómo reflejarlo, sobre todo en parejas no casadas o en régimen de separación de bienes. Esta calculadora no sustituye el asesoramiento de un notario o un abogado.</p>
""",
        "faq": [
            ("¿Se puede comprar un piso al 60 % y 40 %?", "Sí. En la escritura se puede poner cualquier porcentaje de propiedad para cada comprador; lo habitual es que refleje lo que aporta cada uno."),
            ("¿Qué pasa si uno pone más entrada y la escritura es al 50 %?", "Quien aportó menos recibe más de lo que puso. Se puede compensar pagando más parte de la hipoteca o dejarlo firmado en un documento privado o ante notario."),
            ("¿El banco tiene en cuenta los porcentajes de propiedad?", "Normalmente no: si los dos firman la hipoteca, los dos responden de toda la deuda ante el banco, sea cual sea su porcentaje del piso."),
        ],
        "relacionadas": ["cuota-hipoteca-segun-sueldo-pareja", "comprar-parte-piso-expareja", "entrada-hipoteca-cuanto-aportar", "ahorro-en-pareja"],
    },
{
        "slug": "amortizar-para-bajar-cuota",
        "titulo": "Cuánto amortizar para que la cuota de la hipoteca baje a una cifra",
        "titulo_seo": "Cuánto tengo que amortizar de la hipoteca para que la cuota baje a lo que quiero",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto dinero tienes que adelantar de tu hipoteca o préstamo para que la cuota mensual baje a la cifra que quieres, sin cambiar el plazo.",
        "palabras": ["cuanto amortizar para bajar cuota", "amortizar hipoteca reducir cuota", "bajar cuota hipoteca", "amortizacion parcial reducir cuota", "cuanto tengo que pagar para bajar la cuota", "nueva cuota tras amortizar"],
        "intro": "Pon lo que te queda por pagar, el tipo de interés, los años que faltan y la cuota a la que quieres bajar. Si tu banco cobra comisión por amortizar, añade el porcentaje que figura en tu contrato.",
        "campos": [
            {"id": "c", "etiqueta": "Capital pendiente", "valor": 150000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "i", "etiqueta": "Tipo de interés anual", "valor": 3, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "a", "etiqueta": "Años que quedan", "valor": 25, "paso": "any", "min": 0.5, "unidad": "años"},
            {"id": "obj", "etiqueta": "Cuota mensual que quieres pagar", "valor": 600, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "com", "etiqueta": "Comisión por amortización anticipada (de tu contrato)", "valor": 0, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var c = +v.c, i = +v.i / 1200, n = Math.round(+v.a * 12), obj = +v.obj, com = +v.com || 0;
if (!(c > 0 && n > 0)) return "Pon el capital pendiente y los años que quedan.";
var fac = i > 0 ? (1 - Math.pow(1 + i, -n)) / i : n;
var cuota = c / fac;
if (!(obj > 0)) return "Pon la cuota que quieres pagar.";
if (obj >= cuota) return "Tu cuota actual ya es de " + cuota.toFixed(2).replace(".", ",") + " €, igual o menor que la que buscas.";
var c2 = obj * fac, am = c - c2, ahorro = (cuota - obj) * n - am, cm = am * com / 100;
return [["Dinero que tienes que amortizar", am, "eur"], ["Cuota actual", cuota, "eur"], ["Nueva cuota", obj, "eur"], ["Capital pendiente después", c2, "eur"],
        ["Intereses que te ahorras", ahorro, "eur"], ["Comisión por amortizar", cm, "eur"], ["Ahorro neto", ahorro - cm, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una hipoteca de cuota fija (sistema francés), la cuota depende del capital pendiente, del interés y de los meses que quedan. Si mantienes el plazo y quieres una cuota concreta, basta con calcular qué capital pendiente corresponde a esa cuota; la diferencia con lo que debes ahora es lo que tienes que amortizar:</p>
<code class="formula">factor = (1 − (1 + i)<sup>−n</sup>) ÷ i, con i = interés anual ÷ 12 y n = meses que quedan<br>cuota actual = capital pendiente ÷ factor<br>capital necesario = cuota deseada × factor<br>a amortizar = capital pendiente − capital necesario</code>
<h2>Ejemplo</h2>
<p>Con 150.000 € pendientes al 3 % y 25 años por delante, la cuota es de 711,32 €. Para bajarla a 600 € tienes que dejar el capital en 126.526 €, es decir, amortizar <strong>23.474 €</strong>. Te ahorras unos 9.921 € de intereses en lo que queda de hipoteca.</p>
<h2>Cómo interpretarlo</h2>
<p>Reducir la cuota da alivio cada mes, pero reducir el plazo ahorra más intereses con el mismo dinero; compara las dos opciones antes de decidir. La comisión por amortizar es la que figura en tu contrato (en muchas hipotecas es un porcentaje pequeño del capital amortizado o no la hay). En una hipoteca variable, el cálculo vale con el tipo actual: la cuota cambiará en cada revisión.</p>
""",
        "faq": [
            ("¿Cuánto tengo que amortizar para bajar la cuota 100 €?", "Depende del interés y del plazo. Con un 3 % y 25 años por delante, cada 100 € menos de cuota requieren amortizar unos 21.089 €."),
            ("¿Es mejor reducir cuota o plazo?", "Reducir plazo ahorra más intereses; reducir cuota te deja más dinero libre cada mes. Si la cuota no te ahoga, reducir plazo suele salir más rentable."),
            ("¿El banco me cobra por amortizar?", "Puede cobrar la comisión por amortización anticipada que diga tu contrato. Mírala en la escritura o en la FEIN de tu hipoteca."),
        ],
        "relacionadas": ["amortizacion-anticipada", "comision-amortizacion-anticipada", "cuanto-me-queda-de-hipoteca", "pagar-mas-cada-mes-hipoteca"],
    },
    {
        "slug": "tae-a-tin",
        "titulo": "Pasar la TAE a TIN",
        "titulo_seo": "Calculadora de TAE a TIN: tipo nominal según la frecuencia de pago",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Convierte una TAE en el TIN equivalente según cada cuánto se pagan o cobran los intereses, y el interés de cada periodo, sin contar comisiones.",
        "palabras": ["tae a tin", "pasar tae a tin", "convertir tae en tin", "tin a partir de la tae", "calcular tin", "tin mensual desde tae", "tipo nominal desde tae"],
        "intro": "Pon la TAE y cada cuánto se liquidan los intereses. Te decimos el TIN que corresponde a esa TAE si no hay comisiones.",
        "campos": [
            {"id": "tae", "etiqueta": "TAE", "valor": 3, "paso": "any", "unidad": "%"},
            {"id": "f", "etiqueta": "Frecuencia de liquidación", "tipo": "opciones", "valor": 12, "opciones": [(12, "Mensual"), (4, "Trimestral"), (2, "Semestral"), (1, "Anual"), (365, "Diaria")]},
        ],
        "calculo": r"""
var tae = +v.tae / 100, f = +v.f;
if (!(tae > -1)) return "Pon una TAE válida.";
var ip = Math.pow(1 + tae, 1 / f) - 1, tin = ip * f;
return [["TIN", tin * 100, "pct"], ["Interés de cada periodo", ip * 100, "pct"], ["Diferencia con la TAE", (tae - tin) * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La TAE incluye el efecto de cobrar o pagar intereses varias veces al año (y, en las ofertas oficiales, también las comisiones). Si quitamos las comisiones, se puede deshacer el cálculo: se saca el interés de cada periodo con la raíz de la TAE y se multiplica por el número de periodos del año:</p>
<code class="formula">interés por periodo = (1 + TAE)<sup>1/f</sup> − 1<br>TIN = interés por periodo × f<br>f = liquidaciones al año (12 si es mensual)</code>
<h2>Ejemplo</h2>
<p>Una TAE del 3 % con liquidación mensual equivale a un interés del 0,2466 % al mes y a un TIN del <strong>2,96 %</strong>. Con liquidación anual, TIN y TAE coinciden.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el TIN que te da esta calculadora es menor que el que pone en la oferta, la diferencia se debe a las comisiones o a otros gastos que la TAE incluye. Para comparar préstamos o cuentas, la TAE es la referencia, porque recoge el coste o el rendimiento total; el TIN es el que se usa para calcular las cuotas o los intereses de cada periodo.</p>
""",
        "faq": [
            ("¿Cómo se pasa de TAE a TIN?", "Saca la raíz de (1 + TAE) con índice igual al número de pagos del año, resta 1 y multiplica por ese número de pagos. La calculadora lo hace por ti."),
            ("¿Por qué el TIN es menor que la TAE?", "Porque la TAE tiene en cuenta que los intereses de cada periodo se acumulan con los siguientes, y además puede incluir comisiones."),
            ("¿Qué TIN corresponde a una TAE del 2 % mensual?", "Un TIN de un 1,98 %."),
        ],
        "relacionadas": ["tae", "interes-equivalente-periodos", "interes-anual-a-mensual", "tae-prestamo-comisiones"],
    },
    {
        "slug": "prestamo-coste-por-euro",
        "titulo": "Cuánto pagas por cada euro prestado",
        "titulo_seo": "Calculadora de cuánto cuesta cada euro prestado según el interés y el plazo",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto devuelves en total por cada euro que te prestan según el TIN, el plazo y la comisión de apertura, y compáralo con otros plazos.",
        "palabras": ["cuanto pago por cada euro prestado", "coste por euro prestado", "cuanto devuelvo de un prestamo", "coste total prestamo por euro", "intereses por cada euro", "cuanto me cuesta pedir prestado"],
        "intro": "Pon el importe, el tipo de interés nominal (TIN), el plazo y la comisión de apertura si la hay. Verás cuánto devuelves por cada euro y cómo cambia con plazos más cortos o más largos.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe del préstamo", "valor": 10000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tin", "etiqueta": "Tipo de interés nominal (TIN)", "valor": 7, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "anios", "etiqueta": "Plazo", "valor": 5, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "com", "etiqueta": "Comisión de apertura", "valor": 0, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var c = +v.imp, a = +v.anios, i = (+v.tin || 0) / 1200, com = (+v.com || 0) / 100;
if (!(c > 0)) return "Pon el importe del préstamo.";
if (!(a > 0) || a > 50) return "Pon un plazo entre 1 mes y 50 años.";
var cuota = function (n) { return i > 0 ? c * i / (1 - Math.pow(1 + i, -n)) : c / n; };
var n = Math.round(a * 12), q = cuota(n), tot = q * n + c * com;
var r = [["Devuelves por cada euro prestado", tot / c, "eur"],
         ["Intereses y comisiones por cada euro", tot / c - 1, "eur"],
         ["Cuota mensual", q, "eur"],
         ["Total que devuelves", tot, "eur"],
         ["Intereses totales", q * n - c, "eur"]];
var otros = [Math.max(1, Math.round(a / 2)), a * 2].filter(function (x) { return x !== a && x <= 50; });
otros.forEach(function (x) { var m = Math.round(x * 12); r.push(["Por cada euro a " + x + (x === 1 ? " año" : " años"), (cuota(m) * m + c * com) / c, "eur"]); });
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cuota se calcula con el sistema francés, el habitual en España, con cuotas mensuales iguales. Después se suma todo lo que pagas (las cuotas y la comisión de apertura) y se divide entre lo que te prestan:</p>
<code class="formula">cuota = C · i ÷ (1 − (1 + i)<sup>−n</sup>), con i = TIN ÷ 12 y n = meses<br>coste por euro = (cuota · n + comisión) ÷ C</code>
<h2>Ejemplo</h2>
<p>Un préstamo de 10.000 € al 7 % a 5 años tiene una cuota de 198,01 €. En total devuelves 11.880,72 €: <strong>1,19 € por cada euro</strong> prestado, es decir, casi 19 céntimos de intereses por euro. A 10 años la cuota baja a 116,11 €, pero devuelves 1,39 € por euro.</p>
<h2>Cómo interpretarlo</h2>
<p>Esta cifra ayuda a ver de un vistazo lo caro que es un préstamo, algo que la cuota mensual esconde. Alargar el plazo baja la cuota pero dispara lo que pagas por cada euro. Para comparar ofertas con comisiones distintas, mira también la TAE, que reparte el coste de las comisiones a lo largo del plazo.</p>
""",
        "faq": [
            ("¿Por qué pago más por cada euro si alargo el plazo?", "Porque los intereses se cobran sobre lo que debes cada mes, y con un plazo largo tardas más en devolver el capital, así que generas intereses durante más tiempo."),
            ("¿Incluye los seguros vinculados?", "No. Si el banco te obliga a contratar un seguro, súmalo aparte: puede subir bastante lo que pagas por cada euro prestado."),
            ("¿Es lo mismo que la TAE?", "No. La TAE es un tipo de interés anual que permite comparar préstamos; el coste por euro dice cuánto devuelves en total por cada euro, y depende mucho del plazo."),
        ],
        "relacionadas": ["prestamo-personal", "coste-total-hipoteca", "tae-prestamo-comisiones", "comparar-prestamos"],
    },
    {
        "slug": "prestamo-aportacion-socios",
        "titulo": "Préstamo de un socio a su empresa: cuota, intereses y calendario",
        "titulo_seo": "Calculadora de préstamo de socio a la sociedad: cuota, intereses y calendario de pagos",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la cuota, los intereses y el calendario anual de un préstamo de un socio a su sociedad, con cuotas iguales o con el capital al vencimiento.",
        "palabras": ["prestamo socio empresa", "prestamo socio sociedad", "calendario prestamo socio", "intereses prestamo socio", "prestamo participativo socio", "cuadro amortizacion prestamo socio", "prestar dinero a mi empresa"],
        "intro": "Pon lo que presta el socio, el tipo de interés pactado, el plazo y cómo se devuelve. Verás la cuota mensual y un resumen de cada año con los intereses, el capital devuelto y lo que queda pendiente.",
        "campos": [
            {"id": "imp", "etiqueta": "Importe que presta el socio", "valor": 30000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tin", "etiqueta": "Tipo de interés anual pactado", "valor": 4, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "anios", "etiqueta": "Plazo", "valor": 3, "paso": 1, "min": 1, "max": 30, "unidad": "años"},
            {"id": "sis", "etiqueta": "Cómo se devuelve", "tipo": "opciones", "valor": "fr",
             "opciones": [("fr", "Cuotas mensuales iguales (sistema francés)"), ("ve", "Intereses cada mes y el capital al final")]},
        ],
        "calculo": r"""
var c = +v.imp, i = (+v.tin || 0) / 1200, a = Math.round(+v.anios), n = a * 12;
if (!(c > 0)) return "Pon el importe que presta el socio.";
if (!(a >= 1 && a <= 30)) return "Pon un plazo de 1 a 30 años.";
var f = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €"; };
var q = v.sis === "ve" ? c * i : (i > 0 ? c * i / (1 - Math.pow(1 + i, -n)) : c / n);
var pend = c, totInt = 0, filas = [];
for (var y = 1; y <= a; y++) {
  var ia = 0, ka = 0;
  for (var m = 1; m <= 12; m++) {
    var im = pend * i, k = v.sis === "ve" ? (y === a && m === 12 ? pend : 0) : q - im;
    ia += im; ka += k; pend -= k;
  }
  if (Math.abs(pend) < 0.005) pend = 0;
  totInt += ia;
  filas.push(["Año " + y, "intereses " + f(ia) + " · capital " + f(ka) + " · pendiente " + f(pend), "texto"]);
}
var r = [[v.sis === "ve" ? "Intereses que paga la empresa cada mes" : "Cuota mensual", q, "eur"],
         ["Intereses totales que cobra el socio", totInt, "eur"],
         ["Total que devuelve la empresa", c + totInt, "eur"]];
if (v.sis === "ve") r.push(["Pago final (último mes, con los intereses)", c + q, "eur"]);
return r.concat(filas);
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un socio puede prestar dinero a su sociedad en lugar de ampliar capital. Con cuotas iguales (sistema francés), cada mes la empresa paga intereses sobre lo que debe y devuelve una parte del capital. Si se pacta devolver el capital al final, la empresa solo paga intereses cada mes y el último mes devuelve todo el importe:</p>
<code class="formula">cuota (sistema francés) = C · i ÷ (1 − (1 + i)<sup>−n</sup>), con i = tipo anual ÷ 12<br>intereses mensuales (capital al final) = C · i</code>
<h2>Ejemplo</h2>
<p>Un socio presta 30.000 € a su sociedad al 4 % a 3 años. Con cuotas iguales, la empresa paga <strong>885,72 € al mes</strong> y en total 1.885,90 € de intereses. Si se pacta devolver el capital al final, paga 100 € de intereses al mes y 30.100 € el último mes: 3.600 € de intereses en total.</p>
<h2>Cómo interpretarlo</h2>
<p>Pon el préstamo por escrito, con el importe, el tipo, el plazo y el calendario, para que conste en la contabilidad y no se confunda con una aportación de capital. Si el socio y la sociedad son partes vinculadas, Hacienda considera que el interés pactado es el que acordarían dos partes independientes (el valor de mercado) y puede corregirlo si no lo es, según el capítulo de operaciones vinculadas del Manual práctico de Sociedades 2025 de la Agencia Tributaria. Los intereses que cobra el socio tributan en su IRPF como rendimientos del capital mobiliario; consulta a tu asesor el tratamiento de tu caso.</p>
""",
        "faq": [
            ("¿Puede un socio prestar dinero a su empresa sin intereses?", "Se puede pactar, pero si son partes vinculadas Hacienda puede considerar que el préstamo debía tener el interés de mercado y ajustarlo. Consulta a un asesor antes de firmarlo."),
            ("¿Qué es mejor, prestar o ampliar capital?", "El préstamo se recupera según el calendario y genera intereses que la empresa puede deducir; la ampliación de capital es más permanente y no obliga a devolver nada. Depende de para qué necesite el dinero la empresa."),
            ("¿Qué pasa si la empresa no puede pagar a tiempo?", "Se puede firmar una novación con un plazo nuevo. Recalcula el calendario con el capital pendiente y el plazo que quede."),
        ],
        "relacionadas": ["prestamo-familiar", "cuadro-amortizacion-prestamo", "prestamo-americano", "intereses-prestamo-por-dias"],
    },
    {
        "slug": "coste-financiar-movil-plazos",
        "titulo": "Comprar el móvil a plazos o al contado: cuánto pagas de más",
        "titulo_seo": "Calculadora de móvil a plazos con la operadora: sobrecoste y TAE frente a pagarlo al contado",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara el precio al contado de un móvil con lo que pagas a plazos con la operadora o la tienda: sobrecoste total, porcentaje y TAE que equivale.",
        "palabras": ["movil a plazos", "comprar movil a plazos o al contado", "financiar movil operadora", "cuanto pago de mas movil a plazos", "tae movil a plazos", "movil financiado coste"],
        "intro": "Pon el precio al contado del móvil (por ejemplo, el de la tienda oficial), la entrada que pagas, la cuota mensual y el número de meses. Si te cobran algo al principio por financiarlo, ponlo en la comisión.",
        "campos": [
            {"id": "pc", "etiqueta": "Precio al contado", "valor": 900, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ent", "etiqueta": "Entrada o pago inicial", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "cuota", "etiqueta": "Cuota mensual", "valor": 40, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "n", "etiqueta": "Número de cuotas", "valor": 24, "paso": 1, "min": 1, "unidad": "meses"},
            {"id": "com", "etiqueta": "Comisión o gastos de la financiación", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var pc = +v.pc, e = +v.ent || 0, q = +v.cuota, n = Math.round(+v.n), com = +v.com || 0;
if (!(pc > 0)) return "Pon el precio al contado del móvil.";
if (!(q > 0) || !(n >= 1)) return "Pon la cuota mensual y el número de cuotas.";
var tot = e + com + q * n, dif = tot - pc, fin = pc - e - com;
var r = [["Pagas de más a plazos", dif, "eur"],
         ["Total a plazos", tot, "eur"],
         ["Sobrecoste sobre el precio al contado", dif / pc * 100, "pct"]];
if (!(fin > 0)) { r.push(["Aviso", "Lo que pagas al principio cubre todo el precio: no hay financiación", "texto"]); return r; }
if (q * n <= fin) { r.push(["TAE equivalente", 0, "pct"]); r.push(["Lectura", "La financiación no te cuesta intereses: puede compensar si no te ata a una permanencia", "texto"]); return r; }
var lo = 0, hi = 1;
for (var k = 0; k < 200; k++) { var mid = (lo + hi) / 2, va = q * (1 - Math.pow(1 + mid, -n)) / mid; if (va > fin) lo = mid; else hi = mid; }
var im = (lo + hi) / 2;
r.push(["TAE equivalente", (Math.pow(1 + im, 12) - 1) * 100, "pct"]);
r.push(["Lectura", "Pagar al contado te ahorra " + dif.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las operadoras y las tiendas suelen anunciar el móvil a plazos «sin intereses», pero muchas veces el total de las cuotas es más alto que el precio al contado en otra tienda. La calculadora suma todo lo que pagas a plazos y lo compara con el precio al contado. Después busca el tipo de interés mensual que iguala lo financiado con las cuotas y lo pasa a TAE:</p>
<code class="formula">total a plazos = entrada + comisión + cuota × meses<br>precio al contado − entrada − comisión = cuota · (1 − (1 + i)<sup>−n</sup>) ÷ i<br>TAE = (1 + i)<sup>12</sup> − 1</code>
<h2>Ejemplo</h2>
<p>Un móvil que cuesta 900 € al contado y se paga en 24 cuotas de 40 €, sin entrada, sale por 960 €: <strong>60 € más</strong>, un 6,67 % de sobrecoste. Eso equivale a una TAE del 6,46 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el total a plazos es igual al precio al contado, la financiación no te cuesta nada y puede interesarte para repartir el gasto. Fíjate también en las condiciones: muchas ofertas te obligan a mantener la tarifa durante todo el plazo, y si la cambias o te vas, tienes que pagar de golpe lo que queda. Compara siempre con el precio al contado más bajo que encuentres del mismo modelo.</p>
""",
        "faq": [
            ("¿Es verdad que el móvil a plazos no tiene intereses?", "A veces sí: si las cuotas suman lo mismo que el precio al contado, no pagas intereses. Pero si el precio de referencia es más alto que en otras tiendas, el sobrecoste está escondido en el precio."),
            ("¿Qué pasa si me cambio de operadora antes de terminar de pagar?", "Normalmente tienes que pagar de una vez las cuotas pendientes del móvil, y a veces una penalización por la permanencia de la tarifa. Mira las condiciones del contrato."),
            ("¿Qué precio al contado pongo?", "El más bajo que encuentres del mismo modelo y capacidad, por ejemplo en la tienda oficial del fabricante o en una gran tienda. Así sabrás lo que te cuesta de verdad financiarlo."),
        ],
        "relacionadas": ["financiacion-sin-intereses-tae", "financiar-compra-a-plazos", "compra-ahora-paga-despues", "precio-por-gb-tarifa-movil"],
    },
    {
        "slug": "tabla-amortizacion-hipoteca-variable",
        "titulo": "Cuadro de amortización de una hipoteca variable con un euríbor distinto cada año",
        "titulo_seo": "Tabla de amortización de hipoteca variable: cuota, intereses y capital pendiente año a año con el euríbor que elijas",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula año a año la cuota, los intereses y el capital pendiente de una hipoteca variable que se revisa cada año con el euríbor que tú pongas.",
        "palabras": ["cuadro amortizacion hipoteca variable", "tabla amortizacion euribor", "simulador hipoteca variable año a año", "hipoteca variable revision anual", "cuota hipoteca euribor cada año", "amortizacion hipoteca variable excel"],
        "intro": "Pon el capital pendiente, los años que quedan, el diferencial y el euríbor que esperas para cada año, separado por punto y coma. El último valor se mantiene para el resto de años. La revisión es anual.",
        "campos": [
            {"id": "cap", "etiqueta": "Capital pendiente", "valor": 150000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "anios", "etiqueta": "Años que quedan", "valor": 25, "paso": 1, "min": 1, "max": 40, "unidad": "años"},
            {"id": "dif", "etiqueta": "Diferencial sobre el euríbor", "valor": 0.9, "paso": "any", "unidad": "puntos"},
            {"id": "eur", "etiqueta": "Euríbor de cada año (%), separados por punto y coma", "tipo": "texto", "valor": "2,5; 2,2; 2", "ejemplo": "Por ejemplo: 2,5; 2,2; 2"},
        ],
        "calculo": r"""
var c = +v.cap, a = Math.round(+v.anios), d = +v.dif || 0;
if (!(c > 0)) return "Pon el capital pendiente de la hipoteca.";
if (!(a >= 1 && a <= 40)) return "Pon entre 1 y 40 años.";
var lista = String(v.eur || "").split(";").map(function (x) { return parseFloat(x.trim().replace(",", ".")); }).filter(function (x) { return isFinite(x); });
if (!lista.length) return "Pon al menos un valor del euríbor, por ejemplo 2,5.";
var f = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €"; };
var pend = c, totInt = 0, filas = [], cuotas = [];
for (var y = 1; y <= a; y++) {
  var tipo = Math.max(0, lista[Math.min(y, lista.length) - 1] + d), i = tipo / 1200, n = (a - y + 1) * 12;
  var q = i > 0 ? pend * i / (1 - Math.pow(1 + i, -n)) : pend / n, ia = 0;
  for (var m = 0; m < 12; m++) { var im = pend * i; ia += im; pend -= q - im; }
  if (pend < 0.005) pend = 0;
  totInt += ia; cuotas.push(q);
  filas.push(["Año " + y + " (" + tipo.toLocaleString("es-ES", { maximumFractionDigits: 3 }) + " %)", "cuota " + f(q) + " · intereses " + f(ia) + " · pendiente " + f(pend), "texto"]);
}
return [["Cuota del primer año", cuotas[0], "eur"],
        ["Intereses totales", totInt, "eur"],
        ["Total que pagas", c + totInt, "eur"],
        ["Cuota más alta", Math.max.apply(null, cuotas), "eur"],
        ["Cuota más baja", Math.min.apply(null, cuotas), "eur"]].concat(filas);
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una hipoteca variable, el banco revisa el tipo de interés cada cierto tiempo (normalmente cada año) sumando el diferencial al último euríbor publicado. En cada revisión, la cuota se calcula de nuevo con el sistema francés sobre el capital que queda y los meses que faltan:</p>
<code class="formula">tipo del año = euríbor + diferencial<br>cuota = capital pendiente · i ÷ (1 − (1 + i)<sup>−n</sup>), con i = tipo ÷ 12 y n = meses que faltan</code>
<p>Si el euríbor más el diferencial queda por debajo de cero, la calculadora usa un tipo del 0 %.</p>
<h2>Ejemplo</h2>
<p>Con 150.000 € pendientes a 25 años, un diferencial de 0,9 puntos y un euríbor del 2,5 % el primer año, el tipo es del 3,4 % y la cuota, de <strong>742,91 €</strong>. Si el euríbor baja al 2,2 % el segundo año (tipo del 3,1 %), la cuota baja a 719,94 €, y con el 2 % a partir del tercero (tipo del 2,9 %), a 705,39 €. En total pagarías unos 62.243 € de intereses.</p>
<h2>Cómo interpretarlo</h2>
<p>Nadie sabe cuál será el euríbor dentro de unos años, así que prueba varios escenarios: uno parecido al actual, uno con subidas y otro con bajadas. Así sabrás qué cuota podrías llegar a pagar. Si tu hipoteca se revisa cada seis meses, el resultado es una aproximación. Consulta el euríbor publicado en la web del Banco de España.</p>
""",
        "faq": [
            ("¿Qué euríbor se usa en cada revisión?", "Normalmente el euríbor a un año publicado uno o dos meses antes de la fecha de revisión, según diga tu escritura. El Banco de España publica el valor oficial cada mes."),
            ("¿Por qué la cuota cambia aunque el euríbor sea el mismo?", "Si el tipo es igual, la cuota no cambia. Si ves pequeñas diferencias, es por el redondeo o porque tu banco revisa cada seis meses."),
            ("¿Puedo poner un euríbor negativo?", "Sí, pon el valor con el signo menos. Si con el diferencial el tipo sale negativo, se usa el 0 %, porque el banco no te paga intereses."),
        ],
        "relacionadas": ["hipoteca-variable-escenarios-euribor", "euribor-revision-hipoteca", "cuadro-amortizacion-prestamo", "hipoteca-fija-vs-variable"],
    },
    {
        "slug": "hipoteca-ahorro-acortar-plazo",
        "titulo": "Cuánto ahorras por cada año que acortas la hipoteca",
        "titulo_seo": "Acortar el plazo de la hipoteca: intereses que ahorras por cada año y cuánto sube la cuota",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuántos intereses te ahorras por cada año que acortas el plazo de tu hipoteca y cuánto sube la cuota, de 1 a 5 años menos o los que elijas.",
        "palabras": ["acortar plazo hipoteca", "cuanto ahorro acortando hipoteca", "reducir años hipoteca", "ahorro intereses reducir plazo", "hipoteca un año menos", "cuota si acorto la hipoteca"],
        "intro": "Pon lo que te queda por pagar de la hipoteca, los años que faltan y el tipo de interés. Verás cuánto sube la cuota y cuántos intereses te ahorras si la terminas antes.",
        "campos": [
            {"id": "c", "etiqueta": "Capital pendiente", "valor": 150000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "n", "etiqueta": "Años que faltan", "valor": 25, "paso": 1, "min": 2},
            {"id": "i", "etiqueta": "Tipo de interés (TIN)", "valor": 3, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "k", "etiqueta": "Años que quieres acortar", "valor": 5, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var C = +v.c, n = Math.round(+v.n), i = +v.i, k = Math.round(+v.k);
if (!(C > 0 && n >= 2 && i >= 0)) return "Pon el capital, los años que faltan (2 o más) y el interés.";
if (!(k >= 1 && k < n)) return "Los años que acortas tienen que ser al menos 1 y menos que los que faltan.";
var r = i / 1200;
function cuota(m) { return r === 0 ? C / m : C * r / (1 - Math.pow(1 + r, -m)); }
var q0 = cuota(n * 12), I0 = q0 * n * 12 - C;
var q1 = cuota((n - k) * 12), I1 = q1 * (n - k) * 12 - C;
var e = function (x) { return Math.round(x).toLocaleString("es-ES") + " €"; };
var tabla = [];
for (var a = 1; a <= Math.min(5, n - 1); a++) {
  var q = cuota((n - a) * 12);
  tabla.push(a + (a === 1 ? " año" : " años") + " menos: +" + e(q - q0) + "/mes, ahorras " + e(I0 - (q * (n - a) * 12 - C)));
}
return [["Cuota actual", q0, "eur"], ["Cuota acortando " + k + (k === 1 ? " año" : " años"), q1, "eur"],
        ["Subida de la cuota al mes", q1 - q0, "eur"], ["Intereses que te ahorras", I0 - I1, "eur"],
        ["Ahorro medio por cada año acortado", (I0 - I1) / k, "eur"], ["Intereses que pagarías sin cambiar nada", I0, "eur"],
        ["De 1 a 5 años menos", tabla.join(" · "), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con el sistema francés, la cuota de una hipoteca depende del capital pendiente, del interés mensual y del número de cuotas que quedan. Al quitar años, la cuota sube pero se pagan intereses durante menos tiempo:</p>
<code class="formula">cuota = C × r ÷ (1 − (1 + r)<sup>−n</sup>), con r = TIN ÷ 12 y n = meses que quedan<br>intereses = cuota × n − C<br>ahorro = intereses con el plazo actual − intereses con el plazo más corto</code>
<h2>Ejemplo</h2>
<p>Con 150.000 € pendientes a 25 años al 3 %, la cuota es de 711,32 € y pagarías 63.396 € de intereses. Si la terminas en 20 años, la cuota sube a 831,90 € (120,58 € más al mes) y los intereses bajan a 49.656 €: te ahorras <strong>13.740 €</strong>, unos 2.748 € por cada año que acortas.</p>
<h2>Cómo interpretarlo</h2>
<p>Los primeros años que quitas son los que más ahorran por cada euro de subida de cuota. Antes de acortar, comprueba que la nueva cuota no pasa del 30-35 % de tus ingresos y que te queda un colchón para imprevistos. Puedes acortar el plazo con una amortización anticipada (el banco puede cobrar la comisión que marque tu contrato) o pidiendo una novación. En una hipoteca variable el cálculo vale para el tipo actual.</p>
""",
        "faq": [
            ("¿Compensa acortar el plazo de la hipoteca?", "Si puedes permitirte la cuota más alta, sí: se pagan muchos menos intereses. Pero no te quedes sin ahorros de emergencia por hacerlo."),
            ("¿Es mejor reducir plazo o cuota al amortizar?", "Reducir plazo ahorra más intereses; reducir cuota te deja más dinero libre cada mes. Con el mismo dinero amortizado, reducir plazo siempre ahorra más."),
            ("¿Cuánto sube la cuota por cada año que quito?", "Depende del interés y de los años que queden. Con 150.000 € al 3 % a 25 años, quitar un año sube la cuota unos 20 € al mes."),
        ],
        "relacionadas": ["cuota-hipoteca-por-plazo", "amortizacion-anticipada", "ampliar-plazo-hipoteca", "pagar-mas-cada-mes-hipoteca"],
    },
    {
        "slug": "hipoteca-diferencial-ahorro",
        "titulo": "Ahorro al bajar el diferencial de la hipoteca",
        "titulo_seo": "Calculadora: cuánto ahorras si te bajan el diferencial de la hipoteca variable",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula cuánto baja la cuota y cuántos intereses te ahorras si el banco te rebaja el diferencial de la hipoteca variable sobre el euríbor.",
        "palabras": ["bajar diferencial hipoteca", "rebajar diferencial hipoteca", "ahorro diferencial hipoteca", "diferencial euribor", "negociar diferencial hipoteca", "cuanto ahorro bajando diferencial"],
        "intro": "Pon lo que te queda por pagar, los años que faltan, el euríbor que te aplican y el diferencial actual y el nuevo. El cálculo supone que el euríbor no cambia.",
        "campos": [
            {"id": "c", "etiqueta": "Capital pendiente", "valor": 150000, "paso": 1000, "min": 0, "unidad": "€"},
            {"id": "a", "etiqueta": "Años que quedan", "valor": 20, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "eur", "etiqueta": "Euríbor aplicado", "valor": 2.2, "paso": 0.01, "unidad": "%"},
            {"id": "d1", "etiqueta": "Diferencial actual", "valor": 1, "paso": 0.01, "min": 0, "unidad": "%"},
            {"id": "d2", "etiqueta": "Diferencial nuevo", "valor": 0.6, "paso": 0.01, "min": 0, "unidad": "%"},
            {"id": "g", "etiqueta": "Gastos del cambio (novación, comisión…)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var c = +v.c, n = Math.round(v.a * 12), g = +v.g || 0;
if (!(c > 0 && n > 0)) return "Pon el capital pendiente y los años que quedan.";
function cuota(t) { var i = t / 1200; return i === 0 ? c / n : c * i / (1 - Math.pow(1 + i, -n)); }
var t1 = +v.eur + +v.d1, t2 = +v.eur + +v.d2;
if (t1 < 0) t1 = 0; if (t2 < 0) t2 = 0;
var q1 = cuota(t1), q2 = cuota(t2), ah = (q1 - q2) * n;
var res = [["Ahorro en la cuota mensual", q1 - q2, "eur"], ["Intereses que te ahorras en total", ah, "eur"],
           ["Cuota actual", q1, "eur"], ["Cuota con el nuevo diferencial", q2, "eur"]];
if (g > 0) res.push(["Ahorro neto descontando los gastos", ah - g, "eur"], ["Meses para recuperar los gastos", q1 > q2 ? g / (q1 - q2) : 0, "meses"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una hipoteca variable el tipo de interés es el euríbor más un diferencial fijo. Si el banco baja el diferencial, baja el tipo y con él la cuota. La calculadora halla la cuota con el sistema francés, con el tipo actual y con el nuevo, para el capital y los meses que quedan:</p>
<code class="formula">cuota = C × i ÷ (1 − (1 + i)⁻ⁿ), con i = (euríbor + diferencial) ÷ 12 ÷ 100<br>ahorro total = (cuota actual − cuota nueva) × n</code>
<p>Se supone que el euríbor se queda igual durante toda la hipoteca, porque nadie sabe cómo irá. Si sube o baja, cambia el ahorro en euros, pero la rebaja del diferencial siempre juega a tu favor.</p>
<h2>Ejemplo</h2>
<p>Con 150.000 € pendientes a 20 años, euríbor del 2,2 % y un diferencial que baja del 1 % al 0,6 %, el tipo pasa del 3,2 % al 2,8 %. La cuota baja de 846,99 € a 816,96 €: unos <strong>30 € al mes</strong> y unos <strong>7.200 € en total</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>A veces el banco pide algo a cambio, como contratar seguros o domiciliar la nómina, o cobra la novación. Pon esos gastos para ver el ahorro neto, y suma el coste anual de los productos que te pidan. Si otro banco te ofrece mejores condiciones, compara también con una subrogación.</p>
""",
        "faq": [
            ("¿Cuánto ahorro por cada 0,1 % de diferencial?", "Depende del capital y el plazo. Con 150.000 € a 20 años, cada 0,1 % menos son unos 7-8 € al mes y unos 1.800 € en total."),
            ("¿Puedo pedir al banco que me baje el diferencial?", "Sí, se puede negociar, sobre todo si tienes una oferta de otro banco. El cambio se formaliza con una novación."),
            ("¿Y si el euríbor cambia?", "El ahorro en euros cambia un poco, porque la cuota se recalcula en cada revisión, pero la rebaja del diferencial sigue ahorrándote dinero."),
        ],
        "relacionadas": ["novacion-hipoteca-ahorro", "euribor-revision-hipoteca", "cambiar-hipoteca-de-banco", "hipoteca-bonificada-compensa"],
    },
    {
        "slug": "coste-mensual-vivienda-propiedad",
        "titulo": "Cuánto cuesta al mes tener una casa en propiedad",
        "titulo_seo": "Coste mensual de tener la casa en propiedad: hipoteca, IBI, comunidad, seguros y mantenimiento",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Suma la cuota de la hipoteca, el IBI, la comunidad, los seguros y el mantenimiento para saber cuánto te cuesta de verdad al mes tu vivienda en propiedad.",
        "palabras": ["cuanto cuesta tener una casa en propiedad", "gastos fijos vivienda propiedad", "gastos de tener un piso al mes", "coste real vivienda hipoteca ibi comunidad", "gastos de mantenimiento de una casa", "cuanto cuesta mantener un piso"],
        "intro": "La cuota de la hipoteca no es lo único que pagas por tu casa. Pon tus recibos y verás el coste real al mes y al año. Si ya no tienes hipoteca, deja la cuota en 0.",
        "campos": [
            {"id": "cuota", "etiqueta": "Cuota mensual de la hipoteca", "valor": 700, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "ibi", "etiqueta": "IBI (recibo anual)", "valor": 400, "paso": "any", "min": 0, "unidad": "€/año"},
            {"id": "com", "etiqueta": "Cuota de la comunidad de vecinos", "valor": 60, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "sh", "etiqueta": "Seguro de hogar", "valor": 250, "paso": "any", "min": 0, "unidad": "€/año"},
            {"id": "sv", "etiqueta": "Seguro de vida vinculado a la hipoteca", "valor": 200, "paso": "any", "min": 0, "unidad": "€/año"},
            {"id": "tasas", "etiqueta": "Tasa de basuras y otros recibos municipales", "valor": 80, "paso": "any", "min": 0, "unidad": "€/año"},
            {"id": "valor", "etiqueta": "Valor aproximado de la vivienda", "valor": 200000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mant", "etiqueta": "Reserva para mantenimiento y reparaciones", "valor": 1, "paso": "any", "min": 0, "unidad": "% del valor al año",
             "ayuda": "Una referencia habitual es apartar entre el 0,5 % y el 1 % del valor de la casa al año para averías, pintura y reformas pequeñas. En casas antiguas o unifamiliares, más."},
        ],
        "calculo": r"""
var c = +v.cuota, ibi = +v.ibi, com = +v.com, sh = +v.sh, sv = +v.sv, ta = +v.tasas, val = +v.valor, m = +v.mant;
if (!(c >= 0 && ibi >= 0 && com >= 0 && sh >= 0 && sv >= 0 && ta >= 0 && val >= 0 && m >= 0)) return "Ningún importe puede ser negativo.";
var mantA = val * m / 100;
var otrosA = ibi + com * 12 + sh + sv + ta + mantA;
var totalA = c * 12 + otrosA;
if (!(totalA > 0)) return "Pon al menos un gasto.";
return [["Coste real al mes", totalA / 12, "eur"], ["Coste al año", totalA, "eur"],
        ["Gastos aparte de la hipoteca, al mes", otrosA / 12, "eur"],
        ["Reserva de mantenimiento al mes", mantA / 12, "eur"],
        ["Parte del coste que es la cuota de la hipoteca", c * 12 / totalA * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se pasan todos los gastos a euros al año, se suman y se dividen entre 12:</p>
<code class="formula">coste al año = cuota × 12 + IBI + comunidad × 12 + seguros + tasas + valor × % de mantenimiento<br>coste al mes = coste al año ÷ 12</code>
<p>El mantenimiento no es un recibo, sino una reserva: lo que conviene apartar cada mes para cuando se rompa la caldera, haya que pintar o la comunidad apruebe una derrama.</p>
<h2>Ejemplo</h2>
<p>Con una cuota de 700 €, IBI de 400 €, comunidad de 60 € al mes, seguros de 250 € y 200 €, 80 € de tasas y una reserva del 1 % sobre 200.000 €: 8.400 + 400 + 720 + 250 + 200 + 80 + 2.000 = 12.050 € al año, <strong>unos 1.004 € al mes</strong>. Es decir, unos 304 € al mes además de la hipoteca.</p>
<h2>Cómo interpretarlo</h2>
<p>Este es el número que tienes que comparar con un alquiler, no la cuota sola. Recuerda que una parte de la cuota es capital que amortizas, es decir, ahorro que se queda en la casa, mientras que los intereses, los impuestos, los seguros y el mantenimiento son gasto. Los suministros (luz, agua, gas, internet) no están incluidos porque los pagas igual seas propietario o inquilino.</p>
""",
        "faq": [
            ("¿Qué gastos tiene una casa en propiedad además de la hipoteca?", "El IBI, la comunidad de vecinos, el seguro de hogar, el seguro de vida si va con la hipoteca, la tasa de basuras y el mantenimiento y las reparaciones."),
            ("¿Cuánto hay que apartar para mantenimiento de una vivienda?", "Una referencia habitual es entre el 0,5 % y el 1 % del valor de la casa al año, algo más en casas antiguas o unifamiliares."),
            ("¿Sale más barato tener casa que alquilar?", "Depende: compara el coste real de esta calculadora, sin contar el capital que amortizas, con el alquiler de una vivienda parecida."),
        ],
        "relacionadas": ["cuota-real-hipoteca-con-seguros", "alquilar-o-comprar", "hipoteca-o-alquiler-cuota", "ratio-endeudamiento"],
    },
    {
        "slug": "hipoteca-primera-cuota-intereses",
        "titulo": "Primera cuota de la hipoteca: cuánto pagarás según el día de la firma",
        "titulo_seo": "Primera cuota de la hipoteca: intereses de los días entre la firma y el primer pago",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula la primera cuota de tu hipoteca o préstamo según los días entre la firma y el primer pago, y cuánto cambia frente a una cuota normal.",
        "palabras": ["primera cuota hipoteca", "primera cuota hipoteca mas alta", "intereses primer mes hipoteca", "periodo irregular primera cuota", "dias entre firma y primera cuota", "por que la primera cuota es mas cara"],
        "intro": "La primera cuota casi nunca es igual que las demás: paga los intereses de los días reales que pasan desde la firma. Pon las fechas de tu escritura o de la FEIN.",
        "campos": [
            {"id": "cap", "etiqueta": "Importe de la hipoteca o del préstamo", "valor": 150000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tin", "etiqueta": "Tipo de interés anual (TIN)", "valor": 3, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "anios", "etiqueta": "Plazo", "valor": 25, "paso": 1, "min": 1, "unidad": "años"},
            {"id": "firma", "etiqueta": "Fecha de la firma", "tipo": "fecha", "valor": "2026-01-15"},
            {"id": "pago", "etiqueta": "Fecha de la primera cuota", "tipo": "fecha", "valor": "2026-03-01"},
            {"id": "base", "etiqueta": "Base de cálculo de los intereses", "tipo": "opciones", "valor": "360",
             "opciones": [("360", "Año de 360 días (la más habitual)"), ("365", "Año de 365 días")],
             "ayuda": "La base la indica tu escritura o la FEIN. Con base 360, el banco cobra un poco más de intereses por cada día."},
        ],
        "calculo": r"""
function d(s) { var p = String(s).split("-"); return Date.UTC(+p[0], +p[1] - 1, +p[2]); }
var C = +v.cap, t = +v.tin / 100, n = Math.round(+v.anios * 12), B = +v.base || 360;
if (!(C > 0)) return "Pon el importe de la hipoteca.";
if (!(t >= 0)) return "El interés no puede ser negativo.";
if (!(n >= 1)) return "Pon el plazo en años.";
var a = d(v.firma), b = d(v.pago);
if (!isFinite(a) || !isFinite(b)) return "Pon las dos fechas.";
var dias = Math.round((b - a) / 86400000);
if (dias <= 0) return "La primera cuota tiene que ser posterior a la firma.";
if (dias > 200) return "Entre la firma y la primera cuota hay más de 200 días: revisa las fechas.";
var i = t / 12;
var cuota = i === 0 ? C / n : C * i / (1 - Math.pow(1 + i, -n));
var capital = cuota - C * i;
var intP = C * t * dias / B;
var primera = capital + intP;
return [["Primera cuota estimada", primera, "eur"], ["Cuota normal del resto de meses", cuota, "eur"],
        ["Diferencia con una cuota normal", primera - cuota, "eur"], ["Días del primer periodo", dias, "int"],
        ["Intereses del primer periodo", intP, "eur"], ["Capital que amortizas en la primera cuota", capital, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con el sistema francés, cada cuota normal paga los intereses de un mes y una parte de capital. En la primera, el banco cobra los intereses de los días que han pasado de verdad desde la firma:</p>
<code class="formula">intereses del primer periodo = importe × TIN × días ÷ base (360 o 365)<br>primera cuota ≈ capital de una cuota normal + intereses del primer periodo</code>
<p>Es la forma más habitual de ajustar este «periodo irregular», pero cada banco lo puede hacer a su manera (algunos cobran los días sueltos aparte, al firmar o en el primer recibo). Tu FEIN y tu escritura dicen cómo lo hace el tuyo.</p>
<h2>Ejemplo</h2>
<p>Una hipoteca de 150.000 € al 3 % a 25 años tiene una cuota normal de 711,32 €, de la que 375 € son intereses y 336,32 € capital. Si se firma el 15 de enero y la primera cuota es el 1 de marzo, pasan 45 días: 150.000 × 0,03 × 45 ÷ 360 = 562,50 € de intereses. La primera cuota será de unos <strong>898,82 €</strong>, 187,50 € más que las demás.</p>
<h2>Cómo interpretarlo</h2>
<p>Si firmas justo después del día de pago, el primer periodo es casi de dos meses y la primera cuota sale bastante más alta; si firmas pocos días antes, puede ser más baja que una normal. No pagas más en total: solo pagas los intereses de los días que has tenido el dinero.</p>
""",
        "faq": [
            ("¿Por qué la primera cuota de la hipoteca es más alta?", "Porque paga los intereses de todos los días desde la firma hasta el primer recibo, que suelen ser más de un mes."),
            ("¿Puede la primera cuota ser más baja?", "Sí, si entre la firma y el primer pago pasan menos de 30 días."),
            ("¿Qué es la base 360?", "Una forma de calcular los intereses diarios dividiendo el interés anual entre 360 días en vez de 365, lo que da algo más de intereses por día. Lo indica tu escritura."),
        ],
        "relacionadas": ["hipoteca", "intereses-prestamo-por-dias", "cuadro-amortizacion-prestamo", "gastos-constitucion-hipoteca"],
    },
    {
        "slug": "prestamo-comision-apertura-financiada",
        "titulo": "¿Pagar la comisión de apertura aparte o financiarla en el préstamo?",
        "titulo_seo": "Comisión de apertura financiada o pagada aparte: cuánto te cuesta de más",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara la cuota y el coste total de un préstamo pagando la comisión de apertura al contado o sumándola al capital, y cuántos intereses pagas por financiarla.",
        "palabras": ["comision de apertura financiada", "financiar comision de apertura", "comision de apertura incluida en el prestamo", "cuanto cuesta la comision de apertura", "comision apertura prestamo personal"],
        "intro": "Muchos bancos te dejan sumar la comisión de apertura al préstamo en vez de pagarla al firmar. Pon el dinero que necesitas y verás cuánto cuesta esa comodidad.",
        "campos": [
            {"id": "imp", "etiqueta": "Dinero que necesitas", "valor": 10000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "com", "etiqueta": "Comisión de apertura", "valor": 2, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "tin", "etiqueta": "Tipo de interés anual (TIN)", "valor": 7, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "meses", "etiqueta": "Plazo", "valor": 60, "paso": 1, "min": 1, "unidad": "meses"},
        ],
        "calculo": r"""
var N = +v.imp, c = +v.com / 100, i = +v.tin / 1200, n = Math.round(+v.meses);
if (!(N > 0)) return "Pon el dinero que necesitas.";
if (!(c >= 0 && c < 0.5)) return "La comisión tiene que estar entre 0 y 50 %.";
if (!(i >= 0)) return "El interés no puede ser negativo.";
if (!(n >= 1)) return "Pon el plazo en meses.";
function cuota(P) { return i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n)); }
var comE = N * c;
var qa = cuota(N), qf = cuota(N + comE);
var ta = comE + qa * n, tf = qf * n;
return [["Cuota pagando la comisión aparte", qa, "eur"], ["Cuota financiando la comisión", qf, "eur"],
        ["Comisión de apertura", comE, "eur"], ["Total que pagas con la comisión aparte", ta, "eur"],
        ["Total que pagas financiándola", tf, "eur"], ["Intereses de más por financiarla", tf - ta, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Si pagas la comisión al firmar, el préstamo es solo por lo que necesitas. Si la financias, el banco la suma al capital y pagas intereses también sobre ella durante todo el plazo. Las dos cuotas se calculan con el sistema francés:</p>
<code class="formula">comisión = importe × % de comisión<br>cuota = capital × i ÷ (1 − (1 + i)<sup>−n</sup>), con i = TIN ÷ 12<br>capital financiado = importe + comisión</code>
<h2>Ejemplo</h2>
<p>Necesitas 10.000 € a 60 meses al 7 % con una comisión del 2 % (200 €). Pagándola aparte, la cuota es de 198,01 € y pagas en total 12.080,72 €. Financiándola, pides 10.200 € y la cuota sube a 201,97 €: en total 12.118,33 €, es decir, <strong>unos 37,60 € más</strong> de intereses por no pagar los 200 € al principio.</p>
<h2>Cómo interpretarlo</h2>
<p>Financiar la comisión casi nunca sale caro en euros, pero sí la encarece: es como pedir un pequeño préstamo al mismo interés. Si tienes el dinero, pagarla aparte es lo más barato. Lo que importa de verdad es comparar ofertas por la TAE, que ya incluye la comisión, y negociar que no la cobren.</p>
""",
        "faq": [
            ("¿Qué es la comisión de apertura?", "Lo que cobra el banco por dar el préstamo, normalmente un porcentaje del importe que se paga al firmar."),
            ("¿Es mejor financiar la comisión de apertura?", "Sale algo más cara, porque pagas intereses sobre ella todo el plazo. Si tienes el dinero, pagarla aparte es más barato."),
            ("¿La comisión de apertura está en la TAE?", "Sí. La TAE la incluye, por eso un préstamo con comisión tiene una TAE más alta que su TIN."),
        ],
        "relacionadas": ["tae-prestamo-comisiones", "prestamo-personal", "comparar-prestamos", "coste-efectivo-prestamo-tir"],
    },
    {
        "slug": "ahorrar-o-pedir-prestamo",
        "titulo": "¿Ahorrar antes de comprar o pedir un préstamo ya?",
        "titulo_seo": "Ahorrar o pedir un préstamo: cuánto tardas y cuánto te cuesta tenerlo ya",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Compara cuántos meses tardas en ahorrar para una compra frente a pedir un préstamo y devolverlo con la misma cantidad al mes, y lo que pagas en intereses.",
        "palabras": ["ahorrar o pedir prestamo", "comprar a plazos o ahorrar", "esperar y ahorrar o financiar", "cuanto cuesta tenerlo ya", "pedir prestamo o ahorrar para un coche", "financiar o ahorrar"],
        "intro": "Pon el precio de lo que quieres comprar y cuánto puedes apartar al mes. Verás cuánto tardas ahorrando y cuánto tardas, y pagas, si lo compras hoy con un préstamo y le dedicas lo mismo cada mes.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de lo que quieres comprar", "valor": 6000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "s", "etiqueta": "Dinero que puedes dedicar al mes", "valor": 300, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "r", "etiqueta": "Rentabilidad de tus ahorros (cuenta o depósito)", "valor": 2, "paso": "any", "min": 0, "unidad": "% al año"},
            {"id": "tin", "etiqueta": "Tipo de interés del préstamo (TIN)", "valor": 8, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var P = +v.precio, S = +v.s, ra = +v.r / 1200, i = +v.tin / 1200;
if (!(P > 0)) return "Pon el precio de la compra.";
if (!(S > 0)) return "Pon cuánto puedes dedicar al mes.";
if (!(ra >= 0 && i >= 0)) return "Los intereses no pueden ser negativos.";
if (P * i >= S) return "Con esa cantidad al mes no llegas ni a pagar los intereses del préstamo: tendrías que dedicar más de " + (P * i).toFixed(2).replace(".", ",") + " € al mes.";
var a = 0, ma = 0, intA = 0;
while (a < P - 1e-9 && ma < 1200) { var g = a * ra; intA += g; a += g + S; ma++; }
var b = P, mb = 0, intB = 0;
while (b > 1e-9 && mb < 1200) { var q = b * i; intB += q; b = b + q - S; mb++; }
return [["Meses ahorrando hasta poder comprarlo", ma, "meses"], ["Meses pagando el préstamo", mb, "meses"],
        ["Intereses que pagas con el préstamo", intB, "eur"], ["Intereses que ganas ahorrando", intA, "eur"],
        ["Diferencia de dinero entre las dos opciones", intB + intA, "eur"],
        ["Meses de más pagando por tenerlo ya", mb - ma, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se simulan las dos opciones mes a mes con la misma cantidad mensual:</p>
<ul>
<li><strong>Ahorrar:</strong> cada mes sumas la aportación y los intereses de lo ahorrado (rentabilidad ÷ 12) hasta llegar al precio.</li>
<li><strong>Préstamo:</strong> compras hoy y cada mes pagas la misma cantidad, que primero cubre los intereses (TIN ÷ 12) y el resto baja la deuda. La última cuota es más pequeña.</li>
</ul>
<p>La diferencia de dinero es lo que pagas en intereses más lo que dejas de ganar con tus ahorros.</p>
<h2>Ejemplo</h2>
<p>Algo de 6.000 €, apartando 300 € al mes: ahorrando al 2 % tardas 20 meses. Con un préstamo al 8 %, lo tienes hoy y lo pagas en 22 meses (la última cuota, de unos 160 €), con <strong>unos 460 € de intereses</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El préstamo te da la cosa antes, a cambio de intereses. Si lo que compras te ahorra dinero (un coche para ir a trabajar, una caldera que gasta menos), puede compensar. Si es un capricho, esperar casi siempre sale mejor. Ten en cuenta además que los precios pueden subir mientras ahorras, y que con el ahorro guardas un colchón si te surge un imprevisto.</p>
""",
        "faq": [
            ("¿Es mejor ahorrar o pedir un préstamo?", "En dinero, ahorrar casi siempre es más barato. El préstamo solo compensa si necesitas la cosa ya o si te ahorra más de lo que pagas en intereses."),
            ("¿Por qué tardo más pagando el préstamo que ahorrando?", "Porque parte de cada pago se va en intereses, mientras que ahorrando son tus ahorros los que ganan intereses."),
            ("¿Y si el precio sube mientras ahorro?", "Entonces la ventaja de ahorrar es menor. Puedes volver a calcularlo con el precio que esperas pagar al final."),
        ],
        "relacionadas": ["financiar-compra-a-plazos", "financiar-coche-o-pagar-al-contado", "prestamo-personal", "plazo-prestamo-segun-cuota"],
    },
    {
        "slug": "hipoteca-mitad-capital-pagado",
        "titulo": "¿Cuándo habré pagado la mitad de mi hipoteca?",
        "titulo_seo": "Cuándo llegas a la mitad de la hipoteca y desde qué cuota pagas más capital que intereses",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula en qué cuota habrás devuelto la mitad del capital de tu hipoteca y desde cuándo pagas más capital que intereses en cada cuota.",
        "palabras": ["cuando pago la mitad de la hipoteca", "mitad de la hipoteca", "cuando se paga mas capital que intereses", "hipoteca sistema frances intereses al principio", "en que año he pagado la mitad de la hipoteca"],
        "intro": "Con el sistema francés, al principio pagas sobre todo intereses, así que la mitad del capital llega bastante después de la mitad del plazo. Pon los datos de tu hipoteca.",
        "campos": [
            {"id": "cap", "etiqueta": "Importe de la hipoteca", "valor": 150000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tin", "etiqueta": "Tipo de interés anual (TIN)", "valor": 3, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "anios", "etiqueta": "Plazo", "valor": 25, "paso": 1, "min": 1, "unidad": "años"},
        ],
        "calculo": r"""
var C = +v.cap, i = +v.tin / 1200, n = Math.round(+v.anios * 12);
if (!(C > 0)) return "Pon el importe de la hipoteca.";
if (!(i >= 0)) return "El interés no puede ser negativo.";
if (!(n >= 1)) return "Pon el plazo en años.";
var q = i === 0 ? C / n : C * i / (1 - Math.pow(1 + i, -n));
var b = C, k = 0, kMitad = 0, kCap = 0, intMitad = 0, intT = 0;
while (k < n) {
  k++; var it = b * i, am = q - it;
  if (!kCap && am >= it) kCap = k;
  intT += it; b -= am;
  if (!kMitad && b <= C / 2 + 1e-6) { kMitad = k; intMitad = intT; }
}
function ym(m) { var a = Math.floor(m / 12), r = m % 12; return a + (a === 1 ? " año" : " años") + (r ? " y " + r + (r === 1 ? " mes" : " meses") : ""); }
return [["Cuota en la que llegas a la mitad del capital", kMitad, "int"], ["Tiempo hasta la mitad", ym(kMitad), "texto"],
        ["Parte del plazo que ha pasado", kMitad / n * 100, "pct"], ["Intereses pagados hasta entonces", intMitad, "eur"],
        ["Desde qué cuota pagas más capital que intereses", kCap, "int"], ["Cuota mensual", q, "eur"],
        ["Intereses totales de la hipoteca", intT, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se recorre el cuadro de amortización cuota a cuota. En cada una, los intereses son el capital pendiente por el TIN mensual y el resto de la cuota baja la deuda:</p>
<code class="formula">intereses = capital pendiente × TIN ÷ 12<br>capital amortizado = cuota − intereses</code>
<p>Se busca la primera cuota en la que el capital pendiente baja de la mitad del préstamo y la primera en la que la parte de capital es mayor que la de intereses.</p>
<h2>Ejemplo</h2>
<p>En una hipoteca de 150.000 € al 3 % a 25 años (cuota de 711,32 €), la mitad del capital se alcanza en la <strong>cuota 178, a los 14 años y 10 meses</strong>: el 59 % del plazo. Desde la cuota 24 ya pagas más capital que intereses.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más alto es el interés y más largo el plazo, más tarde llegas a la mitad. Por eso las amortizaciones anticipadas ahorran más en los primeros años: el capital que devuelves pronto deja de generar intereses durante mucho tiempo. En una hipoteca variable el resultado cambia en cada revisión.</p>
""",
        "faq": [
            ("¿Por qué al principio de la hipoteca pago casi todo intereses?", "Porque los intereses se calculan sobre lo que debes, que al principio es casi todo el préstamo. La cuota es fija, así que queda poco para capital."),
            ("¿A mitad del plazo he pagado la mitad de la hipoteca?", "No. Con el sistema francés, a mitad del plazo debes todavía más de la mitad del capital."),
            ("¿Cuándo conviene amortizar anticipadamente?", "Cuanto antes, más intereses ahorras, porque el capital devuelto deja de generar intereses el resto del plazo."),
        ],
        "relacionadas": ["cuanto-me-queda-de-hipoteca", "cuadro-amortizacion-prestamo", "amortizacion-anticipada", "intereses-hipoteca-por-anio"],
    },
    {
        "slug": "esfuerzo-hipoteca-con-subida-sueldo",
        "titulo": "Cómo baja el peso de la hipoteca en tu sueldo con los años",
        "titulo_seo": "Esfuerzo de la hipoteca con los años: qué parte del sueldo se lleva la cuota si tu sueldo sube",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula qué porcentaje de tu sueldo se lleva la cuota fija de la hipoteca hoy, dentro de 5 y 10 años y al final, según lo que suba tu sueldo cada año.",
        "palabras": ["esfuerzo hipotecario con los años", "porcentaje del sueldo hipoteca", "cuota fija y subida de sueldo", "hipoteca pesa menos con los años", "tasa de esfuerzo hipoteca evolucion", "cuota hipoteca e inflacion"],
        "intro": "Con una hipoteca a tipo fijo la cuota no cambia, pero tu sueldo sí suele subir. Pon tu cuota, tu sueldo neto y cuánto esperas que suba al año.",
        "campos": [
            {"id": "q", "etiqueta": "Cuota mensual de la hipoteca", "valor": 900, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "s", "etiqueta": "Sueldo neto mensual del hogar hoy", "valor": 2500, "paso": "any", "min": 0, "unidad": "€/mes",
             "ayuda": "Si cobras pagas extra, reparte el neto anual entre 12."},
            {"id": "g", "etiqueta": "Subida del sueldo cada año", "valor": 2, "paso": "any", "min": -10, "max": 20, "unidad": "%"},
            {"id": "a", "etiqueta": "Años que le quedan a la hipoteca", "valor": 30, "paso": 1, "min": 1, "max": 50, "unidad": "años"},
            {"id": "lim", "etiqueta": "Límite de esfuerzo que te parece cómodo", "valor": 30, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var q = +v.q, s = +v.s, g = +v.g / 100, a = Math.round(+v.a), lim = +v.lim;
if (!(q > 0 && s > 0)) return "Pon la cuota y el sueldo.";
if (!(g > -0.5 && g < 1)) return "La subida del sueldo no es razonable.";
if (!(a >= 1)) return "Pon los años que quedan de hipoteca.";
function e(k) { return q / (s * Math.pow(1 + g, k)) * 100; }
var r = [["Esfuerzo hoy", e(0), "pct"]];
if (a > 5) r.push(["Dentro de 5 años", e(5), "pct"]);
if (a > 10) r.push(["Dentro de 10 años", e(10), "pct"]);
r.push(["En el último año de hipoteca", e(a - 1), "pct"]);
var k = 0; while (k < a && e(k) > lim) k++;
if (e(0) <= lim) r.push(["Cuándo bajas del límite", "Ya estás por debajo", "texto"]);
else if (k < a) r.push(["Años hasta bajar del " + String(lim).replace(".", ",") + " %", k, "anios"]);
else r.push(["Cuándo bajas del límite", "No llegas a bajar antes de acabar la hipoteca", "texto"]);
var sum = 0; for (var j = 0; j < a; j++) sum += e(j);
r.push(["Esfuerzo medio durante la hipoteca", sum / a, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La tasa de esfuerzo es la parte de tus ingresos netos que se lleva la cuota. Si la cuota es fija y el sueldo sube cada año un mismo porcentaje:</p>
<code class="formula">esfuerzo en el año k = cuota ÷ (sueldo hoy × (1 + subida)<sup>k</sup>) × 100</code>
<p>El esfuerzo medio es la media de los porcentajes de cada año de la hipoteca.</p>
<h2>Ejemplo</h2>
<p>Con una cuota de 900 € y un sueldo neto de 2.500 €, hoy la hipoteca se lleva el 36 %. Si el sueldo sube un 2 % al año, dentro de 5 años será el 32,6 % y dentro de 10, el 29,5 %: <strong>bajas del 30 % en 10 años</strong>. En el último año la cuota sería el 20,3 % del sueldo.</p>
<h2>Cómo interpretarlo</h2>
<p>Las subidas de sueldo suelen ir de la mano de la inflación, así que una cuota fija pesa cada vez menos. Pero no es seguro: el sueldo puede bajar, y en una hipoteca variable la cuota cambia con el euríbor. Los bancos miran el esfuerzo de hoy, normalmente con un máximo de entre el 30 y el 40 % de los ingresos netos, así que no cuentes con subidas futuras para firmar una cuota que hoy no puedes pagar con holgura.</p>
""",
        "faq": [
            ("¿Qué porcentaje del sueldo debe ser la hipoteca?", "Lo habitual es que la cuota no pase del 30-35 % de los ingresos netos del hogar."),
            ("¿Por qué una hipoteca fija pesa menos con los años?", "Porque la cuota no cambia y los sueldos suelen subir con la inflación, así que cada año es una parte menor de lo que ganas."),
            ("¿Sirve para una hipoteca variable?", "Solo con la cuota actual: si el euríbor cambia, la cuota cambiará y el esfuerzo también."),
        ],
        "relacionadas": ["ratio-endeudamiento", "cuanta-hipoteca-puedo-pagar", "sueldo-necesario-hipoteca", "hipoteca-fija-vs-variable"],
    },
    {
        "slug": "cuota-hipoteca-por-metros-cuadrados",
        "titulo": "Cuota de hipoteca de un piso según los metros cuadrados",
        "titulo_seo": "Cuánto pagaría al mes por un piso de X metros: cuota de hipoteca según los m² y el precio por metro",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el precio, la cuota de la hipoteca y el ahorro que necesitas para un piso según sus metros cuadrados y el precio por metro de tu zona.",
        "palabras": ["cuota hipoteca piso 80 metros", "cuanto pagaria al mes por un piso", "hipoteca segun metros cuadrados", "precio metro cuadrado cuota hipoteca", "cuanto cuesta un piso de 90 metros al mes", "cuota por metro cuadrado"],
        "intro": "Busca el precio por metro cuadrado de la zona que te interesa (en los portales inmobiliarios o en la estadística del Ministerio de Vivienda) y pon los metros del piso.",
        "campos": [
            {"id": "m2", "etiqueta": "Metros cuadrados del piso", "valor": 80, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "pm", "etiqueta": "Precio por metro cuadrado", "valor": 2500, "paso": "any", "min": 0, "unidad": "€/m²"},
            {"id": "fin", "etiqueta": "Parte del precio que financia el banco", "valor": 80, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "gas", "etiqueta": "Impuestos y gastos de la compra", "valor": 10, "paso": "any", "min": 0, "max": 30, "unidad": "% del precio",
             "ayuda": "ITP o IVA, notaría, registro y gestoría: suelen sumar entre el 8 y el 12 % del precio según la comunidad y si es nueva o de segunda mano."},
            {"id": "tin", "etiqueta": "Tipo de interés anual (TIN)", "valor": 3, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "a", "etiqueta": "Plazo", "valor": 30, "paso": 1, "min": 1, "max": 40, "unidad": "años"},
        ],
        "calculo": r"""
var m2 = +v.m2, pm = +v.pm, f = +v.fin / 100, gs = +v.gas / 100, i = +v.tin / 1200, n = Math.round(+v.a * 12);
if (!(m2 > 0 && pm > 0)) return "Pon los metros cuadrados y el precio por metro.";
if (!(f >= 0 && f <= 1)) return "La parte financiada tiene que estar entre 0 y 100 %.";
if (!(gs >= 0 && i >= 0 && n >= 1)) return "Revisa los gastos, el interés y el plazo.";
var P = m2 * pm, H = P * f;
var q = H === 0 ? 0 : (i === 0 ? H / n : H * i / (1 - Math.pow(1 + i, -n)));
return [["Cuota mensual", q, "eur"], ["Precio del piso", P, "eur0"], ["Importe de la hipoteca", H, "eur0"],
        ["Ahorro que necesitas (entrada y gastos)", P - H + P * gs, "eur0"], ["Cuota por cada metro cuadrado", q / m2, "eur"],
        ["Intereses totales", q * n - H, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">precio = metros cuadrados × precio por m²<br>hipoteca = precio × parte financiada<br>cuota = hipoteca × i ÷ (1 − (1 + i)<sup>−n</sup>), con i = TIN ÷ 12 y n = meses<br>ahorro necesario = precio − hipoteca + gastos</code>
<h2>Ejemplo</h2>
<p>Un piso de 80 m² a 2.500 €/m² cuesta 200.000 €. Con una hipoteca del 80 % (160.000 €) al 3 % a 30 años, la cuota es de <strong>674,57 € al mes</strong>, unos 8,43 € por metro cuadrado. Necesitas 60.000 € ahorrados: 40.000 € de entrada y unos 20.000 € de impuestos y gastos.</p>
<h2>Cómo interpretarlo</h2>
<p>La cuota por metro cuadrado sirve para comparar con el alquiler de la zona, que también se suele dar en €/m² al mes. Ten en cuenta que el precio por metro de los portales es el que piden los vendedores y que la superficie anunciada puede ser la construida, con paredes y zonas comunes, mayor que la útil. Los bancos suelen financiar hasta el 80 % del valor de tasación o del precio, el menor de los dos.</p>
""",
        "faq": [
            ("¿Cuánto pagaría al mes por un piso de 80 metros?", "Depende del precio por metro de la zona: a 2.500 €/m², con el 80 % financiado al 3 % a 30 años, unos 675 € al mes."),
            ("¿Dónde veo el precio por metro cuadrado de mi zona?", "En los portales inmobiliarios y en la estadística de valor tasado de la vivienda del Ministerio de Vivienda, por municipios."),
            ("¿Cuánto ahorro necesito para comprar un piso?", "Normalmente un 20 % del precio de entrada más un 8-12 % de impuestos y gastos: alrededor del 30 %."),
        ],
        "relacionadas": ["hipoteca", "precio-por-metro-cuadrado", "ahorro-entrada-piso", "hipoteca-o-alquiler-cuota"],
    },
    {
        "slug": "precio-maximo-coche-segun-sueldo",
        "titulo": "Calculadora de qué coche me puedo permitir según mi sueldo",
        "titulo_seo": "¿Qué coche me puedo permitir según mi sueldo? Precio máximo con entrada y cuota",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula el precio máximo del coche que te puedes permitir según tu sueldo neto, la parte que quieres dedicar a la cuota, la entrada, el interés y el plazo.",
        "palabras": ["que coche me puedo permitir", "precio maximo coche segun sueldo", "cuanto coche puedo pagar", "cuota coche segun sueldo", "cuanto gastar en un coche", "coche segun ingresos", "financiar coche cuanto me puedo permitir"],
        "intro": "Pon tu sueldo neto al mes, qué parte quieres dedicar como mucho a la cuota del coche, lo que tienes ahorrado para la entrada y las condiciones del préstamo. Si ya pagas otros préstamos, ponlos para que se descuenten.",
        "campos": [
            {"id": "neto", "etiqueta": "Sueldo neto mensual (del hogar)", "valor": 1800, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "pct", "etiqueta": "Parte máxima del sueldo para la cuota del coche", "valor": 15, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "otros", "etiqueta": "Otras cuotas de préstamos de coche que ya pagas", "valor": 0, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "entrada", "etiqueta": "Entrada que puedes pagar", "valor": 3000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tin", "etiqueta": "Tipo de interés (TIN)", "valor": 8, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "plazo", "etiqueta": "Plazo del préstamo", "valor": 60, "paso": 1, "min": 1, "unidad": "meses"},
        ],
        "calculo": r"""
var neto = +v.neto, pct = +v.pct, otros = +v.otros || 0, entrada = +v.entrada || 0, tin = +v.tin || 0, n = Math.round(+v.plazo);
if (!(neto > 0)) return "Pon tu sueldo neto mensual.";
if (!(pct > 0) || pct > 100) return "Pon qué parte del sueldo quieres dedicar a la cuota, entre 1 y 100 %.";
if (!(n > 0)) return "Pon el plazo del préstamo en meses.";
var cuota = neto * pct / 100 - otros;
if (!(cuota > 0)) return "Con las cuotas que ya pagas no te queda margen para otra: solo podrías pagar el coche con tus ahorros (" + entrada.toLocaleString("es-ES", { style: "currency", currency: "EUR" }) + ").";
var i = tin / 100 / 12;
var prestamo = i > 0 ? cuota * (1 - Math.pow(1 + i, -n)) / i : cuota * n;
return [["Precio máximo del coche", prestamo + entrada, "eur0"],
        ["Cuota máxima al mes", cuota, "eur"],
        ["Préstamo máximo", prestamo, "eur0"],
        ["Intereses que pagarías", cuota * n - prestamo, "eur"],
        ["Total pagado por el coche", cuota * n + entrada, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula la cuota máxima: la parte del sueldo que quieres dedicar al coche, menos lo que ya pagas por otros préstamos de coche. Después se calcula qué préstamo puedes pagar con esa cuota (sistema francés, cuota fija) y se suma la entrada:</p>
<code class="formula">cuota máxima = sueldo neto × % − otras cuotas<br>préstamo = cuota × (1 − (1 + i)<sup>−n</sup>) ÷ i, con i = TIN ÷ 12 y n = meses<br>precio máximo = préstamo + entrada</code>
<h2>Ejemplo</h2>
<p>Con un sueldo neto de 1.800 € y un 15 % para la cuota, puedes pagar 270 € al mes. A 60 meses con un TIN del 8 % eso da un préstamo de unos 13.316 €. Con 3.000 € de entrada, el precio máximo del coche es de unos <strong>16.316 €</strong>, y pagarías unos 2.884 € de intereses.</p>
<h2>Cómo interpretarlo</h2>
<p>El porcentaje del sueldo es una regla orientativa, no un límite oficial: muchas guías de finanzas personales recomiendan no dedicar más del 10 al 15 % del sueldo neto a la cuota del coche, porque además hay que pagar el seguro, el combustible, el mantenimiento, la ITV y el impuesto de circulación. El banco o la financiera puede aprobarte más o menos según su análisis de solvencia. Si tus ingresos son variables o ya tienes una hipoteca alta, elige un porcentaje más bajo.</p>
""",
        "faq": [
            ("¿Qué parte del sueldo debería gastar en el coche?", "Como orientación, la cuota no debería pasar del 10 al 15 % del sueldo neto, y el total del coche (cuota, seguro, combustible y mantenimiento) no debería pasar de un 20 % aproximadamente. Son reglas generales: depende de tus otros gastos."),
            ("¿Es mejor dar más entrada o pedir un plazo más largo?", "Una entrada mayor reduce el préstamo y los intereses. Un plazo más largo baja la cuota pero encarece el total. Prueba distintas combinaciones para verlo."),
            ("¿Qué interés pongo?", "El TIN que te ofrezcan el banco o el concesionario. Compara también la TAE, que incluye las comisiones y permite comparar ofertas."),
        ],
        "relacionadas": ["cuota-prestamo-coche", "financiar-coche-o-pagar-al-contado", "cuanto-me-prestan-segun-cuota", "financiacion-cuota-final-coche"],
    },
    {
        "slug": "coste-sacar-efectivo-tarjeta-credito",
        "titulo": "Calculadora del coste de sacar dinero con la tarjeta de crédito",
        "titulo_seo": "¿Cuánto cuesta sacar dinero del cajero con la tarjeta de crédito? Comisión e intereses",
        "categoria": "prestamos-e-hipotecas",
        "descripcion": "Calcula lo que pagas al sacar efectivo del cajero con la tarjeta de crédito: comisión, intereses desde el primer día y el coste anual equivalente.",
        "palabras": ["sacar dinero tarjeta de credito comision", "coste disposicion efectivo tarjeta credito", "cuanto cuesta sacar dinero con tarjeta de credito", "comision cajero tarjeta credito", "intereses sacar efectivo tarjeta", "adelanto efectivo tarjeta coste", "sacar dinero a credito cajero"],
        "intro": "Pon cuánto vas a sacar y las condiciones de tu tarjeta para la disposición de efectivo: la comisión, la comisión mínima y el tipo de interés. Indica también los días hasta que lo devuelvas y si el cajero cobra algo aparte.",
        "campos": [
            {"id": "imp", "etiqueta": "Dinero que sacas", "valor": 300, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "com", "etiqueta": "Comisión por disposición de efectivo", "valor": 4, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "min", "etiqueta": "Comisión mínima", "valor": 3, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "cajero", "etiqueta": "Comisión del cajero (si es de otra entidad)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tin", "etiqueta": "Tipo de interés de la tarjeta (TIN anual)", "valor": 20, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "dias", "etiqueta": "Días hasta que lo devuelves", "valor": 30, "paso": 1, "min": 1, "unidad": "días"},
        ],
        "calculo": r"""
var imp = +v.imp, com = +v.com || 0, min = +v.min || 0, caj = +v.cajero || 0, tin = +v.tin || 0, dias = Math.round(+v.dias);
if (!(imp > 0)) return "Pon cuánto dinero vas a sacar.";
if (!(dias > 0)) return "Pon cuántos días tardas en devolverlo.";
var c = Math.max(imp * com / 100, min);
var interes = imp * tin / 100 * dias / 365;
var total = c + caj + interes;
return [["Coste total", total, "eur"],
        ["Comisión de la tarjeta", c, "eur"],
        ["Intereses", interes, "eur"],
        ["Comisión del cajero", caj, "eur"],
        ["Coste por cada 100 € que sacas", total / imp * 100, "eur"],
        ["Coste anual equivalente (aproximado)", total / imp * 365 / dias * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Sacar efectivo con una tarjeta de crédito es una disposición a crédito. Casi todas las entidades cobran una comisión (un porcentaje con un mínimo) y, además, intereses desde el día en que sacas el dinero, aunque pagues la tarjeta a fin de mes. Las condiciones de cada tarjeta están en su contrato y en la información precontractual que te tiene que dar la entidad.</p>
<code class="formula">comisión = máximo entre importe × % y la comisión mínima<br>intereses = importe × TIN × días ÷ 365<br>coste anual equivalente ≈ coste total ÷ importe × 365 ÷ días</code>
<h2>Ejemplo</h2>
<p>Al sacar 300 € con una comisión del 4 % (mínimo 3 €) pagas 12 € de comisión. Si lo devuelves a los 30 días con un TIN del 20 %, se suman 4,93 € de intereses: en total <strong>16,93 €</strong>, 5,64 € por cada 100 €. Sacar dinero así durante un mes equivale a un coste anual de un 68,7 %.</p>
<h2>Cómo interpretarlo</h2>
<p>La comisión pesa mucho cuando lo devuelves pronto: por eso el coste anual equivalente sale tan alto en plazos cortos. Es una forma muy cara de conseguir dinero, solo para urgencias. Pagar directamente con la tarjeta en la tienda no suele tener comisión, y una tarjeta de débito saca el dinero de tu cuenta sin coste en los cajeros de tu entidad. El coste anual equivalente es una aproximación sencilla para comparar, no la TAE oficial de tu contrato.</p>
""",
        "faq": [
            ("¿Por qué cobra intereses aunque pague la tarjeta a fin de mes?", "Porque en muchas tarjetas las compras tienen un periodo sin intereses hasta la fecha de cargo, pero la disposición de efectivo no: genera intereses desde el mismo día. Mira el contrato de tu tarjeta."),
            ("¿Dónde veo la comisión de mi tarjeta?", "En el contrato, en la información precontractual o en el folleto de tarifas de tu entidad, en el apartado de disposición de efectivo a crédito."),
            ("¿Es igual sacar dinero con tarjeta de débito?", "No. Con la de débito sacas tu propio dinero y no pagas intereses; como mucho, una comisión si usas un cajero de otra entidad."),
        ],
        "relacionadas": ["deuda-tarjeta", "tarjeta-revolving-coste", "tarjeta-credito-pago-aplazado", "coste-descubierto-cuenta"],
    },
]

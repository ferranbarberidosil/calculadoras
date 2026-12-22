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
""",
        "faq": [
            ("¿Cuánto tengo que tener ahorrado para comprar un piso?", "Normalmente alrededor del 30 % del precio: un 20 % de entrada y un 10 % de impuestos y gastos."),
            ("¿Qué diferencia hay entre TIN y TAE?", "El TIN es el interés puro del préstamo. La TAE incluye además comisiones y la frecuencia de pago, y sirve para comparar ofertas."),
            ("¿Vale para hipotecas variables?", "Sirve para calcular la cuota con el tipo actual (euríbor más diferencial). Si el euríbor cambia, la cuota cambiará en la siguiente revisión."),
        ],
        "relacionadas": ["cuanta-hipoteca-puedo-pagar", "amortizacion-anticipada", "tae"],
    },
    {
        "slug": "cuanta-hipoteca-puedo-pagar",
        "titulo": "Calculadora de cuánta hipoteca puedo pagar",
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
""",
        "faq": [
            ("¿Por qué el 35 %?", "Es el límite que aplican muchas entidades para considerar que la cuota es asumible. Algunas aceptan hasta el 40 % con ingresos altos."),
            ("¿Cuentan las pagas extra?", "Muchos bancos usan los ingresos netos anuales divididos entre 12, así que las pagas extra sí suelen contar."),
        ],
        "relacionadas": ["hipoteca", "ahorro-objetivo"],
    },
    {
        "slug": "prestamo-personal",
        "titulo": "Calculadora de préstamo personal",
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
""",
        "faq": [
            ("¿Es mejor un plazo corto o largo?", "Un plazo corto ahorra intereses; uno largo deja más margen cada mes. Elige la cuota más alta que puedas pagar con comodidad."),
            ("¿Qué es la comisión de apertura?", "Un pago único que cobra la entidad al conceder el préstamo, normalmente entre el 0 % y el 3 % del importe."),
        ],
        "relacionadas": ["tae", "deuda-tarjeta", "hipoteca"],
    },
    {
        "slug": "amortizacion-anticipada",
        "titulo": "Calculadora de amortización anticipada",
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
""",
        "faq": [
            ("¿Siempre conviene amortizar?", "No siempre. Si tienes otras deudas más caras o no tienes un fondo de emergencia, suele ser mejor resolver eso primero."),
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
""",
        "faq": [
            ("¿Por qué la TAE es mayor que el TIN?", "Porque al liquidar intereses varias veces al año, cada liquidación se acumula sobre la anterior."),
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
]

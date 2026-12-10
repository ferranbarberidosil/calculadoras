CALCULADORAS = [
    {
        "slug": "coste-viaje-coche",
        "titulo": "Calculadora de gasolina para un viaje",
        "titulo_seo": "Calculadora de gasolina: coste de un viaje en coche",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto cuesta un viaje en coche en gasolina o diésel y cuánto pone cada persona. Ida o ida y vuelta.",
        "palabras": ["gasolina", "diesel", "combustible", "viaje", "coche", "peaje"],
        "intro": "Pon los kilómetros, el consumo de tu coche y el precio del litro para saber cuánto te costará el viaje.",
        "campos": [
            {"id": "km", "etiqueta": "Distancia", "valor": 300, "unidad": "km", "min": 0, "paso": 10},
            {"id": "consumo", "etiqueta": "Consumo del coche", "valor": 6.5, "unidad": "l/100 km", "min": 0, "paso": 0.1},
            {"id": "precio", "etiqueta": "Precio del litro", "valor": 1.6, "unidad": "€/l", "min": 0, "paso": 0.01},
            {"id": "vuelta", "etiqueta": "Trayecto", "tipo": "opciones", "valor": 1, "opciones": [(1, "Solo ida"), (2, "Ida y vuelta")]},
            {"id": "personas", "etiqueta": "Personas que pagan", "valor": 1, "min": 1, "paso": 1},
            {"id": "peajes", "etiqueta": "Peajes y parking (total)", "valor": 0, "unidad": "€", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var km = v.km * v.vuelta;
var litros = km * v.consumo / 100;
var total = litros * v.precio + v.peajes;
var p = Math.max(1, Math.round(v.personas));
return [["Coste total", total, "eur"], ["Por persona", total / p, "eur"], ["Litros de combustible", litros, "num"], ["Coste por km", km > 0 ? litros * v.precio / km : 0, "eur"]];
""",
        "explicacion": """
<h2>Cómo calcular el gasto de gasolina</h2>
<code class="formula">Coste = km · consumo / 100 · precio del litro</code>
<p>El consumo real suele ser mayor que el que indica el fabricante, sobre todo a velocidades altas, con el coche cargado o en ciudad. Si sabes tu consumo real (lo marca el ordenador de a bordo), úsalo.</p>
""",
        "faq": [
            ("¿Cuánto consume un coche normal?", "Un turismo de gasolina medio gasta entre 5 y 8 litros cada 100 km; un diésel, algo menos."),
        ],
        "relacionadas": ["consumo-combustible", "dividir-cuenta"],
    },
    {
        "slug": "consumo-combustible",
        "titulo": "Calculadora de consumo real del coche",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula el consumo real de tu coche en litros a los 100 km y el coste por kilómetro a partir de un repostaje.",
        "palabras": ["litros 100 km", "consumo medio", "gasto coche"],
        "intro": "Llena el depósito, apunta los kilómetros que haces hasta el siguiente repostaje y los litros que echas.",
        "campos": [
            {"id": "km", "etiqueta": "Kilómetros recorridos", "valor": 650, "unidad": "km", "min": 0.1, "paso": 1},
            {"id": "litros", "etiqueta": "Litros repostados", "valor": 42, "unidad": "l", "min": 0, "paso": 0.1},
            {"id": "precio", "etiqueta": "Precio del litro", "valor": 1.6, "unidad": "€/l", "min": 0, "paso": 0.01},
        ],
        "calculo": r"""
if (v.km <= 0) return "Los kilómetros tienen que ser mayores que 0.";
return [["Consumo real", v.litros / v.km * 100, "num"], ["Coste por 100 km", v.litros / v.km * 100 * v.precio, "eur"], ["Coste por km", v.litros * v.precio / v.km, "eur"], ["Km por litro", v.litros > 0 ? v.km / v.litros : NaN, "num"]];
""",
        "explicacion": """
<h2>Método del depósito lleno</h2>
<p>Es la forma más fiable de saber cuánto gasta tu coche: llena el depósito, pon el cuentakilómetros parcial a cero y, en el siguiente repostaje, vuelve a llenarlo del todo. Los litros que entran son los que has consumido.</p>
<code class="formula">Consumo (l/100 km) = litros / km · 100</code>
<p>El primer resultado es el consumo en litros cada 100 km.</p>
""",
        "faq": [
            ("¿Por qué no coincide con el ordenador de a bordo?", "Los ordenadores suelen marcar algo menos de lo real. El método del depósito lleno es más exacto."),
        ],
        "relacionadas": ["coste-viaje-coche"],
    },
    {
        "slug": "consumo-electrico",
        "titulo": "Calculadora de consumo eléctrico",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto gasta un electrodoméstico en luz al día, al mes y al año según su potencia, las horas de uso y el precio del kWh.",
        "palabras": ["luz", "kwh", "factura electrica", "electrodomestico", "vatios"],
        "intro": "Mira la potencia del aparato (en vatios, en la etiqueta), cuántas horas lo usas y el precio del kWh de tu factura.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia del aparato", "valor": 1000, "unidad": "W", "min": 0, "paso": 10},
            {"id": "horas", "etiqueta": "Horas de uso al día", "valor": 2, "unidad": "h", "min": 0, "max": 24, "paso": 0.25},
            {"id": "precio", "etiqueta": "Precio del kWh", "valor": 0.15, "unidad": "€/kWh", "min": 0, "paso": 0.01},
        ],
        "calculo": r"""
var kwhDia = v.w / 1000 * v.horas;
return [["Coste al mes", kwhDia * 30 * v.precio, "eur"], ["Coste al día", kwhDia * v.precio, "eur"], ["Coste al año", kwhDia * 365 * v.precio, "eur"], ["Consumo al mes", kwhDia * 30, "num"]];
""",
        "explicacion": """
<h2>Cómo calcular lo que gasta un aparato</h2>
<code class="formula">kWh = vatios / 1000 · horas · Coste = kWh · precio del kWh</code>
<p>Los aparatos con termostato (nevera, horno, aire acondicionado) no funcionan a plena potencia todo el rato, así que su consumo real suele ser menor. El último resultado es el consumo mensual en kWh.</p>
""",
        "faq": [
            ("¿Dónde veo el precio del kWh?", "En tu factura de la luz, en el apartado de energía consumida. Si tienes tarifa con horarios, usa el precio de las horas en que usas el aparato."),
        ],
        "relacionadas": ["dividir-cuenta"],
    },
    {
        "slug": "dividir-cuenta",
        "titulo": "Calculadora para dividir la cuenta y la propina",
        "categoria": "dia-a-dia",
        "descripcion": "Divide la cuenta del restaurante entre varias personas con o sin propina. Saber cuánto paga cada uno nunca fue tan fácil.",
        "palabras": ["propina", "pagar a escote", "restaurante", "cena"],
        "intro": "Pon el total, la propina que queréis dejar y cuántos sois.",
        "campos": [
            {"id": "total", "etiqueta": "Total de la cuenta", "valor": 120, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "propina", "etiqueta": "Propina", "valor": 5, "unidad": "%", "min": 0, "paso": 1},
            {"id": "personas", "etiqueta": "Personas", "valor": 4, "min": 1, "paso": 1},
        ],
        "calculo": r"""
var p = Math.max(1, Math.round(v.personas));
var prop = v.total * v.propina / 100;
var total = v.total + prop;
return [["Paga cada persona", total / p, "eur"], ["Total con propina", total, "eur"], ["Propina", prop, "eur"]];
""",
        "explicacion": """
<h2>Cómo repartir la cuenta</h2>
<p>Se suma la propina al total y se divide entre las personas. En España la propina es voluntaria y suele ser pequeña o redondear; en otros países, como Estados Unidos, se espera entre un 15 % y un 20 %.</p>
""",
        "faq": [
            ("¿La propina se calcula con o sin IVA?", "Lo habitual es calcularla sobre el total que aparece en la cuenta."),
        ],
        "relacionadas": ["porcentaje", "coste-viaje-coche"],
    },
    {
        "slug": "edad",
        "titulo": "Calculadora de edad",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula tu edad exacta en años, meses y días a partir de tu fecha de nacimiento, y cuántos días faltan para tu cumpleaños.",
        "palabras": ["cuantos años tengo", "fecha de nacimiento", "cumpleaños"],
        "intro": "Elige la fecha de nacimiento y la fecha en la que quieres calcular la edad (por defecto, hoy).",
        "campos": [
            {"id": "nac", "etiqueta": "Fecha de nacimiento", "tipo": "fecha", "valor": "1995-06-15"},
            {"id": "ref", "etiqueta": "Calcular la edad a fecha de", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var a = new Date(v.nac + "T00:00:00"), b = new Date(v.ref + "T00:00:00");
if (isNaN(a) || isNaN(b)) return "Elige las dos fechas.";
if (b < a) return "La fecha de referencia es anterior al nacimiento.";
var y = b.getFullYear() - a.getFullYear(), m = b.getMonth() - a.getMonth(), d = b.getDate() - a.getDate();
if (d < 0) { m--; d += new Date(b.getFullYear(), b.getMonth(), 0).getDate(); }
if (m < 0) { y--; m += 12; }
var prox = new Date(b.getFullYear(), a.getMonth(), a.getDate());
if (prox < b) prox = new Date(b.getFullYear() + 1, a.getMonth(), a.getDate());
var faltan = Math.round((prox - b) / 86400000);
return [["Edad", y + " años", "texto"], ["Edad exacta", y + " años, " + m + " meses y " + d + " días", "texto"], ["Días vividos", Math.round((b - a) / 86400000), "int"], ["Días para tu cumpleaños", faltan, "dias"]];
""",
        "explicacion": """
<h2>Cómo se calcula la edad exacta</h2>
<p>Se cuentan los años completos desde la fecha de nacimiento y, después, los meses y días que sobran. También te mostramos los días totales vividos y cuánto falta para el próximo cumpleaños.</p>
""",
        "faq": [
            ("¿Y si nací un 29 de febrero?", "En los años no bisiestos, la calculadora toma el 1 de marzo como fecha del cumpleaños."),
        ],
        "relacionadas": ["dias-entre-fechas"],
    },
    {
        "slug": "dias-entre-fechas",
        "titulo": "Calculadora de días entre fechas",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos días, semanas y días laborables hay entre dos fechas. Útil para plazos, contratos y cuentas atrás.",
        "palabras": ["contar dias", "dias habiles", "dias laborables", "cuenta atras", "plazo"],
        "intro": "Elige dos fechas y te decimos los días que hay entre ellas, incluidos los laborables (de lunes a viernes).",
        "campos": [
            {"id": "a", "etiqueta": "Fecha inicial", "tipo": "fecha", "valor": "hoy"},
            {"id": "b", "etiqueta": "Fecha final", "tipo": "fecha", "valor": "2027-01-01"},
            {"id": "incluir", "etiqueta": "¿Contar el último día?", "tipo": "opciones", "valor": 0, "opciones": [(0, "No"), (1, "Sí")]},
        ],
        "calculo": r"""
var a = new Date(v.a + "T00:00:00"), b = new Date(v.b + "T00:00:00");
if (isNaN(a) || isNaN(b)) return "Elige las dos fechas.";
var signo = b < a ? -1 : 1; if (signo < 0) { var t = a; a = b; b = t; }
var dias = Math.round((b - a) / 86400000) + v.incluir;
var lab = 0, d = new Date(a);
for (var k = 0; k < dias; k++) { var w = d.getDay(); if (w !== 0 && w !== 6) lab++; d.setDate(d.getDate() + 1); }
return [["Días", dias * signo, "int"], ["Semanas", dias / 7 * signo, "num"], ["Días laborables (lunes a viernes)", lab * signo, "int"], ["Meses aproximados", dias / 30.437 * signo, "num"]];
""",
        "explicacion": """
<h2>Cómo contamos los días</h2>
<p>Restamos las dos fechas. Por defecto no contamos el último día (de lunes a martes es 1 día); si lo necesitas, por ejemplo para la duración de un contrato, marca «Sí».</p>
<p>Los días laborables son los de lunes a viernes. No se descuentan los festivos, porque cambian según la comunidad y el municipio.</p>
""",
        "faq": [
            ("¿Los días hábiles incluyen el sábado?", "Para plazos administrativos en España, los sábados no son hábiles. Esta calculadora cuenta de lunes a viernes sin descontar festivos."),
        ],
        "relacionadas": ["edad", "vacaciones-proporcionales"],
    },
    {
        "slug": "imc",
        "titulo": "Calculadora de IMC (índice de masa corporal)",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula tu índice de masa corporal (IMC) a partir del peso y la altura y mira en qué rango de la OMS se encuentra.",
        "palabras": ["imc", "peso", "altura", "masa corporal"],
        "intro": "Introduce tu peso y tu altura para obtener tu IMC y el rango de peso orientativo para tu estatura.",
        "campos": [
            {"id": "peso", "etiqueta": "Peso", "valor": 70, "unidad": "kg", "min": 1, "paso": 0.5},
            {"id": "altura", "etiqueta": "Altura", "valor": 175, "unidad": "cm", "min": 50, "paso": 1},
        ],
        "calculo": r"""
var h = v.altura / 100;
if (h <= 0) return "La altura tiene que ser mayor que 0.";
var imc = v.peso / (h * h);
var cat = imc < 18.5 ? "Bajo peso" : imc < 25 ? "Peso normal" : imc < 30 ? "Sobrepeso" : "Obesidad";
return [["IMC", imc, "num"], ["Rango según la OMS", cat, "texto"], ["Peso normal para tu altura", (18.5 * h * h).toFixed(1).replace(".", ",") + " – " + (24.9 * h * h).toFixed(1).replace(".", ",") + " kg", "texto"]];
""",
        "explicacion": """
<h2>Qué es el IMC</h2>
<p>El índice de masa corporal relaciona el peso con la altura. La OMS lo usa como indicador general en adultos: por debajo de 18,5 se considera bajo peso, de 18,5 a 24,9 normal, de 25 a 29,9 sobrepeso y a partir de 30 obesidad.</p>
<code class="formula">IMC = peso (kg) / altura (m)<sup>2</sup></code>
<p>Es solo una referencia: no distingue entre músculo y grasa, y no sirve igual para niños, embarazadas o deportistas. Para una valoración personal, consulta con un profesional sanitario.</p>
""",
        "faq": [
            ("¿El IMC vale para niños?", "No directamente. En menores se usan tablas de percentiles según la edad y el sexo."),
        ],
        "relacionadas": ["edad"],
    },
]

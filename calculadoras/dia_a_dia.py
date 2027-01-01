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
        "titulo_seo": "Consumo del coche en litros a los 100 km: calculadora",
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
<h2>Ejemplos resueltos</h2>
<table><tr><th>Km recorridos</th><th>Litros repostados</th><th>Precio del litro</th><th>Consumo</th><th>Coste cada 100 km</th><th>Km por litro</th></tr>
<tr><td>650 km</td><td>42 l</td><td>1,60 €</td><td>6,46 l/100 km</td><td>10,34 €</td><td>15,48</td></tr>
<tr><td>500 km</td><td>30 l</td><td>1,55 €</td><td>6,00 l/100 km</td><td>9,30 €</td><td>16,67</td></tr>
<tr><td>820 km</td><td>60 l</td><td>1,50 €</td><td>7,32 l/100 km</td><td>10,98 €</td><td>13,67</td></tr>
<tr><td>400 km</td><td>32 l</td><td>1,65 €</td><td>8,00 l/100 km</td><td>13,20 €</td><td>12,50</td></tr>
</table>
<p>Primer ejemplo paso a paso: 42 / 650 × 100 = 6,46 litros cada 100 km. Multiplicado por 1,60 €/l, cada 100 km cuestan 10,34 €, es decir, algo más de 10 céntimos por kilómetro.</p>
<p>Para un dato fiable, repite la medida en dos o tres repostajes y haz la media: un solo depósito puede salir alto o bajo según el tráfico, el aire acondicionado o los viajes por autopista.</p>
""",
        "faq": [
            ("¿Por qué no coincide con el ordenador de a bordo?", "Los ordenadores suelen marcar algo menos de lo real. El método del depósito lleno es más exacto."),
            ("¿Cómo paso de km por litro a litros cada 100 km?", "Divide 100 entre los km por litro. Por ejemplo, 16,67 km/l son 100 / 16,67 = 6 l/100 km. Y al revés: 100 / 6 l = 16,67 km/l."),
            ("¿Cuánto me cuesta un viaje?", "Multiplica los km del viaje por el coste por km. Con 0,1034 €/km, un viaje de 300 km cuesta unos 31 € de combustible. Para repartirlo entre varios, usa la calculadora de coste del viaje en coche."),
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
<h2>Ejemplo</h2>
<p>Una persona nacida el 15 de marzo de 1990 tiene, el 30 de diciembre de 2026, 36 años, 9 meses y 15 días: cumplió 36 el 15 de marzo de 2026, nueve meses después llegó al 15 de diciembre y desde entonces han pasado 15 días.</p>
""",
        "faq": [
            ("¿Y si nací un 29 de febrero?", "En los años no bisiestos, la calculadora toma el 1 de marzo como fecha del cumpleaños."),
            ('¿Cómo calculo la edad en Excel?', 'Con la función SIFECHA (DATEDIF en inglés): =SIFECHA(A1;HOY();"Y") da los años cumplidos si la fecha de nacimiento está en A1. Con "YM" obtienes los meses que sobran y con "MD" los días.'),
            ('¿Puedo calcular la edad que tendré en una fecha futura?', 'Sí. Cambia la fecha de referencia por la que quieras, por ejemplo el día de una oposición o de un viaje, y verás la edad exacta en ese momento.'),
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
<h2>Ejemplos</h2>
<p>Del 1 de enero al 30 de diciembre de 2026 hay 363 días (364 si cuentas también el último). Para pasarlo a semanas, divide entre 7: 51 semanas y 6 días.</p>
<p>Un año normal tiene 365 días y uno bisiesto 366. El próximo bisiesto es 2028.</p>
""",
        "faq": [
            ("¿Los días hábiles incluyen el sábado?", "Para plazos administrativos en España, los sábados no son hábiles. Esta calculadora cuenta de lunes a viernes sin descontar festivos."),
            ('¿Cuántas semanas hay entre dos fechas?', 'Divide los días entre 7. La parte entera son las semanas completas y el resto, los días que sobran.'),
            ('¿Se cuentan los años bisiestos?', 'Sí. La calculadora usa el calendario real, así que el 29 de febrero se cuenta cuando cae dentro del periodo.'),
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
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que mide 1,75 m tiene un IMC de 70 ÷ (1,75 × 1,75) = 22,9, dentro del rango normal. Con esa altura, el rango normal va aproximadamente de 56,7 a 76,3 kg.</p>
""",
        "faq": [
            ("¿El IMC vale para niños?", "No directamente. En menores se usan tablas de percentiles según la edad y el sexo."),
            ('¿Cuál es el rango de peso normal para mi altura?', 'Multiplica tu altura en metros al cuadrado por 18,5 y por 24,9. Con 1,75 m sale de unos 56,7 a 76,3 kg.'),
            ('¿Qué son la obesidad de grado I, II y III?', 'La OMS divide la obesidad en tres clases según el IMC: de 30 a 34,9 (clase I), de 35 a 39,9 (clase II) y 40 o más (clase III).'),
        ],
        "relacionadas": ["edad"],
    },
    {
        "slug": "ritmo-carrera",
        "titulo": "Calculadora de ritmo de carrera",
        "titulo_seo": "Calculadora de ritmo de carrera (min/km) y tiempos",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula tu ritmo en minutos por kilómetro y tu velocidad a partir de la distancia y el tiempo. Con estimación para 5K, 10K y maratón.",
        "palabras": ["running", "correr", "min/km", "ritmo", "maraton", "pace"],
        "intro": "Pon la distancia que has corrido y el tiempo que has tardado.",
        "campos": [
            {"id": "km", "etiqueta": "Distancia", "valor": 10, "unidad": "km", "min": 0.1, "paso": 0.1},
            {"id": "h", "etiqueta": "Horas", "valor": 0, "min": 0, "paso": 1},
            {"id": "m", "etiqueta": "Minutos", "valor": 55, "min": 0, "max": 59, "paso": 1},
            {"id": "s", "etiqueta": "Segundos", "valor": 0, "min": 0, "max": 59, "paso": 1},
        ],
        "calculo": r"""
var seg = v.h * 3600 + v.m * 60 + v.s;
if (v.km <= 0 || seg <= 0) return "Pon una distancia y un tiempo mayores que 0.";
var ritmo = seg / v.km;
var mmss = function (t) { t = Math.round(t); var h = Math.floor(t / 3600), m = Math.floor(t % 3600 / 60), s = t % 60; return (h ? h + ":" + String(m).padStart(2, "0") : m) + ":" + String(s).padStart(2, "0"); };
return [["Ritmo", mmss(ritmo) + " min/km", "texto"], ["Velocidad media", v.km / seg * 3600, "num"], ["Tiempo en 5 km a este ritmo", mmss(ritmo * 5), "texto"], ["Tiempo en 10 km", mmss(ritmo * 10), "texto"], ["Media maratón (21,1 km)", mmss(ritmo * 21.0975), "texto"], ["Maratón (42,2 km)", mmss(ritmo * 42.195), "texto"]];
""",
        "explicacion": """
<h2>Ritmo y velocidad</h2>
<p>El ritmo es el tiempo que tardas en recorrer un kilómetro (min/km) y es como se mide en running. La velocidad es lo contrario: kilómetros por hora. El segundo resultado es la velocidad en km/h.</p>
<code class="formula">Ritmo = tiempo / distancia · Velocidad = distancia / tiempo</code>
<p>Las estimaciones para otras distancias suponen que mantienes el mismo ritmo. En distancias largas lo normal es ir algo más lento.</p>
""",
        "faq": [
            ("¿Qué ritmo necesito para bajar de 50 minutos en 10K?", "Un ritmo de 5:00 min/km o más rápido."),
        ],
        "relacionadas": ["velocidad-media", "km-millas"],
    },
    {
        "slug": "velocidad-media",
        "titulo": "Calculadora de velocidad media",
        "titulo_seo": "Velocidad media: calcular km/h con distancia y tiempo",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la velocidad media en km/h, m/s y mph a partir de la distancia y el tiempo de un trayecto, con ejemplos de coche, carrera y maratón.",
        "palabras": ["velocidad", "km/h", "m/s", "distancia tiempo"],
        "intro": "Pon la distancia recorrida y el tiempo empleado.",
        "campos": [
            {"id": "km", "etiqueta": "Distancia", "valor": 120, "unidad": "km", "min": 0, "paso": "any"},
            {"id": "h", "etiqueta": "Horas", "valor": 1, "min": 0, "paso": 1},
            {"id": "m", "etiqueta": "Minutos", "valor": 30, "min": 0, "max": 59, "paso": 1},
        ],
        "calculo": r"""
var horas = v.h + v.m / 60;
if (horas <= 0) return "El tiempo tiene que ser mayor que 0.";
var kmh = v.km / horas;
return [["Velocidad media", kmh.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " km/h", "texto"], ["En metros por segundo", (kmh / 3.6).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m/s", "texto"], ["En millas por hora", (kmh / 1.609344).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " mph", "texto"]];
""",
        "explicacion": """
<h2>Fórmula</h2>
<code class="formula">Velocidad media = distancia / tiempo</code>
<p>Para pasar de km/h a m/s se divide entre 3,6. La velocidad media incluye las paradas y los tramos lentos, así que suele ser más baja que la velocidad a la que vas la mayor parte del tiempo.</p>
<h2>Ejemplos resueltos</h2>
<table><tr><th>Trayecto</th><th>Distancia</th><th>Tiempo</th><th>Velocidad media</th><th>En m/s</th></tr>
<tr><td>Viaje en coche</td><td>120 km</td><td>1 h 30 min</td><td>80 km/h</td><td>22,22 m/s</td></tr>
<tr><td>Viaje largo con paradas</td><td>300 km</td><td>3 h 20 min</td><td>90 km/h</td><td>25 m/s</td></tr>
<tr><td>Carrera de 10 km</td><td>10 km</td><td>50 min</td><td>12 km/h</td><td>3,33 m/s</td></tr>
<tr><td>Maratón</td><td>42,195 km</td><td>3 h 30 min</td><td>12,06 km/h</td><td>3,35 m/s</td></tr>
</table>
<p>Paso a paso con el segundo ejemplo: 3 h 20 min son 3 + 20/60 = 3,333 horas. 300 / 3,333 = 90 km/h, y 90 / 3,6 = 25 m/s.</p>
<p>Un error frecuente es hacer la media de las velocidades. Si vas 100 km a 50 km/h y vuelves a 100 km/h, la media no es 75 km/h: tardas 2 h + 1 h = 3 h en 200 km, así que la velocidad media es 66,67 km/h.</p>
""",
        "faq": [
            ("¿Cuánto tardo en hacer 300 km a 100 km/h de media?", "3 horas. Para calcular el tiempo, divide la distancia entre la velocidad."),
            ("¿Cómo calculo la distancia si sé la velocidad y el tiempo?", "Multiplica: distancia = velocidad × tiempo. A 90 km/h durante 2 h 30 min (2,5 h) recorres 225 km."),
            ("¿Cómo paso m/s a km/h?", "Multiplica por 3,6. Por ejemplo, 10 m/s son 36 km/h. Para pasar de km/h a m/s, divide entre 3,6."),
        ],
        "relacionadas": ["ritmo-carrera", "coste-viaje-coche"],
    },
    {
        "slug": "actualizacion-alquiler",
        "titulo": "Calculadora de actualización del alquiler",
        "titulo_seo": "Actualizar el alquiler con el IPC o el IRAV: calculadora",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la subida de tu alquiler con el IPC, el índice de referencia del INE (IRAV) u otro porcentaje: nueva renta, subida al mes y al año.",
        "palabras": ["subida alquiler", "ipc alquiler", "renta", "actualizar alquiler", "irav", "indice de referencia alquiler", "subir alquiler ipc"],
        "intro": "Pon lo que pagas ahora y el porcentaje de actualización que marca tu contrato (normalmente el IPC o un índice oficial).",
        "campos": [
            {"id": "renta", "etiqueta": "Alquiler mensual actual", "valor": 800, "unidad": "€", "min": 0, "paso": 10},
            {"id": "pct", "etiqueta": "Porcentaje de actualización", "valor": 3, "unidad": "%", "paso": 0.1},
        ],
        "calculo": r"""
var nueva = v.renta * (1 + v.pct / 100);
return [["Nuevo alquiler mensual", nueva, "eur"], ["Subida al mes", nueva - v.renta, "eur"], ["Subida al año", (nueva - v.renta) * 12, "eur"]];
""",
        "explicacion": """
<h2>Cómo se actualiza un alquiler</h2>
<p>La renta se multiplica por 1 más el porcentaje de actualización. El índice que se aplica (IPC, otro índice oficial o una cifra fija) lo indica el contrato.</p>
<code class="formula">Nueva renta = renta actual × (1 + porcentaje)</code>
<p>En España la ley ha puesto en algunos años límites a estas subidas. Antes de aplicar la actualización, comprueba el índice y el límite vigentes en la web del INE o del Ministerio de Vivienda.</p>
""",
        "faq": [
            ("¿Cuándo se puede actualizar el alquiler?", "Normalmente una vez al año, en la fecha en que se cumple cada anualidad del contrato, y solo si el contrato lo prevé."),
            ("¿Qué es el IRAV?", "Es el Índice de Referencia de Arrendamientos de Vivienda, que el INE publica cada mes desde enero de 2025 junto con el IPC. La Ley 12/2023, por el derecho a la vivienda, lo fija como límite de referencia para actualizar la renta (artículo 18 de la Ley de Arrendamientos Urbanos). Consulta el valor del mes que te toca en ine.es y escríbelo aquí como porcentaje."),
            ("¿Qué porcentaje tengo que poner?", "El que diga tu contrato: la variación anual del IPC, el IRAV del INE o una cifra fija. Si el contrato no dice otra cosa, se usa la variación anual del último dato publicado en la fecha de la actualización."),
        ],
        "relacionadas": ["inflacion", "rentabilidad-alquiler"],
    },
    {
        "slug": "fecha-parto",
        "titulo": "Calculadora de fecha probable de parto",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la fecha probable de parto y las semanas de embarazo a partir de la fecha de la última regla.",
        "palabras": ["embarazo", "semanas de embarazo", "fecha de parto", "fpp", "ultima regla"],
        "intro": "Introduce el primer día de la última regla y la duración habitual de tu ciclo.",
        "campos": [
            {"id": "fur", "etiqueta": "Primer día de la última regla", "tipo": "fecha", "valor": "2026-09-01"},
            {"id": "ciclo", "etiqueta": "Duración del ciclo", "valor": 28, "unidad": "días", "min": 20, "max": 45, "paso": 1},
        ],
        "calculo": r"""
var a = new Date(v.fur + "T00:00:00");
if (isNaN(a)) return "Elige la fecha de la última regla.";
var fpp = new Date(a); fpp.setDate(fpp.getDate() + 280 + (v.ciclo - 28));
var hoy = new Date(); hoy.setHours(0, 0, 0, 0);
var dias = Math.round((hoy - a) / 86400000) - (v.ciclo - 28);
var sem = dias >= 0 ? Math.floor(dias / 7) + " semanas y " + (dias % 7) + " días" : "—";
var tri = dias < 0 ? "—" : dias < 98 ? "Primer trimestre" : dias < 189 ? "Segundo trimestre" : "Tercer trimestre";
return [["Fecha probable de parto", fpp.toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" }), "texto"], ["Semanas de embarazo hoy", sem, "texto"], ["Trimestre", tri, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usa la regla de Naegele: la fecha probable de parto es 280 días (40 semanas) después del primer día de la última regla, con un ajuste si tu ciclo no dura 28 días.</p>
<p>Es una estimación: solo una pequeña parte de los partos ocurre justo ese día, y la fecha que dé la ecografía del primer trimestre es más fiable. Tu matrona o tu ginecólogo te confirmarán las fechas.</p>
""",
        "faq": [
            ("¿Las semanas se cuentan desde la concepción?", "No. Se cuentan desde el primer día de la última regla, unas dos semanas antes de la concepción."),
        ],
        "relacionadas": ["dias-entre-fechas", "edad"],
    },
    {
        "slug": "coste-coche-electrico-vs-gasolina",
        "titulo": "Coche eléctrico o de gasolina: calculadora de costes",
        "categoria": "dia-a-dia",
        "descripcion": "Compara el coste por kilómetro de un coche eléctrico y uno de gasolina, el ahorro al año y en cuántos años recuperas la diferencia de precio.",
        "palabras": ["coche electrico", "gasolina", "coste por km", "ahorro coche electrico", "recarga"],
        "intro": "Pon los kilómetros que haces, lo que consume cada coche y lo que pagas por la electricidad y la gasolina.",
        "campos": [
            {"id": "km", "etiqueta": "Kilómetros al año", "valor": 15000, "unidad": "km", "min": 0, "paso": 500},
            {"id": "ce", "etiqueta": "Consumo del eléctrico", "valor": 16, "unidad": "kWh/100 km", "min": 0, "paso": 0.5},
            {"id": "pe", "etiqueta": "Precio de la electricidad al cargar", "valor": 0.15, "unidad": "€/kWh", "min": 0, "paso": 0.01, "ayuda": "En casa con tarifa nocturna suele estar entre 0,10 y 0,20 €/kWh; en cargadores rápidos, bastante más."},
            {"id": "cg", "etiqueta": "Consumo del de gasolina", "valor": 6.5, "unidad": "l/100 km", "min": 0, "paso": 0.1},
            {"id": "pg", "etiqueta": "Precio de la gasolina", "valor": 1.55, "unidad": "€/l", "min": 0, "paso": 0.01},
            {"id": "me", "etiqueta": "Mantenimiento anual del eléctrico", "valor": 250, "unidad": "€", "min": 0, "paso": 25},
            {"id": "mg", "etiqueta": "Mantenimiento anual del de gasolina", "valor": 450, "unidad": "€", "min": 0, "paso": 25},
            {"id": "dif", "etiqueta": "Cuánto más cuesta el eléctrico al comprarlo", "valor": 6000, "unidad": "€", "min": 0, "paso": 500, "ayuda": "Diferencia de precio ya descontadas las ayudas. Pon 0 si cuestan lo mismo."},
        ],
        "calculo": r"""
var kmE = v.ce / 100 * v.pe, kmG = v.cg / 100 * v.pg;
var anualE = kmE * v.km + v.me, anualG = kmG * v.km + v.mg, ahorro = anualG - anualE;
return [["Ahorro al año con el eléctrico", ahorro, "eur"], ["Coste cada 100 km del eléctrico", kmE * 100, "eur"], ["Coste cada 100 km de gasolina", kmG * 100, "eur"],
  ["Años para recuperar la diferencia de precio", ahorro > 0 ? (v.dif > 0 ? v.dif / ahorro : 0) : "No se recupera con estos datos", ahorro > 0 ? "anios" : "texto"],
  ["Coste anual del eléctrico", anualE, "eur0"], ["Coste anual del de gasolina", anualG, "eur0"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coste de energía por kilómetro es el consumo cada 100 km por el precio de la energía, dividido entre 100. Al año le sumamos el mantenimiento: un eléctrico no necesita cambios de aceite, filtros ni embrague y frena menos con las pastillas.</p>
<code class="formula">Coste por km = consumo cada 100 km × precio / 100</code>
<p>Con el ahorro anual vemos cuántos años tardas en recuperar lo que el eléctrico cuesta de más al comprarlo. No incluimos el seguro, el impuesto de circulación (en muchas ciudades es más barato para eléctricos) ni el valor de reventa.</p>
""",
        "faq": [
            ("¿Cuánto gasta un coche eléctrico cada 100 km?", "Un turismo eléctrico normal consume entre 14 y 20 kWh cada 100 km. Mira el dato homologado de tu modelo y súmale un 10-15 % por las pérdidas al cargar."),
            ("¿Sale a cuenta si no puedo cargar en casa?", "Mucho menos: en los cargadores rápidos públicos el kWh puede costar varias veces más que en casa, y el ahorro por kilómetro se reduce o desaparece."),
        ],
        "relacionadas": ["consumo-combustible", "coste-viaje-coche", "consumo-electrico"],
    },
    {
        "slug": "coste-placas-solares",
        "titulo": "Calculadora de amortización de placas solares",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto ahorras con placas solares en casa y en cuántos años se amortizan, según tu consumo, la producción y el precio de la luz.",
        "palabras": ["placas solares", "autoconsumo", "fotovoltaica", "amortizacion", "paneles solares", "excedentes"],
        "intro": "Pon lo que cuesta la instalación, su potencia, tu consumo y lo que pagas por la luz. Te decimos el ahorro anual y los años para recuperar la inversión.",
        "campos": [
            {"id": "coste", "etiqueta": "Coste de la instalación", "valor": 6000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "ayudas", "etiqueta": "Ayudas o deducciones que recibes", "valor": 0, "unidad": "€", "min": 0, "paso": 100},
            {"id": "kwp", "etiqueta": "Potencia de las placas", "valor": 4, "unidad": "kWp", "min": 0, "paso": 0.1},
            {"id": "hsp", "etiqueta": "Producción anual por kWp", "valor": 1500, "unidad": "kWh/kWp", "min": 0, "paso": 50, "ayuda": "En España, entre unos 1.100 kWh en el norte y 1.700 kWh en el sur, con buena orientación."},
            {"id": "consumo", "etiqueta": "Tu consumo de luz al año", "valor": 4000, "unidad": "kWh", "min": 0, "paso": 100, "ayuda": "Lo encontrarás en tu factura o en la web de tu distribuidora."},
            {"id": "auto", "etiqueta": "Parte de la producción que consumes en el momento", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 5, "ayuda": "Sin baterías suele estar entre el 30 % y el 60 %."},
            {"id": "precio", "etiqueta": "Precio de la luz que compras", "valor": 0.15, "unidad": "€/kWh", "min": 0, "paso": 0.01},
            {"id": "exc", "etiqueta": "Compensación por excedentes", "valor": 0.06, "unidad": "€/kWh", "min": 0, "paso": 0.01},
        ],
        "calculo": r"""
var prod = v.kwp * v.hsp;
var auto = Math.min(prod * v.auto / 100, v.consumo), exced = prod - auto;
var compensa = Math.min(exced * v.exc, (v.consumo - auto) * v.precio);
var ahorro = auto * v.precio + compensa, neto = v.coste - v.ayudas;
if (ahorro <= 0) return "Con estos datos las placas no ahorran nada. Revisa la potencia y la producción.";
var a25 = 0;
for (var k = 0; k < 25; k++) a25 += ahorro * Math.pow(0.995, k);
return [["Ahorro al año", ahorro, "eur"], ["Años para amortizar", neto / ahorro, "anios"], ["Producción anual (kWh)", prod, "int"], ["Energía que consumes de tus placas (kWh)", auto, "int"], ["Beneficio en 25 años", a25 - neto, "eur0"]];
""",
        "explicacion": """
<h2>Cómo se calcula el ahorro</h2>
<p>La producción anual es la potencia de las placas por lo que produce cada kWp al año en tu zona. Una parte la consumes en el momento: esa energía la dejas de comprar y te ahorras su precio entero. El resto, los <strong>excedentes</strong>, se vierte a la red y tu comercializadora te lo descuenta de la factura a un precio más bajo, sin que el descuento pueda superar lo que pagas por la energía que compras.</p>
<code class="formula">Ahorro = energía autoconsumida × precio de compra + excedentes × compensación</code>
<p>Los años de amortización son el coste de la instalación, menos ayudas, dividido entre el ahorro anual. Para el beneficio a 25 años suponemos que las placas pierden un 0,5 % de rendimiento cada año y que el precio de la luz no cambia. La producción real depende de la orientación, la inclinación y las sombras.</p>
""",
        "faq": [
            ("¿Cuántos años tardan en amortizarse?", "En España, una instalación doméstica bien dimensionada suele amortizarse en 5 a 9 años. Si consumes mucha energía de día, antes."),
            ("¿Merece la pena una batería?", "Sube la parte de la producción que aprovechas, pero encarece mucho la instalación. Prueba a subir el porcentaje de autoconsumo y el coste para comparar."),
            ("¿Cuántos kWp necesito?", "Como orientación, divide tu consumo anual entre la producción por kWp de tu zona. Hacer la instalación mucho más grande que tu consumo suele alargar la amortización."),
        ],
        "relacionadas": ["consumo-electrico", "rentabilidad-inversion", "coste-coche-electrico-vs-gasolina"],
    },
    {
        "slug": "potencia-contratada-luz",
        "titulo": "Calculadora de potencia de luz a contratar",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula qué potencia eléctrica contratar en casa sumando los aparatos que usas a la vez, para que no salte el limitador ni pagues de más.",
        "palabras": ["potencia contratada", "kw", "salta el limitador", "potencia luz", "icp", "bajar potencia"],
        "intro": "Pon la potencia de los aparatos que pueden estar encendidos a la vez en el peor momento del día. Pon 0 en los que nunca coinciden con los demás.",
        "campos": [
            {"id": "coc", "etiqueta": "Placa de inducción o vitrocerámica", "valor": 2500, "unidad": "W", "min": 0, "paso": 100, "ayuda": "Cuenta solo los fuegos que usas a la vez: cada uno gasta entre 1.200 y 2.500 W."},
            {"id": "horno", "etiqueta": "Horno", "valor": 0, "unidad": "W", "min": 0, "paso": 100, "ayuda": "Suele estar entre 2.000 y 3.500 W."},
            {"id": "lav", "etiqueta": "Lavadora", "valor": 2000, "unidad": "W", "min": 0, "paso": 100},
            {"id": "lavav", "etiqueta": "Lavavajillas", "valor": 0, "unidad": "W", "min": 0, "paso": 100},
            {"id": "sec", "etiqueta": "Secadora", "valor": 0, "unidad": "W", "min": 0, "paso": 100},
            {"id": "clima", "etiqueta": "Aire acondicionado o bomba de calor", "valor": 1200, "unidad": "W", "min": 0, "paso": 100},
            {"id": "termo", "etiqueta": "Termo eléctrico de agua caliente", "valor": 0, "unidad": "W", "min": 0, "paso": 100},
            {"id": "micro", "etiqueta": "Microondas", "valor": 800, "unidad": "W", "min": 0, "paso": 100},
            {"id": "otros", "etiqueta": "Resto: nevera, luces, televisión, ordenador…", "valor": 500, "unidad": "W", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var w = v.coc + v.horno + v.lav + v.lavav + v.sec + v.clima + v.termo + v.micro + v.otros;
var kw = w / 1000;
var amp = [5, 7.5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 63], i = 0;
while (i < amp.length - 1 && amp[i] * 0.23 < kw) i++;
if (amp[i] * 0.23 < kw) return "Necesitas más de 14,49 kW: en ese caso lo normal es una instalación trifásica. Consulta a un instalador.";
var rec = amp[i] * 0.23;
return [["Potencia recomendada", rec.toLocaleString("es-ES", { maximumFractionDigits: 3 }) + " kW", "texto"], ["Potencia que usas a la vez", kw.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " kW", "texto"], ["Intensidad del limitador", amp[i].toLocaleString("es-ES") + " A", "texto"], ["Margen que te queda", (rec - kw).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " kW", "texto"]];
""",
        "explicacion": """
<h2>Cómo elegir la potencia</h2>
<p>La potencia contratada es la cantidad de electricidad que puedes usar <strong>a la vez</strong>. Si la superas, el contador corta la luz. Por eso no hay que sumar todos los aparatos de la casa, sino solo los que coinciden en el peor momento del día (por ejemplo, cocinando con la lavadora puesta).</p>
<p>Sumamos esas potencias y te proponemos la potencia normalizada inmediatamente superior para una instalación monofásica de 230 V. Cada una corresponde a la intensidad de un interruptor de control:</p>
<code class="formula">Potencia (kW) = intensidad (A) × 230 V / 1.000</code>
<p>Las habituales son 3,45 kW (15 A), 4,6 kW (20 A), 5,75 kW (25 A), 6,9 kW (30 A) y 8,05 kW (35 A). La potencia también fija una parte de tu factura: cada kW de más se paga todos los meses aunque no lo uses.</p>
""",
        "faq": [
            ("¿Cuánta potencia necesita una casa normal?", "Un piso sin calefacción eléctrica suele ir bien con 3,45 o 4,6 kW. Con inducción, aire acondicionado o termo eléctrico, lo normal es entre 4,6 y 6,9 kW."),
            ("¿Puedo bajar la potencia?", "Sí, lo pides a tu comercializadora. Antes, organiza el uso de los aparatos grandes para que no coincidan. La distribuidora puede cobrar derechos de enganche al cambiarla."),
            ("¿Puedo contratar una potencia distinta en horas valle?", "Sí. Con la tarifa con discriminación horaria puedes contratar una potencia para las horas punta y otra mayor para las horas valle, por ejemplo para cargar un coche eléctrico de noche."),
        ],
        "relacionadas": ["consumo-electrico", "coste-placas-solares"],
    },
    {
        "slug": "calorias-diarias",
        "titulo": "Calculadora de calorías diarias",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula las calorías orientativas que gasta tu cuerpo al día según tu edad, sexo, peso, altura y actividad física, con la fórmula de Mifflin-St Jeor.",
        "palabras": ["calorias", "kcal", "metabolismo basal", "gasto energetico", "mifflin"],
        "intro": "Una estimación del gasto energético diario de un adulto sano, a partir de su metabolismo basal y su nivel de actividad.",
        "campos": [
            {"id": "sexo", "etiqueta": "Sexo", "tipo": "opciones", "valor": "mujer", "opciones": [("mujer", "Mujer"), ("hombre", "Hombre")]},
            {"id": "edad", "etiqueta": "Edad", "valor": 35, "unidad": "años", "min": 18, "max": 100, "paso": 1},
            {"id": "peso", "etiqueta": "Peso", "valor": 65, "unidad": "kg", "min": 30, "paso": 0.5},
            {"id": "altura", "etiqueta": "Altura", "valor": 165, "unidad": "cm", "min": 120, "paso": 1},
            {"id": "act", "etiqueta": "Actividad física", "tipo": "opciones", "valor": 1.375,
             "opciones": [(1.2, "Sedentaria (poco o nada de ejercicio)"), (1.375, "Ligera (ejercicio 1-3 días por semana)"), (1.55, "Moderada (3-5 días por semana)"), (1.725, "Alta (6-7 días por semana)"), (1.9, "Muy alta (trabajo físico o entrenos dobles)")]},
        ],
        "calculo": r"""
if (!(v.peso > 0) || !(v.altura > 0) || !(v.edad > 0)) return "Rellena la edad, el peso y la altura.";
if (v.edad < 18) return "Esta fórmula es para adultos. Para menores, consulta con su pediatra.";
var mb = 10 * v.peso + 6.25 * v.altura - 5 * v.edad + (v.sexo === "hombre" ? 5 : -161);
return [["Calorías diarias para mantener tu peso (kcal)", mb * v.act, "int"], ["Metabolismo basal (kcal)", mb, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero estimamos tu <strong>metabolismo basal</strong>: la energía que gasta el cuerpo en reposo para respirar, mantener la temperatura y hacer funcionar los órganos. Usamos la ecuación de Mifflin-St Jeor (1990), una de las más utilizadas en nutrición:</p>
<code class="formula">Mujeres: 10 × peso + 6,25 × altura − 5 × edad − 161 · Hombres: … + 5</code>
<p>Después lo multiplicamos por un factor según tu actividad física, de 1,2 (sedentaria) a 1,9 (muy alta), para obtener las calorías que gastas en un día normal.</p>
<p>Es una estimación media con un margen de error de alrededor del 10 %. No sirve para embarazadas, deportistas de élite ni personas con enfermedades que afecten al metabolismo. Para cambiar tu alimentación, consulta con un profesional sanitario o un dietista-nutricionista.</p>
""",
        "faq": [
            ("¿Qué nivel de actividad elijo?", "Si tienes un trabajo de oficina y no haces deporte, sedentaria. Si caminas mucho o entrenas algunos días, ligera o moderada. La mayoría de la gente sobreestima su actividad: ante la duda, elige el nivel inferior."),
            ("¿Es exacto?", "No. Dos personas con los mismos datos pueden gastar cantidades distintas. Úsalo como punto de partida y fíjate en cómo responde tu cuerpo."),
        ],
        "relacionadas": ["imc", "agua-diaria"],
    },
    {
        "slug": "agua-diaria",
        "titulo": "Calculadora de agua que beber al día",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos litros de agua necesitas al día según tu peso y el ejercicio que haces, y compáralo con la referencia de la EFSA.",
        "palabras": ["agua al dia", "litros de agua", "hidratacion", "cuanta agua beber", "vasos de agua"],
        "intro": "Una estimación orientativa del agua que necesita un adulto sano al día, contando la que tomas con la comida y la bebida.",
        "campos": [
            {"id": "sexo", "etiqueta": "Sexo", "tipo": "opciones", "valor": "mujer", "opciones": [("mujer", "Mujer"), ("hombre", "Hombre")]},
            {"id": "peso", "etiqueta": "Peso", "valor": 65, "unidad": "kg", "min": 30, "paso": 0.5},
            {"id": "ejercicio", "etiqueta": "Ejercicio al día", "valor": 0.5, "unidad": "horas", "min": 0, "paso": 0.25},
            {"id": "calor", "etiqueta": "¿Hace calor o sudas mucho?", "tipo": "opciones", "valor": 0, "opciones": [(0, "No"), (0.5, "Sí")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
var total = v.peso * 0.033 + v.ejercicio * 0.5 + v.calor;
var bebida = total * 0.8;
return [["Agua total al día", total.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " litros", "texto"], ["Agua en bebidas (aprox.)", bebida.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " litros", "texto"], ["Vasos de 250 ml", Math.round(bebida / 0.25), "int"], ["Referencia de la EFSA para tu sexo", v.sexo === "hombre" ? "2,5 litros" : "2 litros", "texto"]];
""",
        "explicacion": """
<h2>Cuánta agua necesitamos</h2>
<p>La Autoridad Europea de Seguridad Alimentaria (EFSA) fijó en 2010 una ingesta adecuada de agua total de <strong>2 litros al día para las mujeres</strong> y <strong>2,5 litros para los hombres</strong> adultos, sumando bebidas y alimentos. Alrededor del 20 % suele venir de la comida, así que el resto, un 80 %, se toma bebiendo.</p>
<p>Para ajustarlo a cada persona usamos una regla muy común en nutrición: unos 33 ml por kilo de peso, más medio litro por cada hora de ejercicio y otro medio litro si hace calor o sudas mucho.</p>
<code class="formula">Agua total ≈ 0,033 × peso + 0,5 × horas de ejercicio (+ 0,5 con calor)</code>
<p>Es una orientación para adultos sanos. Si tienes una enfermedad renal o cardiaca, o te han indicado limitar los líquidos, sigue las indicaciones de tu médico.</p>
""",
        "faq": [
            ("¿Cuentan el café, la leche o las infusiones?", "Sí. Todas las bebidas hidratan, aunque lo más recomendable es que la mayor parte sea agua."),
            ("¿Es malo beber demasiada agua?", "En personas sanas es raro tener problemas, pero beber muchísima agua en poco tiempo puede ser peligroso. No hace falta forzarse: la sed y el color de la orina son buenas guías."),
        ],
        "relacionadas": ["calorias-diarias", "imc"],
    },
    {
        "slug": "horas-de-sueno",
        "titulo": "Calculadora de sueño: a qué hora acostarse",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula a qué hora acostarte para despertar al final de un ciclo de sueño, o a qué hora poner el despertador si te acuestas ahora.",
        "palabras": ["ciclos de sueño", "hora de dormir", "a que hora acostarme", "despertador", "dormir 8 horas"],
        "intro": "Dormimos en ciclos de unos 90 minutos. Despertar al final de uno, y no en mitad de un sueño profundo, ayuda a levantarse menos cansado.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres saber?", "tipo": "opciones", "valor": "acostar",
             "opciones": [("acostar", "A qué hora acostarme (sé a qué hora me levanto)"), ("levantar", "A qué hora levantarme (sé a qué hora me acuesto)")]},
            {"id": "hora", "etiqueta": "Hora a la que te levantas", "valor": 7, "unidad": "h", "min": 0, "max": 23, "paso": 1,
             "segun": {"modo": {"acostar": "Hora a la que te levantas", "levantar": "Hora a la que te acuestas"}}},
            {"id": "min", "etiqueta": "Minutos", "valor": 0, "unidad": "min", "min": 0, "max": 59, "paso": 5},
            {"id": "dormirse", "etiqueta": "Minutos que tardas en dormirte", "valor": 15, "unidad": "min", "min": 0, "max": 120, "paso": 5},
        ],
        "calculo": r"""
if (v.hora < 0 || v.hora > 23 || v.min < 0 || v.min > 59) return "Pon una hora entre 0 y 23 y unos minutos entre 0 y 59.";
var t = v.hora * 60 + v.min, s = v.modo === "levantar" ? 1 : -1;
var fmt = function (m) { m = ((Math.round(m) % 1440) + 1440) % 1440; return String(Math.floor(m / 60)).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0"); };
var r = [];
[6, 5, 4].forEach(function (c) {
  var h = c * 1.5;
  r.push([(s > 0 ? "Levántate a las" : "Acuéstate a las") + " (" + String(h).replace(".", ",") + " h de sueño, " + c + " ciclos)", fmt(t + s * (c * 90 + v.dormirse)), "texto"]);
});
return r;
""",
        "explicacion": """
<h2>Cómo funcionan los ciclos de sueño</h2>
<p>Durante la noche pasamos varias veces por las fases de sueño ligero, profundo y REM. Cada vuelta completa dura de media unos 90 minutos, aunque varía entre personas y a lo largo de la noche. Si suena el despertador en plena fase profunda, es más fácil levantarse aturdido.</p>
<code class="formula">Hora de acostarse = hora de levantarse − ciclos × 90 min − tiempo en dormirte</code>
<p>Te proponemos horas para dormir 6 ciclos (9 h), 5 ciclos (7 h 30 min) o 4 ciclos (6 h). Las recomendaciones médicas para adultos son de 7 a 9 horas cada noche, así que lo ideal es elegir 5 o 6 ciclos.</p>
""",
        "faq": [
            ("¿Es mejor dormir 7,5 horas que 8?", "No necesariamente. Los 90 minutos son una media; lo importante es dormir lo suficiente y con horarios regulares. Prueba y fíjate en cómo te levantas."),
            ("¿Cuánto tarda la gente en dormirse?", "Lo normal es entre 10 y 20 minutos. Si sueles tardar más, cámbialo en el campo correspondiente."),
        ],
        "relacionadas": ["edad", "dias-entre-fechas"],
    },
    {
        "slug": "dias-laborables-hasta",
        "titulo": "Calculadora de días laborables hasta una fecha",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos días laborables quedan desde hoy hasta una fecha, sin contar fines de semana y restando los festivos que indiques.",
        "palabras": ["dias laborables", "dias habiles", "cuantos dias quedan", "dias de trabajo", "festivos"],
        "intro": "Elige las fechas y, si quieres, cuántos festivos caen entre medias. Te decimos los días laborables de lunes a viernes.",
        "campos": [
            {"id": "desde", "etiqueta": "Desde", "tipo": "fecha", "valor": "hoy"},
            {"id": "hasta", "etiqueta": "Hasta (incluido)", "tipo": "fecha", "valor": "2027-06-30"},
            {"id": "hoy", "etiqueta": "¿Cuento el primer día?", "tipo": "opciones", "valor": 0, "opciones": [(0, "No, empiezo a contar al día siguiente"), (1, "Sí, también cuenta")]},
            {"id": "sab", "etiqueta": "¿Trabajas los sábados?", "tipo": "opciones", "valor": 0, "opciones": [(0, "No, de lunes a viernes"), (1, "Sí, de lunes a sábado")]},
            {"id": "festivos", "etiqueta": "Festivos entre las dos fechas (que no caigan en fin de semana)", "valor": 0, "unidad": "días", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var f = function (s) { var p = String(s).split("-"); return Date.UTC(+p[0], p[1] - 1, +p[2]); };
var a = f(v.desde), b = f(v.hasta);
if (isNaN(a) || isNaN(b)) return "Elige las dos fechas.";
if (!v.hoy) a += 86400000;
if (b < a) return "La fecha final tiene que ser posterior a la inicial.";
var lab = 0, nat = 0;
for (var t = a; t <= b; t += 86400000) {
  nat++;
  var d = new Date(t).getUTCDay();
  if (d !== 0 && (d !== 6 || v.sab)) lab++;
}
lab = Math.max(0, lab - v.festivos);
return [["Días laborables", lab, "int"], ["Días naturales", nat, "int"], ["Semanas", nat / 7, "num"]];
""",
        "explicacion": """
<h2>Cómo contamos los días</h2>
<p>Recorremos cada día entre las dos fechas y contamos los que caen de lunes a viernes (o de lunes a sábado, si lo eliges). Al final restamos los festivos que nos digas, porque cambian según tu país, tu comunidad y tu municipio.</p>
<code class="formula">Días laborables = días de lunes a viernes − festivos</code>
<p>Para plazos legales o administrativos, comprueba qué días se consideran hábiles: en los trámites con la Administración en España, por ejemplo, los sábados, domingos y festivos no cuentan.</p>
""",
        "faq": [
            ("¿Cuántos días laborables tiene un año?", "Un año tiene unos 260 días de lunes a viernes. Restando los festivos nacionales, autonómicos y locales de España (hasta 14 al año), quedan unos 246-248."),
            ("¿Por qué no restáis los festivos automáticamente?", "Porque cada comunidad autónoma y cada municipio tiene los suyos. Mira el calendario laboral de tu zona y pon cuántos caen entre semana."),
        ],
        "relacionadas": ["dias-entre-fechas", "edad", "vacaciones-proporcionales"],
    },
    {
        "slug": "sumar-dias-fecha",
        "titulo": "Calculadora para sumar o restar días a una fecha",
        "titulo_seo": "Sumar o restar días, semanas o meses a una fecha",
        "categoria": "dia-a-dia",
        "descripcion": "Suma o resta días, días laborables, semanas, meses o años a una fecha y descubre qué día cae. Útil para plazos y vencimientos.",
        "palabras": ["sumar dias", "restar dias", "fecha dentro de", "plazo", "vencimiento", "dias habiles"],
        "intro": "Elige la fecha de partida, si quieres sumar o restar y cuánto tiempo. Te decimos la fecha que resulta y qué día de la semana es.",
        "campos": [
            {"id": "f", "etiqueta": "Fecha de partida", "tipo": "fecha", "valor": "hoy"},
            {"id": "op", "etiqueta": "Operación", "tipo": "opciones", "valor": 1, "opciones": [(1, "Sumar"), (-1, "Restar")]},
            {"id": "n", "etiqueta": "Cantidad", "valor": 30, "min": 0, "paso": 1},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "d",
             "opciones": [("d", "Días naturales"), ("l", "Días laborables (lunes a viernes)"), ("s", "Semanas"), ("m", "Meses"), ("a", "Años")]},
        ],
        "calculo": r"""
var p = String(v.f).split("-");
if (p.length !== 3) return "Elige una fecha.";
var y = +p[0], mo = +p[1] - 1, d = +p[2];
var n = Math.round(v.n), s = v.op < 0 ? -1 : 1;
if (!(n >= 0)) return "Escribe una cantidad válida.";
var r;
if (v.u === "d") r = new Date(y, mo, d + s * n);
else if (v.u === "s") r = new Date(y, mo, d + s * 7 * n);
else if (v.u === "m" || v.u === "a") {
  var meses = v.u === "m" ? n : n * 12;
  var tm = mo + s * meses, ty = y + Math.floor(tm / 12); tm = ((tm % 12) + 12) % 12;
  var ult = new Date(ty, tm + 1, 0).getDate();
  r = new Date(ty, tm, Math.min(d, ult));
} else {
  r = new Date(y, mo, d); var k = 0;
  while (k < n) { r.setDate(r.getDate() + s); var w = r.getDay(); if (w !== 0 && w !== 6) k++; }
}
var ini = new Date(y, mo, d);
var dias = Math.round((r - ini) / 86400000);
var larga = r.toLocaleDateString("es-ES", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
return [["Fecha resultante", larga, "texto"], ["En formato corto", r.toLocaleDateString("es-ES"), "texto"], ["Días naturales de diferencia", Math.abs(dias), "dias"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con <strong>días naturales</strong> y <strong>semanas</strong> se cuentan todos los días del calendario (una semana son 7 días). Con <strong>días laborables</strong> solo se cuentan los días de lunes a viernes: se avanza día a día y se saltan los sábados y domingos.</p>
<p>Con <strong>meses</strong> y <strong>años</strong> se mantiene el mismo día del mes. Si ese día no existe en el mes de destino (por ejemplo, 31 de enero más un mes), se toma el último día de ese mes (28 o 29 de febrero).</p>
<p>La calculadora no descuenta los festivos, porque cambian según la comunidad autónoma y el municipio. Si tu plazo es en días hábiles, añade a mano los festivos que caigan entre medias.</p>
""",
        "faq": [
            ("¿Qué día será dentro de 90 días?", "Elige la fecha de hoy, «Sumar», 90 y «Días naturales». La calculadora te da la fecha y el día de la semana."),
            ("¿Los días hábiles incluyen los sábados?", "Depende del trámite. En los plazos administrativos de España los sábados son inhábiles, igual que los domingos y los festivos. Esta calculadora cuenta de lunes a viernes, sin festivos."),
            ("¿Qué pasa si sumo un mes al 31 de enero?", "Como febrero no tiene 31 días, el resultado es el último día de febrero: el 28, o el 29 si el año es bisiesto."),
        ],
        "relacionadas": ["dias-entre-fechas", "dias-laborables-hasta", "edad"],
    },
    {
        "slug": "calculadora-horas",
        "titulo": "Calculadora de horas y minutos",
        "titulo_seo": "Sumar y restar horas y minutos: calculadora de horas",
        "categoria": "dia-a-dia",
        "descripcion": "Suma o resta horas y minutos al instante. Te da el resultado en horas y minutos, en horas decimales y en minutos totales.",
        "palabras": ["sumar horas", "restar horas", "horas y minutos", "horas decimales", "calcular horas trabajadas"],
        "intro": "Escribe las dos cantidades de tiempo y elige si quieres sumarlas o restarlas.",
        "campos": [
            {"id": "h1", "etiqueta": "Primer tiempo: horas", "valor": 7, "min": 0, "paso": 1},
            {"id": "m1", "etiqueta": "Primer tiempo: minutos", "valor": 45, "min": 0, "paso": 1},
            {"id": "op", "etiqueta": "Operación", "tipo": "opciones", "valor": 1, "opciones": [(1, "Sumar"), (-1, "Restar")]},
            {"id": "h2", "etiqueta": "Segundo tiempo: horas", "valor": 2, "min": 0, "paso": 1},
            {"id": "m2", "etiqueta": "Segundo tiempo: minutos", "valor": 30, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var a = v.h1 * 60 + v.m1, b = v.h2 * 60 + v.m2;
var t = v.op < 0 ? a - b : a + b;
var neg = t < 0, x = Math.abs(t);
var h = Math.floor(x / 60), m = Math.round(x - h * 60);
if (m === 60) { h++; m = 0; }
var txt = (neg ? "−" : "") + h + " h " + (m < 10 ? "0" : "") + m + " min";
var aviso = x >= 1440 ? Math.floor(x / 1440) + " días y " + (h % 24) + " h " + (m < 10 ? "0" : "") + m + " min" : "Menos de un día";
return [["Resultado", txt, "texto"], ["En horas decimales", t / 60, "horas"], ["En minutos", t, "num"], ["En días y horas", aviso, "texto"]];
""",
        "explicacion": """
<h2>Cómo se suman las horas</h2>
<p>Las horas no son decimales: una hora tiene 60 minutos. Por eso la calculadora pasa los dos tiempos a minutos, los suma o los resta y vuelve a convertir el resultado en horas y minutos.</p>
<code class="formula">minutos totales = horas × 60 + minutos · horas decimales = minutos totales / 60</code>
<p>Las <strong>horas decimales</strong> sirven para multiplicar por un precio por hora: 7 h 30 min son 7,5 horas. Si el resultado de una resta es negativo, el segundo tiempo era mayor que el primero.</p>
<h2>Ejemplos resueltos</h2>
<table><tr><th>Operación</th><th>Resultado</th><th>Horas decimales</th><th>Minutos</th></tr>
<tr><td>7 h 45 min + 2 h 30 min</td><td>10 h 15 min</td><td>10,25 h</td><td>615</td></tr>
<tr><td>9 h 00 min − 1 h 45 min</td><td>7 h 15 min</td><td>7,25 h</td><td>435</td></tr>
<tr><td>38 h 20 min + 4 h 50 min</td><td>43 h 10 min</td><td>43,17 h</td><td>2.590</td></tr>
<tr><td>2 h 15 min − 3 h 00 min</td><td>−0 h 45 min</td><td>−0,75 h</td><td>−45</td></tr>
</table>
<p>Primer ejemplo: 7 h 45 min son 465 minutos y 2 h 30 min son 150. La suma da 615 minutos, y 615 / 60 = 10 horas y 15 minutos sobrantes.</p>
<p>Para sumar las horas de toda una semana, ve sumando de dos en dos: suma el lunes y el martes, y al resultado súmale el miércoles, y así sucesivamente.</p>
""",
        "faq": [
            ("¿Cuánto son 7 h 45 min más 2 h 30 min?", "10 h 15 min (615 minutos, o 10,25 horas decimales)."),
            ("¿Cómo paso 1 h 20 min a horas decimales?", "Divide los minutos entre 60: 20 / 60 = 0,33. Son 1,33 horas."),
            ("¿Puedo poner más de 59 minutos?", "Sí. La calculadora los convierte: 90 minutos cuentan como 1 h 30 min."),
            ("¿Cómo calculo las horas trabajadas en un día?", "Resta la hora de entrada a la de salida y después resta el descanso. De 8:00 a 17:30 son 9 h 30 min; con 1 h para comer, quedan 8 h 30 min (8,5 horas)."),
        ],
        "relacionadas": ["sueldo-por-hora", "horas-extra", "dias-entre-fechas"],
    },
    {
        "slug": "dia-de-la-semana",
        "titulo": "Qué día de la semana fue o será una fecha",
        "titulo_seo": "¿Qué día de la semana fue? Calculadora de día de la semana",
        "categoria": "dia-a-dia",
        "descripcion": "Descubre qué día de la semana fue o será cualquier fecha, el número de semana, el día del año y si el año es bisiesto.",
        "palabras": ["que dia fue", "que dia cae", "dia de la semana", "numero de semana", "bisiesto", "dia del año"],
        "intro": "Elige una fecha, pasada o futura, y te decimos en qué día de la semana cae.",
        "campos": [
            {"id": "f", "etiqueta": "Fecha", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var p = String(v.f).split("-");
if (p.length !== 3) return "Elige una fecha.";
var y = +p[0], mo = +p[1] - 1, d = +p[2];
var f = new Date(y, mo, d);
var dias = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
var doy = Math.round((Date.UTC(y, mo, d) - Date.UTC(y, 0, 1)) / 86400000) + 1;
var t = new Date(Date.UTC(y, mo, d)); var wd = t.getUTCDay() || 7;
t.setUTCDate(t.getUTCDate() + 4 - wd);
var iy = t.getUTCFullYear();
var sem = Math.ceil(((t - Date.UTC(iy, 0, 1)) / 86400000 + 1) / 7);
var bis = (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
var hoy = new Date(); hoy.setHours(0, 0, 0, 0);
var dif = Math.round((f - hoy) / 86400000);
var rel = dif === 0 ? "Es hoy" : dif > 0 ? "Dentro de " + dif.toLocaleString("es-ES") + " días" : "Hace " + (-dif).toLocaleString("es-ES") + " días";
return [["Día de la semana", dias[f.getDay()], "texto"], ["Semana del año (ISO)", sem + (iy !== y ? " (de " + iy + ")" : ""), "texto"], ["Día del año", doy, "int"], ["¿Año bisiesto?", bis ? "Sí, " + y + " tiene 366 días" : "No, " + y + " tiene 365 días", "texto"], ["Respecto a hoy", rel, "texto"]];
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>La calculadora usa el calendario gregoriano, el que se usa hoy en casi todo el mundo, y lo aplica también a fechas antiguas. Para fechas anteriores a 1582, cuando se adoptó este calendario, el día de la semana puede no coincidir con el que figura en documentos de la época.</p>
<p>El <strong>número de semana</strong> sigue la norma ISO 8601, la habitual en Europa: las semanas empiezan en lunes y la semana 1 es la que contiene el primer jueves del año. Por eso los primeros días de enero pueden pertenecer a la última semana del año anterior.</p>
<p>Un año es <strong>bisiesto</strong> si es divisible entre 4, salvo los que terminan en 00, que solo lo son si son divisibles entre 400 (2000 sí lo fue, 1900 no).</p>
""",
        "faq": [
            ("¿Qué día de la semana nací?", "Elige tu fecha de nacimiento y verás el día de la semana en el primer resultado."),
            ("¿Por qué el 1 de enero puede estar en la semana 52 o 53?", "Porque, según la norma ISO, la semana 1 es la que contiene el primer jueves del año. Si el 1 de enero cae en viernes, sábado o domingo, pertenece a la última semana del año anterior."),
            ("¿Cuándo es el próximo año bisiesto?", "Después de 2024, el siguiente es 2028."),
        ],
        "relacionadas": ["dias-entre-fechas", "sumar-dias-fecha", "edad"],
    },
    {
        "slug": "edad-perro",
        "titulo": "Calculadora de la edad de un perro en años humanos",
        "titulo_seo": "Edad de un perro en años humanos según su tamaño",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la edad de tu perro en años humanos según su tamaño. Mucho más realista que la vieja regla de multiplicar por 7.",
        "palabras": ["edad perro", "años de perro", "años humanos", "edad canina", "cuantos años tiene mi perro"],
        "intro": "Pon la edad de tu perro y su tamaño de adulto. Los perros grandes envejecen más deprisa que los pequeños.",
        "campos": [
            {"id": "a", "etiqueta": "Edad del perro", "valor": 5, "unidad": "años", "min": 0, "paso": "any", "ayuda": "Para cachorros, usa decimales: 6 meses son 0,5 años."},
            {"id": "t", "etiqueta": "Tamaño de adulto", "tipo": "opciones", "valor": "m",
             "opciones": [("p", "Pequeño (hasta 10 kg)"), ("m", "Mediano (10 a 25 kg)"), ("g", "Grande (25 a 45 kg)"), ("x", "Gigante (más de 45 kg)")]},
        ],
        "calculo": r"""
var a = v.a;
if (!(a >= 0)) return "Escribe la edad del perro.";
var k = { p: 4, m: 5, g: 6, x: 7 }[v.t];
var y1 = v.t === "x" ? 12 : 15, y2 = v.t === "x" ? 22 : 24;
var h = a <= 1 ? a * y1 : a <= 2 ? y1 + (a - 1) * (y2 - y1) : y2 + (a - 2) * k;
var etapa = a < 1 ? "Cachorro" : a < 3 ? "Joven" : h < 56 ? "Adulto" : "Sénior";
var epi = a > 0 ? 16 * Math.log(a) + 31 : 0;
return [["Edad en años humanos", h, "num"], ["Etapa de vida", etapa, "texto"], ["Con la vieja regla del ×7", a * 7, "num"], ["Con la fórmula epigenética (16·ln(edad) + 31)", a >= 1 ? epi.toLocaleString("es-ES", { maximumFractionDigits: 1 }) : "Solo vale a partir de 1 año", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los perros maduran muy deprisa: al año ya son adultos jóvenes. Por eso el primer año equivale a unos 15 años humanos y el segundo, a unos 9 más (24 en total). A partir de ahí, cada año de perro suma de 4 a 7 años humanos según el tamaño: los perros pequeños viven más y envejecen más despacio que los grandes.</p>
<code class="formula">a partir de 2 años: edad humana = 24 + (edad − 2) × (4 pequeño · 5 mediano · 6 grande · 7 gigante)</code>
<p>En los perros gigantes, el primer año se cuenta como 12 y el segundo, como 10 más, porque maduran algo más tarde.</p>
<p>También te mostramos la <strong>fórmula epigenética</strong> publicada en 2020 por investigadores de la Universidad de California en San Diego (16 × ln(edad) + 31), que se basa en cambios en el ADN de labradores. Todas son aproximaciones: la salud, la raza y los cuidados influyen mucho.</p>
""",
        "faq": [
            ("¿Es verdad que un año de perro son siete humanos?", "No. Es una simplificación: el primer año equivale a unos 15 años humanos y después el ritmo depende del tamaño."),
            ("¿Cuántos años humanos tiene un perro de 10 años?", "Con esta calculadora, unos 56 si es pequeño, 64 si es mediano, 72 si es grande y 78 si es gigante."),
            ("¿Cuándo se considera sénior un perro?", "Depende del tamaño: los grandes, hacia los 6 o 7 años; los pequeños, hacia los 9 o 10. Tu veterinario te dirá cuándo conviene hacer revisiones más a menudo."),
        ],
        "relacionadas": ["edad", "dias-entre-fechas"],
    },
    {
        "slug": "coste-coche-al-ano",
        "titulo": "Calculadora del coste de tener un coche al año",
        "titulo_seo": "Cuánto cuesta mantener un coche al año: calculadora de gastos",
        "categoria": "dia-a-dia",
        "descripcion": "Suma lo que te cuesta de verdad tu coche: combustible, seguro, impuesto, ITV, mantenimiento, aparcamiento y pérdida de valor.",
        "palabras": ["coste coche", "mantener un coche", "gastos coche", "cuanto cuesta un coche al año", "coste por kilometro"],
        "intro": "Rellena los gastos de tu coche. Pon 0 en los que no tengas. Las cifras que vienen por defecto son solo un ejemplo.",
        "campos": [
            {"id": "km", "etiqueta": "Kilómetros que haces al año", "valor": 12000, "unidad": "km", "min": 0, "paso": 500},
            {"id": "cons", "etiqueta": "Consumo medio", "valor": 6, "unidad": "l/100 km", "min": 0, "paso": "any", "ayuda": "Si es eléctrico, pon los kWh/100 km y el precio del kWh abajo."},
            {"id": "precio", "etiqueta": "Precio del combustible", "valor": 1.5, "unidad": "€/litro", "min": 0, "paso": "any"},
            {"id": "seguro", "etiqueta": "Seguro al año", "valor": 450, "unidad": "€", "min": 0, "paso": 10},
            {"id": "ivtm", "etiqueta": "Impuesto de circulación al año", "valor": 90, "unidad": "€", "min": 0, "paso": 5},
            {"id": "mant", "etiqueta": "Mantenimiento, revisiones y neumáticos al año", "valor": 500, "unidad": "€", "min": 0, "paso": 10},
            {"id": "itv", "etiqueta": "ITV (prorrateada al año)", "valor": 40, "unidad": "€", "min": 0, "paso": 5},
            {"id": "park", "etiqueta": "Aparcamiento y peajes al mes", "valor": 40, "unidad": "€", "min": 0, "paso": 5},
            {"id": "compra", "etiqueta": "Precio que pagaste por el coche", "valor": 20000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "anios", "etiqueta": "Años que piensas tenerlo", "valor": 10, "unidad": "años", "min": 1, "paso": 1},
            {"id": "resid", "etiqueta": "Lo que valdrá al venderlo", "valor": 4000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "fin", "etiqueta": "Intereses del préstamo al año", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
if (!(v.anios >= 1)) return "Pon cuántos años vas a tener el coche.";
var comb = v.km * v.cons / 100 * v.precio;
var fijos = v.seguro + v.ivtm + v.mant + v.itv + v.park * 12 + v.fin;
var amort = Math.max(0, v.compra - v.resid) / v.anios;
var total = comb + fijos + amort;
return [["Coste total al año", total, "eur"], ["Al mes", total / 12, "eur"], ["Por kilómetro", v.km > 0 ? total / v.km : 0, "eur"], ["Combustible al año", comb, "eur"], ["Gastos fijos al año (seguro, impuesto, ITV, mantenimiento, aparcamiento e intereses)", fijos, "eur"], ["Pérdida de valor al año", amort, "eur"]];
""",
        "explicacion": """
<h2>Qué gastos se suman</h2>
<p>Un coche cuesta mucho más que la gasolina. La calculadora suma tres tipos de gasto:</p>
<ul>
<li><strong>Combustible:</strong> kilómetros al año × consumo / 100 × precio del litro.</li>
<li><strong>Gastos fijos:</strong> seguro, impuesto de circulación (lo fija tu ayuntamiento), ITV, mantenimiento, neumáticos, aparcamiento, peajes e intereses si lo pagas a plazos.</li>
<li><strong>Pérdida de valor (amortización):</strong> lo que pagaste menos lo que valdrá cuando lo vendas, repartido entre los años que lo tengas. Es el gasto que más se olvida y uno de los más grandes.</li>
</ul>
<code class="formula">coste anual = combustible + gastos fijos + (precio − valor de venta) / años</code>
<p>El <strong>coste por kilómetro</strong> te sirve para comparar con otras opciones, como el transporte público, el renting o el coche compartido.</p>
""",
        "faq": [
            ("¿Cuánto cuesta de media tener un coche?", "Depende mucho del coche y del uso. Con los datos de ejemplo (12.000 km al año y un coche de 20.000 €), sale por unos 4.240 € al año, unos 353 € al mes, y casi 1.600 € de eso es lo que pierde de valor."),
            ("¿Cada cuánto se pasa la ITV?", "En turismos particulares, la primera a los 4 años, después cada 2 años hasta los 10 y, a partir de ahí, cada año. Divide su precio entre los años para prorratearla."),
            ("¿Y si mi coche es eléctrico?", "Pon el consumo en kWh/100 km y el precio del kWh en lugar del litro. El resto de gastos se calcula igual."),
        ],
        "relacionadas": ["consumo-combustible", "coste-coche-electrico-vs-gasolina", "coste-viaje-coche"],
    },
    {
        "slug": "cuanto-cuesta-fumar",
        "titulo": "Calculadora de cuánto gastas en tabaco",
        "titulo_seo": "Cuánto dinero gasto fumando: calculadora del gasto en tabaco",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto dinero gastas fumando al mes, al año y en 10 años, y cuánto ahorrarías si lo dejas.",
        "palabras": ["tabaco", "fumar", "dejar de fumar", "gasto tabaco", "cajetillas", "cigarrillos", "ahorro"],
        "intro": "Pon cuántos cigarrillos fumas al día y lo que te cuesta el paquete. Mira cuánto dinero se va en humo.",
        "campos": [
            {"id": "cig", "etiqueta": "Cigarrillos al día", "valor": 10, "min": 0, "paso": 1},
            {"id": "precio", "etiqueta": "Precio del paquete", "valor": 5.5, "unidad": "€", "min": 0, "paso": "any", "ayuda": "Pon el precio de tu marca."},
            {"id": "porpaq", "etiqueta": "Cigarrillos por paquete", "valor": 20, "min": 1, "paso": 1},
            {"id": "anios", "etiqueta": "Años que llevas fumando", "valor": 10, "unidad": "años", "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (!(v.porpaq >= 1)) return "Pon cuántos cigarrillos trae el paquete.";
var dia = v.cig / v.porpaq * v.precio;
var anio = dia * 365;
var fmt = function (x) { return Math.round(x).toLocaleString("es-ES"); };
return [["Gasto al mes", anio / 12, "eur"], ["Gasto al año", anio, "eur"], ["En los próximos 10 años", anio * 10, "eur0"], ["Lo que llevas gastado hasta hoy (aprox.)", anio * v.anios, "eur0"], ["Paquetes al año", fmt(v.cig * 365 / v.porpaq) + " paquetes", "texto"], ["Cigarrillos al año", v.cig * 365, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">gasto diario = cigarrillos al día / cigarrillos por paquete × precio del paquete</code>
<p>A partir del gasto diario sacamos el del mes, el del año (365 días) y el de los próximos 10 años, sin contar posibles subidas del precio del tabaco, que suelen hacer que el gasto real sea mayor. Lo que llevas gastado es una estimación con el precio actual.</p>
<p>Dejar de fumar es una de las mejores decisiones para tu salud, y también para tu bolsillo. Si quieres dejarlo, tu centro de salud puede ayudarte: en España, algunos tratamientos para dejar de fumar están financiados con receta.</p>
""",
        "faq": [
            ("¿Cuánto gasto al año si fumo un paquete al día?", "Con un paquete de 5,50 €, unos 2.008 € al año (167 € al mes)."),
            ("¿Y si fumo tabaco de liar?", "Calcula cuántos cigarrillos te salen de una bolsa y pon el precio de la bolsa (más el papel y los filtros) como «precio del paquete»."),
        ],
        "relacionadas": ["ahorro-objetivo", "interes-compuesto", "dividir-cuenta"],
    },
    {
        "slug": "repartir-gastos-viaje",
        "titulo": "Calculadora para repartir gastos de un viaje entre amigos",
        "titulo_seo": "Repartir gastos de un viaje: quién debe cuánto a quién",
        "categoria": "dia-a-dia",
        "descripcion": "Apunta lo que ha pagado cada uno en el viaje y te decimos quién debe dinero a quién, con el mínimo de pagos posible.",
        "palabras": ["repartir gastos", "gastos viaje", "quien debe a quien", "cuentas amigos", "dividir gastos", "bote"],
        "intro": "Escribe el nombre de cada persona y lo que ha pagado en total, separados por punto y coma. Quien no haya pagado nada, con un 0.",
        "campos": [
            {"id": "datos", "etiqueta": "Quién ha pagado cuánto", "tipo": "texto", "valor": "Ana 120; Luis 45; Marta 0; Pedro 75", "ejemplo": "Por ejemplo: Ana 120; Luis 45,50; Marta 0"},
        ],
        "calculo": r"""
var trozos = String(v.datos || "").split(/[;\n]+/), gente = [];
for (var i = 0; i < trozos.length; i++) {
  var t = trozos[i].trim();
  if (t === "") continue;
  var m = t.match(/^(.*?)[\s:=]+(-?[\d.]*\d(?:,\d+)?)\s*€?$/);
  if (!m || m[1].trim() === "") return "No entiendo «" + t + "». Escribe el nombre y la cantidad, por ejemplo: Ana 120";
  var num = parseFloat(m[2].indexOf(",") >= 0 ? m[2].replace(/\./g, "").replace(",", ".") : m[2]);
  if (!(num >= 0)) return "La cantidad de «" + t + "» no es válida.";
  gente.push({ n: m[1].trim(), p: num });
}
if (gente.length < 2) return "Escribe al menos dos personas, separadas por punto y coma.";
var total = 0;
gente.forEach(function (g) { total += g.p; });
var parte = total / gente.length;
var deben = [], cobran = [];
gente.forEach(function (g) {
  var s = Math.round((g.p - parte) * 100);
  if (s < 0) deben.push({ n: g.n, s: -s }); else if (s > 0) cobran.push({ n: g.n, s: s });
});
deben.sort(function (a, b) { return b.s - a.s; });
cobran.sort(function (a, b) { return b.s - a.s; });
var res = [["Gasto total del viaje", total, "eur"], ["Le toca pagar a cada uno", parte, "eur"]];
var i2 = 0, j = 0, pagos = 0;
while (i2 < deben.length && j < cobran.length) {
  var x = Math.min(deben[i2].s, cobran[j].s);
  if (x > 0) { res.push([deben[i2].n + " paga a " + cobran[j].n, x / 100, "eur"]); pagos++; }
  deben[i2].s -= x; cobran[j].s -= x;
  if (deben[i2].s === 0) i2++;
  if (cobran[j].s === 0) j++;
}
if (pagos === 0) res.push(["Pagos pendientes", "Ninguno: estáis en paz", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se reparten los gastos</h2>
<p>Primero se suma todo lo que ha pagado el grupo y se divide entre el número de personas: eso es lo que le toca poner a cada uno.</p>
<code class="formula">saldo de cada persona = lo que ha pagado − (gasto total / personas)</code>
<p>Quien tiene saldo positivo ha puesto de más y tiene que cobrar; quien lo tiene negativo, debe dinero. Después se emparejan: el que más debe paga al que más tiene que cobrar, y así sucesivamente. De esta forma salen muy pocos pagos (como mucho, uno menos que el número de personas) y nadie tiene que hacer transferencias de ida y vuelta.</p>
<p>Los importes se redondean al céntimo. Si alguna vez sobra o falta un céntimo por el redondeo, no merece la pena discutirlo.</p>
""",
        "faq": [
            ("¿Y si alguien no ha pagado nada?", "Escríbelo con un 0, por ejemplo «Marta 0». Si no lo pones, no se le cuenta en el reparto y los demás pagarán de más."),
            ("¿Puedo poner varios pagos de la misma persona?", "Suma antes lo que ha pagado cada uno (gasolina, cenas, alojamiento…) y escribe solo el total por persona."),
            ("¿Qué pasa si alguien no participó en un gasto?", "Esta calculadora reparte todo a partes iguales. Si un gasto es solo de algunos, repártelo aparte entre ellos y suma el resultado al final."),
        ],
        "relacionadas": ["dividir-cuenta", "coste-viaje-coche"],
    },
    {
        "slug": "litros-pintura",
        "titulo": "Calculadora de pintura: cuántos litros necesito",
        "titulo_seo": "Cuántos litros de pintura necesito para una habitación",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los litros de pintura que necesitas para pintar una habitación según sus medidas, puertas, ventanas y número de manos.",
        "palabras": ["pintura", "litros de pintura", "pintar habitacion", "metros cuadrados pared", "rendimiento pintura", "botes de pintura"],
        "intro": "Mide el largo, el ancho y el alto de la habitación. Descontamos puertas y ventanas y te decimos cuánta pintura comprar.",
        "campos": [
            {"id": "largo", "etiqueta": "Largo de la habitación", "valor": 4, "unidad": "m", "min": 0, "paso": "any"},
            {"id": "ancho", "etiqueta": "Ancho de la habitación", "valor": 3, "unidad": "m", "min": 0, "paso": "any"},
            {"id": "alto", "etiqueta": "Altura de las paredes", "valor": 2.5, "unidad": "m", "min": 0, "paso": "any"},
            {"id": "puertas", "etiqueta": "Número de puertas", "valor": 1, "min": 0, "paso": 1, "ayuda": "Se descuentan 1,6 m² por puerta (0,8 × 2 m)."},
            {"id": "ventanas", "etiqueta": "Número de ventanas", "valor": 1, "min": 0, "paso": 1, "ayuda": "Se descuentan 1,5 m² por ventana."},
            {"id": "techo", "etiqueta": "¿Pintas también el techo?", "tipo": "opciones", "valor": 0, "opciones": [(0, "No, solo las paredes"), (1, "Sí, paredes y techo")]},
            {"id": "manos", "etiqueta": "Número de manos", "valor": 2, "min": 1, "paso": 1},
            {"id": "rend", "etiqueta": "Rendimiento de la pintura", "valor": 10, "unidad": "m²/litro", "min": 1, "paso": "any", "ayuda": "Viene en el bote. Las pinturas plásticas suelen cubrir de 8 a 12 m² por litro y mano."},
        ],
        "calculo": r"""
if (!(v.rend > 0)) return "Pon el rendimiento de la pintura (m² por litro).";
var paredes = 2 * (v.largo + v.ancho) * v.alto - v.puertas * 1.6 - v.ventanas * 1.5;
if (paredes < 0) paredes = 0;
var techo = v.techo == 1 ? v.largo * v.ancho : 0;
var sup = paredes + techo;
var litros = sup * v.manos / v.rend;
var conMargen = litros * 1.1;
return [["Pintura necesaria", litros.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " litros", "texto"], ["Recomendado comprar (con un 10 % de margen)", Math.ceil(conMargen) + " litros", "texto"], ["Superficie de paredes a pintar", paredes.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m²", "texto"], ["Superficie del techo", techo.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m²", "texto"], ["Superficie total por mano", sup.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m²", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La superficie de las paredes es el perímetro de la habitación por su altura. A eso se le restan las puertas y las ventanas, y se le suma el techo si también lo vas a pintar:</p>
<code class="formula">paredes = 2 × (largo + ancho) × alto − puertas × 1,6 − ventanas × 1,5</code>
<code class="formula">litros = superficie × manos / rendimiento (m² por litro)</code>
<p>Recomendamos comprar un <strong>10 % más</strong> para retoques, pérdidas en el rodillo y paredes porosas. Si la pared es nueva, de yeso sin imprimar, o vas a cambiar de un color oscuro a uno claro, puede que necesites una mano más.</p>
""",
        "faq": [
            ("¿Cuánta pintura hace falta para una habitación de 12 m²?", "Una habitación de 4 × 3 m con paredes de 2,5 m, una puerta y una ventana tiene unos 31,9 m² de pared. Con dos manos y una pintura de 10 m²/l, necesitas unos 6,4 litros: compra 8 litros (por ejemplo, un bote de 4 l y dos de 2 l) o un bote de 15 l si vas a pintar más."),
            ("¿Cuántas manos de pintura hay que dar?", "Normalmente dos. Una sola mano solo suele bastar si repintas del mismo color con una pintura de buena calidad."),
            ("¿Dónde veo el rendimiento de la pintura?", "En la etiqueta del bote, en m²/l o en m² por envase. Ten en cuenta que es por mano."),
        ],
        "relacionadas": ["baldosas-suelo", "area-figuras", "regla-de-tres"],
    },
    {
        "slug": "baldosas-suelo",
        "titulo": "Calculadora de baldosas y suelo laminado",
        "titulo_seo": "Cuántas baldosas o metros de suelo laminado necesito",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas baldosas, azulejos o cajas de suelo laminado necesitas para una habitación, con margen para los cortes.",
        "palabras": ["baldosas", "azulejos", "suelo laminado", "tarima", "metros cuadrados", "cajas", "porcelanico", "cuantas baldosas necesito"],
        "intro": "Pon las medidas de la habitación y el tamaño de la baldosa o los m² que trae cada caja de laminado.",
        "campos": [
            {"id": "mat", "etiqueta": "Material", "tipo": "opciones", "valor": "b", "opciones": [("b", "Baldosas o azulejos"), ("l", "Suelo laminado, vinílico o tarima")]},
            {"id": "largo", "etiqueta": "Largo de la habitación", "valor": 4, "unidad": "m", "min": 0, "paso": "any"},
            {"id": "ancho", "etiqueta": "Ancho de la habitación", "valor": 3.5, "unidad": "m", "min": 0, "paso": "any"},
            {"id": "pl", "etiqueta": "Largo de la baldosa", "valor": 60, "unidad": "cm", "min": 0, "paso": "any", "segun": {"mat": {"b": "Largo de la baldosa", "l": None}}},
            {"id": "pa", "etiqueta": "Ancho de la baldosa", "valor": 60, "unidad": "cm", "min": 0, "paso": "any", "segun": {"mat": {"b": "Ancho de la baldosa", "l": None}}},
            {"id": "caja", "etiqueta": "Baldosas por caja", "valor": 4, "min": 0, "paso": 1, "ayuda": "Si no lo sabes, pon 0.", "segun": {"mat": {"b": "Baldosas por caja", "l": "m² que trae cada caja"}}},
            {"id": "margen", "etiqueta": "Margen para cortes y roturas", "valor": 10, "unidad": "%", "min": 0, "paso": 1, "ayuda": "10 % en colocación recta; 15 % en diagonal o espiga."},
        ],
        "calculo": r"""
var area = v.largo * v.ancho;
if (!(area > 0)) return "Pon el largo y el ancho de la habitación.";
var total = area * (1 + v.margen / 100);
var f2 = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m²"; };
var res = [];
if (v.mat === "b") {
  var pieza = v.pl * v.pa / 10000;
  if (!(pieza > 0)) return "Pon el tamaño de la baldosa en centímetros.";
  var n = Math.ceil(total / pieza - 1e-9);
  res.push(["Baldosas necesarias", n, "int"]);
  if (v.caja > 0) res.push(["Cajas", Math.ceil(n / v.caja - 1e-9), "int"]);
  res.push(["Superficie de cada baldosa", f2(pieza), "texto"]);
} else {
  if (!(v.caja > 0)) return "Pon los m² que trae cada caja (viene en la etiqueta).";
  var c = Math.ceil(total / v.caja - 1e-9);
  res.push(["Cajas necesarias", c, "int"]);
  res.push(["m² que compras", f2(c * v.caja), "texto"]);
}
res.push(["Superficie de la habitación", f2(area), "texto"]);
res.push(["Superficie con margen", f2(total), "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica el largo por el ancho de la habitación y se añade un margen para los cortes junto a las paredes y las piezas que se rompen:</p>
<code class="formula">superficie a comprar = largo × ancho × (1 + margen / 100)</code>
<p>Con <strong>baldosas</strong>, esa superficie se divide entre la de una baldosa (largo × ancho en cm / 10.000) y se redondea hacia arriba. Con <strong>suelo laminado</strong> o vinílico, se divide entre los m² de cada caja.</p>
<p>Lo habitual es un 10 % de margen si colocas en recto y un 15 % si colocas en diagonal o en espiga, o si la habitación tiene muchas esquinas. Guarda las piezas que sobren: si un día se rompe una, será difícil encontrar el mismo lote.</p>
<p>Si la habitación no es rectangular, divídela en rectángulos, calcula cada uno y suma los resultados.</p>
""",
        "faq": [
            ("¿Cuántas baldosas de 60 × 60 entran en un metro cuadrado?", "Una baldosa de 60 × 60 cm mide 0,36 m², así que entran 2,78 baldosas por m² (sin contar el margen)."),
            ("¿Cuánto margen dejo para los cortes?", "Un 10 % en colocación recta y un 15 % en diagonal, en espiga o en habitaciones con muchos recovecos."),
            ("¿Se descuentan las juntas?", "No hace falta: con juntas finas la diferencia es muy pequeña y queda cubierta por el margen."),
        ],
        "relacionadas": ["litros-pintura", "area-figuras", "precio-por-kilo"],
    },
    {
        "slug": "gasto-calefaccion",
        "titulo": "Calculadora del gasto de calefacción: gas, eléctrica o bomba de calor",
        "titulo_seo": "Gasto de calefacción: gas, radiadores eléctricos o bomba de calor",
        "categoria": "dia-a-dia",
        "descripcion": "Compara cuánto cuesta al mes calentar tu casa con caldera de gas, radiadores eléctricos o bomba de calor (aerotermia o aire acondicionado).",
        "palabras": ["calefaccion", "gasto calefaccion", "bomba de calor", "aerotermia", "caldera de gas", "radiador electrico", "gas natural"],
        "intro": "Pon los metros de tu casa, cuánto tiempo funciona la calefacción y lo que pagas por el gas y la luz. Las cifras por defecto son solo un ejemplo: usa las de tu factura.",
        "campos": [
            {"id": "m2", "etiqueta": "Superficie que calientas", "valor": 80, "unidad": "m²", "min": 0, "paso": 1},
            {"id": "wm2", "etiqueta": "Aislamiento de la vivienda", "tipo": "opciones", "valor": 80, "opciones": [(60, "Bueno (casa moderna o reformada)"), (80, "Normal"), (110, "Malo (casa antigua, ventanas sin doble cristal)")]},
            {"id": "horas", "etiqueta": "Horas al día que funciona", "valor": 5, "unidad": "h", "min": 0, "max": 24, "paso": "any", "ayuda": "Solo el tiempo que está calentando de verdad: con termostato, suele ser la mitad del tiempo que la tienes encendida."},
            {"id": "dias", "etiqueta": "Días al mes", "valor": 30, "min": 0, "max": 31, "paso": 1},
            {"id": "pgas", "etiqueta": "Precio del gas", "valor": 0.07, "unidad": "€/kWh", "min": 0, "paso": "any", "ayuda": "Término de energía de tu factura de gas, con impuestos."},
            {"id": "pluz", "etiqueta": "Precio de la luz", "valor": 0.15, "unidad": "€/kWh", "min": 0, "paso": "any", "ayuda": "Precio medio del kWh en tu factura de luz, con impuestos."},
            {"id": "rcal", "etiqueta": "Rendimiento de la caldera de gas", "valor": 90, "unidad": "%", "min": 1, "paso": 1, "ayuda": "Caldera de condensación: 95-105 %; caldera estándar: 80-90 %."},
            {"id": "scop", "etiqueta": "Eficiencia de la bomba de calor (SCOP)", "valor": 3.5, "min": 1, "paso": "any", "ayuda": "Viene en la etiqueta energética. Lo normal es entre 3 y 4,5."},
        ],
        "calculo": r"""
var calor = v.m2 * v.wm2 / 1000 * v.horas * v.dias;
if (!(calor >= 0)) return "Revisa los datos.";
var gas = calor / (v.rcal / 100) * v.pgas;
var elec = calor * v.pluz;
var bomba = calor / v.scop * v.pluz;
var op = [["bomba de calor", bomba], ["caldera de gas", gas], ["radiadores eléctricos", elec]].sort(function (a, b) { return a[1] - b[1]; });
return [["Opción más barata", op[0][0].charAt(0).toUpperCase() + op[0][0].slice(1), "texto"], ["Caldera de gas al mes", gas, "eur"], ["Radiadores eléctricos al mes", elec, "eur"], ["Bomba de calor al mes", bomba, "eur"], ["Calor que necesita la casa al mes", Math.round(calor).toLocaleString("es-ES") + " kWh", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero estimamos el calor que necesita tu casa: la potencia de calefacción por metro cuadrado (unos 60 W/m² si está bien aislada, 80 W/m² si es normal y 110 W/m² si está mal aislada) por los metros, las horas y los días:</p>
<code class="formula">calor (kWh) = m² × W/m² / 1000 × horas al día × días</code>
<p>Después vemos cuánta energía hace falta comprar para producir ese calor con cada sistema:</p>
<ul>
<li><strong>Caldera de gas:</strong> calor / rendimiento × precio del gas. Una caldera al 90 % convierte en calor 90 de cada 100 kWh de gas.</li>
<li><strong>Radiadores eléctricos</strong> (y acumuladores, emisores térmicos o estufas): cada kWh de luz da 1 kWh de calor.</li>
<li><strong>Bomba de calor</strong> (aerotermia o aire acondicionado con bomba de calor): saca calor del aire exterior y da de 3 a 4,5 kWh de calor por cada kWh de luz (eso es el SCOP).</li>
</ul>
<p>Es una estimación: el clima de tu zona, la temperatura del termostato y la orientación de la casa cambian mucho el gasto. Para afinar, ajusta las horas hasta que el resultado se parezca a una factura tuya de invierno.</p>
""",
        "faq": [
            ("¿Qué calefacción es más barata?", "Casi siempre la bomba de calor, porque da 3 o 4 veces más calor del que consume en electricidad. Después suele ir el gas natural, y los radiadores eléctricos son lo más caro de usar."),
            ("¿Cuánto gasta la calefacción de un piso de 80 m²?", "Con los datos de ejemplo (aislamiento normal, 5 horas de funcionamiento al día y 30 días), unos 75 € al mes con gas, 144 € con radiadores eléctricos y 41 € con bomba de calor."),
            ("¿A qué temperatura pongo el termostato?", "Entre 19 y 21 °C de día es suficiente para la mayoría. Cada grado de más puede subir el gasto alrededor de un 7 %."),
        ],
        "relacionadas": ["consumo-electrico", "potencia-contratada-luz", "gasto-aire-acondicionado"],
    },
    {
        "slug": "gasto-aire-acondicionado",
        "titulo": "Calculadora del gasto del aire acondicionado",
        "titulo_seo": "Cuánto gasta el aire acondicionado al mes: calculadora",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto gasta tu aire acondicionado en luz al día y al mes según su potencia, su eficiencia (SEER) y las horas de uso.",
        "palabras": ["aire acondicionado", "gasto aire acondicionado", "consumo aire acondicionado", "frigorias", "seer", "split", "cuanto gasta"],
        "intro": "Pon la potencia de frío de tu aparato (en kW o en frigorías) y su SEER, que vienen en la etiqueta energética. Si ya sabes lo que consume en vatios, elige la otra opción.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué dato tienes", "tipo": "opciones", "valor": "kw", "opciones": [("kw", "Potencia de frío en kW y SEER"), ("fr", "Potencia en frigorías y SEER"), ("w", "Consumo eléctrico en vatios")]},
            {"id": "pot", "etiqueta": "Potencia de frío", "valor": 3.5, "min": 0, "paso": "any", "segun": {"modo": {"kw": "Potencia de frío (kW)", "fr": "Potencia de frío (frigorías/hora)", "w": "Consumo eléctrico mientras enfría (W)"}}},
            {"id": "seer", "etiqueta": "Eficiencia (SEER)", "valor": 6, "min": 1, "paso": "any", "ayuda": "En la etiqueta energética. Un equipo A++ tiene un SEER de 6,1 o más.", "segun": {"modo": {"kw": "Eficiencia (SEER)", "fr": "Eficiencia (SEER)", "w": None}}},
            {"id": "horas", "etiqueta": "Horas al día", "valor": 8, "unidad": "h", "min": 0, "max": 24, "paso": "any"},
            {"id": "dias", "etiqueta": "Días al mes", "valor": 30, "min": 0, "max": 31, "paso": 1},
            {"id": "pluz", "etiqueta": "Precio de la luz", "valor": 0.15, "unidad": "€/kWh", "min": 0, "paso": "any", "ayuda": "Precio medio del kWh en tu factura, con impuestos."},
        ],
        "calculo": r"""
var kwElec;
if (v.modo === "w") kwElec = v.pot / 1000;
else {
  if (!(v.seer > 0)) return "Pon el SEER del aparato.";
  var kwFrio = v.modo === "fr" ? v.pot / 860 : v.pot;
  kwElec = kwFrio / v.seer;
}
if (!(kwElec >= 0)) return "Pon la potencia del aparato.";
var kwhDia = kwElec * v.horas;
var kwhMes = kwhDia * v.dias;
return [["Gasto al mes", kwhMes * v.pluz, "eur"], ["Gasto al día", kwhDia * v.pluz, "eur"], ["Por hora de uso", kwElec * v.pluz, "eur"], ["Consumo al mes", kwhMes.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " kWh", "texto"], ["Potencia eléctrica media", Math.round(kwElec * 1000).toLocaleString("es-ES") + " W", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un aire acondicionado no consume su potencia de frío: gracias a la bomba de calor, por cada kWh de electricidad saca varios kWh de calor de la casa. Esa relación es el <strong>SEER</strong> (eficiencia estacional):</p>
<code class="formula">consumo (kW) = potencia de frío (kW) / SEER</code>
<code class="formula">gasto = consumo × horas × días × precio del kWh</code>
<p>Si tu aparato viene en frigorías, se pasan a kW dividiendo entre 860 (1 kW ≈ 860 frigorías/hora). Por ejemplo, un split de 3.000 frigorías tiene unos 3,5 kW de frío.</p>
<p>El SEER es una media de toda la temporada: en los días más calurosos el aparato gasta algo más, y cuando la casa ya está fresca, menos. Para ahorrar, pon el termostato a 25-26 °C, cierra persianas en las horas de sol y limpia los filtros.</p>
""",
        "faq": [
            ("¿Cuánto gasta un aire acondicionado de 3.000 frigorías?", "Con un SEER de 6, unos 0,58 kW mientras funciona. Ocho horas al día durante un mes son unos 140 kWh: unos 21 € con la luz a 0,15 €/kWh."),
            ("¿Qué gasta más, el aire acondicionado o un ventilador?", "El aire acondicionado, con diferencia: un ventilador consume de 30 a 70 W, unas diez veces menos. Pero el ventilador no baja la temperatura, solo mueve el aire."),
            ("¿Es mejor dejarlo encendido todo el día?", "Con equipos inverter, mantener una temperatura razonable gasta menos que apagarlo y encenderlo a tope cuando la casa está muy caliente. Si vas a estar fuera muchas horas, apágalo."),
        ],
        "relacionadas": ["consumo-electrico", "gasto-calefaccion", "potencia-contratada-luz"],
    },
    {
        "slug": "gastos-piso-compartido",
        "titulo": "Calculadora para repartir el alquiler y los gastos de un piso compartido",
        "titulo_seo": "Repartir el alquiler de un piso compartido por habitación",
        "categoria": "dia-a-dia",
        "descripcion": "Reparte el alquiler de un piso compartido según el tamaño de cada habitación y divide los gastos de luz, agua e internet a partes iguales.",
        "palabras": ["piso compartido", "repartir alquiler", "compañeros de piso", "gastos piso", "habitacion", "alquiler por habitacion"],
        "intro": "Pon el alquiler, los gastos comunes del mes y los metros de cada habitación. Una parte del alquiler (las zonas comunes) se paga a partes iguales y el resto según el tamaño.",
        "campos": [
            {"id": "alq", "etiqueta": "Alquiler mensual del piso", "valor": 1200, "unidad": "€", "min": 0, "paso": "any"},
            {"id": "gastos", "etiqueta": "Gastos comunes al mes (luz, agua, gas, internet…)", "valor": 150, "unidad": "€", "min": 0, "paso": "any"},
            {"id": "hab", "etiqueta": "Metros de cada habitación", "tipo": "texto", "valor": "14 10 9", "ejemplo": "Por ejemplo: 14 10 9", "ayuda": "Separados por espacios. Una cifra por habitación, en m²."},
            {"id": "comun", "etiqueta": "Parte del alquiler que se paga a partes iguales", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 5, "ayuda": "Lo que corresponde a cocina, salón y baños. Pon 100 para repartir todo a partes iguales y 0 para repartir todo por metros."},
        ],
        "calculo": r"""
var t = String(v.hab || "").trim().split(/[\s;]+/), m = [];
for (var i = 0; i < t.length; i++) {
  if (t[i] === "") continue;
  var x = parseFloat(t[i].replace(",", "."));
  if (!(x > 0)) return "«" + t[i] + "» no es un tamaño válido. Escribe los m² de cada habitación separados por espacios.";
  m.push(x);
}
if (m.length < 2) return "Escribe los metros de al menos dos habitaciones.";
if (!(v.comun >= 0 && v.comun <= 100)) return "La parte a partes iguales tiene que estar entre 0 y 100 %.";
var n = m.length, suma = 0;
m.forEach(function (x) { suma += x; });
var igual = v.alq * v.comun / 100 / n, resto = v.alq * (1 - v.comun / 100);
var res = [];
m.forEach(function (x, k) {
  var a = igual + resto * x / suma;
  res.push(["Habitación " + (k + 1) + " (" + x.toLocaleString("es-ES") + " m²): total al mes", a + v.gastos / n, "eur"]);
});
res.push(["De eso, gastos comunes por persona", v.gastos / n, "eur"]);
res.push(["Alquiler a partes iguales (sin tener en cuenta los metros)", v.alq / n, "eur"]);
return res;
""",
        "explicacion": """
<h2>Cómo se reparte</h2>
<p>Repartir el alquiler a partes iguales no es justo si una habitación es el doble de grande que otra. Pero tampoco lo es repartirlo solo por metros, porque la cocina, el salón y el baño los usan todos por igual. Por eso dividimos el alquiler en dos partes:</p>
<code class="formula">alquiler de cada habitación = alquiler × % común / habitaciones + alquiler × (1 − % común) × m² de la habitación / m² de todas las habitaciones</code>
<p>Los <strong>gastos comunes</strong> (luz, agua, gas, internet, comunidad si la pagáis vosotros) se dividen a partes iguales, porque los usa todo el mundo.</p>
<p>Si alguna habitación tiene baño propio, balcón o es para dos personas, podéis ajustarlo añadiendo metros «de mentira» a esa habitación o acordando un extra fijo.</p>
""",
        "faq": [
            ("¿Cómo se reparte el alquiler si las habitaciones son distintas?", "Lo más habitual es pagar a partes iguales una parte (las zonas comunes) y el resto según los metros de cada habitación, que es lo que hace esta calculadora."),
            ("¿Qué porcentaje pongo para las zonas comunes?", "Un 50 % es un punto de partida razonable. Si el salón y la cocina son muy grandes, podéis subirlo; si casi todo el piso son habitaciones, bajarlo."),
            ("¿Y si una habitación la comparten dos personas?", "Esa habitación paga su parte del alquiler entre las dos. Para los gastos comunes, cuenta a cada persona: suma su parte a mano."),
        ],
        "relacionadas": ["dividir-cuenta", "repartir-gastos-viaje", "actualizacion-alquiler"],
    },
    {
        "slug": "ovulacion-dias-fertiles",
        "titulo": "Calculadora de ovulación y días fértiles",
        "titulo_seo": "Calculadora de ovulación: tus días fértiles y próxima regla",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula tu día de ovulación, tus días fértiles y la fecha de tu próxima regla a partir de tu última menstruación y la duración de tu ciclo.",
        "palabras": ["ovulacion", "dias fertiles", "calendario fertil", "quedarse embarazada", "proxima regla", "ciclo menstrual"],
        "intro": "Pon el primer día de tu última regla y cuántos días suele durar tu ciclo (de una regla a la siguiente).",
        "campos": [
            {"id": "fur", "etiqueta": "Primer día de la última regla", "tipo": "fecha", "valor": "2026-12-01"},
            {"id": "ciclo", "etiqueta": "Duración del ciclo", "valor": 28, "unidad": "días", "min": 21, "max": 45, "paso": 1, "ayuda": "Si varía, pon la media de los últimos meses."},
        ],
        "calculo": r"""
var a = new Date(v.fur + "T12:00:00");
if (isNaN(a)) return "Elige la fecha de tu última regla.";
if (!(v.ciclo >= 21 && v.ciclo <= 45)) return "La duración del ciclo tiene que estar entre 21 y 45 días.";
var mas = function (d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; };
var f = function (d) { return d.toLocaleDateString("es-ES", { weekday: "long", day: "numeric", month: "long" }); };
var fc = function (d) { return d.toLocaleDateString("es-ES", { day: "numeric", month: "long" }); };
var res = [];
for (var k = 0; k < 3; k++) {
  var ini = mas(a, k * v.ciclo), ov = mas(ini, v.ciclo - 14);
  var titulo = k === 0 ? "" : " (ciclo " + (k + 1) + ")";
  res.push(["Ovulación" + titulo, f(ov), "texto"]);
  res.push(["Días fértiles" + titulo, "del " + fc(mas(ov, -5)) + " al " + fc(mas(ov, 1)), "texto"]);
  res.push(["Próxima regla" + titulo, f(mas(ini, v.ciclo)), "texto"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La ovulación suele ocurrir unos <strong>14 días antes de la siguiente regla</strong>. Es la segunda mitad del ciclo (la fase lútea) la que dura más o menos siempre lo mismo; lo que cambia de una mujer a otra es la primera mitad. Por eso:</p>
<code class="formula">día de ovulación = primer día de la regla + duración del ciclo − 14</code>
<p>Los <strong>días fértiles</strong> van de 5 días antes de la ovulación hasta el día siguiente: los espermatozoides pueden sobrevivir hasta 5 días y el óvulo, alrededor de un día. Las probabilidades de embarazo son mayores en los 2 o 3 días anteriores a la ovulación.</p>
<p>Es una estimación basada en ciclos regulares. El estrés, una enfermedad o los cambios de rutina pueden adelantar o retrasar la ovulación. <strong>No sirve como método anticonceptivo.</strong> Para afinar más, los test de ovulación o la temperatura basal ayudan, y tu ginecólogo o tu matrona pueden orientarte.</p>
""",
        "faq": [
            ("¿Cuándo ovulo si mi ciclo es de 28 días?", "Alrededor del día 14 contando desde el primer día de la regla, y tus días fértiles irían del día 9 al 15."),
            ("¿Y si mi ciclo es irregular?", "La calculadora será menos precisa. Pon la media de tus últimos ciclos y ten en cuenta que la ovulación puede variar varios días. Los test de ovulación de farmacia son más fiables."),
            ("¿Puedo usarla para evitar un embarazo?", "No. Los métodos basados en el calendario fallan con frecuencia. Si quieres evitar un embarazo, consulta en tu centro de salud qué método anticonceptivo te conviene."),
        ],
        "relacionadas": ["fecha-parto", "dias-entre-fechas", "sumar-dias-fecha"],
    },
    {
        "slug": "grasa-corporal",
        "titulo": "Calculadora de grasa corporal (método de la Marina de EE. UU.)",
        "titulo_seo": "Calculadora de porcentaje de grasa corporal con cinta métrica",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula tu porcentaje de grasa corporal con una cinta métrica: cuello, cintura y cadera, con la fórmula de la Marina de EE. UU.",
        "palabras": ["grasa corporal", "porcentaje de grasa", "indice de grasa", "us navy", "marina", "cintura", "composicion corporal"],
        "intro": "Solo necesitas una cinta métrica. Mide el cuello por debajo de la nuez, la cintura a la altura del ombligo y, si eres mujer, la cadera por la parte más ancha.",
        "campos": [
            {"id": "sexo", "etiqueta": "Sexo", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
            {"id": "altura", "etiqueta": "Altura", "valor": 175, "unidad": "cm", "min": 100, "max": 250, "paso": "any"},
            {"id": "peso", "etiqueta": "Peso", "valor": 78, "unidad": "kg", "min": 20, "paso": "any"},
            {"id": "cuello", "etiqueta": "Contorno del cuello", "valor": 38, "unidad": "cm", "min": 10, "paso": "any"},
            {"id": "cintura", "etiqueta": "Contorno de la cintura (a la altura del ombligo)", "valor": 88, "unidad": "cm", "min": 30, "paso": "any"},
            {"id": "cadera", "etiqueta": "Contorno de la cadera", "valor": 98, "unidad": "cm", "min": 30, "paso": "any", "segun": {"sexo": {"h": None, "m": "Contorno de la cadera (la parte más ancha)"}}},
        ],
        "calculo": r"""
var L = Math.log10, g;
if (v.sexo === "h") {
  if (!(v.cintura > v.cuello)) return "La cintura tiene que medir más que el cuello.";
  g = 495 / (1.0324 - 0.19077 * L(v.cintura - v.cuello) + 0.15456 * L(v.altura)) - 450;
} else {
  if (!(v.cintura + v.cadera > v.cuello)) return "Revisa las medidas.";
  g = 495 / (1.29579 - 0.35004 * L(v.cintura + v.cadera - v.cuello) + 0.221 * L(v.altura)) - 450;
}
if (!(g > 0 && g < 70)) return "Con estas medidas no sale un resultado razonable. Revisa que estén en centímetros.";
var t = v.sexo === "h" ? [6, 14, 18, 25] : [14, 21, 25, 32];
var cat = g < t[0] ? "Grasa esencial (muy baja)" : g < t[1] ? "Atlético" : g < t[2] ? "En forma" : g < t[3] ? "Normal" : "Obesidad";
var kg = v.peso * g / 100;
return [["Grasa corporal", g, "pct"], ["Categoría", cat, "texto"], ["Kilos de grasa", kg.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " kg", "texto"], ["Masa magra (todo lo demás)", (v.peso - kg).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " kg", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Usamos la fórmula de la Marina de Estados Unidos (Hodgdon y Beckett, 1984), que estima la grasa a partir de unos pocos contornos y la altura, en centímetros:</p>
<code class="formula">hombres: % grasa = 495 / (1,0324 − 0,19077 × log(cintura − cuello) + 0,15456 × log(altura)) − 450</code>
<code class="formula">mujeres: % grasa = 495 / (1,29579 − 0,35004 × log(cintura + cadera − cuello) + 0,221 × log(altura)) − 450</code>
<p>Las categorías son las del American Council on Exercise (ACE):</p>
<ul>
<li><strong>Hombres:</strong> esencial 2-5 %, atlético 6-13 %, en forma 14-17 %, normal 18-24 %, obesidad 25 % o más.</li>
<li><strong>Mujeres:</strong> esencial 10-13 %, atlético 14-20 %, en forma 21-24 %, normal 25-31 %, obesidad 32 % o más.</li>
</ul>
<p>Suele acertar con un margen de unos 3 o 4 puntos. Mide siempre igual: por la mañana, en ayunas, con la cinta ajustada sin apretar. Es más útil para ver cómo evolucionas que como cifra exacta.</p>
""",
        "faq": [
            ("¿Es fiable el método de la Marina?", "Es una buena estimación casera, con un error típico de 3 o 4 puntos. Una báscula de bioimpedancia o un DEXA dan otra cifra, pero todos los métodos tienen margen de error."),
            ("¿Qué porcentaje de grasa es saludable?", "Según el ACE, entre un 14 % y un 24 % en hombres y entre un 21 % y un 31 % en mujeres es lo habitual en personas sanas."),
            ("¿Por qué no me sale lo mismo que el IMC?", "El IMC solo mira el peso y la altura, y no distingue músculo de grasa. El porcentaje de grasa dice cuánta parte de tu peso es grasa."),
        ],
        "relacionadas": ["imc", "calorias-diarias", "calorias-quemadas"],
    },
    {
        "slug": "calorias-quemadas",
        "titulo": "Calculadora de calorías quemadas corriendo, andando o en bici",
        "titulo_seo": "Calorías quemadas corriendo, caminando, en bici o nadando",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas calorías quemas al correr, caminar, montar en bici o nadar según tu peso, el tiempo y la intensidad.",
        "palabras": ["calorias quemadas", "quemar calorias", "correr", "caminar", "andar", "bicicleta", "natacion", "kcal"],
        "intro": "Elige la actividad y su ritmo, y pon tu peso y cuánto tiempo la haces.",
        "campos": [
            {"id": "act", "etiqueta": "Actividad", "tipo": "opciones", "valor": "c2", "opciones": [
                ("a1", "Andar despacio (4 km/h)"), ("a2", "Andar a paso normal (5 km/h)"), ("a3", "Andar rápido (5,6 km/h)"), ("a4", "Andar muy rápido (6,4 km/h)"),
                ("c1", "Correr a 8 km/h (7:30 min/km)"), ("c2", "Correr a 9,7 km/h (6:12 min/km)"), ("c3", "Correr a 11,3 km/h (5:20 min/km)"), ("c4", "Correr a 12,9 km/h (4:40 min/km)"), ("c5", "Correr a 16 km/h (3:45 min/km)"),
                ("b1", "Bici de paseo (menos de 16 km/h)"), ("b2", "Bici a ritmo moderado (16-19 km/h)"), ("b3", "Bici a buen ritmo (19-22 km/h)"), ("b4", "Bici rápida (22-25 km/h)"),
                ("n1", "Nadar a crol, ritmo suave o moderado"), ("n2", "Nadar a crol, ritmo rápido")]},
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "unidad": "kg", "min": 20, "paso": "any"},
            {"id": "min", "etiqueta": "Tiempo", "valor": 45, "unidad": "minutos", "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
var MET = { a1: 3.0, a2: 3.5, a3: 4.3, a4: 5.0, c1: 8.3, c2: 9.8, c3: 11.0, c4: 11.8, c5: 14.5, b1: 4.0, b2: 6.8, b3: 8.0, b4: 10.0, n1: 5.8, n2: 9.8 }[v.act];
if (!MET) return "Elige una actividad.";
var h = v.min / 60;
var kcal = MET * v.peso * h;
var netas = (MET - 1) * v.peso * h;
return [["Calorías quemadas", Math.round(kcal).toLocaleString("es-ES") + " kcal", "texto"], ["Calorías extra por el ejercicio (sin contar las que gastarías en reposo)", Math.round(netas).toLocaleString("es-ES") + " kcal", "texto"], ["Por hora a este ritmo", Math.round(MET * v.peso).toLocaleString("es-ES") + " kcal", "texto"], ["Intensidad (MET)", MET, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada actividad tiene un valor <strong>MET</strong> (equivalente metabólico): cuántas veces más energía gasta que estar sentado en reposo. Los valores salen del <em>Compendium of Physical Activities</em> (Ainsworth y otros, 2011), la referencia más usada en ciencias del deporte.</p>
<code class="formula">calorías = MET × peso (kg) × horas</code>
<p>Por ejemplo, correr a 9,7 km/h tiene un MET de 9,8: una persona de 70 kg que corre 45 minutos quema unas 9,8 × 70 × 0,75 ≈ 515 kcal.</p>
<p>El primer resultado incluye lo que gastarías igualmente sin moverte (1 MET). El segundo resta esa parte y muestra solo lo que añade el ejercicio. Son estimaciones: la forma física, la técnica, las cuestas o el viento cambian el gasto real.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman andando una hora?", "A paso normal (5 km/h), una persona de 70 kg quema unas 245 kcal en una hora. A paso muy rápido (6,4 km/h), unas 350."),
            ("¿Qué quema más, correr o montar en bici?", "A intensidades habituales, correr: a 9,7 km/h son 9,8 MET y en bici a ritmo moderado, 6,8 MET. Pero en bici se suele aguantar más tiempo."),
            ("¿Son fiables las calorías del reloj deportivo?", "Los relojes usan tu frecuencia cardíaca y suelen acercarse más a tu caso, pero también pueden equivocarse un 20 % o más. Toma cualquier cifra como orientación."),
        ],
        "relacionadas": ["calorias-diarias", "ritmo-carrera", "imc"],
    },
    {
        "slug": "zonas-frecuencia-cardiaca",
        "titulo": "Calculadora de zonas de frecuencia cardíaca",
        "titulo_seo": "Zonas de frecuencia cardíaca para entrenar: calculadora por edad",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula tu frecuencia cardíaca máxima y tus 5 zonas de entrenamiento por edad, con la fórmula de Karvonen si sabes tus pulsaciones en reposo.",
        "palabras": ["frecuencia cardiaca", "zonas de entrenamiento", "pulsaciones", "fc maxima", "karvonen", "zona 2", "ppm"],
        "intro": "Pon tu edad. Si sabes tus pulsaciones en reposo (mídelas nada más despertarte), las zonas saldrán más ajustadas a ti.",
        "campos": [
            {"id": "edad", "etiqueta": "Edad", "valor": 35, "unidad": "años", "min": 10, "max": 100, "paso": 1},
            {"id": "formula", "etiqueta": "Frecuencia cardíaca máxima", "tipo": "opciones", "valor": "tanaka", "opciones": [("tanaka", "Estimarla con la fórmula de Tanaka (208 − 0,7 × edad)"), ("clasica", "Estimarla con la fórmula clásica (220 − edad)"), ("propia", "La conozco (prueba de esfuerzo o reloj)")]},
            {"id": "fcmax", "etiqueta": "Tu frecuencia cardíaca máxima", "valor": 185, "unidad": "ppm", "min": 100, "max": 230, "paso": 1, "segun": {"formula": {"tanaka": None, "clasica": None, "propia": "Tu frecuencia cardíaca máxima"}}},
            {"id": "reposo", "etiqueta": "Pulsaciones en reposo", "valor": 0, "unidad": "ppm", "min": 0, "max": 120, "paso": 1, "ayuda": "Opcional. Déjalo en 0 si no la sabes."},
        ],
        "calculo": r"""
var max = v.formula === "propia" ? v.fcmax : v.formula === "clasica" ? 220 - v.edad : 208 - 0.7 * v.edad;
if (!(max > 80)) return "Revisa la edad o la frecuencia máxima.";
var rep = v.reposo > 0 ? v.reposo : 0;
if (rep >= max) return "Las pulsaciones en reposo tienen que ser menores que la máxima.";
var fc = function (p) { return Math.round(rep + (max - rep) * p); };
var z = function (a, b) { return fc(a) + " a " + fc(b) + " ppm"; };
return [["Frecuencia cardíaca máxima", Math.round(max) + " ppm", "texto"],
  ["Zona 1 · Recuperación (50-60 %)", z(0.5, 0.6), "texto"],
  ["Zona 2 · Resistencia de base (60-70 %)", z(0.6, 0.7), "texto"],
  ["Zona 3 · Aeróbica (70-80 %)", z(0.7, 0.8), "texto"],
  ["Zona 4 · Umbral (80-90 %)", z(0.8, 0.9), "texto"],
  ["Zona 5 · Máximo esfuerzo (90-100 %)", z(0.9, 1), "texto"],
  ["Método", rep > 0 ? "Karvonen (con tus pulsaciones en reposo)" : "Porcentaje de la frecuencia máxima", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se estima tu <strong>frecuencia cardíaca máxima</strong>. La fórmula clásica es 220 − edad, pero la de Tanaka (208 − 0,7 × edad, publicada en 2001) se ajusta mejor a los adultos, sobre todo a partir de los 40. Si te has hecho una prueba de esfuerzo, usa tu dato real.</p>
<p>Las zonas son porcentajes de esa frecuencia máxima. Si pones tus pulsaciones en reposo, usamos el <strong>método de Karvonen</strong>, que trabaja sobre la frecuencia de reserva (máxima − reposo) y se adapta mejor a tu forma física:</p>
<code class="formula">pulsaciones objetivo = reposo + (máxima − reposo) × porcentaje</code>
<ul>
<li><strong>Zona 1:</strong> paseos y recuperación activa.</li>
<li><strong>Zona 2:</strong> rodajes suaves en los que puedes hablar; es la base de la resistencia y donde más grasa se usa como combustible.</li>
<li><strong>Zona 3:</strong> ritmo cómodo pero exigente.</li>
<li><strong>Zona 4:</strong> ritmo de competición, cerca del umbral.</li>
<li><strong>Zona 5:</strong> series cortas a tope.</li>
</ul>
<p>Las fórmulas por edad pueden fallar en 10 o más pulsaciones. Si tienes alguna enfermedad del corazón o tomas medicación que afecte al pulso, consulta con tu médico antes de entrenar por zonas.</p>
""",
        "faq": [
            ("¿Cuál es mi frecuencia cardíaca máxima?", "Una estimación es 208 − 0,7 × tu edad: a los 35 años, unas 184 pulsaciones por minuto. La única forma de saberla con seguridad es una prueba de esfuerzo."),
            ("¿Qué es entrenar en zona 2?", "Entrenar a un 60-70 % de tu frecuencia máxima, a un ritmo en el que puedes mantener una conversación. Mejora la resistencia y es la zona en la que más tiempo entrenan los deportistas de fondo."),
            ("¿Cuántas pulsaciones en reposo son normales?", "En adultos, entre 60 y 100 por minuto. Las personas muy entrenadas pueden tener menos de 60."),
        ],
        "relacionadas": ["ritmo-carrera", "calorias-quemadas", "edad"],
    },
    {
        "slug": "cuenta-atras",
        "titulo": "Cuenta atrás: cuántos días faltan para Navidad o cualquier fecha",
        "titulo_seo": "Cuánto falta para Navidad, Año Nuevo o cualquier fecha: cuenta atrás",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos días, semanas y horas faltan para Navidad, Año Nuevo, Reyes, el verano o la fecha que tú elijas.",
        "palabras": ["cuenta atras", "cuantos dias faltan", "cuanto falta para navidad", "año nuevo", "reyes", "vacaciones", "dias que faltan"],
        "intro": "Elige una fecha señalada o pon la tuya: unas vacaciones, un cumpleaños, una boda o un examen.",
        "campos": [
            {"id": "evento", "etiqueta": "¿Para qué quieres la cuenta atrás?", "tipo": "opciones", "valor": "navidad", "opciones": [("navidad", "Navidad (25 de diciembre)"), ("nochebuena", "Nochebuena (24 de diciembre)"), ("anonuevo", "Año Nuevo (1 de enero)"), ("reyes", "Reyes (6 de enero)"), ("verano", "Verano (21 de junio)"), ("otra", "Otra fecha")]},
            {"id": "fecha", "etiqueta": "Fecha", "tipo": "fecha", "valor": "2027-08-01", "segun": {"evento": {"navidad": None, "nochebuena": None, "anonuevo": None, "reyes": None, "verano": None, "otra": "Fecha"}}},
        ],
        "calculo": r"""
var hoy = new Date(); hoy.setHours(0, 0, 0, 0);
var fijas = { navidad: [11, 25], nochebuena: [11, 24], anonuevo: [0, 1], reyes: [0, 6], verano: [5, 21] };
var obj;
if (v.evento === "otra") {
  obj = new Date(v.fecha + "T00:00:00");
  if (isNaN(obj)) return "Elige una fecha.";
} else {
  var f = fijas[v.evento];
  obj = new Date(hoy.getFullYear(), f[0], f[1]);
  if (obj < hoy) obj = new Date(hoy.getFullYear() + 1, f[0], f[1]);
}
var dias = Math.round((obj - hoy) / 86400000);
var larga = obj.toLocaleDateString("es-ES", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
if (dias === 0) return [["Faltan", "¡Es hoy!", "texto"], ["Fecha", larga, "texto"]];
if (dias < 0) return [["Esa fecha ya pasó hace", -dias, "dias"], ["Fecha", larga, "texto"]];
var horas = Math.max(0, (obj - new Date()) / 3600000);
return [["Faltan", dias, "dias"], ["En semanas", Math.floor(dias / 7) + (Math.floor(dias / 7) === 1 ? " semana y " : " semanas y ") + (dias % 7) + (dias % 7 === 1 ? " día" : " días"), "texto"], ["Horas que faltan (desde ahora)", Math.floor(horas), "int"], ["Fecha", larga, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Contamos los días que hay desde hoy hasta la fecha elegida, sin contar el día de hoy. Si la fecha señalada de este año ya ha pasado (por ejemplo, Reyes en febrero), calculamos la del año que viene.</p>
<code class="formula">días que faltan = fecha elegida − fecha de hoy</code>
<p>Las horas se cuentan desde este momento hasta las 00:00 del día elegido. El inicio del verano es aproximado: el solsticio cae el 20 o el 21 de junio según el año.</p>
<p>La cuenta usa la fecha y la hora de tu dispositivo. Si vuelves a abrir la página otro día, se actualiza sola.</p>
""",
        "faq": [
            ("¿Cuántos días faltan para Navidad?", "Depende del día en que lo mires: abre la calculadora y lo verás al momento, con las semanas y las horas que faltan."),
            ("¿Se cuenta el día de hoy?", "No. Si hoy es 24 de diciembre, para Navidad falta 1 día."),
            ("¿Puedo hacer una cuenta atrás para mis vacaciones?", "Sí: elige «Otra fecha» y pon el primer día de vacaciones."),
        ],
        "relacionadas": ["dias-entre-fechas", "dias-laborables-hasta", "edad-en-el-ano"],
    },
    {
        "slug": "edad-en-el-ano",
        "titulo": "Calculadora de qué edad tendré en un año concreto",
        "titulo_seo": "¿Cuántos años tendré en 2030? Calculadora de edad en un año",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula qué edad tendrás (o tenías) en cualquier año, qué día de la semana cae tu cumpleaños ese año y cuántos años faltan.",
        "palabras": ["que edad tendre", "cuantos años tendre", "edad en un año", "edad en 2030", "cumpleaños", "que dia cae mi cumpleaños"],
        "intro": "Pon tu fecha de nacimiento y el año que te interesa.",
        "campos": [
            {"id": "nac", "etiqueta": "Fecha de nacimiento", "tipo": "fecha", "valor": "1990-05-20"},
            {"id": "anio", "etiqueta": "Año", "valor": 2030, "min": 1, "max": 9999, "paso": 1},
        ],
        "calculo": r"""
var n = new Date(v.nac + "T12:00:00");
if (isNaN(n)) return "Elige tu fecha de nacimiento.";
var a = Math.floor(v.anio);
if (!(a >= 1)) return "Pon un año válido.";
var edad = a - n.getFullYear();
if (edad < 0) return "En " + a + " todavía no habías nacido.";
var bisiesto = (a % 4 === 0 && a % 100 !== 0) || a % 400 === 0;
var mes = n.getMonth(), dia = n.getDate(), nota = "";
if (mes === 1 && dia === 29 && !bisiesto) { dia = 28; nota = " (ese año no es bisiesto)"; }
var cumple = new Date(a, mes, dia, 12);
cumple.setFullYear(a);
var diaSem = cumple.toLocaleDateString("es-ES", { weekday: "long", day: "numeric", month: "long" });
var hoy = new Date().getFullYear();
var res = [["Edad que cumples en " + a, edad + (edad === 1 ? " año" : " años"), "texto"]];
res.push(["Tu cumpleaños de ese año cae en", diaSem + nota, "texto"]);
res.push(["Edad el 1 de enero de " + a, mes === 0 && dia === 1 ? edad : Math.max(0, edad - 1), "int"]);
res.push(["Edad el 31 de diciembre de " + a, edad, "int"]);
res.push([a >= hoy ? "Años que faltan" : "Años que han pasado", Math.abs(a - hoy), "int"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La edad que cumples en un año es simplemente ese año menos el año en que naciste:</p>
<code class="formula">edad que cumples = año elegido − año de nacimiento</code>
<p>Antes de tu cumpleaños, ese mismo año todavía tendrás un año menos. Por eso te mostramos la edad que tendrás el 1 de enero y la del 31 de diciembre.</p>
<p>También te decimos qué día de la semana cae tu cumpleaños ese año. Si naciste un 29 de febrero, en los años que no son bisiestos lo situamos el 28 de febrero, que es cuando se suele celebrar.</p>
""",
        "faq": [
            ("¿Cuántos años tendré en 2030 si nací en 1990?", "Cumplirás 40 años en 2030. Hasta el día de tu cumpleaños tendrás 39."),
            ("¿Qué día de la semana caerá mi cumpleaños?", "Pon el año que quieras: te decimos el día de la semana. Cada año avanza un día (dos si por medio hay un 29 de febrero)."),
        ],
        "relacionadas": ["edad", "dia-de-la-semana", "cuenta-atras"],
    },
{
        "slug": "edad-gato",
        "titulo": "Calculadora de la edad de un gato en años humanos",
        "titulo_seo": "Edad de un gato en años humanos: tabla y calculadora",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos años humanos tiene tu gato según su edad y en qué etapa de la vida está: gatito, joven, adulto, maduro, sénior o geriátrico.",
        "palabras": ["edad gato", "años humanos", "años de gato", "gato viejo", "etapas gato", "cuantos años tiene mi gato"],
        "intro": "Escribe la edad de tu gato. Para gatitos, usa decimales (6 meses son 0,5 años).",
        "campos": [
            {"id": "a", "etiqueta": "Edad del gato", "valor": 5, "unidad": "años", "min": 0, "max": 35, "paso": "any"},
        ],
        "calculo": r"""
var a = v.a, h = a <= 1 ? 15 * a : a <= 2 ? 15 + 9 * (a - 1) : 24 + 4 * (a - 2);
var e = a < 0.5 ? "Gatito (hasta 6 meses)" : a < 3 ? "Joven (de 7 meses a 2 años)" : a < 7 ? "Adulto (de 3 a 6 años)" : a < 11 ? "Maduro (de 7 a 10 años)" : a < 15 ? "Sénior (de 11 a 14 años)" : "Geriátrico (15 años o más)";
return [["Edad en años humanos", Math.round(h) + " años", "texto"], ["Etapa de la vida", e, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La idea de que un año de gato son siete humanos no es correcta: los gatos maduran muy deprisa al principio y después envejecen más despacio. La equivalencia que usan los veterinarios es:</p>
<ul>
<li>El <strong>primer año</strong> equivale a unos 15 años humanos.</li>
<li>El <strong>segundo año</strong> suma 9 más: un gato de 2 años es como una persona de 24.</li>
<li>A partir de ahí, cada año suma unos <strong>4 años humanos</strong>.</li>
</ul>
<code class="formula">edad humana = 24 + 4 × (años del gato − 2)</code>
<p>Así, un gato de 5 años tiene unos 36 años humanos, y uno de 15, unos 76. Las etapas de la vida siguen la clasificación de la American Association of Feline Practitioners e International Cat Care. A partir de la etapa madura conviene hacer revisiones veterinarias más a menudo.</p>
""",
        "faq": [
            ("¿Cuántos años humanos tiene un gato de 10 años?", "Unos 56 años humanos."),
            ("¿Cuántos años vive un gato?", "Un gato de interior suele vivir entre 12 y 18 años, y muchos pasan de los 20."),
            ("¿Un año de gato son 7 años humanos?", "No: el primer año equivale a 15 y el segundo a 9 más. Después, cada año son unos 4."),
        ],
        "relacionadas": ["edad-perro", "edad", "edad-en-el-ano"],
    },
    {
        "slug": "peso-ideal",
        "titulo": "Calculadora del peso ideal según altura y sexo",
        "titulo_seo": "Peso ideal según tu altura: fórmulas de Devine, Robinson, Lorentz y más",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula tu peso ideal según tu altura y sexo con las fórmulas de Devine, Robinson, Miller, Hamwi y Lorentz, y el rango de peso saludable según el IMC.",
        "palabras": ["peso ideal", "cuanto deberia pesar", "peso segun altura", "lorentz", "devine", "peso saludable", "imc"],
        "intro": "Escribe tu altura y elige tu sexo.",
        "campos": [
            {"id": "h", "etiqueta": "Altura", "valor": 170, "unidad": "cm", "min": 100, "max": 250, "paso": "any"},
            {"id": "s", "etiqueta": "Sexo", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
        ],
        "calculo": r"""
if (v.h < 100 || v.h > 250) return "Escribe tu altura en centímetros (entre 100 y 250).";
var p = v.h / 2.54 - 60, H = v.s === "h", m = v.h / 100;
var f = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + " kg"; };
var dev = (H ? 50 : 45.5) + 2.3 * p, rob = (H ? 52 : 49) + (H ? 1.9 : 1.7) * p, mil = (H ? 56.2 : 53.1) + (H ? 1.41 : 1.36) * p, ham = (H ? 48 : 45.5) + (H ? 2.7 : 2.2) * p, lor = v.h - 100 - (v.h - 150) / (H ? 4 : 2);
var r = [["Peso saludable según el IMC (OMS)", f(18.5 * m * m) + " – " + f(24.9 * m * m), "texto"]];
if (p >= 0) r.push(["Media de las fórmulas", f((dev + rob + mil + ham + lor) / 5), "texto"], ["Fórmula de Devine", f(dev), "texto"], ["Fórmula de Robinson", f(rob), "texto"], ["Fórmula de Miller", f(mil), "texto"], ["Fórmula de Hamwi", f(ham), "texto"]);
r.push(["Fórmula de Lorentz", f(lor), "texto"]);
return r;
""",
        "explicacion": """
<h2>Las fórmulas</h2>
<p>No existe un único peso ideal: cada fórmula da una cifra orientativa. Las de Devine, Robinson, Miller y Hamwi parten de un peso para 1,52 m (60 pulgadas) y suman una cantidad por cada pulgada (2,54 cm) de más:</p>
<ul>
<li><strong>Devine</strong>: 50 kg (hombres) o 45,5 kg (mujeres) + 2,3 kg por pulgada.</li>
<li><strong>Robinson</strong>: 52 kg + 1,9 kg (hombres) o 49 kg + 1,7 kg (mujeres) por pulgada.</li>
<li><strong>Miller</strong>: 56,2 kg + 1,41 kg (hombres) o 53,1 kg + 1,36 kg (mujeres) por pulgada.</li>
<li><strong>Hamwi</strong>: 48 kg + 2,7 kg (hombres) o 45,5 kg + 2,2 kg (mujeres) por pulgada.</li>
<li><strong>Lorentz</strong>: altura en cm − 100 − (altura − 150) / 4 en hombres, o / 2 en mujeres.</li>
</ul>
<code class="formula">Lorentz (hombre) = altura − 100 − (altura − 150) / 4</code>
<p>Ejemplo: un hombre de 170 cm tiene un peso ideal de unos 65-67 kg según estas fórmulas, y un rango saludable según el IMC de 53,5 a 72 kg.</p>
<p>Lo más útil es el <strong>rango saludable del IMC</strong> (de 18,5 a 24,9, según la OMS). Las fórmulas no tienen en cuenta la masa muscular, la complexión ni la edad, así que tómalas como una referencia y consulta con tu médico si quieres cambiar de peso.</p>
""",
        "faq": [
            ("¿Cuál es el peso ideal para 1,70 m?", "Según el IMC, cualquier peso entre unos 53,5 y 72 kg es saludable. Las fórmulas dan unos 65-67 kg en hombres y 59-62 kg en mujeres."),
            ("¿Qué fórmula es la más fiable?", "Ninguna es exacta. La de Devine es la más usada en medicina para calcular dosis, y el rango del IMC es la referencia de la OMS."),
            ("¿Por qué no sale la fórmula de Devine en personas bajas?", "Porque estas fórmulas están pensadas para alturas a partir de 1,52 m. Por debajo, usa el rango del IMC."),
        ],
        "relacionadas": ["imc", "grasa-corporal", "calorias-diarias"],
    },
    {
        "slug": "semanas-embarazo",
        "titulo": "Calculadora de semanas de embarazo",
        "titulo_seo": "¿De cuántas semanas estoy embarazada? Calculadora por última regla o ecografía",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula de cuántas semanas y días estás embarazada, en qué mes y trimestre estás y cuánto falta para la fecha probable de parto.",
        "palabras": ["semanas de embarazo", "cuantas semanas estoy", "embarazo", "semanas de gestacion", "trimestre", "ecografia", "fur"],
        "intro": "Elige cómo quieres calcularlo: por la última regla, por la fecha de concepción o por una ecografía.",
        "campos": [
            {"id": "met", "etiqueta": "Calcular a partir de", "tipo": "opciones", "valor": "fur", "opciones": [("fur", "La última regla"), ("con", "La fecha de concepción"), ("eco", "Una ecografía")]},
            {"id": "f", "etiqueta": "Primer día de la última regla", "tipo": "fecha", "valor": "2026-09-01", "segun": {"met": {"fur": "Primer día de la última regla", "con": "Fecha de la concepción", "eco": "Fecha de la ecografía"}}},
            {"id": "es", "etiqueta": "Semanas en la ecografía", "valor": 12, "min": 0, "max": 42, "paso": 1, "unidad": "semanas", "segun": {"met": {"fur": None, "con": None, "eco": "Semanas en la ecografía"}}},
            {"id": "ed", "etiqueta": "Días en la ecografía", "valor": 0, "min": 0, "max": 6, "paso": 1, "unidad": "días", "segun": {"met": {"fur": None, "con": None, "eco": "Días en la ecografía"}}},
            {"id": "ref", "etiqueta": "Calcular a fecha de", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var a = new Date(v.f + "T00:00:00"), b = new Date(v.ref + "T00:00:00");
if (isNaN(a) || isNaN(b)) return "Elige las fechas.";
var g = new Date(a);
if (v.met === "con") g.setDate(g.getDate() - 14);
if (v.met === "eco") g.setDate(g.getDate() - (v.es * 7 + v.ed));
var d = Math.round((b - g) / 86400000);
if (d < 0) return "La fecha de cálculo es anterior al inicio del embarazo.";
var fpp = new Date(g); fpp.setDate(fpp.getDate() + 280);
var fmt = function (x) { return x.toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" }); };
var s = Math.floor(d / 7), r = [["Semanas de embarazo", s + " semanas y " + (d % 7) + " días", "texto"]];
if (d > 300) { r.push(["Aviso", "Ya habría pasado la fecha de parto: revisa la fecha", "texto"], ["Fecha probable de parto", fmt(fpp), "texto"]); return r; }
r.push(["Estás en la semana", s + 1, "int"], ["Mes de embarazo", Math.min(9, Math.floor(d / (280 / 9)) + 1) + "º mes", "texto"], ["Trimestre", s < 14 ? "Primero (hasta la semana 13)" : s < 28 ? "Segundo (semanas 14 a 27)" : "Tercero (desde la semana 28)", "texto"], ["Fecha probable de parto", fmt(fpp), "texto"], ["Días que faltan para el parto", Math.max(0, 280 - d), "dias"]);
return r;
""",
        "explicacion": """
<h2>Cómo se cuentan las semanas</h2>
<p>Las semanas de embarazo (semanas de gestación) se cuentan desde el <strong>primer día de la última regla</strong>, no desde la concepción, que suele ocurrir unas dos semanas después. Un embarazo dura de media 280 días, es decir, 40 semanas.</p>
<ul>
<li><strong>Por la última regla</strong>: semanas = días desde la regla / 7.</li>
<li><strong>Por la concepción</strong>: se suman 14 días a los que han pasado desde la concepción.</li>
<li><strong>Por ecografía</strong>: se toman las semanas y días que te dijeron en la ecografía y se suman los días que han pasado desde entonces. La ecografía del primer trimestre es la forma más precisa de datar el embarazo.</li>
</ul>
<code class="formula">semanas = (fecha de hoy − primer día de la última regla) / 7</code>
<p>«12 semanas y 3 días» significa que has completado 12 semanas y estás en la semana 13. El primer trimestre llega hasta la semana 13, el segundo hasta la 27 y el tercero, hasta el parto. Es solo una estimación: tu matrona o ginecólogo confirmará la fecha.</p>
""",
        "faq": [
            ("¿Cómo sé de cuántas semanas estoy?", "Cuenta los días desde el primer día de tu última regla y divide entre 7. Si tienes una ecografía, es más preciso partir de las semanas que te dieron en ella."),
            ("¿Cuántos meses son 20 semanas de embarazo?", "Unos 4 meses y medio: estás en el quinto mes, justo a mitad del embarazo."),
            ("¿Por qué se cuenta desde la regla y no desde la concepción?", "Porque la fecha de la regla se conoce casi siempre y la de la concepción no. Por eso, en la semana 4 de embarazo el embrión tiene en realidad unas 2 semanas."),
        ],
        "relacionadas": ["fecha-parto", "ovulacion-dias-fertiles", "dias-entre-fechas"],
    },
{
        "slug": "frigorias-aire-acondicionado",
        "titulo": "Calculadora de frigorías y BTU para el aire acondicionado",
        "titulo_seo": "¿Cuántas frigorías necesito? Frigorías y BTU según los m²",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas frigorías o BTU necesita el aire acondicionado de una habitación según sus metros cuadrados, la altura del techo, el sol y las personas.",
        "palabras": ["frigorias", "btu", "aire acondicionado", "cuantas frigorias", "m2", "potencia aire", "split", "kw"],
        "intro": "Escribe los metros cuadrados de la habitación y dinos cómo es. Te decimos la potencia de aire acondicionado que necesitas.",
        "campos": [
            {"id": "m2", "etiqueta": "Superficie de la habitación", "valor": 20, "min": 1, "paso": "any", "unidad": "m²"},
            {"id": "h", "etiqueta": "Altura del techo", "valor": 2.5, "min": 2, "max": 6, "paso": "any", "unidad": "m"},
            {"id": "sol", "etiqueta": "Sol que le da", "tipo": "opciones", "valor": "n", "opciones": [("p", "Poco (orientación norte o con sombra)"), ("n", "Normal"), ("m", "Mucho (sur u oeste, grandes ventanales)")]},
            {"id": "up", "etiqueta": "¿Es la última planta o un ático?", "tipo": "opciones", "valor": "no", "opciones": [("no", "No"), ("si", "Sí")]},
            {"id": "p", "etiqueta": "Personas que suelen estar en ella", "valor": 2, "min": 0, "max": 50, "paso": 1},
        ],
        "calculo": r"""
var f = 100 * v.m2 * (v.h / 2.5);
f *= { p: 0.9, n: 1, m: 1.15 }[v.sol];
if (v.up === "si") f *= 1.15;
f += Math.max(0, v.p - 2) * 150;
var btu = f * 3.968, kw = f / 860;
var tallas = [9000, 12000, 18000, 24000, 30000, 36000, 48000], t = null;
for (var i = 0; i < tallas.length; i++) if (tallas[i] >= btu) { t = tallas[i]; break; }
var n = function (x) { return Math.round(x).toLocaleString("es-ES"); };
return [["Frigorías necesarias", n(f) + " frigorías/h", "texto"], ["En BTU", n(btu) + " BTU/h", "texto"], ["Potencia de frío", kw.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " kW", "texto"], ["Aparato recomendado", t ? n(t) + " BTU (unas " + n(t / 3.968) + " frigorías)" : "Más de 48.000 BTU: mejor varios equipos o un sistema por conductos", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La regla habitual es necesitar unas <strong>100 frigorías por metro cuadrado</strong> en una habitación con un techo de unos 2,5 m. Después se ajusta:</p>
<ul>
<li>Si el techo es más alto, hay más aire que enfriar: se multiplica por la altura / 2,5.</li>
<li>Mucho sol (orientación sur u oeste, ventanales): +15 %. Poco sol: −10 %.</li>
<li>Última planta o ático, que se calienta por el tejado: +15 %.</li>
<li>Cada persona por encima de dos: +150 frigorías.</li>
</ul>
<code class="formula">frigorías = 100 × m² × (altura / 2,5) × ajustes · BTU = frigorías × 3,968 · kW = frigorías / 860</code>
<p>Una frigoría equivale a una kilocaloría por hora. Ejemplo: una habitación de 20 m² con un techo de 2,5 m necesita unas 2.000 frigorías, es decir, unos 7.900 BTU o 2,3 kW de frío. El aparato más cercano por arriba es uno de 9.000 BTU.</p>
<p>Es una estimación para viviendas con un aislamiento normal. Si la cocina está abierta al salón o hay muchos aparatos que dan calor, elige el tamaño siguiente.</p>
""",
        "faq": [
            ("¿Cuántas frigorías necesito para 20 m²?", "Unas 2.000 frigorías (unos 8.000 BTU), así que un aparato de 9.000 BTU es suficiente si no le da mucho el sol."),
            ("¿Cuántos BTU son 3.000 frigorías?", "Unos 11.900 BTU, por eso un aparato de 12.000 BTU se anuncia como de unas 3.000 frigorías."),
            ("¿Es malo comprar un aparato demasiado potente?", "Gasta más al arrancar y parar a menudo, deshumidifica peor y cuesta más. Mejor ajustarse a lo que necesitas."),
        ],
        "relacionadas": ["gasto-aire-acondicionado", "potencia-contratada-luz", "consumo-electrico"],
    },
    {
        "slug": "diferencia-horaria",
        "titulo": "Calculadora de diferencia horaria entre ciudades",
        "titulo_seo": "Diferencia horaria: qué hora es en otra ciudad del mundo",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula qué hora es en otra ciudad y la diferencia horaria con España y Latinoamérica, teniendo en cuenta el horario de verano de cada país.",
        "palabras": ["diferencia horaria", "que hora es en", "hora en mexico", "hora en argentina", "zona horaria", "cambio de hora", "huso horario"],
        "intro": "Elige la ciudad de origen, la hora y la ciudad de destino.",
        "campos": [
            {"id": "o", "etiqueta": "Ciudad de origen", "tipo": "opciones", "valor": "Europe/Madrid", "opciones": [
                ("Europe/Madrid", "Madrid (España peninsular)"), ("Atlantic/Canary", "Canarias"), ("Europe/London", "Londres"), ("America/New_York", "Nueva York y Miami"), ("America/Los_Angeles", "Los Ángeles"),
                ("America/Mexico_City", "Ciudad de México"), ("America/Guatemala", "Guatemala"), ("America/Costa_Rica", "San José (Costa Rica)"), ("America/Panama", "Panamá"), ("America/Havana", "La Habana"),
                ("America/Santo_Domingo", "Santo Domingo"), ("America/Bogota", "Bogotá"), ("America/Guayaquil", "Quito"), ("America/Lima", "Lima"), ("America/Caracas", "Caracas"),
                ("America/La_Paz", "La Paz"), ("America/Santiago", "Santiago de Chile"), ("America/Argentina/Buenos_Aires", "Buenos Aires"), ("America/Montevideo", "Montevideo"), ("America/Asuncion", "Asunción"),
                ("America/Sao_Paulo", "São Paulo"), ("Europe/Moscow", "Moscú"), ("Asia/Dubai", "Dubái"), ("Asia/Kolkata", "Nueva Delhi"), ("Asia/Shanghai", "Pekín y Shanghái"), ("Asia/Tokyo", "Tokio"), ("Australia/Sydney", "Sídney")]},
            {"id": "hora", "etiqueta": "Hora en la ciudad de origen", "tipo": "texto", "valor": "10:00", "ejemplo": "10:00"},
            {"id": "fecha", "etiqueta": "Fecha", "tipo": "fecha", "valor": "hoy"},
            {"id": "d", "etiqueta": "Ciudad de destino", "tipo": "opciones", "valor": "America/Mexico_City", "opciones": [
                ("Europe/Madrid", "Madrid (España peninsular)"), ("Atlantic/Canary", "Canarias"), ("Europe/London", "Londres"), ("America/New_York", "Nueva York y Miami"), ("America/Los_Angeles", "Los Ángeles"),
                ("America/Mexico_City", "Ciudad de México"), ("America/Guatemala", "Guatemala"), ("America/Costa_Rica", "San José (Costa Rica)"), ("America/Panama", "Panamá"), ("America/Havana", "La Habana"),
                ("America/Santo_Domingo", "Santo Domingo"), ("America/Bogota", "Bogotá"), ("America/Guayaquil", "Quito"), ("America/Lima", "Lima"), ("America/Caracas", "Caracas"),
                ("America/La_Paz", "La Paz"), ("America/Santiago", "Santiago de Chile"), ("America/Argentina/Buenos_Aires", "Buenos Aires"), ("America/Montevideo", "Montevideo"), ("America/Asuncion", "Asunción"),
                ("America/Sao_Paulo", "São Paulo"), ("Europe/Moscow", "Moscú"), ("Asia/Dubai", "Dubái"), ("Asia/Kolkata", "Nueva Delhi"), ("Asia/Shanghai", "Pekín y Shanghái"), ("Asia/Tokyo", "Tokio"), ("Australia/Sydney", "Sídney")]},
        ],
        "calculo": r"""
var m = String(v.hora).trim().match(/^(\d{1,2})[:.h]?(\d{2})?$/);
if (!m || +m[1] > 23 || +(m[2] || 0) > 59) return "Escribe la hora como 10:00 o 18:30.";
var fe = String(v.fecha).split("-").map(Number);
if (fe.length !== 3 || isNaN(fe[0])) return "Elige una fecha.";
var off = function (tz, t) {
  var p = {}; new Intl.DateTimeFormat("en-US", { timeZone: tz, hourCycle: "h23", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit" }).formatToParts(new Date(t)).forEach(function (x) { p[x.type] = +x.value; });
  return (Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute) - Math.floor(t / 60000) * 60000) / 60000;
};
var local = Date.UTC(fe[0], fe[1] - 1, fe[2], +m[1], +(m[2] || 0));
var t = local - off(v.o, local) * 60000; t = local - off(v.o, t) * 60000;
var oo = off(v.o, t), od = off(v.d, t), dif = od - oo, dl = new Date(t + od * 60000);
var hh = function (min) { var s = min < 0 ? "−" : "+"; min = Math.abs(min); return s + Math.floor(min / 60) + (min % 60 ? ":" + String(min % 60).padStart(2, "0") : "") + " h"; };
var dias = Math.round((Date.UTC(dl.getUTCFullYear(), dl.getUTCMonth(), dl.getUTCDate()) - Date.UTC(fe[0], fe[1] - 1, fe[2])) / 86400000);
var hora = String(dl.getUTCHours()).padStart(2, "0") + ":" + String(dl.getUTCMinutes()).padStart(2, "0");
return [["Hora en el destino", hora + (dias === 0 ? " (el mismo día)" : dias > 0 ? " (del día siguiente)" : " (del día anterior)"), "texto"], ["Diferencia horaria", dif === 0 ? "La misma hora" : hh(dif), "texto"], ["Huso del origen", "UTC" + hh(oo).replace(" h", ""), "texto"], ["Huso del destino", "UTC" + hh(od).replace(" h", ""), "texto"]];
""",
        "explicacion": """
<h2>Cómo funciona</h2>
<p>Cada ciudad tiene un <strong>huso horario</strong>, que se expresa como la diferencia con el tiempo universal coordinado (UTC). La península está en UTC+1 en invierno y UTC+2 en verano; Canarias, una hora menos.</p>
<p>La calculadora usa la base de datos de zonas horarias de tu navegador, así que tiene en cuenta el <strong>horario de verano</strong> de cada país en la fecha que elijas. Por eso la diferencia entre dos ciudades puede cambiar a lo largo del año: entre Madrid y Ciudad de México hay 7 horas en invierno y 8 en verano, porque México dejó de cambiar la hora en 2022 y España sí lo hace.</p>
<code class="formula">hora en destino = hora en origen + (huso del destino − huso del origen)</code>
<p>Algunos países tienen husos con media hora, como la India (UTC+5:30). Si el resultado cae en otro día, te lo indicamos.</p>
""",
        "faq": [
            ("¿Cuántas horas de diferencia hay entre España y México?", "Entre la península y Ciudad de México hay 7 horas en invierno y 8 en el horario de verano europeo."),
            ("¿Cuántas horas hay entre España y Argentina?", "4 horas en invierno y 5 en verano (horario europeo), porque Argentina no cambia la hora."),
            ("¿Qué hora es en Canarias respecto a Madrid?", "Siempre una hora menos."),
        ],
        "relacionadas": ["calculadora-horas", "dia-de-la-semana", "sumar-dias-fecha"],
    },
{
        "slug": "metros-cubicos-hormigon",
        "titulo": "Calculadora de hormigón: metros cúbicos y sacos",
        "titulo_seo": "Cuánto hormigón necesito: m³, sacos, cemento, arena y grava",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los metros cúbicos de hormigón para una losa, solera, zapata o pilar, y cuántos sacos o cuánto cemento, arena y grava necesitas.",
        "palabras": ["hormigon", "metros cubicos", "m3", "sacos de hormigon", "cemento", "losa", "solera", "zapata"],
        "intro": "Elige la forma de la pieza, escribe sus medidas y cuántas piezas iguales vas a hacer.",
        "campos": [
            {"id": "forma", "etiqueta": "Forma", "tipo": "opciones", "valor": "losa", "opciones": [("losa", "Losa, solera o zapata (rectangular)"), ("pilar", "Pilar o columna redonda")]},
            {"id": "largo", "etiqueta": "Largo", "valor": 4, "min": 0, "paso": "any", "unidad": "m", "segun": {"forma": {"losa": "Largo", "pilar": None}}},
            {"id": "ancho", "etiqueta": "Ancho", "valor": 3, "min": 0, "paso": "any", "unidad": "m", "segun": {"forma": {"losa": "Ancho", "pilar": "Diámetro"}}},
            {"id": "alto", "etiqueta": "Espesor", "valor": 10, "min": 0, "paso": "any", "unidad": "cm", "segun": {"forma": {"losa": "Espesor", "pilar": "Altura"}}},
            {"id": "n", "etiqueta": "Número de piezas iguales", "valor": 1, "min": 1, "paso": 1},
            {"id": "margen", "etiqueta": "Margen por pérdidas", "valor": 10, "min": 0, "max": 50, "paso": 1, "unidad": "%"},
            {"id": "saco", "etiqueta": "Tamaño del saco de hormigón seco", "tipo": "opciones", "valor": 25, "opciones": [(25, "25 kg"), (30, "30 kg"), (40, "40 kg")]},
        ],
        "calculo": r"""
var vol;
if (v.forma === "pilar") vol = Math.PI * Math.pow(v.ancho / 2, 2) * v.alto / 100 * v.n;
else vol = v.largo * v.ancho * v.alto / 100 * v.n;
if (!(vol > 0)) return "Escribe todas las medidas.";
var t = vol * (1 + v.margen / 100), kg = t * 2100;
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
return [["Volumen de hormigón (con margen)", f(t, 3) + " m³", "texto"], ["Volumen exacto", f(vol, 3) + " m³", "texto"], ["Sacos de hormigón seco de " + v.saco + " kg", Math.ceil(kg / v.saco), "int"], ["Si lo haces tú: cemento (sacos de 25 kg)", Math.ceil(t * 350 / 25), "int"], ["Arena", f(t * 0.5, 2) + " m³", "texto"], ["Grava", f(t * 0.8, 2) + " m³", "texto"], ["Agua aproximada", Math.round(t * 180) + " litros", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El volumen de una losa o zapata es largo × ancho × espesor; el de un pilar redondo, π × radio² × altura. El espesor y la altura se escriben en centímetros y se pasan a metros. Conviene añadir entre un 5 % y un 10 % por pérdidas, irregularidades del terreno y lo que queda en la hormigonera.</p>
<code class="formula">m³ = largo × ancho × espesor (m) × piezas × (1 + margen)</code>
<p>Ejemplo: una solera de 4 × 3 m y 10 cm de espesor son 1,2 m³; con un 10 % de margen, 1,32 m³.</p>
<h2>Sacos y materiales</h2>
<ul>
<li><strong>Hormigón seco en sacos</strong>: se calcula con unos 2.100 kg de mezcla seca por metro cúbico de hormigón (un saco de 25 kg da unos 12 litros). Comprueba el rendimiento que indica el fabricante en el saco.</li>
<li><strong>Si lo mezclas tú</strong>: una dosificación orientativa para usos no estructurales es de 350 kg de cemento, 0,5 m³ de arena, 0,8 m³ de grava y unos 180 litros de agua por metro cúbico.</li>
</ul>
<p>Son cantidades orientativas para obras pequeñas. Para elementos estructurales (forjados, cimientos de una vivienda), la dosificación y el tipo de hormigón los fija el proyecto técnico.</p>
""",
        "faq": [
            ("¿Cuántos sacos de hormigón de 25 kg hay en un metro cúbico?", "Unos 84 sacos, aunque depende del producto: mira el rendimiento en litros que indica el saco."),
            ("¿Qué espesor debe tener una solera?", "Para patios y suelos de paso se suelen usar de 10 a 15 cm; para la entrada de coches, 15 cm o más, con mallazo."),
            ("¿Cuándo compensa pedir hormigón en camión?", "A partir de 1 o 2 m³ suele salir más barato y rápido que los sacos, si el camión puede llegar a la obra."),
        ],
        "relacionadas": ["volumen", "baldosas-suelo", "litros-pintura", "area-figuras"],
    },
{
        "slug": "consumo-electrodomesticos",
        "titulo": "Calculadora del consumo de los electrodomésticos de casa",
        "titulo_seo": "Cuánto gasta cada electrodoméstico al año: nevera, lavadora, horno…",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto gastan al año en luz la nevera, la lavadora, el lavavajillas, la secadora, el horno y otros aparatos de casa, y cuál pesa más en la factura.",
        "palabras": ["consumo electrodomesticos", "gasto luz", "nevera", "lavadora", "secadora", "lavavajillas", "horno", "kwh al año"],
        "intro": "Indica cuánto usas cada aparato y el precio del kWh de tu factura. Pon 0 en los que no tengas. Los consumos son medias de aparatos modernos.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio del kWh", "valor": 0.15, "min": 0, "paso": 0.01, "unidad": "€/kWh"},
            {"id": "nevera", "etiqueta": "Frigorífico (consumo de la etiqueta energética)", "valor": 250, "min": 0, "paso": 10, "unidad": "kWh/año", "ayuda": "Viene en la etiqueta. Un combi moderno gasta entre 150 y 300 kWh al año."},
            {"id": "lav", "etiqueta": "Lavadoras a la semana", "valor": 4, "min": 0, "paso": 1, "ayuda": "Unos 0,9 kWh por lavado a 40 °C."},
            {"id": "lavv", "etiqueta": "Lavavajillas a la semana", "valor": 4, "min": 0, "paso": 1, "ayuda": "Unos 1 kWh por lavado en programa normal."},
            {"id": "sec", "etiqueta": "Secadora a la semana", "valor": 0, "min": 0, "paso": 1, "ayuda": "Unos 2,5 kWh por ciclo (1,2 kWh si es de bomba de calor)."},
            {"id": "secbc", "etiqueta": "Tipo de secadora", "tipo": "opciones", "valor": "cond", "opciones": [("cond", "De condensación o evacuación"), ("bc", "Con bomba de calor")]},
            {"id": "horno", "etiqueta": "Horas de horno a la semana", "valor": 2, "min": 0, "paso": 0.5, "ayuda": "Unos 1,2 kWh por hora de uso."},
            {"id": "coc", "etiqueta": "Horas de vitrocerámica o inducción al día", "valor": 1, "min": 0, "paso": 0.25, "ayuda": "Unos 1,5 kWh por hora con un fuego medio-alto."},
            {"id": "tv", "etiqueta": "Horas de televisión al día", "valor": 4, "min": 0, "max": 24, "paso": 0.5, "ayuda": "Unos 100 W."},
            {"id": "pc", "etiqueta": "Horas de ordenador al día", "valor": 3, "min": 0, "max": 24, "paso": 0.5, "ayuda": "Unos 150 W un sobremesa y 50 W un portátil; tomamos 100 W."},
        ],
        "calculo": r"""
var ap = [["Frigorífico", v.nevera], ["Lavadora", v.lav * 0.9 * 52], ["Lavavajillas", v.lavv * 1.0 * 52], ["Secadora", v.sec * (v.secbc === "bc" ? 1.2 : 2.5) * 52], ["Horno", v.horno * 1.2 * 52], ["Vitrocerámica o inducción", v.coc * 1.5 * 365], ["Televisión", v.tv * 0.1 * 365], ["Ordenador", v.pc * 0.1 * 365]];
var tot = 0; ap.forEach(function (a) { tot += a[1]; });
if (tot <= 0) return "Indica el uso de al menos un aparato.";
var f = function (x, d) { return x.toLocaleString("es-ES", { minimumFractionDigits: d, maximumFractionDigits: d }); };
var r = [["Total al año", tot * v.precio, "eur"], ["Total al mes", tot * v.precio / 12, "eur"], ["Consumo total", f(tot, 0) + " kWh/año", "texto"]];
ap.filter(function (a) { return a[1] > 0; }).sort(function (x, y) { return y[1] - x[1]; }).forEach(function (a) { r.push([a[0], f(a[1] * v.precio, 2) + " €/año (" + f(a[1], 0) + " kWh, " + f(a[1] / tot * 100, 0) + " %)", "texto"]); });
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada aparato se estima la energía que gasta al año (en kWh) y se multiplica por el precio del kWh de tu factura. Los aparatos que funcionan por ciclos (lavadora, lavavajillas, secadora) se calculan por lavado; los demás, por horas de uso.</p>
<code class="formula">coste al año = kWh al año × precio del kWh</code>
<p>Consumos medios usados: lavadora 0,9 kWh por lavado a 40 °C, lavavajillas 1 kWh, secadora 2,5 kWh (1,2 kWh con bomba de calor), horno 1,2 kWh por hora, placa 1,5 kWh por hora, televisión 100 W y ordenador 100 W. El frigorífico se toma de su etiqueta energética, que ya indica el consumo anual.</p>
<p>Con los valores de ejemplo y 0,15 €/kWh, el gasto ronda los 236 € al año. Para un aparato concreto con su potencia exacta, usa la calculadora de consumo eléctrico. No se incluyen la calefacción, el aire acondicionado ni el agua caliente eléctrica, que suelen ser los mayores consumos y tienen sus propias calculadoras.</p>
""",
        "faq": [
            ("¿Qué electrodoméstico gasta más luz?", "Entre los de uso diario, el frigorífico (está siempre encendido), la placa de cocina y la secadora. Si tienes termo eléctrico o calefacción eléctrica, esos gastan aún más."),
            ("¿Cómo ahorro con la lavadora?", "Lava a 30 o 40 °C, con la carga completa, y ponla en las horas valle si tienes tarifa con discriminación horaria: casi toda la energía se va en calentar el agua."),
            ("¿Dónde veo el consumo de mi nevera?", "En la etiqueta energética, en kWh/año. Si no la tienes, búscala con el modelo en la base de datos europea EPREL."),
        ],
        "relacionadas": ["consumo-electrico", "potencia-contratada-luz", "gasto-calefaccion", "gasto-aire-acondicionado"],
    },
    {
        "slug": "precio-hora-luz",
        "titulo": "Cuánto cuesta poner un aparato en hora punta, llano o valle",
        "titulo_seo": "Precio de la luz por horas: cuánto cuesta usar un aparato en punta, llano o valle",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto cuesta usar la lavadora, el horno o cualquier aparato en hora punta, llano o valle y cuánto ahorras cambiándolo de hora.",
        "palabras": ["precio luz por horas", "hora punta", "hora valle", "llano", "tramos horarios", "2.0td", "lavadora", "cuanto cuesta"],
        "intro": "Escribe la potencia del aparato, cuánto tiempo lo usas y el precio del kWh de cada tramo que pone tu factura.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia del aparato", "valor": 2000, "min": 0, "paso": 50, "unidad": "W", "ayuda": "En la etiqueta o el manual. Una lavadora calentando agua ronda los 2.000 W; un horno, 2.500 W."},
            {"id": "h", "etiqueta": "Tiempo de uso cada vez", "valor": 1, "min": 0, "paso": 0.25, "unidad": "h"},
            {"id": "veces", "etiqueta": "Veces a la semana", "valor": 4, "min": 0, "paso": 1},
            {"id": "pp", "etiqueta": "Precio del kWh en punta", "valor": 0.20, "min": 0, "paso": 0.005, "unidad": "€/kWh", "ayuda": "Precios de ejemplo: pon los de tu factura o tu tarifa."},
            {"id": "pl", "etiqueta": "Precio del kWh en llano", "valor": 0.14, "min": 0, "paso": 0.005, "unidad": "€/kWh"},
            {"id": "pv", "etiqueta": "Precio del kWh en valle", "valor": 0.09, "min": 0, "paso": 0.005, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var kwh = v.w / 1000 * v.h;
if (!(kwh > 0)) return "Escribe la potencia y el tiempo de uso.";
var anual = v.veces * 52;
return [["Cada uso en hora punta", kwh * v.pp, "eur"], ["Cada uso en llano", kwh * v.pl, "eur"], ["Cada uso en valle", kwh * v.pv, "eur"], ["Consumo de cada uso", kwh.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " kWh", "texto"], ["Al año en punta", kwh * v.pp * anual, "eur"], ["Al año en valle", kwh * v.pv * anual, "eur"], ["Ahorro al año pasando de punta a valle", kwh * (v.pp - v.pv) * anual, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo que cuesta usar un aparato es la energía que gasta (potencia por tiempo) multiplicada por el precio del kWh en ese momento:</p>
<code class="formula">coste = potencia (kW) × horas × precio del kWh del tramo</code>
<p>Una lavadora de 2.000 W durante una hora gasta 2 kWh. A 0,20 €/kWh cuesta 0,40 €; a 0,09 €/kWh, 0,18 €.</p>
<h2>Los tramos horarios en España</h2>
<p>Con la tarifa de acceso 2.0TD, la de casi todas las casas, el día se divide en tres periodos (hora peninsular):</p>
<ul>
<li><strong>Punta</strong>: de 10 a 14 h y de 18 a 22 h, de lunes a viernes.</li>
<li><strong>Llano</strong>: de 8 a 10 h, de 14 a 18 h y de 22 a 24 h, de lunes a viernes.</li>
<li><strong>Valle</strong>: de 0 a 8 h de lunes a viernes, y todo el día los sábados, domingos y festivos nacionales.</li>
</ul>
<p>Que tu factura tenga precios distintos por tramo depende de la tarifa: el PVPC y las tarifas con discriminación horaria los tienen; muchas tarifas de precio fijo cobran lo mismo a cualquier hora, y entonces no ahorras cambiando de horario. Los aparatos que calientan (lavadora, lavavajillas, horno, termo, secadora) son los que más se notan.</p>
<p>Fuente: CNMC, Circular 3/2020 de peajes de transporte y distribución de electricidad, periodos horarios del peaje 2.0TD, consultada en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuándo es más barata la luz?", "Si tu tarifa tiene discriminación horaria, en el periodo valle: de 0 a 8 h entre semana y todo el fin de semana y los festivos nacionales."),
            ("¿Cuánto cuesta poner la lavadora?", "Un lavado a 40 °C gasta alrededor de 1 kWh: entre 0,10 y 0,20 € según el tramo y tu precio."),
            ("¿Me sirve si tengo una tarifa de precio fijo?", "Pon el mismo precio en los tres tramos: verás el coste de cada uso, pero no habrá ahorro por cambiar de hora."),
        ],
        "relacionadas": ["consumo-electrico", "consumo-electrodomesticos", "potencia-contratada-luz", "gasto-aire-acondicionado"],
    },
    {
        "slug": "litros-piscina",
        "titulo": "Calculadora de litros de una piscina",
        "titulo_seo": "Cuántos litros tiene una piscina: rectangular, redonda u ovalada",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los litros y metros cúbicos de agua de una piscina rectangular, redonda u ovalada, cuánto se tarda en llenarla y lo que cuesta el agua.",
        "palabras": ["litros piscina", "metros cubicos piscina", "volumen piscina", "piscina redonda", "piscina hinchable", "llenar piscina", "agua piscina"],
        "intro": "Elige la forma de la piscina y escribe sus medidas interiores en metros. Si el fondo tiene pendiente, usa la profundidad media.",
        "campos": [
            {"id": "f", "etiqueta": "Forma", "tipo": "opciones", "valor": "rect", "opciones": [("rect", "Rectangular o cuadrada"), ("red", "Redonda"), ("oval", "Ovalada (elipse)")]},
            {"id": "l", "etiqueta": "Largo", "valor": 8, "min": 0, "paso": 0.1, "unidad": "m", "segun": {"f": {"red": "Diámetro"}}},
            {"id": "a", "etiqueta": "Ancho", "valor": 4, "min": 0, "paso": 0.1, "unidad": "m", "segun": {"f": {"red": None}}},
            {"id": "p", "etiqueta": "Profundidad media del agua", "valor": 1.5, "min": 0, "paso": 0.05, "unidad": "m", "ayuda": "Si va de 1 m a 2 m con pendiente uniforme, la media es 1,5 m."},
            {"id": "caudal", "etiqueta": "Caudal de la manguera", "valor": 15, "min": 0, "paso": 1, "unidad": "l/min", "ayuda": "Una manguera doméstica da entre 10 y 20 litros por minuto."},
            {"id": "precio", "etiqueta": "Precio del agua", "valor": 2, "min": 0, "paso": 0.1, "unidad": "€/m³", "ayuda": "Mira el precio por m³ en tu recibo del agua."},
        ],
        "calculo": r"""
var sup = v.f === "rect" ? v.l * v.a : v.f === "red" ? Math.PI * v.l * v.l / 4 : Math.PI * v.l * v.a / 4;
var m3 = sup * v.p;
if (!(m3 > 0)) return "Escribe las medidas de la piscina.";
var r = [["Litros de agua", Math.round(m3 * 1000).toLocaleString("es-ES") + " litros", "texto"], ["Metros cúbicos", m3, "num"], ["Superficie del agua", sup.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m²", "texto"], ["Coste del agua para llenarla", m3 * v.precio, "eur"]];
if (v.caudal > 0) r.push(["Tiempo para llenarla con la manguera", m3 * 1000 / v.caudal / 60, "horas"]);
return r;
""",
        "explicacion": """
<h2>Fórmulas del volumen de una piscina</h2>
<ul>
<li><strong>Rectangular</strong>: largo × ancho × profundidad media.</li>
<li><strong>Redonda</strong>: π × diámetro² / 4 × profundidad (o 0,785 × diámetro² × profundidad).</li>
<li><strong>Ovalada (elipse)</strong>: π × largo × ancho / 4 × profundidad.</li>
</ul>
<code class="formula">litros = metros cúbicos × 1.000</code>
<p>Una piscina de 8 × 4 m con 1,5 m de profundidad media tiene 48 m³, es decir, 48.000 litros. Con una manguera de 15 l/min se tarda unas 53 horas en llenarla.</p>
<p>Si el fondo tiene pendiente, la profundidad media es la suma de la parte menos honda y la más honda dividida entre 2. Mide siempre por dentro y hasta el nivel real del agua, que suele quedar unos centímetros por debajo del borde.</p>
<p>Saber los litros sirve para dosificar el cloro y los demás productos: las cantidades se indican por m³ en la etiqueta de cada producto, y conviene seguirlas.</p>
""",
        "faq": [
            ("¿Cuántos litros tiene una piscina de 8 × 4 metros?", "Con 1,5 m de profundidad media, 48.000 litros (48 m³)."),
            ("¿Cuántos litros tiene una piscina redonda de 3 metros?", "Con 0,8 m de agua, unos 5.655 litros."),
            ("¿Cuánto cuesta llenar una piscina?", "Depende del precio del agua en tu municipio: a 2 €/m³, una piscina de 48 m³ cuesta unos 96 €. Muchos ayuntamientos tienen tarifas especiales o piden aviso para llenarla."),
        ],
        "relacionadas": ["volumen", "area-figuras", "metros-cubicos-hormigon", "litros-galones"],
    },
    {
        "slug": "rollos-papel-pintado",
        "titulo": "Calculadora de rollos de papel pintado",
        "titulo_seo": "Cuántos rollos de papel pintado necesito para una pared o habitación",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos rollos de papel pintado necesitas según el ancho de las paredes, la altura, el tamaño del rollo y el casado del dibujo.",
        "palabras": ["papel pintado", "rollos", "cuantos rollos", "empapelar", "rapport", "casado", "pared", "habitacion"],
        "intro": "Suma el ancho de las paredes que vas a empapelar y escribe la altura. Las medidas del rollo y el rapport vienen en la etiqueta.",
        "campos": [
            {"id": "ancho", "etiqueta": "Ancho total de las paredes", "valor": 14, "min": 0, "paso": 0.1, "unidad": "m", "ayuda": "Para una habitación entera, su perímetro. Por ejemplo, 4 + 3 + 4 + 3 = 14 m."},
            {"id": "alto", "etiqueta": "Altura de la pared", "valor": 2.5, "min": 0, "paso": 0.05, "unidad": "m"},
            {"id": "huecos", "etiqueta": "Ancho de puertas y ventanas que no se empapelan", "valor": 0.8, "min": 0, "paso": 0.1, "unidad": "m"},
            {"id": "ra", "etiqueta": "Ancho del rollo", "valor": 53, "min": 1, "paso": 1, "unidad": "cm"},
            {"id": "rl", "etiqueta": "Largo del rollo", "valor": 10.05, "min": 0.5, "paso": 0.05, "unidad": "m"},
            {"id": "rap", "etiqueta": "Rapport (repetición del dibujo)", "valor": 0, "min": 0, "paso": 1, "unidad": "cm", "ayuda": "0 si el papel es liso o de casado libre."},
        ],
        "calculo": r"""
var anchoUtil = Math.max(v.ancho - v.huecos, 0);
if (!(anchoUtil > 0 && v.alto > 0)) return "Escribe el ancho y la altura de las paredes.";
var tiras = Math.ceil(anchoUtil / (v.ra / 100) - 1e-9);
var rap = v.rap / 100, largoTira = v.alto + 0.1;
if (rap > 0) largoTira = Math.ceil(largoTira / rap - 1e-9) * rap;
var porRollo = Math.floor(v.rl / largoTira + 1e-9);
if (porRollo < 1) return "Las tiras (" + largoTira.toFixed(2) + " m) son más largas que el rollo: revisa la altura o el largo del rollo.";
var rollos = Math.ceil(tiras / porRollo);
return [["Rollos necesarios", rollos, "int"], ["Recomendado con uno de repuesto", rollos + 1, "int"], ["Tiras de papel", tiras, "int"], ["Tiras que salen de cada rollo", porRollo, "int"], ["Largo de cada tira", largoTira.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calculan los rollos</h2>
<p>El papel pintado se coloca en tiras verticales del alto de la pared, así que no basta con dividir metros cuadrados: hay que contar cuántas tiras caben y cuántas salen de cada rollo.</p>
<ol>
<li><strong>Tiras</strong> = ancho a empapelar / ancho del rollo, redondeando hacia arriba.</li>
<li><strong>Largo de cada tira</strong> = altura + 10 cm de margen para recortar arriba y abajo. Si el dibujo tiene rapport, se redondea a un múltiplo del rapport para que case.</li>
<li><strong>Tiras por rollo</strong> = largo del rollo / largo de la tira, redondeando hacia abajo (el sobrante no sirve).</li>
<li><strong>Rollos</strong> = tiras / tiras por rollo, redondeando hacia arriba.</li>
</ol>
<p>Una habitación de 14 m de perímetro y 2,5 m de alto, descontando 0,8 m de puerta, con rollos de 0,53 × 10,05 m y sin rapport, necesita 25 tiras de 2,6 m. De cada rollo salen 3, así que hacen falta 9 rollos.</p>
<p>Compra todos los rollos del mismo lote (viene en la etiqueta), porque el tono puede variar de un lote a otro, y guarda uno de repuesto por si tienes que arreglar algo.</p>
""",
        "faq": [
            ("¿Cuánto mide un rollo de papel pintado?", "El tamaño europeo más habitual es de 0,53 m de ancho por 10,05 m de largo, unos 5,3 m². También hay rollos anchos de 0,70 m o 1,06 m."),
            ("¿Qué es el rapport?", "La distancia a la que se repite el dibujo. Cuanto mayor es, más papel se desperdicia al hacer casar una tira con la siguiente."),
            ("¿Se descuentan las ventanas?", "Solo las grandes. Por encima y por debajo de las ventanas también va papel, así que muchos prefieren no descontarlas y tener margen."),
        ],
        "relacionadas": ["litros-pintura", "baldosas-suelo", "area-figuras"],
    },
    {
        "slug": "coste-bebe-primer-ano",
        "titulo": "Cuánto cuesta un bebé el primer año",
        "titulo_seo": "Cuánto cuesta un bebé el primer año: pañales, leche, ropa y guardería",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula el gasto del primer año de un bebé: pañales, leche de fórmula, ropa, higiene, guardería y el equipamiento inicial (carrito, cuna, silla).",
        "palabras": ["coste bebe", "cuanto cuesta un bebe", "gastos bebe", "pañales", "leche de formula", "guarderia", "primer año"],
        "intro": "Los valores son orientativos: cámbialos por lo que pagas tú o lo que has visto en las tiendas.",
        "campos": [
            {"id": "pan", "etiqueta": "Pañales al día", "valor": 6, "min": 0, "paso": 1, "ayuda": "Un recién nacido usa 8 a 10; hacia el año, 4 o 5. La media del primer año ronda los 6."},
            {"id": "ppan", "etiqueta": "Precio de cada pañal", "valor": 0.22, "min": 0, "paso": 0.01, "unidad": "€"},
            {"id": "leche", "etiqueta": "Leche de fórmula al mes", "valor": 60, "min": 0, "paso": 5, "unidad": "€", "ayuda": "0 si le das el pecho."},
            {"id": "ropa", "etiqueta": "Ropa y calzado al mes", "valor": 40, "min": 0, "paso": 5, "unidad": "€"},
            {"id": "hig", "etiqueta": "Higiene, farmacia y otros al mes", "valor": 30, "min": 0, "paso": 5, "unidad": "€", "ayuda": "Toallitas, cremas, champú, chupetes, biberones…"},
            {"id": "alim", "etiqueta": "Alimentación complementaria al mes (desde los 6 meses)", "valor": 40, "min": 0, "paso": 5, "unidad": "€"},
            {"id": "guard", "etiqueta": "Guardería al mes", "valor": 0, "min": 0, "paso": 10, "unidad": "€"},
            {"id": "mguard", "etiqueta": "Meses de guardería en el primer año", "valor": 0, "min": 0, "max": 12, "paso": 1},
            {"id": "equipo", "etiqueta": "Equipamiento inicial", "valor": 1200, "min": 0, "paso": 50, "unidad": "€", "ayuda": "Carrito, silla de coche, cuna, cambiador, bañera… Mucho se puede heredar o comprar de segunda mano."},
        ],
        "calculo": r"""
var p = [["Pañales", v.pan * v.ppan * 365], ["Leche de fórmula", v.leche * 12], ["Ropa y calzado", v.ropa * 12], ["Higiene y farmacia", v.hig * 12], ["Alimentación complementaria", v.alim * 6], ["Guardería", v.guard * v.mguard], ["Equipamiento inicial", v.equipo]];
var tot = 0; p.forEach(function (x) { tot += x[1]; });
var r = [["Total del primer año", tot, "eur"], ["Media al mes", tot / 12, "eur"]];
p.forEach(function (x) { if (x[1] > 0) r.push([x[0], x[1], "eur"]); });
return r;
""",
        "explicacion": """
<h2>Qué se cuenta</h2>
<p>La calculadora suma los gastos del primer año agrupados en partidas:</p>
<code class="formula">total = pañales/día × precio × 365 + (leche + ropa + higiene) × 12 + alimentación × 6 + guardería × meses + equipamiento</code>
<ul>
<li><strong>Pañales</strong>: es el gasto fijo más constante. Con 6 al día a 0,22 € salen unos 480 € al año.</li>
<li><strong>Leche</strong>: con lactancia materna exclusiva este gasto desaparece; con leche de fórmula es una de las partidas grandes.</li>
<li><strong>Alimentación complementaria</strong>: se cuenta a partir de los 6 meses, que es cuando se suele empezar con otros alimentos.</li>
<li><strong>Guardería</strong>: depende mucho de la comunidad autónoma y de si es pública o privada. En varias comunidades el primer ciclo de infantil ya es gratuito en centros públicos o concertados, al menos en algún curso.</li>
<li><strong>Equipamiento</strong>: es un pago único y es donde más se ahorra heredando o comprando de segunda mano. La silla de coche conviene comprarla nueva u homologada y sin golpes.</li>
</ul>
<p>Con los valores de ejemplo (sin guardería), el primer año cuesta unos 3.480 €, una media de unos 290 € al mes.</p>
""",
        "faq": [
            ("¿Cuánto cuesta un bebé al mes?", "Sin guardería y sin contar el equipamiento inicial, entre 150 y 250 € al mes es habitual. Con guardería privada puede duplicarse."),
            ("¿Cuántos pañales usa un bebé el primer año?", "Unos 2.000 a 2.500, más al principio que al final del año."),
            ("¿Hay ayudas por tener un bebé?", "Sí: por ejemplo, la deducción por maternidad del IRPF o el complemento de ayuda para la infancia, según tus ingresos. Consulta la Agencia Tributaria y la Seguridad Social para tu caso."),
        ],
        "relacionadas": ["semanas-embarazo", "fecha-parto", "ahorro-objetivo", "regla-50-30-20"],
    },
    {
        "slug": "presupuesto-boda",
        "titulo": "Calculadora del presupuesto de una boda",
        "titulo_seo": "Presupuesto de boda: cuánto cuesta por invitado y en total",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula el presupuesto de tu boda: banquete por invitado, finca, fotos, música, vestido, flores y otros gastos, con el total y el coste por invitado.",
        "palabras": ["presupuesto boda", "cuanto cuesta una boda", "precio por cubierto", "menu boda", "coste por invitado", "organizar boda"],
        "intro": "Los valores son orientativos: cámbialos por los presupuestos que te hayan dado. Pon 0 en lo que no vayas a tener.",
        "campos": [
            {"id": "inv", "etiqueta": "Número de invitados", "valor": 120, "min": 1, "paso": 1},
            {"id": "menu", "etiqueta": "Precio del menú por invitado", "valor": 110, "min": 0, "paso": 5, "unidad": "€", "ayuda": "Incluye bebida y tarta si van en el menú."},
            {"id": "barra", "etiqueta": "Barra libre por invitado", "valor": 20, "min": 0, "paso": 1, "unidad": "€"},
            {"id": "finca", "etiqueta": "Alquiler del espacio o la finca", "valor": 2000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "foto", "etiqueta": "Fotografía y vídeo", "valor": 2200, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "musica", "etiqueta": "Música (DJ, banda, ceremonia)", "valor": 1200, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "vest", "etiqueta": "Vestido, traje, calzado y complementos", "valor": 2500, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "flores", "etiqueta": "Flores y decoración", "valor": 1200, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "otros", "etiqueta": "Otros (anillos, invitaciones, detalles, peluquería, transporte…)", "valor": 2000, "min": 0, "paso": 50, "unidad": "€"},
            {"id": "imprev", "etiqueta": "Margen para imprevistos", "valor": 10, "min": 0, "max": 50, "paso": 1, "unidad": "%"},
        ],
        "calculo": r"""
var banquete = v.inv * (v.menu + v.barra), fijo = v.finca + v.foto + v.musica + v.vest + v.flores + v.otros;
var base = banquete + fijo, imp = base * v.imprev / 100, tot = base + imp;
return [["Presupuesto total", tot, "eur"], ["Coste por invitado", tot / v.inv, "eur"], ["Banquete y barra libre", banquete, "eur"], ["Resto de gastos", fijo, "eur"], ["Margen para imprevistos", imp, "eur"], ["Peso del banquete en el total", base > 0 ? banquete / base * 100 : 0, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El presupuesto de una boda tiene una parte que crece con cada invitado (el menú y la barra libre) y otra fija que se paga igual con 50 que con 200 invitados (la finca, las fotos, la música, el vestido…):</p>
<code class="formula">total = invitados × (menú + barra libre) + gastos fijos + margen de imprevistos</code>
<p>Con los valores de ejemplo, 120 invitados con un menú de 110 € y barra libre de 20 €, el banquete cuesta 15.600 € y el resto de partidas, 11.100 €. Con un 10 % de margen, el total es de 29.370 €, unos 245 € por invitado.</p>
<p>El banquete suele ser más de la mitad del presupuesto, así que la lista de invitados es lo que más mueve la cifra: cada invitado menos ahorra el precio del menú y la barra, no el coste medio por invitado.</p>
<p>Un margen del 10 % es prudente: casi siempre aparecen gastos que no estaban previstos (horas extra del fotógrafo, más bebida, transporte de invitados, pruebas del vestido).</p>
""",
        "faq": [
            ("¿Cuánto cuesta una boda de 100 invitados?", "Con un menú de unos 110 € y gastos fijos parecidos a los del ejemplo, entre 22.000 y 27.000 €, según lo que incluyas."),
            ("¿Qué es lo que más encarece una boda?", "El número de invitados, porque multiplica el menú y la barra libre. Después suelen ir el espacio, las fotos y el vestido."),
            ("¿Cuánto regalar en una boda?", "No hay una cifra fija; mucha gente toma como referencia lo que calcula que cuesta su cubierto. La calculadora te da el coste medio por invitado."),
        ],
        "relacionadas": ["dividir-cuenta", "ahorro-objetivo", "repartir-gastos-viaje", "regla-50-30-20"],
    },
    {
        "slug": "tiempo-coccion-pavo",
        "titulo": "Tiempo de horno del pavo según el peso",
        "titulo_seo": "Cuánto tiempo se hornea un pavo: tiempo según los kilos, relleno o sin rellenar",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto tiempo hay que asar un pavo en el horno a 163 °C según su peso, si va relleno y si está congelado, con la temperatura interna segura.",
        "palabras": ["tiempo horno pavo", "cuanto tiempo pavo", "pavo relleno", "pavo navidad", "thanksgiving", "kilos", "asar pavo", "temperatura pavo"],
        "intro": "Escribe el peso del pavo y elige si va relleno y si lo metes al horno congelado. Los tiempos son para un horno a 163 °C (325 °F).",
        "campos": [
            {"id": "p", "etiqueta": "Peso del pavo", "valor": 6, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "kg", "opciones": [("kg", "Kilos"), ("lb", "Libras")]},
            {"id": "rel", "etiqueta": "¿Va relleno?", "tipo": "opciones", "valor": "no", "opciones": [("no", "Sin relleno"), ("si", "Relleno")]},
            {"id": "cong", "etiqueta": "Estado", "tipo": "opciones", "valor": "no", "opciones": [("no", "Descongelado o fresco"), ("si", "Congelado (sin descongelar)")]},
        ],
        "calculo": r"""
var lb = v.u === "kg" ? v.p / 0.45359237 : v.p;
if (!(lb > 0)) return "Escribe el peso del pavo.";
if (lb > 24) return "La tabla del USDA llega hasta 24 libras (unos 10,9 kg). Con un pavo más grande, usa un termómetro y calcula unos 15 minutos más por cada libra extra, comprobando que llega a 74 °C.";
var T = v.rel === "si" ? [[8, 2.5, 3.5], [12, 3, 3.5], [14, 3.5, 4], [18, 4, 4.25], [20, 4.25, 4.75], [24, 4.75, 5.25]] : [[8, 1.5, 3.25], [12, 2.75, 3], [14, 3, 3.75], [18, 3.75, 4.25], [20, 4.25, 4.5], [24, 4.5, 5]];
if (v.rel === "si" && v.cong === "si") return "Un pavo congelado no se debe rellenar: el relleno no llegaría a una temperatura segura. Ásalo sin relleno y cocina el relleno aparte.";
if (v.rel === "si" && lb < 6) return "Para un pavo o pechuga de menos de 6 libras (2,7 kg) relleno no hay tiempos de referencia: mejor cocina el relleno aparte.";
var fila = T.filter(function (r) { return lb <= r[0]; })[0];
var k = v.cong === "si" ? 1.5 : 1, a = fila[1] * k, b = fila[2] * k;
var h = function (x) { var m = Math.round(x * 60); return Math.floor(m / 60) + " h" + (m % 60 ? " " + (m % 60) + " min" : ""); };
return [["Tiempo de horno", "entre " + h(a) + " y " + h(b), "texto"], ["Temperatura del horno", "163 °C (325 °F)", "texto"], ["Temperatura interna segura", "74 °C (165 °F) en muslo, ala y pechuga", "texto"], ["Peso en libras", lb.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " lb", "texto"], ["Reposo antes de trinchar", "20 minutos", "texto"]];
""",
        "explicacion": """
<h2>Cuánto tiempo necesita un pavo en el horno</h2>
<p>Esta calculadora usa la tabla de tiempos del Servicio de Inocuidad y Seguridad Alimentaria (FSIS) del Departamento de Agricultura de EE. UU. para un horno a <strong>163 °C (325 °F)</strong>. Busca el tramo de peso de tu pavo y te da el tiempo mínimo y máximo aproximado:</p>
<ul>
<li><strong>Sin relleno</strong>: de 3,6 a 5,4 kg, entre 2 h 45 min y 3 h; de 6,4 a 8,2 kg, entre 3 h 45 min y 4 h 15 min; de 9,1 a 10,9 kg, entre 4 h 30 min y 5 h.</li>
<li><strong>Relleno</strong>: en general, hasta media hora más que sin relleno, porque el relleno también tiene que llegar a 74 °C.</li>
<li><strong>Congelado</strong>: se puede asar sin descongelar, pero tarda al menos un 50 % más.</li>
</ul>
<p>El tiempo es solo una guía: lo que indica que el pavo está hecho es la <strong>temperatura interna de 74 °C (165 °F)</strong>, medida con un termómetro de cocina en la parte más interna del muslo y del ala y en la parte más gruesa de la pechuga. Al sacarlo, déjalo reposar unos 20 minutos para que los jugos se repartan y sea más fácil trincharlo.</p>
<p>Fuente: FSIS-USDA, guía "Hablemos de pavo" (tabla de tiempos de asado a 325 °F), consultada en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto tiempo se hornea un pavo de 6 kilos?", "Sin relleno, entre 3 h y 3 h 45 min a 163 °C; relleno, entre 3 h 30 min y 4 h. Confírmalo con un termómetro: 74 °C en el muslo."),
            ("¿A qué temperatura está hecho el pavo?", "A 74 °C (165 °F) de temperatura interna, en el muslo, el ala y la parte más gruesa de la pechuga."),
            ("¿Se puede asar un pavo congelado?", "Sí, pero tarda al menos un 50 % más. Lo que no se debe hacer es descongelarlo a temperatura ambiente."),
            ("¿Es mejor rellenarlo o hacer el relleno aparte?", "El FSIS recomienda cocinar el relleno aparte: así es más fácil que todo llegue a una temperatura segura sin que la carne se seque."),
        ],
        "relacionadas": ["kg-libras", "celsius-fahrenheit", "dividir-cuenta", "cuenta-atras"],
    },
    {
        "slug": "propina",
        "titulo": "Calculadora de propina",
        "titulo_seo": "Calculadora de propina: cuánto dejar y cuánto paga cada uno",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la propina de una cuenta según el porcentaje que quieras dejar y cuánto le toca pagar a cada persona, con redondeo opcional.",
        "palabras": ["propina", "calcular propina", "10%", "15%", "restaurante", "cuenta", "dividir", "tip", "cuanto dejar de propina"],
        "intro": "Escribe el importe de la cuenta, el porcentaje de propina y cuántas personas pagáis.",
        "campos": [
            {"id": "cuenta", "etiqueta": "Importe de la cuenta", "valor": 80, "min": 0, "paso": "any"},
            {"id": "pct", "etiqueta": "Propina", "valor": 10, "min": 0, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "n", "etiqueta": "Número de personas", "valor": 2, "min": 1, "paso": 1},
            {"id": "red", "etiqueta": "Redondear lo que paga cada uno", "tipo": "opciones", "valor": "no", "opciones": [("no", "No redondear"), ("1", "Hacia arriba, a la unidad"), ("5", "Hacia arriba, de 5 en 5")]},
        ],
        "calculo": r"""
var n = Math.max(1, Math.round(v.n));
if (!(v.cuenta > 0)) return "Escribe el importe de la cuenta.";
var f = function (x) { return x.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var prop = v.cuenta * v.pct / 100, total = v.cuenta + prop, cada = total / n;
if (v.red !== "no") { var r = Number(v.red); cada = Math.ceil(cada / r - 1e-9) * r; total = cada * n; prop = total - v.cuenta; }
return [["Paga cada persona", f(cada), "texto"], ["Propina", f(prop), "texto"], ["Total con propina", f(total), "texto"], ["Propina real", (prop / v.cuenta * 100).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " %", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula la propina</h2>
<code class="formula">propina = cuenta × porcentaje / 100 · cada persona = (cuenta + propina) / personas</code>
<p>Ejemplo: en una cuenta de 80 con un 10 % de propina, la propina es 8 y el total, 88. Entre dos personas, 44 cada una. Si redondeas hacia arriba de 5 en 5, cada uno paga 45 y la propina real sube a 10, un 12,5 %.</p>
<h2>Cuánto se deja de propina</h2>
<p>Depende mucho del país. En España la propina es voluntaria y no hay un porcentaje fijo: se suele dejar el redondeo o entre un 5 % y un 10 % si el servicio ha sido bueno. En México y buena parte de Latinoamérica lo habitual es entre el 10 % y el 15 %; en algunos países, como Colombia, la cuenta puede traer un "servicio" sugerido del 10 % que el cliente puede aceptar o rechazar. En Estados Unidos se espera entre el 15 % y el 20 %.</p>
<p>La calculadora sirve con cualquier moneda: solo tienes que escribir el importe tal como aparece en la cuenta.</p>
""",
        "faq": [
            ("¿Cuánto es el 10 % de propina de 50?", "5, con un total de 55."),
            ("¿La propina se calcula antes o después del IVA?", "Normalmente sobre el total de la cuenta, con impuestos incluidos, que es el importe que ves. Si prefieres calcularla sobre la base, escribe el importe sin IVA."),
            ("¿Es obligatorio dejar propina en España?", "No. En España la propina es voluntaria."),
        ],
        "relacionadas": ["dividir-cuenta", "porcentaje", "repartir-gastos-viaje", "descuento"],
    },
    {
        "slug": "ladrillos-metro-cuadrado",
        "titulo": "Calculadora de ladrillos por metro cuadrado",
        "titulo_seo": "Cuántos ladrillos o bloques necesito por m² de pared",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos ladrillos o bloques necesitas para una pared según su tamaño, el grosor de la junta, los huecos de puertas y ventanas y un margen de roturas.",
        "palabras": ["ladrillos por m2", "cuantos ladrillos", "bloques de hormigon", "pared", "tabique", "junta", "obra", "ladrillo hueco"],
        "intro": "Escribe las medidas de la pared, los huecos que no se construyen y el tamaño de la pieza tal como queda vista en la pared (largo y alto).",
        "campos": [
            {"id": "largo", "etiqueta": "Largo de la pared", "valor": 5, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "alto", "etiqueta": "Alto de la pared", "valor": 2.5, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "huecos", "etiqueta": "Superficie de puertas y ventanas", "valor": 1.6, "min": 0, "paso": "any", "unidad": "m²"},
            {"id": "pl", "etiqueta": "Largo de la pieza", "valor": 24, "min": 1, "paso": "any", "unidad": "cm", "ayuda": "Un ladrillo común en España mide 24 × 11,5 × 7 cm; un bloque de hormigón, 40 × 20 × 20 cm."},
            {"id": "ph", "etiqueta": "Alto de la pieza", "valor": 7, "min": 1, "paso": "any", "unidad": "cm"},
            {"id": "j", "etiqueta": "Grosor de la junta de mortero", "valor": 1, "min": 0, "paso": "any", "unidad": "cm"},
            {"id": "m", "etiqueta": "Margen de roturas y cortes", "valor": 5, "min": 0, "max": 50, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
var sup = v.largo * v.alto - v.huecos;
if (!(sup > 0)) return "La superficie de la pared (largo × alto menos huecos) tiene que ser mayor que cero.";
var porM2 = 10000 / ((v.pl + v.j) * (v.ph + v.j)), n = sup * porM2, total = Math.ceil(n * (1 + v.m / 100));
return [["Piezas necesarias (con margen)", total, "int"], ["Piezas por m²", porM2.toLocaleString("es-ES", { maximumFractionDigits: 1 }), "texto"], ["Superficie a construir", sup.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m²", "texto"], ["Piezas sin margen", Math.ceil(n), "int"]];
""",
        "explicacion": """
<h2>Cómo se calculan los ladrillos de una pared</h2>
<p>Cada ladrillo ocupa en la pared su cara vista más la junta de mortero que lo rodea. Dividiendo un metro cuadrado (10.000 cm²) entre esa superficie sale el número de piezas por m²:</p>
<code class="formula">piezas por m² = 10.000 / ((largo + junta) × (alto + junta)) · total = (largo × alto − huecos) × piezas por m² × (1 + margen)</code>
<p>Ejemplo: con ladrillos de 24 × 7 cm vistos de canto (tabique o muro de medio pie) y juntas de 1 cm, caben 10.000 / (25 × 8) = 50 ladrillos por m². En una pared de 5 × 2,5 m con una puerta de 1,6 m², hacen falta 10,9 m² × 50 = 545 ladrillos, y 573 con un 5 % de margen.</p>
<p>Las medidas que importan son las de la cara que queda a la vista. Si el muro es de un pie (el ladrillo colocado a tizón, atravesando el muro), la cara vista es la testa de 11,5 × 7 cm y se necesitan muchas más piezas. Con bloques de hormigón de 40 × 20 cm y juntas de 1 cm salen unas 11,6 piezas por m².</p>
""",
        "faq": [
            ("¿Cuántos ladrillos entran en un metro cuadrado?", "Con ladrillo de 24 × 7 cm a soga y junta de 1 cm, unos 50. Con bloques de 40 × 20 cm, unos 12."),
            ("¿Qué margen de roturas debo poner?", "Entre un 5 % y un 10 %, según la cantidad de cortes y lo delicada que sea la pieza."),
            ("¿Se restan las puertas y ventanas?", "Sí: resta su superficie, porque en esos huecos no se ponen ladrillos."),
        ],
        "relacionadas": ["metros-cubicos-hormigon", "baldosas-suelo", "litros-pintura", "area-figuras"],
    },
    {
        "slug": "dias-de-vida",
        "titulo": "Cuántos días he vivido",
        "titulo_seo": "¿Cuántos días he vivido? Días, horas y minutos desde que naciste",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos días, semanas, horas y minutos has vivido desde tu nacimiento y cuándo cumplirás tus próximos 10.000 o 20.000 días.",
        "palabras": ["cuantos dias he vivido", "dias vividos", "horas vividas", "minutos vividos", "10000 dias", "dias desde que naci", "semanas de vida"],
        "intro": "Elige tu fecha de nacimiento. Si quieres, cambia la fecha de cálculo (por defecto, hoy).",
        "campos": [
            {"id": "nac", "etiqueta": "Fecha de nacimiento", "tipo": "fecha", "valor": "1990-05-20"},
            {"id": "ref", "etiqueta": "Contar hasta", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var a = new Date(v.nac + "T00:00:00Z"), b = new Date(v.ref + "T00:00:00Z");
if (isNaN(a) || isNaN(b)) return "Elige las dos fechas.";
if (b < a) return "La fecha de cálculo es anterior al nacimiento.";
var d = Math.round((b - a) / 86400000);
var prox = (Math.floor(d / 1000) + 1) * 1000;
var hito = [10000, 15000, 20000, 25000, 30000].filter(function (x) { return x > d; })[0] || prox;
var fecha = function (n) { var x = new Date(a.getTime() + n * 86400000); return x.getUTCDate() + "/" + (x.getUTCMonth() + 1) + "/" + x.getUTCFullYear(); };
return [["Días vividos", d, "int"], ["Semanas", Math.floor(d / 7), "int"], ["Meses (aprox.)", Math.floor(d / 30.4375), "int"], ["Horas", d * 24, "int"], ["Minutos", d * 1440, "int"], ["Segundos", d * 86400, "int"], ["Próximo millar de días", prox.toLocaleString("es-ES") + " días: el " + fecha(prox) + " (faltan " + (prox - d) + ")", "texto"], ["Próximo gran hito", hito.toLocaleString("es-ES") + " días: el " + fecha(hito), "texto"]];
""",
        "explicacion": """
<h2>Cómo se cuentan los días vividos</h2>
<p>La calculadora cuenta los días naturales que hay entre tu fecha de nacimiento y la fecha elegida, incluidos los 29 de febrero de los años bisiestos. A partir de ahí:</p>
<code class="formula">semanas = días / 7 · horas = días × 24 · minutos = días × 1.440 · segundos = días × 86.400</code>
<p>Ejemplo: una persona nacida el 20 de mayo de 1990 cumplió 10.000 días el 5 de octubre de 2017 y cumplirá 15.000 el 14 de junio de 2031.</p>
<p>Las horas y los minutos se cuentan desde la medianoche del día en que naciste, sin tener en cuenta la hora exacta del parto. Los meses son aproximados (un mes medio tiene 30,44 días).</p>
<p>Mucha gente celebra los <strong>10.000 días</strong> (unos 27 años y 4 meses) como un cumpleaños especial.</p>
""",
        "faq": [
            ("¿A qué edad se cumplen 10.000 días?", "A los 27 años, 4 meses y entre 15 y 18 días, según los bisiestos que haya por medio."),
            ("¿Cuántos días tiene un año?", "365, y 366 en los bisiestos; de media, 365,25."),
            ("¿Cuenta la hora a la que nací?", "No: cuenta días completos desde la fecha de nacimiento."),
        ],
        "relacionadas": ["edad", "dias-entre-fechas", "cuenta-atras", "edad-en-el-ano"],
    },
    {
        "slug": "consumo-agua-casa",
        "titulo": "Calculadora de consumo de agua en casa",
        "titulo_seo": "¿Cuánta agua gasto en casa? Litros al día por duchas, cisterna y lavadoras",
        "categoria": "dia-a-dia",
        "descripcion": "Estima los litros de agua que gasta tu casa al día y al mes en duchas, cisternas, grifos, lavadoras y lavavajillas, y cuánto cuesta.",
        "palabras": ["consumo de agua", "litros de agua al dia", "cuanta agua gasto", "agua ducha", "cisterna litros", "lavadora litros", "factura del agua", "m3 al mes"],
        "intro": "Indica cuántas personas viven en casa y vuestros hábitos. Los valores por defecto son medias orientativas.",
        "campos": [
            {"id": "pers", "etiqueta": "Personas en casa", "valor": 3, "min": 1, "paso": 1},
            {"id": "duchas", "etiqueta": "Duchas por persona al día", "valor": 1, "min": 0, "paso": "any"},
            {"id": "mind", "etiqueta": "Minutos por ducha", "valor": 8, "unidad": "min", "min": 0, "paso": "any"},
            {"id": "caudal", "etiqueta": "Caudal de la ducha", "valor": 9, "unidad": "L/min", "min": 0, "paso": "any", "ayuda": "Una alcachofa normal gasta de 9 a 12 litros por minuto; una de bajo consumo, de 5 a 7."},
            {"id": "cist", "etiqueta": "Veces que se tira de la cisterna por persona al día", "valor": 5, "min": 0, "paso": 1},
            {"id": "lcist", "etiqueta": "Litros por descarga de la cisterna", "valor": 6, "unidad": "L", "min": 0, "paso": "any", "ayuda": "Cisternas modernas: 3 a 6 L. Antiguas: 9 a 12 L."},
            {"id": "grifo", "etiqueta": "Minutos de grifo por persona al día", "valor": 5, "unidad": "min", "min": 0, "paso": "any", "ayuda": "Lavarse las manos y los dientes, cocinar, fregar a mano... Un grifo gasta unos 6 a 10 L por minuto."},
            {"id": "lav", "etiqueta": "Lavadoras a la semana", "valor": 4, "min": 0, "paso": 1},
            {"id": "lvj", "etiqueta": "Lavavajillas a la semana", "valor": 5, "min": 0, "paso": 1},
            {"id": "precio", "etiqueta": "Precio del agua por m³", "valor": 2, "unidad": "€", "min": 0, "paso": "any", "ayuda": "Mira tu factura: divide el total entre los m³ consumidos. Varía mucho según el municipio."},
        ],
        "calculo": r"""
if (!(v.pers >= 1)) return "Indica cuántas personas viven en casa.";
var ducha = v.pers * v.duchas * v.mind * v.caudal;
var cist = v.pers * v.cist * v.lcist;
var grifo = v.pers * v.grifo * 8;
var lav = v.lav * 50 / 7, lvj = v.lvj * 12 / 7;
var dia = ducha + cist + grifo + lav + lvj;
if (!isFinite(dia)) return "Revisa los datos.";
var mes = dia * 365 / 12;
return [["Litros al día en casa", Math.round(dia), "int"], ["Litros por persona al día", Math.round(dia / v.pers), "int"], ["Metros cúbicos al mes", (mes / 1000).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " m³", "texto"], ["Coste aproximado al mes", mes / 1000 * v.precio, "eur"], ["Coste aproximado al año", dia * 365 / 1000 * v.precio, "eur0"], ["Duchas (litros al día)", Math.round(ducha), "int"], ["Cisterna (litros al día)", Math.round(cist), "int"], ["Grifos (litros al día)", Math.round(grifo), "int"], ["Lavadora (litros al día)", Math.round(lav), "int"], ["Lavavajillas (litros al día)", Math.round(lvj), "int"]];
""",
        "explicacion": """
<h2>Cómo se estima el consumo de agua</h2>
<p>La calculadora suma lo que gasta cada uso del agua en casa:</p>
<ul>
<li><strong>Duchas</strong>: personas × duchas al día × minutos × litros por minuto de la alcachofa.</li>
<li><strong>Cisterna</strong>: personas × descargas al día × litros por descarga.</li>
<li><strong>Grifos</strong>: personas × minutos al día × 8 litros por minuto (valor medio).</li>
<li><strong>Lavadora</strong>: unos 50 litros por lavado, repartidos entre los 7 días de la semana.</li>
<li><strong>Lavavajillas</strong>: unos 12 litros por lavado.</li>
</ul>
<code class="formula">m³ al mes = litros al día × 365 / 12 / 1.000 · coste = m³ × precio por m³</code>
<p>Ejemplo con los valores por defecto (3 personas): duchas 216 L, cisterna 90 L, grifos 120 L, lavadora 29 L y lavavajillas 9 L. En total, unos 463 litros al día, 154 por persona, y unos 14,1 m³ al mes.</p>
<p>Es una estimación: los litros de lavadoras y lavavajillas dependen del modelo (los eficientes gastan menos) y el precio del agua cambia mucho de un municipio a otro. Lo que más se puede recortar suele ser la ducha: una alcachofa de bajo consumo o un par de minutos menos ahorran decenas de litros al día.</p>
""",
        "faq": [
            ("¿Cuántos litros gasta una ducha?", "Una ducha de 8 minutos con una alcachofa de 9 L/min gasta unos 72 litros."),
            ("¿Cuánta agua gasta la cisterna?", "Entre 3 y 6 litros por descarga en las modernas de doble pulsador, y hasta 12 en las antiguas."),
            ("¿Gasta más una ducha o un baño?", "Un baño en bañera llena suele gastar de 150 a 200 litros, más que una ducha normal."),
        ],
        "relacionadas": ["agua-diaria", "litros-piscina", "metros-cubicos-litros", "gastos-piso-compartido"],
    },
    {
        "slug": "tiempo-carga-coche-electrico",
        "titulo": "Calculadora de tiempo y coste de carga de un coche eléctrico",
        "titulo_seo": "Cuánto tarda en cargarse un coche eléctrico y cuánto cuesta",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas horas tarda en cargarse un coche eléctrico según la batería y la potencia del cargador, cuánto cuesta la carga y cuántos km da.",
        "palabras": ["tiempo de carga coche electrico", "cuanto tarda en cargar un coche electrico", "coste carga coche electrico", "wallbox", "cargador 7,4 kw", "carga rapida", "kwh coche electrico", "cargar en casa"],
        "intro": "Escribe la capacidad útil de la batería, el porcentaje de carga al empezar y al terminar, la potencia del punto de carga y el precio del kWh.",
        "campos": [
            {"id": "bat", "etiqueta": "Capacidad útil de la batería", "valor": 60, "min": 1, "paso": "any", "unidad": "kWh"},
            {"id": "ini", "etiqueta": "Carga al empezar", "valor": 20, "min": 0, "max": 100, "paso": 1, "unidad": "%"},
            {"id": "fin", "etiqueta": "Carga al terminar", "valor": 80, "min": 0, "max": 100, "paso": 1, "unidad": "%"},
            {"id": "pot", "etiqueta": "Potencia del cargador", "tipo": "opciones", "valor": "7.4",
             "opciones": [("2.3", "Enchufe doméstico (2,3 kW)"), ("3.7", "Wallbox monofásico 16 A (3,7 kW)"), ("7.4", "Wallbox monofásico 32 A (7,4 kW)"), ("11", "Wallbox trifásico (11 kW)"), ("22", "Punto público trifásico (22 kW)"), ("50", "Carga rápida (50 kW)"), ("150", "Carga ultrarrápida (150 kW)"), ("otra", "Otra potencia")]},
            {"id": "potx", "etiqueta": "Potencia", "valor": 7.4, "min": 0.1, "paso": "any", "unidad": "kW",
             "segun": {"pot": {"2.3": None, "3.7": None, "7.4": None, "11": None, "22": None, "50": None, "150": None, "otra": "Potencia"}}},
            {"id": "maxc", "etiqueta": "Potencia máxima que admite el coche (opcional)", "valor": 0, "min": 0, "paso": "any", "unidad": "kW"},
            {"id": "precio", "etiqueta": "Precio de la electricidad", "valor": 0.15, "min": 0, "paso": "any", "unidad": "€/kWh"},
            {"id": "cons", "etiqueta": "Consumo del coche", "valor": 16, "min": 1, "paso": "any", "unidad": "kWh/100 km"},
        ],
        "calculo": r"""
if (!(v.bat > 0)) return "Escribe la capacidad de la batería.";
if (!(v.ini >= 0) || !(v.fin <= 100) || !(v.fin > v.ini)) return "La carga al terminar tiene que ser mayor que al empezar y no pasar del 100 %.";
var p = v.pot === "otra" ? v.potx : parseFloat(v.pot);
if (!(p > 0)) return "Escribe la potencia del cargador.";
if (v.maxc > 0 && v.maxc < p) p = v.maxc;
var ef = p > 22 ? 0.95 : 0.9;
var kwh = v.bat * (v.fin - v.ini) / 100, red = kwh / ef, h = red / p;
if (p > 22 && v.fin > 80) h *= 1 + 0.5 * (v.fin - Math.max(80, v.ini)) / (v.fin - v.ini);
var hh = Math.floor(h), mm = Math.round((h - hh) * 60); if (mm === 60) { hh++; mm = 0; }
return [["Tiempo de carga aproximado", hh + " h " + mm + " min", "texto"], ["Energía que entra en la batería", kwh.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " kWh", "texto"], ["Energía que se paga (con pérdidas)", red.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " kWh", "texto"], ["Coste de la carga", red * (v.precio || 0), "eur"], ["Kilómetros que añade", kwh / v.cons * 100, "int"], ["Coste por cada 100 km", (v.precio || 0) * v.cons / ef, "eur"], ["Potencia usada en el cálculo", p.toLocaleString("es-ES") + " kW", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula el tiempo de carga</h2>
<p>El tiempo depende de la energía que hay que meter en la batería y de la potencia con la que llega:</p>
<code class="formula">horas = (batería × (% final − % inicial) / eficiencia) / potencia del cargador</code>
<p>Ejemplo: un coche con 60 kWh útiles que pasa del 20 % al 80 % necesita 36 kWh. Con unas pérdidas del 10 % en la carga en corriente alterna, hay que sacar unos 40 kWh de la red. Con un wallbox de 7,4 kW: 40 / 7,4 = <strong>5 h 24 min</strong>. A 0,15 €/kWh, la carga cuesta unos 6 €, y con un consumo de 16 kWh/100 km esos 36 kWh dan para unos 225 km.</p>
<ul>
<li>La potencia real es la menor entre la del cargador y la que admite el coche. En alterna (casa y puntos de hasta 22 kW), muchos coches solo aceptan 7,4 u 11 kW: indícalo en «Potencia máxima que admite el coche».</li>
<li>En carga rápida, a partir del 80 % el coche reduce mucho la potencia para proteger la batería. La calculadora alarga de forma aproximada esa parte final.</li>
<li>El frío, la temperatura de la batería y el estado del cargador también influyen: toma el resultado como una estimación.</li>
</ul>
<p>El precio del kWh depende de tu tarifa: en casa, las horas valle suelen ser las más baratas; en los cargadores públicos, consulta el precio en la app del operador.</p>
""",
        "faq": [
            ("¿Cuánto tarda en cargarse un coche eléctrico en un enchufe normal?", "Con 2,3 kW, una batería de 60 kWh del 20 al 80 % tarda unas 17 horas."),
            ("¿Por qué la carga rápida se detiene en el 80 %?", "Por encima del 80 % la batería admite mucha menos potencia, así que el último tramo es muy lento; suele compensar parar en el 80 % y seguir el viaje."),
            ("¿Dónde veo la capacidad útil de la batería?", "En la ficha técnica del fabricante; la útil es algo menor que la bruta."),
        ],
        "relacionadas": ["coste-coche-electrico-vs-gasolina", "precio-hora-luz", "coste-viaje-coche", "potencia-contratada-luz"],
    },
    {
        "slug": "duracion-bombona-butano",
        "titulo": "Cuánto dura una bombona de butano",
        "titulo_seo": "¿Cuánto dura una bombona de butano? Calculadora de días y horas",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas horas y días te dura una bombona de butano según el consumo de tu estufa, calentador o cocina y las horas de uso al día.",
        "palabras": ["bombona de butano", "cuanto dura una bombona", "estufa de butano", "consumo butano", "12,5 kg", "gramos por hora", "calentador de butano", "bombona"],
        "intro": "Escribe el peso de gas de la bombona y el consumo del aparato. El consumo viene en la placa de características o en el manual, en gramos por hora (g/h) o en kW.",
        "campos": [
            {"id": "kg", "etiqueta": "Gas que trae la bombona", "valor": 12.5, "min": 0, "paso": "any", "unidad": "kg"},
            {"id": "modo", "etiqueta": "El consumo del aparato lo sé en", "tipo": "opciones", "valor": "gh", "opciones": [("gh", "Gramos por hora (g/h)"), ("kw", "Potencia en kW")]},
            {"id": "gh", "etiqueta": "Consumo máximo del aparato", "valor": 300, "min": 0, "paso": "any", "unidad": "g/h", "segun": {"modo": {"kw": None}}},
            {"id": "kw", "etiqueta": "Potencia máxima del aparato", "valor": 4.2, "min": 0, "paso": "any", "unidad": "kW", "segun": {"modo": {"gh": None}}},
            {"id": "pct", "etiqueta": "Potencia media a la que lo usas", "valor": 60, "min": 1, "max": 100, "paso": "any", "unidad": "%"},
            {"id": "h", "etiqueta": "Horas de uso al día", "valor": 5, "min": 0, "max": 24, "paso": "any", "unidad": "h"},
            {"id": "precio", "etiqueta": "Precio que pagaste por la bombona (opcional)", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Escribe los kilos de gas de la bombona.";
var gh = v.modo === "kw" ? v.kw * 1000 / 13.7 : v.gh;
if (!(gh > 0)) return "Escribe el consumo o la potencia del aparato.";
if (!(v.pct > 0 && v.pct <= 100)) return "La potencia media tiene que estar entre 1 y 100 %.";
var real = gh * v.pct / 100, horas = v.kg * 1000 / real;
var r = [["Horas de uso que da la bombona", horas, "horas"]];
if (v.h > 0) r.push(["Días que dura", horas / v.h, "num"]);
r.push(["Consumo real del aparato", Math.round(real) + " g/h", "texto"]);
if (v.precio > 0) { r.push(["Coste por hora de uso", v.precio / horas, "eur"]); if (v.h > 0) r.push(["Coste al mes (30 días)", v.precio / horas * v.h * 30, "eur"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula lo que dura una bombona</h2>
<p>Basta con dividir el gas que contiene la bombona entre lo que gasta el aparato cada hora. La bombona doméstica naranja más habitual en España lleva <strong>12,5 kg</strong> de butano; la pequeña, 6 kg.</p>
<code class="formula">horas = kg de gas × 1000 / (consumo en g/h × potencia media)</code>
<p>Si solo sabes la potencia en kW, la pasamos a gramos por hora sabiendo que un kilo de butano tiene unos 13,7 kWh de energía (poder calorífico superior): una estufa de 4,2 kW gasta unos 4.200 / 13,7 ≈ 307 g/h a la máxima potencia.</p>
<p>Ejemplo: una estufa de 300 g/h usada al 60 % gasta unos 180 g/h. Una bombona de 12,5 kg da 12.500 / 180 ≈ 69 horas; con 5 horas al día, dura unos <strong>14 días</strong>.</p>
<p>El resultado es una estimación: el consumo real cambia con el termostato, el frío que haga y lo bien aislada que esté la casa. Las bombonas no se vacían del todo de forma útil: al final la presión baja y la llama pierde fuerza.</p>
""",
        "faq": [
            ("¿Cuánto dura una bombona de butano con una estufa?", "Con una estufa normal a media potencia, entre 60 y 80 horas de uso. A 5 horas al día, unas dos semanas."),
            ("¿Y con un calentador de agua?", "Depende de las duchas: un calentador gasta mucho mientras está encendido, pero solo unos minutos al día, así que una bombona suele durar varias semanas."),
            ("¿Dónde veo el consumo de mi estufa?", "En la etiqueta o placa del aparato, normalmente como «consumo» en g/h o como potencia en kW."),
        ],
        "relacionadas": ["gasto-calefaccion", "consumo-electrodomesticos", "consumo-electrico"],
    },
    {
        "slug": "edad-bebe-semanas-meses",
        "titulo": "Edad del bebé en semanas, meses y días",
        "titulo_seo": "¿Cuántas semanas o meses tiene mi bebé? Calculadora de edad del bebé",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la edad exacta de tu bebé en semanas, meses y días desde su nacimiento, y la edad corregida si nació prematuro.",
        "palabras": ["edad del bebe", "cuantas semanas tiene mi bebe", "cuantos meses tiene mi bebe", "edad en semanas", "edad corregida", "bebe prematuro", "semanas de vida"],
        "intro": "Elige la fecha de nacimiento. Si el bebé nació antes de tiempo, indica en qué semana de embarazo nació para ver también su edad corregida.",
        "campos": [
            {"id": "nac", "etiqueta": "Fecha de nacimiento", "tipo": "fecha", "valor": "2026-08-10"},
            {"id": "ref", "etiqueta": "Calcular la edad a fecha de", "tipo": "fecha", "valor": "hoy"},
            {"id": "sg", "etiqueta": "Semana de embarazo en la que nació", "valor": 40, "min": 22, "max": 42, "paso": 1, "unidad": "semanas"},
        ],
        "calculo": r"""
var a = new Date(v.nac + "T00:00:00"), b = new Date(v.ref + "T00:00:00");
if (isNaN(a) || isNaN(b)) return "Elige las dos fechas.";
if (b < a) return "La fecha de referencia es anterior al nacimiento.";
var dias = Math.round((b - a) / 86400000);
var ym = function (x, y) {
  var m = (y.getFullYear() - x.getFullYear()) * 12 + y.getMonth() - x.getMonth(), d = y.getDate() - x.getDate();
  if (d < 0) { m--; d += new Date(y.getFullYear(), y.getMonth(), 0).getDate(); }
  return m + (m === 1 ? " mes" : " meses") + " y " + d + (d === 1 ? " día" : " días");
};
var sem = function (n) { var s = Math.floor(n / 7), d = n % 7; return s + (s === 1 ? " semana" : " semanas") + (d ? " y " + d + (d === 1 ? " día" : " días") : ""); };
var r = [["Edad en semanas", sem(dias), "texto"], ["Edad en meses", ym(a, b), "texto"], ["Días de vida", dias, "int"]];
var sg = Math.round(v.sg);
if (sg >= 22 && sg < 37) {
  var adel = (40 - sg) * 7, dc = dias - adel;
  if (dc < 0) r.push(["Edad corregida", "Todavía no ha llegado a su fecha prevista de parto (faltan " + sem(-dc) + ")", "texto"]);
  else { var fc = new Date(a.getTime() + adel * 86400000); r.push(["Edad corregida (prematuro)", sem(dc) + " · " + ym(fc, b), "texto"]); }
}
return r;
""",
        "explicacion": """
<h2>Cómo se cuenta la edad de un bebé</h2>
<p>Durante los primeros meses la edad se suele contar en <strong>semanas</strong>, porque los cambios son muy rápidos; a partir de los 3 o 4 meses se pasa a contar en <strong>meses</strong>, y desde los 2 años, en años y meses.</p>
<code class="formula">semanas = días desde el nacimiento / 7 · edad corregida = edad real − (40 − semana de nacimiento) semanas</code>
<p>Ejemplo: un bebé nacido el 10 de agosto tiene el 22 de diciembre 134 días, es decir, <strong>19 semanas y 1 día</strong>, o 4 meses y 12 días.</p>
<p>La <strong>edad corregida</strong> se usa con los bebés prematuros (nacidos antes de la semana 37) para valorar su desarrollo y crecimiento: se resta a su edad real el tiempo que se adelantó el parto respecto a la semana 40. Los pediatras la suelen tener en cuenta hasta los 2 años. Sigue siempre las indicaciones de tu pediatra.</p>
""",
        "faq": [
            ("¿Cuántas semanas son 3 meses de bebé?", "Unas 13 semanas, según los días de los meses."),
            ("¿Cuándo se deja de usar la edad corregida?", "Normalmente hacia los 2 años, cuando la diferencia ya no es significativa. Tu pediatra te lo indicará."),
            ("¿El día del nacimiento cuenta como día 0?", "Sí: el día que nace tiene 0 días, y al día siguiente cumple 1 día."),
        ],
        "relacionadas": ["semanas-embarazo", "fecha-parto", "edad", "coste-bebe-primer-ano"],
    },
    {
        "slug": "reparto-gastos-comunidad",
        "titulo": "Reparto de una derrama o de los gastos de la comunidad",
        "titulo_seo": "Cuánto me toca pagar de una derrama: reparto por coeficiente de participación",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto te toca pagar de una derrama o de los gastos de la comunidad de vecinos según tu coeficiente de participación, y la cuota en plazos.",
        "palabras": ["derrama", "coeficiente de participacion", "cuota de participacion", "gastos de comunidad", "cuanto me toca pagar derrama", "comunidad de vecinos", "propiedad horizontal"],
        "intro": "Escribe el importe total y tu coeficiente de participación, que aparece en la escritura de tu vivienda o en las cuentas de la comunidad. Si la junta acordó pagar a partes iguales, elige esa opción.",
        "campos": [
            {"id": "total", "etiqueta": "Importe total de la derrama o del gasto", "valor": 30000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "modo", "etiqueta": "Cómo se reparte", "tipo": "opciones", "valor": "coef", "opciones": [("coef", "Por coeficiente de participación"), ("igual", "A partes iguales entre las viviendas")]},
            {"id": "coef", "etiqueta": "Tu coeficiente de participación", "valor": 4.25, "min": 0, "max": 100, "paso": "any", "unidad": "%", "segun": {"modo": {"igual": None}}},
            {"id": "viv", "etiqueta": "Número de viviendas y locales que pagan", "valor": 20, "min": 1, "paso": 1, "segun": {"modo": {"coef": None}}},
            {"id": "plazos", "etiqueta": "Número de plazos para pagarla", "valor": 12, "min": 1, "paso": 1},
        ],
        "calculo": r"""
if (!(v.total > 0)) return "Escribe el importe total.";
var parte;
if (v.modo === "igual") { if (!(v.viv >= 1)) return "Escribe cuántas viviendas pagan."; parte = v.total / Math.round(v.viv); }
else { if (!(v.coef > 0 && v.coef <= 100)) return "El coeficiente tiene que estar entre 0 y 100 %."; parte = v.total * v.coef / 100; }
var pl = Math.max(1, Math.round(v.plazos || 1));
var r = [["Te toca pagar", parte, "eur"]];
if (pl > 1) r.push(["Cada plazo (" + pl + " plazos)", parte / pl, "eur"]);
r.push(["Lo que pagan los demás en conjunto", v.total - parte, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se reparte una derrama en la comunidad</h2>
<p>Según el artículo 9.1.e) de la <strong>Ley 49/1960 de Propiedad Horizontal</strong> (texto consolidado del BOE), cada propietario debe contribuir a los gastos generales «con arreglo a la cuota de participación fijada en el título o a lo especialmente establecido». Es decir, la regla general es el coeficiente de participación, salvo que los estatutos o un acuerdo válido fijen otro reparto.</p>
<code class="formula">tu parte = importe total × coeficiente / 100</code>
<p>Ejemplo: una derrama de 30.000 € para arreglar la fachada, con un coeficiente del 4,25 %, supone 30.000 × 0,0425 = <strong>1.275 €</strong>. Si se paga en 12 plazos, son 106,25 € al mes.</p>
<p>El coeficiente aparece en la escritura de la vivienda y en la nota simple del Registro de la Propiedad. La suma de todos los coeficientes del edificio es el 100 %. Algunos gastos, como el ascensor para los bajos o los locales, pueden tener reglas especiales en los estatutos: consulta con el administrador de tu comunidad.</p>
""",
        "faq": [
            ("¿Dónde encuentro mi coeficiente de participación?", "En la escritura de compraventa, en la nota simple del Registro de la Propiedad o preguntando al administrador de la comunidad."),
            ("¿Puede la comunidad repartir la derrama a partes iguales?", "Sí, si así lo establecen los estatutos o se acuerda válidamente en junta; si no, se aplica el coeficiente."),
            ("¿Quién paga la derrama si vendo el piso?", "Depende de lo que se pacte en la compraventa y de cuándo se aprobó y vence. Revísalo con el notario y el administrador."),
        ],
        "relacionadas": ["gastos-piso-compartido", "repartir-gastos-viaje", "porcentaje-de-un-total", "regla-de-tres"],
    },
    {
        "slug": "ahorro-bombillas-led",
        "titulo": "Ahorro al cambiar bombillas por LED",
        "titulo_seo": "¿Cuánto ahorro con bombillas LED? Calculadora de ahorro en la luz",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto ahorras en la factura de la luz al cambiar bombillas incandescentes o halógenas por LED, y en cuánto tiempo se amortizan.",
        "palabras": ["bombillas led", "ahorro led", "cuanto ahorro con led", "led vs halogena", "bombilla incandescente", "consumo bombilla", "ahorro factura luz"],
        "intro": "Escribe la potencia de las bombillas que tienes y la de las LED que las sustituyen (viene en la caja: una LED de 9 W da una luz parecida a una incandescente de 60 W).",
        "campos": [
            {"id": "wa", "etiqueta": "Potencia de cada bombilla antigua", "valor": 60, "min": 0, "paso": "any", "unidad": "W"},
            {"id": "wl", "etiqueta": "Potencia de cada bombilla LED", "valor": 9, "min": 0, "paso": "any", "unidad": "W"},
            {"id": "n", "etiqueta": "Número de bombillas", "valor": 10, "min": 1, "paso": 1},
            {"id": "h", "etiqueta": "Horas encendidas al día (de media)", "valor": 4, "min": 0, "max": 24, "paso": "any", "unidad": "h"},
            {"id": "kwh", "etiqueta": "Precio de la luz", "valor": 0.15, "min": 0, "paso": "any", "unidad": "€/kWh"},
            {"id": "pl", "etiqueta": "Precio de cada bombilla LED", "valor": 3, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
if (!(v.wa > 0) || !(v.wl >= 0)) return "Escribe las potencias de las bombillas.";
if (v.wl >= v.wa) return "La LED tiene que tener menos potencia que la bombilla antigua para que haya ahorro.";
if (!(v.n >= 1) || !(v.h > 0) || !(v.kwh > 0)) return "Escribe el número de bombillas, las horas de uso y el precio de la luz.";
var kwh = (v.wa - v.wl) * v.n * v.h * 365 / 1000, eur = kwh * v.kwh;
var r = [["Ahorro al año", eur, "eur"], ["Ahorro al mes", eur / 12, "eur"], ["Energía ahorrada al año", kwh, "num"], ["Reducción del consumo en iluminación", (v.wa - v.wl) / v.wa * 100, "pct"]];
if (v.pl > 0) { var meses = v.pl * v.n / eur * 12; r.push(["Las LED se pagan solas en", meses < 1 ? "menos de 1 mes" : Math.ceil(meses) + " meses", "texto"]); }
r[2][0] = "Energía ahorrada al año (kWh)";
return r;
""",
        "explicacion": """
<h2>Cómo se calcula el ahorro de las LED</h2>
<p>Una bombilla gasta su potencia (en vatios) por cada hora que está encendida. La diferencia entre la bombilla antigua y la LED, multiplicada por las horas de uso y por el precio del kWh, es lo que ahorras.</p>
<code class="formula">kWh ahorrados al año = (W antigua − W LED) × bombillas × horas al día × 365 / 1000</code>
<p>Ejemplo: cambiar 10 bombillas de 60 W por LED de 9 W, encendidas 4 horas al día, ahorra (60 − 9) × 10 × 4 × 365 / 1000 = 744,6 kWh al año. A 0,15 €/kWh son <strong>111,69 € al año</strong>, y si cada LED cuesta 3 €, se pagan solas en unos 4 meses.</p>
<p>Equivalencias aproximadas de luz: una LED de 5–6 W sustituye a una incandescente de 40 W; una de 8–10 W, a una de 60 W; y una de 13–15 W, a una de 100 W. Fíjate en los lúmenes de la caja: es la medida real de la luz que dan. Mira el precio del kWh en tu factura.</p>
""",
        "faq": [
            ("¿Cuánto gasta una bombilla LED al año?", "Una LED de 9 W encendida 4 horas al día gasta unos 13 kWh al año: unos 2 € a 0,15 €/kWh."),
            ("¿Merece la pena cambiar las halógenas por LED?", "Sí: una halógena de 50 W se sustituye por una LED de unos 5–7 W, lo que reduce el consumo cerca de un 85-90 %, y la LED dura muchas más horas."),
            ("¿Cuántos lúmenes necesito?", "Una incandescente de 60 W daba unos 800 lúmenes; busca una LED con esa cifra si quieres la misma luz."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "consumo-electrico", "precio-hora-luz", "potencia-contratada-luz"],
    },
    {
        "slug": "tiempo-lectura",
        "titulo": "Cuánto se tarda en leer un libro o un texto",
        "titulo_seo": "¿Cuánto tardo en leer un libro? Calculadora de tiempo de lectura",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto tardas en leer un libro según sus páginas o palabras y tu velocidad de lectura, y en cuántos días lo terminas leyendo un rato al día.",
        "palabras": ["tiempo de lectura", "cuanto tardo en leer un libro", "palabras por minuto", "velocidad de lectura", "minutos de lectura", "leer un libro", "paginas por hora"],
        "intro": "Elige si sabes las páginas o las palabras del texto. Un adulto lee en silencio entre 200 y 300 palabras por minuto.",
        "campos": [
            {"id": "modo", "etiqueta": "Lo que sé del texto", "tipo": "opciones", "valor": "pag", "opciones": [("pag", "Número de páginas"), ("pal", "Número de palabras")]},
            {"id": "x", "etiqueta": "Páginas", "valor": 300, "min": 0, "paso": "any", "segun": {"modo": {"pal": "Palabras"}}},
            {"id": "ppp", "etiqueta": "Palabras por página", "valor": 250, "min": 1, "paso": "any", "segun": {"modo": {"pal": None}}},
            {"id": "vel", "etiqueta": "Tu velocidad de lectura", "valor": 250, "min": 1, "paso": "any", "unidad": "palabras/min"},
            {"id": "dia", "etiqueta": "Minutos que lees al día", "valor": 30, "min": 0, "paso": "any", "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.x > 0) || !(v.vel > 0)) return "Escribe el tamaño del texto y tu velocidad de lectura.";
var pal = v.modo === "pag" ? v.x * v.ppp : v.x;
if (!(pal > 0)) return "Escribe las palabras por página.";
var min = pal / v.vel, h = Math.floor(min / 60), m = Math.round(min - h * 60);
if (m === 60) { h++; m = 0; }
var r = [["Tiempo de lectura", min < 1 ? Math.round(min * 60) + " segundos" : (h ? h + " h " : "") + m + " min", "texto"], ["Palabras en total", pal, "int"]];
if (v.dia > 0) r.push(["Días para terminarlo", Math.ceil(min / v.dia - 1e-9), "dias"]);
if (v.modo === "pag") r.push(["Páginas por hora", 60 * v.vel / v.ppp, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula el tiempo de lectura</h2>
<p>Basta con dividir las palabras del texto entre las palabras que lees por minuto. Si solo sabes las páginas, las multiplicamos por las palabras que tiene cada página: una novela de bolsillo suele tener entre 250 y 300, y un libro de tapa dura con letra pequeña, hasta 400.</p>
<code class="formula">minutos = páginas × palabras por página / palabras por minuto</code>
<p>Ejemplo: un libro de 300 páginas de 250 palabras tiene 75.000 palabras. A 250 palabras por minuto se lee en 300 minutos, es decir, <strong>5 horas</strong>; leyendo 30 minutos al día lo terminas en 10 días.</p>
<p>La velocidad depende mucho del texto: una novela se lee más deprisa que un ensayo técnico o un texto en otro idioma. Para conocer la tuya, cronométrate leyendo una página y cuenta sus palabras.</p>
""",
        "faq": [
            ("¿Cuántas palabras por minuto lee una persona normal?", "Leyendo en silencio, la mayoría de adultos lee entre 200 y 300 palabras por minuto. En voz alta, unas 150."),
            ("¿Cuánto se tarda en leer 100 páginas?", "Con 250 palabras por página y 250 palabras por minuto, unos 100 minutos, algo más de hora y media."),
            ("¿Cuánto dura un discurso de 1.000 palabras?", "En voz alta, a unas 130–150 palabras por minuto, entre 7 y 8 minutos."),
        ],
        "relacionadas": ["minutos-a-horas", "calculadora-horas", "cuenta-atras", "tiempo-descarga"],
    },
{
        "slug": "coste-por-uso",
        "titulo": "Calculadora del coste por uso de una compra",
        "titulo_seo": "Coste por uso: cuánto te cuesta cada vez que usas lo que compras",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto te cuesta cada uso de algo que compras (ropa, una bici, una cafetera, el gimnasio) y cuántos usos necesitas para que compense.",
        "palabras": ["coste por uso", "precio por uso", "merece la pena comprar", "cost per wear", "compensa comprar", "amortizar compra", "coste por puesta"],
        "intro": "Escribe lo que cuesta, cuánto podrías sacar al venderlo, cuántas veces lo usarás y durante cuánto tiempo. Si quieres compararlo con otra opción (alquilar, pagar por sesión), pon su precio por uso.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de compra", "valor": 600, "min": 0, "unidad": "€"},
            {"id": "reventa", "etiqueta": "Valor de reventa al final", "valor": 150, "min": 0, "unidad": "€", "ayuda": "Pon 0 si no lo venderás."},
            {"id": "mant", "etiqueta": "Mantenimiento al año", "valor": 50, "min": 0, "unidad": "€", "ayuda": "Revisiones, recambios, cápsulas, tintorería…"},
            {"id": "usos", "etiqueta": "Veces que lo usarás", "valor": 3, "min": 0},
            {"id": "frec", "etiqueta": "Cada", "tipo": "opciones", "valor": "52", "opciones": [("52", "Semana"), ("12", "Mes"), ("1", "Año"), ("365", "Día")]},
            {"id": "anios", "etiqueta": "Años que lo usarás", "valor": 4, "min": 0, "paso": "any", "unidad": "años"},
            {"id": "alt", "etiqueta": "Precio por uso de la alternativa", "valor": 2, "min": 0, "unidad": "€", "ayuda": "Lo que pagarías cada vez sin comprarlo (alquiler, entrada, bici compartida). Pon 0 si no quieres comparar."},
        ],
        "calculo": r"""
if (!(v.precio > 0)) return "Escribe el precio de compra.";
if (!(v.usos > 0 && v.anios > 0)) return "Escribe cuántas veces lo usarás y durante cuántos años.";
if (v.reventa > v.precio) return "El valor de reventa no debería ser mayor que el precio de compra.";
var total = v.precio - v.reventa + v.mant * v.anios;
var n = v.usos * Number(v.frec) * v.anios;
var cpu = total / n;
var r = [["Coste por uso", cpu, "eur"], ["Coste total real", total, "eur"], ["Usos en total", n, "int"], ["Coste al año", total / v.anios, "eur"]];
if (v.alt > 0) {
  var ahorro = v.alt * n - total;
  r.push([ahorro >= 0 ? "Ahorro frente a la alternativa" : "Te costaría de más frente a la alternativa", Math.abs(ahorro), "eur"]);
  r.push(["Usos necesarios para que compense", Math.ceil(total / v.alt), "int"]);
}
return r;
""",
        "explicacion": """
<h2>Qué es el coste por uso</h2>
<p>El coste por uso reparte todo lo que te cuesta una compra entre las veces que la usas. Sirve para comparar algo caro que usarás mucho con algo barato que apenas usarás, o para decidir entre comprar y alquilar:</p>
<code class="formula">coste por uso = (precio − valor de reventa + mantenimiento anual × años) ÷ número de usos</code>
<p>Ejemplo: una bici de 600 € que venderás por 150 € dentro de 4 años, con 50 € al año de mantenimiento y 3 usos por semana: (600 − 150 + 200) ÷ (3 × 52 × 4) = 650 ÷ 624 = <strong>1,04 € por uso</strong>. Si la alternativa es pagar 2 € por viaje en bici compartida, compensa a partir de 325 usos.</p>
<p>Cuanto más lo uses, más bajo sale el coste por uso. Por eso un abrigo bueno de 200 € que te pones 100 días al año durante 5 años (0,40 € por puesta) puede salir más barato que uno de 40 € que solo aguanta un invierno.</p>
<p>Sé realista con los usos: es el dato que más cambia el resultado y el que solemos sobrestimar al comprar.</p>
""",
        "faq": [
            ("¿Cómo sé si me compensa el gimnasio?", "Divide la cuota anual entre las veces que vas de verdad y compáralo con el precio de una entrada suelta o de una clase."),
            ("¿Qué pongo si no lo voy a vender?", "Un 0 en el valor de reventa. Así el coste por uso incluye todo lo que pagaste."),
            ("¿Incluyo lo que gasto al usarlo?", "Sí, si es un gasto fijo anual (mantenimiento, seguro). Si se paga cada vez (cápsulas, gasolina), súmalo aparte al coste por uso."),
        ],
        "relacionadas": ["coste-coche-al-ano", "precio-por-kilo", "cuanto-cuesta-fumar", "tasa-de-ahorro"],
    },
    {
        "slug": "renting-o-comprar-coche",
        "titulo": "Calculadora de renting o comprar coche",
        "titulo_seo": "¿Renting o comprar coche? Compara el coste total al contado, financiado o con renting",
        "categoria": "dia-a-dia",
        "descripcion": "Compara cuánto te cuesta de verdad un coche con renting, comprado al contado o financiado, contando seguro, mantenimiento, impuestos y lo que vale al venderlo.",
        "palabras": ["renting o comprar", "renting coche", "comprar coche financiado", "renting vs compra", "merece la pena el renting", "coste renting", "leasing coche particular"],
        "intro": "Escribe la cuota del renting (que normalmente incluye seguro, mantenimiento e impuesto) y los datos de compra del mismo coche. Se compara el coste durante el plazo del renting, restando lo que podrías sacar al vender el coche comprado.",
        "campos": [
            {"id": "cuota", "etiqueta": "Cuota mensual del renting", "valor": 350, "unidad": "€/mes", "min": 0, "paso": 5},
            {"id": "meses", "etiqueta": "Duración del renting", "valor": 48, "unidad": "meses", "min": 1, "paso": 12},
            {"id": "precio", "etiqueta": "Precio de compra del coche", "valor": 25000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "venta", "etiqueta": "Valor del coche al acabar el plazo", "valor": 11000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "seguro", "etiqueta": "Seguro al año (si lo compras)", "valor": 600, "unidad": "€/año", "min": 0, "paso": 10},
            {"id": "mant", "etiqueta": "Mantenimiento, ITV y neumáticos al año", "valor": 400, "unidad": "€/año", "min": 0, "paso": 10},
            {"id": "imp", "etiqueta": "Impuesto de circulación al año", "valor": 100, "unidad": "€/año", "min": 0, "paso": 5},
            {"id": "entrada", "etiqueta": "Entrada si lo financias", "valor": 5000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "tin", "etiqueta": "Interés del préstamo (TIN)", "valor": 7, "unidad": "%", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
if (!(v.meses >= 1)) return "Escribe la duración del renting en meses.";
var anios = v.meses / 12;
var gastos = (v.seguro + v.mant + v.imp) * anios;
var renting = v.cuota * v.meses;
var contado = v.precio + gastos - v.venta;
var capital = Math.max(v.precio - v.entrada, 0), i = v.tin / 1200;
var cuotaF = capital === 0 ? 0 : (i === 0 ? capital / v.meses : capital * i / (1 - Math.pow(1 + i, -v.meses)));
var financiado = Math.min(v.entrada, v.precio) + cuotaF * v.meses + gastos - v.venta;
var op = [["el renting", renting], ["comprarlo al contado", contado], ["comprarlo financiado", financiado]].sort(function (a, b) { return a[1] - b[1]; });
return [
  ["Coste total con renting", renting, "eur0"],
  ["Coste neto comprándolo al contado", contado, "eur0"],
  ["Coste neto comprándolo financiado", financiado, "eur0"],
  ["Cuota del préstamo", cuotaF, "eur"],
  ["Coste al mes con renting", renting / v.meses, "eur"],
  ["Coste al mes al contado", contado / v.meses, "eur"],
  ["Opción más barata", "Sale más barato " + op[0][0] + ", " + Math.round(op[1][1] - op[0][1]).toLocaleString("es-ES") + " € menos que " + op[1][0], "texto"]
];
""",
        "explicacion": """
<h2>Cómo se compara el renting con la compra</h2>
<p>Con el renting pagas una cuota fija y, al terminar, devuelves el coche. Al comprarlo, pagas el coche y sus gastos, pero al final te queda un coche que puedes vender. Por eso se compara el coste neto durante el mismo plazo:</p>
<code class="formula">renting = cuota × meses · contado = precio + gastos anuales × años − valor al final · financiado = entrada + cuota del préstamo × meses + gastos − valor al final</code>
<p>La cuota del préstamo se calcula con el sistema francés (cuota fija) sobre el precio menos la entrada, al mismo plazo que el renting.</p>
<p>Ejemplo: un coche de 25.000 € que vale 11.000 € a los 4 años, con 1.100 € de gastos al año, cuesta 25.000 + 4.400 − 11.000 = <strong>18.400 €</strong> al contado, frente a 350 × 48 = <strong>16.800 €</strong> de renting.</p>
<h2>Qué tener en cuenta</h2>
<ul>
<li>Comprueba qué incluye la cuota del renting: seguro a todo riesgo, mantenimiento, neumáticos, impuesto y asistencia suelen ir incluidos, pero no siempre.</li>
<li>El renting limita los kilómetros al año; los que te pases se cobran aparte, igual que los daños al devolverlo.</li>
<li>El valor del coche al final es una estimación: depende de la marca, los kilómetros y el estado. Si lo pones más bajo, la compra sale peor.</li>
<li>Si pagas al contado, también pierdes la rentabilidad que podría darte ese dinero invertido.</li>
</ul>
""",
        "faq": [
            ("¿Compensa el renting a un particular?", "Suele compensar si cambias de coche cada pocos años, haces pocos kilómetros y valoras no tener gastos imprevistos. Si te quedas el coche muchos años, comprar suele salir más barato."),
            ("¿Qué pasa al acabar el renting?", "Devuelves el coche. Algunas empresas ofrecen alargar el contrato o comprarlo por un valor residual pactado."),
            ("¿El renting incluye el seguro?", "Normalmente sí, con un seguro a todo riesgo, aunque puede tener franquicia. Revisa el contrato."),
        ],
        "relacionadas": ["coste-coche-al-ano", "cuota-prestamo-coche", "coste-coche-electrico-vs-gasolina", "prestamo-personal"],
    },
    {
        "slug": "capacidad-deposito-litros",
        "titulo": "Calculadora de litros de un depósito",
        "titulo_seo": "Cuántos litros caben en un depósito cilíndrico o rectangular (y cuántos quedan según el nivel)",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la capacidad en litros de un depósito cilíndrico (vertical u horizontal) o rectangular y cuántos litros hay según la altura del líquido.",
        "palabras": ["litros deposito", "capacidad deposito", "deposito cilindrico", "deposito horizontal litros", "deposito gasoil litros", "litros aljibe", "calcular litros tanque", "nivel deposito"],
        "intro": "Elige la forma del depósito y escribe sus medidas interiores en centímetros. Si sabes hasta dónde llega el líquido (mide con una varilla desde el fondo), verás también cuántos litros quedan.",
        "campos": [
            {"id": "forma", "etiqueta": "Forma del depósito", "tipo": "opciones", "valor": "cv", "opciones": [("cv", "Cilindro vertical (de pie)"), ("ch", "Cilindro horizontal (tumbado)"), ("rect", "Rectangular o cúbico")]},
            {"id": "d", "etiqueta": "Diámetro", "valor": 100, "unidad": "cm", "min": 0, "paso": "any", "segun": {"forma": {"cv": "Diámetro", "ch": "Diámetro", "rect": "Ancho"}}},
            {"id": "l", "etiqueta": "Altura", "valor": 120, "unidad": "cm", "min": 0, "paso": "any", "segun": {"forma": {"cv": "Altura", "ch": "Largo", "rect": "Largo"}}},
            {"id": "h", "etiqueta": "Altura", "valor": 100, "unidad": "cm", "min": 0, "paso": "any", "segun": {"forma": {"cv": None, "ch": None, "rect": "Altura"}}},
            {"id": "n", "etiqueta": "Altura del líquido desde el fondo (opcional)", "valor": 60, "unidad": "cm", "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.d > 0 && v.l > 0) || (v.forma === "rect" && !(v.h > 0))) return "Escribe todas las medidas del depósito.";
var total, actual = null, alto;
if (v.forma === "cv") { var R = v.d / 2; total = Math.PI * R * R * v.l; alto = v.l; if (v.n > 0) actual = Math.PI * R * R * Math.min(v.n, alto); }
else if (v.forma === "ch") {
  var r = v.d / 2; total = Math.PI * r * r * v.l; alto = v.d;
  if (v.n > 0) { var h = Math.min(v.n, v.d); actual = (r * r * Math.acos((r - h) / r) - (r - h) * Math.sqrt(2 * r * h - h * h)) * v.l; }
} else { total = v.d * v.l * v.h; alto = v.h; if (v.n > 0) actual = v.d * v.l * Math.min(v.n, alto); }
var res = [["Capacidad total", f(total / 1000, 1) + " litros", "texto"], ["En metros cúbicos", f(total / 1e6, 3) + " m³", "texto"]];
if (actual !== null) {
  res.push(["Litros que hay ahora", f(actual / 1000, 1) + " litros", "texto"]);
  res.push(["Porcentaje lleno", actual / total * 100, "pct"]);
  res.push(["Litros que faltan para llenarlo", f((total - actual) / 1000, 1) + " litros", "texto"]);
  if (v.n > alto) res.push(["Aviso", "La altura del líquido es mayor que la del depósito: se ha tomado como lleno", "texto"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo calcular los litros de un depósito</h2>
<p>Se calcula el volumen interior en centímetros cúbicos y se divide entre 1.000, porque 1 litro = 1.000 cm³:</p>
<code class="formula">cilindro = π × radio² × altura · rectangular = largo × ancho × altura · litros = cm³ ÷ 1.000</code>
<p>Ejemplo: un depósito cilíndrico vertical de 100 cm de diámetro y 120 cm de alto tiene π × 50² × 120 = 942.478 cm³, es decir, <strong>942,5 litros</strong>. Con el líquido a 60 cm de altura, quedan 471,2 litros (la mitad).</p>
<h2>Depósito cilíndrico horizontal</h2>
<p>En un cilindro tumbado, los litros no son proporcionales a la altura del líquido: los primeros y los últimos centímetros tienen menos litros que los del centro. Se usa el área del segmento circular que ocupa el líquido (h es la altura del líquido y r, el radio):</p>
<code class="formula">área = r² × arccos((r − h) ÷ r) − (r − h) × √(2rh − h²) · litros = área × largo ÷ 1.000</code>
<p>Mide siempre las medidas interiores: el grosor de la pared resta capacidad. Los depósitos con fondos abombados (como muchos de gasóleo) tienen algo más de capacidad que un cilindro de fondos planos.</p>
""",
        "faq": [
            ("¿Cuántos litros son un metro cúbico?", "1.000 litros."),
            ("¿Cómo sé cuánto gasóleo me queda en el depósito?", "Mete una varilla hasta el fondo, mide hasta dónde se moja y escribe esa altura en el campo del líquido, eligiendo la forma de tu depósito."),
            ("Mi depósito horizontal está a la mitad de altura, ¿tiene la mitad de litros?", "Sí, justo a la mitad del diámetro tiene la mitad. Pero a un cuarto de altura tiene bastante menos de un cuarto de los litros, alrededor del 20 %."),
        ],
        "relacionadas": ["litros-piscina", "metros-cubicos-litros", "volumen", "consumo-agua-casa"],
    },
    {
        "slug": "precio-por-metro-cuadrado",
        "titulo": "Calculadora de precio por metro cuadrado de un piso",
        "titulo_seo": "Precio por metro cuadrado de una vivienda: calcúlalo y compara dos pisos",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula el precio por metro cuadrado de un piso o un local y compara dos viviendas para saber cuál sale más barata por m².",
        "palabras": ["precio metro cuadrado", "precio m2 piso", "euros por metro cuadrado", "comparar pisos", "valor vivienda m2", "precio por m2 alquiler"],
        "intro": "Escribe el precio y los metros cuadrados de la vivienda. Si quieres compararla con otra, rellena también los datos del segundo piso (déjalos en 0 si no).",
        "campos": [
            {"id": "p1", "etiqueta": "Precio del piso", "valor": 250000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "m1", "etiqueta": "Metros cuadrados del piso", "valor": 85, "unidad": "m²", "min": 0, "paso": "any"},
            {"id": "p2", "etiqueta": "Precio del segundo piso (opcional)", "valor": 280000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "m2", "etiqueta": "Metros cuadrados del segundo piso", "valor": 100, "unidad": "m²", "min": 0, "paso": "any"},
        ],
        "calculo": r"""
if (!(v.p1 > 0 && v.m1 > 0)) return "Escribe el precio y los metros cuadrados del piso.";
var a = v.p1 / v.m1;
var r = [["Precio por m² del piso", a, "eur"]];
if (v.p2 > 0 && v.m2 > 0) {
  var b = v.p2 / v.m2;
  r.push(["Precio por m² del segundo piso", b, "eur"]);
  r.push(["Diferencia por m²", Math.abs(a - b), "eur"]);
  r.push(["Diferencia en porcentaje", Math.abs(a - b) / Math.min(a, b) * 100, "pct"]);
  r.push(["Más barato por m²", a === b ? "Los dos cuestan lo mismo por m²" : (a < b ? "El primer piso" : "El segundo piso"), "texto"]);
  r.push(["Lo que costaría el segundo piso al precio por m² del primero", a * v.m2, "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula el precio por metro cuadrado</h2>
<p>Se divide el precio de la vivienda entre su superficie. Así puedes comparar pisos de distinto tamaño:</p>
<code class="formula">precio por m² = precio ÷ metros cuadrados</code>
<p>Ejemplo: un piso de 250.000 € y 85 m² sale a 250.000 ÷ 85 = <strong>2.941,18 €/m²</strong>. Uno de 280.000 € y 100 m² sale a 2.800 €/m², así que, aunque es más caro, por metro cuadrado es un 5 % más barato.</p>
<h2>Metros útiles o construidos</h2>
<p>Compara siempre la misma medida. Los <strong>metros construidos</strong> incluyen paredes y, a veces, la parte proporcional de las zonas comunes; los <strong>metros útiles</strong> son el suelo que realmente pisas y suelen ser entre un 10 % y un 20 % menos. Los anuncios suelen dar los construidos; la nota simple del Registro y el certificado energético indican la superficie oficial.</p>
<p>El precio por m² sirve para comparar con la zona, pero no lo es todo: la planta, la orientación, el estado, el ascensor, la terraza o el garaje cambian mucho el valor de una vivienda.</p>
""",
        "faq": [
            ("¿El precio por m² se calcula con metros útiles o construidos?", "Puede hacerse con cualquiera de los dos, pero al comparar pisos usa la misma medida en todos. Los portales inmobiliarios suelen usar metros construidos."),
            ("¿Sirve también para alquileres?", "Sí: divide el alquiler mensual entre los metros y tendrás el precio de alquiler por m² al mes."),
            ("¿Cuenta la terraza en los metros?", "Depende del anuncio. Si la terraza es grande, compara mejor con los metros interiores para no distorsionar el precio."),
        ],
        "relacionadas": ["alquilar-o-comprar", "cuanta-hipoteca-puedo-pagar", "rentabilidad-alquiler", "metros-lineales-a-cuadrados"],
    },
    {
        "slug": "proporcion-cafe-agua",
        "titulo": "Calculadora de proporción de café y agua",
        "titulo_seo": "Cuántos gramos de café por ml de agua: filtro, prensa francesa, espresso, moka y cold brew",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos gramos de café necesitas para tu agua (o al revés) según el método: filtro, V60, prensa francesa, espresso, moka o cold brew.",
        "palabras": ["proporcion cafe agua", "gramos de cafe por taza", "ratio cafe", "cafe prensa francesa", "cafe v60", "cuanto cafe por litro", "cold brew proporcion", "cafetera italiana"],
        "intro": "Elige el método de preparación y escribe cuánta agua vas a usar o cuántos gramos de café tienes.",
        "campos": [
            {"id": "met", "etiqueta": "Método", "tipo": "opciones", "valor": "filtro", "opciones": [("filtro", "Filtro, V60 o Chemex (1:16)"), ("prensa", "Prensa francesa (1:15)"), ("aero", "AeroPress (1:14)"), ("goteo", "Cafetera de goteo (1:17)"), ("moka", "Cafetera italiana o moka (1:10)"), ("espresso", "Espresso (1:2 de bebida)"), ("cold", "Cold brew concentrado (1:8)"), ("otra", "Otra proporción")]},
            {"id": "ratio", "etiqueta": "Gramos de agua por cada gramo de café", "valor": 16, "min": 1, "paso": "any", "segun": {"met": {"filtro": None, "prensa": None, "aero": None, "goteo": None, "moka": None, "espresso": None, "cold": None, "otra": "Gramos de agua por cada gramo de café"}}},
            {"id": "de", "etiqueta": "Sé la cantidad de", "tipo": "opciones", "valor": "agua", "opciones": [("agua", "Agua (ml)"), ("cafe", "Café (gramos)")]},
            {"id": "x", "etiqueta": "Agua", "valor": 500, "min": 0, "paso": "any", "segun": {"de": {"agua": "Agua (ml)", "cafe": "Café (gramos)"}}},
            {"id": "int", "etiqueta": "Intensidad", "tipo": "opciones", "valor": "normal", "opciones": [("suave", "Más suave"), ("normal", "Normal"), ("fuerte", "Más fuerte")]},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var base = { filtro: 16, prensa: 15, aero: 14, goteo: 17, moka: 10, espresso: 2, cold: 8 }[v.met];
if (v.met === "otra") base = v.ratio;
if (!(base > 0)) return "Escribe la proporción.";
if (!(v.x > 0)) return "Escribe la cantidad.";
var aj = v.met === "espresso" ? { suave: 2.5, normal: 2, fuerte: 1.5 }[v.int] : base * { suave: 1.12, normal: 1, fuerte: 0.88 }[v.int];
var cafe = v.de === "agua" ? v.x / aj : v.x, agua = v.de === "agua" ? v.x : v.x * aj;
var r = [];
if (v.de === "agua") r.push(["Café que necesitas", f(cafe, 1) + " g", "texto"]); else r.push([v.met === "espresso" ? "Bebida que sale" : "Agua que necesitas", f(agua, 0) + (v.met === "espresso" ? " g (≈ ml)" : " ml"), "texto"]);
r.push(["Proporción usada", "1:" + f(aj, 1), "texto"]);
r.push(["En cucharadas soperas rasas (≈ 7 g)", f(cafe / 7, 1), "texto"]);
var mol = { filtro: "Media (como sal de mesa)", prensa: "Gruesa (como sal gorda)", aero: "Media-fina", goteo: "Media", moka: "Fina, algo más gruesa que para espresso", espresso: "Muy fina", cold: "Gruesa", otra: "Según el método" }[v.met];
r.push(["Molienda recomendada", mol, "texto"]);
if (v.met !== "espresso" && v.met !== "cold") r.push(["Tazas de unos 200 ml", f(agua / 200, 1), "texto"]);
if (v.met === "cold") r.push(["Para beberlo", "Diluye el concentrado con la misma cantidad de agua o leche", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la proporción de café y agua</h2>
<p>La proporción (o <em>ratio</em>) indica cuántos gramos de agua se usan por cada gramo de café. Un mililitro de agua pesa un gramo, así que:</p>
<code class="formula">café (g) = agua (ml) ÷ proporción · agua (ml) = café (g) × proporción</code>
<p>Ejemplo: para 500 ml de café de filtro a 1:16 necesitas 500 ÷ 16 = <strong>31,3 g de café</strong>.</p>
<h2>Proporciones habituales</h2>
<ul>
<li><strong>Filtro, V60 y Chemex</strong>: de 1:15 a 1:17. El punto de partida más usado es 1:16 (unos 60 g por litro).</li>
<li><strong>Prensa francesa</strong>: 1:15, con molienda gruesa y unos 4 minutos de infusión.</li>
<li><strong>Moka o cafetera italiana</strong>: alrededor de 1:10; en la práctica se llena el filtro sin apretar.</li>
<li><strong>Espresso</strong>: se mide la bebida, no el agua. Lo clásico es 1:2 (18 g de café dan unos 36 g de espresso).</li>
<li><strong>Cold brew</strong>: concentrado a 1:8, entre 12 y 24 horas en la nevera, que luego se diluye.</li>
</ul>
<p>La opción de intensidad cambia la proporción un 12 % arriba o abajo. Son puntos de partida: ajusta a tu gusto y, si el café sale amargo, prueba una molienda más gruesa; si sale ácido o aguado, más fina.</p>
""",
        "faq": [
            ("¿Cuántos gramos de café se ponen por taza?", "Para una taza de 200 ml de café de filtro, unos 12-13 g (dos cucharadas soperas rasas, más o menos)."),
            ("¿Cuánto café para un litro de agua?", "Unos 60-65 g para café de filtro (1:16) y unos 67 g para prensa francesa (1:15)."),
            ("¿Qué proporción lleva un espresso?", "Lo más habitual es 1:2: unos 18 g de café molido para sacar unos 36 g de bebida en 25-30 segundos."),
        ],
        "relacionadas": ["gramos-tazas-cocina", "mililitros-a-cucharadas", "regla-de-tres", "coste-por-uso"],
    },
    {
        "slug": "tiempo-coccion-huevos",
        "titulo": "Calculadora de tiempo para cocer huevos",
        "titulo_seo": "Cuánto tiempo cocer un huevo: pasado por agua, mollet o duro según su tamaño",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos minutos cocer un huevo pasado por agua, mollet o duro según su tamaño (S, M, L, XL) y si sale de la nevera.",
        "palabras": ["tiempo cocer huevo", "huevo duro minutos", "huevo pasado por agua", "huevo mollet", "cuanto tarda un huevo duro", "cocer huevos", "huevo cocido"],
        "intro": "Elige cómo quieres el huevo, su tamaño y si sale de la nevera. El tiempo cuenta desde que metes el huevo en el agua ya hirviendo.",
        "campos": [
            {"id": "punto", "etiqueta": "Cómo lo quieres", "tipo": "opciones", "valor": "duro", "opciones": [("agua", "Pasado por agua (yema líquida, clara apenas cuajada)"), ("mollet", "Mollet (clara cuajada, yema cremosa)"), ("medio", "Yema cuajada pero tierna"), ("duro", "Duro (yema totalmente cuajada)")]},
            {"id": "tam", "etiqueta": "Tamaño del huevo", "tipo": "opciones", "valor": "l", "opciones": [("s", "S, pequeño (menos de 53 g)"), ("m", "M, mediano (53-63 g)"), ("l", "L, grande (63-73 g)"), ("xl", "XL, muy grande (73 g o más)")]},
            {"id": "frio", "etiqueta": "Temperatura del huevo", "tipo": "opciones", "valor": "nevera", "opciones": [("nevera", "Recién sacado de la nevera"), ("amb", "A temperatura ambiente")]},
            {"id": "n", "etiqueta": "Cuántos huevos", "valor": 2, "min": 1, "paso": 1},
        ],
        "calculo": r"""
var base = { agua: 3.5, mollet: 6, medio: 8, duro: 10.5 }[v.punto];
var t = base + { s: -0.5, m: 0, l: 0.5, xl: 1 }[v.tam] + (v.frio === "nevera" ? 0.5 : 0);
if (v.n > 6) t += 0.5;
var min = Math.floor(t), seg = Math.round((t - min) * 60);
var r = [["Tiempo de cocción", min + " min" + (seg ? " " + seg + " s" : ""), "texto"]];
r.push(["Después", v.punto === "duro" ? "Pásalos a agua con hielo 5 minutos: se pelan mejor y la yema no se pone verdosa" : "Pásalos a agua con hielo 1 minuto para cortar la cocción", "texto"]);
r.push(["Cómo queda", { agua: "Clara blanda y yema líquida: para mojar pan", mollet: "Clara cuajada y yema cremosa, sin llegar a líquida", medio: "Yema cuajada pero jugosa en el centro", duro: "Clara firme y yema cuajada del todo" }[v.punto], "texto"]);
if (v.n > 6) r.push(["Nota", "Con muchos huevos el agua tarda más en volver a hervir: se ha sumado medio minuto", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula el tiempo de cocción</h2>
<p>El tiempo depende sobre todo del punto que quieres, del tamaño del huevo y de su temperatura inicial. La calculadora parte de un huevo mediano (M) a temperatura ambiente metido en agua que ya hierve y ajusta el resto:</p>
<code class="formula">tiempo = tiempo base del punto + ajuste por tamaño (S −30 s, L +30 s, XL +1 min) + 30 s si sale de la nevera</code>
<p>Tiempos base para un huevo M: pasado por agua 3 min 30 s, mollet 6 min, yema tierna 8 min y duro 10 min 30 s. Ejemplo: un huevo duro tamaño L recién sacado de la nevera necesita 10,5 + 0,5 + 0,5 = <strong>11 minutos y 30 segundos</strong>.</p>
<h2>Consejos</h2>
<ul>
<li>Mete los huevos con cuidado, con una cuchara, para que no se rompan al tocar el fondo.</li>
<li>Mantén el agua hirviendo a fuego medio, no a borbotones fuertes.</li>
<li>Para pelarlos mejor, usa huevos de unos días y enfríalos en agua con hielo.</li>
<li>En altura el agua hierve a menos temperatura y hay que cocerlos algo más.</li>
</ul>
<p>Son tiempos orientativos: cada cocina y cada olla son distintas. La primera vez, prueba un huevo antes de sacar el resto.</p>
""",
        "faq": [
            ("¿Cuánto tarda en hacerse un huevo duro?", "Entre 10 y 12 minutos desde que el agua hierve, según el tamaño y si sale de la nevera."),
            ("¿Por qué se pone verde la yema del huevo duro?", "Por cocerlo demasiado tiempo: el hierro de la yema reacciona con el azufre de la clara. No es peligroso, pero se evita no pasándose de tiempo y enfriándolo enseguida."),
            ("¿Se empieza a contar con el agua fría o hirviendo?", "Estos tiempos son metiendo el huevo en el agua ya hirviendo. Si los pones en agua fría, cuenta desde que empiece a hervir y quita 1 o 2 minutos."),
        ],
        "relacionadas": ["tiempo-coccion-pavo", "gramos-tazas-cocina", "calculadora-horas"],
    },
    {
        "slug": "macronutrientes",
        "titulo": "Calculadora de macronutrientes",
        "titulo_seo": "Calculadora de macros: proteínas, hidratos y grasas en gramos al día",
        "categoria": "dia-a-dia",
        "descripcion": "Reparte tus calorías diarias en gramos de proteínas, hidratos de carbono y grasas según los porcentajes que elijas. Con referencias de la EFSA.",
        "palabras": ["macronutrientes", "calcular macros", "gramos de proteina al dia", "hidratos de carbono gramos", "reparto de macros", "dieta macros", "grasas al dia"],
        "intro": "Escribe las calorías que tomas al día (puedes calcularlas con la calculadora de calorías diarias) y cómo quieres repartirlas. Los tres porcentajes tienen que sumar 100.",
        "campos": [
            {"id": "kcal", "etiqueta": "Calorías al día", "valor": 2000, "unidad": "kcal", "min": 0, "paso": 50},
            {"id": "pp", "etiqueta": "Proteínas", "valor": 20, "unidad": "%", "min": 0, "paso": 1},
            {"id": "ph", "etiqueta": "Hidratos de carbono", "valor": 50, "unidad": "%", "min": 0, "paso": 1},
            {"id": "pg", "etiqueta": "Grasas", "valor": 30, "unidad": "%", "min": 0, "paso": 1},
            {"id": "peso", "etiqueta": "Tu peso (opcional)", "valor": 70, "unidad": "kg", "min": 0, "paso": "any"},
            {"id": "comidas", "etiqueta": "Comidas al día", "valor": 4, "min": 1, "paso": 1},
        ],
        "calculo": r"""
var f = function (x) { return Math.round(x).toLocaleString("es-ES") + " g"; };
if (!(v.kcal > 0)) return "Escribe tus calorías diarias.";
var s = v.pp + v.ph + v.pg;
if (Math.abs(s - 100) > 0.5) return "Los porcentajes suman " + s + " %: tienen que sumar 100 %.";
var p = v.kcal * v.pp / 100 / 4, h = v.kcal * v.ph / 100 / 4, g = v.kcal * v.pg / 100 / 9;
var r = [["Proteínas al día", f(p), "texto"], ["Hidratos de carbono al día", f(h), "texto"], ["Grasas al día", f(g), "texto"]];
if (v.peso > 0) r.push(["Proteína por kilo de peso", (p / v.peso).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " g/kg", "texto"]);
var n = Math.max(1, Math.round(v.comidas));
if (n > 1) r.push(["Por comida (" + n + " al día)", f(p / n) + " de proteínas, " + f(h / n) + " de hidratos y " + f(g / n) + " de grasas", "texto"]);
var avisos = [];
if (v.ph < 45 || v.ph > 60) avisos.push("los hidratos están fuera del 45-60 %");
if (v.pg < 20 || v.pg > 35) avisos.push("las grasas están fuera del 20-35 %");
r.push(["Frente a las referencias de la EFSA para adultos", avisos.length ? "Ojo: " + avisos.join(" y ") : "Dentro de los rangos de referencia", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calculan los macros</h2>
<p>Cada macronutriente aporta una cantidad fija de energía: las proteínas y los hidratos de carbono, 4 kcal por gramo, y las grasas, 9 kcal por gramo. Por eso:</p>
<code class="formula">gramos = calorías × porcentaje ÷ 100 ÷ kcal por gramo (4 para proteínas e hidratos, 9 para grasas)</code>
<p>Ejemplo: con 2.000 kcal y un reparto 20/50/30 salen 2.000 × 0,20 ÷ 4 = <strong>100 g de proteínas</strong>, 2.000 × 0,50 ÷ 4 = <strong>250 g de hidratos</strong> y 2.000 × 0,30 ÷ 9 = <strong>67 g de grasas</strong>.</p>
<h2>Rangos de referencia</h2>
<p>Los valores dietéticos de referencia de la Autoridad Europea de Seguridad Alimentaria (EFSA) para adultos sanos son: hidratos de carbono entre el 45 % y el 60 % de la energía, grasas entre el 20 % y el 35 %, y una ingesta de proteínas de referencia de 0,83 g por kilo de peso al día. Las personas que hacen mucho deporte suelen necesitar más proteína.</p>
<p>Es una calculadora orientativa para adultos sanos. Si estás embarazada, tienes alguna enfermedad o sigues un tratamiento, consulta a un dietista-nutricionista o a tu médico antes de cambiar tu alimentación.</p>
""",
        "faq": [
            ("¿Cuántas calorías tiene un gramo de proteína?", "4 kcal, igual que un gramo de hidratos de carbono. Un gramo de grasa tiene 9 kcal y uno de alcohol, 7 kcal."),
            ("¿Cuánta proteína necesito al día?", "La EFSA fija para adultos una ingesta de referencia de 0,83 g por kilo de peso al día; con mucho ejercicio de fuerza suele recomendarse más."),
            ("¿Qué reparto de macros es el más equilibrado?", "Un punto de partida habitual es alrededor de un 15-20 % de proteínas, un 50 % de hidratos y un 30 % de grasas, dentro de los rangos de referencia de la EFSA."),
        ],
        "relacionadas": ["calorias-diarias", "calorias-quemadas", "peso-ideal", "imc"],
    },
    {
        "slug": "amigo-invisible",
        "titulo": "Sorteo de amigo invisible online",
        "titulo_seo": "Sorteo de amigo invisible: quién regala a quién, con parejas que no se toquen",
        "categoria": "dia-a-dia",
        "descripcion": "Haz el sorteo del amigo invisible al momento: escribe los nombres, evita que las parejas se toquen entre sí y consulta a quién le regala cada uno.",
        "palabras": ["amigo invisible", "sorteo amigo invisible", "amigo secreto", "sorteo regalos navidad", "amigo invisible online", "quien regala a quien", "sorteo amigo invisible gratis"],
        "intro": "Escribe los nombres separados por comas. Si hay personas que no deben tocarse (por ejemplo, parejas), escríbelas en exclusiones. El mismo número de sorteo da siempre el mismo resultado; cámbialo si quieres repetir el sorteo.",
        "campos": [
            {"id": "nombres", "etiqueta": "Participantes (separados por comas)", "tipo": "texto", "valor": "Ana, Luis, Marta, Pedro, Lucía, Jorge", "ejemplo": "Por ejemplo: Ana, Luis, Marta, Pedro"},
            {"id": "excl", "etiqueta": "Exclusiones: quién no puede tocar a quién (opcional)", "tipo": "texto", "valor": "Ana-Luis; Marta-Pedro", "ejemplo": "Por ejemplo: Ana-Luis; Marta-Pedro"},
            {"id": "sorteo", "etiqueta": "Número de sorteo", "valor": 1, "min": 1, "paso": 1},
            {"id": "ver", "etiqueta": "Ver solo el de esta persona (opcional, para que sea secreto)", "tipo": "texto", "valor": "", "ejemplo": "Por ejemplo: Marta"},
            {"id": "precio", "etiqueta": "Precio máximo del regalo (opcional)", "valor": 20, "unidad": "€", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var limpia = function (s) { return s.trim().replace(/\s+/g, " "); };
var nom = String(v.nombres || "").split(/[,;\n]/).map(limpia).filter(Boolean);
var clave = function (s) { return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); };
var vistos = {};
for (var i = 0; i < nom.length; i++) { if (vistos[clave(nom[i])]) return "El nombre «" + nom[i] + "» está repetido. Añade una inicial para distinguirlos."; vistos[clave(nom[i])] = 1; }
if (nom.length < 3) return "Hacen falta al menos 3 participantes.";
if (nom.length > 200) return "Como máximo, 200 participantes.";
var prohib = {};
String(v.excl || "").split(/[;\n]/).forEach(function (p) {
  var par = p.split(/-|\/| y /).map(limpia).filter(Boolean);
  if (par.length === 2) { prohib[clave(par[0]) + "|" + clave(par[1])] = 1; prohib[clave(par[1]) + "|" + clave(par[0])] = 1; }
});
var semilla = 2166136261;
var txt = nom.join(",") + "#" + String(v.excl || "") + "#" + Math.round(v.sorteo || 1);
for (var k = 0; k < txt.length; k++) { semilla ^= txt.charCodeAt(k); semilla = Math.imul(semilla, 16777619) >>> 0; }
var azar = function () { semilla = (semilla + 0x6D2B79F5) >>> 0; var t = semilla; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
var n = nom.length, dest = null;
for (var intento = 0; intento < 5000 && !dest; intento++) {
  var p = nom.slice();
  for (var j = n - 1; j > 0; j--) { var r = Math.floor(azar() * (j + 1)); var t = p[j]; p[j] = p[r]; p[r] = t; }
  var ok = true;
  for (var a = 0; a < n && ok; a++) { var b = p[(a + 1) % n]; if (prohib[clave(p[a]) + "|" + clave(b)]) ok = false; }
  if (ok) { dest = {}; for (var c = 0; c < n; c++) dest[p[c]] = p[(c + 1) % n]; }
}
if (!dest) return "Con estas exclusiones no hay ningún reparto posible. Quita alguna.";
var res = [];
if (limpia(String(v.ver || ""))) {
  var quien = nom.filter(function (x) { return clave(x) === clave(limpia(String(v.ver))); })[0];
  if (!quien) return "«" + v.ver + "» no está en la lista de participantes.";
  res.push([quien + " le regala a", dest[quien], "texto"]);
} else {
  nom.forEach(function (x) { res.push([x + " le regala a", dest[x], "texto"]); });
}
if (v.precio > 0) res.push(["Precio máximo del regalo", v.precio, "eur0"]);
res.push(["Gasto total del grupo (como máximo)", (v.precio > 0 ? v.precio : 0) * n, "eur0"]);
return res;
""",
        "explicacion": """
<h2>Cómo funciona el sorteo</h2>
<p>La calculadora coloca a los participantes en un círculo en orden aleatorio y cada uno regala al siguiente. Así nadie se toca a sí mismo y todos regalan y reciben exactamente un regalo. Si pones exclusiones (por ejemplo, <em>Ana-Luis</em>), repite el sorteo internamente hasta que ninguna de esas parejas se toque, en ninguno de los dos sentidos.</p>
<p>El resultado depende de los nombres, las exclusiones y el <strong>número de sorteo</strong>: con los mismos datos sale siempre lo mismo, así que puedes volver a consultarlo más tarde. Si no os gusta el reparto, cambia el número de sorteo y saldrá otro.</p>
<h2>Cómo mantener el secreto</h2>
<ul>
<li>Si el organizador también participa, que no mire la lista completa: escribe un nombre en «Ver solo el de esta persona» y pásale el móvil a cada participante para que consulte solo el suyo.</li>
<li>Otra opción: que cada uno abra esta página en su móvil con los mismos nombres, exclusiones y número de sorteo, y escriba solo su nombre. A todos les saldrá el mismo reparto.</li>
<li>Escribid los nombres exactamente igual (mismo orden y misma ortografía): si cambia algo, cambia el sorteo.</li>
</ul>
""",
        "faq": [
            ("¿Puede tocarle a alguien su propio nombre?", "No. El sorteo forma un círculo en el que cada persona regala a la siguiente, así que nunca te tocas a ti mismo."),
            ("¿Cómo evito que una pareja se regale entre sí?", "Escríbela en exclusiones con un guion, por ejemplo Ana-Luis. Puedes poner varias separadas por punto y coma."),
            ("¿Cómo repito el sorteo?", "Cambia el número de sorteo (2, 3, 4…). Cada número da un reparto distinto."),
            ("¿Se guardan los nombres en algún sitio?", "No. El sorteo se hace en tu navegador y no se envía a ningún servidor."),
        ],
        "relacionadas": ["elegir-al-azar", "hacer-equipos-aleatorios", "dividir-cuenta", "cuenta-atras"],
    },
    {
        "slug": "hacer-equipos-aleatorios",
        "titulo": "Generador de equipos aleatorios",
        "titulo_seo": "Hacer equipos al azar con una lista de nombres (para fútbol, clase o juegos)",
        "categoria": "dia-a-dia",
        "descripcion": "Reparte una lista de personas en equipos al azar, del tamaño más igualado posible. Para partidos, trabajos en grupo, juegos o concursos.",
        "palabras": ["hacer equipos", "equipos aleatorios", "generador de equipos", "dividir en grupos", "hacer grupos al azar", "sorteo equipos futbol", "grupos aleatorios clase"],
        "intro": "Escribe los nombres separados por comas y cuántos equipos quieres. Si hay capitanes o personas que deben ir en equipos distintos, ponlos en el segundo campo. Cambia el número de sorteo para hacer otro reparto.",
        "campos": [
            {"id": "nombres", "etiqueta": "Participantes (separados por comas)", "tipo": "texto", "valor": "Ana, Luis, Marta, Pedro, Lucía, Jorge, Sara, Pablo, Elena, David", "ejemplo": "Por ejemplo: Ana, Luis, Marta, Pedro"},
            {"id": "eq", "etiqueta": "Número de equipos", "valor": 2, "min": 2, "paso": 1},
            {"id": "cab", "etiqueta": "Capitanes o personas en equipos distintos (opcional)", "tipo": "texto", "valor": "", "ejemplo": "Por ejemplo: Ana, Pedro"},
            {"id": "sorteo", "etiqueta": "Número de sorteo", "valor": 1, "min": 1, "paso": 1},
        ],
        "calculo": r"""
var limpia = function (s) { return s.trim().replace(/\s+/g, " "); };
var nom = String(v.nombres || "").split(/[,;\n]/).map(limpia).filter(Boolean);
var cab = String(v.cab || "").split(/[,;\n]/).map(limpia).filter(Boolean);
var e = Math.round(v.eq);
if (!(e >= 2)) return "Elige al menos 2 equipos.";
cab.forEach(function (c) { if (nom.indexOf(c) < 0) nom.push(c); });
if (nom.length < e) return "Hay menos participantes (" + nom.length + ") que equipos.";
if (cab.length > e) return "Hay más capitanes que equipos.";
var semilla = 2166136261, txt = nom.join(",") + "#" + cab.join(",") + "#" + e + "#" + Math.round(v.sorteo || 1);
for (var k = 0; k < txt.length; k++) { semilla ^= txt.charCodeAt(k); semilla = Math.imul(semilla, 16777619) >>> 0; }
var azar = function () { semilla = (semilla + 0x6D2B79F5) >>> 0; var t = semilla; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
var resto = nom.filter(function (x) { return cab.indexOf(x) < 0; });
for (var j = resto.length - 1; j > 0; j--) { var r = Math.floor(azar() * (j + 1)); var t = resto[j]; resto[j] = resto[r]; resto[r] = t; }
var equipos = []; for (var i = 0; i < e; i++) equipos.push([]);
cab.forEach(function (c, i) { equipos[i].push(c + " (C)"); });
resto.forEach(function (x) { var menor = 0; for (var i = 1; i < e; i++) if (equipos[i].length < equipos[menor].length) menor = i; equipos[menor].push(x); });
var out = equipos.map(function (g, i) { return ["Equipo " + (i + 1) + " (" + g.length + ")", g.join(", "), "texto"]; });
out.push(["Total de participantes", nom.length, "int"]);
return out;
""",
        "explicacion": """
<h2>Cómo se hacen los equipos</h2>
<p>La calculadora baraja la lista de participantes y los va colocando uno a uno en el equipo que tenga menos gente. Así los equipos quedan lo más igualados posible en número: si no salen exactos, unos tendrán una persona más que otros.</p>
<code class="formula">personas por equipo = participantes ÷ equipos (redondeando hacia arriba o hacia abajo)</code>
<p>Ejemplo: 10 personas en 3 equipos quedan en equipos de 4, 3 y 3.</p>
<p>Si pones <strong>capitanes</strong>, cada uno va a un equipo distinto (aparecen con «(C)») y el resto se reparte al azar. Sirve también para separar a dos personas que no deben coincidir o para repartir a los que mejor juegan.</p>
<p>El reparto depende de los nombres y del número de sorteo: con los mismos datos sale siempre igual, así nadie puede decir que se ha repetido hasta que le ha gustado. Si queréis otro reparto, cambiad el número.</p>
""",
        "faq": [
            ("¿Cómo hago equipos equilibrados?", "Pon a los mejores (o a los capitanes) en el campo de capitanes: cada uno irá a un equipo distinto y el resto se repartirá al azar."),
            ("¿Qué pasa si no salen equipos iguales?", "Algunos equipos tendrán una persona más. La diferencia entre equipos nunca es mayor que una persona."),
            ("¿Sirve para hacer grupos en clase?", "Sí: pega la lista de alumnos separada por comas y elige cuántos grupos quieres."),
        ],
        "relacionadas": ["amigo-invisible", "elegir-al-azar", "numero-aleatorio-sorteo"],
    },
    {
        "slug": "elegir-al-azar",
        "titulo": "Elegir al azar de una lista",
        "titulo_seo": "Elegir al azar de una lista: quién paga, qué película vemos o dónde cenamos",
        "categoria": "dia-a-dia",
        "descripcion": "Escribe varias opciones y deja que el azar decida: quién paga, qué película vemos, dónde cenamos o a quién le toca fregar. También ordena la lista al azar.",
        "palabras": ["elegir al azar", "ruleta aleatoria", "decidir al azar", "quien paga", "elegir nombre al azar", "ordenar lista al azar", "ruleta de nombres", "sorteo de nombres"],
        "intro": "Escribe las opciones separadas por comas y cuántas quieres elegir. Cada vez que cambies el número de tirada saldrá otro resultado.",
        "campos": [
            {"id": "ops", "etiqueta": "Opciones (separadas por comas)", "tipo": "texto", "valor": "Pizza, Sushi, Hamburguesa, Tacos, Tortilla", "ejemplo": "Por ejemplo: Ana, Luis, Marta"},
            {"id": "n", "etiqueta": "Cuántas elegir", "valor": 1, "min": 1, "paso": 1},
            {"id": "tirada", "etiqueta": "Número de tirada", "valor": 1, "min": 1, "paso": 1},
        ],
        "calculo": r"""
var ops = String(v.ops || "").split(/[,;\n]/).map(function (s) { return s.trim(); }).filter(Boolean);
if (ops.length < 2) return "Escribe al menos dos opciones separadas por comas.";
var n = Math.round(v.n);
if (!(n >= 1)) return "Elige al menos una opción.";
if (n > ops.length) return "Solo hay " + ops.length + " opciones.";
var semilla = 2166136261, txt = ops.join(",") + "#" + Math.round(v.tirada || 1);
for (var k = 0; k < txt.length; k++) { semilla ^= txt.charCodeAt(k); semilla = Math.imul(semilla, 16777619) >>> 0; }
var azar = function () { semilla = (semilla + 0x6D2B79F5) >>> 0; var t = semilla; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
var p = ops.slice();
for (var j = p.length - 1; j > 0; j--) { var r = Math.floor(azar() * (j + 1)); var t = p[j]; p[j] = p[r]; p[r] = t; }
var out = [[n === 1 ? "Ha salido" : "Han salido", p.slice(0, n).join(", "), "texto"]];
out.push(["Toda la lista en orden aleatorio", p.map(function (x, i) { return (i + 1) + ". " + x; }).join("  "), "texto"]);
out.push(["Probabilidad de cada opción", n / ops.length * 100, "pct"]);
return out;
""",
        "explicacion": """
<h2>Cómo decide</h2>
<p>La calculadora baraja las opciones como si fueran cartas y se queda con las primeras. Todas tienen la misma probabilidad de salir:</p>
<code class="formula">probabilidad = opciones que se eligen ÷ total de opciones</code>
<p>Ejemplo: con 5 restaurantes y una sola elección, cada uno tiene un 20 % de probabilidades.</p>
<p>El resultado depende de la lista y del <strong>número de tirada</strong>. Con los mismos datos sale siempre lo mismo, así todos pueden comprobarlo en su móvil y nadie hace trampas. Para otra tirada, cambia el número.</p>
<p>Ideas para usarla: quién paga los cafés, a quién le toca sacar la basura, el orden de exposición en clase, qué serie empezar o adónde ir de escapada. La lista completa en orden aleatorio sirve para turnos.</p>
""",
        "faq": [
            ("¿Se puede repetir hasta que salga lo que quiero?", "Se puede cambiar el número de tirada, pero si acordáis antes qué número usar, el resultado es justo y cualquiera puede comprobarlo."),
            ("¿Sirve para ordenar turnos?", "Sí: el resultado «Toda la lista en orden aleatorio» os da un orden para turnos o exposiciones."),
        ],
        "relacionadas": ["numero-aleatorio-sorteo", "amigo-invisible", "hacer-equipos-aleatorios"],
    },
    {
        "slug": "cantidad-comida-fiesta",
        "titulo": "Calculadora de comida y bebida para una fiesta",
        "titulo_seo": "Cuánta comida, bebida y hielo comprar para una fiesta, cena o barbacoa",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánta comida, bebida, hielo, pan y vasos comprar para una fiesta, barbacoa, cena o picoteo según los invitados y las horas que dura.",
        "palabras": ["cuanta comida para una fiesta", "cantidad comida por persona", "barbacoa cuanta carne por persona", "bebida por persona fiesta", "hielo por persona", "picoteo por persona", "cumpleaños comida"],
        "intro": "Elige el tipo de fiesta y escribe cuántos invitados vienen y cuántas horas durará. Te damos una lista de la compra orientativa.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de fiesta", "tipo": "opciones", "valor": "barbacoa", "opciones": [("barbacoa", "Barbacoa"), ("picoteo", "Picoteo o aperitivo (sin cena)"), ("cena", "Cena o comida sentados"), ("cumple", "Cumpleaños infantil")]},
            {"id": "ad", "etiqueta": "Adultos", "valor": 12, "min": 0, "paso": 1},
            {"id": "ni", "etiqueta": "Niños", "valor": 4, "min": 0, "paso": 1},
            {"id": "h", "etiqueta": "Duración", "valor": 4, "unidad": "horas", "min": 1, "paso": 0.5},
            {"id": "calor", "etiqueta": "¿Hace calor?", "tipo": "opciones", "valor": "si", "opciones": [("si", "Sí, en verano o al aire libre"), ("no", "No")]},
            {"id": "alcohol", "etiqueta": "¿Habrá alcohol?", "tipo": "opciones", "valor": "si", "opciones": [("si", "Sí"), ("no", "No")]},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var A = Math.max(0, Math.round(v.ad)), N = Math.max(0, Math.round(v.ni)), P = A + N;
if (P < 1) return "Escribe cuántos invitados vienen.";
if (!(v.h >= 1)) return "La fiesta tiene que durar al menos una hora.";
var eq = A + N * 0.5;
var r = [];
if (v.tipo === "barbacoa") {
  r.push(["Carne (cruda)", f(eq * 0.35, 1) + " kg (mezcla de chuletas, salchichas, panceta, pollo…)", "texto"]);
  r.push(["Pan", f(Math.ceil(P / 4), 0) + " barras", "texto"]);
  r.push(["Ensaladas y guarniciones", f(eq * 0.2, 1) + " kg", "texto"]);
} else if (v.tipo === "picoteo") {
  var piezas = Math.round(eq * (6 + 3 * Math.max(0, v.h - 1)));
  r.push(["Piezas de picoteo (canapés, croquetas, minibocadillos…)", f(piezas, 0) + " piezas", "texto"]);
  r.push(["Patatas, frutos secos y snacks", f(eq * 0.08, 1) + " kg", "texto"]);
} else if (v.tipo === "cena") {
  r.push(["Entrantes para compartir", f(eq * 0.15, 1) + " kg", "texto"]);
  r.push(["Plato principal (carne o pescado, crudo)", f(eq * 0.25, 1) + " kg", "texto"]);
  r.push(["Pan", f(Math.ceil(P / 5), 0) + " barras", "texto"]);
  r.push(["Postre", f(P, 0) + " raciones", "texto"]);
} else {
  r.push(["Sándwiches o minibocadillos", f(N * 3 + A * 2, 0) + " unidades", "texto"]);
  r.push(["Snacks y gominolas", f(N * 0.1 + A * 0.05, 1) + " kg", "texto"]);
  r.push(["Tarta", "Para " + P + " raciones", "texto"]);
}
var horasExtra = Math.max(0, v.h - 1);
var bebidas = A * (2 + horasExtra) + N * (1.5 + horasExtra * 0.75);
var calor = v.calor === "si" ? 1.3 : 1;
var aguaL = P * 0.5 * Math.ceil(v.h / 2) * calor;
r.push(["Bebidas (latas o vasos)", f(Math.ceil(bebidas * calor), 0) + " en total", "texto"]);
if (v.alcohol === "si" && A > 0) r.push(["De ellas, con alcohol (máximo)", f(Math.ceil(A * (2 + horasExtra) * 0.5 * calor), 0) + " (ten también opciones sin alcohol)", "texto"]);
r.push(["Agua", f(Math.ceil(aguaL), 0) + " litros", "texto"]);
r.push(["Hielo", f(Math.ceil(P * (v.calor === "si" ? 1 : 0.5)), 0) + " kg", "texto"]);
r.push(["Vasos", f(P * 3, 0) + " (unos 3 por persona)", "texto"]);
r.push(["Servilletas", f(P * 4, 0), "texto"]);
if (v.tipo !== "picoteo") r.push(["Platos y cubiertos", f(Math.ceil(P * 1.5), 0) + " juegos", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la compra</h2>
<p>Se parte de raciones habituales por persona y se ajustan por la duración y el calor. Los niños cuentan como medio adulto para la comida:</p>
<code class="formula">bebidas por adulto = 2 la primera hora + 1 por cada hora más · carne en barbacoa ≈ 350 g crudos por adulto · picoteo ≈ 6 piezas la primera hora + 3 por hora más</code>
<p>Ejemplo: una barbacoa de 4 horas con 12 adultos y 4 niños necesita unos 14 × 0,35 = <strong>4,9 kg de carne</strong> y, con calor, unas 98 bebidas, 16 kg de hielo y 48 vasos.</p>
<h2>Consejos</h2>
<ul>
<li>Es mejor que sobre bebida sin abrir (se guarda) que quedarse corto. La comida perecedera, en cambio, ajústala.</li>
<li>Si hay mucha variedad de platos, cada persona come algo menos de cada uno.</li>
<li>Con calor, guarda la comida en frío y no la dejes más de 2 horas al sol.</li>
<li>Ten siempre bebidas sin alcohol y agua para quien conduzca y para los niños.</li>
</ul>
<p>Son cantidades orientativas: cada grupo come y bebe distinto. Si conoces a tus invitados, ajusta sobre esta base.</p>
""",
        "faq": [
            ("¿Cuánta carne por persona en una barbacoa?", "Entre 300 y 400 g de carne cruda por adulto si es el plato principal, y la mitad por niño."),
            ("¿Cuánto hielo hace falta para una fiesta?", "Alrededor de medio kilo por persona, y un kilo si hace calor o las bebidas no están frías de antes."),
            ("¿Cuántas bebidas por persona?", "Unas 2 la primera hora y 1 por cada hora siguiente, más con calor."),
        ],
        "relacionadas": ["dividir-cuenta", "repartir-gastos-viaje", "presupuesto-boda", "tiempo-coccion-pavo"],
    },
    {
        "slug": "que-llevar-en-la-maleta",
        "titulo": "Calculadora de ropa para la maleta",
        "titulo_seo": "Qué llevar en la maleta: cuánta ropa meter según los días y el clima",
        "categoria": "dia-a-dia",
        "descripcion": "Te dice cuántas camisetas, pantalones, ropa interior, calcetines y zapatos meter en la maleta según los días de viaje, el clima y si podrás lavar.",
        "palabras": ["que llevar en la maleta", "cuanta ropa llevar viaje", "lista maleta", "hacer la maleta", "maleta de cabina cuantos dias", "lista de viaje", "equipaje"],
        "intro": "Escribe cuántos días dura el viaje, elige el clima y el tipo de viaje, y te damos una lista de ropa con las cantidades.",
        "campos": [
            {"id": "d", "etiqueta": "Días de viaje", "valor": 7, "min": 1, "paso": 1},
            {"id": "clima", "etiqueta": "Clima", "tipo": "opciones", "valor": "templado", "opciones": [("calor", "Calor (más de 25 °C)"), ("templado", "Templado (12-25 °C)"), ("frio", "Frío (menos de 12 °C)")]},
            {"id": "tipo", "etiqueta": "Tipo de viaje", "tipo": "opciones", "valor": "ciudad", "opciones": [("ciudad", "Ciudad o turismo"), ("playa", "Playa"), ("trabajo", "Trabajo"), ("montana", "Montaña o rural")]},
            {"id": "lavar", "etiqueta": "¿Podrás lavar ropa?", "tipo": "opciones", "valor": "no", "opciones": [("no", "No"), ("si", "Sí, a mitad de viaje")]},
        ],
        "calculo": r"""
var d = Math.round(v.d);
if (!(d >= 1)) return "Escribe cuántos días dura el viaje.";
var base = v.lavar === "si" ? Math.min(d, Math.ceil(d / 2) + 1) : d;
var tope = function (x, m) { return Math.min(x, m); };
var r = [];
var interior = tope(base + 1, v.lavar === "si" ? 8 : 15);
r.push(["Ropa interior", interior + " mudas", "texto"]);
r.push(["Calcetines", (v.tipo === "playa" && v.clima === "calor" ? Math.ceil(interior / 2) : interior) + " pares", "texto"]);
var arriba = v.clima === "calor" ? tope(base + 1, 12) : tope(base, 10);
r.push([v.tipo === "trabajo" ? "Camisas o blusas" : "Camisetas o camisas", arriba + "", "texto"]);
var pant = Math.max(1, Math.ceil(base / (v.clima === "calor" ? 2 : 3)));
r.push(["Pantalones" + (v.clima === "calor" ? " (cortos y largos)" : ""), tope(pant, 5) + "", "texto"]);
if (v.clima !== "calor") r.push(["Jerséis o sudaderas", (v.clima === "frio" ? Math.max(2, Math.ceil(base / 3)) : Math.max(1, Math.ceil(base / 4))) + "", "texto"]);
r.push(["Abrigo o chaqueta", v.clima === "frio" ? "1 abrigo de invierno (llévalo puesto)" : v.clima === "templado" ? "1 chaqueta ligera" : "1 chaqueta fina para la noche o el avión", "texto"]);
r.push(["Pijama", (d > 7 ? 2 : 1) + "", "texto"]);
var zap = v.tipo === "playa" ? "Chanclas y 1 par de zapatillas" : v.tipo === "trabajo" ? "1 par de zapatos de vestir y 1 de zapatillas" : v.tipo === "montana" ? "Botas de montaña y 1 par de zapatillas" : "2 pares cómodos para andar";
r.push(["Calzado", zap + " (lleva puesto el más pesado)", "texto"]);
if (v.tipo === "playa") r.push(["Playa", (d > 4 ? 2 : 1) + " bañadores, toalla de playa, gafas de sol, crema solar y gorra", "texto"]);
if (v.tipo === "trabajo") r.push(["Trabajo", (d > 3 ? 2 : 1) + " conjuntos formales, cargador del portátil y adaptador", "texto"]);
if (v.tipo === "montana") r.push(["Montaña", "Chubasquero, mochila pequeña, gorro y linterna", "texto"]);
if (v.clima === "frio") r.push(["Para el frío", "Gorro, guantes, bufanda y ropa térmica", "texto"]);
var prendas = interior * 2 + arriba + pant;
r.push(["Maleta recomendada", prendas <= 18 ? "Cabe en una maleta de cabina o mochila" : prendas <= 32 ? "Maleta mediana (60-65 cm) o cabina apretada" : "Maleta grande para facturar", "texto"]);
r.push(["No olvides", "Documentación, cargadores, neceser, medicación habitual y tarjeta sanitaria", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la ropa</h2>
<p>La lista parte de los días que necesitas cubrir. Si no puedes lavar, son todos los días del viaje; si puedes lavar a mitad, basta con algo más de la mitad. Luego se aplican reglas sencillas que usan los viajeros habituales:</p>
<code class="formula">ropa interior = días + 1 · camisetas = 1 por día (más con calor) · pantalones = 1 cada 2-3 días · jerséis = 1 cada 3-4 días con frío</code>
<p>Ejemplo: 7 días de ciudad con clima templado y sin lavar: 8 mudas, 8 pares de calcetines, 7 camisetas, 3 pantalones, 2 jerséis y una chaqueta ligera.</p>
<h2>Trucos para que quepa todo</h2>
<ul>
<li>Elige prendas que combinen entre sí, en dos o tres colores base.</li>
<li>Viaja con lo que más pesa y abulta puesto: abrigo, botas, jersey gordo.</li>
<li>Enrolla la ropa en vez de doblarla y usa bolsas organizadoras.</li>
<li>En viajes largos, lavar una vez en el alojamiento o en una lavandería ahorra media maleta.</li>
</ul>
<p>Antes de volar, revisa en la web de tu aerolínea las medidas y el peso máximo del equipaje de mano, porque cambian según la compañía y la tarifa.</p>
""",
        "faq": [
            ("¿Cuántos días caben en una maleta de cabina?", "Sin lavar, unos 4 o 5 días con ropa normal; lavando a mitad de viaje, una o dos semanas."),
            ("¿Cuánta ropa interior llevo para una semana?", "8 mudas: una por día más una de repuesto. Si puedes lavar, con 4 o 5 tienes de sobra."),
            ("¿Qué es lo que más se olvida?", "Cargadores, adaptador de enchufe, medicación, gafas de sol y documentación como el DNI, el pasaporte o la tarjeta sanitaria."),
        ],
        "relacionadas": ["repartir-gastos-viaje", "peso-volumetrico", "diferencia-horaria", "coste-viaje-coche"],
    },
    {
        "slug": "reparto-tareas-casa",
        "titulo": "Reparto de tareas de casa por turnos",
        "titulo_seo": "Reparto de tareas de casa justo y por turnos entre los que vivís en el piso",
        "categoria": "dia-a-dia",
        "descripcion": "Reparte las tareas del hogar entre convivientes de forma equilibrada según lo que cuesta cada una y crea un cuadrante que rota cada semana.",
        "palabras": ["reparto tareas casa", "cuadrante tareas hogar", "turnos limpieza piso compartido", "tareas domesticas pareja", "reparto tareas hogar", "calendario de limpieza"],
        "intro": "Escribe quién vive en casa y las tareas. Si una tarea cuesta más que otras, añade dos puntos y su peso (por ejemplo, Baño:3). Las tareas se reparten para que cada uno tenga una carga parecida y rotan cada semana.",
        "campos": [
            {"id": "p", "etiqueta": "Personas (separadas por comas)", "tipo": "texto", "valor": "Ana, Luis, Marta", "ejemplo": "Por ejemplo: Ana, Luis, Marta"},
            {"id": "t", "etiqueta": "Tareas, con su peso si quieres (separadas por comas)", "tipo": "texto", "valor": "Baño:3, Cocina:3, Fregar platos:2, Barrer y fregar suelo:2, Basura:1, Compra:2, Poner lavadoras:1", "ejemplo": "Por ejemplo: Baño:3, Cocina:2, Basura:1"},
            {"id": "sem", "etiqueta": "Semanas del cuadrante", "valor": 3, "min": 1, "max": 12, "paso": 1},
        ],
        "calculo": r"""
var per = String(v.p || "").split(/[,;\n]/).map(function (s) { return s.trim(); }).filter(Boolean);
var tar = String(v.t || "").split(/[,;\n]/).map(function (s) { return s.trim(); }).filter(Boolean).map(function (s) {
  var m = s.match(/^(.*?)\s*[:=]\s*(\d+(?:[.,]\d+)?)$/);
  return m ? { n: m[1], p: parseFloat(m[2].replace(",", ".")) } : { n: s, p: 1 };
});
if (per.length < 2) return "Escribe al menos dos personas.";
if (tar.length < 1) return "Escribe al menos una tarea.";
var S = Math.min(12, Math.max(1, Math.round(v.sem)));
var orden = tar.slice().sort(function (a, b) { return b.p - a.p; });
var grupos = per.map(function () { return { t: [], c: 0 }; });
orden.forEach(function (x) { var m = 0; for (var i = 1; i < grupos.length; i++) if (grupos[i].c < grupos[m].c) m = i; grupos[m].t.push(x.n); grupos[m].c += x.p; });
var out = [];
for (var s = 0; s < S; s++) {
  per.forEach(function (nombre, i) {
    var g = grupos[(i + s) % per.length];
    out.push(["Semana " + (s + 1) + " · " + nombre, g.t.length ? g.t.join(", ") + " (" + g.c.toLocaleString("es-ES") + " pts)" : "Libre esta semana", "texto"]);
  });
}
var total = tar.reduce(function (a, x) { return a + x.p; }, 0);
out.push(["Carga ideal por persona y semana", (total / per.length).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " puntos", "texto"]);
if (S < per.length) out.push(["Consejo", "Con " + per.length + " semanas cada uno pasa por todos los lotes de tareas", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se reparten las tareas</h2>
<p>Cada tarea tiene un peso (1 si no pones nada) según lo que cuesta: limpiar el baño no es lo mismo que bajar la basura. La calculadora ordena las tareas de la más pesada a la más ligera y va dando cada una a quien lleva menos carga. Así se forman lotes con un esfuerzo parecido.</p>
<code class="formula">carga ideal por persona = suma de los pesos ÷ número de personas</code>
<p>Ejemplo: con 7 tareas que suman 14 puntos y 3 personas, la carga ideal son 4,7 puntos por persona. Los lotes quedan de 5, 5 y 4 puntos.</p>
<p>Cada semana los lotes <strong>rotan</strong>: quien tuvo el baño pasa al lote siguiente. Con tantas semanas como personas, todos pasan por todos los lotes y nadie se queda siempre con lo peor.</p>
<h2>Consejos para que funcione</h2>
<ul>
<li>Poneos de acuerdo en los pesos antes de empezar: es lo que más discusiones evita.</li>
<li>Definid qué significa «hecho» (por ejemplo, el baño incluye espejo, lavabo, ducha y suelo).</li>
<li>Imprimid el cuadrante o compartid una captura en el grupo de la casa.</li>
<li>Si alguien no puede una semana, que cambie el lote con otro en lugar de saltárselo.</li>
</ul>
""",
        "faq": [
            ("¿Cómo repartir las tareas de casa en pareja de forma justa?", "Apuntad todas las tareas, incluidas las invisibles (compra, citas, lavadoras), dadles un peso según lo que cuestan y repartidlas para que la carga sea parecida."),
            ("¿Qué peso le pongo a cada tarea?", "Una escala sencilla: 1 para tareas de minutos (basura), 2 para tareas de media hora (fregar el suelo) y 3 para las más pesadas o desagradables (baño, cocina a fondo)."),
        ],
        "relacionadas": ["gastos-piso-compartido", "elegir-al-azar", "hacer-equipos-aleatorios", "consumo-agua-casa"],
    },
    {
        "slug": "cuanto-alquiler-puedo-pagar",
        "titulo": "Calculadora de cuánto alquiler puedo pagar",
        "titulo_seo": "¿Cuánto alquiler me puedo permitir? Máximo recomendado según tu sueldo, con veredicto",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula el alquiler máximo que te puedes permitir con tus ingresos y dime si un piso concreto es asumible. Incluye lo que pagarás al entrar.",
        "palabras": ["cuanto alquiler puedo pagar", "alquiler segun sueldo", "porcentaje sueldo alquiler", "regla 30 por ciento alquiler", "esfuerzo alquiler", "cuanto me piden para alquilar", "fianza alquiler"],
        "intro": "Escribe los ingresos netos mensuales de quienes vais a vivir en el piso, lo que ya pagáis cada mes en préstamos y, si tienes uno en mente, el alquiler del piso.",
        "campos": [
            {"id": "ing", "etiqueta": "Ingresos netos al mes del hogar", "valor": 2200, "unidad": "€", "min": 0, "paso": 50},
            {"id": "deu", "etiqueta": "Cuotas de préstamos al mes", "valor": 150, "unidad": "€", "min": 0, "paso": 10},
            {"id": "alq", "etiqueta": "Alquiler del piso que te interesa (opcional)", "valor": 850, "unidad": "€/mes", "min": 0, "paso": 10},
            {"id": "gar", "etiqueta": "Meses de garantía adicional que te piden", "tipo": "opciones", "valor": "0", "opciones": [("0", "Ninguno"), ("1", "1 mes"), ("2", "2 meses")]},
        ],
        "calculo": r"""
if (!(v.ing > 0)) return "Escribe tus ingresos netos mensuales.";
var max30 = v.ing * 0.30, max35 = Math.max(0, v.ing * 0.35 - v.deu);
var recomendado = Math.min(max30, max35);
var r = [["Alquiler máximo recomendado", recomendado, "eur0"], ["Alquiler máximo ajustado (40 % contando tus deudas)", Math.max(0, v.ing * 0.40 - v.deu), "eur0"]];
if (v.alq > 0) {
  var esf = v.alq / v.ing * 100, total = (v.alq + v.deu) / v.ing * 100;
  var ver = total <= 30 ? "Cómodo: te queda margen para ahorrar" : total <= 35 ? "Asumible, pero vigila el resto de gastos" : total <= 40 ? "Ajustado: poco margen ante imprevistos" : "Arriesgado: más del 40 % de tus ingresos se va en vivienda y deudas";
  r.push(["Esfuerzo del alquiler", esf, "pct"]);
  r.push(["Alquiler y deudas sobre tus ingresos", total, "pct"]);
  r.push(["Veredicto", ver, "texto"]);
  r.push(["Te queda al mes para todo lo demás", v.ing - v.alq - v.deu, "eur0"]);
  r.push(["Ingresos que suelen pedir (3 veces el alquiler)", v.alq * 3, "eur0"]);
  r.push(["Dinero para entrar: primer mes + fianza" + (v.gar !== "0" ? " + garantía" : ""), v.alq * (2 + parseInt(v.gar, 10)), "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cuánto del sueldo debería ir al alquiler</h2>
<p>La recomendación más extendida es que la vivienda no se lleve más del <strong>30 % de los ingresos netos</strong>, y que la vivienda y las deudas juntas no pasen del 35-40 %. Por encima de eso cuesta ahorrar y cualquier imprevisto descuadra las cuentas:</p>
<code class="formula">alquiler recomendado = mínimo entre (ingresos × 30 %) y (ingresos × 35 % − cuotas de préstamos)</code>
<p>Ejemplo: con 2.200 € netos y 150 € de préstamos, el máximo recomendado es el menor entre 660 € y 620 €, es decir, <strong>620 €</strong>. Un piso de 850 € supondría el 45 % de los ingresos con las deudas: arriesgado.</p>
<h2>Lo que pagas al entrar</h2>
<p>Según el artículo 36 de la Ley de Arrendamientos Urbanos, al firmar un alquiler de vivienda es obligatoria una <strong>fianza de una mensualidad</strong>. El casero puede pedir además una garantía adicional (aval o depósito) de <strong>como máximo dos mensualidades</strong> en contratos de hasta cinco años (siete si el casero es una empresa). Desde la Ley 12/2023, por el derecho a la vivienda, los gastos de gestión inmobiliaria y de formalización del contrato corren a cargo del casero, no del inquilino. El Ministerio de Consumo considera abusivas las cláusulas que se saltan estos límites.</p>
<p>Fuentes: Ley 29/1994 de Arrendamientos Urbanos, art. 20 y 36 (BOE, texto consolidado en 2026); Ministerio de Derechos Sociales, Consumo y Agenda 2030.</p>
""",
        "faq": [
            ("¿Qué porcentaje del sueldo hay que dedicar al alquiler?", "Lo recomendable es no pasar del 30 % de los ingresos netos. Por encima del 40 % se considera sobreesfuerzo."),
            ("¿Cuánto me pueden pedir de fianza?", "Una mensualidad de fianza obligatoria y, como mucho, dos mensualidades más de garantía adicional en contratos de hasta 5 años (7 si el casero es una empresa)."),
            ("¿Tengo que pagar la comisión de la inmobiliaria?", "No. Desde la Ley de vivienda de 2023, los gastos de gestión inmobiliaria del alquiler los paga el casero."),
        ],
        "relacionadas": ["gastos-piso-compartido", "alquilar-o-comprar", "regla-50-30-20", "actualizacion-alquiler"],
    },
    {
        "slug": "a-que-hora-salir",
        "titulo": "Calculadora de a qué hora salir para llegar a tiempo",
        "titulo_seo": "¿A qué hora tengo que salir (y despertarme) para llegar a tiempo?",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula a qué hora salir de casa y a qué hora poner el despertador para llegar puntual, con el tráfico, el aparcamiento y un margen de seguridad.",
        "palabras": ["a que hora salir", "llegar a tiempo", "a que hora tengo que salir", "hora de salida", "a que hora me levanto", "calcular hora de salida", "tiempo de trayecto"],
        "intro": "Escribe a qué hora tienes que llegar y cuánto tardas en el trayecto (o la distancia y cómo vas). Añade el tiempo para aparcar y para arreglarte.",
        "campos": [
            {"id": "lleg", "etiqueta": "Hora a la que tienes que llegar", "tipo": "texto", "valor": "09:00", "ejemplo": "Por ejemplo: 09:00"},
            {"id": "min", "etiqueta": "Minutos de trayecto (déjalo en 0 para calcularlo con la distancia)", "valor": 0, "unidad": "min", "min": 0, "paso": 1},
            {"id": "km", "etiqueta": "Distancia", "valor": 12, "unidad": "km", "min": 0, "paso": "any"},
            {"id": "medio", "etiqueta": "Cómo vas", "tipo": "opciones", "valor": "ciudad", "opciones": [("pie", "Andando (5 km/h)"), ("bici", "En bici (15 km/h)"), ("ciudad", "En coche por ciudad (25 km/h)"), ("mixto", "En coche, ciudad y autovía (45 km/h)"), ("autovia", "En coche por autovía (90 km/h)"), ("publico", "En transporte público (20 km/h)")]},
            {"id": "traf", "etiqueta": "Tráfico o esperas", "tipo": "opciones", "valor": "punta", "opciones": [("nada", "Fluido"), ("normal", "Normal (+15 %)"), ("punta", "Hora punta (+40 %)"), ("lluvia", "Hora punta con lluvia (+60 %)")]},
            {"id": "apar", "etiqueta": "Aparcar o esperar el transporte", "valor": 10, "unidad": "min", "min": 0, "paso": 1},
            {"id": "marg", "etiqueta": "Margen de seguridad", "valor": 10, "unidad": "min", "min": 0, "paso": 1},
            {"id": "prep", "etiqueta": "Tiempo para arreglarte y desayunar", "valor": 45, "unidad": "min", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var m = String(v.lleg || "").trim().match(/^(\d{1,2})(?:[:h.](\d{2}))?$/);
if (!m || +m[1] > 23 || (m[2] && +m[2] > 59)) return "Escribe la hora de llegada como 09:00.";
var llegada = +m[1] * 60 + (m[2] ? +m[2] : 0);
var vel = { pie: 5, bici: 15, ciudad: 25, mixto: 45, autovia: 90, publico: 20 }[v.medio];
var base = v.min > 0 ? v.min : (v.km > 0 ? v.km / vel * 60 : 0);
if (!(base > 0)) return "Escribe los minutos de trayecto o la distancia.";
var factor = { nada: 1, normal: 1.15, punta: 1.4, lluvia: 1.6 }[v.traf];
var tray = Math.ceil(base * factor);
var total = tray + v.apar + v.marg;
var hora = function (x) { x = ((Math.round(x) % 1440) + 1440) % 1440; var h = Math.floor(x / 60), mi = x % 60; return (h < 10 ? "0" : "") + h + ":" + (mi < 10 ? "0" : "") + mi; };
var salida = llegada - total;
return [
  ["Sal de casa a las", hora(salida) + (salida < 0 ? " (del día anterior)" : ""), "texto"],
  ["Pon el despertador a las", hora(salida - v.prep), "texto"],
  ["Trayecto con tráfico", tray + " min", "texto"],
  ["Tiempo total desde que sales hasta la hora de llegada", total + " min", "texto"],
  ["Si sales 10 minutos tarde", v.marg >= 10 ? "Llegas justo a la hora" : "Llegas " + (10 - v.marg) + " min tarde", "texto"]
];
""",
        "explicacion": """
<h2>Cómo se calcula la hora de salida</h2>
<p>Se resta a la hora de llegada todo lo que va a pasar desde que cierras la puerta: el trayecto (alargado según el tráfico), el tiempo de aparcar o esperar el transporte y un margen por si acaso:</p>
<code class="formula">hora de salida = hora de llegada − (trayecto × factor de tráfico + aparcar o esperar + margen) · despertador = salida − tiempo para arreglarte</code>
<p>Ejemplo: para llegar a las 9:00 a 12 km en coche por ciudad (unos 29 minutos) en hora punta, el trayecto sube a 41 minutos. Con 10 minutos para aparcar y 10 de margen, tienes que salir a las <strong>7:59</strong> y poner el despertador a las 7:14 si necesitas 45 minutos para arreglarte.</p>
<p>Las velocidades son medias reales puerta a puerta, con semáforos y paradas, no la velocidad máxima de la vía. Si conoces el tiempo de tu trayecto (por ejemplo, el que te da tu aplicación de mapas a esa hora), escríbelo en minutos: será más exacto.</p>
""",
        "faq": [
            ("¿Cuánto margen debo dejar?", "Para algo importante (un examen, una entrevista, un vuelo), al menos 15 minutos, o más si el trayecto es largo o el tráfico es imprevisible."),
            ("¿Cuánto tarda el tráfico en hora punta?", "En ciudad es habitual que un trayecto tarde entre un 30 % y un 60 % más que con tráfico fluido."),
        ],
        "relacionadas": ["calculadora-horas", "velocidad-media", "horas-de-sueno", "coste-viaje-coche"],
    },
    {
        "slug": "distancia-de-frenado",
        "titulo": "Calculadora de distancia de frenado",
        "titulo_seo": "Distancia de frenado y de reacción según la velocidad: ¿te daría tiempo a parar?",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos metros necesitas para detener el coche según la velocidad, el suelo y tu reacción, y si pararías a tiempo con la distancia que llevas.",
        "palabras": ["distancia de frenado", "distancia de detencion", "distancia de reaccion", "distancia de seguridad", "frenar a 120", "frenado suelo mojado", "tiempo de reaccion conduccion"],
        "intro": "Escribe la velocidad, elige el estado del suelo y cómo estás de atento. Si pones a cuántos metros va el coche de delante, te decimos si pararías a tiempo si frenara en seco.",
        "campos": [
            {"id": "vel", "etiqueta": "Velocidad", "valor": 100, "unidad": "km/h", "min": 0, "paso": 5},
            {"id": "suelo", "etiqueta": "Estado del suelo", "tipo": "opciones", "valor": "seco", "opciones": [("seco", "Asfalto seco"), ("mojado", "Asfalto mojado"), ("grava", "Grava o tierra"), ("nieve", "Nieve"), ("hielo", "Hielo")]},
            {"id": "reac", "etiqueta": "Atención", "tipo": "opciones", "valor": "1", "opciones": [("0.75", "Muy atento, esperando frenar (0,75 s)"), ("1", "Atento (1 s)"), ("1.5", "Cansado o distraído (1,5 s)"), ("2.5", "Mirando el móvil o tras beber alcohol (2,5 s o más)")]},
            {"id": "gap", "etiqueta": "Distancia al coche de delante (opcional)", "valor": 40, "unidad": "m", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 0 }); };
if (!(v.vel > 0)) return "Escribe la velocidad.";
var ms = v.vel / 3.6, tr = parseFloat(v.reac);
var mu = { seco: 0.8, mojado: 0.5, grava: 0.4, nieve: 0.2, hielo: 0.1 }[v.suelo], a = mu * 9.81;
var dr = ms * tr, df = ms * ms / (2 * a), dt = dr + df;
var r = [["Distancia total hasta pararte", f(dt) + " m", "texto"], ["Distancia recorrida mientras reaccionas", f(dr) + " m", "texto"], ["Distancia de frenado", f(df) + " m", "texto"],
  ["Tiempo hasta pararte", (tr + ms / a).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " s", "texto"],
  ["Distancia de seguridad recomendada (regla de los 2 segundos" + (v.suelo === "seco" ? ")" : ", que con este suelo debería ser mayor)"), f(ms * (v.suelo === "seco" ? 2 : 3)) + " m", "texto"]];
if (v.gap > 0) {
  var ver;
  if (v.gap >= dt) ver = "Pararías a tiempo, con " + f(v.gap - dt) + " m de margen";
  else if (v.gap <= dr) ver = "Chocarías antes de empezar a frenar, a " + f(v.vel) + " km/h";
  else { var vi = Math.sqrt(Math.max(0, ms * ms - 2 * a * (v.gap - dr))) * 3.6; ver = "No pararías: chocarías a unos " + f(vi) + " km/h"; }
  r.push(["Si el de delante se parara en seco", ver, "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la distancia de detención</h2>
<p>Para parar un coche hacen falta dos tramos. Primero, el que recorres mientras reaccionas (ves el peligro y pisas el freno), a la misma velocidad. Después, el de frenado, que depende del cuadrado de la velocidad y de la adherencia del suelo:</p>
<code class="formula">reacción = velocidad (m/s) × tiempo de reacción · frenado = velocidad² ÷ (2 × adherencia × 9,81) · velocidad en m/s = km/h ÷ 3,6</code>
<p>Ejemplo: a 100 km/h (27,8 m/s), atento (1 s) y con asfalto seco (adherencia 0,8), recorres 28 m reaccionando y 49 m frenando: <strong>77 metros</strong> en total. Con el suelo mojado serían 106 m.</p>
<p>Fíjate en que la distancia de frenado se multiplica por cuatro cuando duplicas la velocidad: a 50 km/h son unos 12 m y a 100 km/h, 49 m.</p>
<h2>Distancia de seguridad</h2>
<p>Una regla práctica es dejar al menos 2 segundos con el coche de delante (cuenta desde que pasa por un punto fijo hasta que pasas tú), y más con lluvia, de noche o con cansancio. Los valores son aproximados: cambian con el estado de los neumáticos y los frenos, la carga, la pendiente y el ABS.</p>
""",
        "faq": [
            ("¿Cuántos metros se necesitan para frenar a 120 km/h?", "Con asfalto seco y 1 s de reacción, unos 104 m (33 m de reacción y 71 m de frenado). Con lluvia, unos 147 m."),
            ("¿Cuánto aumenta la distancia de reacción el móvil?", "Mirar el móvil puede duplicar o triplicar el tiempo de reacción: a 100 km/h, pasar de 1 a 2,5 segundos supone recorrer 42 metros más sin frenar."),
            ("¿Qué es la regla de los 2 segundos?", "Mantener con el coche de delante una separación de al menos 2 segundos. A 100 km/h equivale a unos 56 metros."),
        ],
        "relacionadas": ["velocidad-media", "metros-por-segundo-a-km-h", "a-que-hora-salir", "coste-viaje-coche"],
    },
    {
        "slug": "coste-mascota-al-ano",
        "titulo": "Calculadora del coste de tener un perro o un gato",
        "titulo_seo": "¿Cuánto cuesta tener un perro o un gato al año (y en toda su vida)?",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto cuesta al mes, al año y en toda su vida tener un perro o un gato: comida, veterinario, antiparasitarios, seguro, higiene y cuidados.",
        "palabras": ["cuanto cuesta tener un perro", "cuanto cuesta un gato al año", "gastos mascota", "coste perro al mes", "presupuesto mascota", "gastos de un gato", "adoptar perro coste"],
        "intro": "Elige el animal y ajusta los gastos a tu caso (los valores de partida son orientativos). Te damos el coste al mes, al año y durante toda su vida.",
        "campos": [
            {"id": "an", "etiqueta": "Animal", "tipo": "opciones", "valor": "perrom", "opciones": [("gato", "Gato"), ("perrop", "Perro pequeño (menos de 10 kg)"), ("perrom", "Perro mediano (10-25 kg)"), ("perrog", "Perro grande (más de 25 kg)")]},
            {"id": "pienso", "etiqueta": "Precio del pienso", "valor": 4, "unidad": "€/kg", "min": 0, "paso": 0.1},
            {"id": "vet", "etiqueta": "Veterinario y vacunas al año", "valor": 180, "unidad": "€", "min": 0, "paso": 10},
            {"id": "anti", "etiqueta": "Antiparasitarios al año", "valor": 90, "unidad": "€", "min": 0, "paso": 5},
            {"id": "seg", "etiqueta": "Seguro al año", "valor": 60, "unidad": "€", "min": 0, "paso": 5},
            {"id": "hig", "etiqueta": "Higiene, arena o peluquería al año", "valor": 80, "unidad": "€", "min": 0, "paso": 5},
            {"id": "acc", "etiqueta": "Juguetes, premios y accesorios al año", "valor": 80, "unidad": "€", "min": 0, "paso": 5},
            {"id": "guard", "etiqueta": "Días de residencia o cuidador al año", "valor": 10, "unidad": "días", "min": 0, "paso": 1},
            {"id": "pdia", "etiqueta": "Precio por día de residencia o cuidador", "valor": 20, "unidad": "€/día", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var kg = { gato: 1.5, perrop: 3, perrom: 7, perrog: 12 }[v.an];
var vida = { gato: 15, perrop: 14, perrom: 12, perrog: 10 }[v.an];
var comida = kg * 12 * v.pienso;
var otros = v.vet + v.anti + v.seg + v.hig + v.acc + v.guard * v.pdia;
var anual = comida + otros;
if (!(anual > 0)) return "Escribe al menos un gasto.";
return [
  ["Coste al año", anual, "eur0"],
  ["Coste al mes", anual / 12, "eur0"],
  ["Comida al año (" + kg.toLocaleString("es-ES") + " kg de pienso al mes)", comida, "eur0"],
  ["Salud al año (veterinario, antiparasitarios y seguro)", v.vet + v.anti + v.seg, "eur0"],
  ["Coste en toda su vida (unos " + vida + " años)", anual * vida, "eur0"],
  ["Ahorro recomendado para urgencias veterinarias", 500, "eur0"]
];
""",
        "explicacion": """
<h2>Cómo se calcula el coste</h2>
<p>Se suman los gastos fijos de un año y la comida, que depende del tamaño del animal (de 1,5 kg de pienso al mes para un gato a 12 kg para un perro grande):</p>
<code class="formula">coste anual = kg de pienso al mes × 12 × precio por kg + veterinario + antiparasitarios + seguro + higiene + accesorios + días de cuidador × precio por día</code>
<p>Ejemplo: un perro mediano con pienso a 4 €/kg come por valor de 336 € al año. Con el resto de gastos de partida (veterinario, antiparasitarios, seguro, higiene, accesorios y 10 días de residencia), sale a <strong>1.026 € al año</strong>, unos 86 € al mes y más de 12.000 € en toda su vida.</p>
<h2>Qué no está incluido</h2>
<ul>
<li>Los gastos del primer año: esterilización, microchip, primeras vacunas, cama, transportín o rascador.</li>
<li>Las urgencias y las enfermedades graves, que pueden costar cientos o miles de euros. Por eso conviene tener un pequeño fondo o un seguro con asistencia veterinaria.</li>
<li>Los gastos de la vejez, que suelen subir el coste del veterinario en los últimos años.</li>
</ul>
<p>Las obligaciones legales (censo, microchip, seguro de responsabilidad civil para perros) dependen de tu comunidad autónoma y tu ayuntamiento: consúltalas antes de adoptar.</p>
""",
        "faq": [
            ("¿Cuánto cuesta un perro al mes?", "Entre 50 y 120 € al mes de media según su tamaño, sin contar urgencias ni residencia en vacaciones."),
            ("¿Es más barato un gato que un perro?", "Normalmente sí: come menos, no necesita paseador ni peluquería y suele costar menos en residencia."),
            ("¿Cuánto come un perro mediano al mes?", "Unos 7 kg de pienso al mes, aunque depende de su peso, su edad, su actividad y el pienso."),
        ],
        "relacionadas": ["edad-perro", "edad-gato", "coste-por-uso", "fondo-de-emergencia"],
    },
    {
        "slug": "planificador-de-estudio",
        "titulo": "Planificador de estudio para exámenes",
        "titulo_seo": "Planificador de estudio: cuántas horas al día estudiar hasta el examen y plan de temas",
        "categoria": "dia-a-dia",
        "descripcion": "Organiza el estudio hasta tu examen: cuántas horas al día necesitas, cuántos temas por día, cuándo terminar la primera vuelta y cuántos días dejar para repasar.",
        "palabras": ["planificador de estudio", "cuantas horas estudiar al dia", "plan de estudio examen", "organizar estudio", "calendario de estudio", "estudiar oposiciones horas", "cuanto estudiar para un examen"],
        "intro": "Escribe cuántos días faltan para el examen, cuántos temas entran, cuántas horas necesitas por tema y los días que descansas a la semana. Te decimos si llegas y cómo repartirlo.",
        "campos": [
            {"id": "dias", "etiqueta": "Días que faltan para el examen", "valor": 30, "unidad": "días", "min": 1, "paso": 1},
            {"id": "temas", "etiqueta": "Temas que entran", "valor": 12, "min": 1, "paso": 1},
            {"id": "ht", "etiqueta": "Horas para estudiar cada tema la primera vez", "valor": 4, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "desc", "etiqueta": "Días de descanso a la semana", "valor": 1, "min": 0, "max": 6, "paso": 1},
            {"id": "rep", "etiqueta": "Porcentaje del tiempo para repasar", "valor": 30, "unidad": "%", "min": 0, "max": 80, "paso": 5},
        ],
        "calculo": r"""
var dias = Math.round(v.dias);
if (!(dias >= 1)) return "Escribe cuántos días faltan para el examen.";
if (!(v.desc >= 0 && v.desc < 7)) return "Los días de descanso tienen que estar entre 0 y 6.";
if (!(v.rep >= 0 && v.rep < 100)) return "El porcentaje de repaso tiene que estar entre 0 y 80.";
var h0 = new Date(); var a = new Date(h0.getFullYear(), h0.getMonth(), h0.getDate());
var habiles = Math.max(1, Math.round(dias * (7 - v.desc) / 7));
var horasTemas = v.temas * v.ht, total = horasTemas / (1 - v.rep / 100);
var hd = total / habiles;
var diasPrimera = Math.ceil(habiles * (1 - v.rep / 100));
var finPrimera = new Date(a.getTime() + Math.round(diasPrimera * 7 / (7 - v.desc)) * 86400000);
var fmt = function (d) { return d.toLocaleDateString("es-ES", { weekday: "long", day: "numeric", month: "long" }); };
var ver = hd <= 3 ? "Llegas con calma" : hd <= 5 ? "Llegas si eres constante" : hd <= 8 ? "Muy justo: necesitas estudiar casi a jornada completa" : "No llegas con este plan: reduce horas por tema, quita días de descanso o prioriza los temas que más cuentan";
return [
  ["Horas de estudio al día", hd, "horas"],
  ["Veredicto", ver, "texto"],
  ["Días de estudio hasta el examen", habiles, "int"],
  ["Temas por día en la primera vuelta", v.temas / diasPrimera, "num"],
  ["Termina la primera vuelta el", fmt(finPrimera), "texto"],
  ["Días para repasar al final", habiles - diasPrimera, "int"],
  ["Horas de estudio en total", total, "horas"]
];
""",
        "explicacion": """
<h2>Cómo se hace el plan</h2>
<p>Se calcula el tiempo que necesitas para estudiar todos los temas una vez, se le suma un porcentaje para repasar y se reparte entre los días que vas a estudiar de verdad (quitando los de descanso):</p>
<code class="formula">horas totales = temas × horas por tema ÷ (1 − % de repaso) · horas al día = horas totales ÷ días de estudio</code>
<p>Ejemplo: 12 temas de 4 horas son 48 horas; con un 30 % del tiempo para repasar, necesitas unas 69 horas. Si faltan 30 días y descansas uno a la semana, tienes 26 días de estudio y salen unas <strong>2 horas y 40 minutos al día</strong>: unos 0,6 temas al día durante la primera vuelta y los últimos días, solo para repasar.</p>
<h2>Consejos para que funcione</h2>
<ul>
<li>Estudia en bloques de 25 a 50 minutos con descansos cortos: rinde más que muchas horas seguidas.</li>
<li>Empieza por los temas que más cuentan o que peor llevas.</li>
<li>Hazte preguntas y exámenes de prueba en lugar de solo releer: es lo que más ayuda a recordar.</li>
<li>Duerme bien la última semana: dormir poco empeora la memoria y la concentración.</li>
</ul>
<p>Si no sabes cuánto tardas por tema, cronométrate con el primero y ajusta el plan.</p>
""",
        "faq": [
            ("¿Cuántas horas al día es recomendable estudiar?", "Depende del examen, pero más de 6-8 horas de estudio concentrado al día es difícil de mantener. Es mejor empezar antes que alargar las jornadas."),
            ("¿Cuánto tiempo dejar para repasar?", "Entre un 20 % y un 40 % del tiempo total, sobre todo en los últimos días antes del examen."),
        ],
        "relacionadas": ["nota-examen-final", "nota-media", "tiempo-lectura", "dias-entre-fechas"],
    },
    {
        "slug": "coste-lavadora-por-lavado",
        "titulo": "Calculadora de cuánto cuesta poner una lavadora",
        "titulo_seo": "¿Cuánto cuesta poner una lavadora (y la secadora)? Luz, agua y detergente por lavado",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto cuesta cada lavado en luz, agua y detergente, y lo que gastas al mes y al año en la lavadora y la secadora según tu programa.",
        "palabras": ["cuanto cuesta poner una lavadora", "gasto lavadora", "consumo lavadora kwh", "cuanto gasta una secadora", "lavadora programa eco", "coste lavado", "lavar a 30 o 60 grados"],
        "intro": "Elige el programa y cuántas lavadoras pones a la semana. Ajusta el precio de la luz y del agua de tus facturas si los conoces.",
        "campos": [
            {"id": "prog", "etiqueta": "Programa", "tipo": "opciones", "valor": "40", "opciones": [("eco", "Eco 40-60"), ("30", "Algodón a 30 °C"), ("40", "Algodón a 40 °C"), ("60", "Algodón a 60 °C"), ("90", "A 90 °C")]},
            {"id": "n", "etiqueta": "Lavadoras a la semana", "valor": 4, "min": 0, "paso": 1},
            {"id": "luz", "etiqueta": "Precio de la luz", "valor": 0.15, "unidad": "€/kWh", "min": 0, "paso": 0.01},
            {"id": "agua", "etiqueta": "Precio del agua", "valor": 2, "unidad": "€/m³", "min": 0, "paso": 0.1},
            {"id": "det", "etiqueta": "Detergente y suavizante por lavado", "valor": 0.2, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "sec", "etiqueta": "Secadora", "tipo": "opciones", "valor": "no", "opciones": [("no", "No uso secadora"), ("bomba", "Secadora con bomba de calor"), ("cond", "Secadora de condensación o evacuación")]},
        ],
        "calculo": r"""
var kwh = { eco: 0.7, "30": 0.5, "40": 0.8, "60": 1.3, "90": 2.2 }[v.prog];
var litros = { eco: 50, "30": 55, "40": 55, "60": 60, "90": 60 }[v.prog];
var luz = kwh * v.luz, agua = litros / 1000 * v.agua;
var lav = luz + agua + v.det;
var secK = { no: 0, bomba: 1.2, cond: 3.5 }[v.sec], sec = secK * v.luz;
var porLavado = lav + sec, sem = Math.max(0, v.n);
var r = [["Coste por lavado", lav, "eur"]];
if (sec > 0) { r.push(["Coste por secado", sec, "eur"]); r.push(["Lavado y secado", porLavado, "eur"]); }
r.push(["De luz (" + kwh.toLocaleString("es-ES") + " kWh por lavado)", luz, "eur"]);
r.push(["De agua (" + litros + " litros)", agua, "eur"]);
r.push(["Al mes", porLavado * sem * 52 / 12, "eur"]);
r.push(["Al año", porLavado * sem * 52, "eur0"]);
if (v.prog !== "eco" && v.prog !== "30") r.push(["Al año si usaras el programa Eco 40-60", (0.7 * v.luz + 0.05 * v.agua + v.det + sec) * sem * 52, "eur0"]);
return r;
""",
        "explicacion": """
<h2>Cuánto cuesta cada lavado</h2>
<p>Casi toda la electricidad de una lavadora se usa para calentar el agua, así que el programa es lo que más cambia el coste. Se suma la luz, el agua y el detergente:</p>
<code class="formula">coste por lavado = kWh del programa × precio de la luz + litros ÷ 1.000 × precio del m³ de agua + detergente</code>
<p>Ejemplo: un lavado de algodón a 40 °C gasta unos 0,8 kWh y 55 litros. Con la luz a 0,15 €/kWh y el agua a 2 €/m³ cuesta 0,12 + 0,11 + 0,20 = <strong>0,43 €</strong>. Con 4 lavadoras a la semana son unos 89 € al año.</p>
<p>Los consumos son valores típicos de una lavadora de 7-8 kg moderna; el tuyo está en la etiqueta energética (kWh por 100 ciclos del programa Eco 40-60) o en el manual. Las secadoras gastan mucho más: de 1 a 1,5 kWh por ciclo las de bomba de calor y de 3 a 4 kWh las de condensación.</p>
<h2>Cómo gastar menos</h2>
<ul>
<li>Usa el programa Eco 40-60: tarda más, pero calienta menos agua y lava igual la ropa de diario.</li>
<li>Llena el tambor sin apretar y no laves a 60 °C salvo toallas, sábanas o ropa muy sucia.</li>
<li>Si tienes discriminación horaria, pon la lavadora en las horas más baratas.</li>
<li>Tiende al aire siempre que puedas: la secadora puede costar más que el propio lavado.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto gasta una lavadora en kWh?", "Entre 0,5 y 1,3 kWh por lavado en los programas habituales, y más de 2 kWh a 90 °C."),
            ("¿Es más barato lavar por la noche?", "Si tu tarifa tiene precios por horas, sí: en el periodo valle la luz puede costar la mitad."),
            ("¿Cuánto cuesta poner la secadora?", "Con la luz a 0,15 €/kWh, unos 0,18 € por ciclo con bomba de calor y unos 0,50 € con una secadora de condensación."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "precio-hora-luz", "consumo-agua-casa", "consumo-electrico"],
    },
    {
        "slug": "tiempo-en-el-movil",
        "titulo": "Calculadora de cuánto tiempo de tu vida pasas en el móvil",
        "titulo_seo": "¿Cuántos años de tu vida pasarás mirando el móvil? Y qué podrías hacer con ese tiempo",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos días al año y años de tu vida pasas en el móvil según tu tiempo de pantalla, y qué podrías hacer con ese tiempo si lo redujeras.",
        "palabras": ["tiempo en el movil", "tiempo de pantalla", "cuantas horas paso en el movil", "adiccion al movil", "años de vida en el movil", "reducir tiempo de pantalla"],
        "intro": "Mira tu tiempo de pantalla medio al día (en Ajustes, en «Tiempo de uso» o «Bienestar digital») y escríbelo. Escribe también tu edad y cuánto te gustaría reducirlo.",
        "campos": [
            {"id": "h", "etiqueta": "Tiempo de pantalla al día", "valor": 4, "unidad": "horas", "min": 0, "max": 24, "paso": 0.25},
            {"id": "edad", "etiqueta": "Tu edad", "valor": 30, "unidad": "años", "min": 0, "paso": 1},
            {"id": "hasta", "etiqueta": "Calcular hasta los", "valor": 80, "unidad": "años", "min": 1, "paso": 1},
            {"id": "red", "etiqueta": "Cuánto quieres reducirlo", "valor": 1, "unidad": "horas al día", "min": 0, "paso": 0.25},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.h > 0 && v.h <= 24)) return "Escribe tu tiempo de pantalla al día (entre 0 y 24 horas).";
if (!(v.hasta > v.edad)) return "La edad final tiene que ser mayor que tu edad.";
var anios = v.hasta - v.edad, despierto = 16;
var horasAnio = v.h * 365, totalH = horasAnio * anios;
var red = Math.min(v.red, v.h), ganadoAnio = red * 365;
return [
  ["Años de tu vida mirando el móvil (de aquí a los " + v.hasta + ")", f(totalH / 24 / 365, 1) + " años", "texto"],
  ["Días completos al año", f(horasAnio / 24, 0) + " días", "texto"],
  ["Parte de tu tiempo despierto", v.h / despierto * 100, "pct"],
  ["Horas que ganarías al año reduciendo " + f(red, 2) + " h al día", f(ganadoAnio, 0) + " horas", "texto"],
  ["Con ese tiempo podrías leer al año", "Unos " + f(ganadoAnio / 6, 0) + " libros (a 6 horas cada uno)", "texto"],
  ["O hacer ejercicio", f(ganadoAnio / 1, 0) + " sesiones de 1 hora", "texto"],
  ["O aprender un idioma hasta nivel B1", "en unos " + f(Math.max(1, 400 / ganadoAnio), 1) + " años", "texto"]
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica tu tiempo de pantalla diario por los días que te quedan hasta la edad que elijas y se pasa a años. También se compara con las horas que pasas despierto (unas 16 al día):</p>
<code class="formula">años en el móvil = horas al día × 365 × años que quedan ÷ 24 ÷ 365 · % del tiempo despierto = horas al día ÷ 16</code>
<p>Ejemplo: con 4 horas al día y 30 años, de aquí a los 80 pasarías 4 × 365 × 50 = 73.000 horas en el móvil: <strong>8,3 años</strong> completos, o una cuarta parte de tu tiempo despierto.</p>
<p>Reducir una hora al día libera 365 horas al año: unos 60 libros, una hora de ejercicio diaria o, en algo más de un año, el tiempo de estudio que suele necesitarse para llegar a un nivel intermedio (B1) en un idioma.</p>
<h2>Ideas para usarlo menos</h2>
<ul>
<li>Pon límites diarios a las aplicaciones que más usas desde los ajustes del móvil.</li>
<li>Quita las notificaciones que no sean de personas.</li>
<li>Deja el móvil fuera del dormitorio y usa un despertador normal.</li>
<li>Pon la pantalla en blanco y negro: las apps resultan mucho menos atractivas.</li>
</ul>
<p>No todo el tiempo de pantalla es tiempo perdido: trabajar, estudiar o hablar con la familia también cuenta. Lo importante es que lo uses para lo que tú decidas.</p>
""",
        "faq": [
            ("¿Cuánto tiempo al día se pasa en el móvil?", "Muchos adultos superan las 3 o 4 horas diarias. Puedes ver tu dato exacto en los ajustes del móvil."),
            ("¿Dónde veo mi tiempo de pantalla?", "En iPhone, en Ajustes > Tiempo de uso. En Android, en Ajustes > Bienestar digital (o un nombre parecido según la marca)."),
        ],
        "relacionadas": ["dias-de-vida", "horas-de-sueno", "tiempo-lectura", "datos-moviles"],
    },
    {
        "slug": "presupuesto-regalos-navidad",
        "titulo": "Presupuesto de regalos de Navidad",
        "titulo_seo": "Presupuesto de regalos de Navidad y Reyes: cuánto gastar en cada persona",
        "categoria": "dia-a-dia",
        "descripcion": "Reparte tu presupuesto de regalos de Navidad y Reyes entre las personas de tu lista según lo importante que es cada una, y ve si te queda o te falta dinero.",
        "palabras": ["presupuesto regalos navidad", "cuanto gastar en regalos", "regalos reyes presupuesto", "lista de regalos", "gasto navidad", "cuanto gastar en cada regalo"],
        "intro": "Escribe tu presupuesto total y la lista de personas. Detrás de cada nombre puedes poner dos puntos y un peso: 3 para los más cercanos, 2 para la familia y 1 para el resto (por ejemplo, Mamá:3). Si ya has comprado algo, pon lo que llevas gastado.",
        "campos": [
            {"id": "tot", "etiqueta": "Presupuesto total", "valor": 400, "unidad": "€", "min": 0, "paso": 10},
            {"id": "lista", "etiqueta": "Personas, con su peso si quieres", "tipo": "texto", "valor": "Pareja:3, Mamá:2, Papá:2, Hermana:2, Sobrino:2, Abuela:1, Amigo invisible:1", "ejemplo": "Por ejemplo: Mamá:3, Papá:3, Tía:1"},
            {"id": "extra", "etiqueta": "Reserva para envoltorios, cenas y extras", "valor": 10, "unidad": "%", "min": 0, "max": 50, "paso": 1},
            {"id": "gast", "etiqueta": "Ya llevas gastado", "valor": 0, "unidad": "€", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var p = String(v.lista || "").split(/[,;\n]/).map(function (s) { return s.trim(); }).filter(Boolean).map(function (s) {
  var m = s.match(/^(.*?)\s*[:=]\s*(\d+(?:[.,]\d+)?)$/);
  return m ? { n: m[1], w: parseFloat(m[2].replace(",", ".")) } : { n: s, w: 1 };
});
if (!(v.tot > 0)) return "Escribe tu presupuesto total.";
if (!p.length) return "Escribe al menos una persona.";
var reserva = v.tot * v.extra / 100, paraRegalos = v.tot - reserva;
var W = p.reduce(function (a, x) { return a + x.w; }, 0);
if (!(W > 0)) return "Los pesos tienen que ser mayores que cero.";
var r = p.map(function (x) { return ["Regalo para " + x.n, Math.floor(paraRegalos * x.w / W), "eur0"]; });
r.push(["Reserva para extras", reserva, "eur0"]);
r.push(["Media por regalo", paraRegalos / p.length, "eur"]);
if (v.gast > 0) {
  var queda = v.tot - v.gast;
  r.push([queda >= 0 ? "Te queda por gastar" : "Te has pasado del presupuesto en", Math.abs(queda), "eur0"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se reparte el presupuesto</h2>
<p>Primero se aparta una reserva para lo que siempre se olvida (papel de regalo, un detalle de última hora, el amigo invisible del trabajo). El resto se reparte en proporción al peso de cada persona:</p>
<code class="formula">regalo de una persona = (presupuesto − reserva) × su peso ÷ suma de todos los pesos</code>
<p>Ejemplo: con 400 € y un 10 % de reserva quedan 360 € para regalos. Si la lista suma 13 puntos de peso, a una persona con peso 3 le corresponden 360 × 3 ÷ 13 = <strong>83 €</strong> y a una con peso 1, 27 €. Las cantidades se redondean hacia abajo para que no te pases.</p>
<h2>Consejos para no pasarte</h2>
<ul>
<li>Decide el presupuesto antes de mirar tiendas, no al revés.</li>
<li>Apunta lo que vas gastando: con el campo «Ya llevas gastado» sabes al momento cuánto te queda.</li>
<li>Para grupos grandes (familia, amigos), proponed un amigo invisible con precio máximo.</li>
<li>Si pagas a plazos con la tarjeta, cuenta también los intereses: un regalo aplazado puede salir bastante más caro.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto se gasta de media en regalos de Navidad?", "Depende mucho de cada familia. Lo importante es fijar una cifra que puedas pagar sin deudas y repartirla con cabeza."),
            ("¿Cómo pongo más dinero a una persona?", "Súbele el peso: con peso 3 recibe el triple que alguien con peso 1."),
        ],
        "relacionadas": ["amigo-invisible", "regla-50-30-20", "cuenta-atras", "descuento"],
    },
    {
        "slug": "presupuesto-viaje",
        "titulo": "Calculadora de presupuesto de un viaje",
        "titulo_seo": "¿Cuánto cuesta mi viaje? Presupuesto total, por persona y por día",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto te costará un viaje (transporte, alojamiento, comidas, actividades y extras), cuánto toca por persona y cuánto puedes gastar al día.",
        "palabras": ["presupuesto viaje", "cuanto cuesta un viaje", "calcular gastos viaje", "presupuesto vacaciones", "gasto diario viaje", "planificar viaje dinero", "coste viaje por persona"],
        "intro": "Escribe cuántos viajáis, las noches y lo que costará cada cosa. Si ya tienes un presupuesto máximo, ponlo y te diremos si llegas.",
        "campos": [
            {"id": "per", "etiqueta": "Personas", "valor": 2, "min": 1, "paso": 1},
            {"id": "noches", "etiqueta": "Noches", "valor": 5, "min": 0, "paso": 1},
            {"id": "trans", "etiqueta": "Transporte de ida y vuelta (por persona)", "valor": 150, "unidad": "€", "min": 0, "paso": 5},
            {"id": "aloj", "etiqueta": "Alojamiento por noche (total)", "valor": 90, "unidad": "€", "min": 0, "paso": 5},
            {"id": "com", "etiqueta": "Comidas al día (por persona)", "valor": 35, "unidad": "€", "min": 0, "paso": 1},
            {"id": "loc", "etiqueta": "Transporte en destino al día (por persona)", "valor": 8, "unidad": "€", "min": 0, "paso": 1},
            {"id": "act", "etiqueta": "Actividades y entradas (por persona, en total)", "valor": 80, "unidad": "€", "min": 0, "paso": 5},
            {"id": "imp", "etiqueta": "Margen para imprevistos", "valor": 10, "unidad": "%", "min": 0, "max": 50, "paso": 1},
            {"id": "max", "etiqueta": "Presupuesto máximo (opcional)", "valor": 0, "unidad": "€", "min": 0, "paso": 50},
        ],
        "calculo": r"""
var P = Math.max(1, Math.round(v.per)), N = Math.max(0, Math.round(v.noches)), D = N + 1;
var trans = v.trans * P, aloj = v.aloj * N, com = v.com * P * D, loc = v.loc * P * D, act = v.act * P;
var base = trans + aloj + com + loc + act, imp = base * v.imp / 100, total = base + imp;
var r = [["Coste total del viaje", total, "eur0"], ["Por persona", total / P, "eur0"], ["Por persona y día", total / P / D, "eur"],
  ["Transporte", trans, "eur0"], ["Alojamiento", aloj, "eur0"], ["Comidas", com, "eur0"], ["Transporte en destino", loc, "eur0"], ["Actividades", act, "eur0"], ["Imprevistos", imp, "eur0"],
  ["Dinero de bolsillo al día en destino (por persona)", (com + loc + act + imp) / D / P, "eur"]];
if (v.max > 0) r.push(["Veredicto", total <= v.max ? "Llegas: te sobran " + Math.round(v.max - total).toLocaleString("es-ES") + " €" : "Te pasas en " + Math.round(total - v.max).toLocaleString("es-ES") + " €: prueba con menos noches, otro alojamiento o más comidas sencillas", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula el presupuesto</h2>
<p>Se suman los gastos fijos (transporte y alojamiento) y los diarios (comidas y transporte en destino, que se cuentan por días, es decir, noches + 1). Después se añade un margen para imprevistos:</p>
<code class="formula">total = transporte × personas + alojamiento × noches + (comidas + transporte local) × personas × días + actividades × personas + % de imprevistos</code>
<p>Ejemplo: dos personas, cinco noches, 150 € de vuelo cada una, 90 € la noche, 35 € de comida y 8 € de transporte al día por persona y 80 € de actividades: 300 + 450 + 420 + 96 + 160 = 1.426 €, y con un 10 % de margen, <strong>1.569 €</strong> (784 € por persona).</p>
<h2>Consejos para ahorrar</h2>
<ul>
<li>El alojamiento es el gasto que más baja si compartís habitación o apartamento.</li>
<li>Desayunar en el alojamiento y comer el menú del día suele recortar mucho el gasto en comidas.</li>
<li>Muchas ciudades tienen tarjetas turísticas o bonos de transporte que salen más baratos que los billetes sueltos.</li>
<li>Si pagas en otra moneda, revisa las comisiones de tu tarjeta por cambio de divisa.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto dinero llevar de viaje al día?", "Suma comidas, transporte en destino y una parte de las actividades e imprevistos: es el resultado «Dinero de bolsillo al día»."),
            ("¿Qué margen dejo para imprevistos?", "Entre un 10 % y un 15 % del total es lo habitual. En viajes largos o a países con precios variables, algo más."),
        ],
        "relacionadas": ["repartir-gastos-viaje", "coste-viaje-coche", "que-llevar-en-la-maleta", "diferencia-horaria"],
    },
    {
        "slug": "mesas-para-evento",
        "titulo": "Calculadora de mesas y sillas para un evento",
        "titulo_seo": "¿Cuántas mesas y sillas necesito para una boda, comunión o celebración? (y cuánto espacio)",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas mesas redondas o rectangulares necesitas para tus invitados, cuántas sillas y cuántos metros cuadrados ocupará el banquete.",
        "palabras": ["cuantas mesas necesito", "mesas para boda", "mesas y sillas evento", "comensales por mesa", "mesa redonda cuantas personas", "espacio por invitado", "alquiler mesas"],
        "intro": "Escribe el número de invitados y elige el tipo de mesa. Si sabes la superficie del local, ponla y te diremos si caben.",
        "campos": [
            {"id": "inv", "etiqueta": "Invitados", "valor": 80, "min": 1, "paso": 1},
            {"id": "mesa", "etiqueta": "Tipo de mesa", "tipo": "opciones", "valor": "r180", "opciones": [("r150", "Redonda de 150 cm (8 personas)"), ("r180", "Redonda de 180 cm (10 personas)"), ("rect", "Rectangular de 180 × 80 cm (6 personas)"), ("imp", "Mesa imperial o corrida (por metro lineal)")]},
            {"id": "pres", "etiqueta": "Mesa presidencial o de novios (personas)", "valor": 0, "min": 0, "paso": 1},
            {"id": "sup", "etiqueta": "Superficie del local (opcional)", "valor": 0, "unidad": "m²", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var I = Math.round(v.inv), Pr = Math.max(0, Math.round(v.pres));
if (!(I >= 1)) return "Escribe cuántos invitados vienen.";
var resto = Math.max(0, I - Pr);
var cap = { r150: 8, r180: 10, rect: 6 }[v.mesa], area = { r150: 9, r180: 11, rect: 8 }[v.mesa];
var r = [];
if (v.mesa === "imp") {
  var metros = Math.ceil(resto / 2 * 0.6 * 10) / 10;
  r.push(["Metros de mesa corrida", metros.toLocaleString("es-ES") + " m (60 cm por persona y lado)", "texto"]);
  var m2 = resto * 1.4;
} else {
  var mesas = Math.ceil(resto / cap);
  r.push(["Mesas necesarias", mesas, "int"]);
  var huecos = mesas * cap - resto;
  r.push(["Huecos libres", huecos + (huecos ? " (puedes repartirlos o quitar sillas)" : ""), "texto"]);
  var m2 = mesas * area;
}
if (Pr > 0) { r.push(["Mesa presidencial", "1 mesa rectangular de unos " + (Pr * 0.6).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " m de largo", "texto"]); m2 += Pr * 1.5; }
r.push(["Sillas", I + Math.ceil(I * 0.05), "int"]);
r.push(["Superficie para el banquete", Math.ceil(m2) + " m² aproximadamente (con pasillos)", "texto"]);
r.push(["Con pista de baile", Math.ceil(m2 + I * 0.3) + " m² aproximadamente", "texto"]);
if (v.sup > 0) r.push(["Veredicto", v.sup >= m2 * 1.1 ? "Caben con holgura" : v.sup >= m2 ? "Caben justos" : "No caben: necesitas unos " + Math.ceil(m2 - v.sup) + " m² más o mesas más grandes", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calculan las mesas</h2>
<p>Se divide el número de invitados (sin contar la mesa presidencial) entre las personas que caben cómodas en cada mesa, redondeando hacia arriba:</p>
<code class="formula">mesas = invitados ÷ personas por mesa (hacia arriba) · superficie ≈ mesas × espacio por mesa con sillas y pasillo</code>
<p>Capacidades habituales: una mesa redonda de 150 cm, 8 personas; una de 180 cm, 10; una rectangular de 180 × 80 cm, 6 (dos por lado y una en cada cabecera). En mesa corrida se cuentan unos 60 cm por persona. Cada mesa redonda de 180 cm necesita unos 11 m² contando las sillas y el paso de los camareros.</p>
<p>Ejemplo: 80 invitados en mesas redondas de 10 necesitan <strong>8 mesas</strong> y unos 88 m², más unas 24 m² si queréis pista de baile.</p>
<p>Se añade un 5 % de sillas de reserva por si viene alguien más o se rompe alguna. Para niños pequeños, piensa en tronas y en una mesa infantil aparte.</p>
""",
        "faq": [
            ("¿Cuántas personas caben en una mesa redonda?", "En una de 150 cm, 8 personas; en una de 180 cm, 10 (hasta 12 muy apretadas)."),
            ("¿Cuántos metros cuadrados hacen falta por invitado?", "Para un banquete sentado, entre 1,1 y 1,5 m² por persona, y unos 0,3 m² más por invitado si hay pista de baile."),
        ],
        "relacionadas": ["presupuesto-boda", "cantidad-comida-fiesta", "hacer-equipos-aleatorios", "dividir-cuenta"],
    },
    {
        "slug": "plantas-por-metro-cuadrado",
        "titulo": "Calculadora de plantas por metro cuadrado para el huerto",
        "titulo_seo": "¿Cuántas plantas caben en mi huerto o jardín? Marco de plantación por cultivo",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas plantas de tomate, lechuga, pimiento, setos o flores caben en tu huerto o jardín según el marco de plantación, en filas o al tresbolillo.",
        "palabras": ["plantas por metro cuadrado", "marco de plantacion", "cuantas plantas caben", "distancia entre tomateras", "huerto urbano plantas", "plantar al tresbolillo", "separacion lechugas"],
        "intro": "Escribe el largo y el ancho del bancal o la zona, elige el cultivo (o escribe tus distancias) y la forma de plantar.",
        "campos": [
            {"id": "lar", "etiqueta": "Largo de la zona", "valor": 4, "unidad": "m", "min": 0, "paso": "any"},
            {"id": "anc", "etiqueta": "Ancho de la zona", "valor": 1.2, "unidad": "m", "min": 0, "paso": "any"},
            {"id": "cul", "etiqueta": "Cultivo", "tipo": "opciones", "valor": "tomate", "opciones": [("tomate", "Tomate (50 × 80 cm)"), ("pimiento", "Pimiento o berenjena (40 × 60 cm)"), ("lechuga", "Lechuga (30 × 30 cm)"), ("calabacin", "Calabacín (100 × 100 cm)"), ("judia", "Judía de enrame (30 × 70 cm)"), ("fresa", "Fresa (30 × 40 cm)"), ("seto", "Seto (2-3 plantas por metro, 40 cm)"), ("otra", "Otra distancia")]},
            {"id": "dp", "etiqueta": "Distancia entre plantas", "valor": 30, "unidad": "cm", "min": 1, "paso": 1, "segun": {"cul": {"tomate": None, "pimiento": None, "lechuga": None, "calabacin": None, "judia": None, "fresa": None, "seto": None, "otra": "Distancia entre plantas"}}},
            {"id": "df", "etiqueta": "Distancia entre filas", "valor": 40, "unidad": "cm", "min": 1, "paso": 1, "segun": {"cul": {"tomate": None, "pimiento": None, "lechuga": None, "calabacin": None, "judia": None, "fresa": None, "seto": None, "otra": "Distancia entre filas"}}},
            {"id": "forma", "etiqueta": "Forma de plantar", "tipo": "opciones", "valor": "filas", "opciones": [("filas", "En filas (cuadrado)"), ("tres", "Al tresbolillo (zigzag)")]},
        ],
        "calculo": r"""
var marcos = { tomate: [50, 80], pimiento: [40, 60], lechuga: [30, 30], calabacin: [100, 100], judia: [30, 70], fresa: [30, 40], seto: [40, 0] };
var m = v.cul === "otra" ? [v.dp, v.df] : marcos[v.cul];
if (!(v.lar > 0 && v.anc > 0)) return "Escribe el largo y el ancho de la zona.";
if (!(m[0] > 0)) return "Escribe la distancia entre plantas.";
var L = v.lar * 100, A = v.anc * 100;
if (v.cul === "seto") {
  var n = Math.floor(L / m[0]) + 1;
  return [["Plantas para el seto", n, "int"], ["Plantas por metro", n / v.lar, "num"], ["Consejo", "Para un seto más denso, planta dos filas al tresbolillo separadas 40 cm (" + (2 * n - 1) + " plantas)", "texto"]];
}
if (!(m[1] > 0)) return "Escribe la distancia entre filas.";
var filas, porFila, total;
if (v.forma === "filas") { filas = Math.floor(A / m[1]) + 1; porFila = Math.floor(L / m[0]) + 1; total = filas * porFila; }
else { var dfT = m[1] * 0.866; filas = Math.floor(A / dfT) + 1; porFila = Math.floor(L / m[0]) + 1; var corta = Math.floor((L - m[0] / 2) / m[0]) + 1; total = Math.ceil(filas / 2) * porFila + Math.floor(filas / 2) * corta; }
if (A < m[1] && v.forma === "filas") filas = 1;
return [["Plantas que caben", total, "int"], ["Filas", filas, "int"], ["Plantas por fila", porFila, "int"], ["Plantas por metro cuadrado", total / (v.lar * v.anc), "num"],
  ["Marco usado", m[0] + " cm entre plantas × " + m[1] + " cm entre filas", "texto"], ["Plantones que conviene comprar (+10 % por si falla alguno)", Math.ceil(total * 1.1), "int"]];
""",
        "explicacion": """
<h2>Cómo se calculan las plantas</h2>
<p>El marco de plantación es la distancia entre plantas de una misma fila y entre filas. Dejando media distancia en los bordes, caben:</p>
<code class="formula">plantas por fila = largo ÷ distancia entre plantas + 1 · filas = ancho ÷ distancia entre filas + 1 · total = filas × plantas por fila</code>
<p>Ejemplo: en un bancal de 4 × 1,2 m con tomateras a 50 × 80 cm caben 9 plantas por fila y 2 filas: <strong>18 tomateras</strong>.</p>
<p>Al <strong>tresbolillo</strong> (en zigzag, cada fila desplazada media planta) las filas pueden acercarse un 13 % manteniendo la distancia entre plantas, así que cabe alguna planta más y aprovechan mejor la luz.</p>
<p>Los marcos son orientativos para huerto familiar: las variedades grandes, los climas cálidos o el riego por goteo pueden pedir más separación. Plantar demasiado junto favorece hongos y da frutos más pequeños. Deja pasillos para poder trabajar sin pisar la tierra.</p>
""",
        "faq": [
            ("¿A qué distancia se plantan los tomates?", "Entre 40 y 60 cm entre plantas y entre 70 y 100 cm entre filas, según la variedad y si van entutorados."),
            ("¿Cuántas lechugas caben en un metro cuadrado?", "Con un marco de 30 × 30 cm, unas 16 lechugas si llenas el metro hasta los bordes, o 9-11 dejando margen."),
            ("¿Qué es plantar al tresbolillo?", "Colocar las plantas en zigzag, de modo que cada una queda frente al hueco de la fila de al lado. Aprovecha mejor el espacio."),
        ],
        "relacionadas": ["area-terreno-irregular", "metros-lineales-a-cuadrados", "litros-piscina"],
    },
    {
        "slug": "lista-compra-semanal",
        "titulo": "Calculadora de la lista de la compra semanal",
        "titulo_seo": "Lista de la compra semanal: cuánta fruta, verdura, carne, pescado y pan comprar para tu familia",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánta fruta, verdura, legumbres, pescado, carne, huevos, lácteos y pan comprar a la semana para tu casa según cuántos sois.",
        "palabras": ["lista de la compra semanal", "cuanto comprar para una semana", "compra semanal familia", "cantidades compra semanal", "cuanta fruta comprar", "planificar compra", "compra para 4 personas"],
        "intro": "Escribe cuántos adultos y niños comen en casa y cuántas comidas hacéis fuera a la semana. Te damos las cantidades orientativas para una dieta variada.",
        "campos": [
            {"id": "ad", "etiqueta": "Adultos", "valor": 2, "min": 0, "paso": 1},
            {"id": "ni", "etiqueta": "Niños (de 4 a 12 años)", "valor": 2, "min": 0, "paso": 1},
            {"id": "fuera", "etiqueta": "Comidas o cenas fuera de casa a la semana (por persona)", "valor": 3, "min": 0, "max": 14, "paso": 1},
            {"id": "carne", "etiqueta": "¿Coméis carne y pescado?", "tipo": "opciones", "valor": "si", "opciones": [("si", "Sí"), ("pesc", "Solo pescado"), ("veg", "Ninguno (vegetariano)")]},
        ],
        "calculo": r"""
var A = Math.max(0, Math.round(v.ad)), N = Math.max(0, Math.round(v.ni));
if (A + N < 1) return "Escribe cuántas personas comen en casa.";
var eq = A + N * 0.65, enCasa = Math.max(0, 14 - Math.min(14, v.fuera)) / 14;
var k = function (x, u) { var y = x * eq; return (u === "kg" || u === "litros" ? y.toLocaleString("es-ES", { maximumFractionDigits: 1 }) : Math.ceil(y).toLocaleString("es-ES")) + " " + u; };
var kc = function (x, u) { var y = x * eq * enCasa; return (u === "kg" || u === "litros" ? y.toLocaleString("es-ES", { maximumFractionDigits: 1 }) : Math.ceil(y).toLocaleString("es-ES")) + " " + u; };
var r = [
  ["Fruta", k(3, "kg") + " (unas 3 piezas al día por persona)", "texto"],
  ["Verduras y hortalizas", kc(3, "kg"), "texto"],
  ["Leche, yogures y queso", k(3, "litros o equivalente"), "texto"],
  ["Pan", kc(1, "kg"), "texto"],
  ["Arroz, pasta y otros cereales", kc(0.5, "kg"), "texto"],
  ["Legumbres secas", kc(v.carne === "veg" ? 0.5 : 0.3, "kg") + " (o el triple en bote)", "texto"],
  ["Huevos", kc(v.carne === "veg" ? 7 : 5, "unidades"), "texto"]
];
if (v.carne !== "veg") r.push(["Pescado", kc(v.carne === "pesc" ? 0.75 : 0.45, "kg") + " (3-4 raciones por persona)", "texto"]);
if (v.carne === "si") r.push(["Carne (mejor blanca)", kc(0.4, "kg") + " (3 raciones por persona, poca carne roja o procesada)", "texto"]);
if (v.carne === "veg") r.push(["Tofu, tempeh o similares", kc(0.4, "kg"), "texto"]);
r.push(["Frutos secos naturales", k(0.15, "kg"), "texto"]);
r.push(["Aceite de oliva", k(0.25, "litros"), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calculan las cantidades</h2>
<p>Se parte de las raciones semanales que suelen recomendar las guías de alimentación saludable en España para un adulto (fruta y verdura a diario, legumbres varias veces por semana, pescado 3-4 veces, carne con moderación…) y se multiplican por las personas. Un niño de 4 a 12 años cuenta como unos dos tercios de adulto, y las comidas que hacéis fuera se descuentan de los alimentos de comida y cena:</p>
<code class="formula">cantidad = ración semanal de un adulto × (adultos + 0,65 × niños) × parte de las comidas hechas en casa</code>
<p>Ejemplo: para 2 adultos y 2 niños que hacen 3 comidas fuera a la semana salen unos 10 kg de fruta, 8 kg de verdura, 1,2 kg de pescado y 1 kg de carne.</p>
<h2>Consejos para la compra</h2>
<ul>
<li>Planifica el menú antes de ir a comprar y revisa la nevera: es lo que más evita tirar comida.</li>
<li>Compra la fruta y la verdura en dos veces si no te dura toda la semana.</li>
<li>Las legumbres en bote ya están cocidas: pesan unas tres veces más que secas.</li>
<li>Congela el pescado y la carne que no vayas a usar en dos o tres días.</li>
</ul>
<p>Son cantidades orientativas para personas sanas. Las necesidades cambian con la edad, la actividad y la salud; si sigues una dieta especial, consulta a un profesional.</p>
""",
        "faq": [
            ("¿Cuánta fruta compro a la semana para 4 personas?", "Unos 10-12 kg si sois dos adultos y dos niños, contando unas 3 piezas al día por persona."),
            ("¿Cuántas veces a la semana hay que comer pescado?", "Las guías suelen recomendar 3-4 raciones de pescado a la semana, alternando pescado blanco y azul."),
        ],
        "relacionadas": ["macronutrientes", "cantidad-comida-fiesta", "regla-50-30-20", "precio-por-kilo"],
    },
    {
        "slug": "cambio-neumaticos",
        "titulo": "¿Tengo que cambiar los neumáticos?",
        "titulo_seo": "¿Cuándo cambiar los neumáticos? Comprueba el dibujo, los kilómetros y la edad",
        "categoria": "dia-a-dia",
        "descripcion": "Comprueba si tienes que cambiar los neumáticos de tu coche según la profundidad del dibujo, los kilómetros y los años, con el mínimo legal de 1,6 mm.",
        "palabras": ["cuando cambiar neumaticos", "profundidad dibujo neumatico", "minimo legal neumaticos", "1,6 mm neumatico", "cada cuantos km cambiar ruedas", "edad neumaticos", "fecha fabricacion neumatico dot"],
        "intro": "Mide el dibujo con un medidor (o mira los testigos de desgaste) y escribe los kilómetros que llevan las ruedas y su fecha de fabricación (las cuatro cifras del código DOT del flanco: semana y año, por ejemplo 2321 es la semana 23 de 2021).",
        "campos": [
            {"id": "mm", "etiqueta": "Profundidad del dibujo", "valor": 3.5, "unidad": "mm", "min": 0, "paso": 0.1},
            {"id": "km", "etiqueta": "Kilómetros que llevan", "valor": 35000, "unidad": "km", "min": 0, "paso": 1000},
            {"id": "dot", "etiqueta": "Código DOT (semana y año, 4 cifras)", "tipo": "texto", "valor": "2321", "ejemplo": "Por ejemplo: 2321"},
            {"id": "kma", "etiqueta": "Kilómetros que haces al año", "valor": 12000, "unidad": "km", "min": 0, "paso": 1000},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.mm >= 0)) return "Escribe la profundidad del dibujo en milímetros.";
var hoy = new Date(), edad = null;
var m = String(v.dot || "").replace(/\D/g, "").match(/^(\d{2})(\d{2})$/);
if (m && +m[1] >= 1 && +m[1] <= 53) { var anio = 2000 + +m[2]; edad = (hoy - new Date(anio, 0, 1 + (+m[1] - 1) * 7)) / (365.25 * 86400000); if (edad < 0) edad = null; }
var ver, urg = 0;
if (v.mm < 1.6) { ver = "Cámbialos ya: están por debajo del mínimo legal de 1,6 mm"; urg = 3; }
else if (v.mm < 3) { ver = "Conviene cambiarlos pronto: con menos de 3 mm agarran mucho peor en mojado"; urg = 2; }
else if (edad !== null && edad >= 10) { ver = "Cámbialos: tienen más de 10 años y la goma se endurece aunque tengan dibujo"; urg = 2; }
else if (edad !== null && edad >= 5) { ver = "Revísalos cada año: tienen más de 5 años; busca grietas y abultamientos"; urg = 1; }
else { ver = "Están bien. Vuelve a revisarlos dentro de unos meses"; }
var r = [["Veredicto", ver, "texto"]];
if (edad !== null) r.push(["Edad de los neumáticos", f(edad, 1) + " años", "texto"]);
else r.push(["Edad de los neumáticos", "No se ha podido leer el código DOT", "texto"]);
var nuevo = 8, gasto = v.km > 0 ? (nuevo - Math.min(v.mm, nuevo)) / v.km : 0;
if (gasto > 0 && v.mm > 1.6) {
  var kmRest = (v.mm - 1.6) / gasto, kmRest3 = Math.max(0, (v.mm - 3) / gasto);
  r.push(["Kilómetros hasta llegar a 3 mm (recomendado cambiar)", f(kmRest3, 0) + " km", "texto"]);
  r.push(["Kilómetros hasta el mínimo legal (1,6 mm)", f(kmRest, 0) + " km", "texto"]);
  if (v.kma > 0) r.push(["Al ritmo que conduces, tendrás que cambiarlos en", f(kmRest3 / v.kma * 12, 0) + " meses aproximadamente", "texto"]);
}
r.push(["Consejo", "Cambia los neumáticos de dos en dos por eje y pon los más nuevos detrás", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cuándo hay que cambiar los neumáticos</h2>
<p>En España, como en el resto de la Unión Europea, la profundidad mínima legal del dibujo en turismos es de <strong>1,6 mm</strong> en las ranuras principales (Reglamento General de Vehículos, Real Decreto 2822/1998). Circular por debajo es motivo de multa y de ITV desfavorable. Los neumáticos tienen unos testigos de desgaste en el fondo de las ranuras: cuando el dibujo llega a su altura, has llegado al mínimo.</p>
<p>Aun así, los fabricantes y las asociaciones de seguridad vial recomiendan cambiarlos antes, hacia los <strong>3 mm</strong>, porque con menos dibujo la distancia de frenado en mojado aumenta mucho y crece el riesgo de aquaplaning.</p>
<h2>Cómo se calculan los kilómetros que te quedan</h2>
<p>Un neumático nuevo tiene unos 8 mm de dibujo. Con lo que se ha gastado en los kilómetros que lleva se estima el desgaste por kilómetro y lo que falta hasta los 3 mm:</p>
<code class="formula">desgaste por km = (8 − mm actuales) ÷ km recorridos · km hasta 3 mm = (mm actuales − 3) ÷ desgaste por km</code>
<p>Ejemplo: si con 35.000 km te quedan 3,5 mm, se han gastado 4,5 mm (0,13 mm cada 1.000 km), así que te quedan unos 3.900 km hasta los 3 mm.</p>
<p>La <strong>edad</strong> también cuenta: la goma se endurece con los años aunque el coche se use poco. A partir de los 5 años revísalos cada año, y pasados los 10, cámbialos aunque tengan dibujo.</p>
""",
        "faq": [
            ("¿Cuál es el mínimo legal de dibujo de un neumático?", "1,6 mm en las ranuras principales para turismos, según el Reglamento General de Vehículos."),
            ("¿Cada cuántos kilómetros se cambian los neumáticos?", "Depende del coche, del neumático y de cómo conduzcas: lo habitual está entre 30.000 y 50.000 km. Mide el dibujo para saberlo."),
            ("¿Cómo sé los años que tiene un neumático?", "Busca en el flanco el código DOT: las cuatro últimas cifras indican la semana y el año de fabricación (2321 = semana 23 de 2021)."),
        ],
        "relacionadas": ["coste-coche-al-ano", "distancia-de-frenado", "consumo-combustible", "coste-viaje-coche"],
    },
    {
        "slug": "cafeina-diaria",
        "titulo": "Calculadora de cafeína diaria",
        "titulo_seo": "¿Cuánta cafeína tomo al día? Café, té, refrescos y bebidas energéticas frente al límite seguro",
        "categoria": "dia-a-dia",
        "descripcion": "Suma la cafeína que tomas al día con el café, el té, los refrescos de cola y las bebidas energéticas, y compárala con el límite seguro de la EFSA.",
        "palabras": ["cafeina al dia", "cuanta cafeina es mucho", "cafeina cafe", "limite cafeina", "cafeina embarazo", "cafeina bebida energetica", "cuantos cafes al dia"],
        "intro": "Escribe cuántas bebidas de cada tipo tomas en un día normal. Si estás embarazada o dando el pecho, indícalo, porque el límite recomendado es menor.",
        "campos": [
            {"id": "esp", "etiqueta": "Cafés solos o espressos", "valor": 2, "min": 0, "paso": 1},
            {"id": "fil", "etiqueta": "Tazas grandes de café de filtro o americano (200 ml)", "valor": 0, "min": 0, "paso": 1},
            {"id": "te", "etiqueta": "Tazas de té negro", "valor": 1, "min": 0, "paso": 1},
            {"id": "cola", "etiqueta": "Latas de refresco de cola (330 ml)", "valor": 1, "min": 0, "paso": 1},
            {"id": "ener", "etiqueta": "Latas de bebida energética (250 ml)", "valor": 0, "min": 0, "paso": 1},
            {"id": "choc", "etiqueta": "Onzas de chocolate negro (10 g)", "valor": 0, "min": 0, "paso": 1},
            {"id": "emb", "etiqueta": "¿Embarazo o lactancia?", "tipo": "opciones", "valor": "no", "opciones": [("no", "No"), ("si", "Sí")]},
        ],
        "calculo": r"""
var mg = v.esp * 80 + v.fil * 90 + v.te * 50 + v.cola * 37 + v.ener * 80 + v.choc * 5;
if (!(mg >= 0)) return "Escribe cuántas bebidas tomas.";
var lim = v.emb === "si" ? 200 : 400;
var ver = mg <= lim * 0.75 ? "Dentro del límite seguro" : mg <= lim ? "Cerca del límite: no tomes más hoy" : "Por encima del límite seguro: intenta reducir";
var r = [["Cafeína al día", Math.round(mg) + " mg", "texto"], ["Límite seguro (EFSA)", lim + " mg al día", "texto"], ["Porcentaje del límite", mg / lim * 100, "pct"], ["Veredicto", ver, "texto"]];
var margen = lim - mg;
if (margen > 0) var nc = Math.floor(margen / 80); if (nc > 0) r.push(["Aún podrías tomar", nc + (nc === 1 ? " café solo" : " cafés solos") + " como máximo", "texto"]);
r.push(["Consejo", "Evita la cafeína en las 6 horas antes de dormir y no tomes más de 200 mg de una vez", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cuánta cafeína es segura</h2>
<p>Según la Autoridad Europea de Seguridad Alimentaria (EFSA, dictamen científico sobre la seguridad de la cafeína de 2015), para adultos sanos son seguras hasta <strong>400 mg de cafeína al día</strong> y hasta 200 mg de una sola vez. En el embarazo y la lactancia, el límite es de <strong>200 mg al día</strong>. Para niños y adolescentes, la EFSA considera segura una ingesta de hasta 3 mg por kilo de peso al día.</p>
<h2>Cuánta cafeína tiene cada bebida</h2>
<p>La calculadora usa los valores medios que publica la EFSA:</p>
<code class="formula">espresso (60 ml) 80 mg · café de filtro (200 ml) 90 mg · té negro (220 ml) 50 mg · cola (330 ml) unos 37 mg · bebida energética (250 ml) 80 mg · chocolate negro (10 g) unos 5 mg</code>
<p>Ejemplo: dos cafés solos, un té y una lata de cola suman 160 + 50 + 37 = <strong>247 mg</strong>, un 62 % del límite para un adulto.</p>
<p>La cantidad real cambia mucho según la variedad del café, el tostado y la forma de prepararlo: un café grande de cafetería puede superar los 150 mg. Las personas con problemas de corazón, ansiedad o insomnio pueden notar efectos con menos cantidad; si es tu caso, consúltalo con tu médico.</p>
<p>Fuente: EFSA, <em>Scientific Opinion on the safety of caffeine</em> (2015) y su guía divulgativa sobre la cafeína.</p>
""",
        "faq": [
            ("¿Cuántos cafés al día se pueden tomar?", "Para un adulto sano, hasta unos 4 o 5 cafés solos al día (400 mg de cafeína) según la EFSA."),
            ("¿Cuánta cafeína se puede tomar en el embarazo?", "Como máximo 200 mg al día, unos dos cafés solos, según la EFSA."),
            ("¿Una bebida energética tiene más cafeína que un café?", "Una lata de 250 ml tiene unos 80 mg, como un espresso, pero las latas grandes de 500 ml tienen el doble."),
        ],
        "relacionadas": ["agua-diaria", "horas-de-sueno", "calorias-diarias", "proporcion-cafe-agua"],
    },
    {
        "slug": "garantia-producto",
        "titulo": "Calculadora de garantía y devolución de una compra",
        "titulo_seo": "¿Hasta cuándo tengo garantía y puedo devolver una compra? Plazos legales en España",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula hasta qué día tienes garantía legal de un producto (3 años si es nuevo) y hasta cuándo puedes devolver una compra online, según la ley española.",
        "palabras": ["garantia legal 3 años", "hasta cuando tengo garantia", "plazo devolucion compra online", "derecho de desistimiento 14 dias", "garantia segunda mano", "devolver compra internet"],
        "intro": "Escribe la fecha en que compraste (o recibiste, si fue online) el producto y elige qué tipo de producto es.",
        "campos": [
            {"id": "f", "etiqueta": "Fecha de compra o de entrega", "tipo": "fecha", "valor": "hoy"},
            {"id": "tipo", "etiqueta": "Tipo de producto", "tipo": "opciones", "valor": "nuevo", "opciones": [("nuevo", "Producto nuevo"), ("usado", "Producto de segunda mano (vendido por una empresa)"), ("digital", "Contenido o servicio digital")]},
            {"id": "canal", "etiqueta": "Dónde lo compraste", "tipo": "opciones", "valor": "online", "opciones": [("online", "En internet, por teléfono o fuera de la tienda"), ("tienda", "En una tienda física")]},
        ],
        "calculo": r"""
var d = new Date(v.f + "T00:00:00");
if (isNaN(d)) return "Elige la fecha de compra o entrega.";
var suma = function (base, y, m, dd) { var x = new Date(base); x.setFullYear(x.getFullYear() + y); x.setMonth(x.getMonth() + m); x.setDate(x.getDate() + dd); return x; };
var fmt = function (x) { return x.toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" }); };
var hoy = new Date(); hoy.setHours(0, 0, 0, 0);
var dias = function (x) { return Math.round((x - hoy) / 86400000); };
var gar = v.tipo === "nuevo" ? suma(d, 3, 0, 0) : v.tipo === "digital" ? suma(d, 2, 0, 0) : suma(d, 3, 0, 0);
var r = [["Garantía legal hasta el", fmt(gar) + (dias(gar) >= 0 ? " (quedan " + dias(gar) + " días)" : " (ya ha terminado)"), "texto"]];
if (v.tipo === "usado") r.push(["Ojo", "En segunda mano la garantía es de 3 años, pero el vendedor puede pactar contigo un plazo menor, nunca inferior a 1 año. Revisa tu factura o contrato", "texto"]);
if (v.tipo === "nuevo") r.push(["Se presume que el defecto venía de fábrica hasta el", fmt(suma(d, 2, 0, 0)), "texto"]);
if (v.canal === "online") {
  var des = suma(d, 0, 0, 14);
  r.push(["Puedes devolverlo sin dar motivos hasta el", fmt(des) + (dias(des) >= 0 ? " (quedan " + dias(des) + " días)" : " (ya ha pasado el plazo)"), "texto"]);
} else r.push(["Devolución sin motivo", "En tienda física no es obligatoria: depende de la política de la tienda (míralo en el tique)", "texto"]);
return r;
""",
        "explicacion": """
<h2>Garantía legal de los productos</h2>
<p>Desde el 1 de enero de 2022, la Ley General para la Defensa de los Consumidores y Usuarios (Real Decreto Legislativo 1/2007, reformado por el Real Decreto-ley 7/2021) fija una garantía de <strong>3 años</strong> para los bienes nuevos que compra un consumidor a una empresa, y de <strong>2 años</strong> para los contenidos y servicios digitales. En productos de segunda mano, el vendedor puede pactar un plazo menor, que no puede ser inferior a 1 año.</p>
<p>En los bienes nuevos, durante los <strong>2 primeros años</strong> se presume que el defecto ya existía al comprarlo, así que es el vendedor quien tiene que demostrar lo contrario. Después, puede pedirte que demuestres que es de origen. Con la garantía puedes pedir que lo reparen o lo cambien y, si no es posible, una rebaja del precio o la devolución del dinero.</p>
<h2>Devolución de compras por internet</h2>
<p>En las compras a distancia (internet, teléfono) o fuera del establecimiento tienes <strong>14 días naturales</strong> para desistir sin dar explicaciones, contados desde que recibes el producto (artículo 102 y siguientes de la misma ley). Si la tienda no te informó de este derecho, el plazo se amplía hasta 12 meses. Hay excepciones, como los productos personalizados, los perecederos o los precintados de higiene que hayas abierto.</p>
<p>En las tiendas físicas la devolución sin motivo <strong>no es obligatoria</strong>: depende de lo que ofrezca cada tienda, que debe anunciarlo. Las fechas son orientativas; guarda siempre el tique o la factura. Fuentes: Real Decreto Legislativo 1/2007, texto consolidado (BOE, 2026), y Ministerio de Derechos Sociales, Consumo y Agenda 2030 (derechos en la compra de bienes de segunda mano, 2026).</p>
""",
        "faq": [
            ("¿Cuántos años de garantía tiene un producto en España?", "3 años si es nuevo y lo compraste a partir de 2022; 2 años los contenidos digitales; y al menos 1 año los de segunda mano si así se pacta."),
            ("¿Cuántos días tengo para devolver una compra online?", "14 días naturales desde que lo recibes, sin dar motivos, salvo excepciones como productos personalizados o perecederos."),
            ("¿Me pueden negar una devolución en una tienda física?", "Sí, si no es por un defecto: la devolución por cambio de opinión en tienda física es voluntaria para el comercio."),
        ],
        "relacionadas": ["dias-entre-fechas", "sumar-dias-fecha", "dias-laborables-hasta", "coste-por-uso"],
    },
    {
        "slug": "cuanto-regalar-boda",
        "titulo": "Calculadora de cuánto dinero regalar en una boda",
        "titulo_seo": "¿Cuánto dinero regalar en una boda? Según tu relación con los novios y el cubierto",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto dinero dar en una boda según tu relación con los novios, el precio aproximado del cubierto, si vas acompañado y lo que te has gastado para ir.",
        "palabras": ["cuanto dinero regalar en una boda", "cuanto dar en una boda", "regalo boda dinero", "cuanto se da en una boda", "sobre boda", "regalo boda pareja"],
        "intro": "Elige tu relación con los novios, cuántos vais y escribe lo que crees que cuesta el menú por invitado. Si has tenido que viajar o alojarte para ir, puedes tenerlo en cuenta.",
        "campos": [
            {"id": "rel", "etiqueta": "Relación con los novios", "tipo": "opciones", "valor": "amigo", "opciones": [("fam", "Familia directa (padres, hermanos, padrinos)"), ("familia", "Otros familiares cercanos"), ("amigo", "Amigo o amiga"), ("conocido", "Compañero de trabajo o conocido")]},
            {"id": "n", "etiqueta": "Personas que vais", "valor": 2, "min": 1, "paso": 1},
            {"id": "cub", "etiqueta": "Precio aproximado del cubierto", "valor": 120, "unidad": "€", "min": 0, "paso": 5},
            {"id": "viaje", "etiqueta": "Lo que te cuesta ir (viaje, hotel)", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
            {"id": "pres", "etiqueta": "Tu presupuesto máximo (opcional)", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var N = Math.max(1, Math.round(v.n));
if (!(v.cub > 0)) return "Escribe el precio aproximado del cubierto.";
var fac = { fam: 1.6, familia: 1.25, amigo: 1.05, conocido: 0.8 }[v.rel];
var base = v.cub * N * fac;
var desc = Math.min(base * 0.25, v.viaje * 0.3);
var rec = Math.round((base - desc) / 10) * 10;
var min = Math.round(v.cub * N * (v.rel === "conocido" ? 0.6 : 0.9) / 10) * 10, max = Math.round(rec * 1.25 / 10) * 10;
var r = [["Regalo recomendado", rec, "eur0"], ["Horquilla habitual", min.toLocaleString("es-ES") + " € – " + max.toLocaleString("es-ES") + " €", "texto"], ["Por persona", rec / N, "eur0"]];
if (desc > 0) r.push(["Rebaja por el gasto de ir", desc, "eur0"]);
if (v.pres > 0) r.push(["Con tu presupuesto", v.pres >= rec ? "Te llega de sobra" : v.pres >= min ? "Te llega dentro de lo habitual" : "No llega a lo habitual: si no puedes más, un regalo pensado o una nota cariñosa también vale", "texto"]);
r.push(["Consejo", "Si no puedes ir, se suele regalar algo menos (sobre la mitad) o un detalle", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula el regalo</h2>
<p>En España la costumbre más extendida es regalar al menos lo que cuesta tu cubierto y algo más cuanto más cercana es la relación. La calculadora multiplica el precio del menú por las personas que vais y por un factor según la relación:</p>
<code class="formula">regalo ≈ cubierto × personas × factor (conocido 0,8 · amigo 1,05 · familia 1,25 · familia directa 1,6) − parte del gasto de viaje</code>
<p>Ejemplo: una pareja de amigos en una boda con un cubierto de unos 120 € daría alrededor de 120 × 2 × 1,05 = <strong>250 €</strong>.</p>
<p>Si has tenido que viajar o pagar hotel para ir, es habitual ajustar un poco el regalo: la calculadora descuenta como mucho un 30 % de ese gasto, sin bajar más de un 25 %.</p>
<h2>Antes de nada</h2>
<p>No hay ninguna norma: depende de tu economía, de la costumbre de tu zona y de tu relación con los novios. Un regalo que te obligue a endeudarte no es un buen regalo. Lo que más valoran los novios es que estés ahí.</p>
""",
        "faq": [
            ("¿Cuánto se regala en una boda en España?", "Lo más habitual es cubrir al menos el precio del cubierto, que suele estar entre 100 y 150 € por persona, y algo más si eres familia o un amigo muy cercano."),
            ("¿Cuánto regalar si voy solo?", "Calcula como una persona: normalmente, algo más que el precio de tu cubierto si sois amigos."),
            ("¿Y si no voy a la boda?", "Es costumbre regalar algo menos, en torno a la mitad, o un detalle, sobre todo si la relación es cercana."),
        ],
        "relacionadas": ["presupuesto-boda", "presupuesto-regalos-navidad", "mesas-para-evento", "dividir-cuenta"],
    },
    {
        "slug": "metros-cuadrados-habitacion",
        "titulo": "Calculadora de metros cuadrados de una habitación o una casa",
        "titulo_seo": "Cuántos metros cuadrados tiene una habitación o una casa con varias estancias",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los metros cuadrados de una habitación o de toda la casa sumando estancias por largo y ancho, con el perímetro de cada una.",
        "palabras": ["metros cuadrados habitacion", "calcular m2", "metros cuadrados casa", "superficie piso", "m2 de una habitacion", "como medir metros cuadrados", "superficie util"],
        "intro": "Escribe el largo y el ancho de cada estancia en metros, separadas por punto y coma. Si una habitación tiene forma de L, divídela en dos rectángulos.",
        "campos": [
            {"id": "est", "etiqueta": "Estancias (largo x ancho, en metros)", "tipo": "texto", "valor": "4 x 3,5; 3 x 2,8; 2,5 x 1,8", "ejemplo": "Por ejemplo: 4 x 3,5; 3 x 2,8; 2,5 x 1,8"},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var partes = String(v.est).split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
if (!partes.length) return "Escribe al menos una estancia, por ejemplo: 4 x 3,5.";
var total = 0, per = 0, r = [];
for (var i = 0; i < partes.length; i++) {
  var m = partes[i].toLowerCase().split(/\s*[x×*]\s*/);
  if (m.length !== 2) return "No entiendo «" + partes[i] + "». Escribe cada estancia como largo x ancho, por ejemplo: 4 x 3,5.";
  var a = parseFloat(m[0].replace(",", ".")), b = parseFloat(m[1].replace(",", "."));
  if (!(a > 0 && b > 0)) return "No entiendo «" + partes[i] + "». Usa números mayores que 0.";
  total += a * b; per += 2 * (a + b);
  r.push(["Estancia " + (i + 1) + " (" + f(a, 2) + " × " + f(b, 2) + " m)", f(a * b, 2) + " m² · perímetro " + f(2 * (a + b), 2) + " m", "texto"]);
}
r.unshift(["Superficie total", f(total, 2) + " m²", "texto"]);
r.push(["En pies cuadrados", f(total * 10.7639, 1) + " ft²", "texto"]);
r.push(["Suma de perímetros (para rodapié)", f(per, 2) + " m", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo calcular los metros cuadrados</h2>
<p>La superficie de una estancia rectangular es el largo por el ancho. Para una casa entera, se calcula cada estancia y se suman:</p>
<code class="formula">m² = largo × ancho · Total = m² estancia 1 + m² estancia 2 + …</code>
<p>Ejemplo: un dormitorio de 4 × 3,5 m (14 m²), otro de 3 × 2,8 m (8,4 m²) y un baño de 2,5 × 1,8 m (4,5 m²) suman <strong>26,9 m²</strong>.</p>
<h2>Consejos para medir</h2>
<ul>
<li>Mide de pared a pared a ras de suelo, en el centro de la habitación.</li>
<li>Si la estancia tiene forma de L, divídela en dos rectángulos y escríbelos por separado.</li>
<li>Para restar un hueco (un pilar, una chimenea), calcula su superficie aparte y réstala del total.</li>
</ul>
<p>El perímetro (2 × (largo + ancho)) sirve para saber cuánto rodapié comprar; réstale el ancho de las puertas.</p>
<h2>Superficie útil y construida</h2>
<p>Lo que mides dentro de cada estancia es la <strong>superficie útil</strong>. La <strong>superficie construida</strong> que aparece en los anuncios incluye además los muros, los tabiques y, a veces, una parte de las zonas comunes, por eso suele ser entre un 10 % y un 20 % mayor.</p>
""",
        "faq": [
            ("¿Cómo calculo los m² de una habitación irregular?", "Divídela en rectángulos (o triángulos) más pequeños, calcula cada uno y súmalos. Los triángulos se calculan con base × altura ÷ 2 en la calculadora de áreas."),
            ("¿Por qué mi piso tiene menos m² de los que dice el anuncio?", "Porque el anuncio suele dar la superficie construida, que incluye muros y tabiques. La útil, la que mides dentro, siempre es menor."),
            ("¿Se cuentan los armarios empotrados?", "En la superficie útil sí, si están dentro de la estancia y tienen suelo. Mídelos como un rectángulo más."),
        ],
        "relacionadas": ["area-figuras", "baldosas-suelo", "precio-por-metro-cuadrado", "litros-pintura"],
    },
    {
        "slug": "cantidad-pasta-arroz-por-persona",
        "titulo": "Cuánta pasta o arroz por persona",
        "titulo_seo": "Cuántos gramos de pasta o arroz por persona y cuánta agua necesito",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos gramos de pasta o arroz cocinar según las personas y el tipo de plato, con el agua o caldo necesario y el peso ya cocido.",
        "palabras": ["cuanta pasta por persona", "gramos de arroz por persona", "cantidad de pasta", "cuanta agua para el arroz", "arroz para paella por persona", "gramos de espaguetis por persona", "pasta cocida peso"],
        "intro": "Elige qué vas a cocinar, cuántas personas sois y si es plato principal, primer plato o guarnición.",
        "campos": [
            {"id": "que", "etiqueta": "Qué vas a cocinar", "tipo": "opciones", "valor": "pasta", "opciones": [("pasta", "Pasta seca"), ("fresca", "Pasta fresca"), ("arroz", "Arroz blanco o cocido"), ("paella", "Paella o arroz seco al horno"), ("caldoso", "Arroz caldoso o meloso")]},
            {"id": "n", "etiqueta": "Personas", "valor": 4, "min": 1, "paso": 1},
            {"id": "plato", "etiqueta": "Tipo de plato", "tipo": "opciones", "valor": "unico", "opciones": [("unico", "Plato principal o único"), ("primero", "Primer plato"), ("guarn", "Guarnición o acompañamiento")]},
            {"id": "ham", "etiqueta": "Apetito", "tipo": "opciones", "valor": "normal", "opciones": [("poco", "Poco (niños o gente de poco comer)"), ("normal", "Normal"), ("mucho", "Mucho")]},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.n >= 1)) return "Escribe cuántas personas sois.";
var g = { pasta: { unico: 100, primero: 80, guarn: 50 }, fresca: { unico: 130, primero: 110, guarn: 70 }, arroz: { unico: 90, primero: 70, guarn: 50 }, paella: { unico: 100, primero: 80, guarn: 50 }, caldoso: { unico: 80, primero: 65, guarn: 45 } }[v.que][v.plato];
g *= { poco: 0.75, normal: 1, mucho: 1.25 }[v.ham];
var tot = Math.round(g * v.n / 5) * 5;
var cocido = { pasta: 2.3, fresca: 1.6, arroz: 2.8, paella: 2.6, caldoso: 3 }[v.que];
var r = [["Cantidad total en crudo", f(tot, 0) + " g", "texto"], ["Por persona", f(Math.round(g), 0) + " g", "texto"]];
if (v.que === "pasta" || v.que === "fresca") {
  r.push(["Agua para cocer", f(Math.max(2, Math.ceil(tot / 100)), 0) + " litros (1 litro por cada 100 g)", "texto"]);
  r.push(["Sal", f(Math.max(2, Math.ceil(tot / 100)) * 10, 0) + " g (unos 10 g por litro)", "texto"]);
} else {
  var ag = { arroz: 2, paella: 3, caldoso: 4 }[v.que];
  r.push([v.que === "arroz" ? "Agua" : "Caldo", f(tot * ag / 1000, 2) + " litros (unas " + ag + " veces el peso del arroz; ajusta según la variedad)", "texto"]);
}
r.push(["Peso aproximado ya cocido", f(Math.round(tot * cocido / 10) * 10, 0) + " g", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cantidades de referencia por persona</h2>
<p>Las cantidades son en crudo y son las que se usan habitualmente en recetas y en cocina doméstica para un adulto con apetito normal:</p>
<ul>
<li><strong>Pasta seca</strong>: 100 g como plato principal, 80 g de primero y 50 g de guarnición.</li>
<li><strong>Pasta fresca</strong>: algo más, unos 130 g de principal, porque lleva agua.</li>
<li><strong>Arroz blanco</strong>: 90 g de principal, 70 g de primero, 50 g de guarnición.</li>
<li><strong>Paella</strong>: unos 100 g por persona; <strong>arroz caldoso</strong>, unos 80 g.</li>
</ul>
<p>Para poco apetito (o niños) se calcula un 25 % menos y para mucho apetito, un 25 % más.</p>
<code class="formula">Total = gramos por persona × personas · Agua para la pasta ≈ 1 litro por cada 100 g</code>
<h2>Agua o caldo para el arroz</h2>
<p>Como referencia, el arroz blanco necesita unas 2 veces su peso de agua, la paella unas 3 veces de caldo y los arroces caldosos, unas 4. Cada variedad absorbe distinto (el bomba admite más caldo que el redondo normal) y la cantidad depende del fuego y del recipiente, así que sigue también las indicaciones del paquete.</p>
<p>Ejemplo: para 4 personas con pasta seca como plato único, 400 g de pasta, 4 litros de agua y unos 40 g de sal. Ya cocida pesará unos 920 g.</p>
""",
        "faq": [
            ("¿Cuántos gramos de pasta por persona?", "Unos 80-100 g de pasta seca por adulto: 80 g de primer plato y 100 g si es plato único."),
            ("¿Cuánto arroz por persona para paella?", "Unos 100 g de arroz por persona (un puñado generoso), y unas 3 veces su peso en caldo, según la variedad."),
            ("¿Cuánto pesa la pasta cocida?", "Más o menos el doble o algo más: 100 g de pasta seca son unos 220-250 g ya cocida. El arroz blanco casi se triplica."),
        ],
        "relacionadas": ["cantidad-comida-fiesta", "gramos-tazas-cocina", "lista-compra-semanal", "tiempo-coccion-huevos"],
    },
    {
        "slug": "talla-bicicleta",
        "titulo": "Calculadora de talla de bicicleta",
        "titulo_seo": "Qué talla de bicicleta necesito según mi altura y mi entrepierna",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la talla de cuadro orientativa para una bici de montaña, de carretera, urbana o gravel según tu altura y la medida de tu entrepierna.",
        "palabras": ["talla bicicleta", "talla bici altura", "talla cuadro bicicleta", "talla mtb", "talla bici carretera", "medir entrepierna bici", "que talla de bici necesito"],
        "intro": "Mide tu entrepierna descalzo: de pie contra la pared, con un libro entre las piernas apretado hacia arriba, mide desde el suelo hasta el lomo del libro.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de bicicleta", "tipo": "opciones", "valor": "mtb", "opciones": [("mtb", "Montaña (MTB)"), ("carretera", "Carretera"), ("gravel", "Gravel o ciclocross"), ("urbana", "Urbana, paseo o trekking")]},
            {"id": "alt", "etiqueta": "Altura", "valor": 175, "unidad": "cm", "min": 0, "paso": 1},
            {"id": "ent", "etiqueta": "Entrepierna", "valor": 82, "unidad": "cm", "min": 0, "paso": "any", "ayuda": "Pon 0 si no la sabes: se estima a partir de la altura (un 47 % aprox.)."},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { maximumFractionDigits: d }); };
if (!(v.alt >= 120 && v.alt <= 220)) return "Escribe tu altura en centímetros (entre 120 y 220).";
var est = !(v.ent > 0), e = est ? v.alt * 0.47 : v.ent;
if (e < 50 || e > 110) return "La entrepierna no parece correcta: suele estar entre 55 y 100 cm.";
var k = { mtb: 0.226, carretera: 0.665, gravel: 0.66, urbana: 0.685 }[v.tipo];
var cuadro = e * k;
var limites = v.tipo === "mtb" ? [155, 165, 175, 185, 195] : [158, 168, 178, 188, 198];
var letras = ["XS", "S", "M", "L", "XL", "XXL"], i = 0;
while (i < limites.length && v.alt >= limites[i]) i++;
var r = [];
if (v.tipo === "mtb") r.push(["Tamaño de cuadro orientativo", f(Math.round(cuadro * 2) / 2, 1) + " pulgadas (" + f(cuadro * 2.54, 0) + " cm)", "texto"]);
else r.push(["Tamaño de cuadro orientativo", f(Math.round(cuadro), 0) + " cm", "texto"]);
r.push(["Talla en letras según tu altura", letras[i], "texto"]);
r.push(["Entrepierna usada", f(e, 1) + " cm" + (est ? " (estimada por la altura)" : ""), "texto"]);
r.push(["Altura del sillín (centro del eje al sillín)", f(e * 0.883, 1) + " cm aprox.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la talla de una bici</h2>
<p>La medida más fiable es la <strong>entrepierna</strong>, porque dos personas con la misma altura pueden tener piernas muy distintas. Se multiplica por un coeficiente según el tipo de bicicleta (son reglas prácticas muy usadas en tiendas y por fabricantes):</p>
<code class="formula">MTB: entrepierna (cm) × 0,226 = pulgadas · Carretera: × 0,665 = cm · Gravel: × 0,66 · Urbana: × 0,685</code>
<p>Ejemplo: con 82 cm de entrepierna, una MTB de 82 × 0,226 = 18,5 pulgadas (talla M) o una bici de carretera de 82 × 0,665 = <strong>55 cm</strong>.</p>
<h2>Altura del sillín</h2>
<p>Una regla habitual (método LeMond) es colocar el sillín a 0,883 × la entrepierna, medido desde el centro del eje de los pedales hasta la parte de arriba del sillín. Con la pierna estirada y el talón en el pedal, la rodilla debería quedar casi recta.</p>
<h2>Importante</h2>
<p>Las tallas cambian entre marcas y modelos por la geometría de cada cuadro. Usa el resultado como punto de partida y consulta la tabla de tallas del fabricante. Si estás entre dos tallas, la pequeña suele ser más manejable y la grande, más estable; lo mejor es probarlas.</p>
""",
        "faq": [
            ("¿Qué talla de bici necesito si mido 1,75 m?", "Normalmente una M: unas 17-18,5 pulgadas en montaña o 54-56 cm en carretera, según tu entrepierna."),
            ("¿Cómo mido la entrepierna?", "Descalzo y de espaldas a la pared, pon un libro entre las piernas, súbelo hasta notar presión y mide desde el suelo hasta el borde superior del libro."),
            ("¿Por qué las MTB se miden en pulgadas?", "Por tradición: las bicis de montaña dan la longitud del tubo del sillín en pulgadas y las de carretera, en centímetros. Hoy muchas marcas usan directamente S, M, L…"),
        ],
        "relacionadas": ["talla-ropa", "cm-pulgadas", "calorias-quemadas", "velocidad-media"],
    },
    {
        "slug": "signo-zodiaco-por-fecha",
        "titulo": "Qué signo del zodiaco soy según mi fecha de nacimiento",
        "titulo_seo": "¿Qué signo soy? Calcula tu signo del zodiaco por tu fecha de nacimiento",
        "categoria": "dia-a-dia",
        "descripcion": "Descubre tu signo del zodiaco a partir de tu fecha de nacimiento, con su elemento, su modalidad y las fechas que abarca.",
        "palabras": ["que signo soy", "signo del zodiaco", "horoscopo", "signo por fecha de nacimiento", "zodiaco", "elemento", "fechas de los signos"],
        "intro": "Elige tu fecha de nacimiento y te decimos tu signo del zodiaco occidental.",
        "campos": [
            {"id": "f", "etiqueta": "Fecha de nacimiento", "tipo": "fecha", "valor": "1995-07-25"},
        ],
        "calculo": r"""
var p = String(v.f).split("-");
if (p.length !== 3) return "Elige una fecha de nacimiento.";
var m = parseInt(p[1], 10), d = parseInt(p[2], 10);
if (!(m >= 1 && m <= 12 && d >= 1 && d <= 31)) return "Elige una fecha válida.";
var S = [
  [120, "Acuario", "♒", "Aire", "Fija", "20 de enero – 18 de febrero"],
  [219, "Piscis", "♓", "Agua", "Mutable", "19 de febrero – 20 de marzo"],
  [321, "Aries", "♈", "Fuego", "Cardinal", "21 de marzo – 19 de abril"],
  [420, "Tauro", "♉", "Tierra", "Fija", "20 de abril – 20 de mayo"],
  [521, "Géminis", "♊", "Aire", "Mutable", "21 de mayo – 20 de junio"],
  [621, "Cáncer", "♋", "Agua", "Cardinal", "21 de junio – 22 de julio"],
  [723, "Leo", "♌", "Fuego", "Fija", "23 de julio – 22 de agosto"],
  [823, "Virgo", "♍", "Tierra", "Mutable", "23 de agosto – 22 de septiembre"],
  [923, "Libra", "♎", "Aire", "Cardinal", "23 de septiembre – 22 de octubre"],
  [1023, "Escorpio", "♏", "Agua", "Fija", "23 de octubre – 21 de noviembre"],
  [1122, "Sagitario", "♐", "Fuego", "Mutable", "22 de noviembre – 21 de diciembre"],
  [1222, "Capricornio", "♑", "Tierra", "Cardinal", "22 de diciembre – 19 de enero"],
];
var md = m * 100 + d, s = S[11];
for (var i = 0; i < S.length; i++) if (md >= S[i][0]) s = S[i];
var r = [["Tu signo", s[2] + " " + s[1], "texto"], ["Elemento", s[3], "texto"], ["Modalidad", s[4], "texto"], ["Fechas del signo", s[5], "texto"]];
var cusp = S.some(function (x) { var mm = Math.floor(x[0] / 100), dd = x[0] % 100; return mm === m && Math.abs(dd - d) <= 1; });
if (cusp) r.push(["Ojo", "Naciste en un cambio de signo: según el año y la hora, el Sol pudo estar aún en el signo vecino.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula el signo</h2>
<p>El signo del zodiaco occidental depende solo del día y el mes de nacimiento: indica en qué parte del cielo (en cuál de las doce divisiones de 30° de la eclíptica) estaba el Sol ese día. Las fechas habituales son:</p>
<ul>
<li>Aries: 21 de marzo – 19 de abril · Tauro: 20 de abril – 20 de mayo · Géminis: 21 de mayo – 20 de junio</li>
<li>Cáncer: 21 de junio – 22 de julio · Leo: 23 de julio – 22 de agosto · Virgo: 23 de agosto – 22 de septiembre</li>
<li>Libra: 23 de septiembre – 22 de octubre · Escorpio: 23 de octubre – 21 de noviembre · Sagitario: 22 de noviembre – 21 de diciembre</li>
<li>Capricornio: 22 de diciembre – 19 de enero · Acuario: 20 de enero – 18 de febrero · Piscis: 19 de febrero – 20 de marzo</li>
</ul>
<p>Los signos se agrupan en cuatro <strong>elementos</strong> (fuego, tierra, aire y agua) y tres <strong>modalidades</strong> (cardinal, fija y mutable).</p>
<p>Ejemplo: alguien nacido el 25 de julio es <strong>Leo</strong>, de fuego y modalidad fija.</p>
<p>La astrología es una tradición cultural, no una ciencia: esta calculadora solo te dice qué signo te corresponde por la fecha.</p>
""",
        "faq": [
            ("¿Por qué las fechas cambian un día según la web?", "Porque el momento en que el Sol pasa de un signo a otro varía un poco cada año. Si naciste justo en un cambio, depende del año y de la hora."),
            ("¿Qué es el ascendente?", "El signo que salía por el horizonte en el momento exacto de nacer. Para calcularlo hacen falta la hora y el lugar de nacimiento, no solo la fecha."),
            ("¿Qué signo es el 1 de enero?", "Capricornio, que va del 22 de diciembre al 19 de enero."),
        ],
        "relacionadas": ["edad", "dia-de-la-semana", "dias-de-vida", "cuenta-atras"],
    },
    {
        "slug": "litros-gasolina-por-euros",
        "titulo": "Cuántos litros de gasolina echo con X euros",
        "titulo_seo": "Cuántos litros de gasolina o diésel me dan con X euros y cuántos km recorro",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos litros de gasolina o diésel te dan por un importe y cuántos kilómetros podrás recorrer con ellos según el consumo de tu coche.",
        "palabras": ["litros de gasolina por euros", "cuantos litros son 50 euros", "repostar", "cuantos km con 20 euros", "gasolina", "diesel", "precio litro"],
        "intro": "Escribe cuánto dinero vas a echar, el precio del litro en la gasolinera y el consumo medio de tu coche.",
        "campos": [
            {"id": "eur", "etiqueta": "Dinero que vas a echar", "valor": 50, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "pr", "etiqueta": "Precio del litro", "valor": 1.55, "min": 0.01, "paso": 0.001, "unidad": "€/l"},
            {"id": "cons", "etiqueta": "Consumo medio del coche", "valor": 6.5, "min": 0.1, "paso": 0.1, "unidad": "l/100 km"},
        ],
        "calculo": r"""
if (!(v.eur > 0 && v.pr > 0 && v.cons > 0)) return "Escribe el importe, el precio del litro y el consumo del coche.";
var l = v.eur / v.pr, km = l / v.cons * 100;
return [
  ["Litros que te dan", l, "num"],
  ["Kilómetros que puedes recorrer", Math.round(km), "int"],
  ["Coste por kilómetro", v.pr * v.cons / 100, "eur"],
  ["Coste de 100 km", v.pr * v.cons, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Litros = euros ÷ precio del litro · Kilómetros = litros ÷ consumo × 100</code>
<p>Ejemplo: con 50 € a 1,55 €/l te dan 50 ÷ 1,55 = <strong>32,26 litros</strong>. Si tu coche gasta 6,5 l/100 km, recorrerás 32,26 ÷ 6,5 × 100 ≈ <strong>496 km</strong>. Cada kilómetro te cuesta 1,55 × 6,5 ÷ 100 ≈ 0,10 €.</p>
<p>El consumo real depende de cómo conduzcas: en ciudad, con aire acondicionado o a más de 120 km/h puede subir bastante respecto al que da el fabricante. El consumo medio que marca el ordenador de a bordo suele ser la mejor referencia.</p>
""",
        "faq": [
            ("¿Cuántos litros son 20 euros de gasolina?", "Depende del precio: a 1,55 €/l son unos 12,9 litros; a 1,45 €/l, unos 13,8 litros."),
            ("¿Cómo sé cuánto consume mi coche?", "Llena el depósito, pon a cero el cuentakilómetros parcial y, en el siguiente repostaje, divide los litros que entran entre los km recorridos y multiplica por 100."),
            ("¿Dónde veo el precio de la gasolina?", "En el surtidor o en el Geoportal de gasolineras del Ministerio para la Transición Ecológica, que publica los precios de todas las estaciones de España."),
        ],
        "relacionadas": ["consumo-combustible", "coste-viaje-coche", "autonomia-coche-deposito", "consumo-l100km-a-kml"],
    },
    {
        "slug": "autonomia-coche-deposito",
        "titulo": "Cuántos kilómetros puedo hacer con el depósito o la reserva",
        "titulo_seo": "Autonomía del coche: cuántos km puedo hacer con lo que queda en el depósito o en reserva",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos kilómetros puedes recorrer con el combustible que te queda, con la reserva o con el depósito lleno, y cuánto cuesta llenarlo.",
        "palabras": ["autonomia coche", "cuantos km con la reserva", "km con el deposito lleno", "deposito", "reserva gasolina", "cuantos kilometros me quedan", "autonomia deposito"],
        "intro": "Escribe la capacidad del depósito, cuánto te queda (en porcentaje de la aguja) y el consumo medio del coche.",
        "campos": [
            {"id": "cap", "etiqueta": "Capacidad del depósito", "valor": 50, "min": 1, "paso": 1, "unidad": "litros"},
            {"id": "pct", "etiqueta": "Lo que queda en el depósito", "valor": 25, "min": 0, "max": 100, "paso": 1, "unidad": "%"},
            {"id": "res", "etiqueta": "Litros de la reserva (mira el manual)", "valor": 7, "min": 0, "paso": "any", "unidad": "litros"},
            {"id": "cons", "etiqueta": "Consumo medio del coche", "valor": 6.5, "min": 0.1, "paso": 0.1, "unidad": "l/100 km"},
            {"id": "pr", "etiqueta": "Precio del litro", "valor": 1.55, "min": 0, "paso": 0.001, "unidad": "€/l"},
        ],
        "calculo": r"""
if (!(v.cap > 0 && v.cons > 0)) return "Escribe la capacidad del depósito y el consumo del coche.";
if (!(v.pct >= 0 && v.pct <= 100)) return "Lo que queda tiene que estar entre 0 y 100 %.";
var l = v.cap * v.pct / 100, km = l / v.cons * 100;
var r = [
  ["Kilómetros que puedes hacer con lo que queda", Math.round(km), "int"],
  ["Con un margen de seguridad del 15 %", Math.round(km * 0.85), "int"],
  ["Litros que quedan", l, "num"],
  ["Kilómetros con la reserva", v.res > 0 ? Math.round(v.res / v.cons * 100) : "—", v.res > 0 ? "int" : "texto"],
  ["Kilómetros con el depósito lleno", Math.round(v.cap / v.cons * 100), "int"],
];
if (v.pr > 0) r.push(["Coste de llenar el depósito", (v.cap - l) * v.pr, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">Litros que quedan = capacidad × % ÷ 100 · Km = litros ÷ consumo × 100</code>
<p>Ejemplo: en un depósito de 50 litros con la aguja a un cuarto (25 %) quedan 12,5 litros. Con un consumo de 6,5 l/100 km, dan para unos <strong>192 km</strong>. Llenarlo a 1,55 €/l cuesta 37,5 × 1,55 ≈ 58,13 €.</p>
<h2>La reserva</h2>
<p>La luz de reserva se enciende cuando quedan unos litros, normalmente entre 5 y 10 según el coche (lo pone el manual). Con 7 litros y 6,5 l/100 km, la reserva da para unos 108 km, pero no conviene apurarla: la aguja no es exacta y en pendientes o con tráfico el consumo sube.</p>
<p>Por eso mostramos también la autonomía con un 15 % de margen. Y en los diésel, quedarse sin combustible puede obligar a purgar el circuito.</p>
""",
        "faq": [
            ("¿Cuántos km puedo hacer en reserva?", "En la mayoría de coches, entre 50 y 100 km, según los litros de la reserva y el consumo. Calcúlalo con los datos de tu manual, pero no lo apures."),
            ("¿Es malo circular en reserva?", "No pasa nada por hacerlo de vez en cuando, pero quedarse sin combustible puede dañar la bomba y, en un diésel, meter aire en el circuito."),
            ("¿Es fiable el ordenador de a bordo?", "La autonomía que muestra se basa en el consumo de los últimos kilómetros, así que cambia mucho entre ciudad y autovía. Es una buena guía, pero no exacta."),
        ],
        "relacionadas": ["litros-gasolina-por-euros", "consumo-combustible", "coste-viaje-coche", "capacidad-deposito-litros"],
    },
    {
        "slug": "metros-tela-cortinas",
        "titulo": "Cuántos metros de tela necesito para unas cortinas",
        "titulo_seo": "Calcular los metros de tela para cortinas según la ventana y el fruncido",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos metros de tela necesitas para unas cortinas según el ancho de la barra, la altura, el fruncido, los paños y el ancho de la tela.",
        "palabras": ["metros de tela cortinas", "cuanta tela para cortinas", "fruncido cortinas", "medir cortinas", "tela de altura", "confeccion cortinas", "visillos"],
        "intro": "Mide el ancho de la barra o riel y la altura desde la barra hasta donde quieres que llegue la cortina. Elige el fruncido, el número de paños y el ancho de la tela.",
        "campos": [
            {"id": "an", "etiqueta": "Ancho de la barra o riel", "valor": 200, "min": 10, "paso": 1, "unidad": "cm"},
            {"id": "al", "etiqueta": "Altura de la cortina terminada", "valor": 250, "min": 10, "paso": 1, "unidad": "cm"},
            {"id": "fr", "etiqueta": "Fruncido", "tipo": "opciones", "valor": "2", "opciones": [("1.5", "Suave (× 1,5): ollaos, ondas"), ("2", "Normal (× 2): fruncido clásico"), ("2.5", "Denso (× 2,5): visillos, tablas"), ("3", "Muy denso (× 3): telas muy finas")]},
            {"id": "pa", "etiqueta": "Número de paños", "tipo": "opciones", "valor": "2", "opciones": [("1", "Un paño"), ("2", "Dos paños (se abre por el centro)")]},
            {"id": "tela", "etiqueta": "Ancho de la tela", "valor": 140, "min": 50, "paso": 1, "unidad": "cm"},
        ],
        "calculo": r"""
if (!(v.an > 0 && v.al > 0 && v.tela > 0)) return "Escribe el ancho de la barra, la altura de la cortina y el ancho de la tela.";
var pa = parseInt(v.pa, 10), fr = parseFloat(v.fr);
var corte = v.al + 25;
var anchoPano = v.an * fr / pa + 10;
var anchoTotal = anchoPano * pa;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
var r;
if (v.tela >= corte) {
  r = [["Metros de tela", f(Math.ceil(anchoTotal) / 100) + " m", "texto"],
       ["Cómo cortarla", "La tela es más ancha que la altura: se usa a lo alto (tela de altura), sin costuras", "texto"]];
} else {
  var anchos = Math.ceil(anchoPano / v.tela) * pa;
  r = [["Metros de tela", f(anchos * corte / 100) + " m", "texto"],
       ["Cómo cortarla", anchos + " anchos de tela de " + f(corte) + " cm (" + anchos / pa + " por paño, unidos con costura)", "texto"]];
}
r.push(["Ancho de tela necesario (con fruncido y dobladillos)", f(anchoTotal) + " cm", "texto"]);
r.push(["Largo de corte (altura + 25 cm de bajo y cabecera)", f(corte) + " cm", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<ol>
<li><strong>Ancho</strong>: ancho de la barra × fruncido, más 10 cm por paño para los dobladillos de los lados.</li>
<li><strong>Largo de corte</strong>: altura terminada + 25 cm (unos 15 cm de bajo y 10 cm de cabecera).</li>
<li>Si la tela es más ancha que el largo de corte (las «telas de altura» de 280 o 300 cm), se coloca a lo alto y basta con comprar el ancho necesario. Si no, se cortan tantos anchos de tela como hagan falta para cada paño y se cosen entre sí.</li>
</ol>
<h2>Ejemplo</h2>
<p>Barra de 200 cm, 250 cm de altura, fruncido normal (× 2) y dos paños. Cada paño necesita 200 × 2 ÷ 2 + 10 = 210 cm de ancho y el largo de corte es 275 cm.</p>
<ul>
<li>Con tela de 140 cm: 2 anchos por paño, 4 anchos de 2,75 m = <strong>11 m</strong>.</li>
<li>Con tela de altura de 280 cm: se usa a lo alto y bastan <strong>4,20 m</strong>.</li>
</ul>
<p>Si la tela tiene un dibujo que se repite, compra un poco más (un repetido por cada ancho) para que coincida al coser.</p>
""",
        "faq": [
            ("¿Cuánto fruncido necesita una cortina?", "Lo habitual es el doble del ancho de la barra. Para cortinas de ollaos u ondas basta con 1,5 veces, y para visillos finos se usa 2,5 o 3 veces."),
            ("¿Cuánto más ancha que la ventana tiene que ser la barra?", "Se suele dejar entre 15 y 20 cm por cada lado, para que la cortina abierta no tape el cristal."),
            ("¿Qué es una tela de altura?", "Una tela de 280 o 300 cm de ancho que se coloca girada, de modo que su ancho es la altura de la cortina. Así no hace falta coser varios anchos."),
        ],
        "relacionadas": ["rollos-papel-pintado", "metros-cuadrados-habitacion", "litros-pintura", "cm-pulgadas"],
    },
    {
        "slug": "grava-arena-m3-toneladas",
        "titulo": "Cuánta grava, arena o tierra necesito (m³ y toneladas)",
        "titulo_seo": "Calcular cuánta grava, arena, tierra o zahorra necesito en m³, toneladas y sacos",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los metros cúbicos y las toneladas de grava, arena, tierra vegetal o zahorra que necesitas para una superficie y un espesor, y cuántos sacos son.",
        "palabras": ["cuanta grava necesito", "m3 a toneladas grava", "arena m3", "tierra vegetal m3", "zahorra", "gravilla jardin", "big bag", "sacos de arena"],
        "intro": "Escribe el largo y el ancho de la zona, el espesor de la capa y el material. Te damos el volumen, el peso y los sacos.",
        "campos": [
            {"id": "la", "etiqueta": "Largo", "valor": 5, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "an", "etiqueta": "Ancho", "valor": 3, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "es", "etiqueta": "Espesor de la capa", "valor": 5, "min": 0, "paso": "any", "unidad": "cm"},
            {"id": "mat", "etiqueta": "Material", "tipo": "opciones", "valor": "1.6", "opciones": [("1.6", "Grava (1,6 t/m³)"), ("1.5", "Gravilla decorativa (1,5 t/m³)"), ("1.7", "Canto rodado (1,7 t/m³)"), ("1.55", "Arena seca (1,55 t/m³)"), ("1.9", "Arena húmeda (1,9 t/m³)"), ("1.3", "Tierra vegetal (1,3 t/m³)"), ("2", "Zahorra (2 t/m³)")]},
            {"id": "mar", "etiqueta": "Margen extra (compactación y pérdidas)", "valor": 10, "min": 0, "max": 100, "paso": 1, "unidad": "%"},
            {"id": "saco", "etiqueta": "Peso de cada saco", "valor": 25, "min": 1, "paso": "any", "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.la > 0 && v.an > 0 && v.es > 0)) return "Escribe el largo, el ancho y el espesor.";
var d = parseFloat(v.mat), area = v.la * v.an;
var m3 = area * v.es / 100 * (1 + (v.mar || 0) / 100), t = m3 * d;
var f = function (x) { return x.toLocaleString("es-ES", { maximumFractionDigits: 2 }); };
return [
  ["Volumen", f(m3) + " m³", "texto"],
  ["Peso", f(t) + " toneladas (" + Math.round(t * 1000).toLocaleString("es-ES") + " kg)", "texto"],
  ["Sacos de " + f(v.saco) + " kg", Math.ceil(t * 1000 / v.saco), "int"],
  ["Big bags de 1 m³", Math.ceil(m3 - 1e-9), "int"],
  ["Superficie", f(area) + " m²", "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">m³ = largo × ancho × espesor (en m) × (1 + margen) · toneladas = m³ × densidad</code>
<p>Ejemplo: una zona de 5 × 3 m con 5 cm de grava son 15 × 0,05 = 0,75 m³. Con un 10 % de margen, 0,825 m³. A 1,6 t/m³ pesan <strong>1,32 toneladas</strong>, unos 53 sacos de 25 kg o un big bag.</p>
<h2>Densidades aproximadas</h2>
<p>Son densidades aparentes (material suelto, con huecos), que es lo que se compra: grava 1,5–1,7 t/m³, arena seca 1,5–1,6, arena húmeda 1,8–2, tierra vegetal 1,2–1,4 y zahorra 1,9–2,2. Cada proveedor puede dar un valor algo distinto, así que si te lo indica, usa el suyo.</p>
<h2>Espesores habituales</h2>
<ul>
<li>Grava o gravilla decorativa en jardín: 4–6 cm (sobre malla antihierbas).</li>
<li>Caminos de grava: 8–10 cm.</li>
<li>Base de zahorra para soleras o accesos: 15–20 cm, compactada.</li>
<li>Tierra vegetal para césped: 10–15 cm.</li>
</ul>
""",
        "faq": [
            ("¿Cuántas toneladas tiene un metro cúbico de grava?", "Alrededor de 1,6 toneladas, aunque varía entre 1,5 y 1,7 según el tamaño de la piedra y la humedad."),
            ("¿Cuánto pesa un big bag de arena?", "Un big bag de 1 m³ lleno de arena pesa entre 1,5 y 1,6 toneladas. Muchos se venden por peso (1.000 o 1.500 kg), no por volumen."),
            ("¿Por qué añadir un margen?", "Porque al compactar el material ocupa menos y siempre se pierde algo al extenderlo. Un 10 % suele bastar; para zahorra compactada, hasta un 20–25 %."),
        ],
        "relacionadas": ["metros-cubicos-hormigon", "metros-cuadrados-habitacion", "densidad-masa-volumen", "ladrillos-metro-cuadrado"],
    },
    {
        "slug": "edad-en-otros-planetas",
        "titulo": "Qué edad tendría en otros planetas",
        "titulo_seo": "¿Cuántos años tendría en Marte, Júpiter y otros planetas? Calculadora de edad planetaria",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula qué edad tendrías en Mercurio, Venus, Marte, Júpiter, Saturno, Urano y Neptuno según tu fecha de nacimiento, y cuándo es tu próximo cumpleaños allí.",
        "palabras": ["edad en otros planetas", "edad en marte", "cuantos años tendria en jupiter", "año en marte", "edad planetaria", "sistema solar", "años en mercurio"],
        "intro": "Elige tu fecha de nacimiento y descubre cuántos años tendrías si contaras las vueltas al Sol de otros planetas.",
        "campos": [
            {"id": "f", "etiqueta": "Fecha de nacimiento", "tipo": "fecha", "valor": "1990-05-15"},
        ],
        "calculo": r"""
var p = String(v.f).split("-");
if (p.length !== 3) return "Elige tu fecha de nacimiento.";
var nac = Date.UTC(+p[0], +p[1] - 1, +p[2]), h = new Date(), hoy = Date.UTC(h.getFullYear(), h.getMonth(), h.getDate());
var dias = Math.round((hoy - nac) / 86400000);
if (!(dias >= 0)) return "La fecha de nacimiento no puede ser futura.";
var P = [["Mercurio", 87.969], ["Venus", 224.701], ["Tierra", 365.2425], ["Marte", 686.98], ["Júpiter", 4332.59], ["Saturno", 10759.22], ["Urano", 30688.5], ["Neptuno", 60182]];
var fd = function (ms) { var d = new Date(ms); return d.getUTCDate() + "/" + (d.getUTCMonth() + 1) + "/" + d.getUTCFullYear(); };
var r = [];
P.forEach(function (x) {
  var edad = dias / x[1], prox = nac + Math.ceil((dias + 1e-9) / x[1]) * x[1] * 86400000;
  var txt = edad.toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " años";
  if (x[0] === "Tierra") {
    var y = h.getFullYear(), c = Date.UTC(y, +p[1] - 1, +p[2]);
    if (c < hoy) c = Date.UTC(y + 1, +p[1] - 1, +p[2]);
    txt += c === hoy ? " · ¡hoy es tu cumpleaños!" : " · próximo cumpleaños: " + fd(c);
  } else if (x[1] < 40000) txt += " · próximo cumpleaños: " + fd(prox);
  r.push(["En " + x[0], txt, "texto"]);
});
r.push(["Días que has vivido", dias, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un año es el tiempo que tarda un planeta en dar una vuelta completa al Sol. Se cuentan los días que has vivido y se dividen entre la duración del año de cada planeta, en días terrestres:</p>
<code class="formula">Edad en un planeta = días vividos ÷ días que dura su año</code>
<ul>
<li>Mercurio: 88 días · Venus: 224,7 días · Tierra: 365,25 días · Marte: 687 días</li>
<li>Júpiter: 11,86 años terrestres · Saturno: 29,46 · Urano: 84 · Neptuno: 164,8</li>
</ul>
<p>Ejemplo: alguien con 30 años terrestres (10.957 días) tendría 10.957 ÷ 687 ≈ <strong>15,9 años en Marte</strong>, unos 124,6 en Mercurio y solo 2,5 en Júpiter.</p>
<p>Los periodos orbitales son los publicados por la NASA. La «edad» es solo una forma curiosa de contar: en los planetas gigantes no se podría vivir.</p>
""",
        "faq": [
            ("¿Cuánto dura un año en Marte?", "687 días terrestres, casi el doble que en la Tierra. Un día marciano dura 24 horas y 37 minutos."),
            ("¿En qué planeta sería más mayor?", "En Mercurio, porque da la vuelta al Sol en solo 88 días: tendrías algo más de cuatro veces tu edad."),
            ("¿Y en Plutón?", "Plutón es un planeta enano y tarda 248 años en dar una vuelta: nadie ha cumplido aún un año plutoniano."),
        ],
        "relacionadas": ["edad", "dias-de-vida", "signo-zodiaco-por-fecha", "edad-en-el-ano"],
    },
    {
        "slug": "coste-cocinar-induccion-gas",
        "titulo": "Cuánto cuesta cocinar: inducción, vitrocerámica o gas",
        "titulo_seo": "Coste de cocinar con inducción, vitrocerámica, gas natural o butano: comparativa",
        "categoria": "dia-a-dia",
        "descripcion": "Compara cuánto cuesta cocinar al día, al mes y al año con placa de inducción, vitrocerámica, gas natural o bombona de butano.",
        "palabras": ["induccion o gas", "coste cocinar induccion", "vitroceramica o induccion", "cuanto gasta una placa de induccion", "cocina de gas o electrica", "consumo vitroceramica", "butano"],
        "intro": "Escribe cuánto cocinas al día y tus precios de luz y gas. Pon los precios de tu factura para que la comparación sea real.",
        "campos": [
            {"id": "min", "etiqueta": "Tiempo de cocina al día", "valor": 60, "min": 0, "paso": "any", "unidad": "min"},
            {"id": "kw", "etiqueta": "Potencia media del fuego, como en una placa de inducción", "valor": 1.5, "min": 0, "paso": "any", "unidad": "kW"},
            {"id": "luz", "etiqueta": "Precio de la luz", "valor": 0.15, "min": 0, "paso": "any", "unidad": "€/kWh"},
            {"id": "gas", "etiqueta": "Precio del gas natural", "valor": 0.07, "min": 0, "paso": "any", "unidad": "€/kWh"},
            {"id": "bomb", "etiqueta": "Precio de la bombona de butano de 12,5 kg", "valor": 16, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var min = Number(v.min), kw = Number(v.kw);
if (!(min > 0 && kw > 0)) return "Escribe el tiempo de cocina y la potencia, mayores que 0.";
if (!(v.luz >= 0 && v.gas >= 0 && v.bomb >= 0)) return "Los precios no pueden ser negativos.";
var util = kw * min / 60 * 0.85;
var o = [
  ["Inducción", util / 0.85 * v.luz],
  ["Vitrocerámica", util / 0.70 * v.luz],
  ["Gas natural", util / 0.40 * v.gas],
  ["Butano", util / 0.40 / (12.5 * 13.7) * v.bomb],
];
var mejor = o.reduce(function (a, b) { return b[1] < a[1] ? b : a; });
var r = [["La más barata con tus precios", mejor[0], "texto"]];
o.forEach(function (x) { r.push([x[0] + ": al mes", x[1] * 30.4, "eur"]); });
o.forEach(function (x) { r.push([x[0] + ": al año", x[1] * 365, "eur"]); });
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Lo que importa es el calor que llega a la olla, y cada sistema pierde una parte distinta por el camino. Tomamos rendimientos típicos:</p>
<ul>
<li><strong>Inducción</strong>: alrededor del 85 %. Calienta directamente el fondo del recipiente.</li>
<li><strong>Vitrocerámica</strong> (radiante): alrededor del 70 %. Primero calienta el cristal.</li>
<li><strong>Gas</strong> (natural o butano): alrededor del 40 %. Mucho calor se escapa por los lados de la olla.</li>
</ul>
<code class="formula">Coste = calor útil ÷ rendimiento × precio de la energía</code>
<p>El calor útil sale del tiempo de cocina y de la potencia media de una placa de inducción. Para el butano, una bombona de 12,5 kg tiene unos 171 kWh de energía (13,7 kWh por kilo).</p>
<h2>Ejemplo</h2>
<p>Una hora al día a 1,5 kW de media son 1,28 kWh útiles. Con inducción gastas 1,5 kWh de luz (0,23 € al día a 0,15 €/kWh); con vitrocerámica, 1,82 kWh (0,27 €); con gas natural, 3,19 kWh de gas (0,22 € a 0,07 €/kWh), y con butano, unos 0,30 € a 16 € la bombona.</p>
<p>Los rendimientos reales cambian con el tamaño de la olla, la tapa y el aparato, y la comparación no incluye el término fijo de la factura de gas: si solo usas el gas para cocinar, ese fijo suele hacer que la inducción salga más barata.</p>
""",
        "faq": [
            ("¿Qué gasta más, la inducción o la vitrocerámica?", "La vitrocerámica: para el mismo plato necesita alrededor de un 20 % más de electricidad, porque pierde más calor."),
            ("¿Es más barato cocinar con gas?", "Por kWh el gas es más barato que la luz, pero se aprovecha mucho peor. Con precios habituales quedan bastante parecidos; la diferencia la marcan tus tarifas y el término fijo del gas."),
            ("¿Cuánto gasta una placa de inducción al mes?", "Cocinando una hora al día a potencia media, unos 45 kWh al mes: unos 7 € con la luz a 0,15 €/kWh."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "precio-hora-luz", "duracion-bombona-butano", "coste-lavadora-por-lavado"],
    },
    {
        "slug": "talla-sujetador",
        "titulo": "Calculadora de talla de sujetador",
        "titulo_seo": "Calcular la talla de sujetador: contorno y copa (talla española, europea y UK)",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula tu talla de sujetador con las medidas del contorno de bajo pecho y de pecho: talla española, europea y británica con su copa.",
        "palabras": ["talla sujetador", "calcular talla sujetador", "copa sujetador", "contorno bajo pecho", "talla 85b", "talla europea sujetador", "medir talla de sujetador"],
        "intro": "Mide con una cinta métrica, sin apretar y con un sujetador sin relleno: el contorno justo por debajo del pecho y el contorno por la parte más saliente del pecho.",
        "campos": [
            {"id": "bajo", "etiqueta": "Contorno de bajo pecho", "valor": 72, "min": 50, "max": 150, "paso": "any", "unidad": "cm"},
            {"id": "pecho", "etiqueta": "Contorno de pecho", "valor": 88, "min": 50, "max": 180, "paso": "any", "unidad": "cm"},
        ],
        "calculo": r"""
var b = Number(v.bajo), p = Number(v.pecho);
if (!(b >= 55 && b <= 140)) return "El contorno de bajo pecho tiene que estar entre 55 y 140 cm.";
if (!(p > b)) return "El contorno de pecho tiene que ser mayor que el de bajo pecho.";
var eu = Math.round(b / 5) * 5, d = p - b;
var copas = ["AA", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K"];
var i = Math.floor((d - 10) / 2);
if (d < 10) return "La diferencia entre pecho y bajo pecho es de menos de 10 cm: vuelve a medir. Si es correcta, prueba la copa AA o un top sin copa.";
if (i >= copas.length) return "La diferencia es de más de 32 cm: busca tallas especiales y prueba en tienda con asesoramiento.";
var c = copas[i];
var ukc = { E: "DD", F: "E", G: "F", H: "FF", I: "G", J: "GG", K: "H" }[c] || c;
var uk = 32 + (eu - 70) / 5 * 2;
return [
  ["Talla española", (eu + 15) + c, "texto"],
  ["Talla europea (EU)", eu + c, "texto"],
  ["Talla británica (UK)", uk + ukc, "texto"],
  ["Diferencia pecho − bajo pecho", d.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " cm (copa " + c + ")", "texto"],
  ["Tallas hermanas (misma capacidad de copa)", i > 0 && copas[i + 1] ? (eu + 10) + copas[i + 1] + " y " + (eu + 20) + copas[i - 1] + " en talla española" : "—", "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula la talla</h2>
<p>La talla de sujetador tiene dos partes: el <strong>contorno</strong> (el número) y la <strong>copa</strong> (la letra).</p>
<ul>
<li><strong>Contorno</strong>: la medida de bajo pecho redondeada a múltiplos de 5. Esa es la talla europea (70, 75, 80…). La talla española y la francesa suman 15: una europea 70 es una 85 española.</li>
<li><strong>Copa</strong>: depende de la diferencia entre el pecho y el bajo pecho. Según la norma europea, de 12 a 14 cm es una A, y cada 2 cm más sube una letra: B de 14 a 16, C de 16 a 18, D de 18 a 20, E de 20 a 22…</li>
</ul>
<h2>Ejemplo</h2>
<p>Bajo pecho 72 cm y pecho 88 cm: el contorno es 70 (europea) u <strong>85 en talla española</strong>. La diferencia es de 16 cm, copa <strong>C</strong>. Talla 85C española, 70C europea o 32C británica.</p>
<h2>Las tallas hermanas</h2>
<p>Si bajas un contorno y subes una copa (o al revés), la capacidad de la copa es la misma. Si el sujetador te queda bien de copa pero suelto de contorno, prueba la talla hermana con un contorno menos y una copa más.</p>
<p>Cada marca talla un poco distinto, así que tómalo como punto de partida y pruébatelo siempre.</p>
""",
        "faq": [
            ("¿Cómo me mido el contorno de bajo pecho?", "Rodea el torso justo por debajo del pecho, con la cinta horizontal y ajustada pero sin apretar, después de soltar el aire."),
            ("¿Qué diferencia hay entre la talla española y la europea?", "Solo el número del contorno: la española suma 15 a la europea. Las copas son las mismas."),
            ("¿Por qué las copas británicas son diferentes?", "A partir de la D, el Reino Unido usa DD, E, F, FF, G… en lugar de E, F, G, H. Una E europea es una DD británica."),
        ],
        "relacionadas": ["talla-ropa", "talla-zapatos", "talla-anillo", "cm-pulgadas"],
    },
{
        "slug": "porcentaje-de-pendiente-tejado",
        "titulo": "Pendiente de un tejado y longitud del faldón",
        "titulo_seo": "Calcular la pendiente de un tejado en % y grados y la longitud del faldón",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la pendiente de un tejado en porcentaje y en grados, la longitud real del faldón y su superficie a partir de la altura y la distancia horizontal.",
        "palabras": ["pendiente tejado", "inclinacion tejado", "pendiente cubierta porcentaje", "grados tejado", "longitud faldon", "calcular pendiente tejado", "superficie tejado inclinado"],
        "intro": "Mide la distancia horizontal del faldón (desde el borde del alero hasta la vertical de la cumbrera) y la altura que sube en ese tramo. Si quieres la superficie, añade el ancho del faldón.",
        "campos": [
            {"id": "l", "etiqueta": "Distancia horizontal del faldón (de alero a cumbrera)", "valor": 4, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "h", "etiqueta": "Altura que sube el tejado en ese tramo", "valor": 1.2, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho del faldón (largo de la fachada), opcional", "valor": 10, "min": 0, "paso": "any", "unidad": "m"},
        ],
        "calculo": r"""
var l = Number(v.l), h = Number(v.h), a = Number(v.a) || 0;
if (!(l > 0)) return "Escribe la distancia horizontal, mayor que 0.";
if (!(h >= 0)) return "La altura no puede ser negativa.";
var p = h / l * 100, g = Math.atan(h / l) * 180 / Math.PI, f = Math.sqrt(h * h + l * l);
var r = [
  ["Pendiente", p, "pct"],
  ["Inclinación", g.toLocaleString("es-ES", { maximumFractionDigits: 2 }) + "°", "texto"],
  ["Longitud real del faldón", f.toLocaleString("es-ES", { maximumFractionDigits: 3 }) + " m", "texto"],
  ["Factor de inclinación (faldón ÷ horizontal)", f / l, "num"],
];
if (a > 0) {
  r.push(["Superficie del faldón", (f * a).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m²", "texto"]);
  r.push(["Superficie en planta (sin inclinación)", (l * a).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " m²", "texto"]);
}
var tipo = p < 5 ? "Prácticamente plano: cubierta plana, que necesita impermeabilización" : p < 20 ? "Pendiente baja: habitual en chapa, panel sándwich o placas onduladas" : p <= 60 ? "Pendiente media: la habitual en tejados de teja" : "Pendiente muy fuerte: típica de pizarra o zonas de mucha nieve";
r.push(["Tipo de tejado", tipo, "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la pendiente de un tejado</h2>
<p>El faldón de un tejado forma un triángulo rectángulo: la distancia horizontal es un cateto, la altura que sube es el otro y el propio faldón es la hipotenusa.</p>
<code class="formula">Pendiente (%) = altura ÷ distancia horizontal × 100</code>
<code class="formula">Ángulo = arctan(altura ÷ distancia horizontal)</code>
<code class="formula">Faldón = √(altura² + distancia horizontal²)</code>
<p>La superficie que hay que cubrir (tejas, aislante, impermeabilizante) es la longitud del faldón por su ancho, no la superficie en planta. El <strong>factor de inclinación</strong> te dice cuánto más grande es: multiplica los m² en planta por ese factor.</p>
<h2>Ejemplo</h2>
<p>Un faldón de 4 m en horizontal que sube 1,2 m tiene una pendiente de 1,2 ÷ 4 = <strong>30 %</strong>, unos <strong>16,7°</strong>. El faldón mide √(1,2² + 4²) = 4,18 m. Con 10 m de fachada, hay que cubrir 41,8 m², frente a 40 m² en planta.</p>
<p>Las tejas cerámicas suelen pedir pendientes de alrededor del 30 % o más, y la chapa o el panel sándwich admiten menos. La pendiente mínima exacta depende del material, del fabricante y de la zona; en España la regula el Código Técnico de la Edificación (DB HS 1). Consúltalo con un profesional antes de obrar.</p>
""",
        "faq": [
            ("¿Un 100 % de pendiente son 90 grados?", "No: un 100 % es una subida igual al avance horizontal, es decir, 45°. Los 90° serían una pared vertical (pendiente infinita)."),
            ("¿Cómo mido la altura de mi tejado?", "Lo más fácil es medir en el desván la distancia vertical desde el nivel del alero hasta la cumbrera, o medir el faldón inclinado y la horizontal y despejar la altura."),
            ("¿Para qué sirve la longitud del faldón?", "Para saber cuántas filas de tejas o cuánta chapa necesitas y para calcular la superficie real de la cubierta, que siempre es mayor que la de la planta."),
        ],
        "relacionadas": ["pendiente-porcentaje-grados", "resolver-triangulo", "metros-cuadrados-habitacion", "ladrillos-metro-cuadrado"],
    },
    {
        "slug": "letra-dni",
        "titulo": "Calcular la letra del DNI y del NIE",
        "titulo_seo": "Calcular la letra del DNI o NIE y comprobar si es correcta",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la letra de un DNI o NIE a partir de su número con el algoritmo oficial del módulo 23, o comprueba si un DNI completo es correcto.",
        "palabras": ["letra dni", "calcular letra dni", "letra nie", "comprobar dni", "validar dni", "nif letra", "algoritmo dni"],
        "intro": "Escribe los 8 números del DNI, o el NIE con su letra inicial (X, Y o Z) y sus 7 números. Si escribes también la letra final, te decimos si es correcta.",
        "campos": [
            {"id": "d", "etiqueta": "Número de DNI o NIE", "tipo": "texto", "valor": "12345678", "ejemplo": "Por ejemplo: 12345678, X1234567 o 12345678Z"},
        ],
        "calculo": r"""
var s = String(v.d).toUpperCase().replace(/[\s.\-]/g, "");
if (!s) return "Escribe el número del DNI o del NIE.";
var m = s.match(/^([XYZ]?)(\d{1,8})([A-Z]?)$/);
if (!m) return "Escribe solo números, con una X, Y o Z delante si es un NIE y, si quieres, la letra al final.";
var ini = m[1], num = m[2], fin = m[3];
if (ini && num.length > 7) return "Un NIE tiene una letra (X, Y o Z) y 7 números.";
var tabla = "TRWAGMYFPDXBNJZSQVHLCKE";
var completo = ini ? ini + ("0000000" + num).slice(-7) : ("00000000" + num).slice(-8);
var n = Number(ini ? "XYZ".indexOf(ini) + completo.slice(1) : completo);
var letra = tabla[n % 23];
var r = [
  ["Letra", letra, "texto"],
  [ini ? "NIE completo" : "DNI completo", completo + letra, "texto"],
  ["Resto de la división entre 23", n % 23, "int"],
];
if (fin) r.push(["¿La letra que has escrito es correcta?", fin === letra ? "Sí, " + fin + " es la letra correcta" : "No: la letra correcta es " + letra + ", no " + fin, "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula la letra del DNI</h2>
<p>La letra del DNI es un dígito de control: sirve para detectar errores al copiar el número. Se obtiene dividiendo el número entre 23 y mirando el resto en esta tabla, publicada por el Ministerio del Interior:</p>
<table>
<tr><th>Resto</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>11</td></tr>
<tr><th>Letra</th><td>T</td><td>R</td><td>W</td><td>A</td><td>G</td><td>M</td><td>Y</td><td>F</td><td>P</td><td>D</td><td>X</td><td>B</td></tr>
<tr><th>Resto</th><td>12</td><td>13</td><td>14</td><td>15</td><td>16</td><td>17</td><td>18</td><td>19</td><td>20</td><td>21</td><td>22</td><td></td></tr>
<tr><th>Letra</th><td>N</td><td>J</td><td>Z</td><td>S</td><td>Q</td><td>V</td><td>H</td><td>L</td><td>C</td><td>K</td><td>E</td><td></td></tr>
</table>
<p>Las letras I, Ñ, O y U no se usan, para no confundirlas con números o con otras letras.</p>
<h2>Y en el NIE</h2>
<p>En el NIE de los extranjeros, la letra inicial se cambia por un número (X = 0, Y = 1, Z = 2), se pone delante de los 7 números y se hace la misma cuenta.</p>
<h2>Ejemplos</h2>
<p>12345678 ÷ 23 da de resto 14, que corresponde a la <strong>Z</strong>: 12345678Z. Para el NIE X1234567 se calcula con 01234567, que da resto 19: <strong>X1234567L</strong>.</p>
<p>La calculadora solo comprueba que la letra cuadra con el número; no dice si ese documento existe ni a quién pertenece.</p>
""",
        "faq": [
            ("¿Por qué se divide entre 23?", "Porque 23 es el mayor número primo que permite asignar una letra distinta a cada resto con las 23 letras que se usan, y detecta casi todos los errores de una cifra o de dos cifras cambiadas de sitio."),
            ("¿El NIF es lo mismo que el DNI?", "Para las personas españolas, sí: el NIF es el número del DNI con su letra. Las empresas tienen otro formato (antes CIF), con una letra delante."),
            ("¿Qué hago si mi DNI tiene menos de 8 números?", "Rellena con ceros a la izquierda: el 1234567 es el 01234567. La calculadora lo hace por ti."),
        ],
        "relacionadas": ["numero-aleatorio-sorteo", "binario-decimal-hexadecimal", "edad", "division-con-resto"],
    },
    {
        "slug": "contador-de-palabras",
        "titulo": "Contador de palabras y caracteres",
        "titulo_seo": "Contador de palabras, caracteres y tiempo de lectura de un texto",
        "categoria": "dia-a-dia",
        "descripcion": "Pega un texto y cuenta sus palabras, caracteres con y sin espacios, frases y el tiempo que se tarda en leerlo y en decirlo en voz alta.",
        "palabras": ["contador de palabras", "contar palabras", "contador de caracteres", "cuantas palabras tiene un texto", "contar letras", "caracteres sin espacios", "tiempo de lectura texto"],
        "intro": "Pega o escribe el texto. El texto no sale de tu navegador: se cuenta en tu propio ordenador.",
        "campos": [
            {"id": "t", "etiqueta": "Texto", "tipo": "texto", "valor": "Hola, esto es un texto de prueba. Pega aquí el tuyo para contar sus palabras.", "ejemplo": "Pega aquí tu texto"},
        ],
        "calculo": r"""
var s = String(v.t);
if (!s.trim()) return "Pega o escribe un texto.";
var pal = s.split(/\s+/).filter(function (w) { return /[0-9A-Za-zÀ-ÿĀ-žΑ-ωА-я]/.test(w); }).length;
var car = Array.from(s).length;
var sin = Array.from(s.replace(/\s/g, "")).length;
var fr = (s.match(/[.!?…]+(?=\s|$)/g) || []).length;
if (!/[.!?…]\s*$/.test(s.trim())) fr++;
var min = function (x) {
  var t = Math.max(1, Math.round(x * 60));
  return t < 60 ? t + " s" : Math.floor(t / 60) + " min " + (t % 60 ? (t % 60) + " s" : "");
};
return [
  ["Palabras", pal, "int"],
  ["Caracteres (con espacios)", car, "int"],
  ["Caracteres sin espacios", sin, "int"],
  ["Frases", fr, "int"],
  ["Palabras por frase (media)", pal / Math.max(fr, 1), "num"],
  ["Tiempo de lectura (250 palabras/min)", min(pal / 250).trim(), "texto"],
  ["Tiempo leyéndolo en voz alta (140 palabras/min)", min(pal / 140).trim(), "texto"],
];
""",
        "explicacion": """
<h2>Qué cuenta</h2>
<ul>
<li><strong>Palabras</strong>: grupos de letras o números separados por espacios o saltos de línea. Los signos sueltos, como un guion aislado, no cuentan.</li>
<li><strong>Caracteres con espacios</strong>: todas las letras, números, signos y espacios. Es lo que suelen limitar los formularios y algunas redes sociales.</li>
<li><strong>Caracteres sin espacios</strong>: lo mismo, quitando espacios y saltos de línea.</li>
<li><strong>Frases</strong>: tramos que acaban en punto, signo de cierre de exclamación o interrogación, o puntos suspensivos.</li>
</ul>
<h2>Tiempo de lectura</h2>
<code class="formula">Minutos = palabras ÷ velocidad (palabras por minuto)</code>
<p>Un adulto lee en silencio unas 250 palabras por minuto, y en voz alta, en una charla o un discurso, unas 140. Un texto de 1.000 palabras se lee en unos 4 minutos y se tarda unos 7 en decirlo en público.</p>
<h2>Ejemplo</h2>
<p>«Hola, esto es un texto de prueba. Pega aquí el tuyo para contar sus palabras.» tiene 15 palabras, 2 frases y 77 caracteres con espacios.</p>
<p>Una media de más de 25 palabras por frase suele hacer el texto pesado de leer: prueba a partir las frases largas.</p>
""",
        "faq": [
            ("¿Cuántas palabras tiene una página?", "Con letra de 12 puntos e interlineado sencillo, unas 500; con interlineado doble, unas 250. Depende mucho de la letra y de los márgenes."),
            ("¿Los números cuentan como palabras?", "Sí: «2026» o «15 %» cuentan como una palabra, igual que en los procesadores de texto."),
            ("¿Mi texto se envía a algún sitio?", "No. El recuento se hace en tu navegador y el texto no se guarda ni se envía."),
        ],
        "relacionadas": ["tiempo-lectura", "numero-en-letras", "porcentaje", "generador-de-contrasenas"],
    },
    {
        "slug": "generador-de-contrasenas",
        "titulo": "Generador de contraseñas seguras",
        "titulo_seo": "Generador de contraseñas seguras y aleatorias con su fortaleza",
        "categoria": "dia-a-dia",
        "descripcion": "Genera una contraseña aleatoria y segura con la longitud y los tipos de caracteres que elijas, y mira su fortaleza y cuánto se tardaría en romperla.",
        "palabras": ["generador de contraseñas", "contraseña segura", "crear contraseña", "contraseña aleatoria", "generar password", "fortaleza contraseña", "contraseña fuerte"],
        "intro": "Elige la longitud y los caracteres. Cada vez que pulses calcular saldrá una contraseña nueva, generada en tu navegador con el generador criptográfico del sistema: no se envía ni se guarda.",
        "campos": [
            {"id": "n", "etiqueta": "Longitud de la contraseña", "valor": 16, "min": 4, "max": 128, "paso": 1, "unidad": "caracteres"},
            {"id": "may", "etiqueta": "Mayúsculas (A-Z)", "tipo": "opciones", "valor": 1, "opciones": [(1, "Sí"), (0, "No")]},
            {"id": "num", "etiqueta": "Números (0-9)", "tipo": "opciones", "valor": 1, "opciones": [(1, "Sí"), (0, "No")]},
            {"id": "sim", "etiqueta": "Símbolos (!@#$%…)", "tipo": "opciones", "valor": 1, "opciones": [(1, "Sí"), (0, "No")]},
            {"id": "par", "etiqueta": "Evitar caracteres que se confunden (0 y O, 1, l e I)", "tipo": "opciones", "valor": 0, "opciones": [(0, "No"), (1, "Sí")]},
        ],
        "calculo": r"""
var n = Math.round(Number(v.n));
if (!(n >= 4 && n <= 128)) return "La longitud tiene que estar entre 4 y 128 caracteres.";
var grupos = ["abcdefghijklmnopqrstuvwxyz"];
if (Number(v.may)) grupos.push("ABCDEFGHIJKLMNOPQRSTUVWXYZ");
if (Number(v.num)) grupos.push("0123456789");
if (Number(v.sim)) grupos.push("!@#$%&*?-_=+.:;");
if (Number(v.par)) grupos = grupos.map(function (g) { return g.replace(/[0O1lI]/g, ""); });
var todos = grupos.join("");
function azar(m) {
  if (typeof crypto !== "undefined" && crypto.getRandomValues) { var u = new Uint32Array(1), lim = Math.floor(4294967296 / m) * m, x; do { crypto.getRandomValues(u); x = u[0]; } while (x >= lim); return x % m; }
  return Math.floor(Math.random() * m);
}
var c = [];
grupos.forEach(function (g) { c.push(g[azar(g.length)]); });
while (c.length < n) c.push(todos[azar(todos.length)]);
for (var i = c.length - 1; i > 0; i--) { var j = azar(i + 1), t = c[i]; c[i] = c[j]; c[j] = t; }
var bits = n * Math.log2(todos.length);
var seg = Math.pow(2, bits - 1) / 1e10;
var tiempo = seg < 1 ? "menos de un segundo" : seg < 60 ? Math.round(seg) + " segundos" : seg < 3600 ? Math.round(seg / 60) + " minutos" : seg < 86400 * 365 ? Math.round(seg / 86400) + " días" : seg < 1e12 * 31557600 ? (seg / 31557600).toLocaleString("es-ES", { maximumFractionDigits: seg < 315576000 ? 1 : 0 }) + " años" : "más de un billón de años";
var f = bits < 40 ? "Muy débil" : bits < 60 ? "Débil" : bits < 80 ? "Aceptable" : bits < 100 ? "Fuerte" : "Muy fuerte";
return [
  ["Contraseña", c.join(""), "texto"],
  ["Fortaleza", f, "texto"],
  ["Entropía", Math.round(bits) + " bits", "texto"],
  ["Caracteres posibles en cada posición", todos.length, "int"],
  ["Tiempo medio para romperla a 10.000 millones de intentos por segundo", tiempo, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se mide la fortaleza</h2>
<p>Una contraseña aleatoria es tan fuerte como el número de combinaciones posibles. Se mide en <strong>bits de entropía</strong>:</p>
<code class="formula">Entropía = longitud × log₂(caracteres posibles)</code>
<p>Con minúsculas, mayúsculas, números y 15 símbolos hay 77 caracteres posibles en cada posición. Una contraseña de 16 caracteres tiene 16 × log₂(77) ≈ <strong>100 bits</strong>: 2¹⁰⁰ combinaciones. Probando 10.000 millones por segundo, se tardaría de media muchísimo más que la edad del universo en dar con ella.</p>
<ul>
<li>Menos de 40 bits: muy débil. De 40 a 60: débil. De 60 a 80: aceptable. De 80 a 100: fuerte. Más de 100: muy fuerte.</li>
</ul>
<p>Cada carácter que añades multiplica las combinaciones por 77; un tipo de carácter más solo las aumenta un poco. Por eso <strong>la longitud es lo que más cuenta</strong>.</p>
<h2>Consejos</h2>
<ul>
<li>Usa una contraseña distinta para cada servicio y guárdalas en un gestor de contraseñas.</li>
<li>Activa la verificación en dos pasos en el correo y el banco.</li>
<li>Estos cálculos valen para contraseñas generadas al azar. Una palabra con números al final («Verano2026!») es mucho más débil de lo que parece, porque se prueba antes.</li>
</ul>
""",
        "faq": [
            ("¿Es seguro generar la contraseña aquí?", "Sí: se crea en tu navegador con el generador aleatorio criptográfico del sistema y no se envía ni se guarda en ningún sitio."),
            ("¿Cuántos caracteres debe tener una contraseña segura?", "Al menos 12 con todos los tipos de caracteres, y mejor 16 o más para el correo, el banco y el gestor de contraseñas."),
            ("¿Para qué sirve evitar caracteres parecidos?", "Para contraseñas que vas a copiar a mano o dictar: quita el 0 y la O, el 1, la l y la I. Reduce un poco la fortaleza, que puedes compensar con un carácter más."),
        ],
        "relacionadas": ["numero-aleatorio-sorteo", "elegir-al-azar", "contador-de-palabras", "letra-dni"],
    },
{
        "slug": "numero-de-semana",
        "titulo": "¿En qué semana del año estamos?",
        "titulo_seo": "Número de semana del año: qué semana es hoy o cualquier fecha (ISO 8601)",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula el número de semana del año de cualquier fecha según la norma ISO 8601, con el lunes y el domingo de esa semana y cuántas semanas tiene el año.",
        "palabras": ["numero de semana", "en que semana estamos", "semana del año", "semana iso", "que semana es hoy", "calendario semanas", "semana 52"],
        "intro": "Elige una fecha (por defecto, hoy). Usamos la semana ISO 8601, la que se usa en España y en Europa: empieza en lunes y la semana 1 es la que contiene el primer jueves del año.",
        "campos": [
            {"id": "f", "etiqueta": "Fecha", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var p = String(v.f).split("-").map(Number);
if (p.length !== 3 || !p[0]) return "Elige una fecha.";
var DIA = 86400000;
var d = Date.UTC(p[0], p[1] - 1, p[2]);
var ds = (new Date(d).getUTCDay() + 6) % 7;
var jue = d + (3 - ds) * DIA;
var anio = new Date(jue).getUTCFullYear();
var sem = Math.floor((jue - Date.UTC(anio, 0, 1)) / DIA / 7) + 1;
var semanas = function (a) { var j = new Date(Date.UTC(a, 0, 1)).getUTCDay(), b = (a % 4 === 0 && a % 100 !== 0) || a % 400 === 0; return j === 4 || (b && j === 3) ? 53 : 52; };
var fmt = function (t) { return new Date(t).toLocaleDateString("es-ES", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }); };
var finAnio = Date.UTC(p[0], 11, 31);
return [
  ["Número de semana", sem, "int"],
  ["Año de la semana (ISO)", String(anio), "texto"],
  ["La semana empieza el", fmt(d - ds * DIA), "texto"],
  ["Y acaba el", fmt(d + (6 - ds) * DIA), "texto"],
  ["Día de la semana", ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"][ds], "texto"],
  ["Semanas que tiene el año " + anio, semanas(anio), "int"],
  ["Días que quedan para acabar el año " + p[0], Math.round((finAnio - d) / DIA), "dias"],
];
""",
        "explicacion": """
<h2>Cómo se numeran las semanas</h2>
<p>La norma internacional <strong>ISO 8601</strong>, que siguen España y casi toda Europa, numera las semanas así:</p>
<ul>
<li>Las semanas empiezan en <strong>lunes</strong> y acaban en domingo.</li>
<li>La <strong>semana 1</strong> es la que contiene el primer jueves del año (o, lo que es lo mismo, la que contiene el 4 de enero).</li>
<li>Por eso un año puede tener <strong>52 o 53 semanas</strong>. Tiene 53 si empieza en jueves, o si es bisiesto y empieza en miércoles.</li>
</ul>
<p>Los primeros días de enero pueden pertenecer a la última semana del año anterior, y los últimos días de diciembre, a la semana 1 del año siguiente. Por eso mostramos también el «año ISO» de la semana.</p>
<h2>Ejemplo</h2>
<p>El 22 de diciembre de 2026 es martes y cae en la <strong>semana 52</strong>, que va del lunes 21 al domingo 27 de diciembre. Como 2026 empezó en jueves, tiene 53 semanas: el 1 de enero de 2027 todavía pertenece a la semana 53 de 2026.</p>
<p>En Estados Unidos se usa otro sistema (las semanas empiezan en domingo y la semana 1 es la del 1 de enero), así que sus números pueden diferir en uno.</p>
""",
        "faq": [
            ("¿Cuántas semanas tiene un año?", "52 semanas y uno o dos días. Según la norma ISO, unos años tienen 52 semanas y otros 53, como 2026 o 2032."),
            ("¿La semana empieza en lunes o en domingo?", "En España y en la norma ISO 8601, en lunes. En Estados Unidos y algunos otros países, en domingo."),
            ("¿Por qué el 1 de enero puede ser semana 53?", "Porque si el año empieza en viernes, sábado o domingo, esos días aún pertenecen a la última semana del año anterior."),
        ],
        "relacionadas": ["dia-de-la-semana", "dias-entre-fechas", "sumar-dias-fecha", "cuenta-atras"],
    },
    {
        "slug": "dias-hasta-cumpleanos",
        "titulo": "¿Cuántos días faltan para mi cumpleaños?",
        "titulo_seo": "Cuántos días faltan para mi cumpleaños y qué día de la semana cae",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos días, semanas y meses faltan para tu próximo cumpleaños, qué día de la semana cae y cuántos años cumplirás.",
        "palabras": ["cuantos dias faltan para mi cumpleaños", "dias para mi cumpleaños", "cuenta atras cumpleaños", "que dia cae mi cumpleaños", "proximo cumpleaños", "cuanto falta para mi cumple"],
        "intro": "Escribe tu fecha de nacimiento. Contamos desde hoy, o desde la fecha que elijas.",
        "campos": [
            {"id": "nac", "etiqueta": "Fecha de nacimiento", "tipo": "fecha", "valor": "1995-06-15"},
            {"id": "hoy", "etiqueta": "Contar desde", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var n = String(v.nac).split("-").map(Number), h = String(v.hoy).split("-").map(Number);
if (n.length !== 3 || h.length !== 3 || !n[0] || !h[0]) return "Elige las dos fechas.";
var DIA = 86400000, hoy = Date.UTC(h[0], h[1] - 1, h[2]);
if (Date.UTC(n[0], n[1] - 1, n[2]) > hoy) return "La fecha de nacimiento no puede ser posterior a la fecha desde la que cuentas.";
var bis = function (a) { return (a % 4 === 0 && a % 100 !== 0) || a % 400 === 0; };
var cumple = function (a) { return n[1] === 2 && n[2] === 29 && !bis(a) ? Date.UTC(a, 1, 28) : Date.UTC(a, n[1] - 1, n[2]); };
var a = h[0], c = cumple(a);
if (c < hoy) { a++; c = cumple(a); }
var dias = Math.round((c - hoy) / DIA);
var cd = new Date(c);
var r = [
  ["Días que faltan", dias === 0 ? "¡Es hoy! Feliz cumpleaños" : dias + (dias === 1 ? " día (es mañana)" : " días"), "texto"],
  ["Fecha del próximo cumpleaños", cd.toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }), "texto"],
  ["Cae en", cd.toLocaleDateString("es-ES", { weekday: "long", timeZone: "UTC" }), "texto"],
  ["Años que cumplirás", a - n[0], "int"],
  ["En semanas", Math.floor(dias / 7) + " semanas y " + (dias % 7) + " días", "texto"],
  ["Horas que faltan (aprox.)", dias * 24, "int"],
];
if (n[1] === 2 && n[2] === 29 && !bis(a)) r.push(["Nota", "Naciste un 29 de febrero: en los años no bisiestos contamos el 28 de febrero", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Buscamos la próxima vez que se repite tu día y mes de nacimiento a partir de la fecha de hoy (si ya ha pasado este año, el del año que viene) y contamos los días que hay en medio.</p>
<code class="formula">Días que faltan = fecha del próximo cumpleaños − fecha de hoy</code>
<p>Los años que cumplirás son la diferencia entre el año del próximo cumpleaños y el de tu nacimiento.</p>
<h2>Ejemplo</h2>
<p>Si naciste el 15 de junio de 1995 y hoy es 22 de diciembre de 2026, tu próximo cumpleaños es el <strong>15 de junio de 2027</strong>, que cae en martes. Faltan <strong>175 días</strong> (25 semanas justas) y cumplirás 32 años.</p>
<h2>Si naciste un 29 de febrero</h2>
<p>En los años que no son bisiestos tomamos el 28 de febrero como día de celebración. Hay quien lo celebra el 1 de marzo: es cuestión de gustos.</p>
""",
        "faq": [
            ("¿Cuenta el día de hoy?", "No: contamos los días que hay desde hoy hasta el cumpleaños. Si tu cumpleaños es mañana, falta 1 día."),
            ("¿Por qué mi cumpleaños cambia de día de la semana cada año?", "Porque un año tiene 365 días, que son 52 semanas y 1 día: cada año tu cumpleaños se mueve un día de la semana, y dos si pasa un 29 de febrero por medio."),
            ("¿Puedo usarla para el cumpleaños de otra persona?", "Claro: pon su fecha de nacimiento. Si no sabes el año, pon uno cualquiera y fíjate solo en los días que faltan."),
        ],
        "relacionadas": ["cuenta-atras", "edad", "dia-de-la-semana", "signo-zodiaco-por-fecha"],
    },
{
        "slug": "ducha-o-banera",
        "titulo": "¿Ducha o bañera? Agua y dinero que gastas",
        "titulo_seo": "Ducha o baño: cuánta agua y dinero gastas y cuánto ahorras al año",
        "categoria": "dia-a-dia",
        "descripcion": "Compara cuánta agua y dinero gastas en una ducha y en un baño, contando el agua y la energía para calentarla, y cuánto ahorras al año.",
        "palabras": ["ducha o bañera", "cuanta agua gasta una ducha", "litros bañera", "ahorro ducha baño", "cuanto cuesta una ducha", "consumo agua ducha", "gasto agua baño"],
        "intro": "Escribe cuánto duran tus duchas y el caudal de tu alcachofa. Para saber el caudal, llena un cubo durante 10 segundos y multiplica los litros por 6.",
        "campos": [
            {"id": "min", "etiqueta": "Duración de la ducha", "valor": 8, "min": 0, "paso": "any", "unidad": "min"},
            {"id": "q", "etiqueta": "Caudal de la ducha", "valor": 10, "min": 0, "paso": "any", "unidad": "L/min"},
            {"id": "ban", "etiqueta": "Litros que usas en un baño", "valor": 150, "min": 0, "paso": "any", "unidad": "L"},
            {"id": "veces", "etiqueta": "Duchas o baños a la semana en casa (sumando todos)", "valor": 14, "min": 0, "paso": "any"},
            {"id": "agua", "etiqueta": "Precio del agua (con saneamiento)", "valor": 2, "min": 0, "paso": "any", "unidad": "€/m³"},
            {"id": "ener", "etiqueta": "Precio de la energía que calienta el agua (luz o gas)", "valor": 0.15, "min": 0, "paso": "any", "unidad": "€/kWh"},
        ],
        "calculo": r"""
var min = Number(v.min), q = Number(v.q), ban = Number(v.ban), n = Number(v.veces) || 0, pa = Number(v.agua), pe = Number(v.ener);
if (!(min > 0 && q > 0 && ban > 0)) return "Escribe la duración, el caudal y los litros del baño, mayores que 0.";
if (!(pa >= 0 && pe >= 0)) return "Los precios no pueden ser negativos.";
var kwhL = 4.186 * 25 / 3600 / 0.9;
var coste = function (l) { return l / 1000 * pa + l * kwhL * pe; };
var ld = min * q, cd = coste(ld), cb = coste(ban);
var r = [
  ["Litros por ducha", ld, "num"],
  ["Coste de una ducha", cd, "eur"],
  ["Coste de un baño", cb, "eur"],
  ["Lo que gasta menos", ld < ban ? "La ducha, con " + Math.round(ban - ld) + " litros menos" : ld > ban ? "El baño: tu ducha gasta " + Math.round(ld - ban) + " litros más" : "Gastan lo mismo", "texto"],
  ["Minutos de ducha que gastan lo mismo que un baño", ban / q, "num"],
];
if (n > 0) {
  r.push(["Gasto al año duchándoos", cd * n * 52, "eur0"]);
  r.push(["Gasto al año bañándoos", cb * n * 52, "eur0"]);
  r.push(["Agua de diferencia al año (m³)", Math.abs(ban - ld) * n * 52 / 1000, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Cada ducha o baño cuesta dos cosas: el <strong>agua</strong> y la <strong>energía para calentarla</strong>. La segunda suele ser la mayor parte.</p>
<code class="formula">Litros de ducha = minutos × caudal (L/min)</code>
<code class="formula">Coste = litros ÷ 1.000 × precio del m³ + litros × kWh por litro × precio del kWh</code>
<p>Calentar un litro de agua de 15 a 40 °C necesita 4,186 kJ × 25 = 0,029 kWh. Con un rendimiento del 90 % del termo o la caldera, son unos 0,032 kWh por litro. Suponemos que toda el agua sale templada.</p>
<h2>Ejemplo</h2>
<p>Una ducha de 8 minutos con 10 L/min gasta 80 litros: 0,16 € de agua y 0,39 € de energía a 0,15 €/kWh, unos <strong>0,55 €</strong>. Un baño de 150 litros cuesta unos <strong>1,03 €</strong>. Con 14 duchas a la semana en casa, ducharse en vez de bañarse ahorra unos 350 € y 51.000 litros al año.</p>
<h2>Cómo gastar menos</h2>
<ul>
<li>Una alcachofa eficiente gasta 6 a 8 L/min frente a los 12 a 15 de una antigua.</li>
<li>Cada minuto menos de ducha ahorra unos 10 litros.</li>
<li>Pon el precio del agua de tu factura (incluyendo saneamiento y depuración); cambia mucho de una ciudad a otra.</li>
</ul>
""",
        "faq": [
            ("¿Cuántos litros gasta una ducha de 5 minutos?", "Entre 30 y 75 litros, según el caudal: 30 con una alcachofa eficiente de 6 L/min y 75 con una antigua de 15 L/min."),
            ("¿Cuántos litros tiene una bañera?", "Una bañera normal llena tiene entre 150 y 250 litros, aunque para un baño se suelen usar unos 120 a 180."),
            ("¿Una ducha larga gasta más que un baño?", "Puede: con 10 L/min, a partir de unos 15 minutos de ducha gastas lo mismo que un baño de 150 litros."),
        ],
        "relacionadas": ["consumo-agua-casa", "precio-hora-luz", "duracion-bombona-butano", "coste-lavadora-por-lavado"],
    },
{
        "slug": "huella-carbono-viaje",
        "titulo": "Huella de carbono de un viaje: coche, tren, autobús o avión",
        "titulo_seo": "Huella de carbono de un viaje: CO₂ en coche, tren, autobús o avión",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kilos de CO₂ que emite tu viaje en coche, tren, autobús o avión según la distancia y los viajeros, y compara qué medio contamina menos.",
        "palabras": ["huella de carbono viaje", "co2 viaje avion", "emisiones coche vs tren", "cuanto co2 contamina un avion", "calcular huella carbono", "co2 por kilometro", "emisiones viaje"],
        "intro": "Escribe la distancia del viaje y cuántas personas viajáis. Te mostramos el CO₂ de cada medio de transporte por persona y en total, para que puedas comparar.",
        "campos": [
            {"id": "km", "etiqueta": "Distancia del viaje (solo ida)", "valor": 600, "min": 0, "paso": "any", "unidad": "km"},
            {"id": "vuelta", "etiqueta": "Trayecto", "tipo": "opciones", "valor": 2, "opciones": [(1, "Solo ida"), (2, "Ida y vuelta")]},
            {"id": "pers", "etiqueta": "Personas que viajan", "valor": 2, "min": 1, "paso": 1},
            {"id": "coche", "etiqueta": "Tu coche", "tipo": "opciones", "valor": "gasolina", "opciones": [
                ("gasolina", "Gasolina"), ("diesel", "Diésel"), ("hibrido", "Híbrido"), ("electrico", "Eléctrico")]},
        ],
        "calculo": r"""
var km = Number(v.km) * Number(v.vuelta), n = Math.floor(Number(v.pers));
if (!(km > 0)) return "Escribe la distancia del viaje.";
if (!(n >= 1)) return "Pon al menos 1 persona.";
var fc = { gasolina: 0.17, diesel: 0.17, hibrido: 0.12, electrico: 0.04 }[v.coche];
var coche = km * fc;
var medios = [
  ["Coche (todos juntos)", coche],
  ["Tren", km * 0.03 * n],
  ["Autobús", km * 0.03 * n],
  ["Avión", km * (Number(v.km) < 1500 ? 0.15 : 0.11) * n],
];
var r = medios.map(function (m) { return [m[0] + ": kg de CO₂ en total", m[1], "num"]; });
r.unshift(["Coche: kg de CO₂ por persona", coche / n, "num"]);
var menos = medios.reduce(function (a, b) { return b[1] < a[1] ? b : a; });
var mas = medios.reduce(function (a, b) { return b[1] > a[1] ? b : a; });
r.unshift(["El que menos contamina", menos[0] + " (" + Math.round(menos[1]) + " kg)", "texto"]);
r.push(["El que más contamina", mas[0] + ", " + (menos[1] > 0 ? (mas[1] / menos[1]).toFixed(1).replace(".", ",") : "—") + " veces más", "texto"]);
r.push(["Árboles que absorben ese CO₂ del coche en un año (aprox.)", coche / 20, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Multiplicamos los kilómetros por un <strong>factor de emisión</strong>: los kilos de CO₂ equivalente por kilómetro. En el coche el factor es por vehículo, así que se reparte entre los que viajáis; en el tren, el autobús y el avión es por pasajero.</p>
<code class="formula">CO₂ = kilómetros × factor de emisión</code>
<p>Factores medios aproximados que usamos (kg de CO₂ por km):</p>
<ul>
<li>Coche de gasolina o diésel: 0,17 por coche. Híbrido: 0,12. Eléctrico: 0,04, con la mezcla de la red eléctrica española.</li>
<li>Tren: 0,03 por viajero (la alta velocidad eléctrica suele estar por debajo).</li>
<li>Autobús de largo recorrido: 0,03 por viajero.</li>
<li>Avión: 0,15 por viajero en vuelos de menos de 1.500 km y 0,11 en los más largos, sin contar el efecto extra de las emisiones en altura, que algunos estudios estiman en casi el doble.</li>
</ul>
<p>Son valores orientativos, en línea con los factores que publican organismos como el Ministerio para la Transición Ecológica o el Gobierno del Reino Unido (DEFRA). Tu resultado real depende del modelo de coche, la ocupación del tren o del avión y la forma de conducir.</p>
<h2>Ejemplo</h2>
<p>Un viaje de ida y vuelta de 600 km (1.200 km) entre dos personas: en coche de gasolina, unos 204 kg de CO₂ (102 por persona); en tren, unos 72 kg; en avión, unos 360 kg.</p>
""",
        "faq": [
            ("¿Contamina más el avión o el coche?", "Depende de cuántos vayáis en el coche. Una persona sola en coche emite algo parecido a ir en avión, pero con tres o cuatro ocupantes el coche emite mucho menos por persona."),
            ("¿Por qué el tren contamina tan poco?", "Porque lleva a muchos viajeros a la vez y en España la mayoría de las líneas son eléctricas, y buena parte de la electricidad viene de renovables."),
            ("¿Cuánto CO₂ absorbe un árbol?", "Depende mucho de la especie y la edad, pero se suele tomar una media de unos 20 kg de CO₂ al año por árbol adulto. La cifra solo sirve para hacerse una idea."),
        ],
        "relacionadas": ["coste-viaje-coche", "consumo-combustible", "coste-coche-electrico-vs-gasolina", "presupuesto-viaje"],
    },
{
        "slug": "consumo-standby",
        "titulo": "Consumo en modo espera (stand-by): cuánto gastan los aparatos apagados",
        "titulo_seo": "Cuánto gastan los aparatos en stand-by al año: consumo fantasma",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánta luz y dinero gastan al año la tele, la consola, el decodificador y otros aparatos en modo espera, y cuánto ahorras desenchufándolos.",
        "palabras": ["consumo standby", "cuanto gasta el modo espera", "consumo fantasma", "gasto aparatos apagados", "stand by consumo luz", "piloto rojo tele gasto", "ahorrar desenchufando"],
        "intro": "Cuenta cuántos aparatos tienes enchufados de cada tipo. Usamos un consumo en espera típico para cada uno; si conoces el tuyo, añádelo en 'Otros'.",
        "campos": [
            {"id": "tv", "etiqueta": "Televisores", "valor": 2, "min": 0, "paso": 1, "ayuda": "1 W cada uno en espera"},
            {"id": "deco", "etiqueta": "Decodificadores o reproductores multimedia", "valor": 1, "min": 0, "paso": 1, "ayuda": "8 W"},
            {"id": "consola", "etiqueta": "Consolas en modo reposo", "valor": 1, "min": 0, "paso": 1, "ayuda": "10 W"},
            {"id": "pc", "etiqueta": "Ordenadores de sobremesa con monitor y altavoces", "valor": 1, "min": 0, "paso": 1, "ayuda": "4 W"},
            {"id": "equipo", "etiqueta": "Equipos de música y barras de sonido", "valor": 1, "min": 0, "paso": 1, "ayuda": "3 W"},
            {"id": "coc", "etiqueta": "Microondas, hornos y otros aparatos con reloj", "valor": 2, "min": 0, "paso": 1, "ayuda": "2 W"},
            {"id": "carg", "etiqueta": "Cargadores enchufados sin nada conectado", "valor": 4, "min": 0, "paso": 1, "ayuda": "0,3 W"},
            {"id": "otros", "etiqueta": "Otros vatios en espera", "valor": 0, "min": 0, "paso": "any", "unidad": "W"},
            {"id": "horas", "etiqueta": "Horas al día que pasan en espera", "valor": 20, "min": 0, "max": 24, "paso": "any", "unidad": "h"},
            {"id": "precio", "etiqueta": "Precio de la luz", "valor": 0.15, "min": 0, "paso": "any", "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = { tv: 1, deco: 8, consola: 10, pc: 4, equipo: 3, coc: 2, carg: 0.3 };
var total = Number(v.otros) || 0, mayor = ["", 0];
var nombres = { tv: "Televisores", deco: "Decodificadores", consola: "Consolas", pc: "Ordenadores", equipo: "Equipos de música", coc: "Aparatos con reloj", carg: "Cargadores" };
for (var k in w) { var n = Math.max(0, Number(v[k]) || 0), x = n * w[k]; total += x; if (x > mayor[1]) mayor = [nombres[k], x]; }
var h = Number(v.horas), p = Number(v.precio);
if (!(h >= 0 && h <= 24)) return "Las horas en espera tienen que estar entre 0 y 24.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
if (total <= 0) return "Añade al menos un aparato.";
var kwh = total * h * 365 / 1000;
var r = [
  ["Gasto al año en modo espera", kwh * p, "eur"],
  ["Consumo al año", kwh, "num"],
  ["Potencia total en espera (W)", total, "num"],
  ["Gasto al mes", kwh * p / 12, "eur"],
  ["Gasto en 10 años", kwh * p * 10, "eur0"],
];
if ((Number(v.otros) || 0) > mayor[1]) mayor = ["Otros aparatos", Number(v.otros)];
r.push(["Lo que más gasta", mayor[0] + " (" + (mayor[1] / total * 100).toFixed(0) + " % del total)", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Muchos aparatos siguen consumiendo un poco cuando están "apagados" con el mando o en reposo: es el <strong>consumo en espera</strong> o consumo fantasma. Sumamos los vatios de todos y los multiplicamos por las horas que pasan así al año:</p>
<code class="formula">kWh al año = vatios en espera × horas al día × 365 ÷ 1.000</code>
<code class="formula">Gasto = kWh × precio de la luz</code>
<p>Consumos típicos en espera que usamos: televisor moderno 1 W, decodificador 8 W, consola en reposo con conexión 10 W, ordenador y periféricos 4 W, equipo de música 3 W, microondas u horno con reloj 2 W y cargador sin nada conectado 0,3 W. Los aparatos nuevos vendidos en la UE tienen límites de consumo en espera, pero los antiguos pueden gastar bastante más.</p>
<h2>Ejemplo</h2>
<p>Con los valores de ejemplo (2 teles, 1 decodificador, 1 consola, 1 ordenador, 1 equipo de música, 2 aparatos con reloj y 4 cargadores) suman 32,2 W. Durante 20 horas al día son 235 kWh al año: unos <strong>35 €</strong> con la luz a 0,15 €/kWh.</p>
<h2>Cómo reducirlo</h2>
<ul>
<li>Usa regletas con interruptor para la tele, el decodificador y la consola.</li>
<li>Desactiva el "inicio rápido" o "modo reposo con conexión" de consolas y teles.</li>
<li>Desenchufa los cargadores cuando no los uses.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto gasta una tele en stand-by?", "Una tele moderna, menos de 1 W: alrededor de 1 € al año. Una antigua puede gastar 5 a 10 W, de 5 a 11 € al año."),
            ("¿Merece la pena desenchufar los cargadores?", "Un cargador moderno sin móvil gasta muy poco (unos 0,3 W, menos de 0,50 € al año), pero desenchufarlo también alarga su vida y evita riesgos."),
            ("¿El router cuenta como consumo en espera?", "No: el router está funcionando todo el día. Gasta unos 6 a 10 W, 8 a 13 € al año. Si quieres incluirlo, añade sus vatios en 'Otros' y pon 24 horas."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "precio-hora-luz", "ahorro-bombillas-led", "potencia-contratada-luz"],
    },
{
        "slug": "cloro-piscina",
        "titulo": "Cuánto cloro echar a la piscina (y cuánto reductor de pH)",
        "titulo_seo": "Cuánto cloro echar a la piscina según los litros, y cuánto pH minus",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los gramos de cloro granulado, pastillas o litros de cloro líquido para subir el cloro libre de tu piscina, y el reductor de pH orientativo.",
        "palabras": ["cuanto cloro echar piscina", "dosis cloro piscina", "cloro por metro cubico", "gramos cloro piscina", "cloro liquido piscina litros", "ph minus cuanto echar", "cloro libre piscina"],
        "intro": "Escribe cuántos litros tiene tu piscina, el cloro libre que marca el medidor y el que quieres conseguir. Si no sabes los litros, calcúlalos antes con la calculadora de litros de una piscina.",
        "campos": [
            {"id": "litros", "etiqueta": "Litros de la piscina", "valor": 40000, "min": 0, "paso": "any", "unidad": "L"},
            {"id": "actual", "etiqueta": "Cloro libre que marca ahora", "valor": 0.3, "min": 0, "paso": "any", "unidad": "mg/L (ppm)"},
            {"id": "obj", "etiqueta": "Cloro libre que quieres", "valor": 1.5, "min": 0, "paso": "any", "unidad": "mg/L (ppm)"},
            {"id": "prod", "etiqueta": "Producto que usas", "tipo": "opciones", "valor": "56", "opciones": [
                ("56", "Cloro granulado rápido (dicloro, 56 % de cloro)"),
                ("90", "Cloro lento o tricloro (pastillas o granulado, 90 %)"),
                ("65", "Hipoclorito cálcico (65 %)"),
                ("liq", "Cloro líquido (hipoclorito sódico, 150 g/L)")]},
            {"id": "ph", "etiqueta": "pH que marca ahora", "valor": 7.8, "min": 0, "max": 14, "paso": "any"},
            {"id": "phobj", "etiqueta": "pH que quieres", "valor": 7.4, "min": 0, "max": 14, "paso": "any"},
        ],
        "calculo": r"""
var m3 = Number(v.litros) / 1000, a = Number(v.actual), o = Number(v.obj);
if (!(m3 > 0)) return "Escribe los litros de la piscina.";
if (!(a >= 0 && o >= 0)) return "Escribe los valores de cloro libre.";
var sube = Math.max(0, o - a);
var cl = m3 * sube;
var r = [];
if (v.prod === "liq") {
  r.push(["Cloro líquido que tienes que echar (mL)", cl / 150 * 1000, "int"]);
} else {
  r.push(["Gramos de producto que tienes que echar", cl / (Number(v.prod) / 100), "int"]);
}
r.push(["Cloro activo necesario (g)", cl, "num"]);
if (sube === 0) r.push(["Cloro", "Ya tienes el cloro libre que quieres: no eches más", "texto"]);
if (o < 0.5 || o > 2) r.push(["Aviso", "El cloro libre recomendado está entre 0,5 y 2 mg/L", "texto"]);
var ph = Number(v.ph), pho = Number(v.phobj);
if (ph > 0 && pho > 0) {
  if (ph > pho) r.push(["Reductor de pH granulado (orientativo, g)", Math.round((ph - pho) / 0.1 * 10 * m3), "int"]);
  else if (ph < pho) r.push(["pH", "Está por debajo de lo que quieres: necesitas incrementador de pH, no reductor", "texto"]);
  else r.push(["pH", "Ya está en el valor que quieres", "texto"]);
  if (pho < 7.2 || pho > 8) r.push(["Aviso pH", "El pH recomendado está entre 7,2 y 8,0 (lo ideal, 7,2 a 7,6)", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Para subir <strong>1 mg/L (1 ppm)</strong> el cloro libre hace falta <strong>1 gramo de cloro activo por cada metro cúbico</strong> de agua (1.000 litros). Como cada producto tiene un porcentaje distinto de cloro, dividimos por ese porcentaje:</p>
<code class="formula">Gramos de producto = m³ × (cloro que quieres − cloro actual) ÷ % de cloro del producto</code>
<p>Para el cloro líquido usamos una concentración típica de 150 gramos de cloro por litro; mira la etiqueta del tuyo, porque pierde fuerza con el tiempo y el calor.</p>
<h2>Valores recomendados</h2>
<p>El <a href="https://www.boe.es/eli/es/rd/2013/09/27/742" rel="nofollow">Real Decreto 742/2013</a>, que regula las piscinas de uso público en España, fija un <strong>cloro libre de 0,5 a 2 mg/L</strong> y un <strong>pH de 7,2 a 8,0</strong>. En una piscina particular conviene seguir los mismos valores; con el pH entre 7,2 y 7,6 el cloro funciona mejor.</p>
<h2>El reductor de pH</h2>
<p>El dato es solo orientativo: tomamos unos 10 g de reductor granulado por m³ para bajar 0,1 el pH, pero depende mucho de la alcalinidad del agua. Echa la mitad, filtra unas horas, vuelve a medir y sigue la dosis de la etiqueta.</p>
<h2>Ejemplo</h2>
<p>Una piscina de 40.000 litros (40 m³) con 0,3 mg/L de cloro que quieres subir a 1,5 mg/L necesita 40 × 1,2 = 48 g de cloro activo: unos <strong>86 g de dicloro</strong> granulado o 0,32 litros de cloro líquido.</p>
""",
        "faq": [
            ("¿Cuándo puedo bañarme después de echar cloro?", "Con cloro de choque, espera a que el cloro libre baje de 2 mg/L (normalmente entre 4 y 12 horas con la depuradora en marcha). Mide siempre antes de bañarte."),
            ("¿Qué diferencia hay entre cloro rápido y lento?", "El rápido (dicloro) se disuelve enseguida y sirve para subir el cloro de golpe. El lento (tricloro, en pastillas) se disuelve poco a poco en el skimmer o un dosificador y mantiene el nivel durante días."),
            ("¿Por qué hay que ajustar primero el pH?", "Porque con el pH alto (por encima de 7,6 u 8) el cloro pierde gran parte de su poder desinfectante: gastas más cloro y el agua sigue sin estar bien."),
        ],
        "relacionadas": ["litros-piscina", "dilucion-concentracion", "consumo-agua-casa", "metros-cubicos-litros"],
    },
{
        "slug": "metros-cubicos-mudanza",
        "titulo": "Metros cúbicos de una mudanza y qué furgoneta necesito",
        "titulo_seo": "Cuántos metros cúbicos ocupa mi mudanza y qué furgoneta alquilar",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula el volumen de tu mudanza en m³ según las habitaciones y las cajas, y qué tamaño de furgoneta o camión necesitas y cuántos viajes harás.",
        "palabras": ["metros cubicos mudanza", "volumen mudanza", "que furgoneta necesito mudanza", "cuantos m3 ocupa un piso", "calcular mudanza", "tamaño camion mudanza", "furgoneta mudanza m3"],
        "intro": "Cuenta las habitaciones que vas a vaciar y las cajas aproximadas. Usamos volúmenes medios de muebles por estancia; si tienes pocos muebles o muchos, ajusta el nivel.",
        "campos": [
            {"id": "salon", "etiqueta": "Salones o comedores", "valor": 1, "min": 0, "paso": 1},
            {"id": "dob", "etiqueta": "Dormitorios dobles", "valor": 1, "min": 0, "paso": 1},
            {"id": "ind", "etiqueta": "Dormitorios individuales o despachos", "valor": 1, "min": 0, "paso": 1},
            {"id": "coc", "etiqueta": "Cocinas (sin electrodomésticos grandes)", "valor": 1, "min": 0, "paso": 1},
            {"id": "elec", "etiqueta": "Electrodomésticos grandes (nevera, lavadora…)", "valor": 2, "min": 0, "paso": 1},
            {"id": "ext", "etiqueta": "Trasteros o terrazas con cosas", "valor": 0, "min": 0, "paso": 1},
            {"id": "cajas", "etiqueta": "Cajas de mudanza medianas", "valor": 25, "min": 0, "paso": 1},
            {"id": "nivel", "etiqueta": "Cantidad de muebles", "tipo": "opciones", "valor": 1, "opciones": [(0.7, "Pocos muebles"), (1, "Lo normal"), (1.3, "Muchos muebles")]},
        ],
        "calculo": r"""
var n = function (k) { return Math.max(0, Number(v[k]) || 0); };
var f = Number(v.nivel);
var muebles = (n("salon") * 8 + n("dob") * 6 + n("ind") * 4 + n("coc") * 2 + n("ext") * 3) * f + n("elec") * 1;
var cajas = n("cajas") * 0.06;
var total = (muebles + cajas) * 1.1;
if (total <= 0) return "Añade al menos una habitación o unas cajas.";
var veh = [[3, "Furgoneta pequeña (hasta 3 m³)"], [6, "Furgoneta mediana (unos 6 m³)"], [12, "Furgoneta grande (unos 12 m³)"], [20, "Furgoneta XL o camión pequeño (unos 20 m³)"], [30, "Camión de mudanza (unos 30 m³)"]];
var elegido = veh[veh.length - 1];
for (var i = 0; i < veh.length; i++) { if (total <= veh[i][0]) { elegido = veh[i]; break; } }
return [
  ["Volumen de la mudanza (m³)", total, "num"],
  ["Vehículo recomendado", elegido[1], "texto"],
  ["Viajes con ese vehículo", Math.ceil(total / elegido[0]), "int"],
  ["Viajes con una furgoneta grande de 12 m³", Math.ceil(total / 12), "int"],
  ["Muebles y electrodomésticos (m³)", muebles, "num"],
  ["Cajas (m³)", cajas, "num"],
];
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Sumamos un volumen medio por estancia y por caja, y añadimos un 10 % porque los muebles nunca encajan perfectos en la caja de carga:</p>
<code class="formula">Volumen = (muebles por estancia × nivel + electrodomésticos + cajas) × 1,10</code>
<p>Valores medios que usamos: salón 8 m³, dormitorio doble 6 m³, individual o despacho 4 m³, cocina 2 m³ (sin contar nevera ni lavadora), trastero o terraza 3 m³, cada electrodoméstico grande 1 m³ y cada caja mediana (unos 50 × 35 × 35 cm) 0,06 m³.</p>
<h2>Ejemplo</h2>
<p>Un piso con salón, dos dormitorios, cocina, nevera, lavadora y 25 cajas ocupa (8 + 6 + 4 + 2 + 2 + 1,5) × 1,1 = unos <strong>26 m³</strong>: un camión de mudanza o tres viajes con una furgoneta grande de 12 m³.</p>
<h2>Consejos</h2>
<ul>
<li>Desmonta camas, mesas y armarios: ocupan bastante menos.</li>
<li>Una furgoneta de alquiler normal (tipo Ford Transit o Renault Master) tiene de 10 a 13 m³ y se conduce con el carné B.</li>
<li>Si las empresas de mudanza te piden los m³ para el presupuesto, este número te sirve de referencia.</li>
</ul>
""",
        "faq": [
            ("¿Cuántos metros cúbicos ocupa un piso de 3 habitaciones?", "Con los muebles normales, entre 30 y 40 m³. Un estudio suele ocupar de 10 a 15 m³ y un piso de dos habitaciones, de 20 a 30 m³."),
            ("¿Qué furgoneta puedo conducir con el carné B?", "Cualquier furgoneta de hasta 3.500 kg de masa máxima autorizada, que en la práctica llega hasta unos 15 a 20 m³ de caja."),
            ("¿Cuántas cajas necesito para una mudanza?", "Como referencia, unas 10 a 15 cajas por habitación, más en la cocina por la vajilla y en los despachos por los libros."),
        ],
        "relacionadas": ["peso-volumetrico", "metros-cuadrados-habitacion", "metros-cubicos-litros", "presupuesto-viaje"],
    },
{
        "slug": "velocidad-de-escritura",
        "titulo": "Velocidad de escritura: pulsaciones y palabras por minuto",
        "titulo_seo": "Calcular pulsaciones por minuto y palabras por minuto al escribir",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula tus pulsaciones por minuto (ppm) y palabras por minuto al escribir en el teclado, con y sin errores, y compara tu nivel con la media.",
        "palabras": ["pulsaciones por minuto", "palabras por minuto", "velocidad de escritura", "calcular ppm mecanografia", "test mecanografia", "cuantas pulsaciones por minuto es normal", "wpm a ppm"],
        "intro": "Escribe un texto durante un tiempo, cuenta los caracteres (con espacios) y los errores, y pon aquí los datos. Puedes contar los caracteres con el contador de palabras.",
        "campos": [
            {"id": "car", "etiqueta": "Caracteres escritos (con espacios)", "valor": 1000, "min": 0, "paso": 1},
            {"id": "min", "etiqueta": "Minutos", "valor": 5, "min": 0, "paso": 1},
            {"id": "seg", "etiqueta": "Segundos", "valor": 0, "min": 0, "max": 59, "paso": 1},
            {"id": "err", "etiqueta": "Errores", "valor": 5, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var c = Number(v.car), e = Number(v.err) || 0;
var t = (Number(v.min) || 0) + (Number(v.seg) || 0) / 60;
if (!(c > 0)) return "Escribe los caracteres que has escrito.";
if (!(t > 0)) return "Escribe el tiempo que has tardado.";
if (e < 0) return "Los errores no pueden ser negativos.";
var ppm = c / t;
var neto = Math.max(0, (c - e * 5) / t);
var nivel = neto < 100 ? "Principiante" : neto < 200 ? "Normal" : neto < 300 ? "Bueno" : neto < 400 ? "Muy bueno (nivel profesional)" : "Excelente";
return [
  ["Pulsaciones por minuto (ppm)", ppm, "int"],
  ["Pulsaciones netas por minuto (descontando errores)", neto, "int"],
  ["Palabras por minuto (5 caracteres = 1 palabra)", ppm / 5, "int"],
  ["Palabras netas por minuto", neto / 5, "int"],
  ["Precisión", Math.max(0, (c - e) / c * 100), "pct"],
  ["Nivel", nivel, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las <strong>pulsaciones por minuto</strong> (ppm) son los caracteres escritos, incluidos los espacios, divididos entre los minutos:</p>
<code class="formula">ppm = caracteres ÷ minutos</code>
<p>Para comparar con las pruebas en inglés (WPM, <em>words per minute</em>) se toma una palabra estándar de 5 caracteres:</p>
<code class="formula">Palabras por minuto = ppm ÷ 5</code>
<p>En las <strong>pulsaciones netas</strong> cada error resta 5 caracteres, una penalización habitual en los test de mecanografía. Algunas oposiciones penalizan más; mira las bases de la tuya.</p>
<h2>Ejemplo</h2>
<p>1.000 caracteres en 5 minutos son <strong>200 ppm</strong> (40 palabras por minuto). Con 5 errores, las netas son (1.000 − 25) ÷ 5 = 195 ppm y la precisión, del 99,5 %.</p>
<h2>Niveles orientativos</h2>
<ul>
<li>Menos de 100 ppm: principiante, escribiendo con pocos dedos.</li>
<li>De 100 a 200 ppm: lo normal para alguien que usa el ordenador a diario.</li>
<li>De 200 a 300 ppm: bueno, con mecanografía.</li>
<li>Más de 300 ppm: muy bueno, nivel de administrativo o transcriptor.</li>
</ul>
""",
        "faq": [
            ("¿Cuántas pulsaciones por minuto piden en las oposiciones?", "Depende de la convocatoria: cada una fija la velocidad mínima, el tiempo de la prueba y cuánto penaliza cada error. Revisa las bases de la tuya y pon aquí sus datos."),
            ("¿Cuentan los espacios como pulsaciones?", "Sí: cada pulsación de tecla cuenta, también los espacios. Las mayúsculas y los acentos se cuentan normalmente como un solo carácter."),
            ("¿Cómo puedo escribir más rápido?", "Aprende mecanografía con los diez dedos sin mirar el teclado y practica unos minutos cada día. Prioriza la precisión: la velocidad viene sola."),
        ],
        "relacionadas": ["contador-de-palabras", "tiempo-lectura", "minutos-a-horas", "calculadora-horas"],
    },
{
        "slug": "coste-por-kilometro-coche",
        "titulo": "Coste por kilómetro de un coche (contando todos los gastos)",
        "titulo_seo": "Cuánto cuesta cada kilómetro en coche: combustible, seguro, desgaste",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto te cuesta de verdad cada kilómetro en coche sumando combustible, seguro, impuesto, mantenimiento, neumáticos y la pérdida de valor.",
        "palabras": ["coste por kilometro coche", "cuanto cuesta un kilometro en coche", "precio por km coche", "coste real km coche", "gasto por kilometro", "euros por kilometro coche", "amortizacion coche por km"],
        "intro": "Rellena los gastos de tu coche. El coste por kilómetro sirve para comparar con el transporte público, cobrar un viaje compartido o decidir si te compensa el coche.",
        "campos": [
            {"id": "km", "etiqueta": "Kilómetros al año", "valor": 15000, "min": 0, "paso": 100, "unidad": "km"},
            {"id": "cons", "etiqueta": "Consumo medio", "valor": 6.5, "min": 0, "paso": "any", "unidad": "L/100 km o kWh/100 km"},
            {"id": "pc", "etiqueta": "Precio del combustible o de la electricidad", "valor": 1.5, "min": 0, "paso": "any", "unidad": "€/L o €/kWh"},
            {"id": "compra", "etiqueta": "Precio que pagaste por el coche", "valor": 22000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "venta", "etiqueta": "Lo que crees que valdrá al venderlo", "valor": 7000, "min": 0, "paso": 100, "unidad": "€"},
            {"id": "anios", "etiqueta": "Años que lo tendrás", "valor": 10, "min": 0, "paso": "any", "unidad": "años"},
            {"id": "seg", "etiqueta": "Seguro al año", "valor": 450, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "imp", "etiqueta": "Impuesto de circulación al año", "valor": 100, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "mant", "etiqueta": "Mantenimiento, ITV y reparaciones al año", "valor": 450, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "neum", "etiqueta": "Neumáticos (juego de 4)", "valor": 350, "min": 0, "paso": "any", "unidad": "€", "ayuda": "Duran unos 40.000 km"},
            {"id": "park", "etiqueta": "Aparcamiento y peajes al año", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var n = function (k) { return Math.max(0, Number(v[k]) || 0); };
var km = n("km"), a = n("anios");
if (!(km > 0)) return "Escribe los kilómetros que haces al año.";
if (!(a > 0)) return "Escribe los años que tendrás el coche.";
if (n("venta") > n("compra")) return "El valor de venta no puede ser mayor que el precio de compra.";
var comb = km * n("cons") / 100 * n("pc");
var amort = (n("compra") - n("venta")) / a;
var neum = km / 40000 * n("neum");
var fijos = n("seg") + n("imp") + n("mant") + n("park");
var total = comb + amort + neum + fijos;
return [
  ["Coste real por kilómetro", total / km, "eur"],
  ["Solo combustible por kilómetro", comb / km, "eur"],
  ["Gasto variable por km (combustible y neumáticos)", (comb + neum) / km, "eur"],
  ["Coste total al año", total, "eur0"],
  ["Coste al mes", total / 12, "eur0"],
  ["Pérdida de valor al año", amort, "eur0"],
  ["Lo que más pesa", [["el combustible", comb], ["la pérdida de valor", amort], ["los gastos fijos (seguro, impuesto, mantenimiento)", fijos]].sort(function (x, y) { return y[1] - x[1]; })[0][0], "texto"],
];
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Sumamos todos los gastos de un año y los dividimos entre los kilómetros que haces:</p>
<code class="formula">Coste por km = (combustible + pérdida de valor + neumáticos + seguro + impuesto + mantenimiento + aparcamiento) ÷ km al año</code>
<ul>
<li><strong>Combustible:</strong> km × consumo ÷ 100 × precio.</li>
<li><strong>Pérdida de valor:</strong> (precio de compra − precio de venta) ÷ años. Es el gasto que más se olvida y muchas veces el mayor.</li>
<li><strong>Neumáticos:</strong> suponemos que un juego dura unos 40.000 km.</li>
</ul>
<h2>Ejemplo</h2>
<p>Con 15.000 km al año, 6,5 L/100 km a 1,50 €/L (1.462,50 €), un coche de 22.000 € que venderás por 7.000 € en 10 años (1.500 € al año), neumáticos (131,25 €), seguro, impuesto y mantenimiento (1.000 €): unos 4.094 € al año, <strong>0,27 € por kilómetro</strong>. Solo el combustible son 0,10 €/km.</p>
<h2>Para qué sirve cada cifra</h2>
<ul>
<li>El <strong>coste real</strong> sirve para decidir si te compensa tener coche o comparar con el transporte público, el renting o el carsharing.</li>
<li>El <strong>gasto variable</strong> es lo que de verdad cuesta hacer un viaje más con un coche que ya tienes: es el que se suele usar para compartir gastos.</li>
</ul>
""",
        "faq": [
            ("¿Cuánto se paga por kilómetro en un viaje compartido?", "Lo justo es repartir el gasto variable (combustible, peajes y un poco de desgaste): con un coche normal, unos 0,08 a 0,12 € por kilómetro en total, a repartir entre los ocupantes."),
            ("¿Por qué me sale tan caro el kilómetro?", "Porque los gastos fijos y la pérdida de valor se pagan aunque no uses el coche. Si haces pocos kilómetros al año, cada uno sale mucho más caro."),
            ("¿Sirve para un coche eléctrico?", "Sí: pon el consumo en kWh/100 km y el precio de la electricidad en €/kWh. Si cargas en casa y en electrolineras, usa un precio medio."),
        ],
        "relacionadas": ["coste-coche-al-ano", "coste-viaje-coche", "renting-o-comprar-coche", "consumo-combustible"],
    },
{
        "slug": "raciones-tarta",
        "titulo": "Raciones de una tarta según el tamaño del molde",
        "titulo_seo": "Cuántas raciones salen de una tarta según el molde: redondo o rectangular",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas raciones salen de una tarta según el diámetro o las medidas del molde, y qué molde necesitas para un número de personas.",
        "palabras": ["raciones tarta", "cuantas raciones salen de una tarta", "tarta para 20 personas molde", "tamaño tarta personas", "molde 24 cm cuantas personas", "porciones tarta", "tarta rectangular raciones"],
        "intro": "Elige la forma del molde, escribe sus medidas y el tamaño de las raciones. También te decimos qué molde necesitas para las personas que vienen.",
        "campos": [
            {"id": "forma", "etiqueta": "Forma del molde", "tipo": "opciones", "valor": "red", "opciones": [("red", "Redondo"), ("cuad", "Cuadrado o rectangular")]},
            {"id": "a", "etiqueta": "Diámetro", "valor": 24, "min": 0, "paso": "any", "unidad": "cm",
             "segun": {"forma": {"red": "Diámetro", "cuad": "Largo"}}},
            {"id": "b", "etiqueta": "Ancho", "valor": 20, "min": 0, "paso": "any", "unidad": "cm",
             "segun": {"forma": {"red": None, "cuad": "Ancho"}}},
            {"id": "pisos", "etiqueta": "Moldes o pisos iguales", "valor": 1, "min": 1, "paso": 1},
            {"id": "rac", "etiqueta": "Tamaño de las raciones", "tipo": "opciones", "valor": 40, "opciones": [(25, "Pequeñas (bufé, boda, varios postres)"), (40, "Normales (cumpleaños)"), (60, "Generosas (postre único)")]},
            {"id": "pers", "etiqueta": "Personas que vienen", "valor": 15, "min": 0, "paso": 1},
        ],
        "calculo": r"""
var a = Number(v.a), b = Number(v.b), p = Math.floor(Number(v.pisos)) || 1, rac = Number(v.rac), n = Math.floor(Number(v.pers)) || 0;
if (!(a > 0)) return "Escribe las medidas del molde.";
var red = v.forma === "red";
if (!red && !(b > 0)) return "Escribe el ancho del molde.";
var area = red ? Math.PI * a * a / 4 : a * b;
var raciones = Math.floor(area * p / rac);
var r = [
  ["Raciones que salen", raciones, "int"],
  ["Superficie de la tarta (cm²)", area * p, "int"],
];
if (n > 0) {
  var necesaria = n * rac / p;
  if (red) r.push(["Diámetro de molde que necesitas para " + n + " personas (cm)", Math.ceil(Math.sqrt(necesaria * 4 / Math.PI)), "int"]);
  else r.push(["Molde cuadrado que necesitas para " + n + " personas (lado en cm)", Math.ceil(Math.sqrt(necesaria)), "int"]);
  r.push([raciones >= n ? "Te sobran raciones" : "Te faltan raciones", Math.abs(raciones - n), "int"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Calculamos la superficie de la tarta y la dividimos entre la superficie de cada ración:</p>
<code class="formula">Molde redondo: superficie = π × diámetro² ÷ 4</code>
<code class="formula">Raciones = superficie ÷ cm² por ración</code>
<p>Para una tarta de unos 5 a 8 cm de alto tomamos 25 cm² para raciones pequeñas, 40 cm² para las normales y 60 cm² para las generosas. Si la tarta es muy alta o de varios pisos, salen más raciones, porque los trozos pueden ser más estrechos.</p>
<h2>Ejemplo</h2>
<p>Un molde redondo de 24 cm tiene π × 24² ÷ 4 = 452 cm²: salen <strong>11 raciones normales</strong> de cumpleaños. Para 15 personas necesitarías un molde de unos 28 cm, o dos moldes más pequeños.</p>
<h2>Tamaños orientativos (raciones normales)</h2>
<ul>
<li>Molde de 18 cm: 6 raciones.</li>
<li>Molde de 20 cm: 7 a 8 raciones.</li>
<li>Molde de 24 cm: 11 raciones.</li>
<li>Molde de 28 cm: 15 raciones.</li>
<li>Bandeja de 30 × 40 cm: 30 raciones.</li>
</ul>
""",
        "faq": [
            ("¿Cuántas personas comen de una tarta de 20 cm?", "Unas 7 u 8 con raciones normales, 5 con raciones generosas y hasta 12 si se corta en trozos pequeños para un bufé."),
            ("¿Cómo saco más raciones de una tarta redonda?", "Córtala primero en un círculo interior de unos 10 cm menos de diámetro y luego en trozos: el anillo exterior y el centro dan raciones más regulares que los triángulos largos."),
            ("¿Puedo usar un molde distinto al de la receta?", "Sí: multiplica las cantidades por la relación entre las superficies. Por ejemplo, de 20 a 24 cm la superficie crece un 44 %, así que necesitas un 44 % más de masa."),
        ],
        "relacionadas": ["cantidad-comida-fiesta", "mesas-para-evento", "area-figuras", "regla-de-tres"],
    },
{
        "slug": "tiempo-descongelar",
        "titulo": "Cuánto tarda en descongelarse un pavo, carne o pescado",
        "titulo_seo": "Tiempo para descongelar pavo, carne o pescado en la nevera o en agua fría",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas horas tarda en descongelarse un pavo, un asado, carne o pescado en la nevera o en agua fría según su peso, y cuándo sacarlo del congelador.",
        "palabras": ["tiempo descongelar pavo", "cuanto tarda en descongelarse", "descongelar carne nevera horas", "descongelar pescado", "descongelar en agua fria", "cuando sacar el pavo del congelador", "descongelar cordero"],
        "intro": "Escribe el peso de la pieza y cómo la vas a descongelar. Te decimos cuántas horas necesita y cuándo tienes que sacarla del congelador.",
        "campos": [
            {"id": "kg", "etiqueta": "Peso de la pieza", "valor": 5, "min": 0, "paso": "any", "unidad": "kg"},
            {"id": "tipo", "etiqueta": "Tipo de pieza", "tipo": "opciones", "valor": "grande", "opciones": [
                ("grande", "Pieza grande y gruesa (pavo, pollo entero, pierna, asado)"),
                ("media", "Piezas medianas (filetes gruesos, muslos, lomo en trozos)"),
                ("fina", "Piezas finas (filetes, pescado en lomos, carne picada en capa fina)")]},
            {"id": "met", "etiqueta": "Cómo la descongelas", "tipo": "opciones", "valor": "nevera", "opciones": [
                ("nevera", "En la nevera (lo más seguro)"),
                ("agua", "En agua fría, en bolsa cerrada, cambiando el agua cada 30 min")]},
            {"id": "dia", "etiqueta": "Día en que la vas a cocinar", "tipo": "fecha", "valor": "hoy"},
            {"id": "hora", "etiqueta": "Hora a la que empiezas a cocinar", "valor": 13, "min": 0, "max": 23, "paso": 1, "unidad": "h"},
        ],
        "calculo": r"""
var kg = Number(v.kg);
if (!(kg > 0)) return "Escribe el peso de la pieza.";
var hkg = v.met === "nevera" ? { grande: 10, media: 7, fina: 5 }[v.tipo] : { grande: 1, media: 0.75, fina: 0.5 }[v.tipo];
var horas = kg * hkg;
if (v.met === "nevera" && v.tipo === "fina") horas = Math.max(horas, 6);
if (v.met === "agua" && v.tipo === "fina") horas = Math.max(horas, 0.5);
var r = [
  ["Tiempo de descongelación", horas, "horas"],
  ["En días", horas / 24, "num"],
];
var h = Math.floor(Number(v.hora));
if (v.dia && h >= 0 && h <= 23) {
  var fin = new Date(v.dia + "T00:00:00"); fin.setHours(h);
  var ini = new Date(fin.getTime() - Math.ceil(horas) * 3600000);
  var dias = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
  r.unshift(["Sácalo del congelador", dias[ini.getDay()] + " " + ini.getDate() + "/" + (ini.getMonth() + 1) + " a las " + ini.getHours() + ":00", "texto"]);
}
if (v.met === "agua" && kg > 5) r.push(["Aviso", "Con más de 5 kg el agua fría da mucho trabajo: mejor en la nevera", "texto"]);
r.push(["Después de descongelar", v.met === "nevera" ? "Puedes guardarlo en la nevera 1 o 2 días más antes de cocinarlo" : "Cocínalo enseguida: no lo vuelvas a guardar", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>El tiempo de descongelación depende sobre todo del peso y del grosor de la pieza:</p>
<code class="formula">Horas = kilos × horas por kilo</code>
<ul>
<li><strong>En la nevera</strong> (a unos 4 °C): unas 10 horas por kilo para piezas grandes como un pavo (24 horas por cada 2 a 2,5 kg, la regla habitual de las agencias de seguridad alimentaria), 7 h/kg para piezas medianas y 5 h/kg para piezas finas, con un mínimo de 6 horas.</li>
<li><strong>En agua fría</strong>, con la pieza en una bolsa cerrada y cambiando el agua cada 30 minutos: alrededor de 1 hora por kilo en piezas grandes y menos en las finas.</li>
</ul>
<p>No descongeles a temperatura ambiente: la superficie se calienta mientras el centro sigue congelado y las bacterias se multiplican. Es lo que recomiendan la Agencia Española de Seguridad Alimentaria (AESAN) y el Departamento de Agricultura de EE. UU.</p>
<h2>Ejemplo</h2>
<p>Un pavo de 5 kg tarda unas <strong>50 horas</strong> en la nevera: si lo quieres asar el día de Navidad a las 13:00, sácalo del congelador el 23 de diciembre a las 11:00. En agua fría tardaría unas 5 horas.</p>
""",
        "faq": [
            ("¿Se puede volver a congelar algo descongelado?", "Si se descongeló en la nevera y no ha pasado mucho tiempo, se puede, aunque pierde calidad. Si se descongeló en agua fría o en el microondas, cocínalo antes de volver a congelarlo."),
            ("¿Y en el microondas?", "Sirve para piezas pequeñas que vas a cocinar enseguida, con la función de descongelar. Para un pavo o un asado no: se cocinan los bordes antes de que se descongele el centro."),
            ("¿Puedo cocinar la carne congelada directamente?", "Sí, la mayoría de piezas se pueden cocinar sin descongelar, pero tardan alrededor de un 50 % más. En un pavo entero no es recomendable porque el interior tarda demasiado en llegar a una temperatura segura."),
        ],
        "relacionadas": ["tiempo-coccion-pavo", "cantidad-comida-fiesta", "a-que-hora-salir", "tiempo-coccion-huevos"],
    },
{
        "slug": "cuanto-medira-mi-hijo",
        "titulo": "Cuánto medirá mi hijo: estatura adulta según los padres",
        "titulo_seo": "Cuánto medirá mi hijo o mi hija de mayor: talla diana según los padres",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la estatura aproximada que tendrá tu hijo o tu hija de adulto a partir de la altura del padre y de la madre (talla diana familiar).",
        "palabras": ["cuanto medira mi hijo", "estatura adulta hijo", "talla diana", "altura de mi hijo de mayor", "calcular estatura futura", "cuanto medire", "talla genetica padres"],
        "intro": "Escribe la estatura del padre y de la madre biológicos y si es niño o niña. Es una estimación: la altura final también depende de la alimentación, el sueño y la salud.",
        "campos": [
            {"id": "sexo", "etiqueta": "Sexo del hijo o la hija", "tipo": "opciones", "valor": "nino", "opciones": [("nino", "Niño"), ("nina", "Niña")]},
            {"id": "padre", "etiqueta": "Estatura del padre", "valor": 178, "min": 100, "max": 230, "paso": "any", "unidad": "cm"},
            {"id": "madre", "etiqueta": "Estatura de la madre", "valor": 164, "min": 100, "max": 230, "paso": "any", "unidad": "cm"},
        ],
        "calculo": r"""
var p = Number(v.padre), m = Number(v.madre);
if (!(p >= 100 && p <= 230 && m >= 100 && m <= 230)) return "Escribe las estaturas en centímetros (entre 100 y 230).";
var t = v.sexo === "nino" ? (p + m + 13) / 2 : (p + m - 13) / 2;
return [
  ["Estatura adulta estimada (talla diana)", t, "num"],
  ["Lo más probable: desde (cm)", t - 8.5, "num"],
  ["Lo más probable: hasta (cm)", t + 8.5, "num"],
  ["En metros", (t / 100).toFixed(2).replace(".", ",") + " m", "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Usamos la <strong>talla diana familiar</strong> (método de Tanner), la fórmula que usan los pediatras para ver si un niño crece según lo esperable para su familia:</p>
<code class="formula">Niño: (estatura del padre + estatura de la madre + 13) ÷ 2</code>
<code class="formula">Niña: (estatura del padre + estatura de la madre − 13) ÷ 2</code>
<p>Los 13 cm son la diferencia media de estatura entre hombres y mujeres adultos. La gran mayoría de las personas (alrededor del 95 %) acaban midiendo entre 8,5 cm menos y 8,5 cm más que su talla diana.</p>
<h2>Ejemplo</h2>
<p>Con un padre de 178 cm y una madre de 164 cm, un hijo mediría unos (178 + 164 + 13) ÷ 2 = <strong>177,5 cm</strong>, probablemente entre 169 y 186 cm. Una hija mediría unos 164,5 cm.</p>
<h2>Qué más influye</h2>
<p>La genética explica la mayor parte de la estatura, pero también influyen una alimentación suficiente, dormir bien, la actividad física y algunas enfermedades. Si te preocupa cómo crece tu hijo, coméntalo con su pediatra: sus curvas de crecimiento dicen mucho más que esta fórmula.</p>
""",
        "faq": [
            ("¿Es fiable la talla diana?", "Es una estimación con un margen de unos ±8,5 cm. Sirve para hacerse una idea, no para predecir la estatura exacta."),
            ("¿Hasta qué edad se crece?", "Las chicas suelen dejar de crecer entre los 15 y los 17 años y los chicos entre los 17 y los 19, aunque algunos siguen creciendo un poco más."),
            ("¿Se puede saber mejor con una radiografía?", "Sí: la edad ósea, que se mira con una radiografía de la mano, permite al pediatra estimar mejor cuánto le queda por crecer."),
        ],
        "relacionadas": ["peso-ideal", "imc", "edad-bebe-semanas-meses", "cm-pulgadas"],
    },
{
        "slug": "hora-amanecer-atardecer",
        "titulo": "A qué hora amanece y anochece: horas de luz de cualquier día",
        "titulo_seo": "A qué hora amanece y se pone el sol hoy: horas de luz por ciudad y fecha",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la hora de salida y puesta del sol y las horas de luz de cualquier día en ciudades de España y Latinoamérica o en cualquier lugar del mundo.",
        "palabras": ["a que hora amanece", "hora puesta de sol", "a que hora anochece hoy", "horas de luz", "salida del sol madrid", "amanecer y atardecer", "cuantas horas de luz tiene el dia"],
        "intro": "Elige la ciudad y la fecha. Si tu ciudad no está, elige 'Otro lugar' y escribe sus coordenadas y su diferencia horaria con UTC.",
        "campos": [
            {"id": "ciudad", "etiqueta": "Ciudad", "tipo": "opciones", "valor": "madrid", "opciones": [
                ("madrid", "Madrid"), ("barcelona", "Barcelona"), ("valencia", "Valencia"), ("sevilla", "Sevilla"), ("malaga", "Málaga"),
                ("zaragoza", "Zaragoza"), ("bilbao", "Bilbao"), ("coruna", "A Coruña"), ("palma", "Palma"), ("laspalmas", "Las Palmas de Gran Canaria"),
                ("tenerife", "Santa Cruz de Tenerife"), ("mexico", "Ciudad de México"), ("bogota", "Bogotá"), ("lima", "Lima"),
                ("caracas", "Caracas"), ("buenosaires", "Buenos Aires"), ("montevideo", "Montevideo"), ("otra", "Otro lugar")]},
            {"id": "fecha", "etiqueta": "Fecha", "tipo": "fecha", "valor": "hoy"},
            {"id": "lat", "etiqueta": "Latitud (positiva al norte)", "valor": 40.4, "min": -90, "max": 90, "paso": "any",
             "segun": {"ciudad": {**{k: None for k in ["madrid", "barcelona", "valencia", "sevilla", "malaga", "zaragoza", "bilbao", "coruna", "palma", "laspalmas", "tenerife", "mexico", "bogota", "lima", "caracas", "buenosaires", "montevideo"]}, "otra": "Latitud (positiva al norte)"}}},
            {"id": "lon", "etiqueta": "Longitud (positiva al este, negativa al oeste)", "valor": -3.7, "min": -180, "max": 180, "paso": "any",
             "segun": {"ciudad": {**{k: None for k in ["madrid", "barcelona", "valencia", "sevilla", "malaga", "zaragoza", "bilbao", "coruna", "palma", "laspalmas", "tenerife", "mexico", "bogota", "lima", "caracas", "buenosaires", "montevideo"]}, "otra": "Longitud (positiva al este, negativa al oeste)"}}},
            {"id": "huso", "etiqueta": "Diferencia con UTC ese día", "valor": 1, "min": -12, "max": 14, "paso": "any", "unidad": "h",
             "segun": {"ciudad": {**{k: None for k in ["madrid", "barcelona", "valencia", "sevilla", "malaga", "zaragoza", "bilbao", "coruna", "palma", "laspalmas", "tenerife", "mexico", "bogota", "lima", "caracas", "buenosaires", "montevideo"]}, "otra": "Diferencia con UTC ese día (horas)"}}},
        ],
        "calculo": r"""
var C = {
  madrid: [40.4168, -3.7038, "es"], barcelona: [41.3874, 2.1686, "es"], valencia: [39.4699, -0.3763, "es"], sevilla: [37.3891, -5.9845, "es"],
  malaga: [36.7213, -4.4214, "es"], zaragoza: [41.6488, -0.8891, "es"], bilbao: [43.263, -2.935, "es"], coruna: [43.3623, -8.4115, "es"],
  palma: [39.5696, 2.6502, "es"], laspalmas: [28.1235, -15.4363, "can"], tenerife: [28.4636, -16.2518, "can"],
  mexico: [19.4326, -99.1332, -6], bogota: [4.711, -74.0721, -5], lima: [-12.0464, -77.0428, -5], caracas: [10.4806, -66.9036, -4],
  buenosaires: [-34.6037, -58.3816, -3], montevideo: [-34.9011, -56.1645, -3]
};
if (!v.fecha) return "Elige una fecha.";
var p = v.fecha.split("-").map(Number);
var lat, lon, tz;
var ultDom = function (a, mes) { var d = new Date(Date.UTC(a, mes + 1, 0)); return d.getUTCDate() - d.getUTCDay(); };
if (v.ciudad === "otra") {
  lat = Number(v.lat); lon = Number(v.lon); tz = Number(v.huso);
  if (!(lat >= -90 && lat <= 90 && lon >= -180 && lon <= 180)) return "Escribe una latitud entre −90 y 90 y una longitud entre −180 y 180.";
  if (!(tz >= -12 && tz <= 14)) return "La diferencia con UTC tiene que estar entre −12 y 14 horas.";
} else {
  var c = C[v.ciudad]; lat = c[0]; lon = c[1]; tz = c[2];
  if (typeof tz === "string") {
    var md = p[1] * 100 + p[2];
    var ver = md > 300 + ultDom(p[0], 2) && md < 1000 + ultDom(p[0], 9) || md === 300 + ultDom(p[0], 2);
    tz = (tz === "es" ? 1 : 0) + (ver ? 1 : 0);
  }
}
var rad = Math.PI / 180;
var sol = function (a, m, d) {
  var jd = Date.UTC(a, m - 1, d) / 86400000 + 2440587.5;
  var n = Math.ceil(jd - 2451545 + 0.0008);
  var J = n - lon / 360;
  var M = (357.5291 + 0.98560028 * J) % 360;
  var Cc = 1.9148 * Math.sin(M * rad) + 0.02 * Math.sin(2 * M * rad) + 0.0003 * Math.sin(3 * M * rad);
  var L = (M + Cc + 180 + 102.9372) % 360;
  var Jt = 2451545 + J + 0.0053 * Math.sin(M * rad) - 0.0069 * Math.sin(2 * L * rad);
  var sd = Math.sin(L * rad) * Math.sin(23.4397 * rad);
  var cd = Math.cos(Math.asin(sd));
  var cw = (Math.sin(-0.833 * rad) - Math.sin(lat * rad) * sd) / (Math.cos(lat * rad) * cd);
  return { t: Jt, cw: cw, w: cw >= -1 && cw <= 1 ? Math.acos(cw) / rad : null };
};
var hora = function (j) {
  var x = new Date((j - 2440587.5) * 86400000 + tz * 3600000);
  var h = x.getUTCHours(), mi = x.getUTCMinutes() + (x.getUTCSeconds() >= 30 ? 1 : 0);
  if (mi === 60) { mi = 0; h = (h + 1) % 24; }
  return h + ":" + (mi < 10 ? "0" : "") + mi;
};
var s = sol(p[0], p[1], p[2]);
var r = [];
if (s.w === null) {
  r.push(["Ese día", s.cw < -1 ? "El sol no se pone (sol de medianoche)" : "El sol no sale (noche polar)", "texto"]);
  r.push(["Horas de luz", s.cw < -1 ? 24 : 0, "horas"]);
  return r;
}
var luz = 2 * s.w / 15;
r.push(["Amanecer (salida del sol)", hora(s.t - s.w / 360), "texto"]);
r.push(["Atardecer (puesta del sol)", hora(s.t + s.w / 360), "texto"]);
var lm = Math.round(luz * 60);
r.push(["Horas de luz", Math.floor(lm / 60) + " h " + (lm % 60) + " min", "texto"]);
r.push(["Mediodía solar", hora(s.t), "texto"]);
var ay = new Date(Date.UTC(p[0], p[1] - 1, p[2] - 1));
var s2 = sol(ay.getUTCFullYear(), ay.getUTCMonth() + 1, ay.getUTCDate());
if (s2.w !== null) {
  var dif = Math.round((luz - 2 * s2.w / 15) * 60 * 10) / 10;
  r.push(["Luz respecto al día anterior", dif === 0 ? "Casi igual" : (dif > 0 ? "+" : "−") + Math.abs(dif).toFixed(1).replace(".", ",") + " min", "texto"]);
}
r.push(["Hora oficial usada", "UTC" + (tz >= 0 ? "+" : "−") + Math.abs(tz), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo lo calculamos</h2>
<p>Calculamos la posición del sol con las fórmulas astronómicas habituales (la "ecuación del amanecer"): a partir del día del año obtenemos la declinación del sol, y con la latitud sacamos el ángulo horario en el que el sol cruza el horizonte.</p>
<code class="formula">cos ω = (sen(−0,833°) − sen φ × sen δ) ÷ (cos φ × cos δ)</code>
<p>Donde φ es la latitud y δ la declinación del sol. Los −0,833° tienen en cuenta que el sol se ve cuando su borde superior asoma y que la atmósfera desvía la luz. Las horas de luz son 2 × ω ÷ 15.</p>
<p>Para las ciudades españolas aplicamos el horario de verano (del último domingo de marzo al último domingo de octubre). La precisión es de 1 o 2 minutos; las montañas o los edificios pueden retrasar el amanecer que ves.</p>
<h2>Ejemplo</h2>
<p>En Madrid, el 21 de junio el sol sale hacia las 6:45 y se pone hacia las 21:48: unas 15 horas de luz. El 21 de diciembre sale hacia las 8:34 y se pone hacia las 17:51: algo más de 9 horas y cuarto.</p>
""",
        "faq": [
            ("¿Por qué en Galicia anochece más tarde que en Barcelona?", "Porque toda la España peninsular usa la misma hora oficial, pero Galicia está unos 10 grados más al oeste: el sol pasa por allí unos 40 minutos más tarde."),
            ("¿Cuál es el día con menos luz del año?", "En el hemisferio norte es el solsticio de invierno, hacia el 21 de diciembre. Curiosamente, el día que antes anochece es unas dos semanas antes y el que más tarde amanece, unas dos semanas después."),
            ("¿Qué es el mediodía solar?", "Es el momento en que el sol está más alto en el cielo. En España, por el huso horario, cae hacia las 13:00 o 14:00 en invierno y hacia las 14:00 o 15:00 en verano."),
        ],
        "relacionadas": ["diferencia-horaria", "cuenta-atras", "distancia-entre-coordenadas", "coordenadas-gms-a-decimal"],
    },
{
        "slug": "pasos-a-calorias",
        "titulo": "Calorías según los pasos que das",
        "titulo_seo": "¿Cuántas calorías quemo con 10.000 pasos? Pasos a calorías",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántas calorías gastas andando según los pasos, tu altura, tu peso y el ritmo: kilómetros recorridos, tiempo y calorías.",
        "palabras": ["pasos a calorias", "calorias 10000 pasos", "cuantas calorias quemo andando", "pasos calorias peso", "calorias caminar pasos", "kcal pasos al dia"],
        "intro": "Escribe los pasos, tu altura, tu peso y el ritmo al que andas. Verás la distancia, el tiempo y las calorías aproximadas.",
        "campos": [
            {"id": "pasos", "etiqueta": "Pasos", "valor": 10000, "min": 0, "paso": 500},
            {"id": "alt", "etiqueta": "Altura", "valor": 170, "unidad": "cm", "min": 100, "max": 230, "paso": 1},
            {"id": "sexo", "etiqueta": "Sexo", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
            {"id": "peso", "etiqueta": "Peso", "valor": 70, "unidad": "kg", "min": 20, "max": 300, "paso": 1},
            {"id": "ritmo", "etiqueta": "Ritmo", "tipo": "opciones", "valor": "4.8",
             "opciones": [("3.2", "Paseo lento (3,2 km/h)"), ("4.8", "Normal (4,8 km/h)"), ("5.6", "Rápido (5,6 km/h)"), ("6.4", "Muy rápido (6,4 km/h)")]},
        ],
        "calculo": r"""
var N = Number(v.pasos), h = Number(v.alt), w = Number(v.peso), s = Number(v.ritmo);
if (!(N > 0)) return "Escribe los pasos.";
if (!(h >= 100 && h <= 230)) return "Escribe una altura entre 100 y 230 cm.";
if (!(w >= 20)) return "Escribe tu peso.";
var met = { "3.2": 2.8, "4.8": 3.5, "5.6": 4.3, "6.4": 5.0 }[String(v.ritmo)] || 3.5;
var z = h / 100 * (v.sexo === "m" ? 0.413 : 0.415), km = N * z / 1000, horas = km / s;
return [
  ["Calorías totales", met * w * horas, "int"],
  ["Calorías extra por andar (sin contar las de reposo)", (met - 1) * w * horas, "int"],
  ["Distancia (km)", km, "num"],
  ["Tiempo andando (minutos)", horas * 60, "int"],
  ["Longitud de tu paso (cm)", z * 100, "num"],
  ["Calorías por cada 1.000 pasos", met * w * horas / N * 1000, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se estima la longitud del paso a partir de la altura (un 41,5 % en hombres y un 41,3 % en mujeres) y con ella la distancia. Con el ritmo se saca el tiempo, y las calorías se calculan con el gasto energético de andar a esa velocidad (MET), según el Compendio de Actividades Físicas:</p>
<code class="formula">Calorías = MET × peso (kg) × horas</code>
<p>Los MET usados son 2,8 para paseo lento, 3,5 para ritmo normal, 4,3 para rápido y 5 para muy rápido. Las «calorías extra» restan lo que gastarías igualmente en reposo (1 MET).</p>
<h2>Ejemplo</h2>
<p>Un hombre de 1,70 m y 70 kg que da 10.000 pasos a ritmo normal recorre unos 7,1 km en 88 minutos y gasta unas 360 kcal, de las que unas 257 son extra por andar.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: el gasto real depende de la pendiente, el terreno, la forma física y de cada persona. Las pulseras y relojes usan fórmulas parecidas y también pueden equivocarse un 10-20 %.</p>
""",
        "faq": [
            ("¿Cuántas calorías son 10.000 pasos?", "Para una persona de unos 70 kg, entre 300 y 450 kcal según el ritmo y la altura."),
            ("¿Hay que dar 10.000 pasos al día?", "Es una cifra redonda que se popularizó, no un mínimo médico. La OMS recomienda al menos 150 minutos a la semana de actividad moderada, y andar a buen ritmo cuenta."),
            ("¿Gasto más andando rápido?", "Sí, por minuto bastante más; por kilómetro algo más, porque andar deprisa es menos eficiente."),
        ],
        "relacionadas": ["pasos-a-kilometros", "calorias-quemadas", "calorias-diarias", "ritmo-carrera"],
    },
    {
        "slug": "plazo-dias-habiles",
        "titulo": "Calculadora de plazos en días hábiles o naturales",
        "titulo_seo": "Calcular un plazo en días hábiles: fecha de vencimiento (administrativo y judicial)",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la fecha en que vence un plazo en días hábiles o naturales, sin sábados, domingos ni festivos, para trámites administrativos o judiciales.",
        "palabras": ["plazo dias habiles", "calcular dias habiles", "10 dias habiles", "fecha vencimiento plazo", "plazo administrativo", "plazo judicial agosto inhabil", "dias habiles desde notificacion"],
        "intro": "Elige la fecha de la notificación, el número de días y el tipo de plazo. Añade los festivos de tu comunidad y tu localidad para que el resultado sea exacto.",
        "campos": [
            {"id": "ini", "etiqueta": "Fecha de la notificación o publicación", "tipo": "fecha", "valor": "hoy"},
            {"id": "n", "etiqueta": "Días de plazo", "valor": 10, "unidad": "días", "min": 1, "max": 365, "paso": 1},
            {"id": "tipo", "etiqueta": "Tipo de plazo", "tipo": "opciones", "valor": "adm",
             "opciones": [("adm", "Días hábiles administrativos (sin sábados, domingos ni festivos)"), ("jud", "Días hábiles judiciales (además sin agosto ni 24 y 31 de diciembre)"), ("nat", "Días naturales")]},
            {"id": "fest", "etiqueta": "Festivos (dd/mm/aaaa, separados por comas)", "tipo": "texto",
             "valor": "01/01/2026, 06/01/2026, 03/04/2026, 01/05/2026, 15/08/2026, 12/10/2026, 01/11/2026, 08/12/2026, 25/12/2026",
             "ejemplo": "Vienen los festivos nacionales de 2026. Añade los de tu comunidad, tu localidad y 2027."},
        ],
        "calculo": r"""
var p = String(v.ini).split("-").map(Number);
if (p.length !== 3 || !p[0]) return "Elige la fecha de la notificación.";
var n = Math.round(Number(v.n));
if (!(n >= 1 && n <= 365)) return "Escribe un plazo entre 1 y 365 días.";
var F = {}, malos = 0;
String(v.fest).split(/[,;\s]+/).filter(function (x) { return x !== ""; }).forEach(function (x) {
  var q = x.split(/[\/\-.]/).map(Number);
  if (q.length === 3 && q[0] >= 1 && q[0] <= 31 && q[1] >= 1 && q[1] <= 12 && q[2] > 1900) F[q[2] + "-" + q[1] + "-" + q[0]] = 1; else malos++;
});
if (malos) return "Hay festivos mal escritos: usa el formato dd/mm/aaaa separados por comas.";
var d = new Date(Date.UTC(p[0], p[1] - 1, p[2]));
var habil = function (x) {
  var w = x.getUTCDay(), m = x.getUTCMonth() + 1, dd = x.getUTCDate();
  if (w === 0 || w === 6) return false;
  if (F[x.getUTCFullYear() + "-" + m + "-" + dd]) return false;
  if (v.tipo === "jud" && (m === 8 || (m === 12 && (dd === 24 || dd === 31)))) return false;
  return true;
};
var sig = function () { d = new Date(d.getTime() + 864e5); };
var inh = 0, cnt = 0;
if (v.tipo === "nat") {
  for (var k = 0; k < n; k++) sig();
  while (!habil(d)) { sig(); inh++; }
} else {
  while (cnt < n) { sig(); if (habil(d)) cnt++; else inh++; }
}
var dias = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
var meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
var ini = new Date(Date.UTC(p[0], p[1] - 1, p[2]));
var total = Math.round((d - ini) / 864e5);
return [
  ["El plazo termina el", dias[d.getUTCDay()] + ", " + d.getUTCDate() + " de " + meses[d.getUTCMonth()] + " de " + d.getUTCFullYear(), "texto"],
  ["Días naturales que pasan", total, "dias"],
  [v.tipo === "nat" ? "Días añadidos por acabar en día inhábil" : "Días inhábiles que no cuentan", inh, "dias"],
];
""",
        "explicacion": """
<h2>Cómo se cuenta un plazo</h2>
<p>Los plazos en días empiezan a contar <strong>el día siguiente</strong> a la notificación o publicación. Según el <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a30" rel="nofollow">artículo 30 de la Ley 39/2015</a>, si la norma no dice otra cosa, los plazos administrativos son en días hábiles, y no cuentan los sábados, los domingos ni los festivos. Si el plazo es en días naturales y el último día es inhábil, se pasa al primer día hábil siguiente.</p>
<p>En los juzgados, además, son inhábiles todo el mes de agosto y los días 24 y 31 de diciembre, según los <a href="https://www.boe.es/buscar/act.php?id=BOE-A-1985-12666#a182" rel="nofollow">artículos 182 y 183 de la Ley Orgánica del Poder Judicial</a>, salvo para actuaciones urgentes.</p>
<h2>Ejemplo</h2>
<p>Una notificación recibida el lunes 7 de diciembre de 2026 con 10 días hábiles administrativos: empieza a contar el martes 8, que es festivo, así que el primer día es el miércoles 9. Quitando los fines de semana, el plazo termina el martes 22 de diciembre.</p>
<h2>Los festivos</h2>
<p>La lista trae los nueve festivos nacionales de 2026 que publicó el BOE (Resolución de la Dirección General de Trabajo de 17 de octubre de 2025). Añade los festivos de tu comunidad autónoma y de tu municipio, y los del año siguiente si el plazo cruza de año. Cuenta como festivo el del lugar donde está el órgano ante el que haces el trámite.</p>
""",
        "faq": [
            ("¿Agosto es hábil para Hacienda o el ayuntamiento?", "Sí: agosto solo es inhábil en los juzgados. En los trámites administrativos cuenta como cualquier otro mes."),
            ("¿Y los plazos en meses?", "Se cuentan de fecha a fecha: un mes desde el 15 de marzo termina el 15 de abril. Si ese mes no tiene ese día, termina el último día del mes."),
            ("¿Hasta qué hora puedo presentar el último día?", "En el registro electrónico, hasta las 23:59 del último día. En los juzgados, el escrito puede presentarse hasta las 15:00 del día hábil siguiente al vencimiento."),
        ],
        "relacionadas": ["dias-laborables-hasta", "sumar-dias-fecha", "dias-entre-fechas", "dia-de-la-semana"],
    },
    {
        "slug": "cuanto-ahorro-teletrabajo",
        "titulo": "¿Cuánto ahorro teletrabajando?",
        "titulo_seo": "Cuánto ahorro teletrabajando: transporte, comida y tiempo al mes",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto dinero y cuántas horas ahorras al mes y al año teletrabajando, contando transporte, comida y el gasto extra de luz y calefacción en casa.",
        "palabras": ["cuanto ahorro teletrabajando", "ahorro teletrabajo", "teletrabajo gastos", "coste ir a la oficina", "ahorro trabajar desde casa", "teletrabajo luz calefaccion"],
        "intro": "Escribe cuántos días a la semana teletrabajas y lo que te cuesta cada día ir a la oficina. Verás lo que ahorras en dinero y en tiempo.",
        "campos": [
            {"id": "dias", "etiqueta": "Días de teletrabajo a la semana", "valor": 2, "unidad": "días", "min": 0, "max": 7, "paso": 1},
            {"id": "trans", "etiqueta": "Transporte de ida y vuelta por día", "valor": 6, "unidad": "€", "min": 0, "paso": 0.5, "ayuda": "Gasolina, aparcamiento o billetes. Si tienes abono mensual que pagarías igual, pon 0."},
            {"id": "fuera", "etiqueta": "Comida y cafés fuera por día", "valor": 10, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "casa", "etiqueta": "Comida en casa por día", "valor": 4, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "min", "etiqueta": "Tiempo de trayecto ida y vuelta", "valor": 60, "unidad": "min", "min": 0, "paso": 5},
            {"id": "extra", "etiqueta": "Gasto extra en casa por día (luz, calefacción)", "valor": 1.5, "unidad": "€", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var d = Number(v.dias);
if (!(d > 0 && d <= 7)) return "Escribe cuántos días teletrabajas a la semana (de 1 a 7).";
var dia = (Number(v.trans) || 0) + (Number(v.fuera) || 0) - (Number(v.casa) || 0) - (Number(v.extra) || 0);
var dm = d * 52 / 12, hm = dm * (Number(v.min) || 0) / 60;
return [
  [dia >= 0 ? "Ahorras al mes" : "Gastas de más al mes", Math.abs(dia * dm), "eur"],
  [dia >= 0 ? "Ahorras al año" : "Gastas de más al año", Math.abs(dia * d * 52), "eur"],
  ["Ahorro por cada día de teletrabajo", dia, "eur"],
  ["Horas de trayecto que ganas al mes", hm, "horas"],
  ["Horas que ganas al año", hm * 12, "horas"],
  ["Días de teletrabajo al mes", dm, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada día en casa te ahorras el transporte y la diferencia entre comer fuera y comer en casa, pero gastas algo más de luz, calefacción o aire acondicionado:</p>
<code class="formula">Ahorro por día = transporte + comida fuera − comida en casa − gasto extra en casa</code>
<p>Para pasarlo a meses se usan las 52 semanas del año entre 12 (unas 4,33 semanas por mes). Las vacaciones no se descuentan, así que la cifra anual es algo optimista.</p>
<h2>Ejemplo</h2>
<p>Con 2 días de teletrabajo a la semana, 6 € de transporte, 10 € de comida fuera, 4 € en casa y 1,5 € de gasto extra, ahorras 10,50 € por día: unos 91 € al mes y 1.092 € al año. Y ganas casi 9 horas al mes de trayecto.</p>
<h2>¿Quién paga los gastos del teletrabajo?</h2>
<p>Según la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2021-11472" rel="nofollow">Ley 10/2021 de trabajo a distancia</a>, la empresa debe compensar los gastos del trabajo a distancia cuando es regular (al menos el 30 % de la jornada en un periodo de tres meses). Cómo se calcula esa compensación lo fija el convenio o el acuerdo con la empresa.</p>
""",
        "faq": [
            ("¿Cuánto gasta de luz un día de teletrabajo?", "Un portátil y la iluminación gastan muy poco, unos céntimos. Lo que más pesa es la calefacción o el aire acondicionado, que puede subir a 1-3 € al día."),
            ("¿Me pueden quitar el plus de transporte si teletrabajo?", "Depende del convenio. Si el plus compensa el desplazamiento, muchos convenios lo reducen en proporción a los días sin ir."),
            ("¿Puedo deducir los gastos en la renta?", "Los asalariados no pueden deducir gastos de suministros de casa. Los autónomos que trabajan en casa sí pueden deducir una parte."),
        ],
        "relacionadas": ["coste-viaje-coche", "gastos-hormiga", "presupuesto-mensual", "coste-por-kilometro-coche"],
    },
    {
        "slug": "coste-calefaccion-pellets",
        "titulo": "Coste de calentar la casa con pellets, leña, gasóleo o gas",
        "titulo_seo": "Pellets, leña, gasóleo o gas: cuánto cuesta la calefacción al año",
        "categoria": "dia-a-dia",
        "descripcion": "Compara cuánto cuesta al año calentar tu casa con pellets, leña, gasóleo o gas natural, y cuántos sacos de pellets o litros de gasóleo necesitas.",
        "palabras": ["calefaccion pellets coste", "pellets o gasoil", "cuantos sacos de pellets al año", "leña o pellets", "coste calefaccion gasoleo", "comparar calefaccion pellets gas"],
        "intro": "Escribe el calor que necesita tu casa al año y el precio de cada combustible. Verás cuánto pagarías con cada uno y cuánto combustible necesitas.",
        "campos": [
            {"id": "dem", "etiqueta": "Calor que necesita la casa al año", "valor": 10000, "unidad": "kWh", "min": 0, "paso": 500, "ayuda": "Como orientación, entre 60 y 150 kWh por m² al año según el clima y el aislamiento."},
            {"id": "pp", "etiqueta": "Precio de los pellets", "valor": 0.4, "unidad": "€/kg", "min": 0, "paso": 0.01},
            {"id": "pl", "etiqueta": "Precio de la leña", "valor": 0.2, "unidad": "€/kg", "min": 0, "paso": 0.01},
            {"id": "pg", "etiqueta": "Precio del gasóleo de calefacción", "valor": 1.05, "unidad": "€/l", "min": 0, "paso": 0.01},
            {"id": "pn", "etiqueta": "Precio del gas natural (término de energía)", "valor": 0.09, "unidad": "€/kWh", "min": 0, "paso": 0.005},
        ],
        "calculo": r"""
var D = Number(v.dem);
if (!(D > 0)) return "Escribe el calor que necesita la casa.";
var kp = D / (4.7 * 0.9), kl = D / (4.0 * 0.7), lg = D / (10 * 0.9), kn = D / 0.95;
var op = [["Pellets", kp * (Number(v.pp) || 0)], ["Leña", kl * (Number(v.pl) || 0)], ["Gasóleo", lg * (Number(v.pg) || 0)], ["Gas natural", kn * (Number(v.pn) || 0)]];
var m = op.filter(function (o) { return o[1] > 0; }).sort(function (a, b) { return a[1] - b[1]; })[0];
if (!m) return "Escribe al menos un precio.";
return [
  ["La opción más barata", m[0], "texto"],
  ["Coste al año con pellets", op[0][1], "eur0"],
  ["Coste al año con leña", op[1][1], "eur0"],
  ["Coste al año con gasóleo", op[2][1], "eur0"],
  ["Coste al año con gas natural", op[3][1], "eur0"],
  ["Pellets que necesitas (kg)", kp, "int"],
  ["Sacos de pellets de 15 kg", Math.ceil(kp / 15), "int"],
  ["Leña que necesitas (kg)", kl, "int"],
  ["Gasóleo que necesitas (litros)", lg, "int"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada combustible da una cantidad de energía por kilo o por litro (su poder calorífico), y cada aparato aprovecha solo una parte (su rendimiento). La cantidad de combustible necesaria es:</p>
<code class="formula">Combustible = calor necesario ÷ (poder calorífico × rendimiento)</code>
<p>Se usan valores típicos: pellets de 4,7 kWh/kg con un 90 % de rendimiento; leña seca de 4 kWh/kg en una estufa cerrada con un 70 %; gasóleo de 10 kWh/l con un 90 %, y gas natural en caldera de condensación con un 95 %.</p>
<h2>Ejemplo</h2>
<p>Una casa que necesita 10.000 kWh al año gastaría unos 2.364 kg de pellets (158 sacos de 15 kg), unos 946 € al año a 0,40 €/kg. Con gasóleo a 1,05 €/l serían 1.111 litros y unos 1.167 €; con gas natural a 0,09 €/kWh, unos 947 €; y con leña a 0,20 €/kg, unos 714 €.</p>
<h2>Lo que no incluye</h2>
<p>El gas natural tiene además un término fijo mensual, y todas las opciones tienen mantenimiento (limpieza de la estufa o la caldera, revisión obligatoria). Tampoco cuenta el precio del aparato ni el espacio para almacenar el combustible. Si la leña está húmeda, da mucho menos calor y ensucia más.</p>
""",
        "faq": [
            ("¿Cuántos sacos de pellets se gastan en un invierno?", "Una estufa en un salón suele gastar entre 1 y 2 sacos por semana. Una caldera que calienta toda la casa, de 100 a 200 sacos al año."),
            ("¿Cómo sé cuánto calor necesita mi casa?", "Mira tus facturas: si gastas 1.000 litros de gasóleo, son unos 9.000 kWh útiles. También aparece en el certificado energético."),
            ("¿Y la bomba de calor?", "Para compararla con la electricidad y el gas, usa la calculadora de gasto de calefacción."),
        ],
        "relacionadas": ["gasto-calefaccion", "duracion-bombona-butano", "precio-hora-luz", "consumo-electrico"],
    },
    {
        "slug": "alcohol-en-sangre",
        "titulo": "Calculadora de alcohol en sangre (orientativa)",
        "titulo_seo": "Tasa de alcohol en sangre y aire: cuánto tarda en bajar (fórmula de Widmark)",
        "categoria": "dia-a-dia",
        "descripcion": "Estima tu tasa de alcohol en sangre y en aire espirado según lo que has bebido, tu peso y las horas pasadas, y compárala con los límites de la DGT.",
        "palabras": ["alcohol en sangre", "tasa de alcoholemia", "calculadora alcoholemia", "cuanto tarda en bajar el alcohol", "formula widmark", "limite alcohol dgt", "puedo conducir despues de beber"],
        "intro": "Indica tu peso, sexo, cuántas bebidas has tomado y cuántas horas han pasado desde la primera. Es solo una estimación: si has bebido, no conduzcas.",
        "campos": [
            {"id": "sexo", "etiqueta": "Sexo", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
            {"id": "peso", "etiqueta": "Peso", "valor": 75, "unidad": "kg", "min": 30, "max": 250, "paso": 1},
            {"id": "canas", "etiqueta": "Cañas o botellines de cerveza (200 ml, 5 %)", "valor": 3, "min": 0, "paso": 1},
            {"id": "vinos", "etiqueta": "Copas de vino o cava (150 ml, 12 %)", "valor": 1, "min": 0, "paso": 1},
            {"id": "cubatas", "etiqueta": "Copas de destilado o cubatas (50 ml, 40 %)", "valor": 0, "min": 0, "paso": 1},
            {"id": "chupitos", "etiqueta": "Chupitos (30 ml, 40 %)", "valor": 0, "min": 0, "paso": 1},
            {"id": "horas", "etiqueta": "Horas desde la primera bebida", "valor": 1, "unidad": "horas", "min": 0, "paso": 0.5},
            {"id": "tipo", "etiqueta": "Tipo de conductor", "tipo": "opciones", "valor": "gen", "opciones": [("gen", "General"), ("nov", "Novel (menos de 2 años de carné)"), ("pro", "Profesional")]},
        ],
        "calculo": r"""
var p = Number(v.peso), h = Number(v.horas) || 0;
if (!(p >= 30)) return "Escribe tu peso.";
if (h < 0) return "Las horas no pueden ser negativas.";
var g = (Number(v.canas) || 0) * 8 + (Number(v.vinos) || 0) * 14.4 + (Number(v.cubatas) || 0) * 16 + (Number(v.chupitos) || 0) * 9.6;
if (!(g > 0)) return "Indica al menos una bebida.";
var r = v.sexo === "m" ? 0.55 : 0.68, b = 0.15;
var pico = g / (p * r), ahora = Math.max(0, pico - b * h);
var lim = v.tipo === "gen" ? 0.5 : 0.3;
var ver;
if (ahora <= 0) ver = "El alcohol ya se habría eliminado según la estimación, pero cada cuerpo es distinto";
else if (ahora > 1.2) ver = "Muy por encima del límite: además de la multa, puede ser delito. No conduzcas";
else if (ahora > lim) ver = "Por encima del límite legal: no conduzcas";
else ver = "Por debajo del límite legal, pero ya afecta a los reflejos: lo seguro es no conducir";
return [
  ["Tasa estimada en sangre ahora", ahora.toLocaleString("es-ES", {maximumFractionDigits: 2}) + " g/l", "texto"],
  ["Tasa estimada en aire espirado", (ahora / 2).toLocaleString("es-ES", {maximumFractionDigits: 2}) + " mg/l", "texto"],
  ["Veredicto", ver, "texto"],
  ["Tu límite legal", lim.toLocaleString("es-ES") + " g/l en sangre (" + (lim / 2).toLocaleString("es-ES") + " mg/l en aire)", "texto"],
  ["Horas que faltan para bajar del límite", Math.max(0, (ahora - lim) / b), "horas"],
  ["Horas que faltan para eliminarlo del todo", ahora / b, "horas"],
  ["Alcohol puro tomado", g, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usa la <strong>fórmula de Widmark</strong>, la más conocida para estimar la alcoholemia. Primero se calculan los gramos de alcohol puro de cada bebida (mililitros × graduación × 0,8, la densidad del alcohol): una caña de 200 ml al 5 % tiene 8 g, una copa de vino de 150 ml al 12 % unos 14,4 g y un cubata con 50 ml de destilado al 40 % unos 16 g. Después:</p>
<code class="formula">Tasa (g/l) = gramos de alcohol ÷ (peso × r) − 0,15 × horas</code>
<p>El factor <em>r</em> es la parte del cuerpo donde se reparte el alcohol: 0,68 en hombres y 0,55 en mujeres. El cuerpo elimina unos 0,15 g/l por hora, aunque varía entre 0,1 y 0,2 según la persona. La tasa en aire espirado, la que mide el etilómetro, es la mitad de la tasa en sangre expresada en mg/l.</p>
<h2>Límites de la DGT</h2>
<p>Según la <a href="https://www.dgt.es/comunicacion/notas-de-prensa/20260713-intensificacion-controles-alcohol-drogas/" rel="nofollow">DGT (2026)</a>, la tasa máxima es de 0,5 g/l en sangre (0,25 mg/l en aire) para los conductores en general y de 0,3 g/l en sangre (0,15 mg/l en aire) para noveles y profesionales. Superar 0,60 mg/l en aire es delito. Los menores de edad no pueden conducir con ninguna cantidad de alcohol.</p>
<h2>Ejemplo</h2>
<p>Un hombre de 75 kg que toma 3 cañas y una copa de vino (38,4 g de alcohol) llega a unos 0,75 g/l. Una hora después de empezar estaría en unos 0,6 g/l: por encima del límite general, y tardaría más de 4 horas en eliminarlo del todo.</p>
<h2>Importante</h2>
<p>Es una estimación: la tasa real depende de si has comido, de la rapidez con que bebes, de tu metabolismo y de la medicación. No sirve para decidir si puedes conducir. La única tasa segura al volante es 0,0.</p>
""",
        "faq": [
            ("¿Cuánto tarda en bajar el alcohol?", "El cuerpo elimina de media unos 0,15 g/l por hora. Ni el café, ni la ducha, ni el ejercicio lo aceleran."),
            ("¿Cuántas cañas puedo tomar para conducir?", "No hay una cifra segura: depende del peso, el sexo, la comida y el tiempo. Cualquier cantidad de alcohol reduce los reflejos, así que lo único seguro es no beber si vas a conducir."),
            ("¿Qué diferencia hay entre g/l y mg/l?", "Los g/l miden el alcohol en sangre (análisis de sangre) y los mg/l en el aire espirado (etilómetro). En España se considera que 0,5 g/l en sangre equivalen a 0,25 mg/l en aire."),
        ],
        "relacionadas": ["distancia-de-frenado", "calorias-diarias", "peso-ideal", "a-que-hora-salir"],
    },
    {
        "slug": "talla-ropa-infantil",
        "titulo": "Talla de ropa infantil por edad y altura",
        "titulo_seo": "Talla de ropa de niño y bebé según la edad y la altura (tabla)",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula qué talla de ropa de bebé o niño comprar según su altura o su edad, con la tabla de tallas europea en centímetros.",
        "palabras": ["talla ropa infantil", "talla ropa bebe", "tabla tallas niños", "que talla usa un niño de 3 años", "talla 98 que edad", "tallas ropa niño por altura"],
        "intro": "Escribe la altura del niño o la niña. Si no la sabes, pon 0 y elige su edad. Verás la talla europea que le corresponde y la siguiente, por si quieres que le dure más.",
        "campos": [
            {"id": "alt", "etiqueta": "Altura del niño", "valor": 95, "unidad": "cm", "min": 0, "max": 180, "paso": 1, "ayuda": "Pon 0 si no la sabes y se usará la edad."},
            {"id": "edad", "etiqueta": "Edad (si no sabes la altura)", "tipo": "opciones", "valor": "36", "opciones": [("0", "Recién nacido"), ("3", "3 meses"), ("6", "6 meses"), ("9", "9 meses"), ("12", "12 meses"), ("18", "18 meses"), ("24", "2 años"), ("36", "3 años"), ("48", "4 años"), ("60", "5 años"), ("72", "6 años"), ("84", "7 años"), ("96", "8 años"), ("108", "9 años"), ("120", "10 años"), ("132", "11 años"), ("144", "12 años"), ("156", "13 años"), ("168", "14 años")]},
        ],
        "calculo": r"""
var T = [[50, "0-1 meses"], [56, "1-2 meses"], [62, "2-3 meses"], [68, "3-6 meses"], [74, "6-9 meses"], [80, "9-12 meses"], [86, "12-18 meses"], [92, "18-24 meses"], [98, "3 años"], [104, "4 años"], [110, "5 años"], [116, "6 años"], [122, "7 años"], [128, "8 años"], [134, "9 años"], [140, "10 años"], [146, "11 años"], [152, "12 años"], [158, "13 años"], [164, "14 años"], [170, "15 años"], [176, "16 años"]];
var E = {"0": 50, "3": 62, "6": 68, "9": 74, "12": 80, "18": 86, "24": 92, "36": 98, "48": 104, "60": 110, "72": 116, "84": 122, "96": 128, "108": 134, "120": 140, "132": 146, "144": 152, "156": 158, "168": 164};
var a = Number(v.alt) || 0, usa = "la altura";
if (a <= 0) { a = E[String(v.edad)]; usa = "la edad (orientativo)"; }
if (!(a > 0)) return "Escribe la altura o elige la edad.";
if (a > 176) return "Con más de 176 cm ya usa tallas de adulto.";
var k = 0;
while (k < T.length - 1 && T[k][0] < a) k++;
var sig = T[Math.min(k + 1, T.length - 1)];
return [
  ["Talla recomendada", "Talla " + T[k][0] + " (" + T[k][1] + ")", "texto"],
  ["Talla siguiente, para que le dure más", "Talla " + sig[0] + " (" + sig[1] + ")", "texto"],
  ["Calculado según", usa, "texto"],
  ["Margen de crecimiento con la talla recomendada", T[k][0] - a, "num"],
];
""",
        "explicacion": """
<h2>Cómo funcionan las tallas infantiles</h2>
<p>En España y en casi toda Europa, la talla de la ropa de bebé y de niño es la <strong>altura en centímetros</strong> del niño al que le queda bien: una talla 98 es para un niño de hasta unos 98 cm. La edad que pone la etiqueta es solo una media. La calculadora busca la primera talla igual o mayor que la altura que escribes.</p>
<h2>Tabla de tallas</h2>
<p>50 (recién nacido), 56 (1-2 meses), 62 (2-3 meses), 68 (3-6 meses), 74 (6-9 meses), 80 (9-12 meses), 86 (12-18 meses), 92 (18-24 meses), 98 (3 años), 104 (4 años), 110 (5 años), 116 (6 años), 122 (7 años), 128 (8 años), 134 (9 años), 140 (10 años), 146 (11 años), 152 (12 años), 158 (13 años) y 164 (14 años).</p>
<h2>Ejemplo</h2>
<p>Un niño que mide 95 cm usa la talla 98, la de 3 años. Si quieres que le dure toda la temporada, la 104 le quedará algo grande al principio.</p>
<h2>Consejos</h2>
<p>Mide al niño descalzo y de pie contra la pared. Cada marca tiene su patrón, así que mira su tabla si está entre dos tallas. Para pantalones también cuenta la cintura, y para abrigos, el pecho.</p>
""",
        "faq": [
            ("¿Qué talla es un niño de 2 años?", "Suele usar la talla 92, para niños de hasta 92 cm. Si es alto para su edad, la 98."),
            ("¿Es mejor comprar una talla más?", "Para ropa de temporada o abrigos, sí: los niños crecen rápido. Para pijamas y ropa interior, mejor su talla."),
            ("¿Qué significa talla 3-6 meses?", "Es la talla 68: para bebés de unos 62 a 68 cm. La edad es orientativa: manda la altura."),
        ],
        "relacionadas": ["cuanto-medira-mi-hijo", "edad-bebe-semanas-meses", "coste-bebe-primer-ano", "talla-zapatos"],
    },
    {
        "slug": "multa-velocidad-dgt",
        "titulo": "Multa por exceso de velocidad (tabla DGT)",
        "titulo_seo": "Multa por exceso de velocidad: euros y puntos según la tabla de la DGT",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la multa y los puntos del carné por exceso de velocidad según el límite de la vía y la velocidad, con el cuadro oficial de la Ley de Tráfico.",
        "palabras": ["multa exceso velocidad", "multa velocidad dgt", "tabla multas velocidad", "cuantos puntos quitan por velocidad", "multa radar", "multas de trafico velocidad"],
        "intro": "Elige el límite de velocidad de la vía y escribe la velocidad que figura en la denuncia. Verás la multa, los puntos y el importe con pronto pago.",
        "campos": [
            {"id": "lim", "etiqueta": "Límite de velocidad de la vía", "tipo": "opciones", "valor": "120", "opciones": [("20", "20 km/h"), ("30", "30 km/h"), ("40", "40 km/h"), ("50", "50 km/h"), ("60", "60 km/h"), ("70", "70 km/h"), ("80", "80 km/h"), ("90", "90 km/h"), ("100", "100 km/h"), ("110", "110 km/h"), ("120", "120 km/h")]},
            {"id": "vel", "etiqueta": "Velocidad que figura en la denuncia", "valor": 155, "unidad": "km/h", "min": 0, "max": 400, "paso": 1, "ayuda": "Es la velocidad que queda tras descontar el margen de error del radar."},
        ],
        "calculo": r"""
var T = {20: [21, 41, 51, 61, 71], 30: [31, 51, 61, 71, 81], 40: [41, 61, 71, 81, 91], 50: [51, 71, 81, 91, 101], 60: [61, 91, 111, 121, 131], 70: [71, 101, 121, 131, 141], 80: [81, 111, 131, 141, 151], 90: [91, 121, 141, 151, 161], 100: [101, 131, 151, 161, 171], 110: [111, 141, 161, 171, 181], 120: [121, 151, 171, 181, 191]};
var L = Number(v.lim), s = Math.floor(Number(v.vel));
var t = T[L];
if (!t) return "Elige el límite de la vía.";
if (!(s > 0)) return "Escribe la velocidad.";
if (s < t[0]) return [["Resultado", "No superas el límite: no hay multa", "texto"]];
var M = [[100, 0, "Grave"], [300, 2, "Grave"], [400, 4, "Grave"], [500, 6, "Grave"], [600, 6, "Muy grave"]];
var k = 0;
for (var j = 0; j < 5; j++) if (s >= t[j]) k = j;
var urb = L <= 50, delito = urb ? s > L + 60 : s > L + 80;
var r = [
  ["Multa", M[k][0], "eur0"],
  ["Puntos que se pierden", M[k][1], "int"],
  ["Tipo de infracción", M[k][2], "texto"],
  ["Con pronto pago (50 % de descuento)", M[k][0] / 2, "eur0"],
  ["Exceso sobre el límite", s - L, "num"],
];
if (delito) r.unshift(["Atención", "Superas el límite en más de " + (urb ? 60 : 80) + " km/h: puede ser delito (art. 379 del Código Penal), con penas de prisión, multa o trabajos y retirada del carné", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las multas por exceso de velocidad están en el <strong>anexo IV del <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722" rel="nofollow">Real Decreto Legislativo 6/2015</a></strong> (Ley de Tráfico), vigente en 2026. Según el límite de la vía y la velocidad, la sanción es de 100 € sin puntos, 300 € y 2 puntos, 400 € y 4 puntos, 500 € y 6 puntos, o 600 € y 6 puntos (infracción muy grave).</p>
<h2>Tabla para 120 km/h</h2>
<p>De 121 a 150 km/h: 100 €. De 151 a 170: 300 € y 2 puntos. De 171 a 180: 400 € y 4 puntos. De 181 a 190: 500 € y 6 puntos. Desde 191: 600 € y 6 puntos. En vía urbana a 50 km/h: de 51 a 70, 100 €; de 71 a 80, 300 €; de 81 a 90, 400 €; de 91 a 100, 500 €; desde 101, 600 €.</p>
<h2>Pronto pago y delito</h2>
<p>Si pagas en los 20 días naturales siguientes a la notificación, la multa se reduce a la mitad, aunque renuncias a recurrir; los puntos se pierden igualmente. Circular a más de 60 km/h por encima del límite en vía urbana o a más de 80 km/h en interurbana es delito contra la seguridad vial.</p>
<h2>Ejemplo</h2>
<p>A 155 km/h en una autovía limitada a 120: 300 € y 2 puntos, que se quedan en 150 € con pronto pago.</p>
""",
        "faq": [
            ("¿Cuánto es la multa por ir a 140 en una vía de 120?", "100 € y ningún punto (50 € con pronto pago). Desde 151 km/h ya son 300 € y 2 puntos."),
            ("¿Qué velocidad cuenta, la del radar o la de mi velocímetro?", "La de la denuncia, que es la medida por el radar después de descontar su margen de error."),
            ("¿El pronto pago también evita perder puntos?", "No. El pronto pago solo reduce la multa a la mitad; los puntos se descuentan igual cuando la sanción es firme."),
        ],
        "relacionadas": ["distancia-de-frenado", "velocidad-media", "a-que-hora-salir", "coste-viaje-coche"],
    },
    {
        "slug": "ahorro-reductor-caudal-ducha",
        "titulo": "Ahorro con un reductor de caudal o una ducha eficiente",
        "titulo_seo": "Cuánto ahorras con un reductor de caudal o una alcachofa de ducha eficiente: agua, energía y euros",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánta agua, energía y dinero ahorras al año con un reductor de caudal o una alcachofa de ducha eficiente según los minutos y las duchas.",
        "palabras": ["ahorro reductor de caudal", "alcachofa ducha ahorro agua", "cuanto ahorro con un reductor de caudal", "ducha eficiente ahorro", "litros por minuto ducha", "ahorrar agua caliente ducha", "perlizador ducha ahorro"],
        "intro": "Pon el caudal de tu ducha ahora y con el reductor (puedes medirlo llenando un cubo durante 10 segundos), los minutos de cada ducha y las duchas al día en casa, y los precios del agua y de la energía con que calientas el agua.",
        "campos": [
            {"id": "q1", "etiqueta": "Caudal de la ducha ahora", "valor": 12, "paso": "any", "min": 0, "unidad": "l/min"},
            {"id": "q2", "etiqueta": "Caudal con el reductor o la alcachofa nueva", "valor": 7, "paso": "any", "min": 0, "unidad": "l/min"},
            {"id": "min", "etiqueta": "Minutos de cada ducha", "valor": 7, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "n", "etiqueta": "Duchas al día en casa", "valor": 3, "paso": "any", "min": 0},
            {"id": "pa", "etiqueta": "Precio del agua (con saneamiento)", "valor": 2, "paso": "any", "min": 0, "unidad": "€/m³"},
            {"id": "pe", "etiqueta": "Precio de la energía para calentar el agua", "valor": 0.1, "paso": "any", "min": 0, "unidad": "€/kWh",
             "ayuda": "Gas natural: unos 0,06-0,10 €/kWh; electricidad: unos 0,12-0,25 €/kWh; con bomba de calor divide el precio de la luz entre 3."},
            {"id": "ren", "etiqueta": "Rendimiento del calentador", "valor": 90, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var q1 = +v.q1, q2 = +v.q2, mi = +v.min, n = +v.n, pa = +v.pa, pe = +v.pe, ren = v.ren / 100;
if (!(q1 > 0 && mi > 0 && n > 0)) return "Pon el caudal, los minutos y las duchas al día.";
if (!(q2 >= 0 && q2 < q1)) return "El caudal con el reductor tiene que ser menor que el de ahora.";
if (!(ren > 0)) return "Pon el rendimiento del calentador.";
var litros = (q1 - q2) * mi * n * 365;
var calientes = litros * (38 - 15) / (55 - 15);
var kwh = litros * 4.186 * (38 - 15) / 3600 / ren;
var eur = litros / 1000 * pa + kwh * pe;
return [["Ahorro al año", eur, "eur"], ["Agua ahorrada al año (litros)", litros, "int"],
        ["Energía ahorrada al año (kWh)", kwh, "int"], ["Ahorro en agua", litros / 1000 * pa, "eur"], ["Ahorro en energía", kwh * pe, "eur"],
        ["Litros de agua caliente a 55 °C que no gastas", calientes, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El reductor reduce los litros por minuto que salen por la alcachofa. El agua que dejas de gastar es:</p>
<code class="formula">litros al año = (caudal antes − caudal después) × minutos × duchas al día × 365</code>
<p>Además, esa agua ya no hay que calentarla. Se supone que el agua llega fría a unos 15 °C y te duchas a unos 38 °C. Calentar un litro de agua un grado cuesta 4,186 kJ, así que:</p>
<code class="formula">kWh = litros × 4,186 × (38 − 15) ÷ 3.600 ÷ rendimiento</code>
<h2>Ejemplo</h2>
<p>Pasar de 12 a 7 l/min, con 3 duchas de 7 minutos al día, ahorra 5 × 7 × 3 × 365 = <strong>38.325 litros al año</strong>. Calentarlos costaría 38.325 × 4,186 × 23 ÷ 3.600 ÷ 0,9 ≈ 1.139 kWh. Con el agua a 2 €/m³ y el gas a 0,10 €/kWh, el ahorro es de 77 € en agua y 114 € en energía: unos <strong>190 € al año</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Las alcachofas antiguas suelen dar de 12 a 20 litros por minuto y las eficientes, de 6 a 9. Para medir el caudal, llena un cubo durante 10 segundos con la ducha abierta del todo y multiplica los litros por 6. Si con el reductor te duchas más tiempo, el ahorro baja. Con un termo eléctrico, el ahorro en energía suele ser lo que más se nota.</p>
""",
        "faq": [
            ("¿Cuánto ahorra un reductor de caudal?", "Entre un 30 y un 50 % del agua de la ducha. En una casa de 3 personas pueden ser más de 30.000 litros al año y bastante energía para calentarla."),
            ("¿Cómo sé el caudal de mi ducha?", "Abre la ducha del todo sobre un cubo durante 10 segundos, mide los litros y multiplica por 6 para tener los litros por minuto."),
            ("¿Se nota menos presión con el reductor?", "Los buenos mezclan aire con el agua y el chorro se nota parecido. Con un calentador de gas antiguo, comprueba que sigue encendiéndose con el caudal reducido."),
        ],
        "relacionadas": ["ducha-o-banera", "consumo-agua-casa", "consumo-termo-electrico", "fuga-grifo-gotea-litros"],
    },
    {
        "slug": "fuga-grifo-gotea-litros",
        "titulo": "Agua que pierde un grifo que gotea",
        "titulo_seo": "Cuánta agua pierde un grifo que gotea al día y al año, y cuánto cuesta",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuántos litros de agua pierde un grifo que gotea al día, al mes y al año según las gotas por minuto, y cuánto te cuesta en la factura.",
        "palabras": ["grifo que gotea litros", "cuanta agua pierde un grifo que gotea", "gotas por minuto litros", "fuga de agua grifo coste", "goteo grifo al año", "cisterna que pierde agua", "calculadora fuga agua"],
        "intro": "Cuenta las gotas que caen en un minuto (o en 15 segundos y multiplica por 4) y pon cuántos grifos gotean y el precio del agua de tu factura.",
        "campos": [
            {"id": "g", "etiqueta": "Gotas por minuto", "valor": 30, "paso": "any", "min": 0},
            {"id": "n", "etiqueta": "Grifos que gotean", "valor": 1, "paso": 1, "min": 1},
            {"id": "ml", "etiqueta": "Volumen de cada gota", "valor": 0.25, "paso": "any", "min": 0, "unidad": "ml",
             "ayuda": "El Servicio Geológico de Estados Unidos (USGS) calcula con 0,25 ml por gota. Si las gotas son pequeñas, baja a 0,1 ml."},
            {"id": "p", "etiqueta": "Precio del agua (con saneamiento)", "valor": 2, "paso": "any", "min": 0, "unidad": "€/m³"},
        ],
        "calculo": r"""
var g = +v.g, n = Math.round(v.n), ml = +v.ml, p = +v.p;
if (!(g > 0 && n >= 1)) return "Pon las gotas por minuto y cuántos grifos gotean.";
if (!(ml > 0)) return "Pon el volumen de cada gota.";
var dia = g * ml * 60 * 24 * n / 1000, anio = dia * 365;
return [["Litros perdidos al año", anio, "int"], ["Litros perdidos al día", dia, "num"], ["Litros perdidos al mes", dia * 30, "int"],
        ["Coste al año", anio / 1000 * p, "eur"], ["Duchas de 60 litros que equivalen al año", anio / 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Basta con multiplicar las gotas por minuto por lo que ocupa cada gota y por los minutos del día:</p>
<code class="formula">litros al día = gotas por minuto × ml por gota × 1.440 ÷ 1.000<br>coste al año = litros al día × 365 ÷ 1.000 × precio del m³</code>
<p>El Servicio Geológico de Estados Unidos (USGS), en su calculadora de goteo, considera que en un galón caben 15.140 gotas: unos 0,25 ml por gota. El tamaño real depende del grifo, así que puedes cambiarlo.</p>
<h2>Ejemplo</h2>
<p>Un grifo que gotea 30 veces por minuto pierde 30 × 0,25 × 1.440 ÷ 1.000 = <strong>10,8 litros al día</strong>, unos <strong>3.940 litros al año</strong>. Con el agua a 2 €/m³ son unos 8 € al año por grifo.</p>
<h2>Cómo interpretarlo</h2>
<p>El dinero parece poco, pero el agua es mucha: lo mismo que unas 65 duchas al año. Si el grifo es de agua caliente, además pierdes la energía de calentarla. Una cisterna que pierde agua por la descarga gasta muchísimo más que un grifo que gotea: si oyes que se rellena sola, revísala. Para un goteo, casi siempre basta con cambiar la zapata, la junta o el cartucho del grifo.</p>
""",
        "faq": [
            ("¿Cuánta agua pierde un grifo que gotea?", "Con una gota por segundo, unos 21 litros al día y casi 8.000 litros al año."),
            ("¿Cuánto cuesta un grifo que gotea?", "Poco en dinero, unos 8-16 € al año por grifo con el agua a 2 €/m³, pero puede ser más si es de agua caliente."),
            ("¿Cómo arreglo un grifo que gotea?", "Cierra la llave de paso y cambia la zapata o la junta en los grifos de rosca, o el cartucho en los monomando."),
        ],
        "relacionadas": ["consumo-agua-casa", "ahorro-reductor-caudal-ducha", "ducha-o-banera"],
    },
{
        "slug": "coste-lavar-coche-casa-o-lavadero",
        "titulo": "Cuánto cuesta lavar el coche: en casa, en túnel o en lavadero a presión",
        "titulo_seo": "Coste de lavar el coche al año: en casa con cubo o manguera, en un túnel o en un lavadero a presión",
        "categoria": "dia-a-dia",
        "descripcion": "Compara cuánto te cuesta al año lavar el coche en casa, en un túnel de lavado o en un lavadero a presión, según tus precios y cuántas veces lo lavas.",
        "palabras": ["cuanto cuesta lavar el coche", "lavar coche en casa o lavadero", "precio tunel de lavado", "coste lavado coche al año", "litros agua lavar coche", "lavadero a presion precio", "lavar el coche con cubo"],
        "intro": "Pon cuántas veces lavas el coche al año y lo que te cuesta cada opción donde vives. Los precios que vienen puestos son solo orientativos: cámbialos por los tuyos.",
        "campos": [
            {"id": "n", "etiqueta": "Lavados al año", "valor": 24, "paso": 1, "min": 1},
            {"id": "met", "etiqueta": "Cómo lo lavas en casa", "tipo": "opciones", "valor": "cubo",
             "opciones": [("cubo", "Con cubos y esponja (unos 40 litros)"), ("mang", "Con manguera (unos 150 litros)")]},
            {"id": "pa", "etiqueta": "Precio del agua (con alcantarillado y depuración)", "valor": 2.5, "paso": "any", "min": 0, "unidad": "€/m³"},
            {"id": "prod", "etiqueta": "Champú, ceras y bayetas por lavado en casa", "valor": 2, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tun", "etiqueta": "Precio del túnel de lavado", "valor": 8, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pres", "etiqueta": "Gasto en el lavadero a presión por lavado", "valor": 4, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var n = +v.n, pa = +v.pa, prod = +v.prod, tun = +v.tun, pres = +v.pres;
if (!(n > 0)) return "Pon cuántas veces lavas el coche al año.";
if (!(pa >= 0 && prod >= 0 && tun >= 0 && pres >= 0)) return "Los precios no pueden ser negativos.";
var litros = v.met === "mang" ? 150 : 40;
var casa = litros / 1000 * pa + prod;
var op = [["en casa", casa * n], ["en el túnel", tun * n], ["en el lavadero a presión", pres * n]];
op.sort(function (a, b) { return a[1] - b[1]; });
return [["En casa, al año", casa * n, "eur"], ["En el túnel de lavado, al año", tun * n, "eur"],
        ["En el lavadero a presión, al año", pres * n, "eur"], ["Lo más barato", "Lavarlo " + op[0][0], "texto"],
        ["Ahorro frente a la opción más cara, al año", op[2][1] - op[0][1], "eur"],
        ["Agua que gastas en casa al año (litros)", litros * n, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El lavado en casa cuesta el agua más los productos. Con cubos y esponja se gastan unos 40 litros por lavado; con la manguera abierta, unos 150 litros o más. El túnel y el lavadero a presión cuestan lo que pagas cada vez (en el lavadero, la suma de las fichas o los minutos que usas).</p>
<code class="formula">casa = litros ÷ 1.000 × precio del agua (€/m³) + productos<br>coste al año = coste por lavado × lavados al año</code>
<h2>Ejemplo</h2>
<p>Con 24 lavados al año a cubo, agua a 2,5 €/m³ y 2 € de productos: 0,10 € de agua + 2 € = 2,10 € por lavado, <strong>50,40 € al año</strong>. En un túnel de 8 € serían 192 € y en un lavadero a presión de 4 €, 96 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El agua casi nunca es lo que más pesa: el coste en casa depende sobre todo de los productos. Ten en cuenta también el tiempo y que en muchos municipios está prohibido lavar el coche en la calle o en zonas comunes, porque el agua con jabón y aceite va al alcantarillado de lluvia; consulta la ordenanza de tu ayuntamiento. Los lavaderos tratan o recogen esa agua.</p>
""",
        "faq": [
            ("¿Cuánta agua se gasta al lavar el coche en casa?", "Con cubos, unos 40 litros; con la manguera abierta, de 150 a 300 litros según el tiempo."),
            ("¿Es más barato lavar el coche en casa?", "Normalmente sí, porque el agua cuesta muy poco; lo que más se paga son los productos. Pero no siempre está permitido, depende de tu municipio."),
            ("¿Cada cuánto conviene lavar el coche?", "Cada 2 a 4 semanas es lo habitual, y antes si tiene sal de la carretera, resina o excrementos de pájaros, que dañan la pintura."),
        ],
        "relacionadas": ["coste-coche-al-ano", "coste-por-kilometro-coche", "consumo-agua-casa"],
    },
    {
        "slug": "consumo-manta-electrica-anual",
        "titulo": "Cuánta luz gasta una manta eléctrica o un calientacamas",
        "titulo_seo": "Consumo de una manta eléctrica o un calientacamas: kWh y euros al año",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año usar una manta eléctrica, un calientacamas o un cojín eléctrico según la potencia, las horas y el nivel de calor.",
        "palabras": ["cuanto gasta una manta electrica", "consumo manta electrica", "calientacamas consumo", "manta electrica gasta mucho", "coste manta electrica al mes", "manta electrica o calefactor"],
        "intro": "Mira la potencia en la etiqueta de la manta o del mando (suele estar entre 60 y 150 W) y pon cuántas horas la usas. El nivel de calor cuenta: con el termostato, la resistencia no está encendida todo el rato.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de la manta", "valor": 100, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "h", "etiqueta": "Horas de uso al día", "valor": 2, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "d", "etiqueta": "Días al año que la usas", "valor": 120, "paso": 1, "min": 0, "max": 366, "unidad": "días"},
            {"id": "niv", "etiqueta": "Tiempo que calienta la resistencia", "valor": 70, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "ayuda": "A máxima potencia, el 100 %. En niveles bajos o cuando ya está caliente, el termostato la apaga a ratos: un 50-70 % es un valor razonable."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = +v.w, h = +v.h, d = +v.d, n = +v.niv / 100, p = +v.p;
if (!(w > 0)) return "Pon la potencia de la manta en vatios.";
if (!(h > 0 && h <= 24)) return "Las horas al día tienen que estar entre 0 y 24.";
if (!(d > 0)) return "Pon cuántos días al año la usas.";
if (!(n > 0 && n <= 1)) return "El tiempo que calienta tiene que estar entre 1 y 100 %.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var kwhDia = w / 1000 * h * n, kwh = kwhDia * d;
var cal = 2 * h * d * p;
return [["Coste al año", kwh * p, "eur"], ["Consumo al año", kwh, "num"], ["Coste por día de uso", kwhDia * p, "eur"],
        ["Coste al mes (30 días de uso)", kwhDia * 30 * p, "eur"],
        ["Lo que costaría un calefactor de 2.000 W las mismas horas", cal, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh al día = potencia (W) ÷ 1.000 × horas × % de tiempo que calienta<br>coste al año = kWh al día × días × precio del kWh</code>
<p>La comparación con el calefactor supone uno de 2.000 W funcionando a plena potencia las mismas horas, para que veas el orden de magnitud.</p>
<h2>Ejemplo</h2>
<p>Una manta de 100 W usada 2 horas al día, 120 días al año, calentando el 70 % del tiempo: 0,1 × 2 × 0,7 = 0,14 kWh al día, 16,8 kWh al año. Con la luz a 0,15 €/kWh, <strong>unos 2,52 € al año</strong>, poco más de 2 céntimos por noche. Un calefactor de 2.000 W las mismas horas gastaría unos 72 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Una manta eléctrica gasta muy poco porque calienta tu cuerpo directamente y no el aire de la habitación. Por eso es de las formas más baratas de no pasar frío en la cama o en el sofá. Para dormir, lo más seguro es calentar la cama antes y apagarla o usar el temporizador; sigue siempre las instrucciones del fabricante y no la uses si el cable o la tela están dañados.</p>
""",
        "faq": [
            ("¿Gasta mucho una manta eléctrica?", "No: una manta de 100 W un par de horas al día cuesta unos céntimos por noche y pocos euros por invierno."),
            ("¿Qué gasta más, una manta eléctrica o un calefactor?", "El calefactor, con mucha diferencia: suele tener entre 1.000 y 2.000 W, de 10 a 20 veces más que una manta."),
            ("¿Cuántos vatios tiene una manta eléctrica?", "Las individuales suelen tener entre 60 y 100 W y las de matrimonio, de 100 a 150 W. Mira la etiqueta."),
        ],
        "relacionadas": ["consumo-calefactor-electrico-anual", "consumo-electrodomesticos", "precio-hora-luz", "gasto-calefaccion"],
    },
    {
        "slug": "coste-taza-cafe-capsulas",
        "titulo": "Cuánto cuesta cada taza de café: cápsulas, grano o molido",
        "titulo_seo": "Coste por taza de café: cápsulas, cafetera superautomática o de goteo frente al bar",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula lo que te cuesta cada café en casa con cápsulas o con café en grano o molido, contando la cafetera, y cuánto ahorras frente a tomarlo en el bar.",
        "palabras": ["cuanto cuesta un cafe de capsula", "precio por taza cafe", "capsulas o cafetera superautomatica", "coste cafe en casa al año", "cafe en casa o en el bar", "precio kilo cafe capsulas"],
        "intro": "Elige cómo haces el café, pon lo que pagas por las cápsulas o por el paquete y lo que te costó la cafetera. Los precios que vienen puestos son orientativos.",
        "campos": [
            {"id": "tipo", "etiqueta": "Cómo haces el café", "tipo": "opciones", "valor": "cap",
             "opciones": [("cap", "Con cápsulas"), ("gra", "Con café en grano o molido (superautomática, goteo, italiana…)")]},
            {"id": "pc", "etiqueta": "Precio de cada cápsula", "valor": 0.35, "paso": "any", "min": 0, "unidad": "€",
             "segun": {"tipo": {"cap": "Precio de cada cápsula", "gra": None}}},
            {"id": "kg", "etiqueta": "Precio del café", "valor": 15, "paso": "any", "min": 0, "unidad": "€/kg",
             "segun": {"tipo": {"cap": None, "gra": "Precio del café"}}},
            {"id": "g", "etiqueta": "Gramos de café por taza", "valor": 7, "paso": "any", "min": 0, "unidad": "g",
             "ayuda": "Un espresso lleva de 7 a 9 g; una taza de café de goteo, unos 10 g. Una cápsula suele llevar de 5 a 7 g."},
            {"id": "maq", "etiqueta": "Precio de la cafetera", "valor": 100, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vida", "etiqueta": "Años que te durará", "valor": 4, "paso": "any", "min": 0.5, "unidad": "años"},
            {"id": "t", "etiqueta": "Cafés al día", "valor": 2, "paso": "any", "min": 0},
            {"id": "bar", "etiqueta": "Precio del café en el bar, para comparar", "valor": 1.5, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var cap = v.tipo !== "gra", g = +v.g, t = +v.t, maq = +v.maq, vida = +v.vida, bar = +v.bar;
if (!(t > 0)) return "Pon cuántos cafés tomas al día.";
if (!(g > 0)) return "Pon los gramos de café por taza.";
if (!(vida > 0)) return "Pon los años que te durará la cafetera.";
if (!(maq >= 0 && bar >= 0)) return "Los precios no pueden ser negativos.";
var cafe;
if (cap) { cafe = +v.pc; if (!(cafe > 0)) return "Pon el precio de cada cápsula."; }
else { if (!(+v.kg > 0)) return "Pon el precio del kilo de café."; cafe = +v.kg * g / 1000; }
var tazasAnio = t * 365, amort = maq / (vida * tazasAnio), taza = cafe + amort;
var r = [["Coste por taza", taza, "eur"], ["Café de cada taza", cafe, "eur"], ["Parte de la cafetera en cada taza", amort, "eur"],
         ["Coste al año", taza * tazasAnio, "eur"], ["Coste al año tomándolo en el bar", bar * tazasAnio, "eur"],
         ["Ahorro al año frente al bar", (bar - taza) * tazasAnio, "eur"]];
if (cap) r.push(["Precio del café de las cápsulas por kilo", cafe / g * 1000, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada taza cuesta el café que lleva más la parte de la cafetera que «gastas» en ella:</p>
<code class="formula">café por taza = precio de la cápsula, o precio del kilo × gramos ÷ 1.000<br>cafetera por taza = precio de la cafetera ÷ (años × cafés al día × 365)</code>
<p>La luz que gasta la cafetera es de unos pocos céntimos por día y no cambia la comparación; si quieres calcularla, usa la calculadora de consumo de una cafetera. Tampoco se cuentan la leche ni el azúcar, que valen igual en todos los casos.</p>
<h2>Ejemplo</h2>
<p>Con cápsulas a 0,35 € y una cafetera de 100 € que dura 4 años, tomando 2 cafés al día: 100 ÷ (4 × 730) = 0,034 € de cafetera por taza, <strong>0,38 € por café</strong> y unos 280 € al año. En el bar a 1,50 € serían 1.095 €. Y esas cápsulas de 7 g salen a 50 € el kilo de café.</p>
<h2>Cómo interpretarlo</h2>
<p>Las cápsulas son cómodas pero el café sale mucho más caro por kilo. Con café en grano, aunque la cafetera superautomática cueste más, cada taza suele salir más barata si tomas varios cafés al día, porque la máquina se reparte entre más tazas. Si tomas un café al día o menos, una cafetera barata (italiana, de goteo o de émbolo) es lo que menos cuesta.</p>
""",
        "faq": [
            ("¿Cuánto cuesta un café de cápsula?", "Entre 0,25 y 0,50 € por cápsula, según la marca, más unos céntimos de la cafetera."),
            ("¿Qué sale más barato, cápsulas o cafetera superautomática?", "Si tomas varios cafés al día, normalmente la superautomática, porque el café en grano cuesta mucho menos por kilo que el de las cápsulas."),
            ("¿Cuánto ahorro haciendo el café en casa?", "Con 2 cafés al día y el café del bar a 1,50 €, normalmente entre 700 y 900 € al año."),
        ],
        "relacionadas": ["consumo-cafetera-anual", "cafe-gramos-por-taza", "proporcion-cafe-agua", "coste-por-uso"],
    },
    {
        "slug": "agua-embotellada-o-grifo",
        "titulo": "¿Cuánto ahorras bebiendo agua del grifo en vez de embotellada?",
        "titulo_seo": "Agua embotellada o del grifo con filtro: coste al año y botellas que te ahorras",
        "categoria": "dia-a-dia",
        "descripcion": "Compara lo que gastas al año en agua embotellada con beber agua del grifo, con jarra filtrante u ósmosis, y cuántas botellas de plástico te ahorras.",
        "palabras": ["agua embotellada o del grifo", "cuanto cuesta el agua embotellada al año", "ahorro agua del grifo", "jarra filtrante compensa", "osmosis o agua embotellada", "precio litro agua grifo"],
        "intro": "Pon cuánta agua bebéis en casa, lo que te cuesta el litro embotellado y el precio del agua de tu factura. Si usas jarra filtrante u ósmosis, suma lo que gastas al año en filtros.",
        "campos": [
            {"id": "l", "etiqueta": "Agua que bebe cada persona al día", "valor": 1.5, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "n", "etiqueta": "Personas en casa", "valor": 3, "paso": 1, "min": 1},
            {"id": "pb", "etiqueta": "Precio del agua embotellada", "valor": 0.2, "paso": "any", "min": 0, "unidad": "€/litro",
             "ayuda": "En garrafas grandes suele estar entre 0,10 y 0,20 € el litro; en botellas de 1,5 litros, entre 0,20 y 0,40 €."},
            {"id": "pg", "etiqueta": "Precio del agua del grifo (con saneamiento)", "valor": 2, "paso": "any", "min": 0, "unidad": "€/m³"},
            {"id": "fil", "etiqueta": "Gasto en filtros o mantenimiento al año", "valor": 60, "paso": "any", "min": 0, "unidad": "€/año",
             "ayuda": "Pon 0 si bebes el agua del grifo tal cual. Una jarra filtrante con un cartucho al mes cuesta unos 50-70 € al año."},
        ],
        "calculo": r"""
var l = +v.l, n = Math.round(+v.n), pb = +v.pb, pg = +v.pg, fil = +v.fil;
if (!(l > 0 && n >= 1)) return "Pon cuánta agua bebe cada persona y cuántas personas sois.";
if (!(pb >= 0 && pg >= 0 && fil >= 0)) return "Los precios no pueden ser negativos.";
var litros = l * n * 365, emb = litros * pb, gri = litros / 1000 * pg + fil;
return [["Ahorro al año bebiendo agua del grifo", emb - gri, "eur"], ["Agua embotellada al año", emb, "eur"],
        ["Agua del grifo al año (con filtros)", gri, "eur"], ["Litros que bebéis al año", litros, "int"],
        ["Botellas de 1,5 litros que te ahorras al año", litros / 1.5, "int"],
        ["Precio por litro del grifo con filtros", gri / litros, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">litros al año = litros por persona al día × personas × 365<br>embotellada = litros × precio por litro<br>grifo = litros ÷ 1.000 × precio del m³ + filtros al año</code>
<p>El agua del grifo se paga por metros cúbicos (1 m³ = 1.000 litros), así que cada litro cuesta una fracción de céntimo aunque sumes la depuración y el alcantarillado.</p>
<h2>Ejemplo</h2>
<p>Tres personas que beben 1,5 litros al día son 1.642,5 litros al año. Embotellada a 0,20 € el litro cuesta 328,50 €. Del grifo, a 2 €/m³, son 3,29 €; con una jarra filtrante de 60 € al año, 63,29 €. <strong>Ahorras unos 265 € al año</strong> y unas 1.095 botellas de plástico.</p>
<h2>Cómo interpretarlo</h2>
<p>En España el agua del grifo es apta para el consumo y está controlada por las autoridades sanitarias; si no te gusta el sabor, normalmente se debe al cloro o a la cal, y una jarra filtrante o dejarla reposar en la nevera lo mejora. Si el filtro cuesta más que el agua embotellada que bebes, no compensa. En viviendas con tuberías muy antiguas, pregunta a tu ayuntamiento o a la empresa del agua por la calidad en tu zona.</p>
""",
        "faq": [
            ("¿Cuánto cuesta un litro de agua del grifo?", "Con el agua a unos 2 € el metro cúbico, unos 0,2 céntimos el litro: cien veces menos que la embotellada."),
            ("¿Compensa una jarra filtrante?", "En dinero sí frente al agua embotellada, aunque cuesta más que beberla del grifo tal cual. Cambia el cartucho cuando indique el fabricante."),
            ("¿Cuánto gasta una familia en agua embotellada al año?", "Tres personas que beben 1,5 litros al día gastan entre 160 y 650 € al año, según compren garrafas o botellas pequeñas."),
        ],
        "relacionadas": ["consumo-agua-casa", "agua-diaria", "coste-por-uso", "presupuesto-mensual"],
    },
    {
        "slug": "pilas-recargables-o-desechables",
        "titulo": "¿Compensan las pilas recargables? Ahorro frente a las desechables",
        "titulo_seo": "Pilas recargables o desechables: cuánto ahorras y cuándo compensan",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto te ahorras con pilas recargables y cargador frente a comprar pilas desechables, y en cuántos meses recuperas lo que cuestan.",
        "palabras": ["compensan las pilas recargables", "pilas recargables o alcalinas", "ahorro pilas recargables", "cuantas veces se recarga una pila", "pilas recargables merece la pena", "coste pilas al año"],
        "intro": "Pon cuántas pilas desechables gastas al año y lo que te cuestan, y el precio de las recargables y del cargador. Los precios que vienen puestos son orientativos.",
        "campos": [
            {"id": "n", "etiqueta": "Pilas desechables que gastas al año", "valor": 20, "paso": 1, "min": 0},
            {"id": "pd", "etiqueta": "Precio de cada pila desechable", "valor": 0.6, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pr", "etiqueta": "Precio de cada pila recargable", "valor": 3, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "car", "etiqueta": "Precio del cargador", "valor": 15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "k", "etiqueta": "Pilas que necesitas a la vez", "valor": 4, "paso": 1, "min": 1,
             "ayuda": "Las que llevan a la vez tus aparatos que más gastan (mando, juguetes, ratón…). Es el mínimo de recargables que tendrás que comprar."},
            {"id": "dur", "etiqueta": "Duración de una carga frente a una desechable", "valor": 100, "paso": "any", "min": 1, "unidad": "%",
             "ayuda": "En aparatos que gastan mucho (cámaras, juguetes con motor), una recargable aguanta lo mismo o más; en los de poco consumo, algo menos."},
            {"id": "ci", "etiqueta": "Recargas que aguanta cada pila", "valor": 300, "paso": 1, "min": 1,
             "ayuda": "Los fabricantes anuncian de 500 a 2.000 ciclos, pero en uso real conviene contar con menos."},
            {"id": "a", "etiqueta": "Años de la comparación", "valor": 5, "paso": "any", "min": 0.5, "unidad": "años"},
        ],
        "calculo": r"""
var n = +v.n, pd = +v.pd, pr = +v.pr, car = +v.car, k = Math.round(+v.k), dur = +v.dur / 100, ci = Math.round(+v.ci), a = +v.a;
if (!(n > 0)) return "Pon cuántas pilas desechables gastas al año.";
if (!(pd >= 0 && pr >= 0 && car >= 0)) return "Los precios no pueden ser negativos.";
if (!(k >= 1 && dur > 0 && ci >= 1 && a > 0)) return "Revisa las pilas a la vez, la duración, las recargas y los años.";
var desech = n * a * pd;
var cargas = n * a / dur;
var compradas = Math.max(k, Math.ceil(cargas / ci));
var luz = cargas * 0.004 * 0.15;
var rec = compradas * pr + car + luz;
var gastoMes = n * pd / 12, inicial = k * pr + car;
var r = [["Ahorro con recargables en " + String(a).replace(".", ",") + " años", desech - rec, "eur"],
         ["Gasto con pilas desechables", desech, "eur"], ["Gasto con recargables y cargador", rec, "eur"],
         ["Pilas recargables que tendrás que comprar", compradas, "int"], ["Recargas que harás en total", cargas, "int"]];
if (gastoMes > 0) r.push(["Meses para recuperar lo que cuestan", Math.ceil(inicial / gastoMes), "meses"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuenta cuántas pilas desechables gastarías en esos años y cuántas cargas de recargable harían falta para dar el mismo uso:</p>
<code class="formula">desechables = pilas al año × años × precio<br>cargas = pilas al año × años ÷ duración relativa<br>recargables a comprar = el mayor entre las que usas a la vez y cargas ÷ recargas que aguanta cada una<br>coste recargables = recargables × precio + cargador + luz</code>
<p>La luz de cada recarga es despreciable: una pila AA de 2.000 mAh guarda unos 2,4 Wh, así que se cuentan unos 4 Wh por carga con las pérdidas del cargador y la luz a 0,15 €/kWh, menos de un céntimo.</p>
<h2>Ejemplo</h2>
<p>Con 20 pilas al año a 0,60 €, en 5 años gastarías 60 € en desechables. Con 4 recargables de 3 € y un cargador de 15 €, que aguantan de sobra las 100 cargas, gastas unos 27 €: <strong>ahorras unos 33 €</strong> y recuperas lo que cuestan en unos 27 meses.</p>
<h2>Cómo interpretarlo</h2>
<p>Las recargables compensan en aparatos que gastan pilas a menudo: mandos de consola, juguetes, ratones y teclados inalámbricos, flashes o linternas. En aparatos que gastan muy poco (relojes de pared, mandos de la tele), una alcalina dura años y la recargable se descarga sola con el tiempo, así que no merece la pena. Las pilas usadas, de los dos tipos, se llevan a un punto de recogida.</p>
""",
        "faq": [
            ("¿Compensan las pilas recargables?", "Sí en aparatos que gastan muchas pilas: con unas 20 pilas al año recuperas lo que cuestan en un par de años."),
            ("¿Cuántas veces se puede recargar una pila?", "Las de níquel-metal hidruro (NiMH) se anuncian para 500 a 2.000 recargas; en uso real suelen durar varios cientos."),
            ("¿Dónde no conviene usar pilas recargables?", "En aparatos que gastan muy poco, como relojes o mandos de televisión, porque las recargables se descargan solas con el tiempo."),
        ],
        "relacionadas": ["coste-por-uso", "consumo-electrodomesticos", "presupuesto-mensual"],
    },
    {
        "slug": "tupper-o-comer-fuera",
        "titulo": "¿Cuánto ahorras llevando tupper al trabajo en vez de comer fuera?",
        "titulo_seo": "Llevar tupper o comer fuera: ahorro al mes y al año",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto gastas al año comiendo fuera en el trabajo y cuánto ahorras llevando tupper unos días o todos, según el menú y lo que te cuesta cocinar.",
        "palabras": ["cuanto ahorro llevando tupper", "tupper o comer fuera", "ahorro comer en casa trabajo", "gasto comer fuera al mes", "cuanto cuesta un tupper", "comer de tupper al año"],
        "intro": "Pon cuántos días comes en el trabajo, cuántos de ellos llevas tupper, lo que te cuesta comer fuera y lo que te sale cada tupper en ingredientes.",
        "campos": [
            {"id": "d", "etiqueta": "Días a la semana que comes en el trabajo", "valor": 5, "paso": 1, "min": 1, "max": 7},
            {"id": "t", "etiqueta": "De esos días, cuántos llevas tupper", "valor": 3, "paso": 1, "min": 0, "max": 7},
            {"id": "pf", "etiqueta": "Lo que pagas por comer fuera", "valor": 12, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pt", "etiqueta": "Coste de cada tupper en ingredientes", "valor": 2.5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "s", "etiqueta": "Semanas de trabajo al año", "valor": 46, "paso": 1, "min": 1, "max": 52,
             "ayuda": "Las 52 semanas menos las vacaciones y los festivos. Con un mes de vacaciones y los festivos, unas 46."},
        ],
        "calculo": r"""
var d = Math.round(+v.d), t = Math.round(+v.t), pf = +v.pf, pt = +v.pt, s = Math.round(+v.s);
if (!(d >= 1 && d <= 7)) return "Los días que comes en el trabajo tienen que estar entre 1 y 7.";
if (!(t >= 0 && t <= d)) return "Los días con tupper no pueden ser más que los días que comes en el trabajo.";
if (!(pf >= 0 && pt >= 0)) return "Los precios no pueden ser negativos.";
if (!(s >= 1 && s <= 52)) return "Las semanas tienen que estar entre 1 y 52.";
var act = s * (t * pt + (d - t) * pf), fuera = s * d * pf, tup = s * d * pt;
return [["Lo que gastas ahora al año", act, "eur"], ["Ahorro actual frente a comer siempre fuera", fuera - act, "eur"],
        ["Ahorro extra si llevas tupper todos los días", act - tup, "eur"], ["Gasto comiendo siempre fuera, al año", fuera, "eur"],
        ["Gasto llevando siempre tupper, al año", tup, "eur"], ["Lo que gastas ahora al mes", act / 12, "eur"],
        ["Ahorro por cada tupper", pf - pt, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">gasto al año = semanas × (días de tupper × coste del tupper + días fuera × precio de comer fuera)</code>
<p>Se compara tu situación actual con los dos extremos: comer siempre fuera y llevar siempre tupper. El gasto al mes es el del año dividido entre 12, para que lo compares con tu presupuesto.</p>
<h2>Ejemplo</h2>
<p>Si comes en el trabajo 5 días a la semana, llevas tupper 3 días (2,50 €) y los otros 2 comes un menú de 12 €, durante 46 semanas gastas 46 × (7,50 + 24) = <strong>1.449 € al año</strong>. Comiendo siempre fuera serían 2.760 €, así que ya ahorras 1.311 €; con tupper todos los días gastarías 575 €, 874 € menos.</p>
<h2>Cómo interpretarlo</h2>
<p>Cada tupper ahorra la diferencia entre el menú y los ingredientes, y se acumula rápido. Para calcular el coste de un tupper, divide lo que gastas en una compra para cocinar varias raciones entre el número de raciones. El tiempo de cocinar también cuenta: cocinar el fin de semana varias raciones de golpe y congelarlas lo reduce mucho.</p>
""",
        "faq": [
            ("¿Cuánto se ahorra llevando tupper?", "Con un menú de 12 € y un tupper de 2,50 €, unos 9,50 € por día: más de 2.000 € al año si lo llevas todos los días."),
            ("¿Cuánto cuesta hacer un tupper?", "Cocinando en casa, normalmente entre 1,50 y 4 € por ración, según los ingredientes."),
            ("¿Cuántas semanas se trabaja al año?", "Unas 46, descontando un mes de vacaciones y los festivos; ajusta el número a tu caso."),
        ],
        "relacionadas": ["precio-menu-del-dia", "presupuesto-mensual", "coste-por-uso"],
    },
    {
        "slug": "lavavajillas-o-a-mano",
        "titulo": "¿Qué sale más barato, el lavavajillas o fregar a mano?",
        "titulo_seo": "Lavavajillas o fregar a mano: agua, luz, dinero y tiempo al año",
        "categoria": "dia-a-dia",
        "descripcion": "Compara lo que gastas al año en agua, energía y detergente fregando a mano o con lavavajillas, contando lo que cuesta la máquina y el tiempo que ahorras.",
        "palabras": ["lavavajillas o fregar a mano", "que gasta mas agua lavavajillas o a mano", "compensa el lavavajillas", "cuanta agua se gasta fregando a mano", "coste fregar platos a mano", "ahorro lavavajillas"],
        "intro": "Piensa en una carga completa de lavavajillas y en lo que gastas para fregar esa misma vajilla a mano. Pon los datos de la etiqueta de tu lavavajillas y tus precios.",
        "campos": [
            {"id": "c", "etiqueta": "Cargas de vajilla a la semana", "valor": 5, "paso": "any", "min": 0},
            {"id": "lm", "etiqueta": "Agua para fregar una carga a mano", "valor": 60, "paso": "any", "min": 0, "unidad": "litros",
             "ayuda": "Depende mucho de cómo friegues: con el grifo abierto todo el rato pueden ser más de 100 litros; con dos barreños, de 20 a 40."},
            {"id": "cal", "etiqueta": "Parte del agua a mano que es caliente", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "ll", "etiqueta": "Agua del lavavajillas por ciclo", "valor": 10, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "kl", "etiqueta": "Energía del lavavajillas por ciclo", "valor": 0.9, "paso": "any", "min": 0, "unidad": "kWh",
             "ayuda": "La etiqueta energética da los kWh por 100 ciclos del programa eco: divide entre 100. Los programas intensivos gastan más."},
            {"id": "det", "etiqueta": "Pastilla o detergente por lavado", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "maq", "etiqueta": "Precio del lavavajillas", "valor": 450, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vida", "etiqueta": "Años que dura", "valor": 10, "paso": "any", "min": 1, "unidad": "años"},
            {"id": "min", "etiqueta": "Minutos fregando una carga a mano", "valor": 20, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "pa", "etiqueta": "Precio del agua (con saneamiento)", "valor": 2, "paso": "any", "min": 0, "unidad": "€/m³"},
            {"id": "pl", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var c = +v.c, lm = +v.lm, cal = +v.cal / 100, ll = +v.ll, kl = +v.kl, det = +v.det, maq = +v.maq, vida = +v.vida, mi = +v.min, pa = +v.pa, pl = +v.pl;
if (!(c > 0)) return "Pon cuántas cargas de vajilla friegas a la semana.";
if (!(lm >= 0 && ll >= 0 && kl >= 0 && det >= 0 && maq >= 0 && mi >= 0 && pa >= 0 && pl >= 0)) return "Ningún dato puede ser negativo.";
if (!(cal >= 0 && cal <= 1 && vida > 0)) return "Revisa el agua caliente y los años que dura.";
var n = c * 52;
var kwhMano = lm * cal * 35 * 1.163 / 1000 / 0.9;
var mano = lm / 1000 * pa + kwhMano * pl + 0.05;
var lav = ll / 1000 * pa + kl * pl + det, amort = maq / (vida * n);
return [["A mano, al año", mano * n, "eur"], ["Con lavavajillas, al año (sin contar la máquina)", lav * n, "eur"],
        ["Con lavavajillas, al año (con la máquina)", (lav + amort) * n, "eur"],
        ["Agua al año a mano", lm * n, "int"], ["Agua al año con lavavajillas", ll * n, "int"],
        ["Horas al año que te ahorra el lavavajillas", mi * n / 60, "horas"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada carga se suman el agua, la energía y el jabón:</p>
<code class="formula">a mano = litros × precio del agua + energía para calentar el agua caliente + 0,05 € de jabón<br>energía del agua caliente (kWh) = litros calientes × 35 °C × 1,163 ÷ 1.000 ÷ 0,9<br>lavavajillas = litros × precio del agua + kWh × precio de la luz + pastilla</code>
<p>Calentar un litro de agua un grado necesita 1,163 Wh. Se supone que el agua caliente sale a unos 35 °C más que la fría, de un termo eléctrico con un 90 % de rendimiento; con caldera de gas el coste suele ser algo menor. La máquina se reparte entre todos los lavados de su vida útil.</p>
<h2>Ejemplo</h2>
<p>Con 5 cargas a la semana (260 al año), fregando a mano con 60 litros, la mitad calientes, cada carga cuesta unos 0,37 € y al año unos 97 €. El lavavajillas, con 10 litros, 0,9 kWh y una pastilla de 0,15 €, cuesta 0,31 € por lavado, unos 79 € al año, o 124 € contando la máquina de 450 € a 10 años. A cambio ahorra unos 13.000 litros de agua y <strong>unas 87 horas al año</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>En agua, el lavavajillas casi siempre gana si lo pones lleno y en programa eco. En dinero, la diferencia es pequeña y depende de cómo friegues a mano; lo que de verdad ahorra es tiempo. No hace falta aclarar los platos con el grifo antes de meterlos: basta con retirar los restos, o se pierde la ventaja del agua.</p>
""",
        "faq": [
            ("¿Gasta más agua el lavavajillas o fregar a mano?", "Fregar a mano, casi siempre: un lavavajillas moderno usa unos 10 litros por ciclo y fregar la misma vajilla a mano suele necesitar varias veces más."),
            ("¿Compensa comprar un lavavajillas?", "En dinero la diferencia es pequeña, pero ahorra mucha agua y decenas de horas al año."),
            ("¿Cuánta luz gasta un lavado de lavavajillas?", "En programa eco, normalmente entre 0,6 y 1 kWh. La etiqueta energética da los kWh por 100 ciclos."),
        ],
        "relacionadas": ["coste-luz-por-ciclo-lavavajillas", "consumo-agua-casa", "consumo-electrodomesticos"],
    },
    {
        "slug": "consumo-tendedero-electrico",
        "titulo": "Cuánta luz gasta un tendedero eléctrico",
        "titulo_seo": "Consumo de un tendedero eléctrico: coste al año y comparación con la secadora",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y los euros que gasta un tendedero eléctrico según la potencia, las horas y las coladas, y compáralo con una secadora.",
        "palabras": ["cuanto gasta un tendedero electrico", "consumo tendedero electrico", "tendedero electrico o secadora", "tendedero termico consumo", "coste tendedero electrico al mes", "secar ropa en invierno coste"],
        "intro": "La potencia viene en la etiqueta del tendedero (suele estar entre 100 y 300 W). Pon cuántas horas lo enciendes en cada colada y cuántas coladas secas con él.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia del tendedero", "valor": 120, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "h", "etiqueta": "Horas encendido en cada colada", "valor": 4, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "s", "etiqueta": "Coladas a la semana", "valor": 3, "paso": "any", "min": 0},
            {"id": "sem", "etiqueta": "Semanas al año que lo usas", "valor": 26, "paso": 1, "min": 1, "max": 52},
            {"id": "sec", "etiqueta": "Consumo de una secadora por ciclo, para comparar", "valor": 2, "paso": "any", "min": 0, "unidad": "kWh",
             "ayuda": "Una secadora de bomba de calor gasta de 1 a 2 kWh por ciclo; una de condensación o de evacuación, de 3 a 5 kWh."},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = +v.w, h = +v.h, s = +v.s, sem = Math.round(+v.sem), sec = +v.sec, p = +v.p;
if (!(w > 0 && h > 0)) return "Pon la potencia y las horas de cada colada.";
if (!(s > 0 && sem >= 1)) return "Pon las coladas a la semana y las semanas que lo usas.";
if (!(sec >= 0 && p >= 0)) return "Los datos no pueden ser negativos.";
var kwhU = w / 1000 * h, usos = s * sem, kwh = kwhU * usos;
return [["Coste al año", kwh * p, "eur"], ["Consumo al año", kwh, "num"], ["Coste por colada", kwhU * p, "eur"],
        ["Lo que costaría con la secadora al año", sec * usos * p, "eur"],
        ["Ahorro al año frente a la secadora", (sec - kwhU) * usos * p, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh por colada = potencia (W) ÷ 1.000 × horas<br>coste al año = kWh por colada × coladas a la semana × semanas × precio del kWh</code>
<p>Se supone que el tendedero calienta a su potencia todo el tiempo que está encendido, que es lo habitual en los que no tienen termostato.</p>
<h2>Ejemplo</h2>
<p>Un tendedero de 120 W encendido 4 horas gasta 0,48 kWh por colada. Con 3 coladas a la semana durante 26 semanas son 37,4 kWh: <strong>unos 5,62 € al año</strong> con la luz a 0,15 €/kWh. Con una secadora de 2 kWh por ciclo serían 23,40 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El tendedero eléctrico gasta poco porque tiene poca potencia, pero seca despacio y cabe menos ropa. Ponerle una funda encima acelera el secado y gasta menos horas. Si lo usas en una habitación cerrada, la humedad de la ropa se queda en casa: ventila o usa un deshumidificador, que además ayuda a secar.</p>
""",
        "faq": [
            ("¿Gasta mucho un tendedero eléctrico?", "No: uno de 120 W encendido 4 horas gasta menos de 0,10 € por colada."),
            ("¿Qué gasta menos, un tendedero eléctrico o una secadora?", "Normalmente el tendedero, aunque una secadora de bomba de calor está cerca y seca mucho más rápido."),
            ("¿Cuánto tarda en secar la ropa un tendedero eléctrico?", "Entre 3 y 6 horas según la ropa y la habitación; con una funda, menos."),
        ],
        "relacionadas": ["coste-secadora-por-ciclo", "secado-ropa-tendedero-tiempo", "consumo-deshumidificador-anual", "consumo-electrodomesticos"],
    },
    {
        "slug": "coste-comida-desperdiciada",
        "titulo": "¿Cuánto dinero tiras al año en comida que acaba en la basura?",
        "titulo_seo": "Coste de la comida que tiras: dinero perdido al mes y al año en alimentos desperdiciados",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto dinero pierdes al mes y al año por la comida que acaba en la basura y cuánto ahorrarías tirando la mitad, según tu gasto en la compra.",
        "palabras": ["cuanto dinero tiro en comida", "coste desperdicio alimentario hogar", "comida que tiramos al año", "dinero perdido comida caducada", "ahorrar no tirando comida", "desperdicio de alimentos en casa"],
        "intro": "Pon lo que gastas al mes en la compra de comida y calcula qué parte acaba en la basura: lo que caduca en la nevera, las sobras que se pierden, la fruta que se pasa…",
        "campos": [
            {"id": "g", "etiqueta": "Gasto en la compra de comida al mes", "valor": 400, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "t", "etiqueta": "Parte de la comida que tiras", "valor": 10, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "ayuda": "Si no lo sabes, apunta durante dos semanas lo que tiras y lo que costó, y compáralo con lo que gastaste en esas semanas."},
            {"id": "r", "etiqueta": "Cuánto quieres reducirlo", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "a", "etiqueta": "Años para el total acumulado", "valor": 10, "paso": 1, "min": 1, "max": 50, "unidad": "años"},
        ],
        "calculo": r"""
var g = +v.g, t = +v.t / 100, r = +v.r / 100, a = Math.round(+v.a);
if (!(g > 0)) return "Pon lo que gastas en comida al mes.";
if (!(t >= 0 && t <= 1 && r >= 0 && r <= 1)) return "Los porcentajes tienen que estar entre 0 y 100.";
if (!(a >= 1)) return "Pon los años.";
var mes = g * t;
return [["Dinero que tiras al año", mes * 12, "eur"], ["Dinero que tiras al mes", mes, "eur"],
        ["Ahorro al año si lo reduces", mes * 12 * r, "eur"], ["Dinero tirado en " + a + " años", mes * 12 * a, "eur"],
        ["Ahorro en " + a + " años si lo reduces", mes * 12 * a * r, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">dinero tirado al mes = gasto en comida × % que tiras<br>ahorro al año = dinero tirado al mes × 12 × % que lo reduces</code>
<p>El total de varios años no tiene en cuenta que los precios suben, así que en la práctica sería algo mayor.</p>
<h2>Ejemplo</h2>
<p>Si gastas 400 € al mes en comida y tiras el 10 %, pierdes 40 € al mes: <strong>480 € al año</strong> y 4.800 € en 10 años. Tirando la mitad, ahorrarías 240 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo que más se tira en casa suele ser fruta, verdura, pan y lácteos. Ayuda hacer la lista de la compra mirando lo que ya tienes, colocar delante en la nevera lo que caduca antes, congelar lo que no vas a comer a tiempo y aprovechar las sobras. Recuerda la diferencia entre la fecha de caducidad (no consumir después) y la de consumo preferente (el alimento puede seguir siendo seguro, aunque pierda algo de calidad).</p>
""",
        "faq": [
            ("¿Cuánto dinero se tira en comida al año?", "Depende de cada casa: con 400 € de compra al mes, tirar un 10 % son 480 € al año."),
            ("¿Qué diferencia hay entre caducidad y consumo preferente?", "La fecha de caducidad marca hasta cuándo es seguro comerlo; la de consumo preferente, hasta cuándo mantiene su calidad, y pasada puede seguir siendo apto."),
            ("¿Cómo se tira menos comida?", "Planificando la compra, guardando bien los alimentos, congelando a tiempo y aprovechando las sobras."),
        ],
        "relacionadas": ["presupuesto-mensual", "tupper-o-comer-fuera", "coste-por-uso"],
    },
    {
        "slug": "coste-anual-colegio-hijo",
        "titulo": "Calculadora de lo que cuesta un hijo en el colegio al año",
        "titulo_seo": "¿Cuánto cuesta el colegio de un hijo al año? Comedor, libros, uniforme y extraescolares",
        "categoria": "dia-a-dia",
        "descripcion": "Suma lo que cuesta al año un hijo en el colegio: cuotas, comedor, libros, material, uniforme, extraescolares, transporte y excursiones, y lo que sale al mes.",
        "palabras": ["cuanto cuesta un hijo en el colegio", "gasto colegio al año", "coste curso escolar", "presupuesto vuelta al cole", "gasto comedor escolar al año", "coste colegio concertado al año", "gastos escolares por hijo"],
        "intro": "Pon lo que pagas cada mes y lo que pagas una vez al año por cada hijo. Si tienes una beca o una ayuda para libros o comedor, réstala. Verás el coste del curso, lo que supone al mes y el total con todos tus hijos.",
        "campos": [
            {"id": "cuota", "etiqueta": "Cuota mensual del colegio (aportación, enseñanza)", "valor": 0, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "comedor", "etiqueta": "Comedor al mes", "valor": 120, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "extra", "etiqueta": "Extraescolares y acogida al mes", "valor": 40, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "trans", "etiqueta": "Transporte escolar al mes", "valor": 0, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "meses", "etiqueta": "Meses de curso que pagas", "valor": 9, "paso": 1, "min": 0, "max": 12, "unidad": "meses"},
            {"id": "libros", "etiqueta": "Libros y licencias digitales", "valor": 250, "paso": "any", "min": 0, "unidad": "€/curso"},
            {"id": "mat", "etiqueta": "Material escolar", "valor": 80, "paso": "any", "min": 0, "unidad": "€/curso"},
            {"id": "unif", "etiqueta": "Uniforme, chándal y calzado", "valor": 0, "paso": "any", "min": 0, "unidad": "€/curso"},
            {"id": "otros", "etiqueta": "Excursiones, AMPA y otros", "valor": 100, "paso": "any", "min": 0, "unidad": "€/curso"},
            {"id": "beca", "etiqueta": "Becas y ayudas que recibes", "valor": 0, "paso": "any", "min": 0, "unidad": "€/curso"},
            {"id": "hijos", "etiqueta": "Hijos en el colegio", "valor": 1, "paso": 1, "min": 1, "unidad": "hijos"},
        ],
        "calculo": r"""
var meses = +v.meses, hijos = Math.max(1, Math.round(+v.hijos));
if (!(meses >= 0) || meses > 12) return "Pon cuántos meses de curso pagas, de 0 a 12.";
var mensual = (+v.cuota || 0) + (+v.comedor || 0) + (+v.extra || 0) + (+v.trans || 0);
var unaVez = (+v.libros || 0) + (+v.mat || 0) + (+v.unif || 0) + (+v.otros || 0);
var curso = mensual * meses + unaVez - (+v.beca || 0);
if (curso < 0) return "Las ayudas son mayores que el gasto: revisa los datos.";
var r = [["Coste del curso por hijo", curso, "eur"],
         ["Repartido en 12 meses", curso / 12, "eur"],
         ["Gastos mensuales del curso", mensual * meses, "eur"],
         ["Gastos de una vez (libros, material, uniforme…)", unaVez, "eur"]];
if (hijos > 1) r.splice(1, 0, ["Total con todos los hijos", curso * hijos, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman los gastos que pagas cada mes durante el curso y los que pagas una vez al año, y se restan las ayudas:</p>
<code class="formula">coste del curso = (cuota + comedor + extraescolares + transporte) × meses + libros + material + uniforme + otros − ayudas<br>al mes = coste del curso ÷ 12</code>
<h2>Ejemplo</h2>
<p>En un colegio público, con comedor a 120 € al mes y extraescolares a 40 € durante 9 meses (1.440 €), más 250 € de libros, 80 € de material y 100 € de excursiones y AMPA, el curso cuesta <strong>1.870 €</strong> por hijo, unos 155,83 € al mes repartido en todo el año.</p>
<h2>Cómo interpretarlo</h2>
<p>El comedor y las extraescolares suelen ser la mayor parte del gasto, así que conviene empezar por ahí si quieres ajustarlo. Muchas comunidades autónomas y ayuntamientos tienen becas de comedor y programas de préstamo o gratuidad de libros: consulta las convocatorias de tu comunidad. Septiembre concentra los gastos de una vez, así que es buena idea ir apartando dinero durante el verano.</p>
""",
        "faq": [
            ("¿Cuántos meses se paga el comedor escolar?", "Normalmente de septiembre a junio, aunque septiembre y junio suelen tener jornada reducida y en muchos colegios se pagan aparte o con otro precio. Pon el número de meses que pagas en tu caso."),
            ("¿Las cuotas del colegio concertado son obligatorias?", "En los colegios concertados la enseñanza en las etapas concertadas es gratuita y las aportaciones a fundaciones o asociaciones son voluntarias. Los servicios como el comedor, la acogida o las actividades extraescolares sí se pagan."),
            ("¿Puedo desgravar los gastos del colegio?", "Algunas comunidades autónomas tienen deducciones en el IRPF por gastos de libros, uniformes, enseñanza de idiomas o escuelas infantiles, con límites y requisitos de renta. Consulta las deducciones autonómicas de tu comunidad en la Agencia Tributaria."),
        ],
        "relacionadas": ["coste-bebe-primer-ano", "tupper-o-comer-fuera", "lista-compra-semanal", "talla-ropa-infantil"],
    },
    {
        "slug": "lavanderia-autoservicio-o-casa",
        "titulo": "Calculadora: ¿lavandería autoservicio o lavar en casa?",
        "titulo_seo": "¿Sale más barato la lavandería autoservicio o lavar y secar en casa?",
        "categoria": "dia-a-dia",
        "descripcion": "Compara lo que cuesta cada colada en una lavandería autoservicio con lavar y secar en casa (luz, agua, detergente y la máquina) y la diferencia al año.",
        "palabras": ["lavanderia autoservicio o lavadora en casa", "cuanto cuesta lavar en lavanderia", "coste colada lavanderia", "sale mas barato lavanderia o lavadora", "coste lavar y secar en casa", "lavanderia autoservicio precio al año", "comprar lavadora o ir a la lavanderia"],
        "intro": "Pon cuántas coladas haces a la semana, lo que cobra la lavandería por lavar y secar, y los datos de tu casa: luz, agua, detergente y lo que te costaron la lavadora y la secadora. Si no secas a máquina, elige que no.",
        "campos": [
            {"id": "sem", "etiqueta": "Coladas a la semana", "valor": 4, "paso": "any", "min": 0, "unidad": "coladas"},
            {"id": "seca", "etiqueta": "¿Secas a máquina?", "tipo": "opciones", "valor": "si", "opciones": [("si", "Sí, lavo y seco"), ("no", "No, solo lavo")]},
            {"id": "pl", "etiqueta": "Lavandería: precio del lavado", "valor": 5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ps", "etiqueta": "Lavandería: precio del secado", "valor": 4, "paso": "any", "min": 0, "unidad": "€",
             "segun": {"seca": {"si": "Lavandería: precio del secado", "no": None}}},
            {"id": "kl", "etiqueta": "Casa: luz por lavado", "valor": 0.9, "paso": "any", "min": 0, "unidad": "kWh"},
            {"id": "ks", "etiqueta": "Casa: luz por secado", "valor": 2, "paso": "any", "min": 0, "unidad": "kWh",
             "segun": {"seca": {"si": "Casa: luz por secado", "no": None}}},
            {"id": "kwh", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "agua", "etiqueta": "Agua por lavado", "valor": 50, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "pagua", "etiqueta": "Precio del agua", "valor": 2, "paso": "any", "min": 0, "unidad": "€/m³"},
            {"id": "det", "etiqueta": "Detergente y suavizante por lavado", "valor": 0.2, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "maq", "etiqueta": "Precio de tus máquinas (lavadora y secadora)", "valor": 700, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vida", "etiqueta": "Años que duran", "valor": 10, "paso": "any", "min": 0, "unidad": "años"},
        ],
        "calculo": r"""
var sem = +v.sem, seca = v.seca !== "no", kwh = +v.kwh || 0, vida = +v.vida;
if (!(sem > 0)) return "Pon cuántas coladas haces a la semana.";
if (!(vida > 0)) return "Pon cuántos años duran tus máquinas.";
var anio = sem * 365 / 7;
var luz = ((+v.kl || 0) + (seca ? (+v.ks || 0) : 0)) * kwh;
var agua = (+v.agua || 0) / 1000 * (+v.pagua || 0);
var amort = (+v.maq || 0) / (vida * anio);
var casa = luz + agua + (+v.det || 0) + amort;
var fuera = (+v.pl || 0) + (seca ? (+v.ps || 0) : 0);
var dif = (fuera - casa) * anio;
return [["Coste por colada en casa", casa, "eur"],
        ["Coste por colada en la lavandería", fuera, "eur"],
        ["Al año en casa", casa * anio, "eur"],
        ["Al año en la lavandería", fuera * anio, "eur"],
        [dif >= 0 ? "Ahorro al año lavando en casa" : "Ahorro al año en la lavandería", Math.abs(dif), "eur"],
        ["Parte de la máquina en cada colada", amort, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En casa, cada colada cuesta la luz del lavado y del secado, el agua, el detergente y una parte del precio de las máquinas, repartido entre todas las coladas que harás con ellas. En la lavandería pagas el precio de cada máquina:</p>
<code class="formula">casa = (kWh lavado + kWh secado) × precio de la luz + litros ÷ 1.000 × precio del m³ + detergente + precio de las máquinas ÷ (años × coladas al año)<br>lavandería = precio del lavado + precio del secado</code>
<h2>Ejemplo</h2>
<p>Con 4 coladas a la semana (unas 209 al año), 0,9 kWh por lavado y 2 kWh por secado a 0,15 €/kWh, 50 litros de agua a 2 €/m³, 0,20 € de detergente y unas máquinas de 700 € que duran 10 años, cada colada en casa cuesta <strong>1,07 €</strong>. En la lavandería, a 5 € el lavado y 4 € el secado, pagas 9 €: unos 1.654 € más al año.</p>
<h2>Cómo interpretarlo</h2>
<p>Lavar en casa sale mucho más barato si haces varias coladas a la semana. La lavandería compensa si lavas poco, si no tienes sitio para las máquinas o para cosas grandes como edredones y mantas, que en una lavadora normal no caben. Una secadora con bomba de calor gasta bastante menos que una de condensación o de evacuación; mira los kWh por ciclo en su etiqueta energética. Las máquinas de la lavandería suelen ser más grandes, así que una colada allí puede equivaler a más de una en casa.</p>
""",
        "faq": [
            ("¿Cuánto cuesta lavar en una lavandería autoservicio?", "Depende de la ciudad y del tamaño de la máquina. Como orientación, un lavado de unos 8 a 10 kg suele costar unos pocos euros y el secado otro tanto. Pon los precios de la lavandería que tengas cerca."),
            ("¿Cuánta luz gasta una lavadora por lavado?", "Una lavadora actual gasta menos de 1 kWh en un programa normal y bastante menos en el programa eco. El dato del programa eco de 40-60 viene en la etiqueta energética."),
            ("¿Compensa comprar una secadora?", "Si secas mucho a máquina, sí. Con la calculadora puedes ver cuánto te cuesta secar en casa frente a la lavandería: elige secar o no y compara los resultados."),
        ],
        "relacionadas": ["coste-lavadora-por-lavado", "coste-secadora-por-ciclo", "consumo-tendedero-electrico", "precio-hora-luz"],
    },
    {
        "slug": "presupuesto-comunion",
        "titulo": "Calculadora del presupuesto de una primera comunión",
        "titulo_seo": "¿Cuánto cuesta una comunión? Presupuesto según los invitados",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula el presupuesto de una primera comunión según los invitados: banquete de adultos y niños, traje, fotos, recordatorios, detalles, decoración y animación.",
        "palabras": ["presupuesto comunion", "cuanto cuesta una comunion", "gastos primera comunion", "coste comunion por invitado", "precio menu comunion", "calculadora comunion", "organizar comunion presupuesto"],
        "intro": "Pon cuántos adultos y niños invitas, el precio de cada menú y lo que vas a gastar en el traje, el fotógrafo y los demás detalles. Verás el total y lo que sale por invitado.",
        "campos": [
            {"id": "ad", "etiqueta": "Invitados adultos", "valor": 40, "paso": 1, "min": 0, "unidad": "personas"},
            {"id": "ni", "etiqueta": "Invitados niños", "valor": 10, "paso": 1, "min": 0, "unidad": "niños"},
            {"id": "ma", "etiqueta": "Precio del menú de adulto", "valor": 60, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mn", "etiqueta": "Precio del menú infantil", "valor": 30, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "traje", "etiqueta": "Traje o vestido, zapatos y complementos", "valor": 250, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "foto", "etiqueta": "Fotógrafo y vídeo", "valor": 300, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "rec", "etiqueta": "Recordatorios y detalles por invitado", "valor": 3.5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "deco", "etiqueta": "Decoración, flores y tarta aparte", "valor": 100, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "anim", "etiqueta": "Animación o castillo hinchable", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "otros", "etiqueta": "Otros gastos (peluquería, iglesia, invitaciones)", "valor": 50, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var ad = Math.round(+v.ad || 0), ni = Math.round(+v.ni || 0), inv = ad + ni;
if (!(inv > 0)) return "Pon cuántos invitados vas a tener.";
var banquete = ad * (+v.ma || 0) + ni * (+v.mn || 0);
var detalles = inv * (+v.rec || 0);
var resto = (+v.traje || 0) + (+v.foto || 0) + (+v.deco || 0) + (+v.anim || 0) + (+v.otros || 0);
var total = banquete + detalles + resto;
return [["Presupuesto total", total, "eur"],
        ["Por invitado", total / inv, "eur"],
        ["Banquete", banquete, "eur"],
        ["Parte del banquete en el total", total > 0 ? banquete / total * 100 : 0, "pct"],
        ["Recordatorios y detalles", detalles, "eur"],
        ["Traje, fotos y demás", resto, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suma el banquete, que depende del número de invitados de cada tipo, los detalles que das a cada invitado y los gastos fijos:</p>
<code class="formula">banquete = adultos × menú de adulto + niños × menú infantil<br>total = banquete + invitados × detalles + traje + fotos + decoración + animación + otros</code>
<h2>Ejemplo</h2>
<p>Con 40 adultos a 60 € y 10 niños a 30 €, el banquete cuesta 2.700 €. Con 3,50 € por invitado en recordatorios y detalles (175 €), 250 € de traje, 300 € de fotógrafo, 100 € de decoración y 50 € de otros gastos, la comunión cuesta <strong>3.575 €</strong>, unos 71,50 € por invitado.</p>
<h2>Cómo interpretarlo</h2>
<p>El banquete suele ser más de dos tercios del presupuesto, así que el número de invitados es lo que más cambia el total. Pregunta al restaurante si el precio del menú incluye la bebida, el IVA y la tarta, y si cobra aparte el espacio para los niños o la animación. Celebrarla en casa o en un local con comida por encargo puede reducir mucho el coste del banquete.</p>
""",
        "faq": [
            ("¿Cuánto cuesta de media una comunión?", "Depende sobre todo de los invitados y del restaurante. Una celebración de unos 50 invitados en restaurante suele costar varios miles de euros. Con la calculadora puedes ver cómo cambia el total con tus cifras."),
            ("¿Cuánto cuesta un menú de comunión?", "Varía mucho según la zona y el restaurante. Pide presupuesto a varios y fíjate en lo que incluye: bebida, tarta, IVA, espacio infantil o barra libre."),
            ("¿Cuánto se regala en una comunión?", "No hay una cantidad fija: depende de la relación con la familia y de la costumbre de la zona. Muchos invitados regalan una cantidad parecida al precio de su menú."),
        ],
        "relacionadas": ["presupuesto-boda", "mesas-para-evento", "cantidad-comida-fiesta", "raciones-tarta"],
    },
    {
        "slug": "presupuesto-cumpleanos-infantil",
        "titulo": "Calculadora del presupuesto de un cumpleaños infantil",
        "titulo_seo": "¿Cuánto cuesta un cumpleaños infantil? Presupuesto según los niños",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto cuesta un cumpleaños infantil según los niños y los adultos: local o parque de bolas, merienda, tarta, bolsas de regalo, decoración y animador.",
        "palabras": ["presupuesto cumpleaños infantil", "cuanto cuesta un cumpleaños infantil", "coste cumpleaños parque de bolas", "precio cumpleaños niños", "calculadora fiesta infantil", "gastos cumpleaños niño", "cumpleaños infantil por niño"],
        "intro": "Pon cuántos niños y adultos vienen, lo que cobra el local por niño o el alquiler si es fijo, y lo que vas a gastar en tarta, bolsas de regalo, decoración y animación. Si lo haces en casa, deja el local a 0 y pon lo que gastas en comida.",
        "campos": [
            {"id": "ni", "etiqueta": "Niños invitados", "valor": 15, "paso": 1, "min": 0, "unidad": "niños"},
            {"id": "ad", "etiqueta": "Adultos que se quedan", "valor": 8, "paso": 1, "min": 0, "unidad": "adultos"},
            {"id": "pn", "etiqueta": "Precio por niño en el local (con merienda), o comida por niño en casa", "valor": 12, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pa", "etiqueta": "Comida y bebida por adulto", "valor": 5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "local", "etiqueta": "Alquiler fijo del local (si lo hay)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tarta", "etiqueta": "Tarta", "valor": 30, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "bolsa", "etiqueta": "Bolsa de regalo por niño", "valor": 3, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "deco", "etiqueta": "Decoración, globos e invitaciones", "valor": 20, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "anim", "etiqueta": "Animador, payaso o castillo hinchable", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var ni = Math.round(+v.ni || 0), ad = Math.round(+v.ad || 0);
if (!(ni > 0)) return "Pon cuántos niños vienen.";
var comida = ni * (+v.pn || 0) + ad * (+v.pa || 0);
var bolsas = ni * (+v.bolsa || 0);
var fijos = (+v.local || 0) + (+v.tarta || 0) + (+v.deco || 0) + (+v.anim || 0);
var total = comida + bolsas + fijos;
return [["Presupuesto total", total, "eur"],
        ["Por niño invitado", total / ni, "eur"],
        ["Comida y local", comida, "eur"],
        ["Bolsas de regalo", bolsas, "eur"],
        ["Gastos fijos (local, tarta, decoración, animación)", fijos, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suma lo que depende del número de niños y adultos (la merienda o el precio por niño del local y las bolsas de regalo) y los gastos fijos de la fiesta:</p>
<code class="formula">total = niños × (precio por niño + bolsa) + adultos × comida por adulto + alquiler + tarta + decoración + animación</code>
<h2>Ejemplo</h2>
<p>Un cumpleaños en un parque de bolas con 15 niños a 12 € y 8 adultos a 5 € cuesta 220 € de local y merienda. Con 30 € de tarta, 3 € de bolsa por niño (45 €) y 20 € de decoración, el total es de <strong>315 €</strong>, unos 21 € por niño invitado.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo que más cambia el total es el número de niños, sobre todo en los locales que cobran por niño. Pregunta qué incluye el precio: merienda, tarta, bebida para los adultos, monitores, tiempo de juego y si hay un mínimo de niños. Si varios niños de la clase cumplen años en fechas cercanas, celebrarlo juntos y repartir los gastos fijos lo abarata mucho.</p>
""",
        "faq": [
            ("¿Cuánto cuesta un cumpleaños en un parque de bolas?", "Muchos parques cobran por niño, con merienda incluida, y piden un mínimo de niños. Suma la tarta, la bebida de los adultos y las bolsas de regalo si no van incluidas."),
            ("¿A cuántos niños invito?", "Una costumbre muy extendida es invitar a tantos niños como años cumple más uno en edades pequeñas, o a toda la clase en el colegio. Con la calculadora puedes ver cuánto cambia el presupuesto con cada opción."),
            ("¿Cuánto se pone en una bolsa de cumpleaños?", "Suele ser un detalle pequeño: algunas chucherías, un juguete pequeño o material de dibujo. Unos pocos euros por niño es lo más habitual."),
        ],
        "relacionadas": ["cantidad-comida-fiesta", "raciones-tarta", "dias-hasta-cumpleanos", "presupuesto-comunion"],
    },
    {
        "slug": "coste-gafas-lentillas-al-ano",
        "titulo": "Calculadora: gafas, lentillas diarias o mensuales, ¿qué sale más barato?",
        "titulo_seo": "Gafas o lentillas: coste al año de las gafas, las lentillas diarias y las mensuales",
        "categoria": "dia-a-dia",
        "descripcion": "Compara lo que cuestan al año las gafas graduadas, las lentillas diarias y las mensuales con el líquido, según los días que llevas lentillas.",
        "palabras": ["gafas o lentillas que sale mas barato", "coste lentillas al año", "lentillas diarias o mensuales precio", "cuanto cuestan las lentillas al año", "coste gafas graduadas al año", "lentillas diarias coste anual", "lentillas mensuales liquido coste"],
        "intro": "Pon lo que te cuestan las gafas y cada cuántos años las cambias, el precio de las cajas de lentillas y del líquido, y cuántos días a la semana llevas lentillas. Las cajas se cuentan para los dos ojos.",
        "campos": [
            {"id": "gafas", "etiqueta": "Precio de las gafas graduadas", "valor": 200, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ga", "etiqueta": "Cada cuántos años cambias de gafas", "valor": 2, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "cd", "etiqueta": "Precio de una caja de 30 lentillas diarias", "valor": 25, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "cm", "etiqueta": "Precio de una caja de 6 lentillas mensuales", "valor": 30, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "liq", "etiqueta": "Líquido para las mensuales", "valor": 8, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "dias", "etiqueta": "Días a la semana que llevas lentillas", "valor": 7, "paso": "any", "min": 0, "max": 7, "unidad": "días"},
            {"id": "tb", "etiqueta": "¿Tienes también gafas si usas lentillas?", "tipo": "opciones", "valor": "si", "opciones": [("si", "Sí, sumo las gafas a las lentillas"), ("no", "No, solo lentillas")]},
        ],
        "calculo": r"""
var gafas = +v.gafas || 0, ga = +v.ga, cd = +v.cd || 0, cm = +v.cm || 0, liq = +v.liq || 0, dias = +v.dias;
if (!(ga > 0)) return "Pon cada cuántos años cambias de gafas.";
if (!(dias > 0) || dias > 7) return "Pon cuántos días a la semana llevas lentillas, de 1 a 7.";
var g = gafas / ga, extra = v.tb === "no" ? 0 : g;
var usos = dias / 7 * 365;
var diarias = usos * 2 * cd / 30 + extra;
var mensuales = 24 / 6 * cm + liq * 12 + extra;
var op = [["solo gafas", g], ["lentillas diarias", diarias], ["lentillas mensuales", mensuales]];
op.sort(function (a, b) { return a[1] - b[1]; });
return [["Solo gafas, al año", g, "eur"],
        ["Lentillas diarias, al año", diarias, "eur"],
        ["Lentillas mensuales, al año", mensuales, "eur"],
        ["Lo más barato", op[0][0].charAt(0).toUpperCase() + op[0][0].slice(1), "texto"],
        ["Coste de cada día con lentillas diarias", 2 * cd / 30, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las gafas se reparten entre los años que las usas. Las lentillas diarias se tiran cada día que las llevas, una por ojo, así que su coste depende de los días de uso. Las mensuales se cambian cada mes desde que abres el envase aunque no las lleves todos los días, y necesitan líquido:</p>
<code class="formula">gafas al año = precio ÷ años<br>diarias al año = días de uso × 2 × precio de la caja ÷ 30 (+ gafas)<br>mensuales al año = 24 lentillas ÷ 6 × precio de la caja + líquido × 12 (+ gafas)</code>
<h2>Ejemplo</h2>
<p>Unas gafas de 200 € que cambias cada 2 años cuestan <strong>100 € al año</strong>. Llevando lentillas todos los días, las diarias a 25 € la caja de 30 cuestan 608,33 € al año, y las mensuales a 30 € la caja de 6 con 8 € de líquido al mes, 216 €. Sumando las gafas que tienes igualmente, quedan en 708,33 € y 316 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Si llevas lentillas todos los días, las mensuales salen bastante más baratas que las diarias. Si solo las llevas algunos días (para hacer deporte o salir), las diarias pueden compensar, porque solo gastas las que usas. Las diarias son más cómodas e higiénicas y no necesitan líquido. La revisión de la vista y la adaptación de lentillas pueden tener un coste aparte. Sigue siempre las indicaciones de tu óptico sobre el tipo de lentilla y el tiempo de uso.</p>
""",
        "faq": [
            ("¿Cuántas lentillas trae una caja?", "Las diarias suelen venir en cajas de 30 o 90 lentillas, y las mensuales, en cajas de 3 o 6. Las cajas son de un solo ojo: si tienes la misma graduación en los dos, una caja de 30 diarias te dura 15 días."),
            ("¿Puedo usar una lentilla mensual más de un mes?", "No es recomendable: se cambian a los 30 días desde que se abren, aunque no se hayan usado todos los días, para evitar infecciones y molestias."),
            ("¿Qué pongo si tengo una graduación distinta en cada ojo?", "El cálculo vale igual si las dos cajas cuestan lo mismo. Si no, pon el precio medio de las dos cajas."),
        ],
        "relacionadas": ["coste-por-uso", "garantia-producto", "lista-compra-semanal", "presupuesto-regalos-navidad"],
    },
    {
        "slug": "gimnasio-o-entrenar-en-casa",
        "titulo": "Calculadora: ¿gimnasio o entrenar en casa?",
        "titulo_seo": "¿Compensa pagar el gimnasio o comprar material para entrenar en casa?",
        "categoria": "dia-a-dia",
        "descripcion": "Compara lo que cuesta el gimnasio con comprar material para entrenar en casa a varios años, en cuántos meses se amortiza el material y el coste por sesión.",
        "palabras": ["gimnasio o entrenar en casa", "compensa comprar material gimnasio en casa", "coste gimnasio al año", "gimnasio en casa amortizar", "cuanto cuesta el gimnasio al año", "coste por sesion gimnasio", "gimnasio casero o cuota"],
        "intro": "Pon la cuota y la matrícula del gimnasio, lo que te cuesta ir cada vez y cuántos días vas. Para entrenar en casa, pon lo que cuesta el material y la aplicación si pagas una. Verás cuánto pagas con cada opción en los años que elijas.",
        "campos": [
            {"id": "cuota", "etiqueta": "Cuota del gimnasio", "valor": 40, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "mat", "etiqueta": "Matrícula del gimnasio", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "viaje", "etiqueta": "Coste de ir cada vez (transporte, aparcamiento)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ses", "etiqueta": "Sesiones a la semana", "valor": 3, "paso": "any", "min": 0, "unidad": "sesiones"},
            {"id": "equipo", "etiqueta": "Material para casa", "valor": 300, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "app", "etiqueta": "Aplicación o clases en línea", "valor": 0, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "venta", "etiqueta": "Por cuánto venderías el material al final (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "anios", "etiqueta": "Años que comparas", "valor": 3, "paso": "any", "min": 0, "unidad": "años"},
        ],
        "calculo": r"""
var cuota = +v.cuota || 0, mat = +v.mat || 0, viaje = +v.viaje || 0, ses = +v.ses || 0, eq = +v.equipo || 0, app = +v.app || 0, venta = +v.venta || 0, anios = +v.anios;
if (!(anios > 0)) return "Pon cuántos años quieres comparar.";
var gymMes = cuota + viaje * ses * 52 / 12;
var gym = mat + gymMes * 12 * anios;
var casa = eq - venta + app * 12 * anios;
var sesiones = ses * 52 * anios;
var r = [["Gimnasio en esos años", gym, "eur"],
         ["Entrenar en casa en esos años", casa, "eur"],
         [gym >= casa ? "Ahorro entrenando en casa" : "Ahorro yendo al gimnasio", Math.abs(gym - casa), "eur"]];
if (gymMes > app) r.push(["Meses para amortizar el material", Math.max(0, (eq - mat) / (gymMes - app)), "meses"]);
else r.push(["Meses para amortizar el material", "Nunca: el gimnasio te cuesta menos al mes que entrenar en casa", "texto"]);
if (sesiones > 0) {
  r.push(["Coste por sesión en el gimnasio", gym / sesiones, "eur"]);
  r.push(["Coste por sesión en casa", casa / sesiones, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En el gimnasio pagas la matrícula y cada mes la cuota y lo que te cuesta ir. En casa pagas el material una vez (menos lo que recuperes al venderlo) y, si la usas, una aplicación cada mes:</p>
<code class="formula">gimnasio = matrícula + (cuota + coste por visita × sesiones a la semana × 52 ÷ 12) × 12 × años<br>casa = material − venta + aplicación × 12 × años<br>meses para amortizar = (material − matrícula) ÷ (coste mensual del gimnasio − aplicación)</code>
<h2>Ejemplo</h2>
<p>Con una cuota de 40 € al mes, en 3 años el gimnasio cuesta 1.440 €. Un material de 300 € para entrenar en casa sin aplicación cuesta 300 €: ahorras <strong>1.140 €</strong>, y el material se amortiza en 7,5 meses. Yendo 3 veces por semana, cada sesión del gimnasio sale a 3,08 € y la de casa a 0,64 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Entrenar en casa sale más barato a largo plazo si de verdad usas el material; el coste por sesión te ayuda a verlo. El gimnasio tiene máquinas, pesos y clases que en casa no tendrías, y para mucha gente ir a un sitio ayuda a ser constante. Si dudas, compra primero un material básico (mancuernas ajustables, bandas, esterilla) y comprueba durante unos meses si entrenas con él.</p>
""",
        "faq": [
            ("¿Qué material necesito para entrenar en casa?", "Para empezar basta con una esterilla, unas bandas elásticas y unas mancuernas ajustables. Una barra de dominadas o un banco amplían mucho los ejercicios posibles."),
            ("¿Cuánto cuesta el gimnasio al año?", "Depende de la cuota: a 30 € al mes son 360 € al año y a 50 €, 600 €, más la matrícula y lo que te cueste ir."),
            ("¿Y si pago el gimnasio y no voy?", "Entonces cada sesión te sale muy cara. Pon las sesiones que haces de verdad para ver el coste real por sesión."),
        ],
        "relacionadas": ["coste-por-uso", "calorias-quemadas", "pasos-a-calorias", "zonas-frecuencia-cardiaca"],
    },
    {
        "slug": "presupuesto-cena-nochevieja",
        "titulo": "Calculadora del presupuesto de la cena de Nochevieja",
        "titulo_seo": "¿Cuánto cuesta la cena de Nochevieja en casa o en un restaurante?",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto cuesta la cena de Nochevieja en casa por persona (entrantes, plato, postre, bebida, uvas y cotillón) y compáralo con un restaurante.",
        "palabras": ["presupuesto cena nochevieja", "cuanto cuesta la cena de nochevieja", "cena nochevieja por persona", "cena nochevieja en casa o restaurante", "gastos fin de año", "precio menu nochevieja", "cena fin de año presupuesto"],
        "intro": "Pon cuántos cenáis, lo que gastas por persona en cada parte del menú y las botellas de vino y cava. Si dudas entre cenar en casa o en un restaurante, pon el precio de su menú para compararlo.",
        "campos": [
            {"id": "n", "etiqueta": "Comensales", "valor": 8, "paso": 1, "min": 1, "unidad": "personas"},
            {"id": "ent", "etiqueta": "Entrantes y marisco por persona", "valor": 12, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pri", "etiqueta": "Plato principal por persona", "valor": 10, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "pos", "etiqueta": "Postre y turrones por persona", "valor": 3, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "uvas", "etiqueta": "Uvas y cotillón por persona", "valor": 2.5, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "bv", "etiqueta": "Botellas de vino", "valor": 4, "paso": 1, "min": 0, "unidad": "botellas"},
            {"id": "pv", "etiqueta": "Precio de la botella de vino", "valor": 8, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "bc", "etiqueta": "Botellas de cava", "valor": 3, "paso": 1, "min": 0, "unidad": "botellas"},
            {"id": "pc", "etiqueta": "Precio de la botella de cava", "valor": 7, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "otras", "etiqueta": "Refrescos, agua y otras bebidas", "valor": 15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "rest", "etiqueta": "Menú de Nochevieja en restaurante por persona (opcional)", "valor": 90, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var n = Math.round(+v.n);
if (!(n > 0)) return "Pon cuántas personas cenáis.";
var comida = n * ((+v.ent || 0) + (+v.pri || 0) + (+v.pos || 0) + (+v.uvas || 0));
var bebida = (+v.bv || 0) * (+v.pv || 0) + (+v.bc || 0) * (+v.pc || 0) + (+v.otras || 0);
var casa = comida + bebida, rest = +v.rest || 0;
var r = [["Cena en casa, total", casa, "eur"],
         ["Por persona en casa", casa / n, "eur"],
         ["Comida", comida, "eur"],
         ["Bebida", bebida, "eur"]];
if (rest > 0) {
  r.push(["En el restaurante, total", rest * n, "eur"]);
  r.push([rest * n >= casa ? "Ahorro cenando en casa" : "Ahorro en el restaurante", Math.abs(rest * n - casa), "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplica lo que gastas por persona en comida por los comensales y se suma la bebida, que se compra por botellas:</p>
<code class="formula">comida = comensales × (entrantes + principal + postre + uvas y cotillón)<br>bebida = botellas de vino × precio + botellas de cava × precio + otras bebidas<br>por persona = (comida + bebida) ÷ comensales</code>
<h2>Ejemplo</h2>
<p>Para 8 personas, con 12 € de entrantes, 10 € de plato principal, 3 € de postre y 2,50 € de uvas y cotillón por persona, la comida cuesta 220 €. Con 4 botellas de vino a 8 €, 3 de cava a 7 € y 15 € de otras bebidas, la bebida suma 68 €. La cena en casa cuesta <strong>288 €</strong>, 36 € por persona. En un restaurante con menú de 90 € pagaríais 720 €: 432 € más.</p>
<h2>Cómo interpretarlo</h2>
<p>El marisco y el cordero o el cochinillo son lo que más sube de precio en las semanas antes de Nochevieja: comprarlo antes y congelarlo abarata mucho la cena. Una botella de vino de 75 cl da unas 5 o 6 copas y una de cava, unas 6 copas de brindis. Si cenáis varias familias, podéis repartir el total entre los adultos que pagan.</p>
""",
        "faq": [
            ("¿Cuánto cuesta un menú de Nochevieja en un restaurante?", "Suele ser bastante más caro que un menú normal, porque incluye cotillón, uvas y a veces barra libre. Mira qué incluye antes de comparar."),
            ("¿Cuántas uvas necesito para Nochevieja?", "Doce por persona, más algunas de reserva. Un kilo de uvas suele dar para unas cuatro o cinco personas, según el tamaño."),
            ("¿Cuántas botellas de cava hacen falta?", "Para el brindis, una botella de 75 cl da para unas 6 copas. Si vais a seguir bebiendo después, calcula media botella por persona."),
        ],
        "relacionadas": ["cantidad-cava-uvas-nochevieja", "cantidad-comida-fiesta", "dividir-cuenta", "presupuesto-regalos-navidad"],
    },
    {
        "slug": "coste-calefaccion-aerotermia",
        "titulo": "Coste de la calefacción con aerotermia",
        "titulo_seo": "Cuánto cuesta calentar la casa con aerotermia al año según el SCOP y el precio de la luz",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánta luz gasta la aerotermia para calentar tu casa y cuánto cuesta al año según el SCOP y el precio del kWh, comparado con una caldera de gas.",
        "palabras": ["coste aerotermia", "cuanto gasta la aerotermia", "consumo aerotermia al año", "aerotermia scop", "aerotermia o gas", "factura luz aerotermia", "bomba de calor calefaccion coste"],
        "intro": "Escribe el calor que necesita tu casa al año, el SCOP de la bomba de calor (rendimiento medio de temporada) y lo que pagas por el kWh de luz. Si quieres comparar, añade el precio del gas.",
        "campos": [
            {"id": "dem", "etiqueta": "Calor que necesita la casa al año", "valor": 10000, "unidad": "kWh", "min": 0, "paso": 500, "ayuda": "Como orientación, entre 60 y 150 kWh por m² al año según el clima y el aislamiento."},
            {"id": "scop", "etiqueta": "SCOP de la aerotermia", "valor": 3.5, "min": 1, "paso": 0.1, "ayuda": "Lo da la etiqueta energética o la ficha técnica. Suele estar entre 3 y 4,5; es más alto con suelo radiante que con radiadores."},
            {"id": "pl", "etiqueta": "Precio de la luz (término de energía)", "valor": 0.15, "unidad": "€/kWh", "min": 0, "paso": 0.005},
            {"id": "pg", "etiqueta": "Precio del gas natural para comparar (opcional)", "valor": 0.09, "unidad": "€/kWh", "min": 0, "paso": 0.005},
            {"id": "rg", "etiqueta": "Rendimiento de la caldera de gas", "valor": 92, "unidad": "%", "min": 1, "max": 110, "paso": 1},
        ],
        "calculo": r"""
var D = +v.dem, s = +v.scop, pl = +v.pl, pg = +v.pg, rg = +v.rg / 100;
if (!(D > 0)) return "Escribe el calor que necesita la casa.";
if (!(s >= 1)) return "El SCOP tiene que ser 1 o más.";
if (!(pl > 0)) return "Pon el precio de la luz.";
var kwh = D / s, ca = kwh * pl, r = [["Coste al año con aerotermia", ca, "eur0"], ["Electricidad que consume al año", kwh, "num"],
  ["Coste al mes (media de 12 meses)", ca / 12, "eur"], ["Coste por kWh de calor", pl / s, "eur"]];
if (pg > 0 && rg > 0) {
  var cg = D / rg * pg;
  r.push(["Coste al año con caldera de gas", cg, "eur0"]);
  r.push([ca <= cg ? "Ahorro al año con aerotermia" : "Sobrecoste al año con aerotermia", Math.abs(cg - ca), "eur0"]);
  r.push(["Precio de la luz a partir del cual sale igual", pg / rg * s, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La aerotermia es una bomba de calor: por cada kWh de electricidad que gasta, saca del aire exterior y entrega a la casa varios kWh de calor. El SCOP es esa relación medida a lo largo de toda la temporada de calefacción:</p>
<code class="formula">electricidad = calor que necesita la casa ÷ SCOP<br>coste = electricidad × precio del kWh de luz<br>caldera de gas: coste = calor ÷ rendimiento × precio del kWh de gas</code>
<p>Solo se cuenta el término de energía. La potencia contratada y el término fijo del gas se pagan aparte, y puede que necesites subir la potencia de la luz.</p>
<h2>Ejemplo</h2>
<p>Una casa que necesita 10.000 kWh de calor al año, con un SCOP de 3,5 y la luz a 0,15 €/kWh, consume 2.857 kWh de electricidad: unos <strong>429 € al año</strong>. Con una caldera de gas del 92 % y el gas a 0,09 €/kWh costaría unos 978 €, así que la aerotermia ahorra unos 550 €. Saldría igual con la luz a 0,34 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>El SCOP baja cuanto más frío hace fuera y cuanto más caliente tiene que salir el agua: con radiadores a 55-60 °C rinde menos que con suelo radiante a 35 °C. Si tienes placas solares o una tarifa con horas baratas, el coste real será menor. Para saber el calor que necesita tu casa, mira el certificado energético (demanda de calefacción en kWh/m² al año) y multiplícalo por los metros.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre COP y SCOP?", "El COP es el rendimiento en unas condiciones concretas de prueba (por ejemplo, 7 °C fuera). El SCOP es la media de toda la temporada y da una idea más real del gasto anual."),
            ("¿Cuánto calor necesita mi casa?", "Lo dice el certificado energético como demanda de calefacción en kWh/m² al año. Si no lo tienes, cuenta entre 60 kWh/m² en una casa bien aislada de clima suave y 150 kWh/m² o más en una casa antigua de clima frío."),
            ("¿Incluye el agua caliente?", "Solo si la sumas al calor que necesita la casa. Una familia de cuatro gasta unos 2.000-3.000 kWh al año en agua caliente, y para el agua la aerotermia suele rendir algo menos."),
        ],
        "relacionadas": ["coste-calefaccion-pellets", "gasto-calefaccion", "consumo-electrodomesticos"],
    },
    {
        "slug": "hervidor-o-microondas-calentar-agua",
        "titulo": "¿Qué gasta menos para calentar agua: hervidor, microondas o vitrocerámica?",
        "titulo_seo": "Hervidor, microondas, vitrocerámica, inducción o gas: cuánto cuesta calentar agua con cada uno",
        "categoria": "dia-a-dia",
        "descripcion": "Compara cuánto cuesta calentar agua con hervidor eléctrico, microondas, vitrocerámica, inducción o gas, cada vez y al año, según los litros y el precio.",
        "palabras": ["hervidor o microondas", "que gasta menos hervidor o microondas", "coste calentar agua", "calentar agua microondas consumo", "hervidor electrico consumo", "vitroceramica o hervidor", "cuanto cuesta hervir agua"],
        "intro": "Pon cuánta agua calientas cada vez, a qué temperatura sale del grifo y hasta dónde la calientas, el precio de la luz y, si tienes, el del gas. Verás lo que cuesta con cada aparato.",
        "campos": [
            {"id": "l", "etiqueta": "Agua que calientas cada vez", "valor": 0.5, "paso": "any", "min": 0, "unidad": "litros", "ayuda": "Una taza grande son unos 0,25 litros."},
            {"id": "ti", "etiqueta": "Temperatura del agua del grifo", "valor": 15, "paso": "any", "unidad": "°C"},
            {"id": "tf", "etiqueta": "Temperatura final", "valor": 95, "paso": "any", "unidad": "°C"},
            {"id": "pl", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "pg", "etiqueta": "Precio del gas (opcional)", "valor": 0.07, "paso": "any", "min": 0, "unidad": "€/kWh", "ayuda": "Pon 0 si no tienes cocina de gas."},
            {"id": "n", "etiqueta": "Veces al día", "valor": 3, "paso": 1, "min": 0},
        ],
        "calculo": r"""
var l = +v.l, ti = +v.ti, tf = +v.tf, pl = +v.pl, pg = +v.pg, n = +v.n;
if (!(l > 0)) return "Pon los litros de agua.";
if (!(tf > ti)) return "La temperatura final tiene que ser mayor que la inicial.";
if (tf > 100) return "El agua no pasa de 100 °C a presión normal.";
if (!(pl >= 0)) return "Pon el precio de la luz.";
var q = l * 4.186 * (tf - ti) / 3600;
var ap = [["Hervidor eléctrico", 0.85, pl], ["Placa de inducción", 0.85, pl], ["Vitrocerámica radiante", 0.72, pl], ["Microondas", 0.55, pl]];
if (pg > 0) ap.push(["Cocina de gas", 0.45, pg]);
var r = [["Energía que necesita el agua (kWh)", q, "num"]], mej = null;
ap.forEach(function (a) { var c = q / a[1] * a[2]; if (!mej || c < mej[1]) mej = [a[0], c]; r.push([a[0] + ": coste cada vez (céntimos)", c * 100, "num"]); });
r.splice(1, 0, ["Lo más barato", mej[0], "texto"]);
ap.forEach(function (a) { r.push([a[0] + ": coste al año", q / a[1] * a[2] * n * 365, "eur"]); });
r.push(["Ahorro al año del hervidor frente al microondas", (q / 0.55 - q / 0.85) * pl * n * 365, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Calentar un litro de agua un grado necesita siempre la misma energía, 4,186 kJ. Lo que cambia de un aparato a otro es cuánta energía se pierde por el camino (su eficiencia):</p>
<code class="formula">energía del agua (kWh) = litros × 4,186 × (T final − T inicial) ÷ 3.600<br>energía gastada = energía del agua ÷ eficiencia<br>coste = energía gastada × precio del kWh</code>
<p>Eficiencias orientativas usadas: hervidor e inducción, 85 %; vitrocerámica radiante, 72 %; microondas, 55 % (pierde energía al convertir la electricidad en microondas y en el ventilador); gas, 45 %.</p>
<h2>Ejemplo</h2>
<p>Medio litro de 15 a 95 °C necesita 0,5 × 4,186 × 80 ÷ 3.600 = 0,0465 kWh. Con la luz a 0,15 €/kWh, cuesta <strong>0,82 céntimos</strong> con el hervidor y <strong>1,27 céntimos</strong> con el microondas. Con el gas a 0,07 €/kWh, sale a 0,72 céntimos: el gas gasta más energía, pero cada kWh es más barato. Tres veces al día, el hervidor ahorra unos 4,9 € al año frente al microondas.</p>
<h2>Cómo interpretarlo</h2>
<p>El gran ahorro no está en el aparato, sino en calentar solo el agua que vas a usar: un hervidor lleno para una taza gasta cuatro veces más. Para una sola taza, el microondas no pierde tanto porque no calienta la jarra. Las eficiencias reales cambian con la cal, el tamaño del recipiente y la tapa, así que toma el resultado como una comparación orientativa.</p>
""",
        "faq": [
            ("¿Gasta más el microondas o el hervidor?", "Para la misma cantidad de agua, el hervidor suele gastar menos porque calienta el agua directamente y pierde menos energía. La diferencia por cada taza es de céntimos."),
            ("¿Y la inducción frente al hervidor?", "Son parecidos en eficiencia. El hervidor suele ser más rápido porque tiene más potencia y no calienta una olla."),
            ("¿Sale más barato con gas?", "Depende de los precios. El gas aprovecha menos la energía, pero si su kWh cuesta menos de la mitad que el de la luz, puede salir más barato."),
        ],
        "relacionadas": ["tiempo-hervir-agua", "consumo-electrodomesticos", "microondas-potencia", "consumo-electrico"],
    },
    {
        "slug": "coste-por-kilometro-bicicleta-electrica",
        "titulo": "Coste por kilómetro de una bicicleta eléctrica",
        "titulo_seo": "Cuánto cuesta por kilómetro una bicicleta eléctrica: luz, batería, mantenimiento y compra",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula cuánto te cuesta cada kilómetro en bici eléctrica sumando la luz, el desgaste de la batería, el mantenimiento y lo que pagaste por la bici.",
        "palabras": ["coste por km bicicleta electrica", "cuanto cuesta mantener una bici electrica", "bici electrica coste al año", "gasto bicicleta electrica", "cuanto gasta una bici electrica", "desgaste bateria bici electrica"],
        "intro": "Pon los datos de tu batería, la autonomía real que te da, el precio de la luz, lo que gastas en mantenimiento y los kilómetros que haces al año. El precio de la bici es opcional.",
        "campos": [
            {"id": "wh", "etiqueta": "Capacidad de la batería", "valor": 500, "paso": "any", "min": 0, "unidad": "Wh", "ayuda": "Si solo sabes voltios y amperios hora, multiplica: 36 V × 14 Ah = 504 Wh."},
            {"id": "au", "etiqueta": "Autonomía real con una carga", "valor": 70, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "pl", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
            {"id": "pb", "etiqueta": "Precio de una batería nueva", "valor": 500, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ci", "etiqueta": "Ciclos de carga que dura la batería", "valor": 800, "paso": 1, "min": 1, "unidad": "ciclos", "ayuda": "Las de litio suelen durar entre 500 y 1.000 ciclos completos."},
            {"id": "mt", "etiqueta": "Mantenimiento al año (cadena, frenos, cubiertas, revisión)", "valor": 120, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "km", "etiqueta": "Kilómetros al año", "valor": 3000, "paso": "any", "min": 1, "unidad": "km"},
            {"id": "pr", "etiqueta": "Precio de la bici (opcional)", "valor": 1500, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "an", "etiqueta": "Años que piensas usarla", "valor": 8, "paso": "any", "min": 1, "unidad": "años"},
        ],
        "calculo": r"""
var wh = +v.wh, au = +v.au, pl = +v.pl, pb = +v.pb, ci = +v.ci, mt = +v.mt, km = +v.km, pr = +v.pr, an = +v.an;
if (!(wh > 0 && au > 0)) return "Pon la capacidad de la batería y la autonomía.";
if (!(km > 0)) return "Pon los kilómetros que haces al año.";
if (!(ci >= 1)) return "Pon cuántos ciclos dura la batería.";
if (!(an >= 1)) return "Pon cuántos años piensas usarla.";
var luz = wh / au / 0.85 / 1000 * pl, vk = Math.min(ci * au, km * 6), bat = pb / vk, man = mt / km, com = pr / an / km, tot = luz + bat + man + com;
return [["Coste total por kilómetro", tot, "eur"], ["Coste por cada 100 km", tot * 100, "eur"], ["Coste total al año", tot * km, "eur"],
  ["Luz por kilómetro (céntimos)", luz * 100, "num"], ["Desgaste de la batería por kilómetro (céntimos)", bat * 100, "num"],
  ["Mantenimiento por kilómetro (céntimos)", man * 100, "num"], ["Compra de la bici por kilómetro (céntimos)", com * 100, "num"],
  ["Consumo (Wh por km)", wh / au, "num"], ["Kilómetros que dura la batería", vk, "int"], ["Años que dura la batería a tu ritmo", vk / km, "num"],
  ["Qué limita la vida de la batería", ci * au <= km * 6 ? "Los ciclos de carga" : "Los años: envejece antes de gastar los ciclos", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La luz es lo que menos pesa en el coste de una bici eléctrica. Lo que más cuenta es el desgaste de la batería, el mantenimiento y, si lo incluyes, lo que pagaste por la bici:</p>
<code class="formula">luz por km = (Wh de la batería ÷ autonomía) ÷ 0,85 × precio del kWh ÷ 1.000<br>km que dura la batería = el menor de: ciclos × autonomía, o 6 años de km<br>batería por km = precio de la batería ÷ km que dura<br>mantenimiento por km = gasto al año ÷ km al año<br>compra por km = precio de la bici ÷ años ÷ km al año</code>
<p>El 0,85 tiene en cuenta que el cargador pierde alrededor de un 15 % de la energía en forma de calor. Como las baterías de litio también envejecen con el tiempo aunque se usen poco, la calculadora supone que duran como mucho unos 6 años.</p>
<h2>Ejemplo</h2>
<p>Una batería de 500 Wh que da 70 km consume 7,1 Wh por km: con la luz a 0,15 €/kWh, son <strong>0,13 céntimos por km</strong>. La batería, de 500 € y 800 ciclos, daría para 56.000 km, pero a 3.000 km al año envejece antes: en 6 años hace 18.000 km, y su desgaste cuesta 2,78 céntimos por km. Con 120 € de mantenimiento al año son 4 céntimos más, y la bici de 1.500 € en 8 años suma 6,25 céntimos. En total, unos <strong>13 céntimos por km</strong>, unos 395 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>Sin contar la compra, una bici eléctrica cuesta unos 7 céntimos por kilómetro, muchas veces menos que un coche. Para que la batería dure más, evita dejarla al 0 % o al 100 % mucho tiempo, guárdala a temperatura moderada y, si no vas a usar la bici en semanas, déjala alrededor del 50-60 %. La autonomía real baja con el frío, las cuestas, el peso y los modos de asistencia altos.</p>
""",
        "faq": [
            ("¿Cuánto cuesta cargar una bici eléctrica?", "Muy poco: una batería de 500 Wh cuesta unos 9 céntimos de luz con el kWh a 0,15 €. Al año, para 3.000 km, menos de 5 €."),
            ("¿Cuánto dura la batería de una bici eléctrica?", "Entre 500 y 1.000 ciclos completos, que suelen ser de 3 a 6 años con un uso normal. Después no se muere de golpe: va perdiendo autonomía poco a poco."),
            ("¿Qué mantenimiento necesita?", "El de una bici normal, pero con más desgaste: cadena y piñones, pastillas de freno y cubiertas se gastan antes por el peso y la potencia. Una revisión al año es recomendable."),
        ],
        "relacionadas": ["carga-patinete-bici-electrica", "coste-por-kilometro-coche", "autonomia-patinete-electrico", "consumo-electrico"],
    },
    {
        "slug": "consumo-tostadora-anual",
        "titulo": "Cuánta luz gasta una tostadora o una sandwichera",
        "titulo_seo": "Consumo de una tostadora o una sandwichera: kWh y euros al año",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año usar la tostadora, la sandwichera o el grill de contacto según la potencia, los minutos y las veces por semana.",
        "palabras": ["cuanto gasta una tostadora", "consumo tostadora", "cuanta luz gasta una sandwichera", "consumo sandwichera", "tostadora gasta mucha luz", "coste tostada luz", "consumo grill de contacto"],
        "intro": "Elige el aparato o pon tus datos. La potencia viene en la etiqueta de debajo (las tostadoras suelen tener de 800 a 1.000 W). Cuenta también el precalentado de la sandwichera.",
        "campos": [
            {"id": "a", "etiqueta": "Aparato", "tipo": "opciones", "valor": "tos",
             "opciones": [("tos", "Tostadora (900 W, 3 minutos)"), ("san", "Sandwichera (750 W, 3 min de precalentado + 4 de uso)"), ("gri", "Grill de contacto (2.000 W, 3 min de precalentado + 5 de uso)"), ("propio", "Mis propios datos")]},
            {"id": "w", "etiqueta": "Potencia", "valor": 900, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"a": {"tos": None, "san": None, "gri": None}}},
            {"id": "min", "etiqueta": "Minutos encendida cada vez", "valor": 3, "paso": "any", "min": 0, "unidad": "min",
             "segun": {"a": {"tos": None, "san": None, "gri": None}}},
            {"id": "u", "etiqueta": "Veces que la usas a la semana", "valor": 7, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var D = {tos: [900, 3], san: [750, 7], gri: [2000, 8]};
var d = v.a === "propio" ? [+v.w, +v.min] : D[v.a];
if (!d) return "Elige el aparato.";
var w = d[0], m = d[1], u = +v.u, p = +v.p;
if (!(w > 0)) return "Pon la potencia en vatios.";
if (!(m > 0)) return "Pon los minutos que está encendida.";
if (!(u > 0)) return "Pon cuántas veces la usas a la semana.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var kv = w / 1000 * m / 60, k = kv * u * 52;
return [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Energía por uso (kWh)", kv, "num"],
  ["Coste por uso", kv * p, "eur"], ["Coste al mes", k * p / 12, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La tostadora y la sandwichera son resistencias que funcionan a plena potencia mientras están encendidas:</p>
<code class="formula">kWh por uso = potencia (W) ÷ 1.000 × minutos ÷ 60<br>kWh al año = kWh por uso × veces por semana × 52</code>
<p>En la sandwichera y el grill se cuenta el precalentado, porque gastan lo mismo calentándose que cocinando. Con el termostato, el grill de contacto apaga la resistencia a ratos, así que el cálculo es el máximo.</p>
<h2>Ejemplo</h2>
<p>Una tostadora de 900 W que se usa 3 minutos cada mañana: 0,9 × 3 ÷ 60 = 0,045 kWh por uso, y 0,045 × 7 × 52 = 16,4 kWh al año. Con la luz a 0,15 €/kWh, <strong>unos 2,46 € al año</strong>, menos de un céntimo por tostada.</p>
<h2>Cómo interpretarlo</h2>
<p>Aunque tenga mucha potencia, la tostadora gasta poco porque está encendida muy poco tiempo. Para dos tostadas es más eficiente que encender el horno, que tarda más de 10 minutos solo en calentarse. Lo que más se nota es usarla varias veces seguidas o dejar la sandwichera enchufada después de usarla.</p>
""",
        "faq": [
            ("¿Gasta mucha luz una tostadora?", "No. Aunque tenga 800 o 1.000 W, solo está encendida unos minutos: cada tostada cuesta menos de un céntimo."),
            ("¿Qué gasta más, la tostadora o el horno?", "El horno, con diferencia, porque tiene que calentar todo su interior. Para unas tostadas, la tostadora gasta varias veces menos."),
            ("¿La tostadora gasta enchufada?", "Las tostadoras clásicas sin pantalla no gastan nada apagadas. Las que tienen pantalla o reloj pueden gastar algo menos de 1 W."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "consumo-horno-electrico-anual", "precio-hora-luz", "consumo-standby"],
    },
    {
        "slug": "consumo-robot-cocina-anual",
        "titulo": "Cuánta luz gasta un robot de cocina",
        "titulo_seo": "Consumo de un robot de cocina tipo Thermomix: kWh y euros al año según las recetas",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año cocinar con un robot de cocina con calor según las recetas por semana, los minutos y la potencia que usa.",
        "palabras": ["cuanto gasta un robot de cocina", "consumo thermomix", "cuanta luz gasta la thermomix", "consumo robot de cocina", "robot de cocina gasta mucha luz", "consumo mambo", "coste receta robot cocina"],
        "intro": "Pon cuántas recetas haces a la semana y cuántos minutos dura cada una de media. La potencia que usa depende de lo que hagas: calentar gasta mucho más que triturar o amasar.",
        "campos": [
            {"id": "r", "etiqueta": "Recetas a la semana", "valor": 5, "paso": "any", "min": 0},
            {"id": "m", "etiqueta": "Minutos de funcionamiento por receta", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "w", "etiqueta": "Potencia media mientras funciona", "valor": 600, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Calentando, la resistencia va a unos 800-1.000 W, pero el termostato la apaga a ratos. Para guisos, sopas y cremas, 500-700 W de media es razonable; solo triturar o amasar, 300-500 W."},
            {"id": "e", "etiqueta": "Consumo en espera si queda enchufado", "valor": 0, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var r = +v.r, m = +v.m, w = +v.w, e = +v.e || 0, p = +v.p;
if (!(r > 0)) return "Pon cuántas recetas haces a la semana.";
if (!(m > 0)) return "Pon los minutos por receta.";
if (!(w > 0)) return "Pon la potencia media en vatios.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
if (e < 0) return "El consumo en espera no puede ser negativo.";
var kr = w / 1000 * m / 60, kc = kr * r * 52, hOn = r * 52 * m / 60, ke = e / 1000 * Math.max(0, 8760 - hOn), k = kc + ke;
var res = [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Energía por receta (kWh)", kr, "num"], ["Coste por receta", kr * p, "eur"], ["Coste al mes", k * p / 12, "eur"]];
if (e > 0) res.push(["De eso, en espera (kWh al año)", ke, "num"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh por receta = potencia media (W) ÷ 1.000 × minutos ÷ 60<br>kWh al año = kWh por receta × recetas por semana × 52 + espera</code>
<p>Los robots de cocina con calor, como la Thermomix TM6 o la Cecotec Mambo, tienen una potencia máxima de unos 1.500 W, de los que unos 1.000 W son de la resistencia y el resto del motor. Rara vez funcionan a la vez a tope: al calentar, el termostato enciende y apaga la resistencia para mantener la temperatura, y al triturar el motor va a plena potencia solo unos segundos o minutos. Por eso se usa una potencia media.</p>
<h2>Ejemplo</h2>
<p>Cinco recetas a la semana de 30 minutos a 600 W de media: 0,6 × 30 ÷ 60 = 0,3 kWh por receta y 0,3 × 5 × 52 = 78 kWh al año. A 0,15 €/kWh, <strong>unos 11,70 € al año</strong>, unos 4,5 céntimos por receta.</p>
<h2>Cómo interpretarlo</h2>
<p>Un robot de cocina gasta parecido a una placa de inducción para el mismo guiso, porque calienta solo el vaso y está bien aislado; gasta menos que el horno para recetas que se pueden hacer en él. Lo que más pesa son las cocciones largas a temperatura alta, como los guisos de más de una hora o la cocción lenta.</p>
""",
        "faq": [
            ("¿Gasta mucha luz la Thermomix?", "No mucha: con un uso diario normal, de 50 a 120 kWh al año, entre 8 y 18 € a 0,15 €/kWh. Cada receta suele costar entre 2 y 10 céntimos."),
            ("¿Gasta más un robot de cocina o la vitrocerámica?", "Para un mismo guiso, el robot suele gastar algo menos que una vitrocerámica y parecido a una inducción, porque calienta solo el vaso."),
            ("¿Gasta el robot de cocina enchufado?", "Apagado gasta muy poco, normalmente menos de 0,5 W. Si tu modelo tiene pantalla siempre encendida, pon su consumo en espera."),
        ],
        "relacionadas": ["coste-cocinar-induccion-gas", "consumo-electrodomesticos", "consumo-horno-electrico-anual", "precio-hora-luz"],
    },
    {
        "slug": "consumo-campana-extractora-anual",
        "titulo": "Cuánta luz gasta la campana extractora",
        "titulo_seo": "Consumo de la campana extractora de la cocina: motor y luz, en kWh y euros al año",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año la campana extractora según la potencia del motor, la velocidad, las horas de uso y el tipo de luz.",
        "palabras": ["cuanto gasta una campana extractora", "consumo campana extractora", "campana extractora gasta mucha luz", "consumo campana cocina", "potencia campana extractora", "luz campana extractora consumo"],
        "intro": "Mira la potencia del motor en la etiqueta del interior de la campana (suele estar entre 100 y 250 W) y pon cuánto tiempo la usas al día y a qué velocidad.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia máxima del motor", "valor": 200, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "vel", "etiqueta": "Velocidad a la que la usas", "tipo": "opciones", "valor": "0.6",
             "opciones": [("0.35", "Baja (alrededor del 35 % de la potencia)"), ("0.6", "Media (alrededor del 60 %)"), ("1", "Máxima o intensiva (100 %)")]},
            {"id": "h", "etiqueta": "Minutos al día con el motor encendido", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "l", "etiqueta": "Potencia de las luces", "valor": 4, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "LED: de 2 a 6 W en total. Halógenas antiguas: unos 20 W cada una."},
            {"id": "hl", "etiqueta": "Minutos al día con la luz encendida", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = +v.w, f = Number(v.vel), h = +v.h, l = +v.l || 0, hl = +v.hl || 0, p = +v.p;
if (!(w > 0)) return "Pon la potencia del motor en vatios.";
if (!(f > 0)) return "Elige la velocidad.";
if (!(h >= 0 && h <= 1440 && hl >= 0 && hl <= 1440)) return "Los minutos al día tienen que estar entre 0 y 1.440.";
if (!(h > 0 || hl > 0)) return "Pon cuántos minutos al día la usas.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var km = w * f / 1000 * h / 60 * 365, kl = l / 1000 * hl / 60 * 365, k = km + kl;
return [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Del motor (kWh al año)", km, "num"], ["De la luz (kWh al año)", kl, "num"],
  ["Coste al mes", k * p / 12, "eur"], ["Coste por hora de motor a esa velocidad", w * f / 1000 * p, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh del motor al año = potencia máxima (W) × fracción según la velocidad ÷ 1.000 × minutos al día ÷ 60 × 365<br>kWh de la luz al año = vatios de las luces ÷ 1.000 × minutos al día ÷ 60 × 365</code>
<p>La potencia de la etiqueta es la del motor a la velocidad máxima o intensiva. A velocidades bajas el motor gasta bastante menos: como orientación, alrededor de un tercio en la primera velocidad y algo más de la mitad en la intermedia. Si tu campana indica la potencia de cada velocidad en el manual, usa la opción máxima y pon directamente esa potencia.</p>
<h2>Ejemplo</h2>
<p>Una campana de 200 W usada 45 minutos al día a velocidad media (120 W) gasta 0,12 × 0,75 × 365 = 32,9 kWh al año, y las luces LED de 4 W una hora al día, 1,5 kWh más. En total, unos 34,3 kWh: <strong>unos 5,15 € al año</strong> a 0,15 €/kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>La campana gasta poco en luz, pero al extraer el aire también saca aire caliente de casa en invierno, y eso se nota más en la calefacción que en su propio consumo. Úsala mientras cocinas y unos minutos después, a la velocidad más baja que baste, y mantén limpios los filtros: con la grasa acumulada aspira menos y tienes que subir la velocidad.</p>
""",
        "faq": [
            ("¿Gasta mucha luz la campana extractora?", "No: con un uso normal, entre 20 y 60 kWh al año, de 3 a 9 € a 0,15 €/kWh."),
            ("¿Cuántos vatios tiene una campana extractora?", "El motor suele tener entre 100 y 250 W a la máxima velocidad. Las luces LED, entre 2 y 6 W en total."),
            ("¿Merece la pena cambiar las halógenas por LED?", "Sí, si la usas a menudo: dos halógenas de 20 W gastan diez veces más que unas LED equivalentes y se calientan mucho más."),
        ],
        "relacionadas": ["consumo-electrodomesticos", "coste-cocinar-induccion-gas", "consumo-standby", "precio-hora-luz"],
    },
    {
        "slug": "consumo-microondas-anual",
        "titulo": "Cuánta luz gasta un microondas",
        "titulo_seo": "Consumo de un microondas: kWh y euros al año, con el reloj en espera",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año usar el microondas según su potencia de consumo, los minutos al día y lo que gasta el reloj en espera.",
        "palabras": ["cuanto gasta un microondas", "consumo microondas", "cuanta luz gasta el microondas", "microondas gasta mucha luz", "consumo microondas en espera", "potencia consumo microondas", "coste microondas al mes"],
        "intro": "Mira en la etiqueta de detrás la potencia de consumo o «entrada» del microondas, que es mayor que la de cocinado (un microondas de 800 W suele consumir unos 1.200 W). Pon cuántos minutos lo usas al día.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de consumo (entrada)", "valor": 1200, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Si solo sabes la potencia de cocinado, multiplícala por 1,5 como aproximación."},
            {"id": "m", "etiqueta": "Minutos de uso al día", "valor": 10, "paso": "any", "min": 0, "max": 1440, "unidad": "min"},
            {"id": "e", "etiqueta": "Consumo en espera (reloj y pantalla)", "valor": 1, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = +v.w, m = +v.m, e = +v.e || 0, p = +v.p;
if (!(w > 0)) return "Pon la potencia de consumo en vatios.";
if (!(m > 0 && m <= 1440)) return "Los minutos al día tienen que estar entre 0 y 1.440.";
if (e < 0) return "El consumo en espera no puede ser negativo.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var ku = w / 1000 * m / 60 * 365, ke = e / 1000 * (24 - m / 60) * 365, k = ku + ke;
return [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Usándolo (kWh al año)", ku, "num"], ["En espera (kWh al año)", ke, "num"],
  ["Coste al mes", k * p / 12, "eur"], ["Coste de un minuto de uso", w / 1000 / 60 * p, "eur"], ["Lo que cuesta la espera al año", ke * p, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh de uso al año = potencia de consumo (W) ÷ 1.000 × minutos al día ÷ 60 × 365<br>kWh en espera al año = vatios en espera ÷ 1.000 × (24 − horas de uso) × 365</code>
<p>Ojo con la potencia: la que se anuncia (700, 800, 900 W) es la que llega a la comida. Para producirla, el microondas consume bastante más de la red, normalmente entre 1.100 y 1.400 W, y esa es la que cuenta para la factura. Si usas potencias bajas o descongelar, el microondas va encendiendo y apagando el magnetrón, así que gasta menos de lo calculado.</p>
<h2>Ejemplo</h2>
<p>Un microondas que consume 1.200 W usado 10 minutos al día: 1,2 × 10 ÷ 60 × 365 = 73 kWh al año. El reloj, a 1 W, suma unos 8,7 kWh más. En total, 81,7 kWh: <strong>unos 12,25 € al año</strong> a 0,15 €/kWh, de los que 1,30 € son solo por tenerlo enchufado.</p>
<h2>Cómo interpretarlo</h2>
<p>Para calentar raciones pequeñas, el microondas es de lo más eficiente porque calienta directamente la comida y no el recipiente ni el aire. Para cantidades grandes o para gratinar, otros aparatos pueden salir mejor. Desde 2013 la normativa europea de diseño ecológico limita la espera de los aparatos nuevos a 1 W con pantalla, o 0,5 W sin ella; los microondas antiguos pueden gastar de 2 a 5 W.</p>
""",
        "faq": [
            ("¿Gasta mucha luz el microondas?", "Poca: con 10 minutos al día, unos 70-80 kWh al año, entre 10 y 13 €. Cada minuto de uso cuesta unos 0,3 céntimos."),
            ("¿Gasta el microondas enchufado sin usarlo?", "Sí, el reloj y la pantalla gastan de 0,5 a 3 W según el modelo: de 4 a 26 kWh al año. Si no usas el reloj, puedes desenchufarlo o usar una regleta con interruptor."),
            ("¿Qué gasta más, el microondas o el horno?", "Para calentar un plato, el horno gasta varias veces más porque tiene que calentar toda la cavidad, y tarda más."),
        ],
        "relacionadas": ["hervidor-o-microondas-calentar-agua", "microondas-potencia", "consumo-standby", "consumo-electrodomesticos"],
    },
    {
        "slug": "consumo-vitroceramica-anual",
        "titulo": "Cuánta luz gasta la vitrocerámica o la inducción",
        "titulo_seo": "Consumo de la vitrocerámica o la placa de inducción: kWh y euros al año",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año cocinar con vitrocerámica o placa de inducción según la potencia de los fuegos, el nivel y los minutos al día.",
        "palabras": ["cuanto gasta una vitroceramica", "consumo vitroceramica", "cuanto gasta una placa de induccion", "consumo induccion al año", "vitroceramica gasta mucha luz", "consumo placa induccion kwh", "coste cocinar vitroceramica"],
        "intro": "Pon la potencia de los fuegos que más usas (viene en la etiqueta de debajo de la placa o en el manual), cuántos sueles tener encendidos a la vez y cuántos minutos cocinas al día.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de cada fuego", "valor": 1800, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Los fuegos pequeños suelen tener 1.200-1.400 W; los medianos, 1.800-2.000 W, y los grandes, 2.300-3.000 W."},
            {"id": "f", "etiqueta": "Fuegos encendidos a la vez, de media", "valor": 1.5, "paso": "any", "min": 0},
            {"id": "niv", "etiqueta": "Nivel de potencia al que cocinas", "tipo": "opciones", "valor": "0.5",
             "opciones": [("0.3", "Bajo: fuego lento, guisos y mantener (alrededor del 30 %)"), ("0.5", "Medio: lo normal (alrededor del 50 %)"), ("0.7", "Alto: freír, hervir, plancha (alrededor del 70 %)")]},
            {"id": "m", "etiqueta": "Minutos al día con la placa encendida", "valor": 45, "paso": "any", "min": 0, "max": 1440, "unidad": "min"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = +v.w, f = +v.f, nv = Number(v.niv), m = +v.m, p = +v.p;
if (!(w > 0)) return "Pon la potencia de cada fuego en vatios.";
if (!(f > 0)) return "Pon cuántos fuegos usas a la vez.";
if (!(nv > 0)) return "Elige el nivel de potencia.";
if (!(m > 0 && m <= 1440)) return "Los minutos al día tienen que estar entre 0 y 1.440.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var kd = w * f * nv / 1000 * m / 60, k = kd * 365;
return [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Consumo al día (kWh)", kd, "num"], ["Coste al día", kd * p, "eur"],
  ["Coste al mes", k * p / 12, "eur"], ["Potencia media mientras cocinas (W)", w * f * nv, "int"], ["Coste de una hora con un fuego al máximo", w / 1000 * p, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">potencia media = potencia de cada fuego × fuegos a la vez × nivel<br>kWh al año = potencia media (W) ÷ 1.000 × minutos al día ÷ 60 × 365</code>
<p>La potencia de la etiqueta es la del fuego al máximo. Casi nunca se cocina así: en los niveles intermedios, la vitrocerámica enciende y apaga la resistencia, y la inducción baja la potencia, de modo que de media se gasta una fracción. El nivel elegido es esa fracción aproximada.</p>
<h2>Ejemplo</h2>
<p>Fuegos de 1.800 W, 1,5 a la vez de media, a nivel medio (50 %) y 45 minutos al día: la potencia media es 1.350 W y el consumo, 1,35 × 0,75 = 1,01 kWh al día, unos 370 kWh al año. A 0,15 €/kWh, <strong>unos 55 € al año</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Con la misma potencia en la etiqueta, la inducción calienta más rápido porque genera el calor directamente en el recipiente y pierde menos por el cristal, así que suele estar menos minutos encendida y gasta algo menos para el mismo plato. Tapar las ollas, usar el fuego del tamaño del recipiente y aprovechar el calor residual de la vitrocerámica en los últimos minutos son los ahorros más fáciles.</p>
""",
        "faq": [
            ("¿Gasta mucha luz la vitrocerámica?", "Es uno de los aparatos que más potencia tiene, pero se usa poco tiempo: en una casa normal, entre 250 y 500 kWh al año, de 40 a 75 € a 0,15 €/kWh."),
            ("¿Qué gasta menos, la vitrocerámica o la inducción?", "La inducción, porque calienta el recipiente directamente y tarda menos. La diferencia depende de cómo cocines, pero suele notarse en el tiempo encendida."),
            ("¿Cuánto cuesta una hora de vitrocerámica?", "Un fuego de 1.800 W al máximo durante una hora gasta 1,8 kWh, unos 27 céntimos a 0,15 €/kWh. A nivel medio, aproximadamente la mitad."),
        ],
        "relacionadas": ["coste-cocinar-induccion-gas", "consumo-horno-electrico-anual", "consumo-electrodomesticos", "precio-hora-luz"],
    },
    {
        "slug": "consumo-plancha-pelo-anual",
        "titulo": "Cuánta luz gastan la plancha del pelo y el rizador",
        "titulo_seo": "Consumo de la plancha del pelo o el rizador: kWh y euros al año",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año usar la plancha del pelo, el rizador o el cepillo térmico según su potencia, los minutos y las veces por semana.",
        "palabras": ["cuanto gasta una plancha de pelo", "consumo plancha pelo", "cuanta luz gasta el rizador", "consumo rizador pelo", "plancha de pelo gasta mucha luz", "consumo cepillo alisador", "vatios plancha pelo"],
        "intro": "Mira los vatios en el mango o en la caja de la plancha o del rizador, y pon cuánto tiempo está enchufado cada vez, contando lo que tarda en calentarse.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia del aparato", "valor": 50, "paso": "any", "min": 0, "unidad": "W",
             "ayuda": "Planchas y rizadores suelen tener entre 25 y 70 W; los cepillos de aire caliente, de 800 a 1.200 W, como un secador."},
            {"id": "m", "etiqueta": "Minutos enchufado cada vez", "valor": 20, "paso": "any", "min": 0, "max": 1440, "unidad": "min"},
            {"id": "u", "etiqueta": "Veces por semana (contando a todos en casa)", "valor": 4, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = +v.w, m = +v.m, u = +v.u, p = +v.p;
if (!(w > 0)) return "Pon la potencia en vatios.";
if (!(m > 0 && m <= 1440)) return "Los minutos cada vez tienen que estar entre 0 y 1.440.";
if (!(u > 0)) return "Pon cuántas veces a la semana se usa.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var kv = w / 1000 * m / 60, k = kv * u * 52;
return [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Energía cada vez (kWh)", kv, "num"], ["Coste cada vez", kv * p, "eur"],
  ["Coste al mes", k * p / 12, "eur"], ["Usos que salen por 1 €", p > 0 ? 1 / (kv * p) : 0, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh cada vez = potencia (W) ÷ 1.000 × minutos ÷ 60<br>kWh al año = kWh cada vez × veces por semana × 52</code>
<p>Las planchas y los rizadores tienen un termostato que mantiene las placas o el tubo a la temperatura elegida, así que, una vez calientes, gastan algo menos de su potencia nominal. Usar la potencia de la etiqueta da un resultado un poco por encima del real, que es lo prudente.</p>
<h2>Ejemplo</h2>
<p>Una plancha de 50 W enchufada 20 minutos, 4 veces por semana: 0,05 × 20 ÷ 60 = 0,0167 kWh cada vez y 0,0167 × 4 × 52 = 3,47 kWh al año. A 0,15 €/kWh, <strong>unos 52 céntimos al año</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>La plancha y el rizador gastan muy poco, mucho menos que el secador, que tiene veinte o treinta veces más potencia. Los cepillos de aire caliente son otra cosa: funcionan como un secador y gastan como él. Lo que más conviene vigilar con la plancha no es la factura, sino desenchufarla al terminar.</p>
""",
        "faq": [
            ("¿Gasta mucha luz la plancha del pelo?", "No: con un uso normal, menos de 5 kWh al año, menos de 1 € a 0,15 €/kWh. Cada uso cuesta en torno a un cuarto de céntimo."),
            ("¿Cuántos vatios tiene una plancha de pelo?", "La mayoría tienen entre 25 y 70 W. Algunas profesionales llegan a 100 W o más para calentar antes."),
            ("¿Gasta más el secador que la plancha?", "Mucho más: un secador de 2.000 W gasta en 10 minutos lo mismo que una plancha de 50 W en más de 6 horas."),
        ],
        "relacionadas": ["consumo-secador-pelo-anual", "consumo-plancha-ropa-anual", "consumo-electrodomesticos", "precio-hora-luz"],
    },
    {
        "slug": "coste-bomba-calor-piscina",
        "titulo": "Cuánto cuesta calentar la piscina con bomba de calor",
        "titulo_seo": "Coste de calentar la piscina con bomba de calor: kWh, euros y horas según el COP",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula la energía, el coste y las horas para calentar la piscina con una bomba de calor según el volumen, los grados que quieres subir y el COP.",
        "palabras": ["coste calentar piscina bomba de calor", "cuanto gasta una bomba de calor piscina", "consumo bomba de calor piscina", "calentar piscina cuanto cuesta", "bomba de calor piscina cop", "cuanto tarda en calentar una piscina", "climatizar piscina coste"],
        "intro": "Pon los metros cúbicos de agua de la piscina, a qué temperatura está y a cuál la quieres, y el COP y la potencia térmica de la bomba de calor (vienen en su ficha).",
        "campos": [
            {"id": "vol", "etiqueta": "Volumen de agua", "valor": 40, "paso": "any", "min": 0, "unidad": "m³",
             "ayuda": "Largo × ancho × profundidad media, en metros. 1 m³ son 1.000 litros."},
            {"id": "t0", "etiqueta": "Temperatura actual del agua", "valor": 18, "paso": "any", "unidad": "°C"},
            {"id": "t1", "etiqueta": "Temperatura que quieres", "valor": 27, "paso": "any", "unidad": "°C"},
            {"id": "cop", "etiqueta": "COP de la bomba de calor", "valor": 5, "paso": "any", "min": 0,
             "ayuda": "El COP dice cuántos kWh de calor da por cada kWh de luz. Con el aire templado suele estar entre 4 y 6; con frío, baja."},
            {"id": "pt", "etiqueta": "Potencia térmica de la bomba", "valor": 9, "paso": "any", "min": 0, "unidad": "kW"},
            {"id": "per", "etiqueta": "Grados que pierde el agua al día", "valor": 1, "paso": "any", "min": 0, "unidad": "°C",
             "ayuda": "Sin manta térmica, de 1 a 3 °C por noche según el viento y la temperatura; con manta, mucho menos. Pon 0 si solo quieres el primer calentamiento."},
            {"id": "d", "etiqueta": "Días que la mantienes caliente", "valor": 90, "paso": 1, "min": 0, "unidad": "días"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var V = +v.vol, t0 = +v.t0, t1 = +v.t1, cop = +v.cop, pt = +v.pt, per = +v.per || 0, d = +v.d || 0, p = +v.p;
if (!(V > 0)) return "Pon el volumen de agua en metros cúbicos.";
if (!(t1 > t0)) return "La temperatura que quieres tiene que ser mayor que la actual.";
if (!(cop > 0)) return "Pon el COP de la bomba de calor.";
if (!(pt > 0)) return "Pon la potencia térmica de la bomba en kW.";
if (per < 0 || d < 0) return "Las pérdidas y los días no pueden ser negativos.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var kc = 1.163;
var q1 = V * (t1 - t0) * kc, e1 = q1 / cop, qm = V * per * kc * d, em = qm / cop;
var r = [["Coste del primer calentamiento", e1 * p, "eur"], ["Luz del primer calentamiento (kWh)", e1, "num"], ["Calor que necesita el agua (kWh)", q1, "num"],
  ["Horas que tarda en calentarla", q1 / pt, "horas"], ["Potencia eléctrica aproximada (kW)", pt / cop, "num"]];
if (qm > 0) r.push(["Coste de mantenerla los " + d + " días", em * p, "eur"], ["Luz para mantenerla (kWh)", em, "num"], ["Horas al día de funcionamiento para mantenerla", V * per * kc / pt, "horas"], ["Coste total de la temporada", (e1 + em) * p, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Calentar un metro cúbico de agua un grado necesita 1.000 kg × 4,186 kJ/(kg·°C) = 4.186 kJ, que son 1,163 kWh de calor. La bomba de calor saca ese calor del aire y, por cada kWh de luz, da tantos kWh de calor como indica su COP:</p>
<code class="formula">calor (kWh) = m³ × grados × 1,163<br>luz (kWh) = calor ÷ COP<br>horas = calor ÷ potencia térmica (kW)</code>
<p>Para mantener la temperatura, la bomba tiene que reponer cada día los grados que pierde el agua por la noche, por evaporación y por el viento.</p>
<h2>Ejemplo</h2>
<p>Una piscina de 40 m³ que se quiere subir de 18 a 27 °C necesita 40 × 9 × 1,163 = 418,7 kWh de calor. Con un COP de 5 son 83,7 kWh de luz, <strong>unos 12,56 €</strong> a 0,15 €/kWh, y con una bomba de 9 kW tarda unas 46,5 horas. Si pierde 1 °C al día, mantenerla 90 días cuesta otros 125,60 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El primer calentamiento es barato; lo que encarece la temporada son las pérdidas diarias. Una manta térmica por la noche puede reducirlas a la mitad o menos, porque la mayor parte del calor se va por la evaporación de la superficie. El COP de la ficha suele medirse con el aire a 26 °C y el agua a 26 °C; en primavera u otoño, con el aire más frío, el COP real baja y el coste sube.</p>
""",
        "faq": [
            ("¿Cuánto cuesta calentar una piscina con bomba de calor?", "Subir 10 °C una piscina de 40 m³ necesita unos 465 kWh de calor: con un COP de 5, unos 93 kWh de luz, alrededor de 14 € a 0,15 €/kWh. Mantenerla caliente cuesta más que el primer calentamiento."),
            ("¿Cuánto tarda una bomba de calor en calentar la piscina?", "Depende de su potencia térmica: una de 9 kW sube 1 °C una piscina de 40 m³ en unas 5 horas. Por eso suele tardar de 2 a 4 días en el primer calentamiento."),
            ("¿Qué es el COP de una bomba de calor?", "El coeficiente de rendimiento: los kWh de calor que da por cada kWh de luz que gasta. Un COP de 5 significa que con 1 kWh de luz calienta el agua con 5 kWh."),
        ],
        "relacionadas": ["litros-piscina", "consumo-depuradora-piscina-anual", "calor-especifico", "precio-hora-luz"],
    },
    {
        "slug": "consumo-hervidor-agua-anual",
        "titulo": "Cuánta luz gasta el hervidor de agua",
        "titulo_seo": "Consumo del hervidor de agua: kWh y euros al año según cuántas veces lo usas",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año el hervidor de agua según las veces que lo pones y el agua que hierves, y cuánto ahorras hirviendo solo la que usas.",
        "palabras": ["cuanto gasta un hervidor de agua", "consumo hervidor agua", "cuanta luz gasta un hervidor", "hervidor electrico consumo al año", "coste hervir agua hervidor", "hervidor gasta mucha luz", "consumo tetera electrica"],
        "intro": "Pon cuántas veces pones el hervidor al día, cuánta agua sueles echar y cuánta usas de verdad (por ejemplo, una taza son unos 0,25 litros). La potencia solo sirve para calcular cuánto tarda.",
        "campos": [
            {"id": "n", "etiqueta": "Veces que lo pones al día", "valor": 3, "paso": "any", "min": 0},
            {"id": "l", "etiqueta": "Agua que echas cada vez", "valor": 0.5, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "lu", "etiqueta": "Agua que usas de verdad cada vez", "valor": 0.25, "paso": "any", "min": 0, "unidad": "L", "ayuda": "Una taza grande son unos 0,25 L; muchos hervidores piden un mínimo de 0,3 a 0,5 L."},
            {"id": "t", "etiqueta": "Temperatura del agua del grifo", "valor": 15, "paso": "any", "min": 0, "max": 99, "unidad": "°C", "ayuda": "En invierno, de 8 a 12 °C; en verano, de 18 a 25 °C."},
            {"id": "w", "etiqueta": "Potencia del hervidor", "valor": 2200, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var n = +v.n, l = +v.l, lu = +v.lu, t = +v.t, w = +v.w, p = +v.p, ef = 0.85;
if (!(n > 0)) return "Pon cuántas veces usas el hervidor al día.";
if (!(l > 0)) return "Pon cuánta agua echas cada vez.";
if (!(lu >= 0) || lu > l) return "El agua que usas no puede ser más que la que echas.";
if (!(t >= 0 && t < 100)) return "La temperatura del grifo tiene que estar entre 0 y 99 °C.";
if (!(w > 0)) return "Pon la potencia del hervidor en vatios.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var kv = l * 4.186 * (100 - t) / 3600 / ef, k = kv * n * 365, kj = lu * 4.186 * (100 - t) / 3600 / ef * n * 365;
return [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Coste al mes", k * p / 12, "eur"], ["Coste de cada hervida", kv * p, "eur"],
  ["Energía de cada hervida (kWh)", kv, "num"], ["Minutos que tarda en hervir", kv * 1000 / w * 60, "num"],
  ["Coste al año hirviendo solo el agua que usas", kj * p, "eur"], ["Ahorro al año hirviendo solo lo que usas", (k - kj) * p, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La energía para hervir agua depende de cuánta agua es y de cuántos grados hay que subirla, no de la potencia del hervidor: uno más potente tarda menos, pero gasta lo mismo.</p>
<code class="formula">kWh por hervida = litros × 4,186 × (100 − temperatura del grifo) ÷ 3.600 ÷ 0,85<br>kWh al año = kWh por hervida × veces al día × 365<br>minutos = kWh por hervida × 1.000 ÷ potencia (W) × 60</code>
<p>4,186 kJ es lo que cuesta subir un grado un litro de agua, y 3.600 kJ son 1 kWh. Se supone que el hervidor aprovecha el 85 % de la electricidad: el resto calienta la jarra y se escapa en el vapor.</p>
<h2>Ejemplo</h2>
<p>Tres hervidas al día de medio litro con agua del grifo a 15 °C: 0,5 × 4,186 × 85 ÷ 3.600 ÷ 0,85 = 0,058 kWh cada una. Al año, 0,058 × 3 × 365 = 63,7 kWh: <strong>unos 9,55 € al año</strong> a 0,15 €/kWh. Si solo usas un cuarto de litro cada vez, la mitad del agua se calienta para nada, y hervir solo lo que usas ahorraría unos 4,77 € al año.</p>
<h2>Cómo interpretarlo</h2>
<p>El hervidor es de las formas más eficientes de calentar agua, porque la resistencia está en contacto directo con ella. Lo que más gasta es hervir más agua de la que vas a usar o volver a hervir el agua que se ha enfriado. Usa la escala de la jarra y respeta el mínimo que marca, que protege la resistencia. Para un té verde o una infusión no hace falta llegar a 100 °C: algunos hervidores dejan elegir la temperatura.</p>
""",
        "faq": [
            ("¿Gasta mucha luz el hervidor de agua?", "Poca: hervir medio litro cuesta menos de un céntimo. Aunque su potencia es alta (2.000-3.000 W), funciona solo dos o tres minutos cada vez."),
            ("¿Gasta menos un hervidor de menos potencia?", "No: para la misma agua gasta casi la misma energía, solo que tarda más. La potencia cambia el tiempo, no el consumo."),
            ("¿Es mejor el hervidor o el microondas para calentar agua?", "Para hervir agua, el hervidor suele gastar menos y tardar menos que el microondas, que aprovecha peor la electricidad."),
        ],
        "relacionadas": ["hervidor-o-microondas-calentar-agua", "consumo-microondas-anual", "consumo-electrodomesticos", "consumo-standby"],
    },
    {
        "slug": "consumo-freidora-aire-anual",
        "titulo": "Cuánta luz gasta la freidora de aire",
        "titulo_seo": "Consumo de la freidora de aire: kWh y euros al año según la potencia y los minutos",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año usar la freidora de aire según su potencia, los minutos de cada uso, el precalentado y cuántas veces la usas a la semana.",
        "palabras": ["cuanto gasta una freidora de aire", "consumo freidora de aire", "cuanta luz gasta una airfryer", "freidora sin aceite consumo", "freidora de aire gasta mucha luz", "consumo airfryer al año", "coste freidora de aire"],
        "intro": "Pon la potencia de la freidora (viene en la etiqueta de debajo o en la caja), cuántos minutos la tienes funcionando cada vez y cuántas veces la usas a la semana.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia de la freidora", "valor": 1500, "paso": "any", "min": 0, "unidad": "W", "ayuda": "Las de 3-5 litros suelen tener 1.300-1.700 W; las grandes o de dos cestas, 1.700-2.400 W."},
            {"id": "pre", "etiqueta": "Minutos de precalentado", "valor": 3, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "m", "etiqueta": "Minutos de cocción cada vez", "valor": 20, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "fr", "etiqueta": "Temperatura a la que cocinas", "tipo": "opciones", "valor": "0.7", "opciones": [("0.55", "Baja: 150-170 °C (resistencia encendida alrededor del 55 % del tiempo)"), ("0.7", "Media: 180-200 °C (alrededor del 70 %)"), ("0.85", "Alta: 200 °C o más (alrededor del 85 %)")]},
            {"id": "s", "etiqueta": "Veces que la usas a la semana", "valor": 4, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var w = +v.w, pre = +v.pre || 0, m = +v.m, f = Number(v.fr), s = +v.s, p = +v.p;
if (!(w > 0)) return "Pon la potencia de la freidora en vatios.";
if (pre < 0) return "El precalentado no puede ser negativo.";
if (!(m > 0)) return "Pon los minutos de cocción.";
if (!(f > 0)) return "Elige la temperatura.";
if (!(s > 0)) return "Pon cuántas veces la usas a la semana.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var ku = w / 1000 * pre / 60 + w / 1000 * f * m / 60, k = ku * s * 52;
return [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Coste al mes", k * p / 12, "eur"], ["Coste de cada uso", ku * p, "eur"],
  ["Consumo de cada uso (kWh)", ku, "num"], ["Potencia media mientras cocina (W)", w * f, "int"], ["Coste de una hora a máxima potencia", w / 1000 * p, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh por uso = potencia (W) ÷ 1.000 × [minutos de precalentado + fracción encendida × minutos de cocción] ÷ 60<br>kWh al año = kWh por uso × veces a la semana × 52</code>
<p>La freidora de aire es un horno pequeño con un ventilador potente. Mientras precalienta, la resistencia va a toda potencia; después, el termostato la enciende y la apaga para mantener la temperatura, y el ventilador sigue en marcha. La fracción elegida es una aproximación de ese tiempo encendida: cuanto más alta la temperatura, más tiempo pasa encendida.</p>
<h2>Ejemplo</h2>
<p>Una freidora de 1.500 W usada 4 veces a la semana, con 3 minutos de precalentado y 20 de cocción a 180-200 °C: 1,5 × (3 + 0,7 × 20) ÷ 60 = 0,425 kWh por uso. Al año, 0,425 × 4 × 52 = 88,4 kWh: <strong>unos 13,26 € al año</strong> a 0,15 €/kWh, unos 6 céntimos cada vez.</p>
<h2>Cómo interpretarlo</h2>
<p>Para raciones pequeñas, la freidora de aire gasta bastante menos que el horno, porque calienta un espacio mucho más pequeño y tarda menos. Si tienes que hacer varias tandas porque no cabe todo, la ventaja se reduce. Muchas recetas no necesitan precalentado, y no llenar demasiado la cesta hace que el aire circule y la comida se haga antes. Para medir el consumo real puedes usar un enchufe medidor.</p>
""",
        "faq": [
            ("¿Gasta mucha luz la freidora de aire?", "Menos de lo que parece: una de 1.500 W usada 20 minutos gasta unos 0,4 kWh, alrededor de 6 céntimos a 0,15 €/kWh."),
            ("¿Gasta la freidora de aire toda su potencia todo el rato?", "No. La potencia de la etiqueta es la máxima; cuando llega a la temperatura, la resistencia se enciende y se apaga, así que la media es menor."),
            ("¿Qué gasta más, la freidora de aire o el horno?", "Para la misma receta pequeña, el horno suele gastar dos o tres veces más, porque tiene más potencia, más espacio que calentar y más precalentado."),
        ],
        "relacionadas": ["coste-luz-freidora-aire-receta", "freidora-de-aire", "consumo-horno-electrico-anual", "consumo-electrodomesticos"],
    },
    {
        "slug": "consumo-nevera-bebidas-anual",
        "titulo": "Cuánta luz gasta una nevera de bebidas o una vinoteca",
        "titulo_seo": "Consumo de una nevera pequeña, minibar o vinoteca: kWh y euros al año",
        "categoria": "dia-a-dia",
        "descripcion": "Calcula los kWh y lo que cuesta al año una nevera pequeña de bebidas, un minibar o una vinoteca según la etiqueta energética o el tipo de frío y dónde está.",
        "palabras": ["cuanto gasta una nevera pequeña", "consumo vinoteca", "cuanta luz gasta un minibar", "consumo nevera de bebidas", "nevera termoelectrica consumo", "vinoteca gasta mucha luz", "consumo mini nevera al año"],
        "intro": "Lo más fiable es el consumo en kWh al año de la etiqueta energética. Si no lo tienes, elige el tipo de frío: las termoeléctricas (silenciosas, sin motor) gastan bastante más que las de compresor.",
        "campos": [
            {"id": "t", "etiqueta": "Cómo sé el consumo", "tipo": "opciones", "valor": "etiqueta", "opciones": [("etiqueta", "Lo pone la etiqueta energética (kWh al año)"), ("comp", "No lo sé: es de compresor (estimación de unos 130 kWh al año)"), ("termo", "No lo sé: es termoeléctrica (estimación de unos 400 kWh al año)")]},
            {"id": "k", "etiqueta": "Consumo de la etiqueta", "valor": 120, "paso": "any", "min": 0, "unidad": "kWh/año", "segun": {"t": {"comp": None, "termo": None}}},
            {"id": "u", "etiqueta": "Dónde está", "tipo": "opciones", "valor": "1", "opciones": [("1", "Dentro de casa (20-25 °C)"), ("1.25", "Sitio caluroso: garaje, terraza o junto a un horno (unos 30 °C)"), ("0.85", "Sitio fresco: sótano o bodega (unos 15 °C)")]},
            {"id": "m", "etiqueta": "Meses al año que la tienes enchufada", "valor": 12, "paso": "any", "min": 0, "max": 12},
            {"id": "p", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh"},
        ],
        "calculo": r"""
var base = v.t === "etiqueta" ? +v.k : v.t === "comp" ? 130 : v.t === "termo" ? 400 : NaN, u = Number(v.u), m = +v.m, p = +v.p;
if (!(base > 0)) return "Pon el consumo de la etiqueta en kWh al año.";
if (!(u > 0)) return "Elige dónde está.";
if (!(m > 0 && m <= 12)) return "Los meses tienen que estar entre 0 y 12.";
if (!(p >= 0)) return "El precio de la luz no puede ser negativo.";
var k = base * u * m / 12;
return [["Coste al año", k * p, "eur"], ["Consumo al año (kWh)", k, "num"], ["Coste al mes enchufada", k * p / m, "eur"], ["Consumo al día (kWh)", k / (m / 12 * 365), "num"],
  ["Potencia media continua (W)", k * 1000 / (m / 12 * 8760), "num"], ["Ahorro al año si fuera de compresor eficiente (100 kWh/año en casa)", Math.max(0, k - 100 * u * m / 12) * p, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">kWh al año = consumo de la etiqueta × ajuste por el sitio × meses enchufada ÷ 12</code>
<p>Desde 2021, la etiqueta energética europea de frigoríficos, congeladores y vinotecas da el consumo en kWh al año medido en un ensayo normalizado. La etiqueta mide con el aparato en una sala templada y sin abrir la puerta. En un sitio caluroso trabaja más y gasta más; en uno fresco, menos. Los ajustes de la lista son aproximaciones. Si no tienes la etiqueta, se usa una estimación típica: unos 130 kWh al año para una nevera pequeña de compresor y unos 400 kWh para una termoeléctrica, que funciona sin parar a unos 45-50 W.</p>
<h2>Ejemplo</h2>
<p>Una vinoteca con 120 kWh al año en la etiqueta, dentro de casa y enchufada todo el año: 120 kWh, <strong>18 € al año</strong> a 0,15 €/kWh, 1,50 € al mes. Si la misma nevera está en un garaje caluroso, sube a unos 150 kWh y 22,50 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Las neveras termoeléctricas (con placa Peltier) son silenciosas y no vibran, pero son poco eficientes y solo enfrían unos 15-20 °C por debajo del ambiente: en un garaje en verano casi no enfrían. Las de compresor gastan menos y enfrían más. Para ahorrar, deja espacio detrás para que respire, no la pongas al sol ni junto al horno, y desenchúfala los meses que no la uses, con la puerta entreabierta para que no salga moho.</p>
""",
        "faq": [
            ("¿Gasta mucha luz una nevera pequeña de bebidas?", "Una de compresor moderna, de 80 a 150 kWh al año: entre 12 y 23 € a 0,15 €/kWh. Una termoeléctrica puede gastar el triple."),
            ("¿Gasta mucho una vinoteca?", "Las de compresor pequeñas suelen estar entre 100 y 200 kWh al año según la etiqueta; las grandes de dos zonas pueden pasar de 200 kWh."),
            ("¿Qué es una nevera termoeléctrica?", "Una que enfría con una placa Peltier en lugar de un compresor. No hace ruido, pero gasta más y enfría menos, sobre todo si hace calor."),
        ],
        "relacionadas": ["consumo-congelador-arcon-anual", "ahorro-cambiar-frigorifico", "consumo-electrodomesticos", "consumo-standby"],
    },
]

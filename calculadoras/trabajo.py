CALCULADORAS = [
    {
        "slug": "sueldo-por-hora",
        "titulo": "Calculadora de sueldo por hora",
        "titulo_seo": "Sueldo por hora: pasa tu salario anual a euros por hora",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobras por hora a partir de tu sueldo anual bruto, tus horas semanales y las semanas que trabajas al año.",
        "palabras": ["precio hora", "salario hora", "cuanto gano por hora"],
        "intro": "Convierte tu sueldo anual en lo que realmente ganas por cada hora de trabajo.",
        "campos": [
            {"id": "anual", "etiqueta": "Sueldo bruto anual", "valor": 24000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "horas", "etiqueta": "Horas a la semana", "valor": 40, "unidad": "h", "min": 1, "paso": 0.5},
            {"id": "semanas", "etiqueta": "Semanas trabajadas al año", "valor": 46, "unidad": "semanas", "min": 1, "max": 52, "paso": 1, "ayuda": "52 menos vacaciones y festivos. Con 30 días naturales de vacaciones (22 laborables) y 14 festivos entre semana salen unas 45."},
        ],
        "calculo": r"""
var horasAnio = v.horas * v.semanas;
if (horasAnio <= 0) return "Las horas y las semanas tienen que ser mayores que 0.";
return [["Sueldo bruto por hora", v.anual / horasAnio, "eur"], ["Horas trabajadas al año", horasAnio, "int"], ["Por semana trabajada", v.anual / v.semanas, "eur"], ["Por día (5 días/semana)", v.anual / v.semanas / 5, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Dividimos el sueldo bruto anual entre las horas que trabajas de verdad en un año: horas semanales por semanas trabajadas. Si no descuentas vacaciones y festivos, el precio por hora sale más bajo de lo real.</p>
<code class="formula">Sueldo por hora = Sueldo anual / (horas semanales · semanas trabajadas)</code>
<h2>Ejemplos resueltos</h2>
<table><tr><th>Sueldo bruto anual</th><th>Jornada</th><th>Semanas trabajadas</th><th>Horas al año</th><th>Por hora</th></tr>
<tr><td>18.000 €</td><td>30 h/semana</td><td>46</td><td>1.380 h</td><td>13,04 €</td></tr>
<tr><td>24.000 €</td><td>40 h/semana</td><td>46</td><td>1.840 h</td><td>13,04 €</td></tr>
<tr><td>30.000 €</td><td>40 h/semana</td><td>46</td><td>1.840 h</td><td>16,30 €</td></tr>
<tr><td>40.000 €</td><td>37,5 h/semana</td><td>47</td><td>1.762,5 h</td><td>22,70 €</td></tr>
</table>
<p>Fíjate en los dos primeros: 18.000 € con una jornada de 30 horas semanales dan lo mismo por hora que 24.000 € a jornada completa. Para comparar ofertas con horarios distintos, el precio por hora es más justo que el sueldo anual.</p>
""",
        "faq": [
            ("¿Es bruto o neto?", "Bruto. Para el neto, introduce tu sueldo neto anual en lugar del bruto."),
            ("¿Sirve para autónomos?", "Sí: pon tus ingresos anuales y las horas que facturas o trabajas."),
            ("¿Cuántas semanas trabajo al año?", "Resta a las 52 semanas tus vacaciones y los festivos, contando cada 5 días laborables libres como una semana. Por ejemplo, con 22 días laborables de vacaciones (4,4 semanas) y 10 festivos entre semana (2 semanas) quedan 45,6 semanas."),
            ("¿Cómo comparo una oferta por horas con un sueldo fijo?", "Calcula aquí el precio por hora del sueldo fijo con su jornada real y compáralo con la tarifa por hora. Ten en cuenta si la oferta por horas paga o no las vacaciones y los festivos."),
        ],
        "relacionadas": ["sueldo-pagas", "horas-extra"],
    },
    {
        "slug": "sueldo-pagas",
        "titulo": "Calculadora de sueldo en 12 o 14 pagas",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula tu sueldo mensual a partir del salario anual en 12 pagas, 14 pagas o 14 pagas prorrateadas.",
        "palabras": ["pagas extra", "prorrateo", "salario mensual", "nomina"],
        "intro": "Pasa tu sueldo anual a mensual según cómo te pague tu empresa, o al revés.",
        "campos": [
            {"id": "anual", "etiqueta": "Sueldo anual", "valor": 28000, "unidad": "€", "min": 0, "paso": 500},
        ],
        "calculo": r"""
return [["Mensual en 12 pagas", v.anual / 12, "eur"], ["Mensual en 14 pagas", v.anual / 14, "eur"], ["Cada paga extra (14 pagas)", v.anual / 14, "eur"], ["Prorrateo de extras al mes", v.anual / 14 * 2 / 12, "eur"]];
""",
        "explicacion": """
<h2>12 o 14 pagas: cobras lo mismo al año</h2>
<p>El sueldo anual es el mismo; solo cambia cómo se reparte. En 14 pagas cobras doce mensualidades más dos pagas extra (normalmente en verano y Navidad). En 12 pagas, las extras se prorratean y se suman a cada mes.</p>
<code class="formula">Mensual en 14 pagas = anual / 14 · Mensual en 12 pagas = anual / 12</code>
""",
        "faq": [
            ("¿Qué es mejor, 12 o 14 pagas?", "Al año cobras lo mismo. Con 12 pagas tienes más cada mes; con 14 recibes dos ingresos extra que ayudan a cubrir gastos de verano o Navidad."),
        ],
        "relacionadas": ["sueldo-por-hora", "subida-salarial"],
    },
    {
        "slug": "horas-extra",
        "titulo": "Calculadora de horas extra",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto debes cobrar por tus horas extra según el precio de tu hora normal y el recargo de tu convenio.",
        "palabras": ["horas extraordinarias", "recargo", "plus"],
        "intro": "Introduce tu precio por hora, el recargo que aplica tu convenio y las horas extra que has hecho.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de tu hora normal", "valor": 12, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "recargo", "etiqueta": "Recargo por hora extra", "valor": 25, "unidad": "%", "min": 0, "paso": 5, "ayuda": "Lo marca tu convenio. Por ley no puede ser inferior al precio de la hora normal."},
            {"id": "horas", "etiqueta": "Horas extra realizadas", "valor": 10, "unidad": "h", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var hx = v.precio * (1 + v.recargo / 100);
return [["Total por horas extra", hx * v.horas, "eur"], ["Precio de cada hora extra", hx, "eur"], ["Diferencia frente a horas normales", (hx - v.precio) * v.horas, "eur"]];
""",
        "explicacion": """
<h2>Cómo se pagan las horas extra</h2>
<p>En España, el convenio colectivo o el contrato fijan cómo se pagan las horas extraordinarias, con la condición de que nunca valgan menos que una hora ordinaria. También pueden compensarse con descanso.</p>
<code class="formula">Hora extra = precio hora · (1 + recargo)</code>
""",
        "faq": [
            ("¿Cuántas horas extra se pueden hacer?", "En España el máximo general es de 80 horas extra al año, sin contar las compensadas con descanso."),
        ],
        "relacionadas": ["sueldo-por-hora"],
    },
    {
        "slug": "subida-salarial",
        "titulo": "Calculadora de subida salarial",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el porcentaje de tu subida de sueldo y si compensa la inflación: subida nominal y subida real.",
        "palabras": ["aumento de sueldo", "subida real", "ipc"],
        "intro": "Compara tu sueldo anterior y el nuevo, y descubre si has ganado poder adquisitivo después de la inflación.",
        "campos": [
            {"id": "antes", "etiqueta": "Sueldo anterior", "valor": 25000, "unidad": "€", "min": 0.01, "paso": 500},
            {"id": "ahora", "etiqueta": "Sueldo nuevo", "valor": 26000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "inflacion", "etiqueta": "Inflación del periodo", "valor": 3, "unidad": "%", "paso": 0.1},
        ],
        "calculo": r"""
if (v.antes <= 0) return "El sueldo anterior tiene que ser mayor que 0.";
var nominal = (v.ahora / v.antes - 1) * 100;
var real = ((v.ahora / v.antes) / (1 + v.inflacion / 100) - 1) * 100;
return [["Subida real (descontando inflación)", real, "pct"], ["Subida nominal", nominal, "pct"], ["Aumento en euros", v.ahora - v.antes, "eur"], ["Sueldo para mantener poder de compra", v.antes * (1 + v.inflacion / 100), "eur"]];
""",
        "explicacion": """
<h2>Subida nominal y subida real</h2>
<p>La subida nominal es cuánto ha aumentado tu sueldo en euros. La real descuenta la inflación: si los precios suben más que tu sueldo, en realidad puedes comprar menos que antes.</p>
<code class="formula">Subida real = (Sueldo nuevo / Sueldo anterior) / (1 + inflación) − 1</code>
""",
        "faq": [
            ("¿Qué inflación uso?", "La variación del IPC del periodo de la subida, que publica el INE en España."),
        ],
        "relacionadas": ["inflacion", "sueldo-pagas"],
    },
    {
        "slug": "vacaciones-proporcionales",
        "titulo": "Calculadora de vacaciones proporcionales",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula los días de vacaciones que te corresponden según el tiempo trabajado en el año y los que te quedan por disfrutar.",
        "palabras": ["dias de vacaciones", "finiquito vacaciones", "vacaciones no disfrutadas"],
        "intro": "Útil si empiezas o terminas un trabajo a mitad de año, o para saber cuántos días te quedan.",
        "campos": [
            {"id": "dias", "etiqueta": "Días de vacaciones al año", "valor": 30, "unidad": "días", "min": 0, "paso": 1, "ayuda": "En España el mínimo legal son 30 días naturales."},
            {"id": "inicio", "etiqueta": "Fecha de inicio del periodo", "tipo": "fecha", "valor": "2026-01-01"},
            {"id": "fin", "etiqueta": "Fecha de fin (o de baja)", "tipo": "fecha", "valor": "hoy"},
            {"id": "disfrutados", "etiqueta": "Días ya disfrutados", "valor": 0, "unidad": "días", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var a = new Date(v.inicio), b = new Date(v.fin);
if (isNaN(a) || isNaN(b)) return "Elige las dos fechas.";
var trabajados = Math.round((b - a) / 86400000) + 1;
if (trabajados <= 0) return "La fecha de fin tiene que ser posterior a la de inicio.";
var dias = Math.min(v.dias, v.dias * trabajados / 365);
return [["Días que te corresponden", dias, "num"], ["Días pendientes", dias - v.disfrutados, "num"], ["Días trabajados en el periodo", trabajados, "dias"]];
""",
        "explicacion": """
<h2>Cómo se calculan las vacaciones proporcionales</h2>
<p>Las vacaciones se generan a medida que trabajas. Si no has trabajado el año completo, te corresponde la parte proporcional a los días trabajados.</p>
<code class="formula">Días que corresponden = días anuales · días trabajados / 365</code>
<p>Si dejas la empresa con vacaciones pendientes, se pagan en el finiquito. Tu convenio puede mejorar los días y la forma de cálculo.</p>
""",
        "faq": [
            ("¿Son días naturales o laborables?", "La ley española habla de 30 días naturales; muchos convenios los expresan como 22 laborables. Usa la cifra que aparezca en tu contrato o convenio."),
        ],
        "relacionadas": ["descuento-huelga", "dias-entre-fechas"],
    },
    {
        "slug": "descuento-huelga",
        "titulo": "Calculadora de descuento por huelga",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula aproximadamente cuánto te descuentan de la nómina por cada día de huelga según tu sueldo bruto anual.",
        "palabras": ["huelga", "descuento nomina", "dia de huelga"],
        "intro": "Estimación rápida de lo que dejas de cobrar por hacer huelga, incluida la parte de pagas extra y descanso.",
        "campos": [
            {"id": "anual", "etiqueta": "Sueldo bruto anual", "valor": 24000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "dias", "etiqueta": "Días de huelga", "valor": 1, "unidad": "días", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var diario = v.anual / 365;
return [["Descuento estimado", diario * v.dias, "eur"], ["Descuento por día", diario, "eur"]];
""",
        "explicacion": """
<h2>Cómo se descuenta un día de huelga</h2>
<p>Durante la huelga se suspende el contrato y no se cobra el salario de ese día, ni la parte proporcional de pagas extra y del descanso semanal. Por eso el descuento suele ser algo mayor que dividir el sueldo mensual entre los días laborables.</p>
<p>Esta calculadora usa una aproximación muy común: el sueldo bruto anual dividido entre 365 días. El descuento exacto depende de tu convenio y de cómo calcula la nómina tu empresa.</p>
""",
        "faq": [
            ("¿Me quitan también las vacaciones?", "No. La huelga no reduce los días de vacaciones."),
            ("¿Cotizo durante la huelga?", "Durante la huelga estás en situación de alta especial en la Seguridad Social, pero sin cotización por esos días."),
        ],
        "relacionadas": ["sueldo-pagas", "vacaciones-proporcionales"],
    },
    {
        "slug": "tarifa-freelance",
        "titulo": "Calculadora de tarifa por hora para freelance",
        "titulo_seo": "Cuánto cobrar por hora como freelance o autónomo",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por hora o por día como autónomo o freelance para llegar a los ingresos que quieres y cubrir tus gastos.",
        "palabras": ["autonomo", "freelance", "tarifa", "precio hora", "cuanto cobrar"],
        "intro": "Pon lo que quieres ganar al año, tus gastos del negocio y las horas que de verdad puedes facturar.",
        "campos": [
            {"id": "ingresos", "etiqueta": "Ingresos anuales que quieres (antes de impuestos)", "valor": 30000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "gastos", "etiqueta": "Gastos anuales del negocio", "valor": 6000, "unidad": "€", "min": 0, "paso": 500, "ayuda": "Cuota de autónomo, gestoría, software, equipo, local…"},
            {"id": "semanas", "etiqueta": "Semanas de trabajo al año", "valor": 46, "min": 1, "max": 52, "paso": 1},
            {"id": "horas", "etiqueta": "Horas facturables a la semana", "valor": 25, "unidad": "h", "min": 1, "paso": 1, "ayuda": "Sin contar emails, comerciales ni administración."},
        ],
        "calculo": r"""
var h = v.semanas * v.horas;
var tarifa = (v.ingresos + v.gastos) / h;
return [["Tarifa por hora mínima", tarifa, "eur"], ["Tarifa por día (8 h)", tarifa * 8, "eur"], ["Facturación anual necesaria", v.ingresos + v.gastos, "eur0"], ["Horas facturables al año", h, "int"]];
""",
        "explicacion": """
<h2>Cómo calcular tu tarifa</h2>
<p>Un freelance no factura todas las horas que trabaja: parte del tiempo se va en buscar clientes, en administración y en formación. Por eso hay que dividir lo que necesitas facturar entre las horas que de verdad puedes cobrar.</p>
<code class="formula">Tarifa = (ingresos deseados + gastos) / (semanas × horas facturables)</code>
<p>El resultado no incluye IVA ni el IRPF que pagarás sobre tus beneficios.</p>
""",
        "faq": [
            ("¿Cuántas horas se facturan normalmente?", "Muchos freelance facturan entre el 50 % y el 70 % de las horas que trabajan."),
        ],
        "relacionadas": ["sueldo-por-hora", "margen-beneficio"],
    },
    {
        "slug": "sueldo-neto-espana",
        "titulo": "Calculadora de sueldo neto en España 2026",
        "titulo_seo": "Sueldo bruto a neto 2026: calculadora de nómina con IRPF",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Pasa tu sueldo bruto anual a neto en 2026: cotizaciones a la Seguridad Social y retención de IRPF según el algoritmo de la Agencia Tributaria.",
        "palabras": ["bruto a neto", "sueldo neto", "nomina", "irpf 2026", "retencion", "salario neto"],
        "intro": "Pon tu sueldo bruto anual, el tipo de contrato y tus hijos. Te decimos cuánto cobrarás limpio al mes y qué retención de IRPF te corresponde.",
        "campos": [
            {"id": "bruto", "etiqueta": "Sueldo bruto anual", "valor": 30000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "pagas", "etiqueta": "Número de pagas", "tipo": "opciones", "valor": 14, "opciones": [(14, "14 pagas"), (12, "12 pagas (extras prorrateadas)")]},
            {"id": "contrato", "etiqueta": "Tipo de contrato", "tipo": "opciones", "valor": "indefinido", "opciones": [("indefinido", "Indefinido"), ("temporal", "Temporal")]},
            {"id": "hijos", "etiqueta": "Hijos menores de 25 años que viven contigo", "tipo": "opciones", "valor": 0,
             "opciones": [(0, "Ninguno"), (1, "1"), (2, "2"), (3, "3"), (4, "4 o más")]},
        ],
        "calculo": r"""
var b = v.bruto;
if (!(b > 0)) return "Pon tu sueldo bruto anual.";
var cot = Math.min(b, 61214.40) * (v.contrato === "temporal" ? 0.0655 : 0.065);
var rnt = b - cot;
var red = rnt <= 14852 ? 7302 : rnt <= 17673.52 ? 7302 - 1.75 * (rnt - 14852) : rnt < 19747.5 ? 2364.34 - 1.14 * (rnt - 17673.52) : 0;
var base = Math.max(0, rnt - Math.min(2000, rnt) - red - (v.hijos >= 3 ? 600 : 0));
var esc = function (x) {
  var t = [[0, 0.19], [12450, 0.24], [20200, 0.30], [35200, 0.37], [60000, 0.45], [300000, 0.47]], c = 0;
  for (var i = 0; i < t.length; i++) { var hasta = i + 1 < t.length ? t[i + 1][0] : Infinity; if (x > t[i][0]) c += (Math.min(x, hasta) - t[i][0]) * t[i][1]; }
  return c;
};
var minimo = 5550 + [0, 2400, 5100, 9100, 13600][v.hijos];
var cuota = Math.max(0, esc(base) - esc(minimo));
var limite = [15876, 16342, 16867, 16867, 16867][v.hijos];
if (b <= limite) cuota = 0;
else if (b <= 35200) cuota = Math.min(cuota, (b - limite) * 0.43);
var tipo = Math.floor(cuota / b * 10000) / 100;
var ret = b * tipo / 100;
var neto = b - cot - ret;
return [["Sueldo neto al mes", neto / v.pagas, "eur"], ["Sueldo neto al año", neto, "eur"], ["Retención de IRPF", tipo, "pct"], ["IRPF retenido al año", ret, "eur"], ["Seguridad Social al año", cot, "eur"]];
""",
        "explicacion": """
<h2>Cómo pasamos de bruto a neto</h2>
<p>Del sueldo bruto se restan dos cosas: las <strong>cotizaciones a la Seguridad Social</strong> que paga el trabajador y la <strong>retención de IRPF</strong>.</p>
<p><strong>Seguridad Social (2026):</strong> 4,70 % de contingencias comunes, 1,55 % de desempleo (1,60 % si el contrato es temporal), 0,10 % de formación profesional y 0,15 % del mecanismo de equidad intergeneracional. En total, un 6,50 % (6,55 % con contrato temporal), con una base máxima de 5.101,20 € al mes. Fuente: Orden PJC/297/2026 (BOE de 31 de marzo de 2026).</p>
<p><strong>IRPF:</strong> seguimos el algoritmo de retenciones 2026 de la Agencia Tributaria: al sueldo menos cotizaciones le restamos 2.000 € de gastos y la reducción por rendimientos del trabajo; aplicamos la escala de retención (19 %, 24 %, 30 %, 37 %, 45 % y 47 %) y descontamos la parte que corresponde al mínimo personal (5.550 €) y por hijos. Los sueldos por debajo del límite exento (15.876 € sin hijos) no tienen retención.</p>
<code class="formula">Neto = Bruto − Seguridad Social − Retención de IRPF</code>
<p>La retención es un adelanto: lo que pagas de verdad se ajusta en la declaración de la renta y depende de tu comunidad autónoma y de tu situación familiar. No incluimos la cotización adicional de solidaridad, que solo afecta a sueldos por encima de 61.214 € y supone pocas decenas de euros al año para el trabajador.</p>
""",
        "faq": [
            ("¿Por qué mi nómina tiene otra retención?", "La empresa tiene en cuenta datos que aquí no pedimos: si tu pareja tiene ingresos, la edad de tus hijos, una discapacidad, la movilidad geográfica o si pediste un tipo más alto. Usa el resultado como referencia."),
            ("¿Cobro lo mismo en 12 que en 14 pagas?", "Al año, sí. Con 14 pagas cada mensualidad es más pequeña, pero en junio y diciembre cobras una paga extra."),
            ("¿Qué pasa si me retienen de más?", "Lo recuperas en la declaración de la renta del año siguiente. Si te retienen de menos, te tocará pagar la diferencia."),
        ],
        "relacionadas": ["sueldo-pagas", "sueldo-por-hora", "subida-salarial"],
    },
    {
        "slug": "finiquito",
        "titulo": "Calculadora de finiquito",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula tu finiquito: días de sueldo del último mes, vacaciones no disfrutadas y la parte de las pagas extra que has generado.",
        "palabras": ["finiquito", "liquidacion", "baja voluntaria", "vacaciones no disfrutadas", "pagas extra"],
        "intro": "Pon tu sueldo, la fecha de tu último día y las vacaciones que te quedan. Te damos una estimación del finiquito en bruto.",
        "campos": [
            {"id": "anual", "etiqueta": "Sueldo bruto anual", "valor": 24000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "pagas", "etiqueta": "Número de pagas", "tipo": "opciones", "valor": 14, "opciones": [(14, "14 pagas"), (12, "12 pagas (extras prorrateadas)")]},
            {"id": "baja", "etiqueta": "Último día de trabajo", "tipo": "fecha", "valor": "hoy"},
            {"id": "vacaciones", "etiqueta": "Días de vacaciones pendientes", "valor": 5, "unidad": "días", "min": 0, "paso": 1, "ayuda": "Días naturales generados y no disfrutados. Si no lo sabes, usa la calculadora de vacaciones proporcionales."},
            {"id": "devengo", "etiqueta": "Cómo se generan las pagas extra", "tipo": "opciones", "valor": "semestral",
             "opciones": [("semestral", "Cada paga en su semestre (lo más habitual)"), ("anual", "Las dos a lo largo de todo el año")],
             "segun": {"pagas": {"14": "Cómo se generan las pagas extra", "12": None}}},
        ],
        "calculo": r"""
var p = String(v.baja).split("-");
if (p.length !== 3) return "Elige la fecha de tu último día.";
var d = new Date(+p[0], p[1] - 1, +p[2]);
if (isNaN(d)) return "Elige la fecha de tu último día.";
var y = d.getFullYear();
var mensual = v.anual / v.pagas;
var diasMes = new Date(y, d.getMonth() + 1, 0).getDate();
var sueldo = mensual * d.getDate() / diasMes;
var vac = v.anual / 365 * v.vacaciones;
var extras = 0;
if (v.pagas === 14) {
  var extra = v.anual / 14, ini, fin;
  if (v.devengo === "anual") { ini = new Date(y, 0, 1); fin = new Date(y, 11, 31); }
  else if (d.getMonth() < 6) { ini = new Date(y, 0, 1); fin = new Date(y, 5, 30); }
  else { ini = new Date(y, 6, 1); fin = new Date(y, 11, 31); }
  var hechos = Math.round((d - ini) / 86400000) + 1, total = Math.round((fin - ini) / 86400000) + 1;
  extras = (v.devengo === "anual" ? 2 : 1) * extra * hechos / total;
}
return [["Finiquito estimado (bruto)", sueldo + vac + extras, "eur"], ["Sueldo de los días del último mes", sueldo, "eur"], ["Vacaciones no disfrutadas", vac, "eur"], ["Parte proporcional de pagas extra", extras, "eur"]];
""",
        "explicacion": """
<h2>Qué incluye el finiquito</h2>
<p>Cuando termina un contrato, la empresa tiene que pagarte lo que has generado y todavía no has cobrado (artículo 49.2 del Estatuto de los Trabajadores):</p>
<ul>
<li><strong>Los días trabajados del último mes</strong>: tu sueldo mensual por los días del mes hasta tu baja.</li>
<li><strong>Las vacaciones no disfrutadas</strong>: cada día pendiente se paga a razón de sueldo anual / 365.</li>
<li><strong>La parte de las pagas extra</strong> que has generado y no has cobrado. Si cobras en 12 pagas, ya las recibes cada mes y no hay nada pendiente.</li>
</ul>
<code class="formula">Finiquito = días del mes + vacaciones pendientes + parte de pagas extra</code>
<p>El resultado es bruto: se le restan las cotizaciones y la retención de IRPF. El finiquito no es lo mismo que la indemnización por despido, que solo se cobra en algunos casos.</p>
""",
        "faq": [
            ("¿Me corresponde finiquito si me voy yo?", "Sí. El finiquito se paga siempre que termina el contrato, también en la baja voluntaria. Lo que no hay en ese caso es indemnización."),
            ("¿Cuándo se generan las pagas extra?", "Depende del convenio. Lo más habitual es que la paga de verano se genere de enero a junio y la de Navidad de julio a diciembre, pero algunos convenios reparten las dos a lo largo de todo el año."),
            ("¿Tengo que firmar el finiquito?", "Puedes firmarlo como «recibí» o añadir «no conforme» si no estás de acuerdo con las cantidades. Tienes derecho a que un representante de los trabajadores esté presente."),
        ],
        "relacionadas": ["vacaciones-proporcionales", "indemnizacion-despido", "sueldo-pagas"],
    },
    {
        "slug": "indemnizacion-despido",
        "titulo": "Calculadora de indemnización por despido",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la indemnización por despido improcedente, objetivo o fin de contrato temporal según tu antigüedad y tu sueldo, con los topes legales.",
        "palabras": ["despido improcedente", "despido objetivo", "indemnizacion", "33 dias", "20 dias", "45 dias"],
        "intro": "Elige el tipo de despido, tus fechas de alta y de baja y tu sueldo. Calculamos los días de indemnización y el importe con los topes del Estatuto de los Trabajadores.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de despido", "tipo": "opciones", "valor": "improcedente",
             "opciones": [("improcedente", "Improcedente (33 días por año)"), ("objetivo", "Objetivo o ERE (20 días por año)"), ("temporal", "Fin de contrato temporal (12 días por año)")]},
            {"id": "alta", "etiqueta": "Fecha de inicio en la empresa", "tipo": "fecha", "valor": "2018-03-01"},
            {"id": "baja", "etiqueta": "Fecha del despido", "tipo": "fecha", "valor": "hoy"},
            {"id": "anual", "etiqueta": "Sueldo bruto anual (con pagas extra)", "valor": 26000, "unidad": "€", "min": 0, "paso": 500},
        ],
        "calculo": r"""
var fecha = function (s) { var p = String(s).split("-"); return new Date(+p[0], p[1] - 1, +p[2]); };
var a = fecha(v.alta), b = fecha(v.baja);
if (isNaN(a) || isNaN(b)) return "Elige las dos fechas.";
b = new Date(b.getFullYear(), b.getMonth(), b.getDate() + 1);
if (b <= a) return "La fecha del despido tiene que ser posterior a la de inicio.";
var meses = function (x, y) {
  if (y <= x) return 0;
  var m = (y.getFullYear() - x.getFullYear()) * 12 + y.getMonth() - x.getMonth();
  var z = new Date(x.getFullYear(), x.getMonth() + m, x.getDate());
  if (z > y) { m--; z = new Date(x.getFullYear(), x.getMonth() + m, x.getDate()); }
  return z < y ? m + 1 : m;
};
var diario = v.anual / 365, total = meses(a, b), dias;
if (v.tipo === "objetivo") dias = Math.min(20 * total / 12, 360);
else if (v.tipo === "temporal") dias = 12 * total / 12;
else {
  var corte = new Date(2012, 1, 12);
  var d45 = 45 * meses(a, b < corte ? b : corte) / 12;
  var d33 = 33 * meses(a > corte ? a : corte, b) / 12;
  dias = d45 > 720 ? Math.min(d45, 1260) : Math.min(d45 + d33, 720);
}
return [["Indemnización", dias * diario, "eur"], ["Días de salario", dias, "num"], ["Salario diario", diario, "eur"], ["Antigüedad computada", total, "meses"]];
""",
        "explicacion": """
<h2>Cuánto se cobra según el despido</h2>
<ul>
<li><strong>Improcedente:</strong> 33 días de salario por año trabajado, con un máximo de 24 mensualidades (720 días). El tiempo trabajado antes del 12 de febrero de 2012 se paga a 45 días por año (artículo 56 y disposición transitoria undécima del Estatuto de los Trabajadores). Si solo ese tramo ya supera los 720 días, el tope sube hasta lo que salga de ese tramo, con un máximo de 42 mensualidades.</li>
<li><strong>Objetivo o colectivo:</strong> 20 días por año, con un máximo de 12 mensualidades (artículo 53).</li>
<li><strong>Fin de contrato temporal:</strong> 12 días por año (artículo 49.1.c).</li>
</ul>
<code class="formula">Indemnización = salario diario × días por año × años trabajados</code>
<p>Los periodos de menos de un año se prorratean por meses, y un mes empezado cuenta como mes completo. El salario diario es el sueldo bruto anual, con pagas extra, dividido entre 365. Fuente: Estatuto de los Trabajadores (Real Decreto Legislativo 2/2015), texto consolidado en el BOE.</p>
""",
        "faq": [
            ("¿La indemnización tributa en el IRPF?", "La indemnización obligatoria por despido está exenta hasta la cuantía que fija la ley, con un límite de 180.000 €. Lo que cobres por encima de lo legal sí tributa."),
            ("¿Tengo derecho a indemnización si me voy yo?", "No, salvo casos especiales como una modificación sustancial de tus condiciones. En una baja voluntaria solo cobras el finiquito."),
            ("¿Qué salario se usa?", "El último salario real, con la parte proporcional de pagas extra y los complementos fijos. Si cobrabas variables, puede ser más alto que tu sueldo base."),
        ],
        "relacionadas": ["finiquito", "paro-prestacion", "dias-entre-fechas"],
    },
    {
        "slug": "paro-prestacion",
        "titulo": "Calculadora del paro: cuánto cobro y durante cuánto tiempo",
        "titulo_seo": "Calculadora del paro 2026: cuánto cobro de desempleo",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrarás de paro al mes y cuántos días, según tus bases de cotización, los días cotizados y tus hijos. Topes de 2026.",
        "palabras": ["paro", "prestacion por desempleo", "sepe", "cuanto cobro de paro", "desempleo"],
        "intro": "Pon la media de tus bases de cotización de los últimos 6 meses, los días cotizados en los últimos 6 años y si tienes hijos a cargo.",
        "campos": [
            {"id": "base", "etiqueta": "Base de cotización media mensual (últimos 180 días)", "valor": 1800, "unidad": "€", "min": 0, "paso": 50,
             "ayuda": "La encuentras en tus nóminas como «base de contingencias profesionales» o «base de desempleo», sin horas extra."},
            {"id": "dias", "etiqueta": "Días cotizados en los últimos 6 años", "valor": 1100, "unidad": "días", "min": 0, "paso": 1},
            {"id": "hijos", "etiqueta": "Hijos a tu cargo", "tipo": "opciones", "valor": 0, "opciones": [(0, "Ninguno"), (1, "1"), (2, "2 o más")]},
        ],
        "calculo": r"""
if (v.dias < 360) return "Necesitas al menos 360 días cotizados en los últimos 6 años para cobrar el paro contributivo.";
var dur = Math.min(720, 120 + Math.floor((v.dias - 360) / 180) * 60);
var iprem = 600 * 7 / 6;
var max = [1.75, 2, 2.25][v.hijos] * iprem, min = (v.hijos > 0 ? 1.07 : 0.80) * iprem;
var tope = function (x) { return Math.max(min, Math.min(max, x)); };
var p1 = tope(v.base * 0.70), p2 = tope(v.base * 0.60);
var total = p1 / 30 * Math.min(180, dur) + p2 / 30 * Math.max(0, dur - 180);
return [["Al mes los primeros 180 días", p1, "eur"], ["Al mes a partir del día 181", p2, "eur"], ["Duración del paro", dur, "dias"], ["Total bruto a cobrar", total, "eur0"]];
""",
        "explicacion": """
<h2>Cómo se calcula el paro</h2>
<p>La <strong>base reguladora</strong> es la media de tus bases de cotización por desempleo de los últimos 180 días trabajados. Sobre ella se aplica el 70 % durante los primeros 180 días y el 60 % a partir del día 181 (artículo 270 de la Ley General de la Seguridad Social).</p>
<p><strong>Topes en 2026:</strong> se calculan con el IPREM mensual (600 €) más la parte de las pagas extra, es decir, 700 €. El máximo es el 175 % sin hijos (1.225 €), el 200 % con un hijo (1.400 €) y el 225 % con dos o más (1.575 €). El mínimo es el 80 % sin hijos (560 €) y el 107 % con hijos (749 €).</p>
<p><strong>Duración:</strong> por cada 180 días cotizados en los últimos 6 años cobras 60 días de paro, empezando por 120 días con 360 cotizados y hasta un máximo de 720 días con 2.160 o más (artículo 269).</p>
<code class="formula">Paro mensual = base reguladora × 70 % (después, 60 %), entre el mínimo y el máximo</code>
<p>Las cantidades son brutas: el SEPE descuenta tu parte de la cotización a la Seguridad Social y, si corresponde, la retención de IRPF.</p>
""",
        "faq": [
            ("¿Cuánto tengo que haber cotizado para cobrar el paro?", "Al menos 360 días en los últimos 6 años, sin contar los ya usados para un paro anterior. Además, tienes que haber perdido el empleo de forma involuntaria."),
            ("¿Qué es el IPREM?", "Es el indicador público de rentas de efectos múltiples. En 2026 sigue en 600 € al mes, porque se mantienen prorrogados los presupuestos del Estado."),
            ("¿Se cobra paro si me voy voluntariamente?", "No. La baja voluntaria no da derecho a paro, salvo en casos concretos como el traslado o la modificación sustancial de condiciones."),
        ],
        "relacionadas": ["indemnizacion-despido", "finiquito", "sueldo-pagas"],
    },
    {
        "slug": "cuota-autonomo",
        "titulo": "Calculadora de cuota de autónomos 2026",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula tu cuota de autónomos en 2026 según tus rendimientos netos, con la tabla oficial de tramos y bases de cotización de la Seguridad Social.",
        "palabras": ["autonomo", "cuota autonomos", "reta", "tramos", "base de cotizacion", "seguridad social"],
        "intro": "Pon lo que ganas al mes con tu actividad (ingresos menos gastos) y te decimos en qué tramo estás y la cuota mínima que pagarás en 2026.",
        "campos": [
            {"id": "rend", "etiqueta": "Rendimientos netos mensuales", "valor": 1500, "unidad": "€", "min": 0, "paso": 50,
             "ayuda": "Ingresos menos gastos deducibles del negocio, sin restar la propia cuota de autónomo. Si varían, usa la media del año."},
            {"id": "clase", "etiqueta": "Tipo de autónomo", "tipo": "opciones", "valor": "fisica",
             "opciones": [("fisica", "Autónomo persona física (se descuenta un 7 %)"), ("societario", "Autónomo societario (se descuenta un 3 %)")]},
        ],
        "calculo": r"""
var r = v.rend * (v.clase === "societario" ? 0.97 : 0.93);
var t = [[670, 653.59, 718.94, "1 de la tabla reducida"], [900, 718.95, 900, "2 de la tabla reducida"], [1166.69, 849.67, 1166.70, "3 de la tabla reducida"],
  [1300, 950.98, 1300, "1 de la tabla general"], [1500, 960.78, 1500, "2 de la tabla general"], [1700, 960.78, 1700, "3 de la tabla general"],
  [1850, 1143.79, 1850, "4 de la tabla general"], [2030, 1209.15, 2030, "5 de la tabla general"], [2330, 1274.51, 2330, "6 de la tabla general"],
  [2760, 1356.21, 2760, "7 de la tabla general"], [3190, 1437.91, 3190, "8 de la tabla general"], [3620, 1519.61, 3620, "9 de la tabla general"],
  [4050, 1601.31, 4050, "10 de la tabla general"], [6000, 1732.03, 5101.20, "11 de la tabla general"], [Infinity, 1928.10, 5101.20, "12 de la tabla general"]];
var i = 0;
while (r > t[i][0]) i++;
var tipo = 0.315;
return [["Cuota mensual mínima", t[i][1] * tipo, "eur"], ["Tramo", t[i][3], "texto"], ["Base de cotización mínima", t[i][1], "eur"], ["Cuota anual mínima", t[i][1] * tipo * 12, "eur0"], ["Cuota máxima en tu tramo", t[i][2] * tipo, "eur"], ["Rendimiento computable", r, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula la cuota de autónomos</h2>
<p>Desde 2023 los autónomos cotizan según sus <strong>rendimientos netos</strong>. A lo que ganas (ingresos menos gastos, sin restar la cuota) se le descuenta un 7 % de gastos genéricos, o un 3 % si eres autónomo societario. Con esa cifra mensual buscamos tu tramo y su base mínima de cotización.</p>
<p>En 2026 el tipo total es del <strong>31,50 %</strong>: 28,30 % por contingencias comunes, 1,30 % por contingencias profesionales, 0,90 % por cese de actividad, 0,10 % de formación profesional y 0,90 % del mecanismo de equidad intergeneracional.</p>
<code class="formula">Cuota = base de cotización elegida × 31,50 %</code>
<p>Puedes elegir cualquier base entre la mínima y la máxima de tu tramo: si eliges una más alta pagas más, pero también tendrás más pensión y más prestación si te das de baja. Fuente: Orden PJC/297/2026 de cotización (BOE de 31 de marzo de 2026), tablas del artículo 15.</p>
""",
        "faq": [
            ("¿Y si me equivoco de tramo?", "La Seguridad Social regulariza la cuota al año siguiente con los datos de Hacienda: si ganaste más, te reclamará la diferencia; si ganaste menos, te devolverá lo que pagaste de más."),
            ("¿Existe la tarifa plana?", "Sí. Quien se da de alta por primera vez, o no ha sido autónomo en los dos últimos años, puede pagar una cuota reducida durante el primer año. Esta calculadora no la tiene en cuenta: consulta el importe vigente en la Seguridad Social."),
            ("¿Puedo cambiar de base durante el año?", "Sí, hasta seis veces al año, desde el portal Import@ss de la Seguridad Social."),
        ],
        "relacionadas": ["tarifa-freelance", "sueldo-neto-espana", "iva"],
    },
    {
        "slug": "baja-por-enfermedad",
        "titulo": "Calculadora de la baja por enfermedad",
        "titulo_seo": "Cuánto cobro de baja por enfermedad común o accidente laboral",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrarás durante una baja médica (incapacidad temporal) según los días y tu base de cotización: 60 % y 75 %.",
        "palabras": ["baja medica", "incapacidad temporal", "baja laboral", "cuanto cobro de baja", "enfermedad comun", "accidente laboral"],
        "intro": "Pon la base de cotización de tu última nómina, los días de baja y el motivo. Te decimos cuánto cobrarás y quién te lo paga.",
        "campos": [
            {"id": "base", "etiqueta": "Base de cotización del mes anterior a la baja", "valor": 1800, "unidad": "€", "min": 0, "paso": 10,
             "ayuda": "Es la «base de contingencias comunes» de tu nómina. Ya incluye la parte proporcional de las pagas extra."},
            {"id": "dias", "etiqueta": "Días de baja", "valor": 30, "unidad": "días", "min": 1, "paso": 1},
            {"id": "tipo", "etiqueta": "Motivo de la baja", "tipo": "opciones", "valor": "comun",
             "opciones": [("comun", "Enfermedad común o accidente no laboral"), ("laboral", "Accidente de trabajo o enfermedad profesional")]},
        ],
        "calculo": r"""
if (!(v.base > 0)) return "Pon tu base de cotización.";
var n = Math.round(v.dias);
if (!(n >= 1)) return "Pon los días de baja.";
var br = v.base / 30;
var total = 0, empresa = 0, d60 = 0, d75 = 0, d0 = 0;
for (var d = 1; d <= n; d++) {
  var p = 0;
  if (v.tipo === "comun") { p = d <= 3 ? 0 : d <= 20 ? 0.6 : 0.75; }
  else { p = d === 1 ? 0 : 0.75; }
  if (p === 0) d0++; else if (p === 0.6) d60++; else d75++;
  total += br * p;
  if (v.tipo === "comun" && d >= 4 && d <= 15) empresa += br * p;
}
var normal = br * n;
var sinCobro = v.tipo === "comun" ? d0 + " días (los 3 primeros)" : "Ninguno: el día de la baja la empresa te paga el sueldo entero";
return [["Subsidio total de la baja", total, "eur"], ["Base reguladora diaria", br, "eur"], ["Al 60 %", d60 + " días × " + (br * 0.6).toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €", "texto"], ["Al 75 %", d75 + " días × " + (br * 0.75).toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €", "texto"], ["Días sin subsidio", sinCobro, "texto"], ["Lo paga la empresa a su cargo (días 4 a 15)", empresa, "eur"], ["Lo paga la Seguridad Social o la mutua", total - empresa, "eur"], ["Diferencia con tu base de esos días", normal - total, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula la baja</h2>
<p>La prestación por incapacidad temporal se calcula sobre la <strong>base reguladora diaria</strong>: la base de cotización del mes anterior a la baja dividida entre 30 si cobras un sueldo mensual.</p>
<ul>
<li><strong>Enfermedad común o accidente no laboral:</strong> los 3 primeros días no se cobra subsidio; del día 4 al 20, el 60 % de la base reguladora, y desde el día 21, el 75 %. Los días 4 a 15 los paga la empresa a su cargo; desde el 16, la Seguridad Social o la mutua (normalmente a través de la empresa, en la nómina).</li>
<li><strong>Accidente de trabajo o enfermedad profesional:</strong> el 75 % desde el día siguiente a la baja. El día de la baja la empresa paga el sueldo completo.</li>
</ul>
<code class="formula">subsidio = (base de cotización / 30) × porcentaje × días</code>
<p>Muchos convenios colectivos obligan a la empresa a completar la prestación hasta el 100 % del sueldo, a veces desde el primer día. Revisa el tuyo. Al subsidio también se le aplican la retención de IRPF y las cotizaciones del trabajador, como a la nómina.</p>
<p>Fuente: Seguridad Social, información sobre la incapacidad temporal, y Ley General de la Seguridad Social (arts. 169 a 173). Datos vigentes en 2026.</p>
""",
        "faq": [
            ("¿Cuánto cobro por una baja de 30 días con una base de 1.800 €?", "La base diaria es de 60 €. Por enfermedad común cobras 17 días al 60 % (612 €) y 10 días al 75 % (450 €): 1.062 € en total. Los 3 primeros días no se cobran, salvo que tu convenio diga otra cosa."),
            ("¿Se cobran los tres primeros días de baja?", "Por ley, no hay subsidio en los tres primeros días de una baja por enfermedad común, pero muchos convenios obligan a la empresa a pagarlos."),
            ("¿Dónde veo mi base de cotización?", "En tu nómina, en el apartado de bases de cotización: es la «base de contingencias comunes» (o «base CC»)."),
        ],
        "relacionadas": ["sueldo-neto-espana", "paro-prestacion", "finiquito"],
    },
    {
        "slug": "paga-extra",
        "titulo": "Calculadora de la paga extra",
        "titulo_seo": "Cuánto cobro de paga extra en junio o en Navidad",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrarás de paga extra de verano o de Navidad según el tiempo que has trabajado en el periodo en que se genera.",
        "palabras": ["paga extra", "paga extraordinaria", "paga de navidad", "paga de verano", "paga de junio", "prorrata"],
        "intro": "Pon cuánto es la paga extra completa (normalmente un mes de sueldo base y complementos fijos) y los días que has trabajado en el periodo en que se genera.",
        "campos": [
            {"id": "paga", "etiqueta": "Importe de la paga extra completa (bruto)", "valor": 1500, "unidad": "€", "min": 0, "paso": 10,
             "ayuda": "Lo dice tu convenio. Suele ser el salario base más algunos complementos, como la antigüedad."},
            {"id": "periodo", "etiqueta": "Periodo en que se genera", "tipo": "opciones", "valor": "anual",
             "opciones": [("anual", "Un año (365 días)"), ("semestral", "Medio año (6 meses, unos 182 días)")]},
            {"id": "dias", "etiqueta": "Días trabajados en ese periodo", "valor": 120, "unidad": "días", "min": 0, "paso": 1},
            {"id": "jornada", "etiqueta": "Jornada", "valor": 100, "unidad": "%", "min": 1, "max": 100, "paso": 5, "ayuda": "100 % si trabajas a jornada completa."},
        ],
        "calculo": r"""
var total = v.periodo === "anual" ? 365 : 182.5;
if (v.dias > total) return "Los días trabajados no pueden superar los del periodo (" + (v.periodo === "anual" ? 365 : 182) + ").";
if (!(v.paga >= 0) || !(v.dias >= 0)) return "Revisa los datos.";
var parte = v.paga * (v.jornada / 100) * v.dias / total;
var diaria = v.paga * (v.jornada / 100) / total;
return [["Paga extra que te corresponde (bruto)", parte, "eur"], ["Porcentaje de la paga completa", v.dias / total * 100, "pct"], ["Se genera por cada día trabajado", diaria, "eur"], ["Prorrateada en 12 pagas (al mes)", v.paga * (v.jornada / 100) * (v.periodo === "anual" ? 1 : 2) / 12, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula la paga extra</h2>
<p>El Estatuto de los Trabajadores (artículo 31) da derecho a <strong>dos pagas extraordinarias al año</strong>, una en Navidad y otra en el mes que fije el convenio (normalmente junio o julio). El convenio decide cuánto vale cada una y en qué periodo se genera.</p>
<p>Si no has trabajado todo ese periodo, cobras la parte proporcional a los días trabajados:</p>
<code class="formula">paga que te corresponde = paga completa × días trabajados / días del periodo</code>
<p>Lo habitual es que la paga de Navidad se genere de enero a diciembre y la de verano, de julio a junio (en ambos casos, un año). Algunos convenios usan periodos de seis meses. Si trabajas a tiempo parcial, la paga se reduce en la misma proporción que tu jornada.</p>
<p>La paga extra es bruta: también lleva retención de IRPF y cotizaciones. Si cobras las pagas prorrateadas, ya las recibes cada mes en la nómina y no hay paga aparte.</p>
""",
        "faq": [
            ("Entré en la empresa el 1 de septiembre, ¿cuánto cobro de paga de Navidad?", "Si se genera de enero a diciembre, del 1 de septiembre al 31 de diciembre son 122 días: cobras 122/365, es decir, un 33,4 % de la paga completa."),
            ("¿La baja médica descuenta de la paga extra?", "Depende del convenio: muchos mantienen la paga extra entera durante la baja y otros la reducen. Mira lo que dice el tuyo."),
            ("¿Qué pasa con la paga extra si me voy de la empresa?", "Te pagan la parte generada hasta tu último día en el finiquito."),
        ],
        "relacionadas": ["finiquito", "sueldo-pagas", "sueldo-neto-espana"],
    },
    {
        "slug": "antiguedad-empresa",
        "titulo": "Calculadora de antigüedad en la empresa",
        "titulo_seo": "Calcular la antigüedad en la empresa en años, meses y días",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula tu antigüedad en la empresa en años, meses y días, y cuántos trienios o quinquenios llevas cumplidos.",
        "palabras": ["antiguedad", "antigüedad laboral", "trienios", "quinquenios", "años trabajados", "fecha de alta"],
        "intro": "Elige la fecha en que empezaste en la empresa y la fecha a la que quieres calcular la antigüedad (por defecto, hoy).",
        "campos": [
            {"id": "ini", "etiqueta": "Fecha de alta en la empresa", "tipo": "fecha", "valor": "2018-03-01"},
            {"id": "fin", "etiqueta": "Calcular la antigüedad a fecha de", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var a = new Date(v.ini + "T00:00:00"), b = new Date(v.fin + "T00:00:00");
if (isNaN(a) || isNaN(b)) return "Elige las dos fechas.";
if (b < a) return "La segunda fecha es anterior a la fecha de alta.";
var y = b.getFullYear() - a.getFullYear(), m = b.getMonth() - a.getMonth(), d = b.getDate() - a.getDate();
if (d < 0) { m--; d += new Date(b.getFullYear(), b.getMonth(), 0).getDate(); }
if (m < 0) { y--; m += 12; }
var dias = Math.round((b - a) / 86400000) + 1;
var anios = y + m / 12 + d / 365;
var ma = new Date(a.getFullYear() + y + 1, a.getMonth(), a.getDate());
var hasta = Math.round((ma - b) / 86400000);
return [["Antigüedad", y + " años, " + m + " meses y " + d + " días", "texto"], ["En años (con decimales)", anios, "anios"], ["Días naturales en la empresa", dias, "int"], ["Trienios cumplidos", Math.floor(y / 3), "int"], ["Quinquenios cumplidos", Math.floor(y / 5), "int"], ["Días para el próximo aniversario", hasta, "dias"]];
""",
        "explicacion": """
<h2>Cómo se cuenta la antigüedad</h2>
<p>La antigüedad es el tiempo que llevas trabajando en la empresa desde tu fecha de alta. Se cuentan los años completos y, después, los meses y días que sobran, igual que la edad. Los <strong>días naturales</strong> incluyen el primer día de trabajo y el último.</p>
<p>Los <strong>trienios</strong> (cada 3 años) y los <strong>quinquenios</strong> (cada 5) son los periodos que usan muchos convenios para pagar el complemento de antigüedad. Cuánto se cobra por cada uno lo fija tu convenio.</p>
<p>Si has tenido varios contratos seguidos en la misma empresa, para la indemnización por despido suele contar la antigüedad desde el primero, siempre que no haya interrupciones largas. En caso de duda, consulta tu vida laboral o a un asesor laboral.</p>
""",
        "faq": [
            ("¿Dónde veo mi fecha de alta?", "En tu contrato, en la nómina (suele aparecer como «antigüedad» o «fecha de alta») y en el informe de vida laboral de la Seguridad Social."),
            ("¿Cuántos trienios tengo si llevo 8 años?", "Dos trienios cumplidos (6 años). El tercero lo cumples a los 9 años."),
            ("¿Cuenta la antigüedad para el despido?", "Sí. La indemnización se calcula con los años trabajados. Puedes usar nuestra calculadora de indemnización por despido."),
        ],
        "relacionadas": ["indemnizacion-despido", "finiquito", "edad"],
    },
{
        "slug": "dias-para-jubilacion",
        "titulo": "Calculadora de cuánto me falta para jubilarme",
        "titulo_seo": "¿Cuánto me falta para jubilarme? Edad de jubilación en España",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula a qué edad te jubilas en España (65 o 67 años según lo cotizado), en qué fecha y cuántos años, meses y días te faltan.",
        "palabras": ["jubilacion", "jubilarme", "edad de jubilacion", "cuanto me falta", "pension", "67 años", "65 años", "seguridad social"],
        "intro": "Pon tu fecha de nacimiento y los años que llevas cotizados (los ves en tu informe de vida laboral). Te decimos tu edad ordinaria de jubilación, la fecha y cuánto te falta.",
        "campos": [
            {"id": "nac", "etiqueta": "Fecha de nacimiento", "tipo": "fecha", "valor": "1970-05-20"},
            {"id": "ca", "etiqueta": "Años cotizados hasta hoy", "valor": 25, "min": 0, "max": 60, "paso": 1, "unidad": "años"},
            {"id": "cm", "etiqueta": "Meses cotizados además de los años", "valor": 0, "min": 0, "max": 11, "paso": 1, "unidad": "meses"},
            {"id": "sigue", "etiqueta": "¿Seguirás cotizando hasta jubilarte?", "tipo": "opciones", "valor": "si", "opciones": [("si", "Sí, sin interrupciones"), ("no", "No, ya no cotizo")]},
        ],
        "calculo": r"""
var nac = new Date(v.nac + "T00:00:00");
if (isNaN(nac)) return "Elige tu fecha de nacimiento.";
if (nac.getFullYear() < 1960) return "Esta calculadora sirve para nacidos desde 1960, que se jubilan a partir de 2025. Si naciste antes, consulta tu caso en la Seguridad Social.";
var h = new Date(), hoy = new Date(h.getFullYear(), h.getMonth(), h.getDate());
var mes = 365.25 / 12 * 86400000;
var cotHoy = v.ca * 12 + v.cm;
var cot = function (d) { return v.sigue === "si" ? cotHoy + Math.max(0, (d - hoy) / mes) : cotHoy; };
var mas = function (meses) { return new Date(nac.getFullYear(), nac.getMonth() + meses, nac.getDate()); };
var req = function (y) { return y <= 2025 ? [66 * 12 + 8, 38 * 12 + 3] : y === 2026 ? [66 * 12 + 10, 38 * 12 + 3] : [67 * 12, 38 * 12 + 6]; };
var d65 = mas(65 * 12), edad, fecha;
if (cot(d65) >= req(d65.getFullYear())[1]) { edad = 65 * 12; fecha = d65; }
else {
  var y = d65.getFullYear();
  for (var i = 0; i < 5; i++) { edad = req(y)[0]; fecha = mas(edad); if (fecha.getFullYear() === y) break; y = fecha.getFullYear(); }
}
var txtEdad = Math.floor(edad / 12) + " años" + (edad % 12 ? " y " + (edad % 12) + " meses" : "");
var fTxt = fecha.toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" });
var cj = Math.floor(cot(fecha)), cTxt = Math.floor(cj / 12) + " años y " + (cj % 12) + " meses";
if (fecha <= hoy) return [["Edad ordinaria de jubilación", txtEdad, "texto"], ["Fecha", fTxt + " (ya la has alcanzado)", "texto"], ["Años cotizados", cTxt, "texto"]];
var a = hoy.getFullYear(), yy = fecha.getFullYear() - a, m = fecha.getMonth() - hoy.getMonth(), d = fecha.getDate() - hoy.getDate();
if (d < 0) { m--; d += new Date(fecha.getFullYear(), fecha.getMonth(), 0).getDate(); }
if (m < 0) { yy--; m += 12; }
var pl = function (k, a, b) { return k + " " + (k === 1 ? a : b); };
var r = [["Te faltan", pl(yy, "año", "años") + ", " + pl(m, "mes", "meses") + " y " + pl(d, "día", "días"), "texto"], ["Fecha de jubilación ordinaria", fTxt, "texto"], ["Edad de jubilación", txtEdad, "texto"], ["Días que faltan", Math.round((fecha - hoy) / 86400000), "dias"], ["Años cotizados al jubilarte", cTxt, "texto"]];
if (cj < 180) r.push(["Aviso", "Necesitas al menos 15 años cotizados para cobrar la pensión contributiva de jubilación.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Edad de jubilación en España</h2>
<p>La edad ordinaria de jubilación depende del año en que te jubilas y de los años que tengas cotizados. Según la Seguridad Social (tabla de la Ley 27/2011, consultada en 2026):</p>
<ul>
<li><strong>2025:</strong> 65 años con 38 años y 3 meses cotizados o más; si no, 66 años y 8 meses.</li>
<li><strong>2026:</strong> 65 años con 38 años y 3 meses cotizados o más; si no, 66 años y 10 meses.</li>
<li><strong>Desde 2027:</strong> 65 años con 38 años y 6 meses cotizados o más; si no, <strong>67 años</strong>.</li>
</ul>
<p>La calculadora mira primero si al cumplir 65 años tendrás cotizado lo suficiente para jubilarte a esa edad. Si no, busca la edad que corresponde al año en que te jubilarías. Si has dicho que seguirás cotizando, suma el tiempo que queda hasta esa fecha a lo que ya llevas.</p>
<p>Para cobrar la pensión contributiva hacen falta al menos <strong>15 años cotizados</strong>, dos de ellos en los últimos 15 años. Es un cálculo orientativo de la jubilación ordinaria: no incluye la jubilación anticipada, la parcial ni las profesiones con coeficientes reductores. Para tu caso exacto, usa el simulador de jubilación de la Seguridad Social.</p>
<p>Fuente: Seguridad Social, «Edad de jubilación ordinaria» (2026).</p>
""",
        "faq": [
            ("¿A qué edad me jubilo si nací en 1970?", "Te jubilarás a partir de 2027, así que a los 67 años, o a los 65 si a esa edad tienes 38 años y 6 meses cotizados."),
            ("¿Dónde veo cuántos años he cotizado?", "En el informe de vida laboral, que puedes descargar en la sede electrónica de la Seguridad Social con certificado digital, Cl@ve o SMS."),
            ("¿Puedo jubilarme antes de la edad ordinaria?", "Sí, con la jubilación anticipada (voluntaria o involuntaria), pero exige más años cotizados y la pensión se reduce. Esta calculadora solo muestra la edad ordinaria."),
        ],
        "relacionadas": ["plan-pensiones-ahorro-fiscal", "antiguedad-empresa", "independencia-financiera", "edad"],
    },
    {
        "slug": "ganancias-youtube-tiktok",
        "titulo": "Calculadora de cuánto gana un youtuber o tiktoker",
        "titulo_seo": "¿Cuánto gana un youtuber o tiktoker por visitas? Calculadora",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Estima cuánto dinero ganas con YouTube, YouTube Shorts o TikTok según tus visitas al mes y el RPM típico de cada plataforma.",
        "palabras": ["youtube", "tiktok", "youtuber", "tiktoker", "shorts", "rpm", "cuanto paga youtube", "ganar dinero", "visitas"],
        "intro": "Elige la plataforma, escribe cuántas visitas tienes al mes y el nivel de tu nicho. Te damos una estimación de lo que cobrarías por anuncios o por el programa de creadores.",
        "campos": [
            {"id": "p", "etiqueta": "Plataforma", "tipo": "opciones", "valor": "yt", "opciones": [("yt", "YouTube (vídeos normales)"), ("sh", "YouTube Shorts"), ("tt", "TikTok (programa de creadores)")]},
            {"id": "vis", "etiqueta": "Visitas al mes", "valor": 100000, "min": 0, "paso": 1000},
            {"id": "n", "etiqueta": "Nivel de ingresos de tu nicho", "tipo": "opciones", "valor": "m", "opciones": [("b", "Bajo (entretenimiento, humor, gaming)"), ("m", "Medio (estilo de vida, viajes, cocina)"), ("a", "Alto (finanzas, tecnología, negocios)")]},
        ],
        "calculo": r"""
var t = { yt: { b: 0.6, m: 1.5, a: 4 }, sh: { b: 0.03, m: 0.06, a: 0.12 }, tt: { b: 0.3, m: 0.6, a: 1 } };
var rpm = t[v.p][v.n];
if (v.vis < 0) return "Escribe un número de visitas válido.";
var mesE = v.vis / 1000 * rpm;
var r = [["Ingresos estimados al mes", mesE, "eur"], ["Ingresos estimados al año", mesE * 12, "eur"], ["RPM usado (euros por 1.000 visitas)", rpm, "eur"], ["Por cada visita", rpm / 1000, "num"]];
if (v.p === "yt") r.push(["Requisito para cobrar", "Programa de socios: 1.000 suscriptores y 4.000 horas de visualización en 12 meses (o 10 millones de visitas de Shorts en 90 días).", "texto"]);
if (v.p === "sh") r.push(["Requisito para cobrar", "Programa de socios: 1.000 suscriptores y 10 millones de visitas de Shorts en 90 días.", "texto"]);
if (v.p === "tt") r.push(["Requisito para cobrar", "Programa de creadores: 18 años, 10.000 seguidores, 100.000 visitas en 30 días y vídeos de más de 1 minuto.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las plataformas pagan según el <strong>RPM</strong>: lo que gana el creador por cada 1.000 visitas, después de que la plataforma se quede su parte.</p>
<code class="formula">ingresos = visitas / 1.000 × RPM</code>
<p>Usamos estos RPM orientativos para público de España (en euros por cada 1.000 visitas):</p>
<ul>
<li><strong>YouTube, vídeos normales:</strong> 0,60 (nicho bajo), 1,50 (medio) y 4 (alto).</li>
<li><strong>YouTube Shorts:</strong> 0,03, 0,06 y 0,12.</li>
<li><strong>TikTok:</strong> 0,30, 0,60 y 1 (solo cuentan las visitas válidas de vídeos de más de 1 minuto).</li>
</ul>
<p>Son valores aproximados. El RPM real cambia mucho según el país de tu público, la época del año (en diciembre los anunciantes pagan más), la duración de los vídeos y la temática. Tu RPM exacto aparece en YouTube Studio o en el panel de creadores de TikTok. Además de los anuncios, muchos creadores ganan más con patrocinios, afiliados y membresías. Recuerda que estos ingresos hay que declararlos en el IRPF.</p>
""",
        "faq": [
            ("¿Cuánto paga YouTube por 1.000 visitas?", "Depende del nicho y del país del público. En España, un RPM típico está entre 0,50 y 4 € por cada 1.000 visitas en vídeos normales, y mucho menos en Shorts."),
            ("¿Cuánto gana un youtuber con 1 millón de visitas?", "Con un RPM medio de 1,50 €, unos 1.500 €. En un nicho de finanzas podría acercarse a 4.000 €, y en Shorts serían solo unos 60 €."),
            ("¿Cuánto paga TikTok por visitas?", "Con el programa de creadores, entre unos 0,30 y 1 € por cada 1.000 visitas válidas de vídeos de más de un minuto."),
        ],
        "relacionadas": ["tarifa-freelance", "sueldo-por-hora", "cuota-autonomo"],
    },
{
        "slug": "coste-empleado",
        "titulo": "Calculadora del coste de un empleado para la empresa",
        "titulo_seo": "Coste de un trabajador para la empresa en 2026: Seguridad Social incluida",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto le cuesta a la empresa un trabajador en España en 2026: sueldo bruto más las cotizaciones a la Seguridad Social a cargo de la empresa.",
        "palabras": ["coste empresa", "coste trabajador", "seguridad social empresa", "cotizacion empresa", "cuanto cuesta un empleado", "contratar", "2026"],
        "intro": "Escribe el sueldo bruto anual del trabajador y el tipo de contrato. Te decimos lo que paga la empresa en total.",
        "campos": [
            {"id": "b", "etiqueta": "Sueldo bruto anual", "valor": 30000, "min": 0, "paso": "any", "unidad": "€"},
            {"id": "ct", "etiqueta": "Tipo de contrato", "tipo": "opciones", "valor": "ind", "opciones": [("ind", "Indefinido"), ("tem", "Temporal (duración determinada)")]},
            {"id": "at", "etiqueta": "Tipo de accidentes de trabajo (AT/EP)", "valor": 1.5, "min": 0, "max": 10, "paso": "any", "unidad": "%"},
        ],
        "calculo": r"""
if (v.b <= 0) return "Escribe el sueldo bruto anual.";
var mes = v.b / 12, MAX = 5101.20, base = Math.min(mes, MAX);
var des = v.ct === "ind" ? 5.50 : 6.70, tipo = 23.60 + des + 0.20 + 0.60 + 0.75 + v.at;
var ss = base * tipo / 100;
// Cotización adicional de solidaridad (2026) sobre lo que pasa de la base máxima
var exceso = mes - MAX, sol = 0, solT = 0;
if (exceso > 0) {
  var t1 = Math.min(exceso, 5611.32 - MAX), t2 = Math.min(Math.max(exceso - (5611.32 - MAX), 0), 7651.80 - 5611.32), t3 = Math.max(mes - 7651.80, 0);
  sol = t1 * 0.0096 + t2 * 0.0104 + t3 * 0.0122; solT = t1 * 0.0019 + t2 * 0.0021 + t3 * 0.0024;
}
var trab = base * (4.70 + (v.ct === "ind" ? 1.55 : 1.60) + 0.10 + 0.15) / 100 + solT;
var anual = (ss + sol) * 12;
return [["Coste total anual para la empresa", v.b + anual, "eur"], ["Coste medio al mes", (v.b + anual) / 12, "eur"], ["Seguridad Social a cargo de la empresa (año)", anual, "eur"], ["Sobrecoste sobre el bruto", anual / v.b * 100, "pct"], ["Cotización del trabajador (sale de su bruto, año)", trab * 12, "eur"]];
""",
        "explicacion": """
<h2>Qué paga la empresa además del sueldo</h2>
<p>Además del sueldo bruto, la empresa cotiza a la Seguridad Social por cada trabajador. Los tipos de 2026 a cargo de la empresa son:</p>
<ul>
<li><strong>Contingencias comunes</strong>: 23,60 %.</li>
<li><strong>Desempleo</strong>: 5,50 % en contratos indefinidos y 6,70 % en los de duración determinada.</li>
<li><strong>FOGASA</strong>: 0,20 %. <strong>Formación profesional</strong>: 0,60 %.</li>
<li><strong>Mecanismo de Equidad Intergeneracional (MEI)</strong>: 0,75 %.</li>
<li><strong>Accidentes de trabajo y enfermedades profesionales</strong>: depende de la actividad (tarifa por CNAE). En oficinas ronda el 1 %, y en la construcción o la industria es mayor.</li>
</ul>
<p>Se cotiza sobre el sueldo mensual con las pagas extra prorrateadas, con un tope (base máxima) de <strong>5.101,20 € al mes</strong> en 2026. Por la parte del sueldo que pasa de ese tope se paga la <strong>cotización adicional de solidaridad</strong>: la empresa aporta el 0,96 %, 1,04 % o 1,22 % según el tramo.</p>
<code class="formula">coste total = bruto anual + base mensual × tipo empresa × 12</code>
<p>Ejemplo: con 30.000 € brutos y contrato indefinido, la base es de 2.500 € al mes. Con un 1,5 % de AT/EP, el tipo de la empresa es del 32,15 %: 803,75 € al mes, 9.645 € al año. El coste total es de 39.645 €.</p>
<p>No incluye otros gastos como la prevención de riesgos, la formación, el material o las indemnizaciones al terminar el contrato. Fuente: Orden PJC/297/2026 de cotización a la Seguridad Social (BOE), consultada en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto le cuesta a la empresa un sueldo de 1.500 € netos?", "Primero calcula el bruto (con la calculadora de sueldo neto) y escríbelo aquí. Como orientación, el coste para la empresa suele ser un 31-33 % más que el bruto."),
            ("¿Las pagas extra cambian el coste?", "No: se cotiza por el sueldo anual repartido en 12 meses, cobre el trabajador 12 o 14 pagas."),
            ("¿Por qué un contrato temporal cuesta más?", "Porque el tipo de desempleo es más alto (6,70 % frente a 5,50 %) y, en contratos de menos de 30 días, se paga además una cotización fija adicional al darlos de baja."),
        ],
        "relacionadas": ["sueldo-neto-espana", "sueldo-pagas", "indemnizacion-despido", "cuota-autonomo"],
    },
{
        "slug": "aguinaldo-mexico",
        "titulo": "Calculadora de aguinaldo en México",
        "titulo_seo": "Calcular aguinaldo 2026 en México: proporcional y parte exenta de ISR",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula tu aguinaldo en México según tu salario diario y los días trabajados en el año, con el mínimo de 15 días de la Ley Federal del Trabajo.",
        "palabras": ["aguinaldo", "aguinaldo mexico", "aguinaldo proporcional", "ley federal del trabajo", "15 dias", "isr aguinaldo", "uma", "20 de diciembre"],
        "intro": "Escribe tu salario diario, los días de aguinaldo que te da tu empresa y los días que has trabajado este año.",
        "campos": [
            {"id": "sd", "etiqueta": "Salario diario", "valor": 400, "min": 0, "paso": "any", "unidad": "MXN", "ayuda": "Si cobras al mes, divide tu sueldo mensual entre 30."},
            {"id": "dias", "etiqueta": "Días de aguinaldo al año", "valor": 15, "min": 15, "paso": 1, "ayuda": "La ley obliga a un mínimo de 15 días; muchas empresas dan más."},
            {"id": "trab", "etiqueta": "Días trabajados en el año", "valor": 365, "min": 0, "max": 366, "paso": 1, "ayuda": "365 si has trabajado todo el año."},
        ],
        "calculo": r"""
if (v.dias < 15) return "La Ley Federal del Trabajo obliga a pagar al menos 15 días de aguinaldo.";
var p = function (x) { return "$ " + x.toLocaleString("es-MX", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var t = Math.min(v.trab, 365), ag = v.sd * v.dias * t / 365, exento = 30 * 117.31;
return [["Aguinaldo bruto", p(ag), "texto"], ["Días de aguinaldo que te tocan", (v.dias * t / 365).toLocaleString("es-MX", { maximumFractionDigits: 2 }), "texto"], ["Parte exenta de ISR (30 UMA)", p(Math.min(ag, exento)), "texto"], ["Parte que paga ISR", p(Math.max(0, ag - exento)), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula el aguinaldo</h2>
<p>El artículo 87 de la Ley Federal del Trabajo da derecho a un aguinaldo de <strong>al menos 15 días de salario</strong>, que se paga <strong>antes del 20 de diciembre</strong>. Si no has trabajado el año completo, te corresponde la parte proporcional a los días trabajados.</p>
<code class="formula">aguinaldo = salario diario × días de aguinaldo × días trabajados / 365</code>
<p>Por ejemplo, con un salario diario de $ 400, 15 días de aguinaldo y el año completo trabajado, el aguinaldo es de $ 6.000. Si entraste a mitad de año (182 días), te tocan unos $ 2.991,78.</p>
<p>El aguinaldo está libre de ISR hasta <strong>30 veces la UMA diaria</strong> (artículo 93 de la Ley del ISR). Con la UMA de 2026 (117,31 pesos, publicada por el INEGI), la parte exenta llega a $ 3.519,30. Lo que pase de esa cifra se suma al resto de tu sueldo para calcular la retención.</p>
<p>Fuentes: Ley Federal del Trabajo (artículo 87), Ley del ISR (artículo 93, fracción XIV) e INEGI, valor de la UMA 2026, consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuándo se paga el aguinaldo en México?", "Antes del 20 de diciembre. La empresa puede pagarlo antes, pero no después."),
            ("¿Me toca aguinaldo si me fui de la empresa?", "Sí: te corresponde la parte proporcional a los días trabajados en el año, y se paga con el finiquito."),
            ("¿Las faltas descuentan aguinaldo?", "Las faltas injustificadas pueden descontarse de los días trabajados; las incapacidades por riesgo de trabajo y la maternidad, no."),
        ],
        "relacionadas": ["sueldo-pagas", "precio-con-iva-mexico", "paga-extra", "finiquito"],
    },
    {
        "slug": "horas-trabajadas-semana",
        "titulo": "Calculadora de horas trabajadas en la semana",
        "titulo_seo": "Sumar horas trabajadas en la semana con descansos",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Suma las horas trabajadas cada día de la semana con entrada, salida y descanso, y calcula el total, las horas extra y lo que cobras.",
        "palabras": ["horas trabajadas", "sumar horas", "registro de jornada", "horas semanales", "fichaje", "control horario", "horas extra", "jornada"],
        "intro": "Escribe la entrada y la salida de cada día (por ejemplo, 9:00-18:00) y los minutos de descanso. Deja en blanco los días que no trabajes.",
        "campos": [
            {"id": "lu", "etiqueta": "Lunes", "tipo": "texto", "valor": "9:00-18:00", "ejemplo": "9:00-18:00"},
            {"id": "ma", "etiqueta": "Martes", "tipo": "texto", "valor": "9:00-18:00", "ejemplo": "9:00-18:00"},
            {"id": "mi", "etiqueta": "Miércoles", "tipo": "texto", "valor": "9:00-18:00", "ejemplo": "9:00-18:00"},
            {"id": "ju", "etiqueta": "Jueves", "tipo": "texto", "valor": "9:00-18:00", "ejemplo": "9:00-18:00"},
            {"id": "vi", "etiqueta": "Viernes", "tipo": "texto", "valor": "8:00-15:00", "ejemplo": "8:00-15:00"},
            {"id": "sa", "etiqueta": "Sábado", "tipo": "texto", "valor": "", "ejemplo": "Vacío si no trabajas"},
            {"id": "do", "etiqueta": "Domingo", "tipo": "texto", "valor": "", "ejemplo": "Vacío si no trabajas"},
            {"id": "desc", "etiqueta": "Descanso no retribuido cada día que trabajas", "valor": 60, "min": 0, "paso": 5, "unidad": "minutos"},
            {"id": "jornada", "etiqueta": "Jornada semanal de tu contrato", "valor": 40, "min": 0, "paso": "any", "unidad": "horas"},
            {"id": "precio", "etiqueta": "Precio por hora (opcional)", "valor": 0, "min": 0, "paso": "any", "unidad": "€"},
        ],
        "calculo": r"""
var dias = ["lu", "ma", "mi", "ju", "vi", "sa", "do"], nombres = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"];
var min = function (s) { var m = s.trim().match(/^(\d{1,2})(?:[:.h](\d{2}))?$/); if (!m) return null; var h = +m[1], mi = m[2] ? +m[2] : 0; return h > 24 || mi > 59 ? null : h * 60 + mi; };
var hm = function (m) { var s = m < 0 ? "−" : ""; m = Math.round(Math.abs(m)); return s + Math.floor(m / 60) + " h " + (m % 60 < 10 ? "0" : "") + (m % 60) + " min"; };
var total = 0, n = 0, r = [];
for (var i = 0; i < 7; i++) {
  var t = String(v[dias[i]] || "").trim(); if (!t) continue;
  var tramos = t.split(/[,;y]+/), d = 0;
  for (var j = 0; j < tramos.length; j++) {
    var p = tramos[j].split(/\s*[-–a]\s*/);
    if (p.length !== 2) return "No entiendo el horario del " + nombres[i].toLowerCase() + ". Escríbelo como 9:00-18:00.";
    var a = min(p[0]), b = min(p[1]);
    if (a === null || b === null) return "No entiendo el horario del " + nombres[i].toLowerCase() + ". Escríbelo como 9:00-18:00.";
    if (b <= a) b += 1440;
    d += b - a;
  }
  d = Math.max(0, d - v.desc); total += d; n++;
  r.push([nombres[i], hm(d), "texto"]);
}
if (!n) return "Escribe el horario de al menos un día.";
var res = [["Total de la semana", hm(total), "texto"], ["Total en horas decimales", total / 60, "num"], ["Días trabajados", n, "int"], ["Diferencia con tu jornada", hm(total - v.jornada * 60), "texto"]];
if (v.precio > 0) res.push(["Lo que cobras esta semana", total / 60 * v.precio, "eur"]);
return res.concat(r);
""",
        "explicacion": """
<h2>Cómo se suman las horas</h2>
<p>Para cada día se calcula el tiempo entre la entrada y la salida y se resta el descanso no retribuido (por ejemplo, la hora de comer). Si un día haces jornada partida, escribe los dos tramos separados por una coma: <em>9:00-14:00, 16:00-19:00</em>; en ese caso pon el descanso a 0. Si sales después de medianoche (22:00-6:00), se cuenta como un turno de noche.</p>
<code class="formula">horas del día = salida − entrada − descanso · total = suma de todos los días</code>
<p>Con el ejemplo (de lunes a jueves de 9:00 a 18:00 y el viernes de 8:00 a 15:00, con una hora de descanso cada día), salen 8 h × 4 + 6 h = 38 horas. La diferencia con tu jornada indica si te faltan horas o si has hecho horas extra.</p>
<p>Las horas decimales sirven para multiplicar por tu precio por hora: 38 h 30 min son 38,5 horas.</p>
""",
        "faq": [
            ("¿Cómo paso de horas y minutos a horas decimales?", "Divide los minutos entre 60 y súmalos a las horas: 7 h 45 min son 7,75 horas."),
            ("¿El descanso del bocadillo cuenta como trabajo?", "En España, solo si lo dice tu convenio o tu contrato. Si es tiempo de trabajo, pon 0 minutos de descanso."),
            ("¿Cuántas horas se pueden trabajar a la semana en España?", "La jornada máxima legal es de 40 horas semanales de trabajo efectivo de promedio en cómputo anual, según el artículo 34 del Estatuto de los Trabajadores."),
        ],
        "relacionadas": ["calculadora-horas", "horas-extra", "sueldo-por-hora", "dias-laborables-hasta"],
    },
{
        "slug": "prima-servicios-colombia",
        "titulo": "Calculadora de prima de servicios en Colombia",
        "titulo_seo": "Calcular la prima de servicios en Colombia (junio y diciembre)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la prima de servicios de junio o diciembre en Colombia según tu salario, el auxilio de transporte y los días trabajados en el semestre.",
        "palabras": ["prima", "prima de servicios", "prima colombia", "prima junio", "prima diciembre", "codigo sustantivo del trabajo", "auxilio de transporte", "prestaciones sociales"],
        "intro": "Escribe tu salario mensual, si recibes auxilio de transporte y los días que has trabajado en el semestre.",
        "campos": [
            {"id": "sal", "etiqueta": "Salario mensual", "valor": 1750905, "min": 0, "paso": "any", "unidad": "COP", "ayuda": "Si tu salario es variable, pon el promedio del semestre."},
            {"id": "aux", "etiqueta": "Auxilio de transporte mensual", "valor": 249095, "min": 0, "paso": "any", "unidad": "COP", "ayuda": "Solo si ganas hasta dos salarios mínimos. Pon 0 si no lo recibes."},
            {"id": "dias", "etiqueta": "Días trabajados en el semestre", "valor": 180, "min": 0, "max": 180, "paso": 1, "ayuda": "180 si has trabajado el semestre completo (se cuentan meses de 30 días)."},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + Math.round(x).toLocaleString("es-CO"); };
var d = Math.min(Math.max(v.dias, 0), 180), base = v.sal + v.aux, prima = base * d / 360;
return [["Prima de servicios", p(prima), "texto"], ["Base de liquidación", p(base), "texto"], ["Días liquidados", d, "int"], ["Prima del año completo (dos pagos)", p(base), "texto"]];
""",
        "explicacion": """
<h2>Cómo se liquida la prima</h2>
<p>El artículo 306 del Código Sustantivo del Trabajo obliga al empleador a pagar una prima de servicios equivalente a <strong>30 días de salario por año</strong>, en dos pagos: la mitad a más tardar el <strong>30 de junio</strong> y la otra mitad en los primeros <strong>20 días de diciembre</strong>. Quien no ha trabajado el semestre completo cobra la parte proporcional.</p>
<code class="formula">prima = (salario + auxilio de transporte) × días trabajados / 360</code>
<p>El auxilio de transporte se suma a la base porque la ley lo considera salario a efectos de prestaciones sociales. Por ejemplo, con el salario mínimo de 2026 ($ 1.750.905) más el auxilio ($ 249.095) y el semestre completo, la prima es de $ 1.000.000.</p>
<p>El salario mínimo de 2026 lo fijó el Decreto 0159 de 19 de febrero de 2026 del Ministerio del Trabajo con carácter transitorio, mientras el Consejo de Estado resuelve una demanda; si cambia, escribe tu salario real. Fuentes: Código Sustantivo del Trabajo (artículo 306) y Decreto 0159 de 2026, consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuándo se paga la prima en Colombia?", "La primera mitad a más tardar el 30 de junio y la segunda en los primeros 20 días de diciembre."),
            ("¿Las trabajadoras domésticas tienen prima?", "Sí. Desde la Ley 1788 de 2016 la prima de servicios también se paga a los trabajadores del servicio doméstico."),
            ("¿Si me retiro me pagan la prima?", "Sí: en la liquidación te deben la prima proporcional a los días trabajados en el semestre."),
        ],
        "relacionadas": ["iva-colombia", "paga-extra", "aguinaldo-mexico", "sueldo-pagas"],
    },
    {
        "slug": "aguinaldo-argentina",
        "titulo": "Calculadora de aguinaldo (SAC) en Argentina",
        "titulo_seo": "Calcular el aguinaldo (SAC) de junio o diciembre en Argentina",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calculá el medio aguinaldo (SAC) de Argentina: el 50 % del mejor sueldo bruto del semestre, proporcional a los días trabajados.",
        "palabras": ["aguinaldo", "sac", "sueldo anual complementario", "medio aguinaldo", "aguinaldo argentina", "aguinaldo proporcional", "aguinaldo diciembre", "aguinaldo junio"],
        "intro": "Escribí tu mejor sueldo bruto del semestre, elegí el semestre y los días que trabajaste.",
        "campos": [
            {"id": "mejor", "etiqueta": "Mejor sueldo bruto mensual del semestre", "valor": 1200000, "min": 0, "paso": "any", "unidad": "ARS", "ayuda": "La remuneración más alta del semestre, con horas extra y conceptos remunerativos."},
            {"id": "sem", "etiqueta": "Semestre", "tipo": "opciones", "valor": 2, "opciones": [(1, "Primero (enero a junio, 181 días)"), (2, "Segundo (julio a diciembre, 184 días)")]},
            {"id": "dias", "etiqueta": "Días trabajados en el semestre", "valor": 184, "min": 0, "max": 184, "paso": 1, "ayuda": "Todo el semestre: 181 el primero (182 en año bisiesto) y 184 el segundo."},
            {"id": "desc", "etiqueta": "Descuentos del trabajador", "valor": 17, "min": 0, "max": 50, "paso": "any", "unidad": "%", "ayuda": "Jubilación 11 %, PAMI 3 % y obra social 3 %."},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + x.toLocaleString("es-AR", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var tot = v.sem == 1 ? 181 : 184, d = Math.min(Math.max(v.dias, 0), tot), sac = v.mejor / 2 * d / tot;
return [["Aguinaldo bruto", p(sac), "texto"], ["Aguinaldo neto aproximado", p(sac * (1 - v.desc / 100)), "texto"], ["Descuentos", p(sac * v.desc / 100), "texto"], ["Aguinaldo del semestre completo", p(v.mejor / 2), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula el SAC</h2>
<p>El sueldo anual complementario se paga en dos cuotas: la primera el <strong>30 de junio</strong> y la segunda el <strong>18 de diciembre</strong> (con un plazo de gracia de cuatro días hábiles). Cada cuota es el <strong>50 % de la mayor remuneración mensual devengada</strong> por todo concepto en ese semestre. Si no trabajaste el semestre entero, cobrás la parte proporcional a los días trabajados.</p>
<code class="formula">SAC = mejor sueldo / 2 × días trabajados / días del semestre</code>
<p>Por ejemplo, con un mejor sueldo de $ 1.200.000 y el segundo semestre completo, el aguinaldo bruto es de $ 600.000; si entraste el 1 de octubre (92 días), te tocan $ 300.000. Sobre el bruto se descuentan los mismos aportes que sobre el sueldo (en general, el 17 %).</p>
<p>La reforma laboral de 2026 mantuvo esta forma de cálculo; lo que cambia es qué conceptos se consideran remunerativos y entran en el mejor sueldo. Fuentes: Ley 23.041 y artículo 122 de la Ley de Contrato de Trabajo (texto según Ley 27.073), consultadas en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuándo se paga el aguinaldo en Argentina?", "La primera cuota el 30 de junio y la segunda el 18 de diciembre; el empleador tiene hasta cuatro días hábiles más para pagarlo."),
            ("¿Las horas extra entran en el aguinaldo?", "Sí: el mejor sueldo incluye todos los conceptos remunerativos del mes, también las horas extra y las comisiones."),
            ("¿Me pagan aguinaldo si renuncio?", "Sí: en la liquidación final cobrás el aguinaldo proporcional a los días trabajados en el semestre."),
        ],
        "relacionadas": ["iva-argentina", "aguinaldo-mexico", "paga-extra", "sueldo-pagas"],
    },
    {
        "slug": "cesantias-colombia",
        "titulo": "Calculadora de cesantías e intereses sobre cesantías en Colombia",
        "titulo_seo": "Calcular cesantías e intereses de cesantías en Colombia",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula las cesantías y los intereses sobre cesantías (12 % anual) en Colombia según tu salario, el auxilio de transporte y los días trabajados.",
        "palabras": ["cesantias", "intereses de cesantias", "cesantias colombia", "liquidacion", "fondo de cesantias", "12%", "prestaciones sociales", "auxilio de transporte"],
        "intro": "Escribe tu salario mensual, el auxilio de transporte si lo recibes y los días trabajados en el año (360 si es el año completo).",
        "campos": [
            {"id": "sal", "etiqueta": "Salario mensual", "valor": 1750905, "min": 0, "paso": "any", "unidad": "COP", "ayuda": "Si es variable, el promedio de lo devengado en el último año."},
            {"id": "aux", "etiqueta": "Auxilio de transporte mensual", "valor": 249095, "min": 0, "paso": "any", "unidad": "COP", "ayuda": "Solo si ganas hasta dos salarios mínimos. Pon 0 si no lo recibes."},
            {"id": "dias", "etiqueta": "Días trabajados en el año", "valor": 360, "min": 0, "max": 360, "paso": 1, "ayuda": "Se cuentan meses de 30 días: el año completo son 360."},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + Math.round(x).toLocaleString("es-CO"); };
var d = Math.min(Math.max(v.dias, 0), 360), base = v.sal + v.aux, ces = base * d / 360, int = ces * d * 0.12 / 360;
return [["Cesantías", p(ces), "texto"], ["Intereses sobre cesantías", p(int), "texto"], ["Total", p(ces + int), "texto"], ["Base de liquidación", p(base), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calculan las cesantías</h2>
<p>El artículo 249 del Código Sustantivo del Trabajo obliga al empleador a pagar <strong>un mes de salario por cada año de servicio</strong>, y la parte proporcional por fracciones de año. Para quienes ganan hasta dos salarios mínimos, el auxilio de transporte se suma a la base.</p>
<code class="formula">cesantías = (salario + auxilio de transporte) × días trabajados / 360</code>
<p>Además, sobre las cesantías el empleador paga <strong>intereses del 12 % anual</strong> (Ley 52 de 1975), proporcionales al tiempo trabajado:</p>
<code class="formula">intereses = cesantías × días trabajados × 0,12 / 360</code>
<p>Con el salario mínimo de 2026 ($ 1.750.905) más el auxilio de transporte ($ 249.095) y el año completo, las cesantías son $ 2.000.000 y los intereses, $ 240.000.</p>
<h2>Cuándo se pagan</h2>
<p>Las cesantías de cada año se consignan en el fondo de cesantías del trabajador antes del <strong>15 de febrero</strong> del año siguiente (Ley 50 de 1990, artículo 99). Los intereses se pagan directamente al trabajador a más tardar el <strong>31 de enero</strong>. Si el contrato termina, ambos se pagan en la liquidación.</p>
<p>Fuentes: Código Sustantivo del Trabajo (artículo 249), Ley 50 de 1990 (artículo 99), Ley 52 de 1975 y Decreto 0159 de 2026 (salario mínimo transitorio), consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuánto son las cesantías de un salario mínimo en 2026?", "Con el año completo y auxilio de transporte, $ 2.000.000, más $ 240.000 de intereses."),
            ("¿Las cesantías se pagan a mí o al fondo?", "Mientras sigues trabajando, al fondo de cesantías que elijas. Los intereses se pagan directamente a ti. Al terminar el contrato, se te pagan en la liquidación."),
            ("¿Cuándo puedo retirar las cesantías del fondo?", "Al terminar el contrato, o antes para comprar, construir o mejorar vivienda, pagar estudios propios o de tu familia, o en algunos otros casos que fija la ley."),
        ],
        "relacionadas": ["prima-servicios-colombia", "iva-colombia", "sueldo-pagas", "finiquito"],
    },
    {
        "slug": "vacaciones-mexico",
        "titulo": "Calculadora de vacaciones y prima vacacional en México",
        "titulo_seo": "Días de vacaciones por antigüedad y prima vacacional en México (vacaciones dignas)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántos días de vacaciones te tocan en México según tus años de antigüedad (reforma de vacaciones dignas) y cuánto cobras de prima vacacional.",
        "palabras": ["vacaciones mexico", "vacaciones dignas", "prima vacacional", "dias de vacaciones", "antiguedad", "ley federal del trabajo", "articulo 76", "25%"],
        "intro": "Escribe los años completos que llevas en la empresa, tu salario diario y el porcentaje de prima vacacional (mínimo 25 %).",
        "campos": [
            {"id": "anios", "etiqueta": "Años cumplidos en la empresa", "valor": 3, "min": 1, "max": 50, "paso": 1, "ayuda": "Las vacaciones se ganan al cumplir cada año. Con 3 años y medio, pon 3."},
            {"id": "sd", "etiqueta": "Salario diario", "valor": 500, "min": 0, "paso": "any", "unidad": "MXN", "ayuda": "Salario mensual / 30."},
            {"id": "pv", "etiqueta": "Prima vacacional", "valor": 25, "min": 25, "max": 100, "paso": 1, "unidad": "%", "ayuda": "La ley exige al menos el 25 %; algunos contratos dan más."},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + x.toLocaleString("es-MX", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var a = Math.floor(v.anios);
if (a < 1) return "Las vacaciones se generan al cumplir el primer año de trabajo.";
var dias = a <= 5 ? 10 + 2 * a : 20 + 2 * Math.ceil((a - 5) / 5);
var pago = dias * v.sd, prima = pago * v.pv / 100, exento = 15 * 117.31;
return [["Días de vacaciones de este año", dias, "int"], ["Pago de los días de vacaciones", p(pago), "texto"], ["Prima vacacional (" + v.pv + " %)", p(prima), "texto"], ["Parte de la prima exenta de ISR (15 UMA)", p(Math.min(prima, exento)), "texto"], ["Días el año que viene", a + 1 <= 5 ? 10 + 2 * (a + 1) : 20 + 2 * Math.ceil((a + 1 - 5) / 5), "int"]];
""",
        "explicacion": """
<h2>Días de vacaciones según la antigüedad</h2>
<p>Desde la reforma de "vacaciones dignas" (publicada en el Diario Oficial de la Federación el 27 de diciembre de 2022, vigente desde 2023), el artículo 76 de la Ley Federal del Trabajo da <strong>12 días</strong> al cumplir el primer año, que suben <strong>2 días por año hasta llegar a 20</strong> en el quinto. A partir del sexto año suben <strong>2 días por cada 5 años</strong> de servicio:</p>
<ul>
<li>1 año: 12 días · 2 años: 14 · 3 años: 16 · 4 años: 18 · 5 años: 20</li>
<li>6 a 10 años: 22 días · 11 a 15: 24 · 16 a 20: 26 · 21 a 25: 28 · 26 a 30: 30 · 31 a 35: 32</li>
</ul>
<h2>Prima vacacional</h2>
<p>Además del salario de esos días, el artículo 80 obliga a pagar una <strong>prima vacacional de al menos el 25 %</strong> de lo que corresponde a las vacaciones:</p>
<code class="formula">prima vacacional = días de vacaciones × salario diario × 25 %</code>
<p>Con 3 años de antigüedad (16 días) y un salario diario de $ 500, las vacaciones suponen $ 8.000 y la prima, $ 2.000.</p>
<p>La prima vacacional está libre de ISR hasta <strong>15 veces la UMA diaria</strong> (artículo 93 de la Ley del ISR): con la UMA de 2026 (117,31 pesos), hasta $ 1.759,65.</p>
<p>Fuentes: Ley Federal del Trabajo (artículos 76 y 80), Ley del ISR (artículo 93, fracción XIV) e INEGI, valor de la UMA 2026, consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuántos días de vacaciones me tocan en el primer año?", "12 días al cumplir el primer año de trabajo."),
            ("¿Cuántos días me tocan con 5 años de antigüedad?", "20 días. Con 6 a 10 años, 22 días."),
            ("¿Cuándo se paga la prima vacacional?", "Normalmente junto con las vacaciones, cuando las tomas. Algunas empresas la pagan en la fecha de aniversario."),
        ],
        "relacionadas": ["aguinaldo-mexico", "ptu-mexico", "vacaciones-proporcionales", "precio-con-iva-mexico"],
    },
    {
        "slug": "ptu-mexico",
        "titulo": "Calculadora de reparto de utilidades (PTU) en México",
        "titulo_seo": "Calcular el reparto de utilidades (PTU) con días, salario y tope de 3 meses",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula tu PTU en México: la parte por días trabajados, la parte por salario, el tope de tres meses de salario y la parte exenta de ISR.",
        "palabras": ["ptu", "reparto de utilidades", "utilidades", "ptu mexico", "tope ptu", "3 meses de salario", "ley federal del trabajo", "renta gravable"],
        "intro": "Necesitas datos que da la empresa (la PTU a repartir y los totales de días y salarios de la plantilla) y tus propios días y salario.",
        "campos": [
            {"id": "ptu", "etiqueta": "PTU total a repartir por la empresa", "valor": 1000000, "min": 0, "paso": "any", "unidad": "MXN", "ayuda": "El 10 % de la renta gravable del año. La empresa debe informarlo."},
            {"id": "dt", "etiqueta": "Suma de días trabajados de toda la plantilla", "valor": 18250, "min": 1, "paso": 1, "ayuda": "Por ejemplo, 50 trabajadores × 365 días = 18.250."},
            {"id": "st", "etiqueta": "Suma de salarios anuales de toda la plantilla", "valor": 7500000, "min": 1, "paso": "any", "unidad": "MXN", "ayuda": "Solo salario por cuota diaria, sin horas extra ni prestaciones."},
            {"id": "d", "etiqueta": "Tus días trabajados en el año", "valor": 365, "min": 0, "max": 366, "paso": 1},
            {"id": "s", "etiqueta": "Tu salario anual", "valor": 150000, "min": 0, "paso": "any", "unidad": "MXN", "ayuda": "Salario diario por los días trabajados, sin horas extra ni prestaciones."},
            {"id": "prom", "etiqueta": "Promedio de PTU que recibiste en los últimos 3 años", "valor": 0, "min": 0, "paso": "any", "unidad": "MXN", "ayuda": "Pon 0 si no lo sabes: entonces el tope será de 3 meses de salario."},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + x.toLocaleString("es-MX", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var porDias = v.ptu / 2 * v.d / v.dt, porSal = v.ptu / 2 * v.s / v.st, bruto = porDias + porSal;
var tope = Math.max(v.s / 4, v.prom), ptu = Math.min(bruto, tope), exento = 15 * 117.31;
return [["Tu PTU", p(ptu), "texto"], ["Parte por días trabajados", p(porDias), "texto"], ["Parte por salario", p(porSal), "texto"], ["Tope (3 meses de salario o promedio de 3 años)", p(tope), "texto"], [bruto > tope ? "Se aplica el tope: recorte" : "Margen hasta el tope", p(Math.abs(tope - bruto)), "texto"], ["Parte exenta de ISR (15 UMA)", p(Math.min(ptu, exento)), "texto"]];
""",
        "explicacion": """
<h2>Cómo se reparte la PTU</h2>
<p>Las empresas reparten entre sus trabajadores el <strong>10 % de su renta gravable</strong> del año. Según el artículo 123 de la Ley Federal del Trabajo, esa cantidad se divide en dos mitades iguales:</p>
<ul>
<li>La <strong>primera mitad</strong> se reparte por igual según los <strong>días trabajados</strong> de cada persona, sin importar el salario.</li>
<li>La <strong>segunda mitad</strong> se reparte en proporción al <strong>salario</strong> que cada uno ganó en el año.</li>
</ul>
<code class="formula">PTU = (PTU total / 2) × tus días / días totales + (PTU total / 2) × tu salario / salarios totales</code>
<h2>El tope de la PTU</h2>
<p>Desde la reforma de 2021, el artículo 127, fracción VIII, limita lo que recibe cada trabajador al <strong>mayor</strong> de estos dos importes: <strong>tres meses de su salario</strong> o el <strong>promedio de la PTU que recibió en los últimos tres años</strong>. Aquí los tres meses se calculan como la cuarta parte del salario anual.</p>
<p>La PTU está libre de ISR hasta <strong>15 UMA diarias</strong> (artículo 93 de la Ley del ISR): con la UMA de 2026 (117,31 pesos), hasta $ 1.759,65. Las empresas (personas morales) la pagan a más tardar el 30 de mayo, y los patrones personas físicas, el 29 de junio.</p>
<p>Fuentes: Ley Federal del Trabajo (artículos 117, 122, 123 y 127), Ley del ISR (artículo 93, fracción XIV) e INEGI, valor de la UMA 2026, consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Quién no recibe PTU?", "Entre otros, los directores, administradores y gerentes generales, los trabajadores eventuales con menos de 60 días trabajados en el año y los trabajadores del hogar."),
            ("¿Cuál es el tope de la PTU?", "Tres meses de tu salario o el promedio de lo que recibiste en los últimos tres años, lo que sea más alto para ti."),
            ("¿Cuándo se paga la PTU?", "Antes del 30 de mayo si el patrón es una empresa, y antes del 29 de junio si es una persona física."),
        ],
        "relacionadas": ["aguinaldo-mexico", "vacaciones-mexico", "salario-diario-integrado-mexico", "precio-con-iva-mexico"],
    },
    {
        "slug": "salario-diario-integrado-mexico",
        "titulo": "Calculadora de salario diario integrado (SDI) en México",
        "titulo_seo": "Calcular el salario diario integrado (SDI) y el factor de integración",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula tu salario diario integrado (SDI) en México con el factor de integración: aguinaldo, vacaciones según antigüedad y prima vacacional.",
        "palabras": ["salario diario integrado", "sdi", "factor de integracion", "imss", "salario base de cotizacion", "aguinaldo", "prima vacacional", "mexico"],
        "intro": "Escribe tu salario diario, tus años de antigüedad y, si tienes prestaciones superiores a las de ley, los días de aguinaldo y el porcentaje de prima vacacional.",
        "campos": [
            {"id": "sd", "etiqueta": "Salario diario", "valor": 500, "min": 0, "paso": "any", "unidad": "MXN", "ayuda": "Salario mensual / 30."},
            {"id": "anios", "etiqueta": "Años cumplidos en la empresa", "valor": 0, "min": 0, "max": 50, "paso": 1, "ayuda": "0 si todavía no cumples el primer año: se usan los 12 días del primer año."},
            {"id": "ag", "etiqueta": "Días de aguinaldo", "valor": 15, "min": 15, "paso": 1, "ayuda": "La ley exige al menos 15."},
            {"id": "pv", "etiqueta": "Prima vacacional", "valor": 25, "min": 25, "max": 100, "paso": 1, "unidad": "%"},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + x.toLocaleString("es-MX", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
var a = Math.floor(v.anios) + 1;
var dv = a <= 5 ? 10 + 2 * a : 20 + 2 * Math.ceil((a - 5) / 5);
var factor = (365 + v.ag + dv * v.pv / 100) / 365, sdi = v.sd * factor, tope = 25 * 117.31;
return [["Salario diario integrado", p(sdi), "texto"], ["Factor de integración", factor.toLocaleString("es-MX", { minimumFractionDigits: 4, maximumFractionDigits: 4 }), "texto"], ["Días de vacaciones usados", dv, "int"], ["SDI mensual (× 30)", p(sdi * 30), "texto"], ["Tope de cotización al IMSS (25 UMA)", p(tope), "texto"], ["SDI para cotizar al IMSS", p(Math.min(sdi, tope)), "texto"]];
""",
        "explicacion": """
<h2>Qué es el salario diario integrado</h2>
<p>El SDI es el salario diario más la parte proporcional de las prestaciones que recibes a lo largo del año. Lo usa el IMSS para calcular las cuotas y las pensiones, y también sirve para calcular indemnizaciones. Según el artículo 84 de la Ley Federal del Trabajo, el salario incluye los pagos en efectivo, las gratificaciones, las primas y cualquier otra prestación que se entregue al trabajador por su trabajo.</p>
<p>Con las prestaciones de ley (15 días de aguinaldo, las vacaciones del artículo 76 y una prima vacacional del 25 %) se calcula con el <strong>factor de integración</strong>:</p>
<code class="formula">factor = (365 + días de aguinaldo + días de vacaciones × prima vacacional) / 365 · SDI = salario diario × factor</code>
<p>En el primer año (12 días de vacaciones), el factor es (365 + 15 + 3) / 365 = 1,0493. Con un salario diario de $ 500, el SDI es de $ 524,66.</p>
<p>La Ley del Seguro Social limita el salario base de cotización a <strong>25 veces la UMA</strong>: con la UMA de 2026 (117,31 pesos), $ 2.932,75 al día. Si tienes otras prestaciones (vales, bonos fijos, fondo de ahorro…), pueden integrarse también según sus propias reglas, y esta calculadora no las incluye.</p>
<p>Fuentes: Ley Federal del Trabajo (artículos 76, 80, 84 y 87), Ley del Seguro Social (artículo 28) e INEGI, valor de la UMA 2026, consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuál es el factor de integración del primer año?", "1,0493 con prestaciones de ley: 15 días de aguinaldo, 12 días de vacaciones y prima vacacional del 25 %."),
            ("¿El SDI es lo mismo que el salario base de cotización?", "En la práctica sí: el salario base de cotización al IMSS es el SDI, con un tope de 25 UMA diarias."),
            ("¿Por qué cambia el SDI con la antigüedad?", "Porque cada año te corresponden más días de vacaciones y, con ellos, más prima vacacional, así que sube el factor."),
        ],
        "relacionadas": ["vacaciones-mexico", "aguinaldo-mexico", "ptu-mexico", "coste-empleado"],
    },
    {
        "slug": "vacaciones-colombia",
        "titulo": "Calculadora de vacaciones en Colombia",
        "titulo_seo": "Calcular vacaciones en Colombia: días hábiles y cuánto se paga (15 días por año)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántos días hábiles de vacaciones llevas acumulados en Colombia (15 por año) y cuánto valen en dinero según tu salario.",
        "palabras": ["vacaciones colombia", "15 dias habiles", "liquidar vacaciones", "vacaciones proporcionales", "720", "codigo sustantivo del trabajo", "compensacion vacaciones", "articulo 186"],
        "intro": "Escribe tu salario mensual (sin auxilio de transporte) y los días trabajados desde tus últimas vacaciones. Se cuentan meses de 30 días: un año son 360.",
        "campos": [
            {"id": "sal", "etiqueta": "Salario mensual", "valor": 1750905, "min": 0, "paso": "any", "unidad": "COP", "ayuda": "Sin auxilio de transporte, horas extra ni recargos por trabajar en días de descanso."},
            {"id": "dias", "etiqueta": "Días trabajados sin vacaciones", "valor": 360, "min": 0, "paso": 1, "ayuda": "Desde el inicio del contrato o desde el último periodo de vacaciones. Un año = 360 días."},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + Math.round(x).toLocaleString("es-CO"); };
var d = Math.max(v.dias, 0), dv = d * 15 / 360, val = v.sal * d / 720;
return [["Días hábiles de vacaciones", dv.toLocaleString("es-CO", { maximumFractionDigits: 2 }) + " días", "texto"], ["Valor de las vacaciones", p(val), "texto"], ["Valor de un día de vacaciones", p(v.sal / 30), "texto"], ["Periodos completos acumulados", Math.floor(d / 360), "int"]];
""",
        "explicacion": """
<h2>Cuántas vacaciones te corresponden</h2>
<p>En Colombia, todo trabajador tiene derecho a <strong>15 días hábiles consecutivos de vacaciones remuneradas</strong> por cada año de servicio (artículo 186 del Código Sustantivo del Trabajo). Los domingos y festivos no cuentan como días hábiles. Por cada fracción de año se acumula la parte proporcional: unos 1,25 días por mes trabajado.</p>
<code class="formula">días de vacaciones = días trabajados × 15 / 360 · valor = salario mensual × días trabajados / 720</code>
<p>La fórmula del valor, que usa el Ministerio del Trabajo, equivale a pagar 15 días de salario por cada 360 días trabajados. El salario base es el ordinario que tengas al salir a vacaciones: no se suman el auxilio de transporte, las horas extra ni el trabajo en días de descanso obligatorio (artículo 192). Si tu salario es variable, se usa el promedio del último año.</p>
<p>Ejemplo: con el salario mínimo de 2026 ($ 1.750.905) y un año completo, te corresponden 15 días hábiles, que valen $ 875.453.</p>
<h2>Cuándo se pagan en dinero</h2>
<p>Las vacaciones se deben disfrutar en descanso. Solo se pueden pagar en dinero hasta la mitad, si el trabajador lo pide y lo acuerda por escrito con el empleador, o todas cuando el contrato termina sin haberlas disfrutado: entonces se compensan por años cumplidos y proporcionalmente por la fracción de año (artículo 189).</p>
<p>Fuentes: Código Sustantivo del Trabajo (artículos 186, 189 y 192), concepto 1662 de 2023 del Ministerio del Trabajo y Decreto 0159 de 2026 (salario mínimo transitorio), consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Cuántos días de vacaciones me dan al año en Colombia?", "15 días hábiles consecutivos por cada año trabajado, sin contar domingos ni festivos."),
            ("¿Cuánto me pagan de vacaciones con el salario mínimo?", "Por un año completo, $ 875.453 en 2026: la mitad del salario mensual."),
            ("¿Las vacaciones incluyen el auxilio de transporte?", "No. El auxilio de transporte no se tiene en cuenta para liquidar las vacaciones."),
            ("¿Si me voy de la empresa me pagan las vacaciones?", "Sí: las que no hayas disfrutado se pagan en la liquidación, también la parte proporcional del último año."),
        ],
        "relacionadas": ["cesantias-colombia", "prima-servicios-colombia", "liquidacion-colombia", "vacaciones-proporcionales"],
    },
    {
        "slug": "liquidacion-colombia",
        "titulo": "Calculadora de liquidación de contrato en Colombia",
        "titulo_seo": "Calcular la liquidación laboral en Colombia: cesantías, intereses, prima y vacaciones",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la liquidación al terminar un contrato en Colombia: cesantías, intereses sobre cesantías, prima de servicios y vacaciones pendientes.",
        "palabras": ["liquidacion colombia", "liquidacion laboral", "liquidacion contrato", "cesantias", "prima", "vacaciones", "intereses cesantias", "renuncia", "prestaciones sociales"],
        "intro": "Escribe tu salario, el auxilio de transporte si lo recibes y los días trabajados de cada periodo que queda por pagar. Se cuentan meses de 30 días.",
        "campos": [
            {"id": "sal", "etiqueta": "Salario mensual", "valor": 1750905, "min": 0, "paso": "any", "unidad": "COP"},
            {"id": "aux", "etiqueta": "Auxilio de transporte mensual", "valor": 249095, "min": 0, "paso": "any", "unidad": "COP", "ayuda": "Solo si ganas hasta dos salarios mínimos. Pon 0 si no lo recibes."},
            {"id": "dce", "etiqueta": "Días trabajados en el año de la salida", "valor": 180, "min": 0, "max": 360, "paso": 1, "ayuda": "Para cesantías e intereses: desde el 1 de enero (o desde que entraste, si fue después) hasta el último día."},
            {"id": "dpr", "etiqueta": "Días trabajados en el semestre de la salida", "valor": 180, "min": 0, "max": 180, "paso": 1, "ayuda": "Para la prima: desde el 1 de enero o el 1 de julio, según el semestre."},
            {"id": "dva", "etiqueta": "Días trabajados sin disfrutar vacaciones", "valor": 360, "min": 0, "paso": 1, "ayuda": "Desde tus últimas vacaciones o desde que entraste. Un año = 360."},
        ],
        "calculo": r"""
var p = function (x) { return "$ " + Math.round(x).toLocaleString("es-CO"); };
var dce = Math.min(Math.max(v.dce, 0), 360), dpr = Math.min(Math.max(v.dpr, 0), 180), dva = Math.max(v.dva, 0);
var base = v.sal + v.aux, ces = base * dce / 360, int = ces * dce * 0.12 / 360, pri = base * dpr / 360, vac = v.sal * dva / 720;
return [["Total de la liquidación", p(ces + int + pri + vac), "texto"], ["Cesantías", p(ces), "texto"], ["Intereses sobre cesantías", p(int), "texto"], ["Prima de servicios", p(pri), "texto"], ["Vacaciones no disfrutadas", p(vac), "texto"]];
""",
        "explicacion": """
<h2>Qué incluye la liquidación</h2>
<p>Cuando termina un contrato laboral en Colombia, por renuncia, despido o fin del plazo, el empleador debe pagar las prestaciones sociales y las vacaciones que se deban hasta ese día:</p>
<ul>
<li><strong>Cesantías</strong>: un mes de salario por año, proporcional a los días del año en curso. <code class="formula">(salario + auxilio) × días / 360</code></li>
<li><strong>Intereses sobre cesantías</strong>: el 12 % anual de las cesantías, proporcional. <code class="formula">cesantías × días × 0,12 / 360</code></li>
<li><strong>Prima de servicios</strong>: medio mes de salario por semestre. <code class="formula">(salario + auxilio) × días del semestre / 360</code></li>
<li><strong>Vacaciones no disfrutadas</strong>: 15 días de salario por año, sin auxilio de transporte. <code class="formula">salario × días / 720</code></li>
</ul>
<p>Ejemplo con el salario mínimo de 2026 ($ 1.750.905 más $ 249.095 de auxilio), saliendo el 30 de junio sin haber tomado vacaciones en el último año: cesantías $ 1.000.000, intereses $ 60.000, prima $ 1.000.000 y vacaciones $ 875.453; en total, $ 2.935.453.</p>
<p>A esto se suman, si los hay, los salarios pendientes de pago y, si te despiden sin justa causa, la indemnización, que esta calculadora no incluye. Quien tiene salario integral no recibe cesantías, intereses ni prima. El empleador debe pagar la liquidación al terminar el contrato; si se retrasa sin razón, puede tener que pagar una indemnización moratoria (artículo 65).</p>
<p>Fuentes: Código Sustantivo del Trabajo (artículos 65, 186, 189, 249 y 306), Ley 52 de 1975, concepto 1662 de 2023 del Ministerio del Trabajo y Decreto 0159 de 2026 (salario mínimo transitorio), consultados en diciembre de 2026.</p>
""",
        "faq": [
            ("¿Qué me tienen que pagar si renuncio en Colombia?", "Las cesantías, los intereses, la prima y las vacaciones pendientes hasta el último día trabajado, además del salario que se deba. La indemnización solo corresponde si te despiden sin justa causa."),
            ("¿El auxilio de transporte entra en la liquidación?", "Sí para las cesantías, los intereses y la prima; no para las vacaciones."),
            ("¿Cuánto tiempo tiene el empleador para pagar la liquidación?", "Debe pagarla al terminar el contrato. Si se retrasa sin justificación, puede deber un día de salario por cada día de retraso como indemnización moratoria."),
        ],
        "relacionadas": ["cesantias-colombia", "prima-servicios-colombia", "vacaciones-colombia", "finiquito"],
    },
    {
        "slug": "perdida-poder-adquisitivo",
        "titulo": "Calculadora de pérdida de poder adquisitivo del sueldo",
        "titulo_seo": "¿Cuánto poder adquisitivo ha perdido tu sueldo con la inflación?",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Compara la subida de tu sueldo con el IPC acumulado y descubre si has ganado o perdido poder adquisitivo, y cuánto debería ser tu sueldo para no perder.",
        "palabras": ["poder adquisitivo", "perdida poder adquisitivo", "sueldo e inflacion", "subida sueldo ipc", "actualizar sueldo ipc", "salario real", "ipc acumulado"],
        "intro": "Escribe tu sueldo de antes, tu sueldo de ahora y la inflación (IPC) acumulada entre esas dos fechas. El IPC acumulado de cualquier periodo lo puedes consultar en la calculadora de variaciones del IPC del INE.",
        "campos": [
            {"id": "s0", "etiqueta": "Sueldo de antes", "valor": 25000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "s1", "etiqueta": "Sueldo de ahora", "valor": 26000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "ipc", "etiqueta": "IPC acumulado en ese periodo", "valor": 10, "unidad": "%", "paso": 0.1},
        ],
        "calculo": r"""
if (!(v.s0 > 0 && v.s1 >= 0)) return "Escribe los dos sueldos.";
if (!(v.ipc > -100)) return "Escribe el IPC acumulado en porcentaje.";
var necesario = v.s0 * (1 + v.ipc / 100);
var subida = (v.s1 / v.s0 - 1) * 100;
var real = (v.s1 / necesario - 1) * 100;
var dif = v.s1 - necesario;
return [
  ["Sueldo necesario para no perder poder adquisitivo", necesario, "eur"],
  ["Subida de tu sueldo", subida, "pct"],
  [real < 0 ? "Poder adquisitivo perdido" : "Poder adquisitivo ganado", Math.abs(real), "pct"],
  [dif < 0 ? "Te faltan para igualar la inflación" : "Ganas por encima de la inflación", Math.abs(dif), "eur"],
  ["Tu sueldo actual en euros de antes", v.s1 / (1 + v.ipc / 100), "eur"]
];
""",
        "explicacion": """
<h2>Cómo se calcula el poder adquisitivo</h2>
<p>El poder adquisitivo es lo que puedes comprar con tu sueldo. Si los precios suben más que tu salario, puedes comprar menos aunque cobres más euros. Se compara tu sueldo actual con el que deberías tener si hubiera subido igual que el IPC:</p>
<code class="formula">sueldo necesario = sueldo de antes × (1 + IPC acumulado) · variación real = sueldo actual ÷ sueldo necesario − 1</code>
<p>Ejemplo: si cobrabas 25.000 €, los precios han subido un 10 % y ahora cobras 26.000 €, necesitarías 27.500 € para mantener tu nivel. Tu sueldo ha subido un 4 %, pero en términos reales has perdido un <strong>5,45 %</strong> de poder adquisitivo (26.000 ÷ 27.500 − 1).</p>
<p>Fíjate en que no basta con restar porcentajes (4 % − 10 % = −6 %): la cuenta correcta es una división, porque la inflación se aplica sobre el sueldo de partida.</p>
<h2>De dónde sacar el IPC</h2>
<p>En España, el Instituto Nacional de Estadística (INE) publica el IPC cada mes y tiene una calculadora oficial de variaciones del IPC entre dos fechas cualesquiera. Usa el mismo periodo que separa tus dos sueldos (por ejemplo, de enero de un año a enero del siguiente). Compara siempre sueldos de la misma clase: los dos brutos o los dos netos.</p>
""",
        "faq": [
            ("¿Qué es el IPC acumulado?", "La subida total de los precios entre dos fechas. No es la suma de los IPC anuales: se multiplican. Por ejemplo, dos años al 5 % dan un 10,25 % acumulado."),
            ("¿Mi empresa tiene que subirme el sueldo con el IPC?", "No por ley en general. Depende de tu convenio colectivo o contrato: algunos incluyen cláusulas de revisión salarial ligadas al IPC."),
            ("¿Uso el sueldo bruto o el neto?", "Cualquiera de los dos, pero el mismo en ambas fechas. Con el neto también verás el efecto de los cambios de retención del IRPF."),
        ],
        "relacionadas": ["subida-salarial", "inflacion", "sueldo-neto-espana", "actualizacion-alquiler"],
    },
    {
        "slug": "cuanto-gano-por-minuto",
        "titulo": "Calculadora de cuánto gano por minuto",
        "titulo_seo": "¿Cuánto gano por minuto, por segundo, por hora y por día con mi sueldo?",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Pasa tu sueldo anual o mensual a lo que ganas por día, por hora, por minuto y por segundo de trabajo, según tu jornada y tus vacaciones.",
        "palabras": ["cuanto gano por minuto", "cuanto gano por segundo", "sueldo por minuto", "cuanto gano al dia", "salario por segundo", "contador de sueldo"],
        "intro": "Escribe tu sueldo (bruto o neto, como prefieras), tus horas de trabajo a la semana y los días de vacaciones y festivos que libras al año.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo", "valor": 24000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "per", "etiqueta": "Ese sueldo es", "tipo": "opciones", "valor": "anual", "opciones": [("anual", "Al año"), ("mes12", "Al mes, en 12 pagas"), ("mes14", "Al mes, en 14 pagas")]},
            {"id": "h", "etiqueta": "Horas de trabajo a la semana", "valor": 40, "unidad": "h", "min": 1, "paso": 0.5},
            {"id": "dsem", "etiqueta": "Días de trabajo a la semana", "valor": 5, "min": 1, "max": 7, "paso": 1},
            {"id": "lib", "etiqueta": "Días laborables libres al año (vacaciones y festivos)", "valor": 36, "unidad": "días", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var f = function (x, d) { return x.toLocaleString("es-ES", { minimumFractionDigits: d, maximumFractionDigits: d }) + " €"; };
var anual = v.per === "anual" ? v.s : v.s * (v.per === "mes12" ? 12 : 14);
if (!(anual > 0 && v.h > 0 && v.dsem >= 1)) return "Escribe tu sueldo y tu jornada.";
var dias = 52 * v.dsem - v.lib;
if (!(dias > 0)) return "Los días libres no pueden superar los días de trabajo del año.";
var horasDia = v.h / v.dsem, horas = dias * horasDia;
var hora = anual / horas;
return [
  ["Por minuto trabajado", f(hora / 60, 3), "texto"],
  ["Por segundo trabajado", f(hora / 3600, 4), "texto"],
  ["Por hora trabajada", hora, "eur"],
  ["Por día trabajado", anual / dias, "eur"],
  ["Por día natural (contando todos los días del año)", anual / 365, "eur"],
  ["Horas de trabajo al año", horas, "num"],
  ["En una reunión de 1 hora con 5 personas como tú se van", hora * 5, "eur"]
];
""",
        "explicacion": """
<h2>Cómo se calcula lo que ganas por minuto</h2>
<p>Primero se calculan las horas que trabajas de verdad al año, quitando vacaciones y festivos, y después se divide el sueldo anual entre ellas:</p>
<code class="formula">días trabajados = 52 × días por semana − días libres · €/hora = sueldo anual ÷ (días trabajados × horas por día) · €/minuto = €/hora ÷ 60</code>
<p>Ejemplo: con 24.000 € al año, 40 horas semanales en 5 días y 36 días libres (22 laborables de vacaciones y 14 festivos), trabajas 224 días y 1.792 horas. Ganas 13,39 € por hora, <strong>0,223 € por minuto</strong> y unos 3,7 céntimos por segundo.</p>
<p>Si pones el sueldo bruto, verás el coste de tu tiempo antes de impuestos; con el neto, lo que de verdad te llega al bolsillo. En España, los 30 días naturales de vacaciones suelen equivaler a 22 laborables, y hay hasta 14 festivos al año.</p>
""",
        "faq": [
            ("¿Cuánto gano por minuto con el salario mínimo?", "Escribe el SMI vigente en 14 pagas y tu jornada: con 40 horas a la semana suele salir entre 15 y 20 céntimos brutos por minuto."),
            ("¿Cuántas horas se trabajan al año?", "Con 40 horas semanales, 22 días de vacaciones y 14 festivos, unas 1.790 horas. Muchos convenios fijan una jornada anual máxima algo menor."),
        ],
        "relacionadas": ["sueldo-por-hora", "sueldo-pagas", "sueldo-neto-espana", "horas-trabajadas-semana"],
    },
{
        "slug": "reduccion-jornada-sueldo",
        "titulo": "Sueldo con reducción de jornada",
        "titulo_seo": "Reducción de jornada: cuánto cobraré y qué porcentaje reduzco",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrarás con una reducción de jornada por cuidado de hijos o familiares, el porcentaje de reducción y si está dentro del límite legal.",
        "palabras": ["reduccion de jornada sueldo", "cuanto cobro con reduccion de jornada", "reduccion jornada cuidado hijos calculo", "porcentaje reduccion jornada", "jornada reducida salario", "reduccion de jornada guarda legal"],
        "intro": "Escribe tu sueldo bruto, tu jornada completa y las horas que quieres trabajar. Verás tu nuevo sueldo, el porcentaje de reducción y si encaja en lo que permite el Estatuto de los Trabajadores.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo bruto anual con jornada completa", "valor": 24000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "pagas", "etiqueta": "Número de pagas", "tipo": "opciones", "valor": 14, "opciones": [(12, "12 pagas"), (14, "14 pagas")]},
            {"id": "h", "etiqueta": "Horas semanales de tu jornada completa", "valor": 40, "unidad": "horas", "min": 1, "paso": 0.5},
            {"id": "hn", "etiqueta": "Horas semanales que quieres trabajar", "valor": 30, "unidad": "horas", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var S = Number(v.s), p = Number(v.pagas), H = Number(v.h), Hn = Number(v.hn);
if (!(S > 0)) return "Escribe tu sueldo.";
if (!(H > 0)) return "Escribe tu jornada completa.";
if (!(Hn >= 0) || Hn >= H) return "Las horas que quieres trabajar tienen que ser menos que tu jornada completa.";
var red = 1 - Hn / H, N = S * Hn / H;
var ok = red >= 0.125 - 1e-9 && red <= 0.5 + 1e-9;
return [
  ["Nuevo sueldo bruto anual", N, "eur"],
  ["Nuevo sueldo bruto por paga", N / p, "eur"],
  ["Sueldo bruto por paga ahora", S / p, "eur"],
  ["Lo que dejas de cobrar por paga", (S - N) / p, "eur"],
  ["Porcentaje de reducción", red * 100, "pct"],
  ["¿Dentro del límite legal (de 1/8 a 1/2)?", ok ? "Sí" : (red < 0.125 ? "No: la reducción mínima es de 1/8 (12,5 %)" : "No: la reducción máxima es de la mitad (50 %)"), "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con una reducción de jornada, el sueldo baja en la misma proporción que las horas:</p>
<code class="formula">reducción = 1 − horas nuevas ÷ horas de jornada completa · nuevo sueldo = sueldo × horas nuevas ÷ horas de jornada completa</code>
<p>El artículo 37.6 del Estatuto de los Trabajadores (texto vigente en diciembre de 2026, BOE) permite reducir la jornada por cuidado de menores de 12 años o de familiares que no puedan valerse por sí mismos, con una disminución proporcional del salario de <strong>entre un octavo y la mitad</strong> de la jornada.</p>
<h2>Ejemplo</h2>
<p>Con 24.000 € brutos en 14 pagas y 40 horas semanales, si pasas a 30 horas reduces un 25 %: cobrarás <strong>18.000 € al año</strong>, 1.285,71 € por paga en lugar de 1.714,29 €. Dejas de cobrar 428,57 € brutos por paga.</p>
<h2>Ten en cuenta</h2>
<p>El cálculo es del sueldo bruto: el neto baja algo menos, porque con menos sueldo la retención de IRPF suele ser menor. Algunos complementos, como el plus de transporte, pueden no reducirse según tu convenio. Hay otros casos de reducción con reglas propias, como el cuidado de un menor con una enfermedad grave.</p>
""",
        "faq": [
            ("¿Cuánto puedo reducir la jornada?", "Por guarda legal, entre un octavo y la mitad de tu jornada. Con 40 horas semanales, entre 5 y 20 horas menos."),
            ("¿La empresa me puede negar la reducción?", "La reducción por guarda legal es un derecho individual. La empresa puede discutir el horario concreto si hay razones de organización, pero no el derecho en sí."),
            ("¿Afecta a mi pensión?", "La ley protege la cotización durante los primeros años de reducción por cuidado de hijos: se computa como si hubieras trabajado a jornada completa durante un tiempo. Consulta tu caso con la Seguridad Social."),
        ],
        "relacionadas": ["sueldo-neto-espana", "sueldo-pagas", "sueldo-por-hora", "horas-trabajadas-semana"],
    },
    {
        "slug": "comparar-ofertas-trabajo",
        "titulo": "Comparar dos ofertas de trabajo",
        "titulo_seo": "Comparar ofertas de trabajo: sueldo, desplazamiento y teletrabajo",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Compara dos ofertas de trabajo contando el sueldo neto, las horas, los días de oficina, el tiempo de trayecto y el coste del transporte.",
        "palabras": ["comparar ofertas de trabajo", "que oferta de trabajo me conviene", "sueldo vs teletrabajo", "cuanto vale el tiempo de desplazamiento", "comparar sueldos trabajo", "elegir entre dos trabajos"],
        "intro": "Escribe los datos de cada oferta: sueldo neto, pagas, horas, días que vas a la oficina, minutos de trayecto y gasto en transporte. Verás cuánto ganas de verdad por cada hora que dedicas al trabajo.",
        "campos": [
            {"id": "na", "etiqueta": "Oferta A: sueldo neto por paga", "valor": 1800, "unidad": "€", "min": 0, "paso": 10},
            {"id": "pa", "etiqueta": "Oferta A: número de pagas", "valor": 14, "min": 1, "max": 16, "paso": 1},
            {"id": "ha", "etiqueta": "Oferta A: horas semanales", "valor": 40, "unidad": "horas", "min": 0, "paso": 0.5},
            {"id": "da", "etiqueta": "Oferta A: días de oficina por semana", "valor": 5, "unidad": "días", "min": 0, "max": 7, "paso": 1},
            {"id": "ma", "etiqueta": "Oferta A: minutos de trayecto (solo ida)", "valor": 40, "unidad": "min", "min": 0, "paso": 5},
            {"id": "ta", "etiqueta": "Oferta A: gasto mensual en transporte", "valor": 60, "unidad": "€", "min": 0, "paso": 5},
            {"id": "nb", "etiqueta": "Oferta B: sueldo neto por paga", "valor": 1650, "unidad": "€", "min": 0, "paso": 10},
            {"id": "pb", "etiqueta": "Oferta B: número de pagas", "valor": 14, "min": 1, "max": 16, "paso": 1},
            {"id": "hb", "etiqueta": "Oferta B: horas semanales", "valor": 40, "unidad": "horas", "min": 0, "paso": 0.5},
            {"id": "db", "etiqueta": "Oferta B: días de oficina por semana", "valor": 2, "unidad": "días", "min": 0, "max": 7, "paso": 1},
            {"id": "mb", "etiqueta": "Oferta B: minutos de trayecto (solo ida)", "valor": 20, "unidad": "min", "min": 0, "paso": 5},
            {"id": "tb", "etiqueta": "Oferta B: gasto mensual en transporte", "valor": 20, "unidad": "€", "min": 0, "paso": 5},
            {"id": "sem", "etiqueta": "Semanas trabajadas al año", "valor": 46, "unidad": "semanas", "min": 1, "max": 52, "paso": 1, "ayuda": "52 menos vacaciones y festivos. Con 30 días naturales de vacaciones (22 laborables) y 14 festivos entre semana salen unas 45."},
        ],
        "calculo": r"""
var W = Number(v.sem);
if (!(W > 0)) return "Escribe las semanas trabajadas.";
function of(n, p, h, d, m, t) {
  n = Number(n) || 0; p = Number(p) || 0; h = Number(h) || 0; d = Number(d) || 0; m = Number(m) || 0; t = Number(t) || 0;
  var an = n * p, tray = d * W * 2 * m / 60, horas = h * W + tray, neto = an - t * 12;
  return {an: an, tray: tray, horas: horas, neto: neto, ph: horas > 0 ? neto / horas : 0};
}
var A = of(v.na, v.pa, v.ha, v.da, v.ma, v.ta), B = of(v.nb, v.pb, v.hb, v.db, v.mb, v.tb);
if (!(A.horas > 0) || !(B.horas > 0)) return "Escribe las horas de cada oferta.";
return [
  ["Mejor pagada por hora dedicada", A.ph > B.ph ? "Oferta A" : (B.ph > A.ph ? "Oferta B" : "Iguales"), "texto"],
  ["Oferta A: neto al año menos transporte", A.neto, "eur0"],
  ["Oferta A: horas al año (trabajo + trayectos)", A.horas, "horas"],
  ["Oferta A: lo que ganas por hora dedicada", A.ph, "eur"],
  ["Oferta B: neto al año menos transporte", B.neto, "eur0"],
  ["Oferta B: horas al año (trabajo + trayectos)", B.horas, "horas"],
  ["Oferta B: lo que ganas por hora dedicada", B.ph, "eur"],
  ["Diferencia de horas en trayectos al año", Math.abs(A.tray - B.tray), "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>A cada oferta se le resta lo que gastas en ir a trabajar y se suman las horas de trayecto a las de trabajo. Así sale lo que ganas de verdad por cada hora que dedicas al trabajo:</p>
<code class="formula">€ por hora dedicada = (neto por paga × pagas − transporte × 12) ÷ (horas semanales × semanas + días de oficina × semanas × 2 × trayecto)</code>
<h2>Ejemplo</h2>
<p>La oferta A paga 1.800 € netos en 14 pagas, con 5 días de oficina a 40 minutos y 60 € de transporte al mes: 24.480 € y 2.146,7 horas al año, <strong>11,40 € por hora</strong>. La oferta B paga 1.650 € con 2 días de oficina a 20 minutos y 20 € al mes: 22.860 € y 1.901,3 horas, <strong>12,02 € por hora</strong>. Aunque B paga 2.100 € menos al año, te ahorra unas 245 horas de trayecto.</p>
<h2>Lo que no está en el cálculo</h2>
<p>Hay cosas que no se ven en el sueldo: la estabilidad, las posibilidades de crecer, el ambiente, la flexibilidad horaria o beneficios como seguro médico o tickets de comida. Úsalo como una parte de la decisión.</p>
""",
        "faq": [
            ("¿Cómo saco el sueldo neto de cada oferta?", "Si te dan el bruto, calcula el neto con la calculadora de sueldo neto y escríbelo aquí."),
            ("¿Cuánto vale el tiempo de trayecto?", "Esta calculadora lo trata como tiempo dedicado al trabajo. Si para ti tiene valor (lees o descansas en el tren), puedes reducir los minutos."),
            ("¿Y los gastos de teletrabajar?", "Si teletrabajas, gastas algo más de luz o calefacción en casa. Puedes sumarlo al gasto mensual de esa oferta."),
        ],
        "relacionadas": ["sueldo-neto-espana", "sueldo-por-hora", "cuanto-gano-por-minuto", "horas-trabajadas-semana"],
    },
    {
        "slug": "plus-nocturnidad",
        "titulo": "Plus de nocturnidad",
        "titulo_seo": "Calculadora del plus de nocturnidad: cuánto cobro por trabajar de noche",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobras de plus de nocturnidad al mes y al año según tus horas nocturnas, el precio de tu hora y el recargo de tu convenio.",
        "palabras": ["plus nocturnidad", "calcular nocturnidad", "cuanto se cobra por trabajar de noche", "horas nocturnas precio", "recargo nocturno", "plus de noche nomina"],
        "intro": "Escribe tu sueldo bruto anual, tu jornada, las horas que trabajas de noche al mes y el recargo que marca tu convenio. Verás el plus de nocturnidad al mes y al año.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo bruto anual (sin pluses)", "valor": 20000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "ha", "etiqueta": "Horas de trabajo al año según tu convenio", "valor": 1780, "unidad": "horas", "min": 1, "paso": 10, "ayuda": "La jornada anual que fija tu convenio. Con 40 horas semanales suelen ser entre 1.750 y 1.800."},
            {"id": "hn", "etiqueta": "Horas nocturnas al mes (de 22:00 a 6:00)", "valor": 40, "unidad": "horas", "min": 0, "paso": 1},
            {"id": "rec", "etiqueta": "Recargo por hora nocturna", "valor": 25, "unidad": "%", "min": 0, "paso": 1, "ayuda": "Lo fija tu convenio colectivo. Un 25 % es habitual, pero cada convenio tiene el suyo."},
        ],
        "calculo": r"""
var S = Number(v.s), HA = Number(v.ha), hn = Number(v.hn) || 0, r = (Number(v.rec) || 0) / 100;
if (!(S > 0)) return "Escribe tu sueldo.";
if (!(HA > 0)) return "Escribe las horas al año.";
var ph = S / HA, plusH = ph * r, mes = plusH * hn;
return [
  ["Plus de nocturnidad al mes", mes, "eur"],
  ["Plus de nocturnidad al año (12 meses)", mes * 12, "eur"],
  ["Precio de tu hora normal", ph, "eur"],
  ["Plus por cada hora nocturna", plusH, "eur"],
  ["Precio de la hora nocturna", ph + plusH, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula el precio de tu hora normal dividiendo el sueldo anual entre las horas de trabajo del año. El plus de cada hora nocturna es el recargo de tu convenio sobre ese precio:</p>
<code class="formula">hora normal = sueldo anual ÷ horas al año · plus al mes = hora normal × recargo × horas nocturnas</code>
<p>El artículo 36 del Estatuto de los Trabajadores (texto vigente en diciembre de 2026, BOE) considera trabajo nocturno el que se hace entre las 22:00 y las 6:00 y dice que tendrá una retribución específica que fija la negociación colectiva, salvo que el salario ya se haya establecido teniendo en cuenta que el trabajo es nocturno por su propia naturaleza.</p>
<h2>Ejemplo</h2>
<p>Con 20.000 € brutos al año y 1.780 horas, tu hora normal vale 11,24 €. Con un recargo del 25 %, cada hora nocturna lleva 2,81 € de plus. Si haces 40 horas nocturnas al mes, cobras <strong>112,36 € de plus al mes</strong> y 1.348,31 € al año.</p>
<h2>Ten en cuenta</h2>
<p>Muchos convenios fijan el plus como una cantidad fija por hora o por noche, o lo calculan sobre el salario base en lugar del sueldo total. Si es así, pon en el sueldo solo el salario base o ajusta el recargo. El plus es salario: cotiza y tributa como el resto de la nómina.</p>
""",
        "faq": [
            ("¿Es obligatorio pagar plus de nocturnidad?", "El Estatuto exige una retribución específica para el trabajo nocturno, salvo que el sueldo ya se haya fijado teniendo en cuenta que el puesto es nocturno por naturaleza (como un vigilante de noche) o se compense con descansos."),
            ("¿Qué horas cuentan como nocturnas?", "Las trabajadas entre las 22:00 y las 6:00. Algunos convenios amplían esa franja."),
            ("¿Cuánto es el recargo nocturno?", "La ley no fija un porcentaje: lo decide cada convenio. Un 25 % sobre el salario base es frecuente."),
        ],
        "relacionadas": ["horas-extra", "sueldo-por-hora", "sueldo-neto-espana", "horas-trabajadas-semana"],
    },
    {
        "slug": "bonus-objetivos",
        "titulo": "Bonus por objetivos",
        "titulo_seo": "Calculadora de bonus por objetivos: variable según cumplimiento",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrarás de bonus o retribución variable según el cumplimiento y el peso de cada objetivo, con umbral mínimo y tope.",
        "palabras": ["calcular bonus objetivos", "retribucion variable calculo", "bonus anual cumplimiento", "variable por objetivos", "cuanto cobro de bonus", "ponderacion objetivos bonus"],
        "intro": "Escribe tu bonus al 100 %, el peso y el cumplimiento de cada objetivo, el mínimo para cobrar y el tope. Verás cuánto cobras por cada objetivo y en total.",
        "campos": [
            {"id": "b", "etiqueta": "Bonus anual si cumples al 100 %", "valor": 4000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "w1", "etiqueta": "Objetivo 1: peso", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 5},
            {"id": "k1", "etiqueta": "Objetivo 1: cumplimiento", "valor": 110, "unidad": "%", "min": 0, "paso": 1},
            {"id": "w2", "etiqueta": "Objetivo 2: peso", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 5},
            {"id": "k2", "etiqueta": "Objetivo 2: cumplimiento", "valor": 90, "unidad": "%", "min": 0, "paso": 1},
            {"id": "w3", "etiqueta": "Objetivo 3: peso", "valor": 20, "unidad": "%", "min": 0, "max": 100, "paso": 5},
            {"id": "k3", "etiqueta": "Objetivo 3: cumplimiento", "valor": 70, "unidad": "%", "min": 0, "paso": 1},
            {"id": "um", "etiqueta": "Cumplimiento mínimo para cobrar un objetivo", "valor": 80, "unidad": "%", "min": 0, "paso": 5},
            {"id": "tope", "etiqueta": "Cumplimiento máximo que se paga (tope)", "valor": 120, "unidad": "%", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var B = Number(v.b) || 0, um = Number(v.um) || 0, tope = Number(v.tope) || 0;
if (!(B > 0)) return "Escribe el bonus al 100 %.";
var sw = 0, tot = 0, r = [];
for (var k = 1; k <= 3; k++) {
  var w = (Number(v["w" + k]) || 0) / 100, c = Number(v["k" + k]) || 0;
  sw += w;
  if (w === 0) continue;
  var cp = c < um ? 0 : (tope > 0 ? Math.min(c, tope) : c);
  var x = B * w * cp / 100;
  tot += x;
  r.push(["Objetivo " + k + ": bonus", x, "eur"]);
}
if (Math.abs(sw - 1) > 0.001) return "Los pesos de los objetivos tienen que sumar 100 % (ahora suman " + Math.round(sw * 100) + " %).";
r.unshift(["Porcentaje del bonus que cobras", tot / B * 100, "pct"]);
r.unshift(["Bonus total", tot, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada objetivo vale una parte del bonus (su peso). Esa parte se multiplica por el porcentaje de cumplimiento, siempre que llegue al mínimo y sin pasar del tope:</p>
<code class="formula">bonus del objetivo = bonus al 100 % × peso × cumplimiento pagado · cumplimiento pagado = 0 si no llega al mínimo, o mínimo(cumplimiento, tope)</code>
<h2>Ejemplo</h2>
<p>Con un bonus de 4.000 €, un mínimo del 80 % y un tope del 120 %: el objetivo 1 (peso 50 %) cumplido al 110 % da 2.200 €; el objetivo 2 (peso 30 %) al 90 % da 1.080 €, y el objetivo 3 (peso 20 %) al 70 % no llega al mínimo y da 0 €. El bonus total es de <strong>3.280 €</strong>, el 82 % del bonus objetivo.</p>
<h2>Ten en cuenta</h2>
<p>Cada empresa tiene sus reglas: algunas pagan en escala (por ejemplo, el 50 % del bonus al llegar al mínimo) o exigen un objetivo de empresa antes de pagar los individuales. Adapta los datos a tu política de variable. El bonus es salario y tributa en el IRPF y cotiza como el resto del sueldo.</p>
""",
        "faq": [
            ("¿Qué pasa si no llego al mínimo en un objetivo?", "Ese objetivo no paga nada, pero los demás sí, según su cumplimiento."),
            ("¿Para qué sirve el tope?", "Limita lo que se paga por superar un objetivo. Con un tope del 120 %, cumplir al 150 % se paga como el 120 %."),
            ("¿Me pueden quitar el bonus si me voy?", "Depende de lo que diga el contrato o la política de variable. Si has generado el derecho durante el periodo trabajado, suele corresponderte la parte proporcional."),
        ],
        "relacionadas": ["comision-ventas", "plus-nocturnidad", "sueldo-neto-espana", "subida-salarial"],
    },
    {
        "slug": "reparto-propinas",
        "titulo": "Reparto de propinas por horas trabajadas",
        "titulo_seo": "Repartir el bote de propinas según las horas de cada trabajador",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Reparte el bote de propinas entre el equipo de un bar o restaurante en proporción a las horas que ha trabajado cada persona.",
        "palabras": ["reparto de propinas", "repartir bote propinas", "propinas por horas", "como repartir propinas restaurante", "calculadora propinas camareros", "bote de propinas bar"],
        "intro": "Escribe el total del bote y la lista del equipo con las horas de cada uno. Verás cuánto le toca a cada persona.",
        "campos": [
            {"id": "bote", "etiqueta": "Total del bote de propinas", "valor": 300, "unidad": "€", "min": 0, "paso": 1},
            {"id": "lista", "etiqueta": "Personas y horas trabajadas", "tipo": "texto", "valor": "Ana 30; Luis 20; Marta 25; Pablo 15", "ejemplo": "Por ejemplo: Ana 30; Luis 20; Marta 25 (nombre y horas, separados por punto y coma o en líneas)"},
        ],
        "calculo": r"""
var B = Number(v.bote) || 0;
if (!(B > 0)) return "Escribe el total del bote.";
var partes = String(v.lista || "").split(/[;\n]+/), gente = [], H = 0;
for (var k = 0; k < partes.length; k++) {
  var p = partes[k].trim();
  if (!p) continue;
  var m = p.match(/^(.*?)[\s:=]+(\d+(?:[.,]\d+)?)\s*h?$/i);
  if (!m) return "No entiendo «" + p + "». Escribe el nombre y las horas, por ejemplo: Ana 30.";
  var h = Number(m[2].replace(",", "."));
  gente.push([m[1].trim() || ("Persona " + (gente.length + 1)), h]);
  H += h;
}
if (!gente.length || !(H > 0)) return "Escribe al menos una persona con sus horas.";
var r = [["Propina por hora trabajada", B / H, "eur"]];
for (var j = 0; j < gente.length; j++) r.push([gente[j][0] + " (" + String(gente[j][1]).replace(".", ",") + " h)", B * gente[j][1] / H, "eur"]);
r.push(["Total de horas", H, "horas"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se divide el bote entre todas las horas trabajadas para saber cuánto vale cada hora, y cada persona recibe esa cantidad por sus horas:</p>
<code class="formula">propina por hora = bote ÷ total de horas · lo de cada persona = propina por hora × sus horas</code>
<h2>Ejemplo</h2>
<p>Un bote de 300 € entre Ana (30 h), Luis (20 h), Marta (25 h) y Pablo (15 h) suma 90 horas: cada hora vale 3,33 €. A Ana le tocan <strong>100 €</strong>, a Luis 66,67 €, a Marta 83,33 € y a Pablo 50 €.</p>
<h2>Otras formas de repartir</h2>
<p>Algunos equipos reparten a partes iguales, otros por puntos según el puesto (sala, barra, cocina) o separan primero un porcentaje para cocina. El reparto por horas es el más usado porque premia el tiempo trabajado. Lo importante es que el equipo acuerde las reglas antes.</p>
""",
        "faq": [
            ("¿Las propinas tienen que repartirse con cocina?", "No hay una norma general: depende del acuerdo del equipo o de lo que diga el convenio. Muchos locales incluyen a cocina porque también influye en el servicio."),
            ("¿Las propinas pagan impuestos?", "Las propinas que reparte la empresa como parte de la nómina tributan y cotizan como salario. Consulta tu caso con un asesor."),
            ("¿Puedo poner horas con decimales?", "Sí: escribe por ejemplo «Ana 7,5» o «Ana 7.5»."),
        ],
        "relacionadas": ["propina", "sueldo-por-hora", "horas-trabajadas-semana", "repartir-gastos-viaje"],
    },
    {
        "slug": "jornada-anual-horas",
        "titulo": "Horas de trabajo al año",
        "titulo_seo": "Calculadora de jornada anual: cuántas horas trabajo al año",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas horas trabajas al año según tu jornada semanal, los días de vacaciones y los festivos que caen en día laborable.",
        "palabras": ["jornada anual horas", "cuantas horas se trabaja al año", "horas anuales 40 horas semanales", "calcular jornada anual", "dias laborables al año", "computo anual de horas"],
        "intro": "Elige el año, tu jornada semanal y cuántos días trabajas a la semana, y resta tus vacaciones y festivos. Verás los días laborables y las horas de trabajo del año.",
        "campos": [
            {"id": "anio", "etiqueta": "Año", "valor": 2027, "min": 1900, "max": 2200, "paso": 1},
            {"id": "hs", "etiqueta": "Horas semanales", "valor": 40, "unidad": "horas", "min": 0, "max": 80, "paso": 0.5},
            {"id": "ds", "etiqueta": "Días de trabajo por semana", "tipo": "opciones", "valor": 5, "opciones": [(5, "5 días (de lunes a viernes)"), (6, "6 días (de lunes a sábado)")]},
            {"id": "vac", "etiqueta": "Días laborables de vacaciones", "valor": 22, "unidad": "días", "min": 0, "paso": 1, "ayuda": "30 días naturales equivalen a unos 22 días laborables de lunes a viernes."},
            {"id": "fest", "etiqueta": "Festivos que caen en día laborable", "valor": 14, "unidad": "días", "min": 0, "paso": 1, "ayuda": "En España hay hasta 14 festivos al año (nacionales, autonómicos y locales). Resta los que caen en tu día de descanso."},
        ],
        "calculo": r"""
var Y = Math.round(Number(v.anio)), hs = Number(v.hs), ds = Number(v.ds) || 5;
var vac = Number(v.vac) || 0, fe = Number(v.fest) || 0;
if (!(Y >= 1900 && Y <= 2200)) return "Escribe un año válido.";
if (!(hs > 0)) return "Escribe tus horas semanales.";
var lab = 0, d = new Date(Y, 0, 1);
while (d.getFullYear() === Y) {
  var w = d.getDay();
  if (w >= 1 && w <= ds) lab++;
  d.setDate(d.getDate() + 1);
}
var ef = lab - vac - fe;
if (ef <= 0) return "Las vacaciones y los festivos superan los días laborables del año.";
var hd = hs / ds;
return [
  ["Horas de trabajo al año", ef * hd, "horas"],
  ["Días de trabajo efectivo", ef, "dias"],
  ["Días laborables del año (sin restar nada)", lab, "dias"],
  ["Horas por día de trabajo", hd, "horas"],
  ["Media de horas al mes", ef * hd / 12, "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuentan los días laborables del año elegido (de lunes a viernes o de lunes a sábado), se restan las vacaciones y los festivos, y el resultado se multiplica por las horas de cada día:</p>
<code class="formula">horas al año = (días laborables − vacaciones − festivos) × (horas semanales ÷ días por semana)</code>
<h2>Ejemplo</h2>
<p>En 2027 hay 261 días de lunes a viernes. Con 22 días laborables de vacaciones y 14 festivos quedan 225 días de trabajo. Con 40 horas semanales (8 al día) salen <strong>1.800 horas al año</strong>, unas 150 al mes.</p>
<h2>Para qué sirve</h2>
<p>Muchos convenios fijan la jornada en horas anuales. Con este cálculo puedes comprobar si tu calendario cuadra con el convenio, calcular el precio real de tu hora (sueldo anual entre horas al año) o saber si estás haciendo horas de más.</p>
""",
        "faq": [
            ("¿Cuántas horas al año son 40 horas semanales?", "Depende del año y de tus vacaciones y festivos, pero suelen salir entre 1.750 y 1.800 horas de trabajo efectivo."),
            ("¿Cómo paso 30 días naturales de vacaciones a laborables?", "30 días naturales seguidos suelen incluir 22 días de lunes a viernes. Si los coges sueltos, cuenta solo los días que habrías trabajado."),
            ("¿Qué festivos tengo que restar?", "Solo los que caen en un día que normalmente trabajas. Si un festivo cae en domingo y no se traslada, no cuenta."),
        ],
        "relacionadas": ["horas-trabajadas-semana", "sueldo-por-hora", "plus-nocturnidad", "vacaciones-proporcionales"],
    },
    {
        "slug": "sueldo-por-dias-trabajados",
        "titulo": "Sueldo por días trabajados",
        "titulo_seo": "Calcular el sueldo proporcional de un mes incompleto",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobras en un mes en el que empiezas o terminas a mitad de mes, por mes de 30 días o por días naturales, y la paga extra generada.",
        "palabras": ["sueldo por dias trabajados", "sueldo proporcional mes", "cuanto cobro si empiezo a mitad de mes", "nomina mes incompleto", "salario dias trabajados", "parte proporcional sueldo"],
        "intro": "Escribe tu sueldo bruto mensual y los días que has trabajado ese mes. Elige si tu empresa calcula con meses de 30 días o con los días reales del mes.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo bruto mensual (sin pagas extra)", "valor": 1500, "unidad": "€", "min": 0, "paso": 10},
            {"id": "d", "etiqueta": "Días trabajados en el mes (naturales, contando fines de semana)", "valor": 18, "unidad": "días", "min": 0, "max": 31, "paso": 1},
            {"id": "met", "etiqueta": "Cómo se calcula el día", "tipo": "opciones", "valor": "c", "opciones": [("c", "Mes de 30 días (lo más habitual)"), ("n", "Días reales del mes")]},
            {"id": "dm", "etiqueta": "Días que tiene el mes", "tipo": "opciones", "valor": 31, "opciones": [(31, "31"), (30, "30"), (29, "29"), (28, "28")], "segun": {"met": {"c": None}}},
            {"id": "pe", "etiqueta": "Pagas extra al año", "valor": 2, "min": 0, "max": 4, "paso": 1, "ayuda": "Pon 0 si las tienes prorrateadas en el sueldo mensual."},
        ],
        "calculo": r"""
var S = Number(v.s), D = Number(v.d), base = v.met === "n" ? Number(v.dm) : 30, pe = Number(v.pe) || 0;
if (!(S > 0)) return "Escribe tu sueldo mensual.";
if (!(D >= 0) || D > 31) return "Escribe los días trabajados (de 0 a 31).";
if (D > base) D = base;
var dia = S / base, mes = dia * D;
var r = [
  ["Sueldo bruto de ese mes", mes, "eur"],
  ["Precio de cada día", dia, "eur"],
  ["Lo que no cobras por los días no trabajados", S - mes, "eur"],
];
if (pe > 0) r.push(["Paga extra generada por esos días", S * pe * D / 365, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El sueldo mensual se divide entre 30 (mes comercial) o entre los días reales del mes, y se multiplica por los días trabajados:</p>
<code class="formula">sueldo del mes = sueldo mensual ÷ 30 (o días del mes) × días trabajados</code>
<p>Con el mes de 30 días, un mes completo siempre vale lo mismo aunque tenga 28 o 31 días. Si trabajas el mes entero, cobras el sueldo completo.</p>
<h2>Ejemplo</h2>
<p>Con 1.500 € brutos al mes y 18 días trabajados, por mes de 30 días cobras 1.500 ÷ 30 × 18 = <strong>900 €</strong>. Por días reales en un mes de 31 días serían 870,97 €. Además generas unos 147,95 € de paga extra si tienes dos pagas de 1.500 € (1.500 × 2 × 18 ÷ 365).</p>
<h2>Ten en cuenta</h2>
<p>Son cantidades brutas: de ellas se descuentan las cotizaciones y la retención de IRPF. Los días se cuentan naturales, con fines de semana: si empiezas el día 14 de un mes de 31 días, trabajas 18 días.</p>
""",
        "faq": [
            ("¿Se cuentan los fines de semana?", "Sí. El sueldo mensual paga todos los días del mes, también los de descanso, así que se cuentan días naturales desde que empiezas hasta fin de mes (o desde el día 1 hasta tu último día)."),
            ("¿Por qué mi empresa divide entre 30?", "Es la costumbre más extendida en las nóminas: todos los meses se tratan como de 30 días para que el sueldo diario sea siempre el mismo."),
            ("¿Y la paga extra?", "Si no la tienes prorrateada, la generas día a día y la cobras en junio, en diciembre o en el finiquito."),
        ],
        "relacionadas": ["finiquito", "paga-extra", "sueldo-pagas", "sueldo-neto-espana"],
    },
    {
        "slug": "turnos-rotativos-horas",
        "titulo": "Horas con turnos rotativos",
        "titulo_seo": "Calculadora de turnos rotativos: horas, noches y libranzas al mes",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Escribe tu cuadrante de turnos rotativos y calcula cuántas mañanas, tardes, noches, días libres y horas te tocan en un mes.",
        "palabras": ["turnos rotativos calculadora", "cuadrante de turnos", "cuantas noches trabajo al mes", "horas turnos rotativos", "calendario turnos mañana tarde noche", "turnos 4x4"],
        "intro": "Escribe tu ciclo de turnos con letras (M mañana, T tarde, N noche, L libre), el día en que empieza el ciclo y el mes que quieres ver. Verás los turnos y las horas de ese mes.",
        "campos": [
            {"id": "pat", "etiqueta": "Ciclo de turnos (M, T, N, L)", "tipo": "texto", "valor": "M M T T N N L L L L", "ejemplo": "Por ejemplo: M M T T N N L L L L"},
            {"id": "ini", "etiqueta": "Día en que empieza el ciclo (primera letra)", "tipo": "fecha", "valor": "2026-01-01"},
            {"id": "mes", "etiqueta": "Cualquier día del mes que quieres calcular", "tipo": "fecha", "valor": "hoy"},
            {"id": "h", "etiqueta": "Horas de cada turno", "valor": 8, "unidad": "horas", "min": 0, "max": 24, "paso": 0.5},
        ],
        "calculo": r"""
var pat = String(v.pat || "").toUpperCase().replace(/[^MTNLD]/g, "").replace(/D/g, "L").split("");
if (!pat.length) return "Escribe el ciclo con las letras M, T, N y L.";
function f(s) { var p = String(s || "").split("-"); return p.length === 3 ? new Date(+p[0], p[1] - 1, +p[2]) : null; }
var a = f(v.ini), m = f(v.mes), H = Number(v.h) || 0;
if (!a || isNaN(a) || !m || isNaN(m)) return "Escribe las fechas.";
var y = m.getFullYear(), mo = m.getMonth(), n = new Date(y, mo + 1, 0).getDate(), c = {M: 0, T: 0, N: 0, L: 0};
var L = pat.length;
for (var d = 1; d <= n; d++) {
  var dd = Math.round((Date.UTC(y, mo, d) - Date.UTC(a.getFullYear(), a.getMonth(), a.getDate())) / 864e5);
  c[pat[((dd % L) + L) % L]]++;
}
var trab = c.M + c.T + c.N;
var nombres = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"];
return [
  ["Horas de trabajo en " + nombres[mo] + " de " + y, trab * H, "horas"],
  ["Días de trabajo", trab, "dias"],
  ["Mañanas", c.M, "int"],
  ["Tardes", c.T, "int"],
  ["Noches", c.N, "int"],
  ["Días libres", c.L, "dias"],
  ["Horas de noche", c.N * H, "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ciclo se repite sin parar desde el día en que empieza. Para cada día del mes elegido se cuentan los días transcurridos desde el inicio del ciclo y se mira qué letra le toca:</p>
<code class="formula">turno del día = letra número (días desde el inicio del ciclo mod longitud del ciclo)</code>
<p>Después se cuentan las mañanas, tardes, noches y libranzas, y las horas son los días de trabajo por las horas de cada turno.</p>
<h2>Ejemplo</h2>
<p>Con el ciclo M M T T N N L L L L (10 días) empezando el 1 de enero de 2026, en febrero de 2026 tocan 5 mañanas, 6 tardes, 6 noches y 11 días libres: 17 días de trabajo y <strong>136 horas</strong> con turnos de 8 horas, 48 de ellas de noche.</p>
<h2>Para qué sirve</h2>
<p>Te ayuda a planificar el mes, a comprobar la nómina (plus de nocturnidad, de turnicidad o de festivos) y a saber cuántas horas haces de media frente a la jornada anual de tu convenio.</p>
""",
        "faq": [
            ("¿Cómo escribo un turno 4x4?", "Si trabajas 4 días y libras 4, escribe por ejemplo «M M M M L L L L». Para turnos de 12 horas pon 12 en las horas de cada turno."),
            ("¿Puedo usar D para descanso?", "Sí: la D se cuenta igual que la L, como día libre."),
            ("¿Qué fecha pongo como inicio del ciclo?", "Cualquier día en el que sepas seguro qué turno te tocaba: ese día corresponde a la primera letra del ciclo."),
        ],
        "relacionadas": ["plus-nocturnidad", "jornada-anual-horas", "horas-trabajadas-semana", "horas-extra"],
    },
    {
        "slug": "coste-ir-a-trabajar",
        "titulo": "Cuánto me cuesta ir a trabajar",
        "titulo_seo": "Calculadora del coste de ir a trabajar: coche, transporte público o bici",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto te cuesta al año ir a trabajar en coche, en transporte público o en bici, y cuánto ahorrarías cambiando.",
        "palabras": ["coste ir a trabajar en coche", "cuanto gasto en ir al trabajo", "coche o transporte publico trabajo", "gasto desplazamiento trabajo", "ir en bici al trabajo ahorro", "coste trayecto trabajo al año"],
        "intro": "Escribe la distancia hasta el trabajo, los días que vas y los gastos de cada opción. Verás el coste anual en coche, en transporte público y en bici.",
        "campos": [
            {"id": "km", "etiqueta": "Distancia hasta el trabajo (solo ida)", "valor": 15, "unidad": "km", "min": 0, "paso": 0.5},
            {"id": "ds", "etiqueta": "Días que vas a la semana", "valor": 5, "unidad": "días", "min": 0, "max": 7, "paso": 1},
            {"id": "sem", "etiqueta": "Semanas de trabajo al año", "valor": 46, "unidad": "semanas", "min": 0, "max": 52, "paso": 1},
            {"id": "con", "etiqueta": "Coche: consumo", "valor": 6, "unidad": "L/100 km", "min": 0, "paso": 0.1},
            {"id": "pl", "etiqueta": "Coche: precio del combustible", "valor": 1.55, "unidad": "€/L", "min": 0, "paso": 0.01},
            {"id": "mant", "etiqueta": "Coche: mantenimiento y desgaste por km", "valor": 0.06, "unidad": "€/km", "min": 0, "paso": 0.01, "ayuda": "Neumáticos, aceite, revisiones y averías repartidos por kilómetro. Entre 0,04 y 0,08 € es habitual."},
            {"id": "ap", "etiqueta": "Coche: aparcamiento y peajes al día", "valor": 0, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "ab", "etiqueta": "Transporte público: abono mensual", "valor": 40, "unidad": "€", "min": 0, "paso": 1},
            {"id": "mab", "etiqueta": "Transporte público: meses de abono al año", "valor": 11, "unidad": "meses", "min": 0, "max": 12, "paso": 1},
            {"id": "bici", "etiqueta": "Bici: gasto anual (mantenimiento, recambios)", "valor": 100, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var km = Number(v.km) || 0, dias = (Number(v.ds) || 0) * (Number(v.sem) || 0);
if (!(km > 0) || !(dias > 0)) return "Escribe la distancia y los días que vas a trabajar.";
var kmA = km * 2 * dias;
var coche = kmA * (Number(v.con) || 0) / 100 * (Number(v.pl) || 0) + kmA * (Number(v.mant) || 0) + dias * (Number(v.ap) || 0);
var tp = (Number(v.ab) || 0) * (Number(v.mab) || 0), bici = Number(v.bici) || 0;
var op = [["Coche", coche], ["Transporte público", tp], ["Bici", bici]].sort(function (x, y) { return x[1] - y[1]; });
return [
  ["Opción más barata", op[0][0], "texto"],
  ["Coche: coste al año", coche, "eur0"],
  ["Coche: coste por día de trabajo", coche / dias, "eur"],
  ["Transporte público: coste al año", tp, "eur0"],
  ["Bici: coste al año", bici, "eur0"],
  ["Ahorro al año pasando del coche al transporte público", coche - tp, "eur0"],
  ["Kilómetros al año", kmA, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calculan los kilómetros del año (ida y vuelta por los días que vas). En coche se suman el combustible, el desgaste por kilómetro y el aparcamiento o los peajes:</p>
<code class="formula">coche = km al año × consumo ÷ 100 × precio del litro + km al año × desgaste + días × aparcamiento</code>
<p>El transporte público es el abono por los meses que lo usas, y la bici, su gasto anual.</p>
<h2>Ejemplo</h2>
<p>A 15 km del trabajo, 5 días por semana y 46 semanas, haces 6.900 km al año. En un coche que gasta 6 L/100 km con gasolina a 1,55 €/L, el combustible cuesta 641,70 € y el desgaste a 0,06 €/km, 414 €: <strong>1.056 € al año</strong>, unos 4,59 € por día. Con un abono de 40 € durante 11 meses gastas 440 €, y te ahorras 616 € al año.</p>
<h2>Lo que no está en el cálculo</h2>
<p>No se incluyen el seguro, los impuestos ni la depreciación del coche, porque los pagas aunque no lo uses para ir a trabajar. Si dejarías de tener coche al no necesitarlo, el ahorro real sería mucho mayor. Tampoco se cuenta el tiempo de cada trayecto.</p>
""",
        "faq": [
            ("¿Debo contar el seguro del coche?", "Solo si te quitarías el coche al dejar de usarlo para ir a trabajar. Para eso usa la calculadora del coste de un coche al año."),
            ("¿Cuánto es el desgaste por kilómetro?", "Depende del coche, pero entre neumáticos, aceite, revisiones y averías suele estar entre 4 y 8 céntimos por kilómetro."),
            ("¿Y si combino coche y transporte?", "Pon en los días a la semana solo los días que vas en coche y calcula aparte el abono o los billetes del resto."),
        ],
        "relacionadas": ["coste-coche-al-ano", "consumo-combustible", "comparar-ofertas-trabajo", "coste-por-kilometro-coche"],
    },
    {
        "slug": "subida-salarial-revision-ipc",
        "titulo": "Subida salarial con revisión por IPC",
        "titulo_seo": "Calculadora de la cláusula de revisión salarial por IPC y atrasos",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la subida de sueldo con cláusula de revisión por IPC de tu convenio: subida pactada, revisión, tope y atrasos que te deben.",
        "palabras": ["clausula revision salarial ipc", "revision salarial convenio", "atrasos revision ipc", "subida salarial ipc real", "calcular atrasos convenio", "clausula de garantia salarial"],
        "intro": "Escribe tu sueldo, la subida pactada en el convenio, el IPC real del año y el tope de la revisión. Verás si te toca revisión, tu nuevo sueldo y los atrasos.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo bruto anual antes de la subida", "valor": 25000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "p", "etiqueta": "Subida pactada en el convenio", "valor": 2, "unidad": "%", "min": 0, "paso": 0.1},
            {"id": "ipc", "etiqueta": "IPC real del año", "valor": 3, "unidad": "%", "paso": 0.1, "ayuda": "El dato que diga tu convenio, normalmente el IPC general de diciembre sobre diciembre que publica el INE."},
            {"id": "tope", "etiqueta": "Tope de la revisión (0 = sin tope)", "valor": 0, "unidad": "%", "min": 0, "paso": 0.1, "ayuda": "Muchos convenios solo revisan hasta un máximo, por ejemplo hasta un 1 % adicional."},
            {"id": "atr", "etiqueta": "¿La revisión se paga con efecto desde enero (atrasos)?", "tipo": "opciones", "valor": "si", "opciones": [("si", "Sí, con atrasos"), ("no", "No, solo hacia delante")]},
        ],
        "calculo": r"""
var S = Number(v.s), p = Number(v.p) || 0, ipc = Number(v.ipc) || 0, tope = Number(v.tope) || 0;
if (!(S > 0)) return "Escribe tu sueldo.";
var rev = Math.max(0, ipc - p);
if (tope > 0) rev = Math.min(rev, tope);
var s1 = S * (1 + p / 100), s2 = S * (1 + (p + rev) / 100);
return [
  ["Revisión adicional que te toca", rev, "pct"],
  ["Sueldo con la subida pactada", s1, "eur"],
  ["Sueldo revisado", s2, "eur"],
  ["Subida total", p + rev, "pct"],
  ["Atrasos que te deben del año", v.atr === "si" ? s2 - s1 : 0, "eur"],
  ["Pérdida de poder adquisitivo que queda", Math.max(0, ipc - p - rev), "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Si el IPC real del año supera la subida pactada, la cláusula de revisión paga la diferencia, sin pasar del tope si lo hay:</p>
<code class="formula">revisión = mínimo(IPC real − subida pactada, tope) · sueldo revisado = sueldo × (1 + subida pactada + revisión)</code>
<p>Si la revisión tiene efecto desde el 1 de enero, la empresa te debe la diferencia de todo el año: son los atrasos, que se suelen pagar en una sola vez.</p>
<h2>Ejemplo</h2>
<p>Con 25.000 € brutos, una subida pactada del 2 % y un IPC real del 3 %, sin tope, te toca una revisión del 1 %. Pasas de 25.500 € a <strong>25.750 €</strong> y te deben 250 € de atrasos. Con un tope del 0,5 %, la revisión sería del 0,5 %, cobrarías 25.625 € y seguirías perdiendo un 0,5 % de poder adquisitivo.</p>
<h2>Ten en cuenta</h2>
<p>Cada convenio redacta la cláusula a su manera: qué IPC se usa (general, de diciembre o la media anual), si la revisión se consolida para las tablas del año siguiente o si se paga solo una vez. Consulta el texto de tu convenio. El dato oficial del IPC lo publica el INE.</p>
""",
        "faq": [
            ("¿Qué es la cláusula de revisión salarial?", "Una cláusula del convenio que garantiza que, si la inflación supera la subida pactada, se compensa total o parcialmente la diferencia."),
            ("¿Qué pasa si el IPC es menor que la subida?", "No hay revisión: te quedas con la subida pactada y ganas poder adquisitivo. En casi ningún convenio se devuelve dinero."),
            ("¿Los atrasos tributan?", "Sí. Son salario y llevan su retención de IRPF y sus cotizaciones. Si se cobran en un año distinto al que corresponden, se declaran como atrasos en la renta de aquel año."),
        ],
        "relacionadas": ["subida-salarial", "perdida-poder-adquisitivo", "sueldo-neto-espana", "comparar-ofertas-trabajo"],
    },
    {
        "slug": "salario-minimo-por-horas",
        "titulo": "Salario mínimo por horas, día y mes",
        "titulo_seo": "Salario mínimo 2026 y 2027 por hora, por día y al mes (también a media jornada)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el salario mínimo interprofesional (SMI) de 2026 o 2027 que te corresponde por mes, por día y por hora según tus horas semanales.",
        "palabras": ["salario minimo por horas", "smi 2027", "smi 2026", "salario minimo media jornada", "cuanto es el salario minimo por hora", "smi jornada parcial"],
        "intro": "Elige el año y escribe tus horas semanales. Verás el salario mínimo que te corresponde al mes (en 14 o en 12 pagas), al año, por día y una aproximación por hora.",
        "campos": [
            {"id": "a", "etiqueta": "Año", "tipo": "opciones", "valor": 2027, "opciones": [(2027, "2027 (Real Decreto 1013/2026)"), (2026, "2026 (Real Decreto 126/2026)")]},
            {"id": "h", "etiqueta": "Horas semanales de tu contrato", "valor": 40, "unidad": "horas", "min": 0, "max": 40, "paso": 0.5, "ayuda": "La jornada completa son 40 horas. Si tu convenio fija una jornada completa menor, el mínimo se calcula sobre esa jornada."},
            {"id": "jc", "etiqueta": "Jornada completa de tu convenio", "valor": 40, "unidad": "horas", "min": 1, "max": 40, "paso": 0.5},
        ],
        "calculo": r"""
var t = Number(v.a) === 2026 ? {dia: 40.70, mes: 1221, an: 17094} : {dia: 42.87, mes: 1286, an: 18004};
var h = Number(v.h), jc = Number(v.jc);
if (!(h > 0)) return "Escribe tus horas semanales.";
if (!(jc > 0)) return "Escribe la jornada completa.";
if (h > jc) return "Las horas de tu contrato no pueden superar la jornada completa.";
var p = h / jc, an = t.an * p;
return [
  ["Salario mínimo al mes (14 pagas)", t.mes * p, "eur"],
  ["Salario mínimo al mes (12 pagas, extras prorrateadas)", an / 12, "eur"],
  ["Salario mínimo al año", an, "eur"],
  ["Salario mínimo por día", t.dia * p, "eur"],
  ["Por hora pagada, aproximado (incluye vacaciones y pagas)", an / (h * 365 / 7), "eur"],
  ["Proporción de jornada", p * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El salario mínimo interprofesional se fija para la jornada completa. Si trabajas menos horas, cobras la parte proporcional:</p>
<code class="formula">SMI que te corresponde = SMI de jornada completa × horas de tu contrato ÷ horas de la jornada completa</code>
<h2>Cuantías oficiales</h2>
<ul>
<li><strong>2027</strong> (Real Decreto 1013/2026, BOE del 19 de noviembre de 2026, en vigor del 1 de enero al 31 de diciembre de 2027): 42,87 €/día o 1.286 €/mes, con un mínimo de 18.004 € al año.</li>
<li><strong>2026</strong> (Real Decreto 126/2026, BOE): 40,70 €/día o 1.221 €/mes, con un mínimo de 17.094 € al año.</li>
</ul>
<p>El salario mensual se cobra en 14 pagas (12 meses y 2 pagas extra). La ley no fija un SMI por hora para el trabajo general: la cifra por hora de esta calculadora es una aproximación que reparte el salario anual entre todas las horas pagadas del año, vacaciones incluidas. Solo las empleadas y empleados de hogar que trabajan por horas tienen un precio por hora oficial.</p>
<h2>Ejemplo</h2>
<p>En 2027, con un contrato de 20 horas semanales sobre 40, te corresponden como mínimo <strong>643 € al mes en 14 pagas</strong>, 9.002 € al año y 21,44 € por día.</p>
""",
        "faq": [
            ("¿El SMI es bruto o neto?", "Es bruto: de él se descuentan las cotizaciones a la Seguridad Social. Con el SMI no se suele pagar IRPF."),
            ("¿Cuánto es el SMI en 12 pagas?", "En 2027, 18.004 € ÷ 12 = 1.500,33 € al mes con las pagas extra prorrateadas. En 2026 eran 1.424,50 €."),
            ("¿Y el precio por hora de una empleada de hogar?", "Para empleadas de hogar por horas en régimen externo, el mínimo es de 10,06 € por hora trabajada en 2027 (9,55 € en 2026). Usa la calculadora del precio por hora de una empleada del hogar."),
        ],
        "relacionadas": ["precio-hora-empleada-hogar", "sueldo-por-hora", "sueldo-neto-espana", "sueldo-pagas"],
    },
    {
        "slug": "precio-hora-empleada-hogar",
        "titulo": "Precio por hora de una empleada del hogar",
        "titulo_seo": "Sueldo mínimo de una empleada del hogar por horas en 2026 y 2027",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el sueldo mínimo de una empleada o empleado del hogar por horas según las horas a la semana, con el precio por hora oficial de 2026 y 2027.",
        "palabras": ["precio hora empleada hogar 2027", "salario minimo empleada de hogar por horas", "cuanto pagar a una asistenta por hora", "sueldo empleada hogar", "empleada hogar 10,06 euros hora", "precio hora limpieza casa"],
        "intro": "Elige el año y escribe las horas a la semana y el precio por hora que pagas. Verás el mínimo legal, lo que pagas al mes y si estás por encima del salario mínimo.",
        "campos": [
            {"id": "a", "etiqueta": "Año", "tipo": "opciones", "valor": 2027, "opciones": [(2027, "2027"), (2026, "2026")]},
            {"id": "h", "etiqueta": "Horas de trabajo a la semana", "valor": 6, "unidad": "horas", "min": 0, "max": 60, "paso": 0.5},
            {"id": "p", "etiqueta": "Precio por hora que pagas (0 = el mínimo)", "valor": 0, "unidad": "€", "min": 0, "paso": 0.1},
        ],
        "calculo": r"""
var min = Number(v.a) === 2026 ? 9.55 : 10.06, h = Number(v.h), p = Number(v.p) || 0;
if (!(h > 0)) return "Escribe las horas a la semana.";
var pr = p > 0 ? p : min, sem = h * pr, mes = sem * 52 / 12;
var r = [
  ["Precio mínimo por hora (" + v.a + ")", min, "eur"],
  ["Lo que pagas a la semana", sem, "eur"],
  ["Lo que pagas al mes (media)", mes, "eur"],
  ["Lo que pagas al año", sem * 52, "eur"],
];
if (p > 0) r.unshift(["¿Cumple el mínimo?", p >= min ? "Sí, pagas " + (p - min).toFixed(2).replace(".", ",") + " € por hora por encima" : "No: faltan " + (min - p).toFixed(2).replace(".", ",") + " € por hora", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para las empleadas y empleados de hogar que trabajan por horas en régimen externo, el salario mínimo se fija por hora efectivamente trabajada. Ese precio ya incluye la parte proporcional del descanso semanal, las vacaciones y las pagas extra:</p>
<code class="formula">sueldo al mes = horas a la semana × precio por hora × 52 ÷ 12</code>
<h2>Cuantías oficiales</h2>
<ul>
<li><strong>2027</strong>: 10,06 € por hora trabajada (artículo 4.2 del Real Decreto 1013/2026, BOE del 19 de noviembre de 2026).</li>
<li><strong>2026</strong>: 9,55 € por hora trabajada (artículo 4.2 del Real Decreto 126/2026, BOE).</li>
</ul>
<h2>Ejemplo</h2>
<p>Con 6 horas a la semana en 2027, el mínimo es de 60,36 € a la semana, unos <strong>261,56 € al mes</strong> y 3.138,72 € al año.</p>
<h2>Ten en cuenta</h2>
<p>Además del sueldo, quien contrata tiene que dar de alta a la persona en la Seguridad Social (Sistema Especial para Empleados de Hogar) y pagar las cotizaciones, que no están en este cálculo. Si la empleada trabaja a jornada completa o es interna, se aplica el salario mínimo mensual, no el precio por hora.</p>
""",
        "faq": [
            ("¿El precio por hora incluye vacaciones y pagas extra?", "Sí. El precio mínimo por hora del real decreto ya incluye la parte proporcional del descanso semanal, las vacaciones y las dos pagas extra."),
            ("¿Tengo que darla de alta si solo trabaja unas horas?", "Sí. Desde 2012 el alta corresponde siempre a quien la contrata, aunque trabaje pocas horas a la semana."),
            ("¿Qué pasa si una semana trabaja más horas?", "Se pagan las horas reales trabajadas a su precio. Si acordáis un sueldo mensual fijo, no puede quedar por debajo del mínimo por las horas trabajadas."),
        ],
        "relacionadas": ["salario-minimo-por-horas", "sueldo-por-hora", "coste-empleado", "horas-trabajadas-semana"],
    },
    {
        "slug": "horas-extra-compensadas-descanso",
        "titulo": "Horas extra compensadas con descanso",
        "titulo_seo": "Horas extra compensadas con descanso: días libres que me corresponden",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas horas y días libres te corresponden por tus horas extra y hasta qué fecha tienes que disfrutarlos según el Estatuto de los Trabajadores.",
        "palabras": ["horas extra compensadas con descanso", "compensar horas extra con dias libres", "cuantos dias libres por horas extra", "horas extra descanso 4 meses", "horas extraordinarias compensacion", "bolsa de horas extra"],
        "intro": "Escribe las horas extra que has hecho, cuántas horas de descanso da tu convenio por cada una, la duración de tu jornada y la fecha en que las hiciste. Verás los días libres y la fecha límite.",
        "campos": [
            {"id": "he", "etiqueta": "Horas extra realizadas", "valor": 12, "unidad": "horas", "min": 0, "paso": 0.5},
            {"id": "eq", "etiqueta": "Horas de descanso por cada hora extra", "valor": 1, "unidad": "horas", "min": 0, "paso": 0.25, "ayuda": "Lo fija tu convenio o el contrato. Si no dice nada, se suele compensar hora por hora; algunos convenios dan 1,25 o 1,5 horas de descanso por cada hora extra."},
            {"id": "jd", "etiqueta": "Horas de tu jornada diaria", "valor": 8, "unidad": "horas", "min": 0.5, "max": 24, "paso": 0.5},
            {"id": "f", "etiqueta": "Fecha en que hiciste las horas extra", "tipo": "fecha", "valor": "hoy"},
            {"id": "pag", "etiqueta": "Horas extra pagadas (no compensadas) este año", "valor": 0, "unidad": "horas", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var he = Number(v.he) || 0, eq = Number(v.eq) || 0, jd = Number(v.jd), pag = Number(v.pag) || 0;
if (!(he > 0)) return "Escribe las horas extra.";
if (!(jd > 0)) return "Escribe tu jornada diaria.";
var p = String(v.f || "").split("-");
if (p.length !== 3) return "Escribe la fecha.";
var d = new Date(+p[0], p[1] - 1, +p[2]);
if (isNaN(d)) return "Escribe la fecha.";
var lim = new Date(d.getFullYear(), d.getMonth() + 4, d.getDate());
if (lim.getDate() !== d.getDate()) lim = new Date(d.getFullYear(), d.getMonth() + 5, 0);
var desc = he * eq;
var fl = ("0" + lim.getDate()).slice(-2) + "/" + ("0" + (lim.getMonth() + 1)).slice(-2) + "/" + lim.getFullYear();
return [
  ["Horas de descanso que te corresponden", desc, "horas"],
  ["Días libres completos", Math.floor(desc / jd + 1e-9), "dias"],
  ["Horas sueltas que sobran", desc - Math.floor(desc / jd + 1e-9) * jd, "horas"],
  ["Fecha límite para disfrutarlas (4 meses, si no hay pacto)", fl, "texto"],
  ["Horas extra pagadas que te quedan hasta el límite de 80 al año", Math.max(0, 80 - pag), "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada hora extra se convierte en horas de descanso según la equivalencia de tu convenio, y esas horas se pasan a días dividiendo entre tu jornada diaria:</p>
<code class="formula">horas de descanso = horas extra × equivalencia · días libres = horas de descanso ÷ horas de tu jornada</code>
<h2>Qué dice la ley</h2>
<p>Según el artículo 35 del Estatuto de los Trabajadores (texto vigente en diciembre de 2026, BOE), el convenio o el contrato decide si las horas extra se pagan o se compensan con tiempo de descanso retribuido. Si no hay pacto, se entiende que se compensan con descanso dentro de los <strong>cuatro meses siguientes</strong> a hacerlas. Además, no se pueden hacer más de 80 horas extra al año, pero no cuentan para ese límite las compensadas con descanso dentro de esos cuatro meses.</p>
<h2>Ejemplo</h2>
<p>Si haces 12 horas extra y tu convenio da 1 hora de descanso por cada una, con jornadas de 8 horas te corresponden 12 horas: <strong>1 día libre y 4 horas sueltas</strong>. Si las hiciste el 15 de enero, tendrías que disfrutarlas como tarde el 15 de mayo (si no hay otro pacto).</p>
""",
        "faq": [
            ("¿Cuántas horas de descanso da cada hora extra?", "Las que diga el convenio o el contrato. El artículo 35 habla de «tiempos equivalentes de descanso retribuido»; muchos convenios fijan una hora por hora y otros mejoran esa equivalencia."),
            ("¿Las horas compensadas cuentan para el límite de 80?", "No, si se compensan con descanso dentro de los cuatro meses siguientes. Las horas extra pagadas sí cuentan."),
            ("¿Quién decide cuándo libro?", "Normalmente se acuerda entre empresa y trabajador, salvo que el convenio fije otra cosa. Conviene dejarlo por escrito."),
        ],
        "relacionadas": ["horas-extra", "jornada-anual-horas", "horas-trabajadas-semana", "turnos-rotativos-horas"],
    },
    {
        "slug": "dietas-kilometraje-exentas",
        "titulo": "Dietas y kilometraje exentos de IRPF",
        "titulo_seo": "Calculadora de dietas y kilometraje exentos de IRPF: 0,26 €/km y manutención",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula qué parte de las dietas y del kilometraje que te paga la empresa está exenta de IRPF y qué parte tributa, con los límites oficiales.",
        "palabras": ["dietas exentas irpf", "kilometraje exento 0,26", "dieta manutencion exenta", "cuanto se paga el kilometraje", "dietas con pernocta sin pernocta", "dietas tributan irpf"],
        "intro": "Elige si el viaje es en España o en el extranjero y si duermes fuera, y escribe los días, la dieta diaria, los kilómetros y lo que te pagan por kilómetro. Verás la parte exenta y la que tributa.",
        "campos": [
            {"id": "lug", "etiqueta": "Destino", "tipo": "opciones", "valor": "es", "opciones": [("es", "España"), ("ex", "Extranjero")]},
            {"id": "per", "etiqueta": "¿Duermes fuera (pernocta en otro municipio)?", "tipo": "opciones", "valor": "no", "opciones": [("no", "No, vuelvo a dormir a casa"), ("si", "Sí, duermo fuera")]},
            {"id": "d", "etiqueta": "Días de desplazamiento", "valor": 10, "unidad": "días", "min": 0, "paso": 1},
            {"id": "dm", "etiqueta": "Dieta de manutención que te pagan al día", "valor": 30, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "km", "etiqueta": "Kilómetros recorridos con tu vehículo", "valor": 500, "unidad": "km", "min": 0, "paso": 1},
            {"id": "pk", "etiqueta": "Lo que te pagan por kilómetro", "valor": 0.30, "unidad": "€/km", "min": 0, "paso": 0.01},
        ],
        "calculo": r"""
var lim = v.lug === "ex" ? (v.per === "si" ? 91.35 : 48.08) : (v.per === "si" ? 53.34 : 26.67);
var d = Number(v.d) || 0, dm = Number(v.dm) || 0, km = Number(v.km) || 0, pk = Number(v.pk) || 0;
if (!(d > 0) && !(km > 0)) return "Escribe los días o los kilómetros.";
var manT = d * dm, manE = d * Math.min(dm, lim), kmT = km * pk, kmE = km * Math.min(pk, 0.26);
return [
  ["Total exento de IRPF", manE + kmE, "eur"],
  ["Total que tributa como sueldo", (manT - manE) + (kmT - kmE), "eur"],
  ["Límite diario exento de manutención", lim, "eur"],
  ["Manutención: exenta", manE, "eur"],
  ["Manutención: tributa", manT - manE, "eur"],
  ["Kilometraje: exento (0,26 €/km)", kmE, "eur"],
  ["Kilometraje: tributa", kmT - kmE, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo que la empresa te paga por dietas y kilometraje está exento de IRPF hasta unos límites. Lo que pasa de esos límites tributa como sueldo:</p>
<code class="formula">exento = días × mínimo(dieta diaria, límite) + km × mínimo(precio por km, 0,26 €)</code>
<h2>Límites oficiales</h2>
<p>Según el artículo 9 del Reglamento del IRPF (Real Decreto 439/2007) y la Orden HFP/792/2023, que recoge la Agencia Tributaria y siguen vigentes en diciembre de 2026:</p>
<ul>
<li><strong>Manutención sin dormir fuera:</strong> 26,67 € al día en España y 48,08 € en el extranjero.</li>
<li><strong>Manutención durmiendo fuera:</strong> 53,34 € al día en España y 91,35 € en el extranjero.</li>
<li><strong>Alojamiento:</strong> exento lo que se justifique con factura.</li>
<li><strong>Vehículo propio:</strong> 0,26 € por kilómetro, más los peajes y el aparcamiento justificados.</li>
</ul>
<h2>Ejemplo</h2>
<p>Con 10 días en España sin dormir fuera y una dieta de 30 € al día, están exentos 266,70 € y tributan 33,30 €. Si haces 500 km y te pagan 0,30 €/km, están exentos 130 € y tributan 20 €. En total, <strong>396,70 € exentos</strong> y 53,30 € que tributan.</p>
<h2>Ten en cuenta</h2>
<p>Para que haya exención, el desplazamiento tiene que ser a un municipio distinto del de tu trabajo habitual y de tu casa, y la empresa debe poder acreditar el día, el lugar y el motivo. Los desplazamientos de más de nueve meses seguidos en el mismo municipio no se consideran dietas exentas.</p>
""",
        "faq": [
            ("¿La empresa está obligada a pagar 0,26 €/km?", "No. 0,26 € es el límite exento de IRPF, no un mínimo obligatorio. Lo que pagues depende del convenio o del acuerdo con la empresa."),
            ("¿Las dietas de comida dentro de mi ciudad están exentas?", "No. Las dietas solo están exentas por desplazamientos a un municipio distinto al de tu centro de trabajo habitual y al de tu residencia."),
            ("¿Qué pasa con la parte que supera el límite?", "Se suma a tu sueldo en la nómina y lleva su retención de IRPF y sus cotizaciones."),
        ],
        "relacionadas": ["coste-ir-a-trabajar", "sueldo-neto-espana", "coste-viaje-coche", "comparar-ofertas-trabajo"],
    },
    {
        "slug": "baja-accidente-laboral",
        "titulo": "Baja por accidente laboral",
        "titulo_seo": "Cuánto cobro de baja por accidente de trabajo: 75 % desde el día siguiente",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobras de baja por accidente de trabajo o enfermedad profesional según tu base de cotización, las horas extra y los días de baja.",
        "palabras": ["baja por accidente laboral cuanto cobro", "baja accidente de trabajo 75%", "incapacidad temporal accidente trabajo", "calcular baja accidente laboral", "base reguladora accidente de trabajo", "baja enfermedad profesional"],
        "intro": "Escribe tu base de cotización por contingencias profesionales del mes anterior (sale en la nómina), las horas extra del año pasado y los días de baja. Verás lo que cobras de prestación.",
        "campos": [
            {"id": "b", "etiqueta": "Base de cotización por contingencias profesionales del mes anterior", "valor": 2000, "unidad": "€", "min": 0, "paso": 10, "ayuda": "Aparece en tu nómina como «base de accidentes de trabajo y enfermedades profesionales» o «base AT y EP»."},
            {"id": "hx", "etiqueta": "Horas extra cobradas en ese mes (incluidas en la base)", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
            {"id": "hxa", "etiqueta": "Horas extra cobradas el año natural anterior", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
            {"id": "div", "etiqueta": "Cómo cobras el sueldo", "tipo": "opciones", "valor": 30, "opciones": [(30, "Sueldo mensual (se divide entre 30)"), (31, "Por días, mes de 31 días"), (28, "Por días, mes de 28 días"), (29, "Por días, mes de 29 días")]},
            {"id": "d", "etiqueta": "Días de baja", "valor": 20, "unidad": "días", "min": 1, "paso": 1},
            {"id": "comp", "etiqueta": "Complemento de la empresa hasta este % (0 = sin complemento)", "valor": 0, "unidad": "%", "min": 0, "max": 100, "paso": 5, "ayuda": "Muchos convenios obligan a la empresa a completar la prestación hasta el 100 % del sueldo en las bajas por accidente de trabajo."},
        ],
        "calculo": r"""
var b = Number(v.b) || 0, hx = Number(v.hx) || 0, hxa = Number(v.hxa) || 0, div = Number(v.div) || 30, d = Math.round(Number(v.d) || 0), c = Number(v.comp) || 0;
if (!(b > 0)) return "Escribe tu base de cotización.";
if (hx > b) return "Las horas extra no pueden superar la base.";
if (!(d > 0)) return "Escribe los días de baja.";
var br = (b - hx) / div + hxa / 365, pd = br * 0.75, dp = d - 1;
var r = [
  ["Prestación total (desde el día siguiente a la baja)", pd * dp, "eur"],
  ["Base reguladora diaria", br, "eur"],
  ["Prestación por día (75 %)", pd, "eur"],
  ["Días con prestación", dp, "dias"],
];
if (c > 75) r.push(["Con el complemento de la empresa hasta el " + c + " %", br * c / 100 * dp, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una baja por accidente de trabajo o enfermedad profesional, la Seguridad Social paga el <strong>75 % de la base reguladora desde el día siguiente a la baja</strong>. El día del accidente lo paga la empresa como un día de trabajo normal. La base reguladora diaria se calcula así:</p>
<code class="formula">base reguladora = (base por contingencias profesionales del mes anterior − horas extra de ese mes) ÷ 30 + horas extra del año anterior ÷ 365</code>
<p>Si cobras por días, en lugar de 30 se divide entre los días que tenía el mes anterior.</p>
<h2>Fuente</h2>
<p>Seguridad Social, «Prestación de Incapacidad Temporal» (consultada en diciembre de 2026): en accidente de trabajo y enfermedad profesional, el 75 % de la base reguladora desde el día siguiente al de la baja. La baja dura como máximo 365 días, prorrogables 180 más si se prevé la curación.</p>
<h2>Ejemplo</h2>
<p>Con una base de 2.000 € sin horas extra y sueldo mensual, la base reguladora es de 66,67 € al día y la prestación, de 50 € al día. En una baja de 20 días cobras <strong>950 €</strong> de prestación por 19 días, además del sueldo del día del accidente. Si tu convenio te complementa hasta el 100 %, cobrarías 1.266,67 € por esos 19 días.</p>
""",
        "faq": [
            ("¿Desde qué día se cobra la baja por accidente de trabajo?", "Desde el día siguiente a la baja. El día del accidente la empresa te paga el salario completo."),
            ("¿Necesito un mínimo de cotización?", "No. Al contrario que en la enfermedad común, en el accidente de trabajo no se exige un periodo mínimo cotizado."),
            ("¿Quién me paga la baja?", "Normalmente la empresa te la adelanta en la nómina (pago delegado) y luego la descuenta de sus cotizaciones. La prestación la cubre la mutua o el INSS."),
        ],
        "relacionadas": ["baja-por-enfermedad", "sueldo-neto-espana", "paro-prestacion", "sueldo-por-dias-trabajados"],
    },
    {
        "slug": "retribucion-flexible-ahorro",
        "titulo": "Ahorro con retribución flexible",
        "titulo_seo": "Calculadora de retribución flexible: cuánto ahorro en IRPF con tickets, transporte y seguro médico",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto IRPF te ahorras al año pidiendo parte del sueldo en tickets restaurante, tarjeta transporte, seguro médico o guardería, con los límites exentos.",
        "palabras": ["retribucion flexible ahorro", "cuanto ahorro con tickets restaurante", "tarjeta transporte exenta 1500", "seguro medico empresa exento 500", "retribucion en especie exenta", "plan de retribucion flexible calculadora"],
        "intro": "Escribe tu sueldo bruto, tu tipo marginal de IRPF y lo que quieres cobrar en cada producto. Verás qué parte está exenta y cuánto IRPF te ahorras al año.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo bruto anual", "valor": 30000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "t", "etiqueta": "Tu tipo marginal de IRPF", "valor": 30, "unidad": "%", "min": 0, "max": 60, "paso": 0.5, "ayuda": "El porcentaje del último tramo de tu sueldo. Entre 20.200 € y 35.200 € de base liquidable suele estar en torno al 30 %, según la comunidad."},
            {"id": "cd", "etiqueta": "Comida: importe al día", "valor": 11, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "cn", "etiqueta": "Comida: días laborables al año", "valor": 220, "unidad": "días", "min": 0, "max": 366, "paso": 1},
            {"id": "tm", "etiqueta": "Transporte público: importe al mes", "valor": 50, "unidad": "€", "min": 0, "paso": 1},
            {"id": "tn", "etiqueta": "Transporte público: meses al año", "valor": 11, "unidad": "meses", "min": 0, "max": 12, "paso": 1},
            {"id": "sp", "etiqueta": "Seguro médico: personas aseguradas (tú, cónyuge e hijos)", "valor": 1, "min": 0, "paso": 1},
            {"id": "sc", "etiqueta": "Seguro médico: prima anual por persona", "valor": 600, "unidad": "€", "min": 0, "paso": 10},
            {"id": "g", "etiqueta": "Guardería (0 a 3 años): importe al año", "valor": 0, "unidad": "€", "min": 0, "paso": 50},
        ],
        "calculo": r"""
var S = Number(v.s), t = (Number(v.t) || 0) / 100;
if (!(S > 0)) return "Escribe tu sueldo.";
var cd = Number(v.cd) || 0, cn = Number(v.cn) || 0, tm = Number(v.tm) || 0, tn = Number(v.tn) || 0;
var sp = Math.round(Number(v.sp) || 0), sc = Number(v.sc) || 0, g = Number(v.g) || 0;
var cT = cd * cn, cE = Math.min(cd, 11) * cn;
var tT = tm * tn, tE = Math.min(Math.min(tm, 136.36) * tn, 1500);
var sT = sp * sc, sE = sp * Math.min(sc, 500);
var tot = cT + tT + sT + g, ex = cE + tE + sE + g;
if (tot > S * 0.3) return "La retribución en especie no puede superar el 30 % del sueldo (" + (S * 0.3).toFixed(0) + " €). Reduce los importes.";
return [
  ["Ahorro de IRPF al año", ex * t, "eur"],
  ["Importe exento de IRPF", ex, "eur"],
  ["Importe que sigue tributando (por encima de los límites)", tot - ex, "eur"],
  ["Total en retribución flexible", tot, "eur"],
  ["Comida: exento", cE, "eur"],
  ["Transporte: exento", tE, "eur"],
  ["Seguro médico: exento", sE, "eur"],
  ["Porcentaje del sueldo en especie", tot / S * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con la retribución flexible cambias parte de tu sueldo bruto por productos que pagas igualmente. Hasta ciertos límites, esa parte no tributa en el IRPF, así que te ahorras tu tipo marginal sobre lo exento:</p>
<code class="formula">ahorro = importe exento × tipo marginal de IRPF</code>
<h2>Límites exentos</h2>
<p>Según la Agencia Tributaria (manual de la renta 2025, artículo 42 de la Ley del IRPF y artículos 45 y 46 bis de su reglamento, vigentes en diciembre de 2026):</p>
<ul>
<li><strong>Comida</strong> (tickets o tarjeta restaurante): hasta 11 € por día laborable.</li>
<li><strong>Transporte público</strong>: hasta 136,36 € al mes y 1.500 € al año.</li>
<li><strong>Seguro médico</strong>: hasta 500 € al año por persona asegurada (tú, tu cónyuge y tus hijos), o 1.500 € si tiene discapacidad.</li>
<li><strong>Guardería</strong> de 0 a 3 años en centros autorizados: sin límite de importe.</li>
</ul>
<p>Además, el artículo 26 del Estatuto de los Trabajadores prohíbe que el salario en especie supere el 30 % de las percepciones salariales.</p>
<h2>Ejemplo</h2>
<p>Con un tipo marginal del 30 %, 11 € de comida durante 220 días (2.420 €), 50 € de transporte durante 11 meses (550 €) y un seguro médico de 600 € para ti (500 € exentos): están exentos 3.470 € y te ahorras <strong>1.041 € de IRPF al año</strong>. Los 100 € del seguro por encima del límite siguen tributando.</p>
<h2>Ten en cuenta</h2>
<p>La retribución en especie sí cotiza a la Seguridad Social, así que no cambia tus cotizaciones. El ahorro real depende de tu tipo marginal: si tu sueldo es bajo y apenas pagas IRPF, el ahorro es pequeño.</p>
""",
        "faq": [
            ("¿Qué es el tipo marginal?", "El porcentaje de IRPF del tramo más alto al que llega tu sueldo. Es lo que pagarías por cada euro extra, y por eso es lo que te ahorras por cada euro exento."),
            ("¿Puedo usar los tickets restaurante los días de teletrabajo?", "Desde 2023 la exención también cubre la comida que se consume en el lugar donde teletrabajas, por ejemplo con entrega a domicilio pagada con la tarjeta, siempre que sea un día laborable y no cobres dieta exenta de manutención ese día. Consulta las condiciones de tu tarjeta."),
            ("¿La retribución flexible me baja la pensión o el paro?", "No, porque sigue cotizando a la Seguridad Social igual que el sueldo en dinero."),
        ],
        "relacionadas": ["sueldo-neto-espana", "dietas-kilometraje-exentas", "coste-ir-a-trabajar", "comparar-ofertas-trabajo"],
    },
    {
        "slug": "coste-reunion",
        "titulo": "Coste de una reunión",
        "titulo_seo": "Calculadora del coste de una reunión según asistentes y sueldos",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto le cuesta a la empresa una reunión según el número de asistentes, su sueldo y la duración, y cuánto suma al año si se repite.",
        "palabras": ["coste de una reunion", "cuanto cuesta una reunion", "calculadora reuniones empresa", "coste reuniones semanales", "precio hora reunion", "reuniones improductivas coste"],
        "intro": "Escribe cuántas personas asisten, su sueldo bruto anual medio, la duración y cada cuánto se repite. Verás el coste de cada reunión y el coste al año.",
        "campos": [
            {"id": "n", "etiqueta": "Número de asistentes", "valor": 6, "min": 1, "paso": 1},
            {"id": "s", "etiqueta": "Sueldo bruto anual medio de los asistentes", "valor": 35000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "ss", "etiqueta": "Coste extra de la empresa sobre el sueldo (Seguridad Social)", "valor": 31, "unidad": "%", "min": 0, "max": 60, "paso": 0.5, "ayuda": "Las cotizaciones que paga la empresa suelen rondar el 31-33 % del sueldo bruto. Pon 0 si solo quieres contar el sueldo."},
            {"id": "ha", "etiqueta": "Horas de trabajo al año por persona", "valor": 1780, "unidad": "horas", "min": 1, "paso": 10},
            {"id": "m", "etiqueta": "Duración de la reunión", "valor": 60, "unidad": "min", "min": 1, "paso": 5},
            {"id": "f", "etiqueta": "Cada cuánto se repite", "tipo": "opciones", "valor": 46, "opciones": [(46, "Cada semana"), (23, "Cada dos semanas"), (11, "Cada mes"), (230, "Cada día laborable"), (1, "Solo una vez")]},
        ],
        "calculo": r"""
var n = Math.round(Number(v.n) || 0), S = Number(v.s) || 0, ss = (Number(v.ss) || 0) / 100, ha = Number(v.ha), m = Number(v.m) || 0, f = Number(v.f) || 1;
if (!(n > 0) || !(S > 0)) return "Escribe los asistentes y el sueldo.";
if (!(ha > 0) || !(m > 0)) return "Escribe las horas al año y la duración.";
var ph = S * (1 + ss) / ha, c = ph * n * m / 60;
return [
  ["Coste de cada reunión", c, "eur"],
  ["Coste al año", c * f, "eur0"],
  ["Coste por minuto de reunión", c / m, "eur"],
  ["Coste por hora de cada asistente", ph, "eur"],
  ["Horas de trabajo al año dedicadas (entre todos)", n * m / 60 * f, "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se calcula lo que cuesta a la empresa una hora de cada persona (sueldo más cotizaciones entre las horas de trabajo del año). Después se multiplica por los asistentes y la duración:</p>
<code class="formula">coste = (sueldo × (1 + cotizaciones) ÷ horas al año) × asistentes × minutos ÷ 60</code>
<h2>Ejemplo</h2>
<p>Una reunión semanal de 60 minutos con 6 personas que cobran de media 35.000 € brutos, con un 31 % de cotizaciones y 1.780 horas al año: cada hora de un asistente cuesta 25,76 €, cada reunión cuesta <strong>154,55 €</strong> y, repetida 46 semanas, unos 7.109 € al año y 276 horas de trabajo.</p>
<h2>Para qué sirve</h2>
<p>Ver el coste ayuda a decidir si una reunión hace falta, si pueden ir menos personas o si se puede acortar. Una reunión de 30 minutos en lugar de 60 ahorra la mitad.</p>
""",
        "faq": [
            ("¿Por qué se suman las cotizaciones?", "Porque la empresa paga, además del sueldo bruto, las cotizaciones a la Seguridad Social. El coste real de una hora es mayor que el sueldo por hora."),
            ("¿Y si los asistentes cobran muy distinto?", "Usa el sueldo medio: suma los sueldos y divide entre el número de asistentes."),
            ("¿Cuenta el tiempo de preparación?", "No. Si la reunión exige preparación, súmala a la duración para ver el coste completo."),
        ],
        "relacionadas": ["coste-empleado", "sueldo-por-hora", "jornada-anual-horas", "cuanto-gano-por-minuto"],
    },
    {
        "slug": "tasa-absentismo",
        "titulo": "Tasa de absentismo laboral",
        "titulo_seo": "Calculadora de la tasa de absentismo laboral y su coste",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la tasa de absentismo de una plantilla o de un trabajador: horas perdidas sobre horas pactadas, y lo que cuestan a la empresa.",
        "palabras": ["tasa de absentismo", "como calcular el absentismo laboral", "indice de absentismo formula", "absentismo laboral porcentaje", "coste del absentismo", "horas de ausencia"],
        "intro": "Escribe el número de personas, las horas que deberían trabajar en el periodo, las horas de ausencia y el coste por hora. Verás la tasa de absentismo y su coste.",
        "campos": [
            {"id": "n", "etiqueta": "Número de trabajadores", "valor": 25, "min": 1, "paso": 1},
            {"id": "hp", "etiqueta": "Horas pactadas por trabajador en el periodo", "valor": 160, "unidad": "horas", "min": 1, "paso": 1, "ayuda": "Las horas que cada persona debería trabajar en el periodo. Un mes de jornada completa suele tener unas 160-168 horas."},
            {"id": "ha", "etiqueta": "Horas de ausencia de toda la plantilla en el periodo", "valor": 180, "unidad": "horas", "min": 0, "paso": 1, "ayuda": "Bajas, ausencias no justificadas, retrasos, permisos… Según lo que quieras medir, incluye o no las vacaciones y permisos retribuidos (normalmente no se incluyen)."},
            {"id": "c", "etiqueta": "Coste por hora para la empresa", "valor": 22, "unidad": "€", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var n = Math.round(Number(v.n) || 0), hp = Number(v.hp), ha = Number(v.ha) || 0, c = Number(v.c) || 0;
if (!(n > 0) || !(hp > 0)) return "Escribe los trabajadores y las horas pactadas.";
var tot = n * hp;
if (ha > tot) return "Las horas de ausencia no pueden superar las horas pactadas.";
var tasa = ha / tot * 100;
var nivel = tasa < 2 ? "Bajo" : (tasa < 5 ? "Moderado" : "Alto");
return [
  ["Tasa de absentismo", tasa, "pct"],
  ["Nivel orientativo", nivel, "texto"],
  ["Horas pactadas de toda la plantilla", tot, "horas"],
  ["Horas de ausencia por trabajador", ha / n, "horas"],
  ["Coste de las horas perdidas", ha * c, "eur"],
  ["Equivale a trabajadores ausentes todo el periodo", ha / hp, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La tasa de absentismo es el porcentaje de horas de trabajo que se pierden por ausencias sobre las horas que se debían trabajar:</p>
<code class="formula">tasa de absentismo = horas de ausencia ÷ (trabajadores × horas pactadas) × 100</code>
<h2>Ejemplo</h2>
<p>Una plantilla de 25 personas con 160 horas pactadas al mes suma 4.000 horas. Si en el mes hay 180 horas de ausencia, la tasa es del <strong>4,5 %</strong>. A 22 € la hora, las ausencias cuestan 3.960 € y equivalen a tener 1,1 personas ausentes todo el mes.</p>
<h2>Cómo interpretarlo</h2>
<p>El nivel que se muestra es orientativo: por debajo del 2 % se considera bajo, entre el 2 % y el 5 % moderado y por encima del 5 % alto. Depende mucho del sector y de qué ausencias se cuenten, así que lo más útil es comparar la evolución de tu propia empresa mes a mes con el mismo criterio.</p>
""",
        "faq": [
            ("¿Se cuentan las vacaciones?", "Normalmente no: las vacaciones y los permisos retribuidos previstos se restan de las horas pactadas y no se cuentan como ausencias. Lo importante es usar siempre el mismo criterio."),
            ("¿Las bajas médicas cuentan como absentismo?", "En la mayoría de los indicadores sí, porque son horas que no se trabajan. Muchas empresas calculan dos tasas: con y sin bajas médicas."),
            ("¿Qué coste por hora pongo?", "Lo que cuesta a la empresa una hora de un trabajador medio: sueldo más cotizaciones dividido entre las horas de trabajo del año."),
        ],
        "relacionadas": ["coste-empleado", "coste-reunion", "baja-por-enfermedad", "jornada-anual-horas"],
    },
    {
        "slug": "sueldo-equivalente-otra-ciudad",
        "titulo": "Sueldo equivalente en otra ciudad",
        "titulo_seo": "¿Cuánto tengo que cobrar en otra ciudad para vivir igual? Calculadora de sueldo equivalente",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula qué sueldo neto necesitas en otra ciudad para mantener tu nivel de vida, según lo que gastas en vivienda y en el resto en cada sitio.",
        "palabras": ["sueldo equivalente otra ciudad", "cuanto cobrar para mudarme a madrid", "coste de vida ciudades sueldo", "comparar sueldo entre ciudades", "me compensa mudarme por trabajo", "sueldo necesario cambiar de ciudad"],
        "intro": "Escribe tu sueldo neto actual, lo que pagas de vivienda aquí y allí, y cuánto más cara o más barata es la otra ciudad en el resto de gastos. Verás el sueldo que necesitas allí para ahorrar lo mismo.",
        "campos": [
            {"id": "n", "etiqueta": "Sueldo neto mensual actual", "valor": 1800, "unidad": "€", "min": 0, "paso": 10},
            {"id": "va", "etiqueta": "Vivienda en tu ciudad (alquiler o hipoteca al mes)", "valor": 650, "unidad": "€", "min": 0, "paso": 10},
            {"id": "vb", "etiqueta": "Vivienda en la otra ciudad al mes", "valor": 1100, "unidad": "€", "min": 0, "paso": 10},
            {"id": "g", "etiqueta": "Resto de gastos al mes en tu ciudad", "valor": 800, "unidad": "€", "min": 0, "paso": 10, "ayuda": "Comida, transporte, ocio, suministros… todo lo que no es vivienda."},
            {"id": "d", "etiqueta": "Diferencia de precios en el resto de gastos", "valor": 8, "unidad": "%", "min": -80, "max": 200, "paso": 1, "ayuda": "Positivo si la otra ciudad es más cara; negativo si es más barata."},
            {"id": "o", "etiqueta": "Sueldo neto mensual que te ofrecen allí (0 si no lo sabes)", "valor": 2200, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var N = Number(v.n), va = Number(v.va) || 0, vb = Number(v.vb) || 0, g = Number(v.g) || 0, d = (Number(v.d) || 0) / 100, o = Number(v.o) || 0;
if (!(N > 0)) return "Escribe tu sueldo neto actual.";
var ahorro = N - va - g, gb = g * (1 + d), nec = ahorro + vb + gb;
var r = [
  ["Sueldo neto que necesitas allí", nec, "eur"],
  ["Diferencia con tu sueldo actual", nec - N, "eur"],
  ["Subida necesaria", (nec / N - 1) * 100, "pct"],
  ["Lo que te sobra cada mes ahora", ahorro, "eur"],
  ["Gastos al mes en la otra ciudad", vb + gb, "eur"],
];
if (o > 0) {
  r.unshift(["Lo que te sobraría allí con la oferta", o - vb - gb, "eur"]);
  r.unshift(["¿Te compensa la oferta?", o >= nec ? "Sí: ganas " + Math.round(o - nec) + " € al mes de margen" : "No: pierdes " + Math.round(nec - o) + " € al mes de margen", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calcula lo que te sobra cada mes ahora y lo que gastarías en la otra ciudad. El sueldo que necesitas allí es el que te deja el mismo margen:</p>
<code class="formula">sueldo necesario = (sueldo actual − vivienda actual − resto de gastos) + vivienda allí + resto de gastos × (1 + diferencia de precios)</code>
<h2>Ejemplo</h2>
<p>Con 1.800 € netos, 650 € de alquiler y 800 € de otros gastos, te sobran 350 € al mes. En una ciudad con alquiler de 1.100 € y precios un 8 % más altos gastarías 1.964 €, así que necesitas <strong>2.314 € netos</strong> para seguir ahorrando 350 € (un 28,6 % más). Una oferta de 2.200 € netos te dejaría solo 236 € al mes: 114 € menos que ahora.</p>
<h2>Ten en cuenta</h2>
<p>Compara siempre sueldos netos: el IRPF cambia algo entre comunidades autónomas. Piensa también en lo que no sale en el cálculo: el tiempo de trayecto, las oportunidades de carrera o la cercanía a la familia.</p>
""",
        "faq": [
            ("¿Cómo sé cuánto más cara es la otra ciudad?", "Compara precios reales de lo que más compras (supermercado, transporte, ocio). El INE publica el IPC por comunidades, y los portales inmobiliarios dan el alquiler medio por ciudad."),
            ("¿Por qué separo la vivienda?", "Porque es el gasto que más cambia entre ciudades. Si lo metes en un porcentaje general, el resultado sale muy poco preciso."),
            ("¿Y si teletrabajo y me mudo a una ciudad más barata?", "Pon una diferencia negativa y una vivienda más barata: verás cuánto podrías ahorrar con el mismo sueldo."),
        ],
        "relacionadas": ["comparar-ofertas-trabajo", "sueldo-neto-espana", "cuanto-alquiler-puedo-pagar", "coste-ir-a-trabajar"],
    },
    {
        "slug": "equivalente-tiempo-completo",
        "titulo": "Equivalente a tiempo completo (FTE)",
        "titulo_seo": "Calculadora de equivalentes a tiempo completo (FTE) de una plantilla",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Convierte una plantilla con jornadas distintas en puestos equivalentes a tiempo completo (FTE o ETC) y calcula la jornada media.",
        "palabras": ["equivalente a tiempo completo", "calcular fte", "fte plantilla", "etc trabajadores", "plantilla media jornada completa", "full time equivalent calculadora"],
        "intro": "Escribe la jornada completa de referencia y la lista de jornadas semanales de la plantilla. Verás cuántos puestos a tiempo completo equivalen.",
        "campos": [
            {"id": "jc", "etiqueta": "Jornada completa de referencia", "valor": 40, "unidad": "horas/semana", "min": 1, "paso": 0.5},
            {"id": "lista", "etiqueta": "Horas semanales de cada persona", "tipo": "texto", "valor": "40; 40; 40; 30; 20; 20; 15", "ejemplo": "Por ejemplo: 40; 40; 30; 20 (separadas por punto y coma, espacios o líneas). También vale 3x40 para tres personas de 40 horas."},
        ],
        "calculo": r"""
var jc = Number(v.jc);
if (!(jc > 0)) return "Escribe la jornada completa.";
var partes = String(v.lista || "").split(/[;\n\s]+/), n = 0, H = 0, comp = 0;
for (var k = 0; k < partes.length; k++) {
  var p = partes[k].trim();
  if (!p) continue;
  var m = p.match(/^(?:(\d+)[x×*])?(\d+(?:[.,]\d+)?)$/i);
  if (!m) return "No entiendo «" + p + "». Escribe las horas separadas por punto y coma, por ejemplo: 40; 30; 20.";
  var c = m[1] ? Number(m[1]) : 1, h = Number(m[2].replace(",", "."));
  n += c; H += c * h; if (h >= jc) comp += c;
}
if (!n) return "Escribe al menos una jornada.";
return [
  ["Equivalentes a tiempo completo (FTE)", H / jc, "num"],
  ["Personas en plantilla", n, "int"],
  ["Personas a jornada completa", comp, "int"],
  ["Personas a tiempo parcial", n - comp, "int"],
  ["Jornada media", H / n, "horas"],
  ["Horas semanales en total", H, "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman las horas semanales de toda la plantilla y se dividen entre la jornada completa de referencia:</p>
<code class="formula">FTE = suma de horas semanales ÷ jornada completa</code>
<h2>Ejemplo</h2>
<p>Con una jornada completa de 40 horas y una plantilla de 7 personas (tres a 40 horas, una a 30, dos a 20 y una a 15), la suma es de 205 horas semanales: <strong>5,13 puestos a tiempo completo</strong>. La jornada media es de 29,3 horas.</p>
<h2>Para qué sirve</h2>
<p>El FTE (en español, ETC: equivalente a tiempo completo) se usa para comparar plantillas, calcular ratios por trabajador, presupuestar personal o rellenar formularios de ayudas y estadísticas que piden la plantilla en jornadas completas. Si te piden la plantilla media de un año, calcula el FTE de cada mes y haz la media.</p>
""",
        "faq": [
            ("¿Qué significa FTE?", "Full Time Equivalent: el número de trabajadores a jornada completa que harían las mismas horas que toda la plantilla."),
            ("¿Qué jornada completa pongo?", "La de tu convenio. En España la jornada máxima legal es de 40 horas semanales de promedio, pero muchos convenios fijan menos."),
            ("¿Cómo escribo varias personas con la misma jornada?", "Puedes escribir 3x40 en lugar de 40; 40; 40."),
        ],
        "relacionadas": ["jornada-anual-horas", "coste-empleado", "tasa-absentismo", "horas-trabajadas-semana"],
    },
    {
        "slug": "hora-salida-trabajo",
        "titulo": "¿A qué hora salgo del trabajo?",
        "titulo_seo": "Calculadora de hora de salida del trabajo según entrada, jornada y pausa",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula a qué hora sales del trabajo según la hora de entrada, las horas de tu jornada y la pausa para comer o el descanso.",
        "palabras": ["a que hora salgo del trabajo", "hora de salida trabajo", "calcular hora salida jornada", "si entro a las 8 a que hora salgo", "jornada 8 horas hora salida", "hora fichaje salida"],
        "intro": "Escribe a qué hora entras, cuántas horas dura tu jornada y cuánto dura la pausa. Verás la hora exacta a la que puedes fichar la salida.",
        "campos": [
            {"id": "ent", "etiqueta": "Hora de entrada", "tipo": "texto", "valor": "08:00", "ejemplo": "Por ejemplo: 08:00 o 7:45"},
            {"id": "jor", "etiqueta": "Horas de trabajo al día", "valor": 8, "unidad": "horas", "min": 0.5, "max": 16, "paso": 0.25},
            {"id": "pau", "etiqueta": "Pausa (comida o descanso)", "valor": 30, "unidad": "min", "min": 0, "paso": 5},
            {"id": "cuenta", "etiqueta": "¿La pausa cuenta como tiempo de trabajo?", "tipo": "opciones", "valor": "no", "opciones": [("no", "No: se recupera al final"), ("si", "Sí: es tiempo de trabajo efectivo")]},
            {"id": "dias", "etiqueta": "Días de trabajo a la semana", "valor": 5, "unidad": "días", "min": 1, "max": 7, "paso": 1},
        ],
        "calculo": r"""
var m = String(v.ent || "").trim().match(/^(\d{1,2})(?:[:h.](\d{2}))?$/);
if (!m || +m[1] > 23 || (m[2] && +m[2] > 59)) return "Escribe la hora de entrada como 08:00.";
if (!(v.jor > 0)) return "Escribe las horas de trabajo.";
var ent = +m[1] * 60 + (m[2] ? +m[2] : 0);
var pausa = v.cuenta === "si" ? 0 : Number(v.pau) || 0;
var sal = ent + Math.round(v.jor * 60) + pausa;
var hora = function (x) { var d = Math.floor(x / 1440); x = x % 1440; var h = Math.floor(x / 60), mi = x % 60; return (h < 10 ? "0" : "") + h + ":" + (mi < 10 ? "0" : "") + mi + (d > 0 ? " (del día siguiente)" : ""); };
var dur = function (x) { var h = Math.floor(x / 60), mi = Math.round(x % 60); return h + " h" + (mi ? " " + mi + " min" : ""); };
return [
  ["Sales a las", hora(sal), "texto"],
  ["Tiempo total en el trabajo", dur(sal - ent), "texto"],
  ["Horas de trabajo efectivo al día", v.jor, "horas"],
  ["Horas de trabajo a la semana", v.jor * v.dias, "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>A la hora de entrada se le suman las horas de la jornada. Si la pausa no cuenta como tiempo de trabajo, también se suma, porque hay que recuperarla al final del día:</p>
<code class="formula">hora de salida = hora de entrada + jornada + pausa (si no es tiempo de trabajo)</code>
<h2>Ejemplo</h2>
<p>Si entras a las 08:00, tu jornada es de 8 horas y tienes 30 minutos para comer que no cuentan como trabajo, sales a las <strong>16:30</strong>: pasas 8 horas y media en el trabajo. Con 5 días a la semana haces 40 horas.</p>
<h2>¿La pausa cuenta como trabajo?</h2>
<p>En España, cuando la jornada diaria continuada pasa de seis horas, el trabajador tiene derecho a un descanso de al menos 15 minutos; los menores de 18 años tienen derecho a 30 minutos si su jornada continuada pasa de cuatro horas y media. Ese descanso solo cuenta como tiempo de trabajo efectivo si lo dice el convenio colectivo o el contrato (artículo 34.4 del Estatuto de los Trabajadores). Mira tu convenio para saber si debes recuperarlo.</p>
""",
        "faq": [
            ("Si entro a las 9 y trabajo 8 horas, ¿a qué hora salgo?", "A las 17:00 si la pausa cuenta como trabajo, o más tarde si no: con una hora para comer, a las 18:00."),
            ("¿El bocadillo cuenta como horas de trabajo?", "Solo si lo dice tu convenio o tu contrato. Si no, es un descanso que no se paga y alarga el tiempo que pasas en el trabajo."),
            ("¿Y si la jornada termina después de medianoche?", "La calculadora lo indica con «del día siguiente», útil para turnos de tarde y noche."),
        ],
        "relacionadas": ["horas-trabajadas-semana", "calculadora-horas", "jornada-anual-horas", "turnos-rotativos-horas"],
    },
    {
        "slug": "horas-facturables-ocupacion",
        "titulo": "Horas facturables y tasa de ocupación",
        "titulo_seo": "Calculadora de horas facturables y tasa de ocupación (utilization rate)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el porcentaje de horas facturables de un profesional o equipo, lo que ingresa por hora trabajada y lo que deja de ganar frente a su objetivo.",
        "palabras": ["horas facturables", "tasa de ocupacion", "utilization rate", "porcentaje horas facturables", "ocupacion consultor", "horas facturables abogado"],
        "intro": "Escribe las horas que trabajas, las que facturas a clientes y tu tarifa. Verás tu tasa de ocupación y cuánto ganas de verdad por cada hora trabajada.",
        "campos": [
            {"id": "ht", "etiqueta": "Horas trabajadas en el periodo", "valor": 40, "unidad": "horas", "min": 0, "paso": 0.5, "ayuda": "Todas: facturables, reuniones internas, formación, comercial, administración…"},
            {"id": "hf", "etiqueta": "Horas facturadas a clientes", "valor": 28, "unidad": "horas", "min": 0, "paso": 0.5},
            {"id": "tar", "etiqueta": "Tarifa por hora facturada", "valor": 50, "unidad": "€", "min": 0, "paso": 1},
            {"id": "obj", "etiqueta": "Tasa de ocupación objetivo", "valor": 75, "unidad": "%", "min": 0, "max": 100, "paso": 1},
        ],
        "calculo": r"""
var ht = Number(v.ht), hf = Number(v.hf), t = Number(v.tar), o = Number(v.obj);
if (!(ht > 0)) return "Escribe las horas trabajadas.";
if (hf > ht) return "Las horas facturadas no pueden ser más que las trabajadas.";
var ing = hf * t, ingObj = ht * o / 100 * t;
return [
  ["Tasa de ocupación", hf / ht * 100, "pct"],
  ["Horas no facturables", ht - hf, "horas"],
  ["Ingresos facturados", ing, "eur"],
  ["Ingreso real por hora trabajada", ing / ht, "eur"],
  ["Ingresos con la ocupación objetivo", ingObj, "eur"],
  ["Diferencia con el objetivo", ing - ingObj, "eur"],
  ["Horas facturables que faltan para el objetivo", Math.max(0, ht * o / 100 - hf), "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La tasa de ocupación (en inglés, <em>utilization rate</em>) es el porcentaje de las horas trabajadas que se facturan a clientes:</p>
<code class="formula">ocupación = horas facturadas ÷ horas trabajadas × 100</code>
<p>El ingreso real por hora trabajada es lo facturado dividido entre todas las horas, no solo las facturables. Es lo que de verdad cobras por cada hora de tu tiempo.</p>
<h2>Ejemplo</h2>
<p>Con 40 horas trabajadas, 28 facturadas y una tarifa de 50 €, la ocupación es del <strong>70 %</strong>. Facturas 1.400 €, que son 35 € por hora trabajada. Con un objetivo del 75 % facturarías 30 horas (1.500 €): te faltan 2 horas facturables y 100 €.</p>
<h2>¿Qué ocupación es buena?</h2>
<p>Depende del puesto. En consultoras y despachos es habitual pedir entre un 70 % y un 85 % a los técnicos, y bastante menos a los responsables, que dedican más tiempo a vender y a dirigir. Un autónomo rara vez pasa del 60-70 %, porque tiene que buscar clientes y llevar su administración.</p>
""",
        "faq": [
            ("¿Qué horas cuentan como facturables?", "Las que cobras a un cliente. Las reuniones internas, la formación, las propuestas comerciales y la administración son horas no facturables, aunque sean necesarias."),
            ("¿Por qué mi ingreso por hora es menor que mi tarifa?", "Porque las horas no facturables también son tiempo de trabajo. Con una ocupación del 70 %, cobras el 70 % de tu tarifa por cada hora trabajada."),
            ("¿Cómo subo la tasa de ocupación?", "Reduciendo tareas internas, agrupando la administración, automatizando presupuestos y facturas, o cobrando aparte trabajos que hoy haces gratis."),
        ],
        "relacionadas": ["tarifa-freelance", "sueldo-por-hora", "coste-reunion", "equivalente-tiempo-completo"],
    },
    {
        "slug": "coste-rotacion-empleado",
        "titulo": "Coste de reemplazar a un empleado",
        "titulo_seo": "Calculadora del coste de rotación: cuánto cuesta reemplazar a un empleado",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto le cuesta a una empresa que se vaya un empleado: selección, entrevistas, formación, puesto vacante y tiempo hasta que el nuevo rinde.",
        "palabras": ["coste rotacion empleado", "cuanto cuesta reemplazar un empleado", "coste de la rotacion de personal", "coste sustituir trabajador", "coste contratacion nuevo empleado", "turnover cost"],
        "intro": "Escribe el sueldo del puesto y los costes del proceso de sustitución. Verás el coste total de la rotación y qué parte del sueldo anual representa.",
        "campos": [
            {"id": "b", "etiqueta": "Sueldo bruto anual del puesto", "valor": 30000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "ss", "etiqueta": "Sobrecoste de la empresa sobre el bruto", "valor": 32, "unidad": "%", "min": 0, "max": 60, "paso": 0.5, "ayuda": "Cotizaciones a cargo de la empresa. Suele estar entre el 31 % y el 33 %."},
            {"id": "sel", "etiqueta": "Gastos de selección (anuncios, agencia, pruebas)", "valor": 1500, "unidad": "€", "min": 0, "paso": 50},
            {"id": "he", "etiqueta": "Horas internas de entrevistas y gestión", "valor": 20, "unidad": "horas", "min": 0, "paso": 1},
            {"id": "ch", "etiqueta": "Coste por hora de quien entrevista", "valor": 35, "unidad": "€", "min": 0, "paso": 1},
            {"id": "fo", "etiqueta": "Formación e incorporación (material, cursos, equipo)", "valor": 1000, "unidad": "€", "min": 0, "paso": 50},
            {"id": "sv", "etiqueta": "Semanas con el puesto vacante", "valor": 6, "unidad": "semanas", "min": 0, "paso": 1},
            {"id": "pv", "etiqueta": "Trabajo que se pierde mientras está vacante", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 5, "ayuda": "La parte del trabajo que no cubren los compañeros."},
            {"id": "ma", "etiqueta": "Meses hasta que el nuevo rinde al 100 %", "valor": 3, "unidad": "meses", "min": 0, "paso": 1},
            {"id": "pa", "etiqueta": "Rendimiento medio del nuevo en esos meses", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 5},
            {"id": "ind", "etiqueta": "Finiquito o indemnización a cargo de la empresa (si la hay)", "valor": 0, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var anual = v.b * (1 + v.ss / 100);
if (!(anual > 0)) return "Escribe el sueldo del puesto.";
var ent = v.he * v.ch;
var vac = v.sv * anual / 52 * v.pv / 100;
var ada = v.ma * anual / 12 * (1 - v.pa / 100);
var tot = Number(v.sel) + ent + Number(v.fo) + vac + ada + Number(v.ind);
return [
  ["Coste total de reemplazar al empleado", tot, "eur"],
  ["En porcentaje del sueldo bruto anual", tot / v.b * 100, "pct"],
  ["Selección y entrevistas", Number(v.sel) + ent, "eur"],
  ["Formación e incorporación", Number(v.fo), "eur"],
  ["Trabajo perdido con el puesto vacante", vac, "eur"],
  ["Rendimiento perdido mientras aprende", ada, "eur"],
  ["Coste anual del puesto para la empresa", anual, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman los gastos directos (selección, horas de entrevistas, formación, indemnización) y dos costes ocultos que se valoran con el coste del puesto para la empresa (sueldo bruto más cotizaciones):</p>
<code class="formula">puesto vacante = semanas × coste anual ÷ 52 × % de trabajo perdido</code>
<code class="formula">aprendizaje = meses × coste anual ÷ 12 × (100 % − rendimiento medio)</code>
<h2>Ejemplo</h2>
<p>Un puesto de 30.000 € brutos con un 32 % de cotizaciones cuesta 39.600 € al año. Con 1.500 € de selección, 20 horas de entrevistas a 35 € (700 €), 1.000 € de formación, 6 semanas vacante perdiendo la mitad del trabajo (2.284,62 €) y 3 meses al 50 % de rendimiento (4.950 €), el coste total es de <strong>10.434,62 €</strong>: un 34,8 % del sueldo bruto.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: el trabajo perdido se valora a precio de coste, aunque ese trabajo suele generar más valor del que cuesta. Aun así, ayuda a comparar con lo que costaría retener a la persona (una subida, formación, flexibilidad).</p>
""",
        "faq": [
            ("¿Cuánto cuesta de media reemplazar a un empleado?", "Depende mucho del puesto: en puestos sencillos puede ser un 15-30 % del sueldo anual, y en puestos técnicos o directivos, bastante más, porque la selección y el aprendizaje son más largos."),
            ("¿Qué es la tasa de rotación?", "El porcentaje de la plantilla que se va en un año. Multiplica las salidas por el coste de cada una para ver lo que te cuesta la rotación al año."),
            ("¿Qué sobrecoste pongo?", "El de tu empresa. Con la calculadora de coste de un empleado puedes calcularlo con los tipos de cotización vigentes."),
        ],
        "relacionadas": ["coste-empleado", "tasa-absentismo", "coste-reunion", "comparar-ofertas-trabajo"],
    },
    {
        "slug": "precio-clases-particulares",
        "titulo": "Cuánto cobrar por clases particulares",
        "titulo_seo": "Calculadora de precio por hora de clases particulares",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por hora de clases particulares para ganar lo que quieres al mes, con gastos, impuestos, preparación y meses sin clases.",
        "palabras": ["cuanto cobrar clases particulares", "precio clases particulares", "precio hora clases particulares", "tarifa profesor particular", "cuanto cobra un profesor particular", "clases repaso precio hora"],
        "intro": "Escribe cuánto quieres ganar limpio al mes, las horas de clase que das y tus gastos. Verás el precio mínimo por hora que te sale a cuenta.",
        "campos": [
            {"id": "neto", "etiqueta": "Lo que quieres ganar limpio al mes (de media)", "valor": 800, "unidad": "€", "min": 0, "paso": 50},
            {"id": "hs", "etiqueta": "Horas de clase a la semana", "valor": 12, "unidad": "horas", "min": 0.5, "paso": 0.5},
            {"id": "sem", "etiqueta": "Semanas al año con clases", "valor": 40, "unidad": "semanas", "min": 1, "max": 52, "paso": 1, "ayuda": "El curso escolar tiene unas 36-40 semanas; en verano suele haber menos alumnos."},
            {"id": "gas", "etiqueta": "Gastos al mes (material, desplazamientos, plataformas)", "valor": 60, "unidad": "€", "min": 0, "paso": 5},
            {"id": "fij", "etiqueta": "Cuota de autónomo u otros pagos fijos al mes", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
            {"id": "imp", "etiqueta": "Impuestos estimados sobre el beneficio", "valor": 15, "unidad": "%", "min": 0, "max": 60, "paso": 1},
            {"id": "prep", "etiqueta": "Preparación por cada hora de clase", "valor": 15, "unidad": "min", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var horas = v.hs * v.sem;
if (!(horas > 0)) return "Escribe las horas de clase y las semanas.";
if (v.imp >= 100) return "Los impuestos tienen que ser menores del 100 %.";
var benef = v.neto * 12 / (1 - v.imp / 100);
var ingresos = benef + (Number(v.gas) + Number(v.fij)) * 12;
var p = ingresos / horas;
return [
  ["Precio mínimo por hora de clase", p, "eur"],
  ["Ingresos necesarios al año", ingresos, "eur"],
  ["Ingresos medios al mes", ingresos / 12, "eur"],
  ["Horas de clase al año", horas, "int"],
  ["Lo que ganas limpio por hora trabajada (con preparación)", v.neto * 12 / (horas * (1 + v.prep / 60)), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo que quieres ganar limpio en un año se sube para cubrir los impuestos, se le suman los gastos y se divide entre las horas de clase del año:</p>
<code class="formula">precio por hora = (neto mensual × 12 ÷ (1 − impuestos) + gastos mensuales × 12) ÷ (horas semanales × semanas)</code>
<h2>Ejemplo</h2>
<p>Para ganar 800 € limpios al mes de media dando 12 horas de clase a la semana durante 40 semanas (480 horas al año), con 60 € de gastos al mes y un 15 % de impuestos, necesitas ingresar 12.014,12 € al año. El precio mínimo es de <strong>25,03 € por hora</strong>. Con 15 minutos de preparación por clase, ganas 20,02 € limpios por cada hora de trabajo real.</p>
<h2>Ten en cuenta</h2>
<p>Los meses sin clases se reparten en el resto del año: por eso el precio sube si solo das clase durante el curso. Si das clases de forma habitual, tienes que declarar los ingresos y, normalmente, darte de alta como autónomo; pon tu cuota en el campo de pagos fijos. Compara el resultado con lo que cobran otros profesores de tu zona y tu materia.</p>
""",
        "faq": [
            ("¿Cuánto se cobra por una clase particular?", "Depende de la ciudad, el nivel y la materia. Las de primaria suelen ser más baratas que las de bachillerato, selectividad, universidad o idiomas. Usa este resultado como precio mínimo y compáralo con tu zona."),
            ("¿Cobro más por clases en grupo?", "Lo habitual es cobrar algo menos a cada alumno, pero más en total por hora. Si das clase a 3 alumnos a la vez, puedes dividir el precio por hora entre menos de 3."),
            ("¿Qué impuesto pongo?", "Una estimación de lo que pagarás de IRPF por esos ingresos. Si no lo sabes, un 15-20 % es una referencia prudente."),
        ],
        "relacionadas": ["tarifa-freelance", "cuota-autonomo", "sueldo-por-hora", "presupuesto-proyecto-freelance"],
    },
    {
        "slug": "presupuesto-proyecto-freelance",
        "titulo": "Presupuesto de un proyecto freelance",
        "titulo_seo": "Calculadora de presupuesto de proyecto para freelance: horas, imprevistos e IVA",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por un proyecto según las horas estimadas, tu tarifa, un margen para imprevistos, los gastos y el IVA.",
        "palabras": ["presupuesto proyecto freelance", "cuanto cobrar por un proyecto", "calcular presupuesto freelance", "precio proyecto por horas", "presupuesto diseño web precio", "presupuestar proyecto autonomo"],
        "intro": "Escribe las horas que calculas que te llevará el proyecto, tu tarifa por hora y el margen para imprevistos. Verás el precio del presupuesto, con y sin IVA.",
        "campos": [
            {"id": "h", "etiqueta": "Horas estimadas del proyecto", "valor": 40, "unidad": "horas", "min": 0, "paso": 1},
            {"id": "t", "etiqueta": "Tarifa por hora", "valor": 45, "unidad": "€", "min": 0, "paso": 1},
            {"id": "m", "etiqueta": "Margen para imprevistos y cambios", "valor": 20, "unidad": "%", "min": 0, "max": 200, "paso": 5},
            {"id": "g", "etiqueta": "Gastos del proyecto (licencias, subcontratas, materiales)", "valor": 150, "unidad": "€", "min": 0, "paso": 10},
            {"id": "iva", "etiqueta": "IVA", "tipo": "opciones", "valor": 21, "opciones": [(21, "21 % (tipo general en España)"), (0, "Sin IVA (exento o cliente de fuera de la UE)")]},
        ],
        "calculo": r"""
if (!(v.h > 0) || !(v.t > 0)) return "Escribe las horas y la tarifa.";
var hm = v.h * (1 + v.m / 100);
var hon = hm * v.t;
var base = hon + Number(v.g);
var iva = base * Number(v.iva) / 100;
return [
  ["Precio del presupuesto sin IVA", base, "eur"],
  ["IVA", iva, "eur"],
  ["Total con IVA", base + iva, "eur"],
  ["Horas presupuestadas (con margen)", hm, "horas"],
  ["Honorarios", hon, "eur"],
  ["Lo que cobras por hora si no hay imprevistos", hon / v.h, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>A las horas estimadas se les suma un margen para imprevistos, se multiplican por la tarifa y se añaden los gastos del proyecto. Sobre el total se aplica el IVA:</p>
<code class="formula">presupuesto = horas × (1 + margen) × tarifa + gastos</code>
<h2>Ejemplo</h2>
<p>Un proyecto de 40 horas a 45 € con un 20 % de margen se presupuesta en 48 horas: 2.160 € de honorarios. Con 150 € de licencias, la base es de <strong>2.310 €</strong>, y con el 21 % de IVA (485,10 €), el total es de 2.795,10 €. Si no surge ningún imprevisto, cobras 54 € por cada hora real.</p>
<h2>Ten en cuenta</h2>
<p>Casi todos los proyectos llevan más horas de las previstas: revisiones, reuniones, correos. Un margen del 15-30 % es habitual. El IVA general en España es del 21 % (Ley 37/1992 del IVA, art. 90). Si el cliente es una empresa o un profesional, en la factura también se aplica la retención de IRPF que te corresponda, que se resta del total pero no cambia el precio del presupuesto.</p>
""",
        "faq": [
            ("¿Presupuesto por horas o precio cerrado?", "Un precio cerrado da seguridad al cliente, pero el riesgo de pasarte de horas es tuyo: por eso conviene el margen de imprevistos y limitar las rondas de cambios."),
            ("¿Qué margen de imprevistos pongo?", "Entre un 15 % y un 30 % en proyectos conocidos. Si es la primera vez que haces algo parecido, pon más."),
            ("¿Qué tarifa por hora uso?", "La que te cubra sueldo, gastos, impuestos y horas no facturables. Puedes calcularla con la calculadora de tarifa freelance."),
        ],
        "relacionadas": ["tarifa-freelance", "horas-facturables-ocupacion", "iva", "cuota-autonomo"],
    },
    {
        "slug": "jornada-intensiva-verano",
        "titulo": "Horas de la jornada intensiva de verano",
        "titulo_seo": "Calculadora de jornada intensiva de verano: horas que se ahorran o se recuperan",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas horas dejas de trabajar con la jornada intensiva de verano y cuánto tendrías que recuperar el resto del año para cumplir la jornada anual.",
        "palabras": ["jornada intensiva verano", "horas jornada intensiva", "recuperar horas jornada intensiva", "jornada de verano horas", "cuantas horas se recuperan jornada intensiva", "horario de verano trabajo"],
        "intro": "Escribe tus horas semanales normales, las de la jornada intensiva y cuántas semanas dura. Verás las horas que ganas y, si tu convenio obliga a recuperarlas, cuántos minutos más tendrías que trabajar el resto del año.",
        "campos": [
            {"id": "hn", "etiqueta": "Horas semanales con la jornada normal", "valor": 40, "unidad": "horas", "min": 1, "paso": 0.5},
            {"id": "hi", "etiqueta": "Horas semanales con la jornada intensiva", "valor": 35, "unidad": "horas", "min": 0, "paso": 0.5},
            {"id": "si", "etiqueta": "Semanas con jornada intensiva", "valor": 10, "unidad": "semanas", "min": 0, "max": 52, "paso": 1},
            {"id": "sr", "etiqueta": "Semanas trabajadas con jornada normal", "valor": 36, "unidad": "semanas", "min": 1, "max": 52, "paso": 1, "ayuda": "Las semanas del resto del año, sin contar vacaciones."},
            {"id": "d", "etiqueta": "Días de trabajo a la semana", "valor": 5, "unidad": "días", "min": 1, "max": 7, "paso": 1},
        ],
        "calculo": r"""
var dif = (v.hn - v.hi) * v.si;
if (!(v.sr > 0) || !(v.d > 0)) return "Escribe las semanas y los días de trabajo.";
if (v.hi > v.hn) return "La jornada intensiva tiene que tener menos horas que la normal.";
var porSem = dif / v.sr;
return [
  ["Horas que dejas de trabajar en verano", dif, "horas"],
  ["Equivale a jornadas normales de", dif / (v.hn / v.d), "num"],
  ["Para recuperarlas: minutos más al día", Math.ceil(porSem / v.d * 60), "int"],
  ["Para recuperarlas: horas más a la semana", porSem, "horas"],
  ["Horas al año con jornada intensiva", v.hi * v.si + v.hn * v.sr, "horas"],
  ["Horas al año sin jornada intensiva", v.hn * (v.si + v.sr), "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las horas que se dejan de trabajar son la diferencia entre las dos jornadas por las semanas de verano. Si el convenio fija una jornada anual que hay que cumplir, esas horas se reparten entre las semanas de jornada normal:</p>
<code class="formula">horas de menos = (jornada normal − jornada intensiva) × semanas de verano</code>
<code class="formula">minutos más al día = horas de menos ÷ semanas normales ÷ días por semana × 60</code>
<h2>Ejemplo</h2>
<p>Con 40 horas semanales normalmente y 35 en verano durante 10 semanas, trabajas <strong>50 horas menos</strong>: algo más de 6 jornadas de 8 horas. Si hay que recuperarlas en 36 semanas de 5 días, son 1,39 horas más a la semana: unos 17 minutos más al día.</p>
<h2>¿Hay que recuperar las horas?</h2>
<p>Depende del convenio y del calendario laboral. En muchos convenios la jornada intensiva ya está incluida en la jornada anual pactada y no se recupera; en otros, la jornada del resto del año es algo más larga para compensarla. Revisa tu convenio y el calendario de tu empresa.</p>
""",
        "faq": [
            ("¿La jornada intensiva es obligatoria?", "No hay una ley general que la obligue: depende del convenio colectivo, del contrato o de lo que acuerde la empresa."),
            ("¿Me pueden bajar el sueldo por hacer jornada intensiva?", "Si la jornada anual pactada es la misma, el sueldo no cambia. Solo bajaría si trabajas menos horas al año de las pactadas por una reducción de jornada."),
            ("¿Cómo sé las horas de mi jornada anual?", "Las fija tu convenio colectivo. Puedes compararlas con las tuyas en la calculadora de horas de trabajo al año."),
        ],
        "relacionadas": ["jornada-anual-horas", "horas-trabajadas-semana", "hora-salida-trabajo", "reduccion-jornada-sueldo"],
    },
    {
        "slug": "objetivo-ventas-diario",
        "titulo": "Cuánto tengo que vender al día",
        "titulo_seo": "Calculadora de objetivo de ventas diario para llegar al objetivo del mes",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto tienes que vender cada día que queda para llegar al objetivo de ventas del mes y si llegarás al ritmo actual.",
        "palabras": ["objetivo de ventas diario", "cuanto tengo que vender al dia", "calcular objetivo de ventas", "ritmo de ventas mensual", "proyeccion ventas fin de mes", "objetivo comercial diario"],
        "intro": "Escribe el objetivo del mes, lo que llevas vendido y los días que quedan. Verás cuánto tienes que vender al día y cómo acabarás el mes si sigues al mismo ritmo.",
        "campos": [
            {"id": "obj", "etiqueta": "Objetivo de ventas del mes", "valor": 30000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "ven", "etiqueta": "Vendido hasta hoy", "valor": 12000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "dt", "etiqueta": "Días de venta que ya han pasado", "valor": 10, "unidad": "días", "min": 0, "paso": 1},
            {"id": "dr", "etiqueta": "Días de venta que quedan", "valor": 12, "unidad": "días", "min": 0, "paso": 1},
            {"id": "tm", "etiqueta": "Importe medio de cada venta (ticket medio)", "valor": 60, "unidad": "€", "min": 0, "paso": 1, "ayuda": "Déjalo en 0 si no quieres ver el número de ventas."},
        ],
        "calculo": r"""
var falta = v.obj - v.ven;
if (!(v.obj > 0)) return "Escribe el objetivo del mes.";
var r = [];
if (falta <= 0) r.push(["Objetivo", "¡Conseguido! Llevas " + Math.round(-falta) + " € por encima", "texto"]);
else if (!(v.dr > 0)) r.push(["Objetivo", "No quedan días: te faltan " + Math.round(falta) + " €", "texto"]);
else {
  r.push(["Tienes que vender cada día", falta / v.dr, "eur"]);
  if (v.tm > 0) r.push(["Ventas al día (con el ticket medio)", Math.ceil(falta / v.dr / v.tm), "int"]);
}
r.push(["Te falta para el objetivo", Math.max(0, falta), "eur"]);
r.push(["Objetivo conseguido hasta ahora", v.ven / v.obj * 100, "pct"]);
if (v.dt > 0) {
  var ritmo = v.ven / v.dt, proy = v.ven + ritmo * v.dr;
  r.push(["Ritmo actual al día", ritmo, "eur"]);
  r.push(["Si sigues a este ritmo acabarás el mes con", proy, "eur"]);
  r.push(["Es decir, un", proy / v.obj * 100, "pct"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo que falta para el objetivo se reparte entre los días de venta que quedan. Para la proyección, se toma lo que has vendido de media por día hasta ahora y se supone que sigues igual:</p>
<code class="formula">venta diaria necesaria = (objetivo − vendido) ÷ días que quedan</code>
<code class="formula">proyección = vendido + (vendido ÷ días pasados) × días que quedan</code>
<h2>Ejemplo</h2>
<p>Con un objetivo de 30.000 €, 12.000 € vendidos en 10 días y 12 días por delante, te faltan 18.000 €: tienes que vender <strong>1.500 € al día</strong>, unas 25 ventas de 60 €. Al ritmo actual (1.200 € al día) acabarías el mes con 26.400 €, el 88 % del objetivo.</p>
<h2>Ten en cuenta</h2>
<p>Cuenta solo los días en que vendes (por ejemplo, sin domingos si cierras). Si las ventas suben a final de mes o en fechas concretas, la proyección lineal se queda corta: compárala con lo que pasó en meses anteriores.</p>
""",
        "faq": [
            ("¿Cómo cuento los días que quedan?", "Solo los días en que se puede vender: si la tienda cierra los domingos o trabajas de lunes a viernes, no los cuentes."),
            ("¿Sirve para unidades en vez de euros?", "Sí: escribe el objetivo y lo vendido en unidades y deja el ticket medio en 0. Los importes saldrán con el símbolo €, pero los números valen igual."),
            ("¿Qué hago si no llego?", "Mira qué palanca es más fácil de mover: más clientes, un ticket medio más alto (ventas cruzadas, packs) o más conversión de las visitas."),
        ],
        "relacionadas": ["comision-ventas", "bonus-objetivos", "margen-beneficio", "productividad-por-hora"],
    },
    {
        "slug": "festivos-trabajados-descanso",
        "titulo": "Pago o descanso por trabajar en festivo",
        "titulo_seo": "Calculadora de festivos trabajados: recargo del 75 % o días libres de descanso",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por trabajar un festivo o día de descanso (mínimo +75 %) o cuántos días libres te corresponden como descanso compensatorio.",
        "palabras": ["festivo trabajado cuanto se cobra", "trabajar en festivo 75", "descanso compensatorio festivo", "dias libres por trabajar festivo", "pago festivo trabajado", "trabajar domingo cuanto cobro"],
        "intro": "Escribe cuántos festivos has trabajado, las horas de cada uno y el precio de tu hora. Verás lo que te corresponde cobrar con el recargo o los días de descanso que te deben, según tu convenio.",
        "campos": [
            {"id": "n", "etiqueta": "Festivos o días de descanso trabajados", "valor": 2, "unidad": "días", "min": 0, "paso": 1},
            {"id": "h", "etiqueta": "Horas trabajadas cada uno de esos días", "valor": 8, "unidad": "horas", "min": 0, "max": 24, "paso": 0.5},
            {"id": "ph", "etiqueta": "Precio de tu hora ordinaria", "valor": 12, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Sueldo bruto anual ÷ horas de trabajo al año."},
            {"id": "rec", "etiqueta": "Recargo por hora en festivo", "valor": 75, "unidad": "%", "min": 0, "paso": 5, "ayuda": "El mínimo legal es del 75 %, salvo que se compense con descanso. Tu convenio puede fijar más."},
            {"id": "fd", "etiqueta": "Horas de descanso por cada hora trabajada", "valor": 1, "unidad": "horas", "min": 0, "paso": 0.25, "ayuda": "Según el convenio. Muchos dan un día libre por festivo trabajado (1); otros, más."},
            {"id": "jd", "etiqueta": "Horas de tu jornada normal", "valor": 8, "unidad": "horas", "min": 0.5, "max": 24, "paso": 0.5},
        ],
        "calculo": r"""
var H = v.n * v.h;
if (!(H > 0)) return "Escribe los días y las horas trabajadas.";
if (!(v.jd > 0)) return "Escribe las horas de tu jornada normal.";
var base = H * v.ph, extra = base * v.rec / 100, desc = H * v.fd;
return [
  ["Si te lo pagan: importe de esas horas con recargo", base + extra, "eur"],
  ["De ese importe, el recargo", extra, "eur"],
  ["Si te lo compensan con descanso: horas libres", desc, "horas"],
  ["Equivale a días libres de", desc / v.jd, "num"],
  ["Horas trabajadas en festivo", H, "horas"],
];
""",
        "explicacion": """
<h2>Qué dice la ley</h2>
<p>Cuando, por razones técnicas u organizativas, no se puede disfrutar un día de fiesta o el descanso semanal, la empresa tiene que pagar, además del sueldo de la semana, las horas trabajadas ese día <strong>incrementadas como mínimo en un 75 %</strong>, salvo que las compense con descanso (artículo 47 del Real Decreto 2001/1983, que sigue vigente; consultado en diciembre de 2026). Los convenios colectivos pueden mejorarlo y suelen concretar cuánto descanso se da a cambio.</p>
<h2>Cómo se calcula</h2>
<code class="formula">pago = horas trabajadas × precio de la hora × (1 + recargo)</code>
<code class="formula">días libres = horas trabajadas × horas de descanso por hora ÷ jornada normal</code>
<h2>Ejemplo</h2>
<p>Si trabajas 2 festivos de 8 horas y tu hora vale 12 €, te corresponden 16 horas × 12 € × 1,75 = <strong>336 €</strong> (144 € son el recargo). Si tu convenio da una hora libre por cada hora trabajada, en su lugar te corresponden 16 horas de descanso: 2 días libres.</p>
""",
        "faq": [
            ("¿Cuánto se cobra por trabajar un festivo?", "Como mínimo, las horas trabajadas con un 75 % de recargo, si no te dan un día de descanso a cambio. Tu convenio puede fijar un importe mayor o un plus fijo."),
            ("¿Me pueden dar un día libre en vez de pagarlo?", "Sí: la ley permite compensar el festivo trabajado con descanso. El convenio suele decir cuándo y cuánto."),
            ("¿Y si trabajo un domingo?", "Si el domingo es tu día de descanso semanal y no lo recuperas otro día, se aplica la misma regla. Si en tu turno el descanso cae otro día de la semana, el domingo es un día laborable normal."),
        ],
        "relacionadas": ["horas-extra", "horas-extra-compensadas-descanso", "plus-nocturnidad", "sueldo-por-hora"],
    },
    {
        "slug": "tiempo-trayecto-al-ano",
        "titulo": "Horas al año yendo al trabajo",
        "titulo_seo": "Calculadora de tiempo de trayecto al trabajo: horas y días al año",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas horas y días al año pasas yendo y volviendo del trabajo, y cuánto vale ese tiempo según tu sueldo por hora.",
        "palabras": ["tiempo trayecto trabajo al año", "horas al año yendo al trabajo", "cuanto tiempo pierdo en el transporte", "tiempo commute", "horas en el coche al año", "tiempo desplazamiento trabajo"],
        "intro": "Escribe cuánto tardas en ir al trabajo y cuántos días vas. Verás el tiempo que pasas en el trayecto al año y en toda tu vida laboral.",
        "campos": [
            {"id": "m", "etiqueta": "Minutos de trayecto de ida", "valor": 35, "unidad": "min", "min": 0, "paso": 1},
            {"id": "mv", "etiqueta": "Minutos de vuelta (0 si tardas lo mismo)", "valor": 0, "unidad": "min", "min": 0, "paso": 1},
            {"id": "d", "etiqueta": "Días que vas al trabajo a la semana", "valor": 5, "unidad": "días", "min": 0, "max": 7, "paso": 1},
            {"id": "s", "etiqueta": "Semanas trabajadas al año", "valor": 46, "unidad": "semanas", "min": 1, "max": 52, "paso": 1},
            {"id": "jd", "etiqueta": "Horas de tu jornada", "valor": 8, "unidad": "horas", "min": 0.5, "paso": 0.5},
            {"id": "ph", "etiqueta": "Lo que ganas por hora (para valorar el tiempo)", "valor": 15, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "an", "etiqueta": "Años que te quedan de vida laboral", "valor": 25, "unidad": "años", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var dia = Number(v.m) + (v.mv > 0 ? Number(v.mv) : Number(v.m));
var hA = dia * v.d * v.s / 60;
if (!(hA > 0)) return "Escribe los minutos de trayecto y los días.";
return [
  ["Horas al año en el trayecto", hA, "horas"],
  ["Días completos (24 h) al año", hA / 24, "num"],
  ["Jornadas de trabajo equivalentes al año", hA / v.jd, "num"],
  ["Tiempo de trayecto al día", dia + " min", "texto"],
  ["Valor de ese tiempo al año", hA * v.ph, "eur"],
  ["Horas en toda tu vida laboral", hA * v.an, "horas"],
  ["Lo que suma en años completos (24 h)", hA * v.an / 24 / 365, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">horas al año = (minutos de ida + minutos de vuelta) × días por semana × semanas ÷ 60</code>
<h2>Ejemplo</h2>
<p>Con 35 minutos de ida y otros tantos de vuelta, 5 días a la semana durante 46 semanas, pasas <strong>268,3 horas al año</strong> en el trayecto: 11,2 días completos, o 33,5 jornadas de 8 horas. Si tu hora vale 15 €, ese tiempo vale 4.025 € al año. En 25 años son 6.708 horas: más de 9 meses seguidos.</p>
<h2>Para qué sirve</h2>
<p>Ayuda a comparar ofertas de trabajo, valorar un día más de teletrabajo o decidir si te compensa vivir más cerca aunque el alquiler sea algo más caro. El tiempo de trayecto no es tiempo de trabajo, salvo en casos concretos como los trabajadores sin centro fijo.</p>
""",
        "faq": [
            ("¿Cuánto tiempo pasa de media un trabajador en el trayecto?", "Depende mucho de la ciudad: en las grandes áreas metropolitanas es habitual pasar más de una hora al día entre ida y vuelta."),
            ("¿El tiempo de ir al trabajo se paga?", "En general no: no cuenta como jornada. Hay excepciones, como los desplazamientos entre clientes de los trabajadores sin centro fijo, según la jurisprudencia europea."),
            ("¿Qué pongo en lo que gano por hora?", "Tu sueldo neto por hora, o lo que valoras tu tiempo libre. Puedes calcularlo con la calculadora de sueldo por hora."),
        ],
        "relacionadas": ["coste-ir-a-trabajar", "comparar-ofertas-trabajo", "sueldo-por-hora", "a-que-hora-salir"],
    },
    {
        "slug": "subida-sueldo-por-antiguedad",
        "titulo": "Plus de antigüedad: trienios y quinquenios",
        "titulo_seo": "Calculadora de trienios, quinquenios y plus de antigüedad",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobras de plus de antigüedad por trienios, quinquenios o bienios según tu convenio, y cuándo te toca el siguiente.",
        "palabras": ["calcular trienios", "plus antiguedad calculadora", "cuanto es un trienio", "quinquenios sueldo", "complemento antiguedad", "trienios convenio"],
        "intro": "Escribe tu salario base, cada cuántos años sube la antigüedad y cuánto vale cada tramo según tu convenio. Verás el plus que te corresponde y cuándo cobrarás el siguiente.",
        "campos": [
            {"id": "sb", "etiqueta": "Salario base mensual", "valor": 1500, "unidad": "€", "min": 0, "paso": 10},
            {"id": "per", "etiqueta": "Tipo de tramo", "tipo": "opciones", "valor": 3, "opciones": [(2, "Bienios (cada 2 años)"), (3, "Trienios (cada 3 años)"), (5, "Quinquenios (cada 5 años)"), (6, "Sexenios (cada 6 años)")]},
            {"id": "forma", "etiqueta": "Cómo se calcula cada tramo", "tipo": "opciones", "valor": "pct", "opciones": [("pct", "Porcentaje del salario base"), ("fijo", "Cantidad fija al mes")]},
            {"id": "val", "etiqueta": "Valor de cada tramo", "valor": 5, "unidad": "% o €", "min": 0, "paso": 0.5,
             "segun": {"forma": {"pct": "Porcentaje de cada tramo (%)", "fijo": "Euros al mes por cada tramo"}}},
            {"id": "an", "etiqueta": "Años de antigüedad", "valor": 10, "unidad": "años", "min": 0, "paso": 0.5},
            {"id": "pg", "etiqueta": "Pagas al año en las que se cobra", "valor": 14, "unidad": "pagas", "min": 1, "max": 16, "paso": 1},
            {"id": "tope", "etiqueta": "Máximo de tramos (0 si no hay límite)", "valor": 0, "unidad": "tramos", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var per = Number(v.per);
if (!(v.an >= 0)) return "Escribe los años de antigüedad.";
var n = Math.floor(v.an / per + 1e-9);
var tope = Number(v.tope) > 0 ? Number(v.tope) : Infinity;
var nc = Math.min(n, tope);
var tramo = v.forma === "pct" ? v.sb * v.val / 100 : Number(v.val);
var plus = nc * tramo;
var r = [
  ["Plus de antigüedad al mes", plus, "eur"],
  ["Tramos cumplidos", nc, "int"],
  ["Plus de antigüedad al año", plus * v.pg, "eur"],
  ["Salario base más antigüedad", Number(v.sb) + plus, "eur"],
  ["Valor de cada tramo al mes", tramo, "eur"],
];
if (nc < tope) r.push(["Próximo tramo dentro de", ((n + 1) * per - v.an).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " años", "texto"]);
else r.push(["Próximo tramo", "Has llegado al máximo de tramos", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se cuentan los tramos completos de antigüedad (los años divididos entre la duración del tramo, sin decimales) y se multiplican por lo que vale cada uno:</p>
<code class="formula">plus = tramos cumplidos × (salario base × porcentaje, o cantidad fija)</code>
<h2>Ejemplo</h2>
<p>Con un salario base de 1.500 €, trienios del 5 % y 10 años en la empresa, tienes 3 trienios: 3 × 75 € = <strong>225 € al mes</strong>. En 14 pagas son 3.150 € al año. El cuarto trienio llega dentro de 2 años.</p>
<h2>¿Dónde se fija la antigüedad?</h2>
<p>El Estatuto de los Trabajadores no obliga a pagar antigüedad: el complemento existe si lo pacta el convenio colectivo o el contrato (artículo 26.3). El convenio dice cada cuánto se cobra, cuánto vale, si hay un máximo y si se incluye en las pagas extra. Algunos convenios lo han congelado o sustituido por otros pluses.</p>
""",
        "faq": [
            ("¿Cuánto es un trienio?", "Lo que diga tu convenio: un porcentaje del salario base (por ejemplo, el 5 %) o una cantidad fija al mes por cada tres años en la empresa."),
            ("¿La antigüedad se cobra en las pagas extra?", "Depende del convenio. Si se incluye, pon 14 pagas (o las que tengas); si no, pon 12."),
            ("¿Desde cuándo se cuenta la antigüedad?", "Normalmente desde que entraste en la empresa, incluidos los contratos temporales seguidos. Con la calculadora de antigüedad puedes saber tus años exactos."),
        ],
        "relacionadas": ["antiguedad-empresa", "subida-salarial", "sueldo-pagas", "paga-extra"],
    },
    {
        "slug": "productividad-por-hora",
        "titulo": "Productividad por hora y por empleado",
        "titulo_seo": "Calculadora de productividad por hora trabajada y por empleado",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la productividad de un negocio o equipo: ventas o unidades por hora trabajada y por empleado, y lo que genera cada euro de coste de personal.",
        "palabras": ["productividad por hora", "calcular productividad", "productividad por empleado", "ventas por empleado", "productividad laboral formula", "ventas por hora trabajada"],
        "intro": "Escribe lo que ha producido o vendido el equipo en un periodo, cuántas personas son y las horas que ha trabajado cada una. Verás la productividad por hora y por persona.",
        "campos": [
            {"id": "que", "etiqueta": "Qué mides", "tipo": "opciones", "valor": "eur", "opciones": [("eur", "Ventas o facturación (€)"), ("ud", "Unidades producidas o atendidas")]},
            {"id": "p", "etiqueta": "Producción del periodo", "valor": 250000, "min": 0, "paso": 100,
             "segun": {"que": {"eur": "Ventas del periodo (€)", "ud": "Unidades del periodo"}}},
            {"id": "e", "etiqueta": "Número de empleados", "valor": 5, "unidad": "personas", "min": 0.1, "paso": 0.1, "ayuda": "Puedes poner decimales si hay gente a tiempo parcial (equivalentes a tiempo completo)."},
            {"id": "h", "etiqueta": "Horas trabajadas por empleado en el periodo", "valor": 1700, "unidad": "horas", "min": 0, "paso": 1, "ayuda": "Por ejemplo, unas 1.700-1.800 horas en un año, o unas 160 en un mes."},
            {"id": "c", "etiqueta": "Coste de personal del periodo (opcional)", "valor": 150000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Sueldos más cotizaciones. Déjalo en 0 si no lo quieres usar."},
        ],
        "calculo": r"""
var H = v.e * v.h;
if (!(H > 0)) return "Escribe los empleados y las horas.";
var f = v.que === "eur" ? "eur" : "num";
var r = [
  ["Productividad por hora trabajada", v.p / H, f],
  ["Productividad por empleado", v.p / v.e, f],
  ["Horas trabajadas en total", H, "int"],
];
if (v.c > 0) {
  r.push(["Coste de personal por hora", v.c / H, "eur"]);
  if (v.que === "eur") r.push(["Ventas por cada euro de coste de personal", v.p / v.c, "num"]);
  else r.push(["Coste de personal por unidad", v.c / v.p, "eur"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La productividad del trabajo es lo que se produce dividido entre el trabajo usado para producirlo:</p>
<code class="formula">productividad por hora = producción ÷ (empleados × horas por empleado)</code>
<code class="formula">productividad por empleado = producción ÷ empleados</code>
<h2>Ejemplo</h2>
<p>Un equipo de 5 personas que trabaja 1.700 horas al año cada una (8.500 horas en total) y factura 250.000 € tiene una productividad de <strong>29,41 € por hora</strong> y 50.000 € por empleado. Si el coste de personal es de 150.000 €, cada hora cuesta 17,65 € y cada euro de coste de personal genera 1,67 € de ventas.</p>
<h2>Cómo interpretarlo</h2>
<p>La productividad por hora es mejor medida que la productividad por empleado cuando hay jornadas distintas, porque no penaliza a los equipos con más tiempo parcial. Compárala con periodos anteriores de tu negocio o con empresas de tu mismo sector: entre sectores distintos no es comparable.</p>
""",
        "faq": [
            ("¿Uso ventas o beneficio?", "Las ventas son fáciles de medir, pero no tienen en cuenta lo que compras. Si tienes el dato, el valor añadido (ventas menos compras y servicios externos) es la medida que usan los economistas."),
            ("¿Qué horas pongo?", "Las efectivamente trabajadas, sin vacaciones ni bajas. Para un año, entre 1.600 y 1.800 horas por persona a jornada completa."),
            ("¿Cómo mejoro la productividad?", "Produciendo lo mismo con menos horas (mejores procesos, herramientas, menos reuniones) o más con las mismas horas (subir precios, vender productos de más valor)."),
        ],
        "relacionadas": ["equivalente-tiempo-completo", "jornada-anual-horas", "coste-empleado", "objetivo-ventas-diario"],
    },
    {
        "slug": "precio-hora-canguro",
        "titulo": "Cuánto pagar a una canguro",
        "titulo_seo": "Calculadora de precio de canguro o niñera por horas y al mes",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto pagar a una canguro o niñera por semana y al mes según el precio por hora, los niños, las horas nocturnas y los gastos extra.",
        "palabras": ["cuanto pagar a una canguro", "precio hora canguro", "precio niñera por horas", "cuanto cobra una canguro", "sueldo niñera al mes", "canguro precio noche"],
        "intro": "Escribe el precio por hora que acordáis, las horas y los niños. Verás lo que cuesta a la semana y al mes, con los suplementos.",
        "campos": [
            {"id": "p", "etiqueta": "Precio por hora (un niño)", "valor": 10, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "n", "etiqueta": "Número de niños", "valor": 2, "unidad": "niños", "min": 1, "paso": 1},
            {"id": "sn", "etiqueta": "Suplemento por hora por cada niño más", "valor": 2, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "hd", "etiqueta": "Horas al día", "valor": 4, "unidad": "horas", "min": 0, "max": 24, "paso": 0.5},
            {"id": "d", "etiqueta": "Días a la semana", "valor": 5, "unidad": "días", "min": 0, "max": 7, "paso": 1},
            {"id": "hn", "etiqueta": "De esas horas, nocturnas o en festivo a la semana", "valor": 0, "unidad": "horas", "min": 0, "paso": 0.5},
            {"id": "rn", "etiqueta": "Recargo por hora nocturna o en festivo", "valor": 25, "unidad": "%", "min": 0, "paso": 5},
            {"id": "g", "etiqueta": "Otros gastos al mes (transporte, comidas)", "valor": 0, "unidad": "€", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var t = Number(v.p) + Math.max(0, v.n - 1) * v.sn;
var hs = v.hd * v.d;
if (!(hs > 0) || !(t > 0)) return "Escribe el precio, las horas y los días.";
if (v.hn > hs) return "Las horas nocturnas no pueden ser más que las horas de la semana.";
var sem = hs * t + v.hn * t * v.rn / 100;
var mes = sem * 52 / 12 + Number(v.g);
return [
  ["Coste al mes", mes, "eur"],
  ["Coste a la semana", sem, "eur"],
  ["Precio por hora con todos los niños", t, "eur"],
  ["Horas a la semana", hs, "horas"],
  ["Horas al mes (de media)", hs * 52 / 12, "horas"],
  ["Coste al año", mes * 12, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al precio por hora se le suma el suplemento de cada niño a partir del segundo. Las horas de la semana se multiplican por ese precio, se añade el recargo de las horas nocturnas o en festivo y se pasa a meses (un mes tiene de media 52 ÷ 12 = 4,33 semanas):</p>
<code class="formula">coste al mes = (horas semanales × precio + horas nocturnas × precio × recargo) × 4,33 + gastos</code>
<h2>Ejemplo</h2>
<p>Con 10 € la hora, 2 niños (2 € más por hora) y 4 horas al día de lunes a viernes, el precio es de 12 € la hora: 240 € a la semana y <strong>1.040 € al mes</strong> de media.</p>
<h2>Ten en cuenta</h2>
<p>Si la canguro trabaja para ti de forma habitual, es una relación laboral del servicio del hogar familiar: tienes que darla de alta en la Seguridad Social y pagar al menos el salario mínimo por hora. Calcula el mínimo legal y las cotizaciones con la calculadora de precio por hora de una empleada del hogar.</p>
""",
        "faq": [
            ("¿Cuánto se paga a una canguro por hora?", "Depende de la ciudad, la experiencia y los niños. Lo habitual es acordar un precio por hora para un niño y un pequeño suplemento por cada niño más, y algo más por noches y festivos."),
            ("¿Tengo que dar de alta a la canguro?", "Si trabaja para ti de forma regular, sí: es una empleada del hogar. Las ayudas muy esporádicas suelen tratarse de otra forma; consulta tu caso con la Seguridad Social."),
            ("¿Cobra más por la noche?", "Es habitual pagar un recargo por las horas nocturnas, los fines de semana y los festivos. Acordadlo antes de empezar."),
        ],
        "relacionadas": ["precio-hora-empleada-hogar", "sueldo-por-hora", "salario-minimo-por-horas", "plus-nocturnidad"],
    },
    {
        "slug": "coste-baja-empresa",
        "titulo": "Coste de una baja por enfermedad para la empresa",
        "titulo_seo": "Calculadora de cuánto le cuesta a la empresa una baja por enfermedad",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula lo que le cuesta a la empresa una baja médica: prestación de los días 4 a 15, cotizaciones durante la baja y complemento del convenio.",
        "palabras": ["coste baja empresa", "cuanto le cuesta a la empresa una baja", "baja por enfermedad coste empresa", "quien paga la baja dias 4 a 15", "complemento it convenio empresa", "coste incapacidad temporal empresa"],
        "intro": "Escribe la base de cotización del trabajador, los días de baja y si el convenio obliga a completar el sueldo. Verás qué parte paga la empresa y qué parte la Seguridad Social o la mutua.",
        "campos": [
            {"id": "b", "etiqueta": "Base de cotización del mes anterior a la baja", "valor": 2000, "unidad": "€", "min": 0, "paso": 10},
            {"id": "d", "etiqueta": "Días de baja", "valor": 30, "unidad": "días", "min": 1, "max": 545, "paso": 1},
            {"id": "tipo", "etiqueta": "Tipo de baja", "tipo": "opciones", "valor": "comun", "opciones": [("comun", "Enfermedad común o accidente no laboral"), ("prof", "Accidente de trabajo o enfermedad profesional")]},
            {"id": "tc", "etiqueta": "Cotización a cargo de la empresa", "valor": 32.15, "unidad": "%", "min": 0, "max": 50, "paso": 0.05, "ayuda": "En 2026: 23,60 % + 5,50 % de desempleo (indefinidos) + 0,20 % + 0,60 % + 0,75 % de MEI + la tarifa de accidentes de tu actividad."},
            {"id": "comp", "etiqueta": "El convenio obliga a completar hasta este % del sueldo (0 si no)", "valor": 0, "unidad": "%", "min": 0, "max": 100, "paso": 5},
        ],
        "calculo": r"""
var br = v.b / 30, d = Math.floor(v.d);
if (!(br > 0) || !(d > 0)) return "Escribe la base de cotización y los días de baja.";
var emp = 0, ss = 0, comp = 0, c = Number(v.comp) / 100;
for (var i = 1; i <= d; i++) {
  var pct, aEmp;
  if (v.tipo === "comun") { pct = i <= 3 ? 0 : (i <= 20 ? 0.6 : 0.75); aEmp = i >= 4 && i <= 15; }
  else { pct = i === 1 ? 1 : 0.75; aEmp = i === 1; }
  if (aEmp) emp += pct * br; else ss += pct * br;
  if (c > pct) comp += (c - pct) * br;
}
var cot = br * d * v.tc / 100;
return [
  ["Coste total para la empresa", emp + cot + comp, "eur"],
  ["Prestación a cargo de la empresa", emp, "eur"],
  ["Cotizaciones de la empresa durante la baja", cot, "eur"],
  ["Complemento del convenio", comp, "eur"],
  ["Lo paga la Seguridad Social o la mutua", ss, "eur"],
  ["Base reguladora diaria", br, "eur"],
];
""",
        "explicacion": """
<h2>Qué paga la empresa</h2>
<ul>
<li><strong>Enfermedad común o accidente no laboral:</strong> los 3 primeros días no hay prestación. Del día 4 al 20 se cobra el 60 % de la base reguladora y desde el día 21, el 75 %. Los días 4 a 15 los paga la empresa a su cargo; desde el día 16 paga la Seguridad Social o la mutua, aunque normalmente lo adelanta la empresa en la nómina y luego lo descuenta de sus cotizaciones (pago delegado).</li>
<li><strong>Accidente de trabajo o enfermedad profesional:</strong> el día de la baja la empresa paga el sueldo completo; desde el día siguiente, la mutua paga el 75 %.</li>
<li><strong>Cotizaciones:</strong> durante la baja la empresa sigue cotizando por el trabajador, con la base del mes anterior.</li>
<li><strong>Complemento:</strong> muchos convenios obligan a completar la prestación hasta el 100 % del sueldo (a veces desde el primer día). Ese complemento lo paga la empresa.</li>
</ul>
<h2>Ejemplo</h2>
<p>Con una base de 2.000 € (66,67 € al día) y 30 días de baja por enfermedad común, la empresa paga 12 días al 60 % (480 €) y 643 € de cotizaciones al 32,15 %: <strong>1.123 €</strong>. La Seguridad Social paga 700 € (5 días al 60 % y 10 al 75 %). Si el convenio obliga a completar hasta el 100 % desde el primer día, la empresa paga además 820 € de complemento.</p>
<p>Se usa la base del mes anterior entre 30, como en los sueldos mensuales. Fuentes: Ley General de la Seguridad Social (arts. 169 a 173) e información de la Seguridad Social sobre la incapacidad temporal; tipos de cotización de la Orden PJC/297/2026 (BOE). Datos vigentes en 2026.</p>
""",
        "faq": [
            ("¿Quién paga los días 4 a 15 de una baja?", "La empresa, a su cargo, al 60 % de la base reguladora. Desde el día 16, la Seguridad Social o la mutua."),
            ("¿La empresa sigue cotizando durante la baja?", "Sí: tiene que seguir pagando sus cotizaciones durante toda la incapacidad temporal."),
            ("¿Cuánto cobra el trabajador?", "Puedes calcularlo con la calculadora de baja por enfermedad, que usa los mismos porcentajes."),
        ],
        "relacionadas": ["baja-por-enfermedad", "coste-empleado", "tasa-absentismo", "baja-accidente-laboral"],
    },
    {
        "slug": "sueldo-a-destajo",
        "titulo": "Sueldo a destajo (pago por pieza)",
        "titulo_seo": "Calculadora de sueldo a destajo: cuánto gano por pieza al día y al mes",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto ganas trabajando a destajo según el precio por pieza y lo que produces, cuánto sale por hora y cuántas piezas necesitas para tu objetivo.",
        "palabras": ["sueldo a destajo", "trabajo a destajo calculadora", "pago por pieza", "cuanto gano por pieza", "salario por produccion", "destajo precio por unidad"],
        "intro": "Escribe lo que te pagan por pieza (o caja, kilo, unidad), cuántas haces al día y las horas que trabajas. Verás lo que ganas al día, al mes y por hora.",
        "campos": [
            {"id": "pp", "etiqueta": "Precio por pieza, caja o kilo", "valor": 0.8, "unidad": "€", "min": 0, "paso": 0.01},
            {"id": "pd", "etiqueta": "Piezas al día", "valor": 120, "unidad": "piezas", "min": 0, "paso": 1},
            {"id": "hd", "etiqueta": "Horas de trabajo al día", "valor": 8, "unidad": "horas", "min": 0.5, "max": 24, "paso": 0.5},
            {"id": "dm", "etiqueta": "Días trabajados al mes", "valor": 21, "unidad": "días", "min": 1, "max": 31, "paso": 1},
            {"id": "obj", "etiqueta": "Lo que quieres ganar al mes (opcional)", "valor": 1500, "unidad": "€", "min": 0, "paso": 50},
        ],
        "calculo": r"""
if (!(v.pp > 0)) return "Escribe el precio por pieza.";
var dia = v.pp * v.pd;
var r = [
  ["Ganas al día", dia, "eur"],
  ["Ganas al mes", dia * v.dm, "eur"],
  ["Ganas por hora", dia / v.hd, "eur"],
  ["Piezas por hora", v.pd / v.hd, "num"],
];
if (v.obj > 0) {
  var nec = Math.ceil(v.obj / v.dm / v.pp);
  r.push(["Piezas al día para ganar tu objetivo", nec, "int"]);
  r.push(["Piezas por hora para tu objetivo", nec / v.hd, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">sueldo al día = precio por pieza × piezas al día</code>
<code class="formula">piezas necesarias al día = objetivo mensual ÷ días trabajados ÷ precio por pieza</code>
<h2>Ejemplo</h2>
<p>A 0,80 € la pieza y 120 piezas al día, ganas 96 € al día: 12 € por hora con una jornada de 8 horas y <strong>2.016 € al mes</strong> en 21 días. Para ganar 1.500 € al mes te bastan 90 piezas al día (11,25 por hora).</p>
<h2>Ten en cuenta</h2>
<p>El salario por unidad de obra (destajo) es legal en España si así lo fija el convenio o el contrato, pero el trabajador por cuenta ajena no puede cobrar menos del salario mínimo interprofesional ni del mínimo de su convenio por la jornada trabajada, aunque produzca poco. Compara tu resultado por hora con el salario mínimo por horas. Las cifras son brutas: de ellas se descuentan las cotizaciones y el IRPF.</p>
""",
        "faq": [
            ("¿Es legal trabajar a destajo?", "Sí, como forma de calcular el sueldo, siempre que se respeten el salario mínimo, la jornada máxima y los descansos."),
            ("¿Cuánto debería ganar como mínimo?", "Al menos el salario mínimo interprofesional o el de tu convenio por las horas que trabajas. Compáralo con la calculadora de salario mínimo por horas."),
            ("¿Sirve para la recogida de fruta por kilos o cajas?", "Sí: pon el precio por kilo o por caja y lo que recoges al día."),
        ],
        "relacionadas": ["salario-minimo-por-horas", "sueldo-por-hora", "sueldo-por-dias-trabajados", "productividad-por-hora"],
    },
    {
        "slug": "descuento-falta-preaviso",
        "titulo": "Descuento por no dar el preaviso",
        "titulo_seo": "Calculadora del descuento en el finiquito por no avisar con 15 días",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto te pueden descontar del finiquito si te vas de la empresa sin avisar con los días de preaviso que exige tu convenio.",
        "palabras": ["descuento falta de preaviso", "no avisar 15 dias finiquito", "preaviso baja voluntaria", "cuanto me descuentan por no avisar", "dias de preaviso dimision", "penalizacion preaviso"],
        "intro": "Escribe tu sueldo, los días de preaviso que exige tu convenio y con cuántos días has avisado. Verás cuánto pueden descontarte del finiquito.",
        "campos": [
            {"id": "b", "etiqueta": "Sueldo bruto anual (con pagas extra)", "valor": 25000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "pr", "etiqueta": "Días de preaviso que exige el convenio", "valor": 15, "unidad": "días", "min": 0, "paso": 1},
            {"id": "av", "etiqueta": "Días con los que has avisado", "valor": 5, "unidad": "días", "min": 0, "paso": 1},
            {"id": "tipo", "etiqueta": "Cómo cuenta los días el convenio", "tipo": "opciones", "valor": "nat", "opciones": [("nat", "Días naturales"), ("lab", "Días laborables")]},
            {"id": "dl", "etiqueta": "Días laborables al año (si cuenta laborables)", "valor": 250, "unidad": "días", "min": 1, "max": 365, "paso": 1,
             "segun": {"tipo": {"nat": None, "lab": "Días laborables al año"}}},
        ],
        "calculo": r"""
var falta = Math.max(0, v.pr - v.av);
if (!(v.b > 0)) return "Escribe tu sueldo.";
var diario = v.tipo === "lab" ? v.b / v.dl : v.b / 365;
if (falta === 0) return [["Descuento por falta de preaviso", 0, "eur"], ["Resultado", "Has avisado con tiempo suficiente: no te pueden descontar nada", "texto"]];
return [
  ["Descuento máximo por falta de preaviso", falta * diario, "eur"],
  ["Días de preaviso que faltan", falta, "int"],
  ["Salario por día", diario, "eur"],
];
""",
        "explicacion": """
<h2>Qué dice la ley</h2>
<p>El trabajador puede dejar su empresa en cualquier momento, pero tiene que avisar con el preaviso que fijen el convenio colectivo o la costumbre del lugar (artículo 49.1.d del Estatuto de los Trabajadores). Lo más habitual son 15 días, aunque en puestos técnicos o directivos puede ser un mes o más. Si no se cumple, muchos convenios permiten descontar del finiquito el salario de los días que faltan.</p>
<h2>Cómo se calcula</h2>
<code class="formula">descuento = (días de preaviso − días avisados) × salario diario</code>
<p>El salario diario es el sueldo anual con pagas extra entre 365 días naturales (o entre los días laborables del año, si el convenio cuenta así el preaviso).</p>
<h2>Ejemplo</h2>
<p>Con 25.000 € brutos al año (68,49 € al día), un preaviso de 15 días y un aviso de solo 5, faltan 10 días: el descuento máximo es de <strong>684,93 €</strong>.</p>
<p>Revisa lo que dice tu convenio: algunos no prevén descuento, y la empresa puede renunciar al preaviso. El descuento sale del finiquito (vacaciones no disfrutadas, partes de pagas extra), no de tu última nómina por días trabajados.</p>
""",
        "faq": [
            ("¿Cuántos días de preaviso hay que dar?", "Los que diga tu convenio o tu contrato. Si no dicen nada, se sigue la costumbre del lugar, que suele ser de 15 días."),
            ("¿Y si estoy en periodo de prueba?", "Durante el periodo de prueba puedes irte sin preaviso y sin descuento, salvo que se haya pactado otra cosa."),
            ("¿La empresa me puede obligar a irme antes?", "Puede dispensarte del preaviso, pero entonces no puede descontarte esos días."),
        ],
        "relacionadas": ["finiquito", "vacaciones-proporcionales", "paga-extra", "antiguedad-empresa"],
    },
    {
        "slug": "dias-vacaciones-laborables-naturales",
        "titulo": "Días de vacaciones: naturales a laborables",
        "titulo_seo": "Calculadora para pasar días de vacaciones naturales a laborables (y al revés)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Convierte tus días de vacaciones de naturales a laborables y al revés según los días que trabajas a la semana. Ejemplo: 30 naturales son unos 22 laborables.",
        "palabras": ["30 dias naturales cuantos laborables", "vacaciones naturales a laborables", "22 dias laborables vacaciones", "convertir dias vacaciones", "dias laborables de vacaciones", "vacaciones laborables o naturales"],
        "intro": "Escribe tus días de vacaciones, di si son naturales o laborables y cuántos días trabajas a la semana. Verás su equivalencia en el otro tipo de días.",
        "campos": [
            {"id": "d", "etiqueta": "Días de vacaciones", "valor": 30, "unidad": "días", "min": 0, "paso": 1},
            {"id": "tipo", "etiqueta": "Esos días son", "tipo": "opciones", "valor": "nat", "opciones": [("nat", "Naturales (cuentan todos los días)"), ("lab", "Laborables (solo los días que trabajas)")]},
            {"id": "ds", "etiqueta": "Días que trabajas a la semana", "valor": 5, "unidad": "días", "min": 1, "max": 7, "paso": 1},
        ],
        "calculo": r"""
if (!(v.d >= 0)) return "Escribe los días de vacaciones.";
if (!(v.ds >= 1 && v.ds <= 7)) return "Los días de trabajo a la semana van de 1 a 7.";
var f = v.ds / 7;
if (v.tipo === "nat") {
  return [
    ["Equivalen a días laborables", v.d * f, "num"],
    ["Semanas de vacaciones", v.d / 7, "num"],
    ["Días de vacaciones naturales", v.d, "num"],
  ];
}
return [
  ["Equivalen a días naturales", v.d / f, "num"],
  ["Semanas de vacaciones", v.d / v.ds, "num"],
  ["Días de vacaciones laborables", v.d, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una semana hay 7 días naturales y, si trabajas de lunes a viernes, 5 laborables. Por eso cada día natural de vacaciones equivale a 5/7 de día laborable.</p>
<code class="formula">días laborables = días naturales × (días que trabajas a la semana / 7)</code>
<code class="formula">días naturales = días laborables × 7 / días que trabajas a la semana</code>
<h2>Ejemplo</h2>
<p>30 días naturales con una semana de 5 días equivalen a 30 × 5/7 = <strong>21,4 días laborables</strong>, es decir, algo más de 4 semanas. Por eso muchos convenios hablan de 22 días laborables cuando la ley habla de 30 naturales.</p>
<p>El resultado es una media: si coges las vacaciones de lunes a viernes, los fines de semana que quedan en medio pueden contar o no según cómo las pidas. Los festivos que caen dentro de las vacaciones no se descuentan si tu convenio cuenta en días laborables.</p>
""",
        "faq": [
            ("¿Cuántas vacaciones me corresponden por ley en España?", "El artículo 38 del Estatuto de los Trabajadores fija un mínimo de 30 días naturales al año. Tu convenio puede darte más, y puede expresarlas en días laborables."),
            ("¿30 días naturales son 22 laborables?", "Aproximadamente. La conversión exacta da 21,4 días con una semana de 5 días; muchos convenios redondean a 22."),
            ("¿Y si trabajo 6 días a la semana?", "Pon 6 en los días de trabajo: 30 días naturales equivalen entonces a unos 25,7 días laborables."),
        ],
        "relacionadas": ["vacaciones-proporcionales", "dias-laborables-hasta", "jornada-anual-horas"],
    },
    {
        "slug": "sueldo-semanal-quincenal-mensual",
        "titulo": "Convertir sueldo semanal, quincenal, mensual y anual",
        "titulo_seo": "Calculadora para pasar un sueldo semanal a mensual, quincenal o anual",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Pasa un sueldo de semanal a mensual, quincenal, anual, diario o por hora. Elige cada cuánto cobras y cuántas pagas tienes.",
        "palabras": ["sueldo semanal a mensual", "sueldo quincenal a mensual", "salario mensual a anual", "sueldo anual a mensual", "cuanto es al mes cobrando por semana", "convertir salario"],
        "intro": "Escribe lo que cobras y cada cuánto lo cobras. Verás lo mismo expresado por semana, quincena, mes, año, día y hora.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo", "valor": 450, "unidad": "€", "min": 0, "paso": 10},
            {"id": "per", "etiqueta": "Cada cuánto lo cobras", "tipo": "opciones", "valor": "sem", "opciones": [("hora", "Por hora"), ("dia", "Por día trabajado"), ("sem", "Por semana"), ("quin", "Por quincena"), ("mes", "Por mes (12 pagas)"), ("mes14", "Por mes (14 pagas)"), ("anio", "Por año")]},
            {"id": "h", "etiqueta": "Horas de trabajo a la semana", "valor": 40, "unidad": "h", "min": 1, "paso": 0.5},
            {"id": "ds", "etiqueta": "Días de trabajo a la semana", "valor": 5, "unidad": "días", "min": 1, "max": 7, "paso": 1},
        ],
        "calculo": r"""
if (!(v.s >= 0)) return "Escribe el sueldo.";
if (!(v.h > 0) || !(v.ds >= 1)) return "Las horas y los días de trabajo tienen que ser mayores que 0.";
var sem = 52;
var anual;
if (v.per === "hora") anual = v.s * v.h * sem;
else if (v.per === "dia") anual = v.s * v.ds * sem;
else if (v.per === "sem") anual = v.s * sem;
else if (v.per === "quin") anual = v.s * 24;
else if (v.per === "mes") anual = v.s * 12;
else if (v.per === "mes14") anual = v.s * 14;
else anual = v.s;
return [
  ["Al mes (12 pagas)", anual / 12, "eur"],
  ["Al año", anual, "eur"],
  ["Al mes (14 pagas)", anual / 14, "eur"],
  ["Por quincena", anual / 24, "eur"],
  ["Por semana", anual / sem, "eur"],
  ["Por día trabajado", anual / sem / v.ds, "eur"],
  ["Por hora", anual / sem / v.h, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero pasamos lo que cobras a un sueldo anual y luego lo dividimos entre cada periodo. Un año tiene 52 semanas, 24 quincenas y 12 meses.</p>
<code class="formula">anual = semanal × 52 = quincenal × 24 = mensual × 12 (o × 14 con pagas extra)</code>
<p>Para el sueldo por día y por hora usamos las 52 semanas del año y los días y horas que trabajas a la semana. No descontamos vacaciones: si cobras también las vacaciones, el precio por hora real de trabajo efectivo es algo mayor.</p>
<h2>Ejemplo</h2>
<p>450 € a la semana son 450 × 52 = 23.400 € al año, es decir, <strong>1.950 € al mes</strong> en 12 pagas, 975 € por quincena y 11,25 € por hora con 40 horas semanales.</p>
<p>Ojo: un mes no son 4 semanas, sino 52/12 = 4,33 semanas. Multiplicar el sueldo semanal por 4 da un sueldo mensual demasiado bajo.</p>
""",
        "faq": [
            ("¿Cuántas semanas tiene un mes?", "De media, 4,33 semanas (52 semanas entre 12 meses). Por eso el sueldo mensual es el semanal por 4,33, no por 4."),
            ("¿Una quincena es medio mes?", "Sí: hay 24 quincenas al año, dos por mes. El sueldo quincenal es la mitad del mensual."),
            ("¿Es bruto o neto?", "Lo que escribas: si pones el bruto, todos los resultados son brutos; si pones el neto, son netos."),
        ],
        "relacionadas": ["sueldo-por-hora", "sueldo-pagas", "cuanto-gano-por-minuto"],
    },
    {
        "slug": "compensacion-gastos-teletrabajo",
        "titulo": "Gastos de teletrabajar al mes",
        "titulo_seo": "Calculadora de los gastos del teletrabajo y la compensación que pedir",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto te cuesta al mes teletrabajar en luz, calefacción, internet y equipo, para saber qué compensación pedir a la empresa.",
        "palabras": ["compensacion gastos teletrabajo", "cuanto pagar por teletrabajo", "gastos teletrabajo luz internet", "plus teletrabajo", "cuanto cuesta teletrabajar", "compensacion teletrabajo empresa"],
        "intro": "Escribe lo que consume tu puesto de trabajo en casa y cuántos días teletrabajas. Verás cuánto te cuesta al mes y por día, una buena base para negociar la compensación.",
        "campos": [
            {"id": "dias", "etiqueta": "Días de teletrabajo al mes", "valor": 20, "unidad": "días", "min": 0, "max": 31, "paso": 1},
            {"id": "horas", "etiqueta": "Horas de trabajo al día", "valor": 8, "unidad": "h", "min": 0, "max": 24, "paso": 0.5},
            {"id": "w", "etiqueta": "Potencia del ordenador, pantalla y luz", "valor": 150, "unidad": "W", "min": 0, "paso": 10, "ayuda": "Un portátil con pantalla y una lámpara suelen sumar entre 100 y 200 W."},
            {"id": "clima", "etiqueta": "Calefacción o aire acondicionado por día de teletrabajo", "valor": 1.5, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Lo que te cuesta climatizar el despacho las horas en que estarías fuera. Pon 0 si no lo usas."},
            {"id": "kwh", "etiqueta": "Precio de la luz", "valor": 0.15, "unidad": "€/kWh", "min": 0, "paso": 0.01},
            {"id": "net", "etiqueta": "Factura de internet al mes", "valor": 35, "unidad": "€", "min": 0, "paso": 1},
            {"id": "pnet", "etiqueta": "Parte de internet que usas para trabajar", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 5},
            {"id": "equipo", "etiqueta": "Silla, mesa y equipo comprados por ti", "valor": 600, "unidad": "€", "min": 0, "paso": 50},
            {"id": "vida", "etiqueta": "Años que te durará ese equipo", "valor": 5, "unidad": "años", "min": 1, "paso": 1},
        ],
        "calculo": r"""
if (!(v.vida > 0)) return "Los años de duración del equipo tienen que ser mayores que 0.";
var luz = v.w / 1000 * v.horas * v.dias * v.kwh;
var clima = v.clima * v.dias;
var net = v.net * v.pnet / 100;
var eq = v.equipo / v.vida / 12;
var total = luz + clima + net + eq;
var res = [
  ["Gastos de teletrabajar al mes", total, "eur"],
  ["Electricidad del puesto", luz, "eur"],
  ["Calefacción o aire acondicionado", clima, "eur"],
  ["Parte de internet", net, "eur"],
  ["Equipo y mobiliario (amortización)", eq, "eur"],
  ["Al año", total * 12, "eur"],
];
if (v.dias > 0) res.splice(1, 0, ["Por día de teletrabajo", total / v.dias, "eur"]);
return res;
""",
        "explicacion": """
<h2>Qué se suma</h2>
<ul>
<li><strong>Electricidad</strong>: potencia del equipo (en kW) × horas al día × días al mes × precio del kWh.</li>
<li><strong>Climatización</strong>: lo que pagas de más por tener la casa caliente o fresca en horas en que estarías fuera.</li>
<li><strong>Internet</strong>: la parte de la factura que corresponde al trabajo.</li>
<li><strong>Equipo</strong>: lo que pagaste por la silla, la mesa o la pantalla, repartido entre los meses que te va a durar.</li>
</ul>
<code class="formula">gasto mensual = luz + climatización + internet × % de uso + equipo / (años × 12)</code>
<h2>Ejemplo</h2>
<p>Con 20 días al mes, 8 horas, 150 W y la luz a 0,15 €/kWh, la electricidad son 3,60 €. Sumando 30 € de climatización, 17,50 € de internet y 10 € al mes de equipo (600 € en 5 años), el teletrabajo cuesta <strong>61,10 € al mes</strong>, unos 3,06 € por día.</p>
<h2>¿Tiene que pagarlo la empresa?</h2>
<p>En España, la Ley 10/2021 de trabajo a distancia reconoce el derecho a que la empresa compense los gastos del trabajo a distancia regular, y deja la forma de calcularlo al convenio o al acuerdo de teletrabajo. Esta calculadora no da una cifra legal: estima tu coste real para que sepas si la compensación que te ofrecen lo cubre.</p>
""",
        "faq": [
            ("¿Cuánto suele pagar una empresa por teletrabajar?", "Depende del convenio o del acuerdo de teletrabajo: hay compensaciones fijas al mes y otras por día de teletrabajo. Compara la tuya con el resultado de esta calculadora."),
            ("¿Cuánto gasta un portátil al día?", "Un portátil con pantalla externa consume unos 100-150 W: en 8 horas son 0,8-1,2 kWh, unos 12-18 céntimos con la luz a 0,15 €/kWh."),
            ("¿Y lo que ahorro por no ir a la oficina?", "Para el ahorro en transporte y comidas usa la calculadora de cuánto ahorro teletrabajando."),
        ],
        "relacionadas": ["cuanto-ahorro-teletrabajo", "coste-ir-a-trabajar", "retribucion-flexible-ahorro"],
    },
    {
        "slug": "pago-guardias-localizadas",
        "titulo": "Pago de guardias localizadas",
        "titulo_seo": "Calculadora de cuánto cobro por las guardias localizadas y las intervenciones",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobras por las guardias localizadas (disponibilidad) y por las horas de intervención, según lo que pague tu convenio.",
        "palabras": ["guardias localizadas cuanto se cobra", "pago guardias disponibilidad", "plus de guardia", "calcular guardias trabajo", "horas de guardia localizada", "retén guardia pago"],
        "intro": "Escribe cuántas horas o días de guardia haces, lo que te pagan por estar disponible y lo que cobras por cada hora de intervención. Verás lo que suman al mes.",
        "campos": [
            {"id": "modo", "etiqueta": "La disponibilidad se paga", "tipo": "opciones", "valor": "dia", "opciones": [("dia", "Por día o turno de guardia"), ("hora", "Por hora de guardia")]},
            {"id": "n", "etiqueta": "Días de guardia al mes", "valor": 7, "unidad": "días", "min": 0, "paso": 1,
             "segun": {"modo": {"dia": "Días de guardia al mes", "hora": "Horas de guardia al mes"}}},
            {"id": "p", "etiqueta": "Pago por día de guardia", "valor": 30, "unidad": "€", "min": 0, "paso": 0.5,
             "segun": {"modo": {"dia": "Pago por día de guardia", "hora": "Pago por hora de guardia"}}},
            {"id": "hi", "etiqueta": "Horas de intervención al mes", "valor": 6, "unidad": "h", "min": 0, "paso": 0.5, "ayuda": "Horas en las que de verdad te han llamado y has trabajado."},
            {"id": "pi", "etiqueta": "Pago por hora de intervención", "valor": 22, "unidad": "€", "min": 0, "paso": 0.5, "ayuda": "Muchos convenios las pagan como horas extra."},
            {"id": "min", "etiqueta": "Mínimo de horas pagadas por cada salida", "valor": 0, "unidad": "h", "min": 0, "paso": 0.5, "ayuda": "Si tu convenio paga un mínimo por cada llamada (por ejemplo, 1 hora), ponlo aquí. Si no, deja 0."},
            {"id": "sal", "etiqueta": "Número de salidas o llamadas al mes", "valor": 4, "unidad": "salidas", "min": 0, "paso": 1, "ayuda": "Solo cuenta si has puesto un mínimo por salida."},
        ],
        "calculo": r"""
var disp = v.n * v.p;
var horasPagadas = v.hi;
if (v.min > 0) horasPagadas = Math.max(v.hi, v.sal * v.min);
var inter = horasPagadas * v.pi;
var total = disp + inter;
return [
  ["Total de guardias al mes", total, "eur"],
  ["Por disponibilidad", disp, "eur"],
  ["Por intervenciones", inter, "eur"],
  ["Horas de intervención pagadas", horasPagadas, "num"],
  ["Al año (12 meses)", total * 12, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se paga una guardia localizada</h2>
<p>En una guardia localizada no estás en el centro de trabajo, pero tienes que estar localizable y listo para acudir o conectarte si te llaman. Normalmente se cobra de dos formas a la vez:</p>
<ul>
<li><strong>Disponibilidad</strong>: una cantidad fija por día, por semana o por hora de guardia, aunque no te llamen.</li>
<li><strong>Intervención</strong>: las horas en que de verdad trabajas, que muchos convenios pagan como horas extra y a veces con un mínimo por salida.</li>
</ul>
<code class="formula">total = días u horas de guardia × pago por disponibilidad + horas de intervención × pago por hora</code>
<h2>Ejemplo</h2>
<p>7 días de guardia a 30 € son 210 €. Con 6 horas de intervención a 22 € se suman 132 €: en total, <strong>342 € al mes</strong>.</p>
<p>Las cantidades dependen del convenio colectivo o del acuerdo con la empresa. Las horas de intervención cuentan como tiempo de trabajo; el tiempo de disponibilidad sin intervenir, en general, no.</p>
""",
        "faq": [
            ("¿La guardia localizada cuenta como horas trabajadas?", "En general, solo cuentan como tiempo de trabajo las horas de intervención. Si las restricciones de la guardia son muy fuertes (tienes que presentarte en pocos minutos), los tribunales pueden considerarla tiempo de trabajo."),
            ("¿Cuánto se paga una guardia?", "No hay una cifra general: la fija tu convenio o tu contrato. Busca en el convenio el plus de disponibilidad o de guardia."),
            ("¿Las intervenciones son horas extra?", "Si con ellas superas tu jornada, sí. Muchos convenios las pagan directamente al precio de la hora extra."),
        ],
        "relacionadas": ["horas-extra", "plus-nocturnidad", "festivos-trabajados-descanso"],
    },
    {
        "slug": "brecha-salarial",
        "titulo": "Brecha salarial",
        "titulo_seo": "Calculadora de la brecha salarial entre hombres y mujeres (o entre dos grupos)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la brecha salarial entre dos grupos en porcentaje y en euros, por ejemplo entre hombres y mujeres, a partir de sus sueldos medios.",
        "palabras": ["brecha salarial calculo", "calcular brecha salarial genero", "brecha salarial hombres mujeres formula", "registro retributivo brecha 25%", "diferencia salarial porcentaje", "auditoria retributiva brecha"],
        "intro": "Escribe el sueldo medio (o mediano) de cada grupo. Verás la brecha en porcentaje, la diferencia en euros y cuántos días al año trabaja gratis el grupo que cobra menos.",
        "campos": [
            {"id": "a", "etiqueta": "Sueldo medio del grupo que se toma como referencia (por ejemplo, hombres)", "valor": 28000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "b", "etiqueta": "Sueldo medio del otro grupo (por ejemplo, mujeres)", "valor": 23500, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
if (!(v.a > 0) || !(v.b >= 0)) return "Escribe los dos sueldos medios; el de referencia tiene que ser mayor que 0.";
var dif = v.a - v.b;
var brecha = dif / v.a * 100;
var res = [
  ["Brecha salarial", brecha, "pct"],
  ["Diferencia al año", dif, "eur"],
  ["Diferencia al mes (12 pagas)", dif / 12, "eur"],
];
if (dif > 0) res.push(["Días al año que el segundo grupo trabaja «gratis»", 365 * brecha / 100, "int"]);
res.push(["Lo que cobra el segundo grupo por cada 100 € del primero", v.b / v.a * 100, "eur"]);
var sup = Math.max(v.a, v.b) / Math.min(v.a, v.b) - 1;
if (Math.min(v.a, v.b) > 0 && sup >= 0.25) res.push(["Aviso", "Un sueldo medio supera al otro en un 25 % o más: en España, una empresa de 50 o más trabajadores debe justificarlo en el registro salarial", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La brecha salarial se expresa como la diferencia entre los dos sueldos medios dividida entre el sueldo del grupo de referencia (en la brecha de género, el de los hombres).</p>
<code class="formula">brecha (%) = (sueldo de referencia − sueldo del otro grupo) / sueldo de referencia × 100</code>
<p>Un resultado positivo significa que el segundo grupo cobra menos; uno negativo, que cobra más. Puedes usar la media o la mediana: la mediana se ve menos afectada por unos pocos sueldos muy altos.</p>
<h2>Ejemplo</h2>
<p>Si los hombres cobran de media 28.000 € y las mujeres 23.500 €, la diferencia es de 4.500 € y la brecha, 4.500 / 28.000 = <strong>16,07 %</strong>. Es como si ellas trabajaran gratis unos 59 días al año.</p>
<h2>El umbral del 25 %</h2>
<p>En España, el artículo 28.3 del Estatuto de los Trabajadores obliga a las empresas de al menos 50 trabajadores a incluir en el registro salarial una justificación cuando el promedio de las retribuciones de un sexo supera al del otro en un 25 % o más. Ojo: ese 25 % se mide sobre el sueldo más bajo, no sobre el de referencia, así que equivale a una brecha del 20 % calculada como arriba. La brecha bruta no prueba por sí sola una discriminación: para eso hay que comparar trabajos de igual valor.</p>
""",
        "faq": [
            ("¿La brecha salarial significa que cobran distinto por el mismo trabajo?", "No necesariamente. La brecha bruta compara sueldos medios de todo un grupo e incluye diferencias de puesto, jornada y antigüedad. Para saber si hay discriminación hay que comparar trabajos de igual valor."),
            ("¿Media o mediana?", "Las dos sirven. La mediana es el sueldo del que está justo en medio y no se dispara con unos pocos sueldos muy altos."),
            ("¿Con sueldo por hora o anual?", "Para comparar grupos con distinta jornada (por ejemplo, con mucho tiempo parcial) es mejor usar el sueldo por hora; si no, la brecha anual mezcla sueldo y horas."),
        ],
        "relacionadas": ["comparar-ofertas-trabajo", "subida-salarial", "equivalente-tiempo-completo"],
    },
    {
        "slug": "horas-trabajo-mes",
        "titulo": "Horas de trabajo en un mes",
        "titulo_seo": "Calculadora de horas de trabajo de un mes según los días laborables",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántos días laborables y horas de trabajo tiene un mes concreto según tu jornada, los días que trabajas y los festivos.",
        "palabras": ["horas laborables mes", "cuantas horas se trabajan al mes", "horas de trabajo en enero", "dias laborables del mes", "horas mensuales jornada completa", "calcular horas trabajo mes"],
        "intro": "Elige el mes y el año, tu jornada diaria y los festivos que caen en días de trabajo. Verás los días laborables y las horas de ese mes.",
        "campos": [
            {"id": "mes", "etiqueta": "Mes", "tipo": "opciones", "valor": 1, "opciones": [(1, "Enero"), (2, "Febrero"), (3, "Marzo"), (4, "Abril"), (5, "Mayo"), (6, "Junio"), (7, "Julio"), (8, "Agosto"), (9, "Septiembre"), (10, "Octubre"), (11, "Noviembre"), (12, "Diciembre")]},
            {"id": "anio", "etiqueta": "Año", "valor": 2027, "min": 1900, "max": 2200, "paso": 1},
            {"id": "dias", "etiqueta": "Días que trabajas", "tipo": "opciones", "valor": 5, "opciones": [(5, "De lunes a viernes"), (6, "De lunes a sábado"), (7, "Todos los días")]},
            {"id": "h", "etiqueta": "Horas de trabajo al día", "valor": 8, "unidad": "h", "min": 0, "max": 24, "paso": 0.25},
            {"id": "fest", "etiqueta": "Festivos que caen en tus días de trabajo", "valor": 2, "unidad": "días", "min": 0, "paso": 1, "ayuda": "En enero de 2027, por ejemplo, el 1 (viernes) y el 6 (miércoles) son festivos nacionales."},
            {"id": "vac", "etiqueta": "Días de vacaciones o permiso ese mes", "valor": 0, "unidad": "días laborables", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var y = Math.round(v.anio), m = Math.round(v.mes);
if (!(y >= 1900 && y <= 2200)) return "Escribe un año entre 1900 y 2200.";
var total = new Date(Date.UTC(y, m, 0)).getUTCDate();
var lab = 0, findes = 0;
for (var d = 1; d <= total; d++) {
  var w = new Date(Date.UTC(y, m - 1, d)).getUTCDay(); // 0 domingo, 6 sábado
  var trabaja = v.dias === 7 || (v.dias === 6 && w !== 0) || (v.dias === 5 && w !== 0 && w !== 6);
  if (trabaja) lab++; else findes++;
}
var efectivos = lab - v.fest - v.vac;
if (efectivos < 0) return "Los festivos y las vacaciones suman más días que los laborables del mes.";
return [
  ["Horas de trabajo en el mes", efectivos * v.h, "horas"],
  ["Días de trabajo efectivos", efectivos, "int"],
  ["Días laborables antes de festivos y vacaciones", lab, "int"],
  ["Días de descanso semanal", findes, "int"],
  ["Días del mes", total, "int"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Contamos los días del mes que caen en tus días de trabajo (de lunes a viernes, de lunes a sábado o todos), restamos los festivos que caen en esos días y las vacaciones, y multiplicamos por las horas de tu jornada.</p>
<code class="formula">horas del mes = (días laborables − festivos − vacaciones) × horas al día</code>
<h2>Ejemplo</h2>
<p>Enero de 2027 empieza en viernes y tiene 21 días de lunes a viernes. Si restamos los festivos del 1 y el 6, quedan 19 días: con jornadas de 8 horas son <strong>152 horas</strong>.</p>
<p>Los festivos dependen de tu comunidad autónoma y de tu municipio: consulta el calendario laboral oficial y cuenta solo los que caen en tus días de trabajo.</p>
""",
        "faq": [
            ("¿Cuántas horas se trabajan al mes con jornada completa?", "Con 40 horas semanales, de media unas 173 horas (40 × 52 / 12), pero cada mes cambia según sus días laborables y sus festivos: entre unas 150 y 184 horas."),
            ("¿Cuentan los festivos que caen en sábado?", "Solo si trabajas los sábados. Si trabajas de lunes a viernes, un festivo en sábado no te quita horas."),
            ("¿Sirve para calcular la nómina por horas?", "Sí: multiplica las horas del mes por tu precio por hora. Si cobras un sueldo mensual fijo, no cambia con las horas del mes."),
        ],
        "relacionadas": ["jornada-anual-horas", "dias-laborables-hasta", "horas-trabajadas-semana", "sueldo-por-hora"],
    },
    {
        "slug": "enps-satisfaccion-empleados",
        "titulo": "Calculadora de eNPS",
        "titulo_seo": "Calculadora de eNPS: índice de satisfacción de los empleados",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el eNPS (Employee Net Promoter Score) de tu plantilla a partir de las respuestas de 0 a 10 de una encuesta, con su interpretación.",
        "palabras": ["calcular enps", "enps formula", "employee net promoter score", "indice satisfaccion empleados", "encuesta enps resultado", "que es un buen enps"],
        "intro": "Escribe cuántas personas han respondido 9 o 10 (promotores), 7 u 8 (pasivos) y de 0 a 6 (detractores). Verás el eNPS y qué significa.",
        "campos": [
            {"id": "p", "etiqueta": "Promotores (respuestas 9 y 10)", "valor": 25, "unidad": "personas", "min": 0, "paso": 1},
            {"id": "n", "etiqueta": "Pasivos (respuestas 7 y 8)", "valor": 15, "unidad": "personas", "min": 0, "paso": 1},
            {"id": "d", "etiqueta": "Detractores (respuestas de 0 a 6)", "valor": 10, "unidad": "personas", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var t = v.p + v.n + v.d;
if (!(t > 0)) return "Escribe cuántas personas han respondido en cada grupo.";
var pp = v.p / t * 100, pd = v.d / t * 100;
var e = pp - pd;
var ver;
if (e < 0) ver = "Negativo: hay más detractores que promotores; conviene investigar las causas";
else if (e < 10) ver = "Aceptable, pero mejorable";
else if (e < 30) ver = "Bueno";
else if (e < 50) ver = "Muy bueno";
else ver = "Excelente";
return [
  ["eNPS", e, "num"],
  ["Valoración", ver, "texto"],
  ["Promotores", pp, "pct"],
  ["Pasivos", v.n / t * 100, "pct"],
  ["Detractores", pd, "pct"],
  ["Respuestas", t, "int"],
];
""",
        "explicacion": """
<h2>Qué es el eNPS</h2>
<p>El eNPS mide si tu plantilla recomendaría la empresa como lugar para trabajar. Se hace una sola pregunta: «Del 0 al 10, ¿con qué probabilidad recomendarías esta empresa a un amigo como lugar de trabajo?». Las respuestas se agrupan en promotores (9-10), pasivos (7-8) y detractores (0-6).</p>
<code class="formula">eNPS = % de promotores − % de detractores</code>
<p>El resultado va de −100 (todos detractores) a +100 (todos promotores). Los pasivos no suman ni restan, pero cuentan en el total.</p>
<h2>Ejemplo</h2>
<p>Con 25 promotores, 15 pasivos y 10 detractores (50 respuestas), hay un 50 % de promotores y un 20 % de detractores: el eNPS es <strong>+30</strong>.</p>
<p>Las valoraciones de la calculadora son orientativas: no hay una escala oficial. Lo más útil es comparar tu eNPS con el de encuestas anteriores y ver si sube o baja.</p>
""",
        "faq": [
            ("¿Qué es un buen eNPS?", "Cualquier valor positivo indica más promotores que detractores. Por encima de +10 se suele considerar bueno y por encima de +30, muy bueno, aunque depende del sector y del país."),
            ("¿Por qué no cuentan los pasivos?", "No suman ni restan, pero sí cuentan en el total de respuestas: si hay muchos pasivos, los porcentajes de promotores y detractores bajan."),
            ("¿Cada cuánto hacer la encuesta?", "Muchas empresas la hacen cada trimestre o cada semestre. Debe ser anónima para que las respuestas sean sinceras."),
        ],
        "relacionadas": ["tasa-absentismo", "coste-rotacion-empleado", "productividad-por-hora"],
    },
    {
        "slug": "tasa-rotacion-personal",
        "titulo": "Tasa de rotación de personal",
        "titulo_seo": "Calculadora de la tasa de rotación de personal mensual y anual",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la tasa de rotación de personal de tu empresa en un mes, un trimestre o un año a partir de la plantilla y de las bajas.",
        "palabras": ["tasa de rotacion de personal", "formula rotacion de personal", "indice de rotacion empleados", "calcular rotacion plantilla", "turnover empleados", "rotacion anual personal"],
        "intro": "Escribe la plantilla al principio y al final del periodo y cuántas personas se han ido. Verás la tasa de rotación y su equivalente anual.",
        "campos": [
            {"id": "ini", "etiqueta": "Empleados al principio del periodo", "valor": 100, "unidad": "personas", "min": 0, "paso": 1},
            {"id": "fin", "etiqueta": "Empleados al final del periodo", "valor": 104, "unidad": "personas", "min": 0, "paso": 1},
            {"id": "bajas", "etiqueta": "Bajas en el periodo (despidos, dimisiones, fin de contrato)", "valor": 3, "unidad": "personas", "min": 0, "paso": 1},
            {"id": "per", "etiqueta": "Periodo", "tipo": "opciones", "valor": 12, "opciones": [(12, "Un mes"), (4, "Un trimestre"), (2, "Un semestre"), (1, "Un año")]},
        ],
        "calculo": r"""
var media = (v.ini + v.fin) / 2;
if (!(media > 0)) return "La plantilla tiene que ser mayor que 0.";
var tasa = v.bajas / media * 100;
var anual = tasa * v.per;
var res = [
  ["Tasa de rotación del periodo", tasa, "pct"],
  ["Plantilla media", media, "num"],
];
if (v.per !== 1) res.push(["Equivalente anual (aproximado)", anual, "pct"]);
res.push(["Retención (quienes siguen de los que había)", v.ini > 0 ? Math.max(0, (v.ini - v.bajas) / v.ini * 100) : 0, "pct"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La fórmula más usada divide las bajas del periodo entre la plantilla media (la media entre los empleados al principio y al final).</p>
<code class="formula">rotación (%) = bajas / ((plantilla inicial + plantilla final) / 2) × 100</code>
<p>Para comparar periodos distintos, la calculadora da también un equivalente anual multiplicando la tasa por el número de periodos que hay en un año (12 meses, 4 trimestres o 2 semestres). Es una aproximación: si la rotación tiene temporadas, la anual real puede ser distinta.</p>
<h2>Ejemplo</h2>
<p>Con 100 empleados al principio del mes, 104 al final y 3 bajas, la plantilla media es 102 y la rotación del mes, 3 / 102 = <strong>2,94 %</strong>, unos 35 % al año.</p>
<p>La retención indica qué parte de los empleados que había al principio sigue al final (suponiendo que las bajas son de ellos y no de los recién llegados).</p>
""",
        "faq": [
            ("¿Qué tasa de rotación es normal?", "Depende mucho del sector: en hostelería, comercio o atención al cliente son habituales tasas anuales altas, y en sectores industriales o en la Administración, bajas. Compárala con tu propio histórico y con empresas parecidas."),
            ("¿Cuento las jubilaciones y los fines de contrato?", "En la rotación total, sí: cuenta todas las bajas. Si quieres medir solo la rotación voluntaria, pon solo las dimisiones."),
            ("¿Cuánto cuesta la rotación?", "Para estimar el coste de sustituir a una persona usa la calculadora del coste de reemplazar a un empleado."),
        ],
        "relacionadas": ["coste-rotacion-empleado", "tasa-absentismo", "enps-satisfaccion-empleados"],
    },
    {
        "slug": "semana-laboral-4-dias",
        "titulo": "Semana laboral de 4 días",
        "titulo_seo": "Calculadora de la semana laboral de 4 días: sueldo por hora y horas libres",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Compara tu jornada actual con una semana de 4 días: sueldo por hora, horas al día y días libres que ganas al año.",
        "palabras": ["semana laboral 4 dias", "jornada de 4 dias sueldo", "semana de 32 horas", "trabajar 4 dias a la semana", "4 dias 10 horas", "semana 4 dias calculadora"],
        "intro": "Escribe tu sueldo y tu jornada actual, y las horas y el sueldo que tendrías con la semana de 4 días. Verás cómo cambian el sueldo por hora y tu tiempo libre.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo bruto anual actual", "valor": 30000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "h", "etiqueta": "Horas a la semana ahora", "valor": 40, "unidad": "h", "min": 1, "paso": 0.5},
            {"id": "d", "etiqueta": "Días de trabajo a la semana ahora", "valor": 5, "unidad": "días", "min": 1, "max": 7, "paso": 1},
            {"id": "h4", "etiqueta": "Horas a la semana con 4 días", "valor": 32, "unidad": "h", "min": 1, "paso": 0.5, "ayuda": "32 si se reduce la jornada; 40 si se concentran las mismas horas en 4 días."},
            {"id": "ps", "etiqueta": "Sueldo con la semana de 4 días", "valor": 100, "unidad": "% del actual", "min": 0, "paso": 1},
            {"id": "sem", "etiqueta": "Semanas trabajadas al año", "valor": 46, "unidad": "semanas", "min": 1, "max": 52, "paso": 1},
        ],
        "calculo": r"""
if (!(v.s > 0)) return "Escribe tu sueldo.";
var s4 = v.s * v.ps / 100;
var ph = v.s / (v.h * v.sem), ph4 = s4 / (v.h4 * v.sem);
return [
  ["Sueldo por hora con 4 días", ph4, "eur"],
  ["Sueldo por hora ahora", ph, "eur"],
  ["Cambio del sueldo por hora", (ph4 / ph - 1) * 100, "pct"],
  ["Horas al día con 4 días", v.h4 / 4, "horas"],
  ["Horas al día ahora", v.h / v.d, "horas"],
  ["Días libres más al año", (v.d - 4) * v.sem, "int"],
  ["Horas de trabajo menos al año", (v.h - v.h4) * v.sem, "horas"],
  ["Sueldo anual con 4 días", s4, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El sueldo por hora es el sueldo anual entre las horas trabajadas al año (horas semanales × semanas trabajadas). Lo calculamos con tu jornada actual y con la semana de 4 días para compararlos.</p>
<code class="formula">sueldo por hora = sueldo anual / (horas semanales × semanas trabajadas)</code>
<p>Hay dos modelos habituales de semana de 4 días: <strong>reducir la jornada</strong> (por ejemplo, de 40 a 32 horas, con el mismo sueldo o con una parte) o <strong>concentrar las mismas horas</strong> en 4 días más largos (4 × 10 horas).</p>
<h2>Ejemplo</h2>
<p>Con 30.000 € al año y 40 horas en 5 días durante 46 semanas, cobras 16,30 € por hora. Si pasas a 32 horas en 4 días con el mismo sueldo, cobras 20,38 € por hora (un <strong>25 % más</strong>), trabajas 8 horas al día y ganas 46 días libres al año.</p>
""",
        "faq": [
            ("¿La semana de 4 días es obligatoria en España?", "No. Se aplica solo si la empresa la ofrece o se pacta en el convenio. Ha habido programas piloto, pero no es un derecho general."),
            ("¿Y si me bajan el sueldo en proporción?", "Pon en el sueldo el porcentaje proporcional (80 % para pasar de 40 a 32 horas): el sueldo por hora se queda igual y solo ganas tiempo libre."),
            ("¿Cuatro días de 10 horas es mejor?", "Ganas un día libre a la semana sin perder sueldo, pero las jornadas son largas. El sueldo por hora no cambia."),
        ],
        "relacionadas": ["reduccion-jornada-sueldo", "sueldo-por-hora", "equivalente-tiempo-completo", "jornada-anual-horas"],
    },
    {
        "slug": "roi-formacion-empleados",
        "titulo": "Rentabilidad (ROI) de la formación de empleados",
        "titulo_seo": "Calculadora del ROI de un curso de formación para la plantilla",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el retorno de la inversión (ROI) de una formación para empleados, contando el precio del curso y las horas de trabajo que se dedican.",
        "palabras": ["roi formacion empleados", "rentabilidad de la formacion", "retorno inversion formacion", "calcular roi curso", "coste formacion plantilla", "roi capacitacion"],
        "intro": "Escribe el precio del curso, cuántas personas lo hacen, las horas que dedican y el beneficio que esperas al año por persona. Verás el ROI y cuándo se recupera la inversión.",
        "campos": [
            {"id": "c", "etiqueta": "Precio del curso por persona", "valor": 400, "unidad": "€", "min": 0, "paso": 10},
            {"id": "n", "etiqueta": "Personas que lo hacen", "valor": 10, "unidad": "personas", "min": 1, "paso": 1},
            {"id": "h", "etiqueta": "Horas de formación por persona (en horario de trabajo)", "valor": 20, "unidad": "h", "min": 0, "paso": 1},
            {"id": "ch", "etiqueta": "Coste por hora de cada empleado para la empresa", "valor": 25, "unidad": "€/h", "min": 0, "paso": 0.5, "ayuda": "Sueldo bruto más Seguridad Social, entre las horas que trabaja al año."},
            {"id": "otros", "etiqueta": "Otros gastos (sala, viajes, materiales)", "valor": 0, "unidad": "€", "min": 0, "paso": 50},
            {"id": "b", "etiqueta": "Beneficio esperado al año por persona", "valor": 1500, "unidad": "€", "min": 0, "paso": 50, "ayuda": "Más ventas, menos errores, horas ahorradas… expresado en euros."},
            {"id": "anios", "etiqueta": "Años que dura el efecto", "valor": 1, "unidad": "años", "min": 0.25, "paso": 0.25},
        ],
        "calculo": r"""
var coste = v.c * v.n + v.h * v.ch * v.n + v.otros;
if (!(coste > 0)) return "El coste total de la formación tiene que ser mayor que 0.";
var benAnual = v.b * v.n;
var ben = benAnual * v.anios;
var res = [
  ["ROI", (ben - coste) / coste * 100, "pct"],
  ["Coste total de la formación", coste, "eur"],
  ["Coste de las horas de trabajo dedicadas", v.h * v.ch * v.n, "eur"],
  ["Beneficio total", ben, "eur"],
  ["Beneficio neto", ben - coste, "eur"],
];
if (benAnual > 0) res.push(["Meses para recuperar la inversión", coste / (benAnual / 12), "meses"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coste de una formación no es solo el precio del curso: también cuentan las horas en que la plantilla no está trabajando y los gastos de organización.</p>
<code class="formula">coste = precio × personas + horas × coste por hora × personas + otros gastos</code>
<code class="formula">ROI (%) = (beneficio − coste) / coste × 100</code>
<p>El beneficio es lo más difícil de estimar: puede salir de más ventas, menos errores, menos rotación o tareas que se hacen en menos tiempo. Ponlo en euros por persona y año.</p>
<h2>Ejemplo</h2>
<p>Un curso de 400 € para 10 personas, con 20 horas cada una a 25 €/h, cuesta 4.000 + 5.000 = 9.000 €. Si cada persona aporta 1.500 € más al año, el beneficio es de 15.000 €: el ROI es del <strong>66,67 %</strong> y la inversión se recupera en unos 7 meses.</p>
""",
        "faq": [
            ("¿Qué es un buen ROI de formación?", "Cualquier ROI positivo significa que la formación devuelve más de lo que cuesta. Lo importante es estimar el beneficio con prudencia y medirlo después."),
            ("¿Se puede bonificar la formación?", "En España, las empresas pueden bonificar parte de la formación en las cotizaciones a través de FUNDAE. Si la bonificas, resta la bonificación por persona del precio del curso."),
            ("¿Cuento las horas si la formación es fuera del horario?", "Si no se pagan, no. Pon 0 en las horas de formación."),
        ],
        "relacionadas": ["coste-empleado", "productividad-por-hora", "coste-rotacion-empleado"],
    },
    {
        "slug": "coste-vacante-sin-cubrir",
        "titulo": "Coste de un puesto sin cubrir",
        "titulo_seo": "Calculadora del coste de una vacante sin cubrir para la empresa",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto pierde la empresa cada día que un puesto está vacante: producción perdida, horas extra de otros y sueldo que se ahorra.",
        "palabras": ["coste de una vacante", "cost of vacancy", "coste puesto sin cubrir", "cuanto cuesta una vacante", "coste vacante dia", "tiempo de contratacion coste"],
        "intro": "Escribe lo que aporta el puesto al año, cuántos días lleva sin cubrir y lo que pagas en horas extra para suplirlo. Verás el coste por día y el total.",
        "campos": [
            {"id": "val", "etiqueta": "Lo que aporta el puesto al año (ingresos o producción)", "valor": 60000, "unidad": "€", "min": 0, "paso": 1000, "ayuda": "Si no lo sabes, una estimación habitual es entre 1,5 y 3 veces su sueldo bruto."},
            {"id": "dl", "etiqueta": "Días laborables al año", "valor": 220, "unidad": "días", "min": 1, "max": 365, "paso": 1},
            {"id": "dv", "etiqueta": "Días laborables que el puesto está vacante", "valor": 45, "unidad": "días", "min": 0, "paso": 1},
            {"id": "he", "etiqueta": "Horas extra semanales de otros para cubrirlo", "valor": 5, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "phe", "etiqueta": "Coste de cada hora extra para la empresa", "valor": 20, "unidad": "€/h", "min": 0, "paso": 0.5},
            {"id": "coste", "etiqueta": "Coste anual del puesto para la empresa (sueldo + Seguridad Social)", "valor": 35000, "unidad": "€", "min": 0, "paso": 500, "ayuda": "Es lo que te ahorras mientras el puesto está vacío."},
        ],
        "calculo": r"""
if (!(v.dl > 0)) return "Los días laborables al año tienen que ser mayores que 0.";
var porDia = v.val / v.dl;
var perdido = porDia * v.dv;
var extra = v.dv / 5 * v.he * v.phe;
var ahorro = v.coste / v.dl * v.dv;
var neto = perdido + extra - ahorro;
return [
  ["Coste neto de la vacante", neto, "eur"],
  ["Producción o ingresos perdidos", perdido, "eur"],
  ["Coste de las horas extra", extra, "eur"],
  ["Sueldo que se ahorra", -ahorro, "eur"],
  ["Coste neto por día de vacante", v.dv > 0 ? neto / v.dv : porDia + v.he / 5 * v.phe - v.coste / v.dl, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Mientras un puesto está vacante, la empresa deja de ingresar o producir lo que aporta esa persona y suele pagar horas extra a otros para cubrir parte del trabajo. A cambio, se ahorra su sueldo.</p>
<code class="formula">coste = aportación diaria × días vacante + horas extra − coste diario del puesto × días vacante</code>
<p>La aportación diaria es lo que aporta el puesto al año entre los días laborables. Las horas extra se cuentan por semanas de vacante (días laborables / 5).</p>
<h2>Ejemplo</h2>
<p>Un puesto que aporta 60.000 € al año (272,73 € por día laborable) y está vacante 45 días deja de generar 12.272,73 €. Si se pagan 5 horas extra semanales a 20 € durante 9 semanas (900 €) y se ahorran 7.159,09 € de sueldo, el coste neto es de <strong>6.013,64 €</strong>, unos 134 € por día.</p>
<p>Si el resultado es negativo, el puesto aporta menos de lo que cuesta o la estimación de su aportación es demasiado baja.</p>
""",
        "faq": [
            ("¿Cómo sé lo que aporta un puesto?", "En puestos comerciales, por las ventas. En otros, una regla habitual es estimarlo entre 1,5 y 3 veces el sueldo bruto, o dividir los ingresos de la empresa entre la plantilla."),
            ("¿Incluye el coste de contratar?", "No. Los anuncios, las agencias y las horas de selección se calculan en la calculadora del coste por contratación."),
            ("¿Por qué restar el sueldo?", "Porque mientras el puesto está vacío no se paga. Lo que de verdad cuesta la vacante es la diferencia entre lo que deja de aportar y lo que se ahorra."),
        ],
        "relacionadas": ["coste-por-contratacion", "coste-rotacion-empleado", "coste-empleado"],
    },
    {
        "slug": "coste-por-contratacion",
        "titulo": "Coste por contratación",
        "titulo_seo": "Calculadora del coste por contratación (cost per hire)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el coste medio de cada contratación sumando anuncios, agencias, pruebas y las horas que dedica tu equipo a seleccionar.",
        "palabras": ["coste por contratacion", "cost per hire", "cuanto cuesta contratar a un empleado", "coste proceso de seleccion", "coste reclutamiento", "calcular coste seleccion personal"],
        "intro": "Escribe lo que has gastado en el proceso de selección y cuántas personas has contratado. Verás el coste medio de cada contratación.",
        "campos": [
            {"id": "anu", "etiqueta": "Anuncios y portales de empleo", "valor": 600, "unidad": "€", "min": 0, "paso": 50},
            {"id": "ag", "etiqueta": "Agencias o headhunters", "valor": 0, "unidad": "€", "min": 0, "paso": 100},
            {"id": "h", "etiqueta": "Horas internas dedicadas (cribar, entrevistar, decidir)", "valor": 40, "unidad": "h", "min": 0, "paso": 1},
            {"id": "ch", "etiqueta": "Coste por hora de quienes seleccionan", "valor": 30, "unidad": "€/h", "min": 0, "paso": 0.5},
            {"id": "otros", "etiqueta": "Otros gastos (pruebas, viajes, acogida)", "valor": 200, "unidad": "€", "min": 0, "paso": 50},
            {"id": "n", "etiqueta": "Personas contratadas", "valor": 2, "unidad": "personas", "min": 1, "paso": 1},
            {"id": "sb", "etiqueta": "Sueldo bruto anual medio de los contratados (opcional)", "valor": 25000, "unidad": "€", "min": 0, "paso": 500},
        ],
        "calculo": r"""
if (!(v.n >= 1)) return "Tiene que haber al menos una persona contratada.";
var interno = v.h * v.ch;
var externo = v.anu + v.ag + v.otros;
var total = interno + externo;
var res = [
  ["Coste por contratación", total / v.n, "eur"],
  ["Coste total del proceso", total, "eur"],
  ["Costes internos (horas del equipo)", interno, "eur"],
  ["Costes externos", externo, "eur"],
];
if (v.sb > 0) res.push(["Coste por contratación sobre el sueldo anual", total / v.n / v.sb * 100, "pct"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coste por contratación suma todo lo que cuesta un proceso de selección y lo divide entre las personas contratadas.</p>
<code class="formula">coste por contratación = (costes externos + horas internas × coste por hora) / contrataciones</code>
<ul>
<li><strong>Externos</strong>: anuncios, portales de empleo, agencias, pruebas, viajes de los candidatos.</li>
<li><strong>Internos</strong>: el tiempo de las personas que criban currículos, entrevistan y deciden, valorado a su coste por hora.</li>
</ul>
<h2>Ejemplo</h2>
<p>Con 600 € de anuncios, 40 horas internas a 30 €/h (1.200 €) y 200 € de otros gastos, el proceso cuesta 2.000 €. Si has contratado a 2 personas, cada contratación cuesta <strong>1.000 €</strong>, un 4 % de un sueldo de 25.000 €.</p>
""",
        "faq": [
            ("¿Cuánto cuesta contratar a una persona?", "Depende mucho del puesto: un perfil sencillo con anuncios gratuitos puede costar unos cientos de euros, y un directivo con headhunter, una parte importante de su sueldo anual."),
            ("¿Se incluye la formación inicial?", "Hay empresas que la incluyen y otras que no. Si quieres contarla, súmala en otros gastos."),
            ("¿Y el tiempo que el puesto está vacío?", "Eso es el coste de la vacante: calcúlalo aparte con la calculadora del coste de un puesto sin cubrir."),
        ],
        "relacionadas": ["coste-vacante-sin-cubrir", "coste-rotacion-empleado", "tasa-rotacion-personal"],
    },
    {
        "slug": "ingresos-por-empleado",
        "titulo": "Ingresos y beneficio por empleado",
        "titulo_seo": "Calculadora de ingresos y beneficio por empleado de una empresa",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula los ingresos, el beneficio y el coste de personal por empleado de una empresa, y qué parte de los ingresos se va en sueldos.",
        "palabras": ["ingresos por empleado", "facturacion por empleado", "beneficio por empleado", "revenue per employee", "productividad por empleado empresa", "gastos de personal sobre ventas"],
        "intro": "Escribe la facturación, el beneficio y los gastos de personal de la empresa, y cuántos empleados tiene. Verás cuánto genera y cuesta cada uno.",
        "campos": [
            {"id": "ing", "etiqueta": "Ingresos anuales (facturación)", "valor": 2000000, "unidad": "€", "min": 0, "paso": 10000},
            {"id": "ben", "etiqueta": "Beneficio neto anual", "valor": 150000, "unidad": "€", "paso": 1000},
            {"id": "gp", "etiqueta": "Gastos de personal anuales (sueldos y Seguridad Social)", "valor": 700000, "unidad": "€", "min": 0, "paso": 1000},
            {"id": "n", "etiqueta": "Empleados (equivalentes a tiempo completo)", "valor": 20, "unidad": "empleados", "min": 0.5, "paso": 0.5},
        ],
        "calculo": r"""
if (!(v.n > 0)) return "El número de empleados tiene que ser mayor que 0.";
var res = [
  ["Ingresos por empleado", v.ing / v.n, "eur"],
  ["Beneficio por empleado", v.ben / v.n, "eur"],
  ["Coste de personal por empleado", v.gp / v.n, "eur"],
];
if (v.ing > 0) {
  res.push(["Gastos de personal sobre ingresos", v.gp / v.ing * 100, "pct"]);
  res.push(["Margen neto", v.ben / v.ing * 100, "pct"]);
}
if (v.gp > 0) res.push(["Ingresos por cada euro de coste de personal", v.ing / v.gp, "num"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se divide cada magnitud entre el número de empleados. Para que la comparación sea justa, cuenta los empleados a tiempo parcial en proporción (dos medias jornadas son un empleado equivalente).</p>
<code class="formula">ingresos por empleado = ingresos / empleados</code>
<code class="formula">peso del personal = gastos de personal / ingresos × 100</code>
<h2>Ejemplo</h2>
<p>Una empresa con 2 millones de facturación, 150.000 € de beneficio, 700.000 € de gastos de personal y 20 empleados ingresa <strong>100.000 € por empleado</strong>, gana 7.500 € por empleado y dedica el 35 % de los ingresos al personal.</p>
<p>Estas cifras solo tienen sentido comparadas con empresas del mismo sector: una consultora y un supermercado tienen ingresos por empleado muy distintos.</p>
""",
        "faq": [
            ("¿Qué son los empleados equivalentes a tiempo completo?", "La suma de las jornadas de la plantilla expresada en jornadas completas. Puedes calcularlo con la calculadora del equivalente a tiempo completo."),
            ("¿Dónde encuentro estos datos?", "En la cuenta de pérdidas y ganancias de la empresa: importe neto de la cifra de negocios, gastos de personal y resultado del ejercicio."),
            ("¿Puede salir negativo el beneficio por empleado?", "Sí, si la empresa tiene pérdidas. Escribe el beneficio con signo menos."),
        ],
        "relacionadas": ["productividad-por-hora", "equivalente-tiempo-completo", "coste-empleado"],
    },
    {
        "slug": "horas-extra-o-contratar",
        "titulo": "¿Horas extra o contratar a alguien?",
        "titulo_seo": "Calculadora: pagar horas extra o contratar a otra persona, qué sale más barato",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Compara lo que cuesta cubrir trabajo con horas extra de la plantilla o contratando a una persona nueva, y a partir de cuántas horas compensa contratar.",
        "palabras": ["horas extra o contratar", "compensa contratar o pagar horas extra", "coste horas extra vs nuevo empleado", "contratar media jornada o horas extra", "cuando contratar otro empleado"],
        "intro": "Escribe cuántas horas extra hacen falta a la semana y lo que cuestan, y lo que costaría contratar a alguien. Verás qué opción es más barata.",
        "campos": [
            {"id": "h", "etiqueta": "Horas extra necesarias a la semana", "valor": 15, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "ph", "etiqueta": "Coste de cada hora extra para la empresa", "valor": 22, "unidad": "€/h", "min": 0, "paso": 0.5, "ayuda": "Precio de la hora extra más la Seguridad Social que paga la empresa por ella."},
            {"id": "sem", "etiqueta": "Semanas al año con esa necesidad", "valor": 46, "unidad": "semanas", "min": 1, "max": 52, "paso": 1},
            {"id": "cn", "etiqueta": "Coste anual de la persona nueva (sueldo + Seguridad Social)", "valor": 14000, "unidad": "€", "min": 0, "paso": 500, "ayuda": "Con la jornada que contratarías: por ejemplo, una media jornada."},
            {"id": "cc", "etiqueta": "Coste único de contratar y formar", "valor": 1000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var cHe = v.h * v.ph * v.sem;
var cNuevo1 = v.cn + v.cc;
var res = [
  ["Horas extra al año", cHe, "eur"],
  ["Contratar: primer año", cNuevo1, "eur"],
  ["Contratar: años siguientes", v.cn, "eur"],
  ["Diferencia el primer año (horas extra − contratar)", cHe - cNuevo1, "eur"],
];
if (v.ph > 0) res.push(["Horas extra semanales a partir de las que compensa contratar", v.cn / (v.ph * v.sem), "horas"]);
var ver = cHe > cNuevo1 ? "Sale más barato contratar, ya desde el primer año" : (cHe > v.cn ? "El primer año salen más baratas las horas extra; a partir del segundo, contratar" : "Salen más baratas las horas extra");
res.push(["Veredicto", ver, "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">coste de las horas extra = horas a la semana × coste por hora × semanas</code>
<code class="formula">coste de contratar = coste anual de la persona nueva (+ coste de contratar el primer año)</code>
<p>El punto de equilibrio es el número de horas extra semanales con el que ambas opciones cuestan lo mismo (sin contar el coste único de contratar): coste anual de la persona nueva / (coste por hora extra × semanas).</p>
<h2>Ejemplo</h2>
<p>15 horas extra a la semana a 22 € durante 46 semanas cuestan 15.180 € al año. Contratar a una persona a media jornada por 14.000 € más 1.000 € de selección y formación cuesta 15.000 € el primer año: <strong>contratar sale más barato</strong> desde el primer año, y compensa a partir de unas 13,8 horas extra semanales.</p>
<h2>Más allá del coste</h2>
<p>El Estatuto de los Trabajadores y los convenios limitan las horas extra que puede hacer cada trabajador al año, y muchas horas extra seguidas aumentan el cansancio y las bajas. Si la necesidad es estable, suele ser mejor contratar; si es puntual, las horas extra dan más flexibilidad.</p>
""",
        "faq": [
            ("¿Cuánto cuesta una hora extra a la empresa?", "Lo que se paga al trabajador (como mínimo, el precio de la hora ordinaria o su compensación con descanso) más la cotización a la Seguridad Social, que tiene tipos propios para las horas extra."),
            ("¿Hay un límite de horas extra?", "Sí: el Estatuto de los Trabajadores fija un máximo anual por trabajador, sin contar las compensadas con descanso. Revisa también tu convenio."),
            ("¿Y si compenso las horas extra con descanso?", "Entonces no las pagas, pero pierdes esas horas de trabajo más adelante. Usa la calculadora de horas extra compensadas con descanso."),
        ],
        "relacionadas": ["horas-extra", "horas-extra-compensadas-descanso", "coste-empleado", "coste-por-contratacion"],
    },
    {
        "slug": "ganancias-repartidor-rider",
        "titulo": "Cuánto gana un repartidor por hora",
        "titulo_seo": "Calculadora de lo que gana de verdad un repartidor o rider por hora",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto ganas de verdad como repartidor por hora, a la semana y al mes, restando combustible, mantenimiento y gastos fijos.",
        "palabras": ["cuanto gana un rider", "cuanto gana un repartidor", "repartidor glovo ganancias", "rider por hora", "ganancias repartidor por pedido", "cuanto se gana repartiendo comida"],
        "intro": "Escribe lo que cobras por pedido, cuántos haces por hora y tus gastos. Verás lo que te queda limpio por hora y al mes.",
        "campos": [
            {"id": "pp", "etiqueta": "Lo que cobras por pedido", "valor": 4, "unidad": "€", "min": 0, "paso": 0.1},
            {"id": "ph", "etiqueta": "Pedidos por hora", "valor": 2.5, "unidad": "pedidos", "min": 0, "paso": 0.1},
            {"id": "h", "etiqueta": "Horas conectado a la semana", "valor": 30, "unidad": "h", "min": 0, "paso": 1},
            {"id": "prop", "etiqueta": "Propinas a la semana", "valor": 15, "unidad": "€", "min": 0, "paso": 1},
            {"id": "km", "etiqueta": "Kilómetros por pedido (ida y vuelta)", "valor": 4, "unidad": "km", "min": 0, "paso": 0.5},
            {"id": "ckm", "etiqueta": "Coste por kilómetro (combustible y mantenimiento)", "valor": 0.08, "unidad": "€/km", "min": 0, "paso": 0.01, "ayuda": "Una moto suele costar unos 0,05-0,10 €/km; una bici, casi nada; un coche, bastante más."},
            {"id": "fijos", "etiqueta": "Gastos fijos al mes (seguro, móvil, cuota de autónomo…)", "valor": 350, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var bruto = v.pp * v.ph * v.h + v.prop;
var cKm = v.ph * v.h * v.km * v.ckm;
var cFijo = v.fijos * 12 / 52;
var neto = bruto - cKm - cFijo;
var res = [
  ["Ganancia neta por hora", v.h > 0 ? neto / v.h : 0, "eur"],
  ["Ganancia neta a la semana", neto, "eur"],
  ["Ganancia neta al mes", neto * 52 / 12, "eur"],
  ["Ingresos brutos a la semana", bruto, "eur"],
  ["Gasto en kilómetros a la semana", cKm, "eur"],
  ["Gastos fijos por semana", cFijo, "eur"],
  ["Pedidos a la semana", v.ph * v.h, "num"],
];
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Sumamos lo que cobras por los pedidos y las propinas, y restamos lo que te cuesta cada kilómetro y la parte semanal de tus gastos fijos.</p>
<code class="formula">neto semanal = pedidos × precio por pedido + propinas − km × coste por km − gastos fijos × 12 / 52</code>
<p>El precio por hora se calcula sobre las horas conectado, no solo las que estás repartiendo: los tiempos de espera también son tu tiempo.</p>
<h2>Ejemplo</h2>
<p>Con 4 € por pedido, 2,5 pedidos por hora y 30 horas a la semana haces 75 pedidos y cobras 300 €, más 15 € de propinas. Los 300 km a 0,08 €/km cuestan 24 € y los 350 € de gastos fijos al mes son 80,77 € por semana. Te quedan 210,23 € a la semana: <strong>7,01 € por hora</strong> y unos 911 € al mes.</p>
<p>Si trabajas como asalariado de la plataforma o de una empresa de reparto, cobras un sueldo según tu contrato y esta calculadora solo te sirve para estimar tus gastos.</p>
""",
        "faq": [
            ("¿Es antes o después de impuestos?", "Antes del IRPF. Si eres autónomo, incluye la cuota de autónomo en los gastos fijos y aparta una parte para la declaración de la renta."),
            ("¿Cuánto cuesta cada kilómetro en moto?", "Contando gasolina, aceite, neumáticos y revisiones, una moto pequeña suele costar entre 5 y 10 céntimos por kilómetro."),
            ("¿Cuento las horas de espera?", "Sí: pon todas las horas que estás conectado. Si no, el precio por hora sale más alto de lo real."),
        ],
        "relacionadas": ["sueldo-por-hora", "cuota-autonomo", "tarifa-freelance", "sueldo-a-destajo"],
    },
    {
        "slug": "capacidad-equipo-horas",
        "titulo": "Capacidad de un equipo en horas",
        "titulo_seo": "Calculadora de capacidad de un equipo: horas reales disponibles en un mes o sprint",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula las horas reales que tiene tu equipo en un mes o un sprint, descontando ausencias, reuniones y tiempo que no se dedica al proyecto.",
        "palabras": ["capacidad del equipo", "capacidad sprint horas", "horas disponibles equipo", "planificar capacidad equipo", "capacity planning", "horas reales de trabajo equipo"],
        "intro": "Escribe cuántas personas sois, los días del periodo y las ausencias. Verás las horas que de verdad podéis dedicar al trabajo planificado.",
        "campos": [
            {"id": "p", "etiqueta": "Personas en el equipo", "valor": 5, "unidad": "personas", "min": 1, "paso": 1},
            {"id": "d", "etiqueta": "Días laborables del periodo", "valor": 10, "unidad": "días", "min": 1, "paso": 1, "ayuda": "Un sprint de dos semanas tiene 10; un mes, unos 21."},
            {"id": "h", "etiqueta": "Horas de jornada al día", "valor": 8, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "aus", "etiqueta": "Días de ausencia de todo el equipo (vacaciones, festivos, bajas)", "valor": 4, "unidad": "días", "min": 0, "paso": 0.5, "ayuda": "Suma los días que falta cada persona. Si dos personas faltan 2 días, pon 4."},
            {"id": "reu", "etiqueta": "Tiempo en reuniones y tareas fijas", "valor": 15, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "imp", "etiqueta": "Margen para imprevistos y soporte", "valor": 10, "unidad": "%", "min": 0, "max": 100, "paso": 1},
        ],
        "calculo": r"""
var bruto = v.p * v.d * v.h;
var ausH = v.aus * v.h;
if (ausH > bruto) return "Las ausencias no pueden sumar más días que los que tiene el equipo en el periodo.";
var presencia = bruto - ausH;
var trasReu = presencia * (1 - v.reu / 100);
var neto = trasReu * (1 - v.imp / 100);
return [
  ["Horas disponibles para el trabajo planificado", neto, "horas"],
  ["Por persona", neto / v.p, "horas"],
  ["Por persona y día laborable", neto / v.p / v.d, "horas"],
  ["Horas brutas del equipo", bruto, "horas"],
  ["Horas perdidas por ausencias", ausH, "horas"],
  ["Horas en reuniones y tareas fijas", presencia - trasReu, "horas"],
  ["Horas reservadas para imprevistos", trasReu - neto, "horas"],
  ["Capacidad real sobre las horas brutas", bruto > 0 ? neto / bruto * 100 : 0, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">horas brutas = personas × días laborables × horas al día</code>
<code class="formula">horas disponibles = (horas brutas − ausencias × horas al día) × (1 − % reuniones) × (1 − % imprevistos)</code>
<p>Primero se quitan los días que falta cada persona; después, la parte de la jornada que se va en reuniones, correo y tareas fijas; y por último un margen para imprevistos, incidencias o soporte.</p>
<h2>Ejemplo</h2>
<p>Un equipo de 5 personas en un sprint de 10 días, con jornadas de 8 horas, tiene 400 horas brutas. Con 4 días de ausencias se quedan en 368. Si un 15 % se va en reuniones quedan 312,8, y reservando un 10 % para imprevistos quedan <strong>281,52 horas</strong>: unas 56,3 horas por persona, el 70 % de las horas brutas.</p>
<h2>Cómo usarlo</h2>
<p>Compara las horas disponibles con las estimaciones de las tareas que queréis hacer. Si planificáis por puntos de historia, la calculadora de velocidad del sprint os dirá cuántos sprints necesitáis.</p>
""",
        "faq": [
            ("¿Qué porcentaje de la jornada se va en reuniones?", "Depende mucho del equipo, pero entre un 10 % y un 25 % es habitual. Mira el calendario de una semana normal para calcular el vuestro."),
            ("¿Por qué reservar un margen para imprevistos?", "Porque siempre surgen incidencias, dudas o ayudas a otros equipos. Si planificáis el 100 % de las horas, casi nunca terminaréis lo previsto."),
            ("¿Cuento los festivos como ausencias?", "Sí, si caen en días que habéis contado como laborables. Si ya los has quitado de los días laborables, no los sumes otra vez."),
        ],
        "relacionadas": ["horas-trabajo-mes", "equivalente-tiempo-completo", "horas-facturables-ocupacion", "productividad-por-hora"],
    },
    {
        "slug": "tarifa-traduccion-palabra",
        "titulo": "Tarifa de traducción por palabra",
        "titulo_seo": "Calculadora de tarifa de traducción: precio por palabra, presupuesto y lo que sale por hora",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el presupuesto de una traducción según las palabras y la tarifa, con descuento por repeticiones, y cuánto ganas por hora y por día.",
        "palabras": ["tarifa traduccion por palabra", "cuanto cobrar por traducir", "precio traduccion por palabra", "presupuesto traduccion", "cuanto gana un traductor por hora", "tarifa traductor freelance"],
        "intro": "Escribe cuántas palabras tiene el texto, tu tarifa y cuántas palabras traduces por hora. Verás el presupuesto, el tiempo que te llevará y lo que ganas por hora.",
        "campos": [
            {"id": "pal", "etiqueta": "Palabras del texto original", "valor": 5000, "unidad": "palabras", "min": 0, "paso": 100},
            {"id": "tar", "etiqueta": "Tarifa por palabra", "valor": 0.08, "unidad": "€", "min": 0, "paso": 0.005},
            {"id": "rep", "etiqueta": "Palabras repetidas o de la memoria de traducción", "valor": 10, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "desc", "etiqueta": "Descuento que aplicas a esas palabras", "valor": 70, "unidad": "%", "min": 0, "max": 100, "paso": 5, "ayuda": "Muchas agencias pagan las repeticiones a un 30 % de la tarifa, es decir, con un 70 % de descuento."},
            {"id": "vel", "etiqueta": "Palabras que traduces por hora", "valor": 400, "unidad": "palabras", "min": 1, "paso": 25},
            {"id": "rev", "etiqueta": "Tiempo extra de revisión", "valor": 20, "unidad": "%", "min": 0, "paso": 5},
            {"id": "hd", "etiqueta": "Horas que traduces al día", "valor": 6, "unidad": "h", "min": 0.5, "paso": 0.5},
        ],
        "calculo": r"""
if (v.pal <= 0) return "Escribe cuántas palabras tiene el texto.";
var nuevas = v.pal * (1 - v.rep / 100);
var reps = v.pal * v.rep / 100;
var precio = nuevas * v.tar + reps * v.tar * (1 - v.desc / 100);
var horas = (nuevas / v.vel + reps / v.vel * 0.2) * (1 + v.rev / 100);
return [
  ["Presupuesto de la traducción", precio, "eur"],
  ["Tarifa media por palabra", precio / v.pal, "num"],
  ["Horas de trabajo estimadas", horas, "horas"],
  ["Días de trabajo", horas / v.hd, "num"],
  ["Lo que ganas por hora", horas > 0 ? precio / horas : 0, "eur"],
  ["Por cada 1.000 palabras", precio / v.pal * 1000, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">presupuesto = palabras nuevas × tarifa + palabras repetidas × tarifa × (1 − descuento)</code>
<code class="formula">horas = (palabras nuevas / velocidad + palabras repetidas / velocidad × 0,2) × (1 + % revisión)</code>
<p>Las palabras repetidas o que ya están en tu memoria de traducción se cobran con descuento, y suponemos que te llevan una quinta parte del tiempo de una palabra nueva. A todo se le añade el tiempo de revisión.</p>
<h2>Ejemplo</h2>
<p>Un texto de 5.000 palabras a 0,08 € con un 10 % de repeticiones: 4.500 palabras nuevas son 360 € y las 500 repetidas, con un 70 % de descuento, 12 €. El presupuesto es de <strong>372 €</strong>. A 400 palabras por hora y con un 20 % de revisión tardarás unas 13,8 horas, así que ganas unos 27 € por hora.</p>
<h2>Cómo usarlo</h2>
<p>Si lo que ganas por hora no te llega para cubrir tus gastos e impuestos, sube la tarifa o negocia el descuento por repeticiones. La calculadora de tarifa freelance te dice cuánto necesitas cobrar por hora.</p>
""",
        "faq": [
            ("¿Cuántas palabras traduce un traductor por hora?", "Depende del tema y de la pareja de idiomas, pero suele estar entre 300 y 500 palabras por hora en textos generales, y bastante menos en textos técnicos o jurídicos."),
            ("¿Se cobra por palabra del original o de la traducción?", "Lo más habitual es cobrar por palabra del texto original, porque se conoce antes de empezar y permite dar un presupuesto cerrado."),
            ("¿El precio incluye IVA?", "No. La calculadora da el precio sin impuestos; súmale el IVA o aplica la retención que corresponda según tu situación y la del cliente."),
        ],
        "relacionadas": ["tarifa-freelance", "presupuesto-proyecto-freelance", "contador-de-palabras", "horas-facturables-ocupacion"],
    },
    {
        "slug": "calculo-horas-nomina-quincena",
        "titulo": "Horas trabajadas en una quincena",
        "titulo_seo": "Calculadora de horas trabajadas en una quincena con horas de entrada y salida",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Suma las horas trabajadas en una quincena a partir de las horas de entrada y salida de cada día, resta las pausas y calcula el pago.",
        "palabras": ["horas trabajadas quincena", "calcular horas quincena", "sumar horas de entrada y salida", "horas trabajadas por quincena", "calculo de horas para nomina", "pago quincenal por horas"],
        "intro": "Escribe la hora de entrada y de salida de cada día de la quincena. Sumamos las horas, restamos las pausas y te decimos cuánto cobras.",
        "campos": [
            {"id": "dias", "etiqueta": "Entrada y salida de cada día", "tipo": "texto", "valor": "8:00-16:00; 8:00-16:00; 8:00-17:30; 8:00-16:00; 9:00-14:00; 8:00-16:00; 8:00-16:00; 8:00-16:00; 8:00-18:00; 8:00-16:00", "ejemplo": "Por ejemplo: 8:00-16:00; 8:00-14:00 16:00-19:00; 22:00-6:00", "ayuda": "Separa los días con punto y coma. Si un día tienes jornada partida, escribe los dos tramos separados por un espacio. Si sales después de medianoche, también vale."},
            {"id": "pausa", "etiqueta": "Pausa sin pagar cada día", "valor": 0, "unidad": "min", "min": 0, "paso": 5},
            {"id": "ord", "etiqueta": "Horas ordinarias de la quincena", "valor": 80, "unidad": "h", "min": 0, "paso": 1, "ayuda": "Las que marca tu contrato para la quincena. Lo que pase de ahí cuenta como horas extra."},
            {"id": "ph", "etiqueta": "Precio de la hora ordinaria", "valor": 10, "unidad": "€", "min": 0, "paso": 0.25},
            {"id": "phe", "etiqueta": "Precio de la hora extra", "valor": 12, "unidad": "€", "min": 0, "paso": 0.25},
        ],
        "calculo": r"""
var dias = String(v.dias || "").split(/[;\n]+/), total = 0, n = 0, malo = "";
for (var i = 0; i < dias.length; i++) {
  var d = dias[i].trim();
  if (!d) continue;
  var tramos = d.match(/\d{1,2}[:.h]?\d{0,2}\s*-\s*\d{1,2}[:.h]?\d{0,2}/g);
  if (!tramos) { malo = d; break; }
  var mins = 0;
  for (var j = 0; j < tramos.length; j++) {
    var p = tramos[j].split("-").map(function (s) {
      var m = s.trim().match(/^(\d{1,2})(?:[:.h](\d{1,2}))?$/);
      if (!m) return NaN;
      var hh = +m[1], mm = m[2] ? +m[2] : 0;
      return hh <= 24 && mm < 60 ? hh * 60 + mm : NaN;
    });
    if (isNaN(p[0]) || isNaN(p[1])) { malo = tramos[j]; break; }
    var dur = p[1] - p[0];
    if (dur <= 0) dur += 1440;
    mins += dur;
  }
  if (malo) break;
  mins = Math.max(0, mins - v.pausa);
  total += mins; n++;
}
if (malo) return "No entiendo «" + malo + "». Escribe cada día así: 8:00-16:00.";
if (!n) return "Escribe al menos un día con su hora de entrada y de salida.";
var h = total / 60;
var hOrd = Math.min(h, v.ord), hExt = Math.max(0, h - v.ord);
return [
  ["Horas trabajadas en la quincena", h, "horas"],
  ["Días trabajados", n, "int"],
  ["Media de horas por día", h / n, "horas"],
  ["Horas ordinarias", hOrd, "horas"],
  ["Horas extra", hExt, "horas"],
  ["Pago de las horas ordinarias", hOrd * v.ph, "eur"],
  ["Pago de las horas extra", hExt * v.phe, "eur"],
  ["Total bruto de la quincena", hOrd * v.ph + hExt * v.phe, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para cada día restamos la hora de entrada a la de salida. Si la salida es anterior a la entrada (por ejemplo, de 22:00 a 6:00), entendemos que has salido al día siguiente y sumamos 24 horas. A cada día le quitamos la pausa que no se paga.</p>
<code class="formula">horas extra = horas trabajadas − horas ordinarias de la quincena (si sale positivo)</code>
<code class="formula">pago = horas ordinarias × precio + horas extra × precio de la hora extra</code>
<h2>Ejemplo</h2>
<p>Con los 10 días del ejemplo salen 80,5 horas: siete días de 8 horas, uno de 9,5, uno de 10 y uno de 5. Con 80 horas ordinarias a 10 € y 0,5 horas extra a 12 €, la quincena es de <strong>806 € brutos</strong>.</p>
<p>El resultado es bruto: de él se descuentan las cotizaciones y las retenciones que correspondan en tu nómina.</p>
""",
        "faq": [
            ("¿Cómo escribo una jornada partida?", "Pon los dos tramos del día separados por un espacio, por ejemplo: 8:00-14:00 16:00-19:00. Se suman los dos."),
            ("¿Y si trabajo de noche?", "Escribe la entrada y la salida tal cual, por ejemplo 22:00-6:00. La calculadora entiende que sales al día siguiente y cuenta 8 horas."),
            ("¿Cuántas horas tiene una quincena?", "Con una jornada de 40 horas semanales, una quincena de dos semanas tiene 80 horas ordinarias. Si cobras por quincenas naturales (del 1 al 15), depende de los días laborables de cada mes."),
        ],
        "relacionadas": ["calculadora-horas", "horas-trabajadas-semana", "horas-trabajo-mes", "sueldo-semanal-quincenal-mensual"],
    },
    {
        "slug": "erlang-c-agentes-call-center",
        "titulo": "Agentes necesarios en un call center (Erlang C)",
        "titulo_seo": "Calculadora Erlang C: cuántos agentes necesita un call center o atención al cliente",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula con la fórmula de Erlang C cuántos agentes necesitas para atender las llamadas con el nivel de servicio que quieres y el tiempo medio de espera.",
        "palabras": ["calculadora erlang", "erlang c", "cuantos agentes necesito call center", "dimensionamiento call center", "nivel de servicio 80/20", "calculo de agentes atencion al cliente"],
        "intro": "Escribe cuántas llamadas recibes en una hora, cuánto dura cada una y el nivel de servicio que buscas. Te decimos cuántos agentes necesitas en esa hora.",
        "campos": [
            {"id": "ll", "etiqueta": "Llamadas en la hora", "valor": 100, "unidad": "llamadas", "min": 0, "paso": 1},
            {"id": "aht", "etiqueta": "Duración media de cada llamada (con el trabajo posterior)", "valor": 180, "unidad": "s", "min": 1, "paso": 5, "ayuda": "El tiempo medio de gestión (AHT): conversación, espera y lo que tarda el agente en cerrar la llamada."},
            {"id": "obj", "etiqueta": "Porcentaje de llamadas que quieres atender a tiempo", "valor": 80, "unidad": "%", "min": 1, "max": 99.9, "paso": 1},
            {"id": "t", "etiqueta": "En cuántos segundos como máximo", "valor": 20, "unidad": "s", "min": 0, "paso": 5},
            {"id": "shr", "etiqueta": "Tiempo de los agentes no disponible (pausas, formación, ausencias)", "valor": 30, "unidad": "%", "min": 0, "max": 90, "paso": 1},
        ],
        "calculo": r"""
var A = v.ll * v.aht / 3600;
if (A <= 0) return "Escribe cuántas llamadas recibes y cuánto duran.";
function datos(N) {
  // Erlang C con sumas iterativas para no desbordar
  var term = 1, suma = 1;
  for (var k = 1; k < N; k++) { term = term * A / k; suma += term; }
  var ultimo = term * A / N * N / (N - A);
  var pw = ultimo / (suma + ultimo);
  var sl = 1 - pw * Math.exp(-(N - A) * v.t / v.aht);
  var asa = pw * v.aht / (N - A);
  return [pw, sl, asa];
}
var N = Math.floor(A) + 1, r = datos(N);
while (r[1] < v.obj / 100 && N < 5000) { N++; r = datos(N); }
var tot = Math.ceil(N / (1 - v.shr / 100));
return [
  ["Agentes atendiendo en esa hora", N, "int"],
  ["Agentes en plantilla para esa hora (con pausas y ausencias)", tot, "int"],
  ["Nivel de servicio conseguido", r[1] * 100, "pct"],
  ["Llamadas que tendrán que esperar", r[0] * 100, "pct"],
  ["Tiempo medio de espera (segundos)", r[2], "num"],
  ["Tráfico (erlangs)", A, "num"],
  ["Ocupación de los agentes", A / N * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tráfico, en erlangs, son las horas de llamadas que llegan en una hora:</p>
<code class="formula">A = llamadas por hora × duración media (s) / 3.600</code>
<p>Con N agentes, la fórmula de Erlang C da la probabilidad de que una llamada tenga que esperar (P<sub>w</sub>). A partir de ella:</p>
<code class="formula">nivel de servicio = 1 − P<sub>w</sub> × e<sup>−(N − A) × tiempo objetivo / duración media</sup></code>
<code class="formula">espera media (s) = P<sub>w</sub> × duración media / (N − A)</code>
<p>La calculadora prueba con 1, 2, 3… agentes más que el tráfico hasta llegar al nivel de servicio que pides. Después divide por el tiempo disponible para saber cuántas personas tienen que estar en el turno.</p>
<h2>Ejemplo</h2>
<p>100 llamadas en una hora de 3 minutos cada una son 5 erlangs. Para atender el 80 % en menos de 20 segundos hacen falta <strong>8 agentes</strong> atendiendo: con ellos se atiende a tiempo alrededor del 88 % y la espera media es de unos 10 segundos. Con un 30 % de tiempo no disponible, en el turno tienen que estar 12 personas.</p>
<h2>Limitaciones</h2>
<p>Erlang C supone que nadie cuelga mientras espera y que las llamadas llegan al azar. En la práctica algunos clientes abandonan, así que el resultado es un poco conservador. Calcula cada franja horaria por separado: las horas punta necesitan más agentes.</p>
""",
        "faq": [
            ("¿Qué es el nivel de servicio 80/20?", "Que el 80 % de las llamadas se atiendan en menos de 20 segundos. Es el objetivo más habitual en atención al cliente, aunque cada empresa fija el suyo."),
            ("¿Qué es un erlang?", "Una unidad de tráfico: una hora de llamadas atendidas en una hora. Si llegan 5 erlangs, como mínimo necesitas 5 agentes ocupados todo el tiempo."),
            ("¿Sirve para chats o correos?", "Para chats con una conversación por agente, sí. Para correos o tickets, que no exigen respuesta inmediata, es mejor calcular por volumen de trabajo y horas disponibles."),
            ("¿Qué es el shrinkage?", "El porcentaje del tiempo pagado en el que los agentes no atienden: descansos, formación, reuniones, vacaciones y bajas. Suele estar entre el 25 % y el 35 %."),
        ],
        "relacionadas": ["capacidad-equipo-horas", "equivalente-tiempo-completo", "turnos-rotativos-horas", "tasa-absentismo"],
    },
    {
        "slug": "velocidad-sprint-backlog",
        "titulo": "Cuántos sprints faltan para terminar el backlog",
        "titulo_seo": "Calculadora de velocidad del equipo: sprints y fecha para terminar el backlog",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la velocidad media de tu equipo con los últimos sprints y estima cuántos sprints y qué fecha necesitáis para terminar el backlog.",
        "palabras": ["velocidad del equipo scrum", "cuantos sprints faltan", "calcular velocidad sprint", "fecha fin proyecto scrum", "puntos de historia por sprint", "release planning"],
        "intro": "Escribe los puntos que completasteis en los últimos sprints y los que quedan en el backlog. Verás cuántos sprints faltan en el mejor, el medio y el peor caso.",
        "campos": [
            {"id": "vel", "etiqueta": "Puntos completados en los últimos sprints", "tipo": "texto", "valor": "21 18 25 20 23", "ejemplo": "Por ejemplo: 21 18 25 20", "ayuda": "Separados por espacios. Cuantos más sprints pongas, mejor la estimación."},
            {"id": "back", "etiqueta": "Puntos que quedan en el backlog", "valor": 150, "unidad": "puntos", "min": 0, "paso": 1},
            {"id": "sem", "etiqueta": "Duración del sprint", "valor": 2, "unidad": "semanas", "min": 1, "paso": 1},
            {"id": "ini", "etiqueta": "Fecha de inicio del próximo sprint", "tipo": "fecha", "valor": "hoy"},
        ],
        "calculo": r"""
var nums = String(v.vel || "").replace(/,/g, ".").split(/[\s;]+/).filter(function (s) { return s !== ""; }).map(Number);
if (!nums.length || nums.some(function (x) { return !isFinite(x) || x < 0; })) return "Escribe los puntos de cada sprint separados por espacios, por ejemplo: 21 18 25.";
var media = nums.reduce(function (a, b) { return a + b; }, 0) / nums.length;
var mn = Math.min.apply(null, nums), mx = Math.max.apply(null, nums);
if (media <= 0 || mn <= 0) return "Los puntos de cada sprint tienen que ser mayores que 0.";
var sMed = Math.ceil(v.back / media), sOpt = Math.ceil(v.back / mx), sPes = Math.ceil(v.back / mn);
function fecha(s) {
  var d = new Date(v.ini + "T12:00:00");
  if (isNaN(d)) return "-";
  d.setDate(d.getDate() + s * v.sem * 7 - 1);
  return d.toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" });
}
return [
  ["Sprints necesarios (velocidad media)", sMed, "int"],
  ["Fecha estimada de fin", fecha(sMed), "texto"],
  ["Velocidad media", media, "num"],
  ["Mejor caso (velocidad máxima)", sOpt + " sprints, hasta el " + fecha(sOpt), "texto"],
  ["Peor caso (velocidad mínima)", sPes + " sprints, hasta el " + fecha(sPes), "texto"],
  ["Semanas necesarias (velocidad media)", sMed * v.sem, "int"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">velocidad media = suma de los puntos completados / número de sprints</code>
<code class="formula">sprints necesarios = puntos del backlog / velocidad (redondeando hacia arriba)</code>
<p>Para dar un rango, repetimos el cálculo con el mejor sprint (caso optimista) y con el peor (caso pesimista). La fecha de fin es el último día del último sprint, contando desde la fecha de inicio que escribas.</p>
<h2>Ejemplo</h2>
<p>Con sprints de 21, 18, 25, 20 y 23 puntos, la velocidad media es de 21,4 puntos. Para un backlog de 150 puntos hacen falta 150 / 21,4 = 7,01, es decir, <strong>8 sprints</strong> (16 semanas). En el mejor caso, con 25 puntos por sprint, bastarían 6; en el peor, con 18, harían falta 9.</p>
<h2>Cómo interpretarlo</h2>
<p>La velocidad solo sirve para estimar con el mismo equipo y la misma forma de puntuar. Si cambia la plantilla o hay vacaciones, ajusta la velocidad con la calculadora de capacidad del equipo. Y recuerda que el backlog suele crecer mientras trabajáis.</p>
""",
        "faq": [
            ("¿Cuántos sprints uso para la velocidad media?", "Entre 3 y 6 de los más recientes. Muy pocos dan una media poco fiable y muchos incluyen etapas en las que el equipo trabajaba de otra forma."),
            ("¿Cuento los puntos de historias a medio terminar?", "No. En Scrum solo cuentan las historias terminadas según la definición de hecho; lo que queda a medias pasa al siguiente sprint."),
            ("¿Puedo comparar la velocidad de dos equipos?", "No es buena idea: cada equipo puntúa a su manera. La velocidad sirve para planificar dentro del mismo equipo."),
        ],
        "relacionadas": ["capacidad-equipo-horas", "productividad-por-hora", "presupuesto-proyecto-freelance", "horas-facturables-ocupacion"],
    },
    {
        "slug": "horas-trabajo-para-comprar",
        "titulo": "Cuántas horas de trabajo cuesta una compra",
        "titulo_seo": "Calculadora de cuántas horas tengo que trabajar para pagar algo",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas horas y días de trabajo te cuesta un capricho o una compra según tu sueldo neto y tu jornada.",
        "palabras": ["cuantas horas tengo que trabajar para comprar", "precio en horas de trabajo", "horas de trabajo para pagar", "cuanto me cuesta en horas", "valor del tiempo compras", "dias de trabajo para comprar"],
        "intro": "Escribe el precio de lo que quieres comprar, tu sueldo neto y tus horas de trabajo. Verás cuántas horas y días tienes que trabajar para pagarlo.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio de la compra", "valor": 1000, "unidad": "€", "min": 0, "paso": 10},
            {"id": "neto", "etiqueta": "Sueldo neto al mes", "valor": 1600, "unidad": "€", "min": 0, "paso": 50, "ayuda": "Si cobras pagas extra aparte, reparte lo que cobras al año entre 12."},
            {"id": "hs", "etiqueta": "Horas de trabajo a la semana", "valor": 40, "unidad": "h", "min": 1, "paso": 0.5},
            {"id": "tray", "etiqueta": "Tiempo de ida y vuelta al trabajo al día", "valor": 0, "unidad": "min", "min": 0, "paso": 5, "ayuda": "Opcional. Si lo pones, se suma a tus horas de trabajo porque también es tiempo que dedicas a ganar el sueldo."},
        ],
        "calculo": r"""
if (v.neto <= 0) return "Escribe tu sueldo neto al mes.";
var hMes = (v.hs + v.tray / 60 * 5) * 52 / 12;
var porHora = v.neto / hMes;
var horas = v.precio / porHora;
var jornada = v.hs / 5;
return [
  ["Horas de trabajo que cuesta", horas, "horas"],
  ["Días de trabajo (jornadas de " + jornada.toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " h)", horas / (jornada + v.tray / 60), "num"],
  ["Lo que ganas de verdad por hora", porHora, "eur"],
  ["Parte de tu sueldo del mes", v.precio / v.neto * 100, "pct"],
  ["Semanas de trabajo", horas / (v.hs + v.tray / 60 * 5), "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">horas al mes = (horas semanales + trayectos de la semana) × 52 / 12</code>
<code class="formula">lo que ganas por hora = sueldo neto mensual / horas al mes</code>
<code class="formula">horas que cuesta = precio / lo que ganas por hora</code>
<p>Usamos el sueldo neto, porque es el dinero que de verdad tienes para gastar. Si añades el tiempo de trayecto, tu hora real vale menos y las compras te cuestan más horas.</p>
<h2>Ejemplo</h2>
<p>Con un sueldo neto de 1.600 € y 40 horas a la semana trabajas unas 173 horas al mes: ganas 9,23 € por hora. Un móvil de 1.000 € te cuesta <strong>108 horas de trabajo</strong>, unos 13,5 días de 8 horas: más de la mitad del sueldo de un mes.</p>
<h2>Para qué sirve</h2>
<p>Pensar en horas de trabajo en vez de en euros ayuda a decidir si una compra merece la pena. Para los gastos pequeños que se repiten, prueba la calculadora de gastos hormiga.</p>
""",
        "faq": [
            ("¿Uso el sueldo bruto o el neto?", "El neto, lo que te ingresan. El bruto incluye impuestos y cotizaciones que nunca llegas a gastar."),
            ("¿Y si cobro 14 pagas?", "Suma lo que cobras en todo el año, con las pagas extra, y divídelo entre 12. Así la hora sale con su valor real."),
            ("¿Por qué contar el trayecto?", "Porque es tiempo que dedicas al trabajo aunque no te lo paguen. Con él ves lo que vale de verdad cada hora de tu vida laboral."),
        ],
        "relacionadas": ["gastos-hormiga", "coste-oportunidad", "tiempo-ahorrar-compra", "sueldo-por-hora"],
    },
    {
        "slug": "rentabilidad-master",
        "titulo": "Cuánto tardo en recuperar lo que cuesta un máster",
        "titulo_seo": "Calculadora de rentabilidad de un máster: años para recuperar la inversión",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula si te compensa hacer un máster: lo que cuesta de verdad, cuántos años tardas en recuperarlo con la subida de sueldo y lo que ganas a largo plazo.",
        "palabras": ["merece la pena un master", "rentabilidad de un master", "cuanto tardo en recuperar un master", "compensa hacer un master", "retorno inversion master", "roi master mba"],
        "intro": "Escribe lo que cuesta el máster, el sueldo que dejas de ganar mientras estudias y cuánto esperas cobrar de más después. Verás en cuántos años lo recuperas.",
        "campos": [
            {"id": "mat", "etiqueta": "Precio del máster", "valor": 8000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "otros", "etiqueta": "Otros gastos (libros, alojamiento, viajes)", "valor": 2000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "meses", "etiqueta": "Meses que dejas de trabajar", "valor": 0, "unidad": "meses", "min": 0, "paso": 1},
            {"id": "neto", "etiqueta": "Sueldo neto al mes que dejarías de cobrar", "valor": 1500, "unidad": "€", "min": 0, "paso": 50},
            {"id": "sub", "etiqueta": "Cuánto más cobrarás al año, en neto, gracias al máster", "valor": 3000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "anios", "etiqueta": "Años de vida laboral que te quedan", "valor": 30, "unidad": "años", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var dejas = v.meses * v.neto;
var coste = v.mat + v.otros + dejas;
if (v.sub <= 0) return "Si el máster no te sube el sueldo, nunca recuperarás económicamente lo que cuesta (" + coste.toLocaleString("es-ES") + " €).";
var rec = coste / v.sub;
var gan = v.sub * v.anios - coste;
var res = [
  ["Años para recuperar lo que cuesta", rec, "anios"],
  ["Coste total del máster", coste, "eur"],
  ["Sueldo que dejas de ganar", dejas, "eur"],
  ["Ganancia neta en tu vida laboral", gan, "eur"],
  ["Rentabilidad total (ROI)", coste > 0 ? gan / coste * 100 : 0, "pct"],
];
res.push(["Veredicto", rec <= 3 ? "Se recupera rápido: económicamente compensa" : (rec <= v.anios ? "Se recupera, pero tarda; valora si la subida de sueldo es realista" : "No se recupera en tu vida laboral"), "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">coste total = precio + otros gastos + meses sin trabajar × sueldo neto</code>
<code class="formula">años para recuperarlo = coste total / subida de sueldo neto al año</code>
<code class="formula">ganancia en la vida laboral = subida anual × años que te quedan − coste total</code>
<p>El sueldo que dejas de cobrar mientras estudias es un coste tan real como la matrícula, y a menudo el más alto.</p>
<h2>Ejemplo</h2>
<p>Un máster de 8.000 € con 2.000 € de otros gastos, compatible con el trabajo, cuesta 10.000 €. Si después cobras 3.000 € netos más al año, lo recuperas en <strong>3,3 años</strong>. En 30 años de vida laboral te deja 80.000 € de ganancia: un 800 % de rentabilidad.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo difícil es saber cuánto subirá tu sueldo. Mira las ofertas de empleo de tu sector con y sin el máster, o pregunta a antiguos alumnos. La calculadora no tiene en cuenta otras ventajas, como los contactos o el cambio de sector, ni las becas o deducciones que puedas tener.</p>
""",
        "faq": [
            ("¿Cuento la subida en bruto o en neto?", "En neto, lo que de verdad te llega, porque el máster también lo pagas con dinero neto."),
            ("¿Qué pasa si tengo que dejar de trabajar?", "Pon los meses que no vas a cobrar y tu sueldo neto. Ese dinero que no ganas suele pesar más que el precio del máster."),
            ("¿Y si mi empresa paga una parte?", "Resta del precio lo que pague tu empresa. Si te pide permanencia a cambio, tenlo en cuenta antes de decidir."),
        ],
        "relacionadas": ["subida-salarial", "comparar-ofertas-trabajo", "roi-formacion-empleados", "coste-oportunidad"],
    },
    {
        "slug": "ganancias-carrera-profesional",
        "titulo": "Cuánto ganaré en toda mi vida laboral",
        "titulo_seo": "Calculadora de cuánto dinero ganarás en toda tu vida laboral",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto dinero ganarás trabajando hasta la jubilación según tu sueldo, tu edad y las subidas de cada año, también en euros de hoy.",
        "palabras": ["cuanto ganare en mi vida", "dinero que ganare hasta jubilarme", "ganancias vida laboral", "cuanto gana una persona en su vida", "sueldo acumulado hasta la jubilacion", "ingresos de toda la vida"],
        "intro": "Escribe tu sueldo, tu edad y la edad a la que piensas jubilarte. Verás cuánto dinero pasará por tus manos en toda tu vida laboral.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo bruto anual actual", "valor": 25000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "e", "etiqueta": "Edad actual", "valor": 30, "unidad": "años", "min": 14, "max": 80, "paso": 1},
            {"id": "j", "etiqueta": "Edad a la que te jubilarás", "valor": 67, "unidad": "años", "min": 15, "max": 80, "paso": 1},
            {"id": "sub", "etiqueta": "Subida media del sueldo cada año", "valor": 2, "unidad": "%", "min": -10, "max": 30, "paso": 0.1},
            {"id": "inf", "etiqueta": "Inflación media prevista", "valor": 2.5, "unidad": "%", "min": -5, "max": 30, "paso": 0.1, "ayuda": "Para traducir el total a euros de hoy."},
        ],
        "calculo": r"""
var n = Math.round(v.j - v.e);
if (n <= 0) return "La edad de jubilación tiene que ser mayor que tu edad actual.";
var tot = 0, real = 0, s = v.s;
for (var k = 0; k < n; k++) {
  s = v.s * Math.pow(1 + v.sub / 100, k);
  tot += s;
  real += s / Math.pow(1 + v.inf / 100, k);
}
return [
  ["Total bruto que ganarás", tot, "eur0"],
  ["El mismo total en euros de hoy", real, "eur0"],
  ["Años que te quedan de trabajo", n, "int"],
  ["Sueldo en tu último año", s, "eur0"],
  ["Sueldo medio al año", tot / n, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Sumamos el sueldo de cada año desde ahora hasta la jubilación, haciendo crecer el sueldo con la subida media:</p>
<code class="formula">total = Σ sueldo × (1 + subida)<sup>k</sup>, para k = 0 … años − 1</code>
<p>Para expresarlo en euros de hoy, cada año se divide entre (1 + inflación)<sup>k</sup>. Así ves lo que podrás comprar con ese dinero a precios actuales.</p>
<h2>Ejemplo</h2>
<p>Con 30 años, un sueldo de 25.000 € brutos y subidas del 2 % al año, hasta los 67 trabajarás 37 años y ganarás <strong>1,35 millones de euros</strong> brutos. Con una inflación del 2,5 %, en euros de hoy son unos 848.000 €, porque las subidas no llegan a compensar la subida de precios.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una cifra bruta: de ella salen impuestos, cotizaciones y todos tus gastos. Sirve para darse cuenta de que lo importante no es solo cuánto ganas, sino qué parte consigues ahorrar e invertir. No tiene en cuenta periodos sin trabajo, cambios de empleo ni ascensos.</p>
""",
        "faq": [
            ("¿Qué subida de sueldo pongo?", "Si no sabes qué poner, usa una cifra parecida a la inflación (2-3 %). Si esperas ascensos, sube un poco la cifra."),
            ("¿Por qué sale menos en euros de hoy?", "Porque con los años los precios suben. Si tu sueldo crece menos que la inflación, pierdes poder adquisitivo aunque cobres más euros."),
            ("¿Incluye la pensión?", "No: solo los sueldos hasta la edad de jubilación que escribas."),
        ],
        "relacionadas": ["perdida-poder-adquisitivo", "subida-salarial", "dias-para-jubilacion", "jornada-anual-horas"],
    },
    {
        "slug": "tarifa-redactor-articulo",
        "titulo": "Cuánto cobrar por un artículo como redactor",
        "titulo_seo": "Calculadora de tarifa de redactor: cuánto cobrar por artículo o por palabra",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por un artículo o por palabra según el tiempo que te lleva escribirlo y lo que quieres ganar por hora.",
        "palabras": ["cuanto cobrar por un articulo", "tarifa redactor por palabra", "precio articulo blog", "cuanto cobra un redactor freelance", "precio por palabra redaccion", "tarifa copywriter"],
        "intro": "Escribe la longitud del artículo, lo rápido que escribes y lo que quieres ganar por hora. Verás el precio por artículo, por palabra y cuántos necesitas al mes.",
        "campos": [
            {"id": "pal", "etiqueta": "Palabras del artículo", "valor": 1500, "unidad": "palabras", "min": 1, "paso": 100},
            {"id": "vel", "etiqueta": "Palabras que escribes por hora", "valor": 500, "unidad": "palabras", "min": 1, "paso": 50},
            {"id": "doc", "etiqueta": "Horas de documentación, SEO e imágenes por artículo", "valor": 1.5, "unidad": "h", "min": 0, "paso": 0.25},
            {"id": "cam", "etiqueta": "Horas de revisión y cambios del cliente", "valor": 0.5, "unidad": "h", "min": 0, "paso": 0.25},
            {"id": "ph", "etiqueta": "Lo que quieres ganar por hora", "valor": 30, "unidad": "€", "min": 0, "paso": 1},
            {"id": "obj", "etiqueta": "Ingresos que quieres al mes", "valor": 2000, "unidad": "€", "min": 0, "paso": 100},
        ],
        "calculo": r"""
var h = v.pal / v.vel + v.doc + v.cam;
var precio = h * v.ph;
var res = [
  ["Precio del artículo", precio, "eur"],
  ["Precio por palabra", precio / v.pal, "num"],
  ["Precio por cada 1.000 palabras", precio / v.pal * 1000, "eur"],
  ["Horas por artículo", h, "horas"],
];
if (precio > 0 && v.obj > 0) {
  var n = Math.ceil(v.obj / precio);
  res.push(["Artículos al mes para tus ingresos", n, "int"]);
  res.push(["Horas al mes que te llevarán", n * h, "horas"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">horas por artículo = palabras / palabras por hora + documentación + cambios</code>
<code class="formula">precio = horas por artículo × lo que quieres ganar por hora</code>
<p>El tiempo de escribir es solo una parte: buscar información, preparar el SEO, elegir imágenes y atender los cambios del cliente también son horas de trabajo que hay que cobrar.</p>
<h2>Ejemplo</h2>
<p>Un artículo de 1.500 palabras, escribiendo a 500 por hora, son 3 horas de redacción. Con 1,5 horas de documentación y SEO y media hora de cambios, son 5 horas. A 30 € la hora, el artículo vale <strong>150 €</strong>: 0,10 € por palabra. Para ganar 2.000 € al mes necesitas 14 artículos, unas 70 horas.</p>
<h2>Cómo usarlo</h2>
<p>Si el cliente paga por palabra, compara su oferta con el precio por palabra que te sale. Para saber cuánto tienes que ganar por hora para cubrir impuestos, cuota y vacaciones, usa la calculadora de tarifa freelance.</p>
""",
        "faq": [
            ("¿Es mejor cobrar por palabra o por artículo?", "Por palabra es fácil de comparar, pero no premia los textos que exigen mucha investigación. Un precio por artículo, calculado con las horas reales, suele ser más justo."),
            ("¿Cuántas palabras escribe un redactor por hora?", "Entre 400 y 800 palabras por hora en temas que conoce bien; bastante menos si tiene que documentarse mucho o el tema es técnico."),
            ("¿El precio incluye impuestos?", "No. Es tu precio sin IVA ni retenciones; añade los impuestos que correspondan en la factura."),
        ],
        "relacionadas": ["tarifa-freelance", "tarifa-traduccion-palabra", "contador-de-palabras", "presupuesto-proyecto-freelance"],
    },
    {
        "slug": "pomodoros-jornada",
        "titulo": "Plan de pomodoros para la jornada",
        "titulo_seo": "Calculadora pomodoro: cuántos pomodoros caben en tu jornada y a qué hora",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántos pomodoros caben en tu tiempo de trabajo y a qué hora empieza cada uno, con descansos cortos y largos.",
        "palabras": ["tecnica pomodoro", "cuantos pomodoros en un dia", "horario pomodoro", "calculadora pomodoro", "plan pomodoro 25 5", "pomodoros en 8 horas"],
        "intro": "Escribe a qué hora empiezas y cuánto tiempo tienes. Te decimos cuántos pomodoros caben y el horario de cada uno.",
        "campos": [
            {"id": "ini", "etiqueta": "Hora de empezar", "tipo": "texto", "valor": "9:00", "ejemplo": "9:00"},
            {"id": "tiempo", "etiqueta": "Tiempo disponible", "valor": 4, "unidad": "h", "min": 0.5, "max": 24, "paso": 0.25},
            {"id": "pom", "etiqueta": "Duración de cada pomodoro", "valor": 25, "unidad": "min", "min": 5, "paso": 5},
            {"id": "dc", "etiqueta": "Descanso corto", "valor": 5, "unidad": "min", "min": 0, "paso": 1},
            {"id": "dl", "etiqueta": "Descanso largo", "valor": 15, "unidad": "min", "min": 0, "paso": 5},
            {"id": "cada", "etiqueta": "Descanso largo cada", "valor": 4, "unidad": "pomodoros", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var m = String(v.ini || "").trim().match(/^(\d{1,2})(?:[:.h](\d{2}))?$/);
if (!m || +m[1] > 23) return "Escribe la hora de empezar así: 9:00.";
var base = +m[1] * 60 + +(m[2] || 0), total = v.tiempo * 60;
function hora(x) { x = Math.round(base + x) % 1440; return Math.floor(x / 60) + ":" + ("0" + x % 60).slice(-2); }
var t = 0, n = 0, desc = 0, plan = [];
while (t + v.pom <= total + 1e-9) {
  plan.push(hora(t) + "–" + hora(t + v.pom));
  t += v.pom; n++;
  var d = n % v.cada === 0 ? v.dl : v.dc;
  if (t + d + v.pom > total + 1e-9) break;
  t += d; desc += d;
}
if (!n) return "No te cabe ni un pomodoro en ese tiempo.";
return [
  ["Pomodoros que caben", n, "int"],
  ["Tiempo de concentración", n * v.pom / 60, "horas"],
  ["Tiempo de descanso (minutos)", desc, "int"],
  ["Hora a la que terminas el último", hora(t), "texto"],
  ["Horario", plan.join(" · "), "texto"],
];
""",
        "explicacion": """
<h2>Cómo funciona la técnica pomodoro</h2>
<p>Trabajas concentrado durante un bloque de tiempo, el pomodoro (normalmente 25 minutos), y descansas unos minutos. Cada cierto número de pomodoros (normalmente 4) haces un descanso más largo.</p>
<h2>Cómo se calcula</h2>
<p>Vamos colocando pomodoros y descansos desde la hora de empezar mientras quepa un pomodoro entero en el tiempo disponible. Después del último no se cuenta descanso.</p>
<code class="formula">un ciclo = cada × pomodoro + (cada − 1) × descanso corto + descanso largo</code>
<h2>Ejemplo</h2>
<p>Empezando a las 9:00 con 4 horas, pomodoros de 25 minutos, descansos de 5 y uno largo de 15 cada 4: caben <strong>7 pomodoros</strong>, casi 3 horas de concentración, y el último termina a las 12:35. El tiempo de descanso se da en minutos.</p>
""",
        "faq": [
            ("¿Cuántos pomodoros se pueden hacer en un día?", "En una jornada de 8 horas caben unos 14 o 15, pero mucha gente hace entre 8 y 12 de concentración real y dedica el resto a reuniones y tareas pequeñas."),
            ("¿Puedo cambiar la duración de los pomodoros?", "Sí. Hay quien prefiere bloques de 50 minutos con 10 de descanso. Pon la duración que te funcione."),
            ("¿Qué hago en el descanso?", "Levántate, estira las piernas o mira lejos de la pantalla. Lo importante es desconectar de la tarea para volver con la cabeza fresca."),
        ],
        "relacionadas": ["planificador-de-estudio", "hora-salida-trabajo", "productividad-por-hora", "calculadora-horas"],
    },
    {
        "slug": "oee-eficiencia-produccion",
        "titulo": "Calculadora de OEE (eficiencia global de los equipos)",
        "titulo_seo": "Calculadora de OEE: disponibilidad, rendimiento y calidad de una máquina o línea",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el OEE de una máquina o línea de producción a partir de las paradas, el tiempo de ciclo y las piezas defectuosas, con su valoración.",
        "palabras": ["calculo oee", "oee formula", "eficiencia global de los equipos", "disponibilidad rendimiento calidad", "como calcular el oee", "overall equipment effectiveness"],
        "intro": "Escribe el tiempo de producción previsto, las paradas, el tiempo de ciclo ideal y las piezas fabricadas. Te damos el OEE y sus tres factores.",
        "campos": [
            {"id": "plan", "etiqueta": "Tiempo de producción planificado", "valor": 480, "unidad": "min", "min": 1, "paso": 10, "ayuda": "El turno menos las pausas programadas (comida, descansos)."},
            {"id": "par", "etiqueta": "Tiempo de paradas no previstas", "valor": 60, "unidad": "min", "min": 0, "paso": 5, "ayuda": "Averías, cambios de formato, falta de material…"},
            {"id": "ciclo", "etiqueta": "Tiempo de ciclo ideal por pieza", "valor": 30, "unidad": "s", "min": 0.01, "paso": 1},
            {"id": "tot", "etiqueta": "Piezas fabricadas", "valor": 750, "unidad": "piezas", "min": 0, "paso": 1},
            {"id": "def", "etiqueta": "Piezas defectuosas o reprocesadas", "valor": 15, "unidad": "piezas", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var oper = v.plan - v.par;
if (oper <= 0) return "Las paradas no pueden ser iguales o mayores que el tiempo planificado.";
if (v.tot <= 0) return "Escribe cuántas piezas se han fabricado.";
if (v.def > v.tot) return "Las piezas defectuosas no pueden ser más que las fabricadas.";
var disp = oper / v.plan;
var rend = v.ciclo * v.tot / 60 / oper;
if (rend > 1.0001) return "Con ese tiempo de ciclo no da tiempo a fabricar tantas piezas. Revisa el tiempo de ciclo ideal o las paradas.";
var cal = (v.tot - v.def) / v.tot;
var oee = disp * rend * cal * 100;
var val = oee < 65 ? "Inaceptable: se pierde mucho dinero" : oee < 75 ? "Regular: hay que mejorar" : oee < 85 ? "Aceptable" : oee < 95 ? "Buena" : "Excelente (clase mundial)";
return [
  ["OEE", oee, "pct"],
  ["Valoración", val, "texto"],
  ["Disponibilidad", disp * 100, "pct"],
  ["Rendimiento", rend * 100, "pct"],
  ["Calidad", cal * 100, "pct"],
  ["Piezas buenas", v.tot - v.def, "int"],
  ["Piezas posibles a velocidad ideal y sin paradas", Math.floor(v.plan * 60 / v.ciclo), "int"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">OEE = disponibilidad × rendimiento × calidad</code>
<ul>
<li><strong>Disponibilidad</strong> = (tiempo planificado − paradas) / tiempo planificado.</li>
<li><strong>Rendimiento</strong> = tiempo de ciclo ideal × piezas fabricadas / tiempo en marcha. Recoge las microparadas y la marcha por debajo de la velocidad ideal.</li>
<li><strong>Calidad</strong> = piezas buenas / piezas fabricadas.</li>
</ul>
<h2>Ejemplo</h2>
<p>En un turno de 480 minutos con 60 de paradas, la máquina funciona 420 minutos: disponibilidad del 87,5 %. Fabrica 750 piezas con un ciclo ideal de 30 segundos, que serían 375 minutos de trabajo: rendimiento del 89,29 %. De ellas, 15 salen defectuosas: calidad del 98 %. El OEE es 0,875 × 0,8929 × 0,98 = <strong>76,56 %</strong>, un valor aceptable.</p>
<h2>Cómo interpretarlo</h2>
<p>Una escala muy usada es: menos del 65 %, inaceptable; del 65 al 75 %, regular; del 75 al 85 %, aceptable; del 85 al 95 %, bueno; y más del 95 %, excelente. Mira cuál de los tres factores es el más bajo: ahí está la mayor oportunidad de mejora.</p>
""",
        "faq": [
            ("¿Qué es un buen OEE?", "Por encima del 85 % se considera de clase mundial en la mayoría de los sectores. Muchas fábricas están entre el 60 % y el 75 %."),
            ("¿Qué tiempo de ciclo pongo?", "El ideal, el más rápido al que puede trabajar la máquina con ese producto según el fabricante o la mejor marca conseguida. Si pones el ciclo real, el rendimiento saldrá siempre cerca del 100 %."),
            ("¿Las pausas para comer cuentan como paradas?", "No. Las pausas programadas se restan antes, del tiempo planificado. Las paradas son lo que no estaba previsto: averías, ajustes, esperas de material."),
        ],
        "relacionadas": ["productividad-por-hora", "capacidad-equipo-horas", "turnos-rotativos-horas", "sueldo-a-destajo"],
    },
    {
        "slug": "tarifa-efectiva-proyecto",
        "titulo": "Lo que ganas por hora en un proyecto a precio cerrado",
        "titulo_seo": "Calculadora de tarifa efectiva: lo que ganas de verdad por hora en un proyecto a precio cerrado",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto has ganado de verdad por hora en un proyecto a precio cerrado comparando las horas previstas con las reales y restando los gastos.",
        "palabras": ["tarifa efectiva por hora", "precio cerrado horas reales", "cuanto gano por hora en un proyecto", "rentabilidad proyecto freelance", "desviacion horas proyecto", "proyecto precio fijo"],
        "intro": "Escribe el precio del proyecto, los gastos y las horas que pensabas dedicarle y las que le has dedicado de verdad. Verás cuánto has ganado por hora.",
        "campos": [
            {"id": "precio", "etiqueta": "Precio cerrado del proyecto", "valor": 3000, "unidad": "€", "min": 0, "paso": 50},
            {"id": "gas", "etiqueta": "Gastos del proyecto (licencias, materiales, subcontratas)", "valor": 200, "unidad": "€", "min": 0, "paso": 10},
            {"id": "hp", "etiqueta": "Horas presupuestadas", "valor": 40, "unidad": "h", "min": 0.1, "paso": 1},
            {"id": "hr", "etiqueta": "Horas reales (con reuniones, correos y cambios)", "valor": 56, "unidad": "h", "min": 0.1, "paso": 1},
        ],
        "calculo": r"""
var neto = v.precio - v.gas;
var tp = neto / v.hp, te = neto / v.hr;
var res = [
  ["Lo que has ganado por hora", te, "eur"],
  ["Lo que pensabas ganar por hora", tp, "eur"],
  ["Desviación de horas", (v.hr - v.hp) / v.hp * 100, "pct"],
  ["Diferencia por hora", te - tp, "eur"],
];
if (v.hr > v.hp) res.push(["Precio que habrías tenido que cobrar para mantener tu tarifa", tp * v.hr + v.gas, "eur"]);
res.push(["Veredicto", te >= tp ? "Has ganado lo previsto o más por hora" : (te >= tp * 0.8 ? "Te has desviado un poco: revisa tus estimaciones" : "Te has desviado mucho: en el próximo presupuesto añade margen o limita los cambios"), "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">tarifa efectiva = (precio − gastos) / horas reales</code>
<code class="formula">tarifa prevista = (precio − gastos) / horas presupuestadas</code>
<code class="formula">desviación = (horas reales − horas presupuestadas) / horas presupuestadas</code>
<p>Con un precio cerrado cobras lo mismo tardes lo que tardes. Cada hora de más rebaja lo que ganas por hora.</p>
<h2>Ejemplo</h2>
<p>Un proyecto de 3.000 € con 200 € de gastos, presupuestado en 40 horas, te deja 70 € por hora previstos. Si al final le dedicas 56 horas (un 40 % más), has ganado <strong>50 € por hora</strong>. Para mantener los 70 € deberías haber cobrado 4.120 €.</p>
<h2>Cómo usarlo</h2>
<p>Apunta las horas reales de cada proyecto y mira tu desviación media. Si sueles pasarte un 30 %, multiplica tus próximas estimaciones por 1,3 o pon un límite de rondas de cambios en el presupuesto.</p>
""",
        "faq": [
            ("¿Qué horas cuento como reales?", "Todas las que dedicas al proyecto: reuniones, correos, llamadas, revisiones y cambios. Son las que más se olvidan y las que más rebajan la tarifa."),
            ("¿Es antes o después de impuestos?", "Antes. El precio es sin IVA y los gastos, los del propio proyecto. Los impuestos y tus gastos fijos se cubren con la tarifa por hora."),
            ("¿Cuánto margen añado al presupuestar?", "Mira tu desviación de proyectos anteriores. Sin datos, un 15-25 % de margen es una precaución habitual."),
        ],
        "relacionadas": ["presupuesto-proyecto-freelance", "tarifa-freelance", "horas-facturables-ocupacion", "tarifa-redactor-articulo"],
    },
    {
        "slug": "embudo-seleccion-candidatos",
        "titulo": "Cuántos candidatos necesito para cubrir un puesto",
        "titulo_seo": "Calculadora del embudo de selección: candidatos necesarios para contratar",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas candidaturas, entrevistas y ofertas necesitas para cubrir uno o varios puestos según las tasas de paso de cada fase.",
        "palabras": ["embudo de seleccion", "cuantos candidatos necesito", "funnel de reclutamiento", "ratio candidatos contratacion", "candidaturas por contratacion", "pipeline de seleccion"],
        "intro": "Escribe cuántos puestos quieres cubrir y qué porcentaje pasa cada fase. Te decimos cuántos candidatos necesitas al principio y cuántas entrevistas harás.",
        "campos": [
            {"id": "p", "etiqueta": "Puestos a cubrir", "valor": 1, "unidad": "puestos", "min": 1, "paso": 1},
            {"id": "cv", "etiqueta": "Candidaturas que pasan el filtro de currículum", "valor": 15, "unidad": "%", "min": 0.1, "max": 100, "paso": 1},
            {"id": "ent", "etiqueta": "Preseleccionados que llegan a la entrevista", "valor": 60, "unidad": "%", "min": 0.1, "max": 100, "paso": 1},
            {"id": "of", "etiqueta": "Entrevistados que reciben una oferta", "valor": 20, "unidad": "%", "min": 0.1, "max": 100, "paso": 1},
            {"id": "ac", "etiqueta": "Ofertas que se aceptan", "valor": 80, "unidad": "%", "min": 0.1, "max": 100, "paso": 1},
            {"id": "he", "etiqueta": "Horas de entrevistas por candidato", "valor": 1.5, "unidad": "h", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var ofe = v.p / (v.ac / 100);
var ent = ofe / (v.of / 100);
var pre = ent / (v.ent / 100);
var cand = pre / (v.cv / 100);
return [
  ["Candidaturas que necesitas", Math.ceil(cand - 1e-9), "int"],
  ["Preseleccionados", Math.ceil(pre - 1e-9), "int"],
  ["Entrevistas", Math.ceil(ent - 1e-9), "int"],
  ["Ofertas", Math.ceil(ofe - 1e-9), "int"],
  ["Horas de entrevistas", Math.ceil(ent - 1e-9) * v.he, "horas"],
  ["Candidaturas por cada contratación", cand / v.p, "num"],
  ["Tasa de conversión total", v.p / cand * 100, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se recorre el embudo hacia atrás, desde las contrataciones hasta las candidaturas, dividiendo en cada fase por el porcentaje que la supera:</p>
<code class="formula">ofertas = puestos / % aceptadas</code>
<code class="formula">entrevistas = ofertas / % con oferta</code>
<code class="formula">preseleccionados = entrevistas / % que llegan a la entrevista</code>
<code class="formula">candidaturas = preseleccionados / % que pasa el filtro de CV</code>
<p>Al final se redondea hacia arriba, porque no se puede entrevistar a medio candidato.</p>
<h2>Ejemplo</h2>
<p>Para cubrir 1 puesto con un 80 % de ofertas aceptadas necesitas 1,25 ofertas (2 en la práctica). Si solo un 20 % de los entrevistados recibe oferta, son 6,25 entrevistas (7). Si un 60 % de los preseleccionados llega a la entrevista, necesitas 11 preseleccionados, y si solo un 15 % de los currículos pasa el filtro, <strong>70 candidaturas</strong>. Con hora y media por entrevista, son 10,5 horas de entrevistas.</p>
<h2>Cómo usarlo</h2>
<p>Usa tus propios porcentajes de procesos anteriores. Si un puesto es difícil de cubrir, el filtro de CV suele ser muy estrecho: mejorar la descripción de la oferta o el canal de publicación puede ahorrar muchas candidaturas.</p>
""",
        "faq": [
            ("¿Cuántas candidaturas hacen falta para contratar a una persona?", "Depende mucho del puesto: para perfiles comunes pueden bastar 20 o 30, y para perfiles técnicos escasos pueden hacer falta más de 100."),
            ("¿Qué porcentaje de ofertas se acepta?", "Muchas empresas consideran bueno un 80-90 %. Si baja mucho, revisa el sueldo o la duración del proceso."),
            ("¿Cómo reduzco el tiempo de selección?", "Mejorando las fases con menor porcentaje de paso, haciendo una primera llamada corta antes de la entrevista y respondiendo rápido a los candidatos."),
        ],
        "relacionadas": ["coste-por-contratacion", "coste-vacante-sin-cubrir", "tasa-rotacion-personal", "coste-rotacion-empleado"],
    },
    {
        "slug": "coste-hora-real-empleado",
        "titulo": "Coste por hora real de un empleado",
        "titulo_seo": "Calculadora del coste por hora efectiva de un empleado para la empresa",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto le cuesta a la empresa cada hora trabajada de verdad por un empleado, descontando vacaciones, festivos, ausencias y formación.",
        "palabras": ["coste hora trabajador empresa", "coste por hora efectiva", "coste hora real empleado", "coste hora trabajada", "calcular coste hora personal", "coste hora productiva"],
        "intro": "Escribe lo que cuesta el empleado al año y su jornada. Restamos vacaciones, festivos y ausencias para darte el coste de cada hora trabajada.",
        "campos": [
            {"id": "coste", "etiqueta": "Coste anual del empleado para la empresa", "valor": 35000, "unidad": "€", "min": 0, "paso": 500, "ayuda": "Sueldo bruto más las cotizaciones de la empresa y otros gastos (seguros, beneficios). La calculadora de coste de un empleado te ayuda a obtenerlo."},
            {"id": "hs", "etiqueta": "Horas de jornada a la semana", "valor": 40, "unidad": "h", "min": 1, "paso": 0.5},
            {"id": "vac", "etiqueta": "Días laborables de vacaciones al año", "valor": 22, "unidad": "días", "min": 0, "paso": 1},
            {"id": "fes", "etiqueta": "Festivos que caen en día laborable", "valor": 14, "unidad": "días", "min": 0, "paso": 1, "ayuda": "Los de tu calendario laboral: nacionales, autonómicos y locales."},
            {"id": "aus", "etiqueta": "Días de ausencia al año (bajas, permisos)", "valor": 8, "unidad": "días", "min": 0, "paso": 1},
            {"id": "form", "etiqueta": "Horas de formación al año", "valor": 20, "unidad": "h", "min": 0, "paso": 1},
            {"id": "prod", "etiqueta": "Tiempo productivo de la jornada", "valor": 85, "unidad": "%", "min": 1, "max": 100, "paso": 1, "ayuda": "El resto se va en reuniones internas, gestiones y tiempos muertos."},
        ],
        "calculo": r"""
var hd = v.hs / 5;
var teor = v.hs * 52;
var efe = teor - (v.vac + v.fes + v.aus) * hd - v.form;
if (efe <= 0) return "Con esos días de vacaciones, festivos y ausencias no quedan horas de trabajo.";
var prod = efe * v.prod / 100;
return [
  ["Coste por hora efectiva", v.coste / efe, "eur"],
  ["Coste por hora productiva", v.coste / prod, "eur"],
  ["Coste por hora de contrato (sin descontar nada)", v.coste / teor, "eur"],
  ["Horas efectivas al año", efe, "horas"],
  ["Horas productivas al año", prod, "horas"],
  ["Horas pagadas que no se trabajan", teor - efe, "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">horas teóricas = horas semanales × 52</code>
<code class="formula">horas efectivas = horas teóricas − (vacaciones + festivos + ausencias) × horas al día − formación</code>
<code class="formula">coste por hora efectiva = coste anual / horas efectivas</code>
<p>La hora productiva descuenta además el tiempo que, aun estando en el trabajo, no se dedica a tareas que generan valor directo.</p>
<h2>Ejemplo</h2>
<p>Un empleado que cuesta 35.000 € al año con 40 horas semanales tiene 2.080 horas teóricas: 16,83 € por hora. Restando 44 días de vacaciones, festivos y ausencias (352 horas) y 20 de formación, trabaja 1.708 horas: <strong>20,49 € por hora efectiva</strong>. Si un 85 % del tiempo es productivo, la hora productiva cuesta 24,11 €.</p>
<h2>Para qué sirve</h2>
<p>Es la cifra que hay que usar para calcular el precio de venta de un servicio, el coste de un proyecto o si compensa externalizar una tarea. Usar el coste por hora de contrato hace que los presupuestos salgan demasiado baratos.</p>
""",
        "faq": [
            ("¿Qué incluye el coste anual de un empleado?", "El sueldo bruto con las pagas extra, las cotizaciones a la Seguridad Social que paga la empresa y otros gastos como seguros, dietas o beneficios sociales."),
            ("¿Por qué el coste por hora real es mayor?", "Porque las vacaciones, los festivos y las ausencias se pagan pero no se trabajan. Ese coste se reparte entre las horas que sí se trabajan."),
            ("¿Qué porcentaje de tiempo productivo es normal?", "Depende del puesto. En trabajos de oficina suele estar entre el 70 % y el 85 % por las reuniones y gestiones internas."),
        ],
        "relacionadas": ["coste-empleado", "jornada-anual-horas", "horas-facturables-ocupacion", "tasa-absentismo"],
    },
    {
        "slug": "indice-frecuencia-accidentes",
        "titulo": "Índices de siniestralidad laboral",
        "titulo_seo": "Calculadora del índice de frecuencia, gravedad e incidencia de accidentes de trabajo",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el índice de frecuencia, el índice de gravedad, el índice de incidencia y la duración media de los accidentes de trabajo de tu empresa.",
        "palabras": ["indice de frecuencia accidentes", "indice de gravedad", "indice de incidencia accidentes", "indices de siniestralidad", "como calcular el indice de frecuencia", "estadisticas de accidentabilidad"],
        "intro": "Escribe los accidentes con baja, las jornadas perdidas, las horas trabajadas y la plantilla media. Te damos los índices de siniestralidad que usa el INSST.",
        "campos": [
            {"id": "acc", "etiqueta": "Accidentes con baja en el periodo", "valor": 6, "unidad": "accidentes", "min": 0, "paso": 1, "ayuda": "Los accidentes en jornada de trabajo. Los in itinere (al ir o volver del trabajo) se suelen calcular aparte."},
            {"id": "jor", "etiqueta": "Jornadas perdidas por esos accidentes", "valor": 120, "unidad": "jornadas", "min": 0, "paso": 1},
            {"id": "h", "etiqueta": "Horas trabajadas por toda la plantilla", "valor": 340000, "unidad": "h", "min": 1, "paso": 1000, "ayuda": "Horas realmente trabajadas en el periodo: sin vacaciones, bajas ni permisos."},
            {"id": "t", "etiqueta": "Número medio de trabajadores", "valor": 200, "unidad": "personas", "min": 1, "paso": 1},
        ],
        "calculo": r"""
return [
  ["Índice de frecuencia (por millón de horas)", v.acc * 1e6 / v.h, "num"],
  ["Índice de gravedad (jornadas por mil horas)", v.jor * 1e3 / v.h, "num"],
  ["Índice de incidencia (por cien mil trabajadores)", v.acc * 1e5 / v.t, "num"],
  ["Accidentes por cada mil trabajadores", v.acc * 1e3 / v.t, "num"],
  ["Duración media de las bajas", v.acc > 0 ? v.jor / v.acc : 0, "dias"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Son los índices que define el Instituto Nacional de Seguridad y Salud en el Trabajo (INSST) en su nota técnica de prevención NTP 1211, <em>Estadísticas de accidentabilidad en la empresa</em> (2024):</p>
<code class="formula">índice de frecuencia = accidentes con baja × 1.000.000 / horas trabajadas</code>
<code class="formula">índice de gravedad = jornadas perdidas × 1.000 / horas trabajadas</code>
<code class="formula">índice de incidencia = accidentes con baja × 100.000 / número medio de trabajadores</code>
<code class="formula">duración media = días de baja / accidentes con baja</code>
<p>La incidencia se expresa por cada 100.000 trabajadores, como en las estadísticas oficiales, para que puedas comparar tu empresa con tu sector. También te la damos por cada mil trabajadores, que es más fácil de leer en una empresa pequeña.</p>
<h2>Ejemplo</h2>
<p>Una empresa de 200 trabajadores que en un año ha trabajado 340.000 horas y ha tenido 6 accidentes con baja y 120 jornadas perdidas tiene un <strong>índice de frecuencia de 17,65</strong> accidentes por millón de horas, un índice de gravedad de 0,35 jornadas por mil horas, un índice de incidencia de 3.000 por cien mil trabajadores (30 accidentes por cada mil) y una duración media de 20 días por baja.</p>
<h2>Cómo interpretarlos</h2>
<p>La frecuencia mide cuántos accidentes hay, la gravedad cuánto tiempo de trabajo se pierde y la duración media lo graves que son de media. Compáralos con los de años anteriores y con los de tu sector en las estadísticas oficiales.</p>
""",
        "faq": [
            ("¿Se cuentan los accidentes in itinere?", "Legalmente también son accidentes de trabajo, pero las estadísticas oficiales los dan aparte de los ocurridos en jornada. Para comparar, lo habitual es calcular los índices solo con los accidentes en jornada y, si quieres, los in itinere por separado."),
            ("¿Qué horas trabajadas pongo?", "Las horas realmente trabajadas por toda la plantilla, sin vacaciones, bajas ni permisos. Si no las tienes, una aproximación es multiplicar los trabajadores por su jornada anual efectiva."),
            ("¿Qué jornadas perdidas cuento?", "Los días de baja de los accidentes ocurridos en el periodo, normalmente días naturales. Usa siempre el mismo criterio para poder comparar años."),
        ],
        "relacionadas": ["baja-accidente-laboral", "tasa-absentismo", "coste-baja-empresa", "jornada-anual-horas"],
    },
    {
        "slug": "turnos-cobertura-24-7",
        "titulo": "Personas necesarias para cubrir un puesto 24/7",
        "titulo_seo": "Calculadora de personal para cubrir un puesto 24 horas los 7 días",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántos trabajadores necesitas para cubrir un puesto 24 horas al día, 7 días a la semana, contando vacaciones, festivos y ausencias.",
        "palabras": ["personas para cubrir 24 horas", "cuantos trabajadores para cubrir 24/7", "cobertura 24x7 personal", "calcular plantilla turnos", "puesto 24 horas cuantas personas", "dimensionar turnos"],
        "intro": "Escribe cuántos puestos tienen que estar cubiertos a la vez, las horas y días de servicio y la jornada de cada persona. Te decimos cuánta plantilla necesitas.",
        "campos": [
            {"id": "p", "etiqueta": "Puestos cubiertos a la vez", "valor": 1, "unidad": "puestos", "min": 1, "paso": 1},
            {"id": "h", "etiqueta": "Horas de servicio al día", "valor": 24, "unidad": "h", "min": 1, "max": 24, "paso": 0.5},
            {"id": "d", "etiqueta": "Días de servicio a la semana", "valor": 7, "unidad": "días", "min": 1, "max": 7, "paso": 1},
            {"id": "js", "etiqueta": "Jornada semanal de cada trabajador", "valor": 40, "unidad": "h", "min": 1, "paso": 0.5},
            {"id": "aus", "etiqueta": "Días laborables al año sin trabajar (vacaciones, festivos y ausencias)", "valor": 41, "unidad": "días", "min": 0, "paso": 1, "ayuda": "Por ejemplo: 22 de vacaciones + 14 festivos + 5 de bajas y permisos."},
        ],
        "calculo": r"""
var nec = v.p * v.h * v.d * 365 / 7;
var pers = v.js * 52 - v.aus * v.js / 5;
if (pers <= 0) return "Con tantos días sin trabajar no queda jornada efectiva.";
var n = nec / pers;
return [
  ["Trabajadores necesarios", Math.ceil(n - 1e-9), "int"],
  ["Trabajadores necesarios (exacto)", n, "num"],
  ["Horas a cubrir al año", nec, "horas"],
  ["Horas efectivas de cada trabajador al año", pers, "horas"],
  ["Horas que sobran al redondear", Math.ceil(n - 1e-9) * pers - nec, "horas"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">horas a cubrir al año = puestos × horas al día × días a la semana × 365 / 7</code>
<code class="formula">horas efectivas por persona = jornada semanal × 52 − días sin trabajar × jornada semanal / 5</code>
<code class="formula">trabajadores = horas a cubrir / horas efectivas por persona</code>
<h2>Ejemplo</h2>
<p>Un puesto que tiene que estar cubierto 24 horas los 7 días necesita 8.760 horas al año. Una persona con 40 horas semanales y 41 días laborables sin trabajar (vacaciones, festivos y ausencias) trabaja 2.080 − 328 = 1.752 horas. Hacen falta 8.760 / 1.752 = <strong>5 trabajadores</strong> por cada puesto.</p>
<h2>Cómo interpretarlo</h2>
<p>Es el mínimo de plantilla para que las horas cuadren. Al organizar el cuadrante tendrás que respetar el descanso entre jornadas y el descanso semanal que marquen la ley y tu convenio, y puede hacer falta algo más de margen para cubrir bajas largas o picos de trabajo.</p>
""",
        "faq": [
            ("¿Por qué no bastan 4,2 personas (168 horas entre 40)?", "Porque esa cuenta olvida que cada trabajador tiene vacaciones, festivos y ausencias. Esas horas también hay que cubrirlas, y por eso suelen hacer falta unas 5 personas por puesto 24/7."),
            ("¿Qué días sin trabajar pongo?", "Los días laborables al año que la persona no trabaja: vacaciones, festivos que libra y una estimación de bajas y permisos. Tu convenio dice las vacaciones y la jornada anual."),
            ("¿Sirve para turnos de 12 horas?", "Sí. El número de personas depende de las horas totales, no de cómo se repartan los turnos, siempre que la jornada semanal media sea la que pones."),
        ],
        "relacionadas": ["turnos-rotativos-horas", "jornada-anual-horas", "capacidad-equipo-horas", "tasa-absentismo"],
    },
    {
        "slug": "coste-personal-proyecto",
        "titulo": "Coste de personal de un proyecto",
        "titulo_seo": "Calculadora del coste de personal de un proyecto por perfiles y horas",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Suma el coste de personal de un proyecto con varios perfiles, horas y precio por hora, añade un margen de imprevistos y calcula el precio de venta.",
        "palabras": ["coste de personal proyecto", "presupuesto horas por perfil", "calcular coste proyecto por horas", "coste recursos humanos proyecto", "precio proyecto con margen", "estimacion coste equipo"],
        "intro": "Escribe las horas y el coste por hora de cada perfil del equipo. Te damos el coste de personal, el colchón para imprevistos y el precio con tu margen.",
        "campos": [
            {"id": "perf", "etiqueta": "Perfiles (horas x coste por hora)", "tipo": "texto", "valor": "120 x 45; 80 x 30; 40 x 60", "ejemplo": "Por ejemplo: 120 x 45; 80 x 30 (una pareja de horas y €/hora por perfil)"},
            {"id": "imp", "etiqueta": "Margen para imprevistos", "valor": 10, "unidad": "%", "min": 0, "paso": 1},
            {"id": "mar", "etiqueta": "Margen de beneficio sobre el precio", "valor": 20, "unidad": "%", "min": 0, "max": 99, "paso": 1},
        ],
        "calculo": r"""
var partes = String(v.perf || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(Boolean);
if (!partes.length) return "Escribe al menos un perfil, por ejemplo: 120 x 45.";
var num = function (s) { return Number(s.indexOf(",") >= 0 || /^\d{1,3}(\.\d{3})+$/.test(s) ? s.replace(/\./g, "").replace(",", ".") : s); };
var h = 0, c = 0;
for (var i = 0; i < partes.length; i++) {
  var m = partes[i].match(/^([\d.,]+)\s*(?:x|×|\*|a|por)\s*([\d.,]+)/i);
  if (!m) return "No entiendo '" + partes[i] + "'. Escríbelo como 'horas x coste por hora', por ejemplo: 120 x 45.";
  var a = num(m[1]), b = num(m[2]);
  if (!(a >= 0 && b >= 0)) return "Revisa '" + partes[i] + "'.";
  h += a; c += a * b;
}
if (h <= 0) return "Las horas tienen que ser mayores que cero.";
var imp = c * v.imp / 100;
var tot = c + imp;
var precio = tot / (1 - v.mar / 100);
return [
  ["Coste de personal", c, "eur"],
  ["Imprevistos", imp, "eur"],
  ["Coste total con imprevistos", tot, "eur"],
  ["Precio de venta con tu margen (sin IVA)", precio, "eur"],
  ["Beneficio", precio - tot, "eur"],
  ["Horas totales", h, "horas"],
  ["Coste medio por hora", c / h, "eur"],
  ["Precio medio por hora vendida", precio / h, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">coste de personal = Σ (horas del perfil × coste por hora)</code>
<code class="formula">coste total = coste de personal × (1 + imprevistos)</code>
<code class="formula">precio = coste total / (1 − margen)</code>
<p>El margen se calcula sobre el precio de venta: un 20 % de margen significa que el 20 % de lo que cobras es beneficio.</p>
<h2>Ejemplo</h2>
<p>Un proyecto con 120 horas a 45 €, 80 horas a 30 € y 40 horas a 60 € tiene un coste de personal de 5.400 + 2.400 + 2.400 = 10.200 €. Con un 10 % de imprevistos sube a 11.220 €, y con un margen del 20 % el precio es 11.220 / 0,8 = <strong>14.025 €</strong> sin IVA.</p>
<h2>Qué coste por hora usar</h2>
<p>Usa el coste real por hora de cada perfil, que incluye el sueldo, las cotizaciones de la empresa y las horas que se pagan pero no se trabajan. Si usas solo el sueldo dividido entre las horas del contrato, el proyecto saldrá más barato de lo que cuesta.</p>
""",
        "faq": [
            ("¿Qué margen de imprevistos pongo?", "En proyectos conocidos suele bastar un 5-10 %. En proyectos nuevos o con requisitos poco claros, un 15-25 %."),
            ("¿Margen o recargo?", "Esta calculadora usa margen sobre el precio. Un recargo del 20 % sobre el coste da un precio menor (coste × 1,2) que un margen del 20 % (coste / 0,8)."),
            ("¿Se incluyen otros gastos?", "No: solo el personal. Si el proyecto tiene licencias, viajes o materiales, súmalos aparte al coste total."),
        ],
        "relacionadas": ["coste-hora-real-empleado", "presupuesto-proyecto-freelance", "tarifa-efectiva-proyecto", "capacidad-equipo-horas"],
    },
    {
        "slug": "agentes-tickets-correo",
        "titulo": "Personas para atender tickets o correos",
        "titulo_seo": "Calculadora de agentes necesarios para atender tickets, correos o chats",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas personas necesitas para atender los tickets, correos o chats que recibes cada día según el tiempo por ticket y las ausencias.",
        "palabras": ["cuantos agentes necesito tickets", "personal atencion al cliente correos", "dimensionar soporte tickets", "tickets por agente al dia", "calcular plantilla soporte", "agentes backoffice"],
        "intro": "Escribe cuántos tickets o correos entran al día y cuánto se tarda en cada uno. Te decimos cuántas personas hacen falta y cuántos tickets atiende cada una.",
        "campos": [
            {"id": "t", "etiqueta": "Tickets o correos al día", "valor": 300, "unidad": "tickets", "min": 0, "paso": 1},
            {"id": "min", "etiqueta": "Tiempo medio por ticket", "valor": 8, "unidad": "min", "min": 0.1, "paso": 0.5},
            {"id": "hd", "etiqueta": "Horas de jornada al día por persona", "valor": 8, "unidad": "h", "min": 0.5, "paso": 0.5},
            {"id": "prod", "etiqueta": "Tiempo dedicado a tickets", "valor": 75, "unidad": "%", "min": 1, "max": 100, "paso": 1, "ayuda": "El resto se va en pausas, reuniones, formación y otras tareas."},
            {"id": "aus", "etiqueta": "Ausencias (vacaciones, bajas, permisos)", "valor": 15, "unidad": "%", "min": 0, "max": 90, "paso": 1},
        ],
        "calculo": r"""
var carga = v.t * v.min / 60;
var cap = v.hd * v.prod / 100;
var n = carga / cap;
var nAus = n / (1 - v.aus / 100);
return [
  ["Personas necesarias en plantilla", Math.ceil(nAus - 1e-9), "int"],
  ["Personas trabajando cada día", n, "num"],
  ["Personas en plantilla (exacto)", nAus, "num"],
  ["Horas de trabajo al día", carga, "horas"],
  ["Tickets que atiende cada persona al día", n > 0 ? v.t / n : 0, "num"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">carga diaria = tickets × minutos por ticket / 60</code>
<code class="formula">horas útiles por persona = jornada × % dedicado a tickets</code>
<code class="formula">personas cada día = carga diaria / horas útiles por persona</code>
<code class="formula">plantilla = personas cada día / (1 − % de ausencias)</code>
<h2>Ejemplo</h2>
<p>300 tickets al día de 8 minutos son 40 horas de trabajo. Con jornadas de 8 horas y un 75 % del tiempo dedicado a tickets, cada persona aporta 6 horas útiles: hacen falta 6,67 personas cada día, unos 45 tickets por persona. Con un 15 % de ausencias, la plantilla necesaria es 6,67 / 0,85 = 7,84, es decir, <strong>8 personas</strong>.</p>
<h2>Cuándo usar otra calculadora</h2>
<p>Esta cuenta sirve para trabajo que puede esperar unas horas, como correos o tickets. Para llamadas o chats en directo, donde el cliente espera en cola, usa el modelo Erlang C, que tiene en cuenta el tiempo de espera.</p>
""",
        "faq": [
            ("¿Cómo sé el tiempo medio por ticket?", "Divide las horas dedicadas a tickets en un periodo entre los tickets cerrados en ese periodo. Muchas herramientas de soporte lo dan directamente."),
            ("¿Qué pasa si los tickets llegan en picos?", "La media diaria sirve para la plantilla total, pero en los días o las horas punta necesitarás más gente. Calcula también con el volumen de tu día más cargado."),
            ("¿Qué porcentaje de ausencias es normal?", "Sumando vacaciones, festivos, bajas y permisos, suele estar entre el 12 % y el 20 % de los días laborables."),
        ],
        "relacionadas": ["erlang-c-agentes-call-center", "capacidad-equipo-horas", "tasa-absentismo", "productividad-por-hora"],
    },
    {
        "slug": "compensa-pagar-ahorrar-tiempo",
        "titulo": "¿Compensa pagar para ahorrar tiempo?",
        "titulo_seo": "Calculadora: ¿compensa pagar por un servicio que te ahorra tiempo? Valor de tu hora",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto vale tu hora y si compensa pagar por la limpieza, la comida a domicilio u otro servicio que te ahorra tiempo.",
        "palabras": ["cuanto vale mi hora", "compensa pagar limpieza", "valor de mi tiempo", "pagar por ahorrar tiempo", "merece la pena contratar", "cuanto vale tu tiempo calculadora"],
        "intro": "Escribe lo que ganas, las horas que trabajas y el precio del servicio. Te decimos cuánto vale tu hora y si el servicio te sale a cuenta.",
        "campos": [
            {"id": "ing", "etiqueta": "Ingresos netos al mes", "valor": 2000, "unidad": "€", "min": 0, "paso": 50},
            {"id": "ht", "etiqueta": "Horas que trabajas al mes", "valor": 160, "unidad": "h", "min": 1, "paso": 1, "ayuda": "Suma también el tiempo de ir y volver del trabajo si quieres el valor real de tu hora."},
            {"id": "pr", "etiqueta": "Precio del servicio", "valor": 60, "unidad": "€", "min": 0, "paso": 1},
            {"id": "ha", "etiqueta": "Horas que te ahorra", "valor": 4, "unidad": "h", "min": 0.1, "paso": 0.5},
        ],
        "calculo": r"""
var vh = v.ing / v.ht;
var ch = v.pr / v.ha;
var htr = vh > 0 ? v.pr / vh : 0;
var ver = ch <= vh ? "Compensa: cada hora ahorrada te cuesta menos de lo que ganas en una hora" : "En dinero no compensa: cada hora ahorrada te cuesta más de lo que ganas en una hora";
return [
  ["Valor de tu hora", vh, "eur"],
  ["Coste de cada hora ahorrada", ch, "eur"],
  ["Horas de trabajo que te cuesta el servicio", htr, "horas"],
  ["Horas ganadas (ahorradas − trabajadas para pagarlo)", v.ha - htr, "horas"],
  ["Veredicto", ver, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">valor de tu hora = ingresos netos / horas trabajadas</code>
<code class="formula">coste de cada hora ahorrada = precio del servicio / horas que te ahorra</code>
<p>Si cada hora ahorrada cuesta menos que lo que ganas en una hora, el servicio te devuelve más tiempo del que tienes que trabajar para pagarlo.</p>
<h2>Ejemplo</h2>
<p>Con 2.000 € netos al mes y 160 horas de trabajo, tu hora vale 12,50 €. Una limpieza de 60 € que te ahorra 4 horas cuesta 15 € por hora ahorrada: tienes que trabajar 4,8 horas para pagarla, así que en dinero <strong>no compensa</strong> por 0,8 horas.</p>
<h2>Más allá del dinero</h2>
<p>La cuenta solo compara dinero y tiempo. Puede compensar pagar aunque salga caro si es una tarea que odias, si ese tiempo lo dedicas a descansar o a tu familia o si te permite ganar más trabajando en otra cosa.</p>
""",
        "faq": [
            ("¿Uso el sueldo bruto o el neto?", "El neto: es el dinero que de verdad tienes para pagar el servicio."),
            ("¿Cuento el tiempo de ir al trabajo?", "Si quieres el valor real de tu hora, sí. Al sumar los trayectos, tu hora vale menos y más servicios dejan de compensar en dinero."),
            ("¿Y si soy autónomo?", "Usa lo que ganas de verdad por hora trabajada. Si el tiempo ahorrado lo puedes facturar a un cliente, compensa cuando tu tarifa supera el coste por hora ahorrada."),
        ],
        "relacionadas": ["cuanto-gano-por-minuto", "horas-trabajo-para-comprar", "sueldo-por-hora", "tiempo-trayecto-al-ano"],
    },
    {
        "slug": "clientes-necesarios-freelance",
        "titulo": "Clientes que necesito como freelance",
        "titulo_seo": "Calculadora de clientes o proyectos al mes que necesita un freelance para ganar lo que quiere",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántos clientes o proyectos al mes necesitas como freelance o autónomo para llegar al sueldo neto que quieres, con gastos e impuestos.",
        "palabras": ["cuantos clientes necesito", "clientes necesarios freelance", "cuanto tengo que facturar autonomo", "proyectos al mes para ganar", "facturacion necesaria freelance", "objetivo de ingresos autonomo"],
        "intro": "Escribe lo que quieres ganar limpio, tus gastos, tus impuestos y lo que cobras por proyecto. Te decimos cuánto facturar y cuántos clientes necesitas.",
        "campos": [
            {"id": "neto", "etiqueta": "Ingreso neto que quieres al mes", "valor": 2500, "unidad": "€", "min": 0, "paso": 50},
            {"id": "gas", "etiqueta": "Gastos fijos al mes (cuota de autónomo incluida)", "valor": 500, "unidad": "€", "min": 0, "paso": 10},
            {"id": "imp", "etiqueta": "Impuestos sobre el beneficio (estimado)", "valor": 20, "unidad": "%", "min": 0, "max": 90, "paso": 1, "ayuda": "Tu tipo medio de IRPF aproximado. Lo puedes ver en tu última declaración."},
            {"id": "pr", "etiqueta": "Precio medio por cliente o proyecto (sin IVA)", "valor": 800, "unidad": "€", "min": 1, "paso": 10},
            {"id": "hp", "etiqueta": "Horas por cliente o proyecto", "valor": 20, "unidad": "h", "min": 0, "paso": 1},
            {"id": "hd", "etiqueta": "Horas facturables disponibles al mes", "valor": 120, "unidad": "h", "min": 1, "paso": 1},
        ],
        "calculo": r"""
var ben = v.neto / (1 - v.imp / 100);
var fac = ben + v.gas;
var n = fac / v.pr;
var hn = n * v.hp;
var r = [
  ["Clientes o proyectos al mes", Math.ceil(n - 1e-9), "int"],
  ["Clientes o proyectos (exacto)", n, "num"],
  ["Facturación necesaria al mes (sin IVA)", fac, "eur"],
  ["Facturación necesaria al año (sin IVA)", fac * 12, "eur0"],
  ["Horas necesarias al mes", hn, "horas"],
  ["Ocupación de tus horas disponibles", hn / v.hd * 100, "pct"],
];
if (v.hp > 0) r.push(["Lo que cobras por hora", v.pr / v.hp, "eur"]);
if (hn > v.hd) r.push(["Aviso", "No te llegan las horas: sube el precio o reduce las horas por proyecto", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">beneficio necesario = neto que quieres / (1 − impuestos)</code>
<code class="formula">facturación = beneficio necesario + gastos fijos</code>
<code class="formula">clientes = facturación / precio por cliente</code>
<h2>Ejemplo</h2>
<p>Para ganar 2.500 € netos al mes con 500 € de gastos y un 20 % de impuestos necesitas 3.125 € de beneficio y 3.625 € de facturación. Cobrando 800 € por proyecto son 4,53 proyectos: <strong>5 al mes</strong>. Si cada uno lleva 20 horas, son 91 horas, el 76 % de tus 120 horas facturables, a 40 € la hora.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la ocupación pasa del 80-85 %, te quedará poco margen para buscar clientes, formarte o cubrir imprevistos. En ese caso conviene subir el precio o buscar proyectos más grandes. Los precios son sin IVA: el IVA que cobras no es tuyo, lo ingresas a Hacienda.</p>
""",
        "faq": [
            ("¿Qué tipo de impuestos pongo?", "Una estimación de tu tipo medio de IRPF sobre el beneficio. No es el tipo de retención de tus facturas, sino lo que acabas pagando de verdad en la renta, que depende de tu comunidad y tu situación."),
            ("¿Qué gastos fijos incluyo?", "La cuota de autónomo, la gestoría, el software, el material, el teléfono, el coworking y cualquier otro gasto mensual del negocio."),
            ("¿Cuántas horas facturables tengo al mes?", "Menos de las que trabajas: parte del tiempo se va en buscar clientes, administración y formación. Muchos freelance facturan entre el 60 % y el 75 % de sus horas."),
        ],
        "relacionadas": ["tarifa-freelance", "horas-facturables-ocupacion", "cuota-autonomo", "presupuesto-proyecto-freelance"],
    },
    {
        "slug": "ganancias-conductor-vtc",
        "titulo": "Cuánto gana un conductor de VTC o taxi",
        "titulo_seo": "Calculadora de ganancias de un conductor de VTC o taxi (Uber, Cabify, Bolt): neto al mes y por hora",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula lo que gana de verdad un conductor de VTC o taxi al mes y por hora tras la comisión de la plataforma, el combustible y los gastos fijos.",
        "palabras": ["cuanto gana un conductor de uber", "ganancias conductor vtc", "cuanto gana un taxista", "sueldo conductor cabify", "ganancias bolt conductor", "rentabilidad vtc"],
        "intro": "Escribe lo que facturas a la semana, la comisión, los kilómetros y tus gastos. Te decimos cuánto te queda al mes y por cada hora al volante.",
        "campos": [
            {"id": "fac", "etiqueta": "Facturación de los viajes a la semana (sin IVA)", "valor": 1000, "unidad": "€", "min": 0, "paso": 10},
            {"id": "com", "etiqueta": "Comisión de la plataforma o de la empresa", "valor": 25, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "h", "etiqueta": "Horas de trabajo a la semana", "valor": 50, "unidad": "h", "min": 1, "paso": 1, "ayuda": "Cuenta también el tiempo esperando viajes y yendo a recoger clientes."},
            {"id": "km", "etiqueta": "Kilómetros a la semana", "valor": 1200, "unidad": "km", "min": 0, "paso": 10},
            {"id": "cons", "etiqueta": "Consumo del coche", "valor": 5.5, "unidad": "L/100 km", "min": 0, "paso": 0.1, "ayuda": "Si el coche es eléctrico, pon los kWh/100 km y el precio del kWh en el campo siguiente."},
            {"id": "pc", "etiqueta": "Precio del combustible", "valor": 1.55, "unidad": "€/L", "min": 0, "paso": 0.01},
            {"id": "mant", "etiqueta": "Mantenimiento y neumáticos por km", "valor": 0.03, "unidad": "€/km", "min": 0, "paso": 0.01},
            {"id": "fijos", "etiqueta": "Gastos fijos al mes (coche o licencia, seguro, cuota de autónomo...)", "valor": 900, "unidad": "€", "min": 0, "paso": 10},
        ],
        "calculo": r"""
var sm = 52 / 12;
var ing = v.fac * sm;
var com = ing * v.com / 100;
var kmm = v.km * sm;
var comb = kmm * v.cons / 100 * v.pc;
var mant = kmm * v.mant;
var neto = ing - com - comb - mant - v.fijos;
var hm = v.h * sm;
return [
  ["Te queda al mes (antes del IRPF)", neto, "eur"],
  ["Por hora de trabajo", neto / hm, "eur"],
  ["Facturación al mes", ing, "eur"],
  ["Comisión al mes", com, "eur"],
  ["Combustible al mes", comb, "eur"],
  ["Mantenimiento al mes", mant, "eur"],
  ["Coste por km recorrido", kmm > 0 ? (comb + mant + v.fijos) / kmm : 0, "eur"],
  ["Parte de la facturación que te queda", ing > 0 ? neto / ing * 100 : 0, "pct"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Pasamos todo a meses con 52 / 12 = 4,33 semanas por mes.</p>
<code class="formula">te queda = facturación − comisión − combustible − mantenimiento − gastos fijos</code>
<code class="formula">combustible = km × consumo / 100 × precio</code>
<code class="formula">por hora = lo que te queda / horas trabajadas al mes</code>
<h2>Ejemplo</h2>
<p>Con 1.000 € de viajes a la semana, un 25 % de comisión, 1.200 km semanales con un coche que gasta 5,5 L/100 km a 1,55 €/L, 0,03 €/km de mantenimiento y 900 € de gastos fijos, al mes facturas 4.333 €, pagas 1.083 € de comisión, 443 € de combustible y 156 € de mantenimiento. Te quedan <strong>1.751 €</strong> antes del IRPF: unos 8,08 € por cada una de las 217 horas del mes.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado es antes del IRPF. Si trabajas por cuenta ajena para una empresa de VTC, tu nómina sigue otras reglas: compara esta cifra con lo que te ofrecen. Si las horas son muchas y la cifra por hora es baja, lo que más pesa suele ser la comisión o el alquiler del coche o la licencia.</p>
""",
        "faq": [
            ("¿Pongo la facturación con IVA o sin IVA?", "Sin IVA. El IVA que cobras en los viajes no es tuyo: lo ingresas a Hacienda, aunque puedes descontar el IVA de tus gastos del negocio."),
            ("¿Qué gastos fijos incluyo?", "El alquiler o la cuota del coche, el seguro, la licencia o el alquiler de la autorización, la cuota de autónomo, la gestoría, el teléfono y el lavado del coche."),
            ("¿Por qué cuenta el tiempo de espera?", "Porque es tiempo que dedicas al trabajo aunque no lleves a nadie. Si solo cuentas las horas con cliente, el sueldo por hora parece mucho mayor de lo que es."),
        ],
        "relacionadas": ["ganancias-repartidor-rider", "coste-viaje-coche", "sueldo-por-hora", "cuota-autonomo"],
    },
    {
        "slug": "compensa-trabajar-guarderia",
        "titulo": "¿Compensa trabajar pagando guardería?",
        "titulo_seo": "Calculadora: ¿compensa trabajar pagando guardería o cuidadora? Lo que te queda del sueldo",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto te queda del sueldo después de pagar la guardería o la cuidadora y los gastos de ir a trabajar, y cuánto ganas de verdad por hora.",
        "palabras": ["compensa trabajar pagando guarderia", "merece la pena trabajar con guarderia", "sueldo menos guarderia", "cuidadora o dejar de trabajar", "coste guarderia sueldo", "trabajar o cuidar a los hijos"],
        "intro": "Escribe tu sueldo neto, lo que cuesta la guardería o la cuidadora y los gastos de ir a trabajar. Te decimos cuánto te queda de verdad.",
        "campos": [
            {"id": "neto", "etiqueta": "Sueldo neto al mes", "valor": 1400, "unidad": "€", "min": 0, "paso": 10, "ayuda": "Si cobras 14 pagas, multiplica la nómina por 14 y divide entre 12."},
            {"id": "gu", "etiqueta": "Guardería o cuidadora al mes", "valor": 450, "unidad": "€", "min": 0, "paso": 10},
            {"id": "tr", "etiqueta": "Transporte, comidas y otros gastos de ir a trabajar al mes", "valor": 120, "unidad": "€", "min": 0, "paso": 5},
            {"id": "ay", "etiqueta": "Ayudas, cheque guardería o deducciones al mes", "valor": 0, "unidad": "€", "min": 0, "paso": 5, "ayuda": "Lo que recuperas al mes por ayudas de tu comunidad, ayuntamiento o empresa, o por deducciones en la renta."},
            {"id": "h", "etiqueta": "Horas de trabajo al mes", "valor": 160, "unidad": "h", "min": 1, "paso": 1},
            {"id": "ht", "etiqueta": "Horas de trayecto al mes", "valor": 20, "unidad": "h", "min": 0, "paso": 1},
        ],
        "calculo": r"""
if (v.neto <= 0) return "Escribe un sueldo neto mayor que 0.";
var queda = v.neto - v.gu - v.tr + v.ay;
var horas = v.h + v.ht;
var ver = queda <= 0 ? "En dinero no compensa: los gastos superan al sueldo" : (queda / v.neto < 0.3 ? "Te queda poco: menos del 30 % del sueldo" : "Te queda una parte importante del sueldo");
return [
  ["Te queda al mes", queda, "eur"],
  ["Te queda al año", queda * 12, "eur0"],
  ["Parte del sueldo que te queda", queda / v.neto * 100, "pct"],
  ["Ganancia real por hora (con trayectos)", queda / horas, "eur"],
  ["Sueldo por hora sin descontar nada", v.neto / v.h, "eur"],
  ["Veredicto", ver, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">te queda = sueldo neto − guardería − gastos de ir a trabajar + ayudas</code>
<code class="formula">ganancia real por hora = te queda / (horas de trabajo + horas de trayecto)</code>
<h2>Ejemplo</h2>
<p>Con 1.400 € netos, 450 € de guardería y 120 € de transporte y comidas, te quedan <strong>830 € al mes</strong>, el 59 % del sueldo. Contando 160 horas de trabajo y 20 de trayecto, ganas de verdad 4,61 € por hora, frente a los 8,75 € por hora de la nómina.</p>
<h2>Lo que no sale en la cuenta</h2>
<p>Aunque en dinero quede poco, trabajar suma años cotizados para la jubilación y el paro, mantiene tu experiencia y tu carrera, y el coste de la guardería suele bajar mucho cuando el niño empieza el colegio. Dejar de trabajar unos años puede costar más a largo plazo de lo que ahorras ahora.</p>
""",
        "faq": [
            ("¿Qué ayudas puedo poner?", "Las que de verdad recibas: ayudas de tu comunidad o ayuntamiento para la escuela infantil, el cheque guardería de tu empresa o lo que recuperes en la renta por deducciones. Divide el importe anual entre 12."),
            ("¿Por qué cuento las horas de trayecto?", "Porque también son tiempo que dedicas a trabajar y durante el que alguien cuida a tu hijo. Con ellas ves lo que ganas de verdad por cada hora fuera de casa."),
            ("¿Y si somos dos y solo uno se plantea dejarlo?", "Pon el sueldo de quien se plantea dejar de trabajar y el coste completo de la guardería, que es el gasto que desaparecería."),
        ],
        "relacionadas": ["compensa-pagar-ahorrar-tiempo", "sueldo-neto-espana", "comparar-ofertas-trabajo", "precio-hora-canguro"],
    },
    {
        "slug": "valor-dia-vacaciones",
        "titulo": "Cuánto vale un día de vacaciones o de trabajo",
        "titulo_seo": "Calculadora: cuánto vale en dinero un día de vacaciones o de trabajo según tu sueldo",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto vale en dinero un día de vacaciones, un día laborable y un día de trabajo efectivo a partir de tu sueldo bruto anual.",
        "palabras": ["cuanto vale un dia de vacaciones", "valor dia de trabajo", "cuanto cobro por dia trabajado", "precio dia laborable sueldo", "cuanto valen mis vacaciones", "salario diario"],
        "intro": "Escribe tu sueldo bruto anual, tus festivos y tus vacaciones. Te decimos cuánto vale cada día y cuánto valen tus vacaciones.",
        "campos": [
            {"id": "an", "etiqueta": "Sueldo bruto anual", "valor": 30000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "lab", "etiqueta": "Días laborables al año (lunes a viernes)", "valor": 261, "unidad": "días", "min": 1, "max": 366, "paso": 1, "ayuda": "Un año tiene 260 o 261 días de lunes a viernes. Si trabajas otros días, pon los que te tocan."},
            {"id": "fes", "etiqueta": "Festivos que caen en días laborables", "valor": 14, "unidad": "días", "min": 0, "paso": 1},
            {"id": "vac", "etiqueta": "Días laborables de vacaciones", "valor": 22, "unidad": "días", "min": 0, "paso": 1},
            {"id": "hd", "etiqueta": "Horas por día", "valor": 8, "unidad": "h", "min": 0.5, "paso": 0.5},
            {"id": "n", "etiqueta": "Días que quieres valorar", "valor": 1, "unidad": "días", "min": 0, "paso": 1},
        ],
        "calculo": r"""
var tr = v.lab - v.fes - v.vac;
if (tr <= 0) return "Los festivos y las vacaciones no pueden ser más que los días laborables.";
var dia = v.an / v.lab;
return [
  ["Valor de un día laborable (o de vacaciones)", dia, "eur"],
  ["Valor de los días que quieres valorar", dia * v.n, "eur"],
  ["Lo que cobras por cada día trabajado de verdad", v.an / tr, "eur"],
  ["Valor de todas tus vacaciones", dia * v.vac, "eur"],
  ["Días trabajados de verdad al año", tr, "int"],
  ["Sueldo por hora trabajada de verdad", v.an / (tr * v.hd), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">valor de un día laborable = sueldo anual / días laborables</code>
<code class="formula">días trabajados de verdad = laborables − festivos − vacaciones</code>
<code class="formula">cobro por día trabajado = sueldo anual / días trabajados de verdad</code>
<p>Las vacaciones y los festivos se pagan igual que un día de trabajo, así que el valor de un día de vacaciones es el de un día laborable. Pero como no los trabajas, cada día que sí trabajas te sale mejor pagado.</p>
<h2>Ejemplo</h2>
<p>Con 30.000 € brutos, 261 días laborables, 14 festivos y 22 días de vacaciones, un día laborable vale <strong>114,94 €</strong> y tus vacaciones, 2.528,74 €. Trabajas de verdad 225 días, así que cobras 133,33 € por cada día trabajado y 16,67 € por hora.</p>
<h2>Para qué sirve</h2>
<p>Sirve para saber cuánto te descuentan por un día de permiso sin sueldo, cuánto valen las vacaciones que vendes o compras en un plan de retribución flexible, o para comparar una oferta con más días de vacaciones.</p>
""",
        "faq": [
            ("¿Un día de vacaciones vale lo mismo que uno de trabajo?", "Sí: las vacaciones son retribuidas y se cobran como un día normal. La diferencia es que no trabajas, así que lo que cobras por cada día trabajado de verdad es mayor."),
            ("¿Cuánto me descuentan por un día de permiso no retribuido?", "Depende de tu convenio y de cómo calcule la nómina tu empresa. Muchas dividen el sueldo mensual entre 30 días naturales; esta calculadora usa los días laborables, que es lo útil para comparar ofertas."),
            ("¿Uso el sueldo bruto o el neto?", "Para comparar con tu empresa o una oferta, el bruto. Si quieres saber lo que te llega al bolsillo, pon el neto anual."),
        ],
        "relacionadas": ["sueldo-por-hora", "vacaciones-proporcionales", "comparar-ofertas-trabajo", "cuanto-gano-por-minuto"],
    },
    {
        "slug": "valor-stock-options",
        "titulo": "Cuánto valen mis stock options",
        "titulo_seo": "Calculadora de stock options y phantom shares: cuánto ganas si venden la empresa",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto valen tus stock options o phantom shares si se vende la empresa: precio por acción, ganancia bruta, coste de ejercerlas y neto.",
        "palabras": ["cuanto valen mis stock options", "calculadora stock options", "phantom shares calculadora", "valor opciones startup", "esop calculadora", "precio de ejercicio opciones"],
        "intro": "Escribe la valoración de la empresa, las acciones totales, tus opciones y su precio de ejercicio. Te decimos cuánto ganarías en una venta.",
        "campos": [
            {"id": "val", "etiqueta": "Valoración de la empresa en la venta", "valor": 20000000, "unidad": "€", "min": 0, "paso": 100000},
            {"id": "acc", "etiqueta": "Acciones o participaciones totales (diluidas)", "valor": 1000000, "min": 1, "paso": 1000, "ayuda": "Todas las acciones contando las opciones de todos los empleados. Lo pone en tu plan o lo sabe la empresa."},
            {"id": "op", "etiqueta": "Tus opciones o phantom shares", "valor": 5000, "min": 0, "paso": 100},
            {"id": "ej", "etiqueta": "Precio de ejercicio por acción", "valor": 2, "unidad": "€", "min": 0, "paso": 0.01, "ayuda": "Lo que pagas por cada acción al ejercer. En las phantom shares suele ser 0 o un valor de referencia."},
            {"id": "con", "etiqueta": "Parte consolidada (vesting)", "valor": 100, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "imp", "etiqueta": "Impuestos estimados sobre la ganancia", "valor": 40, "unidad": "%", "min": 0, "max": 90, "paso": 1, "ayuda": "Tu tipo marginal aproximado. Depende de tu país, tu renta y el tipo de plan."},
        ],
        "calculo": r"""
var pa = v.val / v.acc;
var n = v.op * v.con / 100;
var gu = Math.max(0, pa - v.ej);
var bruto = n * gu;
var r = [
  ["Ganancia neta estimada", bruto * (1 - v.imp / 100), "eur"],
  ["Precio por acción en la venta", pa, "eur"],
  ["Opciones consolidadas", n, "num"],
  ["Ganancia bruta", bruto, "eur"],
  ["Coste de ejercer las opciones", n * v.ej, "eur"],
  ["Impuestos estimados", bruto * v.imp / 100, "eur"],
  ["Tu porcentaje de la empresa", v.op / v.acc * 100, "pct"],
];
if (pa <= v.ej) r.push(["Aviso", "El precio por acción no supera el de ejercicio: las opciones no valen nada a esta valoración", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">precio por acción = valoración / acciones totales diluidas</code>
<code class="formula">ganancia bruta = opciones consolidadas × (precio por acción − precio de ejercicio)</code>
<code class="formula">ganancia neta ≈ ganancia bruta × (1 − impuestos)</code>
<h2>Ejemplo</h2>
<p>Si venden la empresa por 20 millones y hay 1.000.000 de acciones diluidas, cada acción vale 20 €. Con 5.000 opciones consolidadas a 2 € de ejercicio ganas 18 € por opción: 90.000 € brutos. Con un 40 % de impuestos te quedan unos <strong>54.000 €</strong>. Tienes el 0,5 % de la empresa.</p>
<h2>Lo que puede cambiar el resultado</h2>
<p>Es una estimación. En una venta real, los inversores suelen cobrar antes gracias a las preferencias de liquidación, y a veces hay deuda o gastos de la operación que reducen lo que llega a los accionistas. Además, la tributación depende de tu país y del plan: en España, por ejemplo, la ganancia de las opciones de empleados suele tributar como rendimiento del trabajo. Consulta las condiciones de tu plan y a un asesor antes de decidir.</p>
""",
        "faq": [
            ("¿Qué son las acciones diluidas?", "Todas las acciones que existirían si se ejercieran todas las opciones y se convirtieran todos los instrumentos de los inversores. Es el número correcto para repartir la valoración."),
            ("¿En qué se diferencian las stock options de las phantom shares?", "Con las stock options compras acciones reales al precio de ejercicio. Las phantom shares no te dan acciones: la empresa te paga en dinero lo que habrían ganado, normalmente solo si hay una venta o una salida a bolsa."),
            ("¿Qué es el vesting?", "El calendario con el que vas ganando el derecho a tus opciones, por ejemplo durante 4 años con un primer año de espera (cliff). Solo cuentan las consolidadas, salvo que el plan diga que se aceleran en una venta."),
        ],
        "relacionadas": ["comparar-ofertas-trabajo", "bonus-objetivos", "per-acciones", "ganancia-perdida-acciones"],
    },
    {
        "slug": "compa-ratio-banda-salarial",
        "titulo": "Compa-ratio y banda salarial",
        "titulo_seo": "Calculadora de compa-ratio: posición de un sueldo dentro de su banda salarial",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el compa-ratio de un sueldo y su posición dentro de la banda salarial: cuánto falta para el punto medio y para el máximo.",
        "palabras": ["compa ratio", "calculadora compa ratio", "banda salarial", "posicion en la banda salarial", "punto medio banda salarial", "penetracion en banda"],
        "intro": "Escribe el sueldo y el mínimo y el máximo de la banda. Te decimos el compa-ratio, la posición en la banda y cuánto falta para el punto medio.",
        "campos": [
            {"id": "s", "etiqueta": "Sueldo bruto anual", "valor": 38000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "mn", "etiqueta": "Mínimo de la banda", "valor": 35000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "mx", "etiqueta": "Máximo de la banda", "valor": 49000, "unidad": "€", "min": 0, "paso": 500},
        ],
        "calculo": r"""
if (v.mx <= v.mn) return "El máximo de la banda tiene que ser mayor que el mínimo.";
var mid = (v.mn + v.mx) / 2;
var cr = v.s / mid * 100;
var pen = (v.s - v.mn) / (v.mx - v.mn) * 100;
var ver = v.s < v.mn ? "Por debajo de la banda" : (v.s > v.mx ? "Por encima de la banda" : (cr < 90 ? "En la parte baja de la banda" : (cr <= 110 ? "Cerca del punto medio" : "En la parte alta de la banda")));
return [
  ["Compa-ratio", cr, "pct"],
  ["Posición dentro de la banda", pen, "pct"],
  ["Punto medio de la banda", mid, "eur0"],
  ["Diferencia con el punto medio", v.s - mid, "eur0"],
  ["Margen hasta el máximo", v.mx - v.s, "eur0"],
  ["Amplitud de la banda", (v.mx - v.mn) / v.mn * 100, "pct"],
  ["Situación", ver, "texto"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">punto medio = (mínimo + máximo) / 2</code>
<code class="formula">compa-ratio = sueldo / punto medio × 100</code>
<code class="formula">posición en la banda = (sueldo − mínimo) / (máximo − mínimo) × 100</code>
<h2>Ejemplo</h2>
<p>Con una banda de 35.000 a 49.000 €, el punto medio es 42.000 €. Un sueldo de 38.000 € tiene un compa-ratio del <strong>90,48 %</strong>, está en el 21,43 % de la banda y le faltan 4.000 € para el punto medio.</p>
<h2>Cómo interpretarlo</h2>
<p>Un compa-ratio del 100 % significa que el sueldo está justo en el punto medio, que suele ser lo que la empresa paga a alguien que domina el puesto. Por debajo del 90 % suele estar quien acaba de entrar o está aprendiendo; por encima del 110 %, quien rinde por encima de lo esperado o lleva mucho tiempo en el puesto. Si estás en la parte alta, las subidas suelen ser menores o pasar por un ascenso.</p>
""",
        "faq": [
            ("¿Qué es un buen compa-ratio?", "Entre el 90 % y el 110 % se considera dentro de mercado para alguien con experiencia en el puesto. No es bueno ni malo por sí solo: depende de tu experiencia y tu rendimiento."),
            ("¿Qué diferencia hay entre compa-ratio y posición en la banda?", "El compa-ratio compara el sueldo con el punto medio; la posición en la banda dice qué parte del recorrido entre el mínimo y el máximo has hecho (0 % en el mínimo, 100 % en el máximo)."),
            ("¿Y si la banda no tiene el punto medio en el centro?", "Algunas empresas fijan un punto medio distinto. En ese caso, divide tu sueldo entre ese punto medio para obtener el compa-ratio."),
        ],
        "relacionadas": ["subida-salarial", "comparar-ofertas-trabajo", "brecha-salarial", "sueldo-por-hora"],
    },
    {
        "slug": "ingresos-adsense-blog",
        "titulo": "Cuánto gana un blog con anuncios",
        "titulo_seo": "Calculadora de ingresos de AdSense: cuánto gana un blog o web según las visitas y el RPM",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto gana una web o un blog con anuncios según las visitas, las páginas por visita y el RPM, y cuántas visitas necesitas para tu objetivo.",
        "palabras": ["cuanto gana un blog", "calculadora adsense", "cuanto paga adsense por visitas", "ingresos web por visitas", "rpm adsense", "cuantas visitas para ganar dinero"],
        "intro": "Escribe las visitas al mes, las páginas que ve cada visitante y tu RPM. Te decimos cuánto ganas y cuántas visitas te hacen falta para tu objetivo.",
        "campos": [
            {"id": "vis", "etiqueta": "Visitas al mes", "valor": 50000, "min": 0, "paso": 1000},
            {"id": "pp", "etiqueta": "Páginas vistas por visita", "valor": 1.5, "min": 0.1, "paso": 0.1},
            {"id": "rpm", "etiqueta": "RPM de página (ingresos por cada 1.000 páginas vistas)", "valor": 4, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Lo ves en el informe de tu red de anuncios. Cambia mucho según el tema y el país de tus lectores."},
            {"id": "gas", "etiqueta": "Gastos de la web al mes (hosting, herramientas...)", "valor": 20, "unidad": "€", "min": 0, "paso": 1},
            {"id": "obj", "etiqueta": "Ingresos que quieres al mes", "valor": 1000, "unidad": "€", "min": 0, "paso": 50},
        ],
        "calculo": r"""
var pv = v.vis * v.pp;
var ing = pv / 1000 * v.rpm;
var porVisita = v.pp * v.rpm / 1000;
var r = [
  ["Ingresos al mes", ing, "eur"],
  ["Ingresos al año", ing * 12, "eur0"],
  ["Beneficio al mes (menos gastos)", ing - v.gas, "eur"],
  ["Páginas vistas al mes", pv, "int"],
  ["Ingresos por cada visita", porVisita, "eur"],
];
if (porVisita > 0) r.push(["Visitas al mes para tu objetivo", Math.ceil((v.obj + v.gas) / porVisita), "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">páginas vistas = visitas × páginas por visita</code>
<code class="formula">ingresos = páginas vistas / 1.000 × RPM</code>
<code class="formula">visitas necesarias = (objetivo + gastos) / (páginas por visita × RPM / 1.000)</code>
<h2>Ejemplo</h2>
<p>Con 50.000 visitas al mes, 1,5 páginas por visita y un RPM de 4 €, tienes 75.000 páginas vistas y ganas <strong>300 € al mes</strong>, 3.600 € al año. Cada visita deja 0,006 €, así que para ganar 1.000 € con 20 € de gastos necesitas 170.000 visitas al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>El RPM depende sobre todo del tema y del país de tus lectores: las webs de finanzas, seguros o tecnología con público de países con anunciantes que pagan más tienen RPM mucho más altos que las de entretenimiento. Subir las páginas por visita con buenos enlaces internos también aumenta los ingresos sin necesitar más tráfico.</p>
""",
        "faq": [
            ("¿Qué es el RPM?", "Los ingresos por cada 1.000 páginas vistas (o impresiones). Resume en una cifra cuánto pagan los anuncios, cuántos hay por página y cuántos se ven."),
            ("¿Cuánto es un RPM normal?", "Varía muchísimo: desde menos de 1 € en temas de ocio con público de países con poca publicidad hasta más de 20 € en finanzas o seguros. Usa el de tu propia web en cuanto lo tengas."),
            ("¿Tengo que declarar lo que gano con AdSense?", "Sí. Son ingresos de una actividad y se declaran en la renta; si es habitual, normalmente hay que darse de alta como autónomo. Consulta tu caso con un asesor."),
        ],
        "relacionadas": ["ganancias-youtube-tiktok", "cpm-cpc-ctr", "tarifa-freelance", "ganancias-afiliacion"],
    },
    {
        "slug": "ganancias-afiliacion",
        "titulo": "Ingresos de marketing de afiliación",
        "titulo_seo": "Calculadora de afiliación: cuánto ganas según los clics, la conversión y la comisión",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto ganas con enlaces de afiliado según los clics, la tasa de conversión, el ticket medio y la comisión, y tu EPC.",
        "palabras": ["cuanto se gana con afiliacion", "calculadora afiliados", "ganancias amazon afiliados", "epc afiliacion", "comision afiliado calculadora", "ingresos marketing de afiliacion"],
        "intro": "Escribe los clics en tus enlaces, cuántos compran, el importe medio y tu comisión. Te decimos lo que ganas y cuánto vale cada clic.",
        "campos": [
            {"id": "cl", "etiqueta": "Clics en tus enlaces al mes", "valor": 5000, "min": 0, "paso": 100},
            {"id": "cv", "etiqueta": "Tasa de conversión (clics que acaban en compra)", "valor": 4, "unidad": "%", "min": 0, "max": 100, "paso": 0.1},
            {"id": "tk", "etiqueta": "Importe medio de cada compra (sin IVA)", "valor": 60, "unidad": "€", "min": 0, "paso": 1},
            {"id": "com", "etiqueta": "Tu comisión", "valor": 5, "unidad": "%", "min": 0, "max": 100, "paso": 0.5},
            {"id": "dev", "etiqueta": "Compras anuladas o devueltas", "valor": 10, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "gas", "etiqueta": "Gastos al mes (anuncios, web, herramientas)", "valor": 50, "unidad": "€", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var ventas = v.cl * v.cv / 100 * (1 - v.dev / 100);
var ing = ventas * v.tk * v.com / 100;
return [
  ["Comisiones al mes", ing, "eur"],
  ["Beneficio al mes (menos gastos)", ing - v.gas, "eur"],
  ["Beneficio al año", (ing - v.gas) * 12, "eur0"],
  ["Ventas válidas al mes", ventas, "num"],
  ["Ganancia por clic (EPC)", v.cl > 0 ? ing / v.cl : 0, "eur"],
  ["Comisión por venta", v.tk * v.com / 100, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ventas válidas = clics × conversión × (1 − devoluciones)</code>
<code class="formula">comisiones = ventas válidas × importe medio × comisión</code>
<code class="formula">EPC = comisiones / clics</code>
<h2>Ejemplo</h2>
<p>Con 5.000 clics, un 4 % de conversión y un 10 % de devoluciones hay 180 ventas válidas. Con 60 € de importe medio y un 5 % de comisión, cada venta deja 3 €: <strong>540 € al mes</strong>. Restando 50 € de gastos quedan 490 €. Cada clic vale 0,108 €.</p>
<h2>Cómo interpretarlo</h2>
<p>El EPC (ganancia por clic) sirve para comparar programas de afiliados y para saber cuánto puedes pagar por un clic en publicidad sin perder dinero: si un clic te cuesta más que tu EPC, la campaña pierde. Las comisiones altas con poca conversión pueden rendir menos que comisiones bajas en productos que se venden mucho.</p>
""",
        "faq": [
            ("¿Qué conversión es normal?", "En tiendas grandes suele estar entre el 2 % y el 10 % de los clics, y es mayor cuando el lector llega con intención de compra, por ejemplo desde una comparativa o una reseña."),
            ("¿Por qué descontar las devoluciones?", "Porque los programas de afiliados anulan la comisión de los pedidos cancelados o devueltos. Si no las cuentas, sobrestimas lo que cobrarás."),
            ("¿Pongo el importe con IVA?", "Normalmente la comisión se calcula sobre el precio sin impuestos ni gastos de envío. Revisa las condiciones de tu programa."),
        ],
        "relacionadas": ["ingresos-adsense-blog", "comision-ventas", "tasa-conversion-ecommerce", "cpm-cpc-ctr"],
    },
    {
        "slug": "ganancias-streamer-twitch",
        "titulo": "Cuánto gana un streamer",
        "titulo_seo": "Calculadora de ganancias de un streamer de Twitch: suscripciones, bits y anuncios",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto gana un streamer al mes con las suscripciones, los bits y donaciones y los anuncios, después del reparto con la plataforma.",
        "palabras": ["cuanto gana un streamer", "cuanto gana un streamer de twitch", "calculadora twitch", "ganancias suscripciones twitch", "cuanto pagan los anuncios en twitch", "ingresos streamer"],
        "intro": "Escribe tus suscriptores, lo que recibes en bits y donaciones y tu audiencia. Te decimos cuánto ganas al mes con cada fuente de ingresos.",
        "campos": [
            {"id": "subs", "etiqueta": "Suscripciones de pago al mes", "valor": 200, "min": 0, "paso": 1},
            {"id": "ps", "etiqueta": "Precio de cada suscripción", "valor": 3.99, "unidad": "€", "min": 0, "paso": 0.01, "ayuda": "El precio que paga el espectador en tu país. Varía según el país y el nivel de suscripción."},
            {"id": "rs", "etiqueta": "Parte de la suscripción para ti", "valor": 50, "unidad": "%", "min": 0, "max": 100, "paso": 1, "ayuda": "Depende de tu acuerdo con la plataforma. Mira las condiciones de tu cuenta."},
            {"id": "don", "etiqueta": "Bits y donaciones al mes", "valor": 150, "unidad": "€", "min": 0, "paso": 5},
            {"id": "esp", "etiqueta": "Espectadores medios en directo", "valor": 150, "min": 0, "paso": 1},
            {"id": "h", "etiqueta": "Horas de directo al mes", "valor": 80, "min": 0, "paso": 1},
            {"id": "ma", "etiqueta": "Minutos de anuncios por hora", "valor": 3, "unidad": "min", "min": 0, "paso": 0.5},
            {"id": "cpm", "etiqueta": "Lo que recibes por cada 1.000 anuncios vistos", "valor": 2.5, "unidad": "€", "min": 0, "paso": 0.1, "ayuda": "Tu parte ya descontada. Cada anuncio dura unos 30 segundos."},
            {"id": "imp", "etiqueta": "Impuestos estimados", "valor": 20, "unidad": "%", "min": 0, "max": 90, "paso": 1},
        ],
        "calculo": r"""
var sub = v.subs * v.ps * v.rs / 100;
var imps = v.esp * v.h * v.ma * 2;
var ads = imps / 1000 * v.cpm;
var bruto = sub + v.don + ads;
return [
  ["Ingresos al mes (antes de impuestos)", bruto, "eur"],
  ["Te queda al mes tras impuestos", bruto * (1 - v.imp / 100), "eur"],
  ["Suscripciones", sub, "eur"],
  ["Bits y donaciones", v.don, "eur"],
  ["Anuncios", ads, "eur"],
  ["Ingresos por hora de directo", v.h > 0 ? bruto / v.h : 0, "eur"],
  ["Ingresos al año", bruto * 12, "eur0"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">suscripciones = suscriptores × precio × tu parte</code>
<code class="formula">anuncios vistos = espectadores × horas × minutos de anuncio por hora × 2</code>
<code class="formula">anuncios = anuncios vistos / 1.000 × lo que recibes por cada 1.000</code>
<p>Multiplicamos por 2 los minutos de anuncio porque cada anuncio dura unos 30 segundos.</p>
<h2>Ejemplo</h2>
<p>Con 200 suscripciones de 3,99 € y la mitad para ti ganas 399 €. Con 150 espectadores durante 80 horas y 3 minutos de anuncios por hora se ven 72.000 anuncios, que a 2,50 € por mil son 180 €. Con 150 € en bits y donaciones, en total ganas <strong>729 € al mes</strong>, unos 583 € tras un 20 % de impuestos.</p>
<h2>Cómo interpretarlo</h2>
<p>Las suscripciones suelen ser la mayor fuente de ingresos y la más estable. Los anuncios dependen mucho de la audiencia y de la época del año. Los patrocinios y colaboraciones con marcas no están incluidos: para muchos streamers medianos son tanto o más que todo lo demás.</p>
""",
        "faq": [
            ("¿Cuánto se queda la plataforma de cada suscripción?", "Depende del acuerdo de cada streamer: el reparto más habitual es a medias, y algunos programas mejoran tu parte. Mira las condiciones en tu panel de creador."),
            ("¿Las suscripciones regaladas cuentan?", "Sí. Una suscripción regalada se paga igual que una normal, así que súmalas al total de suscripciones."),
            ("¿Tengo que declarar lo que gano en Twitch?", "Sí. Son ingresos de una actividad económica y se declaran en la renta; si son habituales, normalmente hay que darse de alta como autónomo. Consulta tu caso con un asesor."),
        ],
        "relacionadas": ["ganancias-youtube-tiktok", "ingresos-patreon-suscriptores", "ingresos-adsense-blog", "cuota-autonomo"],
    },
    {
        "slug": "ingresos-patreon-suscriptores",
        "titulo": "Ingresos de Patreon, Ko-fi o suscripciones de pago",
        "titulo_seo": "Calculadora de ingresos de Patreon o Ko-fi: neto según mecenas, niveles y comisiones",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto te queda al mes con Patreon, Ko-fi o una newsletter de pago según los mecenas de cada nivel, la comisión y los pagos fallidos.",
        "palabras": ["cuanto se gana en patreon", "calculadora patreon", "comision patreon", "ingresos ko-fi", "newsletter de pago ingresos", "cuantos mecenas necesito"],
        "intro": "Escribe cuántos mecenas tienes en cada nivel, sus precios y las comisiones. Te decimos lo que te queda y cuántos mecenas te faltan para tu objetivo.",
        "campos": [
            {"id": "n1", "etiqueta": "Mecenas del nivel 1", "valor": 100, "min": 0, "paso": 1},
            {"id": "p1", "etiqueta": "Precio del nivel 1", "valor": 3, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "n2", "etiqueta": "Mecenas del nivel 2", "valor": 40, "min": 0, "paso": 1},
            {"id": "p2", "etiqueta": "Precio del nivel 2", "valor": 7, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "n3", "etiqueta": "Mecenas del nivel 3", "valor": 10, "min": 0, "paso": 1},
            {"id": "p3", "etiqueta": "Precio del nivel 3", "valor": 15, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "cp", "etiqueta": "Comisión de la plataforma", "valor": 10, "unidad": "%", "min": 0, "max": 100, "paso": 0.5, "ayuda": "Mira la de tu plan: cambia según la plataforma y la fecha de alta."},
            {"id": "cpp", "etiqueta": "Comisión de pago (porcentaje)", "valor": 2.9, "unidad": "%", "min": 0, "max": 100, "paso": 0.1},
            {"id": "cpf", "etiqueta": "Comisión de pago fija por cobro", "valor": 0.3, "unidad": "€", "min": 0, "paso": 0.05},
            {"id": "fall", "etiqueta": "Pagos fallidos o rechazados", "valor": 5, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "obj", "etiqueta": "Ingreso neto que quieres al mes", "valor": 1000, "unidad": "€", "min": 0, "paso": 50},
        ],
        "calculo": r"""
var ok = 1 - v.fall / 100;
var n = (v.n1 + v.n2 + v.n3) * ok;
var bruto = (v.n1 * v.p1 + v.n2 * v.p2 + v.n3 * v.p3) * ok;
var com = bruto * (v.cp + v.cpp) / 100 + n * v.cpf;
var neto = bruto - com;
var r = [
  ["Te queda al mes", neto, "eur"],
  ["Te queda al año", neto * 12, "eur0"],
  ["Cobrado al mes", bruto, "eur"],
  ["Comisiones al mes", com, "eur"],
  ["Parte que se llevan las comisiones", bruto > 0 ? com / bruto * 100 : 0, "pct"],
];
if (n > 0) {
  var np = neto / n;
  r.push(["Neto medio por mecenas", np, "eur"]);
  if (np > 0) r.push(["Mecenas totales para tu objetivo", Math.ceil(v.obj / np / ok), "int"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">cobrado = (mecenas × precio de cada nivel) × (1 − pagos fallidos)</code>
<code class="formula">comisiones = cobrado × (comisión de la plataforma + comisión de pago) + cobros × comisión fija</code>
<code class="formula">mecenas para el objetivo = objetivo / neto medio por mecenas / (1 − pagos fallidos)</code>
<h2>Ejemplo</h2>
<p>Con 100 mecenas a 3 €, 40 a 7 € y 10 a 15 € y un 5 % de pagos fallidos, cobras 693,50 € de 142,5 mecenas. Con un 10 % de plataforma, un 2,9 % más 0,30 € por cobro de pago, las comisiones son 132,21 € y te quedan <strong>561,29 €</strong>. Cada mecenas deja 3,94 € netos: para ganar 1.000 € necesitas 268 mecenas.</p>
<h2>Cómo interpretarlo</h2>
<p>La comisión fija por cobro pesa mucho en los niveles baratos: en uno de 3 €, 0,30 € son un 10 % extra. Por eso suele compensar tener un nivel básico algo más caro o permitir pagos anuales. Recuerda que estos ingresos se declaran en la renta y, si son habituales, suelen requerir el alta como autónomo.</p>
""",
        "faq": [
            ("¿Qué comisiones cobra Patreon?", "Una comisión de plataforma según tu plan y tu fecha de alta, más la de procesamiento del pago, que suele ser un porcentaje más una cantidad fija por cobro. Mira las cifras exactas en tu panel."),
            ("¿Qué son los pagos fallidos?", "Cobros que no se pueden hacer porque la tarjeta caduca o no tiene saldo. Suelen ser entre un 3 % y un 10 % cada mes."),
            ("¿Sirve para una newsletter de pago?", "Sí: pon a tus suscriptores en el nivel 1 con el precio mensual y las comisiones de tu plataforma."),
        ],
        "relacionadas": ["ganancias-streamer-twitch", "churn-mrr-suscripciones", "ganancias-youtube-tiktok", "comision-tpv-pasarela"],
    },
    {
        "slug": "ganancias-podcast-patrocinios",
        "titulo": "Cuánto se gana con un podcast",
        "titulo_seo": "Calculadora de ingresos de un podcast por patrocinios y anuncios según las escuchas y el CPM",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto gana un podcast con anuncios y patrocinios según las descargas por episodio, los huecos de anuncio y el CPM.",
        "palabras": ["cuanto se gana con un podcast", "ingresos podcast", "cpm podcast", "cuanto cobrar por patrocinio podcast", "monetizar podcast calculadora", "precio anuncio podcast"],
        "intro": "Escribe las descargas por episodio, los episodios al mes, los anuncios y el CPM. Te decimos cuánto ganas y cuánto cobrar por patrocinio.",
        "campos": [
            {"id": "d", "etiqueta": "Descargas o escuchas por episodio", "valor": 5000, "min": 0, "paso": 100, "ayuda": "Las de los primeros 30 días tras publicar: es la cifra que suelen pedir los anunciantes."},
            {"id": "ep", "etiqueta": "Episodios al mes", "valor": 4, "min": 0, "paso": 1},
            {"id": "an", "etiqueta": "Anuncios por episodio", "valor": 3, "min": 0, "paso": 1},
            {"id": "cpm", "etiqueta": "CPM (precio por cada 1.000 escuchas de un anuncio)", "valor": 20, "unidad": "€", "min": 0, "paso": 1},
            {"id": "ven", "etiqueta": "Anuncios vendidos", "valor": 70, "unidad": "%", "min": 0, "max": 100, "paso": 5, "ayuda": "Parte de los huecos de anuncio que consigues llenar."},
            {"id": "com", "etiqueta": "Comisión de la red o agencia", "valor": 30, "unidad": "%", "min": 0, "max": 100, "paso": 5, "ayuda": "Pon 0 si vendes los patrocinios tú."},
        ],
        "calculo": r"""
var imp = v.d * v.ep * v.an * v.ven / 100;
var bruto = imp / 1000 * v.cpm;
var neto = bruto * (1 - v.com / 100);
return [
  ["Ingresos al mes para ti", neto, "eur"],
  ["Ingresos al año", neto * 12, "eur0"],
  ["Facturado por anuncios al mes", bruto, "eur"],
  ["Comisión de la red o agencia", bruto - neto, "eur"],
  ["Precio de un anuncio en un episodio", v.d / 1000 * v.cpm, "eur"],
  ["Ingresos por episodio", v.ep > 0 ? neto / v.ep : 0, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">anuncios escuchados = descargas × episodios × anuncios por episodio × parte vendida</code>
<code class="formula">facturado = anuncios escuchados / 1.000 × CPM</code>
<code class="formula">para ti = facturado × (1 − comisión)</code>
<h2>Ejemplo</h2>
<p>Con 5.000 descargas por episodio, 4 episodios al mes y 3 anuncios por episodio, hay 60.000 huecos. Si vendes el 70 %, son 42.000 anuncios escuchados, que a 20 € de CPM suman 840 €. Tras un 30 % de comisión te quedan <strong>588 € al mes</strong>. Un anuncio en un episodio vale 100 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Los anuncios leídos por el propio presentador suelen cobrarse más caros que los insertados automáticamente, y el CPM también sube si la audiencia es de un nicho que interesa a los anunciantes. Muchos podcasts ganan además con suscripciones de pago, directos o mecenazgo.</p>
""",
        "faq": [
            ("¿Qué CPM se paga en un podcast?", "Varía mucho según el idioma, el nicho y el tipo de anuncio. Los leídos por el presentador suelen ir más caros que los anuncios automáticos. Pregunta a tu red o a anunciantes de tu sector."),
            ("¿Cuántas descargas necesito para tener patrocinadores?", "No hay un mínimo fijo: un nicho muy concreto con pocas miles de escuchas puede interesar a una marca especializada. Las redes publicitarias sí suelen pedir un mínimo de descargas."),
            ("¿Cuánto cobrar por un patrocinio de un episodio?", "Una forma sencilla es descargas por episodio / 1.000 × CPM. Con 5.000 descargas y un CPM de 20 €, unos 100 € por anuncio."),
        ],
        "relacionadas": ["ganancias-youtube-tiktok", "ingresos-patreon-suscriptores", "cpm-cpc-ctr", "ingresos-adsense-blog"],
    },
    {
        "slug": "tarifa-fotografo-sesion",
        "titulo": "Precio de una sesión de fotos o una boda",
        "titulo_seo": "Calculadora de tarifa de fotógrafo: cuánto cobrar por una sesión de fotos o un reportaje de boda",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por una sesión de fotos o un reportaje de boda según las horas de sesión y edición, los gastos y el desgaste del equipo.",
        "palabras": ["cuanto cobrar por una sesion de fotos", "precio fotografo boda", "tarifa fotografo", "cuanto cobra un fotografo", "presupuesto reportaje fotografico", "precio sesion fotografica"],
        "intro": "Escribe las horas de sesión, de edición y de gestión, lo que quieres cobrar por hora y tus gastos. Te decimos el precio de la sesión con y sin IVA.",
        "campos": [
            {"id": "hs", "etiqueta": "Horas de sesión o de reportaje", "valor": 8, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "he", "etiqueta": "Horas de edición y selección", "valor": 20, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "ho", "etiqueta": "Horas de reuniones, desplazamiento y entrega", "valor": 4, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "th", "etiqueta": "Lo que quieres cobrar por hora", "valor": 35, "unidad": "€", "min": 0, "paso": 1, "ayuda": "Lo que necesitas por hora para cubrir tu sueldo, la cuota de autónomo y los gastos generales."},
            {"id": "gd", "etiqueta": "Gastos de esta sesión (álbum, impresión, viaje, segundo fotógrafo...)", "valor": 250, "unidad": "€", "min": 0, "paso": 10},
            {"id": "eq", "etiqueta": "Valor de tu equipo", "valor": 6000, "unidad": "€", "min": 0, "paso": 100},
            {"id": "sa", "etiqueta": "Sesiones al año", "valor": 30, "min": 1, "paso": 1},
            {"id": "vu", "etiqueta": "Años que te dura el equipo", "valor": 4, "unidad": "años", "min": 1, "paso": 1},
            {"id": "iva", "etiqueta": "IVA", "valor": 21, "unidad": "%", "min": 0, "max": 100, "paso": 1, "ayuda": "En España se aplica el tipo general del 21 % (artículo 90 de la Ley 37/1992 del IVA). Pon 0 si no aplicas IVA."},
        ],
        "calculo": r"""
var h = v.hs + v.he + v.ho;
var am = v.eq / (v.sa * v.vu);
var precio = h * v.th + v.gd + am;
return [
  ["Precio de la sesión sin IVA", precio, "eur"],
  ["Precio con IVA", precio * (1 + v.iva / 100), "eur"],
  ["Horas totales de trabajo", h, "horas"],
  ["Tu trabajo", h * v.th, "eur"],
  ["Desgaste del equipo por sesión", am, "eur"],
  ["Precio por hora de sesión", v.hs > 0 ? precio / v.hs : 0, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">horas totales = sesión + edición + reuniones y desplazamientos</code>
<code class="formula">desgaste del equipo = valor del equipo / (sesiones al año × años de uso)</code>
<code class="formula">precio = horas totales × precio por hora + gastos + desgaste del equipo</code>
<h2>Ejemplo</h2>
<p>Una boda con 8 horas de reportaje, 20 de edición y 4 de reuniones son 32 horas. A 35 € la hora son 1.120 €. Con 250 € de álbum y gastos y 50 € de desgaste del equipo (6.000 € entre 30 bodas al año durante 4 años), el precio es <strong>1.420 € sin IVA</strong> y 1.718,20 € con un 21 % de IVA.</p>
<h2>Cómo interpretarlo</h2>
<p>El error más común es cobrar solo las horas de la sesión. Por cada hora con la cámara suele haber dos o tres de edición y gestión, por eso el precio por hora de sesión sale mucho más alto que tu precio por hora. Si el resultado está muy por encima de lo que se cobra en tu zona, revisa las horas de edición o el número de sesiones que haces al año.</p>
""",
        "faq": [
            ("¿Cuánto cobrar por hora como fotógrafo?", "Lo que necesitas para cubrir tu sueldo, la cuota de autónomo, el seguro, el software y la publicidad, dividido entre las horas que de verdad trabajas en encargos. La calculadora de tarifa de freelance te ayuda a sacarlo."),
            ("¿Por qué incluir el desgaste del equipo?", "Porque las cámaras, los objetivos y el ordenador se gastan y hay que renovarlos. Si no lo repartes entre las sesiones, acabarás pagándolo de tu sueldo."),
            ("¿El precio lleva IVA?", "Si eres autónomo en España, normalmente sí. A particulares conviene dar el precio con IVA incluido para que no haya sorpresas."),
        ],
        "relacionadas": ["tarifa-freelance", "presupuesto-proyecto-freelance", "precio-servicio-coste-hora", "cuota-autonomo"],
    },
    {
        "slug": "coste-viaje-negocios",
        "titulo": "Presupuesto de un viaje de trabajo",
        "titulo_seo": "Calculadora de presupuesto de un viaje de negocios: transporte, hotel, comidas y coste por día",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el presupuesto de un viaje de trabajo: transporte, hotel, comidas y gastos en destino, con el coste total, por día y por persona.",
        "palabras": ["presupuesto viaje de negocios", "coste viaje de trabajo", "calcular gastos viaje empresa", "presupuesto viaje corporativo", "cuanto cuesta un viaje de trabajo", "gastos de viaje por dia"],
        "intro": "Escribe los días, las personas y lo que cuesta cada parte del viaje. Te decimos el coste total, por día y por persona.",
        "campos": [
            {"id": "p", "etiqueta": "Personas que viajan", "valor": 1, "min": 1, "paso": 1},
            {"id": "d", "etiqueta": "Días de viaje", "valor": 3, "unidad": "días", "min": 1, "paso": 1},
            {"id": "n", "etiqueta": "Noches de hotel", "valor": 2, "unidad": "noches", "min": 0, "paso": 1},
            {"id": "tr", "etiqueta": "Transporte de ida y vuelta por persona (avión, tren...)", "valor": 180, "unidad": "€", "min": 0, "paso": 5},
            {"id": "ho", "etiqueta": "Hotel por noche y habitación", "valor": 95, "unidad": "€", "min": 0, "paso": 5},
            {"id": "hab", "etiqueta": "Personas por habitación", "valor": 1, "min": 1, "paso": 1},
            {"id": "co", "etiqueta": "Comidas por persona y día", "valor": 45, "unidad": "€", "min": 0, "paso": 1},
            {"id": "tl", "etiqueta": "Taxis y transporte en destino por día", "valor": 20, "unidad": "€", "min": 0, "paso": 1, "ayuda": "Para todo el grupo."},
            {"id": "ot", "etiqueta": "Otros gastos (inscripción, aparcamiento, imprevistos)", "valor": 50, "unidad": "€", "min": 0, "paso": 5},
        ],
        "calculo": r"""
var habs = Math.ceil(v.p / v.hab);
var tr = v.tr * v.p;
var ho = v.ho * v.n * habs;
var co = v.co * v.p * v.d;
var tl = v.tl * v.d;
var tot = tr + ho + co + tl + v.ot;
return [
  ["Coste total del viaje", tot, "eur"],
  ["Por día", tot / v.d, "eur"],
  ["Por persona", tot / v.p, "eur"],
  ["Transporte", tr, "eur"],
  ["Hotel (" + habs + (habs == 1 ? " habitación)" : " habitaciones)"), ho, "eur"],
  ["Comidas", co, "eur"],
  ["Transporte en destino", tl, "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">transporte = billete por persona × personas</code>
<code class="formula">hotel = precio por noche × noches × habitaciones</code>
<code class="formula">comidas = precio por persona y día × personas × días</code>
<code class="formula">total = transporte + hotel + comidas + transporte en destino + otros</code>
<h2>Ejemplo</h2>
<p>Una persona, 3 días y 2 noches: 180 € de tren, 190 € de hotel, 135 € de comidas, 60 € de taxis y 50 € de otros gastos. En total, <strong>615 €</strong>, 205 € por día.</p>
<h2>Para qué sirve</h2>
<p>Te ayuda a pedir la aprobación de un viaje, a comparar si compensa ir en persona o hacer una videollamada, o a calcular cuánto cobrar a un cliente por desplazarte. Si la empresa paga dietas en lugar de los gastos reales, mira la calculadora de dietas y kilometraje.</p>
""",
        "faq": [
            ("¿Las dietas que paga la empresa tributan?", "Hasta ciertos importes por día están exentas de IRPF si se cumplen los requisitos del reglamento del impuesto. Consulta la calculadora de dietas y kilometraje exentas."),
            ("¿Cuánto margen dejo para imprevistos?", "Un 10 % del total suele bastar para un viaje corto. Ponlo en otros gastos."),
            ("¿Cómo comparo con hacer la reunión por videollamada?", "Suma al coste del viaje las horas de trabajo que se pierden en los trayectos, multiplicadas por el coste por hora de cada persona."),
        ],
        "relacionadas": ["dietas-kilometraje-exentas", "presupuesto-viaje", "coste-viaje-coche", "coste-hora-real-empleado"],
    },
    {
        "slug": "pluriempleo-horas-ingresos",
        "titulo": "Horas e ingresos con varios trabajos",
        "titulo_seo": "Calculadora de pluriempleo: horas, ingresos totales y sueldo por hora con dos o más trabajos",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Suma las horas y los ingresos de dos o tres trabajos y calcula tu sueldo medio por hora, con y sin trayectos, y cuál te paga mejor.",
        "palabras": ["pluriempleo calculadora", "dos trabajos horas", "sueldo por hora dos trabajos", "cuanto gano con dos trabajos", "compensa un segundo trabajo", "horas totales varios empleos"],
        "intro": "Escribe las horas a la semana y lo que cobras en cada trabajo. Te decimos cuántas horas haces en total, cuánto ganas y cuál te paga mejor por hora.",
        "campos": [
            {"id": "h1", "etiqueta": "Trabajo 1: horas a la semana", "valor": 30, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "s1", "etiqueta": "Trabajo 1: sueldo neto al mes", "valor": 1200, "unidad": "€", "min": 0, "paso": 10},
            {"id": "h2", "etiqueta": "Trabajo 2: horas a la semana", "valor": 12, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "s2", "etiqueta": "Trabajo 2: sueldo neto al mes", "valor": 500, "unidad": "€", "min": 0, "paso": 10},
            {"id": "h3", "etiqueta": "Trabajo 3: horas a la semana", "valor": 0, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "s3", "etiqueta": "Trabajo 3: sueldo neto al mes", "valor": 0, "unidad": "€", "min": 0, "paso": 10},
            {"id": "tt", "etiqueta": "Horas de trayectos a la semana (todos los trabajos)", "valor": 5, "unidad": "h", "min": 0, "paso": 0.5},
        ],
        "calculo": r"""
var sm = 52 / 12;
var hs = v.h1 + v.h2 + v.h3;
if (hs <= 0) return "Escribe las horas de al menos un trabajo.";
var ing = v.s1 + v.s2 + v.s3;
var hm = hs * sm;
var r = [
  ["Ingresos totales al mes", ing, "eur"],
  ["Horas de trabajo a la semana", hs, "horas"],
  ["Horas de trabajo al mes", hm, "horas"],
  ["Sueldo medio por hora", ing / hm, "eur"],
  ["Sueldo por hora contando trayectos", ing / ((hs + v.tt) * sm), "eur"],
];
var mejor = 0, mj = "";
[[v.h1, v.s1, "Trabajo 1"], [v.h2, v.s2, "Trabajo 2"], [v.h3, v.s3, "Trabajo 3"]].forEach(function (t) {
  if (t[0] > 0) {
    var ph = t[1] / (t[0] * sm);
    r.push([t[2] + ": por hora", ph, "eur"]);
    if (ph > mejor) { mejor = ph; mj = t[2]; }
  }
});
r.push(["El que mejor paga por hora", mj, "texto"]);
if (hs + v.tt > 60) r.push(["Aviso", "Más de 60 horas a la semana con trayectos: vigila el descanso", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Pasamos las horas semanales a horas al mes con 52 / 12 = 4,33 semanas por mes.</p>
<code class="formula">sueldo medio por hora = ingresos totales / horas totales al mes</code>
<code class="formula">por hora de cada trabajo = sueldo / (horas a la semana × 4,33)</code>
<h2>Ejemplo</h2>
<p>Con un trabajo de 30 horas por 1.200 € y otro de 12 horas por 500 €, ganas <strong>1.700 € al mes</strong> por 42 horas a la semana, 182 al mes: 9,34 € por hora. El primero paga 9,23 € por hora y el segundo, 9,62 €. Con 5 horas de trayectos a la semana, tu hora real baja a 8,35 €.</p>
<h2>A tener en cuenta</h2>
<p>Con pluriempleo en España cotizas en cada empresa por separado y, si la suma de tus bases supera la base máxima, puedes pedir la devolución del exceso. En la renta, tener dos pagadores puede obligarte a declarar y hacer que salga a pagar, porque cada empresa te retiene como si fuera tu único sueldo. Ten en cuenta también los límites de horas y descansos.</p>
""",
        "faq": [
            ("¿Por qué me sale a pagar la renta con dos trabajos?", "Porque cada empresa calcula tu retención como si solo cobraras su sueldo. Al sumar los dos, el tipo que te corresponde es más alto que el que te han retenido."),
            ("¿Puedo pedir que me retengan más?", "Sí. Puedes pedir a una de las empresas un tipo de retención mayor para no llevarte un susto en la renta."),
            ("¿Cuento el tiempo de trayecto?", "Si quieres saber lo que de verdad ganas por cada hora que dedicas a trabajar, sí. Un segundo trabajo con trayectos largos puede compensar mucho menos de lo que parece."),
        ],
        "relacionadas": ["sueldo-por-hora", "comparar-ofertas-trabajo", "horas-trabajadas-semana", "sueldo-neto-espana"],
    },
    {
        "slug": "ganancias-profesor-online",
        "titulo": "Cuánto gana un profesor online",
        "titulo_seo": "Calculadora de ingresos de un profesor online en plataformas con comisión (neto y por hora)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto ganas dando clases online en plataformas como Preply o Superprof tras la comisión, la preparación, los gastos y los impuestos.",
        "palabras": ["cuanto gana un profesor online", "ganancias preply", "comision plataforma clases online", "cuanto cobrar clases online", "ingresos profesor particular online", "superprof cuanto se gana"],
        "intro": "Escribe las clases que das, su precio y la comisión de la plataforma. Te decimos cuánto te queda al mes y por cada hora que dedicas.",
        "campos": [
            {"id": "cs", "etiqueta": "Clases a la semana", "valor": 20, "min": 0, "paso": 1},
            {"id": "du", "etiqueta": "Duración de cada clase", "valor": 1, "unidad": "h", "min": 0.25, "paso": 0.25},
            {"id": "pr", "etiqueta": "Precio de cada clase", "valor": 18, "unidad": "€", "min": 0, "paso": 0.5},
            {"id": "com", "etiqueta": "Comisión de la plataforma", "valor": 18, "unidad": "%", "min": 0, "max": 100, "paso": 1, "ayuda": "Mira la tuya: en muchas plataformas baja cuantas más horas das."},
            {"id": "hp", "etiqueta": "Horas de preparación a la semana", "valor": 4, "unidad": "h", "min": 0, "paso": 0.5},
            {"id": "gas", "etiqueta": "Gastos al mes (internet, material, software)", "valor": 30, "unidad": "€", "min": 0, "paso": 5},
            {"id": "imp", "etiqueta": "Impuestos y cotización estimados", "valor": 15, "unidad": "%", "min": 0, "max": 90, "paso": 1},
        ],
        "calculo": r"""
var sm = 52 / 12;
var cm = v.cs * sm;
var bruto = cm * v.pr;
var com = bruto * v.com / 100;
var antes = bruto - com - v.gas;
var neto = antes * (1 - v.imp / 100);
var hm = (v.cs * v.du + v.hp) * sm;
return [
  ["Te queda al mes", neto, "eur"],
  ["Por hora dedicada (clases y preparación)", hm > 0 ? neto / hm : 0, "eur"],
  ["Cobrado por las clases al mes", bruto, "eur"],
  ["Comisión de la plataforma al mes", com, "eur"],
  ["Antes de impuestos", antes, "eur"],
  ["Clases al mes", cm, "num"],
  ["Te queda de cada clase (antes de impuestos)", v.pr * (1 - v.com / 100), "eur"],
];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Pasamos las clases semanales a meses con 52 / 12 = 4,33 semanas por mes.</p>
<code class="formula">cobrado = clases al mes × precio</code>
<code class="formula">te queda = (cobrado − comisión − gastos) × (1 − impuestos)</code>
<code class="formula">por hora = te queda / (horas de clase + horas de preparación)</code>
<h2>Ejemplo</h2>
<p>Con 20 clases de una hora a la semana a 18 €, al mes das 86,7 clases y cobras 1.560 €. La plataforma se queda un 18 % (280,80 €) y tienes 30 € de gastos: 1.249,20 € antes de impuestos. Con un 15 % de impuestos te quedan <strong>1.061,82 €</strong>, unos 10,21 € por cada una de las 104 horas que dedicas al mes.</p>
<h2>Cómo interpretarlo</h2>
<p>La preparación, los mensajes con los alumnos y las clases canceladas no se pagan, así que tu sueldo real por hora es menor que el precio de la clase menos la comisión. Algunas plataformas se quedan entera la primera clase con cada alumno nuevo: si captas muchos, cuéntalo como un gasto más.</p>
""",
        "faq": [
            ("¿Cuánto se queda la plataforma?", "Depende de la plataforma y, en algunas, de las horas que llevas dadas: la comisión suele bajar a medida que das más clases. Mira las condiciones de tu cuenta."),
            ("¿Tengo que darme de alta como autónomo?", "Si das clases de forma habitual, normalmente sí, y los ingresos se declaran en la renta. Consulta tu caso con un asesor."),
            ("¿Compensa dar clases fuera de la plataforma?", "Te ahorras la comisión, pero tienes que buscar tú a los alumnos y cobrarles. Muchas plataformas prohíben llevarse a sus alumnos fuera."),
        ],
        "relacionadas": ["precio-clases-particulares", "tarifa-freelance", "sueldo-por-hora", "ingresos-curso-online"],
    },
    {
        "slug": "ingresos-curso-online",
        "titulo": "Ingresos de vender un curso online",
        "titulo_seo": "Calculadora de ingresos de un curso online: beneficio neto según ventas, comisiones y publicidad",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto ganas vendiendo un curso online según el precio, las ventas, las comisiones, las devoluciones y la publicidad, y cuándo recuperas lo invertido.",
        "palabras": ["cuanto se gana con un curso online", "ingresos curso online", "rentabilidad infoproducto", "vender curso hotmart comision", "beneficio curso online calculadora", "cuanto cobrar por un curso online"],
        "intro": "Escribe el precio del curso, las ventas al mes, las comisiones y lo que gastas en publicidad. Te decimos el beneficio y cuándo recuperas lo invertido.",
        "campos": [
            {"id": "pr", "etiqueta": "Precio del curso (sin IVA)", "valor": 97, "unidad": "€", "min": 0, "paso": 1},
            {"id": "v", "etiqueta": "Ventas al mes", "valor": 30, "min": 0, "paso": 1},
            {"id": "cp", "etiqueta": "Comisión de la plataforma", "valor": 5, "unidad": "%", "min": 0, "max": 100, "paso": 0.5},
            {"id": "cpa", "etiqueta": "Comisión de pago", "valor": 3, "unidad": "%", "min": 0, "max": 100, "paso": 0.5},
            {"id": "dev", "etiqueta": "Devoluciones", "valor": 5, "unidad": "%", "min": 0, "max": 100, "paso": 1},
            {"id": "pub", "etiqueta": "Publicidad al mes", "valor": 800, "unidad": "€", "min": 0, "paso": 10},
            {"id": "her", "etiqueta": "Herramientas y otros gastos al mes", "valor": 50, "unidad": "€", "min": 0, "paso": 5},
            {"id": "ini", "etiqueta": "Inversión para crear el curso", "valor": 3000, "unidad": "€", "min": 0, "paso": 100, "ayuda": "Equipo, edición, diseño y lo que valoras tu tiempo de grabación."},
        ],
        "calculo": r"""
var val = v.v * (1 - v.dev / 100);
var ing = val * v.pr;
var com = ing * (v.cp + v.cpa) / 100;
var ben = ing - com - v.pub - v.her;
var r = [
  ["Beneficio al mes", ben, "eur"],
  ["Beneficio al año", ben * 12, "eur0"],
  ["Ingresos al mes (sin devoluciones)", ing, "eur"],
  ["Comisiones al mes", com, "eur"],
  ["Coste de publicidad por venta", v.v > 0 ? v.pub / v.v : 0, "eur"],
  ["Te queda de cada venta (antes de publicidad)", v.pr * (1 - (v.cp + v.cpa) / 100), "eur"],
];
if (ben > 0) r.push(["Meses para recuperar la inversión", v.ini / ben, "meses"]);
else r.push(["Aviso", "Con estos números pierdes dinero cada mes: sube el precio o baja la publicidad", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ingresos = ventas × (1 − devoluciones) × precio</code>
<code class="formula">beneficio = ingresos − comisiones − publicidad − herramientas</code>
<code class="formula">meses para recuperar = inversión inicial / beneficio al mes</code>
<h2>Ejemplo</h2>
<p>Con un curso de 97 €, 30 ventas al mes y un 5 % de devoluciones, ingresas 2.764,50 €. Las comisiones (8 %) son 221,16 € y gastas 800 € en publicidad y 50 € en herramientas: te quedan <strong>1.693,34 € al mes</strong>. Recuperas los 3.000 € invertidos en 1,8 meses. Cada venta te cuesta 26,67 € de publicidad.</p>
<h2>Cómo interpretarlo</h2>
<p>La cifra clave es el coste de publicidad por venta frente a lo que te queda de cada venta: si se acercan, cada venta deja muy poco. Los precios son sin IVA: si vendes a particulares de la Unión Europea, en general tienes que cobrar el IVA del país del comprador, aunque algunas plataformas lo gestionan por ti.</p>
""",
        "faq": [
            ("¿Qué comisiones cobran las plataformas de cursos?", "Varía mucho: algunas cobran una cuota mensual y una comisión baja, y otras solo un porcentaje por venta más la comisión de pago. Si vendes con afiliados, súmales su comisión."),
            ("¿Cuánto cobrar por un curso online?", "Depende del problema que resuelve y del público. Prueba precios distintos: un precio más alto con menos ventas a menudo deja más beneficio porque la publicidad por venta pesa menos."),
            ("¿Incluyo mi tiempo en la inversión?", "Sí, si quieres saber si de verdad te compensa. Multiplica las horas de preparación y grabación por lo que valoras tu hora."),
        ],
        "relacionadas": ["ganancias-profesor-online", "ganancias-afiliacion", "roi-marketing", "punto-equilibrio"],
    },
{
        "slug": "horas-trabajadas-en-la-vida",
        "titulo": "Cuántas horas trabajarás en toda tu vida",
        "titulo_seo": "¿Cuántas horas trabajamos en la vida? Calcula tus horas de trabajo y trayecto en toda la vida laboral",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas horas trabajarás en toda tu vida laboral, más el tiempo de ir y volver, y qué parte de tu vida y de tus horas despierto supone.",
        "palabras": ["horas trabajadas en la vida", "cuantas horas trabajamos en la vida", "horas de trabajo en toda la vida", "cuantos años de mi vida trabajo", "tiempo de vida trabajando", "horas laborales vida"],
        "intro": "Pon a qué edad empezaste (o empezarás) a trabajar, hasta qué edad piensas hacerlo, tu jornada y las semanas al año que no trabajas entre vacaciones y festivos.",
        "campos": [
            {"id": "ei", "etiqueta": "Edad a la que empiezas a trabajar", "valor": 22, "paso": 1, "min": 10, "max": 90, "unidad": "años"},
            {"id": "ef", "etiqueta": "Edad a la que dejas de trabajar", "valor": 67, "paso": 1, "min": 11, "max": 100, "unidad": "años"},
            {"id": "h", "etiqueta": "Horas de trabajo a la semana", "valor": 40, "paso": 0.5, "min": 0, "max": 168, "unidad": "h"},
            {"id": "d", "etiqueta": "Días de trabajo a la semana", "valor": 5, "paso": 1, "min": 1, "max": 7, "unidad": "días"},
            {"id": "s", "etiqueta": "Semanas al año sin trabajar (vacaciones y festivos)", "valor": 7, "paso": 0.5, "min": 0, "max": 52, "unidad": "semanas"},
            {"id": "tr", "etiqueta": "Trayecto al día, ida y vuelta", "valor": 40, "paso": 1, "min": 0, "unidad": "minutos"},
        ],
        "calculo": r"""
var ei = +v.ei, ef = +v.ef, h = +v.h, d = +v.d, s = +v.s, tr = +v.tr;
if (!(ef > ei)) return "La edad final tiene que ser mayor que la de inicio.";
if (!(h > 0 && d >= 1 && s >= 0 && s < 52)) return "Revisa la jornada y las semanas sin trabajar.";
var anios = ef - ei, sem = 52.18 - s, ht = anios * sem * h, htr = anios * sem * d * tr / 60, tot = ht + htr;
var vida = anios * 365.25 * 24, desp = anios * 365.25 * 16;
return [["Horas de trabajo en toda la vida", Math.round(ht), "int"], ["Horas de trayecto", Math.round(htr), "int"], ["Total trabajo + trayecto (horas)", Math.round(tot), "int"],
        ["Equivale a (días enteros de 24 h)", tot / 24, "num"], ["Equivale a (años enteros de 24 h)", tot / 8766, "num"],
        ["Parte del tiempo de esos años", tot / vida * 100, "pct"], ["Parte de las horas despierto de esos años (16 h al día)", tot / desp * 100, "pct"],
        ["Años de vida laboral", anios, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se multiplican los años de vida laboral por las semanas que trabajas cada año y por las horas de cada semana. Al tiempo de trabajo se le suma el del trayecto, que se cuenta por cada día trabajado:</p>
<code class="formula">semanas trabajadas al año = 52,18 − semanas de vacaciones y festivos<br>horas de trabajo = años × semanas al año × horas a la semana<br>horas de trayecto = años × semanas al año × días a la semana × minutos ÷ 60</code>
<p>Para comparar, el total se divide entre todas las horas de esos años (8.766 al año) y entre las horas que pasas despierto, suponiendo 8 horas de sueño.</p>
<h2>Ejemplo</h2>
<p>De los 22 a los 67 años son 45 años. Con 40 horas a la semana y 7 semanas sin trabajar al año (unos 22 días de vacaciones y 14 festivos), salen 45 × 45,18 × 40 = <strong>81.324 horas</strong> de trabajo. Con 40 minutos de trayecto al día se suman otras 6.777 horas: en total, 88.101 horas, el equivalente a más de 10 años seguidos día y noche y alrededor de un tercio de las horas despierto de esa etapa.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación con una jornada constante: en la realidad hay años con más horas, jornadas parciales, paro o excedencias. Sirve para darse cuenta del peso del trabajo y del trayecto en la vida, por ejemplo al comparar una oferta con teletrabajo o más cerca de casa.</p>
""",
        "faq": [
            ("¿Cuántas horas trabaja una persona en toda su vida?", "Con una jornada de 40 horas durante 45 años, unas 80.000 horas, sin contar el trayecto. Equivale a más de 9 años seguidos día y noche."),
            ("¿Qué parte de la vida pasamos trabajando?", "Durante la vida laboral, con jornada completa, en torno a un 20 % de todas las horas y alrededor de un 30 % de las horas despierto."),
            ("¿Cuentan las vacaciones y los festivos?", "Sí: pon las semanas al año que no trabajas. En España, con unos 22 días laborables de vacaciones y 14 festivos, salen unas 7 semanas."),
        ],
        "relacionadas": ["dias-para-jubilacion", "tiempo-trayecto-al-ano", "jornada-anual-horas", "horas-trabajo-para-comprar"],
    },
    {
        "slug": "tarifa-transcripcion-audio",
        "titulo": "Tarifa de transcripción de audio: precio y horas",
        "titulo_seo": "Cuánto cobrar por transcribir un audio: precio por minuto y horas de trabajo (calculadora)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por transcribir un audio o un vídeo, las horas de trabajo que lleva y lo que ganas por hora real según tu tarifa por minuto.",
        "palabras": ["tarifa transcripcion", "cuanto cobrar por transcribir", "precio transcripcion por minuto", "cuanto se tarda en transcribir una hora de audio", "precio transcribir audio", "transcripcion freelance tarifa"],
        "intro": "Pon los minutos de audio, cuántas horas tardas en transcribir una hora de audio (depende de la calidad y del número de voces), tu tarifa por minuto y lo que quieres ganar por hora.",
        "campos": [
            {"id": "min", "etiqueta": "Duración del audio", "valor": 60, "paso": "any", "min": 0, "unidad": "minutos"},
            {"id": "r", "etiqueta": "Horas de trabajo por cada hora de audio", "valor": 4, "paso": 0.5, "min": 0.5, "unidad": "h"},
            {"id": "t", "etiqueta": "Tarifa por minuto de audio", "valor": 1, "paso": "any", "min": 0, "unidad": "€/min"},
            {"id": "obj", "etiqueta": "Lo que quieres ganar por hora de trabajo", "valor": 20, "paso": "any", "min": 0, "unidad": "€/h"},
        ],
        "calculo": r"""
var min = +v.min, r = +v.r, t = +v.t, obj = +v.obj;
if (!(min > 0 && r > 0)) return "Pon los minutos de audio y las horas por hora de audio.";
var horas = min / 60 * r, precio = min * t, res = [["Horas de trabajo", horas, "horas"], ["Precio con tu tarifa", precio, "eur"]];
if (t > 0) res.push(["Lo que ganas por hora de trabajo", precio / horas, "eur"]);
if (obj > 0) { var tn = obj * r / 60; res.push(["Tarifa por minuto para ganar tu objetivo", tn, "eur"]); res.push(["Precio total con esa tarifa", tn * min, "eur"]); }
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Transcribir lleva mucho más tiempo que lo que dura el audio: hay que parar, rebobinar, buscar nombres y revisar. Con un audio limpio y una voz, una persona con práctica tarda unas 3 o 4 horas por cada hora de audio; con varias voces, ruido, acentos o términos técnicos puede pasar de 6. La calculadora cruza ese ritmo con la tarifa:</p>
<code class="formula">horas de trabajo = minutos de audio ÷ 60 × horas por hora de audio<br>precio = minutos × tarifa por minuto<br>ganancia por hora = precio ÷ horas de trabajo<br>tarifa necesaria = objetivo por hora × horas por hora de audio ÷ 60</code>
<h2>Ejemplo</h2>
<p>Una entrevista de 60 minutos a 4 horas por hora de audio son 4 horas de trabajo. A 1 €/minuto cobras 60 €, es decir, <strong>15 € por hora</strong>. Para ganar 20 € por hora tendrías que cobrar 20 × 4 ÷ 60 = 1,33 € por minuto, 80 € en total.</p>
<h2>Cómo interpretarlo</h2>
<p>Mide tu ritmo real con un par de encargos antes de fijar precios. Es habitual cobrar más por audios difíciles, por entrega urgente, por transcripción literal (con muletillas y pausas) o por añadir marcas de tiempo. Si trabajas como autónomo, recuerda que de lo que cobras salen la cuota, los impuestos y el tiempo que no facturas.</p>
""",
        "faq": [
            ("¿Cuánto se tarda en transcribir una hora de audio?", "Entre 3 y 4 horas con un audio claro y una sola voz, y 6 horas o más si hay varias personas, ruido o vocabulario técnico."),
            ("¿Cuánto cobrar por minuto de transcripción?", "Depende del idioma, la dificultad y el mercado. Lo mejor es partir de lo que quieres ganar por hora y de tu ritmo: con 4 horas por hora de audio y 20 €/h, sale a 1,33 € por minuto."),
            ("¿Se cobra por minuto de audio o por hora de trabajo?", "Lo habitual es cobrar por minuto de audio, porque el cliente sabe lo que va a pagar desde el principio. La hora de trabajo te sirve para comprobar que la tarifa te compensa."),
        ],
        "relacionadas": ["tarifa-traduccion-palabra", "tarifa-redactor-articulo", "tarifa-freelance", "tarifa-efectiva-proyecto"],
    },
    {
        "slug": "llamadas-necesarias-ventas",
        "titulo": "Llamadas y reuniones necesarias para el objetivo de ventas",
        "titulo_seo": "Cuántas llamadas necesito para cumplir mi objetivo de ventas (embudo comercial)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas llamadas, conversaciones y reuniones necesitas para llegar a tu objetivo de ventas según tus tasas de conversión, y cuántas al día.",
        "palabras": ["cuantas llamadas necesito para vender", "embudo de ventas calculadora", "llamadas en frio objetivo", "tasa de conversion ventas", "actividad comercial necesaria", "reuniones necesarias ventas", "pipeline ventas calculadora"],
        "intro": "Pon tu objetivo de facturación, el importe medio de cada venta y tus tasas de conversión en cada paso. Si no las conoces, usa las de los últimos meses.",
        "campos": [
            {"id": "obj", "etiqueta": "Objetivo de facturación del periodo", "valor": 20000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "tk", "etiqueta": "Importe medio de cada venta", "valor": 2000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "c1", "etiqueta": "Llamadas en las que hablas con alguien", "valor": 30, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "c2", "etiqueta": "Conversaciones que acaban en reunión", "valor": 20, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "c3", "etiqueta": "Reuniones que acaban en venta", "valor": 25, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "dias", "etiqueta": "Días laborables del periodo", "valor": 20, "paso": 1, "min": 1, "unidad": "días"},
        ],
        "calculo": r"""
var obj = +v.obj, tk = +v.tk, c1 = +v.c1 / 100, c2 = +v.c2 / 100, c3 = +v.c3 / 100, dias = +v.dias;
if (!(obj > 0 && tk > 0)) return "Pon el objetivo y el importe medio de cada venta.";
if (!(c1 > 0 && c2 > 0 && c3 > 0 && c1 <= 1 && c2 <= 1 && c3 <= 1)) return "Las tasas de conversión tienen que estar entre 0 y 100 %.";
if (!(dias >= 1)) return "Pon los días laborables.";
var ventas = Math.ceil(obj / tk - 1e-9), reun = Math.ceil(ventas / c3 - 1e-9), conv = Math.ceil(reun / c2 - 1e-9), llam = Math.ceil(conv / c1 - 1e-9);
return [["Llamadas necesarias", llam, "int"], ["Conversaciones", conv, "int"], ["Reuniones", reun, "int"], ["Ventas", ventas, "int"],
        ["Llamadas al día", llam / dias, "num"], ["Reuniones a la semana (5 días)", reun / dias * 5, "num"],
        ["Conversión total de llamada a venta", c1 * c2 * c3 * 100, "pct"], ["Facturación por cada llamada", obj / llam, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un embudo comercial va de muchas llamadas a pocas ventas. Se parte del objetivo y se sube hacia atrás dividiendo por la tasa de conversión de cada paso:</p>
<code class="formula">ventas = objetivo ÷ importe medio<br>reuniones = ventas ÷ % de reuniones que cierran<br>conversaciones = reuniones ÷ % de conversaciones que dan reunión<br>llamadas = conversaciones ÷ % de llamadas en las que hablas con alguien</code>
<p>Cada paso se redondea hacia arriba, porque no se puede hacer media reunión.</p>
<h2>Ejemplo</h2>
<p>Para facturar 20.000 € con ventas de 2.000 € hacen falta 10 ventas. Si cierras 1 de cada 4 reuniones, necesitas 40 reuniones; si 1 de cada 5 conversaciones da reunión, 200 conversaciones; y si hablas con alguien en el 30 % de las llamadas, <strong>667 llamadas</strong>. En 20 días laborables son unas 33 llamadas al día.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado muestra dónde está la palanca: mejorar un poco una tasa reduce mucho la actividad necesaria. Pasar del 25 al 33 % de cierre en reuniones baja las llamadas de 667 a unas 500. Usa tus datos reales del CRM y revísalos cada mes: las tasas cambian con el producto, el precio y la calidad de la lista de contactos.</p>
""",
        "faq": [
            ("¿Cuántas llamadas hacen falta para conseguir una venta?", "Depende de tu embudo. Con un 30 % de contacto, un 20 % de reuniones y un 25 % de cierre, una de cada 67 llamadas acaba en venta."),
            ("¿Qué es una buena tasa de cierre?", "Varía mucho por sector y por tipo de venta. Lo importante es medir la tuya y ver cómo evoluciona: en venta consultiva entre empresas es habitual cerrar entre el 15 y el 30 % de las reuniones."),
            ("¿Qué hago si me salen demasiadas llamadas al día?", "Mejora alguna tasa de conversión (mejor lista de contactos, mejor guion, mejor seguimiento) o sube el importe medio de cada venta: las dos cosas reducen mucho la actividad necesaria."),
        ],
        "relacionadas": ["objetivo-ventas-diario", "comision-ventas", "embudo-seleccion-candidatos", "objetivo-ventas-beneficio"],
    },
    {
        "slug": "calendario-vacaciones-equipo-cobertura",
        "titulo": "Vacaciones del equipo sin bajar de la cobertura mínima",
        "titulo_seo": "Cuántas personas pueden coger vacaciones a la vez: reparto de vacaciones con cobertura mínima",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántas personas del equipo pueden estar de vacaciones a la vez sin bajar de la cobertura mínima y si caben todas las vacaciones en el periodo.",
        "palabras": ["reparto de vacaciones equipo", "cuantas personas pueden coger vacaciones a la vez", "cobertura minima vacaciones", "planificar vacaciones equipo", "calendario vacaciones empresa", "turnos de vacaciones"],
        "intro": "Pon cuántas personas tiene el equipo, cuántos días laborables de vacaciones tiene cada una, cuántas tienen que estar siempre trabajando y los días laborables del periodo en que se pueden coger.",
        "campos": [
            {"id": "n", "etiqueta": "Personas en el equipo", "valor": 8, "paso": 1, "min": 1},
            {"id": "dv", "etiqueta": "Días laborables de vacaciones por persona", "valor": 22, "paso": 1, "min": 0, "unidad": "días"},
            {"id": "cob", "etiqueta": "Personas que tienen que estar siempre trabajando", "valor": 6, "paso": 1, "min": 0},
            {"id": "p", "etiqueta": "Días laborables del periodo para coger vacaciones", "valor": 220, "paso": 1, "min": 1, "unidad": "días"},
        ],
        "calculo": r"""
var n = Math.round(+v.n), dv = +v.dv, cob = Math.round(+v.cob), p = Math.round(+v.p);
if (!(n >= 1 && dv >= 0 && p >= 1)) return "Revisa los datos del equipo y del periodo.";
if (cob >= n) return "Si tienen que estar todas las personas trabajando, nadie puede coger vacaciones a la vez: baja la cobertura mínima.";
var max = n - cob, tot = n * dv, nec = Math.ceil(tot / max - 1e-9), cabe = nec <= p;
var r = [["Personas que pueden estar de vacaciones a la vez", max, "int"], ["Total de días de vacaciones del equipo", tot, "int"],
         ["Días laborables mínimos para que quepan todas", nec, "int"], ["¿Caben en el periodo?", cabe ? "Sí, sobran " + (p - nec) + " días laborables" : "No: faltan " + (nec - p) + " días laborables", "texto"],
         ["Personas de vacaciones de media cada día", tot / p, "num"], ["Días que puede coger cada persona como máximo en el periodo", Math.min(dv, Math.floor(p * max / n)), "int"]];
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Si un equipo de n personas necesita que siempre haya al menos c trabajando, cada día solo pueden estar fuera n − c personas. Con eso se calcula cuántos días laborables hacen falta, como mínimo, para que todo el mundo coja sus vacaciones:</p>
<code class="formula">a la vez = personas − cobertura mínima<br>días de vacaciones del equipo = personas × días por persona<br>días laborables necesarios = días del equipo ÷ personas a la vez (redondeado hacia arriba)</code>
<h2>Ejemplo</h2>
<p>Un equipo de 8 personas con 22 días laborables de vacaciones cada una suma 176 días. Si tiene que haber siempre 6 trabajando, pueden faltar 2 a la vez, así que hacen falta al menos 176 ÷ 2 = <strong>88 días laborables</strong> con dos personas fuera. Repartidas en todo el año (220 días laborables) caben de sobra. Si todos quisieran cogerlas en julio y agosto (unos 44 días laborables), cada uno podría coger como mucho 11 días en verano.</p>
<h2>Cómo interpretarlo</h2>
<p>Es el mínimo teórico con un reparto perfecto: en la práctica conviene dejar margen para bajas, permisos y picos de trabajo. Las fechas de vacaciones se fijan de común acuerdo entre la empresa y la plantilla, siguiendo el convenio colectivo y el calendario de vacaciones de la empresa, que cada trabajador debe conocer al menos dos meses antes (artículo 38 del Estatuto de los Trabajadores). Esta calculadora solo ayuda con la parte numérica del reparto.</p>
""",
        "faq": [
            ("¿Cuántas personas pueden estar de vacaciones a la vez?", "Las que sobren por encima de la cobertura mínima. En un equipo de 8 que necesita a 6 trabajando, pueden faltar 2 a la vez."),
            ("¿Por qué no caben las vacaciones en verano?", "Porque el número de días-persona de vacaciones supera lo que permite la cobertura en esos meses. Hay que repartir parte de las vacaciones en otras épocas o reforzar el equipo."),
            ("¿Cómo se cuentan los días de vacaciones?", "Usa siempre la misma unidad: si las vacaciones están en días laborables, el periodo también tiene que ir en días laborables."),
        ],
        "relacionadas": ["dias-vacaciones-laborables-naturales", "capacidad-equipo-horas", "turnos-cobertura-24-7", "vacaciones-proporcionales"],
    },
    {
        "slug": "anios-hasta-sueldo-objetivo",
        "titulo": "Años hasta llegar a un sueldo con las subidas anuales",
        "titulo_seo": "Cuántos años tardaré en llegar a un sueldo con subidas anuales (con y sin inflación)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuántos años tardarás en llegar a un sueldo objetivo con una subida anual, en euros de cada año y descontando la inflación, y qué subida necesitas.",
        "palabras": ["cuantos años tardare en ganar", "sueldo objetivo subidas anuales", "crecimiento salarial años", "llegar a un sueldo", "subida anual necesaria", "proyeccion salarial", "evolucion sueldo inflacion"],
        "intro": "Pon tu sueldo bruto anual de hoy, el que quieres llegar a cobrar, la subida que esperas cada año, la inflación prevista y en cuántos años te gustaría conseguirlo.",
        "campos": [
            {"id": "a", "etiqueta": "Sueldo bruto anual actual", "valor": 30000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "o", "etiqueta": "Sueldo bruto anual objetivo", "valor": 45000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "s", "etiqueta": "Subida media cada año", "valor": 3, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "i", "etiqueta": "Inflación media prevista", "valor": 2, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "pl", "etiqueta": "Años en los que quieres conseguirlo", "valor": 10, "paso": 1, "min": 1, "unidad": "años"},
        ],
        "calculo": r"""
var a = +v.a, o = +v.o, s = +v.s / 100, i = +v.i / 100, pl = +v.pl;
if (!(a > 0 && o > 0)) return "Pon el sueldo actual y el objetivo.";
if (o <= a) return "El sueldo objetivo ya es menor o igual que el actual.";
if (!(pl >= 1)) return "Pon en cuántos años quieres conseguirlo.";
var r = [];
if (s > 0) { var n = Math.log(o / a) / Math.log(1 + s); r.push(["Años hasta el objetivo (en euros de cada año)", n, "anios"]); r.push(["Año en que lo alcanzas", String(new Date().getFullYear() + Math.ceil(n - 1e-9)), "texto"]); }
else r.push(["Años hasta el objetivo (en euros de cada año)", "Nunca, sin subidas", "texto"]);
var real = (1 + s) / (1 + i) - 1;
if (real > 0) r.push(["Años hasta el objetivo en poder de compra de hoy", Math.log(o / a) / Math.log(1 + real), "anios"]);
else r.push(["Años hasta el objetivo en poder de compra de hoy", "Nunca: la subida no supera la inflación", "texto"]);
r.push(["Subida real anual (descontada la inflación)", real * 100, "pct"]);
var nec = Math.pow(o / a, 1 / pl) - 1;
r.push(["Subida anual necesaria para llegar en tu plazo", nec * 100, "pct"]);
r.push(["Subida anual necesaria en poder de compra de hoy", ((1 + nec) * (1 + i) - 1) * 100, "pct"]);
r.push(["Sueldo dentro de tu plazo con tu subida", a * Math.pow(1 + s, pl), "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las subidas salariales se acumulan igual que el interés compuesto: cada año sube un porcentaje sobre el sueldo del año anterior. Para saber cuántos años hacen falta se despeja el tiempo con logaritmos:</p>
<code class="formula">años = ln(objetivo ÷ actual) ÷ ln(1 + subida)<br>subida real = (1 + subida) ÷ (1 + inflación) − 1<br>subida necesaria = (objetivo ÷ actual)^(1 ÷ años) − 1</code>
<p>El primer resultado cuenta euros de cada año. El segundo usa la subida real, para que el objetivo tenga el mismo poder de compra que esos euros hoy.</p>
<h2>Ejemplo</h2>
<p>Para pasar de 30.000 a 45.000 € con subidas del 3 % hacen falta ln(1,5) ÷ ln(1,03) = <strong>13,7 años</strong>. Con una inflación del 2 %, la subida real es solo del 0,98 % y para cobrar 45.000 € de hoy harían falta 41,6 años. Para conseguirlo en 10 años necesitarías subidas del 4,14 % anual, o del 6,2 % si quieres que esos 45.000 € valgan como los de hoy.</p>
<h2>Cómo interpretarlo</h2>
<p>Las subidas medias por convenio suelen ir cerca de la inflación, así que el poder de compra apenas cambia con ellas: los saltos grandes suelen llegar con ascensos o cambios de empresa. Usa esta calculadora para ver cuánto te acercan las subidas normales a tu objetivo y cuánto tendría que aportar un cambio de puesto.</p>
""",
        "faq": [
            ("¿Cuánto tarda en duplicarse un sueldo con subidas del 3 %?", "Unos 23,4 años. Con la regla del 72, 72 ÷ 3 = 24 años, una buena aproximación."),
            ("¿Por qué tengo en cuenta la inflación?", "Porque si los precios suben lo mismo que tu sueldo, cobras más euros pero puedes comprar lo mismo. La subida real es la que mejora tu poder de compra."),
            ("¿Qué subida necesito para llegar a un sueldo en X años?", "Divide el objetivo entre el sueldo actual, eleva el resultado a 1 dividido entre los años y resta 1. La calculadora lo hace por ti."),
        ],
        "relacionadas": ["subida-salarial", "subida-salarial-revision-ipc", "perdida-poder-adquisitivo", "comparar-ofertas-trabajo"],
    },
{
        "slug": "tarifa-subtitulado-video",
        "titulo": "Tarifa de subtitulado: precio y horas por minuto de vídeo",
        "titulo_seo": "Cuánto cobrar por subtitular un vídeo: precio por minuto y horas de trabajo (calculadora)",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por subtitular un vídeo, las horas de trabajo que lleva y lo que ganas por hora, o qué tarifa por minuto necesitas.",
        "palabras": ["tarifa subtitulado", "cuanto cobrar por subtitular", "precio subtitulos por minuto", "cuanto se tarda en subtitular un video", "subtitulado freelance", "precio subtitular video", "tarifa subtitulador"],
        "intro": "Pon los minutos del vídeo, cuántos minutos de trabajo te lleva cada minuto de vídeo (depende de si transcribes, traduces o solo sincronizas), tu tarifa y lo que quieres ganar por hora.",
        "campos": [
            {"id": "min", "etiqueta": "Duración del vídeo", "valor": 30, "paso": "any", "min": 0, "unidad": "minutos"},
            {"id": "r", "etiqueta": "Minutos de trabajo por cada minuto de vídeo", "valor": 8, "paso": "any", "min": 0.5, "unidad": "min"},
            {"id": "t", "etiqueta": "Tarifa por minuto de vídeo", "valor": 3, "paso": "any", "min": 0, "unidad": "€/min"},
            {"id": "obj", "etiqueta": "Lo que quieres ganar por hora de trabajo", "valor": 25, "paso": "any", "min": 0, "unidad": "€/h"},
        ],
        "calculo": r"""
var min = +v.min, r = +v.r, t = +v.t, obj = +v.obj;
if (!(min > 0 && r > 0)) return "Pon los minutos del vídeo y los minutos de trabajo por minuto de vídeo.";
var horas = min * r / 60, precio = min * t, res = [["Horas de trabajo", horas, "horas"], ["Precio con tu tarifa", precio, "eur"]];
if (t > 0) res.push(["Lo que ganas por hora de trabajo", precio / horas, "eur"]);
if (obj > 0) { var tn = obj * r / 60; res.push(["Tarifa por minuto para ganar tu objetivo", tn, "eur"]); res.push(["Precio total con esa tarifa", tn * min, "eur"]); }
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El subtitulado se cobra casi siempre por minuto de vídeo, pero lo que de verdad cuenta es el tiempo que te lleva: transcribir, partir el texto en subtítulos que se puedan leer, sincronizarlos con la imagen y revisarlo todo. Por eso la calculadora cruza tu tarifa con tu ritmo de trabajo:</p>
<code class="formula">horas de trabajo = minutos de vídeo × minutos de trabajo por minuto ÷ 60<br>precio = minutos de vídeo × tarifa por minuto<br>ganancia por hora = precio ÷ horas de trabajo<br>tarifa necesaria = objetivo por hora × minutos de trabajo por minuto ÷ 60</code>
<h2>Ejemplo</h2>
<p>Un vídeo de 30 minutos a 8 minutos de trabajo por minuto son 4 horas. A 3 €/minuto cobras 90 €, es decir, <strong>22,50 € por hora</strong>. Para ganar 25 € por hora tendrías que cobrar 25 × 8 ÷ 60 = 3,33 € por minuto, 100 € en total.</p>
<h2>Cómo interpretarlo</h2>
<p>El ritmo cambia mucho según el encargo: si ya tienes la transcripción o una plantilla de subtítulos y solo traduces, irás bastante más rápido que si partes del audio; con varias voces, ruido, mucho texto en pantalla o subtítulos para personas sordas (con efectos de sonido e identificación de hablantes) irás más lento. Mide tu ritmo en un par de encargos y cobra aparte la urgencia o los formatos especiales.</p>
""",
        "faq": [
            ("¿Cuánto se tarda en subtitular un minuto de vídeo?", "Depende del trabajo: solo sincronizar un texto ya hecho es rápido, y transcribir, ajustar y revisar desde cero puede llevar de 5 a 10 minutos o más por minuto de vídeo. Mide tu propio ritmo."),
            ("¿Cuánto cobrar por subtitular un vídeo?", "Parte de lo que quieres ganar por hora y de tu ritmo: con 8 minutos de trabajo por minuto y 25 €/h, sale a 3,33 € por minuto de vídeo."),
            ("¿Se cobra lo mismo por traducir subtítulos que por crearlos?", "Normalmente no: se fija una tarifa distinta para cada tipo de encargo, porque el tiempo que llevan es diferente."),
        ],
        "relacionadas": ["tarifa-transcripcion-audio", "tarifa-traduccion-palabra", "tarifa-freelance", "tarifa-efectiva-proyecto"],
    },
    {
        "slug": "tarifa-locucion-por-minuto",
        "titulo": "Cuánto cobrar por una locución",
        "titulo_seo": "Cuánto cobrar por una locución: precio por minuto terminado, horas de estudio y derechos de uso",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el precio de una locución según los minutos terminados, las horas de grabación y edición, tu tarifa por hora y el recargo por los derechos de uso.",
        "palabras": ["cuanto cobrar por una locucion", "tarifa locutor", "precio locucion por minuto", "tarifa voz en off", "presupuesto locucion", "cuanto cobra un locutor", "precio grabar voz", "derechos de uso locucion"],
        "intro": "Pon los minutos de audio terminado, cuánto tardas en grabar y editar cada minuto, lo que quieres cobrar por hora de trabajo y el recargo que aplicas por los derechos de uso.",
        "campos": [
            {"id": "min", "etiqueta": "Minutos de audio terminado", "valor": 10, "paso": "any", "min": 0, "unidad": "minutos"},
            {"id": "rg", "etiqueta": "Minutos de grabación por minuto terminado", "valor": 15, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "re", "etiqueta": "Minutos de edición por minuto terminado", "valor": 20, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "h", "etiqueta": "Tu tarifa por hora de trabajo", "valor": 40, "paso": "any", "min": 0, "unidad": "€/h"},
            {"id": "fijo", "etiqueta": "Mínimo o coste fijo por encargo (estudio, gestiones)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "der", "etiqueta": "Recargo por derechos de uso", "valor": 0, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var min = +v.min, rg = +v.rg, re = +v.re, h = +v.h, fijo = +v.fijo || 0, der = +v.der || 0;
if (!(min > 0)) return "Pon los minutos de audio terminado.";
if (!(h > 0)) return "Pon tu tarifa por hora.";
var horas = min * (rg + re) / 60, base = horas * h + fijo, rec = base * der / 100, total = base + rec;
return [["Horas de trabajo", horas, "horas"], ["Precio del trabajo", base, "eur"], ["Recargo por derechos de uso", rec, "eur"],
        ["Precio total de la locución", total, "eur"], ["Precio por minuto terminado", total / min, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una locución lleva mucho más tiempo que lo que dura: hay que preparar el texto, grabar varias tomas, limpiar ruidos, cortar respiraciones y entregar en el formato pedido. Además, el precio sube según el uso que se le vaya a dar a la voz (un vídeo interno no vale lo mismo que un anuncio en televisión). La calculadora suma el trabajo y aplica tu recargo por derechos:</p>
<code class="formula">horas = minutos terminados × (minutos de grabación + minutos de edición) ÷ 60<br>precio del trabajo = horas × tarifa por hora + coste fijo<br>total = precio del trabajo × (1 + recargo ÷ 100)</code>
<h2>Ejemplo</h2>
<p>Diez minutos terminados con 15 minutos de grabación y 20 de edición por minuto son 10 × 35 ÷ 60 = 5,83 horas. A 40 €/h, el trabajo vale 233,33 €. Si es para publicidad y aplicas un recargo del 50 % por los derechos, el total es <strong>350 €</strong>, 35 € por minuto terminado.</p>
<h2>Cómo interpretarlo</h2>
<p>El recargo por derechos lo fijas tú (o lo marcan las tarifas de tu sector o tu asociación): suele depender del medio (internet, radio, televisión), del territorio y del tiempo que se va a emitir. Pon un mínimo por encargo para que las locuciones muy cortas te compensen y deja claras por escrito las revisiones incluidas.</p>
""",
        "faq": [
            ("¿Se cobra la locución por minuto o por hora?", "Las dos formas son habituales. Esta calculadora parte de tus horas reales para que el precio por minuto terminado te compense."),
            ("¿Qué son los derechos de uso de una locución?", "El permiso para usar la grabación en un medio, un territorio y durante un tiempo. Un anuncio de televisión nacional suele pagar más derechos que un vídeo interno de empresa."),
            ("¿Cuánto se tarda en grabar un minuto de locución?", "Depende del texto y de la experiencia, pero entre grabar tomas y editar es fácil superar los 30 minutos de trabajo por minuto terminado. Mide tu ritmo."),
        ],
        "relacionadas": ["tarifa-freelance", "tarifa-transcripcion-audio", "tarifa-fotografo-sesion", "presupuesto-proyecto-freelance"],
    },
{
        "slug": "coste-curva-aprendizaje-nuevo-empleado",
        "titulo": "Coste de la curva de aprendizaje de un empleado nuevo",
        "titulo_seo": "Cuánto cuesta que un empleado nuevo aprenda el puesto: productividad perdida y tiempo de formación",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el coste de la productividad que se pierde mientras un empleado nuevo aprende el puesto, más las horas que dedica otra persona a formarle.",
        "palabras": ["curva de aprendizaje empleado", "coste incorporacion empleado", "coste onboarding", "tiempo hasta productividad", "productividad empleado nuevo", "coste formacion nuevo trabajador", "ramp up empleado"],
        "intro": "Pon lo que cuesta el empleado al mes a la empresa, cuántos meses tarda en rendir al 100 %, a qué porcentaje rinde al empezar y, si quieres, las horas que le dedica un compañero para formarle.",
        "campos": [
            {"id": "c", "etiqueta": "Coste mensual del empleado para la empresa", "valor": 3000, "paso": "any", "min": 0, "unidad": "€/mes"},
            {"id": "n", "etiqueta": "Meses hasta rendir al 100 %", "valor": 6, "paso": "any", "min": 0.5, "unidad": "meses"},
            {"id": "p0", "etiqueta": "Productividad el primer día", "valor": 25, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "hm", "etiqueta": "Horas al mes que dedica otra persona a formarle", "valor": 10, "paso": "any", "min": 0, "unidad": "h/mes"},
            {"id": "ch", "etiqueta": "Coste por hora de esa persona", "valor": 30, "paso": "any", "min": 0, "unidad": "€/h"},
        ],
        "calculo": r"""
var c = +v.c, n = +v.n, p0 = +v.p0 / 100, hm = +v.hm || 0, ch = +v.ch || 0;
if (!(c > 0 && n > 0)) return "Pon el coste mensual y los meses hasta rendir al 100 %.";
if (!(p0 >= 0 && p0 <= 1)) return "La productividad inicial tiene que estar entre 0 y 100 %.";
var perdida = c * n * (1 - p0) / 2, form = hm * ch * n, total = perdida + form;
return [["Coste total de la curva de aprendizaje", total, "eur"], ["Productividad perdida", perdida, "eur"], ["Tiempo de formación de otra persona", form, "eur"],
        ["Productividad media durante la adaptación", (1 + p0) / 2 * 100, "pct"], ["Equivale a meses de sueldo", total / c, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cuando alguien empieza en un puesto nuevo, la empresa le paga el sueldo entero desde el primer día, pero tarda un tiempo en rendir como alguien con experiencia. La calculadora supone que la productividad sube en línea recta desde el porcentaje inicial hasta el 100 %, así que de media se pierde la mitad de lo que falta al empezar. Además suma el tiempo de la persona que le forma:</p>
<code class="formula">productividad perdida = coste mensual × meses × (1 − productividad inicial) ÷ 2<br>formación = horas al mes × coste por hora × meses<br>total = productividad perdida + formación</code>
<h2>Ejemplo</h2>
<p>Un empleado que cuesta 3.000 € al mes, empieza rindiendo al 25 % y tarda 6 meses en llegar al 100 % rinde de media un 62,5 %. Se pierden 3.000 × 6 × 0,75 ÷ 2 = 6.750 €. Si un compañero que cuesta 30 €/h le dedica 10 horas al mes, son 1.800 € más: <strong>8.550 €</strong>, casi tres meses de sueldo.</p>
<h2>Cómo interpretarlo</h2>
<p>Los meses hasta rendir al 100 % cambian mucho según el puesto: unas semanas en tareas sencillas y un año o más en puestos técnicos o comerciales con cartera. Un buen plan de acogida, documentación clara y un tutor asignado acortan la curva. Esta cifra se suma al coste de contratar (anuncios, entrevistas) cuando se calcula lo que cuesta perder a alguien y sustituirle.</p>
""",
        "faq": [
            ("¿Cuánto tarda un empleado nuevo en ser productivo?", "Depende del puesto: de unas semanas en tareas sencillas a 6-12 meses o más en puestos técnicos, comerciales o de responsabilidad."),
            ("¿Por qué se divide entre 2?", "Porque si la productividad sube de forma constante, la media durante la adaptación está a mitad de camino entre el punto de partida y el 100 %."),
            ("¿Cómo reducir el coste de la curva de aprendizaje?", "Con un plan de acogida, un tutor, tareas reales desde el principio y documentación de los procesos, para que el empleado llegue antes a su rendimiento normal."),
        ],
        "relacionadas": ["coste-rotacion-empleado", "coste-por-contratacion", "coste-empleado", "productividad-por-hora"],
    },
{
        "slug": "ganancias-paseador-perros",
        "titulo": "Cuánto gana un paseador de perros",
        "titulo_seo": "Calculadora de ganancias de un paseador de perros al mes y por hora",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto ganas al mes paseando perros según los paseos al día, los perros por paseo, la tarifa y tus gastos, y cuánto te queda por hora.",
        "palabras": ["cuanto gana un paseador de perros", "paseador de perros ganancias", "precio paseo perro", "trabajar paseando perros", "tarifa paseador perros", "dog walker sueldo", "cuanto cobrar por pasear perros"],
        "intro": "Pon cuántos paseos haces al día, cuántos perros llevas en cada uno, lo que cobras por perro y paseo y tus gastos al mes. El resultado es antes de impuestos y, si eres autónomo, antes de la cuota.",
        "campos": [
            {"id": "pd", "etiqueta": "Paseos al día", "valor": 4, "paso": 1, "min": 1},
            {"id": "pp", "etiqueta": "Perros por paseo", "valor": 2, "paso": 1, "min": 1},
            {"id": "t", "etiqueta": "Tarifa por perro y paseo", "valor": 10, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "dur", "etiqueta": "Duración de cada paseo con los desplazamientos", "valor": 75, "paso": "any", "min": 1, "unidad": "minutos"},
            {"id": "dm", "etiqueta": "Días que trabajas al mes", "valor": 21, "paso": 1, "min": 1, "max": 31},
            {"id": "g", "etiqueta": "Gastos al mes (seguro, transporte, correas, bolsas…)", "valor": 80, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var pd = +v.pd, pp = +v.pp, t = +v.t, dur = +v.dur, dm = +v.dm, g = +v.g;
if (!(pd > 0 && pp > 0 && dm > 0 && dur > 0)) return "Pon los paseos, los perros, la duración y los días que trabajas.";
if (!(t >= 0 && g >= 0)) return "La tarifa y los gastos no pueden ser negativos.";
var ing = pd * pp * t * dm, horas = pd * dur / 60 * dm, neto = ing - g;
return [["Ingresos al mes", ing, "eur"], ["Te queda al mes tras los gastos", neto, "eur"],
        ["Horas de trabajo al mes", horas, "num"], ["Ganancia por hora", neto / horas, "eur"],
        ["Ingresos por día de trabajo", pd * pp * t, "eur"], ["Te queda al año (12 meses)", neto * 12, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada paseo genera la tarifa por perro multiplicada por los perros que llevas. Se suman los paseos de todos los días del mes y se restan los gastos. La ganancia por hora tiene en cuenta el tiempo de cada paseo con los desplazamientos para recoger y devolver a los perros, que también es trabajo.</p>
<code class="formula">ingresos al mes = paseos al día × perros por paseo × tarifa × días<br>horas = paseos al día × duración ÷ 60 × días<br>ganancia por hora = (ingresos − gastos) ÷ horas</code>
<h2>Ejemplo</h2>
<p>Con 4 paseos al día de 2 perros a 10 € y 21 días al mes: 4 × 2 × 10 × 21 = <strong>1.680 € al mes</strong>. Menos 80 € de gastos, quedan 1.600 €. Son 4 × 75 ÷ 60 × 21 = 105 horas, unos <strong>15,24 € por hora</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado es antes de impuestos. Si lo haces de forma habitual, tienes que darte de alta como autónomo y tributar en el IRPF, así que resta la cuota y los impuestos para saber lo que te queda de verdad. Llevar más perros a la vez sube mucho los ingresos, pero conviene no pasar de 3 o 4 por paseo y revisar si tu municipio pone un límite o pide algún permiso. Un seguro de responsabilidad civil es casi imprescindible.</p>
""",
        "faq": [
            ("¿Cuánto se cobra por pasear un perro?", "Depende mucho de la ciudad. Usa la tarifa que pidan los paseadores de tu zona; el paseo individual suele costar más que el de grupo."),
            ("¿Cuántos perros puede pasear un paseador a la vez?", "Por seguridad, lo habitual es no pasar de 3 o 4 perros. Algunos municipios ponen un límite en sus ordenanzas."),
            ("¿Hace falta ser autónomo para pasear perros?", "Si es una actividad habitual con la que ganas dinero, sí, y además debes declarar los ingresos en el IRPF."),
        ],
        "relacionadas": ["tarifa-freelance", "sueldo-por-hora", "coste-mascota-al-ano", "precio-hora-canguro"],
    },
    {
        "slug": "ingresos-entrenador-personal",
        "titulo": "Cuánto gana un entrenador personal",
        "titulo_seo": "Calculadora de ingresos de un entrenador personal según clientes, sesiones y gastos",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto ganas al mes como entrenador personal según tus clientes, sus sesiones a la semana, tu tarifa y tus gastos fijos, y cuánto te queda por hora.",
        "palabras": ["cuanto gana un entrenador personal", "ingresos entrenador personal", "precio sesion entrenador personal", "tarifa entrenador personal", "sueldo personal trainer", "cuantos clientes necesita un entrenador"],
        "intro": "Pon cuántos clientes tienes, cuántas sesiones hace cada uno a la semana, lo que cobras por sesión y tus gastos al mes (alquiler de sala o cuota del gimnasio, seguro, material…). El resultado es antes de impuestos.",
        "campos": [
            {"id": "c", "etiqueta": "Clientes", "valor": 12, "paso": 1, "min": 1},
            {"id": "s", "etiqueta": "Sesiones por cliente a la semana", "valor": 2, "paso": "any", "min": 0.25},
            {"id": "t", "etiqueta": "Tarifa por sesión", "valor": 35, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "h", "etiqueta": "Horas por sesión con preparación y desplazamiento", "valor": 1.25, "paso": "any", "min": 0.1, "unidad": "horas"},
            {"id": "sem", "etiqueta": "Semanas que trabajas al año", "valor": 46, "paso": 1, "min": 1, "max": 52},
            {"id": "g", "etiqueta": "Gastos fijos al mes", "valor": 300, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var c = +v.c, s = +v.s, t = +v.t, h = +v.h, sem = +v.sem, g = +v.g;
if (!(c > 0 && s > 0 && h > 0 && sem > 0)) return "Pon los clientes, las sesiones, las horas y las semanas.";
if (!(t >= 0 && g >= 0)) return "La tarifa y los gastos no pueden ser negativos.";
var ses = c * s * sem / 12, ing = ses * t, neto = ing - g, horas = ses * h;
return [["Ingresos al mes (media del año)", ing, "eur"], ["Te queda al mes tras los gastos", neto, "eur"],
        ["Sesiones al mes", ses, "num"], ["Horas de trabajo a la semana", c * s * h, "num"],
        ["Ganancia por hora", neto / horas, "eur"], ["Te queda al año", neto * 12, "eur"],
        ["Clientes para cubrir los gastos", g / (s * sem / 12 * t), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las sesiones de un año son los clientes por sus sesiones semanales por las semanas que trabajas (descontando vacaciones y semanas flojas). Se reparten en 12 meses para tener una media mensual, se multiplican por la tarifa y se restan los gastos fijos.</p>
<code class="formula">sesiones al mes = clientes × sesiones a la semana × semanas al año ÷ 12<br>ingresos = sesiones al mes × tarifa<br>ganancia por hora = (ingresos − gastos) ÷ (sesiones × horas por sesión)</code>
<h2>Ejemplo</h2>
<p>Con 12 clientes a 2 sesiones semanales, 46 semanas y 35 € por sesión: 12 × 2 × 46 ÷ 12 = 92 sesiones al mes, <strong>3.220 € al mes</strong>. Menos 300 € de gastos quedan 2.920 €. Con 1,25 horas por sesión son 115 horas al mes, unos <strong>25,39 € por hora</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado es antes del IRPF y de la cuota de autónomo, que tienes que restar si trabajas por tu cuenta. Las cancelaciones y los clientes que se van hacen que los ingresos reales sean algo menores: usa un número de semanas prudente. Si trabajas para un gimnasio que se queda una parte de la tarifa, pon como tarifa lo que cobras tú.</p>
""",
        "faq": [
            ("¿Cuántos clientes necesita un entrenador personal para vivir de ello?", "Depende de la tarifa y los gastos. Con la calculadora puedes probar cuántos clientes necesitas para llegar al sueldo que buscas."),
            ("¿Cuánto se cobra por una sesión de entrenamiento personal?", "Varía mucho según la ciudad, la experiencia y si es a domicilio. Los bonos de varias sesiones suelen salir más baratos por sesión."),
            ("¿Las sesiones en grupo dan más dinero?", "Sí: entrenar a 2 o 3 personas a la vez a una tarifa algo menor por persona sube los ingresos por hora."),
        ],
        "relacionadas": ["tarifa-freelance", "clientes-necesarios-freelance", "horas-facturables-ocupacion", "cuota-autonomo"],
    },
    {
        "slug": "tarifa-community-manager",
        "titulo": "Calculadora de tarifa de community manager",
        "titulo_seo": "Cuánto cobrar como community manager al mes según las redes y las publicaciones",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar al mes a un cliente como community manager según las redes, las publicaciones, el tiempo de cada una y tu precio por hora.",
        "palabras": ["cuanto cobra un community manager", "tarifa community manager", "precio gestion redes sociales", "presupuesto redes sociales mes", "cuanto cobrar por llevar redes sociales", "precio por publicacion instagram"],
        "intro": "Pon cuántas redes llevas, cuántas publicaciones haces al mes en cada una, el tiempo que te lleva cada publicación y el tiempo de gestión (responder mensajes, informes, reuniones). Con tu precio por hora sale la tarifa mensual.",
        "campos": [
            {"id": "r", "etiqueta": "Redes sociales que gestionas", "valor": 3, "paso": 1, "min": 1},
            {"id": "p", "etiqueta": "Publicaciones al mes en cada red", "valor": 12, "paso": 1, "min": 0},
            {"id": "m", "etiqueta": "Tiempo por publicación (idea, diseño, texto y programación)", "valor": 45, "paso": "any", "min": 0, "unidad": "minutos"},
            {"id": "gh", "etiqueta": "Horas de gestión al mes por red (mensajes, comentarios, informes)", "valor": 4, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "f", "etiqueta": "Horas fijas al mes con el cliente (reuniones, estrategia)", "valor": 3, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "ph", "etiqueta": "Tu precio por hora", "valor": 25, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var r = +v.r, p = +v.p, m = +v.m, gh = +v.gh, f = +v.f, ph = +v.ph;
if (!(r > 0)) return "Pon cuántas redes gestionas.";
if (!(p >= 0 && m >= 0 && gh >= 0 && f >= 0 && ph >= 0)) return "Los valores no pueden ser negativos.";
var hp = r * p * m / 60, horas = hp + r * gh + f, tar = horas * ph, pubs = r * p;
var res = [["Tarifa mensual", tar, "eur"], ["Horas de trabajo al mes", horas, "num"],
        ["Horas en crear publicaciones", hp, "num"], ["Publicaciones al mes", pubs, "int"]];
if (pubs > 0) res.push(["Precio por publicación (con la gestión)", tar / pubs, "eur"]);
res.push(["Clientes así para 140 horas al mes", 140 / horas, "num"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La tarifa sale del tiempo real que dedicas a cada cliente. Se suman tres partes: el tiempo de crear las publicaciones, la gestión de cada red (responder mensajes y comentarios, revisar estadísticas, preparar el informe) y las horas fijas de reuniones y estrategia. El total se multiplica por tu precio por hora.</p>
<code class="formula">horas = redes × publicaciones × minutos ÷ 60 + redes × horas de gestión + horas fijas<br>tarifa mensual = horas × precio por hora</code>
<h2>Ejemplo</h2>
<p>Con 3 redes, 12 publicaciones en cada una a 45 minutos, 4 horas de gestión por red y 3 horas fijas: 27 + 12 + 3 = 42 horas. A 25 € la hora, <strong>1.050 € al mes</strong>, unos 29 € por publicación.</p>
<h2>Cómo interpretarlo</h2>
<p>Las 140 horas al mes son una jornada completa orientativa de trabajo facturable; sirven para ver cuántos clientes como este puedes llevar. Si el cliente pide fotos o vídeos propios, anuncios pagados o atención los fines de semana, súmalo aparte. El precio por hora tiene que cubrir tus impuestos, la cuota de autónomo, las herramientas y las horas que no puedes facturar: si no lo tienes claro, calcúlalo con la calculadora de tarifa de freelance.</p>
""",
        "faq": [
            ("¿Cuánto cobra un community manager por red social?", "Depende de las publicaciones y de la gestión. Con 12 publicaciones al mes por red, cada red suele llevar entre 10 y 15 horas al mes."),
            ("¿Cuánto tiempo lleva una publicación en redes?", "Entre 20 minutos para una publicación sencilla con imagen y más de 1 hora para un vídeo corto editado o un carrusel."),
            ("¿Es mejor cobrar por hora o una cuota mensual?", "Al cliente le suele gustar una cuota mensual cerrada. Calcúlala por horas, como aquí, y deja claro qué incluye."),
        ],
        "relacionadas": ["tarifa-freelance", "presupuesto-proyecto-freelance", "horas-facturables-ocupacion", "clientes-necesarios-freelance"],
    },
    {
        "slug": "ganancias-cuidador-mascotas-domicilio",
        "titulo": "Cuánto gana un cuidador de mascotas a domicilio",
        "titulo_seo": "Calculadora de ganancias de un cuidador de mascotas a domicilio (pet sitter) al mes",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto ganas al mes cuidando mascotas a domicilio según las visitas, la tarifa, las noches en casa del cliente y tus gastos.",
        "palabras": ["cuanto gana un cuidador de mascotas", "pet sitter ganancias", "tarifa cuidador de gatos a domicilio", "cuidar mascotas a domicilio precio", "cuanto cobrar por cuidar un gato", "pet sitting sueldo", "cuidador de perros a domicilio"],
        "intro": "Pon cuántas visitas haces al día, lo que cobras por visita, lo que duran con el desplazamiento, las noches que duermes en casa de clientes y tus gastos. El resultado es antes de impuestos y, si eres autónomo, antes de la cuota.",
        "campos": [
            {"id": "vd", "etiqueta": "Visitas al día", "valor": 5, "paso": 1, "min": 0},
            {"id": "t", "etiqueta": "Tarifa por visita", "valor": 15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "dur", "etiqueta": "Duración de cada visita con el desplazamiento", "valor": 50, "paso": "any", "min": 1, "unidad": "minutos"},
            {"id": "dm", "etiqueta": "Días que trabajas al mes", "valor": 22, "paso": 1, "min": 1, "max": 31},
            {"id": "nn", "etiqueta": "Noches al mes en casa de clientes", "valor": 4, "paso": 1, "min": 0, "max": 31},
            {"id": "tn", "etiqueta": "Tarifa por noche", "valor": 40, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "g", "etiqueta": "Gastos al mes (seguro, transporte, material…)", "valor": 120, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var vd = +v.vd, t = +v.t, dur = +v.dur, dm = +v.dm, nn = +v.nn, tn = +v.tn, g = +v.g;
if (!(vd >= 0 && dm > 0 && dur > 0 && nn >= 0)) return "Pon las visitas, la duración, los días y las noches.";
if (!(t >= 0 && tn >= 0 && g >= 0)) return "Las tarifas y los gastos no pueden ser negativos.";
if (vd === 0 && nn === 0) return "Pon al menos una visita al día o una noche al mes.";
var iv = vd * t * dm, inn = nn * tn, ing = iv + inn, neto = ing - g, horas = vd * dur / 60 * dm;
var r = [["Ingresos al mes", ing, "eur"], ["Te queda al mes tras los gastos", neto, "eur"],
         ["Ingresos por visitas", iv, "eur"], ["Ingresos por noches", inn, "eur"], ["Horas de visitas al mes", horas, "num"]];
if (horas > 0) r.push(["Ganancia por hora de visita (con su parte de gastos)", (iv - g * (ing > 0 ? iv / ing : 0)) / horas, "eur"]);
r.push(["Te queda al año (12 meses)", neto * 12, "eur"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman las visitas de todos los días del mes y las noches que pasas en casa de clientes, y se restan los gastos. Para la ganancia por hora se cuentan solo las visitas, con el tiempo de ir y volver, y se les resta la parte de los gastos que les corresponde según lo que facturan; las noches se dejan aparte porque no son horas de trabajo continuo.</p>
<code class="formula">ingresos = visitas al día × tarifa × días + noches × tarifa por noche<br>horas = visitas al día × duración ÷ 60 × días<br>ganancia por hora = (ingresos de visitas − su parte de gastos) ÷ horas</code>
<h2>Ejemplo</h2>
<p>Con 5 visitas al día a 15 € durante 22 días y 4 noches a 40 €: 1.650 + 160 = <strong>1.810 € al mes</strong>, y 1.690 € tras 120 € de gastos. Las visitas son 5 × 50 ÷ 60 × 22 = 91,7 horas; con su parte de gastos (109 €), salen unos <strong>16,81 € por hora</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado es antes de impuestos. Si lo haces de forma habitual, tienes que darte de alta como autónomo y declarar los ingresos en el IRPF, así que resta la cuota y los impuestos para saber lo que te queda. Agrupa las visitas por barrios: el desplazamiento es lo que más baja la ganancia por hora. Un seguro de responsabilidad civil y un contrato sencillo con cada cliente (llaves, alimentación, veterinario de urgencia) te ahorran problemas.</p>
""",
        "faq": [
            ("¿Cuánto se cobra por cuidar un gato a domicilio?", "Depende de la ciudad y de la duración de la visita. Mira las tarifas de los cuidadores de tu zona y ajusta la tuya según el tiempo que dedicas y el desplazamiento."),
            ("¿Cuántas visitas puede hacer un cuidador al día?", "Depende de las distancias. Con visitas de media hora y clientes cercanos se pueden hacer 6-8 al día; si hay que cruzar la ciudad, bastantes menos."),
            ("¿Hace falta ser autónomo para cuidar mascotas?", "Si es una actividad habitual con la que ganas dinero, sí, y además debes declarar los ingresos en el IRPF."),
        ],
        "relacionadas": ["ganancias-paseador-perros", "tarifa-freelance", "coste-mascota-al-ano", "sueldo-por-hora"],
    },
    {
        "slug": "tarifa-mantenimiento-web",
        "titulo": "Cuánto cobrar por el mantenimiento de una web al mes",
        "titulo_seo": "Calculadora de la cuota mensual de mantenimiento web: horas, herramientas y hosting",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula la cuota mensual que cobrar por mantener una web según las horas que le dedicas, tu tarifa, el coste de las herramientas y el hosting.",
        "palabras": ["cuanto cobrar mantenimiento web", "precio mantenimiento web mensual", "cuota mantenimiento wordpress", "tarifa mantenimiento pagina web", "mantenimiento web precio", "plan de mantenimiento web"],
        "intro": "Pon las horas al mes que dedicas a cada web (actualizaciones, copias, revisiones y pequeños cambios), tu tarifa por hora y lo que pagas por herramientas y hosting. Te da la cuota que cubre todo con el margen que elijas.",
        "campos": [
            {"id": "h", "etiqueta": "Horas al mes por web", "valor": 3, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "t", "etiqueta": "Tu tarifa por hora", "valor": 35, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "her", "etiqueta": "Herramientas por web al mes (licencias, copias, seguridad…)", "valor": 8, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "hos", "etiqueta": "Hosting y dominio por web al mes (0 si los paga el cliente)", "valor": 10, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "m", "etiqueta": "Margen sobre herramientas y hosting", "valor": 20, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "n", "etiqueta": "Número de webs que mantienes", "valor": 10, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var h = +v.h, t = +v.t, her = +v.her, hos = +v.hos, m = +v.m / 100, n = Math.round(v.n);
if (!(h >= 0 && t >= 0 && her >= 0 && hos >= 0 && m >= 0)) return "Los valores no pueden ser negativos.";
if (!(n >= 1)) return "Pon cuántas webs mantienes.";
var cost = her + hos, cuota = h * t + cost * (1 + m);
if (!(cuota > 0)) return "Pon las horas, la tarifa o algún coste.";
return [["Cuota mensual por web (sin IVA)", cuota, "eur"], ["Cuota mensual con IVA del 21 %", cuota * 1.21, "eur"],
        ["Cuota anual por web (sin IVA)", cuota * 12, "eur"], ["Parte por tu trabajo", h * t, "eur"],
        ["Parte por herramientas y hosting", cost * (1 + m), "eur"],
        ["Facturación al mes con todas las webs", cuota * n, "eur"], ["Te queda al mes tras pagar herramientas y hosting", (cuota - cost) * n, "eur"],
        ["Horas al mes con todas las webs", h * n, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La cuota tiene que pagar tu tiempo y lo que te cuesta cada web. El tiempo se cobra a tu tarifa por hora; las herramientas (licencias de plugins o temas, copias de seguridad externas, monitorización, seguridad) y el hosting se repercuten con un margen por gestionarlos y adelantar el pago.</p>
<code class="formula">cuota = horas × tarifa + (herramientas + hosting) × (1 + margen)<br>con IVA = cuota × 1,21</code>
<h2>Ejemplo</h2>
<p>Con 3 horas al mes a 35 €, 8 € de herramientas y 10 € de hosting con un 20 % de margen: 105 + 18 × 1,2 = <strong>126,60 € al mes</strong> por web, 153,19 € con IVA. Con 10 webs facturas 1.266 € al mes por 30 horas de trabajo.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuenta bien las horas reales: actualizar, comprobar que nada se ha roto, revisar las copias, responder dudas y pequeños cambios. Conviene dejar claro en el contrato qué incluye la cuota y cobrar aparte los cambios grandes o las horas que pasen del límite. El IVA general en España es del 21 % (artículo 90 de la Ley 37/1992 del IVA y cuadro de tipos de IVA de 2026 de la Agencia Tributaria); si el cliente es una empresa, además, como autónomo normalmente aplicas la retención del IRPF en la factura.</p>
""",
        "faq": [
            ("¿Qué incluye un mantenimiento web?", "Lo habitual: actualizaciones del gestor, plugins y temas, copias de seguridad, seguridad y vigilancia de caídas, revisión de que todo funciona y un número de horas para pequeños cambios."),
            ("¿Es mejor cobrar el mantenimiento al mes o al año?", "Al mes da ingresos estables; al año cobras por adelantado y puedes ofrecer un pequeño descuento, por ejemplo un mes gratis."),
            ("¿Cuántas horas al mes necesita una web?", "Una web pequeña y estable, 1-3 horas; una tienda online o una web con muchos plugins, bastantes más."),
        ],
        "relacionadas": ["tarifa-freelance", "presupuesto-proyecto-freelance", "tarifa-community-manager", "clientes-necesarios-freelance"],
    },
    {
        "slug": "ganancias-limpieza-domicilio",
        "titulo": "Cuánto gana una persona que limpia casas por su cuenta",
        "titulo_seo": "Calculadora de ganancias limpiando casas por horas: al mes, al año y por hora real",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto ganas al mes limpiando casas u oficinas por tu cuenta según los servicios, las horas, la tarifa, los desplazamientos y los gastos.",
        "palabras": ["cuanto gana una limpiadora por horas", "limpiar casas ganancias", "precio hora limpieza domicilio", "cuanto cobrar por limpiar una casa", "trabajar limpiando casas autonomo", "tarifa limpieza por horas"],
        "intro": "Pon cuántos servicios haces a la semana, cuántas horas dura cada uno, lo que cobras por hora, el tiempo de desplazamiento y tus gastos. Es para quien trabaja por su cuenta; si te contrata una familia como empleada de hogar, el sueldo y la cotización son otra cosa.",
        "campos": [
            {"id": "s", "etiqueta": "Servicios a la semana", "valor": 10, "paso": 1, "min": 1},
            {"id": "h", "etiqueta": "Horas de cada servicio", "valor": 3, "paso": "any", "min": 0.5, "unidad": "horas"},
            {"id": "t", "etiqueta": "Tarifa por hora", "valor": 14, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "d", "etiqueta": "Desplazamiento por servicio (ida y vuelta)", "valor": 30, "paso": "any", "min": 0, "unidad": "minutos"},
            {"id": "g", "etiqueta": "Gastos al mes (productos, transporte, seguro…)", "valor": 90, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "sem", "etiqueta": "Semanas que trabajas al año", "valor": 46, "paso": 1, "min": 1, "max": 52},
        ],
        "calculo": r"""
var s = +v.s, h = +v.h, t = +v.t, d = +v.d, g = +v.g, sem = +v.sem;
if (!(s > 0 && h > 0 && sem > 0 && sem <= 52)) return "Pon los servicios, las horas y las semanas que trabajas (hasta 52).";
if (!(t >= 0 && d >= 0 && g >= 0)) return "La tarifa, el desplazamiento y los gastos no pueden ser negativos.";
var anual = s * h * t * sem, netoA = anual - g * 12;
var horasA = s * (h + d / 60) * sem;
return [["Ingresos al mes (media del año)", anual / 12, "eur"], ["Te queda al mes tras los gastos", netoA / 12, "eur"],
        ["Ingresos al año", anual, "eur"], ["Te queda al año", netoA, "eur"],
        ["Horas a la semana con desplazamientos", s * (h + d / 60), "num"], ["Ganancia por hora real", netoA / horasA, "eur"],
        ["Ingresos por servicio", h * t, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calculan los ingresos del año con las semanas que de verdad trabajas (descontando vacaciones, festivos y semanas flojas) y se reparten en 12 meses. La ganancia por hora real divide lo que te queda tras los gastos entre todas las horas, también las de desplazamiento, que no cobras pero sí trabajas.</p>
<code class="formula">ingresos al año = servicios a la semana × horas × tarifa × semanas<br>horas reales = servicios × (horas + desplazamiento) × semanas<br>ganancia por hora real = (ingresos − gastos × 12) ÷ horas reales</code>
<h2>Ejemplo</h2>
<p>Con 10 servicios a la semana de 3 horas a 14 € durante 46 semanas: 10 × 3 × 14 × 46 = 19.320 € al año, <strong>1.610 € al mes</strong> de media, y 1.520 € tras 90 € de gastos. Con media hora de desplazamiento por servicio trabajas 35 horas a la semana y ganas unos <strong>11,33 € por hora real</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado es antes de impuestos. Si limpias por tu cuenta de forma habitual, tienes que darte de alta como autónomo y declarar los ingresos en el IRPF: resta la cuota y los impuestos para saber lo que te queda. Agrupar clientes cerca y hacer servicios más largos sube mucho la ganancia por hora real. Si una familia te contrata directamente para su casa, lo normal es que sea una relación laboral de empleo del hogar, con su contrato, su salario y su cotización a la Seguridad Social a cargo de la familia.</p>
""",
        "faq": [
            ("¿Cuánto se cobra por hora de limpieza a domicilio?", "Depende mucho de la ciudad. Mira lo que piden en tu zona y ten en cuenta los desplazamientos y los productos si los pones tú."),
            ("¿Conviene cobrar por horas o por servicio?", "Por horas es más sencillo al empezar. Cuando conoces bien una casa, un precio cerrado por servicio te premia si trabajas rápido."),
            ("¿Hace falta ser autónomo para limpiar casas?", "Si trabajas por tu cuenta para varios clientes de forma habitual, sí. Si te contrata una familia, normalmente es empleo del hogar y debe darte de alta ella."),
        ],
        "relacionadas": ["ganancias-paseador-perros", "ganancias-cuidador-mascotas-domicilio", "tarifa-freelance", "sueldo-por-hora"],
    },
    {
        "slug": "tarifa-diseno-logo",
        "titulo": "Cuánto cobrar por diseñar un logotipo",
        "titulo_seo": "Calculadora de precio de un logotipo según las horas, las propuestas y las rondas de cambios",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por diseñar un logo según las horas, las propuestas, las rondas de cambios, tu tarifa, los imprevistos y la cesión de derechos.",
        "palabras": ["cuanto cobrar por un logo", "precio diseño logotipo", "presupuesto logotipo", "cuanto cuesta diseñar un logo", "tarifa diseñador grafico logo", "precio logo freelance"],
        "intro": "Pon las horas que dedicas a cada parte del encargo, tu tarifa por hora y el recargo por imprevistos y por la cesión de derechos. Verás el precio que conviene pedir y cuánto cobrar por cada ronda de cambios extra.",
        "campos": [
            {"id": "b", "etiqueta": "Horas de briefing e investigación", "valor": 3, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "np", "etiqueta": "Propuestas iniciales", "valor": 3, "paso": 1, "min": 1},
            {"id": "hp", "etiqueta": "Horas por propuesta", "valor": 4, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "nr", "etiqueta": "Rondas de cambios incluidas", "valor": 2, "paso": 1, "min": 0},
            {"id": "hr", "etiqueta": "Horas por ronda de cambios", "valor": 2, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "he", "etiqueta": "Horas de entrega (archivos y manual básico)", "valor": 2, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "t", "etiqueta": "Tu tarifa por hora", "valor": 35, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "imp", "etiqueta": "Margen para imprevistos", "valor": 15, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "ces", "etiqueta": "Recargo por cesión de derechos de uso", "valor": 20, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "g", "etiqueta": "Gastos del encargo (tipografías, imágenes, maquetas)", "valor": 30, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var b = +v.b, np = Math.round(v.np), hp = +v.hp, nr = Math.round(v.nr), hr = +v.hr, he = +v.he, t = +v.t, imp = +v.imp / 100, ces = +v.ces / 100, g = +v.g;
if (!(np >= 1 && t > 0)) return "Pon al menos una propuesta y tu tarifa por hora.";
if (!(b >= 0 && hp >= 0 && nr >= 0 && hr >= 0 && he >= 0 && imp >= 0 && ces >= 0 && g >= 0)) return "Las horas, los porcentajes y los gastos no pueden ser negativos.";
var h = b + np * hp + nr * hr + he, base = h * t * (1 + imp), precio = base * (1 + ces) + g;
if (!(h > 0)) return "Pon las horas que dedicas al encargo.";
return [["Precio a pedir (sin IVA)", precio, "eur"], ["Horas de trabajo", h, "num"], ["Trabajo con imprevistos", base, "eur"],
        ["Recargo por cesión de derechos", base * ces, "eur"], ["Precio de cada ronda de cambios extra", hr * t * (1 + imp), "eur"],
        ["Lo que cobras por hora en realidad", (precio - g) / h, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman todas las horas del encargo: el briefing y la investigación, las propuestas iniciales, las rondas de cambios incluidas y la entrega de los archivos finales. Se multiplican por tu tarifa y se añade un margen para imprevistos, porque casi todos los logos acaban llevando más trabajo del previsto. Después se suma el recargo por la cesión de derechos de uso, que depende de dónde y cuánto se va a usar la marca, y los gastos que pagas tú.</p>
<code class="formula">horas = briefing + propuestas × horas por propuesta + rondas × horas por ronda + entrega<br>trabajo = horas × tarifa × (1 + imprevistos)<br>precio = trabajo × (1 + cesión) + gastos</code>
<h2>Ejemplo</h2>
<p>Con 3 horas de briefing, 3 propuestas de 4 horas, 2 rondas de cambios de 2 horas y 2 horas de entrega salen 21 horas. A 35 € la hora son 735 €, y con un 15 % de imprevistos, 845,25 €. Con un 20 % por la cesión de derechos y 30 € de gastos, el precio queda en <strong>1.044,30 € sin IVA</strong>. Cada ronda de cambios extra debería costar 80,50 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Deja por escrito en el presupuesto cuántas propuestas y rondas de cambios incluye el precio, y cuánto cuesta cada ronda extra: es lo que más protege tu tarifa. La cesión de derechos debería ser mayor si el cliente quiere exclusividad o usar el logo en todo el mundo y sin límite de tiempo. El precio no incluye impuestos: si facturas como autónomo, añade el IVA que corresponda en la factura.</p>
""",
        "faq": [
            ("¿Cuántas propuestas de logo hay que presentar?", "Lo habitual es entre 2 y 3. Más propuestas no suelen dar mejor resultado y multiplican las horas; es mejor menos opciones y bien pensadas."),
            ("¿Qué incluye el precio de un logotipo?", "Normalmente el logo en sus versiones principales (color, una tinta, horizontal y vertical), los archivos en los formatos de uso y una guía básica con colores y tipografías."),
            ("¿Por qué se cobra la cesión de derechos aparte?", "Porque el valor del logo depende del uso que se le dé. No es lo mismo el logo de un pequeño comercio local que el de una marca que se venderá en varios países."),
        ],
        "relacionadas": ["tarifa-freelance", "presupuesto-proyecto-freelance", "tarifa-efectiva-proyecto", "clientes-necesarios-freelance"],
    },
    {
        "slug": "tarifa-fotografo-boda",
        "titulo": "Cuánto cobrar por un reportaje de boda",
        "titulo_seo": "Calculadora de precio de un fotógrafo de boda según las horas, la edición y el álbum",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula el precio de un reportaje de boda según las horas de cobertura, la edición, el segundo fotógrafo, el álbum, el desplazamiento y tus gastos.",
        "palabras": ["cuanto cobrar por una boda fotografo", "precio reportaje de boda", "presupuesto fotografo boda", "tarifa fotografo bodas", "cuanto cuesta un fotografo de boda", "precio album de boda"],
        "intro": "Pon las horas de cobertura, las horas de edición por cada hora, tu tarifa, si llevas segundo fotógrafo, el álbum y el desplazamiento. Verás el precio del reportaje y lo que de verdad ganas por cada hora tuya, que son muchas más que las del día de la boda.",
        "campos": [
            {"id": "c", "etiqueta": "Horas de cobertura el día de la boda", "valor": 8, "paso": "any", "min": 1, "unidad": "horas"},
            {"id": "e", "etiqueta": "Horas de edición por cada hora de cobertura", "valor": 3, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "r", "etiqueta": "Horas de reuniones, preboda y entrega", "valor": 4, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "t", "etiqueta": "Tu tarifa por hora", "valor": 30, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "t2", "etiqueta": "Tarifa por hora del segundo fotógrafo (0 si vas solo)", "valor": 20, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "al", "etiqueta": "Coste del álbum impreso (0 si no lleva)", "valor": 250, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ma", "etiqueta": "Margen sobre el álbum", "valor": 30, "paso": "any", "min": 0, "unidad": "%"},
            {"id": "km", "etiqueta": "Kilómetros de desplazamiento (ida y vuelta)", "valor": 100, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "pk", "etiqueta": "Lo que te cuesta cada kilómetro", "valor": 0.3, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "g", "etiqueta": "Otros gastos por boda (seguro, equipo, galería online)", "valor": 150, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var c = +v.c, e = +v.e, r = +v.r, t = +v.t, t2 = +v.t2, al = +v.al, ma = +v.ma / 100, km = +v.km, pk = +v.pk, g = +v.g;
if (!(c > 0 && t > 0)) return "Pon las horas de cobertura y tu tarifa por hora.";
if (!(e >= 0 && r >= 0 && t2 >= 0 && al >= 0 && ma >= 0 && km >= 0 && pk >= 0 && g >= 0)) return "Las horas, los costes y los porcentajes no pueden ser negativos.";
var h = c + c * e + r, tuyo = h * t, seg = c * t2, alb = al * (1 + ma), des = km * pk;
var precio = tuyo + seg + alb + des + g, gan = precio - seg - al - des - g;
return [["Precio del reportaje (sin IVA)", precio, "eur"], ["Tus horas de trabajo en total", h, "num"], ["Tu trabajo", tuyo, "eur"],
        ["Segundo fotógrafo", seg, "eur"], ["Álbum con margen", alb, "eur"], ["Desplazamiento", des, "eur"],
        ["Te queda tras pagar costes", gan, "eur"], ["Ganancia por cada hora tuya", gan / h, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las horas de la boda son solo una parte del trabajo: por cada hora de cobertura hay que seleccionar y editar las fotos, normalmente entre 2 y 4 horas más, y además están las reuniones con la pareja, la preboda si la hay y la entrega. Todas esas horas se multiplican por tu tarifa. Se suman el segundo fotógrafo durante la cobertura, el álbum con tu margen, el desplazamiento y los gastos que se reparten en cada boda.</p>
<code class="formula">horas = cobertura × (1 + edición por hora) + reuniones<br>precio = horas × tarifa + cobertura × tarifa del segundo + álbum × (1 + margen) + km × coste por km + gastos</code>
<h2>Ejemplo</h2>
<p>Con 8 horas de cobertura, 3 horas de edición por hora y 4 horas de reuniones trabajas 36 horas, que a 30 € son 1.080 €. Con un segundo fotógrafo a 20 € (160 €), un álbum de 250 € con un 30 % de margen (325 €), 100 km a 0,30 € (30 €) y 150 € de gastos, el reportaje sale a <strong>1.745 € sin IVA</strong>. Tras pagar al segundo, el álbum, el desplazamiento y los gastos te quedan 1.155 €: unos <strong>32,08 € por cada hora tuya</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la ganancia por hora sale muy por debajo de tu tarifa, el precio no cubre todo el trabajo. Las bodas se concentran en pocos meses, así que tu tarifa por hora tiene que cubrir también los meses flojos, el equipo y la formación. El resultado es antes de impuestos: si facturas como autónomo, añade el IVA en la factura y descuenta la cuota y el IRPF para saber lo que te queda.</p>
""",
        "faq": [
            ("¿Cuántas horas de edición lleva una boda?", "Depende del estilo y del número de fotos, pero lo normal es entre 2 y 4 horas de selección y edición por cada hora de cobertura."),
            ("¿Merece la pena llevar segundo fotógrafo?", "En bodas grandes, sí: permite cubrir a la vez los preparativos de los dos novios o distintos ángulos de la ceremonia. Súbelo al precio y cuenta también con las horas de edición de sus fotos."),
            ("¿Conviene cobrar una señal al reservar la fecha?", "Es lo habitual: una señal al firmar, para reservar el día, y el resto antes o justo después de la boda. Déjalo por escrito en el contrato."),
        ],
        "relacionadas": ["tarifa-fotografo-sesion", "tarifa-freelance", "presupuesto-boda", "tarifa-efectiva-proyecto"],
    },
    {
        "slug": "ganancias-profesor-yoga",
        "titulo": "Cuánto gana un profesor de yoga o pilates",
        "titulo_seo": "Calculadora de ganancias de un profesor de yoga o pilates según las clases, los alumnos y la sala",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto gana al mes un profesor de yoga o pilates por su cuenta según las clases, los alumnos, el precio, el alquiler de la sala y los gastos.",
        "palabras": ["cuanto gana un profesor de yoga", "cuanto gana un profesor de pilates", "ganancias clases de yoga", "precio clase de yoga", "alquilar sala para clases de yoga", "es rentable dar clases de yoga"],
        "intro": "Pon cuántas clases das a la semana, los alumnos que vienen de media, lo que paga cada uno por clase, el alquiler de la sala y tus gastos. Si cobras por bono mensual, divide el bono entre las clases que incluye para tener el precio por clase.",
        "campos": [
            {"id": "c", "etiqueta": "Clases a la semana", "valor": 8, "paso": 1, "min": 1},
            {"id": "a", "etiqueta": "Alumnos por clase de media", "valor": 10, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio por alumno y clase", "valor": 8, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "d", "etiqueta": "Duración de cada clase", "valor": 1, "paso": "any", "min": 0.25, "unidad": "horas"},
            {"id": "s", "etiqueta": "Alquiler de la sala por hora (0 si es tuya o gratis)", "valor": 15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "x", "etiqueta": "Tiempo extra por clase (preparar, desplazarte)", "valor": 0.5, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "g", "etiqueta": "Gastos al mes (seguro, web, material, música)", "valor": 60, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "sem", "etiqueta": "Semanas con clases al año", "valor": 44, "paso": 1, "min": 1, "max": 52},
        ],
        "calculo": r"""
var c = +v.c, a = +v.a, p = +v.p, d = +v.d, s = +v.s, x = +v.x, g = +v.g, sem = +v.sem;
if (!(c > 0 && d > 0 && sem > 0 && sem <= 52)) return "Pon las clases, su duración y las semanas con clases (hasta 52).";
if (!(a >= 0 && p >= 0 && s >= 0 && x >= 0 && g >= 0)) return "Los alumnos, los precios y los gastos no pueden ser negativos.";
var ing = c * a * p * sem, sala = c * d * s * sem, neto = ing - sala - g * 12, horas = c * (d + x) * sem;
var r = [["Ingresos al mes (media del año)", ing / 12, "eur"], ["Alquiler de sala al mes", sala / 12, "eur"],
         ["Te queda al mes tras la sala y los gastos", neto / 12, "eur"], ["Te queda al año", neto, "eur"],
         ["Ganancia por hora real", neto / horas, "eur"], ["Ingresos por clase", a * p, "eur"], ["Coste de la sala por clase", d * s, "eur"]];
if (p > 0) r.push(["Alumnos por clase para pagar la sala", Math.ceil(d * s / p - 1e-9), "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se calculan los ingresos de todo el año con las semanas que de verdad das clase (sin vacaciones ni festivos) y se reparten en 12 meses. Del total se resta el alquiler de la sala, que se paga por cada hora de clase, y los gastos fijos. La ganancia por hora real reparte lo que te queda entre las horas de clase y el tiempo extra de preparar las sesiones y desplazarte.</p>
<code class="formula">ingresos al año = clases × alumnos × precio × semanas<br>sala al año = clases × duración × alquiler por hora × semanas<br>ganancia por hora real = (ingresos − sala − gastos × 12) ÷ (clases × (duración + tiempo extra) × semanas)</code>
<h2>Ejemplo</h2>
<p>Con 8 clases de una hora a la semana, 10 alumnos a 8 € y 44 semanas al año ingresas 28.160 € al año, 2.346,67 € al mes de media. La sala a 15 € la hora cuesta 5.280 € al año, y los gastos, 720 €. Te quedan 22.160 € al año, <strong>1.846,67 € al mes</strong>, que son unos <strong>41,97 € por hora real</strong> contando media hora extra por clase. Con 2 alumnos por clase ya pagas la sala.</p>
<h2>Cómo interpretarlo</h2>
<p>El dato que más cambia el resultado es la media de alumnos por clase: unas pocas clases llenas rinden más que muchas medio vacías. El resultado es antes de impuestos: si das clases por tu cuenta de forma habitual, tienes que darte de alta como autónomo y declarar los ingresos. Si trabajas para un centro o gimnasio, lo normal es cobrar por hora o un sueldo, y esta cuenta no aplica.</p>
""",
        "faq": [
            ("¿Cuántos alumnos necesito para que una clase de yoga sea rentable?", "Al menos los que pagan la sala, que es el dato que te da la calculadora, y bastantes más para cubrir tu tiempo. Con 8 a 12 alumnos por clase la mayoría de profesores ya ganan una buena tarifa por hora."),
            ("¿Es mejor alquilar sala o dar clases en un centro?", "En un centro no arriesgas: cobras por clase aunque vengan pocos alumnos. Con sala propia o alquilada ganas mucho más por clase llena, pero el riesgo de las clases vacías es tuyo."),
            ("¿Conviene cobrar por bonos o por clase suelta?", "Los bonos mensuales dan ingresos más estables y más constancia a los alumnos. Puedes combinar los dos, con la clase suelta algo más cara."),
        ],
        "relacionadas": ["ganancias-profesor-online", "tarifa-freelance", "sueldo-por-hora", "clientes-necesarios-freelance"],
    },
    {
        "slug": "tarifa-planchado-ropa",
        "titulo": "Cuánto cobrar por planchar ropa",
        "titulo_seo": "Calculadora de precio de planchado de ropa por horas o por prendas, a domicilio o en casa",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por planchar ropa según las prendas, los minutos por prenda, lo que quieres ganar por hora, el desplazamiento y la luz de la plancha.",
        "palabras": ["cuanto cobrar por planchar ropa", "precio planchado por prenda", "precio hora planchado a domicilio", "servicio de planchado precio", "cuanto se cobra por planchar una camisa", "tarifa planchado ropa"],
        "intro": "Pon cuántas prendas son, cuántos minutos tardas de media en cada una, lo que quieres ganar por hora y dónde planchas. Si planchas en tu casa, se suma la luz de la plancha; si vas a casa del cliente, la luz la paga él.",
        "campos": [
            {"id": "n", "etiqueta": "Número de prendas", "valor": 30, "paso": 1, "min": 1},
            {"id": "m", "etiqueta": "Minutos de media por prenda", "valor": 4, "paso": "any", "min": 0.5, "unidad": "minutos"},
            {"id": "t", "etiqueta": "Lo que quieres ganar por hora", "valor": 12, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "lug", "etiqueta": "Dónde planchas", "tipo": "opciones", "valor": "casa",
             "opciones": [("casa", "En mi casa (recojo y entrego la ropa)"), ("domicilio", "En casa del cliente")]},
            {"id": "d", "etiqueta": "Desplazamiento (ida y vuelta)", "valor": 30, "paso": "any", "min": 0, "unidad": "minutos"},
            {"id": "kw", "etiqueta": "Consumo de la plancha por hora de uso", "valor": 1, "paso": "any", "min": 0, "unidad": "kWh",
             "segun": {"lug": {"domicilio": None}}},
            {"id": "pl", "etiqueta": "Precio de la luz", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh",
             "segun": {"lug": {"domicilio": None}}},
        ],
        "calculo": r"""
var n = Math.round(v.n), m = +v.m, t = +v.t, d = +v.d;
if (!(n >= 1 && m > 0)) return "Pon las prendas y los minutos por prenda.";
if (!(t >= 0 && d >= 0)) return "La tarifa y el desplazamiento no pueden ser negativos.";
var hp = n * m / 60, ht = hp + d / 60, luz = 0;
if (v.lug !== "domicilio") { var kw = +v.kw, pl = +v.pl; if (!(kw >= 0 && pl >= 0)) return "El consumo y el precio de la luz no pueden ser negativos."; luz = hp * kw * pl; }
var total = ht * t + luz;
return [["Precio del servicio", total, "eur"], ["Precio por prenda", total / n, "eur"], ["Horas planchando", hp, "num"],
        ["Horas en total con desplazamiento", ht, "num"], ["Luz de la plancha", luz, "eur"], ["Equivale por hora de planchado", total / hp, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tiempo de planchado es el número de prendas por los minutos que tardas en cada una. A ese tiempo se suma el desplazamiento, que no planchas pero sí trabajas, y todo se multiplica por lo que quieres ganar por hora. Si planchas en tu casa, se añade la luz: una plancha de 2.000 a 2.400 W gasta alrededor de 1 kWh por hora de uso, porque el termostato la apaga y la enciende.</p>
<code class="formula">horas planchando = prendas × minutos ÷ 60<br>precio = (horas planchando + desplazamiento) × tarifa + horas planchando × consumo × precio de la luz<br>precio por prenda = precio ÷ prendas</code>
<h2>Ejemplo</h2>
<p>Con 30 prendas a 4 minutos se plancha 2 horas, y con media hora de desplazamiento son 2,5 horas. A 12 € la hora son 30 €, y la luz suma 2 × 1 × 0,15 = 0,30 €. El servicio sale a <strong>30,30 €</strong>, unos <strong>1,01 € por prenda</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Las camisas y la ropa de vestir llevan más tiempo que las camisetas o las sábanas: si cobras por prenda, pon un precio distinto para cada tipo según lo que tardas. Mide tu tiempo real unos días antes de fijar las tarifas. El resultado es antes de impuestos: si planchas por tu cuenta de forma habitual, tienes que darte de alta como autónomo.</p>
""",
        "faq": [
            ("¿Cuánto se tarda en planchar una camisa?", "Entre 4 y 6 minutos una camisa de manga larga si tienes práctica; una camiseta o un pantalón de chándal, 1 o 2 minutos, y unas sábanas dobladas, unos 3."),
            ("¿Es mejor cobrar por horas o por prendas?", "Por horas es más justo al empezar, cuando aún no sabes cuánto tardas. Por prendas es más fácil de entender para el cliente y te premia si planchas rápido."),
            ("¿Cuánta luz gasta una plancha?", "Una plancha normal de 2.000 a 2.400 W gasta alrededor de 1 kWh por hora de uso; un centro de planchado con calderín, algo más."),
        ],
        "relacionadas": ["ganancias-limpieza-domicilio", "consumo-plancha-ropa-anual", "sueldo-por-hora", "tarifa-freelance"],
    },
    {
        "slug": "tarifa-dj-eventos",
        "titulo": "Cuánto cobrar como DJ en bodas y fiestas",
        "titulo_seo": "Calculadora de tarifa de DJ para bodas, fiestas y eventos según las horas y el equipo",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar como DJ en una boda o una fiesta según las horas de sesión, el montaje, el desplazamiento, el equipo y los gastos del año.",
        "palabras": ["cuanto cobra un dj", "precio dj boda", "tarifa dj eventos", "cuanto cobrar como dj", "presupuesto dj fiesta", "precio dj por hora"],
        "intro": "Pon las horas de sesión, el tiempo de montaje y de viaje, los kilómetros y lo que quieres ganar por hora. Se reparte entre los eventos del año lo que cuesta el equipo y los gastos fijos, como el seguro o las suscripciones de música.",
        "campos": [
            {"id": "h", "etiqueta": "Horas de sesión", "valor": 5, "paso": "any", "min": 0.5, "unidad": "horas"},
            {"id": "mon", "etiqueta": "Horas de montaje y desmontaje", "valor": 2, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "via", "etiqueta": "Horas de viaje (ida y vuelta)", "valor": 1, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "t", "etiqueta": "Lo que quieres ganar por hora", "valor": 30, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "km", "etiqueta": "Kilómetros (ida y vuelta)", "valor": 60, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "ck", "etiqueta": "Coste del coche por kilómetro", "valor": 0.3, "paso": "any", "min": 0, "unidad": "€/km"},
            {"id": "eq", "etiqueta": "Valor del equipo (sonido, luces, controladora)", "valor": 6000, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "vida", "etiqueta": "Años que te dura el equipo", "valor": 5, "paso": "any", "min": 1, "unidad": "años"},
            {"id": "g", "etiqueta": "Otros gastos al año (seguro, música, web)", "valor": 900, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "ev", "etiqueta": "Eventos al año", "valor": 40, "paso": 1, "min": 1},
        ],
        "calculo": r"""
var h = +v.h, mon = +v.mon, via = +v.via, t = +v.t, km = +v.km, ck = +v.ck, eq = +v.eq, vida = +v.vida, g = +v.g, ev = Math.round(v.ev);
if (!(h > 0 && vida > 0 && ev >= 1)) return "Pon las horas de sesión, los años del equipo y los eventos al año.";
if (!(mon >= 0 && via >= 0 && t >= 0 && km >= 0 && ck >= 0 && eq >= 0 && g >= 0)) return "Las horas, los kilómetros y los gastos no pueden ser negativos.";
var ht = h + mon + via, trabajo = ht * t, coche = km * ck, equipo = eq / (vida * ev), fijos = g / ev;
var total = trabajo + coche + equipo + fijos;
return [["Precio del evento", total, "eur"], ["Tu tiempo (" + ht.toLocaleString("es-ES") + " horas)", trabajo, "eur"],
        ["Desplazamiento en coche", coche, "eur"], ["Desgaste del equipo por evento", equipo, "eur"], ["Gastos fijos por evento", fijos, "eur"],
        ["Precio por hora de sesión", total / h, "eur"], ["Ingresos al año con este precio", total * ev, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El precio suma cuatro partes. Tu tiempo: no solo las horas que pinchas, también el montaje, el desmontaje y el viaje, multiplicadas por lo que quieres ganar por hora. El desplazamiento: los kilómetros por lo que te cuesta el coche por kilómetro (combustible, seguro, mantenimiento). El desgaste del equipo: lo que vale, repartido entre los años que te dura y los eventos que haces al año. Y los gastos fijos del año, repartidos entre los eventos.</p>
<code class="formula">precio = (sesión + montaje + viaje) × tarifa + km × coste por km + equipo ÷ (años × eventos) + gastos del año ÷ eventos</code>
<h2>Ejemplo</h2>
<p>Una boda de 5 horas con 2 horas de montaje y 1 de viaje son 8 horas: a 30 € la hora, 240 €. Los 60 km a 0,30 € suman 18 €, el equipo de 6.000 € en 5 años y 40 eventos, 30 €, y los 900 € de gastos del año, 22,50 €. El evento sale a <strong>310,50 €</strong>, unos <strong>62,10 € por hora de sesión</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Es el precio mínimo para cubrir tus costes y cobrar la tarifa que quieres, antes de impuestos. Las bodas suelen cobrarse más que una fiesta privada porque llevan reuniones previas, listas de canciones, ceremonia y cóctel: suma esas horas a las de montaje. Si cobras por tu cuenta de forma habitual, tienes que darte de alta como autónomo, y la música que pinchas en público necesita que el local o el organizador tenga las licencias de derechos de autor.</p>
""",
        "faq": [
            ("¿Cuánto cobra un DJ por una boda?", "Depende mucho de la zona, la experiencia y lo que incluye (ceremonia, cóctel, luces, pista iluminada). Calcula tu mínimo con esta herramienta y compáralo con lo que cobran otros DJ de tu zona."),
            ("¿Hay que cobrar el montaje?", "Sí. Montar y desmontar el equipo y probar el sonido es tiempo de trabajo, aunque no pinches. Si no lo incluyes, tu tarifa real por hora baja mucho."),
            ("¿Cómo cobrar las horas extra?", "Lo habitual es fijar un precio por hora extra de sesión, ya que el montaje y el viaje ya están pagados. Puedes partir de tu tarifa por hora y sumar el desgaste del equipo."),
        ],
        "relacionadas": ["tarifa-freelance", "sueldo-por-hora", "precio-hora-maquina", "tarifa-fotografo-boda"],
    },
    {
        "slug": "tarifa-tatuador",
        "titulo": "Precio de un tatuaje según las horas y el material",
        "titulo_seo": "Calculadora de precio de un tatuaje: horas, diseño, material y comisión del estudio",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por un tatuaje según las horas de tatuaje y de diseño, el material de cada sesión, el mínimo del estudio y la comisión que se queda.",
        "palabras": ["precio tatuaje", "cuanto cobrar por un tatuaje", "precio tatuaje por hora", "tarifa tatuador", "cuanto cuesta un tatuaje", "presupuesto tatuaje"],
        "intro": "Pon cuántas horas tardarás en tatuar, cuántas en preparar el diseño, cuántas sesiones hacen falta y lo que gastas de material en cada una. Si trabajas en un estudio que se queda un porcentaje, pon cuánto para ver lo que te llevas tú.",
        "campos": [
            {"id": "h", "etiqueta": "Horas de tatuaje", "valor": 3, "paso": "any", "min": 0.25, "unidad": "horas"},
            {"id": "t", "etiqueta": "Tarifa por hora de tatuaje", "valor": 80, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "hd", "etiqueta": "Horas de diseño", "valor": 1, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "td", "etiqueta": "Tarifa por hora de diseño", "valor": 30, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "s", "etiqueta": "Sesiones", "valor": 1, "paso": 1, "min": 1},
            {"id": "mat", "etiqueta": "Material por sesión (agujas, tinta, film, guantes)", "valor": 20, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "min", "etiqueta": "Precio mínimo del estudio", "valor": 60, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "com", "etiqueta": "Porcentaje que se queda el estudio", "valor": 0, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
var h = +v.h, t = +v.t, hd = +v.hd, td = +v.td, s = Math.round(v.s), mat = +v.mat, mn = +v.min, com = +v.com;
if (!(h > 0 && s >= 1)) return "Pon las horas de tatuaje y las sesiones.";
if (!(t >= 0 && hd >= 0 && td >= 0 && mat >= 0 && mn >= 0)) return "Las horas, las tarifas y el material no pueden ser negativos.";
if (!(com >= 0 && com < 100)) return "El porcentaje del estudio tiene que estar entre 0 y 99.";
var tat = h * t, dis = hd * td, mt = s * mat, calc = tat + dis + mt, precio = Math.max(calc, mn);
var estudio = precio * com / 100, tuyo = precio - estudio - mt;
return [["Precio del tatuaje", precio, "eur"], ["Horas de tatuaje", tat, "eur"], ["Diseño", dis, "eur"], ["Material", mt, "eur"],
        ["Se aplica el mínimo del estudio", calc < mn ? "Sí" : "No", "texto"], ["Para el estudio", estudio, "eur"],
        ["Te quedas tú (sin el material)", tuyo, "eur"], ["Te quedas por hora trabajada", tuyo / (h + hd), "eur"], ["Precio por sesión", precio / s, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El precio suma las horas de tatuaje por tu tarifa, las horas de diseño por la tarifa de diseño (que suele ser más baja) y el material de cada sesión: agujas y cartuchos, tintas, film, guantes, papel de transferencia y protector. Si la suma no llega al mínimo del estudio, se cobra el mínimo, que cubre la preparación de la camilla y la esterilización aunque el tatuaje sea pequeño. Si trabajas en un estudio a comisión, se resta su parte para ver lo que te queda a ti.</p>
<code class="formula">precio = máx(horas × tarifa + diseño × tarifa de diseño + sesiones × material ; mínimo)<br>te quedas = precio − precio × % del estudio − material</code>
<h2>Ejemplo</h2>
<p>Un tatuaje de 3 horas a 80 € con 1 hora de diseño a 30 € y 20 € de material en una sesión sale a 240 + 30 + 20 = <strong>290 €</strong>. Trabajando por tu cuenta, sin comisión, te quedan 270 € después del material, <strong>67,50 € por hora trabajada</strong>. Si el estudio se quedara el 40 %, te quedarían 154 €.</p>
<h2>Cómo interpretarlo</h2>
<p>Muchos tatuadores cobran por pieza y no por hora, pero calcular las horas te ayuda a dar presupuestos que no te hagan perder dinero. Es un resultado antes de impuestos. La comisión del estudio suele cubrir el local, la luz, la recepción y la publicidad: si trabajas solo, esos gastos los pagas tú y tienes que sumarlos a tu tarifa.</p>
""",
        "faq": [
            ("¿Cuánto cobra un tatuador por hora?", "Varía mucho según la ciudad, el estilo y la fama del artista. Lo importante es que tu tarifa cubra tu tiempo, los gastos del estudio y el material, y eso es lo que calcula esta herramienta."),
            ("¿Por qué hay un precio mínimo?", "Porque cada sesión necesita preparar el puesto, abrir material de un solo uso y limpiar, aunque el tatuaje dure 15 minutos. El mínimo cubre ese coste fijo."),
            ("¿Se cobra el diseño aparte?", "Depende del estudio. Muchos piden una señal al reservar que se descuenta del precio final, y así cubren el tiempo de diseño si el cliente no se presenta."),
        ],
        "relacionadas": ["tarifa-freelance", "tarifa-efectiva-proyecto", "sueldo-por-hora", "tarifa-diseno-logo"],
    },
    {
        "slug": "tarifa-maquillaje-novia",
        "titulo": "Cuánto cobrar por maquillar a una novia",
        "titulo_seo": "Calculadora de precio de maquillaje de novia e invitadas, con prueba y desplazamiento",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por maquillar a una novia y a sus invitadas según los minutos, la prueba previa, el material y el desplazamiento.",
        "palabras": ["precio maquillaje novia", "cuanto cobrar por maquillar a una novia", "tarifa maquilladora boda", "precio maquillaje invitada boda", "presupuesto maquillaje novia", "maquilladora a domicilio precio"],
        "intro": "Pon cuánto tardas con la novia y con cada invitada, si haces una prueba antes, lo que quieres ganar por hora, el material y el desplazamiento. Se calcula el precio de la novia, el de cada invitada y el total del servicio.",
        "campos": [
            {"id": "t", "etiqueta": "Lo que quieres ganar por hora", "valor": 35, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mn", "etiqueta": "Minutos con la novia el día de la boda", "valor": 90, "paso": "any", "min": 1, "unidad": "minutos"},
            {"id": "pr", "etiqueta": "Minutos de la prueba previa (0 si no hay)", "valor": 90, "paso": "any", "min": 0, "unidad": "minutos"},
            {"id": "matn", "etiqueta": "Material para la novia (prueba incluida)", "valor": 20, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "n", "etiqueta": "Invitadas a maquillar", "valor": 3, "paso": 1, "min": 0},
            {"id": "mi", "etiqueta": "Minutos por invitada", "valor": 40, "paso": "any", "min": 1, "unidad": "minutos"},
            {"id": "mati", "etiqueta": "Material por invitada", "valor": 6, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "via", "etiqueta": "Horas de viaje (ida y vuelta)", "valor": 1, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "km", "etiqueta": "Kilómetros (ida y vuelta)", "valor": 40, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "ck", "etiqueta": "Coste del coche por kilómetro", "valor": 0.3, "paso": "any", "min": 0, "unidad": "€/km"},
        ],
        "calculo": r"""
var t = +v.t, mn = +v.mn, pr = +v.pr, matn = +v.matn, n = Math.round(v.n), mi = +v.mi, mati = +v.mati, via = +v.via, km = +v.km, ck = +v.ck;
if (!(mn > 0 && mi > 0 && n >= 0)) return "Pon los minutos con la novia y con cada invitada.";
if (!(t >= 0 && pr >= 0 && matn >= 0 && mati >= 0 && via >= 0 && km >= 0 && ck >= 0)) return "Las tarifas, los minutos y los gastos no pueden ser negativos.";
var novia = (mn + pr) / 60 * t + matn, inv = mi / 60 * t + mati, desp = via * t + km * ck;
var total = novia + n * inv + desp, horas = (mn + pr + n * mi) / 60 + via;
return [["Precio total del servicio", total, "eur"], ["Maquillaje de la novia (con la prueba)", novia, "eur"], ["Precio por invitada", inv, "eur"],
        ["Invitadas en total", n * inv, "eur"], ["Desplazamiento", desp, "eur"], ["Horas de trabajo con el viaje", horas, "num"],
        ["Ganas por hora (sin material ni coche)", (total - matn - n * mati - km * ck) / horas, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El maquillaje de la novia suma los minutos del día de la boda y los de la prueba previa, a tu tarifa por hora, más el material: base y productos de larga duración, pestañas postizas, fijador y esponjas de un solo uso. Cada invitada se calcula igual con sus minutos y su material. El desplazamiento suma el tiempo de viaje a tu tarifa y los kilómetros a lo que te cuesta el coche.</p>
<code class="formula">novia = (minutos + minutos de prueba) ÷ 60 × tarifa + material<br>invitada = minutos ÷ 60 × tarifa + material<br>total = novia + invitadas × precio por invitada + viaje × tarifa + km × coste por km</code>
<h2>Ejemplo</h2>
<p>A 35 € la hora, la novia con 90 minutos el día de la boda y otros 90 de prueba son 3 horas: 105 € más 20 € de material, <strong>125 €</strong>. Cada invitada de 40 minutos sale a 23,33 € más 6 € de material, <strong>29,33 €</strong>. Con 3 invitadas y el desplazamiento (35 € de viaje y 12 € de coche) el servicio completo sale a <strong>260 €</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la prueba se hace otro día en casa de la novia, suma también ese viaje. Muchas maquilladoras piden una señal al reservar la fecha, porque en temporada de bodas un sábado ocupado no se puede vender a otra novia. El resultado es antes de impuestos: si trabajas por tu cuenta de forma habitual, tienes que darte de alta como autónoma.</p>
""",
        "faq": [
            ("¿Hay que cobrar la prueba de maquillaje aparte?", "Puedes incluirla en el precio de la novia, como hace esta calculadora, o cobrarla aparte y descontarla si te contrata. Lo importante es que el tiempo de la prueba esté pagado."),
            ("¿Cuánto se tarda en maquillar a una novia?", "Entre una hora y una hora y media, según el maquillaje y si lleva pestañas postizas. Una invitada suele llevar de 30 a 45 minutos."),
            ("¿Conviene cobrar más por madrugar?", "Muchas profesionales añaden un suplemento si tienen que empezar antes de las 8 de la mañana o si hay mucho tiempo de espera entre la novia y las invitadas."),
        ],
        "relacionadas": ["tarifa-fotografo-boda", "tarifa-freelance", "sueldo-por-hora", "tarifa-dj-eventos"],
    },
    {
        "slug": "ganancias-peluqueria-domicilio",
        "titulo": "Cuánto gana una peluquera a domicilio",
        "titulo_seo": "Calculadora de ganancias de peluquería a domicilio según los servicios, los precios y los desplazamientos",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto gana al mes una peluquera a domicilio según los servicios al día, el precio medio, el material, los kilómetros y los gastos fijos.",
        "palabras": ["cuanto gana una peluquera a domicilio", "peluqueria a domicilio rentable", "ganancias peluquera autonoma", "precio peluquera a domicilio", "peluqueria a domicilio ingresos", "cuanto cobrar peluqueria a domicilio"],
        "intro": "Pon cuántos servicios haces al día, el precio medio que cobras, los días que trabajas al mes y lo que gastas en material, coche y gastos fijos (cuota de autónomo, seguro, móvil). Se calcula lo que te queda al mes y por hora real, contando el tiempo de conducir.",
        "campos": [
            {"id": "s", "etiqueta": "Servicios al día", "valor": 6, "paso": "any", "min": 0},
            {"id": "p", "etiqueta": "Precio medio por servicio", "valor": 25, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "m", "etiqueta": "Minutos de media por servicio", "valor": 45, "paso": "any", "min": 1, "unidad": "minutos"},
            {"id": "d", "etiqueta": "Días de trabajo al mes", "valor": 20, "paso": "any", "min": 1, "max": 31},
            {"id": "mat", "etiqueta": "Material por servicio (tintes, champú, toallas)", "valor": 3, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "km", "etiqueta": "Kilómetros al día", "valor": 50, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "ck", "etiqueta": "Coste del coche por kilómetro", "valor": 0.25, "paso": "any", "min": 0, "unidad": "€/km"},
            {"id": "con", "etiqueta": "Horas conduciendo al día", "valor": 1.5, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "g", "etiqueta": "Gastos fijos al mes (cuota, seguro, móvil)", "valor": 400, "paso": "any", "min": 0, "unidad": "€"},
        ],
        "calculo": r"""
var s = +v.s, p = +v.p, m = +v.m, d = +v.d, mat = +v.mat, km = +v.km, ck = +v.ck, con = +v.con, g = +v.g;
if (!(s > 0 && m > 0 && d > 0 && d <= 31)) return "Pon los servicios al día, los minutos por servicio y los días al mes (hasta 31).";
if (!(p >= 0 && mat >= 0 && km >= 0 && ck >= 0 && con >= 0 && g >= 0)) return "Los precios y los gastos no pueden ser negativos.";
var ing = s * p * d, mt = s * mat * d, coche = km * ck * d, neto = ing - mt - coche - g, hdia = s * m / 60 + con, horas = hdia * d;
return [["Te queda al mes", neto, "eur"], ["Ingresos al mes", ing, "eur"], ["Material al mes", mt, "eur"], ["Coche al mes", coche, "eur"],
        ["Gastos fijos al mes", g, "eur"], ["Te queda por servicio", neto / (s * d), "eur"], ["Horas de trabajo al día", hdia, "num"],
        ["Ganancia por hora real", neto / horas, "eur"], ["Te queda al año (11 meses)", neto * 11, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los ingresos del mes son los servicios al día por el precio medio y por los días que trabajas. Se restan el material de cada servicio, el coche (los kilómetros por lo que te cuesta cada kilómetro, con combustible, seguro y mantenimiento) y los gastos fijos del mes. La ganancia por hora real reparte lo que te queda entre las horas con clientas y las horas conduciendo, que también son trabajo.</p>
<code class="formula">ingresos = servicios × precio × días<br>te queda = ingresos − servicios × material × días − km × coste por km × días − gastos fijos<br>por hora real = te queda ÷ ((servicios × minutos ÷ 60 + horas conduciendo) × días)</code>
<h2>Ejemplo</h2>
<p>Con 6 servicios al día a 25 € durante 20 días ingresas 3.000 € al mes. El material suma 360 €, el coche (50 km a 0,25 €) 250 € y los gastos fijos 400 €: <strong>te quedan 1.990 € al mes</strong>. Con 45 minutos por servicio y hora y media conduciendo trabajas 6 horas al día, así que ganas unos <strong>16,58 € por hora real</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo que más mejora el resultado es agrupar las clientas por zonas para conducir menos y subir el precio medio con servicios de más valor, como color o mechas. El resultado es antes del IRPF. El año se calcula con 11 meses para dejar uno de vacaciones. Pon en los gastos fijos tu cuota de autónomo real, que depende de tus ingresos.</p>
""",
        "faq": [
            ("¿Es rentable la peluquería a domicilio?", "Puede serlo porque no pagas local, pero el tiempo de conducir y el coche se comen parte de la ganancia. Haz la cuenta con tus datos reales y compara la ganancia por hora con lo que cobrarías en un salón."),
            ("¿Cuánto cobrar más a domicilio que en el salón?", "Lo habitual es cobrar algo más, o un suplemento por desplazamiento, para cubrir el coche y el tiempo de viaje. Esta calculadora te dice cuánto te cuesta cada servicio con esos gastos incluidos."),
            ("¿Qué material necesito?", "Tijeras, peines, secador, plancha, capas, toallas, un pulverizador y, si haces color, tintes, oxidantes y cuencos. Muchas peluqueras llevan también un lavacabezas portátil."),
        ],
        "relacionadas": ["ganancias-limpieza-domicilio", "cuota-autonomo", "sueldo-por-hora", "consumo-combustible"],
    },
    {
        "slug": "tarifa-mudanza-furgoneta",
        "titulo": "Cuánto cobrar por una mudanza con furgoneta",
        "titulo_seo": "Calculadora de precio de una pequeña mudanza con furgoneta según las horas, los ayudantes y los kilómetros",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobrar por una pequeña mudanza o un porte con furgoneta según las horas, los ayudantes, los kilómetros, el combustible y el margen.",
        "palabras": ["cuanto cobrar por una mudanza", "precio mudanza furgoneta", "precio porte furgoneta", "tarifa mudanza pequeña", "presupuesto mudanza con furgoneta", "cuanto cobrar por un porte"],
        "intro": "Pon las horas que durará la mudanza, cuántos ayudantes llevas y lo que cobra cada uno, los kilómetros y los gastos de la furgoneta. Se suma un margen para imprevistos y para que el negocio gane algo más que las horas.",
        "campos": [
            {"id": "h", "etiqueta": "Horas de la mudanza (carga, viaje y descarga)", "valor": 4, "paso": "any", "min": 0.5, "unidad": "horas"},
            {"id": "t", "etiqueta": "Lo que quieres ganar por hora", "valor": 25, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "a", "etiqueta": "Ayudantes", "valor": 1, "paso": 1, "min": 0},
            {"id": "ta", "etiqueta": "Lo que pagas a cada ayudante por hora", "valor": 15, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "km", "etiqueta": "Kilómetros en total", "valor": 40, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "cons", "etiqueta": "Consumo de la furgoneta", "valor": 10, "paso": "any", "min": 0, "unidad": "l/100 km"},
            {"id": "pc", "etiqueta": "Precio del combustible", "valor": 1.5, "paso": "any", "min": 0, "unidad": "€/l"},
            {"id": "dk", "etiqueta": "Desgaste de la furgoneta por kilómetro (neumáticos, mantenimiento)", "valor": 0.1, "paso": "any", "min": 0, "unidad": "€/km"},
            {"id": "alq", "etiqueta": "Alquiler de la furgoneta (0 si es tuya)", "valor": 0, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "otros", "etiqueta": "Peajes, aparcamiento y material (mantas, cinta)", "valor": 10, "paso": "any", "min": 0, "unidad": "€"},
            {"id": "mg", "etiqueta": "Margen para imprevistos y beneficio", "valor": 15, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var h = +v.h, t = +v.t, a = Math.round(v.a), ta = +v.ta, km = +v.km, cons = +v.cons, pc = +v.pc, dk = +v.dk, alq = +v.alq, otros = +v.otros, mg = +v.mg;
if (!(h > 0 && a >= 0)) return "Pon las horas de la mudanza y los ayudantes.";
if (!(t >= 0 && ta >= 0 && km >= 0 && cons >= 0 && pc >= 0 && dk >= 0 && alq >= 0 && otros >= 0 && mg >= 0)) return "Las horas, los precios y los gastos no pueden ser negativos.";
var tuyo = h * t, ayud = a * h * ta, comb = km * cons / 100 * pc, desg = km * dk, coste = tuyo + ayud + comb + desg + alq + otros, precio = coste * (1 + mg / 100);
return [["Precio de la mudanza", precio, "eur"], ["Tu tiempo", tuyo, "eur"], ["Ayudantes", ayud, "eur"], ["Combustible", comb, "eur"],
        ["Desgaste de la furgoneta", desg, "eur"], ["Alquiler, peajes y material", alq + otros, "eur"], ["Coste antes del margen", coste, "eur"],
        ["Margen", precio - coste, "eur"], ["Precio por hora de mudanza", precio / h, "eur"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman tus horas a la tarifa que quieres ganar, las horas de cada ayudante a lo que le pagas, el combustible (kilómetros por el consumo y por el precio del litro), el desgaste de la furgoneta por kilómetro, el alquiler si no es tuya y los gastos sueltos como peajes, aparcamiento, mantas o cinta. Sobre ese coste se aplica un margen para cubrir imprevistos, como un ascensor estropeado o un mueble que hay que desmontar.</p>
<code class="formula">coste = horas × tarifa + ayudantes × horas × pago por hora + km × consumo ÷ 100 × precio del litro + km × desgaste + alquiler + otros<br>precio = coste × (1 + margen ÷ 100)</code>
<h2>Ejemplo</h2>
<p>Una mudanza de 4 horas a 25 € la hora (100 €) con un ayudante a 15 € (60 €) y 40 km con una furgoneta que gasta 10 l a 1,50 € (6 €), con 4 € de desgaste y 10 € de peajes y material, cuesta 180 €. Con un 15 % de margen, el precio es <strong>207 €</strong>, unos <strong>51,75 € por hora</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Pregunta siempre si hay ascensor, en qué piso es y si hay que desmontar muebles: es lo que más alarga una mudanza. Muchos transportistas cobran un mínimo de horas o un suplemento por pisos sin ascensor. El resultado es antes de impuestos. Para transportar mercancías de otros a cambio de dinero de forma habitual hay que estar dado de alta como autónomo o empresa, y según el peso de la furgoneta puede hacer falta una autorización de transporte: consúltalo en tu comunidad antes de empezar.</p>
""",
        "faq": [
            ("¿Cuánto se tarda en hacer una mudanza pequeña?", "Un estudio o un piso pequeño con pocas cajas se suele mover en 3 a 5 horas con una furgoneta y dos personas, si hay ascensor y la distancia es corta."),
            ("¿Cuántos metros cúbicos caben en una furgoneta?", "Una furgoneta mediana tiene unos 8 a 12 m³ de carga, suficiente para un estudio o un piso de una habitación. Puedes calcular el volumen de tus muebles con la calculadora de metros cúbicos de mudanza."),
            ("¿Conviene cobrar por horas o un precio cerrado?", "Por horas no pierdes si la mudanza se complica. Un precio cerrado es más fácil de vender, pero haz bien la estimación y añade margen para imprevistos."),
        ],
        "relacionadas": ["metros-cubicos-mudanza", "consumo-combustible", "tarifa-freelance", "sueldo-por-hora"],
    },
]

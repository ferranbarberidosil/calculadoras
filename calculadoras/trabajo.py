CALCULADORAS = [
    {
        "slug": "sueldo-por-hora",
        "titulo": "Calculadora de sueldo por hora",
        "categoria": "trabajo-y-sueldo",
        "descripcion": "Calcula cuánto cobras por hora a partir de tu sueldo anual bruto, tus horas semanales y las semanas que trabajas al año.",
        "palabras": ["precio hora", "salario hora", "cuanto gano por hora"],
        "intro": "Convierte tu sueldo anual en lo que realmente ganas por cada hora de trabajo.",
        "campos": [
            {"id": "anual", "etiqueta": "Sueldo bruto anual", "valor": 24000, "unidad": "€", "min": 0, "paso": 500},
            {"id": "horas", "etiqueta": "Horas a la semana", "valor": 40, "unidad": "h", "min": 1, "paso": 0.5},
            {"id": "semanas", "etiqueta": "Semanas trabajadas al año", "valor": 46, "unidad": "semanas", "min": 1, "max": 52, "paso": 1, "ayuda": "52 menos vacaciones y festivos. Con 30 días de vacaciones y 14 festivos salen unas 46."},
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
""",
        "faq": [
            ("¿Es bruto o neto?", "Bruto. Para el neto, introduce tu sueldo neto anual en lugar del bruto."),
            ("¿Sirve para autónomos?", "Sí: pon tus ingresos anuales y las horas que facturas o trabajas."),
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
]

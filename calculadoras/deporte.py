CALCULADORAS = [
    {
        "slug": "una-repeticion-maxima",
        "titulo": "Calculadora de 1RM (repetición máxima) en press de banca, sentadilla o peso muerto",
        "titulo_seo": "Calculadora de 1RM: tu repetición máxima con Epley, Brzycki y Lombardi",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Estima tu repetición máxima (1RM) a partir del peso que levantas y las repeticiones que haces, con las fórmulas de Epley, Brzycki y Lombardi.",
        "palabras": ["calculadora 1rm", "repeticion maxima", "1rm press banca", "1rm sentadilla", "formula epley", "formula brzycki", "rm peso muerto"],
        "intro": "Pon el peso con el que hiciste una serie hasta el fallo (o casi) y cuántas repeticiones completaste. Funciona mejor con series de 2 a 10 repeticiones.",
        "campos": [
            {"id": "kg", "etiqueta": "Peso levantado", "valor": 80, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "r", "etiqueta": "Repeticiones completadas", "valor": 6, "paso": 1, "min": 1, "max": 20},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Pon el peso que levantaste.";
var r = Math.round(v.r);
if (r < 1 || r > 20) return "Pon entre 1 y 20 repeticiones. Con más de 12 la estimación es poco fiable.";
if (r === 1) return [["1RM estimado (kg)", v.kg, "num"], ["Nota", "Con una sola repetición, tu 1RM es el peso levantado.", "texto"]];
var ep = v.kg * (1 + r / 30), br = r < 37 ? v.kg * 36 / (37 - r) : NaN, lo = v.kg * Math.pow(r, 0.1);
var media = (ep + br + lo) / 3;
var res = [["1RM estimado (media de las tres fórmulas, kg)", media, "num"],
           ["Fórmula de Epley (kg)", ep, "num"], ["Fórmula de Brzycki (kg)", br, "num"], ["Fórmula de Lombardi (kg)", lo, "num"],
           ["Peso levantado sobre el 1RM", v.kg / media * 100, "pct"]];
if (r > 12) res.push(["Aviso", "Con más de 12 repeticiones las fórmulas pierden precisión.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Qué es el 1RM</h2>
<p>La repetición máxima (1RM) es el mayor peso que puedes levantar una sola vez con buena técnica en un ejercicio. Probarlo directamente es exigente y tiene riesgo, por eso se estima a partir de una serie con más repeticiones.</p>
<h2>Las fórmulas</h2>
<code class="formula">Epley: 1RM = peso · (1 + reps / 30)<br>Brzycki: 1RM = peso · 36 / (37 − reps)<br>Lombardi: 1RM = peso · reps<sup>0,10</sup></code>
<h2>Ejemplo</h2>
<p>80 kg en press de banca durante 6 repeticiones: Epley da 80 · 1,2 = 96 kg; Brzycki, 80 · 36 / 31 = 92,9 kg; Lombardi, 80 · 6<sup>0,1</sup> = 95,7 kg. La media es <strong>94,9 kg</strong>.</p>
<p>Las fórmulas coinciden bastante entre 3 y 8 repeticiones; con más repeticiones dependen mucho de tu resistencia y se separan. Úsalas como orientación para planificar las cargas, no como una marca exacta.</p>
""",
        "faq": [
            ("¿Qué fórmula es la mejor?", "Ninguna es perfecta para todo el mundo. Epley y Brzycki son las más usadas y dan resultados parecidos con pocas repeticiones; la media de varias suele ser una buena referencia."),
            ("¿Tengo que llegar al fallo?", "Para que la estimación sea buena, la serie tiene que ser exigente: hasta el fallo técnico o dejando como mucho una repetición en reserva."),
            ("¿Sirve para cualquier ejercicio?", "Funciona mejor en ejercicios básicos con barra, como la sentadilla, el press de banca o el peso muerto. En ejercicios con máquinas o aislados es menos fiable."),
        ],
        "relacionadas": ["porcentajes-1rm", "calorias-quemadas", "grasa-corporal"],
    },
    {
        "slug": "porcentajes-1rm",
        "titulo": "Tabla de pesos según los porcentajes de tu 1RM",
        "titulo_seo": "Porcentajes del 1RM: tabla de kilos del 50 % al 100 %",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Escribe tu 1RM y obtén los kilos que corresponden a cada porcentaje, del 50 % al 100 %, con las repeticiones aproximadas que puedes hacer con cada uno.",
        "palabras": ["porcentajes 1rm", "tabla 1rm", "porcentaje repeticion maxima", "70 por ciento 1rm", "cargas entrenamiento fuerza", "kilos por porcentaje"],
        "intro": "Pon tu repetición máxima y el redondeo que te permiten tus discos. Verás cuánto peso poner para cada porcentaje.",
        "campos": [
            {"id": "rm", "etiqueta": "Tu 1RM", "valor": 100, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "red", "etiqueta": "Redondear a", "tipo": "opciones", "valor": "2.5",
             "opciones": [("0", "Sin redondear"), ("1", "1 kg"), ("2.5", "2,5 kg"), ("5", "5 kg")]},
        ],
        "calculo": r"""
if (!(v.rm > 0)) return "Pon tu 1RM en kilos.";
var red = Number(v.red), res = [];
for (var p = 100; p >= 50; p -= 5) {
  var kg = v.rm * p / 100;
  if (red > 0) kg = Math.round(kg / red) * red;
  var reps = Math.max(1, Math.round(30 * (100 / p - 1)));
  var et = p + " % del 1RM (" + (p === 100 ? "1 repetición" : "unas " + reps + " repeticiones") + ", kg)";
  res.push([et, kg, "num"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada carga es un porcentaje de tu repetición máxima. Las repeticiones aproximadas salen de despejar la fórmula de Epley:</p>
<code class="formula">kilos = 1RM · porcentaje / 100 &nbsp;&nbsp; repeticiones ≈ 30 · (100 / porcentaje − 1)</code>
<h2>Ejemplo</h2>
<p>Con un 1RM de 100 kg, el 75 % son <strong>75 kg</strong>, con los que podrías hacer unas 10 repeticiones hasta el fallo. El 85 % son 85 kg, para unas 5 repeticiones.</p>
<h2>Para qué sirve cada zona</h2>
<ul>
<li><strong>85-100 %:</strong> fuerza máxima, de 1 a 5 repeticiones, con descansos largos.</li>
<li><strong>65-85 %:</strong> hipertrofia y fuerza, de 6 a 12 repeticiones.</li>
<li><strong>50-65 %:</strong> técnica, velocidad y resistencia muscular, con 12 repeticiones o más.</li>
</ul>
<p>Las repeticiones son una media: depende de cada persona y de cada ejercicio. Si el peso te resulta mucho más fácil o difícil, ajusta tu 1RM.</p>
""",
        "faq": [
            ("¿No sé mi 1RM, qué hago?", "Estímalo con la calculadora de repetición máxima a partir de una serie de 3 a 8 repeticiones hasta casi el fallo."),
            ("¿Cada cuánto actualizo el 1RM?", "Cada 4-8 semanas, o al acabar un bloque de entrenamiento. Si las series se vuelven fáciles antes, súbelo."),
            ("¿Por qué redondear?", "Porque en el gimnasio solo puedes cargar lo que permiten tus discos. Con discos de 1,25 kg por lado, el salto mínimo de la barra es de 2,5 kg."),
        ],
        "relacionadas": ["una-repeticion-maxima", "porcentaje", "calorias-quemadas"],
    },
    {
        "slug": "prediccion-tiempo-maraton",
        "titulo": "Calculadora de predicción de tiempo en 10 km, media maratón y maratón",
        "titulo_seo": "Predicción de tiempo en maratón, media y 10 km (fórmula de Riegel)",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Predice tu tiempo y tu ritmo en 5 km, 10 km, media maratón y maratón a partir de una carrera reciente, con la fórmula de Riegel.",
        "palabras": ["prediccion tiempo maraton", "calculadora riegel", "tiempo media maraton", "predecir tiempo 10 km", "cuanto tardare en la maraton", "equivalencia tiempos carrera"],
        "intro": "Pon la distancia y el tiempo de una carrera reciente en la que fuiste a tope. Cuanto más parecida a la distancia objetivo, más fiable es la predicción.",
        "campos": [
            {"id": "dist", "etiqueta": "Distancia de tu carrera", "tipo": "opciones", "valor": "10",
             "opciones": [("5", "5 km"), ("10", "10 km"), ("21.0975", "Media maratón (21,1 km)"), ("42.195", "Maratón (42,2 km)"), ("otra", "Otra distancia")]},
            {"id": "km", "etiqueta": "Distancia", "valor": 15, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"dist": {"5": None, "10": None, "21.0975": None, "42.195": None, "otra": "Distancia de tu carrera"}}},
            {"id": "h", "etiqueta": "Horas", "valor": 0, "paso": 1, "min": 0, "unidad": "h"},
            {"id": "m", "etiqueta": "Minutos", "valor": 50, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s", "etiqueta": "Segundos", "valor": 0, "paso": 1, "min": 0, "unidad": "s"},
        ],
        "calculo": r"""
var d1 = v.dist === "otra" ? v.km : Number(v.dist), t1 = v.h * 3600 + v.m * 60 + v.s;
if (!(d1 > 0) || !(t1 > 0)) return "Pon la distancia y el tiempo de tu carrera.";
var hms = function (t) { t = Math.round(t); var h = Math.floor(t / 3600), m = Math.floor(t % 3600 / 60), s = t % 60;
  return (h ? h + ":" + (m < 10 ? "0" : "") : "") + m + ":" + (s < 10 ? "0" : "") + s; };
var dist = [["Maratón", 42.195], ["Media maratón", 21.0975], ["10 km", 10], ["5 km", 5]], res = [];
for (var i = 0; i < dist.length; i++) {
  var t2 = t1 * Math.pow(dist[i][1] / d1, 1.06);
  res.push([dist[i][0] + ": tiempo", hms(t2), "texto"]);
  res.push([dist[i][0] + ": ritmo por km", hms(t2 / dist[i][1]) + " min/km", "texto"]);
}
res.push(["Tu ritmo en la carrera", hms(t1 / d1) + " min/km", "texto"]);
return res;
""",
        "explicacion": """
<h2>La fórmula de Riegel</h2>
<p>El ingeniero Peter Riegel publicó en 1977 una fórmula que relaciona los tiempos en distancias distintas. El exponente 1,06 refleja que al alargar la distancia el ritmo baja un poco:</p>
<code class="formula">tiempo 2 = tiempo 1 · (distancia 2 / distancia 1)<sup>1,06</sup></code>
<h2>Ejemplo</h2>
<p>Si corres 10 km en 50:00, la predicción para la media maratón es 50 · (21,0975 / 10)<sup>1,06</sup> = 110,3 minutos, es decir, <strong>1:50:19</strong> (5:14 min/km). Para la maratón da 3:50:01.</p>
<h2>Cómo interpretarla</h2>
<p>La predicción supone que has entrenado específicamente para la distancia objetivo. En la maratón, muchos corredores populares van más lentos de lo que dice la fórmula, sobre todo si no han hecho tiradas largas suficientes. Tómala como el mejor tiempo posible con un buen entrenamiento y un día bueno.</p>
""",
        "faq": [
            ("¿Qué carrera uso de referencia?", "Una reciente (de los últimos dos meses) en la que fuiste a tope, con un recorrido llano. Una media maratón predice mejor la maratón que un 5 km."),
            ("¿Por qué no me sale el tiempo previsto en la maratón?", "Porque la maratón depende mucho del volumen de entrenamiento, la alimentación y el calor. Si entrenas menos de 50-60 km a la semana, suma un margen de varios minutos."),
            ("¿Sirve para trail o montaña?", "No: el desnivel y el terreno cambian mucho los tiempos. La fórmula es para carreras en asfalto o pista."),
        ],
        "relacionadas": ["ritmo-carrera", "velocidad-a-ritmo", "vo2max-cooper"],
    },
    {
        "slug": "vo2max-cooper",
        "titulo": "Calculadora de VO2 máx. con el test de Cooper",
        "titulo_seo": "VO2 máx. con el test de Cooper: metros en 12 minutos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu consumo máximo de oxígeno (VO2 máx.) a partir de los metros que recorres corriendo en 12 minutos en el test de Cooper.",
        "palabras": ["test de cooper", "vo2max", "vo2 max cooper", "consumo maximo oxigeno", "calcular vo2max", "12 minutos corriendo"],
        "intro": "Corre lo más lejos que puedas durante 12 minutos, mejor en una pista de atletismo, y pon los metros que recorriste.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia recorrida en 12 minutos", "valor": 2400, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
if (!(v.d > 0)) return "Pon los metros que recorriste en 12 minutos.";
var vo2 = (v.d - 504.9) / 44.73;
if (vo2 <= 0) return "Con esa distancia la fórmula no da un valor válido: el test está pensado para recorrer más de 1000 metros.";
var vel = v.d / 1000 / 0.2;
var p = 720 / (v.d / 1000), m = Math.floor(p / 60), s = Math.round(p % 60);
if (s === 60) { m++; s = 0; }
return [["VO2 máx. estimado (ml/kg/min)", vo2, "num"],
        ["Equivalente en MET", vo2 / 3.5, "num"],
        ["Velocidad media (km/h)", vel, "num"],
        ["Ritmo medio", m + ":" + (s < 10 ? "0" : "") + s + " min/km", "texto"],
        ["Vueltas a una pista de 400 m", v.d / 400, "num"]];
""",
        "explicacion": """
<h2>El test de Cooper</h2>
<p>Lo diseñó el médico Kenneth Cooper en 1968: se corre durante 12 minutos a la máxima intensidad que puedas mantener y se mide la distancia. Con ella se estima el VO2 máx., la cantidad máxima de oxígeno que tu cuerpo puede usar por minuto y por kilo de peso:</p>
<code class="formula">VO2 máx. (ml/kg/min) = (metros − 504,9) / 44,73</code>
<h2>Ejemplo</h2>
<p>Si recorres 2400 m: (2400 − 504,9) / 44,73 = <strong>42,4 ml/kg/min</strong>. Has corrido a 12 km/h, a un ritmo de 5:00 min/km.</p>
<h2>Cómo interpretarlo</h2>
<p>El VO2 máx. baja con la edad y suele ser algo menor en las mujeres, así que conviene compararlo con tablas de tu edad y sexo. Como orientación, en adultos jóvenes poco entrenados suele estar entre 35 y 45, en corredores aficionados entrenados entre 50 y 60, y en atletas de fondo de élite supera los 70. Lo más útil es repetir el test cada pocos meses y ver cómo mejoras.</p>
""",
        "faq": [
            ("¿Cómo hago bien el test?", "Calienta 10-15 minutos, corre en una superficie llana y medible (una pista es ideal) e intenta mantener un ritmo constante y exigente. Al pitar los 12 minutos, para y mide la distancia."),
            ("¿Es preciso?", "Es una estimación: suele acercarse bastante a la medida de laboratorio en personas acostumbradas a correr, pero falla más si no sabes dosificar el esfuerzo."),
            ("¿Es seguro?", "Es un esfuerzo máximo. Si no haces ejercicio habitualmente, tienes más de 40 años o algún problema de salud, consulta antes con tu médico."),
        ],
        "relacionadas": ["prediccion-tiempo-maraton", "ritmo-carrera", "zonas-frecuencia-cardiaca"],
    },
    {
        "slug": "ftp-zonas-potencia",
        "titulo": "Calculadora de zonas de potencia en ciclismo según el FTP",
        "titulo_seo": "Zonas de potencia de ciclismo por FTP (modelo de Coggan) y vatios por kilo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tus 7 zonas de entrenamiento en vatios según tu FTP (modelo de Coggan) y tus vatios por kilo. También desde un test de 20 minutos.",
        "palabras": ["zonas de potencia", "ftp ciclismo", "zonas coggan", "calcular ftp", "test 20 minutos ftp", "vatios por kilo", "zonas entrenamiento bici"],
        "intro": "Pon tu FTP en vatios o la potencia media de un test de 20 minutos a tope. Si añades tu peso, verás también los vatios por kilo.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué dato tienes", "tipo": "opciones", "valor": "ftp",
             "opciones": [("ftp", "Mi FTP"), ("t20", "La potencia media de un test de 20 minutos")]},
            {"id": "w", "etiqueta": "Potencia", "valor": 250, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"modo": {"ftp": "FTP", "t20": "Potencia media en 20 minutos"}}},
            {"id": "kg", "etiqueta": "Tu peso (opcional)", "valor": 72, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.w > 0)) return "Pon la potencia en vatios.";
var ftp = v.modo === "t20" ? v.w * 0.95 : v.w, r = function (x) { return Math.round(ftp * x); };
var res = [["FTP (W)", ftp, "int"]];
if (v.kg > 0) res.push(["Vatios por kilo (W/kg)", ftp / v.kg, "num"]);
res.push(["Z1 Recuperación activa (hasta el 55 %)", "hasta " + r(0.55) + " W", "texto"],
         ["Z2 Resistencia (56-75 %)", r(0.56) + " – " + r(0.75) + " W", "texto"],
         ["Z3 Tempo (76-90 %)", r(0.76) + " – " + r(0.90) + " W", "texto"],
         ["Z4 Umbral (91-105 %)", r(0.91) + " – " + r(1.05) + " W", "texto"],
         ["Z5 VO2 máx. (106-120 %)", r(1.06) + " – " + r(1.20) + " W", "texto"],
         ["Z6 Capacidad anaeróbica (121-150 %)", r(1.21) + " – " + r(1.50) + " W", "texto"],
         ["Z7 Neuromuscular (más del 150 %)", "más de " + r(1.50) + " W", "texto"]);
return res;
""",
        "explicacion": """
<h2>Qué es el FTP</h2>
<p>El FTP (umbral de potencia funcional) es la potencia más alta que puedes mantener durante aproximadamente una hora. Se suele estimar con un test de 20 minutos a tope, restando un 5 %:</p>
<code class="formula">FTP ≈ potencia media en 20 minutos · 0,95</code>
<h2>Las zonas de Coggan</h2>
<p>El modelo de Andrew Coggan divide el entrenamiento en 7 zonas según el porcentaje del FTP: recuperación (hasta el 55 %), resistencia (56-75 %), tempo (76-90 %), umbral (91-105 %), VO2 máx. (106-120 %), capacidad anaeróbica (121-150 %) y neuromuscular (sprints de pocos segundos, por encima del 150 %).</p>
<h2>Ejemplo</h2>
<p>Con un FTP de 250 W, la zona 2 va de 140 a 188 W y la zona 4, de 228 a 263 W. Si pesas 72 kg, tienes 250 / 72 = <strong>3,47 W/kg</strong>.</p>
<p>Los vatios por kilo son lo que más cuenta al subir puertos: como orientación, un cicloturista que empieza ronda los 2 W/kg, un aficionado bien entrenado los 3-4 W/kg y un profesional supera los 5,5 W/kg.</p>
""",
        "faq": [
            ("¿Cómo hago el test de 20 minutos?", "Tras un buen calentamiento con algún esfuerzo corto, pedalea 20 minutos al máximo que puedas mantener de forma constante, en rodillo o en una subida larga y regular, con un potenciómetro."),
            ("¿Cada cuánto repito el test?", "Cada 6-8 semanas, o cuando notes que las zonas se te quedan cortas o largas."),
            ("¿Las zonas de pulso y de potencia coinciden?", "No del todo. El pulso tarda en subir y varía con el calor, el cansancio o la cafeína; la potencia es inmediata. Por eso los intervalos cortos se controlan mejor con vatios."),
        ],
        "relacionadas": ["zonas-frecuencia-cardiaca", "vo2max-cooper", "calorias-quemadas"],
    },
    {
        "slug": "vatios-por-kilo",
        "titulo": "Calculadora de vatios por kilo en ciclismo",
        "titulo_seo": "Vatios por kilo (W/kg): calcula tu relación potencia-peso en bici",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tus vatios por kilo a partir de tu potencia (FTP) y tu peso, qué nivel orientativo supone y cuánta potencia o peso necesitas para un objetivo.",
        "palabras": ["vatios por kilo", "w/kg ciclismo", "relacion potencia peso", "ftp por kilo", "calcular vatios kilo", "nivel ciclista vatios"],
        "intro": "Pon tu potencia umbral (FTP, la que aguantas cerca de una hora) o la de otro esfuerzo, tu peso y, si quieres, un objetivo de vatios por kilo.",
        "campos": [
            {"id": "w", "etiqueta": "Potencia (FTP)", "valor": 230, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "kg", "etiqueta": "Tu peso", "valor": 72, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "bici", "etiqueta": "Peso de la bici y el equipo", "valor": 9, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "obj", "etiqueta": "Objetivo de vatios por kilo (opcional)", "valor": 3.5, "paso": "any", "min": 0, "unidad": "W/kg"},
        ],
        "calculo": r"""
if (!(v.w > 0) || !(v.kg > 0)) return "Pon tu potencia y tu peso.";
var wk = v.w / v.kg, niv;
if (wk < 2) niv = "Principiante o poco entrenado";
else if (wk < 3) niv = "Aficionado";
else if (wk < 4) niv = "Aficionado bien entrenado";
else if (wk < 5) niv = "Competidor amateur de buen nivel";
else if (wk < 6) niv = "Élite o profesional";
else niv = "Nivel de los mejores profesionales";
var res = [["Vatios por kilo (W/kg)", wk, "num"],
           ["Nivel orientativo (FTP en hombres)", niv, "texto"],
           ["Vatios por kilo contando la bici y el equipo", v.w / (v.kg + (v.bici || 0)), "num"]];
if (v.obj > 0) {
  res.push(["Potencia que necesitas para el objetivo con tu peso (W)", v.obj * v.kg, "num"]);
  res.push(["Peso con el que llegarías al objetivo con tu potencia (kg)", v.w / v.obj, "num"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">W/kg = potencia (W) / peso del ciclista (kg)</code>
<p>En las subidas, lo que más cuenta es cuánta potencia mueves por cada kilo, porque casi todo el esfuerzo va a vencer la gravedad. En llano importa más la potencia absoluta y la aerodinámica.</p>
<h2>Ejemplo</h2>
<p>Con un FTP de 230 W y 72 kg tienes <strong>3,19 W/kg</strong>. Para llegar a 3,5 W/kg necesitarías 252 W con el mismo peso, o pesar 65,7 kg con la misma potencia.</p>
<h2>Cómo interpretar el nivel</h2>
<p>Los niveles son orientativos y para el FTP de hombres: por debajo de 2 W/kg, principiante; de 2 a 3, aficionado; de 3 a 4, aficionado bien entrenado; de 4 a 5, competidor amateur de buen nivel; a partir de 5, élite y profesionales, y los mejores escaladores del mundo superan los 6 W/kg. En mujeres, a igual nivel, los valores suelen ser algo más bajos. La edad y los años de entrenamiento también cuentan: compárate sobre todo contigo mismo.</p>
<p>Bajar de peso solo mejora los vatios por kilo si no pierdes potencia: perder músculo o comer poco puede hacer que rindas menos.</p>
""",
        "faq": [
            ("¿Qué es el FTP?", "La potencia umbral funcional: los vatios más altos que puedes mantener durante cerca de una hora. Se suele estimar con un test de 20 minutos, tomando el 95 % de su potencia media."),
            ("¿Se cuenta el peso de la bici?", "Los vatios por kilo se dan con el peso del ciclista. La bici y el equipo también hay que subirlos, así que la calculadora te da los dos valores."),
            ("¿Cuántos W/kg tiene un ciclista profesional?", "Los profesionales tienen un FTP de unos 5 a 6,5 W/kg; en subidas de 20 minutos, los mejores superan los 6 W/kg."),
        ],
        "relacionadas": ["ftp-zonas-potencia", "vo2max-cooper", "velocidad-media"],
    },
    {
        "slug": "ritmo-natacion",
        "titulo": "Calculadora de ritmo de natación por 100 metros",
        "titulo_seo": "Ritmo de natación por 100 m y velocidad crítica de nado (CSS)",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu ritmo de natación por cada 100 metros y tu velocidad, o tu velocidad crítica de nado (CSS) con los tiempos de 400 y 200 metros.",
        "palabras": ["ritmo natacion 100 metros", "calcular ritmo nadando", "css natacion", "velocidad critica de nado", "tiempo por 100 natacion", "ritmo piscina"],
        "intro": "Elige qué quieres calcular. Para tu ritmo, pon la distancia y el tiempo. Para la CSS, nada 400 m y, tras descansar, 200 m, los dos a tope, y pon los dos tiempos.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "ritmo",
             "opciones": [("ritmo", "Ritmo de un tiempo y una distancia"), ("css", "Velocidad crítica (test de 400 y 200 m)")]},
            {"id": "d", "etiqueta": "Distancia nadada", "valor": 1500, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"modo": {"ritmo": "Distancia nadada", "css": None}}},
            {"id": "m1", "etiqueta": "Minutos", "valor": 30, "paso": 1, "min": 0, "unidad": "min",
             "segun": {"modo": {"ritmo": "Minutos", "css": "Minutos en los 400 m"}}},
            {"id": "s1", "etiqueta": "Segundos", "valor": 0, "paso": "any", "min": 0, "max": 59.99, "unidad": "s",
             "segun": {"modo": {"ritmo": "Segundos", "css": "Segundos en los 400 m"}}},
            {"id": "m2", "etiqueta": "Minutos en los 200 m", "valor": 3, "paso": 1, "min": 0, "unidad": "min",
             "segun": {"modo": {"ritmo": None, "css": "Minutos en los 200 m"}}},
            {"id": "s2", "etiqueta": "Segundos en los 200 m", "valor": 30, "paso": "any", "min": 0, "max": 59.99, "unidad": "s",
             "segun": {"modo": {"ritmo": None, "css": "Segundos en los 200 m"}}},
        ],
        "calculo": r"""
var fmt = function (s) { var r = Math.round(s); return Math.floor(r / 60) + ":" + String(r % 60).padStart(2, "0"); };
var t1 = (v.m1 || 0) * 60 + (v.s1 || 0);
if (v.modo === "ritmo") {
  if (!(v.d > 0) || !(t1 > 0)) return "Pon la distancia y el tiempo.";
  var p = t1 / v.d * 100;
  return [["Ritmo por 100 m (min:s)", fmt(p), "texto"],
          ["Segundos por 100 m", p, "num"],
          ["Velocidad (km/h)", v.d / t1 * 3.6, "num"],
          ["Velocidad (m/s)", v.d / t1, "num"],
          ["Tiempo en 1500 m a ese ritmo (min:s)", fmt(p * 15), "texto"]];
}
var t2 = (v.m2 || 0) * 60 + (v.s2 || 0);
if (!(t1 > 0) || !(t2 > 0)) return "Pon los tiempos de los 400 y los 200 metros.";
if (t1 <= t2) return "El tiempo de los 400 m tiene que ser mayor que el de los 200 m.";
var css = 200 / (t1 - t2), p2 = (t1 - t2) / 2;
return [["Ritmo CSS por 100 m (min:s)", fmt(p2), "texto"],
        ["Segundos por 100 m", p2, "num"],
        ["Velocidad crítica (m/s)", css, "num"],
        ["Ritmo de la prueba de 400 m por 100 m (min:s)", fmt(t1 / 4), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula el ritmo</h2>
<code class="formula">ritmo por 100 m = tiempo (s) / distancia (m) · 100 &nbsp;&nbsp; velocidad (km/h) = distancia (m) / tiempo (s) · 3,6</code>
<p>Si nadas 1500 m en 30 minutos (1800 s), tu ritmo es de 120 s cada 100 m: <strong>2:00 por 100 m</strong>, a 3 km/h.</p>
<h2>La velocidad crítica de nado (CSS)</h2>
<p>La CSS es la velocidad que podrías mantener mucho rato sin acumular fatiga rápida, parecida al umbral en carrera. Se calcula con la diferencia entre un 400 y un 200 a tope:</p>
<code class="formula">CSS (m/s) = 200 / (t₄₀₀ − t₂₀₀) &nbsp;&nbsp; ritmo CSS por 100 m = (t₄₀₀ − t₂₀₀) / 2</code>
<p>Con 7:30 en los 400 m y 3:30 en los 200 m, la diferencia es de 240 s: tu ritmo CSS es de <strong>2:00 por 100 m</strong> (0,83 m/s). Se usa para series: por ejemplo, repeticiones de 100 o 200 m a ritmo CSS con descansos cortos.</p>
<p>Haz el test calentando bien, con el 400 primero y descansando unos minutos antes del 200. Repítelo cada pocas semanas para ver cómo mejoras.</p>
""",
        "faq": [
            ("¿Qué es un buen ritmo de natación?", "Depende mucho de la técnica: un nadador aficionado en crol suele ir a 2:00-2:30 por 100 m en distancias largas; uno entrenado, por debajo de 1:45, y los nadadores de élite de fondo, cerca de 1:00."),
            ("¿Sirve para aguas abiertas?", "Sí, aunque en el mar o el lago suele ir algo más lento por las olas, la orientación y la falta de virajes, y más rápido con traje de neopreno."),
            ("¿Cuenta el descanso entre series?", "Para el ritmo, usa solo el tiempo nadando. Si incluyes los descansos, obtendrás un ritmo medio de la sesión, más lento."),
        ],
        "relacionadas": ["ritmo-carrera", "velocidad-media", "calorias-quemadas"],
    },
    {
        "slug": "desnivel-tiempo-ruta",
        "titulo": "Calculadora de tiempo de una ruta de montaña (método MIDE)",
        "titulo_seo": "Cuánto se tarda en una ruta de senderismo según la distancia y el desnivel",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuánto tardarás en una ruta de senderismo o montaña según los kilómetros, el desnivel de subida y el de bajada, con el método MIDE.",
        "palabras": ["tiempo ruta montaña", "calcular tiempo senderismo", "metodo mide", "cuanto se tarda en una ruta", "desnivel tiempo", "horario ruta montaña"],
        "intro": "Pon la distancia de la ruta, los metros que se suben y los que se bajan en total (los ves en el mapa, la guía o el track). Las velocidades por defecto son las del método MIDE para un excursionista medio con poca carga.",
        "campos": [
            {"id": "km", "etiqueta": "Distancia", "valor": 14, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "sub", "etiqueta": "Desnivel de subida acumulado", "valor": 900, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "baj", "etiqueta": "Desnivel de bajada acumulado", "valor": 900, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "vh", "etiqueta": "Velocidad en llano", "valor": 5, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "vs", "etiqueta": "Velocidad de subida", "valor": 400, "paso": "any", "min": 0, "unidad": "m/h"},
            {"id": "vb", "etiqueta": "Velocidad de bajada", "valor": 600, "paso": "any", "min": 0, "unidad": "m/h"},
            {"id": "par", "etiqueta": "Paradas (comer, descansar, fotos)", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.km > 0)) return "Pon la distancia de la ruta.";
if (!(v.vh > 0) || !(v.vs > 0) || !(v.vb > 0)) return "Pon las tres velocidades.";
var th = v.km / v.vh, tv = (v.sub || 0) / v.vs + (v.baj || 0) / v.vb;
var t = Math.max(th, tv) + Math.min(th, tv) / 2, tt = t + (v.par || 0) / 60;
var hm = function (h) { var m = Math.round(h * 60); return Math.floor(m / 60) + " h " + (m % 60) + " min"; };
return [["Tiempo en marcha", hm(t), "texto"],
        ["Tiempo total con paradas", hm(tt), "texto"],
        ["Tiempo por la distancia", hm(th), "texto"],
        ["Tiempo por el desnivel", hm(tv), "texto"],
        ["Tiempo en marcha (horas)", t, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El MIDE (Método de Información de Excursiones), muy usado en España para valorar rutas, calcula por separado lo que tardarías por la distancia y por el desnivel, con estas velocidades de referencia para un excursionista medio con poca carga: 5 km/h en llano, 400 m de desnivel por hora subiendo y 600 m por hora bajando. Luego se combinan sumando al mayor de los dos tiempos la mitad del menor:</p>
<code class="formula">t. distancia = km / 5 &nbsp;&nbsp; t. desnivel = subida / 400 + bajada / 600 &nbsp;&nbsp; tiempo = mayor + menor / 2</code>
<h2>Ejemplo</h2>
<p>Una ruta de 14 km con 900 m de subida y 900 de bajada: por distancia, 2,8 h; por desnivel, 2,25 + 1,5 = 3,75 h. El tiempo es 3,75 + 2,8 / 2 = 5,15 h, es decir, <strong>5 h 9 min</strong> caminando, sin contar paradas. Con 45 minutos de paradas, casi 6 horas.</p>
<h2>Ajústalo a ti</h2>
<p>Si sueles ir más rápido o más lento que los horarios de las guías, cambia las velocidades. Con mochila pesada, mal tiempo, nieve, terreno muy roto o niños, tarda más. Planifica la ruta para volver con luz de sobra y consulta la previsión meteorológica antes de salir.</p>
""",
        "faq": [
            ("¿Por qué no se suman los dos tiempos?", "Porque mientras subes o bajas también avanzas en distancia. Sumarlos daría un tiempo demasiado largo; el MIDE suma la mitad del menor como compromiso."),
            ("¿Qué es el desnivel acumulado?", "La suma de todos los metros que se suben (o se bajan) en la ruta, no solo la diferencia entre el punto más alto y el más bajo. Una ruta con varias subidas y bajadas acumula más desnivel."),
            ("¿Incluye las paradas?", "No: el MIDE da el tiempo en marcha. Por eso la calculadora te deja sumar el tiempo de paradas aparte."),
        ],
        "relacionadas": ["pendiente-porcentaje-grados", "calorias-quemadas", "velocidad-media", "a-que-hora-salir"],
    },
    {
        "slug": "volumen-entrenamiento",
        "titulo": "Calculadora de volumen de entrenamiento de fuerza",
        "titulo_seo": "Volumen total de un entrenamiento: series × repeticiones × kilos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el volumen total (tonelaje) de tu entrenamiento de fuerza sumando series, repeticiones y kilos, y la intensidad media frente a tu 1RM.",
        "palabras": ["volumen entrenamiento", "tonelaje gimnasio", "series por repeticiones por peso", "calcular volumen entreno", "volumen de carga", "kilos levantados entrenamiento"],
        "intro": "Escribe cada bloque de series como «series x repeticiones x kilos», separados por punto y coma. Si quieres la intensidad media, pon tu 1RM del ejercicio.",
        "campos": [
            {"id": "ser", "etiqueta": "Series (series x repeticiones x kilos)", "tipo": "texto", "valor": "1 x 10 x 40; 4 x 8 x 70; 2 x 12 x 55",
             "ejemplo": "Por ejemplo: 4 x 8 x 70; 2 x 12 x 55 (4 series de 8 con 70 kg; 2 series de 12 con 55 kg)"},
            {"id": "rm", "etiqueta": "Tu 1RM en este ejercicio (opcional)", "valor": 100, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
var partes = String(v.ser || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(Boolean);
if (!partes.length) return "Escribe al menos un bloque, por ejemplo: 4 x 8 x 70.";
var num = function (s) { return Number(s.replace(",", ".")); };
var vol = 0, reps = 0, series = 0;
for (var i = 0; i < partes.length; i++) {
  var m = partes[i].replace(/\s+/g, "").match(/^([\d.,]+)[x×*]([\d.,]+)[x×*]([\d.,]+)(?:kg)?$/i);
  if (!m) return "No entiendo '" + partes[i] + "'. Escríbelo como 'series x repeticiones x kilos', por ejemplo: 4 x 8 x 70.";
  var s = num(m[1]), r = num(m[2]), k = num(m[3]);
  if (!(s > 0) || !(r > 0) || !(k >= 0)) return "Revisa el bloque '" + partes[i] + "'.";
  series += s; reps += s * r; vol += s * r * k;
}
var res = [["Volumen total (kg)", vol, "num"],
           ["Series", series, "num"],
           ["Repeticiones", reps, "num"],
           ["Peso medio por repetición (kg)", vol / reps, "num"]];
if (v.rm > 0) res.push(["Intensidad media (% del 1RM)", vol / reps / v.rm * 100, "pct"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El volumen, o tonelaje, es el total de kilos que has movido:</p>
<code class="formula">volumen = Σ (series · repeticiones · kilos) &nbsp;&nbsp; intensidad media = (volumen / repeticiones) / 1RM</code>
<h2>Ejemplo</h2>
<p>Una serie de calentamiento de 10 con 40 kg, 4 series de 8 con 70 kg y 2 de 12 con 55 kg: 400 + 2240 + 1320 = <strong>3960 kg</strong> en 66 repeticiones, con un peso medio de 60 kg por repetición. Con un 1RM de 100 kg, la intensidad media es del 60 %.</p>
<h2>Para qué sirve</h2>
<p>Comparar el volumen de una semana con otra te ayuda a progresar poco a poco y a no pasarte: subirlo de golpe aumenta la fatiga y el riesgo de lesión. Compara siempre el mismo ejercicio, porque mover 3000 kg en sentadilla no es lo mismo que en curl de bíceps. Muchos entrenadores cuentan también las series efectivas por grupo muscular a la semana, sin contar el calentamiento.</p>
""",
        "faq": [
            ("¿Cuento las series de calentamiento?", "Puedes contarlas para el tonelaje total, pero para seguir tu progreso es más útil compararlas sin ellas, solo con las series de trabajo."),
            ("¿Cómo cuento los ejercicios con el peso corporal?", "Puedes poner tu peso como kilos (o una parte de él) o seguirlos solo por series y repeticiones."),
            ("¿Más volumen es siempre mejor?", "No: hay un punto a partir del cual no ganas más fuerza ni músculo y solo acumulas fatiga. Lo importante es progresar de forma gradual y recuperarte bien."),
        ],
        "relacionadas": ["una-repeticion-maxima", "porcentajes-1rm", "calorias-quemadas"],
    },
    {
        "slug": "indice-masa-libre-grasa",
        "titulo": "Calculadora del FFMI: índice de masa libre de grasa",
        "titulo_seo": "FFMI: calcula tu índice de masa libre de grasa y tu masa magra",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu FFMI (índice de masa libre de grasa), tu masa magra y el FFMI ajustado a la altura a partir de tu peso, tu estatura y tu porcentaje de grasa.",
        "palabras": ["ffmi", "indice de masa libre de grasa", "calculadora ffmi", "masa magra", "ffmi natural", "fat free mass index"],
        "intro": "Pon tu peso, tu altura y tu porcentaje de grasa corporal (de una báscula de bioimpedancia, un plicómetro o una estimación con la calculadora de grasa corporal).",
        "campos": [
            {"id": "kg", "etiqueta": "Peso", "valor": 80, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "cm", "etiqueta": "Altura", "valor": 178, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "gr", "etiqueta": "Grasa corporal", "valor": 15, "paso": "any", "min": 0, "max": 70, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.kg > 0) || !(v.cm > 0)) return "Pon tu peso y tu altura.";
if (!(v.gr >= 0 && v.gr < 100)) return "Pon un porcentaje de grasa entre 0 y 100.";
var h = v.cm / 100, mag = v.kg * (1 - v.gr / 100), f = mag / (h * h);
return [["FFMI", f, "num"],
        ["FFMI ajustado a 1,80 m", f + 6.1 * (1.8 - h), "num"],
        ["Masa libre de grasa (kg)", mag, "num"],
        ["Masa grasa (kg)", v.kg - mag, "num"],
        ["IMC, para comparar", v.kg / (h * h), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El FFMI es como el IMC, pero solo con la masa libre de grasa (músculo, huesos, órganos y agua). Así distingue a una persona musculada de una con sobrepeso:</p>
<code class="formula">masa libre de grasa = peso · (1 − % grasa / 100) &nbsp;&nbsp; FFMI = masa libre de grasa / altura² &nbsp;&nbsp; ajustado = FFMI + 6,1 · (1,8 − altura)</code>
<p>El ajuste, propuesto por Kouri y su equipo en 1995 en un estudio con culturistas, corrige que las personas altas tienden a tener un FFMI algo más bajo.</p>
<h2>Ejemplo</h2>
<p>80 kg, 1,78 m y un 15 % de grasa: masa libre de grasa de 68 kg, FFMI de 68 / 1,78² = <strong>21,5</strong> y ajustado de 21,6. El IMC de esa persona sería 25,2, en el límite del sobrepeso, aunque su grasa es normal.</p>
<h2>Cómo interpretarlo</h2>
<p>Como orientación en hombres, un FFMI de 18 a 20 es habitual sin entrenar; de 20 a 22, de alguien que entrena; de 22 a 25, de un deportista muy musculado. En el estudio de Kouri, los culturistas que no usaban esteroides no pasaron de un FFMI ajustado de unos 25. En mujeres, los valores son unos 3 o 4 puntos más bajos. El resultado depende mucho de lo bien medida que esté la grasa corporal, y las básculas domésticas pueden fallar bastante.</p>
""",
        "faq": [
            ("¿Qué FFMI se considera natural?", "El estudio de Kouri (1995) encontró que los culturistas sin esteroides no superaban un FFMI ajustado de 25. Es una referencia orientativa: algunas personas con genética excepcional pueden pasarlo."),
            ("¿Cómo mido mi grasa corporal?", "Con una báscula de bioimpedancia, un plicómetro, la fórmula de la Marina de EE. UU. con perímetros o, con más precisión, una densitometría (DEXA)."),
            ("¿Por qué es mejor que el IMC para deportistas?", "Porque el IMC no distingue el músculo de la grasa, y una persona musculada puede salir con sobrepeso. El FFMI solo mide la masa magra."),
        ],
        "relacionadas": ["grasa-corporal", "imc", "peso-ideal"],
    },
    {
        "slug": "ritmo-series-entrenamiento",
        "titulo": "Calculadora de ritmos de entrenamiento según tu marca en 5 km",
        "titulo_seo": "Ritmos de entrenamiento (rodaje, umbral, series) según tu tiempo en 5 km: método VDOT",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tus ritmos de rodaje suave, maratón, umbral, series y repeticiones a partir de tu marca en 5 km, con el método VDOT de Jack Daniels.",
        "palabras": ["ritmos de entrenamiento", "ritmo series 5 km", "vdot calculadora", "ritmo umbral running", "ritmo rodaje suave", "ritmo series 1000 metros", "jack daniels ritmos"],
        "intro": "Pon tu mejor tiempo reciente en una carrera o test de 5 km a tope. Te damos tu VDOT, tus ritmos de entrenamiento y una predicción para otras distancias.",
        "campos": [
            {"id": "m", "etiqueta": "Tiempo en 5 km: minutos", "valor": 25, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s", "etiqueta": "Tiempo en 5 km: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
        ],
        "calculo": r"""
var t = v.m + v.s / 60;
if (!(t >= 12) || t > 60) return "Pon un tiempo en 5 km entre 12 y 60 minutos.";
function vo2(vel) { return -4.6 + 0.182258 * vel + 0.000104 * vel * vel; }
function pct(min) { return 0.8 + 0.1894393 * Math.exp(-0.012778 * min) + 0.2989558 * Math.exp(-0.1932605 * min); }
function vdot(d, min) { return vo2(d / min) / pct(min); }
var V = vdot(5000, t);
function vel(o) { return (-0.182258 + Math.sqrt(0.182258 * 0.182258 + 4 * 0.000104 * (o + 4.6))) / (2 * 0.000104); }
function ritmo(o) { var sk = 60000 / vel(o), mm = Math.floor(sk / 60), ss = Math.round(sk - mm * 60); if (ss === 60) { mm++; ss = 0; } return mm + ":" + (ss < 10 ? "0" : "") + ss; }
function seg400(o) { return Math.round(400 / vel(o) * 60); }
function hms(min) { var x = Math.round(min * 60), h = Math.floor(x / 3600), mm = Math.floor(x % 3600 / 60), ss = x % 60; return (h ? h + " h " : "") + mm + " min " + ss + " s"; }
function pred(d) { var a = 1, b = 600; for (var i = 0; i < 60; i++) { var c = (a + b) / 2; if (vdot(d, c) > V) a = c; else b = c; } return (a + b) / 2; }
var mar = pred(42195), mo = vo2(42195 / mar);
return [["VDOT", V, "num"],
        ["Ritmo de rodaje suave (min/km)", ritmo(0.70 * V) + " a " + ritmo(0.62 * V), "texto"],
        ["Ritmo de maratón (min/km)", ritmo(mo), "texto"],
        ["Ritmo umbral (min/km)", ritmo(0.88 * V), "texto"],
        ["Ritmo de series largas, de 800 a 1200 m (min/km)", ritmo(0.975 * V), "texto"],
        ["Series de 400 m a ritmo de series (s)", seg400(0.975 * V), "int"],
        ["Repeticiones rápidas de 200-400 m: 400 m en (s)", seg400(1.05 * V), "int"],
        ["Predicción en 10 km", hms(pred(10000)), "texto"],
        ["Predicción en media maratón", hms(pred(21097.5)), "texto"],
        ["Predicción en maratón", hms(mar), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Usamos las fórmulas del entrenador Jack Daniels. Primero se calcula el consumo de oxígeno que exige correr a tu velocidad y qué porcentaje de tu máximo puedes mantener durante ese tiempo. Su cociente es el <strong>VDOT</strong>, una especie de VO2 máx. «de carrera»:</p>
<code class="formula">VO2 = −4,60 + 0,182258 · v + 0,000104 · v² &nbsp;&nbsp; (v en metros por minuto)<br>% del máximo = 0,8 + 0,1894393 · e<sup>−0,012778 · t</sup> + 0,2989558 · e<sup>−0,1932605 · t</sup> &nbsp;&nbsp; (t en minutos)<br>VDOT = VO2 / % del máximo</code>
<p>Cada ritmo de entrenamiento corresponde a un porcentaje de tu VDOT: rodaje suave del 62 al 70 %, umbral el 88 %, series largas el 97,5 % y repeticiones rápidas el 105 %. Las predicciones buscan el tiempo en cada distancia que da el mismo VDOT.</p>
<h2>Para qué sirve cada ritmo</h2>
<ul>
<li><strong>Rodaje suave</strong>: la mayor parte de los kilómetros de la semana. Debes poder hablar.</li>
<li><strong>Umbral</strong>: ritmo «cómodamente duro», en bloques de 20 minutos o en series de 1-2 km con poca recuperación.</li>
<li><strong>Series</strong>: de 3 a 5 minutos de esfuerzo, con una recuperación parecida trotando.</li>
<li><strong>Repeticiones</strong>: tramos cortos y rápidos para la técnica y la velocidad, con recuperación completa.</li>
</ul>
<h2>Ejemplo</h2>
<p>Con 25:00 en 5 km sale un VDOT de unos 38. El umbral queda hacia 5:15 min/km y las series largas hacia 4:50 min/km. La predicción de maratón supone que has entrenado específicamente para esa distancia.</p>
""",
        "faq": [
            ("¿Qué marca pongo?", "Una carrera o un test de 5 km hecho a tope en las últimas semanas, en terreno llano. Si tu marca es antigua, los ritmos saldrán demasiado rápidos o lentos."),
            ("¿Por qué el rodaje es tan lento?", "Porque la mayor parte del entrenamiento debe ser suave para mejorar la base aeróbica sin acumular fatiga. Correr los rodajes demasiado rápido es el error más habitual."),
            ("¿Cada cuánto actualizo los ritmos?", "Cuando hagas una nueva marca o cada 4-6 semanas de entrenamiento, con un test de 5 km."),
        ],
        "relacionadas": ["prediccion-tiempo-maraton", "ritmo-carrera", "vo2max-cooper", "zonas-frecuencia-cardiaca"],
    },
    {
        "slug": "calorias-ciclismo",
        "titulo": "Calculadora de potencia y calorías en bicicleta",
        "titulo_seo": "Potencia (vatios) y calorías en bicicleta según velocidad, pendiente y peso",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula los vatios que necesitas para ir en bici a una velocidad en llano o en subida, y las calorías que gastas, según tu peso, la bici y la postura.",
        "palabras": ["calorias bicicleta", "potencia ciclismo calculadora", "vatios bicicleta velocidad", "calorias quemadas en bici", "vatios subida puerto", "potencia necesaria bici"],
        "intro": "Pon tu peso, el de la bici, la velocidad, la pendiente media y el tiempo. Elige tu postura y el tipo de firme.",
        "campos": [
            {"id": "pc", "etiqueta": "Tu peso", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "pb", "etiqueta": "Peso de la bici y el equipo", "valor": 10, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "vel", "etiqueta": "Velocidad", "valor": 25, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "pend", "etiqueta": "Pendiente media", "valor": 0, "paso": "any", "unidad": "%", "ayuda": "Negativa si es bajada."},
            {"id": "min", "etiqueta": "Tiempo", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "cda", "etiqueta": "Postura", "tipo": "opciones", "valor": "0.4",
             "opciones": [("0.55", "Bici de paseo, erguido"), ("0.45", "Montaña, brazos estirados"), ("0.4", "Carretera, manos arriba"), ("0.32", "Carretera, agarrado abajo"), ("0.25", "Contrarreloj, con acoples")]},
            {"id": "crr", "etiqueta": "Firme", "tipo": "opciones", "valor": "0.005",
             "opciones": [("0.004", "Asfalto liso"), ("0.005", "Asfalto normal"), ("0.008", "Asfalto rugoso o adoquín"), ("0.012", "Pista de tierra compacta"), ("0.02", "Camino suelto")]},
        ],
        "calculo": r"""
if (!(v.pc > 0) || !(v.vel > 0) || !(v.min > 0) || v.pb < 0) return "Pon tu peso, la velocidad y el tiempo.";
var m = v.pc + v.pb, g = 9.81, s = v.vel / 3.6, th = Math.atan(v.pend / 100);
var fr = Number(v.crr) * m * g * Math.cos(th), fp = m * g * Math.sin(th), fa = 0.5 * 1.225 * Number(v.cda) * s * s;
var P = (fr + fp + fa) * s / 0.97;
if (P < 0) P = 0;
var kj = P * v.min * 60 / 1000, kcal = kj / (0.24 * 4.184);
return [["Potencia necesaria (W)", P, "int"],
        ["Vatios por kilo", P / v.pc, "num"],
        ["Calorías gastadas (kcal)", kcal, "int"],
        ["Trabajo en los pedales (kJ)", kj, "int"],
        ["Calorías por hora (kcal/h)", kcal / v.min * 60, "int"],
        ["Distancia recorrida (km)", v.vel * v.min / 60, "num"],
        ["Parte de la potencia que se va en el aire", P > 0 ? Math.max(0, fa * s / 0.97 / P * 100) : 0, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para avanzar a velocidad constante hay que vencer tres fuerzas: el rozamiento de las ruedas, la gravedad en las subidas y la resistencia del aire, que crece con el cuadrado de la velocidad.</p>
<code class="formula">potencia = (Crr · m · g · cos θ + m · g · sen θ + ½ · ρ · CdA · v²) · v / 0,97</code>
<p>Donde m es la masa total (tú y la bici), Crr el coeficiente de rodadura del firme, θ el ángulo de la pendiente, ρ la densidad del aire (1,225 kg/m³), CdA la superficie aerodinámica de tu postura y 0,97 la eficiencia de la transmisión.</p>
<h2>Las calorías</h2>
<p>El cuerpo humano convierte en movimiento solo un 24 % de la energía que gasta. Por eso, cada kilojulio que llega a los pedales cuesta casi una kilocaloría:</p>
<code class="formula">kcal = kJ en los pedales / (0,24 · 4,184) ≈ kJ</code>
<h2>Ejemplo</h2>
<p>Una persona de 75 kg con una bici de 10 kg, a 25 km/h en llano y con las manos arriba, necesita unos <strong>115 W</strong>. En una hora gasta unas 410 kcal. Al 6 % de pendiente y a 12 km/h necesita unos 195 W.</p>
<p>Es una estimación sin viento. Con viento de cara, en grupo (a rueda se ahorra un 30 % o más) o con neumáticos poco hinchados, la potencia real cambia bastante.</p>
""",
        "faq": [
            ("¿Por qué cuesta tanto subir un poco la velocidad?", "Porque la resistencia del aire crece con el cuadrado de la velocidad y la potencia con el cubo: pasar de 25 a 30 km/h en llano exige alrededor de un 60 % más de vatios."),
            ("¿Cuánto influye el peso?", "En llano, poco. En subida, mucho: casi toda la potencia se usa en vencer la gravedad, así que lo que importa son los vatios por kilo."),
            ("¿Es igual de fiable que un potenciómetro?", "No. Es un cálculo teórico útil para comparar y planificar; un potenciómetro mide lo que haces de verdad."),
        ],
        "relacionadas": ["vatios-por-kilo", "ftp-zonas-potencia", "calorias-quemadas", "velocidad-media"],
    },
    {
        "slug": "handicap-golf",
        "titulo": "Calculadora de hándicap de juego de golf",
        "titulo_seo": "Hándicap de campo y de juego de golf según el slope y el valor de campo (WHS)",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu hándicap de campo y tu hándicap de juego en golf a partir de tu hándicap exacto, el slope, el valor de campo y el par, según el sistema WHS.",
        "palabras": ["calcular handicap de juego", "handicap de campo golf", "slope golf calculadora", "handicap golf whs", "golpes de handicap", "valor de campo golf"],
        "intro": "Pon tu hándicap exacto y los datos de las barras desde las que juegas (slope, valor de campo y par: vienen en la tarjeta o en el tablón del club). Elige la modalidad.",
        "campos": [
            {"id": "hi", "etiqueta": "Hándicap exacto (Handicap Index)", "valor": 18.4, "paso": "any", "max": 54, "ayuda": "Si es un hándicap «plus», ponlo en negativo."},
            {"id": "sl", "etiqueta": "Slope de las barras", "valor": 128, "paso": 1, "min": 55, "max": 155},
            {"id": "cr", "etiqueta": "Valor de campo (Course Rating)", "valor": 71.2, "paso": "any", "min": 0},
            {"id": "par", "etiqueta": "Par del campo", "valor": 72, "paso": 1, "min": 0},
            {"id": "mod", "etiqueta": "Modalidad", "tipo": "opciones", "valor": "95",
             "opciones": [("95", "Individual medal o Stableford (95 %)"), ("100", "Individual match play (100 %)"), ("85", "Fourball medal o Stableford (85 %)"), ("90", "Fourball match play (90 %)"), ("otra", "Otro porcentaje")]},
            {"id": "pc", "etiqueta": "Porcentaje de hándicap", "valor": 100, "paso": "any", "min": 0, "unidad": "%",
             "segun": {"mod": {"95": None, "100": None, "85": None, "90": None, "otra": "Porcentaje que fija el comité"}}},
        ],
        "calculo": r"""
if (!(v.sl > 0) || !(v.cr > 0) || !(v.par > 0)) return "Pon el slope, el valor de campo y el par.";
var pc = v.mod === "otra" ? v.pc : Number(v.mod);
var ch = v.hi * v.sl / 113 + (v.cr - v.par);
var ph = Math.round(ch * pc / 100), chr = Math.round(ch);
function txt(n) { return n < 0 ? "+" + (-n) : String(n); }
return [["Hándicap de juego (golpes)", txt(ph), "texto"],
        ["Hándicap de campo (golpes)", txt(chr), "texto"],
        ["Hándicap de campo sin redondear", ch, "num"],
        ["Golpes brutos con los que harías el par neto", v.par + ph, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con el Sistema Mundial de Hándicap (WHS), que aplican la RFEG y las demás federaciones desde 2020, tu hándicap exacto se adapta a cada campo y a cada juego de barras:</p>
<code class="formula">hándicap de campo = hándicap exacto · slope / 113 + (valor de campo − par)<br>hándicap de juego = hándicap de campo · porcentaje de la modalidad</code>
<p>El 113 es el slope de un campo de dificultad media. El hándicap de juego se redondea al número entero más cercano y es el que usas en la tarjeta.</p>
<h2>Porcentajes de cada modalidad</h2>
<p>Las Reglas de Hándicap recomiendan un 95 % en individual medal play o Stableford, un 100 % en match play individual, un 85 % en fourball medal o Stableford y un 90 % en fourball match play. El comité de la prueba puede fijar otro, así que mira las condiciones de la competición.</p>
<h2>Ejemplo</h2>
<p>Con 18,4 de hándicap exacto, slope 128, valor de campo 71,2 y par 72: 18,4 · 128 / 113 − 0,8 = 20,04, así que el hándicap de campo es 20. En un Stableford individual: 20,04 · 95 % = 19,04, es decir, <strong>19 golpes</strong>.</p>
""",
        "faq": [
            ("¿Qué es el slope?", "Mide cuánto más difícil es un campo para un jugador de hándicap alto que para uno scratch. Va de 55 a 155; la media es 113."),
            ("¿Dónde veo el slope y el valor de campo?", "En la tarjeta del campo, en el tablón del club o en la app de la federación. Cambian según las barras de salida y entre hombres y mujeres."),
            ("¿Cómo se reparten los golpes en los hoyos?", "Por el hándicap de cada hoyo que marca la tarjeta: recibes un golpe en los hoyos de hándicap 1 al tuyo y, si pasas de 18, dos en los primeros."),
        ],
        "relacionadas": ["media-ponderada", "redondear-numeros", "porcentaje"],
    },
    {
        "slug": "puntuacion-elo",
        "titulo": "Calculadora de puntuación Elo",
        "titulo_seo": "Calcular cuántos puntos Elo ganas o pierdes en una partida de ajedrez",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuántos puntos de Elo ganas o pierdes en una partida según tu Elo, el de tu rival, el resultado y el coeficiente K, como en la FIDE.",
        "palabras": ["calculadora elo", "cuantos puntos elo gano", "elo ajedrez calcular", "coeficiente k fide", "variacion elo partida", "probabilidad de ganar elo"],
        "intro": "Pon tu Elo, el de tu rival y el resultado. Elige el coeficiente K: es mayor para jugadores nuevos o jóvenes y menor para los de Elo alto.",
        "campos": [
            {"id": "a", "etiqueta": "Tu Elo", "valor": 1600, "paso": 1, "min": 0},
            {"id": "b", "etiqueta": "Elo de tu rival", "valor": 1700, "paso": 1, "min": 0},
            {"id": "r", "etiqueta": "Resultado", "tipo": "opciones", "valor": "1", "opciones": [("1", "Gano"), ("0.5", "Tablas"), ("0", "Pierdo")]},
            {"id": "k", "etiqueta": "Coeficiente K", "tipo": "opciones", "valor": "20",
             "opciones": [("40", "40: menos de 30 partidas o menor de 18 años con menos de 2300"), ("20", "20: Elo por debajo de 2400"), ("10", "10: has llegado alguna vez a 2400"), ("otra", "Otro K")]},
            {"id": "ko", "etiqueta": "K", "valor": 32, "paso": "any", "min": 0,
             "segun": {"k": {"40": None, "20": None, "10": None, "otra": "Coeficiente K"}}},
        ],
        "calculo": r"""
var k = v.k === "otra" ? v.ko : Number(v.k), s = Number(v.r);
if (!(k > 0)) return "Pon el coeficiente K.";
var d = Math.max(-400, Math.min(400, v.b - v.a));
var e = 1 / (1 + Math.pow(10, d / 400)), cambio = k * (s - e);
return [["Puntos que ganas o pierdes", cambio, "num"],
        ["Tu nuevo Elo", v.a + cambio, "num"],
        ["Puntuación esperada (de 0 a 1)", e, "num"],
        ["Probabilidad esperada de puntuar", e * 100, "pct"],
        ["Si ganas", k * (1 - e), "num"],
        ["Si haces tablas", k * (0.5 - e), "num"],
        ["Si pierdes", -k * e, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El sistema Elo compara lo que has puntuado con lo que «se esperaba» de ti según la diferencia de Elo con tu rival:</p>
<code class="formula">puntuación esperada = 1 / (1 + 10<sup>(Elo rival − tu Elo) / 400</sup>)<br>cambio = K · (resultado − puntuación esperada)</code>
<p>El resultado vale 1 si ganas, 0,5 en tablas y 0 si pierdes. Como en el reglamento de la FIDE, una diferencia de más de 400 puntos se cuenta como 400.</p>
<h2>El coeficiente K</h2>
<p>Según el reglamento de Elo de la FIDE, K es 40 para los jugadores con menos de 30 partidas valoradas y para los menores de 18 años con menos de 2300; 20 mientras tu Elo esté por debajo de 2400, y 10 una vez que has llegado a 2400. Plataformas como Lichess o Chess.com usan sus propios sistemas, así que su variación no coincidirá exactamente.</p>
<h2>Ejemplo</h2>
<p>Con 1600 contra 1700, tu puntuación esperada es 0,36. Si ganas con K = 20, sumas 20 · (1 − 0,36) = <strong>12,8 puntos</strong>; si pierdes, restas 7,2.</p>
<p>La FIDE suma los cambios de todas las partidas del periodo y redondea al final; aquí ves el cambio de una partida.</p>
""",
        "faq": [
            ("¿Cuántos puntos de diferencia hacen favorito a un jugador?", "Con 100 puntos de diferencia, el favorito espera un 64 % de la puntuación; con 200, un 76 %; con 400, un 91 %."),
            ("¿Por qué gano tan pocos puntos contra rivales más débiles?", "Porque ya se esperaba que ganaras: el sistema solo premia lo que superas a lo esperado."),
            ("¿El Elo se usa solo en ajedrez?", "No. Se usa en otros juegos, en deportes electrónicos y en clasificaciones de fútbol, a menudo con ajustes propios."),
        ],
        "relacionadas": ["probabilidad", "porcentaje", "media-ponderada"],
    },
    {
        "slug": "clasificacion-liga-puntos",
        "titulo": "Calculadora de puntos para ganar la liga o salvarse",
        "titulo_seo": "Cuántos puntos necesito para ganar la liga o no descender",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuántos puntos y victorias necesita tu equipo para asegurar el título o la salvación frente a un rival, según los partidos que quedan.",
        "palabras": ["puntos para ganar la liga", "cuantos puntos para salvarse", "numero magico liga", "calculadora clasificacion", "puntos necesarios descenso", "victorias para ser campeon"],
        "intro": "Pon los puntos y los partidos que les quedan a tu equipo y al rival que te interesa: el que va por delante (si buscas el título o una plaza) o el primero que baja (si buscas la salvación).",
        "campos": [
            {"id": "p", "etiqueta": "Puntos de tu equipo", "valor": 60, "paso": 1, "min": 0},
            {"id": "n", "etiqueta": "Partidos que le quedan a tu equipo", "valor": 6, "paso": 1, "min": 0},
            {"id": "r", "etiqueta": "Puntos del rival", "valor": 56, "paso": 1, "min": 0},
            {"id": "m", "etiqueta": "Partidos que le quedan al rival", "valor": 6, "paso": 1, "min": 0},
            {"id": "pv", "etiqueta": "Puntos por victoria", "valor": 3, "paso": 1, "min": 1},
            {"id": "emp", "etiqueta": "Si acabáis empatados a puntos", "tipo": "opciones", "valor": "no",
             "opciones": [("no", "Quedaría por detrás o no lo sé"), ("si", "Quedaría por delante (gano el desempate)")]},
        ],
        "calculo": r"""
var pv = v.pv, maxT = v.p + pv * v.n, maxR = v.r + pv * v.m, gana = v.emp === "si" ? 0 : 1;
var need = maxR + gana - v.p;
var r = [["Tus puntos máximos", maxT, "int"], ["Puntos máximos del rival", maxR, "int"]];
if (need <= 0) r.unshift(["Puntos que te faltan para asegurarlo", "Ninguno: ya lo tienes asegurado", "texto"]);
else if (need > pv * v.n) {
  r.unshift(["Puntos que te faltan para asegurarlo", "No depende solo de ti", "texto"]);
  var alc = maxT - v.r - gana;
  r.push(["¿Puedes superarle todavía?", alc >= 0 ? "Sí, si el rival falla: le basta con sumar " + (alc + 1) + " puntos para dejarte sin opciones aunque lo ganes todo" : "No: aunque lo ganes todo, no le alcanzas", "texto"]);
} else {
  r.unshift(["Puntos que te faltan para asegurarlo", need, "int"]);
  r.push(["Victorias necesarias (sin contar empates)", Math.ceil(need / pv), "int"]);
}
r.push(["Diferencia de puntos ahora", v.p - v.r, "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para tener algo asegurado frente a un rival, tienes que superarle incluso si él gana todo lo que le queda. Es lo que en Estados Unidos llaman el «número mágico»:</p>
<code class="formula">puntos máximos del rival = sus puntos + puntos por victoria · sus partidos restantes<br>puntos que te faltan = puntos máximos del rival + 1 − tus puntos</code>
<p>Si ganas el desempate (por ejemplo, por el enfrentamiento directo), no hace falta el punto de más: te basta con igualarle.</p>
<h2>Cómo se interpreta</h2>
<ul>
<li>Si los puntos que te faltan caben en tus partidos, depende de ti: suma esos puntos y lo tienes.</li>
<li>Si no caben, necesitas que el rival pierda puntos.</li>
<li>Si aunque ganes todo no llegas a sus puntos actuales, ya no hay opciones.</li>
</ul>
<h2>Ejemplo</h2>
<p>Tienes 60 puntos y el rival 56, con 6 partidos cada uno. El rival puede llegar a 74, así que necesitas 75: te faltan <strong>15 puntos, 5 victorias</strong>. Si ganas el desempate, te bastan 14.</p>
<p>Cuando los dos equipos se enfrentan entre sí, cada punto que tú ganas en ese partido se lo quitas a él: en la práctica te hace falta algo menos.</p>
""",
        "faq": [
            ("¿Cuántos puntos hacen falta para salvarse?", "Depende de la liga y de la temporada. Pon como rival al primer equipo en puestos de descenso: si superas sus puntos máximos, estás salvado matemáticamente."),
            ("¿Y si en mi liga se dan 2 puntos por victoria?", "Cambia el campo «Puntos por victoria». Sirve para baloncesto, balonmano u otras ligas con otros sistemas."),
            ("¿Tiene en cuenta los desempates?", "Solo como opción: elige si ganarías tú el desempate. Las reglas de desempate (goal average, enfrentamientos directos…) dependen de cada competición."),
        ],
        "relacionadas": ["regla-de-tres", "porcentaje", "probabilidad"],
    },
    {
        "slug": "proteina-deportistas",
        "titulo": "Calculadora de proteína diaria para deportistas",
        "titulo_seo": "Cuánta proteína necesito al día si entreno: gramos según peso y objetivo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuántos gramos de proteína tomar al día y en cada comida según tu peso y tu entrenamiento, con las referencias de la ISSN y la EFSA.",
        "palabras": ["proteina diaria deportistas", "cuanta proteina necesito", "gramos de proteina por kilo", "proteina para ganar musculo", "proteina por comida", "proteina definicion", "proteina gimnasio"],
        "intro": "Elige el tipo de entrenamiento y tu objetivo. Si estás perdiendo grasa, pon también tu porcentaje de grasa corporal aproximado.",
        "campos": [
            {"id": "peso", "etiqueta": "Peso corporal", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "obj", "etiqueta": "Actividad y objetivo", "tipo": "opciones", "valor": "fuerza",
             "opciones": [("sed", "Sin entrenamiento (referencia para adultos)"), ("ejer", "Entreno con regularidad (resistencia, deportes de equipo)"),
                          ("fuerza", "Entreno de fuerza para ganar músculo"), ("def", "Entreno de fuerza perdiendo grasa (dieta hipocalórica)")]},
            {"id": "grasa", "etiqueta": "Porcentaje de grasa corporal", "valor": 20, "paso": "any", "min": 3, "max": 60, "unidad": "%",
             "segun": {"obj": {"sed": None, "ejer": None, "fuerza": None}}},
            {"id": "com", "etiqueta": "Comidas al día", "valor": 4, "paso": 1, "min": 1, "max": 8},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso en kilos.";
if (!(v.com >= 1)) return "Pon al menos una comida al día.";
var R = {sed: [0.83, 0.83], ejer: [1.4, 2.0], fuerza: [1.6, 2.2], def: [2.3, 3.1]}[v.obj];
var base = v.peso;
if (v.obj === "def") { if (!(v.grasa > 0 && v.grasa < 70)) return "Pon tu porcentaje de grasa corporal."; base = v.peso * (1 - v.grasa / 100); }
var lo = R[0] * base, hi = R[1] * base, med = (lo + hi) / 2;
var com = Math.max(med / v.com, 0.25 * v.peso);
return [["Proteína al día", Math.round(lo) === Math.round(hi) ? Math.round(lo) + " g" : Math.round(lo) + " a " + Math.round(hi) + " g", "texto"],
        ["Cantidad intermedia (g al día)", med, "int"],
        ["Proteína por comida (g)", Math.min(com, med), "int"],
        ["Gramos por kilo de peso corporal", med / v.peso, "num"],
        ["Calorías que aporta (kcal)", med * 4, "int"]];
""",
        "explicacion": """
<h2>De dónde salen las cifras</h2>
<ul>
<li><strong>Sin entrenamiento:</strong> la EFSA (Autoridad Europea de Seguridad Alimentaria, 2012) fija la ingesta de referencia de proteína para adultos en <strong>0,83 g por kilo</strong> al día.</li>
<li><strong>Entreno regular:</strong> la postura oficial de la Sociedad Internacional de Nutrición Deportiva (ISSN, 2017) considera suficiente <strong>1,4 a 2,0 g/kg</strong> al día para la mayoría de las personas que hacen ejercicio.</li>
<li><strong>Ganar músculo:</strong> se toma el tramo de 1,6 a 2,2 g/kg que recogen los estudios con entrenamiento de fuerza.</li>
<li><strong>Perder grasa sin perder músculo:</strong> la ISSN cita <strong>2,3 a 3,1 g por kilo de masa magra</strong> en dietas hipocalóricas, por eso se usa tu peso sin la grasa.</li>
</ul>
<code class="formula">proteína al día = gramos por kilo · peso (o masa magra) &nbsp;&nbsp; por comida = total / comidas, con un mínimo de 0,25 g/kg</code>
<p>La ISSN recomienda repartirla en tomas de unos 0,25 g por kilo (20-40 g) cada 3-4 horas.</p>
<h2>Ejemplo</h2>
<p>75 kg entrenando fuerza para ganar músculo: de 1,6 · 75 = 120 g a 2,2 · 75 = 165 g al día. La cantidad intermedia es <strong>143 g</strong>, unos 36 g en cada una de 4 comidas.</p>
<h2>Ten en cuenta</h2>
<p>Son referencias para adultos sanos. Si tienes una enfermedad renal o cualquier problema de salud, consulta a tu médico o a un dietista-nutricionista antes de subir la proteína.</p>
""",
        "faq": [
            ("¿Hace falta tomar batidos de proteína?", "No. Son una forma cómoda de llegar a la cantidad, pero la misma proteína se puede tomar con carne, pescado, huevos, lácteos y legumbres."),
            ("¿Cuánta proteína se aprovecha en una comida?", "No hay un límite fijo: el cuerpo absorbe toda la proteína, aunque para estimular el músculo se suelen recomendar tomas de 20-40 g repartidas a lo largo del día."),
            ("¿Es malo tomar mucha proteína?", "En personas sanas, cantidades de hasta unos 3 g/kg no han mostrado efectos perjudiciales en los estudios recogidos por la ISSN. Con enfermedad renal hay que consultar al médico."),
        ],
        "relacionadas": ["macronutrientes", "calorias-diarias", "indice-masa-libre-grasa", "una-repeticion-maxima"],
    },
    {
        "slug": "hidratacion-deporte",
        "titulo": "Calculadora de hidratación en el deporte (tasa de sudoración)",
        "titulo_seo": "Cuánto beber al hacer deporte: tasa de sudoración y litros por hora",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuánto sudas por hora pesándote antes y después de entrenar, y cuánto beber durante y después del ejercicio según el ACSM.",
        "palabras": ["cuanto beber haciendo deporte", "tasa de sudoracion", "hidratacion deporte", "litros de agua por hora corriendo", "deshidratacion deporte", "cuanta agua beber en una maraton", "rehidratacion despues de entrenar"],
        "intro": "Pésate sin ropa justo antes y justo después de un entrenamiento típico, secándote el sudor. Apunta lo que bebiste y si orinaste durante la sesión.",
        "campos": [
            {"id": "antes", "etiqueta": "Peso antes de entrenar", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "desp", "etiqueta": "Peso después de entrenar", "valor": 69, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "beb", "etiqueta": "Líquido que bebiste durante la sesión", "valor": 0.5, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "ori", "etiqueta": "Orina durante la sesión", "valor": 0, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "dur", "etiqueta": "Duración de la sesión", "valor": 60, "paso": 1, "min": 1, "unidad": "min"},
            {"id": "prox", "etiqueta": "Duración de la próxima sesión o carrera", "valor": 90, "paso": 1, "min": 1, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.antes > 0) || !(v.desp > 0)) return "Pon tu peso antes y después de entrenar.";
if (!(v.dur > 0) || !(v.prox > 0)) return "Pon la duración de las sesiones en minutos.";
var sudor = v.antes - v.desp + v.beb - v.ori;
if (sudor <= 0) return "Con estos datos no sale sudor: revisa los pesos y lo que bebiste.";
var tasa = sudor / (v.dur / 60), perd = (v.antes - v.desp) / v.antes * 100;
var total = tasa * v.prox / 60, permitido = 0.02 * v.antes;
var beber = Math.max(0, total - permitido) / (v.prox / 60);
var est = perd >= 2 ? "Perdiste un 2 % o más de tu peso: bebe más durante el ejercicio." : perd < 0 ? "Ganaste peso: bebiste más de lo que sudaste. No hace falta beber tanto." : "Pérdida por debajo del 2 %: buena hidratación.";
return [["Tasa de sudoración (litros por hora)", tasa, "num"], ["Peso perdido en la sesión", perd, "pct"], ["Valoración", est, "texto"],
        ["Bebe al menos en la próxima sesión (litros por hora)", beber, "num"],
        ["Sin pasar de (litros por hora)", tasa, "num"],
        ["Para recuperar después (litros)", Math.max(0, v.antes - v.desp) * 1.5, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Lo que pierdes de peso en una sesión es casi todo agua de sudor. Sumando lo que bebiste y restando lo que orinaste, sale lo que sudaste:</p>
<code class="formula">sudor (L) = peso antes − peso después + líquido bebido − orina &nbsp;&nbsp; tasa = sudor / horas</code>
<p>La postura del Colegio Americano de Medicina del Deporte (ACSM, «Exercise and Fluid Replacement», 2007) recomienda beber durante el ejercicio lo necesario para no perder más del <strong>2 % del peso corporal</strong>, sin beber más de lo que se suda. Después, aconseja tomar alrededor de <strong>1,5 litros por cada kilo perdido</strong>, con algo de sal o comida.</p>
<code class="formula">beber por hora = (tasa · horas − 2 % del peso) / horas</code>
<h2>Ejemplo</h2>
<p>Pasas de 70 a 69 kg en una hora y bebiste medio litro: sudaste 1,5 L, una tasa de 1,5 L/h, y perdiste un 1,4 % del peso. En una carrera de 90 minutos sudarás unos 2,25 L; para no pasar del 2 % (1,4 kg) tendrías que beber al menos 0,85 L, es decir, <strong>0,57 L por hora</strong>. Al acabar, 1,5 L.</p>
<h2>Ten en cuenta</h2>
<p>La tasa cambia mucho con el calor, la humedad y la intensidad: mídela en condiciones parecidas a las de la carrera. Beber mucho más de lo que se suda puede causar hiponatremia (falta de sodio), que es peligrosa. En sesiones de más de una hora, las bebidas con sales y algo de hidratos ayudan.</p>
""",
        "faq": [
            ("¿Cuánta agua se bebe en una maratón?", "Depende de tu tasa de sudoración: muchos corredores toman entre 0,4 y 0,8 litros por hora. Lo importante es no perder más del 2 % del peso y no ganar peso durante la carrera."),
            ("¿Por qué no hay que beber de más?", "Porque diluye el sodio de la sangre y puede provocar hiponatremia, con náuseas, confusión y, en casos graves, convulsiones. Si terminas pesando más que al empezar, has bebido demasiado."),
            ("¿Agua o bebida isotónica?", "En sesiones de menos de una hora suele bastar agua. En ejercicios más largos o con mucho calor, una bebida con sodio y algo de hidratos ayuda a reponer sales y energía."),
        ],
        "relacionadas": ["agua-diaria", "prediccion-tiempo-maraton", "calorias-quemadas"],
    },
    {
        "slug": "marcha-nordica-pasos",
        "titulo": "Calculadora de marcha nórdica: distancia, pasos y calorías",
        "titulo_seo": "Calorías en marcha nórdica: distancia y pasos según velocidad y tiempo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la distancia, los pasos y las calorías de una sesión de marcha nórdica según el tiempo, la velocidad, tu peso y el terreno.",
        "palabras": ["marcha nordica calorias", "nordic walking calorias", "calorias caminar con bastones", "marcha nordica pasos", "marcha nordica distancia", "cuantas calorias se queman con marcha nordica"],
        "intro": "Pon cuánto tiempo andas, a qué velocidad media y tu peso. Si no sabes la velocidad, un ritmo cómodo ronda los 5 km/h y uno rápido, los 6,5 km/h.",
        "campos": [
            {"id": "min", "etiqueta": "Tiempo andando", "valor": 60, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "vel", "etiqueta": "Velocidad media", "valor": 5.5, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "peso", "etiqueta": "Peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ter", "etiqueta": "Terreno", "tipo": "opciones", "valor": "llano",
             "opciones": [("llano", "Llano"), ("subida", "Con subidas")]},
            {"id": "alt", "etiqueta": "Altura", "valor": 170, "paso": 1, "min": 0, "unidad": "cm",
             "ayuda": "Para estimar la longitud del paso."},
        ],
        "calculo": r"""
if (!(v.min > 0) || !(v.vel > 0)) return "Pon el tiempo y la velocidad.";
if (!(v.peso > 0) || !(v.alt > 0)) return "Pon tu peso y tu altura.";
if (v.vel > 9) return "A más de 9 km/h ya no es marcha: usa la calculadora de calorías al correr.";
var met = v.ter === "subida" ? 8.8 : v.vel < 5.7 ? 4.3 : v.vel < 7.2 ? 5.3 : 8.5;
var h = v.min / 60, km = v.vel * h, paso = v.alt * 0.45 / 100;
var kcal = met * v.peso * h;
return [["Calorías gastadas (kcal)", kcal, "int"], ["Distancia (km)", km, "num"], ["Pasos aproximados", km * 1000 / paso, "int"],
        ["Intensidad (MET)", met, "num"], ["Calorías por kilómetro", kcal / km, "int"], ["Ritmo (min por km)", 60 / v.vel, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Las calorías se estiman con los MET (equivalentes metabólicos) del <strong>Compendio de Actividades Físicas</strong> (Ainsworth y colaboradores, edición vigente de 2024). Un MET equivale a gastar 1 kcal por kilo de peso y hora:</p>
<code class="formula">kcal = MET · peso (kg) · horas &nbsp;&nbsp; distancia = velocidad · horas &nbsp;&nbsp; pasos = distancia / (altura · 0,45)</code>
<p>Valores del compendio para marcha nórdica: 4,3 MET en llano a 4-5,6 km/h, 5,3 MET a 5,8-7,1 km/h, 8,5 MET a paso rápido (más de 7,2 km/h) y 8,8 MET con subidas a ritmo moderado.</p>
<h2>Ejemplo</h2>
<p>Una hora a 5,5 km/h en llano con 70 kg: 4,3 · 70 · 1 = <strong>301 kcal</strong> y 5,5 km. Con 1,70 m de altura, el paso mide unos 77 cm, así que salen unos 7200 pasos.</p>
<h2>Cómo leer el resultado</h2>
<p>Es una media: el gasto real depende de la técnica (cuanto más empujas con los bastones, más brazos trabajan), del terreno y de tu forma física. Los relojes con pulsómetro dan una estimación más personal.</p>
""",
        "faq": [
            ("¿Se queman más calorías con bastones que andando normal?", "Sí, si se usan bien: al empujar con los brazos trabaja también el tren superior. A la misma velocidad, el compendio da algo más de MET a la marcha nórdica que a caminar sin bastones."),
            ("¿Cuántos pasos son un kilómetro de marcha nórdica?", "Con un paso de 70-80 cm, entre 1250 y 1400 pasos. El paso suele ser algo más largo que al caminar sin bastones."),
            ("¿Qué largo de bastón necesito?", "Una regla habitual es multiplicar tu altura por 0,68: con 1,70 m, unos 115 cm."),
        ],
        "relacionadas": ["pasos-a-kilometros", "pasos-a-calorias", "calorias-quemadas", "desnivel-tiempo-ruta"],
    },
    {
        "slug": "tamano-raqueta-padel",
        "titulo": "Qué pala de pádel o raqueta de tenis elegir según el jugador",
        "titulo_seo": "Peso de la pala de pádel y tamaño de raqueta de tenis según tu nivel",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el peso, la forma y el tamaño de pala de pádel o de raqueta de tenis que te conviene según tu nivel, tu fuerza y el tamaño de tu mano.",
        "palabras": ["que pala de padel elegir", "peso pala padel", "pala redonda lagrima diamante", "talla empuñadura tenis", "peso raqueta tenis", "tamaño cabeza raqueta", "grip raqueta tenis"],
        "intro": "Elige tu deporte, tu nivel y tu estilo. Para la empuñadura de tenis, mide en centímetros desde el pliegue central de la palma hasta la punta del dedo anular.",
        "campos": [
            {"id": "dep", "etiqueta": "Deporte", "tipo": "opciones", "valor": "padel",
             "opciones": [("padel", "Pádel"), ("tenis", "Tenis")]},
            {"id": "niv", "etiqueta": "Nivel", "tipo": "opciones", "valor": "inicio",
             "opciones": [("inicio", "Empiezo o juego de vez en cuando"), ("medio", "Intermedio: juego cada semana"), ("alto", "Avanzado o de competición")]},
            {"id": "fis", "etiqueta": "Complexión y fuerza", "tipo": "opciones", "valor": "media",
             "opciones": [("ligera", "Ligera (o juvenil)"), ("media", "Media"), ("fuerte", "Fuerte")]},
            {"id": "est", "etiqueta": "Estilo de juego", "tipo": "opciones", "valor": "control",
             "opciones": [("control", "Control y defensa"), ("mixto", "Polivalente"), ("potencia", "Ataque y potencia")]},
            {"id": "codo", "etiqueta": "¿Tienes molestias de codo u hombro?", "tipo": "opciones", "valor": "no",
             "opciones": [("no", "No"), ("si", "Sí")]},
            {"id": "mano", "etiqueta": "Medida de la mano (palma a punta del anular)", "valor": 11, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"dep": {"padel": None}}},
        ],
        "calculo": r"""
var n = {inicio: 0, medio: 1, alto: 2}[v.niv], aj = {ligera: -10, media: 0, fuerte: 5}[v.fis];
if (v.codo === "si") aj -= 5;
if (v.dep === "padel") {
  var lo = [355, 360, 365][n] + aj, hi = lo + 10;
  var forma = v.est === "control" || n === 0 ? "Redonda (punto dulce grande, más control)" : v.est === "mixto" ? "Lágrima (equilibrio entre control y potencia)" : "Diamante (balance alto, más potencia)";
  var goma = v.codo === "si" || n === 0 ? "Blanda (EVA soft o foam): más salida de bola y menos vibración" : v.est === "potencia" ? "Dura (EVA dura): más potencia en golpes fuertes y más control" : "Media";
  return [["Peso recomendado", lo + " a " + hi + " g", "texto"], ["Forma", forma, "texto"], ["Goma del núcleo", goma, "texto"],
          ["Balance", forma.indexOf("Diamante") === 0 ? "Alto (hacia la cabeza)" : forma.indexOf("Lágrima") === 0 ? "Medio" : "Bajo (hacia el mango)", "texto"]];
}
if (!(v.mano > 0)) return "Pon la medida de tu mano en centímetros.";
var tlo = [255, 280, 300][n] + (aj > 0 ? 10 : aj < 0 ? -15 : 0), thi = tlo + 20;
var cab = [[105, 110], [100, 105], [95, 100]][n];
if (v.est === "control" && n > 0) cab = [cab[0] - 3, cab[1] - 3];
if (v.codo === "si") cab = [Math.max(cab[0], 100), Math.max(cab[1], 105)];
var tallas = [[10.2, "L0 (4 pulgadas)"], [10.5, "L1 (4 1/8)"], [10.8, "L2 (4 1/4)"], [11.1, "L3 (4 3/8)"], [11.4, "L4 (4 1/2)"], [11.7, "L5 (4 5/8)"]];
var t = tallas[0][1];
for (var i = 0; i < tallas.length; i++) if (v.mano >= tallas[i][0] - 0.15) t = tallas[i][1];
return [["Peso recomendado (sin cordaje)", tlo + " a " + thi + " g", "texto"], ["Tamaño de la cabeza", cab[0] + " a " + cab[1] + " pulgadas cuadradas", "texto"],
        ["Talla de empuñadura", t, "texto"],
        ["Cordaje", v.codo === "si" ? "Multifilamento o tripa, con tensión baja (22-24 kg)" : n === 2 ? "Monofilamento (poliéster) para más control y efecto" : "Multifilamento o sintético, tensión media (23-25 kg)", "texto"]];
""",
        "explicacion": """
<h2>Cómo se elige</h2>
<p>No hay una norma oficial: la calculadora aplica los criterios habituales de entrenadores y tiendas especializadas.</p>
<ul>
<li><strong>Pádel:</strong> las palas pesan entre 340 y 385 g. Se parte de 355-365 g para quien empieza, 360-370 g para el nivel medio y 365-375 g para el avanzado, y se restan 10 g a las personas de complexión ligera y 5 g más si hay molestias de codo. La forma redonda da más control, la de lágrima es polivalente y la de diamante da más potencia pero perdona menos.</li>
<li><strong>Tenis:</strong> el peso sin cordaje va de 255-275 g para empezar a 300-320 g en competición, y la cabeza, de 105-110 pulgadas cuadradas (más potencia y tolerancia) a 95-100 (más control).</li>
<li><strong>Empuñadura de tenis:</strong> la medida desde el pliegue central de la palma hasta la punta del anular indica la talla: 10,5 cm es la L1, 10,8 cm la L2, 11,1 cm la L3, 11,4 cm la L4. Entre dos tallas, elige la pequeña y añade un overgrip.</li>
</ul>
<h2>Ejemplo</h2>
<p>Un jugador de pádel que empieza, de complexión media y estilo de control: pala redonda de <strong>355 a 365 g</strong> y goma blanda.</p>
<h2>Cómo leer el resultado</h2>
<p>Una pala o raqueta demasiado pesada o con el balance muy alto cansa el brazo y favorece la epicondilitis (codo de tenista). Antes de comprar, prueba varias si puedes: la sensación en la mano manda.</p>
""",
        "faq": [
            ("¿Qué pala de pádel es mejor para empezar?", "Una redonda, de unos 355-365 g, con goma blanda y balance bajo: tiene el punto dulce más grande y perdona los golpes descentrados."),
            ("¿Una pala más pesada da más potencia?", "Sí, pero también cansa más y llega más tarde a la bola. Solo compensa si tienes buena técnica y fuerza para moverla rápido."),
            ("¿Cómo sé mi talla de empuñadura de tenis?", "Mide con una regla desde el pliegue central de la palma hasta la punta del dedo anular. Otra prueba: al coger la raqueta, debe caber el dedo índice de la otra mano entre los dedos y la palma."),
        ],
        "relacionadas": ["puntuacion-elo", "calorias-quemadas", "clasificacion-liga-puntos"],
    },
    {
        "slug": "tiempo-triatlon",
        "titulo": "Calculadora de tiempo de triatlón",
        "titulo_seo": "Calculadora de triatlón: tiempo total con natación, bici, carrera y transiciones",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu tiempo en un triatlón sprint, olímpico, medio Ironman o Ironman según tu ritmo de natación, tu velocidad en bici, tu ritmo a pie y las transiciones.",
        "palabras": ["calculadora triatlon", "tiempo triatlon olimpico", "tiempo ironman", "triatlon sprint tiempo", "medio ironman tiempo", "transiciones triatlon"],
        "intro": "Elige la distancia y pon tus ritmos previstos en cada segmento y lo que tardas en las transiciones.",
        "campos": [
            {"id": "dist", "etiqueta": "Distancia", "tipo": "opciones", "valor": "olimpico",
             "opciones": [("supersprint", "Supersprint (400 m / 10 km / 2,5 km)"), ("sprint", "Sprint (750 m / 20 km / 5 km)"),
                          ("olimpico", "Olímpico (1,5 km / 40 km / 10 km)"), ("medio", "Medio Ironman 70.3 (1,9 km / 90 km / 21,1 km)"),
                          ("ironman", "Ironman (3,8 km / 180 km / 42,2 km)"), ("otra", "Otra: pongo las distancias")]},
            {"id": "dn", "etiqueta": "Distancia de natación", "valor": 1500, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"dist": {"supersprint": None, "sprint": None, "olimpico": None, "medio": None, "ironman": None}}},
            {"id": "db", "etiqueta": "Distancia en bici", "valor": 40, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"dist": {"supersprint": None, "sprint": None, "olimpico": None, "medio": None, "ironman": None}}},
            {"id": "dc", "etiqueta": "Distancia de carrera", "valor": 10, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"dist": {"supersprint": None, "sprint": None, "olimpico": None, "medio": None, "ironman": None}}},
            {"id": "nm", "etiqueta": "Ritmo de natación: minutos por 100 m", "valor": 2, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "ns", "etiqueta": "Ritmo de natación: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "vb", "etiqueta": "Velocidad media en bici", "valor": 30, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "cm", "etiqueta": "Ritmo de carrera: minutos por km", "valor": 5, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "cs", "etiqueta": "Ritmo de carrera: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "t1", "etiqueta": "Transición 1 (agua a bici)", "valor": 3, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "t2", "etiqueta": "Transición 2 (bici a carrera)", "valor": 2, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var D = { supersprint: [400, 10, 2.5], sprint: [750, 20, 5], olimpico: [1500, 40, 10], medio: [1900, 90, 21.0975], ironman: [3800, 180, 42.195] };
var d = v.dist === "otra" ? [v.dn, v.db, v.dc] : D[v.dist];
var rn = v.nm * 60 + v.ns, rc = v.cm * 60 + v.cs;
if (d[0] < 0 || d[1] < 0 || d[2] < 0) return "Las distancias no pueden ser negativas.";
if (d[0] > 0 && !(rn > 0)) return "Pon tu ritmo de natación.";
if (d[1] > 0 && !(v.vb > 0)) return "Pon tu velocidad en bici.";
if (d[2] > 0 && !(rc > 0)) return "Pon tu ritmo de carrera.";
if (v.t1 < 0 || v.t2 < 0) return "Las transiciones no pueden ser negativas.";
var sn = d[0] / 100 * rn, sb = d[1] > 0 ? d[1] / v.vb * 3600 : 0, sc = d[2] * rc, st = (v.t1 + v.t2) * 60;
var tot = sn + sb + sc + st;
var hms = function (s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return h + ":" + (m < 10 ? "0" : "") + m + ":" + (x < 10 ? "0" : "") + x; };
return [["Tiempo total", hms(tot), "texto"], ["Natación", hms(sn), "texto"], ["Bici", hms(sb), "texto"],
        ["Carrera a pie", hms(sc), "texto"], ["Transiciones", hms(st), "texto"],
        ["Peso de la bici en el tiempo total", tot > 0 ? sb / tot * 100 : 0, "pct"],
        ["Velocidad media global (km/h)", tot > 0 ? (d[0] / 1000 + d[1] + d[2]) / (tot / 3600) : 0, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula el tiempo de un triatlón</h2>
<p>El tiempo final es la suma de los tres segmentos y de las dos transiciones, que en triatlón cuentan dentro del tiempo:</p>
<code class="formula">Total = natación + T1 + bici + T2 + carrera</code>
<ul>
<li><strong>Natación</strong>: metros / 100 · ritmo por 100 m.</li>
<li><strong>Bici</strong>: kilómetros / velocidad media.</li>
<li><strong>Carrera</strong>: kilómetros · ritmo por kilómetro.</li>
</ul>
<p>Las distancias son las oficiales de cada formato: sprint 750 m, 20 km y 5 km; olímpico 1,5 km, 40 km y 10 km; medio Ironman 1,9 km, 90 km y 21,1 km, e Ironman 3,8 km, 180 km y 42,2 km.</p>
<h2>Ejemplo</h2>
<p>En un olímpico, nadando a 2:00 por 100 m (30 min), rodando a 30 km/h (1 h 20 min), corriendo a 5:00/km (50 min) y con 5 minutos de transiciones, el tiempo total es <strong>2:45:00</strong>.</p>
<p>Ten en cuenta que en la carrera a pie, después de la bici, se suele ir algo más lento que en una carrera aislada, sobre todo en las distancias largas.</p>
""",
        "faq": [
            ("¿Cuánto se tarda en un triatlón olímpico?", "Un triatleta popular suele terminar entre 2 h 30 min y 3 h 15 min. Los profesionales bajan de 1 h 50 min."),
            ("¿Cuánto duran las transiciones?", "En un sprint u olímpico, entre 1 y 4 minutos cada una para un popular. En un Ironman, con cambio de ropa, pueden pasar de 5 minutos."),
            ("¿Qué ritmo de carrera pongo?", "El que esperas llevar después de la bici, no el de tu mejor 10 km. Una referencia es sumar entre 10 y 30 segundos por kilómetro a tu ritmo de carrera habitual."),
        ],
        "relacionadas": ["ritmo-natacion", "ritmo-carrera", "prediccion-tiempo-maraton", "calorias-ciclismo"],
    },
    {
        "slug": "cadencia-zancada",
        "titulo": "Calculadora de cadencia y longitud de zancada al correr",
        "titulo_seo": "Cadencia de carrera y longitud de zancada: pasos por minuto",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu longitud de zancada con el ritmo y la cadencia, o tu cadencia (pasos por minuto) con los pasos, la distancia y el tiempo de una carrera.",
        "palabras": ["cadencia carrera", "longitud de zancada", "pasos por minuto correr", "cadencia 180", "zancada running", "calcular cadencia"],
        "intro": "Elige qué datos tienes: tu ritmo y tu cadencia (por ejemplo, del reloj) o los pasos, la distancia y el tiempo de una carrera.",
        "campos": [
            {"id": "modo", "etiqueta": "Conozco", "tipo": "opciones", "valor": "ritmo",
             "opciones": [("ritmo", "Mi ritmo y mi cadencia"), ("pasos", "Los pasos, la distancia y el tiempo")]},
            {"id": "rm", "etiqueta": "Ritmo: minutos por km", "valor": 5, "paso": 1, "min": 0, "unidad": "min", "segun": {"modo": {"pasos": None}}},
            {"id": "rs", "etiqueta": "Ritmo: segundos", "valor": 30, "paso": 1, "min": 0, "max": 59, "unidad": "s", "segun": {"modo": {"pasos": None}}},
            {"id": "cad", "etiqueta": "Cadencia", "valor": 170, "paso": "any", "min": 0, "unidad": "pasos/min", "segun": {"modo": {"pasos": None}}},
            {"id": "np", "etiqueta": "Pasos totales", "valor": 8500, "paso": 1, "min": 0, "segun": {"modo": {"ritmo": None}}},
            {"id": "km", "etiqueta": "Distancia", "valor": 9, "paso": "any", "min": 0, "unidad": "km", "segun": {"modo": {"ritmo": None}}},
            {"id": "min", "etiqueta": "Tiempo", "valor": 50, "paso": "any", "min": 0, "unidad": "min", "segun": {"modo": {"ritmo": None}}},
            {"id": "alt", "etiqueta": "Tu altura (opcional)", "valor": 175, "paso": "any", "min": 0, "unidad": "cm",
             "ayuda": "Para comparar la zancada con tu estatura. Pon 0 si no quieres."},
        ],
        "calculo": r"""
var cad, paso, vel;
if (v.modo === "ritmo") {
  var r = v.rm * 60 + v.rs;
  if (!(r > 0)) return "Pon tu ritmo por kilómetro.";
  if (!(v.cad > 0)) return "Pon tu cadencia en pasos por minuto.";
  vel = 1000 / r * 60; cad = v.cad; paso = vel / cad;
} else {
  if (!(v.np > 0) || !(v.km > 0) || !(v.min > 0)) return "Pon los pasos, la distancia y el tiempo.";
  cad = v.np / v.min; paso = v.km * 1000 / v.np; vel = v.km * 1000 / v.min;
}
var rkm = 1000 / vel * 60, rmin = Math.floor(rkm / 60), rseg = Math.round(rkm % 60);
if (rseg === 60) { rmin++; rseg = 0; }
var res = [["Longitud de cada paso (m)", paso, "num"], ["Longitud de zancada completa, dos pasos (m)", paso * 2, "num"],
           ["Cadencia (pasos por minuto)", cad, "num"], ["Ritmo", rmin + ":" + (rseg < 10 ? "0" : "") + rseg + " min/km", "texto"],
           ["Velocidad (km/h)", vel * 60 / 1000, "num"], ["Pasos por kilómetro", 1000 / paso, "int"]];
if (v.alt > 0) res.push(["Paso respecto a tu altura", paso / (v.alt / 100) * 100, "pct"]);
res.push(["Paso con 180 pasos/min al mismo ritmo (m)", vel / 180, "num"]);
return res;
""",
        "explicacion": """
<h2>Velocidad = cadencia × longitud de paso</h2>
<p>Al correr solo hay dos formas de ir más rápido: dar más pasos por minuto (cadencia) o dar pasos más largos. Las dos están ligadas por la velocidad:</p>
<code class="formula">Longitud de paso (m) = velocidad (m/min) / cadencia (pasos/min)</code>
<p>En español se suele llamar «zancada» a cada paso, aunque en biomecánica la zancada completa son dos pasos (de un pie al mismo pie). La calculadora da las dos.</p>
<h2>¿Qué cadencia es buena?</h2>
<p>La cifra de 180 pasos por minuto se popularizó a partir de observaciones de corredores de élite en competición. Muchos corredores populares están entre 155 y 175. No hay una cadencia ideal para todos: depende de la altura, la velocidad y la técnica. Subirla un 5–10 % suele acortar el paso y reducir el impacto, algo útil si tiendes a apoyar el talón muy por delante del cuerpo.</p>
<h2>Ejemplo</h2>
<p>A 5:30 min/km vas a 181,8 m por minuto. Con una cadencia de 170, cada paso mide 181,8 / 170 = <strong>1,07 m</strong>, y la zancada completa, 2,14 m.</p>
""",
        "faq": [
            ("¿Cómo mido mi cadencia?", "La mayoría de relojes deportivos la miden. Sin reloj, cuenta las veces que apoya un pie en 30 segundos y multiplica por 4."),
            ("¿Tengo que correr a 180 pasos por minuto?", "No es obligatorio. Es una referencia, no una regla. Si quieres subir la cadencia, hazlo poco a poco, un 5 % cada vez."),
            ("¿La cadencia cambia con la velocidad?", "Sí, aunque poco: al acelerar se alarga sobre todo el paso, y la cadencia sube algo menos."),
        ],
        "relacionadas": ["ritmo-carrera", "velocidad-a-ritmo", "prediccion-tiempo-maraton"],
    },
    {
        "slug": "test-rockport",
        "titulo": "Calculadora de VO2 máx. con el test de Rockport (caminando)",
        "titulo_seo": "Test de Rockport: VO2 máx. caminando una milla",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu VO2 máx. con el test de caminata de Rockport: una milla (1609 m) caminando lo más rápido posible, con tu tiempo, pulso, peso, edad y sexo.",
        "palabras": ["test de rockport", "vo2 max caminando", "test de la milla", "rockport walking test", "consumo maximo de oxigeno", "prueba de caminata"],
        "intro": "Camina una milla (1609 m) lo más rápido que puedas sin correr y mide tu pulso al terminar. Pon los datos y verás tu VO2 máx. estimado.",
        "campos": [
            {"id": "sexo", "etiqueta": "Sexo", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
            {"id": "edad", "etiqueta": "Edad", "valor": 40, "paso": 1, "min": 0, "unidad": "años"},
            {"id": "peso", "etiqueta": "Peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "tm", "etiqueta": "Tiempo en la milla: minutos", "valor": 15, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "ts", "etiqueta": "Tiempo en la milla: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "fc", "etiqueta": "Pulso al terminar", "valor": 140, "paso": 1, "min": 0, "unidad": "lpm",
             "ayuda": "Tómalo justo al acabar: cuenta 15 segundos y multiplica por 4, o usa un pulsómetro."},
        ],
        "calculo": r"""
var t = v.tm + v.ts / 60;
if (!(v.edad > 0) || !(v.peso > 0)) return "Pon tu edad y tu peso.";
if (!(t > 0)) return "Pon el tiempo que tardaste en la milla.";
if (!(v.fc > 0)) return "Pon tu pulso al terminar.";
if (v.edad < 18) return "El test de Rockport está pensado para adultos (se validó con personas de 30 a 69 años).";
var lb = v.peso * 2.20462;
var vo2 = 132.853 - 0.0769 * lb - 0.3877 * v.edad + 6.315 * (v.sexo === "h" ? 1 : 0) - 3.2649 * t - 0.1565 * v.fc;
if (!(vo2 > 0)) return "Con esos datos sale un valor imposible: revisa el tiempo y el pulso.";
var res = [["VO2 máx. estimado (ml/kg/min)", vo2, "num"], ["Capacidad aeróbica en METs", vo2 / 3.5, "num"],
           ["Oxígeno máximo (litros/min)", vo2 * v.peso / 1000, "num"],
           ["Velocidad de la caminata (km/h)", 1.609344 / (t / 60), "num"]];
if (v.fc < 120) res.push(["Aviso", "Con el pulso por debajo de 120 lpm el test pierde precisión: probablemente no caminaste lo bastante rápido.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se hace el test de Rockport</h2>
<p>Se camina una milla (1609 m) en terreno llano, por ejemplo cuatro vueltas a una pista de atletismo, lo más rápido posible sin llegar a correr. Al terminar se anota el tiempo y se mide el pulso enseguida. Es una prueba suave, pensada para personas sedentarias o mayores que no pueden hacer un test de carrera.</p>
<h2>Fórmula</h2>
<p>La ecuación de Kline y colaboradores (1987) estima el consumo máximo de oxígeno:</p>
<code class="formula">VO2 máx = 132,853 − 0,0769 · peso (lb) − 0,3877 · edad + 6,315 · sexo − 3,2649 · tiempo (min) − 0,1565 · pulso</code>
<p>Sexo vale 1 para hombres y 0 para mujeres. El peso va en libras (1 kg = 2,2046 lb). El error típico de la estimación es de unos ±5 ml/kg/min.</p>
<h2>Ejemplo</h2>
<p>Un hombre de 40 años y 70 kg (154,3 lb) que camina la milla en 15 minutos y acaba con 140 pulsaciones: 132,853 − 11,87 − 15,51 + 6,315 − 48,97 − 21,91 = <strong>40,9 ml/kg/min</strong>.</p>
<p>El VO2 máx. mide la capacidad aeróbica: cuánto oxígeno puede usar tu cuerpo por minuto y por kilo. Cuanto más alto, mejor forma física de resistencia. Lo más útil es compararte contigo mismo: si repites el test cada pocos meses, verás tu progreso.</p>
""",
        "faq": [
            ("¿Qué diferencia hay con el test de Cooper?", "El de Cooper se hace corriendo 12 minutos a tope y es más exigente. El de Rockport se hace caminando, así que vale para personas con poca forma física o que no pueden correr."),
            ("¿Por qué hay que caminar lo más rápido posible?", "La fórmula supone un esfuerzo alto. Si vas paseando, el pulso queda bajo y el resultado sale poco fiable."),
            ("¿Es seguro?", "Es una prueba moderada, pero si tienes alguna enfermedad cardiaca, hipertensión o llevas mucho tiempo sin hacer ejercicio, consulta antes con tu médico."),
        ],
        "relacionadas": ["vo2max-cooper", "zonas-frecuencia-cardiaca", "marcha-nordica-pasos"],
    },
    {
        "slug": "carga-entrenamiento-trimp",
        "titulo": "Calculadora de carga de entrenamiento (TRIMP)",
        "titulo_seo": "TRIMP de Banister: carga de entrenamiento con la frecuencia cardiaca",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el TRIMP de Banister de una sesión con su duración y tu frecuencia cardiaca media, en reposo y máxima, y la carga semanal si repites sesiones.",
        "palabras": ["trimp", "carga de entrenamiento", "trimp banister", "impulso de entrenamiento", "carga interna entrenamiento", "frecuencia cardiaca carga"],
        "intro": "Pon cuánto duró la sesión, tu pulso medio y tus pulsaciones en reposo y máximas. El TRIMP sirve para comparar la carga de sesiones distintas.",
        "campos": [
            {"id": "sexo", "etiqueta": "Sexo", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
            {"id": "dur", "etiqueta": "Duración de la sesión", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "fcm", "etiqueta": "Frecuencia cardiaca media de la sesión", "valor": 150, "paso": 1, "min": 0, "unidad": "lpm"},
            {"id": "fcr", "etiqueta": "Frecuencia cardiaca en reposo", "valor": 60, "paso": 1, "min": 0, "unidad": "lpm"},
            {"id": "fcx", "etiqueta": "Frecuencia cardiaca máxima", "valor": 190, "paso": 1, "min": 0, "unidad": "lpm",
             "ayuda": "La tuya medida, o aproximadamente 220 menos tu edad."},
            {"id": "ses", "etiqueta": "Sesiones como esta a la semana (opcional)", "valor": 3, "paso": 1, "min": 0},
        ],
        "calculo": r"""
if (!(v.dur > 0)) return "Pon la duración de la sesión.";
if (!(v.fcx > v.fcr) || !(v.fcr > 0)) return "La frecuencia máxima tiene que ser mayor que la de reposo.";
if (v.fcm <= v.fcr) return "El pulso medio tiene que ser mayor que el de reposo.";
if (v.fcm > v.fcx) return "El pulso medio no puede ser mayor que el máximo.";
var x = (v.fcm - v.fcr) / (v.fcx - v.fcr);
var y = v.sexo === "h" ? 0.64 * Math.exp(1.92 * x) : 0.86 * Math.exp(1.67 * x);
var trimp = v.dur * x * y;
var nivel = trimp < 50 ? "Suave" : trimp < 100 ? "Moderada" : trimp < 200 ? "Alta" : "Muy alta";
var res = [["TRIMP de la sesión", trimp, "num"], ["Carga orientativa", nivel, "texto"],
           ["Reserva de frecuencia cardiaca usada", x * 100, "pct"],
           ["TRIMP por minuto", y * x, "num"]];
if (v.ses > 0) res.push(["Carga semanal (TRIMP)", trimp * v.ses, "num"]);
return res;
""",
        "explicacion": """
<h2>Qué es el TRIMP</h2>
<p>El TRIMP (impulso de entrenamiento) lo propuso Eric Banister en los años setenta para medir la carga interna de una sesión con un solo número, combinando cuánto dura y lo intensa que es para tu corazón.</p>
<h2>Fórmula de Banister</h2>
<code class="formula">TRIMP = duración (min) · ΔFC · 0,64 · e<sup>1,92 · ΔFC</sup></code>
<p>ΔFC es la fracción de la reserva de frecuencia cardiaca que usas: (FC media − FC reposo) / (FC máxima − FC reposo). Para mujeres se usan 0,86 y 1,67 en lugar de 0,64 y 1,92. El factor exponencial hace que el tiempo a alta intensidad pese mucho más que el tiempo suave.</p>
<h2>Ejemplo</h2>
<p>Un hombre con 60 pulsaciones en reposo y 190 de máxima entrena 60 minutos con una media de 150: ΔFC = 90 / 130 = 0,692. TRIMP = 60 · 0,692 · 0,64 · e<sup>1,329</sup> ≈ <strong>100</strong>.</p>
<p>La escala de carga (suave por debajo de 50, moderada hasta 100, alta hasta 200 y muy alta por encima) es solo orientativa. El TRIMP es más útil para comparar tus propias sesiones y vigilar que la carga semanal no suba de golpe.</p>
""",
        "faq": [
            ("¿Para qué sirve el TRIMP?", "Para comparar sesiones distintas (un rodaje largo y suave frente a unas series cortas) y controlar cómo evoluciona tu carga semana a semana."),
            ("¿Vale para entrenamientos de fuerza?", "Poco. El pulso refleja mal la carga de las pesas o de los ejercicios muy cortos. El TRIMP funciona mejor en deportes de resistencia."),
            ("¿Y si la sesión tiene partes muy distintas?", "Con la frecuencia media se pierde detalle. Para unas series es más preciso calcular el TRIMP de cada parte y sumarlos."),
        ],
        "relacionadas": ["zonas-frecuencia-cardiaca", "volumen-entrenamiento", "ritmo-series-entrenamiento"],
    },
    {
        "slug": "peso-mochila-senderismo",
        "titulo": "Calculadora del peso máximo de la mochila de senderismo",
        "titulo_seo": "Cuánto debe pesar la mochila de montaña según tu peso",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el peso máximo recomendado de tu mochila de senderismo o de travesía según tu peso corporal y comprueba si la tuya va demasiado cargada.",
        "palabras": ["peso mochila senderismo", "cuanto debe pesar la mochila", "peso maximo mochila montaña", "mochila trekking peso corporal", "peso mochila travesia", "mochila camino de santiago peso"],
        "intro": "Pon tu peso, el tipo de salida y, si quieres, lo que pesa tu mochila cargada (con el agua y la comida).",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso corporal", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "tipo", "etiqueta": "Tipo de salida", "tipo": "opciones", "valor": "dia",
             "opciones": [("dia", "Excursión de un día"), ("refugio", "Varios días durmiendo en refugios o albergues (Camino de Santiago)"), ("acampada", "Travesía con tienda y comida")]},
            {"id": "mochila", "etiqueta": "Peso de tu mochila cargada (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "kg",
             "ayuda": "Déjalo a 0 si no la has pesado. Recuerda: cada litro de agua pesa 1 kg."},
        ],
        "calculo": r"""
if (!(v.peso > 20)) return "Pon tu peso corporal en kilos.";
var lim = { dia: [0.05, 0.10], refugio: [0.08, 0.10], acampada: [0.15, 0.20] }[v.tipo];
var res = [["Peso máximo recomendado", v.peso * lim[1], "num"],
           ["Peso ideal (ligero)", v.peso * lim[0], "num"],
           ["Máximo sobre tu peso", lim[1] * 100, "pct"]];
if (v.mochila > 0) {
  var p = v.mochila / v.peso * 100;
  res.push(["Tu mochila sobre tu peso", p, "pct"]);
  var ver;
  if (p <= lim[1] * 100) ver = "Bien: está dentro de lo recomendado.";
  else if (p <= 25) ver = "Pesada: te sobran unos " + (v.mochila - v.peso * lim[1]).toFixed(1).replace(".", ",") + " kg. Revisa lo que llevas «por si acaso».";
  else ver = "Demasiado pesada: más de un 25 % de tu peso cansa mucho, cuesta mantener el equilibrio y castiga rodillas y espalda.";
  res.push(["Valoración", ver, "texto"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usa la regla práctica más extendida en montañismo: el peso de la mochila se mide como <strong>porcentaje de tu peso corporal</strong>.</p>
<ul>
<li><strong>Excursión de un día</strong>: lo ideal es un 5 % y el máximo, un 10 %.</li>
<li><strong>Varios días en refugios o albergues</strong> (como el Camino de Santiago): no pasar del 10 %.</li>
<li><strong>Travesía con tienda, saco y comida</strong>: lo ideal es un 15 % y el máximo recomendable, un 20 %.</li>
</ul>
<code class="formula">peso máximo = peso corporal · porcentaje máximo</code>
<h2>Ejemplo</h2>
<p>Si pesas 70 kg, para una excursión de un día tu mochila no debería pasar de <strong>7 kg</strong> con el agua incluida; para una travesía con tienda, de unos 14 kg.</p>
<p>Es una orientación para adultos sanos. Si tienes problemas de espalda o de rodillas, o no estás acostumbrado, quédate por debajo. Para los niños, la mochila no debería pasar del 10 % de su peso.</p>
""",
        "faq": [
            ("¿Cuánto debe pesar la mochila para el Camino de Santiago?", "Como mucho un 10 % de tu peso: unos 7 kg si pesas 70 kg. Se duerme en albergues y se puede comprar comida por el camino, así que no hace falta cargar mucho."),
            ("¿Cómo bajo el peso de la mochila?", "Empieza por las tres cosas más pesadas: mochila, saco y tienda. Después, lleva solo la ropa de una muda, rellena el agua en fuentes seguras en vez de cargar mucha y deja los «por si acaso»."),
            ("¿Cómo se coloca una mochila pesada?", "Lo más pesado, pegado a la espalda y a la altura de los omóplatos. El cinturón de cadera debe llevar la mayor parte del peso, no los hombros."),
        ],
        "relacionadas": ["desnivel-tiempo-ruta", "hidratacion-deporte", "marcha-nordica-pasos"],
    },
    {
        "slug": "desarrollo-bicicleta",
        "titulo": "Calculadora de desarrollo y velocidad de la bicicleta",
        "titulo_seo": "Desarrollo de la bici: metros por pedalada y velocidad según plato y piñón",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula los metros que avanzas por pedalada, la relación de marcha y la velocidad según el plato, el piñón, la rueda y la cadencia de tu bicicleta.",
        "palabras": ["desarrollo bicicleta", "calculadora desarrollo bici", "plato piñon velocidad", "metros por pedalada", "relacion de transmision bici", "velocidad cadencia bicicleta"],
        "intro": "Pon los dientes del plato y del piñón, elige la rueda y la cadencia (pedaladas por minuto).",
        "campos": [
            {"id": "plato", "etiqueta": "Dientes del plato", "valor": 50, "paso": 1, "min": 1},
            {"id": "pinon", "etiqueta": "Dientes del piñón", "valor": 17, "paso": 1, "min": 1},
            {"id": "rueda", "etiqueta": "Rueda", "tipo": "opciones", "valor": "2105",
             "opciones": [("2096", "Carretera 700×23C"), ("2105", "Carretera 700×25C"), ("2136", "Carretera o gravel 700×28C"), ("2155", "Gravel 700×35C"), ("2035", "Montaña 26×2,1"), ("2180", "Montaña 27,5×2,25"), ("2325", "Montaña 29×2,25"), ("1590", "Plegable 20×1,5")]},
            {"id": "cad", "etiqueta": "Cadencia", "valor": 90, "paso": "any", "min": 0, "unidad": "rpm"},
        ],
        "calculo": r"""
if (!(v.plato >= 1) || !(v.pinon >= 1)) return "Pon los dientes del plato y del piñón.";
var c = Number(v.rueda) / 1000;
var rel = v.plato / v.pinon;
var des = rel * c;
var kmh = des * v.cad * 60 / 1000;
var pulg = rel * c / Math.PI / 0.0254;
return [["Desarrollo (metros por pedalada)", des, "num"],
        ["Relación de marcha", rel, "num"],
        ["Velocidad a " + v.cad + " rpm (km/h)", kmh, "num"],
        ["Desarrollo en pulgadas (gear inches)", pulg, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada vuelta de los pedales hace girar la rueda tantas veces como dientes tiene el plato dividido entre los del piñón (la <strong>relación de marcha</strong>). Multiplicada por la circunferencia de la rueda da el <strong>desarrollo</strong>, los metros que avanzas por pedalada:</p>
<code class="formula">desarrollo = (plato / piñón) · circunferencia de la rueda</code>
<code class="formula">velocidad (km/h) = desarrollo · cadencia · 60 / 1000</code>
<p>Las circunferencias son medidas típicas de cada medida de cubierta (por ejemplo, 2105 mm para una 700×25C). Las «gear inches» son la forma anglosajona: el diámetro de una rueda equivalente de una bicicleta antigua de piñón fijo.</p>
<h2>Ejemplo</h2>
<p>Con un plato de 50, un piñón de 17 y una rueda 700×25C: relación 2,94 y desarrollo de 2,94 · 2,105 ≈ <strong>6,19 m</strong> por pedalada. A 90 rpm vas a unos <strong>33,4 km/h</strong>.</p>
""",
        "faq": [
            ("¿Qué cadencia es la más eficiente?", "La mayoría de ciclistas aficionados rinden bien entre 80 y 95 rpm en llano. En subida es normal bajar a 70–80 rpm. Pedalear muy despacio con un desarrollo duro carga más las rodillas."),
            ("¿Qué desarrollo uso para subir puertos?", "Para pendientes del 8–10 % un aficionado suele ir cómodo con un desarrollo de unos 2,5 m o menos (por ejemplo, 34×28 con rueda de carretera ≈ 2,6 m). Cuanto más pesado seas o menos entrenado estés, más corto."),
            ("¿Cómo mido mi rueda exacta?", "Marca el suelo en el punto en que la válvula está abajo, empuja la bici una vuelta completa con tu peso encima y mide la distancia hasta la siguiente vez que la válvula está abajo."),
        ],
        "relacionadas": ["calorias-ciclismo", "talla-bicicleta", "ftp-zonas-potencia"],
    },
    {
        "slug": "puntuacion-decatlon",
        "titulo": "Calculadora de puntos de decatlón",
        "titulo_seo": "Calcular los puntos de cada prueba del decatlón con las tablas oficiales",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Convierte tu marca en cada prueba del decatlón masculino en puntos con las fórmulas de World Athletics y suma tu total.",
        "palabras": ["puntos decatlon", "calculadora decatlon", "tabla puntuacion decatlon", "puntuacion pruebas combinadas", "puntos 100 metros decatlon", "world athletics puntos"],
        "intro": "Elige la prueba y escribe tu marca: segundos para las carreras (los 1500 m también en segundos, por ejemplo 4:30 = 270), metros para los lanzamientos y saltos.",
        "campos": [
            {"id": "p", "etiqueta": "Prueba", "tipo": "opciones", "valor": "100",
             "opciones": [("100", "100 m"), ("lon", "Salto de longitud"), ("pes", "Lanzamiento de peso"), ("alt", "Salto de altura"), ("400", "400 m"), ("110", "110 m vallas"), ("dis", "Lanzamiento de disco"), ("pert", "Salto con pértiga"), ("jab", "Lanzamiento de jabalina"), ("1500", "1500 m")]},
            {"id": "m", "etiqueta": "Marca (segundos)", "valor": 11, "paso": "any", "min": 0,
             "segun": {"p": {"100": "Marca (segundos)", "400": "Marca (segundos)", "110": "Marca (segundos)", "1500": "Marca (segundos)", "lon": "Marca (metros)", "pes": "Marca (metros)", "alt": "Marca (metros)", "dis": "Marca (metros)", "pert": "Marca (metros)", "jab": "Marca (metros)"}}},
        ],
        "calculo": r"""
var t = { "100": [25.4347, 18, 1.81, "c"], "400": [1.53775, 82, 1.81, "c"], "110": [5.74352, 28.5, 1.92, "c"], "1500": [0.03768, 480, 1.85, "c"],
  lon: [0.14354, 220, 1.4, "s"], alt: [0.8465, 75, 1.42, "s"], pert: [0.2797, 100, 1.35, "s"],
  pes: [12.91, 1.5, 1.05, "l"], dis: [12.91, 4, 1.1, "l"], jab: [10.14, 7, 1.08, "l"] }[v.p];
if (!(v.m > 0)) return "Escribe tu marca.";
var x;
if (t[3] === "c") x = t[1] - v.m;
else if (t[3] === "s") x = v.m * 100 - t[1];
else x = v.m - t[1];
var pts = x > 0 ? Math.floor(t[0] * Math.pow(x, t[2])) : 0;
var res = [["Puntos", pts, "int"]];
res.push(["Referencia", "Unos 1000 puntos por prueba es nivel internacional; un decatleta de élite suma más de 8500 en total.", "texto"]);
if (pts === 0) res.push(["Aviso", "Con esa marca la tabla da 0 puntos. Revisa la unidad: carreras en segundos, saltos y lanzamientos en metros.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>World Athletics (antes IAAF) puntúa cada prueba de las combinadas con una fórmula de tres constantes A, B y C, distintas para cada prueba. Los puntos se redondean siempre hacia abajo:</p>
<ul>
<li><strong>Carreras</strong>: puntos = A · (B − T)<sup>C</sup>, con T en segundos.</li>
<li><strong>Saltos</strong>: puntos = A · (M − B)<sup>C</sup>, con M en centímetros.</li>
<li><strong>Lanzamientos</strong>: puntos = A · (D − B)<sup>C</sup>, con D en metros.</li>
</ul>
<p>Las constantes son las de las tablas de puntuación de pruebas combinadas que World Athletics usa desde 1985 para el decatlón masculino.</p>
<h2>Ejemplo</h2>
<p>Unos 100 m en 11,00 s: 25,4347 · (18 − 11)<sup>1,81</sup> = 25,4347 · 33,82 ≈ <strong>861 puntos</strong>. Unos 100 m en 10,00 s dan 1096 puntos.</p>
<p>Las tablas oficiales usan cronometraje eléctrico. Si tu marca es manual, en competición se le suman 0,24 s en los 100 m y 110 m vallas y 0,14 s en los 400 m.</p>
""",
        "faq": [
            ("¿Cuántos puntos tiene el récord del mundo de decatlón?", "Lo tiene Kevin Mayer con 9126 puntos, logrados en 2018. Superar los 8000 puntos ya es nivel internacional."),
            ("¿Vale para el heptatlón femenino?", "No: el heptatlón tiene sus propias constantes y pruebas (100 m vallas, 200 m, 800 m…), aunque la fórmula es la misma."),
            ("¿En qué orden se hacen las pruebas?", "Primer día: 100 m, longitud, peso, altura y 400 m. Segundo día: 110 m vallas, disco, pértiga, jabalina y 1500 m."),
        ],
        "relacionadas": ["ritmo-series-entrenamiento", "prediccion-tiempo-maraton", "puntuacion-elo"],
    },
    {
        "slug": "swolf-natacion",
        "titulo": "Calculadora de SWOLF en natación",
        "titulo_seo": "Calcular el SWOLF: eficiencia de tu brazada en la piscina",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu SWOLF, el índice de eficiencia de la natación que suma los segundos y las brazadas de cada largo, y la distancia que avanzas por brazada.",
        "palabras": ["swolf", "swolf natacion", "calcular swolf", "eficiencia brazada", "brazadas por largo", "distancia por brazada natacion"],
        "intro": "Pon lo que tardas en un largo y las brazadas que das (cuenta cada mano que entra en el agua), y el tamaño de la piscina.",
        "campos": [
            {"id": "seg", "etiqueta": "Tiempo de un largo", "valor": 25, "paso": "any", "min": 0, "unidad": "s"},
            {"id": "braz", "etiqueta": "Brazadas en ese largo", "valor": 18, "paso": 1, "min": 0},
            {"id": "pisc", "etiqueta": "Piscina", "tipo": "opciones", "valor": "25",
             "opciones": [("25", "25 metros"), ("50", "50 metros")]},
        ],
        "calculo": r"""
if (!(v.seg > 0) || !(v.braz > 0)) return "Pon el tiempo y las brazadas de un largo.";
var L = Number(v.pisc);
var sw = v.seg + v.braz;
var res = [["SWOLF", sw, "num"],
           ["Distancia por brazada (m)", L / v.braz, "num"],
           ["Ritmo por 100 m", (function (s) { var m = Math.floor(s / 60), r = Math.round(s - m * 60); if (r === 60) { m++; r = 0; } return m + ":" + (r < 10 ? "0" : "") + r; })(v.seg * 100 / L), "texto"],
           ["Brazadas por minuto", v.braz / v.seg * 60, "num"]];
if (L === 50) res.push(["SWOLF equivalente en 25 m (aprox.)", sw / 2, "num"]);
return res;
""",
        "explicacion": """
<h2>Qué es el SWOLF</h2>
<p>El SWOLF (de <em>swim</em> y <em>golf</em>) mide la eficiencia: como en el golf, <strong>cuanto más bajo, mejor</strong>. Es la suma de los segundos que tardas en un largo y las brazadas que das en él:</p>
<code class="formula">SWOLF = segundos del largo + brazadas del largo</code>
<p>Si nadas más rápido con las mismas brazadas, o igual de rápido con menos brazadas, el SWOLF baja. También se calcula la <strong>distancia por brazada</strong> (metros del largo / brazadas) y el ritmo por 100 m.</p>
<h2>Ejemplo</h2>
<p>Un largo de 25 m en 25 segundos con 18 brazadas: SWOLF = 25 + 18 = <strong>43</strong>. Avanzas 1,39 m por brazada y nadas a 1:40 por 100 m.</p>
<p>Solo tiene sentido comparar tu SWOLF contigo mismo, en el mismo estilo y la misma piscina: una persona alta da menos brazadas y saca mejor SWOLF sin ser más eficiente.</p>
""",
        "faq": [
            ("¿Qué es un buen SWOLF?", "En crol y piscina de 25 m, un nadador aficionado suele estar entre 40 y 50; uno entrenado, entre 30 y 40, y los de élite por debajo de 30. Lo importante es que el tuyo baje con el tiempo."),
            ("¿Cuento las brazadas de un brazo o de los dos?", "De los dos: cada vez que una mano entra en el agua es una brazada. Algunos relojes cuentan solo un brazo; si comparas con tu reloj, usa el mismo criterio."),
            ("¿Cuenta el impulso de la pared?", "Sí, el tiempo es el del largo completo. Un buen deslizamiento después del viraje baja el SWOLF, por eso en piscina de 50 m sale más alto."),
        ],
        "relacionadas": ["ritmo-natacion", "cadencia-zancada", "tiempo-triatlon"],
    },
    {
        "slug": "puntos-dots-powerlifting",
        "titulo": "Calculadora de puntos DOTS de powerlifting",
        "titulo_seo": "Puntos DOTS: compara tu total de powerlifting con el de otros pesos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tus puntos DOTS de powerlifting a partir de tu peso corporal y tu total en sentadilla, press de banca y peso muerto, para hombres y mujeres.",
        "palabras": ["dots powerlifting", "calculadora dots", "puntos dots", "coeficiente powerlifting", "wilks calculadora", "comparar fuerza peso corporal"],
        "intro": "Pon tu peso corporal y tu total: la suma de tu mejor sentadilla, press de banca y peso muerto.",
        "campos": [
            {"id": "sexo", "etiqueta": "Sexo", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
            {"id": "peso", "etiqueta": "Peso corporal", "valor": 80, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "total", "etiqueta": "Total (sentadilla + banca + peso muerto)", "valor": 500, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.peso > 0) || !(v.total > 0)) return "Pon tu peso corporal y tu total.";
var k = v.sexo === "h" ? [-307.75076, 24.0900756, -0.1918759221, 0.0007391293, -0.000001093] : [-57.96288, 13.6175032, -0.1126655495, 0.0005158568, -0.0000010706];
var x = v.sexo === "h" ? Math.min(Math.max(v.peso, 40), 210) : Math.min(Math.max(v.peso, 40), 150);
var den = k[0] + k[1] * x + k[2] * x * x + k[3] * Math.pow(x, 3) + k[4] * Math.pow(x, 4);
var coef = 500 / den;
var d = v.total * coef;
var niv = d < 200 ? "Principiante" : d < 300 ? "Intermedio" : d < 400 ? "Avanzado" : d < 500 ? "Muy avanzado, nivel de competición nacional" : "Élite internacional";
return [["Puntos DOTS", d, "num"],
        ["Coeficiente DOTS", coef, "num"],
        ["Total sobre tu peso", v.total / v.peso, "num"],
        ["Nivel orientativo", niv, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un levantador pesado mueve más kilos que uno ligero, así que el total no sirve para compararlos. El coeficiente <strong>DOTS</strong> corrige el total según el peso corporal con un polinomio de cuarto grado, distinto para hombres y mujeres:</p>
<code class="formula">DOTS = total · 500 / (a + b·p + c·p² + d·p³ + e·p⁴)</code>
<p>Para hombres: a = −307,75076, b = 24,0900756, c = −0,1918759221, d = 0,0007391293 y e = −0,000001093. Para mujeres: a = −57,96288, b = 13,6175032, c = −0,1126655495, d = 0,0005158568 y e = −0,0000010706. El peso se limita a 40–210 kg en hombres y 40–150 kg en mujeres, como en la fórmula original.</p>
<h2>Ejemplo</h2>
<p>Un hombre de 80 kg con un total de 500 kg: el denominador vale unos 725, el coeficiente 0,690 y sus puntos DOTS, unos <strong>345</strong>.</p>
<p>Los niveles son orientativos para levantamientos en competición sin equipo (raw).</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre DOTS y Wilks?", "Los dos corrigen el total por el peso corporal. El DOTS es más reciente y se considera más justo entre categorías; muchas federaciones lo usan ahora para elegir al mejor levantador absoluto."),
            ("¿Cuántos puntos DOTS es un buen nivel?", "Como orientación, por encima de 300 ya es un nivel avanzado de gimnasio y por encima de 400 se compite bien a nivel nacional. Los campeones del mundo superan los 550–600."),
            ("¿Puedo usarlo para un solo ejercicio?", "Se puede calcular, pero está pensado para el total de los tres. Con un solo ejercicio solo sirve para compararte con otros en ese mismo ejercicio."),
        ],
        "relacionadas": ["una-repeticion-maxima", "porcentajes-1rm", "vatios-por-kilo"],
    },
    {
        "slug": "escalada-grados-conversion",
        "titulo": "Conversor de grados de escalada: francés, UIAA, YDS y británico",
        "titulo_seo": "Equivalencia de grados de escalada: francés, UIAA, YDS y británico",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Escribe un grado de escalada deportiva (6a+, VII-, 5.10b…) y mira su equivalencia en la escala francesa, UIAA, americana (YDS) y británica técnica.",
        "palabras": ["equivalencia grados escalada", "conversor grados escalada", "grado frances a yds", "grado uiaa", "6a escalada equivale", "tabla grados escalada", "5.10 escalada"],
        "intro": "Escribe el grado tal como lo ves en la reseña: francés (6a+), UIAA en números romanos (VII-) o americano YDS (5.10b). La calculadora detecta la escala sola.",
        "campos": [
            {"id": "g", "etiqueta": "Grado de la vía", "tipo": "texto", "valor": "6a+", "ejemplo": "Por ejemplo: 6a+, 7b, VII-, VIII+, 5.10b o 5.12a"},
        ],
        "calculo": r"""
var T = [["3","III","5.3","—"],["4a","IV-","5.4","—"],["4b","IV","5.5","4a"],["4c","IV+","5.6","4a"],
 ["5a","V","5.7","4b"],["5b","V+","5.8","4c"],["5c","VI-","5.9","5a"],["6a","VI","5.10a","5a"],
 ["6a+","VI+","5.10b","5b"],["6b","VII-","5.10c","5b"],["6b+","VII","5.10d","5c"],["6c","VII+","5.11a","5c"],
 ["6c+","VIII-","5.11b","6a"],["7a","VIII","5.11d","6a"],["7a+","VIII+","5.12a","6a"],["7b","IX-","5.12b","6b"],
 ["7b+","IX-","5.12c","6b"],["7c","IX","5.12d","6b"],["7c+","IX+","5.13a","6c"],["8a","X-","5.13b","6c"],
 ["8a+","X","5.13c","6c"],["8b","X+","5.13d","7a"],["8b+","XI-","5.14a","7a"],["8c","XI","5.14b","7a"],
 ["8c+","XI+","5.14c","7b"],["9a","XI+","5.14d","7b"],["9a+","XII-","5.15a","7b"],["9b","XII","5.15b","7b"],
 ["9b+","XII+","5.15c","7b"],["9c","XIII-","5.15d","7b"]];
var g = String(v.g || "").trim().toLowerCase().replace(/\s+/g, "").replace("−", "-");
if (!g) return "Escribe un grado, por ejemplo 6a+, VII- o 5.10b.";
var filas = [], escala = "";
var yv = function (s) { var m = /^5\.(\d{1,2})([abcd])?$/.exec(s); if (!m) return NaN; var n = Number(m[1]); return n + (m[2] ? "abcd".indexOf(m[2]) * 0.25 : (n >= 10 ? 0.375 : 0)); };
if (/^5\.\d/.test(g)) {
  escala = "americana (YDS)";
  var x = yv(g); if (isNaN(x)) return "No reconozco ese grado YDS. Escríbelo como 5.9, 5.10a o 5.12c.";
  var mejor = 1e9;
  for (var i = 0; i < T.length; i++) { var d = Math.abs(yv(T[i][2]) - x); if (d < mejor - 1e-9) { mejor = d; filas = [T[i]]; } else if (Math.abs(d - mejor) < 1e-9) filas.push(T[i]); }
} else if (/^[ivx]+[+-]?$/.test(g)) {
  escala = "UIAA";
  for (var i = 0; i < T.length; i++) if (T[i][1].toLowerCase() === g) filas.push(T[i]);
  if (!filas.length) { var base = g.replace(/[+-]$/, ""); for (var i = 0; i < T.length; i++) if (T[i][1].toLowerCase().replace(/[+-]$/, "") === base) filas.push(T[i]); }
} else {
  escala = "francesa";
  for (var i = 0; i < T.length; i++) if (T[i][0] === g) filas.push(T[i]);
  if (!filas.length && /^[3-9]$/.test(g)) for (var i = 0; i < T.length; i++) if (T[i][0].charAt(0) === g) filas.push(T[i]);
}
if (!filas.length) return "No reconozco ese grado. Escribe un grado francés (6a+), UIAA (VII-) o YDS (5.10b), entre el 3 y el 9c.";
var une = function (k) { var u = []; for (var i = 0; i < filas.length; i++) if (u.indexOf(filas[i][k]) < 0) u.push(filas[i][k]); return u.join(" / "); };
return [["Grado francés", une(0), "texto"], ["UIAA", une(1), "texto"], ["Americano (YDS)", une(2), "texto"],
        ["Británico técnico (aprox.)", une(3), "texto"], ["Escala detectada", escala, "texto"]];
""",
        "explicacion": """
<h2>Las escalas más usadas</h2>
<ul>
<li><strong>Francesa:</strong> la de la escalada deportiva en España y casi toda Europa. Va de 3 a 9c, con letras a, b, c y el signo +.</li>
<li><strong>UIAA:</strong> números romanos con + y −. Se usa mucho en Alemania, Austria y en vías clásicas de montaña.</li>
<li><strong>YDS (Yosemite Decimal System):</strong> la americana. Las vías de escalada van de 5.0 a 5.15d; desde 5.10 se divide en a, b, c y d.</li>
<li><strong>Británica técnica:</strong> 4a, 4b, 5a… mide el paso más difícil. En el Reino Unido se combina con un grado de compromiso (VS, E1, E2…) que depende de los seguros, y que esta tabla no incluye.</li>
</ul>
<h2>Cómo se usa la tabla</h2>
<p>Cada fila agrupa grados de dificultad parecida. Por ejemplo, un <strong>6a+</strong> francés equivale a un VI+ UIAA, a un 5.10b americano y a un 5b británico técnico. Si un grado UIAA o YDS cae entre dos grados franceses, verás los dos (por ejemplo, IX− da 7b / 7b+).</p>
<h2>Son equivalencias aproximadas</h2>
<p>No hay una conversión oficial: cada escala nació en una zona con su roca y su estilo, y las tablas que publican las federaciones y las guías varían medio grado. Úsala para orientarte al escalar en otro país, no como una equivalencia exacta.</p>
""",
        "faq": [
            ("¿Un 6a francés es lo mismo que un 5.10a?", "Aproximadamente sí. En la mayoría de tablas el 6a francés se sitúa entre el 5.9 y el 5.10a americanos, y el VI UIAA."),
            ("¿Sirve para bloque (boulder)?", "No. El bloque tiene sus propias escalas (Fontainebleau, con mayúsculas como 6A, y la V americana) y no equivalen a los grados de vía."),
            ("¿Por qué el grado británico no tiene la E?", "Porque el grado E1, E2… depende de lo expuesta y protegida que sea la vía, no solo de la dificultad del paso. Aquí solo se muestra el grado técnico."),
        ],
        "relacionadas": ["desnivel-tiempo-ruta", "peso-mochila-senderismo", "vatios-por-kilo"],
    },
    {
        "slug": "subida-puerto-ciclismo",
        "titulo": "Calculadora de tiempo de subida a un puerto en bici según tus vatios",
        "titulo_seo": "Tiempo de subida a un puerto en bici: vatios, peso y pendiente",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuánto tardas en subir un puerto en bicicleta según tu potencia en vatios, tu peso, el de la bici, la longitud y la pendiente media.",
        "palabras": ["tiempo subida puerto bici", "calculadora vatios subida", "cuanto tardo en subir un puerto", "velocidad subida ciclismo", "vam ciclismo", "potencia subida puerto"],
        "intro": "Pon la potencia media que puedes mantener en la subida, tu peso y el de la bici, y los datos del puerto (longitud y pendiente media).",
        "campos": [
            {"id": "w", "etiqueta": "Potencia media", "valor": 250, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "mc", "etiqueta": "Tu peso (con ropa y casco)", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "mb", "etiqueta": "Peso de la bici", "valor": 8, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "km", "etiqueta": "Longitud de la subida", "valor": 10, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "p", "etiqueta": "Pendiente media", "valor": 7, "paso": "any", "min": 0, "max": 30, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.w > 0) || !(v.mc > 0) || !(v.km > 0)) return "Pon tu potencia, tu peso y la longitud de la subida.";
if (!(v.p >= 0) || v.p > 30) return "Pon una pendiente media entre 0 y 30 %.";
var m = v.mc + (v.mb > 0 ? v.mb : 0), th = Math.atan(v.p / 100), g = 9.81, crr = 0.005, cda = 0.4, rho = 1.1, ef = 0.975;
var F = m * g * (Math.sin(th) + crr * Math.cos(th)), P = v.w * ef;
var lo = 0, hi = 40;
for (var i = 0; i < 100; i++) { var x = (lo + hi) / 2; if (F * x + 0.5 * rho * cda * x * x * x > P) hi = x; else lo = x; }
var vel = (lo + hi) / 2, t = v.km * 1000 / vel, desn = v.km * 1000 * Math.sin(th);
var h = Math.floor(t / 3600), mi = Math.floor(t % 3600 / 60), s = Math.round(t % 60); if (s === 60) { mi++; s = 0; } if (mi === 60) { h++; mi = 0; }
return [["Tiempo de subida", (h ? h + " h " : "") + mi + " min " + s + " s", "texto"],
        ["Velocidad media (km/h)", vel * 3.6, "num"],
        ["Desnivel aproximado (m)", desn, "int"],
        ["Velocidad de ascenso, VAM (m/h)", desn / t * 3600, "int"],
        ["Tu potencia por kilo (W/kg)", v.w / v.mc, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La potencia que llega a la rueda (descontando un 2,5 % de pérdidas en la transmisión) se gasta en vencer la gravedad, la rodadura y el aire:</p>
<code class="formula">P · 0,975 = v · m · g · (sen θ + Crr · cos θ) + ½ · ρ · CdA · v³</code>
<p>m es tu peso más el de la bici, θ el ángulo de la pendiente, Crr = 0,005 (buen asfalto), CdA = 0,4 m² (postura de subida, manos arriba) y ρ = 1,1 kg/m³ (aire a media montaña). La calculadora busca la velocidad v que cumple la igualdad y divide la distancia entre ella.</p>
<h2>Ejemplo</h2>
<p>Con 250 W, 70 kg de ciclista y 8 kg de bici, en 10 km al 7 %: la gravedad y la rodadura piden unos 57 N, y la velocidad que cuadra es de unos 4,0 m/s (14,4 km/h). La subida se hace en unos <strong>41 minutos y medio</strong>, con una VAM de unos 1.000 m/h.</p>
<h2>Cómo interpretarlo</h2>
<p>En pendientes fuertes casi toda la potencia se va en subir peso, por eso los vatios por kilo mandan. El resultado supone una pendiente constante y sin viento; con rampas irregulares, viento en contra o mal asfalto tardarás algo más.</p>
""",
        "faq": [
            ("¿Qué potencia pongo si no tengo potenciómetro?", "Puedes estimarla con tu FTP: en un puerto de 30 a 60 minutos se suele mantener entre el 90 y el 100 % del FTP. Si no conoces tu FTP, usa tiempos de subidas que ya hayas hecho para ajustar."),
            ("¿Cuánto gano bajando 1 kg de la bici?", "En una subida de 40 minutos al 7 %, cada kilo menos (de bici o de ciclista) ahorra unos 20 a 30 segundos con 250 W."),
            ("¿Qué es la VAM?", "La velocidad de ascenso media: los metros de desnivel que subes en una hora. Los ciclistas aficionados en forma suelen estar entre 800 y 1.200 m/h."),
        ],
        "relacionadas": ["vatios-por-kilo", "ftp-zonas-potencia", "desarrollo-bicicleta", "calorias-ciclismo"],
    },
    {
        "slug": "presion-neumaticos-bicicleta",
        "titulo": "Calculadora de presión de neumáticos de bicicleta según peso y ancho",
        "titulo_seo": "Presión de las ruedas de la bici según tu peso y el ancho de la cubierta",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la presión orientativa de la rueda delantera y trasera de tu bici de carretera o gravel según tu peso, el de la bici y el ancho de la cubierta.",
        "palabras": ["presion neumaticos bicicleta", "presion ruedas bici", "cuanta presion llevar bici", "presion cubierta 28 mm", "psi bicicleta carretera", "presion gravel peso"],
        "intro": "Pon tu peso, el de la bici con lo que lleves encima y el ancho real de las cubiertas. Verás la presión para la rueda delantera y la trasera.",
        "campos": [
            {"id": "mc", "etiqueta": "Tu peso (con ropa)", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "mb", "etiqueta": "Peso de la bici con bidones y bolsas", "valor": 9, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "w", "etiqueta": "Ancho de la cubierta", "valor": 28, "paso": "any", "min": 18, "max": 60, "unidad": "mm"},
            {"id": "rep", "etiqueta": "Reparto del peso", "tipo": "opciones", "valor": "40",
             "opciones": [("40", "Carretera: 40 % delante y 60 % detrás"), ("45", "Gravel o cicloturismo: 45 % y 55 %")]},
        ],
        "calculo": r"""
if (!(v.mc > 0) || !(v.w > 0)) return "Pon tu peso y el ancho de la cubierta.";
if (v.w < 20 || v.w > 50) return "La fórmula vale para cubiertas de 20 a 50 mm de ancho (carretera y gravel).";
var tot = v.mc + (v.mb > 0 ? v.mb : 0), fd = Number(v.rep) / 100, lb = 2.20462;
var psi = function (kg) { return 600 * kg * lb / (v.w * v.w) + 0.75 * v.w - 25; };
var d = psi(tot * fd), t = psi(tot * (1 - fd));
return [["Rueda trasera (psi)", t, "int"], ["Rueda trasera (bar)", t * 0.0689476, "num"],
        ["Rueda delantera (psi)", d, "int"], ["Rueda delantera (bar)", d * 0.0689476, "num"],
        ["Peso total sobre las ruedas (kg)", tot, "num"]];
""",
        "explicacion": """
<h2>De dónde sale la presión</h2>
<p>El método clásico es el de Frank Berto: elegir la presión con la que la cubierta se aplasta un 15 % de su altura con el peso que soporta. Así rueda bien, agarra y no pellizca la cámara. Su tabla se resume en esta fórmula aproximada:</p>
<code class="formula">presión (psi) = 600 · carga (lb) / ancho² (mm) + 0,75 · ancho − 25</code>
<p>La carga de cada rueda es el peso total (ciclista y bici) por su reparto: en carretera, alrededor de un 40 % delante y un 60 % detrás. 1 kg son 2,2046 lb y 1 psi son 0,0689 bar.</p>
<h2>Ejemplo</h2>
<p>75 kg de ciclista y 9 kg de bici son 84 kg. Detrás van 50,4 kg (111 lb); con cubiertas de 28 mm: 600 · 111 / 784 + 21 − 25 = <strong>81 psi (5,6 bar)</strong>. Delante, con 33,6 kg (74 lb), salen unos 53 psi (3,6 bar).</p>
<h2>Cómo ajustarla</h2>
<p>Es un punto de partida. Las cubiertas tubeless y las llantas anchas modernas suelen ir bien con un 10-15 % menos; en asfalto roto o con lluvia, baja algo más. No pases nunca de la presión máxima marcada en la cubierta ni en la llanta.</p>
""",
        "faq": [
            ("¿Por qué detrás va más presión?", "Porque la rueda trasera soporta más peso: en una bici de carretera, alrededor del 60 % del total."),
            ("¿Vale para tubeless?", "Sí como referencia, pero sin cámara no hay riesgo de pellizco y se suele rodar un 10-15 % por debajo, con más comodidad y agarre."),
            ("¿Vale para bicis de montaña?", "No del todo: con cubiertas de más de 2 pulgadas (unos 50 mm) se usan presiones mucho más bajas, que dependen del terreno y del tipo de carcasa."),
        ],
        "relacionadas": ["desarrollo-bicicleta", "calorias-ciclismo", "subida-puerto-ciclismo"],
    },
    {
        "slug": "salto-vertical-potencia",
        "titulo": "Calculadora de potencia de piernas con el salto vertical (fórmula de Sayers)",
        "titulo_seo": "Potencia del salto vertical: fórmulas de Sayers y Lewis",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la potencia máxima de tus piernas en vatios a partir de la altura de tu salto vertical y tu peso, con las fórmulas de Sayers y de Lewis.",
        "palabras": ["potencia salto vertical", "formula sayers", "salto vertical vatios", "potencia piernas salto", "test salto vertical", "formula lewis salto"],
        "intro": "Mide cuántos centímetros subes en un salto vertical con contramovimiento (el típico salto de pie, bajando un poco antes de saltar) y pon tu peso.",
        "campos": [
            {"id": "h", "etiqueta": "Altura del salto", "valor": 40, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "m", "etiqueta": "Tu peso", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.h > 0) || !(v.m > 0)) return "Pon la altura del salto en centímetros y tu peso.";
if (v.h > 120) return "Revisa la altura: pon los centímetros que sube tu cuerpo, no la altura que alcanzas con la mano.";
var say = 60.7 * v.h + 45.3 * v.m - 2055, lew = Math.sqrt(4.9) * v.m * Math.sqrt(v.h / 100) * 9.81;
if (!(say > 0)) return "Con estos datos la fórmula de Sayers no da un resultado válido. Revisa la altura y el peso.";
return [["Potencia máxima, Sayers (W)", say, "int"], ["Potencia por kilo, Sayers (W/kg)", say / v.m, "num"],
        ["Potencia media, Lewis (W)", lew, "int"], ["Velocidad de despegue (m/s)", Math.sqrt(2 * 9.81 * v.h / 100), "num"]];
""",
        "explicacion": """
<h2>Las fórmulas</h2>
<p>Sayers y sus colaboradores (1999) ajustaron con plataformas de fuerza una ecuación que estima la potencia pico de las piernas a partir del salto y el peso. La fórmula de Lewis, más antigua, da una potencia media del despegue y sale mucho más baja:</p>
<code class="formula">Sayers: P (W) = 60,7 · altura (cm) + 45,3 · peso (kg) − 2.055<br>Lewis: P (W) = √4,9 · peso · √altura (m) · 9,81</code>
<h2>Ejemplo</h2>
<p>Con un salto de 40 cm y 75 kg: Sayers da 60,7 · 40 + 45,3 · 75 − 2.055 = <strong>3.771 W</strong>, unos 50 W/kg. Lewis da √4,9 · 75 · √0,40 · 9,81 = 1.030 W. La velocidad al despegar es √(2 · 9,81 · 0,40) = 2,8 m/s.</p>
<h2>Cómo interpretarlo</h2>
<p>Usa siempre la misma fórmula y el mismo tipo de salto para comparar tu evolución. Como referencia orientativa, en adultos activos un salto con contramovimiento de 30 a 40 cm es habitual en hombres y de 20 a 30 cm en mujeres; los deportistas de saltos y velocidad superan a menudo los 50 cm.</p>
""",
        "faq": [
            ("¿Cómo mido la altura del salto?", "Lo más fácil es con una app que cronometra el tiempo de vuelo en vídeo o con una alfombra de contacto. También puedes marcar en la pared hasta dónde llegas de pie y saltando, y restar."),
            ("¿Por qué Lewis da mucho menos que Sayers?", "Porque miden cosas distintas: Sayers estima la potencia pico (el instante de máximo empuje) y Lewis una potencia media. No se deben mezclar."),
            ("¿Puedo usar el salto con impulso de brazos?", "La fórmula de Sayers se hizo con saltos con contramovimiento. Si balanceas los brazos saltarás más y la potencia saldrá algo inflada."),
        ],
        "relacionadas": ["vatios-por-kilo", "una-repeticion-maxima", "indice-masa-libre-grasa"],
    },
    {
        "slug": "ritmo-carrera-desnivel",
        "titulo": "Calculadora de ritmo equivalente en llano para carreras con desnivel",
        "titulo_seo": "Ritmo equivalente en llano con desnivel: kilómetros esfuerzo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Convierte tu tiempo en una carrera de trail o con cuestas en kilómetros esfuerzo y en el ritmo equivalente que llevarías en llano.",
        "palabras": ["ritmo equivalente llano", "kilometros esfuerzo", "km esfuerzo trail", "ritmo con desnivel", "ritmo trail running", "desnivel positivo ritmo"],
        "intro": "Pon la distancia, el desnivel positivo acumulado y el tiempo que tardaste (o el que quieres hacer). Verás tu ritmo real y el que equivale en llano.",
        "campos": [
            {"id": "km", "etiqueta": "Distancia", "valor": 21, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "d", "etiqueta": "Desnivel positivo acumulado", "valor": 1000, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "h", "etiqueta": "Horas", "valor": 2, "paso": 1, "min": 0, "unidad": "h"},
            {"id": "mi", "etiqueta": "Minutos", "valor": 30, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s", "etiqueta": "Segundos", "valor": 0, "paso": 1, "min": 0, "unidad": "s"},
        ],
        "calculo": r"""
var t = (v.h || 0) * 3600 + (v.mi || 0) * 60 + (v.s || 0), d = v.d > 0 ? v.d : 0;
if (!(v.km > 0) || !(t > 0)) return "Pon la distancia y el tiempo.";
var ke = v.km + d / 100;
var r = function (sk) { var x = Math.round(sk), m = Math.floor(x / 60), s = x % 60; return m + ":" + (s < 10 ? "0" : "") + s + " min/km"; };
var hms = function (x) { x = Math.round(x); var h = Math.floor(x / 3600), m = Math.floor(x % 3600 / 60), s = x % 60; return (h ? h + ":" + (m < 10 ? "0" : "") : "") + m + ":" + (s < 10 ? "0" : "") + s; };
return [["Ritmo equivalente en llano", r(t / ke), "texto"], ["Kilómetros esfuerzo", ke, "num"],
        ["Tu ritmo real", r(t / v.km), "texto"],
        ["Tiempo equivalente para la misma distancia en llano", hms(t / ke * v.km), "texto"],
        ["Desnivel por kilómetro (m/km)", d / v.km, "int"]];
""",
        "explicacion": """
<h2>Los kilómetros esfuerzo</h2>
<p>En trail se compara la dureza de carreras distintas sumando a la distancia un kilómetro por cada 100 metros de desnivel positivo. Es el criterio que usa la ITRA (la asociación internacional de trail running) para clasificar las carreras:</p>
<code class="formula">km esfuerzo = km + desnivel positivo (m) / 100<br>ritmo equivalente en llano = tiempo / km esfuerzo</code>
<h2>Ejemplo</h2>
<p>Una carrera de 21 km con 1.000 m de desnivel positivo son 21 + 10 = <strong>31 km esfuerzo</strong>. Si tardas 2 h 30 min (150 minutos), tu ritmo real es de 7:09 min/km, pero el equivalente en llano es 150 / 31 = <strong>4:50 min/km</strong>: en una carrera llana de 21 km harías unas 1:41:36.</p>
<h2>Limitaciones</h2>
<p>Es una regla sencilla: no tiene en cuenta las bajadas técnicas, la altitud, el barro ni el calor, que pueden ralentizarte mucho. Sirve para comparar carreras y planificar ritmos, no para predecir un tiempo exacto.</p>
""",
        "faq": [
            ("¿Y el desnivel negativo?", "La regla de la ITRA solo suma el positivo. Las bajadas cuestan menos energía, aunque en terreno técnico también te frenan."),
            ("¿Sirve para planificar una carrera de montaña?", "Sí: divide tu tiempo objetivo entre los km esfuerzo de la carrera y compáralo con tu ritmo en llano para ver si es realista."),
            ("¿Qué desnivel es mucho?", "Por encima de 50 m por kilómetro la carrera ya es claramente de montaña; por encima de 80-100 m/km hay muchos tramos en los que casi todo el mundo camina."),
        ],
        "relacionadas": ["desnivel-tiempo-ruta", "prediccion-tiempo-maraton", "ritmo-series-entrenamiento"],
    },
    {
        "slug": "tiempo-paso-ironman",
        "titulo": "Calculadora de tiempos de paso de un Ironman o medio Ironman",
        "titulo_seo": "Tiempos de paso y hora de llegada en un Ironman o un 70.3",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula a qué hora saldrás del agua, de la bici y llegarás a meta en un Ironman o un medio Ironman según tus ritmos, y el margen sobre los cierres de control.",
        "palabras": ["tiempos de paso ironman", "hora de llegada ironman", "calculadora ironman", "corte natacion ironman", "tiempo de corte 70.3", "plan de carrera ironman", "split ironman"],
        "intro": "Elige la distancia, pon la hora de salida y tus ritmos previstos. Los tiempos de corte (desde tu salida) vienen con los habituales, pero cada prueba fija los suyos en su guía del atleta: cámbialos si son distintos.",
        "campos": [
            {"id": "dist", "etiqueta": "Distancia", "tipo": "opciones", "valor": "ironman",
             "opciones": [("ironman", "Ironman (3,8 km / 180 km / 42,2 km)"), ("medio", "Medio Ironman 70.3 (1,9 km / 90 km / 21,1 km)")]},
            {"id": "hs", "etiqueta": "Hora de salida", "tipo": "texto", "valor": "07:00", "ejemplo": "07:00"},
            {"id": "nm", "etiqueta": "Ritmo de natación: minutos por 100 m", "valor": 2, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "ns", "etiqueta": "Ritmo de natación: segundos", "valor": 10, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "t1", "etiqueta": "Transición 1 (agua a bici)", "valor": 8, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "vb", "etiqueta": "Velocidad media en bici", "valor": 28, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "t2", "etiqueta": "Transición 2 (bici a carrera)", "valor": 5, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "cm", "etiqueta": "Ritmo de carrera: minutos por km", "valor": 6, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "cs", "etiqueta": "Ritmo de carrera: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "cn", "etiqueta": "Corte de natación (horas desde la salida)", "valor": 2.333, "paso": "any", "min": 0, "unidad": "h",
             "ayuda": "Habituales: 2 h 20 min (2,333) en Ironman y 1 h 10 min (1,167) en 70.3."},
            {"id": "cb", "etiqueta": "Corte de la bici (horas desde la salida)", "valor": 10.5, "paso": "any", "min": 0, "unidad": "h",
             "ayuda": "Habituales: 10 h 30 min en Ironman y 5 h 30 min en 70.3."},
            {"id": "cf", "etiqueta": "Tiempo máximo total", "valor": 17, "paso": "any", "min": 0, "unidad": "h",
             "ayuda": "Habituales: 17 h en Ironman y 8 h 30 min en 70.3."},
        ],
        "calculo": r"""
var D = { ironman: [3800, 180, 42.195], medio: [1900, 90, 21.0975] }, d = D[v.dist];
var m = String(v.hs).trim().match(/^(\d{1,2})[:.h ](\d{2})$/);
if (!m || Number(m[1]) > 23 || Number(m[2]) > 59) return "Escribe la hora de salida como 07:00.";
var rn = v.nm * 60 + v.ns, rc = v.cm * 60 + v.cs;
if (!(rn > 0) || !(v.vb > 0) || !(rc > 0)) return "Pon tus ritmos de natación, bici y carrera.";
if (v.t1 < 0 || v.t2 < 0) return "Las transiciones no pueden ser negativas.";
var h0 = Number(m[1]) * 3600 + Number(m[2]) * 60;
var sn = d[0] / 100 * rn, a1 = sn + v.t1 * 60, ab = a1 + d[1] / v.vb * 3600, a2 = ab + v.t2 * 60, ac = a2 + d[2] * rc;
var mitad = a2 + d[2] / 2 * rc;
function dur(s) { s = Math.round(s); var h = Math.floor(s / 3600), mm = Math.floor(s % 3600 / 60), x = s % 60; return h + ":" + (mm < 10 ? "0" : "") + mm + ":" + (x < 10 ? "0" : "") + x; }
function hora(s) { s = Math.round(h0 + s); var dd = Math.floor(s / 86400); s = s % 86400; var h = Math.floor(s / 3600), mm = Math.floor(s % 3600 / 60); return (h < 10 ? "0" : "") + h + ":" + (mm < 10 ? "0" : "") + mm + (dd ? " (día siguiente)" : ""); }
function corte(t, c) { if (!(c > 0)) return "sin corte"; var mg = c * 3600 - t; return mg >= 0 ? "margen de " + dur(mg) : "fuera de corte por " + dur(-mg); }
return [["Hora de llegada a meta", hora(ac) + " (tiempo total " + dur(ac) + ")", "texto"],
        ["Salida del agua", hora(sn) + " · " + dur(sn) + " · " + corte(sn, v.cn), "texto"],
        ["Salida en bici (tras T1)", hora(a1) + " · " + dur(a1), "texto"],
        ["Llegada de la bici", hora(ab) + " · " + dur(ab) + " · " + corte(ab, v.cb), "texto"],
        ["Salida a correr (tras T2)", hora(a2) + " · " + dur(a2), "texto"],
        ["Mitad de la carrera a pie", hora(mitad) + " · " + dur(mitad), "texto"],
        ["Meta", hora(ac) + " · " + dur(ac) + " · " + corte(ac, v.cf), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se suman los tramos en orden: natación (distancia / 100 · ritmo por 100 m), la primera transición, la bici (distancia / velocidad), la segunda transición y la carrera (km · ritmo por km). Cada tiempo acumulado se suma a la hora de salida para saber la hora del reloj, y se compara con los cierres de control.</p>
<h2>Ejemplo</h2>
<p>En un Ironman con salida a las 07:00, nadando a 2:10 por 100 m (1 h 22 min 20 s), 8 min de T1, 180 km a 28 km/h (6 h 25 min 43 s), 5 min de T2 y una maratón a 6:00 por km (4 h 13 min 10 s): llegada a meta a las <strong>19:14</strong>, con 12 h 14 min de carrera, muy por dentro de las 17 h.</p>
<h2>Los tiempos de corte</h2>
<p>Los cierres se cuentan desde que entras en el agua y los fija cada prueba en su guía del atleta. Los más habituales son 2 h 20 min para nadar, 10 h 30 min para terminar la bici y 17 h para llegar a meta en Ironman, y 1 h 10 min, 5 h 30 min y 8 h 30 min en un 70.3. Algunas pruebas añaden cortes intermedios en la bici o en la carrera.</p>
""",
        "faq": [
            ("¿Las transiciones cuentan en el corte?", "Sí. El reloj no se para: el corte de la bici incluye la natación y la primera transición, y el de meta, todo."),
            ("¿Cuánto se tarda en una transición de Ironman?", "Los grupos de edad suelen tardar de 5 a 10 minutos en la T1 (quitarse el neopreno, ponerse el casco y las zapatillas) y de 3 a 6 en la T2."),
            ("¿Qué ritmo de carrera pongo?", "En la maratón de un Ironman casi todo el mundo va bastante más lento que en una maratón sola: es habitual sumar de 45 a 90 segundos por km a tu ritmo de maratón."),
        ],
        "relacionadas": ["tiempo-triatlon", "ritmo-natacion", "prediccion-tiempo-maraton", "hidratacion-deporte"],
    },
    {
        "slug": "velocidad-saque-radar",
        "titulo": "Calculadora de velocidad de un saque o lanzamiento con vídeo",
        "titulo_seo": "Velocidad de un saque o un lanzamiento con la cámara del móvil (km/h)",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula a cuántos km/h va un saque de tenis, un lanzamiento de béisbol, un chut o un remate a partir de la distancia recorrida y los fotogramas del vídeo.",
        "palabras": ["velocidad saque tenis", "medir velocidad saque con el movil", "radar velocidad pelota", "velocidad lanzamiento beisbol", "velocidad de un chut", "km/h con video", "calcular velocidad pelota"],
        "intro": "Graba el golpe con el móvil, mejor a cámara lenta y desde un lado. Cuenta los fotogramas entre el golpe (o la salida de la mano) y el bote o la llegada, y pon la distancia que recorre la pelota y los fotogramas por segundo del vídeo.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia recorrida por la pelota", "valor": 18.29, "paso": "any", "min": 0, "unidad": "m",
             "ayuda": "Tenis, de la línea de fondo a la línea de saque contraria: 18,29 m. Béisbol, del montículo al home: 18,44 m. Penalti de fútbol: 11 m."},
            {"id": "f", "etiqueta": "Fotogramas contados", "valor": 22, "paso": "any", "min": 0},
            {"id": "fps", "etiqueta": "Fotogramas por segundo del vídeo", "tipo": "opciones", "valor": "60",
             "opciones": [("30", "30 fps"), ("60", "60 fps"), ("120", "120 fps (cámara lenta)"), ("240", "240 fps (cámara lenta)"), ("480", "480 fps"), ("960", "960 fps")]},
        ],
        "calculo": r"""
if (!(v.d > 0)) return "Pon la distancia que recorre la pelota en metros.";
if (!(v.f > 0)) return "Pon cuántos fotogramas has contado.";
var t = v.f / Number(v.fps), ms = v.d / t, tm = 1 / Number(v.fps);
var lo = v.d / ((v.f + 1) * tm) * 3.6, hi = v.d / (Math.max(v.f - 1, 0.5) * tm) * 3.6;
return [["Velocidad media (km/h)", ms * 3.6, "num"], ["Velocidad (m/s)", ms, "num"], ["Velocidad (mph)", ms * 2.236936, "num"],
        ["Tiempo de vuelo (s)", t, "num"],
        ["Margen por ±1 fotograma (km/h)", lo.toFixed(0) + " – " + hi.toFixed(0), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El vídeo es un reloj: cada fotograma dura 1/fps segundos. Con los fotogramas que tarda la pelota en recorrer una distancia conocida sale el tiempo, y la velocidad es distancia entre tiempo:</p>
<code class="formula">tiempo = fotogramas / fps &nbsp;&nbsp; velocidad (km/h) = distancia / tiempo · 3,6</code>
<h2>Ejemplo</h2>
<p>Un saque que tarda 22 fotogramas en un vídeo a 60 fps en llegar a la línea de saque (18,29 m): 22 / 60 = 0,367 s y 18,29 / 0,367 = 49,9 m/s, unos <strong>180 km/h</strong> de media.</p>
<h2>Cómo interpretarlo</h2>
<p>Es la velocidad <strong>media</strong> del recorrido. Los radares de los torneos dan la velocidad máxima, justo al salir de la raqueta o de la mano, que es mayor: una pelota de tenis pierde bastante velocidad por el roce con el aire, así que el radar marcaría bastante más que la media. Al contar fotogramas puedes equivocarte en uno: el margen te dice cuánto cambia el resultado, y por eso conviene grabar con más fps.</p>
""",
        "faq": [
            ("¿Cuántos fps necesito?", "Cuantos más, mejor. A 30 fps un error de un fotograma cambia el resultado mucho; a 240 fps (la cámara lenta de casi todos los móviles) el error baja a un 1-2 %."),
            ("¿Cómo cuento los fotogramas?", "Abre el vídeo en un editor que permita avanzar fotograma a fotograma, apunta el número (o el tiempo) del golpe y el de la llegada, y réstalos."),
            ("¿Por qué el radar marca más?", "Porque mide la velocidad máxima, al principio, y la pelota se frena con el aire. Lo que calcula esta herramienta es la media de todo el trayecto."),
        ],
        "relacionadas": ["fps-a-milisegundos", "tamano-raqueta-padel", "salto-vertical-potencia"],
    },
    {
        "slug": "carga-aguda-cronica",
        "titulo": "Calculadora del ratio de carga aguda:crónica (ACWR)",
        "titulo_seo": "Ratio carga aguda:crónica (ACWR): calcula tu riesgo de lesión por carga",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el ratio de carga aguda:crónica (ACWR) con la carga de las últimas cuatro semanas y cuánto puedes entrenar esta semana sin pasarte.",
        "palabras": ["ratio carga aguda cronica", "acwr calculadora", "acute chronic workload ratio", "riesgo de lesion carga entrenamiento", "carga aguda cronica gabbett", "cuanto aumentar kilometraje semanal"],
        "intro": "Pon la carga de esta semana y la de las tres anteriores en la misma unidad: kilómetros, horas, unidades de carga (minutos × esfuerzo percibido de 1 a 10) o TRIMP.",
        "campos": [
            {"id": "s0", "etiqueta": "Carga de esta semana", "valor": 300, "paso": "any", "min": 0},
            {"id": "s1", "etiqueta": "Carga hace 1 semana", "valor": 250, "paso": "any", "min": 0},
            {"id": "s2", "etiqueta": "Carga hace 2 semanas", "valor": 240, "paso": "any", "min": 0},
            {"id": "s3", "etiqueta": "Carga hace 3 semanas", "valor": 230, "paso": "any", "min": 0},
            {"id": "m", "etiqueta": "Forma de calcular la carga crónica", "tipo": "opciones", "valor": "a",
             "opciones": [("a", "Media de las 4 semanas, incluida esta (acoplado)"), ("d", "Media de las 3 semanas anteriores (desacoplado)")]},
        ],
        "calculo": r"""
var s = [v.s0, v.s1, v.s2, v.s3];
if (s.some(function (x) { return isNaN(x) || x < 0; })) return "Pon la carga de las cuatro semanas (0 o más).";
var prev = v.s1 + v.s2 + v.s3, cr = v.m === "d" ? prev / 3 : (v.s0 + prev) / 4;
if (!(cr > 0)) return "Hace falta algo de carga en las semanas anteriores para calcular el ratio.";
var r = v.s0 / cr, zona;
if (r < 0.8) zona = "Por debajo de 0,8: carga baja, posible pérdida de forma";
else if (r <= 1.3) zona = "Entre 0,8 y 1,3: zona óptima";
else if (r <= 1.5) zona = "Entre 1,3 y 1,5: precaución";
else zona = "Por encima de 1,5: zona de riesgo";
var max13 = v.m === "d" ? 1.3 * cr : 1.3 * prev / 2.7, min08 = v.m === "d" ? 0.8 * cr : 0.8 * prev / 3.2;
return [["Ratio agudo:crónico (ACWR)", r, "num"], ["Zona", zona, "texto"], ["Carga aguda (esta semana)", v.s0, "num"],
        ["Carga crónica", cr, "num"], ["Carga de esta semana para un ACWR de 0,8 a 1,3", min08.toFixed(0) + " – " + max13.toFixed(0), "texto"]];
""",
        "explicacion": """
<h2>Qué es el ACWR</h2>
<p>El ratio agudo:crónico compara lo que has entrenado esta semana (carga aguda) con lo que llevas entrenando de media el último mes (carga crónica, tu «forma»). Se popularizó con los trabajos de Tim Gabbett (2016) en deportes de equipo, que relacionaban los picos bruscos de carga con más lesiones:</p>
<code class="formula">ACWR = carga de esta semana / media semanal de las últimas 4 semanas</code>
<p>En la versión desacoplada, la media crónica no incluye la semana actual (solo las tres anteriores), y el ratio sale algo más alto.</p>
<h2>Ejemplo</h2>
<p>Con 300, 250, 240 y 230 unidades: la carga crónica es (300 + 250 + 240 + 230) / 4 = 255 y el ACWR, 300 / 255 = <strong>1,18</strong>, dentro de la zona de 0,8 a 1,3. Para no pasar de 1,3, esta semana no deberías superar unas 347 unidades.</p>
<h2>Cómo interpretarlo</h2>
<p>Un ratio entre 0,8 y 1,3 se considera una progresión prudente, y por encima de 1,5 un salto brusco. Es una herramienta orientativa y discutida en la investigación: las lesiones dependen de muchos más factores (descanso, técnica, lesiones previas). Úsalo para evitar subidas bruscas, no como una predicción exacta.</p>
""",
        "faq": [
            ("¿Qué carga uso?", "La que registres siempre igual: kilómetros si corres, horas si mezclas deportes, o la carga interna (minutos × esfuerzo percibido de 1 a 10), que tiene en cuenta la intensidad."),
            ("¿Es lo mismo que la regla del 10 %?", "Se parecen: las dos evitan saltos bruscos. La regla del 10 % compara con la semana anterior; el ACWR, con la media del último mes, y es menos sensible a una semana suelta."),
            ("¿Qué hago si vuelvo de una lesión?", "Tu carga crónica será baja y cualquier semana normal dará un ACWR alto. Sube poco a poco, con el ratio por debajo de 1,3, hasta recuperar tu volumen habitual."),
        ],
        "relacionadas": ["carga-entrenamiento-trimp", "volumen-entrenamiento", "ritmo-series-entrenamiento"],
    },
    {
        "slug": "tiempo-natacion-aguas-abiertas",
        "titulo": "Calculadora de tiempo de natación en aguas abiertas",
        "titulo_seo": "Tiempo de una travesía a nado según tu ritmo en piscina y la corriente",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuánto tardarás en una travesía a nado en el mar, un lago o un río a partir de tu ritmo en piscina, el neopreno, el oleaje y la corriente.",
        "palabras": ["tiempo natacion aguas abiertas", "travesia a nado tiempo", "ritmo piscina mar", "nadar con corriente", "tiempo travesia 3 km", "neopreno mas rapido"],
        "intro": "Pon la distancia de la travesía y tu ritmo por 100 m en piscina. Indica si nadas con neopreno, cómo está el agua y la corriente, si la hay.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia de la travesía", "valor": 3000, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pm", "etiqueta": "Ritmo en piscina: minutos por 100 m", "valor": 1, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "ps", "etiqueta": "Ritmo en piscina: segundos", "valor": 50, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "neo", "etiqueta": "Neopreno", "tipo": "opciones", "valor": "1.05",
             "opciones": [("1", "Sin neopreno"), ("1.05", "Con neopreno")]},
            {"id": "ag", "etiqueta": "Estado del agua", "tipo": "opciones", "valor": "1.05",
             "opciones": [("1.05", "Tranquila (sin olas)"), ("1.1", "Algo de oleaje o mar de fondo"), ("1.2", "Mucho oleaje o picado")]},
            {"id": "c", "etiqueta": "Velocidad de la corriente", "valor": 0.5, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "dir", "etiqueta": "Dirección de la corriente", "tipo": "opciones", "valor": "f",
             "opciones": [("f", "A favor todo el recorrido"), ("c", "En contra todo el recorrido"), ("iv", "Ida y vuelta (mitad a favor, mitad en contra)")]},
        ],
        "calculo": r"""
if (!(v.d > 0)) return "Pon la distancia de la travesía en metros.";
var rp = v.pm * 60 + v.ps;
if (!(rp > 0)) return "Pon tu ritmo por 100 m en piscina.";
var vn = 100 / rp * Number(v.neo) / Number(v.ag), c = v.c > 0 ? v.c / 3.6 : 0, t;
if (v.dir === "f") t = v.d / (vn + c);
else { if (c >= vn) return "Con esa corriente en contra no avanzarías: la corriente es más rápida que tú."; t = v.dir === "c" ? v.d / (vn - c) : v.d / 2 / (vn + c) + v.d / 2 / (vn - c); }
function hms(s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return (h ? h + " h " : "") + m + " min " + (x < 10 ? "0" : "") + x + " s"; }
var r100 = t / v.d * 100, m100 = Math.floor(r100 / 60), s100 = Math.round(r100 % 60);
if (s100 == 60) { m100++; s100 = 0; }
return [["Tiempo estimado", hms(t), "texto"], ["Ritmo medio real por 100 m", m100 + ":" + (s100 < 10 ? "0" : "") + s100, "texto"],
        ["Tiempo nadando a ese ritmo en piscina", hms(v.d / 100 * rp), "texto"], ["Velocidad nadando (sin corriente) (km/h)", vn * 3.6, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se parte de tu velocidad en piscina (100 m / ritmo). En aguas abiertas no hay paredes para impulsarte, hay que levantar la cabeza para orientarte y las olas frenan, así que la velocidad se divide entre un factor según el estado del agua (de 1,05 con agua tranquila a 1,2 con mucho oleaje). El neopreno hace flotar más y suele hacerte en torno a un 5 % más rápido. La corriente se suma o se resta a tu velocidad:</p>
<code class="formula">v = (100 / ritmo) · neopreno / estado del agua &nbsp;&nbsp; tiempo = distancia / (v ± corriente)</code>
<h2>Ejemplo</h2>
<p>3.000 m nadando a 1:50 por 100 m en piscina, con neopreno y agua tranquila: tu velocidad es 0,909 m/s (con neopreno y sin olas se compensan). Con 0,5 km/h (0,139 m/s) a favor, tardas 3.000 / 1,048 ≈ <strong>47 min 43 s</strong>; en contra, 1 h 4 min 55 s; y en ida y vuelta, 56 min 19 s.</p>
<h2>Cómo interpretarlo</h2>
<p>Fíjate en el ida y vuelta: aunque la corriente ayude a la vuelta, se tarda más que sin corriente, porque pasas más tiempo nadando en contra. Los factores son orientativos: mide tu ritmo en una travesía corta para afinarlos.</p>
""",
        "faq": [
            ("¿Cuánto más lento se nada en el mar?", "Sin neopreno, la mayoría va de un 5 a un 10 % más lento que en piscina con agua tranquila, por no poder impulsarse en las paredes y tener que orientarse. Con olas, bastante más."),
            ("¿Cómo sé la velocidad de la corriente?", "Algunas webs de previsión marítima la dan. También puedes dejar flotar algo y medir cuánto avanza en un minuto: 8 metros por minuto son unos 0,5 km/h."),
            ("¿Qué hago si me pilla una corriente fuerte?", "No nades contra ella: nada en paralelo a la orilla hasta salir de la corriente y luego vuelve. Y nada siempre acompañado o con boya de seguridad."),
        ],
        "relacionadas": ["ritmo-natacion", "swolf-natacion", "tiempo-triatlon", "tiempo-paso-ironman"],
    },
    {
        "slug": "tss-ciclismo",
        "titulo": "Calculadora de TSS y factor de intensidad en ciclismo",
        "titulo_seo": "Calculadora de TSS (Training Stress Score) e IF con potencia normalizada y FTP",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el TSS (Training Stress Score) y el factor de intensidad (IF) de una salida en bici a partir de la duración, la potencia normalizada y tu FTP.",
        "palabras": ["calcular tss", "training stress score", "factor de intensidad ciclismo", "tss bici", "potencia normalizada ftp", "carga entrenamiento ciclismo"],
        "intro": "Pon la duración de la salida, su potencia normalizada (NP), que te da el ciclocomputador o la app, y tu FTP actual. Si no tienes la potencia normalizada, usa la potencia media: saldrá algo menos de TSS del real.",
        "campos": [
            {"id": "h", "etiqueta": "Duración: horas", "valor": 2, "paso": 1, "min": 0, "unidad": "h"},
            {"id": "m", "etiqueta": "Duración: minutos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "min"},
            {"id": "np", "etiqueta": "Potencia normalizada (NP)", "valor": 200, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "ftp", "etiqueta": "Tu FTP", "valor": 250, "paso": "any", "min": 0, "unidad": "W"},
        ],
        "calculo": r"""
var h = (v.h || 0) + (v.m || 0) / 60;
if (!(h > 0)) return "Pon la duración de la salida.";
if (!(v.np > 0) || !(v.ftp > 0)) return "Pon la potencia normalizada y tu FTP en vatios.";
var IF = v.np / v.ftp, tss = h * IF * IF * 100;
var tipo = tss < 150 ? "Baja: recuperada al día siguiente" : tss <= 300 ? "Media: algo de cansancio al día siguiente, recuperada en 2 días" : tss <= 450 ? "Alta: cansancio que dura 2 días o más" : "Muy alta: cansancio de varios días";
return [["TSS", tss, "int"], ["Factor de intensidad (IF)", IF, "num"], ["Trabajo (kJ)", v.np * h * 3.6, "int"], ["Carga de la sesión", tipo, "texto"]];
""",
        "explicacion": """
<h2>Qué es el TSS</h2>
<p>El Training Stress Score, creado por Andrew Coggan, resume en un número cuánto carga una sesión según su duración y su intensidad. Una hora a tope en tu FTP vale exactamente 100 TSS.</p>
<h2>Fórmula</h2>
<code class="formula">IF = NP / FTP<br>TSS = horas · IF² · 100</code>
<p>La potencia normalizada (NP) pondera más los esfuerzos fuertes que la potencia media, porque cansan más de lo que su media indica.</p>
<h2>Ejemplo</h2>
<p>2 horas con NP de 200 W y FTP de 250 W: IF = 200 / 250 = 0,80 y TSS = 2 · 0,8² · 100 = <strong>128</strong>. El trabajo con la NP sale de unos 1.440 kJ (el real, con la potencia media, será algo menor).</p>
<h2>Cómo interpretarlo</h2>
<p>La guía habitual de Coggan y Allen: menos de 150 TSS se recupera al día siguiente; de 150 a 300, queda algo de cansancio; de 300 a 450, el cansancio dura un par de días; más de 450, varios días. Lo útil es sumar el TSS de la semana y no subirlo de golpe.</p>
""",
        "faq": [
            ("¿Qué IF es normal en cada tipo de salida?", "Una salida suave de rodaje suele quedar por debajo de 0,75; una salida de ritmo o tempo, entre 0,75 y 0,85; un entrenamiento de umbral o una contrarreloj larga, entre 0,85 y 1,05. Por encima de 1 solo se sostiene en esfuerzos de menos de una hora."),
            ("¿Puedo usar la potencia media?", "Sí, pero el TSS saldrá más bajo que el real en salidas con cambios de ritmo, porque la potencia media es menor que la normalizada. En rodajes muy constantes casi coinciden."),
            ("¿Y si no tengo potenciómetro?", "Puedes estimar la carga con la frecuencia cardiaca y el TRIMP, que también tiene su calculadora."),
        ],
        "relacionadas": ["ftp-zonas-potencia", "carga-entrenamiento-trimp", "carga-aguda-cronica", "vatios-por-kilo"],
    },
    {
        "slug": "css-natacion",
        "titulo": "Calculadora de la velocidad crítica de nado (CSS)",
        "titulo_seo": "Calculadora CSS natación: test de 400 y 200 metros y ritmo de umbral",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu velocidad crítica de nado (CSS) con los tiempos de un test de 400 y 200 metros: ritmo por 100 m de umbral y ritmos para tus series.",
        "palabras": ["css natacion", "velocidad critica de nado", "test 400 200 natacion", "ritmo umbral natacion", "critical swim speed", "ritmo por 100 metros"],
        "intro": "Tras calentar, nada 400 metros a tope, descansa nadando suave unos minutos y luego 200 metros a tope. Pon los dos tiempos. Si nadas en piscina de yardas, la fórmula es la misma y el ritmo sale por 100 yardas.",
        "campos": [
            {"id": "m4", "etiqueta": "Tiempo en 400 m: minutos", "valor": 6, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s4", "etiqueta": "Tiempo en 400 m: segundos", "valor": 0, "paso": "any", "min": 0, "max": 59.99, "unidad": "s"},
            {"id": "m2", "etiqueta": "Tiempo en 200 m: minutos", "valor": 2, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s2", "etiqueta": "Tiempo en 200 m: segundos", "valor": 50, "paso": "any", "min": 0, "max": 59.99, "unidad": "s"},
        ],
        "calculo": r"""
var t4 = (v.m4 || 0) * 60 + (v.s4 || 0), t2 = (v.m2 || 0) * 60 + (v.s2 || 0);
if (!(t4 > 0) || !(t2 > 0)) return "Pon los tiempos de los dos tests.";
if (t4 <= t2 * 1.8) return "Revisa los tiempos: el 400 suele durar algo más del doble que el 200 (por ejemplo, 6:00 y 2:50).";
var p = (t4 - t2) / 2;
var mmss = function (s) { var m = Math.floor(s / 60), r = Math.round(s - m * 60); if (r === 60) { m++; r = 0; } return m + ":" + (r < 10 ? "0" : "") + r; };
return [["Ritmo CSS por 100 m", mmss(p), "texto"], ["Velocidad crítica (m/s)", 200 / (t4 - t2), "num"],
        ["Series de umbral (por 100 m)", mmss(p - 1) + " a " + mmss(p + 2), "texto"],
        ["Resistencia aeróbica (por 100 m)", mmss(p + 5) + " a " + mmss(p + 10), "texto"],
        ["1.500 m a ritmo CSS", mmss(p * 15), "texto"]];
""",
        "explicacion": """
<h2>Qué es la CSS</h2>
<p>La velocidad crítica de nado (Critical Swim Speed) es la velocidad más rápida que puedes mantener durante mucho tiempo sin que el cansancio se dispare. Equivale aproximadamente al umbral anaeróbico y es la referencia para marcar los ritmos de las series en natación.</p>
<h2>Fórmula</h2>
<code class="formula">CSS (m/s) = 200 / (T400 − T200)<br>ritmo por 100 m = (T400 − T200) / 2</code>
<h2>Ejemplo</h2>
<p>400 m en 6:00 (360 s) y 200 m en 2:50 (170 s): 360 − 170 = 190 s. La CSS es 200 / 190 = 1,05 m/s, es decir, <strong>1:35 por 100 m</strong>. Las series de umbral irían de 1:34 a 1:37 y los nados largos de resistencia, de 1:40 a 1:45.</p>
<h2>Cómo usarla</h2>
<p>Los ritmos de series y de resistencia son las pautas habituales de los entrenadores: series de 100 a 400 m al ritmo CSS con descansos cortos (10 a 20 segundos) y nados continuos de 5 a 10 segundos más lentos por 100 m. Repite el test cada 6 u 8 semanas.</p>
""",
        "faq": [
            ("¿Cuánto descanso entre el 400 y el 200?", "Lo suficiente para recuperarte bien, unos 5 a 10 minutos nadando muy suave. Si el 200 sale cansado, la CSS saldrá más rápida de la real."),
            ("¿Qué orden es mejor, primero el 400 o el 200?", "Lo habitual es hacer primero el 400, porque así el 200 no lo empeora tanto. Hazlo siempre en el mismo orden para poder comparar."),
            ("¿Sirve para aguas abiertas?", "Sí como referencia, aunque en el mar o en un lago no hay virajes: el ritmo suele ser unos segundos más lento por 100 m sin neopreno y algo más rápido con él."),
        ],
        "relacionadas": ["ritmo-natacion", "swolf-natacion", "tiempo-natacion-aguas-abiertas", "tiempo-triatlon"],
    },
    {
        "slug": "rast-test-anaerobico",
        "titulo": "Calculadora del test RAST: potencia anaeróbica e índice de fatiga",
        "titulo_seo": "Test RAST: calcula tu potencia anaeróbica máxima, media e índice de fatiga",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la potencia máxima, media y mínima y el índice de fatiga del test RAST (6 sprints de 35 m) a partir de tu peso y los seis tiempos.",
        "palabras": ["test rast", "running anaerobic sprint test", "indice de fatiga", "potencia anaerobica", "6 sprints 35 metros", "rast calculadora"],
        "intro": "El test RAST son 6 sprints de 35 metros a tope con 10 segundos de recuperación entre uno y otro. Pon tu peso y los seis tiempos en segundos, separados por comas.",
        "campos": [
            {"id": "kg", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "t", "etiqueta": "Tiempos de los 6 sprints (s)", "tipo": "texto", "valor": "4.50, 4.60, 4.80, 5.00, 5.20, 5.40", "ejemplo": "4.50, 4.60, 4.80, 5.00, 5.20, 5.40"},
        ],
        "calculo": r"""
if (!(v.kg > 0)) return "Pon tu peso en kilos.";
var t = String(v.t).replace(/(\d),(\d)/g, "$1.$2").split(/[;\s,]+/).filter(function (x) { return x !== ""; }).map(Number);
if (t.length !== 6 || t.some(function (x) { return !(x > 2) || x > 15; })) return "Escribe los 6 tiempos en segundos (entre 2 y 15), separados por comas o espacios. Usa punto o coma para los decimales: 4.5 o 4,5.";
var p = t.map(function (x) { return v.kg * 35 * 35 / (x * x * x); });
var max = Math.max.apply(null, p), min = Math.min.apply(null, p), med = p.reduce(function (a, b) { return a + b; }, 0) / 6;
var tot = t.reduce(function (a, b) { return a + b; }, 0);
return [["Potencia máxima (W)", max, "int"], ["Potencia media (W)", med, "int"], ["Potencia mínima (W)", min, "int"],
        ["Índice de fatiga (W/s)", (max - min) / tot, "num"], ["Potencia máxima por kilo (W/kg)", max / v.kg, "num"],
        ["Caída de potencia (%)", (max - min) / max * 100, "pct"], ["Tiempo total (s)", tot, "num"]];
""",
        "explicacion": """
<h2>Cómo se hace el test</h2>
<p>El RAST (Running-based Anaerobic Sprint Test) se desarrolló en la Universidad de Wolverhampton como versión en carrera del test de Wingate en bicicleta. Tras calentar, se corren 6 sprints de 35 metros a máxima velocidad, con 10 segundos de pausa entre ellos para darse la vuelta. Se cronometra cada sprint.</p>
<h2>Fórmulas</h2>
<code class="formula">potencia (W) = peso · 35² / tiempo³<br>índice de fatiga (W/s) = (potencia máxima − potencia mínima) / suma de los 6 tiempos</code>
<h2>Ejemplo</h2>
<p>70 kg y tiempos de 4,5 a 5,4 s: el primer sprint da 70 · 1.225 / 4,5³ = <strong>941 W</strong> y el último, 70 · 1.225 / 5,4³ = 545 W. La suma de los tiempos es 29,5 s, así que el índice de fatiga es (941 − 545) / 29,5 = 13,4 W/s.</p>
<h2>Cómo interpretarlo</h2>
<p>La potencia máxima refleja la velocidad pura; la media, la capacidad de repetir esfuerzos. Un índice de fatiga bajo indica que aguantas bien los sprints repetidos; muchas referencias consideran alto un valor por encima de 10 W/s, pero lo más útil es comparar tus propios tests.</p>
""",
        "faq": [
            ("¿Cómo cronometro los sprints?", "Lo ideal son células fotoeléctricas. Con cronómetro a mano, que lo tome siempre la misma persona: el error de reacción influye mucho en sprints de 5 segundos."),
            ("¿Por qué la potencia depende tanto del tiempo?", "Porque el tiempo va al cubo en la fórmula: una décima de segundo de diferencia cambia la potencia en torno a un 6 %."),
            ("¿Para qué deportes sirve?", "Para deportes de esfuerzos cortos repetidos: fútbol, baloncesto, balonmano, rugby, tenis o pádel."),
        ],
        "relacionadas": ["salto-vertical-potencia", "vatios-por-kilo", "carga-entrenamiento-trimp"],
    },
    {
        "slug": "vdot-daniels",
        "titulo": "Calculadora de VDOT de Jack Daniels y ritmos de entrenamiento",
        "titulo_seo": "Calculadora VDOT de Jack Daniels: ritmos fácil, umbral e intervalos y tiempos previstos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu VDOT con la fórmula de Jack Daniels a partir de una carrera, tus ritmos de entrenamiento y los tiempos previstos en 5 km, 10 km, media y maratón.",
        "palabras": ["vdot", "calculadora vdot", "jack daniels ritmos", "ritmo umbral running", "ritmos de entrenamiento correr", "vdot daniels"],
        "intro": "Elige la distancia de una carrera reciente que hayas corrido a tope y pon tu tiempo. Verás tu VDOT, los ritmos para entrenar y los tiempos que podrías hacer en otras distancias.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia de la carrera", "tipo": "opciones", "valor": "10000",
             "opciones": [("1500", "1.500 m"), ("3000", "3.000 m"), ("5000", "5 km"), ("10000", "10 km"), ("21097.5", "Media maratón"), ("42195", "Maratón")]},
            {"id": "h", "etiqueta": "Tiempo: horas", "valor": 0, "paso": 1, "min": 0, "unidad": "h"},
            {"id": "m", "etiqueta": "Tiempo: minutos", "valor": 50, "paso": 1, "min": 0, "max": 59, "unidad": "min"},
            {"id": "s", "etiqueta": "Tiempo: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
        ],
        "calculo": r"""
var d = Number(v.d), t = (v.h || 0) * 60 + (v.m || 0) + (v.s || 0) / 60;
if (!(d > 0)) return "Elige la distancia.";
if (!(t > 0)) return "Pon tu tiempo en la carrera.";
function vo2(d, t) { var vel = d / t; return -4.6 + 0.182258 * vel + 0.000104 * vel * vel; }
function pct(t) { return 0.8 + 0.1894393 * Math.exp(-0.012778 * t) + 0.2989558 * Math.exp(-0.1932605 * t); }
var vdot = vo2(d, t) / pct(t);
if (!(vdot > 15) || vdot > 90) return "Con ese tiempo el VDOT queda fuera del rango de la fórmula (de 15 a 90). Revisa la distancia y el tiempo.";
function vel(o) { return (-0.182258 + Math.sqrt(0.182258 * 0.182258 + 4 * 0.000104 * (o + 4.6))) / (2 * 0.000104); }
function ritmo(o) { var s = 1000 / vel(o) * 60, m = Math.floor(s / 60), r = Math.round(s - m * 60); if (r === 60) { m++; r = 0; } return m + ":" + (r < 10 ? "0" : "") + r + " /km"; }
function prev(dist) {
  var a = 1, b = 600;
  for (var i = 0; i < 80; i++) { var mid = (a + b) / 2; if (vo2(dist, mid) / pct(mid) > vdot) a = mid; else b = mid; }
  var s = Math.round((a + b) / 2 * 60), hh = Math.floor(s / 3600), mm = Math.floor(s % 3600 / 60), ss = s % 60;
  return (hh ? hh + ":" + (mm < 10 ? "0" : "") : "") + mm + ":" + (ss < 10 ? "0" : "") + ss;
}
return [["VDOT", vdot, "num"],
        ["Ritmo fácil (E)", ritmo(vdot * 0.70) + " a " + ritmo(vdot * 0.62), "texto"],
        ["Ritmo de umbral (T)", ritmo(vdot * 0.88), "texto"],
        ["Ritmo de intervalos (I)", ritmo(vdot * 0.98), "texto"],
        ["5 km previstos", prev(5000), "texto"], ["10 km previstos", prev(10000), "texto"],
        ["Media maratón prevista", prev(21097.5), "texto"], ["Maratón prevista", prev(42195), "texto"]];
""",
        "explicacion": """
<h2>Qué es el VDOT</h2>
<p>El VDOT es un índice de rendimiento que el entrenador Jack Daniels y el fisiólogo Jimmy Gilbert obtuvieron a partir de miles de resultados de carreras. Funciona como un «VO2máx efectivo»: no mide tu consumo de oxígeno real, sino el que corresponde a tu marca, y sirve para fijar ritmos y comparar distancias.</p>
<h2>Fórmulas</h2>
<p>Con la velocidad v en metros por minuto y el tiempo t en minutos:</p>
<code class="formula">VO2 = −4,60 + 0,182258 · v + 0,000104 · v²<br>% sostenible = 0,8 + 0,1894393 · e<sup>−0,012778·t</sup> + 0,2989558 · e<sup>−0,1932605·t</sup><br>VDOT = VO2 / % sostenible</code>
<p>Los ritmos se calculan con la velocidad que corresponde a un porcentaje del VDOT: fácil del 62 % al 70 %, umbral el 88 % e intervalos el 98 %. Los tiempos previstos son los de otras distancias con el mismo VDOT.</p>
<h2>Ejemplo</h2>
<p>10 km en 50:00 son 200 m/min: VO2 = −4,6 + 36,45 + 4,16 = 36,01, y el porcentaje sostenible en 50 minutos es 0,900. VDOT = 36,01 / 0,900 = <strong>40,0</strong>. Le corresponde un ritmo de umbral de unos 5:05 /km y una media maratón de alrededor de 1:50:52.</p>
""",
        "faq": [
            ("¿Qué carrera uso para calcularlo?", "Una reciente, de 5 km a media maratón, corrida a tope y en un recorrido llano. Las de maratón dan VDOT algo más bajos porque influyen la resistencia y la alimentación."),
            ("¿Los tiempos previstos de maratón son fiables?", "Suponen que has entrenado específicamente esa distancia. Con poco volumen semanal, la maratón real suele salir más lenta que la prevista."),
            ("¿Cada cuánto actualizo el VDOT?", "Cuando corras una carrera o un test mejor que la anterior. Daniels recomienda no subirlo más de un punto cada 4 a 6 semanas si lo haces solo por sensaciones."),
        ],
        "relacionadas": ["prediccion-tiempo-maraton", "ritmo-series-entrenamiento", "vo2max-cooper", "ritmo-carrera"],
    },
    {
        "slug": "potencia-carrera-running",
        "titulo": "Calculadora de potencia en carrera (vatios al correr)",
        "titulo_seo": "Potencia al correr: vatios según el peso, el ritmo y la pendiente",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Estima la potencia en vatios al correr según tu peso, el ritmo por kilómetro y la pendiente, y los vatios por kilo, como un potenciómetro de running.",
        "palabras": ["potencia running", "vatios corriendo", "potencia carrera a pie", "calcular vatios running", "stryd potencia", "vatios por kilo correr", "potencia en cuesta"],
        "intro": "Pon tu peso, el ritmo al que corres y la pendiente del terreno (negativa si es bajada). La calculadora estima los vatios que produces, parecido a lo que mide un potenciómetro de carrera.",
        "campos": [
            {"id": "peso", "etiqueta": "Peso corporal", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "rmin", "etiqueta": "Ritmo: minutos por km", "valor": 5, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "rseg", "etiqueta": "Ritmo: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "pend", "etiqueta": "Pendiente", "valor": 0, "paso": "any", "unidad": "%"},
            {"id": "re", "etiqueta": "Eficiencia de carrera (RE)", "valor": 1.0, "paso": "any", "min": 0.5, "max": 1.5},
        ],
        "calculo": r"""
var s = v.rmin * 60 + v.rseg;
if (!(v.peso > 0) || !(s > 0)) return "Pon el peso y el ritmo.";
if (!(v.re > 0)) return "Pon una eficiencia de carrera mayor que cero (1,00 es lo habitual).";
var vel = 1000 / s, g = 9.80665, gr = v.pend / 100, sen = gr / Math.sqrt(1 + gr * gr);
var pLlano = v.peso * vel / v.re, pAire = 0.5 * 1.204 * 0.24 * vel * vel * vel, pSub = v.peso * g * vel * sen;
var P = Math.max(0, pLlano + pAire + pSub);
return [["Potencia estimada (W)", P, "int"], ["Vatios por kilo", P / v.peso, "num"], ["Velocidad (km/h)", vel * 3.6, "num"], ["Parte por avanzar en llano (W)", pLlano, "int"], ["Parte por la pendiente (W)", pSub, "int"], ["Parte por el aire (W)", pAire, "int"], ["Desnivel por hora (m)", vel * sen * 3600, "int"]];
""",
        "explicacion": """
<h2>Cómo se estima la potencia al correr</h2>
<p>Los potenciómetros de running suman la potencia para avanzar en llano, la necesaria para subir (o la que se ahorra al bajar) y la que se pierde contra el aire:</p>
<code class="formula">P = m · v / RE + m · g · v · sen θ + ½ · ρ · CdA · v³</code>
<p>m es el peso, v la velocidad en m/s, θ el ángulo de la pendiente y g = 9,81 m/s². RE es la eficiencia de carrera («running effectiveness»): la velocidad en m/s que consigues por cada vatio por kilo. En corredores habituales está entre 0,95 y 1,05, y 1,00 es un valor medio. Para el aire se usa una densidad de 1,204 kg/m³ y un área frontal efectiva CdA de 0,24 m², sin viento.</p>
<h2>Ejemplo</h2>
<p>Una corredora de 70 kg a 5:00 min/km (3,33 m/s) en llano: 70 · 3,33 / 1,00 ≈ 233 W para avanzar, más unos 5 W contra el aire: <strong>239 W</strong>, unos 3,4 W/kg. En una cuesta del 5 % al mismo ritmo añade 70 · 9,81 · 3,33 · 0,05 ≈ 114 W.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: cada marca de potenciómetro usa su propio modelo y los números no coinciden exactamente entre ellas. Lo útil es comparar contigo mismo: si a igual ritmo necesitas menos vatios, has mejorado tu eficiencia. En bajadas fuertes el modelo puede dar potencias muy bajas o cero, aunque las piernas trabajen frenando.</p>
""",
        "faq": [
            ("¿Cómo calculo mi eficiencia de carrera?", "Divide tu velocidad media en m/s entre tus vatios por kilo en una carrera en llano medida con potenciómetro. Si vas a 3,33 m/s con 3,3 W/kg, tu RE es 1,01."),
            ("¿Por qué los vatios al correr son más altos que en bici?", "Porque los potenciómetros de carrera estiman casi toda la energía mecánica del movimiento, mientras que en la bici solo se mide la fuerza sobre los pedales. No se pueden comparar directamente."),
            ("¿Cuántos vatios por kilo es un buen nivel?", "Depende del ritmo: unos 3 W/kg corresponden a correr a unos 5:40 min/km en llano y 4 W/kg a unos 4:15 min/km, con una eficiencia media."),
        ],
        "relacionadas": ["vatios-por-kilo", "ritmo-carrera-desnivel", "vdot-daniels", "ftp-zonas-potencia"],
    },
    {
        "slug": "tiempo-recuperacion-entre-series",
        "titulo": "Calculadora de descanso entre series",
        "titulo_seo": "Descanso entre series: cuánto descansar según tu objetivo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuánto descansar entre series según tu objetivo (fuerza, potencia, hipertrofia o resistencia), el esfuerzo y el ejercicio, y la duración de la sesión.",
        "palabras": ["descanso entre series", "cuanto descansar entre series", "tiempo de descanso gimnasio", "descanso hipertrofia", "descanso fuerza", "duracion entrenamiento pesas", "recuperacion entre series"],
        "intro": "Elige tu objetivo, lo cerca del fallo que acabas cada serie y si el ejercicio es multiarticular. Con el número de ejercicios y series verás también cuánto durará la sesión.",
        "campos": [
            {"id": "obj", "etiqueta": "Objetivo", "tipo": "opciones", "valor": "hip",
             "opciones": [("fue", "Fuerza máxima (1-6 repeticiones)"), ("pot", "Potencia y velocidad"), ("hip", "Hipertrofia (6-12 repeticiones)"), ("res", "Resistencia muscular (12 o más)")]},
            {"id": "esf", "etiqueta": "Esfuerzo de cada serie", "tipo": "opciones", "valor": "cerca",
             "opciones": [("lejos", "Lejos del fallo (me sobran 4 o más repeticiones)"), ("cerca", "Cerca del fallo (me sobran 1-3)"), ("fallo", "Hasta el fallo")]},
            {"id": "tipo", "etiqueta": "Tipo de ejercicio", "tipo": "opciones", "valor": "multi",
             "opciones": [("multi", "Multiarticular (sentadilla, press, peso muerto, remo)"), ("aisl", "De aislamiento (curl, extensiones, elevaciones)")]},
            {"id": "ej", "etiqueta": "Número de ejercicios", "valor": 5, "paso": 1, "min": 1},
            {"id": "ser", "etiqueta": "Series por ejercicio", "valor": 4, "paso": 1, "min": 1},
            {"id": "dur", "etiqueta": "Duración de cada serie", "valor": 40, "paso": "any", "min": 0, "unidad": "s"},
        ],
        "calculo": r"""
var R = {fue: [120, 300], pot: [120, 300], hip: [30, 90], res: [0, 30]}[v.obj];
var k = {lejos: 0.25, cerca: 0.6, fallo: 1}[v.esf] * (v.tipo === "multi" ? 1 : 0.7);
var d = Math.round((R[0] + (R[1] - R[0]) * k) / 5) * 5;
if (v.obj === "res") d = Math.max(d, 10);
function mmss(s) { var m = Math.floor(s / 60), r = Math.round(s - m * 60); return (m ? m + " min " : "") + (r || !m ? r + " s" : ""); }
var out = [["Descanso recomendado", mmss(d), "texto"], ["Rango para este objetivo", (R[0] ? mmss(R[0]) : "menos de") + " – " + mmss(R[1]), "texto"]];
if (v.ej >= 1 && v.ser >= 1) {
  var n = Math.round(v.ej) * Math.round(v.ser), tot = n * v.dur + (n - 1) * d;
  out.push(["Series en total", n, "int"], ["Tiempo descansando (min)", (n - 1) * d / 60, "num"], ["Duración de la sesión sin calentar (min)", tot / 60, "num"]);
}
return out;
""",
        "explicacion": """
<h2>De qué depende el descanso</h2>
<p>El descanso entre series sirve para recuperar la fosfocreatina de los músculos y llegar a la siguiente serie con fuerza. Las pautas clásicas de la NSCA (National Strength and Conditioning Association) para el entrenamiento de fuerza son:</p>
<ul><li>Fuerza máxima y potencia: de 2 a 5 minutos.</li><li>Hipertrofia: de 30 a 90 segundos.</li><li>Resistencia muscular: 30 segundos o menos.</li></ul>
<p>La calculadora se mueve dentro de ese rango: cuanto más cerca del fallo terminas la serie, más descanso; y los ejercicios de aislamiento, que cansan menos, necesitan un 30 % menos del margen que los multiarticulares.</p>
<code class="formula">descanso = mínimo + (máximo − mínimo) · factor de esfuerzo · factor de ejercicio<br>duración = series · duración de la serie + (series − 1) · descanso</code>
<h2>Ejemplo</h2>
<p>Hipertrofia, cerca del fallo, en press de banca: 30 + 60 · 0,6 = 66 s, que se redondea a <strong>1 min 5 s</strong>. Con 5 ejercicios de 4 series de 40 s, la sesión dura unos 34 minutos sin contar el calentamiento.</p>
<h2>Cómo interpretarlo</h2>
<p>Son orientaciones, no reglas fijas. Estudios recientes han visto que en hipertrofia descansar 2 o 3 minutos en los ejercicios grandes permite mover más peso y ganar algo más de músculo que 1 minuto. Si en la siguiente serie no llegas a las repeticiones previstas, descansa más.</p>
""",
        "faq": [
            ("¿Descansar poco quema más grasa?", "Hace la sesión más densa y algo más cansada, pero la diferencia en calorías es pequeña. Si el descanso corto te obliga a bajar mucho el peso, pierdes estímulo de fuerza."),
            ("¿Cuenta el tiempo de cambiar los discos?", "Sí: el descanso es el tiempo entre que acabas una serie y empiezas la siguiente, hagas lo que hagas en medio."),
            ("¿Y en un circuito o superserie?", "En las superseries alternas dos ejercicios de músculos distintos: mientras trabaja uno, el otro descansa. Puedes reducir el descanso entre bloques porque cada músculo ya ha recuperado durante el otro ejercicio."),
        ],
        "relacionadas": ["volumen-entrenamiento", "una-repeticion-maxima", "porcentajes-1rm"],
    },
    {
        "slug": "ritmo-remo-ergometro",
        "titulo": "Calculadora de remoergómetro: ritmo por 500 m y vatios",
        "titulo_seo": "Remoergómetro: convierte el ritmo por 500 m en vatios y tiempo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Convierte el ritmo por 500 m del remoergómetro en vatios y calorías por hora, o al revés, y calcula el tiempo o el ritmo para una distancia como 2.000 m.",
        "palabras": ["remoergometro", "ritmo 500 m remo", "vatios remo", "concept2 calculadora", "tiempo 2000 metros remo", "split 500m", "remo indoor"],
        "intro": "Elige qué dato tienes: el ritmo por 500 m que marca el monitor, los vatios o una distancia con su tiempo. Verás el resto de datos y cuánto tardarías en 2.000 m a ese ritmo.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué dato tienes?", "tipo": "opciones", "valor": "ritmo",
             "opciones": [("ritmo", "El ritmo por 500 m"), ("vat", "Los vatios"), ("dist", "Una distancia y su tiempo")]},
            {"id": "pmin", "etiqueta": "Ritmo por 500 m: minutos", "valor": 2, "paso": 1, "min": 0, "unidad": "min",
             "segun": {"modo": {"vat": None, "dist": None}}},
            {"id": "pseg", "etiqueta": "Ritmo por 500 m: segundos", "valor": 0, "paso": "any", "min": 0, "max": 59.9, "unidad": "s",
             "segun": {"modo": {"vat": None, "dist": None}}},
            {"id": "w", "etiqueta": "Potencia", "valor": 200, "paso": "any", "min": 0, "unidad": "W",
             "segun": {"modo": {"ritmo": None, "dist": None}}},
            {"id": "d", "etiqueta": "Distancia", "valor": 2000, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"modo": {"ritmo": None, "vat": None}}},
            {"id": "tmin", "etiqueta": "Tiempo: minutos", "valor": 8, "paso": 1, "min": 0, "unidad": "min",
             "segun": {"modo": {"ritmo": None, "vat": None}}},
            {"id": "tseg", "etiqueta": "Tiempo: segundos", "valor": 0, "paso": "any", "min": 0, "max": 59.9, "unidad": "s",
             "segun": {"modo": {"ritmo": None, "vat": None}}},
        ],
        "calculo": r"""
var p;
if (v.modo === "ritmo") p = (v.pmin * 60 + v.pseg) / 500;
else if (v.modo === "vat") p = v.w > 0 ? Math.pow(2.8 / v.w, 1 / 3) : NaN;
else p = v.d > 0 ? (v.tmin * 60 + v.tseg) / v.d : NaN;
if (!(p > 0)) return "Pon valores mayores que cero.";
function t(s) { var h = Math.floor(s / 3600), m = Math.floor((s - h * 3600) / 60), r = s - h * 3600 - m * 60; r = Math.round(r * 10) / 10; if (r >= 60) { m++; r = 0; } var rs = (r < 10 ? "0" : "") + r.toFixed(1).replace(".", ","); return (h ? h + ":" + (m < 10 ? "0" : "") : "") + m + ":" + rs; }
var W = 2.8 / (p * p * p);
return [["Ritmo por 500 m", t(p * 500), "texto"], ["Potencia (W)", W, "int"], ["Calorías por hora (monitor)", 4 * W + 300, "int"], ["Velocidad (km/h)", 3.6 / p, "num"],
        ["Tiempo en 2.000 m", t(p * 2000), "texto"], ["Tiempo en 5.000 m", t(p * 5000), "texto"], ["Distancia en 30 minutos (m)", 1800 / p, "int"]];
""",
        "explicacion": """
<h2>La fórmula del remoergómetro</h2>
<p>Los monitores de remoergómetro (como los Concept2) relacionan el ritmo y la potencia con una fórmula fija, porque la resistencia del volante crece con el cubo de la velocidad:</p>
<code class="formula">vatios = 2,80 / ritmo³ &nbsp;·&nbsp; ritmo = (tiempo por 500 m) / 500 (en s/m)<br>calorías por hora = 4 · vatios + 300</code>
<h2>Ejemplo</h2>
<p>A 2:00 por 500 m el ritmo es 120 / 500 = 0,24 s/m. Vatios = 2,8 / 0,24³ = <strong>203 W</strong>, unas 1.110 kcal/h según el monitor. A ese ritmo, 2.000 m se hacen en 8:00,0.</p>
<h2>Cómo interpretarlo</h2>
<p>Como la potencia va con el cubo, bajar el ritmo cuesta cada vez más: pasar de 2:00 a 1:50 exige un 30 % más de vatios. Las calorías del monitor suponen una persona de unos 80 kg y un rendimiento fijo, así que son solo orientativas. El ritmo no depende del nivel de resistencia (el «damper»): ese mando solo cambia la sensación de cada palada.</p>
""",
        "faq": [
            ("¿Qué es un buen tiempo en 2.000 m?", "Para un adulto que empieza, entre 8 y 9 minutos está muy bien. Los remeros de competición bajan de 6 minutos los hombres y de 7 las mujeres."),
            ("¿Sirve para cualquier remoergómetro?", "La fórmula es la de los monitores Concept2, la referencia en competiciones de remo indoor. Otras marcas usan cálculos parecidos, pero sus números pueden variar."),
            ("¿Por qué el monitor dice más calorías que mi reloj?", "Porque la fórmula del monitor suma 300 kcal/h fijas de gasto basal y supone un cuerpo de referencia. Tu reloj usa tu peso y tu pulso."),
        ],
        "relacionadas": ["vatios-por-kilo", "calorias-quemadas", "ftp-zonas-potencia"],
    },
    {
        "slug": "calorias-natacion",
        "titulo": "Calculadora de calorías nadando según el estilo y el ritmo",
        "titulo_seo": "Calorías que se gastan nadando: crol, braza, espalda y mariposa",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuántas calorías gastas nadando según el estilo (crol, braza, espalda, mariposa), el ritmo, tu peso y los minutos de piscina.",
        "palabras": ["calorias natacion", "calorias nadando", "cuantas calorias se queman nadando", "calorias crol", "calorias braza", "calorias piscina", "gasto calorico natacion"],
        "intro": "Elige el estilo y la intensidad que más se parezcan a tu sesión, tu peso y el tiempo que nadas. En crol puedes guiarte por tu ritmo cada 100 metros.",
        "campos": [
            {"id": "est", "etiqueta": "Estilo e intensidad", "tipo": "opciones", "valor": "8.0",
             "opciones": [("5.8", "Crol lento (unos 2:30 o más por 100 m)"), ("8.0", "Crol medio (unos 2:10 por 100 m)"), ("10.5", "Crol rápido (unos 1:30 por 100 m)"), ("14.5", "Crol de competición (menos de 1:15 por 100 m)"),
                          ("5.3", "Braza tranquila"), ("10.3", "Braza de entrenamiento"), ("4.8", "Espalda tranquila"), ("9.5", "Espalda de entrenamiento"), ("13.8", "Mariposa"),
                          ("7.0", "Nado de costado"), ("6.0", "Nadar sin hacer largos, de paseo"), ("3.5", "Mantenerse a flote, esfuerzo moderado")]},
            {"id": "kg", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Tiempo nadando", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var met = parseFloat(v.est);
if (!(v.kg > 0) || !(v.min > 0)) return "Pon tu peso y los minutos que nadas.";
var h = v.min / 60, kcal = met * v.kg * h;
return [["Calorías gastadas (kcal)", kcal, "int"], ["Calorías por hora (kcal)", met * v.kg, "int"], ["Intensidad (MET)", met, "num"],
        ["Calorías por encima del reposo (kcal)", (met - 1) * v.kg * h, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los MET del Compendio de Actividades Físicas para adultos (pacompendium.com), que miden cuántas veces más energía que en reposo gasta cada actividad. Un MET equivale aproximadamente a 1 kcal por kilo de peso y hora:</p>
<code class="formula">kcal = MET × peso (kg) × horas</code>
<p>Algunos valores del compendio: crol lento 5,8; crol a unos 46 m/min 8,0; crol a unos 69 m/min 10,5; crol de competición 14,5; braza de entrenamiento 10,3; espalda de entrenamiento 9,5; mariposa 13,8; nadar de paseo 6,0.</p>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que nada 45 minutos de crol a ritmo medio (8,0 MET): 8,0 × 70 × 0,75 = <strong>420 kcal</strong>. De ellas, unas 368 son por el ejercicio; el resto lo habría gastado igualmente en reposo.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación media. Los nadadores con buena técnica gastan menos a la misma velocidad, y las pausas en la pared bajan mucho el gasto real: cuenta solo los minutos nadando o elige una intensidad menor. La temperatura del agua también influye, porque en agua fría el cuerpo gasta más para mantener el calor.</p>
""",
        "faq": [
            ("¿Qué estilo gasta más calorías?", "La mariposa, seguida del crol rápido y la braza de entrenamiento. A ritmo tranquilo, la braza y la espalda gastan algo menos que el crol."),
            ("¿Se gastan más calorías nadando que corriendo?", "A intensidades parecidas son similares: correr a 10 km/h son unos 9,8 MET y el crol medio-rápido entre 8 y 10,5. Lo que cambia es que nadando es más fácil hacer pausas."),
            ("¿Cuánto tiempo tengo que nadar para gastar 500 kcal?", "Con 70 kg y crol medio (8 MET) gastas unas 560 kcal por hora, así que unos 54 minutos nadando de forma continua."),
        ],
        "relacionadas": ["ritmo-natacion", "swolf-natacion", "calorias-ciclismo", "tiempo-natacion-aguas-abiertas"],
    },
    {
        "slug": "indice-fatiga-sprint",
        "titulo": "Calculadora del índice de fatiga en sprints repetidos",
        "titulo_seo": "Índice de fatiga y porcentaje de decremento en sprints repetidos (RSA)",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el índice de fatiga y el porcentaje de decremento (Sdec) de una serie de sprints repetidos a partir de los tiempos de cada sprint.",
        "palabras": ["indice de fatiga", "indice de fatiga sprint", "porcentaje de decremento", "test rsa", "repeated sprint ability", "sprints repetidos", "fatigue index"],
        "intro": "Escribe los tiempos de cada sprint en segundos, en orden y separados por punto y coma (por ejemplo, un test de 6 × 30 m). Sirve para tests de capacidad de repetir sprints (RSA) en fútbol, baloncesto, rugby o atletismo.",
        "campos": [
            {"id": "t", "etiqueta": "Tiempo de cada sprint (segundos)", "tipo": "texto", "valor": "4,10; 4,15; 4,22; 4,30; 4,38; 4,45", "ejemplo": "Por ejemplo: 4,10; 4,15; 4,22; 4,30"},
        ],
        "calculo": r"""
var partes = String(v.t).split(/[;\n]+|\s{2,}/), t = [];
for (var i = 0; i < partes.length; i++) { var s = partes[i].trim().replace(",", "."); if (s === "") continue; var x = parseFloat(s); if (!(x > 0)) return "Revisa los tiempos: cada uno tiene que ser un número de segundos mayor que cero, separado por punto y coma."; t.push(x); }
if (t.length < 2) return "Pon al menos dos tiempos separados por punto y coma.";
var mejor = Math.min.apply(null, t), peor = Math.max.apply(null, t), total = 0;
for (var j = 0; j < t.length; j++) total += t[j];
var sdec = (total / (mejor * t.length) - 1) * 100;
var fi = (peor - mejor) / mejor * 100;
var nivel = sdec < 3 ? "Muy buena resistencia a la fatiga" : sdec < 5 ? "Buena" : sdec < 8 ? "Normal" : "Alta fatiga: mejora la capacidad aeróbica y la recuperación";
return [["Porcentaje de decremento (Sdec)", sdec, "pct"], ["Índice de fatiga (peor frente a mejor)", fi, "pct"], ["Valoración orientativa", nivel, "texto"],
        ["Mejor sprint (s)", mejor, "num"], ["Peor sprint (s)", peor, "num"], ["Tiempo medio (s)", total / t.length, "num"], ["Tiempo total (s)", total, "num"], ["Sprints", t.length, "int"]];
""",
        "explicacion": """
<h2>Dos formas de medir la fatiga</h2>
<p>El <strong>porcentaje de decremento</strong> (Sdec), propuesto por Glaister y colaboradores, compara el tiempo total con el que habrías hecho si todos los sprints fueran tan buenos como el mejor. Usa todos los sprints, por eso es el más fiable:</p>
<code class="formula">Sdec (%) = (tiempo total / (mejor tiempo × nº de sprints) − 1) × 100</code>
<p>El <strong>índice de fatiga</strong> clásico solo compara el peor sprint con el mejor: (peor − mejor) / mejor × 100. Es más sencillo, pero un solo sprint malo lo dispara.</p>
<h2>Ejemplo</h2>
<p>Seis sprints de 4,10; 4,15; 4,22; 4,30; 4,38 y 4,45 s suman 25,60 s. El ideal sería 4,10 × 6 = 24,60 s. Sdec = (25,60 / 24,60 − 1) × 100 = <strong>4,07 %</strong>. El índice de fatiga clásico es (4,45 − 4,10) / 4,10 = 8,5 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más bajo, mejor aguantas sprints seguidos. En deportes de equipo es habitual un Sdec de entre el 3 % y el 8 %; la valoración que ves es orientativa. Compara tus resultados siempre con el mismo protocolo (distancia, número de sprints y descanso), porque cambiar cualquiera de ellos cambia el resultado.</p>
""",
        "faq": [
            ("¿Qué protocolo de sprints uso?", "Algunos habituales son 6 × 40 m con 20 s de descanso, 6 × 30 m cada 30 s o 10 × 20 m. Lo importante es repetir siempre el mismo para comparar."),
            ("¿Qué diferencia hay con el test RAST?", "El RAST usa 6 sprints de 35 m y calcula potencias en vatios con tu peso. Este cálculo solo necesita los tiempos y sirve para cualquier protocolo."),
            ("¿Cómo mejoro el índice de fatiga?", "Con trabajo aeróbico (mejora la recuperación entre esfuerzos) y entrenamiento interválico de alta intensidad con descansos cortos."),
        ],
        "relacionadas": ["rast-test-anaerobico", "tiempo-recuperacion-entre-series", "salto-vertical-potencia"],
    },
    {
        "slug": "potencia-ciclismo-viento",
        "titulo": "Calculadora de vatios en bici con viento de cara o de espalda",
        "titulo_seo": "Potencia en bicicleta con viento: vatios necesarios con viento de cara o a favor",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuántos vatios necesitas en bici para ir a una velocidad con viento de cara o de espalda, según tu peso, la pendiente y tu posición.",
        "palabras": ["potencia bicicleta viento", "vatios viento de cara", "ciclismo viento en contra", "resistencia aerodinamica bici", "cuantos vatios necesito", "viento a favor bici", "calculadora vatios ciclismo"],
        "intro": "Pon la velocidad a la que quieres ir, el viento y si sopla de cara o de espalda, el peso tuyo con la bici y la pendiente. Verás los vatios con ese viento y sin él.",
        "campos": [
            {"id": "vel", "etiqueta": "Velocidad de la bici", "valor": 30, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "dir", "etiqueta": "Dirección del viento", "tipo": "opciones", "valor": "cara",
             "opciones": [("cara", "De cara (en contra)"), ("espalda", "De espalda (a favor)")]},
            {"id": "vv", "etiqueta": "Velocidad del viento", "valor": 15, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "kg", "etiqueta": "Peso del ciclista más la bici", "valor": 80, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "pend", "etiqueta": "Pendiente", "valor": 0, "paso": "any", "unidad": "%"},
            {"id": "pos", "etiqueta": "Posición y bici", "tipo": "opciones", "valor": "0.32",
             "opciones": [("0.40", "Erguido (paseo o montaña)"), ("0.32", "Carretera, manos en las manetas"), ("0.28", "Carretera, manos abajo"), ("0.24", "Cabra o triatlón, acoplado")]},
        ],
        "calculo": r"""
if (!(v.vel > 0) || !(v.kg > 0)) return "Pon la velocidad y el peso.";
if (!(v.vv >= 0)) return "Pon la velocidad del viento (0 si no hay).";
var g = 9.81, rho = 1.204, crr = 0.005, ef = 0.97, cda = parseFloat(v.pos);
var s = v.vel / 3.6, w = v.vv / 3.6 * (v.dir === "cara" ? 1 : -1);
var th = Math.atan(v.pend / 100);
function pot(viento) { var rel = s + viento; var F = crr * v.kg * g * Math.cos(th) + v.kg * g * Math.sin(th) + 0.5 * rho * cda * rel * Math.abs(rel); return F * s / ef; }
var P = pot(w), P0 = pot(0);
var out = [["Potencia necesaria con viento (W)", Math.max(P, 0), "int"], ["Potencia sin viento (W)", Math.max(P0, 0), "int"],
           ["Diferencia por el viento (W)", Math.max(P, 0) - Math.max(P0, 0), "int"], ["Viento aparente (km/h)", (s + w) * 3.6, "num"],
           ["Gasto aproximado (kcal/h)", Math.max(P, 0) * 3.6 / 4.184 / 0.24, "int"]];
if (P <= 0) out.push(["Nota", "Con este viento y esta pendiente avanzas sin pedalear (o tendrías que frenar).", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La potencia que pones en los pedales vence tres fuerzas: la rodadura, la pendiente y el aire. El aire depende de la velocidad <em>relativa</em> al viento, por eso el viento de cara cuesta tanto:</p>
<code class="formula">P = [Crr·m·g·cos θ + m·g·sen θ + ½·ρ·CdA·(v + v<sub>viento</sub>)²] · v / η</code>
<p>Se usa Crr = 0,005 (buen asfalto y cubiertas de carretera), densidad del aire ρ = 1,204 kg/m³ (20 °C a nivel del mar), una eficiencia de la transmisión η = 0,97 y un área frontal efectiva CdA según la posición: de 0,40 m² erguido a 0,24 m² acoplado. El viento de espalda se resta.</p>
<h2>Ejemplo</h2>
<p>A 30 km/h en llano, 80 kg y manos en las manetas (CdA 0,32): sin viento hacen falta unos 149 W. Con 15 km/h de viento de cara la velocidad relativa del aire es de 45 km/h y la potencia sube a unos <strong>292 W</strong>, casi el doble.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado supone viento totalmente de cara o de espalda; el viento lateral queda en medio. Ir a rueda de otro ciclista ahorra entre un 25 % y un 40 % de la parte aerodinámica. El gasto en kcal supone una eficiencia muscular del 24 %, típica del pedaleo.</p>
""",
        "faq": [
            ("¿Por qué el viento de cara cuesta tanto?", "Porque la resistencia del aire crece con el cuadrado de la velocidad relativa. 15 km/h de viento a 30 km/h equivalen a pedalear a 45 km/h contra el aire: más del doble de fuerza aerodinámica."),
            ("¿Compensa el viento a favor lo que se pierde con el de cara?", "No del todo. En una ruta de ida y vuelta con viento, lo que ganas a favor es menos de lo que pierdes en contra, porque pasas más tiempo en el tramo lento."),
            ("¿Cómo bajo mi CdA?", "Bajando el tronco y metiendo los codos, con ropa ceñida y, en contrarreloj, con acoples. Pasar de las manetas a abajo ya ahorra un 10 % de resistencia aerodinámica."),
        ],
        "relacionadas": ["calorias-ciclismo", "vatios-por-kilo", "subida-puerto-ciclismo", "ftp-zonas-potencia"],
    },
    {
        "slug": "conversion-piscina-corta-larga",
        "titulo": "Convertir tiempos de natación entre piscina de 25 m y de 50 m",
        "titulo_seo": "Conversor de tiempos de natación: piscina corta (25 m) a larga (50 m) y al revés",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Convierte un tiempo de natación de piscina corta (25 m) a piscina larga (50 m) o al revés según el estilo, con factores orientativos.",
        "palabras": ["convertir tiempo piscina 25 a 50", "piscina corta piscina larga", "conversion tiempos natacion", "tiempo piscina olimpica", "25 metros a 50 metros natacion", "equivalencia marcas natacion"],
        "intro": "Pon tu tiempo, el estilo y en qué piscina lo hiciste. Verás el tiempo equivalente en la otra piscina y el ritmo por cada 100 metros.",
        "campos": [
            {"id": "t", "etiqueta": "Tiempo nadado (min:seg,centésimas)", "tipo": "texto", "valor": "1:00,00", "ejemplo": "1:05,30"},
            {"id": "dir", "etiqueta": "Piscina donde lo nadaste", "tipo": "opciones", "valor": "corta",
             "opciones": [("corta", "Piscina corta (25 m) → pasar a larga"), ("larga", "Piscina larga (50 m) → pasar a corta")]},
            {"id": "est", "etiqueta": "Estilo", "tipo": "opciones", "valor": "1.03",
             "opciones": [("1.03", "Libre (crol)"), ("1.06", "Espalda"), ("1.035", "Braza"), ("1.0350", "Mariposa"), ("1.045", "Estilos")]},
            {"id": "d", "etiqueta": "Distancia de la prueba", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
function seg(s) { var p = String(s).trim().replace(",", ".").split(":"), t = 0; for (var i = 0; i < p.length; i++) { var x = parseFloat(p[i]); if (isNaN(x) || x < 0) return NaN; t = t * 60 + x; } return t; }
function fmt(t) { t = Math.round(t * 100) / 100; var m = Math.floor(t / 60), s = t - m * 60; var ss = (s < 10 ? "0" : "") + s.toFixed(2).replace(".", ","); return m > 0 ? m + ":" + ss : s.toFixed(2).replace(".", ",") + " s"; }
var t = seg(v.t);
if (!(t > 0)) return "Escribe el tiempo como minutos:segundos,centésimas, por ejemplo 1:05,30, o solo segundos, por ejemplo 32,5.";
var f = parseFloat(v.est);
var t2 = v.dir === "corta" ? t * f : t / f;
var out = [["Tiempo equivalente en piscina " + (v.dir === "corta" ? "larga (50 m)" : "corta (25 m)"), fmt(t2), "texto"],
           ["Diferencia (s)", Math.abs(t2 - t), "num"], ["Factor aplicado", f, "num"]];
if (v.d > 0) { out.push(["Ritmo por 100 m en tu piscina", fmt(t / v.d * 100), "texto"]); out.push(["Ritmo por 100 m en la otra piscina", fmt(t2 / v.d * 100), "texto"]); }
return out;
""",
        "explicacion": """
<h2>Por qué no se nada igual en 25 m que en 50 m</h2>
<p>En una piscina corta hay el doble de virajes. En cada viraje te impulsas en la pared y buceas unos metros, que es más rápido que nadar. Por eso los tiempos en piscina corta son más bajos, sobre todo en espalda, donde el buceo con patada de delfín pesa mucho.</p>
<h2>Cómo se calcula</h2>
<p>Se multiplica el tiempo de piscina corta por un factor según el estilo para pasarlo a piscina larga, y se divide para hacer lo contrario:</p>
<code class="formula">Tiempo en 50 m = tiempo en 25 m × factor</code>
<p>Los factores (libre 1,03; braza y mariposa 1,035; estilos 1,045; espalda 1,06) son orientativos: salen de comparar las mejores marcas mundiales en las dos piscinas, que en libre difieren en torno a un 3 % y en espalda alrededor de un 6 %.</p>
<h2>Ejemplo</h2>
<p>Un 100 libre en 1:00,00 en piscina corta equivale a unos 60 × 1,03 = 61,80 s, es decir, <strong>1:01,80</strong> en piscina larga.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación. Si tus virajes son muy buenos, la diferencia real será mayor; si giras despacio o no buceas tras la pared, será menor. Para marcas mínimas oficiales de un campeonato, consulta siempre la normativa de tu federación: muchas no aceptan tiempos convertidos.</p>
""",
        "faq": [
            ("¿Por qué soy más rápido en piscina corta?", "Por los virajes: en un 100 hay tres virajes en piscina corta y uno en larga. Cada impulso en la pared y el buceo posterior es más rápido que nadar."),
            ("¿Sirve para piscinas de yardas?", "No. Las piscinas de 25 yardas (22,86 m) de Estados Unidos necesitan otra conversión porque la distancia es distinta."),
            ("¿Vale la conversión para las mínimas de un campeonato?", "Depende de la federación. Muchas piden la marca hecha en el tipo de piscina del campeonato; la conversión solo sirve como referencia."),
        ],
        "relacionadas": ["ritmo-natacion", "css-natacion", "swolf-natacion", "calorias-natacion"],
    },
    {
        "slug": "carga-sesion-rpe",
        "titulo": "Calculadora de carga de entrenamiento con RPE (sRPE), monotonía y strain",
        "titulo_seo": "Carga de entrenamiento sRPE: RPE × minutos, monotonía y strain semanal (Foster)",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la carga de cada día con el método sRPE de Foster (esfuerzo percibido × minutos), la carga semanal, la monotonía y el strain.",
        "palabras": ["carga sesion rpe", "srpe calculadora", "monotonia entrenamiento foster", "strain entrenamiento", "carga interna entrenamiento", "rpe por minutos", "unidades arbitrarias carga"],
        "intro": "Escribe los 7 días de la semana separados por punto y coma. Cada día va como minutos x RPE (de 0 a 10); pon 0 los días de descanso y une con + si hiciste dos sesiones.",
        "campos": [
            {"id": "s", "etiqueta": "Sesiones de la semana (minutos x RPE por día)", "tipo": "texto", "valor": "60x7; 0; 45x5; 90x8; 0; 30x4; 120x6", "ejemplo": "60x7; 0; 45x5+30x3; 90x8; 0; 30x4; 120x6"},
        ],
        "calculo": r"""
var dias = String(v.s).split(";"), c = [];
for (var i = 0; i < dias.length; i++) {
  var d = dias[i].trim(); if (d === "") continue;
  var tot = 0, ses = d.split("+");
  for (var j = 0; j < ses.length; j++) {
    var x = ses[j].trim().toLowerCase().replace(/,/g, ".");
    if (x === "0" || x === "") continue;
    var p = x.split(/[x×*]/);
    if (p.length !== 2) return "Revisa el día " + (c.length + 1) + ": escribe minutos x RPE, por ejemplo 60x7, o 0 si descansaste.";
    var mi = parseFloat(p[0]), r = parseFloat(p[1]);
    if (!(mi >= 0) || !(r >= 0) || r > 10) return "Revisa el día " + (c.length + 1) + ": los minutos tienen que ser positivos y el RPE de 0 a 10.";
    tot += mi * r;
  }
  c.push(tot);
}
if (c.length !== 7) return "Pon exactamente 7 días separados por punto y coma (has puesto " + c.length + ").";
var sum = 0; for (var k = 0; k < 7; k++) sum += c[k];
var media = sum / 7, sq = 0; for (var k2 = 0; k2 < 7; k2++) sq += Math.pow(c[k2] - media, 2);
var sd = Math.sqrt(sq / 7);
if (sum === 0) return "No hay ninguna sesión: todos los días están a 0.";
var mono = sd > 0 ? media / sd : NaN;
var out = [["Carga semanal (UA)", sum, "int"], ["Carga media diaria (UA)", media, "int"], ["Desviación típica diaria (UA)", sd, "int"]];
if (isFinite(mono)) {
  out.push(["Monotonía", mono, "num"]); out.push(["Strain (carga × monotonía)", sum * mono, "int"]);
  out.push(["Valoración de la monotonía", mono > 2 ? "Alta: alterna más días duros y suaves" : mono > 1.5 ? "Moderada" : "Buena variación entre días", "texto"]);
} else out.push(["Monotonía", "Todos los días tienen la misma carga: la monotonía no se puede calcular (es máxima).", "texto"]);
out.push(["Día de más carga (UA)", Math.max.apply(null, c), "int"]);
return out;
""",
        "explicacion": """
<h2>El método sRPE de Foster</h2>
<p>Carl Foster propuso medir la carga interna de una sesión multiplicando su duración por el esfuerzo percibido (RPE) en una escala de 0 a 10, preguntado unos 30 minutos después de acabar. El resultado se da en unidades arbitrarias (UA):</p>
<code class="formula">Carga de la sesión = minutos × RPE</code>
<p>Con las cargas de los 7 días (los de descanso cuentan como 0) se calculan:</p>
<code class="formula">Monotonía = carga media diaria / desviación típica diaria<br>Strain = carga semanal × monotonía</code>
<p>Aquí la desviación típica se calcula sobre los 7 días (desviación poblacional).</p>
<h2>Ejemplo</h2>
<p>Con 60x7; 0; 45x5; 90x8; 0; 30x4; 120x6 las cargas diarias son 420, 0, 225, 720, 0, 120 y 720 UA. La carga semanal es 2.205 UA, la media 315 UA y la desviación típica unos 289 UA. Monotonía = 315 / 289 ≈ <strong>1,09</strong> y strain ≈ 2.405.</p>
<h2>Cómo interpretarlo</h2>
<p>Foster observó que una monotonía por encima de 2 (todos los días parecidos) junto con un strain alto se asociaba a más enfermedades y sobreentrenamiento. Lo útil es comparar tus semanas entre sí: subidas bruscas de carga o strain merecen una semana más suave.</p>
""",
        "faq": [
            ("¿Qué escala de RPE uso?", "La escala CR-10 de Borg modificada: 0 reposo, 3 moderado, 5 duro, 7 muy duro y 10 máximo. Pregunta el RPE de toda la sesión unos 30 minutos después de terminar."),
            ("¿Cuentan el calentamiento y la vuelta a la calma?", "Sí: se usa la duración total de la sesión, incluido el calentamiento y la vuelta a la calma."),
            ("¿Qué diferencia hay con el TRIMP?", "El TRIMP usa la frecuencia cardiaca y necesita pulsómetro. El sRPE solo necesita un reloj y tu valoración del esfuerzo, y sirve también para fuerza y deportes de equipo."),
        ],
        "relacionadas": ["carga-entrenamiento-trimp", "carga-aguda-cronica", "volumen-entrenamiento", "tss-ciclismo"],
    },
    {
        "slug": "vam-test-pista",
        "titulo": "Calculadora de VAM (velocidad aeróbica máxima) con un test de pista y ritmos de series",
        "titulo_seo": "VAM con test de 5 o 6 minutos: velocidad aeróbica máxima y ritmos de series",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu velocidad aeróbica máxima (VAM) con la distancia de un test de 5 o 6 minutos y obtén ritmos de series al 70-110 % de la VAM.",
        "palabras": ["calculadora vam", "velocidad aerobica maxima", "test 6 minutos vam", "test 5 minutos vam", "ritmos series vam", "vam running", "porcentaje vam"],
        "intro": "Corre a tope durante 5 o 6 minutos en pista y apunta los metros recorridos. Verás tu VAM, tu VO2 máx. estimado y los ritmos para series a distintos porcentajes de la VAM.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia recorrida en el test", "valor": 1500, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "min", "etiqueta": "Duración del test", "tipo": "opciones", "valor": "6", "opciones": [("6", "6 minutos"), ("5", "5 minutos")]},
        ],
        "calculo": r"""
if (!(v.d > 0)) return "Pon los metros que recorriste en el test.";
var vam = v.d / 1000 / (parseFloat(v.min) / 60);
if (vam < 6 || vam > 30) return "La distancia no encaja con un test de " + v.min + " minutos. Revisa los metros.";
function rit(kmh) { var s = Math.round(3600 / kmh); return Math.floor(s / 60) + ":" + (s % 60 < 10 ? "0" : "") + (s % 60) + " min/km"; }
function t(m, kmh) { var s = m / (kmh / 3.6); var mm = Math.floor(s / 60), ss = Math.round(s - mm * 60); if (ss === 60) { mm++; ss = 0; } return (mm > 0 ? mm + ":" + (ss < 10 ? "0" : "") + ss : ss + " s"); }
var out = [["VAM (km/h)", vam, "num"], ["Ritmo a VAM", rit(vam), "texto"], ["VO2 máx. estimado (ml/kg/min)", vam * 3.5, "num"]];
var pc = [110, 105, 100, 95, 90, 80, 70];
for (var i = 0; i < pc.length; i++) { var k = vam * pc[i] / 100; out.push(["Al " + pc[i] + " % de VAM", rit(k) + " · 200 m en " + t(200, k) + " · 400 m en " + t(400, k), "texto"]); }
return out;
""",
        "explicacion": """
<h2>Qué es la VAM</h2>
<p>La velocidad aeróbica máxima es la velocidad más baja a la que alcanzas tu consumo máximo de oxígeno. Se puede aguantar unos 4 a 8 minutos, por eso un test a tope de 5 o 6 minutos da una buena estimación: tu velocidad media en el test es aproximadamente tu VAM.</p>
<code class="formula">VAM (km/h) = metros recorridos / 1.000 / (minutos / 60)</code>
<p>El VO2 máx. se estima multiplicando la VAM por 3,5, la relación clásica de Léger y Mercier para la carrera.</p>
<h2>Ejemplo</h2>
<p>1.500 metros en 6 minutos son 1,5 km en 0,1 horas: VAM = <strong>15 km/h</strong>, un ritmo de 4:00 min/km. El VO2 máx. estimado es 15 × 3,5 = 52,5 ml/kg/min. Al 100 % de VAM, cada 400 m se corren en 1:36.</p>
<h2>Cómo usar los porcentajes</h2>
<p>Las series cortas (30 s a 1 min, o 200-400 m) se suelen hacer al 100-110 % de la VAM; las de 1.000 m o más, al 90-95 %; el umbral está en torno al 80-85 %, y el rodaje suave por debajo del 70 %. Haz el test descansado, después de calentar, en pista y con buen tiempo.</p>
""",
        "faq": [
            ("¿Qué test es mejor, 5 o 6 minutos?", "Los dos dan resultados parecidos. El de 6 minutos es el más usado en atletismo popular; el de 5 minutos encaja mejor si eres muy rápido."),
            ("¿Cada cuánto repito el test?", "Cada 6 a 8 semanas, o al empezar un nuevo bloque de entrenamiento, para actualizar los ritmos."),
            ("¿Por qué no me sale igual que el test de Cooper?", "El test de Cooper dura 12 minutos y a ese tiempo ya no puedes ir a tu VAM: estima bien el VO2 máx., pero da una velocidad más baja."),
        ],
        "relacionadas": ["vo2max-cooper", "ritmo-series-entrenamiento", "vdot-daniels", "prediccion-tiempo-maraton"],
    },
    {
        "slug": "calorias-caminar-pendiente",
        "titulo": "Calorías caminando en cinta o en cuesta según la inclinación y la velocidad",
        "titulo_seo": "Calorías en cinta inclinada: gasto al caminar en cuesta (ecuación ACSM)",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas caminando en cinta o en cuesta según la velocidad, la inclinación, tu peso y los minutos, con la ecuación del ACSM.",
        "palabras": ["calorias cinta inclinada", "calorias caminar cuesta", "gasto caminar pendiente", "cinta inclinacion calorias", "12 3 30 calorias", "caminar en cuesta adelgazar", "ecuacion acsm caminar"],
        "intro": "Pon la velocidad, la inclinación de la cinta o de la cuesta, tu peso y cuánto tiempo caminas. Verás las calorías con y sin pendiente.",
        "campos": [
            {"id": "vel", "etiqueta": "Velocidad", "valor": 5, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "inc", "etiqueta": "Inclinación", "valor": 10, "paso": "any", "min": 0, "max": 40, "unidad": "%"},
            {"id": "kg", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Tiempo", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.vel > 0) || !(v.kg > 0) || !(v.min > 0)) return "Pon la velocidad, tu peso y los minutos.";
if (!(v.inc >= 0)) return "Pon la inclinación (0 si es llano).";
var S = v.vel * 1000 / 60, G = v.inc / 100, corre = v.vel > 7.5;
var vo2 = corre ? 0.2 * S + 0.9 * S * G + 3.5 : 0.1 * S + 1.8 * S * G + 3.5;
var vo20 = corre ? 0.2 * S + 3.5 : 0.1 * S + 3.5;
var kmin = vo2 * v.kg / 1000 * 5, k0 = vo20 * v.kg / 1000 * 5;
var out = [["Calorías totales (kcal)", kmin * v.min, "int"], ["Calorías por minuto (kcal)", kmin, "num"],
           ["Calorías en llano a la misma velocidad (kcal)", k0 * v.min, "int"], ["Calorías extra por la pendiente (kcal)", (kmin - k0) * v.min, "int"],
           ["Intensidad (MET)", vo2 / 3.5, "num"], ["Desnivel subido (m)", v.vel * 1000 * v.min / 60 * G / Math.sqrt(1 + G * G), "int"]];
if (corre) out.push(["Nota", "A más de 7,5 km/h se usa la ecuación de carrera del ACSM, porque a esa velocidad casi todo el mundo corre.", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usa la ecuación metabólica para caminar del American College of Sports Medicine (ACSM), que estima el oxígeno que consumes según la velocidad y la pendiente:</p>
<code class="formula">VO2 (ml/kg/min) = 0,1 × S + 1,8 × S × G + 3,5</code>
<p>S es la velocidad en metros por minuto y G la pendiente en tanto por uno (10 % = 0,10). Cada litro de oxígeno equivale a unas 5 kcal, así que las calorías por minuto son VO2 × peso / 1.000 × 5. Por encima de 7,5 km/h se usa la ecuación de carrera: 0,2 × S + 0,9 × S × G + 3,5.</p>
<h2>Ejemplo</h2>
<p>A 5 km/h (83,3 m/min), con un 10 % de inclinación y 70 kg: VO2 = 8,33 + 15,0 + 3,5 = 26,8 ml/kg/min. Son 26,8 × 70 / 1.000 × 5 = 9,4 kcal por minuto, unas <strong>282 kcal</strong> en 30 minutos. En llano serían solo 123 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>Es el gasto total, incluido el que tendrías en reposo. La ecuación es fiable entre unos 3 y 7 km/h; si te agarras a las barras de la cinta gastas bastante menos. En cuesta real, el viento y el terreno suben algo el gasto.</p>
""",
        "faq": [
            ("¿Cuánto se gasta en el entrenamiento 12-3-30?", "Es caminar 30 minutos al 12 % de inclinación a 3 millas por hora (4,8 km/h). Para una persona de 70 kg salen unas 300 kcal con esta ecuación."),
            ("¿Agarrarse a la cinta reduce las calorías?", "Sí. Apoyar los brazos descarga parte del peso y reduce el esfuerzo, a veces más de un 20 %. Camina con los brazos libres."),
            ("¿Es mejor caminar en cuesta o correr en llano?", "Caminar en cuesta da un gasto parecido con menos impacto en las articulaciones. Correr gasta más por minuto a igual sensación en personas entrenadas."),
        ],
        "relacionadas": ["marcha-nordica-pasos", "desnivel-tiempo-ruta", "calorias-ciclismo", "peso-mochila-senderismo"],
    },
{
        "slug": "calorias-esqui",
        "titulo": "Calculadora de calorías esquiando o haciendo snowboard",
        "titulo_seo": "Calorías quemadas esquiando o en snowboard: día de pistas y esquí de fondo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en un día de esquí alpino, snowboard o esquí de fondo según tu peso, las horas, el tiempo bajando y la intensidad.",
        "palabras": ["calorias esquiando", "calorias esqui", "cuantas calorias se queman esquiando", "calorias snowboard", "gasto calorico esqui de fondo", "calorias dia de esqui"],
        "intro": "Pon tu peso, las horas que pasas en pistas y qué parte de ese tiempo estás bajando de verdad (el resto es remonte, colas y paradas).",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "act", "etiqueta": "Modalidad e intensidad", "tipo": "opciones", "valor": "5.3",
             "opciones": [("4.3", "Esquí alpino o snowboard, suave"), ("5.3", "Esquí alpino o snowboard, moderado"),
                          ("8", "Esquí alpino o snowboard, intenso o competición"), ("6.8", "Esquí de fondo, lento"),
                          ("9", "Esquí de fondo, moderado"), ("12.5", "Esquí de fondo, rápido")]},
            {"id": "h", "etiqueta": "Horas en pistas", "valor": 4, "paso": "any", "min": 0, "unidad": "h"},
            {"id": "pct", "etiqueta": "Tiempo bajando o esquiando de verdad", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "ayuda": "En esquí alpino suele ser un 30–50 %; en esquí de fondo, casi el 100 %."},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.h > 0)) return "Pon las horas en pistas.";
if (!(v.pct >= 0) || v.pct > 100) return "El tiempo esquiando tiene que estar entre 0 % y 100 %.";
var met = Number(v.act), ha = v.h * v.pct / 100, hr = v.h - ha;
var ka = met * v.peso * ha, kr = 1.3 * v.peso * hr;
return [["Calorías en total (kcal)", ka + kr, "int"], ["Calorías esquiando (kcal)", ka, "int"],
        ["Calorías en remontes y paradas (kcal)", kr, "int"], ["Calorías por hora de esquí efectivo (kcal/h)", met * v.peso, "int"],
        ["Tiempo esquiando de verdad (h)", ha, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011), que miden cuántas veces más energía que en reposo gasta cada actividad. Para el esquí alpino y el snowboard, el compendio da valores <strong>solo para el tiempo activo</strong>: 4,3 METs suave, 5,3 moderado y 8 intenso. Para el esquí de fondo, 6,8, 9 y 12,5 METs según la velocidad.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<p>El tiempo en el telesilla, en las colas y parado se cuenta como estar de pie quieto (1,3 METs).</p>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg pasa 4 horas en pistas esquiando a ritmo moderado, la mitad del tiempo bajando: 5,3 × 70 × 2 = 742 kcal esquiando y 1,3 × 70 × 2 = 182 kcal en remontes. En total, unas <strong>924 kcal</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación media: el frío, la nieve pesada, el desnivel de las pistas y la técnica cambian bastante el gasto. Un principiante que se cae mucho y se levanta gasta más energía que un esquiador experto que baja relajado a la misma velocidad.</p>
""",
        "faq": [
            ("¿Se quema más esquiando o con snowboard?", "Son muy parecidos: el compendio les da los mismos METs. Lo que más cambia el gasto es la intensidad y cuánto tiempo estás bajando de verdad."),
            ("¿El frío hace gastar más calorías?", "Un poco, sobre todo si tiritas, pero con buena ropa el efecto es pequeño frente al del ejercicio."),
            ("¿Por qué el esquí de fondo gasta tanto?", "Porque mueves brazos y piernas sin parar y subes por tu propio pie: es uno de los deportes con más gasto energético por hora."),
        ],
        "relacionadas": ["calorias-ciclismo", "calorias-caminar-pendiente", "calorias-natacion", "hidratacion-deporte"],
    },
{
        "slug": "distancia-golpe-golf",
        "titulo": "Calculadora de distancia de un golpe de golf según la velocidad del palo",
        "titulo_seo": "Distancia de golf según la velocidad del palo: driver, maderas y hierros",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Estima la distancia de vuelo (carry) y la velocidad de bola de tu golpe de golf según la velocidad del palo: driver, maderas, híbridos y hierros.",
        "palabras": ["distancia golf velocidad palo", "velocidad de swing distancia", "cuanto pega el driver", "carry golf calculadora", "smash factor", "velocidad de bola golf", "distancia driver mph"],
        "intro": "Pon la velocidad de la cabeza del palo que te da el radar o el simulador y elige el palo. El resultado es la distancia de vuelo, sin contar lo que rueda la bola.",
        "campos": [
            {"id": "vel", "etiqueta": "Velocidad de la cabeza del palo", "valor": 95, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la velocidad", "tipo": "opciones", "valor": "mph",
             "opciones": [("mph", "Millas por hora (mph)"), ("kmh", "Kilómetros por hora (km/h)")]},
            {"id": "palo", "etiqueta": "Palo", "tipo": "opciones", "valor": "driver",
             "opciones": [("driver", "Driver"), ("madera", "Madera 3"), ("hibrido", "Híbrido"), ("h5", "Hierro 5"), ("h7", "Hierro 7"), ("pw", "Pitching wedge")]},
        ],
        "calculo": r"""
if (!(v.vel > 0)) return "Pon la velocidad del palo.";
var mph = v.u === "kmh" ? v.vel / 1.609344 : v.vel;
var p = {driver: [1.48, 2.43], madera: [1.48, 2.27], hibrido: [1.46, 2.25], h5: [1.40, 2.06], h7: [1.33, 1.91], pw: [1.23, 1.64]}[v.palo];
var bola = mph * p[0], yd = mph * p[1];
return [["Distancia de vuelo, carry (m)", yd * 0.9144, "int"], ["Distancia de vuelo, carry (yardas)", yd, "int"],
        ["Velocidad de bola estimada (mph)", bola, "int"], ["Velocidad de bola estimada (km/h)", bola * 1.609344, "int"],
        ["Factor de impacto (smash factor) supuesto", p[0], "num"]];
""",
        "explicacion": """
<h2>Cómo se estima</h2>
<p>La distancia depende sobre todo de la velocidad de la bola, y esta de la velocidad del palo y de la calidad del impacto (el <em>smash factor</em>, velocidad de bola dividida entre la del palo). La calculadora usa las proporciones de los promedios de los jugadores profesionales medidos con radar:</p>
<code class="formula">Velocidad de bola = velocidad del palo × smash factor<br>Carry ≈ velocidad del palo (mph) × yardas por mph del palo</code>
<p>Para el driver se usa un smash factor de 1,48 y unas 2,43 yardas por cada mph; para el hierro 7, 1,33 y 1,91 yardas por mph; el resto de palos, valores intermedios.</p>
<h2>Ejemplo</h2>
<p>Con el driver a 95 mph (153 km/h), la bola sale a unas 141 mph y vuela unas 231 yardas, es decir, unos <strong>211 metros</strong> de carry. Después la bola rueda, más o menos según el terreno.</p>
<h2>Cómo interpretarlo</h2>
<p>Es la distancia que lograría un golpe bien centrado y con un ángulo de salida y efecto parecidos a los de un profesional. Un jugador aficionado suele golpear algo peor (smash factor de 1,40–1,45 con el driver) y lanzar con más efecto, así que puede quedarse un 5–10 % por debajo. Para ganar metros, lo primero es centrar el golpe; después, subir la velocidad del palo.</p>
""",
        "faq": [
            ("¿Qué velocidad de palo tiene un aficionado?", "Con el driver, un aficionado masculino medio ronda las 90–95 mph y una aficionada las 70–75 mph. Los profesionales del circuito pasan de 110 mph."),
            ("¿Qué es el smash factor?", "La velocidad de bola dividida entre la del palo. Mide lo bien que transmites la energía: el máximo con un driver es de alrededor de 1,50."),
            ("¿Cuánto rueda la bola después del carry?", "Con el driver, entre 10 y 30 metros en una calle firme; casi nada si el terreno está blando o mojado. Con los hierros cortos, apenas unos metros."),
        ],
        "relacionadas": ["handicap-golf", "velocidad-saque-radar", "salto-vertical-potencia", "vatios-por-kilo"],
    },
    {
        "slug": "calorias-padel-tenis",
        "titulo": "Calculadora de calorías jugando al pádel o al tenis",
        "titulo_seo": "Calorías que se queman jugando al pádel o al tenis según peso y minutos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en un partido de pádel o de tenis según tu peso, los minutos de juego y si es individual, dobles, recreativo o de competición.",
        "palabras": ["calorias padel", "cuantas calorias se queman jugando al padel", "calorias tenis", "calorias partido de tenis", "gasto calorico padel", "calorias tenis dobles"],
        "intro": "Pon tu peso, cuánto dura el partido y elige el deporte y el tipo de partido.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Duración del partido", "valor": 90, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "dep", "etiqueta": "Deporte y tipo de partido", "tipo": "opciones", "valor": "padel-r",
             "opciones": [("padel-r", "Pádel recreativo"), ("padel-c", "Pádel de competición"),
                          ("tenis-d", "Tenis, dobles"), ("tenis-g", "Tenis, en general"), ("tenis-i", "Tenis, individuales"),
                          ("tenis-p", "Tenis, pelotear sin partido")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon la duración del partido.";
var met = {"padel-r": 6, "padel-c": 8, "tenis-d": 6, "tenis-g": 7.3, "tenis-i": 8, "tenis-p": 5}[v.dep];
var h = v.min / 60, kcal = met * v.peso * h;
return [["Calorías del partido (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
        ["Intensidad (METs)", met, "num"], ["Equivale a caminar a paso ligero durante (min)", kcal / (4.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): el tenis individual vale 8 METs, el tenis en general 7,3, los dobles 6 y pelotear sin jugar un partido 5. El compendio no tiene un valor propio para el pádel; como se juega siempre por parejas en una pista pequeña, se usa el de los dobles de tenis (6) para un partido recreativo y el de individuales (8) para uno de competición.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 75 kg que juega un partido de pádel recreativo de 90 minutos: 6 × 75 × 1,5 = <strong>675 kcal</strong>, unas 450 por hora. Es lo mismo que caminar a paso ligero (4,3 METs) algo más de dos horas.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una media: en un partido hay pausas entre puntos, cambios de lado y descansos, y eso ya está reflejado en los METs. Los puntos largos, el nivel de los jugadores y el calor pueden subir el gasto real; un partido muy tranquilo, bajarlo.</p>
""",
        "faq": [
            ("¿Se quema más jugando al pádel o al tenis?", "Un partido de tenis individual suele gastar más, porque cubres toda la pista tú solo. El pádel y los dobles de tenis tienen un gasto parecido."),
            ("¿Cuántas calorías se queman en una hora de pádel?", "Entre 350 y 500 kcal para una persona de 60–80 kg en un partido recreativo, y más en uno de competición."),
            ("¿Sirve para adelgazar?", "Ayuda a gastar energía y es más fácil de mantener que otros ejercicios porque es divertido, pero el peso depende sobre todo del balance entre lo que comes y lo que gastas."),
        ],
        "relacionadas": ["tamano-raqueta-padel", "calorias-esqui", "calorias-natacion", "hidratacion-deporte"],
    },
    {
        "slug": "calorias-saltar-comba",
        "titulo": "Calculadora de calorías saltando a la comba",
        "titulo_seo": "Calorías quemadas saltando a la comba según el peso, el ritmo y los minutos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas saltando a la comba según tu peso, los minutos y el ritmo de saltos, con los METs del Compendio de Actividades Físicas.",
        "palabras": ["calorias saltar comba", "calorias saltar a la cuerda", "cuantas calorias se queman saltando la comba", "comba 10 minutos calorias", "saltar cuerda adelgazar", "calorias comba por minuto"],
        "intro": "Pon tu peso, cuántos minutos saltas de verdad (sin contar los descansos) y a qué ritmo.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos saltando", "valor": 15, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "rit", "etiqueta": "Ritmo", "tipo": "opciones", "valor": "11.8",
             "opciones": [("8.3", "Lento: menos de 100 saltos por minuto"), ("11.8", "Moderado: 100 a 120 saltos por minuto"),
                          ("12.3", "Rápido: 120 a 160 saltos por minuto"), ("10", "Dobles (la cuerda pasa dos veces por salto)")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos que saltas.";
var met = Number(v.rit), kh = met * v.peso, k = kh * v.min / 60;
var sal = {"8.3": 90, "11.8": 110, "12.3": 140}[v.rit];
var out = [["Calorías quemadas (kcal)", k, "int"], ["Calorías por minuto (kcal/min)", kh / 60, "num"],
           ["Calorías por hora (kcal/h)", kh, "int"], ["Minutos para quemar 100 kcal", 100 / (kh / 60), "num"],
           ["Intensidad (METs)", met, "num"]];
if (sal) out.push(["Saltos aproximados", sal * v.min, "int"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos (versión de 2024, códigos 15550 a 15554). Un MET es el gasto en reposo, alrededor de 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = METs × peso (kg) × horas</code>
<ul>
<li>Ritmo lento (menos de 100 saltos por minuto, con rebote): 8,3 METs.</li>
<li>Ritmo moderado (100–120 saltos por minuto): 11,8 METs.</li>
<li>Ritmo rápido (120–160 saltos por minuto): 12,3 METs.</li>
<li>Dobles: 10 METs.</li>
</ul>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que salta 15 minutos a ritmo moderado: 11,8 × 70 × 0,25 = <strong>unas 206 kcal</strong>, casi 14 kcal por minuto. Es de los ejercicios con más gasto por minuto que se pueden hacer en casa.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuenta solo el tiempo saltando: si haces series de 1 minuto con 30 segundos de descanso, 15 minutos de sesión son 10 de salto. Los METs son medias de adultos; tu gasto real puede variar según tu forma física y tu técnica. Si empiezas, alterna series cortas con descansos y usa calzado con amortiguación sobre suelo que no sea duro.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman saltando 10 minutos a la comba?", "Una persona de 70 kg a ritmo moderado quema unas 140 kcal en 10 minutos de salto continuo; una de 60 kg, unas 120."),
            ("¿Es mejor saltar a la comba o correr?", "Por minuto, saltar a ritmo moderado gasta parecido a correr a unos 11–12 km/h. La comba es más corta e intensa y carga más los gemelos; correr es más fácil de mantener mucho rato."),
            ("¿Saltar más rápido quema mucho más?", "No tanto: entre ritmo moderado y rápido el compendio solo sube de 11,8 a 12,3 METs. Lo que más suma es aguantar más minutos saltando."),
        ],
        "relacionadas": ["calorias-quemadas", "calorias-diarias", "carga-sesion-rpe", "calorias-padel-tenis"],
    },
    {
        "slug": "tiempo-escalada-via-ferrata",
        "titulo": "Calculadora de tiempo de una vía ferrata",
        "titulo_seo": "Cuánto se tarda en hacer una vía ferrata: aproximación, ferrata y retorno",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Estima el tiempo total de una vía ferrata sumando la aproximación, el tramo equipado según su desnivel y dificultad (K1 a K6) y el retorno, con un margen.",
        "palabras": ["tiempo via ferrata", "cuanto se tarda en una via ferrata", "horario via ferrata", "via ferrata k3 tiempo", "desnivel via ferrata", "planificar via ferrata"],
        "intro": "Pon los datos de la reseña: la aproximación, el desnivel del tramo equipado, su dificultad y el camino de vuelta. Sirve para saber a qué hora salir.",
        "campos": [
            {"id": "akm", "etiqueta": "Aproximación: distancia", "valor": 1.5, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "ad", "etiqueta": "Aproximación: desnivel de subida", "valor": 200, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "fd", "etiqueta": "Desnivel del tramo equipado (ferrata)", "valor": 300, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "dif", "etiqueta": "Dificultad de la ferrata", "tipo": "opciones", "valor": "175",
             "opciones": [("250", "K1–K2, fácil (unos 250 m/h)"), ("175", "K3, media (unos 175 m/h)"),
                          ("125", "K4, difícil (unos 125 m/h)"), ("100", "K5–K6, muy difícil (unos 100 m/h)")]},
            {"id": "rkm", "etiqueta": "Retorno: distancia", "valor": 3, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "rd", "etiqueta": "Retorno: desnivel de bajada", "valor": 500, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "mar", "etiqueta": "Margen para paradas, colas y fotos", "valor": 15, "paso": "any", "min": 0, "unidad": "%"},
        ],
        "calculo": r"""
var nums = [v.akm, v.ad, v.fd, v.rkm, v.rd, v.mar];
for (var i = 0; i < nums.length; i++) if (!(nums[i] >= 0)) return "Los valores no pueden ser negativos.";
if (!(v.fd > 0)) return "Pon el desnivel del tramo equipado.";
var tramo = function (km, sube, baja) { var th = km / 4, tv = sube / 400 + baja / 600; return Math.max(th, tv) + Math.min(th, tv) / 2; };
var ta = tramo(v.akm, v.ad, 0), tf = v.fd / Number(v.dif), tr = tramo(v.rkm, 0, v.rd);
var tot = (ta + tf + tr) * (1 + v.mar / 100);
var hm = function (h) { var m = Math.round(h * 60); return Math.floor(m / 60) + " h " + (m % 60) + " min"; };
return [["Tiempo total con margen", hm(tot), "texto"], ["Aproximación", hm(ta), "texto"],
        ["Tramo equipado", hm(tf), "texto"], ["Retorno", hm(tr), "texto"],
        ["Tiempo total (horas)", tot, "num"]];
""",
        "explicacion": """
<h2>Cómo se estima</h2>
<p>El tiempo se divide en tres partes:</p>
<ul>
<li><strong>Aproximación y retorno</strong>: con el método del MIDE (el de los senderos señalizados), a 4 km/h en llano, 400 m/h de subida y 600 m/h de bajada. Se toma el mayor de los tiempos por distancia y por desnivel y se suma la mitad del menor.</li>
<li><strong>Tramo equipado</strong>: el desnivel dividido entre una velocidad vertical que baja con la dificultad: unos 250 m/h en K1–K2, 175 m/h en K3, 125 m/h en K4 y 100 m/h en K5–K6. Son valores orientativos para un grupo pequeño con experiencia, deducidos de los horarios habituales de las reseñas.</li>
<li><strong>Margen</strong>: un porcentaje para paradas, colas en los pasos estrechos, puentes y fotos.</li>
</ul>
<code class="formula">Total = (aproximación + desnivel de la ferrata / velocidad vertical + retorno) × (1 + margen)</code>
<h2>Ejemplo</h2>
<p>Aproximación de 1,5 km con 200 m de subida (41 min), ferrata K3 de 300 m de desnivel (300 / 175 = 1 h 43 min) y retorno de 3 km bajando 500 m (1 h 13 min). Suman unas 3 h 37 min y, con un 15 % de margen, <strong>unas 4 h 10 min</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la reseña da un horario, úsalo como referencia principal: esta calculadora sirve para comparar ferratas o para cuando la reseña no lo trae. Los grupos grandes, los principiantes y los días con mucha gente pueden tardar el doble en el tramo equipado. Sal con margen para terminar con luz y revisa la previsión: en una ferrata, la tormenta es el mayor peligro por el cable metálico.</p>
""",
        "faq": [
            ("¿Qué significan K1, K2… K6?", "Es la escala de dificultad de vías ferratas más usada: K1 es muy fácil, casi un sendero con cable, y K6 es extremadamente difícil, con desplomes y pasos de mucha fuerza de brazos."),
            ("¿Cuánto se tarda en una ferrata de 300 metros?", "En una K3 un grupo con experiencia tarda unas 1,5–2 horas solo en el tramo equipado; en una K1–K2, algo más de 1 hora. Hay que sumar la aproximación y el retorno."),
            ("¿Cuántas calorías se gastan en una vía ferrata?", "El Compendio de Actividades Físicas da unos 8 METs para la escalada en roca o montaña: una persona de 70 kg gasta unas 560 kcal por hora de tramo equipado."),
        ],
        "relacionadas": ["desnivel-tiempo-ruta", "peso-mochila-senderismo", "escalada-grados-conversion", "calorias-caminar-pendiente"],
    },
    {
        "slug": "calorias-esqui-travesia",
        "titulo": "Calculadora de calorías con raquetas de nieve o esquí de montaña",
        "titulo_seo": "Calorías en una travesía con raquetas de nieve o esquí de montaña según el desnivel",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías de una salida con raquetas de nieve o esquí de montaña según tu peso, el desnivel que subes, tu ritmo de subida y el tiempo de bajada.",
        "palabras": ["calorias raquetas de nieve", "calorias esqui de montaña", "calorias esqui de travesia", "gasto calorico raquetas", "calorias skimo", "cuantas calorias se queman con raquetas"],
        "intro": "Pon tu peso, la modalidad, el desnivel positivo de la salida, a qué ritmo subes (metros por hora) y cuánto tardas en bajar.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso (con la mochila)", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "mod", "etiqueta": "Modalidad", "tipo": "opciones", "valor": "raq",
             "opciones": [("raq", "Raquetas de nieve"), ("esq", "Esquí de montaña (travesía)")]},
            {"id": "des", "etiqueta": "Desnivel positivo", "valor": 800, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "vel", "etiqueta": "Ritmo de subida", "valor": 400, "paso": "any", "min": 1, "unidad": "m/h",
             "ayuda": "Con raquetas, 300–400 m/h es un ritmo normal; con esquís y focas, 400–600 m/h."},
            {"id": "int", "etiqueta": "Esfuerzo en la subida", "tipo": "opciones", "valor": "mod",
             "opciones": [("mod", "Moderado: puedes hablar"), ("int", "Intenso: vas a tope")]},
            {"id": "baj", "etiqueta": "Tiempo de bajada", "valor": 1.5, "paso": "any", "min": 0, "unidad": "h"},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.des >= 0) || !(v.vel > 0) || !(v.baj >= 0)) return "Revisa el desnivel, el ritmo y el tiempo de bajada.";
var raq = v.mod === "raq";
var ms = raq ? (v.int === "int" ? 10 : 5.3) : (v.int === "int" ? 15.5 : 11.3), mb = 5.3;
var ts = v.des / v.vel, ks = ms * v.peso * ts, kb = mb * v.peso * v.baj;
var hm = function (h) { var m = Math.round(h * 60); return Math.floor(m / 60) + " h " + (m % 60) + " min"; };
return [["Calorías en total (kcal)", ks + kb, "int"], ["Calorías en la subida (kcal)", ks, "int"],
        ["Calorías en la bajada (kcal)", kb, "int"], ["Tiempo de subida", hm(ts), "texto"],
        ["Calorías por cada 100 m de desnivel (kcal)", v.des > 0 ? ks / v.des * 100 : 0, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tiempo de subida sale del desnivel y tu ritmo (desnivel / metros por hora). A cada fase se le aplican los METs del Compendio de Actividades Físicas para adultos (2024):</p>
<ul>
<li><strong>Raquetas de nieve</strong>: 5,3 METs con esfuerzo moderado y 10 con esfuerzo intenso (códigos 19190 y 19192).</li>
<li><strong>Esquí de montaña, subida</strong>: 11,3 METs a ritmo moderado (el valor del esquí de fondo enérgico, 19100) y 15,5 a tope (esquí de fondo cuesta arriba con esfuerzo máximo, 19130).</li>
<li><strong>Bajada</strong>: 5,3 METs, el valor del esquí alpino moderado y de las raquetas con esfuerzo moderado.</li>
</ul>
<code class="formula">kcal = METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg sube 800 m con raquetas a 400 m/h y esfuerzo moderado: 2 horas de subida × 5,3 × 70 = 742 kcal. La bajada de 1,5 horas suma 5,3 × 70 × 1,5 = 557 kcal. En total, <strong>unas 1.300 kcal</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El compendio no tiene un valor propio para el esquí de montaña, así que se usan los del esquí de fondo más parecidos: tómalo como una estimación. La nieve profunda, abrir huella, el frío y una mochila pesada suben el gasto; por eso conviene poner tu peso con la mochila. Lleva comida y agua de sobra: en invierno se suda y se gasta más de lo que parece.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman con raquetas de nieve?", "Con esfuerzo moderado, unas 370 kcal por hora para una persona de 70 kg; subiendo fuerte o abriendo huella en nieve blanda, hasta unas 700."),
            ("¿Se gasta más con raquetas o con esquís de montaña?", "Subiendo, el esquí de montaña suele ser más intenso porque se avanza más rápido. Para el mismo desnivel el gasto es parecido, pero con esquís se sube y se baja en menos tiempo."),
            ("¿Cuenta el peso de la mochila?", "Sí: el gasto es proporcional al peso que mueves. Pon tu peso más el de la mochila y el equipo."),
        ],
        "relacionadas": ["calorias-esqui", "desnivel-tiempo-ruta", "calorias-caminar-pendiente", "peso-mochila-senderismo"],
    },
    {
        "slug": "tiempo-carrera-por-ritmo-temperatura",
        "titulo": "Calculadora de ritmo de carrera con calor y humedad",
        "titulo_seo": "Cuánto se ralentiza el ritmo de carrera con el calor y la humedad",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuánto ajustar tu ritmo de carrera con el calor y la humedad con la regla de la temperatura más el punto de rocío, y el tiempo final esperado.",
        "palabras": ["ritmo carrera calor", "correr con calor ritmo", "ajuste ritmo humedad", "punto de rocio correr", "cuanto se pierde corriendo con calor", "maraton con calor tiempo"],
        "intro": "Pon la temperatura y la humedad del día, el ritmo que harías con fresco y la distancia. La calculadora estima cuánto más lento conviene ir.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura", "valor": 25, "paso": "any", "min": -20, "max": 50, "unidad": "°C"},
            {"id": "hr", "etiqueta": "Humedad relativa", "valor": 60, "paso": "any", "min": 1, "max": 100, "unidad": "%"},
            {"id": "mm", "etiqueta": "Ritmo con tiempo fresco: minutos", "valor": 5, "paso": 1, "min": 0, "unidad": "min/km"},
            {"id": "ss", "etiqueta": "Ritmo con tiempo fresco: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "km", "etiqueta": "Distancia", "valor": 10, "paso": "any", "min": 0, "unidad": "km"},
        ],
        "calculo": r"""
if (!(v.hr > 0) || v.hr > 100) return "La humedad tiene que estar entre 1 % y 100 %.";
var rit = v.mm * 60 + v.ss;
if (!(rit > 0)) return "Pon tu ritmo con tiempo fresco.";
if (!(v.km > 0)) return "Pon la distancia.";
var a = 17.62, b = 243.12, g = Math.log(v.hr / 100) + a * v.t / (b + v.t), td = b * g / (a - g);
var suma = (v.t * 9 / 5 + 32) + (td * 9 / 5 + 32);
var P = [[100, 0], [110, 0.5], [120, 1], [130, 2], [140, 3], [150, 4.5], [160, 6], [170, 8], [180, 10]], pct = 0;
if (suma > 180) pct = 10;
else for (var i = 1; i < P.length; i++) if (suma <= P[i][0]) { pct = suma <= P[i - 1][0] ? P[i - 1][1] : P[i - 1][1] + (suma - P[i - 1][0]) / 10 * (P[i][1] - P[i - 1][1]); break; }
function mmss(s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
  return (h ? h + ":" + (m < 10 ? "0" : "") : "") + m + ":" + (x < 10 ? "0" : "") + x; }
var nr = rit * (1 + pct / 100);
var aviso = suma > 180 ? "Calor extremo: mejor no correr fuerte hoy" : (suma > 150 ? "Calor duro: hidrátate y baja el ritmo" : (suma > 120 ? "Algo de calor: nota el esfuerzo" : "Condiciones buenas"));
return [["Ralentización esperada (%)", pct, "num"], ["Ritmo ajustado (min/km)", mmss(nr), "texto"],
        ["Tiempo con fresco", mmss(rit * v.km), "texto"], ["Tiempo esperado con este tiempo", mmss(nr * v.km), "texto"],
        ["Punto de rocío (°C)", td, "num"], ["Temperatura + punto de rocío (°F)", suma, "num"], ["Valoración", aviso, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Con calor, el cuerpo manda sangre a la piel para enfriarse y queda menos para los músculos. La humedad empeora las cosas porque el sudor se evapora peor. Una regla muy usada por los entrenadores de carrera (popularizada por el entrenador estadounidense Mark Hadley) suma la temperatura y el <strong>punto de rocío</strong>, los dos en grados Fahrenheit, y da un porcentaje de ajuste del ritmo:</p>
<ul>
<li>100 o menos: sin ajuste · 101–110: hasta 0,5 % · 111–120: 0,5–1 % · 121–130: 1–2 %</li>
<li>131–140: 2–3 % · 141–150: 3–4,5 % · 151–160: 4,5–6 % · 161–170: 6–8 % · 171–180: 8–10 %</li>
<li>Más de 180: no es recomendable correr fuerte.</li>
</ul>
<p>La calculadora obtiene el punto de rocío con la fórmula de Magnus a partir de la temperatura y la humedad, y reparte el ajuste de forma proporcional dentro de cada tramo.</p>
<h2>Ejemplo</h2>
<p>A 25 °C con un 60 % de humedad, el punto de rocío es de 16,7 °C. En Fahrenheit, 77 + 62 = 139: corresponde un ajuste de cerca del 2,9 %. Un ritmo de 5:00 min/km pasa a <strong>unos 5:09 min/km</strong>, y unos 10 km que harías en 50:00 se van a unos 51:27.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una guía, no una ley física: quien está aclimatado al calor pierde menos, y quien viene del frío, más. En competición, sal a un ritmo ajustado y aprieta solo al final si te encuentras bien. Bebe antes de tener sed, busca la sombra y para si notas mareo, escalofríos o dolor de cabeza: son síntomas de golpe de calor.</p>
""",
        "faq": [
            ("¿Cuánto se pierde corriendo con calor?", "Con 25 °C y humedad media, alrededor de un 3 % del ritmo; con 30 °C y mucha humedad, un 6–8 %. En un maratón son varios minutos."),
            ("¿Qué es el punto de rocío?", "La temperatura a la que el aire se saturaría de agua. Cuanto más alto, más humedad hay y peor se evapora el sudor: por encima de 18–20 °C se nota mucho al correr."),
            ("¿Por qué se suma en Fahrenheit?", "Porque la regla se creó así y los tramos están en esa escala. La calculadora hace la conversión por ti."),
        ],
        "relacionadas": ["hidratacion-deporte", "ritmo-series-entrenamiento", "prediccion-tiempo-maraton", "ritmo-carrera-desnivel"],
    },
    {
        "slug": "calorias-entrenamiento-pesas",
        "titulo": "Calculadora de calorías haciendo pesas o circuito",
        "titulo_seo": "Calorías quemadas en una sesión de pesas, circuito o kettlebell",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en una sesión de pesas, ejercicios con tu peso, circuito o kettlebell, con los METs del Compendio de Actividades Físicas.",
        "palabras": ["calorias pesas", "cuantas calorias se queman haciendo pesas", "calorias gimnasio una hora", "calorias entrenamiento de fuerza", "calorias circuito", "calorias kettlebell"],
        "intro": "Pon tu peso, los minutos de la sesión (con los descansos normales entre series) y el tipo de entrenamiento.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos de entrenamiento", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "tipo", "etiqueta": "Tipo de entrenamiento", "tipo": "opciones", "valor": "3.5",
             "opciones": [("3.5", "Pesas: varios ejercicios de 8–15 repeticiones (3,5 METs)"), ("5", "Sentadillas y peso muerto (5 METs)"),
                          ("6", "Pesas intensas: powerlifting o culturismo (6 METs)"), ("3", "Ejercicios con tu peso, suave (3 METs)"),
                          ("6.5", "Ejercicios con tu peso, intenso (6,5 METs)"), ("5.0", "Circuito moderado (5 METs)"),
                          ("7.5", "Circuito intenso con poco descanso (7,5 METs)"), ("9.8", "Swings con kettlebell (9,8 METs)")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de entrenamiento.";
var met = Number(v.tipo), kh = met * v.peso, k = kh * v.min / 60;
return [["Calorías quemadas (kcal)", k, "int"], ["Calorías por hora (kcal/h)", kh, "int"],
        ["Calorías por minuto (kcal/min)", kh / 60, "num"], ["Calorías extra sobre estar en reposo (kcal)", (met - 1) * v.peso * v.min / 60, "int"],
        ["Intensidad (METs)", met, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos (versión de 2024, apartado de acondicionamiento físico, códigos 02032 a 02058). Un MET equivale al gasto en reposo, alrededor de 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = METs × peso (kg) × horas</code>
<ul>
<li>Pesas con varios ejercicios de 8–15 repeticiones: 3,5 METs. Sentadillas y peso muerto: 5. Powerlifting o culturismo intenso: 6.</li>
<li>Ejercicios con el propio peso (sentadillas, zancadas, flexiones): 3 METs suaves y 6,5 intensos.</li>
<li>Circuito moderado: 5 METs. Circuito intenso con poco descanso, incluso con kettlebell: 7,5. Swings con kettlebell: 9,8.</li>
</ul>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que hace una hora de pesas con varios ejercicios: 3,5 × 70 × 1 = <strong>245 kcal</strong>. Si la sesión fuera un circuito intenso, serían 7,5 × 70 = 525 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>Las pesas gastan menos calorías durante la sesión que correr o nadar, pero su objetivo es otro: ganar fuerza y músculo. Los METs ya tienen en cuenta descansos normales entre series; si pasas mucho rato con el móvil, cuenta solo el tiempo activo. Las «calorías extra» restan lo que gastarías igualmente sin entrenar.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una hora de gimnasio?", "Una persona de 70 kg gasta unas 245 kcal en una hora de pesas normal y de 350 a 525 kcal si hace circuitos con poco descanso."),
            ("¿Se queman calorías después de entrenar con pesas?", "Sí, el metabolismo sigue algo elevado unas horas, pero suele ser poco: del orden de un 5–10 % extra de lo que gastaste en la sesión."),
            ("¿Qué gasta más, pesas o cardio?", "Por minuto, el cardio continuo suele gastar más. Pero los circuitos intensos y los swings con kettlebell se acercan a correr a ritmo suave."),
        ],
        "relacionadas": ["una-repeticion-maxima", "volumen-entrenamiento", "proteina-deportistas", "calorias-saltar-comba"],
    },
    {
        "slug": "indice-esfuerzo-escalera",
        "titulo": "Calculadora de calorías subiendo escaleras",
        "titulo_seo": "Calorías y tiempo subiendo escaleras según los pisos y tu peso",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas y el tiempo que tardas subiendo escaleras según los pisos, las veces, tu peso y el ritmo, con los METs del Compendio.",
        "palabras": ["calorias subir escaleras", "cuantas calorias se queman subiendo escaleras", "subir escaleras adelgazar", "calorias por piso", "subir escaleras ejercicio", "escaleras en vez de ascensor calorias"],
        "intro": "Pon tu peso, cuántos pisos subes, cuántas veces y a qué ritmo. Cuenta solo la subida.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "pisos", "etiqueta": "Pisos que subes", "valor": 5, "paso": "any", "min": 0},
            {"id": "alt", "etiqueta": "Altura de cada piso", "valor": 3, "paso": "any", "min": 0, "unidad": "m",
             "ayuda": "En un edificio de viviendas, unos 3 m (unos 17–18 escalones)."},
            {"id": "veces", "etiqueta": "Veces que subes", "valor": 4, "paso": 1, "min": 1,
             "ayuda": "Por ejemplo, al día, o en las series de un entrenamiento."},
            {"id": "rit", "etiqueta": "Ritmo", "tipo": "opciones", "valor": "gen",
             "opciones": [("len", "Lento (unos 40 escalones por minuto)"), ("gen", "Normal (unos 60 escalones por minuto)"),
                          ("rap", "Rápido, de uno en uno (unos 90 escalones por minuto)"), ("dos", "De dos en dos (unos 70 escalones por minuto)")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.pisos > 0) || !(v.alt > 0) || !(v.veces >= 1)) return "Pon los pisos, la altura de cada piso y las veces que subes.";
var R = {len: [4.5, 40], gen: [6.8, 60], rap: [9.3, 90], dos: [7.5, 70]}[v.rit];
var h = v.pisos * v.alt * v.veces, esc = h / 0.17, min = esc / R[1];
var k = R[0] * v.peso * min / 60;
return [["Calorías quemadas (kcal)", k, "int"], ["Tiempo subiendo (min)", min, "num"], ["Escalones (de 17 cm)", esc, "int"],
        ["Metros de desnivel", h, "num"], ["Calorías por piso (kcal)", k / (v.pisos * v.veces), "num"],
        ["Trabajo mecánico de subir tu peso (kcal)", v.peso * 9.81 * h / 4184, "num"], ["Intensidad (METs)", R[0], "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos (versión de 2024): subir escaleras despacio, 4,5 METs; a ritmo normal, 6,8; rápido de uno en uno, 9,3; y de dos en dos, 7,5. El tiempo se estima con un escalón de 17 cm y un ritmo típico de escalones por minuto para cada caso.</p>
<code class="formula">Escalones = pisos × altura × veces / 0,17<br>Minutos = escalones / escalones por minuto · kcal = METs × peso × horas</code>
<p>También se muestra el trabajo mecánico de elevar tu cuerpo (peso × 9,81 × altura). El gasto real es unas cuatro o cinco veces mayor, porque los músculos convierten solo un 20–25 % de la energía en movimiento.</p>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que sube 5 pisos de 3 m cuatro veces al día salva 60 m de desnivel: unos 353 escalones. A ritmo normal tarda unos 5,9 minutos y gasta 6,8 × 70 × 5,9 / 60 = <strong>unas 47 kcal</strong>, algo más de 2 kcal por piso.</p>
<h2>Cómo interpretarlo</h2>
<p>Subir escaleras es de las actividades del día a día con más gasto por minuto: a ritmo normal, más que caminar rápido. Bajarlas gasta mucho menos (unos 3,5 METs) y no está incluido. Si te cuesta, empieza por unos pisos y sube poco a poco; si tienes problemas de rodilla o de corazón, consúltalo con tu médico.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman subiendo un piso?", "Una persona de 70 kg gasta unas 2 kcal por cada piso de 3 m a ritmo normal. Parece poco, pero subir 10 pisos al día son unas 100 kcal a la semana laboral."),
            ("¿Es mejor subir de dos en dos?", "De dos en dos trabajas más los glúteos y los cuádriceps y subes antes, pero el gasto por minuto es parecido a subir de uno en uno a buen ritmo."),
            ("¿Cuenta bajar las escaleras?", "Gasta poco, alrededor de la mitad que subirlas, y carga más las rodillas. Esta calculadora solo cuenta la subida."),
        ],
        "relacionadas": ["calorias-caminar-pendiente", "marcha-nordica-pasos", "desnivel-tiempo-ruta", "calorias-saltar-comba"],
    },
    {
        "slug": "calorias-yoga-pilates",
        "titulo": "Calculadora de calorías en una clase de yoga o pilates",
        "titulo_seo": "Calorías quemadas haciendo yoga o pilates según el tipo, el peso y los minutos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en una clase de yoga (hatha, vinyasa, power, caliente) o de pilates según tu peso y los minutos, con el Compendio de 2024.",
        "palabras": ["calorias yoga", "calorias pilates", "cuantas calorias se queman haciendo yoga", "calorias clase pilates", "calorias power yoga", "calorias yoga 1 hora"],
        "intro": "Elige el tipo de clase y pon tu peso y cuánto dura.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 65, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Duración de la clase", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "tipo", "etiqueta": "Tipo de clase", "tipo": "opciones", "valor": "2.3",
             "opciones": [("2.3", "Yoga hatha o yoga en general"), ("2.7", "Yoga vinyasa"), ("3.0", "Yoga caliente (bikram o hot yoga)"),
                          ("3.5", "Saludos al sol seguidos"), ("4.0", "Power yoga"), ("2.0", "Yoga de respiración y relajación"),
                          ("2.8", "Pilates en general"), ("1.8", "Pilates suelo tradicional, suave")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de la clase.";
var met = Number(v.tipo), kh = met * v.peso, k = kh * v.min / 60;
return [["Calorías quemadas (kcal)", k, "int"], ["Calorías por hora (kcal/h)", kh, "int"],
        ["Calorías por minuto (kcal/min)", kh / 60, "num"], ["Calorías por encima del reposo (kcal)", (met - 1) * v.peso * v.min / 60, "int"],
        ["Intensidad (METs)", met, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos (versión de 2024, códigos 02103 a 02185). Un MET es el gasto en reposo, alrededor de 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = METs × peso (kg) × horas</code>
<ul>
<li>Yoga de respiración y relajación: 2,0 METs. Yoga hatha o general: 2,3. Vinyasa: 2,7. Yoga caliente: 3,0. Saludos al sol: 3,5. Power yoga: 4,0.</li>
<li>Pilates suelo tradicional: 1,8 METs. Pilates en general: 2,8.</li>
</ul>
<h2>Ejemplo</h2>
<p>Una persona de 65 kg en una clase de yoga hatha de 60 minutos: 2,3 × 65 × 1 = <strong>unas 150 kcal</strong>. En una clase de power yoga de la misma duración gastaría 4 × 65 = 260 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>El total incluye lo que gastarías igualmente sentado; la línea «por encima del reposo» es lo que de verdad añade la clase. El yoga y el pilates no gastan tantas calorías como correr o nadar, pero mejoran la fuerza del tronco, la movilidad y el equilibrio. Las clases con muchas posturas encadenadas y sin pausas se acercan al power yoga; las de estiramientos y relajación, a los valores más bajos.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una hora de yoga?", "Una persona de 65 kg quema unas 150 kcal en una hora de yoga hatha y unas 260 kcal en power yoga."),
            ("¿Se quema más con yoga o con pilates?", "Son parecidos: una clase de pilates general (2,8 METs) gasta algo más que una de yoga hatha (2,3) y menos que el power yoga (4,0)."),
            ("¿El yoga caliente quema muchas más calorías?", "Algo más, pero menos de lo que parece: se suda mucho por el calor, pero el gasto medido es de unos 3 METs, como una clase de pilates algo intensa."),
        ],
        "relacionadas": ["calorias-entrenamiento-pesas", "calorias-baile-zumba", "calorias-saltar-comba", "calorias-caminar-pendiente"],
    },
    {
        "slug": "calorias-baile-zumba",
        "titulo": "Calculadora de calorías bailando o en una clase de zumba",
        "titulo_seo": "Calorías quemadas bailando: zumba, salsa, flamenco, baile de salón y aeróbic",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas bailando zumba, salsa, flamenco, ballet, bailes de salón o en una discoteca, según tu peso y los minutos.",
        "palabras": ["calorias zumba", "calorias bailando", "cuantas calorias se queman bailando", "calorias clase zumba 1 hora", "calorias bailar salsa", "calorias flamenco"],
        "intro": "Elige el tipo de baile y pon tu peso y los minutos que bailas.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 65, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos bailando", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "tipo", "etiqueta": "Tipo de baile", "tipo": "opciones", "valor": "zc",
             "opciones": [("zc", "Zumba en clase"), ("zv", "Zumba en casa con un vídeo"), ("ab", "Aeróbic de bajo impacto"),
                          ("aa", "Aeróbic de alto impacto"), ("sp", "Salsa en pareja"), ("sv", "Salsa siguiendo un vídeo"),
                          ("fl", "Flamenco"), ("ba", "Ballet, danza moderna o jazz (clase)"), ("sl", "Baile de salón lento"),
                          ("sr", "Baile de salón rápido"), ("di", "Bailar en una discoteca o fiesta"), ("cl", "Claqué")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos que bailas.";
var M = {zc: 6.5, zv: 5.5, ab: 4.8, aa: 8.0, sp: 4.8, sv: 6.3, fl: 8.5, ba: 5.0, sl: 3.0, sr: 5.5, di: 4.3, cl: 4.8};
var met = M[v.tipo], kh = met * v.peso, k = kh * v.min / 60;
return [["Calorías quemadas (kcal)", k, "int"], ["Calorías por hora (kcal/h)", kh, "int"],
        ["Calorías por minuto (kcal/min)", kh / 60, "num"], ["Minutos para quemar 100 kcal", 100 / (kh / 60), "num"],
        ["Intensidad (METs)", met, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos (versión de 2024: zumba y aeróbic, códigos 02005, 02006, 02310 y 02315; bailes, códigos 03010 a 03091). Un MET es el gasto en reposo, alrededor de 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = METs × peso (kg) × horas</code>
<ul>
<li>Zumba en clase: 6,5 METs; en casa con vídeo: 5,5.</li>
<li>Aeróbic de bajo impacto: 4,8; de alto impacto: 8,0.</li>
<li>Salsa en pareja: 4,8; siguiendo un vídeo: 6,3. Flamenco: 8,5. Ballet, moderno o jazz: 5,0. Claqué: 4,8.</li>
<li>Baile de salón lento: 3,0; rápido: 5,5. Bailar en una discoteca: 4,3.</li>
</ul>
<h2>Ejemplo</h2>
<p>Una persona de 65 kg en una clase de zumba de una hora: 6,5 × 65 × 1 = <strong>unas 423 kcal</strong>, unas 7 kcal por minuto.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuenta solo el tiempo que bailas: en una clase de una hora con calentamiento, estiramientos y pausas, el baile efectivo puede quedarse en 45 minutos. Los METs son medias de adultos; si bailas con mucha energía y saltos gastarás más, y si vas más suave, menos.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una clase de zumba?", "Una persona de 65 kg quema unas 420 kcal en una hora de zumba en clase, y unas 360 kcal si la hace en casa con un vídeo."),
            ("¿Bailar quema muchas calorías?", "Sí: un baile movido como el flamenco o el aeróbic de alto impacto gasta tanto como correr suave. Un baile de salón lento, en cambio, es una actividad ligera."),
            ("¿Cuánto hay que bailar para quemar 300 kcal?", "Con zumba en clase, una persona de 65 kg necesita unos 43 minutos; bailando en una fiesta, algo más de una hora."),
        ],
        "relacionadas": ["calorias-yoga-pilates", "calorias-saltar-comba", "calorias-entrenamiento-pesas", "calorias-padel-tenis"],
    },
    {
        "slug": "ritmo-medio-maraton-objetivo",
        "titulo": "Calculadora de ritmo para media maratón: ritmo por km y tiempos de paso",
        "titulo_seo": "Ritmo para tu objetivo de media maratón: min/km y tiempos de paso cada 5 km",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Pon tu tiempo objetivo en la media maratón y te da el ritmo por kilómetro, la velocidad y los tiempos de paso en los 5, 10, 15 y 20 km.",
        "palabras": ["ritmo media maraton", "media maraton en 1h45 ritmo", "tiempos de paso media maraton", "ritmo por km media maraton", "media maraton sub 2 horas ritmo", "calculadora media maraton"],
        "intro": "Pon el tiempo en el que quieres acabar la media maratón (21,0975 km). Si quieres ir de menos a más, elige un parcial negativo.",
        "campos": [
            {"id": "h", "etiqueta": "Horas", "valor": 1, "paso": 1, "min": 0},
            {"id": "m", "etiqueta": "Minutos", "valor": 45, "paso": 1, "min": 0, "max": 59},
            {"id": "s", "etiqueta": "Segundos", "valor": 0, "paso": 1, "min": 0, "max": 59},
            {"id": "neg", "etiqueta": "Reparto del esfuerzo", "tipo": "opciones", "valor": "0",
             "opciones": [("0", "Ritmo constante"), ("1", "Parcial negativo suave: la segunda mitad un 1 % más rápida"),
                          ("2", "Parcial negativo: la segunda mitad un 2 % más rápida")]},
        ],
        "calculo": r"""
var t = v.h * 3600 + v.m * 60 + v.s;
if (!(t > 0)) return "Pon el tiempo objetivo.";
var D = 21.0975;
function mmss(s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
  return (h ? h + ":" + (m < 10 ? "0" : "") : "") + m + ":" + (x < 10 ? "0" : "") + x; }
var f = Number(v.neg) / 100;
var p1 = t / (D / 2 * (2 - f));
var p2 = p1 * (1 - f);
function paso(km) { return km <= D / 2 ? km * p1 : D / 2 * p1 + (km - D / 2) * p2; }
var r = [["Ritmo medio (min/km)", mmss(t / D), "texto"], ["Velocidad media (km/h)", D / (t / 3600), "num"]];
if (f > 0) { r.push(["Ritmo primera mitad (min/km)", mmss(p1), "texto"]); r.push(["Ritmo segunda mitad (min/km)", mmss(p2), "texto"]); }
[5, 10, 15, 20].forEach(function (k) { r.push(["Paso por el km " + k, mmss(paso(k)), "texto"]); });
r.push(["Paso por la media (10,55 km)", mmss(paso(D / 2)), "texto"]);
r.push(["Llegada (21,0975 km)", mmss(t), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La media maratón mide 21,0975 km. El ritmo medio es el tiempo objetivo dividido entre la distancia, y el tiempo de paso por cada punto es el ritmo multiplicado por los kilómetros recorridos:</p>
<code class="formula">Ritmo (s/km) = tiempo objetivo (s) / 21,0975<br>Paso por el km X = ritmo × X</code>
<p>Con parcial negativo, la segunda mitad se corre un 1 % o un 2 % más rápida que la primera, y los ritmos se ajustan para que el tiempo final sea el mismo.</p>
<h2>Ejemplo</h2>
<p>Para acabar en 1:45:00 (6300 segundos) hay que correr a 6300 / 21,0975 = 298,6 s/km, es decir, a <strong>4:59 por kilómetro</strong> (12,06 km/h). Se pasa por el km 5 en 24:53, por el 10 en 49:46, por el 15 en 1:14:39 y por el 20 en 1:39:32.</p>
<h2>Cómo interpretarlo</h2>
<p>Los GPS suelen medir algo más de distancia que la oficial porque no siempre se corre por la línea más corta: muchos corredores apuntan a un ritmo 2 o 3 segundos por kilómetro más rápido que el teórico. Usa los tiempos de paso de las marcas kilométricas del recorrido, que son más fiables que el reloj. Salir demasiado rápido en los primeros kilómetros es el error más habitual: un parcial negativo suave suele dar mejores resultados.</p>
""",
        "faq": [
            ("¿A qué ritmo hay que correr una media maratón en menos de 2 horas?", "A 5:41 por kilómetro o más rápido. Para ir con margen, muchos corredores apuntan a 5:35–5:38."),
            ("¿Qué ritmo es una media maratón en 1:30?", "4:16 por kilómetro, unos 14 km/h. Se pasa por el km 10 en unos 42:40."),
            ("¿Es mejor correr a ritmo constante o hacer parcial negativo?", "Lo más eficiente es un ritmo casi constante o una segunda mitad ligeramente más rápida. Salir fuerte y aguantar suele acabar en una segunda mitad mucho más lenta."),
        ],
        "relacionadas": ["prediccion-tiempo-maraton", "tiempo-carrera-por-ritmo-temperatura", "vdot-daniels", "ritmo-series-entrenamiento"],
    },
    {
        "slug": "calorias-remo-kayak",
        "titulo": "Calculadora de calorías en kayak, piragua o paddle surf",
        "titulo_seo": "Calorías quemadas remando en kayak, piragua o paddle surf según peso y minutos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas remando en kayak, en piragua o canoa o haciendo paddle surf según tu peso, los minutos y la intensidad.",
        "palabras": ["calorias kayak", "calorias paddle surf", "cuantas calorias se queman en piragua", "calorias remar canoa", "gasto calorico kayak hora", "paddle surf adelgazar"],
        "intro": "Pon tu peso, cuánto tiempo remas y elige la actividad y el ritmo.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Tiempo remando", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Actividad y ritmo", "tipo": "opciones", "valor": "kay",
             "opciones": [("can-s", "Piragua o canoa de paseo, suave (menos de 6 km/h)"), ("can-m", "Piragua o canoa a ritmo moderado (6–9 km/h)"),
                          ("can-v", "Piragua o canoa a ritmo fuerte (más de 9 km/h)"), ("kay", "Kayak, esfuerzo moderado"),
                          ("sup", "Paddle surf (remo de pie)"), ("can-c", "Piragüismo de competición o entrenamiento intenso")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos que remas.";
var met = {"can-s": 2.8, "can-m": 5.8, "can-v": 12.5, "kay": 5, "sup": 6, "can-c": 12}[v.act];
var kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
        ["Intensidad (METs)", met, "num"], ["Equivale a caminar a paso ligero durante (min)", kcal / (4.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011), que indican cuántas veces más energía que en reposo gasta cada actividad: la canoa o piragua de paseo vale 2,8 METs; a ritmo moderado, 5,8; a ritmo fuerte, 12,5; el kayak a esfuerzo moderado, 5; el paddle surf, 6, y el piragüismo de competición, 12.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que hace una hora de kayak a esfuerzo moderado: 5 × 70 × 1 = <strong>350 kcal</strong>. La misma hora en paddle surf serían 420 kcal, y remando fuerte en piragua, unas 875.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación media. El viento en contra, las corrientes, las olas o llevar carga suben el gasto; dejarse llevar o parar a menudo lo bajan. En el paddle surf, mantener el equilibrio con olas también hace trabajar más el tronco y las piernas.</p>
""",
        "faq": [
            ("¿Se queman más calorías en kayak o en paddle surf?", "A un ritmo parecido, el paddle surf gasta algo más (6 METs frente a 5), porque además de remar hay que mantener el equilibrio de pie."),
            ("¿Cuántas calorías se queman en una hora de piragua?", "Para una persona de 70 kg, unas 200 kcal de paseo, 400 a ritmo moderado y más de 800 remando fuerte."),
            ("¿Qué músculos trabaja el kayak?", "Sobre todo la espalda, los hombros, los brazos y el tronco, que es el que genera el giro de la palada. Las piernas ayudan a estabilizar y empujar."),
        ],
        "relacionadas": ["calorias-quemadas", "calorias-natacion", "ritmo-remo-ergometro", "calorias-diarias"],
    },
    {
        "slug": "ritmo-10k-objetivo",
        "titulo": "Calculadora de ritmo para correr 10 km en un tiempo objetivo",
        "titulo_seo": "Ritmo por kilómetro para bajar de 50, 45 o 40 minutos en 10 km",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el ritmo por kilómetro que necesitas para correr un 10K en el tiempo que quieras, la velocidad media y los tiempos de paso de cada kilómetro.",
        "palabras": ["ritmo 10k", "ritmo para bajar de 50 minutos en 10k", "ritmo 10 km en 45 minutos", "tiempos de paso 10k", "a que ritmo correr un 10k", "sub 40 10k ritmo"],
        "intro": "Pon el tiempo en que quieres terminar los 10 km y cómo quieres repartir el esfuerzo.",
        "campos": [
            {"id": "h", "etiqueta": "Horas", "valor": 0, "paso": 1, "min": 0},
            {"id": "m", "etiqueta": "Minutos", "valor": 50, "paso": 1, "min": 0, "max": 59},
            {"id": "s", "etiqueta": "Segundos", "valor": 0, "paso": 1, "min": 0, "max": 59},
            {"id": "neg", "etiqueta": "Reparto del esfuerzo", "tipo": "opciones", "valor": "0",
             "opciones": [("0", "Ritmo constante"), ("1", "Parcial negativo suave: la segunda mitad un 1 % más rápida"),
                          ("2", "Parcial negativo: la segunda mitad un 2 % más rápida")]},
        ],
        "calculo": r"""
var t = v.h * 3600 + v.m * 60 + v.s;
if (!(t > 0)) return "Pon el tiempo objetivo.";
var D = 10;
function mmss(s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
  return (h ? h + ":" + (m < 10 ? "0" : "") : "") + m + ":" + (x < 10 ? "0" : "") + x; }
var f = Number(v.neg) / 100;
var p1 = t / (D / 2 * (2 - f)), p2 = p1 * (1 - f);
function paso(km) { return km <= D / 2 ? km * p1 : D / 2 * p1 + (km - D / 2) * p2; }
var r = [["Ritmo medio (min/km)", mmss(t / D), "texto"], ["Velocidad media (km/h)", D / (t / 3600), "num"]];
if (f > 0) { r.push(["Ritmo primera mitad (min/km)", mmss(p1), "texto"]); r.push(["Ritmo segunda mitad (min/km)", mmss(p2), "texto"]); }
r.push(["Ritmo por cada 400 m de pista", mmss(t / D * 0.4), "texto"]);
for (var k = 1; k <= 10; k++) r.push([k === 5 ? "Paso por el km 5 (mitad)" : k === 10 ? "Llegada (10 km)" : "Paso por el km " + k, mmss(paso(k)), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ritmo medio es el tiempo total dividido entre los 10 kilómetros. Si eliges un parcial negativo, la segunda mitad se corre un poco más rápida que la primera y la suma sigue dando el tiempo objetivo:</p>
<code class="formula">Ritmo (min/km) = tiempo / 10<br>Con parcial negativo: ritmo 1.ª mitad = tiempo / (5 × (2 − f)); ritmo 2.ª mitad = ritmo 1.ª × (1 − f)</code>
<p>También se da el tiempo por cada vuelta de 400 m, útil si entrenas en pista.</p>
<h2>Ejemplo</h2>
<p>Para bajar de <strong>50 minutos</strong> hay que correr a <strong>5:00 min/km</strong> (12 km/h), pasar por el km 5 en 25:00 y hacer cada vuelta de pista en 2:00. Para 45 minutos, el ritmo es de 4:30 min/km, y para 40 minutos, de 4:00 min/km.</p>
<h2>Cómo interpretarlo</h2>
<p>Los primeros kilómetros de una carrera suelen salir demasiado rápidos por los nervios: salir unos segundos más lento y terminar más rápido (parcial negativo) suele dar mejores marcas. Las carreras populares no siempre miden exactamente 10 km y el GPS se desvía algo, así que guíate por los carteles de cada kilómetro y deja unos segundos de margen.</p>
""",
        "faq": [
            ("¿A qué ritmo hay que correr para hacer 10 km en 50 minutos?", "A 5:00 minutos por kilómetro, que son 12 km/h de media."),
            ("¿Qué es un buen tiempo en 10 km?", "Depende de la edad y del entrenamiento. Para un corredor popular, bajar de 60 minutos es un primer objetivo habitual, y bajar de 50 o de 45 ya requiere un entrenamiento constante."),
            ("¿Es mejor correr a ritmo constante o hacer parcial negativo?", "En un 10K funciona muy bien ir constante o hacer un parcial negativo suave. Salir demasiado rápido suele hacer perder más tiempo al final del que se gana al principio."),
        ],
        "relacionadas": ["ritmo-carrera", "ritmo-medio-maraton-objetivo", "prediccion-tiempo-maraton", "velocidad-a-ritmo"],
    },
    {
        "slug": "calorias-patinaje",
        "titulo": "Calculadora de calorías patinando en línea o sobre hielo",
        "titulo_seo": "Calorías quemadas patinando: patines en línea, patinaje sobre hielo y ruedas",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas patinando con patines en línea, de cuatro ruedas o sobre hielo según tu peso, los minutos y la velocidad.",
        "palabras": ["calorias patinar", "calorias patines en linea", "calorias patinaje sobre hielo", "cuantas calorias se queman patinando", "patinar adelgaza", "gasto calorico patinaje"],
        "intro": "Pon tu peso, el tiempo que patinas y elige el tipo de patinaje y el ritmo.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Tiempo patinando", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Tipo de patinaje y ritmo", "tipo": "opciones", "valor": "lin-1",
             "opciones": [("rue", "Patines de ruedas en general, de paseo"), ("lin-1", "Patines en línea a unos 14 km/h"),
                          ("lin-2", "Patines en línea a unos 18 km/h"), ("lin-3", "Patines en línea a unos 21 km/h"),
                          ("lin-4", "Patines en línea a 24 km/h o más"), ("hie-s", "Patinaje sobre hielo lento (menos de 14 km/h)"),
                          ("hie-g", "Patinaje sobre hielo en general"), ("hie-r", "Patinaje sobre hielo rápido (más de 14 km/h)"),
                          ("hie-c", "Patinaje de velocidad sobre hielo, competición")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos que patinas.";
var met = {"rue": 7, "lin-1": 7.5, "lin-2": 9.8, "lin-3": 12.3, "lin-4": 14, "hie-s": 5.5, "hie-g": 7, "hie-r": 9, "hie-c": 13.3}[v.act];
var kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
        ["Intensidad (METs)", met, "num"], ["Equivale a correr a 8 km/h durante (min)", kcal / (8.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011). Los patines de ruedas en general valen 7 METs; los patines en línea, de 7,5 METs a unos 14 km/h hasta 14 METs a 24 km/h o más; el patinaje sobre hielo, 5,5 si es lento, 7 en general y 9 si es rápido, y el de velocidad de competición, 13,3.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que patina 45 minutos en línea a unos 14 km/h: 7,5 × 70 × 0,75 = <strong>394 kcal</strong>, 525 por hora. Es lo mismo que correr a 8 km/h (8,3 METs) unos 40 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Patinar trabaja mucho los glúteos, los cuádriceps y el equilibrio, con poco impacto en las articulaciones. El gasto real depende del terreno, las cuestas, el viento y cuánto tiempo vas deslizándote sin empujar: si paras a menudo, cuenta solo los minutos en movimiento.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman patinando una hora?", "Para una persona de 70 kg, unas 490 kcal de paseo con patines y de 525 a 980 kcal con patines en línea, según la velocidad."),
            ("¿Se quema más patinando que corriendo?", "A ritmos parecidos de esfuerzo, el gasto es similar. Patinar rápido gasta tanto como correr, pero deslizarse suave gasta bastante menos."),
            ("¿Patinar sobre hielo cansa más que sobre ruedas?", "A un ritmo de paseo es parecido. Sobre hielo cuesta más al principio por el equilibrio, pero una vez que se domina se desliza con menos esfuerzo."),
        ],
        "relacionadas": ["calorias-quemadas", "calorias-esqui", "calorias-ciclismo", "calorias-diarias"],
    },
    {
        "slug": "calorias-escalada-rocodromo",
        "titulo": "Calculadora de calorías escalando en rocódromo, en bloque o en roca",
        "titulo_seo": "Calorías quemadas escalando: rocódromo, bloque y escalada en roca",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas escalando en rocódromo, haciendo bloque o en roca según tu peso, los minutos y la dificultad de las vías.",
        "palabras": ["calorias escalada", "calorias rocodromo", "calorias bouldering", "cuantas calorias se queman escalando", "escalar adelgaza", "gasto calorico escalada"],
        "intro": "Pon tu peso y los minutos que pasas escalando de verdad (sin contar los descansos largos entre vías) y elige el tipo de escalada.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos escalando", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Tipo de escalada", "tipo": "opciones", "valor": "baja",
             "opciones": [("baja", "Vías o bloques de dificultad baja o media"), ("alta", "Vías o bloques de dificultad alta"),
                          ("gen", "Escalada en roca o montaña, en general"), ("rap", "Rápel y descensos")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos que escalas.";
var met = {"baja": 5.8, "alta": 7.5, "gen": 8, "rap": 5}[v.act];
var kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
        ["Intensidad (METs)", met, "num"], ["Equivale a correr a 8 km/h durante (min)", kcal / (8.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): escalar subiendo o atravesando roca de dificultad baja o moderada vale 5,8 METs; de dificultad alta, 7,5; la escalada en roca o montaña en general, 8, y el rápel, 5. El bloque y el rocódromo se cuentan según la dificultad de lo que escalas.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que escala 60 minutos vías de dificultad media: 5,8 × 70 × 1 = <strong>406 kcal</strong>. Es lo mismo que correr a 8 km/h unos 42 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>En una sesión de rocódromo se pasa mucho tiempo descansando, asegurando al compañero o mirando el siguiente bloque. Si cuentas las dos horas de sesión completas, el resultado saldrá muy por encima del real: cuenta solo el tiempo que estás en la pared, que suele ser entre un tercio y la mitad de la sesión.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una hora de rocódromo?", "Para una persona de 70 kg, unas 400 kcal escalando vías de dificultad media y unas 525 kcal en vías difíciles, contando solo el tiempo en la pared."),
            ("¿Se quema más haciendo bloque o vías?", "Por minuto en la pared es parecido a igual dificultad. En bloque se descansa más entre intentos, así que el gasto total de la sesión suele ser algo menor."),
            ("¿Escalar sirve para adelgazar?", "Ayuda, porque gasta como un ejercicio aeróbico moderado y fortalece la espalda, los brazos y el agarre. Para perder peso cuenta sobre todo el balance de calorías del día."),
        ],
        "relacionadas": ["calorias-quemadas", "tiempo-escalada-via-ferrata", "calorias-entrenamiento-pesas", "calorias-diarias"],
    },
    {
        "slug": "calorias-surf",
        "titulo": "Calculadora de calorías haciendo surf o bodyboard",
        "titulo_seo": "Calorías quemadas haciendo surf o bodyboard según el peso y el tiempo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas haciendo surf o bodyboard según tu peso, el tiempo en el agua y si es una sesión tranquila o de competición.",
        "palabras": ["calorias surf", "calorias bodyboard", "cuantas calorias se queman haciendo surf", "surf adelgaza", "gasto calorico surf", "calorias surfear una hora"],
        "intro": "Pon tu peso, el tiempo que pasas en el agua y elige el tipo de sesión.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Tiempo en el agua", "valor": 90, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Tipo de sesión", "tipo": "opciones", "valor": "gen",
             "opciones": [("gen", "Surf o bodyboard, sesión normal"), ("comp", "Surf o bodyboard de competición o muy intenso")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos en el agua.";
var met = v.act === "comp" ? 5 : 3;
var kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
        ["Intensidad (METs)", met, "num"], ["Equivale a caminar a 5 km/h durante (min)", kcal / (3.5 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011) da 3 METs al surf o bodyboard en general y 5 METs al de competición. Son valores medios de toda la sesión, que incluyen los ratos sentado en la tabla esperando olas.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que pasa 90 minutos en el agua en una sesión normal: 3 × 70 × 1,5 = <strong>315 kcal</strong>, igual que caminar a 5 km/h (3,5 METs) unos 77 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>El gasto cambia mucho de un día a otro: con mar movido y corriente se rema casi todo el tiempo y el esfuerzo se acerca al valor de competición, y en un día de olas pequeñas se pasa mucho rato esperando. El agua fría también hace gastar algo más para mantener la temperatura. Toma el resultado como una estimación.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman haciendo surf una hora?", "Para una persona de 70 kg, unas 210 kcal en una sesión tranquila y unas 350 kcal si se rema sin parar o se compite."),
            ("¿Por qué el surf gasta menos de lo que parece?", "Porque buena parte del tiempo se está sentado en la tabla esperando la ola. La remada es intensa, pero dura poco en cada serie."),
            ("¿El bodyboard gasta lo mismo que el surf?", "El Compendio les da el mismo valor. En la práctica, en bodyboard se rema con los brazos y se patalea con aletas, con un esfuerzo parecido."),
        ],
        "relacionadas": ["calorias-quemadas", "calorias-remo-kayak", "calorias-natacion", "calorias-diarias"],
    },
    {
        "slug": "ritmo-5k-objetivo",
        "titulo": "Calculadora de ritmo para un 5K: min/km y tiempos de paso",
        "titulo_seo": "Ritmo para correr 5 km en tu tiempo objetivo: min/km, pasos por kilómetro y vueltas de pista",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula a qué ritmo por kilómetro hay que correr para hacer 5 km en tu tiempo objetivo, con el paso por cada kilómetro y el tiempo por vuelta de pista.",
        "palabras": ["ritmo 5k", "ritmo para correr 5 km en 25 minutos", "5 km en 30 minutos ritmo", "tiempos de paso 5k", "ritmo por kilometro 5k", "calculadora 5k"],
        "intro": "Pon el tiempo en el que quieres terminar los 5 kilómetros y cómo quieres repartir el esfuerzo.",
        "campos": [
            {"id": "m", "etiqueta": "Minutos", "valor": 25, "paso": 1, "min": 0},
            {"id": "s", "etiqueta": "Segundos", "valor": 0, "paso": 1, "min": 0, "max": 59},
            {"id": "neg", "etiqueta": "Reparto del esfuerzo", "tipo": "opciones", "valor": "0",
             "opciones": [("0", "Ritmo constante"), ("1", "Parcial negativo suave: la segunda mitad un 1 % más rápida"),
                          ("2", "Parcial negativo: la segunda mitad un 2 % más rápida")]},
        ],
        "calculo": r"""
var t = v.m * 60 + v.s;
if (!(t > 0)) return "Pon el tiempo objetivo.";
var D = 5;
function mmss(s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
  return (h ? h + ":" + (m < 10 ? "0" : "") : "") + m + ":" + (x < 10 ? "0" : "") + x; }
var f = Number(v.neg) / 100;
var p1 = t / (D / 2 * (2 - f)), p2 = p1 * (1 - f);
function paso(km) { return km <= D / 2 ? km * p1 : D / 2 * p1 + (km - D / 2) * p2; }
var r = [["Ritmo medio (min/km)", mmss(t / D), "texto"], ["Velocidad media (km/h)", D / (t / 3600), "num"]];
if (f > 0) { r.push(["Ritmo primera mitad (min/km)", mmss(p1), "texto"]); r.push(["Ritmo segunda mitad (min/km)", mmss(p2), "texto"]); }
r.push(["Ritmo por cada 400 m de pista", mmss(t / D * 0.4), "texto"]);
r.push(["Paso por el km 1", mmss(paso(1)), "texto"]); r.push(["Paso por el km 2", mmss(paso(2)), "texto"]);
r.push(["Paso por el km 2,5 (mitad)", mmss(paso(2.5)), "texto"]); r.push(["Paso por el km 3", mmss(paso(3)), "texto"]);
r.push(["Paso por el km 4", mmss(paso(4)), "texto"]); r.push(["Llegada (5 km)", mmss(paso(5)), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El ritmo medio es el tiempo total dividido entre los 5 kilómetros. Con un parcial negativo, la segunda mitad se corre un poco más rápida que la primera y la suma sigue dando el tiempo objetivo:</p>
<code class="formula">Ritmo (min/km) = tiempo / 5<br>Con parcial negativo: ritmo 1.ª mitad = tiempo / (2,5 × (2 − f)); ritmo 2.ª mitad = ritmo 1.ª × (1 − f)</code>
<p>También se da el tiempo por cada vuelta de 400 m, por si entrenas en pista.</p>
<h2>Ejemplo</h2>
<p>Para hacer los 5 km en <strong>25 minutos</strong> hay que correr a <strong>5:00 min/km</strong> (12 km/h), pasar por la mitad en 12:30 y hacer cada vuelta de pista en 2:00. Para 30 minutos, el ritmo es de 6:00 min/km, y para 20 minutos, de 4:00 min/km.</p>
<h2>Cómo interpretarlo</h2>
<p>Un 5K es corto e intenso: salir demasiado rápido en el primer kilómetro se paga en el tercero y el cuarto. Muchas carreras populares no miden exactamente 5 km y el GPS se desvía algo, así que guíate por los carteles de cada kilómetro y deja unos segundos de margen.</p>
""",
        "faq": [
            ("¿A qué ritmo hay que correr para hacer 5 km en 25 minutos?", "A 5:00 minutos por kilómetro, que son 12 km/h de media."),
            ("¿Y para hacer 5 km en 30 minutos?", "A 6:00 minutos por kilómetro, 10 km/h. Es un objetivo habitual para quien empieza a correr."),
            ("¿Qué es un buen tiempo en 5 km?", "Depende de la edad y del entrenamiento. Bajar de 30 minutos es un primer objetivo frecuente, y bajar de 25 o de 20 ya pide entrenar con constancia y hacer series."),
        ],
        "relacionadas": ["ritmo-10k-objetivo", "ritmo-carrera", "velocidad-a-ritmo", "ritmo-series-entrenamiento"],
    },
    {
        "slug": "calorias-boxeo-artes-marciales",
        "titulo": "Calculadora de calorías en boxeo, kickboxing, judo o kárate",
        "titulo_seo": "Calorías quemadas en boxeo, kickboxing y artes marciales según el peso",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas haciendo boxeo, saco, sparring, kickboxing, judo o kárate según tu peso, los minutos y la intensidad.",
        "palabras": ["calorias boxeo", "calorias kickboxing", "calorias saco de boxeo", "calorias karate", "calorias judo", "cuantas calorias se queman en artes marciales"],
        "intro": "Pon tu peso, los minutos de entrenamiento y elige qué haces. Si la clase tiene mucho tiempo de explicación o estiramientos, cuéntalo como ritmo suave.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos de entrenamiento", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Actividad", "tipo": "opciones", "valor": "saco",
             "opciones": [("saco", "Boxeo: golpear el saco"), ("spar", "Boxeo: sparring"), ("ring", "Boxeo: combate en el ring"),
                          ("am-s", "Artes marciales (judo, kárate, kickboxing, taekwondo…) a ritmo suave o de aprendizaje"),
                          ("am-m", "Artes marciales (judo, kárate, kickboxing, muay thai…) a ritmo moderado")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de entrenamiento.";
var met = {"saco": 5.5, "spar": 7.8, "ring": 12.8, "am-s": 5.3, "am-m": 10.3}[v.act];
var kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
        ["Intensidad (METs)", met, "num"], ["Equivale a correr a 8 km/h durante (min)", kcal / (8.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): golpear el saco vale 5,5 METs; el sparring, 7,8; el combate en el ring, 12,8; las artes marciales a ritmo lento o de aprendizaje, 5,3, y a ritmo moderado (judo, jiu-jitsu, kárate, kickboxing, taekwondo o muay thai), 10,3.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que hace 60 minutos de saco: 5,5 × 70 × 1 = <strong>385 kcal</strong>. Con una hora de kickboxing a ritmo moderado serían 10,3 × 70 = 721 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>Una clase de una hora suele incluir calentamiento, explicaciones de técnica y estiramientos, que gastan bastante menos. Para no sobrestimar, cuenta como ritmo moderado solo los minutos de trabajo continuo y el resto como ritmo suave.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una hora de boxeo?", "Para una persona de 70 kg, unas 385 kcal golpeando el saco, unas 545 kcal haciendo sparring y casi 900 kcal en un combate continuo, que rara vez dura tanto."),
            ("¿El kickboxing quema más que correr?", "A ritmo moderado, 10,3 METs, gasta algo más que correr a 8 km/h (8,3 METs). Una clase completa, con pausas, suele quedar por debajo."),
            ("¿Cuántas calorías se queman en una clase de judo o kárate?", "Para 70 kg, de unas 370 kcal por hora a ritmo de aprendizaje a unas 720 kcal a ritmo moderado y continuo."),
        ],
        "relacionadas": ["calorias-quemadas", "calorias-entrenamiento-pesas", "calorias-saltar-comba", "calorias-diarias"],
    },
    {
        "slug": "calorias-equitacion",
        "titulo": "Calculadora de calorías montando a caballo",
        "titulo_seo": "Calorías quemadas montando a caballo: al paso, al trote, al galope y saltando",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas montando a caballo al paso, al trote, al galope o saltando, y cuidando al caballo, según tu peso y los minutos.",
        "palabras": ["calorias montar a caballo", "calorias equitacion", "cuantas calorias se queman montando a caballo", "equitacion adelgaza", "calorias trote caballo", "gasto calorico hipica"],
        "intro": "Pon tu peso, los minutos que montas y elige a qué aire va el caballo la mayor parte del tiempo.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 65, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Qué haces", "tipo": "opciones", "valor": "gen",
             "opciones": [("paso", "Montar al paso"), ("gen", "Montar en general, combinando aires"), ("trot", "Montar al trote"),
                          ("gal", "Montar al medio galope o al galope"), ("salt", "Saltos de obstáculos"),
                          ("cuid", "Ensillar, limpiar y cepillar al caballo")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos.";
var met = {"paso": 3.8, "gen": 5.5, "trot": 5.8, "gal": 7.3, "salt": 9, "cuid": 3.5}[v.act];
var kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
        ["Intensidad (METs)", met, "num"], ["Equivale a caminar a 5 km/h durante (min)", kcal / (3.5 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): montar al paso vale 3,8 METs; montar en general, 5,5; al trote, 5,8; al medio galope o al galope, 7,3; los saltos, 9, y ensillar, limpiar y cepillar al caballo, 3,5.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 65 kg que monta una hora combinando aires: 5,5 × 65 × 1 = <strong>358 kcal</strong>, lo mismo que caminar a 5 km/h unos 94 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Montar exige trabajar sin parar las piernas, el abdomen y la espalda para acompañar al caballo, sobre todo al trote levantado. Una clase suele combinar ratos al paso con trote y galope: si no sabes cuánto tiempo pasas en cada aire, usa la opción «en general». Antes y después de montar, preparar y cuidar al caballo también suma calorías.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman montando a caballo una hora?", "Para una persona de 65 kg, unas 250 kcal al paso, unas 360 kcal combinando aires y unas 475 kcal al galope."),
            ("¿Montar a caballo es ejercicio?", "Sí: al trote y al galope es un ejercicio moderado o intenso que trabaja la postura, el equilibrio y las piernas."),
            ("¿Se queman calorías cuidando al caballo?", "Sí, ensillarlo, limpiarlo y cepillarlo gasta como caminar a paso tranquilo: unas 230 kcal por hora para 65 kg."),
        ],
        "relacionadas": ["calorias-quemadas", "calorias-diarias", "calorias-caminar-pendiente", "calorias-yoga-pilates"],
    },
    {
        "slug": "calorias-golf-campo",
        "titulo": "Calculadora de calorías jugando al golf",
        "titulo_seo": "Calorías quemadas jugando al golf: 9 o 18 hoyos andando, con carrito o en buggy",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en una vuelta de golf de 9 o 18 hoyos según tu peso, si vas andando con la bolsa, con carrito o en buggy.",
        "palabras": ["calorias golf", "cuantas calorias se queman jugando al golf", "calorias 18 hoyos", "golf adelgaza", "calorias golf andando", "calorias golf buggy"],
        "intro": "Pon tu peso, los hoyos y cuánto dura tu vuelta, y elige cómo te mueves por el campo. Una vuelta de 18 hoyos suele durar de 4 a 4 horas y media.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "hoyos", "etiqueta": "Hoyos", "tipo": "opciones", "valor": "18", "opciones": [("9", "9 hoyos"), ("18", "18 hoyos")]},
            {"id": "horas", "etiqueta": "Duración de la vuelta", "valor": 4, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "modo", "etiqueta": "Cómo vas por el campo", "tipo": "opciones", "valor": "llevar",
             "opciones": [("llevar", "Andando y cargando la bolsa"), ("carro", "Andando y tirando de un carrito"),
                          ("buggy", "En buggy (coche eléctrico)"), ("gen", "No lo sé / combinado")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.horas > 0)) return "Pon cuánto dura la vuelta.";
var met = {"llevar": 4.3, "carro": 5.3, "buggy": 3.5, "gen": 4.8}[v.modo];
var kcal = met * v.peso * v.horas;
var r = [["Calorías de la vuelta (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
         ["Calorías por hoyo (kcal)", kcal / Number(v.hoyos), "int"], ["Intensidad (METs)", met, "num"]];
if (v.modo !== "buggy") r.push(["Distancia andando, orientativa (km)", Number(v.hoyos) * 0.4, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011), que mide el gasto de cada actividad en múltiplos del gasto en reposo: golf en general, 4,8 METs; andando y cargando los palos, 4,3; andando y tirando de un carrito, 5,3, y en buggy, 3,5.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<p>La distancia andando es orientativa: de media se recorren unos 400 metros por hoyo contando los desvíos hasta la bola, unos 7 km en 18 hoyos.</p>
<h2>Ejemplo</h2>
<p>Una persona de 75 kg que juega 18 hoyos en 4 horas cargando la bolsa: 4,3 × 75 × 4 = <strong>1.290 kcal</strong>, unas 72 kcal por hoyo. En buggy serían 3,5 × 75 × 4 = 1.050 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>El Compendio da un valor algo más alto al carrito que a cargar la bolsa porque se basa en mediciones distintas; en la práctica, las dos formas de ir andando gastan parecido. Las esperas en el tee y los campos con mucho desnivel cambian bastante el resultado: tómalo como una estimación.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en 18 hoyos de golf?", "Para una persona de 75 kg, entre unas 1.050 kcal en buggy y unas 1.300–1.600 kcal andando, en una vuelta de 4 horas."),
            ("¿Se queman calorías jugando al golf en buggy?", "Sí, menos que andando: unos 3,5 METs, como caminar despacio, porque sigues andando entre el buggy y la bola y haciendo los golpes."),
            ("¿Cuántos kilómetros se andan en un campo de golf?", "En 18 hoyos se suelen andar de 6 a 9 km, según el campo y lo recta que vaya la bola."),
        ],
        "relacionadas": ["handicap-golf", "distancia-golpe-golf", "calorias-quemadas", "calorias-caminar-pendiente"],
    },
    {
        "slug": "ritmo-maraton-objetivo",
        "titulo": "Calculadora de ritmo para maratón: ritmo por km y tiempos de paso",
        "titulo_seo": "Ritmo para tu objetivo de maratón: min/km y tiempos de paso cada 5 km",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Pon tu tiempo objetivo en la maratón y te da el ritmo por kilómetro, la velocidad y los tiempos de paso cada 5 km, en la media y en la meta.",
        "palabras": ["ritmo maraton", "maraton en 4 horas ritmo", "tiempos de paso maraton", "ritmo por km maraton", "maraton sub 3 ritmo", "calculadora maraton ritmo"],
        "intro": "Pon el tiempo en el que quieres acabar la maratón (42,195 km). Si quieres guardar fuerzas para el final, elige un parcial negativo.",
        "campos": [
            {"id": "h", "etiqueta": "Horas", "valor": 4, "paso": 1, "min": 0},
            {"id": "m", "etiqueta": "Minutos", "valor": 0, "paso": 1, "min": 0, "max": 59},
            {"id": "s", "etiqueta": "Segundos", "valor": 0, "paso": 1, "min": 0, "max": 59},
            {"id": "neg", "etiqueta": "Reparto del esfuerzo", "tipo": "opciones", "valor": "0",
             "opciones": [("0", "Ritmo constante"), ("1", "Parcial negativo suave: la segunda mitad un 1 % más rápida"),
                          ("2", "Parcial negativo: la segunda mitad un 2 % más rápida")]},
        ],
        "calculo": r"""
var t = v.h * 3600 + v.m * 60 + v.s;
if (!(t > 0)) return "Pon el tiempo objetivo.";
var D = 42.195;
function mmss(s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
  return (h ? h + ":" + (m < 10 ? "0" : "") : "") + m + ":" + (x < 10 ? "0" : "") + x; }
var f = Number(v.neg) / 100;
var p1 = t / (D / 2 * (2 - f));
var p2 = p1 * (1 - f);
function paso(km) { return km <= D / 2 ? km * p1 : D / 2 * p1 + (km - D / 2) * p2; }
var r = [["Ritmo medio (min/km)", mmss(t / D), "texto"], ["Velocidad media (km/h)", D / (t / 3600), "num"]];
if (f > 0) { r.push(["Ritmo primera mitad (min/km)", mmss(p1), "texto"]); r.push(["Ritmo segunda mitad (min/km)", mmss(p2), "texto"]); }
[5, 10, 15, 20].forEach(function (k) { r.push(["Paso por el km " + k, mmss(paso(k)), "texto"]); });
r.push(["Paso por la media (21,1 km)", mmss(paso(D / 2)), "texto"]);
[25, 30, 35, 40].forEach(function (k) { r.push(["Paso por el km " + k, mmss(paso(k)), "texto"]); });
r.push(["Llegada (42,195 km)", mmss(t), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La maratón mide 42,195 km. El ritmo medio es el tiempo objetivo dividido entre la distancia, y el tiempo de paso por cada punto es el ritmo multiplicado por los kilómetros recorridos:</p>
<code class="formula">Ritmo (s/km) = tiempo objetivo (s) / 42,195<br>Paso por el km X = ritmo × X</code>
<p>Con parcial negativo, la segunda mitad se corre un 1 % o un 2 % más rápida que la primera, y los ritmos se ajustan para que el tiempo final sea el mismo.</p>
<h2>Ejemplo</h2>
<p>Para acabar en 4:00:00 (14.400 segundos) hay que correr a 14.400 / 42,195 = 341,3 s/km, es decir, a <strong>5:41 por kilómetro</strong> (10,55 km/h). Se pasa por el km 10 en 56:53, por la media en 2:00:00 y por el km 30 en 2:50:38.</p>
<h2>Cómo interpretarlo</h2>
<p>En maratón el error que más se paga es salir demasiado rápido: lo que se gana en los primeros kilómetros se pierde con creces después del 30. Un ritmo constante o un parcial negativo suave es lo más seguro. Los GPS suelen marcar algo más de distancia que la oficial, así que guíate por las marcas kilométricas del recorrido.</p>
""",
        "faq": [
            ("¿A qué ritmo hay que correr una maratón en 4 horas?", "A 5:41 por kilómetro. Para ir con margen por los desvíos y el avituallamiento, muchos corredores apuntan a 5:35–5:38."),
            ("¿Qué ritmo es una maratón en menos de 3 horas?", "El ritmo exacto es 4:15,9 por kilómetro: para bajar de 3 horas hay que ir a 4:15 o más rápido. Se pasa por la media en 1:30."),
            ("¿Qué ritmo es una maratón en 3 horas y media?", "4:59 por kilómetro, unos 12 km/h, con paso por la media en 1:45."),
        ],
        "relacionadas": ["ritmo-medio-maraton-objetivo", "prediccion-tiempo-maraton", "ritmo-carrera", "ritmo-10k-objetivo"],
    },
    {
        "slug": "calorias-senderismo-mochila",
        "titulo": "Calculadora de calorías haciendo senderismo con mochila",
        "titulo_seo": "Calorías quemadas en senderismo según el peso de la mochila, el desnivel y el terreno",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías de una ruta de senderismo o montaña según tu peso, la mochila, la distancia, el desnivel positivo, el tiempo y el terreno.",
        "palabras": ["calorias senderismo", "calorias senderismo con mochila", "calorias ruta montaña", "calorias desnivel", "cuantas calorias se queman haciendo senderismo", "gasto calorico trekking"],
        "intro": "Pon tu peso, el de la mochila, los kilómetros y el desnivel positivo de la ruta, y las horas en movimiento sin contar las paradas largas.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "mochila", "etiqueta": "Peso de la mochila", "valor": 8, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "km", "etiqueta": "Distancia de la ruta", "valor": 12, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "desn", "etiqueta": "Desnivel positivo acumulado", "valor": 600, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "horas", "etiqueta": "Horas en movimiento", "valor": 4, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "ter", "etiqueta": "Terreno", "tipo": "opciones", "valor": "1.2",
             "opciones": [("1.0", "Asfalto o pista muy lisa"), ("1.1", "Pista o camino de tierra"), ("1.2", "Sendero con algo de matorral"),
                          ("1.5", "Monte con mucho matorral"), ("2.1", "Arena suelta")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.mochila >= 0)) return "Pon el peso de la mochila (0 si no llevas).";
if (!(v.km > 0) || !(v.horas > 0)) return "Pon la distancia y las horas en movimiento.";
if (!(v.desn >= 0)) return "Pon el desnivel positivo (0 si es llano).";
var W = v.peso, L = v.mochila, n = Number(v.ter);
var V = v.km * 1000 / (v.horas * 3600);
var G = Math.min(v.desn / (v.km * 1000 / 2) * 100, 40);
function pandolf(g) { return 1.5 * W + 2 * (W + L) * Math.pow(L / W, 2) + n * (W + L) * (1.5 * V * V + 0.35 * V * g); }
var Mllano = pandolf(0), Msub = pandolf(G);
var kcal = (Mllano + Msub) / 2 * v.horas * 3600 / 4184;
var sinMochila = (function () { var l = L; L = 0; var a = (pandolf(0) + pandolf(G)) / 2; L = l; return a * v.horas * 3600 / 4184; })();
return [["Calorías de la ruta (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", kcal / v.horas, "int"],
        ["Calorías que añade la mochila (kcal)", kcal - sinMochila, "int"],
        ["Velocidad media (km/h)", v.km / v.horas, "num"], ["Pendiente media de las subidas", G, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usa la ecuación de Pandolf, Givoni y Goldman (1977), la más usada para estimar el gasto al caminar con carga. Da la potencia metabólica en vatios según el peso de la persona (W), el de la carga (L), la velocidad (V, en m/s), la pendiente (G, en %) y un factor de terreno (η):</p>
<code class="formula">M (W) = 1,5·W + 2·(W + L)·(L/W)² + η·(W + L)·(1,5·V² + 0,35·V·G)</code>
<p>Se supone que la mitad de la distancia es de subida, con la pendiente que sale del desnivel positivo, y la otra mitad llana o de bajada, que se cuenta como llano. Los vatios se pasan a kilocalorías dividiendo los julios entre 4.184. Los factores de terreno son los del estudio original y de Soule y Goldman: 1,0 asfalto, 1,1 camino de tierra, 1,2 matorral ligero, 1,5 matorral denso y 2,1 arena suelta.</p>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg con 8 kg de mochila hace 12 km con 600 m de desnivel en 4 horas por sendero (η = 1,2). Va a 0,83 m/s, y las subidas tienen una pendiente media del 10 %. En llano gasta unos 205 W y subiendo unos 478 W; de media, 341 W durante 14.400 segundos: <strong>unas 1.170 kcal</strong>, de las que unas 90 se deben a la mochila.</p>
<h2>Cómo interpretarlo</h2>
<p>La ecuación tiende a quedarse algo corta a velocidades muy lentas y no cuenta el esfuerzo extra de frenar en las bajadas fuertes, así que tómala como un mínimo razonable. Para la carga, la regla habitual es no llevar más del 10–20 % del peso corporal en rutas de un día.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una ruta de senderismo?", "En una ruta de 4 horas con 600 m de desnivel y una mochila ligera, una persona de 70 kg gasta unas 1.100–1.200 kcal."),
            ("¿Cuánto añade llevar mochila?", "Depende del peso: una mochila de 8 kg aumenta el gasto alrededor de un 8 %, y una de 20 kg, casi un 25 %."),
            ("¿Qué gasta más, la distancia o el desnivel?", "El desnivel pesa mucho: subir con una pendiente del 10 % puede duplicar el gasto de andar en llano a la misma velocidad."),
        ],
        "relacionadas": ["peso-mochila-senderismo", "calorias-caminar-pendiente", "calorias-quemadas", "tiempo-escalada-via-ferrata"],
    },
    {
        "slug": "calorias-crossfit-hiit",
        "titulo": "Calculadora de calorías en crossfit, HIIT o entrenamiento en circuito",
        "titulo_seo": "Calorías quemadas en crossfit, HIIT y circuitos según el peso y la intensidad",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en una sesión de crossfit, HIIT, circuito o calistenia según tu peso, los minutos de trabajo y la intensidad.",
        "palabras": ["calorias crossfit", "calorias hiit", "cuantas calorias se queman en un wod", "calorias entrenamiento en circuito", "calorias burpees", "calorias tabata"],
        "intro": "Pon tu peso, los minutos de trabajo real (sin contar las explicaciones largas) y elige la intensidad que más se parezca a tu sesión.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos de trabajo", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "int", "etiqueta": "Tipo de sesión", "tipo": "opciones", "valor": "vig",
             "opciones": [("cal", "Calistenia moderada (flexiones, sentadillas, abdominales a ritmo cómodo)"), ("mod", "Circuito moderado, con descansos"),
                          ("vig", "Crossfit, HIIT o circuito vigoroso con poco descanso (kettlebells, burpees, saltos)")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de trabajo.";
var met = {"cal": 3.8, "mod": 4.3, "vig": 8.0}[v.int];
var kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
        ["Intensidad (METs)", met, "num"], ["Equivale a correr a 8 km/h durante (min)", kcal / (8.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): el entrenamiento en circuito con kettlebells y movimientos aeróbicos con poco descanso, a intensidad vigorosa, vale 8,0 METs; el circuito a esfuerzo moderado, 4,3, y la calistenia ligera o moderada, 3,8. Una sesión de crossfit o un HIIT exigente encaja en el primer grupo.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 75 kg que hace 45 minutos de trabajo vigoroso: 8 × 75 × 0,75 = <strong>450 kcal</strong>, lo mismo que correr a 8 km/h unos 43 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>En una clase de una hora, el calentamiento, la técnica y los estiramientos suelen ocupar 15 o 20 minutos: cuenta solo el tiempo de trabajo, o pon ese rato como calistenia moderada. Después de un entrenamiento muy intenso el cuerpo sigue gastando algo más durante unas horas (el llamado efecto EPOC), pero suele sumar solo un 5–15 % extra.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una clase de crossfit?", "Para una persona de 75 kg, unas 450–600 kcal por hora de trabajo intenso. Una clase completa con técnica y estiramientos suele quedarse en 400–500 kcal."),
            ("¿Cuántas calorías quema un HIIT de 20 minutos?", "Unas 200 kcal para 75 kg si es intenso de verdad y con poco descanso, más un pequeño extra en las horas siguientes."),
            ("¿Quema más un HIIT que correr?", "Por minuto de trabajo, un HIIT vigoroso gasta parecido a correr a 8 km/h. Su ventaja es que concentra el esfuerzo en menos tiempo."),
        ],
        "relacionadas": ["calorias-entrenamiento-pesas", "calorias-saltar-comba", "calorias-quemadas", "tiempo-recuperacion-entre-series"],
    },
{
        "slug": "calorias-futbol-baloncesto",
        "titulo": "Calculadora de calorías jugando al fútbol, baloncesto, balonmano o vóley",
        "titulo_seo": "Calorías que se queman jugando un partido de fútbol, baloncesto, balonmano o voleibol",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en un partido de fútbol, baloncesto, balonmano, voleibol, rugby o waterpolo según tu peso, los minutos y la intensidad.",
        "palabras": ["calorias futbol", "cuantas calorias se queman jugando al futbol", "calorias baloncesto", "calorias partido de baloncesto", "calorias voleibol", "calorias balonmano"],
        "intro": "Pon tu peso y los minutos que juegas de verdad (sin contar el descanso ni el tiempo en el banquillo), y elige el deporte.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos jugados", "valor": 90, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "dep", "etiqueta": "Deporte e intensidad", "tipo": "opciones", "valor": "fut-r",
             "opciones": [("fut-r", "Fútbol, pachanga o recreativo"), ("fut-c", "Fútbol, partido de competición"),
                          ("bal-g", "Baloncesto, en general"), ("bal-p", "Baloncesto, partido"), ("bal-t", "Baloncesto, tirar a canasta"),
                          ("bm", "Balonmano"), ("vol-r", "Voleibol recreativo"), ("vol-c", "Voleibol de competición en pista"),
                          ("vol-p", "Vóley playa"), ("rug-c", "Rugby, competición"), ("rug-t", "Rugby sin placajes (touch)"), ("wp", "Waterpolo")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos jugados.";
var met = {"fut-r": 7, "fut-c": 10, "bal-g": 6.5, "bal-p": 8, "bal-t": 4.5, "bm": 12, "vol-r": 3, "vol-c": 6, "vol-p": 8, "rug-c": 8.3, "rug-t": 6.3, "wp": 10}[v.dep];
var kcal = met * v.peso * v.min / 60;
return [["Calorías del partido (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"],
        ["Intensidad (METs)", met, "num"], ["Equivale a correr a 8 km/h durante (min)", kcal / (8.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011), que miden cuántas veces más energía que en reposo gasta cada actividad: fútbol de competición 10, fútbol recreativo 7, partido de baloncesto 8, baloncesto en general 6,5, tirar a canasta 4,5, balonmano 12, voleibol de competición 6, voleibol recreativo 3, vóley playa 8, rugby de competición 8,3, rugby sin placajes 6,3 y waterpolo 10.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 75 kg que juega 90 minutos de fútbol recreativo: 7 × 75 × 1,5 = <strong>788 kcal</strong>, unas 525 por hora. Es como correr a 8 km/h algo más de una hora y cuarto.</p>
<h2>Cómo interpretarlo</h2>
<p>Pon solo el tiempo en el campo: el descanso y el banquillo gastan casi lo de estar sentado. La posición también influye: un centrocampista corre mucho más que un portero, que gasta bastante menos que la media. Los METs ya tienen en cuenta las pausas normales del juego.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en un partido de fútbol?", "Una persona de 75 kg quema unas 500–750 kcal por hora según la intensidad: entre 800 y 1.100 kcal en un partido completo de 90 minutos."),
            ("¿Se quema más jugando al fútbol o al baloncesto?", "Por hora, un partido de fútbol de competición gasta algo más (10 METs frente a 8), pero en baloncesto se juega con más cambios y el tiempo real en pista suele ser menor."),
            ("¿Y en un partido de fútbol 7 o fútbol sala?", "El compendio no tiene un valor propio: usa fútbol recreativo para una pachanga y fútbol de competición si es un partido de liga a ritmo alto."),
        ],
        "relacionadas": ["calorias-padel-tenis", "calorias-quemadas", "hidratacion-deporte", "calorias-crossfit-hiit"],
    },
    {
        "slug": "km-esfuerzo-trail",
        "titulo": "Calculadora de kilómetros esfuerzo y tiempo de una carrera de montaña",
        "titulo_seo": "Kilómetros esfuerzo de un trail según el desnivel y tiempo estimado de carrera",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula los kilómetros esfuerzo de una carrera de trail o de montaña (km + desnivel positivo / 100) y estima tu tiempo según tu ritmo y el terreno.",
        "palabras": ["kilometros esfuerzo", "km esfuerzo trail", "calcular km esfuerzo", "tiempo carrera de montaña", "km effort itra", "cuanto tardare en un trail"],
        "intro": "Pon la distancia y el desnivel positivo de la carrera (vienen en el reglamento o en el track), y tu ritmo por kilómetro corriendo en llano por pista o asfalto a ritmo de tirada larga.",
        "campos": [
            {"id": "km", "etiqueta": "Distancia", "valor": 21, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "dp", "etiqueta": "Desnivel positivo", "valor": 1200, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "rm", "etiqueta": "Tu ritmo en llano: minutos", "valor": 6, "paso": 1, "min": 0, "unidad": "min/km"},
            {"id": "rs", "etiqueta": "Tu ritmo en llano: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "ter", "etiqueta": "Terreno", "tipo": "opciones", "valor": "1.1", "opciones": [("1", "Pista y camino ancho"), ("1.1", "Sendero normal"), ("1.25", "Sendero técnico, piedra o raíces"), ("1.4", "Muy técnico o alta montaña")]},
        ],
        "calculo": r"""
if (!(v.km > 0)) return "Pon la distancia de la carrera.";
if (!(v.dp >= 0)) return "Pon el desnivel positivo.";
var ritmo = v.rm + v.rs / 60;
if (!(ritmo > 0)) return "Pon tu ritmo por kilómetro.";
var ke = v.km + v.dp / 100, t = ke * ritmo * v.ter;
function hm(m) { var h = Math.floor(m / 60), mi = Math.round(m - h * 60); if (mi === 60) { h++; mi = 0; } return h + " h " + mi + " min"; }
var rk = t / v.km, rmin = Math.floor(rk), rseg = Math.round((rk - rmin) * 60); if (rseg === 60) { rmin++; rseg = 0; }
return [["Kilómetros esfuerzo", ke, "num"], ["Tiempo estimado", hm(t), "texto"],
        ["Ritmo medio por km real", rmin + ":" + String(rseg).padStart(2, "0") + " min/km", "texto"],
        ["Desnivel por kilómetro (m/km)", v.dp / v.km, "int"], ["Velocidad media (km/h)", v.km / (t / 60), "num"]];
""",
        "explicacion": """
<h2>Qué son los kilómetros esfuerzo</h2>
<p>Los kilómetros esfuerzo permiten comparar carreras con distinta distancia y desnivel. Es el método que usa la International Trail Running Association (ITRA): cada 100 m de desnivel positivo cuentan como un kilómetro más en llano.</p>
<code class="formula">km esfuerzo = km + desnivel positivo (m) / 100<br>tiempo ≈ km esfuerzo × ritmo en llano × factor de terreno</code>
<p>El factor de terreno es una aproximación: en sendero técnico se corre más despacio aunque no haya desnivel. El desnivel negativo no se suma, aunque las bajadas largas cansan mucho las piernas.</p>
<h2>Ejemplo</h2>
<p>Un trail de 21 km con 1.200 m de desnivel positivo tiene 21 + 12 = <strong>33 km esfuerzo</strong>. Con un ritmo en llano de 6:00 min/km y sendero normal: 33 × 6 × 1,1 = 218 min, unas 3 h 38 min, a una media de 10:22 min por kilómetro real.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación para planificar avituallamientos, comida y material, no una predicción exacta. En carreras largas el ritmo baja con las horas, y el calor, la altitud y la noche añaden tiempo. Compara con tus carreras anteriores: si en un trail parecido tardaste más, ajusta el ritmo o el factor de terreno.</p>
""",
        "faq": [
            ("¿Cómo se calculan los kilómetros esfuerzo?", "Se suma a la distancia en km el desnivel positivo dividido entre 100. Una carrera de 42 km y 2.500 m D+ tiene 67 km esfuerzo."),
            ("¿Cuánto se tarda en un trail de 20 km?", "Depende del desnivel: con 1.000 m D+ son 30 km esfuerzo; a un ritmo en llano de 6 min/km, entre 3 y 3,5 horas en sendero normal."),
            ("¿Cuenta el desnivel negativo?", "En la fórmula de la ITRA no. Aun así, las bajadas técnicas o muy largas pueden hacerte ir más lento de lo previsto."),
        ],
        "relacionadas": ["desnivel-tiempo-ruta", "ritmo-carrera-desnivel", "hidratacion-deporte", "tiempo-carrera-por-ritmo-temperatura"],
    },
    {
        "slug": "calorias-spinning-bici-estatica",
        "titulo": "Calculadora de calorías en spinning o bici estática",
        "titulo_seo": "Calorías quemadas en spinning o bici estática según el peso, los vatios y los minutos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en una clase de spinning o en la bici estática según tu peso, los minutos y la intensidad o los vatios.",
        "palabras": ["calorias spinning", "calorias bici estatica", "cuantas calorias se queman en spinning", "calorias bicicleta estatica 30 minutos", "calorias ciclo indoor", "bici estatica vatios calorias"],
        "intro": "Pon tu peso y cuánto dura la sesión. Elige una clase de spinning o, si tu bici muestra los vatios, la potencia media.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Duración", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "tipo", "etiqueta": "Tipo de sesión", "tipo": "opciones", "valor": "9.0",
             "opciones": [("9.0", "Clase de spinning o ciclo indoor"), ("8.8", "Bici con clases virtuales interactivas"), ("6.8", "Bici estática, ritmo general"),
                          ("3.5", "Muy suave: 25–30 W"), ("4.0", "Suave: unos 50 W"), ("5.0", "Unos 60 W"), ("5.8", "70–80 W"), ("6.0", "90–100 W"),
                          ("6.8b", "101–125 W"), ("8.0", "126–150 W"), ("10.3", "151–199 W"), ("10.8", "200–229 W"), ("12.5", "230–250 W"), ("13.8", "270–305 W")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de la sesión.";
var met = parseFloat(v.tipo), kh = met * v.peso, k = kh * v.min / 60;
return [["Calorías quemadas (kcal)", k, "int"], ["Calorías por hora (kcal/h)", kh, "int"],
        ["Calorías por minuto (kcal/min)", kh / 60, "num"], ["Calorías por encima del reposo (kcal)", (met - 1) * v.peso * v.min / 60, "int"],
        ["Intensidad (METs)", met, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos (versión de 2024, códigos 01200 a 01290 de bicicleta estática). Un MET es el gasto en reposo, alrededor de 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = METs × peso (kg) × horas</code>
<ul>
<li>Clase de spinning o RPM: 9,0 METs. Clases virtuales interactivas: 8,8. Bici estática en general: 6,8.</li>
<li>Por potencia: 25–30 W, 3,5 METs; 50 W, 4,0; 60 W, 5,0; 70–80 W, 5,8; 90–100 W, 6,0; 101–125 W, 6,8; 126–150 W, 8,0; 151–199 W, 10,3; 200–229 W, 10,8; 230–250 W, 12,5; 270–305 W, 13,8.</li>
</ul>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg en una clase de spinning de 45 minutos: 9,0 × 70 × 0,75 = <strong>unas 473 kcal</strong>. Pedaleando a 100 W durante el mismo tiempo gastaría 6,0 × 70 × 0,75 = 315 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>El total incluye lo que gastarías igualmente sentado; la línea «por encima del reposo» es lo que añade el ejercicio. Si tu bici muestra los vatios medios, elige ese tramo: es más preciso que la intensidad de la clase. Las calorías que muestran las bicis de gimnasio suelen salir de fórmulas parecidas y pueden no tener en cuenta tu peso.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una clase de spinning?", "Una persona de 70 kg quema unas 630 kcal en una hora de spinning y unas 470 kcal en 45 minutos."),
            ("¿Cuántas calorías se queman en 30 minutos de bici estática?", "A ritmo general (6,8 METs), una persona de 70 kg gasta unas 240 kcal en 30 minutos."),
            ("¿Se quema más en spinning o en la bici estática por mi cuenta?", "Normalmente en spinning: la clase (9 METs) gasta un tercio más que pedalear a ritmo general (6,8 METs), porque alterna sprints, subidas con resistencia y pedaleo de pie."),
        ],
        "relacionadas": ["calorias-ciclismo", "calorias-crossfit-hiit", "ftp-zonas-potencia", "vatios-por-kilo"],
    },
    {
        "slug": "calorias-eliptica-escaladora",
        "titulo": "Calculadora de calorías en la elíptica o la escaladora",
        "titulo_seo": "Calorías quemadas en la elíptica o la escaladora según el peso y los minutos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en la elíptica o en la máquina escaladora de escalones según tu peso, los minutos y la intensidad, con el Compendio de 2024.",
        "palabras": ["calorias eliptica", "cuantas calorias se queman en la eliptica", "calorias eliptica 30 minutos", "calorias escaladora", "calorias stair climber", "eliptica o bici estatica calorias"],
        "intro": "Pon tu peso y cuánto tiempo entrenas, y elige la máquina y la intensidad.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Duración", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "tipo", "etiqueta": "Máquina e intensidad", "tipo": "opciones", "valor": "5.0",
             "opciones": [("5.0", "Elíptica, esfuerzo moderado (puedes hablar)"), ("9.0", "Elíptica, esfuerzo intenso"), ("9.3", "Escaladora de escalones (stair climber)")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos.";
var met = Number(v.tipo), kh = met * v.peso, k = kh * v.min / 60;
return [["Calorías quemadas (kcal)", k, "int"], ["Calorías por hora (kcal/h)", kh, "int"],
        ["Calorías por minuto (kcal/min)", kh / 60, "num"], ["Calorías por encima del reposo (kcal)", (met - 1) * v.peso * v.min / 60, "int"],
        ["Intensidad (METs)", met, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos (versión de 2024): elíptica con esfuerzo moderado, 5,0 METs (código 02048); elíptica con esfuerzo intenso, 9,0 METs (02049); y escaladora o cinta de escalones, 9,3 METs (02065). Un MET es el gasto en reposo, alrededor de 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que hace 30 minutos de elíptica a ritmo moderado gasta 5,0 × 70 × 0,5 = <strong>175 kcal</strong>. A ritmo intenso serían 315 kcal, y en la escaladora, unas 326 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>El total incluye lo que gastarías igualmente en reposo; la línea «por encima del reposo» es lo que añade el ejercicio. Las pantallas de las máquinas suelen dar cifras más altas, sobre todo si no les pones tu peso. Apoyarte en las barras de la escaladora reduce bastante el gasto real.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en 30 minutos de elíptica?", "Una persona de 70 kg gasta unas 175 kcal a ritmo moderado y unas 315 kcal a ritmo intenso."),
            ("¿Se quema más en la elíptica o en la bici estática?", "A intensidad parecida son similares: la bici estática a ritmo general tiene 6,8 METs, entre la elíptica moderada (5,0) y la intensa (9,0)."),
            ("¿Cuántas calorías quema la escaladora?", "Unas 650 kcal por hora para una persona de 70 kg (9,3 METs), sin apoyarse en las barras."),
        ],
        "relacionadas": ["calorias-spinning-bici-estatica", "calorias-crossfit-hiit", "indice-esfuerzo-escalera", "calorias-caminar-pendiente"],
    },
    {
        "slug": "calorias-cinta-correr-inclinacion",
        "titulo": "Calculadora de calorías en la cinta de correr con inclinación",
        "titulo_seo": "Calorías en la cinta de correr según la velocidad, la inclinación y el peso",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas en la cinta de correr o andando en cinta según tu peso, la velocidad, el porcentaje de inclinación y los minutos.",
        "palabras": ["calorias cinta de correr", "calorias cinta inclinacion", "cuantas calorias quema la cinta", "calorias caminar cinta inclinada", "gasto calorico cinta 30 minutos", "cinta 12 3 30 calorias"],
        "intro": "Pon tu peso, la velocidad y la inclinación que marca la cinta y el tiempo. Se calcula andando o corriendo según la velocidad, aunque puedes elegirlo.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "vel", "etiqueta": "Velocidad", "valor": 10, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "inc", "etiqueta": "Inclinación", "valor": 1, "paso": "any", "min": 0, "max": 40, "unidad": "%"},
            {"id": "min", "etiqueta": "Tiempo", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "m", "etiqueta": "Andando o corriendo", "tipo": "opciones", "valor": "auto",
             "opciones": [("auto", "Según la velocidad (andando hasta 7 km/h)"), ("andar", "Andando"), ("correr", "Corriendo")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.vel > 0)) return "Pon la velocidad de la cinta.";
if (!(v.min > 0)) return "Pon cuánto tiempo vas a estar.";
if (!(v.inc >= 0)) return "Pon la inclinación (0 si es plana).";
var andar = v.m === "andar" || (v.m === "auto" && v.vel <= 7);
var s = v.vel * 1000 / 60, g = v.inc / 100;
var vo2 = andar ? 0.1 * s + 1.8 * s * g + 3.5 : 0.2 * s + 0.9 * s * g + 3.5;
var kmin = vo2 * v.peso / 1000 * 5, kcal = kmin * v.min;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", kmin * 60, "int"], ["Intensidad (METs)", vo2 / 3.5, "num"],
        ["Consumo de oxígeno (ml/kg/min)", vo2, "num"], ["Distancia (km)", v.vel * v.min / 60, "num"],
        ["Desnivel subido (m)", v.vel * v.min / 60 * 1000 * g, "int"], ["Fórmula usada", andar ? "Andando (ACSM)" : "Corriendo (ACSM)", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan las ecuaciones metabólicas del American College of Sports Medicine (ACSM), que estiman el oxígeno que consumes según la velocidad (en metros por minuto) y la pendiente (en tanto por uno):</p>
<code class="formula">Andando: VO₂ = 0,1 × v + 1,8 × v × pendiente + 3,5<br>Corriendo: VO₂ = 0,2 × v + 0,9 × v × pendiente + 3,5<br>kcal/min = VO₂ × peso ÷ 1.000 × 5</code>
<p>Cada litro de oxígeno consumido equivale a unas 5 kcal. La ecuación de andar está pensada para 3 a 6 km/h y la de correr para más de 8 km/h; entre 7 y 8 km/h usa la que corresponda a cómo vas de verdad.</p>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg corre 30 minutos a 10 km/h (167 m/min) con un 1 % de inclinación: VO₂ = 33,3 + 1,5 + 3,5 = 38,3 ml/kg/min. Gasta 38,3 × 70 ÷ 1.000 × 5 = 13,4 kcal por minuto, unas <strong>400 kcal</strong> en total.</p>
<p>Andando a 5 km/h con un 10 % de inclinación durante 30 minutos, la misma persona gasta unas 280 kcal: casi tanto como corriendo despacio.</p>
<h2>Cómo interpretarlo</h2>
<p>Son calorías brutas, incluido lo que gastarías en reposo. Si te agarras a las barras de la cinta, el gasto real es bastante menor. El 1 % de inclinación al correr compensa la falta de resistencia del aire respecto a correr en la calle.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en la cinta en 30 minutos?", "Una persona de 70 kg gasta unas 125 kcal andando a 5 km/h en llano, unas 280 con un 10 % de inclinación y unas 400 corriendo a 10 km/h."),
            ("¿Se queman más calorías con inclinación?", "Sí, mucho: andando, cada 1 % de pendiente añade más o menos un 13 % del gasto en llano a 5 km/h. Por eso andar inclinado es un buen ejercicio para quien no puede correr."),
            ("¿Qué es el entrenamiento 12-3-30?", "Andar en la cinta con un 12 % de inclinación a 3 millas por hora (4,8 km/h) durante 30 minutos. Para 70 kg son unas 300 kcal."),
        ],
        "relacionadas": ["calorias-caminar-pendiente", "calorias-eliptica-escaladora", "ritmo-5k-objetivo", "calorias-spinning-bici-estatica"],
    },
    {
        "slug": "calorias-tenis-mesa-badminton",
        "titulo": "Calculadora de calorías jugando al ping-pong o al bádminton",
        "titulo_seo": "Calorías que se queman jugando al ping-pong o al bádminton según peso y minutos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas jugando al tenis de mesa (ping-pong) o al bádminton según tu peso, los minutos y si es recreativo o de competición.",
        "palabras": ["calorias ping pong", "calorias tenis de mesa", "calorias badminton", "cuantas calorias se queman jugando al badminton", "gasto calorico ping pong", "badminton adelgazar"],
        "intro": "Pon tu peso, cuánto juegas y elige el deporte.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Tiempo de juego", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "dep", "etiqueta": "Deporte", "tipo": "opciones", "valor": "4",
             "opciones": [("4", "Tenis de mesa o ping-pong"), ("5.5", "Bádminton recreativo, individual o dobles"), ("7", "Bádminton de competición")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon cuánto tiempo juegas.";
var met = Number(v.dep), kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
        ["Equivale a caminar a paso ligero durante (min)", kcal / (4.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): el <strong>tenis de mesa</strong> vale 4 METs, el <strong>bádminton recreativo</strong> (individual o dobles) 5,5 y el <strong>bádminton de competición</strong> 7. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que juega al ping-pong una hora: 4 × 70 × 1 = <strong>280 kcal</strong>. Si juega una hora de bádminton recreativo, 5,5 × 70 = 385 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una media que ya incluye las pausas entre puntos. Un peloteo tranquilo de ping-pong gasta menos; un partido de tenis de mesa de nivel, con desplazamientos rápidos, se acerca al gasto del bádminton recreativo.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman jugando al ping-pong?", "Unas 4 kcal por kilo y hora: 280 kcal en una hora para una persona de 70 kg."),
            ("¿Se queman más calorías con el bádminton o con el pádel?", "Son parecidos: el bádminton recreativo vale 5,5 METs y el pádel recreativo unos 6. En competición, los dos pasan de 7."),
            ("¿Sirve el bádminton para adelgazar?", "Ayuda a gastar energía y mejora la agilidad, pero el peso depende sobre todo del balance entre lo que comes y lo que gastas a lo largo del día."),
        ],
        "relacionadas": ["calorias-padel-tenis", "calorias-saltar-comba", "calorias-futbol-baloncesto", "hidratacion-deporte"],
    },
    {
        "slug": "calorias-voleibol-balonmano",
        "titulo": "Calorías jugando al voleibol, vóley playa o balonmano",
        "titulo_seo": "Calorías que se queman jugando al voleibol, vóley playa o balonmano",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas jugando al voleibol, al vóley playa o al balonmano según tu peso, los minutos de juego y si es recreativo o de competición.",
        "palabras": ["calorias voleibol", "calorias voley playa", "calorias balonmano", "cuantas calorias se queman jugando al voleibol", "mets voleibol", "gasto calorico balonmano partido"],
        "intro": "Pon tu peso, el tiempo de juego y el deporte. Si en el partido estás mucho rato en el banquillo, pon solo los minutos que juegas.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Tiempo de juego", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "dep", "etiqueta": "Deporte", "tipo": "opciones", "valor": "6",
             "opciones": [("3", "Voleibol recreativo, entre amigos"), ("6", "Voleibol de competición en pista"), ("8", "Vóley playa"),
                          ("8.1", "Balonmano recreativo o entrenamiento"), ("12", "Balonmano de competición, partido")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon cuánto tiempo juegas.";
var met = Math.round(Number(v.dep)), kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
        ["Equivale a caminar a paso ligero durante (min)", kcal / (4.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): el <strong>voleibol recreativo</strong> vale 3 METs, el <strong>voleibol de competición</strong> en pista 6, el <strong>vóley playa</strong> 8, el <strong>balonmano</strong> en equipo 8 y el balonmano de competición, con el juego continuo de un partido, 12. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que juega una hora de voleibol de competición: 6 × 70 × 1 = <strong>420 kcal</strong>. En vóley playa, por correr y saltar en la arena, serían 8 × 70 = 560 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>Son medias que incluyen las pausas normales del juego. En el voleibol hay muchas paradas entre puntos, por eso gasta menos que el balonmano, que es casi continuo. En la comparación con caminar se usan 4,3 METs, que es caminar a unos 5,6 km/h.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman jugando al voleibol?", "Una persona de 70 kg quema unas 210 kcal por hora jugando de forma recreativa y unas 420 en un partido de competición."),
            ("¿Se queman más calorías en el vóley playa?", "Sí: moverse y saltar en la arena cuesta más. Se calcula con 8 METs, unas 560 kcal por hora para 70 kg."),
            ("¿Cuántas calorías se queman en un partido de balonmano?", "Unas 840 kcal por hora de juego para una persona de 70 kg en un partido de competición, y unas 560 en un entrenamiento o partido recreativo."),
        ],
        "relacionadas": ["calorias-futbol-baloncesto", "calorias-padel-tenis", "calorias-quemadas", "calorias-tenis-mesa-badminton"],
    },
    {
        "slug": "carbohidratos-geles-carrera",
        "titulo": "Calculadora de hidratos y geles para una maratón, un trail o una ruta en bici",
        "titulo_seo": "Cuántos geles y gramos de hidratos tomar en una maratón o un trail",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula los gramos de hidratos de carbono por hora, cuántos geles llevar y cada cuánto tomarlos en una maratón, un trail o una ruta en bici según la duración.",
        "palabras": ["cuantos geles en una maraton", "gramos de hidratos por hora carrera", "carbohidratos por hora ciclismo", "cada cuanto tomar un gel", "nutricion maraton geles", "geles para un trail"],
        "intro": "Pon cuánto vas a tardar, lo acostumbrado que está tu estómago a comer en carrera, los gramos de hidratos de tu gel y lo que bebes de bebida isotónica.",
        "campos": [
            {"id": "h", "etiqueta": "Horas", "valor": 3, "paso": 1, "min": 0, "unidad": "h"},
            {"id": "mi", "etiqueta": "Minutos", "valor": 30, "paso": 1, "min": 0, "max": 59, "unidad": "min"},
            {"id": "tol", "etiqueta": "Tu estómago", "tipo": "opciones", "valor": "60",
             "opciones": [("60", "Normal: hasta 60 g por hora"), ("90", "Entrenado para comer en carrera: hasta 90 g por hora")]},
            {"id": "gel", "etiqueta": "Hidratos de cada gel", "valor": 25, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "beb", "etiqueta": "Bebida isotónica por hora", "valor": 0.4, "paso": "any", "min": 0, "unidad": "litros"},
            {"id": "con", "etiqueta": "Hidratos de la bebida", "valor": 60, "paso": "any", "min": 0, "unidad": "g por litro"},
        ],
        "calculo": r"""
var d = (v.h || 0) + (v.mi || 0) / 60;
if (!(d > 0)) return "Pon cuánto vas a tardar.";
if (!(v.gel > 0)) return "Pon los gramos de hidratos de cada gel.";
var gh = d < 1.25 ? 0 : (d < 2.5 ? Math.min(45, Number(v.tol)) : Number(v.tol));
var total = gh * d, bebida = Math.min(total, (v.beb || 0) * (v.con || 0) * d), geles = Math.max(0, Math.ceil((total - bebida) / v.gel - 1e-9));
var r = [["Hidratos por hora (g)", gh, "int"], ["Hidratos en total (g)", total, "int"], ["Hidratos de la bebida (g)", bebida, "int"], ["Geles que llevar", geles, "int"]];
if (geles > 0) r.push(["Un gel cada (minutos)", (d * 60 - 30) / geles, "int"]);
if (gh === 0) r.push(["Aviso", "En menos de 75 minutos no hace falta comer: basta con agua y haber comido bien antes", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se siguen las recomendaciones de nutrición deportiva del American College of Sports Medicine y de Jeukendrup (2014) para el ejercicio de resistencia:</p>
<ul>
<li><strong>Menos de 75 minutos</strong>: no hace falta tomar hidratos.</li>
<li><strong>De 75 minutos a 2 horas y media</strong>: de 30 a 60 g por hora. Se usan 45 g.</li>
<li><strong>Más de 2 horas y media</strong>: hasta 60 g por hora, o hasta 90 g si el estómago está entrenado y el gel o la bebida mezcla glucosa y fructosa.</li>
</ul>
<code class="formula">hidratos totales = g por hora × horas<br>geles = (total − hidratos de la bebida) ÷ g de cada gel</code>
<p>Los geles se reparten a partir de la primera media hora: el intervalo es el tiempo que queda dividido entre el número de geles.</p>
<h2>Ejemplo</h2>
<p>Una maratón en 3 h 30 min con un estómago normal: 60 g por hora, 210 g en total. Bebiendo 0,4 litros por hora de isotónica de 60 g/l, entran 84 g; faltan 126 g, que son <strong>6 geles de 25 g</strong>, uno cada 30 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Prueba siempre los geles y la bebida en los entrenamientos largos, nunca por primera vez el día de la carrera. Toma cada gel con unos sorbos de agua. Si tienes molestias de estómago, baja la cantidad por hora y súbela poco a poco en los entrenamientos.</p>
""",
        "faq": [
            ("¿Cuántos geles hay que tomar en una maratón?", "Para unas 3 o 4 horas, entre 5 y 8 geles de 25 g, según lo que te aporte la bebida isotónica. Más o menos uno cada 30–40 minutos desde la primera media hora."),
            ("¿Cuántos gramos de hidratos por hora en carrera?", "De 30 a 60 g por hora en pruebas de hasta 2 horas y media, y de 60 a 90 g en las más largas si tu estómago lo tolera."),
            ("¿Hace falta tomar geles en un 10 km o una media maratón?", "En un 10 km no. En una media maratón de más de 1 h 15 min puede ayudar uno o dos geles, sobre todo si vas justo."),
        ],
        "relacionadas": ["hidratacion-deporte", "prediccion-tiempo-maraton", "ritmo-maraton-objetivo", "km-esfuerzo-trail"],
    },
    {
        "slug": "tiempo-ruta-btt-desnivel",
        "titulo": "Calculadora de tiempo de una ruta en bicicleta de montaña (BTT)",
        "titulo_seo": "Cuánto se tarda en una ruta de BTT según los kilómetros y el desnivel",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuánto tardarás en una ruta en bicicleta de montaña según los kilómetros, el desnivel positivo, el tipo de terreno y tu nivel.",
        "palabras": ["tiempo ruta btt", "cuanto se tarda en una ruta de mtb", "tiempo ruta bici montaña desnivel", "velocidad media btt", "calcular tiempo ruta bicicleta", "ruta btt 40 km cuanto tiempo"],
        "intro": "Pon la distancia y el desnivel positivo (los metros que se suben en total), el tipo de camino y tu nivel. Puedes añadir el tiempo de paradas.",
        "campos": [
            {"id": "km", "etiqueta": "Distancia", "valor": 40, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "d", "etiqueta": "Desnivel positivo", "valor": 1000, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "n", "etiqueta": "Tu nivel", "tipo": "opciones", "valor": "m",
             "opciones": [("p", "Principiante o sale poco"), ("m", "Medio, sale cada semana"), ("e", "Experto o entrenado")]},
            {"id": "t", "etiqueta": "Terreno", "tipo": "opciones", "valor": "1",
             "opciones": [("0.9", "Pistas anchas y caminos fáciles"), ("1", "Mezcla de pistas y senderos"), ("1.25", "Senderos técnicos con piedras o raíces")]},
            {"id": "par", "etiqueta": "Paradas", "valor": 20, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.km > 0)) return "Pon la distancia de la ruta.";
if (!(v.d >= 0)) return "Pon el desnivel positivo.";
var vel = {p: 14, m: 18, e: 22}[v.n], vam = {p: 450, m: 650, e: 900}[v.n];
var mov = (v.km / vel + v.d / vam) * Number(v.t), tot = mov + (v.par || 0) / 60;
var hh = Math.floor(tot), mm = Math.round((tot - hh) * 60); if (mm === 60) { hh++; mm = 0; }
return [["Tiempo total", hh + " h " + mm + " min", "texto"], ["Tiempo en movimiento (h)", mov, "num"], ["Velocidad media en movimiento (km/h)", v.km / mov, "num"],
        ["Velocidad media con paradas (km/h)", v.km / tot, "num"], ["Desnivel por kilómetro (m/km)", v.d / v.km, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usa una regla parecida a la de Naismith para el senderismo: un tiempo por la distancia más un tiempo extra por los metros que se suben, y se corrige según el terreno.</p>
<code class="formula">horas = (km ÷ velocidad en llano + desnivel ÷ metros que subes por hora) × terreno</code>
<p>Las referencias por nivel son orientativas para BTT: un <strong>principiante</strong> rueda a unos 14 km/h y sube unos 450 metros por hora; un nivel <strong>medio</strong>, 18 km/h y 650 m/h, y un <strong>experto</strong>, 22 km/h y 900 m/h. En senderos técnicos se tarda un 25 % más y en pistas anchas, un 10 % menos.</p>
<h2>Ejemplo</h2>
<p>40 km con 1.000 m de desnivel, nivel medio, terreno mixto: 40 ÷ 18 + 1.000 ÷ 650 = 2,22 + 1,54 = 3,76 horas en movimiento. Con 20 minutos de paradas, unas <strong>4 h 6 min</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El calor, el barro, una bici eléctrica o ir en grupo cambian mucho el tiempo. Si ya has hecho rutas parecidas, compara con tu tiempo real y elige el nivel que más se acerque. Lleva siempre luz si la ruta puede acabar cerca de la puesta de sol.</p>
""",
        "faq": [
            ("¿Cuánto se tarda en hacer 30 km en bici de montaña?", "Con 600 m de desnivel y un nivel medio, unas 2 h 30 min en movimiento por pistas y senderos. Por pistas fáciles, algo más de 2 horas."),
            ("¿Cuál es una velocidad media normal en BTT?", "Entre 10 y 15 km/h contando las subidas para un ciclista medio. En rutas llanas por pista se pueden superar los 18 km/h."),
            ("¿Qué es el desnivel positivo?", "La suma de todos los metros que subes en la ruta, aunque luego bajes. Una ruta circular que sube 800 m tiene 800 m de desnivel positivo."),
        ],
        "relacionadas": ["desnivel-tiempo-ruta", "subida-puerto-ciclismo", "calorias-ciclismo", "presion-neumaticos-bicicleta"],
    },
    {
        "slug": "calorias-aquagym",
        "titulo": "Calorías en una clase de aquagym o de natación suave",
        "titulo_seo": "Calorías que se queman en aquagym, caminar en el agua o aquarunning",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas en una clase de aquagym, caminando en el agua, con aquarunning o nadando de forma suave según tu peso y los minutos.",
        "palabras": ["calorias aquagym", "cuantas calorias se queman en aquagym", "calorias caminar en el agua", "calorias aquarunning", "gimnasia acuatica calorias", "calorias natacion suave"],
        "intro": "Pon tu peso, cuánto dura la sesión y qué haces en el agua. Para nadar largos de piscina a distintos estilos, usa la calculadora de calorías nadando.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Duración de la sesión", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Actividad", "tipo": "opciones", "valor": "5.5",
             "opciones": [("2.5", "Caminar en el agua a ritmo suave"), ("4.5", "Caminar en el agua a ritmo moderado"), ("5.5", "Clase de aquagym o gimnasia acuática"),
                          ("6", "Natación recreativa, sin hacer largos"), ("6.8", "Caminar en el agua a paso rápido"), ("9.8", "Aquarunning, correr en el agua")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon cuánto dura la sesión.";
var met = Number(v.act), kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
        ["Equivale a caminar a paso ligero durante (min)", kcal / (4.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): <strong>caminar en el agua</strong> vale 2,5 METs a ritmo suave, 4,5 a ritmo moderado y 6,8 a paso rápido; una <strong>clase de aquagym</strong> o gimnasia acuática, 5,5; la <strong>natación recreativa</strong> sin hacer largos, 6, y el <strong>aquarunning</strong> (correr en el agua), 9,8. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg en una clase de aquagym de 45 minutos: 5,5 × 70 × 0,75 = <strong>289 kcal</strong>. Si la clase es de aquarunning, 9,8 × 70 × 0,75 = 515 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>El agua sostiene el cuerpo y reduce el impacto en las articulaciones, por eso el aquagym es muy recomendable con sobrepeso, en el embarazo o al recuperarse de una lesión. El gasto real depende mucho de la intensidad: en una clase tranquila se quema menos, y en una con música rápida y saltos, más.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una clase de aquagym?", "Una persona de 70 kg quema unas 290 kcal en una clase de 45 minutos y unas 385 en una hora."),
            ("¿Se adelgaza haciendo aquagym?", "Ayuda, como cualquier ejercicio regular: dos o tres clases por semana suman unas 600–1.000 kcal, siempre que la alimentación acompañe."),
            ("¿Qué quema más, caminar en el agua o fuera?", "Caminar en el agua a paso rápido (6,8 METs) gasta más que caminar a paso ligero por la calle (4,3 METs), porque el agua frena el movimiento."),
        ],
        "relacionadas": ["calorias-natacion", "ritmo-natacion", "calorias-quemadas", "calorias-baile-zumba"],
    },
    {
        "slug": "calorias-rugby-hockey",
        "titulo": "Calorías jugando al rugby o al hockey",
        "titulo_seo": "Calorías que se queman jugando al rugby, al hockey hierba o al hockey hielo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas jugando al rugby, al rugby touch, al hockey hierba o al hockey sobre hielo según tu peso y los minutos de juego.",
        "palabras": ["calorias rugby", "cuantas calorias se queman jugando al rugby", "calorias hockey hierba", "calorias hockey hielo", "gasto calorico partido rugby", "calorias rugby touch"],
        "intro": "Pon tu peso, los minutos que juegas (sin contar el descanso ni el banquillo) y el deporte.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 85, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos jugando", "valor": 80, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Deporte", "tipo": "opciones", "valor": "8.3",
             "opciones": [("8.3", "Rugby, partido de competición"), ("6.3", "Rugby touch o rugby sin placaje, sin competir"), ("7.8", "Hockey hierba"),
                          ("8", "Hockey sobre hielo, en general"), ("10", "Hockey sobre hielo, partido de competición")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos que juegas.";
var met = Number(v.act), kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
        ["Equivale a correr a 8 km/h durante (min)", kcal / (8.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): el <strong>rugby</strong> de competición vale 8,3 METs y el rugby touch sin competir, 6,3; el <strong>hockey hierba</strong>, 7,8, y el <strong>hockey sobre hielo</strong>, 8 en general y 10 en partido de competición. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Un jugador de rugby de 85 kg que juega los 80 minutos de un partido: 8,3 × 85 × 80 ÷ 60 = <strong>941 kcal</strong>. Es como correr a 8 km/h durante 80 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuenta solo los minutos en el campo o en la pista: en el hockey sobre hielo los cambios son continuos y cada jugador suele estar en pista entre 15 y 25 minutos por partido. El gasto real cambia mucho según la posición: los delanteros del rugby hacen más esfuerzos de fuerza y los tres cuartos más carreras.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en un partido de rugby?", "Un jugador de 85 kg que juega el partido entero, 80 minutos, quema unas 940 kcal."),
            ("¿Cuántas calorías se queman jugando al hockey hierba?", "Una persona de 70 kg quema unas 545 kcal por hora jugando al hockey hierba."),
            ("¿Qué quema más, el rugby o el fútbol?", "Son parecidos: el fútbol de competición vale 10 METs y el rugby de competición 8,3, pero en el rugby los jugadores suelen pesar más, lo que sube las calorías totales."),
        ],
        "relacionadas": ["calorias-futbol-baloncesto", "calorias-voleibol-balonmano", "calorias-patinaje", "calorias-quemadas"],
    },
    {
        "slug": "discos-barra-carga-peso",
        "titulo": "Calculadora de discos para cargar la barra",
        "titulo_seo": "Qué discos poner a cada lado de la barra para llegar a un peso",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula qué discos tienes que poner a cada lado de la barra olímpica para levantar un peso concreto, según la barra, los cierres y los discos que tengas.",
        "palabras": ["calculadora discos barra", "que discos poner en la barra", "cargar barra 100 kg", "discos por lado barra olimpica", "barra 20 kg discos", "calculadora carga barra gimnasio"],
        "intro": "Pon el peso total que quieres levantar, lo que pesa tu barra, si usas cierres de competición y qué discos tienes. Te sale lo que va en cada lado, de mayor a menor.",
        "campos": [
            {"id": "obj", "etiqueta": "Peso total que quieres levantar", "valor": 100, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "barra", "etiqueta": "Barra", "tipo": "opciones", "valor": "20",
             "opciones": [("20", "Barra olímpica de hombre (20 kg)"), ("15", "Barra olímpica de mujer (15 kg)"), ("10", "Barra técnica o corta (10 kg)"), ("7", "Barra de hierro de casa (7 kg)")]},
            {"id": "cie", "etiqueta": "Cierres", "tipo": "opciones", "valor": "0",
             "opciones": [("0", "Cierres de muelle o de plástico (no cuentan)"), ("5", "Cierres de competición de 2,5 kg cada uno")]},
            {"id": "set", "etiqueta": "Discos que tienes", "tipo": "opciones", "valor": "gym",
             "opciones": [("comp", "De competición: 25, 20, 15, 10, 5, 2,5, 1,25 y 0,5 kg"), ("gym", "De gimnasio: 20, 15, 10, 5, 2,5 y 1,25 kg"), ("casa", "De casa: 10, 5, 2,5 y 1,25 kg")]},
        ],
        "calculo": r"""
if (!(v.obj > 0)) return "Pon el peso total que quieres levantar.";
var base = Number(v.barra) + Number(v.cie);
if (v.obj < base) return "El peso es menor que la barra con los cierres (" + String(base).replace(".", ",") + " kg).";
var D = {comp: [25, 20, 15, 10, 5, 2.5, 1.25, 0.5], gym: [20, 15, 10, 5, 2.5, 1.25], casa: [10, 5, 2.5, 1.25]}[v.set];
var lado = (v.obj - base) / 2, resto = Math.round(lado * 1000) / 1000, usados = [], n = 0;
for (var i = 0; i < D.length; i++) { while (resto >= D[i] - 1e-9) { usados.push(String(D[i]).replace(".", ",")); resto = Math.round((resto - D[i]) * 1000) / 1000; n++; } }
var real = base + 2 * (lado - resto);
var r = [["Discos en cada lado (kg)", usados.length ? usados.join(" + ") : "Ninguno: solo la barra", "texto"], ["Peso total conseguido (kg)", real, "num"],
         ["Peso en cada lado (kg)", lado - resto, "num"], ["Discos en total", n * 2, "int"]];
if (resto > 0) r.push(["Aviso", "Con esos discos no se llega exacto: faltan " + String(Math.round(resto * 2 * 100) / 100).replace(".", ",") + " kg en total", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al peso que quieres levantar se le resta la barra y los cierres (si son de competición, de 2,5 kg cada uno) y lo que queda se reparte a partes iguales entre los dos lados:</p>
<code class="formula">peso por lado = (peso total − barra − cierres) ÷ 2</code>
<p>Después se van poniendo los discos más grandes que quepan, de mayor a menor, hasta completar el peso de cada lado. Así se usa el menor número de discos y la barra queda más corta y estable.</p>
<h2>Ejemplo</h2>
<p>Para levantar 100 kg con una barra de 20 kg y cierres de muelle: (100 − 20) ÷ 2 = 40 kg por lado. Con discos de gimnasio son <strong>20 + 20 kg en cada lado</strong>; con discos de competición, 25 + 15 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Pon siempre los discos más pesados por dentro y los más ligeros por fuera, y usa cierres para que no se muevan. Si te faltan discos pequeños, no llegarás a todos los pesos: con discos de 1,25 kg el salto mínimo es de 2,5 kg en total. Comprueba lo que pesa tu barra: no todas las de gimnasio son de 20 kg.</p>
""",
        "faq": [
            ("¿Cuánto pesa la barra del gimnasio?", "La barra olímpica de hombre pesa 20 kg y la de mujer 15 kg. Las barras cortas o técnicas suelen pesar 10 kg o menos."),
            ("¿Qué discos pongo para 60 kg?", "Con una barra de 20 kg hacen falta 20 kg por lado: un disco de 20 kg en cada lado, o uno de 15 y uno de 5."),
            ("¿Cuentan los cierres en el peso?", "Los de muelle o plástico pesan muy poco y no se cuentan. Los de competición pesan 2,5 kg cada uno, 5 kg los dos."),
        ],
        "relacionadas": ["una-repeticion-maxima", "porcentajes-1rm", "puntos-dots-powerlifting", "volumen-entrenamiento"],
    },
    {
        "slug": "calorias-esqui-acuatico-wakeboard",
        "titulo": "Calorías en esquí acuático, wakeboard, paddle surf o windsurf",
        "titulo_seo": "Calorías que se queman haciendo esquí acuático, wakeboard, paddle surf o windsurf",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas haciendo esquí acuático, wakeboard, paddle surf, windsurf o kitesurf según tu peso y los minutos en el agua.",
        "palabras": ["calorias esqui acuatico", "calorias wakeboard", "calorias paddle surf", "cuantas calorias se queman haciendo paddle surf", "calorias windsurf", "calorias kitesurf"],
        "intro": "Pon tu peso, los minutos que estás haciendo el deporte (en el esquí acuático y el wakeboard, solo el tiempo que te arrastra la lancha) y la actividad.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos de actividad", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Actividad", "tipo": "opciones", "valor": "6",
             "opciones": [("6", "Esquí acuático o wakeboard"), ("6.01", "Paddle surf (remar de pie en la tabla)"), ("3", "Windsurf de paseo, sin competir"), ("11", "Windsurf o kitesurf en travesía")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de actividad.";
var met = Math.round(Number(v.act) * 10) / 10, kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
        ["Equivale a caminar a paso ligero durante (min)", kcal / (4.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas (Ainsworth y colaboradores, 2011): el <strong>esquí acuático y el wakeboard</strong> valen 6 METs, igual que el <strong>paddle surf</strong> remando de pie; el <strong>windsurf</strong> de paseo, 3 METs, y el windsurf o el kitesurf en travesía, 11. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que hace 30 minutos de esquí acuático: 6 × 70 × 0,5 = <strong>210 kcal</strong>. Una hora de paddle surf le supone unas 420 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>En el esquí acuático y el wakeboard cuenta solo el tiempo que vas detrás de la lancha: las esperas en el agua o en el barco gastan muy poco. En el paddle surf el gasto cambia mucho con el viento, las olas y el ritmo de remada: de paseo en agua tranquila se quema menos, y en travesía o con viento en contra, bastante más.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman haciendo paddle surf?", "Una persona de 70 kg quema unas 420 kcal por hora remando de pie a un ritmo normal."),
            ("¿El wakeboard es buen ejercicio?", "Sí: trabaja piernas, espalda, brazos y abdomen. Una persona de 70 kg gasta unas 7 kcal por minuto detrás de la lancha."),
            ("¿Quema más el kitesurf o el windsurf?", "Depende de la intensidad: de paseo el windsurf es suave, pero en travesía o con viento fuerte cualquiera de los dos supera las 700 kcal por hora."),
        ],
        "relacionadas": ["calorias-surf", "calorias-remo-kayak", "calorias-natacion", "calorias-esqui"],
    },
    {
        "slug": "calorias-petanca-bolos",
        "titulo": "Calorías jugando a la petanca, los bolos, el billar o los dardos",
        "titulo_seo": "Calorías que se queman jugando a la petanca, a los bolos, al billar o a los dardos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas jugando a la petanca, a los bolos en una bolera, al billar o a los dardos según tu peso y los minutos de juego.",
        "palabras": ["calorias petanca", "calorias jugando a los bolos", "cuantas calorias se queman en la bolera", "calorias billar", "calorias dardos", "petanca ejercicio mayores"],
        "intro": "Pon tu peso, los minutos que dura la partida y el juego.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos de juego", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Juego", "tipo": "opciones", "valor": "3.3",
             "opciones": [("3.3", "Petanca o bochas, al aire libre"), ("3.8", "Bolos en una bolera"), ("2.5", "Billar"), ("2.51", "Dardos")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de juego.";
var met = Math.round(Number(v.act) * 10) / 10, kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
        ["Equivale a caminar a paso ligero durante (min)", kcal / (4.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos, en su actualización de 2024: la <strong>petanca</strong> y las bochas al aire libre valen 3,3 METs; los <strong>bolos</strong> en una bolera, 3,8; el <strong>billar</strong>, 2,5, y los <strong>dardos</strong>, 2,5. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que juega una hora a la petanca: 3,3 × 70 × 1 = <strong>231 kcal</strong>. Una hora de bolos le supone 266 kcal, y una de billar, 175 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>Son juegos de intensidad ligera o moderada: no sustituyen a un entrenamiento, pero suman movimiento, sobre todo en personas mayores o que pasan mucho tiempo sentadas. El cálculo cuenta el tiempo de la partida; en la petanca y los bolos incluye las esperas normales entre tiradas, y si se pasa más rato parado charlando, el gasto real es menor. Caminar a buscar las bolas, agacharse y estar de pie es lo que más suma.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman jugando a la petanca?", "Una persona de 70 kg quema unas 230 kcal por hora de partida, parecido a caminar despacio."),
            ("¿Jugar a los bolos quema calorías?", "Sí: una partida de una hora en la bolera gasta unas 266 kcal en una persona de 70 kg."),
            ("¿Cuántas calorías se queman jugando al billar?", "Unas 175 kcal por hora en una persona de 70 kg, porque se está de pie y se camina alrededor de la mesa."),
        ],
        "relacionadas": ["calorias-golf-campo", "calorias-tenis-mesa-badminton", "calorias-quemadas", "calorias-caminar-pendiente"],
    },
    {
        "slug": "calorias-cama-elastica-trampolin",
        "titulo": "Calorías saltando en cama elástica o trampolín",
        "titulo_seo": "Calorías que se queman saltando en una cama elástica o un trampolín",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas saltando en una cama elástica o un trampolín, de forma recreativa o en entrenamiento, según tu peso y los minutos.",
        "palabras": ["calorias cama elastica", "cuantas calorias se queman saltando en la cama elastica", "calorias trampolin", "calorias saltar trampolin 30 minutos", "cama elastica ejercicio adelgazar", "calorias parque de trampolines"],
        "intro": "Pon tu peso, los minutos que estás saltando (sin contar los descansos) y si es un rato de juego o un entrenamiento de saltos.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos saltando", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Tipo de salto", "tipo": "opciones", "valor": "6.3",
             "opciones": [("6.3", "Recreativo: saltar por diversión, en el jardín o en un parque de trampolines"), ("10.3", "Entrenamiento o competición: saltos seguidos con figuras")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos saltando.";
var met = Number(v.act), kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
        ["Equivale a caminar a paso ligero durante (min)", kcal / (4.3 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos, en su actualización de 2024: saltar en una <strong>cama elástica de forma recreativa</strong> vale 6,3 METs, y el <strong>trampolín de competición</strong>, con saltos seguidos y figuras, 10,3. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que salta 30 minutos en una cama elástica por diversión: 6,3 × 70 × 0,5 = <strong>221 kcal</strong>, lo mismo que unos 44 minutos caminando a paso ligero.</p>
<h2>Cómo interpretarlo</h2>
<p>Saltar es un ejercicio intenso aunque parezca un juego: sube rápido las pulsaciones y trabaja piernas, abdomen y equilibrio con menos impacto en las rodillas que correr. Cuenta solo el tiempo saltando: en un parque de trampolines se para bastante entre saltos. Por seguridad, salta de uno en uno, con red de protección y sin volteretas si no has aprendido a hacerlas.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman saltando en la cama elástica?", "Una persona de 70 kg quema unas 440 kcal por hora saltando por diversión, unas 220 kcal en 30 minutos."),
            ("¿Saltar en cama elástica sirve para adelgazar?", "Ayuda, porque es una actividad intensa que gasta casi como correr despacio. Para perder peso hay que combinarla con la alimentación y hacerla con regularidad."),
            ("¿Es mejor la cama elástica que correr?", "Gasta algo menos que correr a ritmo medio, pero el impacto en las articulaciones es menor y se aguanta bien en sesiones cortas."),
        ],
        "relacionadas": ["calorias-saltar-comba", "calorias-crossfit-hiit", "calorias-baile-zumba", "calorias-quemadas"],
    },
    {
        "slug": "calorias-frisbee-ultimate",
        "titulo": "Calorías jugando al frisbee o al ultimate",
        "titulo_seo": "Calorías que se queman jugando al frisbee, al ultimate o al disc golf",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas lanzando un frisbee, jugando un partido de ultimate o una ronda de disc golf según tu peso y los minutos.",
        "palabras": ["calorias frisbee", "calorias ultimate frisbee", "cuantas calorias se queman jugando al ultimate", "calorias disc golf", "frisbee ejercicio", "ultimate frisbee calorias por hora"],
        "intro": "Pon tu peso, los minutos que juegas y la modalidad.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos de juego", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Modalidad", "tipo": "opciones", "valor": "8",
             "opciones": [("8", "Ultimate: partido con carreras"), ("3", "Lanzarse el frisbee en la playa o el parque"), ("3.8", "Disc golf: recorrido lanzando a las cestas")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de juego.";
var met = Number(v.act), kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
        ["Equivale a caminar a paso ligero durante (min)", kcal / (4.8 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos, en su actualización de 2024: un partido de <strong>ultimate</strong> vale 8,0 METs; <strong>lanzarse el frisbee</strong> de forma tranquila, 3,0, y el <strong>disc golf</strong>, 3,8. Caminar a paso ligero (de 5,6 a 6,3 km/h) vale 4,8. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que juega una hora de ultimate: 8 × 70 × 1 = <strong>560 kcal</strong>, lo mismo que unos 100 minutos caminando a paso ligero. Una hora lanzándose el frisbee en la playa le supone 210 kcal, y una ronda de disc golf de una hora, 266 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>El ultimate es un deporte de carreras cortas y cambios de ritmo, parecido al fútbol, y gasta casi tanto como correr. Cuenta solo el tiempo en juego: si en un partido pasas parte del rato en el banquillo, pon solo los minutos en el campo. Lanzarse el frisbee en la arena cuesta algo más que en la hierba.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman jugando al ultimate frisbee?", "Una persona de 70 kg quema unas 560 kcal por hora de partido, parecido a jugar al fútbol."),
            ("¿Jugar al frisbee quema calorías?", "Lanzarse el frisbee de forma tranquila quema unas 210 kcal por hora en una persona de 70 kg, como un paseo a buen ritmo."),
            ("¿Cuántas calorías se queman jugando al disc golf?", "Unas 266 kcal por hora en una persona de 70 kg, porque se camina por el recorrido y se lanza."),
        ],
        "relacionadas": ["calorias-futbol-baloncesto", "calorias-golf-campo", "calorias-petanca-bolos", "calorias-quemadas"],
    },
    {
        "slug": "calorias-tiro-con-arco-tiro",
        "titulo": "Calorías haciendo tiro con arco o tiro al plato",
        "titulo_seo": "Calorías que se queman con el tiro con arco, el tiro al plato o el tiro con pistola",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas haciendo tiro con arco, tiro al plato o tiro con pistola de pie según tu peso y los minutos de la sesión.",
        "palabras": ["calorias tiro con arco", "cuantas calorias se queman con el tiro con arco", "calorias tiro al plato", "tiro con arco ejercicio", "calorias tiro olimpico", "tiro deportivo calorias"],
        "intro": "Pon tu peso, los minutos de la sesión y la modalidad.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos de la sesión", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "act", "etiqueta": "Modalidad", "tipo": "opciones", "valor": "4.3",
             "opciones": [("4.3", "Tiro con arco (no de caza), yendo a recoger las flechas"), ("2.5", "Tiro al plato o con pistola, de pie")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de la sesión.";
var met = Number(v.act), kcal = met * v.peso * v.min / 60;
return [["Calorías (kcal)", kcal, "int"], ["Calorías por hora (kcal/h)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
        ["Equivale a caminar a paso ligero durante (min)", kcal / (4.8 * v.peso) * 60, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos, en su actualización de 2024: el <strong>tiro con arco</strong> que no es de caza vale 4,3 METs, y el <strong>tiro al plato o con pistola</strong> de pie, 2,5. Caminar a paso ligero (de 5,6 a 6,3 km/h) vale 4,8. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que pasa una hora en el campo de tiro con arco: 4,3 × 70 × 1 = <strong>301 kcal</strong>, lo mismo que unos 54 minutos caminando a paso ligero. Una hora de tiro al plato le supone 175 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>En el tiro con arco gasta tensar el arco una y otra vez, estar de pie y, sobre todo, caminar hasta la diana a recoger las flechas. En el tiro al plato se está casi todo el tiempo de pie y quieto, así que el gasto es ligero. Son deportes de precisión que trabajan la espalda, los hombros y la concentración más que la resistencia.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman con el tiro con arco?", "Una persona de 70 kg quema unas 300 kcal por hora, contando que va a recoger las flechas."),
            ("¿El tiro con arco es un buen ejercicio?", "Es una actividad moderada que fortalece la espalda, los hombros y los brazos y mejora la postura y la concentración."),
            ("¿Cuántas calorías se queman en el tiro al plato?", "Unas 175 kcal por hora en una persona de 70 kg, porque se está casi todo el rato de pie y quieto."),
        ],
        "relacionadas": ["calorias-golf-campo", "calorias-petanca-bolos", "calorias-quemadas", "calorias-equitacion"],
    },
    {
        "slug": "calorias-pasear-perro",
        "titulo": "Calorías paseando al perro",
        "titulo_seo": "Calorías que se queman paseando al perro según el ritmo y los minutos",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas paseando al perro según tu peso, los minutos y el ritmo del paseo, y la distancia aproximada que recorres.",
        "palabras": ["calorias pasear al perro", "cuantas calorias se queman paseando al perro", "pasear al perro adelgaza", "calorias paseo 30 minutos", "pasear perro ejercicio", "calorias sacar al perro"],
        "intro": "Pon tu peso, los minutos de paseo y el ritmo. Si vais parando a cada farola, elige el paseo tranquilo con paradas.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos de paseo", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "r", "etiqueta": "Ritmo del paseo", "tipo": "opciones", "valor": "t",
             "opciones": [("t", "Tranquilo, con paradas para que huela"), ("n", "Normal, de 4,5 a 5,5 km/h"), ("l", "Ligero, de 5,6 a 6,3 km/h")]},
            {"id": "s", "etiqueta": "Paseos al día", "valor": 2, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos de paseo.";
var d = {t: [3.0, 3.5], n: [3.8, 5], l: [4.8, 6]}[v.r];
if (!d) return "Elige el ritmo del paseo.";
var kcal = d[0] * v.peso * v.min / 60, s = v.s > 0 ? v.s : 1;
return [["Calorías por paseo (kcal)", kcal, "int"], ["Calorías al día (kcal)", kcal * s, "int"], ["Calorías a la semana (kcal)", kcal * s * 7, "int"],
        ["Distancia aproximada por paseo (km)", d[1] * v.min / 60, "num"], ["Intensidad (METs)", d[0], "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos, en su actualización de 2024: <strong>pasear al perro</strong>, con sus paradas, vale 3,0 METs; caminar a ritmo normal en llano (de 4,5 a 5,5 km/h), 3,8, y a paso ligero (de 5,6 a 6,3 km/h), 4,8. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<p>La distancia se estima con una velocidad media de 3,5 km/h en el paseo con paradas, 5 km/h a ritmo normal y 6 km/h a paso ligero.</p>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que pasea al perro 45 minutos con paradas: 3 × 70 × 0,75 = <strong>158 kcal</strong> por paseo y unos 2,6 km. Con dos paseos al día, 315 kcal al día y unas 2.200 a la semana.</p>
<h2>Cómo interpretarlo</h2>
<p>Pasear al perro dos veces al día suma, sin darte cuenta, el ejercicio moderado que recomiendan las guías de salud para adultos (de 150 a 300 minutos a la semana), sobre todo si en parte del paseo vas a buen ritmo. Si tu perro necesita correr, aprovecha esos ratos para caminar más rápido o hacer cuestas.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman paseando al perro?", "Una persona de 70 kg quema unas 210 kcal por hora con un paseo tranquilo con paradas, y unas 336 kcal a paso ligero."),
            ("¿Pasear al perro cuenta como ejercicio?", "Sí: es actividad física moderada. Dos paseos de 30 a 45 minutos al día cubren lo que se recomienda a la semana."),
            ("¿Cuántos kilómetros se hacen paseando al perro?", "Con paradas, unos 3,5 km por hora; a ritmo normal sin parar, unos 5 km por hora."),
        ],
        "relacionadas": ["calorias-caminar-pendiente", "pasos-a-calorias", "edad-perro", "calorias-senderismo-mochila"],
    },
    {
        "slug": "calorias-snorkel-buceo",
        "titulo": "Calorías haciendo snorkel o buceo",
        "titulo_seo": "Calorías que se queman haciendo snorkel, apnea o buceo con botella",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas haciendo snorkel, apnea o buceo con botella según tu peso, los minutos en el agua y el esfuerzo de la inmersión.",
        "palabras": ["calorias snorkel", "cuantas calorias se queman buceando", "calorias buceo con botella", "snorkel adelgaza", "calorias apnea", "gasto calorico inmersion"],
        "intro": "Pon tu peso, los minutos en el agua y el tipo de actividad. Cuenta solo el tiempo nadando o buceando, no el que pasas en la barca o en la orilla.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "min", "etiqueta": "Minutos en el agua", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "a", "etiqueta": "Actividad", "tipo": "opciones", "valor": "5.0",
             "opciones": [("5.0", "Snorkel (gafas, tubo y aletas)"), ("5.3", "Buceo con botella tranquilo, sin corriente"), ("5.8", "Buceo con botella con esfuerzo moderado"), ("6.8", "Buceo recreativo con corriente o mucho aleteo"), ("11.8", "Apnea o pesca submarina a pulmón, ritmo moderado")]},
            {"id": "s", "etiqueta": "Sesiones a la semana", "valor": 1, "paso": 1, "min": 1},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.min > 0)) return "Pon los minutos en el agua.";
var met = Number(v.a);
if (!(met > 0)) return "Elige la actividad.";
var kcal = met * v.peso * v.min / 60, s = v.s >= 1 ? Math.round(v.s) : 1;
return [["Calorías por sesión (kcal)", kcal, "int"], ["Calorías por encima del reposo (kcal)", (met - 1) * v.peso * v.min / 60, "int"],
        ["Calorías a la semana (kcal)", kcal * s, "int"], ["Calorías por hora (kcal)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos, en su actualización de 2024: <strong>snorkel</strong>, 5,0 METs; buceo con botella con esfuerzo ligero, 5,3; con esfuerzo moderado, 5,8; buceo recreativo, 6,8, y buceo a pulmón a ritmo moderado, 11,8. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<p>Las calorías por encima del reposo restan 1 MET: son las que gastas de más respecto a estar sentado sin hacer nada.</p>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que hace una hora de snorkel: 5 × 70 × 1 = <strong>350 kcal</strong>, 280 de ellas por encima del reposo. Una inmersión de 45 minutos con botella y esfuerzo moderado: 5,8 × 70 × 0,75 ≈ 305 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>En el agua fría el cuerpo gasta algo más para mantener la temperatura, y con corriente o mucho aleteo el gasto sube. Con botella, el buen buceador gasta poco porque se mueve despacio y bien lastrado: así también consume menos aire. La apnea es muy intensa: no la practiques nunca solo y respeta los tiempos de recuperación en superficie.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman haciendo snorkel?", "Una persona de 70 kg quema unas 350 kcal por hora de snorkel."),
            ("¿Se queman muchas calorías buceando con botella?", "Unas 370 a 480 kcal por hora para una persona de 70 kg, según el esfuerzo y la corriente."),
            ("¿Por qué la apnea quema tantas calorías?", "Porque bajar y subir a pulmón aleteando es un esfuerzo intenso, de unos 12 METs, parecido a nadar crol rápido."),
        ],
        "relacionadas": ["calorias-natacion", "lastre-plomos-buceo", "calorias-surf", "calorias-remo-kayak"],
    },
    {
        "slug": "calorias-pesca-caza",
        "titulo": "Calorías pescando o cazando",
        "titulo_seo": "Calorías que se queman pescando desde la orilla, en barca o cazando",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas pescando en la orilla, en barca o en el río, o cazando en puesto o andando, según tu peso y las horas.",
        "palabras": ["calorias pescando", "cuantas calorias se queman pescando", "calorias cazando", "pesca deporte calorias", "calorias caza mayor", "gasto calorico jornada de caza"],
        "intro": "Pon tu peso, las horas de la jornada y el tipo de pesca o caza. Si la jornada mezcla ratos andando y ratos parado, elige lo que más hagas.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "h", "etiqueta": "Horas de la jornada", "valor": 4, "paso": "any", "min": 0, "unidad": "horas"},
            {"id": "a", "etiqueta": "Actividad", "tipo": "opciones", "valor": "3.5",
             "opciones": [("2.0", "Pesca sentado en barca"), ("3.5", "Pesca de pie desde la orilla o el espigón"), ("4.0", "Pesca caminando por la orilla del río"), ("6.0", "Pesca en el río con vadeadores, metido en el agua"), ("2.5", "Caza en puesto o en espera"), ("5.0", "Caza menor andando (perdiz, conejo)"), ("6.0", "Caza mayor andando por el monte (jabalí, ciervo)")]},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.h > 0)) return "Pon las horas de la jornada.";
var met = Number(v.a);
if (!(met > 0)) return "Elige la actividad.";
var kcal = met * v.peso * v.h;
return [["Calorías de la jornada (kcal)", kcal, "int"], ["Calorías por encima del reposo (kcal)", (met - 1) * v.peso * v.h, "int"],
        ["Calorías por hora (kcal)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los METs del Compendio de Actividades Físicas para adultos, en su actualización de 2024: pescar sentado en una barca, 2,0 METs; de pie en la orilla, 3,5; caminando por la orilla, 4,0; metido en el río con vadeadores, 6,0; cazar en puesto, 2,5; caza menor, 5,0, y caza mayor andando, 6,0. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal ≈ METs × peso (kg) × horas</code>
<p>Las calorías por encima del reposo restan 1 MET: son las que gastas de más respecto a estar sentado sin hacer nada.</p>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que pesca 4 horas de pie en la orilla: 3,5 × 70 × 4 = <strong>980 kcal</strong> en la jornada, 700 por encima del reposo. Una mañana de 5 horas de caza menor andando: 5 × 70 × 5 = 1.750 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>Las jornadas de pesca y caza son largas, así que aunque la intensidad sea baja o moderada las calorías se acumulan. Cuenta solo el tiempo de actividad: los ratos sentado para comer o esperando en el coche bajan mucho el gasto. Cargar con la pieza o subir cuestas con el equipo lo sube: arrastrar una pieza grande llega a casi 10 METs.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman pescando?", "Una persona de 70 kg quema unas 245 kcal por hora pescando de pie en la orilla y unas 140 sentada en una barca."),
            ("¿Cuántas calorías se queman en una jornada de caza?", "Andando por el monte, de 350 a 420 kcal por hora para una persona de 70 kg: de 1.500 a 2.500 kcal en una jornada."),
            ("¿La pesca cuenta como ejercicio?", "Pescar de pie o caminando por la orilla es actividad física ligera o moderada; metido en el río con vadeadores ya es moderada."),
        ],
        "relacionadas": ["calorias-senderismo-mochila", "calorias-tiro-con-arco-tiro", "calorias-remo-kayak", "calorias-caminar-pendiente"],
    },
    {
        "slug": "calorias-jardineria-huerto",
        "titulo": "Calorías trabajando en el jardín o el huerto",
        "titulo_seo": "Calorías que se queman cavando, quitando hierbas o segando el césped",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Suma las calorías que quemas en el jardín o el huerto: cavar, quitar malas hierbas, plantar, segar el césped, rastrillar, regar o podar.",
        "palabras": ["calorias jardineria", "cuantas calorias se queman cavando", "calorias trabajar en el huerto", "calorias cortar el cesped", "jardineria adelgaza", "calorias quitar malas hierbas"],
        "intro": "Pon tu peso y los minutos que dedicas a cada tarea. Deja a 0 las que no hagas.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "c", "etiqueta": "Cavar con pala o azada", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "q", "etiqueta": "Quitar malas hierbas", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "pl", "etiqueta": "Plantar o trasplantar agachado", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "s", "etiqueta": "Segar el césped con cortacésped a motor, andando", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "ra", "etiqueta": "Rastrillar hojas o césped", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "re", "etiqueta": "Regar con manguera o regadera", "valor": 15, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "po", "etiqueta": "Podar setos o arbustos con tijera", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "ca", "etiqueta": "Llevar la carretilla", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "rf", "etiqueta": "Recoger fruta o verdura", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
var t = [["c", 5.0], ["q", 4.5], ["pl", 4.3], ["s", 5.0], ["ra", 4.0], ["re", 4.0], ["po", 3.8], ["ca", 4.8], ["rf", 3.5]];
var kcal = 0, min = 0, top = "", topK = 0;
var nombres = {c: "Cavar", q: "Quitar malas hierbas", pl: "Plantar", s: "Segar el césped", ra: "Rastrillar", re: "Regar", po: "Podar", ca: "Carretilla", rf: "Recoger fruta o verdura"};
for (var i = 0; i < t.length; i++) {
  var m = v[t[i][0]] > 0 ? v[t[i][0]] : 0, k = t[i][1] * v.peso * m / 60;
  kcal += k; min += m;
  if (k > topK) { topK = k; top = nombres[t[i][0]]; }
}
if (!(min > 0)) return "Pon los minutos de al menos una tarea.";
return [["Calorías en total (kcal)", kcal, "int"], ["Calorías por encima del reposo (kcal)", kcal - v.peso * min / 60, "int"],
        ["Tiempo total (minutos)", min, "int"], ["Calorías por hora de media (kcal)", kcal / min * 60, "int"],
        ["Intensidad media (METs)", kcal / (v.peso * min / 60), "num"], ["Tarea que más gasta", top, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada tarea tiene su intensidad en METs según el Compendio de Actividades Físicas para adultos, en su actualización de 2024: cavar, 5,0; quitar malas hierbas con esfuerzo moderado, 4,5; plantar agachado, 4,3; segar con cortacésped a motor andando, 5,0; rastrillar, 4,0; regar, 4,0; podar con tijera manual, 3,8; llevar la carretilla, 4,8, y recoger fruta, 3,5. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = Σ METs de la tarea × peso (kg) × minutos ÷ 60</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que cava 30 minutos, quita hierbas otros 30 y riega 15: 5 × 70 × 0,5 + 4,5 × 70 × 0,5 + 4 × 70 × 0,25 = 175 + 157,5 + 70 = <strong>unas 403 kcal</strong> en 75 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Trabajar en el huerto es ejercicio moderado de verdad: una hora a buen ritmo cuenta para los 150 a 300 minutos semanales que recomiendan las guías de salud. Cavar con azada a ritmo fuerte llega a más de 7 METs. Para cuidar la espalda, alterna tareas, dobla las rodillas al levantar peso y haz pausas.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman cavando?", "Una persona de 70 kg quema unas 350 kcal por hora cavando a ritmo normal, y más de 500 a ritmo fuerte."),
            ("¿Cortar el césped quema calorías?", "Sí: con un cortacésped a motor andando, unas 350 kcal por hora para 70 kg; con uno manual de empujar, unas 420."),
            ("¿La jardinería cuenta como ejercicio?", "Sí: casi todas las tareas del huerto son actividad física moderada, de 3,5 a 5 METs."),
        ],
        "relacionadas": ["calorias-pasear-perro", "calorias-entrenamiento-pesas", "produccion-huerto", "riego-jardin-litros"],
    },
    {
        "slug": "calorias-limpiar-casa",
        "titulo": "Calorías limpiando la casa",
        "titulo_seo": "Calorías que se queman limpiando la casa: barrer, fregar, aspirar o planchar",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Suma las calorías que quemas con las tareas de casa: barrer, fregar el suelo, aspirar, limpiar el baño o los cristales, planchar o hacer las camas.",
        "palabras": ["calorias limpiar la casa", "cuantas calorias se queman limpiando", "calorias fregar el suelo", "calorias aspirar", "calorias planchar", "limpiar la casa adelgaza"],
        "intro": "Pon tu peso y los minutos que dedicas a cada tarea. Deja a 0 las que no hagas.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "b", "etiqueta": "Barrer", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "f", "etiqueta": "Fregar el suelo con fregona", "valor": 20, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "a", "etiqueta": "Pasar la aspiradora", "valor": 20, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "po", "etiqueta": "Quitar el polvo", "valor": 15, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "cr", "etiqueta": "Limpiar cristales", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "ba", "etiqueta": "Limpiar el baño o frotar el suelo de rodillas", "valor": 15, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "pl", "etiqueta": "Fregar los platos", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "pn", "etiqueta": "Planchar", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "te", "etiqueta": "Tender o doblar la ropa", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "ca", "etiqueta": "Hacer las camas o cambiar las sábanas", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
var t = [["b", 3.3, "Barrer"], ["f", 3.5, "Fregar el suelo"], ["a", 3.0, "Aspirar"], ["po", 2.5, "Quitar el polvo"], ["cr", 3.3, "Limpiar cristales"],
         ["ba", 3.5, "Limpiar el baño"], ["pl", 2.0, "Fregar los platos"], ["pn", 1.8, "Planchar"], ["te", 2.3, "Tender o doblar la ropa"], ["ca", 3.0, "Hacer las camas"]];
var kcal = 0, min = 0, top = "", topK = 0;
for (var i = 0; i < t.length; i++) {
  var m = v[t[i][0]] > 0 ? v[t[i][0]] : 0, k = t[i][1] * v.peso * m / 60;
  kcal += k; min += m;
  if (k > topK) { topK = k; top = t[i][2]; }
}
if (!(min > 0)) return "Pon los minutos de al menos una tarea.";
return [["Calorías en total (kcal)", kcal, "int"], ["Calorías por encima del reposo (kcal)", kcal - v.peso * min / 60, "int"],
        ["Tiempo total (minutos)", min, "int"], ["Calorías por hora de media (kcal)", kcal / min * 60, "int"],
        ["Intensidad media (METs)", kcal / (v.peso * min / 60), "num"], ["Tarea que más gasta", top, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada tarea tiene su intensidad en METs según el Compendio de Actividades Físicas para adultos, en su actualización de 2024: barrer, 3,3; fregar el suelo con esfuerzo moderado, 3,5; aspirar, 3,0; quitar el polvo, 2,5; limpiar cristales, 3,3; frotar de rodillas con esfuerzo moderado, 3,5; fregar los platos, 2,0; planchar, 1,8; tender o doblar la ropa, 2,3, y hacer las camas, 3,0. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = Σ METs de la tarea × peso (kg) × minutos ÷ 60</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que friega el suelo 20 minutos, aspira 20, quita el polvo 15, limpia el baño 15 y plancha 30: 81,7 + 70 + 43,8 + 61,3 + 63 = <strong>unas 320 kcal</strong> en 100 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Limpiar la casa es actividad física ligera o moderada: no sustituye al ejercicio, pero una limpieza a fondo de un par de horas gasta lo mismo que una caminata de una hora a buen ritmo. Si lo haces deprisa el gasto sube (barrer rápido llega a 3,8 METs y frotar con fuerza, a 6,5).</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman limpiando la casa?", "Una persona de 70 kg quema de 175 a 245 kcal por hora con las tareas de limpieza normales."),
            ("¿Cuántas calorías se queman fregando el suelo?", "Unas 245 kcal por hora para una persona de 70 kg con la fregona a ritmo moderado."),
            ("¿Planchar quema calorías?", "Pocas: 1,8 METs, unas 125 kcal por hora para 70 kg, poco más que estar sentado."),
        ],
        "relacionadas": ["reparto-tareas-casa", "calorias-pasear-perro", "calorias-jardineria-huerto", "calorias-diarias"],
    },
    {
        "slug": "calorias-mudanza-cargar-cajas",
        "titulo": "Calorías haciendo una mudanza",
        "titulo_seo": "Calorías que se queman en una mudanza: cargar cajas, subir escaleras y montar muebles",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Suma las calorías que quemas en una mudanza: embalar, cargar cajas y muebles, subirlos por las escaleras y montar los muebles en la casa nueva.",
        "palabras": ["calorias mudanza", "cuantas calorias se queman en una mudanza", "calorias cargar cajas", "calorias subir escaleras con peso", "calorias montar muebles", "mudanza ejercicio"],
        "intro": "Pon tu peso y los minutos que dedicas a cada tarea. Deja a 0 las que no hagas.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "em", "etiqueta": "Embalar o desembalar cajas", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "ca", "etiqueta": "Cargar y mover cajas o muebles", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "ll", "etiqueta": "Llevar cajas andando despacio en llano", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "es", "etiqueta": "Subir cajas o muebles por las escaleras", "valor": 20, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "mo", "etiqueta": "Montar muebles", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "co", "etiqueta": "Colocar cosas en armarios y estanterías", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
var t = [["em", 3.8, "Embalar o desembalar"], ["ca", 5.8, "Cargar y mover cajas o muebles"], ["ll", 4.5, "Llevar cajas en llano"],
         ["es", 9.0, "Subir cosas por las escaleras"], ["mo", 4.5, "Montar muebles"], ["co", 3.0, "Colocar cosas"]];
var kcal = 0, min = 0, top = "", topK = 0;
for (var i = 0; i < t.length; i++) {
  var m = v[t[i][0]] > 0 ? v[t[i][0]] : 0, k = t[i][1] * v.peso * m / 60;
  kcal += k; min += m;
  if (k > topK) { topK = k; top = t[i][2]; }
}
if (!(min > 0)) return "Pon los minutos de al menos una tarea.";
return [["Calorías en total (kcal)", kcal, "int"], ["Calorías por encima del reposo (kcal)", kcal - v.peso * min / 60, "int"],
        ["Tiempo total (minutos)", min, "int"], ["Calorías por hora de media (kcal)", kcal / min * 60, "int"],
        ["Intensidad media (METs)", kcal / (v.peso * min / 60), "num"], ["Tarea que más gasta", top, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada tarea tiene su intensidad en METs según el Compendio de Actividades Físicas para adultos, en su actualización de 2024 (pacompendium.com): embalar y desembalar cajas levantando cosas ligeras, 3,8; mover muebles y cargar cajas, 5,8; llevar cajas o muebles andando despacio en llano, 4,5; subir cajas o muebles por las escaleras, 9,0; colocar cosas en su sitio andando, 3,0. El compendio no tiene una actividad para montar muebles; se usa la de reparaciones de casa con esfuerzo moderado, 4,5. Los valores de subir por las escaleras y de las reparaciones son estimados en el propio compendio. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = Σ METs de la tarea × peso (kg) × minutos ÷ 60</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que embala una hora, carga cajas otra hora, sube cosas por la escalera 20 minutos, monta muebles una hora y coloca cosas media hora: 266 + 406 + 210 + 315 + 105 = <strong>unas 1.302 kcal</strong> en 3 horas y 50 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Un día de mudanza puede gastar tanto como una caminata de montaña. Subir cosas por las escaleras es lo más duro: con cajas de más de 20 kg el esfuerzo es aún mayor. Para cuidar la espalda, levanta el peso doblando las rodillas, no cargues cajas de más de 15 a 20 kg, usa una carretilla o un carro y haz pausas para beber agua.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman en una mudanza?", "Una persona de 70 kg quema unas 400 kcal por hora cargando cajas y muebles, y unas 630 subiéndolos por las escaleras."),
            ("¿Cuántas calorías se queman subiendo escaleras con peso?", "Con cajas o muebles, unos 9 METs: unas 630 kcal por hora para una persona de 70 kg."),
            ("¿Montar muebles quema calorías?", "Algo: unas 315 kcal por hora para 70 kg, como una actividad moderada."),
        ],
        "relacionadas": ["metros-cubicos-mudanza", "calorias-limpiar-casa", "calorias-entrenamiento-pesas", "calorias-diarias"],
    },
    {
        "slug": "calorias-pintar-casa",
        "titulo": "Calorías pintando la casa o haciendo bricolaje",
        "titulo_seo": "Calorías que se queman pintando paredes, lijando o haciendo bricolaje en casa",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Suma las calorías que quemas pintando paredes o la fachada, lijando, poniendo azulejos, montando pladur, clavando o haciendo carpintería en casa.",
        "palabras": ["calorias pintar paredes", "cuantas calorias se queman pintando", "calorias bricolaje", "calorias lijar", "pintar la casa quema calorias", "calorias reformas casa"],
        "intro": "Pon tu peso y los minutos que dedicas a cada tarea. Deja a 0 las que no hagas.",
        "campos": [
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "pi", "etiqueta": "Pintar paredes por dentro, empapelar o rascar pintura", "valor": 120, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "pe", "etiqueta": "Pintar la fachada o por fuera", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "li", "etiqueta": "Lijar el suelo con lijadora", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "ba", "etiqueta": "Restaurar o barnizar muebles", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "az", "etiqueta": "Poner azulejos, baldosas o suelo vinílico", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "pl", "etiqueta": "Montar pladur o placas de yeso", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "ca", "etiqueta": "Carpintería en el taller", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "si", "etiqueta": "Serrar, cepillar o taladrar madera con esfuerzo", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "cl", "etiqueta": "Clavar clavos o colgar cuadros", "valor": 0, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "fo", "etiqueta": "Fontanería o electricidad", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
if (!(v.peso > 0)) return "Pon tu peso.";
var t = [["pi", 3.3, "Pintar por dentro"], ["pe", 5.0, "Pintar por fuera"], ["li", 4.5, "Lijar el suelo"], ["ba", 3.3, "Restaurar muebles"],
         ["az", 3.8, "Poner azulejos o suelo"], ["pl", 5.0, "Montar pladur"], ["ca", 3.0, "Carpintería"], ["si", 6.0, "Serrar o taladrar madera"],
         ["cl", 3.0, "Clavar"], ["fo", 3.0, "Fontanería o electricidad"]];
var kcal = 0, min = 0, top = "", topK = 0;
for (var i = 0; i < t.length; i++) {
  var m = v[t[i][0]] > 0 ? v[t[i][0]] : 0, k = t[i][1] * v.peso * m / 60;
  kcal += k; min += m;
  if (k > topK) { topK = k; top = t[i][2]; }
}
if (!(min > 0)) return "Pon los minutos de al menos una tarea.";
return [["Calorías en total (kcal)", kcal, "int"], ["Calorías por encima del reposo (kcal)", kcal - v.peso * min / 60, "int"],
        ["Tiempo total (minutos)", min, "int"], ["Calorías por hora de media (kcal)", kcal / min * 60, "int"],
        ["Intensidad media (METs)", kcal / (v.peso * min / 60), "num"], ["Tarea que más gasta", top, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada tarea tiene su intensidad en METs según el Compendio de Actividades Físicas para adultos, en su actualización de 2024 (pacompendium.com): pintar por dentro, empapelar o rascar pintura, 3,3; pintar el exterior de la casa, 5,0; lijar suelos con lijadora, 4,5; restaurar muebles, 3,3; poner baldosas o linóleo, 3,8; colgar pladur, 5,0; carpintería general en el taller, 3,0; serrar, cepillar o taladrar madera con esfuerzo, 6,0; clavar, 3,0, y fontanería, 3,0 (para la electricidad, el compendio da 3,3). Los valores de lijar, el pladur y la fontanería son estimados en el propio compendio. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = Σ METs de la tarea × peso (kg) × minutos ÷ 60</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que pinta paredes 2 horas y dedica media hora a la fontanería: 3,3 × 70 × 2 + 3 × 70 × 0,5 = 462 + 105 = <strong>unas 567 kcal</strong> en dos horas y media.</p>
<h2>Cómo interpretarlo</h2>
<p>Pintar y hacer bricolaje es actividad física ligera o moderada: pintar una habitación grande en una tarde gasta tanto como una caminata de hora y media. Subir y bajar de la escalera muchas veces aumenta algo el gasto. Ventila bien cuando pintes o barnices, usa gafas al lijar o taladrar y no te subas al último peldaño de la escalera.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman pintando paredes?", "Una persona de 70 kg quema unas 230 kcal por hora pintando por dentro, y unas 350 pintando la fachada."),
            ("¿Hacer bricolaje cuenta como ejercicio?", "Sí: casi todas las tareas de bricolaje son actividad física ligera o moderada, de 3 a 6 METs."),
            ("¿Qué tarea de reformas gasta más?", "Serrar, cepillar o taladrar madera con esfuerzo (6 METs), unas 420 kcal por hora para 70 kg, y montar pladur (5 METs)."),
        ],
        "relacionadas": ["calorias-limpiar-casa", "calorias-mudanza-cargar-cajas", "calorias-jardineria-huerto", "calorias-diarias"],
    },
    {
        "slug": "calorias-tocar-instrumento",
        "titulo": "Calorías tocando un instrumento",
        "titulo_seo": "Calorías que se queman tocando la batería, la guitarra, el piano u otro instrumento",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas tocando la batería, la guitarra, el piano, el violín, un instrumento de viento o desfilando en una banda.",
        "palabras": ["calorias tocar la bateria", "cuantas calorias se queman tocando la bateria", "calorias tocar la guitarra", "calorias tocar el piano", "tocar un instrumento quema calorias", "calorias banda de musica"],
        "intro": "Elige el instrumento y cómo lo tocas, tu peso y los minutos de ensayo o de concierto.",
        "campos": [
            {"id": "i", "etiqueta": "Instrumento", "tipo": "opciones", "valor": "bat",
             "opciones": [("bat", "Batería, sentado"), ("batv", "Batería en un concierto en directo"), ("per", "Percusión de mano: bongos, congas, cajón"), ("gc", "Guitarra clásica o acústica, sentado"), ("gg", "Guitarra o bajo en un grupo, de pie"), ("pia", "Piano"), ("org", "Órgano o teclado"), ("vio", "Violín"), ("che", "Violonchelo"), ("cba", "Contrabajo, de pie"), ("fla", "Flauta"), ("vm", "Clarinete, saxofón u otro de viento madera"), ("tro", "Trompeta, de pie"), ("trb", "Trombón, de pie"), ("aco", "Acordeón"), ("dir", "Dirigir una orquesta"), ("ban", "Tocar desfilando en una banda a paso vivo"), ("otr", "Otro instrumento")]},
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "m", "etiqueta": "Minutos tocando", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "s", "etiqueta": "Sesiones a la semana", "valor": 3, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var met = {bat: 3.8, batv: 8.3, per: 3.0, gc: 2.0, gg: 3.0, pia: 2.3, org: 2.0, vio: 2.5, che: 2.3, cba: 2.5, fla: 2.0, vm: 1.8, tro: 2.5, trb: 3.5, aco: 1.8, dir: 2.3, ban: 5.5, otr: 2.0}[v.i];
if (!(met > 0)) return "Elige el instrumento.";
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.m > 0)) return "Pon los minutos que tocas.";
var kcal = met * v.peso * v.m / 60;
var r = [["Calorías en la sesión (kcal)", kcal, "int"], ["Calorías por encima del reposo (kcal)", kcal - v.peso * v.m / 60, "int"],
         ["Calorías por hora (kcal)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"]];
if (v.s > 0) { r.push(["Calorías a la semana (kcal)", kcal * v.s, "int"]); r.push(["Calorías al año (kcal)", kcal * v.s * 52, "int"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada instrumento tiene su intensidad en METs según el Compendio de Actividades Físicas para adultos, en su actualización de 2024 (pacompendium.com): batería sentado, 3,8; batería en un concierto en directo, 8,3; percusión de mano, 3,0; guitarra clásica sentado, 2,0; guitarra en un grupo de rock de pie, 3,0; piano, 2,3; órgano, 2,0; violín, 2,5; violonchelo, 2,3; contrabajo, 2,5; flauta, 2,0; viento madera, 1,8; trompeta, 2,5; trombón, 3,5; acordeón, 1,8; dirigir una orquesta, 2,3; banda desfilando a paso vivo, 5,5, y tocar un instrumento en general, 2,0. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = METs × peso (kg) × minutos ÷ 60</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que toca la batería sentada durante una hora: 3,8 × 70 × 1 = <strong>266 kcal</strong>. Con 3 ensayos a la semana, unas 800 kcal semanales. En un concierto en directo, la misma hora serían 581 kcal.</p>
<h2>Cómo interpretarlo</h2>
<p>La mayoría de instrumentos son actividad ligera, de 2 a 3 METs, poco más que estar de pie. La batería es la excepción: tocada con energía en directo es tan intensa como correr despacio. Lo que cuenta es la intensidad: un ensayo tranquilo gasta menos que un bolo de dos horas, y los valores del compendio de la guitarra en grupo y de la percusión de mano son estimados.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman tocando la batería?", "Una persona de 70 kg quema unas 266 kcal por hora tocando la batería sentada, y hasta unas 580 en un concierto en directo."),
            ("¿Tocar la guitarra quema calorías?", "Pocas: unas 140 kcal por hora sentado para 70 kg y unas 210 de pie en un grupo."),
            ("¿Cuántas calorías se queman tocando el piano?", "Unas 160 kcal por hora para una persona de 70 kg."),
        ],
        "relacionadas": ["frecuencia-notas-musicales", "calorias-baile-zumba", "calorias-diarias", "calorias-quemadas"],
    },
    {
        "slug": "calorias-videojuegos-activos",
        "titulo": "Calorías jugando a videojuegos activos o de realidad virtual",
        "titulo_seo": "Calorías que se queman con videojuegos de baile, realidad virtual o de movimiento",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que quemas con videojuegos de baile, de realidad virtual, de fitness o de movimiento, y comparadas con jugar sentado con el mando.",
        "palabras": ["calorias realidad virtual", "cuantas calorias se queman jugando just dance", "calorias videojuegos de baile", "calorias ring fit", "calorias beat saber", "videojuegos activos calorias"],
        "intro": "Elige el tipo de juego según cuánto te mueves, tu peso y los minutos que juegas.",
        "campos": [
            {"id": "j", "etiqueta": "Tipo de juego", "tipo": "opciones", "valor": "4.0",
             "opciones": [("1.3", "Sentado con el mando, sin moverse"), ("1.5", "Con el mando, esfuerzo ligero"), ("2.3", "Juegos tranquilos de movimiento: yoga, bolos, equilibrio"),
                          ("3.0", "De movimiento usando los brazos (tenis, boxeo suave)"), ("4.0", "De movimiento con todo el cuerpo, esfuerzo moderado"),
                          ("5.0", "Con todo el cuerpo, de moderado a intenso (realidad virtual de ritmo)"), ("7.5", "Baile o entrenamientos intensos (exergames)"),
                          ("9.8", "Fitness en realidad virtual a intensidad alta")]},
            {"id": "peso", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "m", "etiqueta": "Minutos jugando", "valor": 30, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "s", "etiqueta": "Sesiones a la semana", "valor": 4, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var met = Number(v.j);
if (!(met > 0)) return "Elige el tipo de juego.";
if (!(v.peso > 0)) return "Pon tu peso.";
if (!(v.m > 0)) return "Pon los minutos que juegas.";
var kcal = met * v.peso * v.m / 60, sentado = 1.3 * v.peso * v.m / 60;
var r = [["Calorías en la sesión (kcal)", kcal, "int"], ["Calorías más que jugando sentado (kcal)", kcal - sentado, "int"],
         ["Calorías por hora (kcal)", met * v.peso, "int"], ["Intensidad (METs)", met, "num"],
         ["Nivel de actividad", met < 3 ? "Ligera" : (met < 6 ? "Moderada" : "Intensa"), "texto"]];
if (v.s > 0) { r.push(["Calorías a la semana (kcal)", kcal * v.s, "int"]); r.push(["Minutos de actividad moderada o intensa a la semana", met >= 3 ? v.m * v.s : 0, "int"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El Compendio de Actividades Físicas para adultos, en su actualización de 2024 (pacompendium.com), tiene un apartado propio para los videojuegos: sentado con el mando sin moverse, 1,3 METs; con el mando y esfuerzo ligero, 1,5; juegos de movimiento suaves como yoga o bolos, 2,3; de movimiento con los brazos, 3,0; con todo el cuerpo y esfuerzo moderado, 4,0; de moderado a intenso, 5,0; baile, entrenamientos y exergames intensos, 7,5, y fitness en realidad virtual a intensidad alta, 9,8. Un MET es el gasto en reposo, más o menos 1 kcal por kilo de peso y hora.</p>
<code class="formula">kcal = METs × peso (kg) × minutos ÷ 60</code>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que juega 30 minutos a un juego de movimiento con todo el cuerpo a esfuerzo moderado: 4 × 70 × 0,5 = <strong>140 kcal</strong>, 94,5 kcal más que si jugara sentada con el mando. Con 4 sesiones a la semana son 560 kcal y 120 minutos de actividad moderada.</p>
<h2>Cómo interpretarlo</h2>
<p>Los juegos de baile y de fitness en realidad virtual pueden ser ejercicio de verdad: a partir de 3 METs cuentan para los 150 a 300 minutos semanales de actividad moderada que recomienda la Organización Mundial de la Salud. Elige el tipo según cómo juegues tú: el mismo juego gasta mucho más si saltas y te agachas que si solo mueves las manos. Deja espacio libre a tu alrededor y bebe agua en las sesiones largas.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman jugando a un juego de baile?", "Bailando con intensidad, unos 7,5 METs: unas 525 kcal por hora para una persona de 70 kg."),
            ("¿La realidad virtual quema calorías?", "Sí: los juegos de ritmo y de fitness en realidad virtual van de 5 a casi 10 METs, de 350 a 690 kcal por hora para 70 kg."),
            ("¿Jugar a la consola sentado quema calorías?", "Muy pocas: 1,3 METs, unas 90 kcal por hora para 70 kg, casi lo mismo que estar en reposo."),
        ],
        "relacionadas": ["calorias-baile-zumba", "calorias-crossfit-hiit", "calorias-diarias", "calorias-quemadas"],
    },
    {
        "slug": "porcentaje-tiro-real-baloncesto",
        "titulo": "Calculadora de porcentaje de tiro real (TS%) y efectivo (eFG%)",
        "titulo_seo": "Porcentaje de tiro real (TS%) y tiro efectivo (eFG%) en baloncesto",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el porcentaje de tiro real (TS%), el de tiro de campo efectivo (eFG%) y los puntos por tiro de un jugador o un equipo de baloncesto.",
        "palabras": ["porcentaje de tiro real", "true shooting baloncesto", "ts% formula", "efg% baloncesto", "tiro de campo efectivo", "eficiencia de tiro baloncesto"],
        "intro": "Pon los puntos, los tiros de campo (de 2 y de 3 juntos) intentados y anotados, los triples anotados y los tiros libres intentados de un partido o de toda la temporada.",
        "campos": [
            {"id": "pts", "etiqueta": "Puntos", "valor": 25, "paso": 1, "min": 0},
            {"id": "tci", "etiqueta": "Tiros de campo intentados (de 2 y de 3)", "valor": 18, "paso": 1, "min": 0},
            {"id": "tca", "etiqueta": "Tiros de campo anotados (de 2 y de 3)", "valor": 9, "paso": 1, "min": 0},
            {"id": "t3", "etiqueta": "Triples anotados", "valor": 3, "paso": 1, "min": 0},
            {"id": "tli", "etiqueta": "Tiros libres intentados", "valor": 6, "paso": 1, "min": 0},
        ],
        "calculo": r"""
if (!(v.pts >= 0)) return "Pon los puntos.";
if (!(v.tci >= 0) || !(v.tli >= 0)) return "Pon los tiros intentados.";
if (v.tca > v.tci) return "Los tiros de campo anotados no pueden ser más que los intentados.";
if (v.t3 > v.tca) return "Los triples anotados no pueden ser más que los tiros de campo anotados.";
var pos = v.tci + 0.44 * v.tli;
if (!(pos > 0)) return "Pon al menos un tiro intentado.";
var r = [["Porcentaje de tiro real (TS%)", v.pts / (2 * pos) * 100, "pct"]];
if (v.tci > 0) { r.push(["Tiro de campo efectivo (eFG%)", (v.tca + 0.5 * v.t3) / v.tci * 100, "pct"]); r.push(["Porcentaje de tiros de campo (TC%)", v.tca / v.tci * 100, "pct"]); }
r.push(["Intentos de tiro equivalentes", pos, "num"], ["Puntos por intento de tiro", v.pts / pos, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El porcentaje de tiros de campo normal trata igual un triple que una canasta de 2 y no cuenta los tiros libres. Las dos medidas avanzadas más usadas lo corrigen:</p>
<code class="formula">TS% = puntos ÷ (2 × (tiros de campo intentados + 0,44 × tiros libres intentados))<br>eFG% = (tiros de campo anotados + 0,5 × triples anotados) ÷ tiros de campo intentados</code>
<p>El <strong>TS%</strong> (true shooting, tiro real) mide cuántos puntos saca un jugador de cada tiro, incluidos los libres. El 0,44 es el factor que usan las estadísticas avanzadas para convertir los tiros libres en «posesiones de tiro»: no todas las series de tiros libres son de dos (hay de uno tras canasta y falta, y de tres en un triple). El <strong>eFG%</strong> (tiro de campo efectivo) da a cada triple anotado un 50 % más de valor, porque vale 3 puntos y no 2.</p>
<h2>Ejemplo</h2>
<p>Un jugador mete 25 puntos con 9 de 18 en tiros de campo (3 triples) y 6 tiros libres intentados. Su TS% es 25 ÷ (2 × (18 + 0,44 × 6)) = 25 ÷ 41,28 = <strong>60,6 %</strong>, y su eFG% es (9 + 0,5 × 3) ÷ 18 = 58,3 %, aunque su porcentaje de tiros de campo es solo del 50 %.</p>
<h2>Cómo interpretarlo</h2>
<p>En el baloncesto profesional actual, un TS% alrededor del 57-58 % es la media de la liga y por encima del 60 % es muy eficiente. Con pocos tiros (un solo partido) el porcentaje varía mucho; es más fiable con los datos de muchos partidos.</p>
""",
        "faq": [
            ("¿Qué es el porcentaje de tiro real (TS%)?", "Los puntos que consigue un jugador por cada tiro, contando triples y tiros libres. Se calcula como puntos ÷ (2 × (tiros de campo + 0,44 × tiros libres intentados))."),
            ("¿Qué diferencia hay entre TS% y eFG%?", "El eFG% da más valor a los triples pero no cuenta los tiros libres. El TS% cuenta también los tiros libres, así que es la medida más completa de eficiencia de tiro."),
            ("¿Por qué se usa 0,44 en el TS%?", "Porque es una estimación de cuántas posesiones gasta cada tiro libre: no todas las faltas dan dos tiros libres."),
        ],
        "relacionadas": ["calorias-futbol-baloncesto", "clasificacion-liga-puntos", "puntuacion-elo", "velocidad-saque-radar"],
    },
    {
        "slug": "expectativa-pitagorica-victorias",
        "titulo": "Calculadora de victorias esperadas (expectativa pitagórica)",
        "titulo_seo": "Expectativa pitagórica: victorias esperadas por puntos a favor y en contra",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuántas victorias debería tener un equipo según los puntos, carreras o goles a favor y en contra, y si ha tenido más o menos suerte de la esperada.",
        "palabras": ["expectativa pitagorica", "pythagorean expectation", "victorias esperadas", "formula pitagorica beisbol", "puntos a favor y en contra victorias", "suerte equipo estadistica"],
        "intro": "Elige el deporte, pon los puntos (o carreras o goles) a favor y en contra y los partidos jugados. Si pones también las victorias reales, sale la diferencia con las esperadas.",
        "campos": [
            {"id": "dep", "etiqueta": "Deporte", "tipo": "opciones", "valor": "bei",
             "opciones": [("bei", "Béisbol (exponente 1,83)"), ("bal", "Baloncesto (exponente 14)"), ("ame", "Fútbol americano (exponente 2,37)"), ("hoc", "Hockey sobre hielo (exponente 2)"), ("otro", "Otro (pon el exponente)")]},
            {"id": "x", "etiqueta": "Exponente", "valor": 2, "paso": "any", "min": 0,
             "segun": {"dep": {"bei": None, "bal": None, "ame": None, "hoc": None}}},
            {"id": "pf", "etiqueta": "Puntos, carreras o goles a favor", "valor": 800, "paso": "any", "min": 0},
            {"id": "pc", "etiqueta": "Puntos, carreras o goles en contra", "valor": 700, "paso": "any", "min": 0},
            {"id": "pj", "etiqueta": "Partidos jugados", "valor": 162, "paso": 1, "min": 0},
            {"id": "vr", "etiqueta": "Victorias reales (opcional)", "valor": 95, "paso": 1, "min": 0},
        ],
        "calculo": r"""
var x = {bei: 1.83, bal: 14, ame: 2.37, hoc: 2}[v.dep];
if (v.dep === "otro") x = v.x;
if (!(x > 0)) return "Pon el exponente (mayor que cero).";
if (!(v.pf > 0) || !(v.pc > 0)) return "Pon los puntos a favor y en contra.";
var p = 1 / (1 + Math.pow(v.pc / v.pf, x));
var r = [["Porcentaje de victorias esperado", p * 100, "pct"]];
if (v.pj > 0) {
  r.push(["Victorias esperadas", p * v.pj, "num"], ["Derrotas esperadas", (1 - p) * v.pj, "num"]);
  if (v.vr >= 0 && isFinite(v.vr) && v.vr <= v.pj) { r.push(["Porcentaje de victorias real", v.vr / v.pj * 100, "pct"]); r.push(["Victorias de más (+) o de menos (−) que las esperadas", v.vr - p * v.pj, "num"]); }
}
r.push(["Diferencia de puntos por partido", v.pj > 0 ? (v.pf - v.pc) / v.pj : v.pf - v.pc, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La expectativa pitagórica la ideó Bill James para el béisbol: un equipo debería ganar una proporción de partidos que depende de lo que anota y de lo que recibe. Se llama así porque la fórmula original, con exponente 2, recuerda al teorema de Pitágoras:</p>
<code class="formula">% de victorias esperado = PF^x ÷ (PF^x + PC^x)</code>
<p>PF son los puntos (o carreras, o goles) a favor, PC los puntos en contra y x un exponente que se ajusta para cada deporte con los datos históricos. Se usan los valores más habituales en los análisis estadísticos: 1,83 en béisbol, 14 en baloncesto (el de Daryl Morey es 13,91), 2,37 en fútbol americano y 2 en hockey sobre hielo. Para otros deportes puedes poner el tuyo.</p>
<h2>Ejemplo</h2>
<p>Un equipo de béisbol que anota 800 carreras y recibe 700 en 162 partidos: 800^1,83 ÷ (800^1,83 + 700^1,83) = 56,1 %, es decir, <strong>unas 91 victorias esperadas</strong>. Si en realidad ganó 95, tiene unas 4 victorias más de las esperadas.</p>
<h2>Cómo interpretarlo</h2>
<p>Un equipo que gana bastantes más partidos de los esperados suele haber ganado muchos partidos ajustados, algo que depende en buena parte de la suerte y que no suele repetirse: al año siguiente tiende a acercarse a lo esperado. En deportes con muchos empates, como el fútbol, la fórmula funciona peor, porque no tiene en cuenta los empates.</p>
""",
        "faq": [
            ("¿Qué es la expectativa pitagórica?", "Una fórmula que estima el porcentaje de victorias de un equipo a partir de los puntos que anota y recibe: PF^x ÷ (PF^x + PC^x)."),
            ("¿Qué exponente se usa en baloncesto?", "Alrededor de 14, mucho mayor que en béisbol, porque en baloncesto hay muchos puntos y una pequeña diferencia de puntos pesa mucho en el resultado."),
            ("¿Para qué sirve?", "Para saber si un equipo es tan bueno como dice su clasificación o si ha tenido suerte en los partidos ajustados, y predecir mejor cómo le irá el resto de la temporada."),
        ],
        "relacionadas": ["clasificacion-liga-puntos", "puntuacion-elo", "porcentaje-tiro-real-baloncesto", "calorias-futbol-baloncesto"],
    },
    {
        "slug": "ritmo-necesario-remontar-carrera",
        "titulo": "¿A qué ritmo tengo que ir para alcanzar a otro corredor?",
        "titulo_seo": "Ritmo necesario para alcanzar a un corredor antes de la meta",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula a qué ritmo por kilómetro tienes que correr para alcanzar a otro corredor antes de la meta según la ventaja que te lleva y su ritmo.",
        "palabras": ["ritmo para alcanzar a otro corredor", "remontar en carrera", "cuanto tengo que acelerar para alcanzarle", "ventaja en metros carrera", "alcanzar corredor antes de meta", "calculadora persecución carrera"],
        "intro": "Pon cuántos kilómetros le quedan al corredor que va delante hasta la meta, su ritmo y la ventaja que te lleva, en metros o en segundos. Se calcula el ritmo al que tienes que ir para llegar a la vez.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia que le queda al de delante hasta la meta", "valor": 3, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "m", "etiqueta": "Su ritmo: minutos por km", "valor": 5, "paso": 1, "min": 0},
            {"id": "s", "etiqueta": "Su ritmo: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59},
            {"id": "tv", "etiqueta": "La ventaja que te lleva está en", "tipo": "opciones", "valor": "m",
             "opciones": [("m", "Metros"), ("s", "Segundos")]},
            {"id": "ve", "etiqueta": "Ventaja", "valor": 200, "paso": "any", "min": 0,
             "segun": {"tv": {"m": "Ventaja en metros", "s": "Ventaja en segundos"}}},
            {"id": "mi", "etiqueta": "Tu ritmo actual: minutos por km (opcional)", "valor": 5, "paso": 1, "min": 0},
            {"id": "si", "etiqueta": "Tu ritmo actual: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59},
        ],
        "calculo": r"""
var rr = v.m * 60 + (v.s || 0);
if (!(v.d > 0)) return "Pon la distancia que le queda al otro corredor.";
if (!(rr > 0)) return "Pon el ritmo del otro corredor.";
if (!(v.ve >= 0)) return "Pon la ventaja que te lleva.";
var gap = v.tv === "s" ? v.ve / rr : v.ve / 1000;
var t = v.d * rr, dTu = v.d + gap, ritmo = t / dTu;
function mmss(x) { x = Math.round(x); var m = Math.floor(x / 60), s = x % 60; return m + ":" + (s < 10 ? "0" : "") + s; }
var r = [["Ritmo que necesitas (min/km)", mmss(ritmo), "texto"], ["Velocidad que necesitas (km/h)", 3600 / ritmo, "num"],
         ["Tiempo que le queda al otro", mmss(t), "texto"], ["Distancia que tienes que recorrer (km)", dTu, "num"],
         ["Ventaja en metros", gap * 1000, "num"], ["Ventaja en segundos", gap * rr, "num"],
         ["Tienes que ir más rápido que él (segundos por km)", rr - ritmo, "num"]];
var ri = (v.mi || 0) * 60 + (v.si || 0);
if (ri > 0) {
  if (ri <= ritmo) r.push(["Con tu ritmo actual", "Le alcanzas antes de la meta", "texto"]);
  else { var dif = dTu * ri - t; r.push(["Con tu ritmo actual", "No le alcanzas: llegas unos " + Math.round(dif) + " s detrás", "texto"]); }
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para alcanzar al corredor de delante justo en la meta tienes que recorrer su distancia más la ventaja que te lleva en el mismo tiempo que él tarda en llegar:</p>
<code class="formula">tiempo que le queda = km que le quedan × su ritmo<br>tu ritmo = tiempo que le queda ÷ (km que le quedan + ventaja en km)</code>
<p>Si la ventaja está en segundos (por ejemplo, la que te canta alguien en el recorrido), se pasa a metros con su ritmo: a 5:00 min/km, 30 segundos son 100 metros. Se supone que el de delante mantiene su ritmo hasta la meta.</p>
<h2>Ejemplo</h2>
<p>El de delante va a 5:00 min/km, le quedan 3 km y te lleva 200 m. Llegará en 15:00. Tú tienes que recorrer 3,2 km en 15:00, así que necesitas ir a 900 ÷ 3,2 = 281 segundos por km, es decir, a <strong>4:41 min/km</strong>, 19 segundos por kilómetro más rápido que él.</p>
<h2>Cómo interpretarlo</h2>
<p>Recuperar distancia cuesta mucho: 200 metros en los últimos 3 km piden casi 20 segundos por kilómetro más. Si el ritmo necesario es más rápido que tu ritmo de 5 km, probablemente no le alcances salvo que él se venga abajo.</p>
""",
        "faq": [
            ("¿Cuánto tengo que acelerar para recuperar 100 metros en 1 km?", "Si el otro va a 5:00 min/km, tienes que hacer 1,1 km en 5:00: un ritmo de 4:33 min/km, 27 segundos por kilómetro más rápido."),
            ("¿Cómo paso la ventaja de segundos a metros?", "Divide los segundos entre el ritmo del corredor en segundos por km y multiplica por 1.000. A 5:00 min/km (300 s), 30 segundos son 100 metros."),
        ],
        "relacionadas": ["ritmo-carrera", "velocidad-a-ritmo", "ritmo-10k-objetivo", "ritmo-series-entrenamiento"],
    },
    {
        "slug": "porcentaje-paradas-portero",
        "titulo": "Calculadora de porcentaje de paradas de un portero",
        "titulo_seo": "Porcentaje de paradas, goles encajados por partido y minutos por gol de un portero",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el porcentaje de paradas de un portero de fútbol, balonmano o hockey, los goles que encaja por partido y cada cuántos minutos le marcan.",
        "palabras": ["porcentaje de paradas portero", "como se calcula el porcentaje de paradas", "goles encajados por partido", "estadisticas portero", "media goles encajados", "zamora calculo"],
        "intro": "Pon los tiros a puerta que ha recibido el portero (los que iban entre los tres palos, parados o gol), los goles encajados y los partidos. Con los minutos jugados se calcula también cada cuántos minutos le marcan.",
        "campos": [
            {"id": "t", "etiqueta": "Tiros a puerta recibidos", "valor": 120, "paso": 1, "min": 0},
            {"id": "g", "etiqueta": "Goles encajados", "valor": 30, "paso": 1, "min": 0},
            {"id": "pj", "etiqueta": "Partidos jugados", "valor": 25, "paso": 1, "min": 0},
            {"id": "min", "etiqueta": "Minutos jugados (opcional)", "valor": 2250, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "dur", "etiqueta": "Duración de un partido", "valor": 90, "paso": "any", "min": 0, "unidad": "min",
             "ayuda": "90 en fútbol, 60 en balonmano y hockey hielo, 40 en fútbol sala."},
        ],
        "calculo": r"""
if (!(v.t > 0)) return "Pon los tiros a puerta recibidos.";
if (!(v.g >= 0)) return "Pon los goles encajados.";
if (v.g > v.t) return "Los goles no pueden ser más que los tiros a puerta.";
var p = v.t - v.g;
var r = [["Porcentaje de paradas", p / v.t * 100, "pct"], ["Paradas", p, "int"]];
if (v.g > 0) r.push(["Tiros necesarios para marcarle un gol", v.t / v.g, "num"]);
if (v.pj > 0) r.push(["Goles encajados por partido", v.g / v.pj, "num"], ["Paradas por partido", p / v.pj, "num"]);
if (v.min > 0) { if (v.g > 0) r.push(["Minutos por gol encajado", v.min / v.g, "num"]); if (v.dur > 0) r.push(["Goles encajados por partido completo (según minutos)", v.g * v.dur / v.min, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una parada es un tiro a puerta que no acaba en gol. Por eso las paradas son los tiros a puerta recibidos menos los goles:</p>
<code class="formula">% de paradas = (tiros a puerta − goles) ÷ tiros a puerta × 100<br>Goles por partido = goles ÷ partidos<br>Goles por partido completo = goles × duración de un partido ÷ minutos jugados</code>
<p>El promedio por minutos es más justo que el de partidos cuando el portero ha jugado partidos incompletos. El trofeo Zamora de LaLiga, en cambio, usa los goles por partido, contando solo a los porteros que han jugado un mínimo de partidos de al menos 60 minutos.</p>
<h2>Ejemplo</h2>
<p>Un portero que ha recibido 120 tiros a puerta y ha encajado 30 goles en 25 partidos (2.250 minutos) ha hecho 90 paradas: un <strong>75 % de paradas</strong>, 1,2 goles por partido y un gol encajado cada 75 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>En las grandes ligas de fútbol, un porcentaje de paradas por encima del 70 % es bueno y por encima del 75 % muy bueno. En balonmano los porcentajes son mucho más bajos: un 35 % ya es un buen dato. Los goles encajados dependen también de la defensa del equipo, así que el porcentaje de paradas mide mejor el trabajo del portero.</p>
""",
        "faq": [
            ("¿Cómo se calcula el porcentaje de paradas?", "Se restan los goles a los tiros a puerta recibidos para tener las paradas y se dividen entre los tiros a puerta. Con 120 tiros y 30 goles: 90 ÷ 120 = 75 %."),
            ("¿Cuenta un tiro fuera como parada?", "No. Solo cuentan los tiros a puerta, los que irían dentro de la portería si el portero no los parase."),
            ("¿Qué es un buen porcentaje de paradas?", "En fútbol profesional, más de un 70 %. En balonmano, alrededor de un 30-35 % ya es bueno, porque los tiros son desde muy cerca."),
        ],
        "relacionadas": ["clasificacion-liga-puntos", "expectativa-pitagorica-victorias", "porcentaje-tiro-real-baloncesto", "calorias-futbol-baloncesto"],
    },
    {
        "slug": "promedio-bateo-beisbol",
        "titulo": "Calculadora de promedio de bateo, OBP, slugging y OPS",
        "titulo_seo": "Promedio de bateo (AVG), porcentaje de embasado (OBP), slugging (SLG) y OPS",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el promedio de bateo (AVG), el porcentaje de embasado (OBP), el slugging (SLG) y el OPS de un bateador de béisbol o sóftbol.",
        "palabras": ["promedio de bateo", "como se calcula el promedio de bateo", "ops beisbol", "obp beisbol", "slugging calculo", "porcentaje de embasado"],
        "intro": "Pon las estadísticas del bateador: turnos al bate (sin contar bases por bolas, golpeados ni elevados de sacrificio), hits y cuántos de ellos fueron dobles, triples y jonrones, bases por bolas, golpeados por lanzamiento y elevados de sacrificio.",
        "campos": [
            {"id": "ab", "etiqueta": "Turnos al bate (VB)", "valor": 500, "paso": 1, "min": 0},
            {"id": "h", "etiqueta": "Hits (H)", "valor": 150, "paso": 1, "min": 0},
            {"id": "d2", "etiqueta": "Dobles (2B)", "valor": 30, "paso": 1, "min": 0},
            {"id": "d3", "etiqueta": "Triples (3B)", "valor": 3, "paso": 1, "min": 0},
            {"id": "hr", "etiqueta": "Jonrones (HR)", "valor": 25, "paso": 1, "min": 0},
            {"id": "bb", "etiqueta": "Bases por bolas (BB)", "valor": 60, "paso": 1, "min": 0},
            {"id": "hbp", "etiqueta": "Golpeado por lanzamiento (GP)", "valor": 5, "paso": 1, "min": 0},
            {"id": "sf", "etiqueta": "Elevados de sacrificio (SF)", "valor": 5, "paso": 1, "min": 0},
        ],
        "calculo": r"""
if (!(v.ab > 0)) return "Pon los turnos al bate.";
var h = v.h || 0, d2 = v.d2 || 0, d3 = v.d3 || 0, hr = v.hr || 0, bb = v.bb || 0, hbp = v.hbp || 0, sf = v.sf || 0;
if (h > v.ab) return "Los hits no pueden ser más que los turnos al bate.";
var s = h - d2 - d3 - hr;
if (s < 0) return "Los dobles, triples y jonrones no pueden sumar más que los hits.";
var tb = s + 2 * d2 + 3 * d3 + 4 * hr, avg = h / v.ab, slg = tb / v.ab, obp = (h + bb + hbp) / (v.ab + bb + hbp + sf);
function f(x) { var t = x.toFixed(3); return t.charAt(0) === "0" ? t.slice(1) : t; }
return [["Promedio de bateo (AVG)", f(avg), "texto"], ["Porcentaje de embasado (OBP)", f(obp), "texto"], ["Slugging (SLG)", f(slg), "texto"], ["OPS (OBP + SLG)", f(obp + slg), "texto"],
        ["Bases totales", tb, "int"], ["Sencillos", s, "int"], ["Poder aislado (ISO = SLG − AVG)", f(slg - avg), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">AVG = hits ÷ turnos al bate<br>OBP = (hits + bases por bolas + golpeados) ÷ (turnos al bate + bases por bolas + golpeados + elevados de sacrificio)<br>SLG = bases totales ÷ turnos al bate<br>OPS = OBP + SLG</code>
<p>Las <strong>bases totales</strong> cuentan cada hit por las bases que gana el bateador: 1 por sencillo, 2 por doble, 3 por triple y 4 por jonrón. El slugging mide la potencia y el OBP la capacidad de llegar a base de cualquier forma. El OPS junta las dos cosas en un solo número. Por costumbre, estos promedios se escriben con tres decimales y sin el cero delante (.300).</p>
<h2>Ejemplo</h2>
<p>Un bateador con 150 hits en 500 turnos (30 dobles, 3 triples y 25 jonrones), 60 bases por bolas, 5 golpeados y 5 elevados de sacrificio tiene un promedio de <strong>.300</strong>. Sus bases totales son 92 + 60 + 9 + 100 = 261, así que su slugging es .522. Su OBP es 215 ÷ 570 = .377 y su OPS, <strong>.899</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>En las Grandes Ligas, un promedio de .300 se considera excelente y uno por debajo de .230 flojo. Un OPS por encima de .900 es de un bateador de élite, alrededor de .730 es la media habitual y por debajo de .650 es bajo. El OBP suele valorarse más que el promedio, porque las bases por bolas también evitan outs.</p>
""",
        "faq": [
            ("¿Cómo se calcula el promedio de bateo?", "Dividiendo los hits entre los turnos al bate. Con 150 hits en 500 turnos, el promedio es 150 ÷ 500 = .300."),
            ("¿Las bases por bolas cuentan como turno al bate?", "No. Las bases por bolas, los golpeados, los toques y elevados de sacrificio y las interferencias no cuentan como turno al bate, así que no bajan el promedio."),
            ("¿Qué es el OPS?", "La suma del porcentaje de embasado (OBP) y el slugging (SLG). Resume en un número lo bien que se embasa un bateador y la potencia de sus hits."),
        ],
        "relacionadas": ["efectividad-pitcher-era", "expectativa-pitagorica-victorias", "porcentaje-tiro-real-baloncesto", "clasificacion-liga-puntos"],
    },
    {
        "slug": "efectividad-pitcher-era",
        "titulo": "Calculadora de efectividad (ERA) y WHIP de un lanzador",
        "titulo_seo": "Efectividad (ERA), WHIP y ponches por 9 entradas de un pitcher de béisbol",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la efectividad (ERA), el WHIP, los ponches y bases por bolas por 9 entradas de un lanzador de béisbol a partir de sus estadísticas.",
        "palabras": ["efectividad pitcher", "como se calcula la efectividad en beisbol", "era beisbol calculo", "whip beisbol", "ponches por 9 entradas", "estadisticas lanzador"],
        "intro": "Pon las entradas lanzadas (las completas y los outs de la última entrada incompleta: en las estadísticas, 180.1 son 180 entradas y 1 out), las carreras limpias, los hits, las bases por bolas y los ponches.",
        "campos": [
            {"id": "ip", "etiqueta": "Entradas completas lanzadas", "valor": 180, "paso": 1, "min": 0},
            {"id": "o", "etiqueta": "Outs de la entrada incompleta", "tipo": "opciones", "valor": "0",
             "opciones": [("0", "Ninguno (.0)"), ("1", "1 out (.1)"), ("2", "2 outs (.2)")]},
            {"id": "er", "etiqueta": "Carreras limpias permitidas", "valor": 60, "paso": 1, "min": 0},
            {"id": "h", "etiqueta": "Hits permitidos", "valor": 160, "paso": 1, "min": 0},
            {"id": "bb", "etiqueta": "Bases por bolas", "valor": 50, "paso": 1, "min": 0},
            {"id": "k", "etiqueta": "Ponches", "valor": 190, "paso": 1, "min": 0},
        ],
        "calculo": r"""
var ip = (v.ip || 0) + (parseInt(v.o, 10) || 0) / 3;
if (!(ip > 0)) return "Pon las entradas lanzadas.";
var er = v.er || 0, h = v.h || 0, bb = v.bb || 0, k = v.k || 0;
var r = [["Efectividad (ERA)", 9 * er / ip, "num"], ["WHIP (embasados por entrada)", (h + bb) / ip, "num"],
         ["Ponches por 9 entradas (K/9)", 9 * k / ip, "num"], ["Bases por bolas por 9 entradas (BB/9)", 9 * bb / ip, "num"], ["Hits por 9 entradas (H/9)", 9 * h / ip, "num"]];
if (bb > 0) r.push(["Ponches por cada base por bolas (K/BB)", k / bb, "num"]);
r.push(["Entradas en decimal", ip, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">ERA = 9 × carreras limpias ÷ entradas lanzadas<br>WHIP = (hits + bases por bolas) ÷ entradas lanzadas<br>K/9 = 9 × ponches ÷ entradas lanzadas</code>
<p>La <strong>efectividad</strong> (ERA) son las carreras limpias que permite el lanzador cada 9 entradas, un partido completo. Las carreras limpias no incluyen las que llegan por errores de la defensa. El <strong>WHIP</strong> cuenta cuántos bateadores deja embasarse por hits o bases por bolas en cada entrada.</p>
<p>Ojo con las entradas: en las estadísticas, «180.1» no es 180,1 sino 180 entradas y 1 out, es decir, 180 y un tercio. Por eso la calculadora pide los outs aparte y los convierte en tercios.</p>
<h2>Ejemplo</h2>
<p>Un lanzador con 180 entradas, 60 carreras limpias, 160 hits, 50 bases por bolas y 190 ponches tiene una efectividad de 9 × 60 ÷ 180 = <strong>3,00</strong>, un WHIP de 210 ÷ 180 = 1,17 y 9,5 ponches por cada 9 entradas.</p>
<h2>Cómo interpretarlo</h2>
<p>En las Grandes Ligas, una efectividad por debajo de 3,00 es excelente y alrededor de 4,00 es la media habitual. Un WHIP por debajo de 1,10 es de élite y por encima de 1,40 es flojo. Con pocas entradas (un relevista o el inicio de la temporada) los números cambian mucho de un partido a otro.</p>
""",
        "faq": [
            ("¿Cómo se calcula la efectividad de un pitcher?", "Multiplicando las carreras limpias por 9 y dividiendo entre las entradas lanzadas. Con 60 carreras limpias en 180 entradas, la efectividad es 3,00."),
            ("¿Qué significa 6.2 entradas lanzadas?", "6 entradas completas y 2 outs, es decir, 6 entradas y dos tercios (6,67 en decimal), no 6,2."),
            ("¿Qué es el WHIP?", "Los hits más las bases por bolas que permite un lanzador por cada entrada. Cuanto más bajo, menos corredores deja llegar a base."),
        ],
        "relacionadas": ["promedio-bateo-beisbol", "expectativa-pitagorica-victorias", "velocidad-saque-radar", "clasificacion-liga-puntos"],
    },
    {
        "slug": "porcentaje-saque-voleibol",
        "titulo": "Estadísticas de un jugador de voleibol: saque, recepción y ataque",
        "titulo_seo": "Porcentaje de saque, recepción positiva y eficacia en ataque en voleibol",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el porcentaje de saques dentro, aces, recepción positiva y la eficacia en ataque de un jugador de voleibol con sus acciones de un partido.",
        "palabras": ["estadisticas voleibol", "porcentaje de saque voleibol", "eficacia ataque voleibol", "recepcion positiva voleibol", "hitting percentage voleibol", "como calcular estadisticas de voleibol"],
        "intro": "Apunta las acciones de un partido o de la temporada: saques, recepciones y ataques, con los puntos directos y los errores de cada uno. Deja a cero lo que no hayas contado.",
        "campos": [
            {"id": "s", "etiqueta": "Saques totales", "valor": 20, "paso": 1, "min": 0},
            {"id": "sa", "etiqueta": "Aces (puntos directos de saque)", "valor": 3, "paso": 1, "min": 0},
            {"id": "se", "etiqueta": "Errores de saque", "valor": 2, "paso": 1, "min": 0},
            {"id": "r", "etiqueta": "Recepciones totales", "valor": 25, "paso": 1, "min": 0},
            {"id": "rp", "etiqueta": "Recepciones positivas (buenas o perfectas)", "valor": 15, "paso": 1, "min": 0},
            {"id": "re", "etiqueta": "Errores de recepción", "valor": 2, "paso": 1, "min": 0},
            {"id": "a", "etiqueta": "Ataques totales", "valor": 30, "paso": 1, "min": 0},
            {"id": "ap", "etiqueta": "Puntos de ataque", "valor": 14, "paso": 1, "min": 0},
            {"id": "ae", "etiqueta": "Errores de ataque (fuera, red o bloqueados)", "valor": 4, "paso": 1, "min": 0},
        ],
        "calculo": r"""
if (!(v.s > 0) && !(v.r > 0) && !(v.a > 0)) return "Pon los saques, las recepciones o los ataques del jugador.";
if (v.sa + v.se > v.s || v.rp + v.re > v.r || v.ap + v.ae > v.a) return "Los puntos y los errores no pueden sumar más que las acciones totales.";
var r = [];
if (v.a > 0) r.push(["Eficacia en ataque", (v.ap - v.ae) / v.a * 100, "pct"], ["Porcentaje de puntos en ataque", v.ap / v.a * 100, "pct"]);
if (v.s > 0) r.push(["Saques dentro", (v.s - v.se) / v.s * 100, "pct"], ["Porcentaje de aces", v.sa / v.s * 100, "pct"], ["Errores de saque", v.se / v.s * 100, "pct"]);
if (v.r > 0) r.push(["Recepción positiva", v.rp / v.r * 100, "pct"], ["Errores de recepción", v.re / v.r * 100, "pct"]);
r.push(["Puntos directos (aces + ataque)", (v.s > 0 ? v.sa : 0) + (v.a > 0 ? v.ap : 0), "int"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La estadística más usada en voleibol es la <strong>eficacia en ataque</strong> (en inglés, <em>hitting percentage</em>), que resta los errores a los puntos para premiar al atacante que no regala puntos:</p>
<code class="formula">Eficacia en ataque = (puntos − errores) ÷ ataques totales × 100<br>Saques dentro = (saques − errores) ÷ saques × 100<br>Recepción positiva = recepciones buenas o perfectas ÷ recepciones × 100</code>
<p>Los ataques bloqueados por el rival cuentan como errores del atacante. Las acciones que siguen en juego (un ataque defendido) no suman ni restan, pero sí cuentan en el total.</p>
<h2>Ejemplo</h2>
<p>Un jugador con 14 puntos y 4 errores en 30 ataques tiene una eficacia de (14 − 4) ÷ 30 = <strong>33,3 %</strong>. Con 20 saques, 3 aces y 2 errores, mete dentro el 90 % y hace ace en el 15 %.</p>
<h2>Cómo interpretarlo</h2>
<p>De forma orientativa, una eficacia en ataque por encima del 30 % es muy buena en categorías altas y por debajo del 10 % es floja. En saque se busca un equilibrio: sacar fuerte da más aces, pero también más errores. Compara siempre al jugador con su puesto: un central suele tener más eficacia que un receptor.</p>
""",
        "faq": [
            ("¿Qué es una buena eficacia en ataque en voleibol?", "Como orientación, más del 30 % es muy buena, entre el 20 y el 30 % es buena y por debajo del 10 % conviene mejorar. Depende mucho del nivel y del puesto."),
            ("¿Un ataque bloqueado cuenta como error?", "Sí. En la estadística de ataque, el bloqueo que da punto al rival se cuenta como error del atacante."),
            ("¿Qué es una recepción positiva?", "La que deja el balón en condiciones para que el colocador pueda elegir entre varios atacantes. Se suelen sumar las recepciones perfectas y las buenas."),
        ],
        "relacionadas": ["calorias-voleibol-balonmano", "porcentaje-tiro-real-baloncesto", "porcentaje-paradas-portero"],
    },
    {
        "slug": "tiempo-por-vuelta-pista",
        "titulo": "Tiempo por vuelta en una pista de atletismo",
        "titulo_seo": "Tiempo por vuelta de 400 m y parciales según tu ritmo o tu tiempo objetivo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula en cuánto tienes que hacer cada vuelta de 400 m, cada 200 y cada 100 m de la pista para conseguir un tiempo o un ritmo por kilómetro.",
        "palabras": ["tiempo por vuelta pista", "vuelta 400 metros ritmo", "parciales pista atletismo", "cuanto tardar por vuelta", "ritmo 400 m", "tiempo vuelta para 5 km", "series en pista ritmo"],
        "intro": "Elige si quieres partir de un tiempo objetivo para una distancia o de un ritmo por kilómetro. La vuelta de referencia es la de la calle 1, que mide 400 m.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué sabes", "tipo": "opciones", "valor": "t", "opciones": [("t", "El tiempo objetivo para una distancia"), ("r", "El ritmo por kilómetro")]},
            {"id": "d", "etiqueta": "Distancia", "valor": 5000, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "m", "etiqueta": "Minutos del tiempo objetivo", "valor": 20, "paso": 1, "min": 0, "segun": {"modo": {"t": "Minutos del tiempo objetivo", "r": "Minutos por kilómetro"}}},
            {"id": "s", "etiqueta": "Segundos del tiempo objetivo", "valor": 0, "paso": "any", "min": 0, "segun": {"modo": {"t": "Segundos del tiempo objetivo", "r": "Segundos por kilómetro"}}},
        ],
        "calculo": r"""
var d = +v.d, t = (+v.m || 0) * 60 + (+v.s || 0);
if (!(d > 0)) return "Escribe la distancia en metros.";
if (!(t > 0)) return "Escribe el tiempo o el ritmo.";
var pk = v.modo === "r" ? t : t / d * 1000, tot = pk * d / 1000, vu = pk * 0.4;
var fmt = function (x) { var r = Math.round(x * 10) / 10, h = Math.floor(r / 3600), mi = Math.floor((r % 3600) / 60), se = r - h * 3600 - mi * 60; var ss = (se < 10 ? "0" : "") + (Math.abs(se - Math.round(se)) < 0.05 ? String(Math.round(se)) : se.toFixed(1).replace(".", ",")); return (h ? h + ":" + String(mi).padStart(2, "0") : mi) + ":" + ss; };
var n = Math.floor(d / 400), par = [];
for (var i = 1; i <= Math.min(n, 30); i++) par.push(i + ".ª: " + fmt(vu * i));
if (n > 30) par.push("…");
return [["Tiempo por vuelta de 400 m", fmt(vu), "texto"], ["Cada 200 m", fmt(pk * 0.2), "texto"], ["Cada 100 m", fmt(pk * 0.1), "texto"], ["Ritmo por kilómetro", fmt(pk), "texto"],
        ["Tiempo total", fmt(tot), "texto"], ["Velocidad media (km/h)", 3600 / pk, "num"], ["Vueltas a la pista", d / 400, "num"], ["Paso acumulado por vuelta", par.length ? par.join(" · ") : "La distancia es menor que una vuelta", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se saca el ritmo por kilómetro y después se reparte en tramos de la pista:</p>
<code class="formula">ritmo (s/km) = tiempo ÷ distancia × 1.000<br>vuelta de 400 m = ritmo × 0,4 · 200 m = ritmo × 0,2 · 100 m = ritmo × 0,1</code>
<h2>Ejemplo</h2>
<p>Para correr 5.000 m en 20 minutos hay que ir a 4:00 min/km, que son <strong>1:36 por vuelta</strong>, 48 s cada 200 m y 24 s cada 100 m. Son 12,5 vueltas, y el paso acumulado debería marcar 3:12 en la segunda vuelta, 4:48 en la tercera, etc.</p>
<h2>Cómo interpretarlo</h2>
<p>La pista mide 400 m por la calle 1. Si corres por fuera, cada calle añade unos 7,7 m por vuelta, así que en la calle 2 tardarás algo más con el mismo ritmo. Mira el reloj en cada vuelta o cada 200 m (las marcas de salida de la pista te ayudan) y corrige poco a poco, sin acelerones.</p>
""",
        "faq": [
            ("¿A cuánto tengo que hacer la vuelta para bajar de 40 minutos en 10 km?", "A 1:36 por vuelta de 400 m, que es un ritmo de 4:00 min/km."),
            ("¿Cuántas vueltas son 5 km en la pista?", "12 vueltas y media a la calle 1. En las carreras se sale 200 m antes de la línea de meta."),
            ("¿Cuánto mide una vuelta por la calle 8?", "Unos 453 m, porque cada calle exterior añade unos 7,7 m. Por eso en las carreras de una vuelta las salidas están escalonadas."),
        ],
        "relacionadas": ["ritmo-carrera", "ritmo-series-entrenamiento", "vam-test-pista", "ritmo-5k-objetivo"],
    },
    {
        "slug": "valoracion-baloncesto-acb",
        "titulo": "Calculadora de valoración en baloncesto (PIR y eficiencia NBA)",
        "titulo_seo": "Valoración de un jugador de baloncesto: PIR de la ACB y la Euroliga y eficiencia NBA",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la valoración (PIR) de un jugador de baloncesto como en la ACB y la Euroliga, y la eficiencia de la NBA, con sus estadísticas del partido.",
        "palabras": ["valoracion baloncesto", "como se calcula la valoracion acb", "pir baloncesto", "valoracion euroliga", "eficiencia nba formula", "valoracion jugador baloncesto calcular"],
        "intro": "Escribe la estadística del jugador en el partido (o la suma de varios partidos). Los tiros se piden como intentados y anotados para sacar los fallos.",
        "campos": [
            {"id": "pts", "etiqueta": "Puntos", "valor": 18, "paso": 1, "min": 0},
            {"id": "reb", "etiqueta": "Rebotes (ofensivos y defensivos)", "valor": 7, "paso": 1, "min": 0},
            {"id": "ast", "etiqueta": "Asistencias", "valor": 4, "paso": 1, "min": 0},
            {"id": "rob", "etiqueta": "Robos o recuperaciones", "valor": 2, "paso": 1, "min": 0},
            {"id": "tap", "etiqueta": "Tapones puestos", "valor": 1, "paso": 1, "min": 0},
            {"id": "tci", "etiqueta": "Tiros de campo intentados (de 2 y de 3)", "valor": 14, "paso": 1, "min": 0},
            {"id": "tca", "etiqueta": "Tiros de campo anotados", "valor": 7, "paso": 1, "min": 0},
            {"id": "tli", "etiqueta": "Tiros libres intentados", "valor": 4, "paso": 1, "min": 0},
            {"id": "tla", "etiqueta": "Tiros libres anotados", "valor": 3, "paso": 1, "min": 0},
            {"id": "per", "etiqueta": "Pérdidas de balón", "valor": 3, "paso": 1, "min": 0},
            {"id": "tr", "etiqueta": "Tapones recibidos", "valor": 1, "paso": 1, "min": 0},
            {"id": "fc", "etiqueta": "Faltas personales cometidas", "valor": 3, "paso": 1, "min": 0},
            {"id": "fr", "etiqueta": "Faltas recibidas", "valor": 4, "paso": 1, "min": 0},
        ],
        "calculo": r"""
var k = ["pts", "reb", "ast", "rob", "tap", "tci", "tca", "tli", "tla", "per", "tr", "fc", "fr"], x = {};
for (var i = 0; i < k.length; i++) { x[k[i]] = +v[k[i]] || 0; if (x[k[i]] < 0) return "Los datos no pueden ser negativos."; }
if (x.tca > x.tci) return "Los tiros de campo anotados no pueden ser más que los intentados.";
if (x.tla > x.tli) return "Los tiros libres anotados no pueden ser más que los intentados.";
var ftc = x.tci - x.tca, ftl = x.tli - x.tla;
var pos = x.pts + x.reb + x.ast + x.rob + x.tap + x.fr, neg = ftc + ftl + x.per + x.tr + x.fc;
var nba = x.pts + x.reb + x.ast + x.rob + x.tap - ftc - ftl - x.per;
var r = [["Valoración (PIR, ACB y Euroliga)", pos - neg, "int"], ["Suma a favor", pos, "int"], ["Suma en contra", neg, "int"], ["Eficiencia NBA (EFF)", nba, "int"]];
if (x.tci > 0) r.push(["Porcentaje de tiros de campo", x.tca / x.tci * 100, "pct"]);
if (x.tli > 0) r.push(["Porcentaje de tiros libres", x.tla / x.tli * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La valoración (en inglés, <em>Performance Index Rating</em> o PIR) que usan la Liga Endesa y la Euroliga suma lo bueno y resta lo malo:</p>
<code class="formula">PIR = (puntos + rebotes + asistencias + robos + tapones + faltas recibidas)<br>− (tiros de campo fallados + tiros libres fallados + pérdidas + tapones recibidos + faltas cometidas)</code>
<p>La eficiencia de la NBA es parecida, pero no cuenta las faltas ni los tapones recibidos:</p>
<code class="formula">EFF = puntos + rebotes + asistencias + robos + tapones − tiros fallados − pérdidas</code>
<h2>Ejemplo</h2>
<p>Con 18 puntos, 7 rebotes, 4 asistencias, 2 robos, 1 tapón y 4 faltas recibidas suma 36 a favor. En contra: 7 tiros de campo fallados, 1 tiro libre fallado, 3 pérdidas, 1 tapón recibido y 3 faltas, 15. La valoración es <strong>21</strong>, y la eficiencia NBA, 21 también.</p>
<h2>Cómo interpretarlo</h2>
<p>Una valoración de más de 20 en un partido es muy buena, y por encima de 30 suele ser la mejor de la jornada. Favorece a los pívots, que cogen muchos rebotes, y no mide la defensa que no sale en la estadística. Para comparar jugadores con minutos distintos, divide la valoración entre los minutos jugados.</p>
""",
        "faq": [
            ("¿Cómo se calcula la valoración en la ACB?", "Se suman puntos, rebotes, asistencias, robos, tapones y faltas recibidas, y se restan los tiros fallados (de campo y libres), las pérdidas, los tapones recibidos y las faltas cometidas."),
            ("¿Qué es una buena valoración?", "En la ACB, más de 15 por partido de media es la de un jugador importante, y más de 20, la de los mejores de la liga."),
            ("¿Se puede tener valoración negativa?", "Sí, si los fallos, pérdidas y faltas superan a lo que suma el jugador."),
        ],
        "relacionadas": ["porcentaje-tiro-real-baloncesto", "expectativa-pitagorica-victorias", "clasificacion-liga-puntos"],
    },
    {
        "slug": "tiempo-bajo-tension-series",
        "titulo": "Calculadora de tiempo bajo tensión",
        "titulo_seo": "Tiempo bajo tensión (TUT) de cada serie y de la sesión según el tempo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el tiempo bajo tensión de una serie de musculación con el tempo de cada repetición (por ejemplo 3-1-2-0), y cuánto dura el ejercicio con los descansos.",
        "palabras": ["tiempo bajo tension", "tut musculacion", "tempo repeticiones 3-1-2-0", "tiempo bajo tension hipertrofia", "cuanto dura una serie", "tempo entrenamiento fuerza"],
        "intro": "Pon el tempo de cada repetición en segundos, con sus cuatro fases, el número de repeticiones y de series y el descanso. El tempo 3-1-2-0 significa 3 s bajando, 1 s de pausa abajo, 2 s subiendo y sin pausa arriba.",
        "campos": [
            {"id": "e", "etiqueta": "Fase excéntrica, bajando el peso (segundos)", "valor": 3, "paso": "any", "min": 0},
            {"id": "p1", "etiqueta": "Pausa abajo (segundos)", "valor": 1, "paso": "any", "min": 0},
            {"id": "c", "etiqueta": "Fase concéntrica, subiendo el peso (segundos)", "valor": 2, "paso": "any", "min": 0},
            {"id": "p2", "etiqueta": "Pausa arriba (segundos)", "valor": 0, "paso": "any", "min": 0},
            {"id": "r", "etiqueta": "Repeticiones por serie", "valor": 10, "paso": 1, "min": 1},
            {"id": "n", "etiqueta": "Series", "valor": 4, "paso": 1, "min": 1},
            {"id": "d", "etiqueta": "Descanso entre series (segundos)", "valor": 90, "paso": "any", "min": 0},
        ],
        "calculo": r"""
var e = +v.e || 0, p1 = +v.p1 || 0, c = +v.c || 0, p2 = +v.p2 || 0, r = Math.round(+v.r), n = Math.round(+v.n), d = +v.d || 0;
if (e < 0 || p1 < 0 || c < 0 || p2 < 0 || d < 0) return "Los segundos no pueden ser negativos.";
if (!(e + p1 + c + p2 > 0)) return "Pon cuántos segundos dura cada fase de la repetición.";
if (!(r >= 1) || !(n >= 1)) return "Pon las repeticiones y las series.";
var rep = e + p1 + c + p2, tut = rep * r, tot = tut * n + d * (n - 1);
var zona = tut < 20 ? "Menos de 20 s: series cortas, típicas del trabajo de fuerza máxima" : (tut <= 40 ? "De 20 a 40 s: zona habitual de fuerza e hipertrofia" : (tut <= 70 ? "De 40 a 70 s: zona que se suele recomendar para la hipertrofia" : "Más de 70 s: series largas, de resistencia muscular"));
var fmt = function (s) { var x = Math.round(s); return Math.floor(x / 60) + " min " + (x % 60) + " s"; };
return [["Tiempo bajo tensión por serie (s)", tut, "num"], ["Tiempo bajo tensión total (s)", tut * n, "num"], ["Duración de cada repetición (s)", rep, "num"], ["Tempo", e + "-" + p1 + "-" + c + "-" + p2, "texto"],
        ["Duración del ejercicio con descansos", fmt(tot), "texto"], ["Orientación", zona, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tiempo bajo tensión (en inglés, <em>time under tension</em> o TUT) es el tiempo que el músculo pasa trabajando en una serie. Se calcula con el tempo, que se escribe con cuatro números: bajada (excéntrica), pausa abajo, subida (concéntrica) y pausa arriba.</p>
<code class="formula">TUT por serie = (excéntrica + pausa abajo + concéntrica + pausa arriba) × repeticiones<br>duración del ejercicio = TUT × series + descanso × (series − 1)</code>
<h2>Ejemplo</h2>
<p>Con un tempo 3-1-2-0, cada repetición dura 6 s. Diez repeticiones son <strong>60 s bajo tensión por serie</strong>, y 4 series, 240 s. Con 90 s de descanso entre series, el ejercicio dura 8 min 30 s.</p>
<h2>Cómo interpretarlo</h2>
<p>Las zonas son una orientación muy extendida en el entrenamiento de fuerza, no una regla fija: lo que más cuenta para ganar músculo es acercarse al fallo con un peso adecuado y entrenar con suficiente volumen. Controlar el tempo ayuda a hacer la técnica más limpia y a comparar sesiones. Si en la última serie no llegas a las repeticiones con ese tempo, baja el peso en lugar de acelerar.</p>
""",
        "faq": [
            ("¿Qué significa el tempo 4-0-1-0?", "4 s bajando el peso, sin pausa abajo, 1 s subiendo y sin pausa arriba: 5 s por repetición."),
            ("¿Cuánto tiempo bajo tensión para hipertrofia?", "Se suele recomendar entre 40 y 70 s por serie, aunque se puede ganar músculo con series más cortas o más largas si se acercan al fallo."),
            ("¿Cuenta el descanso como tiempo bajo tensión?", "No. El descanso entre series solo sirve para saber cuánto dura el ejercicio completo."),
        ],
        "relacionadas": ["volumen-entrenamiento", "tiempo-recuperacion-entre-series", "una-repeticion-maxima", "porcentajes-1rm"],
    },
    {
        "slug": "rating-pasador-quarterback",
        "titulo": "Calculadora del rating de pasador (quarterback)",
        "titulo_seo": "Rating de pasador de un quarterback en la NFL y en el fútbol americano universitario",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el rating de pasador (passer rating) de un quarterback con la fórmula de la NFL y la de la NCAA: pases, yardas, touchdowns e intercepciones.",
        "palabras": ["passer rating", "rating de pasador nfl", "como se calcula el rating de un quarterback", "qb rating formula", "rating quarterback calcular", "passer rating ncaa"],
        "intro": "Escribe la estadística de pase del quarterback en el partido o en la temporada: pases intentados, completados, yardas, touchdowns de pase e intercepciones.",
        "campos": [
            {"id": "att", "etiqueta": "Pases intentados", "valor": 35, "paso": 1, "min": 0},
            {"id": "cmp", "etiqueta": "Pases completados", "valor": 25, "paso": 1, "min": 0},
            {"id": "yds", "etiqueta": "Yardas de pase", "valor": 300, "paso": 1},
            {"id": "td", "etiqueta": "Touchdowns de pase", "valor": 2, "paso": 1, "min": 0},
            {"id": "int", "etiqueta": "Intercepciones", "valor": 1, "paso": 1, "min": 0},
        ],
        "calculo": r"""
var A = +v.att, C = +v.cmp || 0, Y = +v.yds || 0, T = +v.td || 0, I = +v.int || 0;
if (!(A > 0)) return "Escribe los pases intentados.";
if (C < 0 || T < 0 || I < 0) return "Los datos no pueden ser negativos.";
if (C > A) return "Los pases completados no pueden ser más que los intentados.";
if (T + I > A) return "Los touchdowns y las intercepciones no pueden sumar más que los pases intentados.";
var lim = function (x) { return Math.max(0, Math.min(2.375, x)); };
var a = lim((C / A - 0.3) * 5), b = lim((Y / A - 3) * 0.25), c = lim(T / A * 20), d = lim(2.375 - I / A * 25);
var nfl = (a + b + c + d) / 6 * 100, ncaa = (8.4 * Y + 330 * T + 100 * C - 200 * I) / A;
return [["Rating NFL", nfl, "num"], ["Rating NCAA (universitario)", ncaa, "num"], ["Porcentaje de pases completados", C / A * 100, "pct"], ["Yardas por intento", Y / A, "num"],
        ["Porcentaje de touchdowns", T / A * 100, "pct"], ["Porcentaje de intercepciones", I / A * 100, "pct"], ["Rating NFL perfecto", "158,3", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La fórmula de la NFL tiene cuatro partes, una por cada estadística, y cada una se limita entre 0 y 2,375:</p>
<code class="formula">a = (completados ÷ intentos − 0,3) × 5 · b = (yardas ÷ intentos − 3) × 0,25<br>c = touchdowns ÷ intentos × 20 · d = 2,375 − intercepciones ÷ intentos × 25<br>rating = (a + b + c + d) ÷ 6 × 100</code>
<p>El máximo posible es 158,3, el llamado «partido perfecto». En el fútbol americano universitario (NCAA) se usa otra fórmula sin límites:</p>
<code class="formula">rating NCAA = (8,4 × yardas + 330 × touchdowns + 100 × completados − 200 × intercepciones) ÷ intentos</code>
<h2>Ejemplo</h2>
<p>Con 25 de 35 pases, 300 yardas, 2 touchdowns y 1 intercepción: a = 2,07, b = 1,39, c = 1,14 y d = 1,66. La suma, 6,27, entre 6 y por 100 da un rating NFL de <strong>104,5</strong>. El rating NCAA es de 156,6.</p>
<h2>Cómo interpretarlo</h2>
<p>En la NFL, un rating de temporada por encima de 100 es de élite, y por debajo de 80, flojo. Solo mide el juego de pase: no cuenta las carreras del quarterback, los sacks ni la dificultad de cada pase. Por eso existen otras medidas, como el QBR de ESPN, que no se pueden calcular con la estadística básica.</p>
""",
        "faq": [
            ("¿Cuál es el rating máximo en la NFL?", "158,3. Se consigue con al menos un 77,5 % de pases completados, 12,5 yardas por intento, un 11,875 % de touchdowns y ninguna intercepción."),
            ("¿Es lo mismo el passer rating que el QBR?", "No. El passer rating es una fórmula pública con cuatro estadísticas; el QBR es un índice de ESPN que tiene en cuenta cada jugada y su contexto."),
            ("¿Qué es un buen rating de quarterback?", "En la NFL actual, alrededor de 90 es la media de la liga; más de 100 en una temporada es de los mejores."),
        ],
        "relacionadas": ["valoracion-baloncesto-acb", "expectativa-pitagorica-victorias", "promedio-bateo-beisbol", "efectividad-pitcher-era"],
    },
{
        "slug": "cuerda-saltar-longitud-altura",
        "titulo": "Largo de la comba de saltar según tu altura",
        "titulo_seo": "Qué largo de comba o cuerda de saltar necesito según mi altura y mi nivel",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el largo de la comba de saltar que te conviene según tu altura y tu nivel: principiante, intermedio, avanzado o cuerda de velocidad.",
        "palabras": ["largo comba saltar altura", "medida cuerda de saltar", "que largo de comba necesito", "longitud comba crossfit", "comba de velocidad medida", "como medir la comba"],
        "intro": "Pon tu altura y tu nivel. Cuanto más técnica tienes, más corta puede ser la comba: gira más rápido, pero con una cuerda corta cualquier fallo de técnica hace que tropieces.",
        "campos": [
            {"id": "h", "etiqueta": "Tu altura", "valor": 175, "paso": "any", "min": 100, "max": 230, "unidad": "cm"},
            {"id": "n", "etiqueta": "Tu nivel", "tipo": "opciones", "valor": "pri", "opciones": [("pri", "Principiante (empiezas a saltar)"), ("int", "Intermedio (saltas seguido sin fallar)"), ("ava", "Avanzado (dobles saltos, cruces)"), ("vel", "Comba de velocidad o competición")]},
        ],
        "calculo": r"""
var h = +v.h;
if (!(h >= 100 && h <= 230)) return "Pon tu altura en centímetros, entre 100 y 230.";
var extra = {pri: 90, int: 75, ava: 60, vel: 45}[v.n];
var L = h + extra;
return [["Largo de la comba", L, "num"], ["Margen de", L - 10, "num"], ["Hasta", L + 10, "num"], ["Centímetros por encima de tu altura", extra, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La regla más usada por fabricantes y entrenadores es sumar a tu altura un margen que depende de tu nivel. Una comba más larga gira más despacio y deja más hueco para pasar los pies; una más corta es más rápida, pero exige saltar bajo y mover solo las muñecas.</p>
<code class="formula">largo de la comba = altura + margen<br>principiante: +90 cm · intermedio: +75 cm · avanzado: +60 cm · velocidad: +45 cm</code>
<p>El resultado es el largo total del cable de punta a punta, sin contar los mangos. Las medidas son orientativas: verás un margen de ±10 cm para ajustarla a tu gusto.</p>
<h2>Ejemplo</h2>
<p>Si mides 175 cm y empiezas a saltar, tu comba debería medir unos 175 + 90 = <strong>265 cm</strong>. Cuando ya saltes con soltura, puedes acortarla a unos 250 cm, y si haces dobles saltos, a unos 235 cm.</p>
<h2>Cómo comprobarla</h2>
<p>Pisa la cuerda por el centro con un pie y estira los mangos hacia arriba, con la cuerda tensa y pegada al cuerpo. Para empezar, los mangos deberían llegar a la altura de las axilas; para combas de velocidad, a la parte baja del pecho. Si sobra cuerda, la mayoría de las combas regulables se acortan desde el mango.</p>
""",
        "faq": [
            ("¿Qué pasa si la comba es demasiado larga?", "Gira más despacio, golpea el suelo delante de ti y te obliga a abrir los brazos. Es más fácil para empezar, pero cansa más los hombros."),
            ("¿Y si es demasiado corta?", "Tienes que saltar más alto o encoger las piernas para que pase, y tropiezas más. Si te pasa a menudo, alárgala unos 5 o 10 cm."),
            ("¿El largo depende de cómo salto?", "Sí. Si saltas con los brazos muy separados del cuerpo necesitas algo más de cuerda; con los codos pegados y moviendo solo las muñecas, algo menos."),
        ],
        "relacionadas": ["calorias-saltar-comba", "zonas-frecuencia-cardiaca", "calorias-crossfit-hiit"],
    },
    {
        "slug": "marcador-tenis-puntos-juegos",
        "titulo": "Probabilidad de ganar un juego, un set o un partido de tenis",
        "titulo_seo": "Probabilidad de ganar un juego, set y partido de tenis según los puntos ganados al saque y al resto",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la probabilidad de ganar un juego al saque, un juego al resto, un set y el partido de tenis a partir del porcentaje de puntos que ganas.",
        "palabras": ["probabilidad ganar juego tenis", "probabilidad ganar set tenis", "puntos ganados al saque", "modelo tenis probabilidad", "porcentaje puntos tenis partido", "estadistica tenis"],
        "intro": "Pon el porcentaje de puntos que ganas cuando sacas tú y cuando saca el rival (los ves en las estadísticas del partido o de la temporada). Se supone que cada punto es independiente de los demás.",
        "campos": [
            {"id": "ps", "etiqueta": "Puntos ganados con tu saque", "valor": 62, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "pr", "etiqueta": "Puntos ganados al resto", "valor": 40, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "m", "etiqueta": "Tipo de partido", "tipo": "opciones", "valor": "3", "opciones": [("3", "Al mejor de 3 sets"), ("5", "Al mejor de 5 sets")]},
        ],
        "calculo": r"""
var a = +v.ps / 100, b = +v.pr / 100;
if (!(a >= 0 && a <= 1) || !(b >= 0 && b <= 1)) return "Pon porcentajes entre 0 y 100.";
function juego(p) { var q = 1 - p; var d = 1 - 2 * p * q; var deuce = d > 1e-12 ? p * p / d : 0.5;
  return Math.pow(p, 4) * (1 + 4 * q + 10 * q * q) + 20 * Math.pow(p, 3) * Math.pow(q, 3) * deuce; }
var gs = juego(a), gr = juego(b);
// tie-break: tu sacas el primer punto; luego cambia cada dos puntos
function tb() { var memo = {};
  function sacoYo(n) { return n === 0 || Math.floor((n - 1) / 2) % 2 === 1; }
  function f(x, y) { if (x >= 7 && x - y >= 2) return 1; if (y >= 7 && y - x >= 2) return 0;
    if (x >= 6 && y >= 6 && x === y) { // iguales: dos puntos seguidos, uno con cada saque
      var w = a * b, l = (1 - a) * (1 - b); return w + l > 1e-12 ? w / (w + l) : 0.5; }
    var k = x + "," + y; if (k in memo) return memo[k];
    var p = sacoYo(x + y) ? a : b; return memo[k] = p * f(x + 1, y) + (1 - p) * f(x, y + 1); }
  return f(0, 0); }
var T = tb();
function set() { var memo = {};
  function f(x, y) { if ((x >= 6 && x - y >= 2) || x === 7) return 1; if ((y >= 6 && y - x >= 2) || y === 7) return 0;
    if (x === 6 && y === 6) return T;
    var k = x + "," + y; if (k in memo) return memo[k];
    var g = (x + y) % 2 === 0 ? gs : gr; return memo[k] = g * f(x + 1, y) + (1 - g) * f(x, y + 1); }
  return f(0, 0); }
var S = set(), Q = 1 - S;
var P = v.m === "5" ? Math.pow(S, 3) * (1 + 3 * Q + 6 * Q * Q) : S * S * (1 + 2 * Q);
return [["Probabilidad de ganar el partido", P * 100, "pct"], ["Probabilidad de ganar un set", S * 100, "pct"], ["Ganar un juego con tu saque", gs * 100, "pct"], ["Ganar un juego al resto (romper)", gr * 100, "pct"], ["Ganar el tie-break", T * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usa el modelo clásico en el que cada punto se gana con una probabilidad fija: <em>p</em> cuando sacas y <em>r</em> cuando restas. Un juego se gana a 4 puntos con 2 de ventaja, así que la probabilidad de ganarlo con tu saque es:</p>
<code class="formula">juego = p⁴ · (1 + 4q + 10q²) + 20 · p³q³ · p² ÷ (1 − 2pq), con q = 1 − p</code>
<p>El primer término son los juegos ganados a 0, 15 o 30, y el segundo, los que pasan por el iguales. Con la probabilidad de cada juego (alternando saque y resto) se calcula el set, con tie-break a 6 iguales, y con la del set, el partido:</p>
<code class="formula">al mejor de 3: S² · (1 + 2(1 − S)) · al mejor de 5: S³ · (1 + 3(1 − S) + 6(1 − S)²)</code>
<h2>Ejemplo</h2>
<p>Si ganas el 60 % de los puntos con tu saque, ganas el juego el <strong>73,6 %</strong> de las veces: una pequeña ventaja por punto se agranda en cada juego, en cada set y en el partido. Con un 62 % de puntos al saque y un 40 % al resto (el 51 % de todos los puntos) ganarías aproximadamente el 60 % de los partidos al mejor de 3.</p>
<h2>Cómo interpretarlo</h2>
<p>En el circuito profesional masculino se ganan de media alrededor del 64 % de los puntos al saque, y en el femenino, alrededor del 56 %. El modelo no tiene en cuenta la presión de los puntos importantes ni el cansancio, pero es el que usan los análisis estadísticos del tenis para explicar por qué ganar algo más de la mitad de los puntos basta para ganar la mayoría de los partidos.</p>
""",
        "faq": [
            ("¿Por qué ganar el 52 % de los puntos da tanta ventaja?", "Porque el tenis se juega por juegos y sets: cada nivel amplifica la ventaja del anterior. Una ventaja pequeña por punto se convierte en una más grande por juego y en otra mayor por partido."),
            ("¿Quién saca primero en el cálculo?", "Se supone que sacas tú el primer juego. El orden apenas cambia el resultado final del set."),
            ("¿Se tiene en cuenta el punto de oro?", "No: se calcula con la ventaja clásica. Con punto de oro, el juego en iguales se decide en un solo punto y las probabilidades cambian un poco."),
        ],
        "relacionadas": ["calorias-padel-tenis", "velocidad-saque-radar", "probabilidad", "puntuacion-elo"],
    },
{
        "slug": "calorias-correr-ritmo",
        "titulo": "Calorías quemadas corriendo según tu ritmo",
        "titulo_seo": "Calorías al correr según el peso, el ritmo por kilómetro y los minutos (MET del Compendio 2024)",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula las calorías que gastas corriendo según tu peso, tu ritmo por kilómetro y el tiempo, con los MET del Compendio de Actividades Físicas de 2024.",
        "palabras": ["calorias correr", "cuantas calorias quemo corriendo", "calorias por ritmo", "calorias correr 5 min km", "calorias 10 km corriendo", "gasto calorico running"],
        "intro": "Pon tu peso, tu ritmo medio por kilómetro y cuántos minutos corres. Sirve para correr en llano, por asfalto o pista; con cuestas gastas algo más.",
        "campos": [
            {"id": "kg", "etiqueta": "Tu peso", "valor": 70, "paso": "any", "min": 20, "unidad": "kg"},
            {"id": "rm", "etiqueta": "Ritmo: minutos por km", "valor": 6, "paso": 1, "min": 0},
            {"id": "rs", "etiqueta": "Ritmo: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59},
            {"id": "t", "etiqueta": "Tiempo corriendo", "valor": 45, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var kg = +v.kg, ritmo = (+v.rm || 0) + (+v.rs || 0) / 60, t = +v.t;
if (!(kg > 0)) return "Pon tu peso en kilos.";
if (!(ritmo > 0)) return "Pon tu ritmo en minutos y segundos por kilómetro.";
if (!(t > 0)) return "Pon cuántos minutos corres.";
var kmh = 60 / ritmo, mph = kmh / 1.609344;
// MET del Compendio 2024 (códigos 12028 a 12135), en el centro de cada intervalo de velocidad
var tab = [[4.1, 6.5], [4.55, 7.8], [5.1, 8.5], [5.65, 9.0], [6.15, 9.3], [6.7, 10.5], [7, 11.0], [7.5, 11.8], [8, 12.0], [8.6, 12.5], [9, 13.0], [9.45, 14.8], [10, 14.8], [11, 16.8], [12, 18.5], [13, 19.8], [14, 23.0]];
if (mph < 4.1) return "Ese ritmo es más lento que el trote más suave del Compendio (unos 9:05 min/km). Para caminar usa la calculadora de calorías quemadas.";
if (mph > 14) return "Ese ritmo es más rápido que los valores del Compendio (unos 2:40 min/km).";
var met = tab[tab.length - 1][1];
for (var i = 0; i < tab.length - 1; i++) { if (mph <= tab[i + 1][0]) { var f = (mph - tab[i][0]) / (tab[i + 1][0] - tab[i][0]); met = tab[i][1] + f * (tab[i + 1][1] - tab[i][1]); break; } }
var kcal = met * kg * t / 60, km = kmh * t / 60;
return [["Calorías quemadas", Math.round(kcal), "int"], ["Velocidad (km/h)", kmh, "num"], ["Distancia recorrida (km)", km, "num"], ["Calorías por kilómetro", kcal / km, "num"], ["MET de ese ritmo", met, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se usan los MET (equivalentes metabólicos) del <strong>Compendio de Actividades Físicas para adultos de 2024</strong> (Herrmann, Ainsworth y colaboradores, pacompendium.com). Un MET es aproximadamente 1 kcal por kilo de peso y hora. El ritmo se pasa a velocidad y se busca su MET en la tabla del compendio, interpolando entre los valores más cercanos:</p>
<code class="formula">velocidad (km/h) = 60 ÷ ritmo (min/km)<br>calorías = MET × peso (kg) × horas</code>
<p>Algunos valores del compendio: 9,3 MET a 9,7-10,1 km/h (unos 6:00 min/km), 11 MET a 11,3 km/h (5:20), 12 MET a 12,9 km/h (4:40), 13 MET a 14,5 km/h (4:08) y 14,8 MET a 16 km/h (3:45).</p>
<h2>Ejemplo</h2>
<p>Una persona de 70 kg que corre 45 minutos a 6:00 min/km va a 10 km/h, que en el compendio corresponde a unos 9,44 MET. Gasta 9,44 × 70 × 0,75 ≈ <strong>496 kcal</strong> y recorre 7,5 km, unas 66 kcal por kilómetro.</p>
<h2>Cómo interpretarlo</h2>
<p>Una regla rápida es que correr gasta alrededor de 1 kcal por kilo de peso y kilómetro, casi sin importar la velocidad: correr más rápido quema más por minuto, pero no mucho más por kilómetro. Las calorías del MET incluyen lo que gastarías en reposo (1 MET); para saber lo que añade la carrera, resta 1 al MET. Cuestas, viento, terreno blando o calor hacen que gastes más; un pulsómetro bien configurado da una estimación personal.</p>
""",
        "faq": [
            ("¿Cuántas calorías se queman corriendo 5 km?", "Alrededor de 1 kcal por kilo y kilómetro: una persona de 70 kg gasta unas 330 a 360 kcal en 5 km, a casi cualquier ritmo."),
            ("¿Se queman más calorías corriendo más rápido?", "Por minuto, sí; por kilómetro, casi igual. Si corres más rápido terminas antes la misma distancia y el total cambia poco."),
            ("¿Por qué mi reloj me da otra cifra?", "Los relojes usan la frecuencia cardiaca y tus datos, y cada marca tiene su fórmula. Las diferencias del 10 al 20 % son normales."),
        ],
        "relacionadas": ["calorias-quemadas", "calorias-cinta-correr-inclinacion", "ritmo-carrera", "velocidad-a-ritmo"],
    },
    {
        "slug": "sobrecarga-progresiva-pesas",
        "titulo": "Plan de sobrecarga progresiva para el gimnasio",
        "titulo_seo": "Sobrecarga progresiva: cuánto peso subir cada semana en un ejercicio",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Crea un plan de subida de peso semana a semana en un ejercicio del gimnasio, en kilos o en porcentaje, con semanas de descarga y redondeo a los discos.",
        "palabras": ["sobrecarga progresiva", "cuanto peso subir cada semana", "plan progresion pesas", "progresion lineal gimnasio", "semana de descarga", "subir peso press banca sentadilla"],
        "intro": "Pon el peso con el que trabajas ahora, cuánto quieres subir cada semana, cuántas semanas dura el plan y cada cuánto haces una semana de descarga. Te da el peso de cada semana, redondeado a lo que puedes cargar con tus discos.",
        "campos": [
            {"id": "w", "etiqueta": "Peso actual en el ejercicio", "valor": 60, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "t", "etiqueta": "Cómo subir", "tipo": "opciones", "valor": "kg", "opciones": [("kg", "Kilos fijos cada semana"), ("pct", "Porcentaje cada semana")]},
            {"id": "inc", "etiqueta": "Kilos a subir cada semana", "valor": 2.5, "paso": "any", "min": 0, "unidad": "kg", "segun": {"t": {"kg": "Kilos a subir cada semana", "pct": "Porcentaje a subir cada semana"}}},
            {"id": "s", "etiqueta": "Semanas del plan", "valor": 8, "paso": 1, "min": 1, "max": 52},
            {"id": "n", "etiqueta": "Semana de descarga cada (0 = sin descarga)", "valor": 4, "paso": 1, "min": 0, "unidad": "semanas"},
            {"id": "r", "etiqueta": "Redondear a múltiplos de (0 = sin redondeo)", "valor": 2.5, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
var w0 = +v.w, inc = +v.inc, S = Math.round(+v.s), N = Math.round(+v.n), r = +v.r;
if (!(w0 > 0)) return "Pon el peso con el que trabajas ahora.";
if (!(inc >= 0)) return "La subida no puede ser negativa.";
if (!(S >= 1 && S <= 52)) return "El plan tiene que durar entre 1 y 52 semanas.";
if (N === 1) return "La descarga no puede ser todas las semanas: pon 0 o un número mayor que 1.";
function red(x) { return r > 0 ? Math.round(x / r) * r : Math.round(x * 10) / 10; }
var c = 0, prev = w0, plan = [], fin = w0, desc = 0;
for (var k = 1; k <= S; k++) {
  var x;
  if (k === 1) x = red(w0);
  else if (N > 1 && k % N === 0) { x = red(prev * 0.9); desc++; plan.push("S" + k + ": " + x.toLocaleString("es-ES") + " kg (descarga)"); continue; }
  else { c++; x = red(v.t === "pct" ? w0 * Math.pow(1 + inc / 100, c) : w0 + inc * c); }
  prev = x; fin = x; plan.push("S" + k + ": " + x.toLocaleString("es-ES") + " kg");
}
var pctSem = v.t === "pct" ? inc : inc / w0 * 100;
var res = [["Peso en la última semana de carga", fin, "num"], ["Subida total (kg)", fin - red(w0), "num"],
           ["Subida total (%)", (fin / red(w0) - 1) * 100, "pct"], ["Semanas de descarga", desc, "int"], ["Plan", plan.join(" · "), "texto"]];
if (pctSem > 10) res.push(["Aviso", "Subir más de un 10 % cada semana es mucho: es difícil de mantener y aumenta el riesgo de lesión.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La sobrecarga progresiva consiste en aumentar poco a poco la exigencia del entrenamiento para que el cuerpo siga adaptándose. La forma más sencilla es la progresión lineal: subir el peso cada semana manteniendo las series y las repeticiones.</p>
<code class="formula">en kilos: peso de la semana = peso inicial + subida × semanas de carga<br>en porcentaje: peso de la semana = peso inicial × (1 + subida)^semanas de carga<br>semana de descarga: 90 % del peso de la semana anterior</code>
<p>Las semanas de descarga no cuentan como semanas de subida: después de una, se retoma la progresión donde se dejó. Cada peso se redondea al múltiplo que puedes cargar (con discos de 1,25 kg por lado, de 2,5 en 2,5 kg).</p>
<h2>Ejemplo</h2>
<p>Empezando con 60 kg, subiendo 2,5 kg por semana durante 8 semanas y con descarga cada 4: S1 60, S2 62,5, S3 65, S4 57,5 (descarga: el 90 % de 65, redondeado), S5 67,5, S6 70, S7 72,5 y S8 65 (descarga). Se llega a <strong>72,5 kg</strong>, un 20,8 % más.</p>
<h2>Cómo interpretarlo</h2>
<p>El Colegio Americano de Medicina del Deporte (ACSM) recomienda subir la carga entre un 2 y un 10 % cuando ya puedes hacer una o dos repeticiones más de las previstas con buena técnica. Si una semana no completas las repeticiones, repite ese peso en lugar de subir. La progresión lineal funciona muy bien al principio, pero con los años cada vez cuesta más subir: entonces conviene progresar también en repeticiones, series o con planes ondulantes.</p>
""",
        "faq": [
            ("¿Cuánto peso hay que subir cada semana?", "Para la mayoría, entre 1 y 2,5 kg en ejercicios de tren superior y entre 2,5 y 5 kg en sentadilla o peso muerto al principio, siempre que la técnica se mantenga."),
            ("¿Qué es una semana de descarga?", "Una semana en la que se baja la carga o el volumen (por ejemplo, al 90 % o con menos series) para recuperarse antes de seguir subiendo."),
            ("¿Qué hago si me estanco?", "Repite el peso una o dos semanas; si sigues sin avanzar, baja un 10 % y vuelve a subir, o cambia el rango de repeticiones."),
        ],
        "relacionadas": ["una-repeticion-maxima", "porcentajes-1rm", "volumen-entrenamiento", "discos-barra-carga-peso"],
    },
    {
        "slug": "frecuencia-cardiaca-recuperacion",
        "titulo": "Frecuencia cardíaca de recuperación tras el ejercicio",
        "titulo_seo": "Frecuencia cardíaca de recuperación: cuánto baja el pulso en 1 minuto y qué indica",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuánto baja tu pulso en el primer minuto (y en el segundo) tras un esfuerzo intenso, y qué indica sobre tu forma física y tu recuperación.",
        "palabras": ["frecuencia cardiaca de recuperacion", "recuperacion cardiaca 1 minuto", "cuanto debe bajar el pulso despues del ejercicio", "heart rate recovery", "pulso de recuperacion normal", "test recuperacion cardiaca"],
        "intro": "Haz un esfuerzo intenso de varios minutos y mide el pulso justo al terminar y otra vez un minuto después (y, si quieres, a los dos minutos). Indica si en ese tiempo seguiste andando suave o te paraste del todo.",
        "campos": [
            {"id": "f0", "etiqueta": "Pulso al terminar el esfuerzo", "valor": 170, "paso": 1, "min": 0, "unidad": "lpm"},
            {"id": "f1", "etiqueta": "Pulso 1 minuto después", "valor": 145, "paso": 1, "min": 0, "unidad": "lpm"},
            {"id": "f2", "etiqueta": "Pulso 2 minutos después (0 = no lo medí)", "valor": 0, "paso": 1, "min": 0, "unidad": "lpm"},
            {"id": "m", "etiqueta": "Durante la recuperación", "tipo": "opciones", "valor": "act", "opciones": [("act", "Seguí andando suave"), ("par", "Me paré del todo (de pie, sentado o tumbado)")]},
        ],
        "calculo": r"""
var f0 = +v.f0, f1 = +v.f1, f2 = +v.f2;
if (!(f0 > 0 && f1 > 0)) return "Pon el pulso al terminar y un minuto después.";
if (f1 > f0) return "El pulso de un minuto después no puede ser mayor que el del final del esfuerzo.";
var d1 = f0 - f1, lim = v.m === "par" ? 18 : 12, nivel;
if (d1 <= lim) nivel = "Baja: por debajo de " + (lim + 1) + " lpm. Si te pasa a menudo y no es por cansancio o calor, coméntalo con tu médico";
else if (d1 < 25) nivel = "Normal";
else if (d1 < 35) nivel = "Buena: típica de personas en forma";
else nivel = "Muy buena: típica de deportistas entrenados";
var res = [["Recuperación en 1 minuto (lpm)", d1, "int"], ["Valoración", nivel, "texto"], ["Bajada en el primer minuto (%)", d1 / f0 * 100, "pct"]];
if (f2 > 0) {
  if (f2 > f1) res.push(["Aviso", "El pulso a los 2 minutos no puede ser mayor que al minuto.", "texto"]);
  else { var d2 = f0 - f2; res.push(["Recuperación en 2 minutos (lpm)", d2, "int"], ["Valoración a los 2 minutos", d2 <= 22 ? "Baja (22 lpm o menos)" : "Normal o buena (más de 22 lpm)", "texto"]); }
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La frecuencia cardíaca de recuperación es lo que baja el pulso después de parar un esfuerzo. Depende sobre todo de lo rápido que se reactiva el sistema nervioso parasimpático, que frena el corazón, y mejora con el entrenamiento aeróbico.</p>
<code class="formula">recuperación en 1 minuto = pulso al terminar − pulso 1 minuto después<br>recuperación en 2 minutos = pulso al terminar − pulso 2 minutos después</code>
<p>En el estudio de Cole y colaboradores (New England Journal of Medicine, 1999), una bajada de 12 latidos o menos en el primer minuto, con recuperación andando suave, se asoció con más riesgo cardiovascular. Si te paras del todo el pulso baja más rápido y se suele usar como límite 18 lpm; a los 2 minutos se considera baja una recuperación de 22 lpm o menos. Las franjas de "buena" y "muy buena" son orientativas.</p>
<h2>Ejemplo</h2>
<p>Si terminas una serie intensa a 170 lpm y al minuto, andando, estás a 145, la recuperación es de <strong>25 lpm</strong> (un 14,7 %): una recuperación buena.</p>
<h2>Cómo interpretarlo</h2>
<p>Compárate sobre todo contigo mismo: si con el mismo esfuerzo tu recuperación mejora con las semanas, tu forma física está mejorando; si empeora de golpe, puede ser cansancio acumulado, falta de sueño, deshidratación o el inicio de una enfermedad. Mide siempre de la misma forma, tras un esfuerzo parecido. Este cálculo no sirve para diagnosticar nada: si tienes síntomas como dolor en el pecho, mareo o palpitaciones, consulta con un médico.</p>
""",
        "faq": [
            ("¿Cuánto debe bajar el pulso en un minuto después del ejercicio?", "Más de 12 latidos si sigues andando suave (más de 18 si te paras del todo). En personas en forma suele bajar 25 latidos o más."),
            ("¿Cómo se mide la frecuencia cardíaca de recuperación?", "Tras un esfuerzo intenso de varios minutos, mide el pulso justo al parar y otra vez al minuto exacto, con un pulsómetro o contando los latidos de 15 segundos y multiplicando por 4."),
            ("¿Se puede mejorar la recuperación cardíaca?", "Sí: con entrenamiento aeróbico regular, buen descanso e hidratación suele mejorar en pocas semanas."),
        ],
        "relacionadas": ["zonas-frecuencia-cardiaca", "test-rockport", "vo2max-cooper"],
    },
    {
        "slug": "indice-ruffier-dickson",
        "titulo": "Test de Ruffier-Dickson: índice de resistencia cardíaca",
        "titulo_seo": "Test de Ruffier-Dickson: calcula el índice de Ruffier y de Dickson con 30 sentadillas",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el índice de Ruffier y el de Dickson con tu pulso en reposo, tras 30 sentadillas y al minuto de recuperación, con su valoración.",
        "palabras": ["test de ruffier", "indice de ruffier", "test ruffier dickson", "calcular indice de ruffier", "prueba de ruffier sentadillas", "indice de dickson"],
        "intro": "Mide el pulso en reposo (P0). Haz 30 sentadillas completas en 45 segundos y mide el pulso justo al terminar (P1). Descansa sentado y vuelve a medirlo al minuto (P2).",
        "campos": [
            {"id": "p0", "etiqueta": "Pulso en reposo (P0)", "valor": 70, "paso": 1, "min": 0, "unidad": "lpm"},
            {"id": "p1", "etiqueta": "Pulso al terminar las 30 sentadillas (P1)", "valor": 120, "paso": 1, "min": 0, "unidad": "lpm"},
            {"id": "p2", "etiqueta": "Pulso al minuto de recuperación (P2)", "valor": 80, "paso": 1, "min": 0, "unidad": "lpm"},
        ],
        "calculo": r"""
var p0 = +v.p0, p1 = +v.p1, p2 = +v.p2;
if (!(p0 > 0 && p1 > 0 && p2 > 0)) return "Pon los tres pulsos.";
if (p1 < p0) return "El pulso tras las sentadillas debería ser mayor que en reposo: revisa los datos.";
var ir = (p0 + p1 + p2 - 200) / 10, id = ((p1 - 70) + 2 * (p2 - p0)) / 10, a, b;
a = ir < 0 ? "Excelente" : ir < 5 ? "Muy buena" : ir < 10 ? "Buena" : ir < 15 ? "Media" : "Insuficiente";
b = id < 0 ? "Excelente" : id < 2 ? "Muy buena" : id < 4 ? "Buena" : id < 6 ? "Media" : id < 8 ? "Débil" : id < 10 ? "Muy débil" : "Mala";
return [["Índice de Ruffier", ir, "num"], ["Valoración (Ruffier)", a, "texto"], ["Índice de Dickson", id, "num"], ["Valoración (Dickson)", b, "texto"],
        ["Subida del pulso con el esfuerzo (lpm)", p1 - p0, "int"], ["Bajada en el minuto de recuperación (lpm)", p1 - p2, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El test de Ruffier-Dickson mide cómo responde el corazón a un esfuerzo corto y cómo se recupera. Se usa mucho en educación física y en reconocimientos deportivos porque solo hace falta un reloj. Con los tres pulsos se calculan dos índices:</p>
<code class="formula">índice de Ruffier = (P0 + P1 + P2 − 200) ÷ 10<br>índice de Dickson = [(P1 − 70) + 2 × (P2 − P0)] ÷ 10</code>
<p>El de Dickson da más peso a la recuperación: cuanto más se acerca P2 al pulso de reposo, mejor sale.</p>
<table><tr><th>Índice de Ruffier</th><th>Valoración</th></tr><tr><td>Menos de 0</td><td>Excelente</td></tr><tr><td>0 a 5</td><td>Muy buena</td></tr><tr><td>5 a 10</td><td>Buena</td></tr><tr><td>10 a 15</td><td>Media</td></tr><tr><td>Más de 15</td><td>Insuficiente</td></tr></table>
<h2>Ejemplo</h2>
<p>Con 70 lpm en reposo, 120 tras las sentadillas y 80 al minuto, el índice de Ruffier es (70 + 120 + 80 − 200) ÷ 10 = <strong>7</strong>, una adaptación buena. El de Dickson es [(120 − 70) + 2 × (80 − 70)] ÷ 10 = <strong>7</strong>, débil, porque al minuto el pulso aún está 10 latidos por encima del de reposo.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una prueba orientativa de la forma física, no un diagnóstico. Para que sirva para compararte, hazla siempre igual: sentadillas completas al ritmo de una cada 1,5 segundos, pulso en reposo medido tras unos minutos tumbado o sentado y el mismo momento del día. Si notas dolor en el pecho, mareo o falta de aire anormal, para y consulta con un médico.</p>
""",
        "faq": [
            ("¿Cómo se hace el test de Ruffier?", "Se mide el pulso en reposo, se hacen 30 sentadillas en 45 segundos, se mide el pulso al terminar y otra vez al minuto, en reposo."),
            ("¿Qué es un buen índice de Ruffier?", "Por debajo de 5 se considera muy bueno y por debajo de 0, excelente. Entre 10 y 15 es una adaptación media al esfuerzo."),
            ("¿En qué se diferencia el índice de Dickson?", "En que tiene más en cuenta cuánto tarda el pulso en volver al de reposo, así que penaliza más una recuperación lenta."),
        ],
        "relacionadas": ["frecuencia-cardiaca-recuperacion", "test-rockport", "vo2max-cooper", "zonas-frecuencia-cardiaca"],
    },
    {
        "slug": "test-course-navette",
        "titulo": "Test de Course Navette: VO2 máx según el palier alcanzado",
        "titulo_seo": "Course Navette: calcula tu VO2 máx con el palier y la edad (test de Léger)",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el VO2 máx estimado con el test de Course Navette (Léger, 20 m) según el último palier completado y la edad, con la velocidad y la distancia recorrida.",
        "palabras": ["course navette", "test course navette vo2max", "calcular vo2 max course navette", "test de leger", "test de la bip", "course navette palier", "test 20 metros ida y vuelta"],
        "intro": "Pon el último palier (minuto) que completaste en el test de ida y vuelta de 20 m y tu edad. Si llegaste a la mitad de un palier, puedes poner medio (por ejemplo, 7,5).",
        "campos": [
            {"id": "pal", "etiqueta": "Último palier completado", "valor": 7, "paso": 0.5, "min": 0, "max": 21},
            {"id": "e", "etiqueta": "Edad", "valor": 16, "paso": 1, "min": 6, "max": 99, "unidad": "años"},
        ],
        "calculo": r"""
var pal = +v.pal, e = Math.round(+v.e);
if (!(pal >= 1 && pal <= 21)) return "Pon un palier entre 1 y 21.";
if (!(e >= 6)) return "El test está validado a partir de los 6 años.";
var vel = 8 + 0.5 * pal, vo2 = e >= 18 ? -24.4 + 6 * vel : 31.025 + 3.238 * vel - 3.248 * e + 0.1536 * vel * e;
var dist = 0, full = Math.floor(pal);
for (var k = 1; k <= full; k++) dist += (8 + 0.5 * k) * 1000 / 60;
dist += (pal - full) * (8 + 0.5 * (full + 1)) * 1000 / 60;
return [["VO2 máx estimado (ml/kg/min)", vo2, "num"], ["Velocidad del último palier (km/h)", vel, "num"],
        ["Distancia recorrida aproximada (m)", Math.round(dist / 20) * 20, "int"], ["Idas y vueltas de 20 m (aprox.)", Math.round(dist / 20), "int"],
        ["Duración de la prueba (minutos)", pal, "num"],
        ["Fórmula usada", e >= 18 ? "Léger (1988) para adultos" : "Léger (1988) para niños y adolescentes de 6 a 17 años", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En el test de Course Navette se corre de ida y vuelta entre dos líneas separadas 20 m, siguiendo unos pitidos que marcan el ritmo. Se empieza a 8,5 km/h y la velocidad sube 0,5 km/h cada minuto (cada palier), hasta que no se llega a la línea a tiempo. Con la velocidad del último palier se estima el consumo máximo de oxígeno con las ecuaciones de Léger y colaboradores (1988):</p>
<code class="formula">velocidad (km/h) = 8 + 0,5 × palier<br>de 6 a 17 años: VO2 máx = 31,025 + 3,238 × V − 3,248 × edad + 0,1536 × V × edad<br>adultos: VO2 máx = 6 × V − 24,4</code>
<h2>Ejemplo</h2>
<p>Una persona de 16 años que completa el palier 7 llega a 11,5 km/h. Su VO2 máx estimado es 31,025 + 3,238 × 11,5 − 3,248 × 16 + 0,1536 × 11,5 × 16 = <strong>44,6 ml/kg/min</strong>. Un adulto que llega al palier 9 (12,5 km/h) tendría 6 × 12,5 − 24,4 = 50,6 ml/kg/min.</p>
<h2>Cómo interpretarlo</h2>
<p>El VO2 máx indica la capacidad aeróbica: cuanto más alto, mejor resistencia. Es una estimación: el resultado real depende también de la técnica en los giros, la motivación y el calzado. Para comparar tus progresos, haz el test siempre en el mismo sitio y con la misma grabación. Los baremos de notas de educación física cambian según el centro y la comunidad: consulta los de tu profesor.</p>
""",
        "faq": [
            ("¿Cuánto dura cada palier de la Course Navette?", "Un minuto. En cada palier la velocidad sube 0,5 km/h, así que hay que hacer más idas y vueltas en el mismo tiempo."),
            ("¿Qué es un buen resultado en la Course Navette?", "Depende mucho de la edad y el sexo, así que lo mejor es mirar el VO2 máx o el baremo de tu centro. Como orientación muy general, en adolescentes llegar al palier 8-10 suele ser un buen nivel."),
            ("¿Es lo mismo la Course Navette que el test de la bip?", "Sí: es el mismo test de 20 m de ida y vuelta con pitidos, también llamado test de Léger o beep test."),
        ],
        "relacionadas": ["vo2max-cooper", "test-rockport", "indice-ruffier-dickson", "vam-test-pista"],
    },
{
        "slug": "indice-harvard-step-test",
        "titulo": "Test del escalón de Harvard: índice de forma física",
        "titulo_seo": "Test de Harvard (step test): calcula tu índice de forma física con el pulso",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el índice de forma física del test del escalón de Harvard con la duración y el pulso de recuperación, en su versión completa o corta.",
        "palabras": ["test de harvard", "harvard step test", "test del escalon", "indice de harvard", "calcular indice harvard", "step test formula", "prueba del escalon de harvard"],
        "intro": "Sube y baja un escalón de unos 50 cm a 30 subidas por minuto durante 5 minutos (o hasta que no puedas seguir el ritmo). Siéntate y cuenta el pulso durante 30 segundos en los momentos que se indican.",
        "campos": [
            {"id": "t", "etiqueta": "Tiempo que aguantaste subiendo", "valor": 300, "paso": 1, "min": 1, "max": 300, "unidad": "segundos"},
            {"id": "f", "etiqueta": "Versión del test", "tipo": "opciones", "valor": "larga", "opciones": [("larga", "Completa: tres recuentos de pulso"), ("corta", "Corta: un recuento de pulso")]},
            {"id": "p1", "etiqueta": "Latidos contados de 1:00 a 1:30 min", "valor": 80, "paso": 1, "min": 0, "unidad": "latidos"},
            {"id": "p2", "etiqueta": "Latidos contados de 2:00 a 2:30 min", "valor": 70, "paso": 1, "min": 0, "unidad": "latidos", "segun": {"f": {"corta": None}}},
            {"id": "p3", "etiqueta": "Latidos contados de 3:00 a 3:30 min", "valor": 60, "paso": 1, "min": 0, "unidad": "latidos", "segun": {"f": {"corta": None}}},
        ],
        "calculo": r"""
var t = +v.t, p1 = +v.p1, p2 = +v.p2, p3 = +v.p3, i, val;
if (!(t > 0 && t <= 300)) return "Pon un tiempo entre 1 y 300 segundos.";
if (!(p1 > 0)) return "Pon los latidos contados.";
if (v.f === "larga") {
  if (!(p2 > 0 && p3 > 0)) return "Pon los tres recuentos de pulso.";
  i = 100 * t / (2 * (p1 + p2 + p3));
  val = i >= 90 ? "Excelente" : i >= 80 ? "Buena" : i >= 65 ? "Media" : i >= 55 ? "Por debajo de la media" : "Baja";
  return [["Índice de Harvard", i, "num"], ["Valoración", val, "texto"], ["Suma de los tres recuentos", p1 + p2 + p3, "int"], ["Pulso medio en la recuperación (lpm)", (p1 + p2 + p3) * 2 / 3, "num"]];
}
i = 100 * t / (5.5 * p1);
val = i > 80 ? "Buena" : i >= 50 ? "Media" : "Baja";
return [["Índice de Harvard (versión corta)", i, "num"], ["Valoración", val, "texto"], ["Pulso de 1:00 a 1:30 (lpm)", p1 * 2, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El test del escalón de Harvard (Brouha, 1943) mide la capacidad cardiovascular por lo rápido que baja el pulso tras un esfuerzo. Se sube y se baja un escalón de unos 50 cm (20 pulgadas; 40 cm en algunas adaptaciones para mujeres) a 30 ciclos por minuto durante 5 minutos como máximo. Después, sentado, se cuentan los latidos durante 30 segundos:</p>
<code class="formula">versión completa: índice = 100 × segundos ÷ (2 × (P1 + P2 + P3))<br>versión corta: índice = 100 × segundos ÷ (5,5 × P1)</code>
<p>P1, P2 y P3 son los latidos contados entre 1:00 y 1:30, 2:00 y 2:30, y 3:00 y 3:30 minutos después de parar.</p>
<table><tr><th>Índice (versión completa)</th><th>Valoración</th></tr><tr><td>90 o más</td><td>Excelente</td></tr><tr><td>80 a 89</td><td>Buena</td></tr><tr><td>65 a 79</td><td>Media</td></tr><tr><td>55 a 64</td><td>Por debajo de la media</td></tr><tr><td>Menos de 55</td><td>Baja</td></tr></table>
<h2>Ejemplo</h2>
<p>Si aguantas los 5 minutos (300 s) y cuentas 80, 70 y 60 latidos, el índice es 100 × 300 ÷ (2 × 210) = <strong>71,4</strong>, una forma física media. Con la versión corta y solo el primer recuento: 100 × 300 ÷ (5,5 × 80) = 68,2.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más rápido vuelve el pulso a la normalidad, mayor es el índice y mejor la forma aeróbica. Es una prueba sencilla y orientativa: el resultado depende de la altura del escalón respecto a tu estatura y de que mantengas bien el ritmo (usa un metrónomo a 120 golpes por minuto: un paso por golpe). Si notas dolor en el pecho, mareo o falta de aire anormal, para.</p>
""",
        "faq": [
            ("¿Cómo se hace el test de Harvard?", "Se sube y baja un escalón de unos 50 cm a 30 subidas por minuto durante 5 minutos. Luego, sentado, se cuenta el pulso 30 segundos al minuto, a los dos y a los tres minutos de parar."),
            ("¿Qué es un buen resultado en el test de Harvard?", "En la versión completa, 80 o más es una forma física buena y 90 o más, excelente. Por debajo de 55 es baja."),
            ("¿Qué pasa si no aguanto los 5 minutos?", "Se apunta el tiempo que has aguantado siguiendo el ritmo y se usa en la fórmula. El índice saldrá más bajo."),
        ],
        "relacionadas": ["indice-ruffier-dickson", "frecuencia-cardiaca-recuperacion", "test-rockport", "vo2max-cooper"],
    },
{
        "slug": "potencia-anaerobica-margaria-kalamen",
        "titulo": "Test de Margaria-Kalamen: potencia anaeróbica en vatios",
        "titulo_seo": "Test de Margaria-Kalamen: calcula tu potencia anaeróbica subiendo escaleras",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la potencia anaeróbica en vatios y en vatios por kilo con el test de escaleras de Margaria-Kalamen, según tu peso, los escalones y el tiempo.",
        "palabras": ["test de margaria kalamen", "margaria kalamen", "potencia anaerobica escaleras", "test de escaleras potencia", "calcular potencia anaerobica", "test margaria", "potencia anaerobica aláctica"],
        "intro": "Coge carrerilla de 6 metros y sube la escalera de tres en tres escalones lo más rápido que puedas. Se cronometra el tiempo entre que pisas el escalón 3 y el escalón 9.",
        "campos": [
            {"id": "m", "etiqueta": "Peso corporal", "valor": 75, "paso": 0.1, "min": 1, "unidad": "kg"},
            {"id": "e", "etiqueta": "Altura de cada escalón", "valor": 17.5, "paso": 0.1, "min": 1, "unidad": "cm"},
            {"id": "t", "etiqueta": "Tiempo del escalón 3 al 9", "valor": 0.55, "paso": 0.01, "min": 0.01, "unidad": "segundos"},
        ],
        "calculo": r"""
var m = +v.m, e = +v.e, t = +v.t;
if (!(m > 0 && e > 0 && t > 0)) return "Pon el peso, la altura del escalón y el tiempo.";
var h = 6 * e / 100, P = m * 9.81 * h / t;
return [["Potencia anaeróbica (W)", P, "num"], ["Potencia por kilo (W/kg)", P / m, "num"], ["Potencia en kg·m/s", m * h / t, "num"],
        ["Altura subida entre los escalones 3 y 9 (m)", h, "num"], ["Velocidad vertical (m/s)", h / t, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El test de Margaria-Kalamen (Margaria, 1966, modificado por Kalamen en 1968) mide la potencia anaeróbica aláctica: la que dan las piernas en un esfuerzo explosivo de pocos segundos. Tras una carrera de 6 m, se sube una escalera de tres en tres escalones y se mide el tiempo entre el escalón 3 y el 9, que suele estar entre 0,4 y 0,8 segundos. La potencia es el trabajo de subir el cuerpo esa altura dividido entre el tiempo:</p>
<code class="formula">altura = 6 escalones × altura de cada escalón<br>potencia (W) = peso (kg) × 9,81 × altura (m) ÷ tiempo (s)</code>
<h2>Ejemplo</h2>
<p>Una persona de 75 kg en una escalera de escalones de 17,5 cm sube 6 × 0,175 = 1,05 m entre el escalón 3 y el 9. Si tarda 0,55 s, su potencia es 75 × 9,81 × 1,05 ÷ 0,55 = <strong>1.405 W</strong>, es decir, 18,7 W/kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más corto el tiempo, mayor la potencia. Los vatios por kilo permiten comparar a personas de distinto peso; los velocistas y saltadores bien entrenados sacan mucho más que la media. Para medir bien el tiempo se usan células fotoeléctricas o alfombras de contacto: con un cronómetro de mano el error puede ser de una décima, que cambia mucho el resultado. Haz varios intentos con descanso completo y quédate con el mejor. Es una prueba muy explosiva: calienta bien antes.</p>
""",
        "faq": [
            ("¿Cómo se hace el test de Margaria-Kalamen?", "Se toma carrerilla de 6 metros y se sube una escalera de tres en tres escalones a la máxima velocidad. Se mide el tiempo entre el escalón 3 y el 9."),
            ("¿Qué mide el test de Margaria-Kalamen?", "La potencia anaeróbica aláctica, la que se usa en esfuerzos explosivos de menos de 10 segundos, como un sprint o un salto."),
            ("¿Cuánto mide un escalón en el test?", "El test original usa escalones de unos 17,5 cm, pero puedes usar cualquier escalera midiendo la altura de los escalones."),
        ],
        "relacionadas": ["salto-vertical-potencia", "rast-test-anaerobico", "indice-fatiga-sprint", "vatios-por-kilo"],
    },
    {
        "slug": "creatina-dosis-peso",
        "titulo": "Dosis de creatina según tu peso: carga y mantenimiento",
        "titulo_seo": "Calculadora de creatina: cuántos gramos tomar al día según el peso, con o sin fase de carga",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula cuántos gramos de creatina monohidrato tomar al día según tu peso, con fase de carga o sin ella, y cuántos días te dura el bote.",
        "palabras": ["dosis creatina", "cuanta creatina tomar", "creatina por kilo", "fase de carga creatina", "creatina mantenimiento", "creatina gramos al dia", "cuanto dura un bote de creatina"],
        "intro": "Pon tu peso, elige si quieres hacer fase de carga y cuántos gramos trae tu bote de creatina monohidrato. Las dosis son las de referencia para adultos sanos.",
        "campos": [
            {"id": "kg", "etiqueta": "Peso corporal", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "modo", "etiqueta": "Cómo quieres empezar", "tipo": "opciones", "valor": "carga",
             "opciones": [("carga", "Con fase de carga (5 días)"), ("sin", "Sin fase de carga (dosis diaria desde el principio)")]},
            {"id": "bote", "etiqueta": "Gramos que trae el bote", "valor": 300, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
var kg = +v.kg, b = +v.bote || 0;
if (!(kg >= 30 && kg <= 250)) return "Pon un peso entre 30 y 250 kg.";
var mant = Math.min(5, Math.max(2, 0.03 * kg)), r = [];
if (v.modo === "carga") {
  var carga = 0.3 * kg, total = carga * 5;
  r.push(["Fase de carga: gramos al día durante 5 días", carga, "num"]);
  r.push(["Repartidos en 4 tomas de (g)", carga / 4, "num"]);
  r.push(["Después, mantenimiento al día (g)", mant, "num"]);
  if (b > 0) {
    if (b <= total) r.push(["Duración del bote", "No llega para la fase de carga completa", "texto"]);
    else r.push(["Días que te dura el bote", Math.floor(5 + (b - total) / mant), "dias"]);
  }
} else {
  var d = Math.max(3, mant);
  r.push(["Dosis diaria (g)", d, "num"]);
  r.push(["Días hasta llenar los depósitos del músculo (aprox.)", 28, "dias"]);
  if (b > 0) r.push(["Días que te dura el bote", Math.floor(b / d), "dias"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La creatina monohidrato es uno de los suplementos deportivos más estudiados. Sirve para llenar los depósitos de creatina del músculo, lo que ayuda en esfuerzos cortos e intensos como las series de pesas o los sprints. Según la NSCA (National Strength and Conditioning Association), la fase de carga es de unos 0,3 g por kilo de peso al día (unos 20 g) repartidos en cuatro tomas durante 2 a 7 días, y el mantenimiento, de 0,03 g por kilo (de 2 a 5 g al día). Sin fase de carga, unos 3 g al día llenan los depósitos en unas cuatro semanas, según la posición de la International Society of Sports Nutrition (ISSN) de 2017:</p>
<code class="formula">carga = 0,3 g × kg al día, 5 días, en 4 tomas<br>mantenimiento = 0,03 g × kg al día (entre 2 y 5 g)<br>sin carga = 3 g al día como mínimo</code>
<h2>Ejemplo</h2>
<p>Una persona de 75 kg que hace fase de carga toma <strong>22,5 g al día</strong> durante 5 días, en cuatro tomas de unos 5,6 g. Después pasa a 2,25 g al día. Un bote de 300 g le dura 5 días de carga (112,5 g) más 83 días de mantenimiento: 88 días en total. Sin fase de carga, con 3 g al día, el bote le dura 100 días.</p>
<h2>Cómo interpretarlo</h2>
<p>La fase de carga solo sirve para notar el efecto antes; al cabo de un mes el resultado es el mismo. Es normal ganar uno o dos kilos de peso las primeras semanas por el agua que retiene el músculo. Estas dosis son para adultos sanos: si tienes una enfermedad de los riñones, tomas medicación o eres menor de edad, consulta antes con tu médico. Elige productos con certificado de pureza.</p>
""",
        "faq": [
            ("¿Es necesario hacer la fase de carga de creatina?", "No. La carga llena los depósitos en menos de una semana, pero tomando de 3 a 5 g al día se llega al mismo nivel en unas cuatro semanas, con menos molestias de estómago."),
            ("¿Cuándo es mejor tomar la creatina?", "Lo importante es tomarla todos los días. Muchos la toman después de entrenar con algo de comida, pero el momento influye poco."),
            ("¿Hay que descansar de la creatina?", "No hace falta hacer ciclos. Si la dejas, los depósitos del músculo vuelven a su nivel normal en unas semanas."),
        ],
        "relacionadas": ["proteina-deportistas", "hidratacion-deporte", "una-repeticion-maxima", "cafeina-diaria"],
    },
    {
        "slug": "test-cooper-natacion",
        "titulo": "Test de Cooper nadando (12 minutos): tu nivel",
        "titulo_seo": "Test de Cooper de natación de 12 minutos: nivel según la distancia, la edad y el sexo",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu nivel en el test de Cooper de natación: la distancia que nadas en 12 minutos comparada con las tablas de Cooper por edad y sexo.",
        "palabras": ["test de cooper natacion", "cooper nadando 12 minutos", "test 12 minutos natacion", "baremo cooper natacion", "tabla test cooper piscina", "prueba de natacion 12 minutos"],
        "intro": "Nada todo lo que puedas durante 12 minutos, con el estilo que quieras y descansando si lo necesitas. Apunta la distancia total y compárala con las tablas de Kenneth Cooper.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia nadada en 12 minutos", "valor": 550, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la distancia", "tipo": "opciones", "valor": "m", "opciones": [("m", "Metros"), ("yd", "Yardas")]},
            {"id": "e", "etiqueta": "Edad", "valor": 30, "paso": 1, "min": 13, "unidad": "años"},
            {"id": "s", "etiqueta": "Sexo", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
        ],
        "calculo": r"""
var d = +v.d, e = +v.e;
if (!(d > 0)) return "Pon la distancia nadada.";
if (!(e >= 13)) return "Las tablas de Cooper empiezan a los 13 años.";
var yd = v.u === "yd" ? d : d / 0.9144;
var g = e < 20 ? 0 : e < 30 ? 1 : e < 40 ? 2 : e < 50 ? 3 : e < 60 ? 4 : 5;
// límites inferiores de Malo, Normal, Bueno y Excelente, en yardas
var H = [[500,600,700,800],[400,500,600,700],[350,450,550,650],[300,400,500,600],[250,350,450,550],[250,300,400,500]];
var M = [[400,500,600,700],[300,400,500,600],[250,350,450,550],[200,300,400,500],[150,250,350,450],[150,200,300,400]];
var t = (v.s === "m" ? M : H)[g];
var niv = ["Muy malo", "Malo", "Normal", "Bueno", "Excelente"], k = 0;
while (k < 4 && yd >= t[k]) k++;
var r = [["Nivel", niv[k], "texto"], ["Distancia en metros", yd * 0.9144, "num"], ["Distancia en yardas", yd, "num"],
         ["Ritmo medio por 100 m", (720 / (yd * 0.9144) * 100 / 60).toFixed(2).replace(".", ",") + " min", "texto"]];
if (k < 4) r.push(["Metros que faltan para el siguiente nivel", Math.max(0, t[k] * 0.9144 - yd * 0.9144), "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El test de natación de 12 minutos lo propuso Kenneth Cooper como alternativa al de carrera para medir la forma aeróbica. Las tablas originales (Cooper, <em>The Aerobics Program for Total Well-Being</em>, 1982) están en yardas, así que la calculadora pasa los metros a yardas (1 yarda = 0,9144 m) y busca tu nivel según la edad y el sexo. Por ejemplo, para un hombre de 20 a 29 años:</p>
<ul>
<li>Excelente: más de 700 yardas (unos 640 m)</li>
<li>Bueno: de 600 a 699 yardas (549-639 m)</li>
<li>Normal: de 500 a 599 yardas (457-548 m)</li>
<li>Malo: de 400 a 499 yardas (366-456 m)</li>
<li>Muy malo: menos de 400 yardas</li>
</ul>
<h2>Ejemplo</h2>
<p>Un hombre de 30 años que nada 550 m recorre 550 ÷ 0,9144 = 601 yardas. En su grupo (30-39 años) el nivel bueno va de 550 a 649 yardas, así que su resultado es <strong>bueno</strong>, a 44 m del excelente (650 yardas, 594 m).</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado depende mucho de la técnica: un nadador con mala técnica puede estar en buena forma y sacar poca distancia. Por eso Cooper recomendaba este test sobre todo a quienes ya nadan con regularidad. Hazlo en piscina, después de calentar, y repítelo cada pocos meses para ver tu evolución.</p>
""",
        "faq": [
            ("¿Cómo se hace el test de Cooper en natación?", "Se nada durante 12 minutos seguidos en piscina, con cualquier estilo y parando si hace falta. Se cuenta la distancia total."),
            ("¿Cuántos metros son un buen resultado?", "Para un hombre de 20 a 29 años, más de 549 m es bueno y más de 640 m, excelente. Para una mujer de la misma edad, más de 457 m es bueno y más de 549 m, excelente."),
            ("¿Sirve para calcular el VO2 máx?", "No hay una fórmula de VO2 máx tan fiable como la del test de carrera, porque la técnica influye mucho. Las tablas solo dan el nivel."),
        ],
        "relacionadas": ["vo2max-cooper", "ritmo-natacion", "css-natacion", "swolf-natacion"],
    },
    {
        "slug": "tiempo-reaccion-regla-caida",
        "titulo": "Tiempo de reacción con la prueba de la regla",
        "titulo_seo": "Prueba de la regla que cae: tiempo de reacción según los centímetros",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu tiempo de reacción con la prueba de la regla que cae: pon los centímetros que ha bajado antes de atraparla y sale el tiempo en milisegundos.",
        "palabras": ["tiempo de reaccion regla", "prueba de la regla", "test de la regla tiempo de reaccion", "ruler drop test", "calcular tiempo de reaccion", "tiempo de reaccion cm a segundos"],
        "intro": "Otra persona sujeta una regla vertical con el cero entre tus dedos y la suelta sin avisar. Atrápala lo antes posible y apunta los centímetros que ha caído. Haz varios intentos y pon la media.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia que ha caído la regla", "valor": 20, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
var d = +v.d;
if (!(d > 0)) return "Pon los centímetros que ha caído la regla.";
var t = Math.sqrt(2 * d / 100 / 9.81);
var n = t < 0.15 ? "Muy rápido" : t < 0.2 ? "Rápido" : t < 0.25 ? "Normal" : t < 0.3 ? "Algo lento" : "Lento";
return [["Tiempo de reacción (milisegundos)", t * 1000, "num"], ["Tiempo de reacción (segundos)", t, "num"],
        ["Valoración orientativa", n, "texto"], ["Velocidad de la regla al atraparla (km/h)", 9.81 * t * 3.6, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La regla cae en caída libre, así que la distancia que recorre crece con el cuadrado del tiempo. Despejando el tiempo de la fórmula de la caída libre:</p>
<code class="formula">d = ½ × g × t²  →  t = √(2 × d ÷ g), con g = 9,81 m/s² y d en metros</code>
<h2>Ejemplo</h2>
<p>Si atrapas la regla a los 20 cm, tu tiempo de reacción es √(2 × 0,20 ÷ 9,81) = 0,202 s, es decir, <strong>202 milisegundos</strong>. Si cae 10 cm, son 143 ms, y si cae 30 cm, 247 ms.</p>
<h2>Cómo interpretarlo</h2>
<p>El tiempo de reacción a un estímulo visual de un adulto suele estar entre 0,2 y 0,25 segundos; los deportistas entrenados bajan de 0,2. La valoración es orientativa. Para que el resultado sea fiable, haz al menos cinco intentos, descarta el mejor y el peor, y que la otra persona varíe el momento en que suelta la regla para que no puedas adivinarlo. Con una regla de 30 cm no se pueden medir tiempos de más de 0,25 s.</p>
""",
        "faq": [
            ("¿Cuál es un buen tiempo de reacción?", "Por debajo de 0,2 segundos (unos 20 cm en la prueba de la regla) es rápido. La media de un adulto está entre 0,2 y 0,25 s."),
            ("¿Se puede mejorar el tiempo de reacción?", "Algo, con práctica, descanso y buena concentración. El cansancio, el sueño y el alcohol lo empeoran mucho."),
            ("¿Por qué la regla da el tiempo?", "Porque todo objeto en caída libre recorre la misma distancia en el mismo tiempo, sin importar su peso, si se desprecia el rozamiento del aire."),
        ],
        "relacionadas": ["salto-vertical-potencia", "indice-fatiga-sprint", "test-course-navette"],
    },
    {
        "slug": "test-balke-15-minutos",
        "titulo": "Test de Balke de 15 minutos: VO2 máx",
        "titulo_seo": "Test de Balke de 15 minutos corriendo: calcula tu VO2 máx con la distancia",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu VO2 máx con el test de Balke: corre 15 minutos lo más lejos posible y pon la distancia. Te da el consumo de oxígeno y tu ritmo medio.",
        "palabras": ["test de balke", "balke 15 minutos", "test balke vo2max", "formula balke", "prueba de 15 minutos corriendo", "calcular vo2 max corriendo"],
        "intro": "Calienta bien y corre durante 15 minutos a la máxima velocidad que puedas mantener, mejor en una pista de atletismo. Apunta los metros recorridos.",
        "campos": [
            {"id": "d", "etiqueta": "Distancia recorrida en 15 minutos", "valor": 3200, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var d = +v.d;
if (!(d > 0)) return "Pon los metros recorridos en 15 minutos.";
var mmin = d / 15, vo2 = 0.172 * (mmin - 133) + 33.3;
if (vo2 <= 0) return "La distancia es demasiado corta para aplicar la fórmula.";
var ritmo = 15 / (d / 1000), mm = Math.floor(ritmo), ss = Math.round((ritmo - mm) * 60);
if (ss === 60) { mm++; ss = 0; }
return [["VO2 máx estimado (ml/kg/min)", vo2, "num"], ["Velocidad media (m/min)", mmin, "num"],
        ["Velocidad media (km/h)", mmin * 0.06, "num"], ["Ritmo medio por kilómetro", mm + ":" + (ss < 10 ? "0" : "") + ss + " min/km", "texto"],
        ["METs máximos aproximados", vo2 / 3.5, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Bruno Balke propuso en 1963 una prueba de campo en la que se corre durante 15 minutos. A partir de la velocidad media en metros por minuto, el consumo máximo de oxígeno se estima con su fórmula:</p>
<code class="formula">velocidad (m/min) = distancia (m) ÷ 15<br>VO2 máx (ml/kg/min) = 0,172 × (velocidad − 133) + 33,3</code>
<h2>Ejemplo</h2>
<p>Si recorres 3.200 m en 15 minutos, tu velocidad media es 213,3 m/min (12,8 km/h, a 4:41 min/km). El VO2 máx sale de 0,172 × (213,3 − 133) + 33,3 = <strong>47,1 ml/kg/min</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Como referencia, un adulto sedentario suele estar entre 30 y 40 ml/kg/min, una persona activa entre 40 y 50 y los fondistas de nivel superan los 60. La fórmula supone que vas al máximo y a ritmo constante: si sales demasiado rápido y te hundes, el resultado será menor que tu valor real. Es una estimación de campo; para un valor exacto hace falta una prueba de esfuerzo con análisis de gases.</p>
""",
        "faq": [
            ("¿En qué se diferencia del test de Cooper?", "El de Cooper dura 12 minutos y el de Balke 15. Los dos estiman el VO2 máx con la distancia recorrida, pero con fórmulas distintas."),
            ("¿Qué es un buen resultado en el test de Balke?", "Más de 3.400 m (VO2 máx de unos 50) es un nivel muy bueno para un adulto aficionado; menos de 2.400 m indica una forma aeróbica baja."),
            ("¿Dónde conviene hacerlo?", "En una pista de atletismo de 400 m o un circuito llano y medido, sin viento fuerte y después de calentar 10 minutos."),
        ],
        "relacionadas": ["vo2max-cooper", "vdot-daniels", "test-rockport", "test-course-navette"],
    },
    {
        "slug": "test-wingate-potencia",
        "titulo": "Test de Wingate: potencia pico, media e índice de fatiga",
        "titulo_seo": "Calculadora del test de Wingate: potencia pico, media, mínima e índice de fatiga",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula la potencia pico, la potencia media y el índice de fatiga del test de Wingate de 30 segundos en cicloergómetro a partir de las vueltas del pedal.",
        "palabras": ["test de wingate", "wingate potencia", "calcular wingate", "potencia anaerobica bicicleta", "indice de fatiga wingate", "wingate 30 segundos", "test anaerobico cicloergometro"],
        "intro": "Pon tu peso, la carga del freno (normalmente el 7,5 % del peso corporal), las vueltas del pedal en los mejores 5 segundos, en los peores 5 segundos y en los 30 segundos de la prueba. Sirve para cicloergómetros de tipo Monark, que avanzan 6 m por vuelta.",
        "campos": [
            {"id": "p", "etiqueta": "Peso corporal", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "c", "etiqueta": "Carga del freno", "valor": 7.5, "paso": "any", "min": 0, "unidad": "% del peso"},
            {"id": "vp", "etiqueta": "Vueltas en los mejores 5 segundos", "valor": 12, "paso": "any", "min": 0},
            {"id": "vm", "etiqueta": "Vueltas en los peores 5 segundos", "valor": 7, "paso": "any", "min": 0},
            {"id": "vt", "etiqueta": "Vueltas totales en 30 segundos", "valor": 58, "paso": "any", "min": 0},
            {"id": "m", "etiqueta": "Metros por vuelta del volante", "valor": 6, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var p = +v.p, c = +v.c, vp = +v.vp, vm = +v.vm, vt = +v.vt, m = +v.m;
if (!(p > 0 && c > 0 && vp > 0 && vt > 0 && m > 0)) return "Pon el peso, la carga y las vueltas.";
if (vm > vp) return "Las vueltas de los peores 5 segundos no pueden ser más que las de los mejores.";
var f = p * c / 100 * 9.81;
var pp = f * m * vp / 5, pm = f * m * vt / 30, pmin = f * m * vm / 5;
return [["Potencia pico (W)", pp, "num"], ["Potencia pico por kilo (W/kg)", pp / p, "num"],
        ["Potencia media (W)", pm, "num"], ["Potencia media por kilo (W/kg)", pm / p, "num"],
        ["Potencia mínima (W)", pmin, "num"], ["Índice de fatiga", pp > 0 ? (pp - pmin) / pp * 100 : 0, "pct"],
        ["Carga del freno (kg)", p * c / 100, "num"], ["Trabajo total (kJ)", f * m * vt / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El test de Wingate, desarrollado en el Instituto Wingate de Israel en los años 70, consiste en pedalear 30 segundos a tope contra una resistencia fija, normalmente de 0,075 kg por kilo de peso. En un cicloergómetro Monark cada vuelta del pedal mueve el volante 6 m, así que la potencia es la fuerza del freno por la distancia recorrida en cada tramo de tiempo:</p>
<code class="formula">fuerza (N) = peso × carga % ÷ 100 × 9,81<br>potencia (W) = fuerza × metros por vuelta × vueltas ÷ segundos<br>índice de fatiga = (potencia pico − mínima) ÷ potencia pico × 100</code>
<h2>Ejemplo</h2>
<p>Una persona de 75 kg con una carga del 7,5 % (5,63 kg, 55,2 N) que da 12 vueltas en los mejores 5 segundos tiene una potencia pico de 55,2 × 6 × 12 ÷ 5 = <strong>795 W</strong> (10,6 W/kg). Con 58 vueltas en total, la media es de 640 W, y con 7 vueltas en los peores 5 s el índice de fatiga es del 42 %.</p>
<h2>Cómo interpretarlo</h2>
<p>La potencia pico refleja la potencia anaeróbica (sobre todo la vía de los fosfágenos) y la media, la capacidad anaeróbica láctica. Un índice de fatiga alto es típico de velocistas, que salen muy fuerte pero caen mucho; los deportistas de resistencia suelen tener índices más bajos. Si tu bicicleta es de otra marca, cambia los metros por vuelta.</p>
""",
        "faq": [
            ("¿Qué carga se usa en el test de Wingate?", "La original es de 0,075 kg por kilo de peso corporal (7,5 %). En deportistas de potencia se suele subir al 9-10 %."),
            ("¿Qué es una buena potencia pico en Wingate?", "En hombres jóvenes activos suele estar entre 9 y 11 W/kg, y en mujeres entre 7 y 9 W/kg. Los velocistas de élite superan los 13 W/kg."),
            ("¿Qué indica el índice de fatiga?", "Cuánto cae la potencia del mejor al peor tramo de 5 segundos. Cuanto más alto, más rápido te fatigas."),
        ],
        "relacionadas": ["rast-test-anaerobico", "indice-fatiga-sprint", "potencia-anaerobica-margaria-kalamen", "vatios-por-kilo"],
    },
    {
        "slug": "test-yo-yo-intermitente",
        "titulo": "Test Yo-Yo de recuperación intermitente: VO2 máx",
        "titulo_seo": "Test Yo-Yo intermitente nivel 1 (Yo-Yo IR1): VO2 máx según la distancia",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Estima el VO2 máx con el test Yo-Yo de recuperación intermitente nivel 1 (IR1) a partir de los metros recorridos o del nivel y el tramo alcanzados.",
        "palabras": ["test yo yo", "yo-yo intermitente", "yo-yo ir1", "test yoyo vo2max", "yo yo test futbol", "yoyo recuperacion intermitente", "formula bangsbo yoyo"],
        "intro": "En el Yo-Yo IR1 se hacen idas y vueltas de 20 m al ritmo de los pitidos, con 10 segundos de recuperación trotando entre cada una. Pon la distancia total que has recorrido (la suele dar la aplicación o la hoja de resultados).",
        "campos": [
            {"id": "d", "etiqueta": "Distancia total recorrida", "valor": 1600, "paso": 40, "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var d = +v.d;
if (!(d > 0)) return "Pon los metros recorridos en el test.";
var vo2 = d * 0.0084 + 36.4;
return [["VO2 máx estimado (ml/kg/min)", vo2, "num"], ["Idas y vueltas de 40 m completadas", Math.floor(d / 40), "int"],
        ["METs máximos aproximados", vo2 / 3.5, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El test Yo-Yo de recuperación intermitente lo diseñó el fisiólogo danés Jens Bangsbo para deportes de equipo como el fútbol, en los que se alternan esfuerzos intensos y pausas. Cada repetición son 2 × 20 m a una velocidad que va subiendo, seguidos de 10 s de recuperación. El test acaba cuando fallas dos veces en llegar a tiempo. Bangsbo, Iaia y Krustrup (2008) dieron esta fórmula para el nivel 1:</p>
<code class="formula">VO2 máx (ml/kg/min) = distancia IR1 (m) × 0,0084 + 36,4</code>
<h2>Ejemplo</h2>
<p>Si recorres 1.600 m (40 repeticiones de 40 m), el VO2 máx estimado es 1.600 × 0,0084 + 36,4 = <strong>49,8 ml/kg/min</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>La fórmula solo sirve para el nivel 1 (IR1), no para el nivel 2 ni para el Yo-Yo de resistencia. El test mide sobre todo la capacidad de repetir esfuerzos intensos, así que la estimación del VO2 máx es aproximada. Como referencia, los futbolistas profesionales suelen superar los 2.000-2.400 m, y los jugadores aficionados están entre 1.000 y 1.800 m.</p>
""",
        "faq": [
            ("¿Cuál es la diferencia entre el Yo-Yo y la Course Navette?", "La Course Navette es continua y la velocidad sube cada minuto. El Yo-Yo IR1 tiene 10 segundos de recuperación entre repeticiones, como en un partido."),
            ("¿Qué distancia es buena en el Yo-Yo IR1?", "Para un futbolista aficionado, más de 1.800 m es un buen resultado. Los profesionales de élite pueden pasar de 2.400 m."),
            ("¿Vale la fórmula para el Yo-Yo nivel 2?", "No. El nivel 2 empieza a más velocidad y tiene su propia fórmula; esta solo es para el nivel 1."),
        ],
        "relacionadas": ["test-course-navette", "vo2max-cooper", "vam-test-pista", "test-balke-15-minutos"],
    },
    {
        "slug": "factor-caida-escalada",
        "titulo": "Factor de caída en escalada",
        "titulo_seo": "Calculadora del factor de caída en escalada: altura de la caída y gravedad según la cuerda",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula el factor de caída y la altura de la caída en escalada según lo que has subido sobre el último seguro y la cuerda que hay hasta el asegurador.",
        "palabras": ["factor de caida", "factor de caida escalada", "calcular factor de caida", "caida factor 2", "altura caida escalada", "fuerza de choque cuerda", "caida de primero escalada"],
        "intro": "Pon cuántos metros estás por encima del último seguro (o de la reunión si no has puesto ninguno), la cuerda que hay desplegada entre tú y el asegurador y la comba que deja este.",
        "campos": [
            {"id": "h", "etiqueta": "Distancia por encima del último seguro", "valor": 2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "c", "etiqueta": "Cuerda entre tú y el asegurador", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "k", "etiqueta": "Comba que deja el asegurador", "valor": 0.5, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var h = +v.h, c = +v.c, k = +v.k;
if (!(c > 0)) return "Pon los metros de cuerda desplegada.";
if (!(h >= 0 && k >= 0)) return "Las distancias no pueden ser negativas.";
var caida = 2 * h + k, cu = c + k, f = caida / cu;
var g = f <= 0.3 ? "Caída suave" : f <= 0.7 ? "Caída moderada" : f <= 1.2 ? "Caída dura" : "Caída muy dura: riesgo alto para el material y el asegurador";
return [["Factor de caída", f, "num"], ["Altura de la caída sin contar el estiramiento (m)", caida, "num"],
        ["Valoración", g, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cuando un escalador cae de primero, cae el doble de lo que ha subido por encima del último seguro, más la comba. La cuerda frena la caída estirándose, y cuanta más cuerda haya desplegada, más energía puede absorber. El factor de caída compara las dos cosas:</p>
<code class="formula">altura de la caída = 2 × distancia sobre el seguro + comba<br>factor de caída = altura de la caída ÷ cuerda desplegada</code>
<p>En escalada con cuerda dinámica el factor va de 0 a 2. El máximo, factor 2, se da al caer por debajo de la reunión sin haber puesto ningún seguro: se cae el doble de la cuerda que hay.</p>
<h2>Ejemplo</h2>
<p>Si estás 2 m por encima de una chapa con 10 m de cuerda y el asegurador deja 0,5 m de comba, caes 2 × 2 + 0,5 = 4,5 m sobre 10,5 m de cuerda: un <strong>factor de 0,43</strong>. En cambio, si estás 2 m por encima de la reunión sin ningún seguro y sin comba, caes 4 m con solo 2 m de cuerda: factor 2, el máximo.</p>
<h2>Cómo interpretarlo</h2>
<p>La fuerza que reciben el escalador, el seguro y el asegurador depende del factor de caída, no de la altura: una caída larga con mucha cuerda puede ser más suave que una corta cerca de la reunión. Por eso conviene poner un seguro pronto al salir de una reunión. La norma UNE-EN 892 ensaya las cuerdas simples con una masa de 80 kg y un factor de caída de unos 1,77, y exige que la fuerza de choque de la primera caída no pase de 12 kN. El cálculo no cuenta el roce de la cuerda en los mosquetones y la roca, que hace que la caída real sea más dura. En vía ferrata, sin cuerda dinámica, los factores pueden ser mucho mayores que 2 y hace falta un disipador de energía.</p>
""",
        "faq": [
            ("¿Qué es una caída de factor 2?", "La más dura posible en escalada con cuerda: caer por debajo de la reunión sin ningún seguro intermedio, recorriendo el doble de la cuerda desplegada."),
            ("¿Una caída más larga es siempre peor?", "No. Con mucha cuerda desplegada, una caída larga puede tener un factor bajo y ser suave. Lo que manda es el factor de caída."),
            ("¿Cómo se reduce el factor de caída?", "Poniendo un seguro poco después de salir de la reunión, asegurando con algo de dinamismo y evitando roces fuertes de la cuerda."),
        ],
        "relacionadas": ["escalada-grados-conversion", "tiempo-escalada-via-ferrata", "calorias-escalada-rocodromo"],
    },
    {
        "slug": "indice-wilks-powerlifting",
        "titulo": "Puntos Wilks de powerlifting",
        "titulo_seo": "Calculadora Wilks: puntos Wilks de powerlifting según el total y el peso corporal",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tus puntos Wilks de powerlifting a partir del total (sentadilla, banca y peso muerto) y tu peso corporal, para hombre o mujer.",
        "palabras": ["calculadora wilks", "puntos wilks", "coeficiente wilks", "wilks powerlifting", "formula wilks", "wilks total peso corporal", "comparar fuerza peso corporal"],
        "intro": "Pon tu total (la suma de tu mejor sentadilla, press de banca y peso muerto), tu peso corporal y si compites en la categoría masculina o femenina.",
        "campos": [
            {"id": "sexo", "etiqueta": "Categoría", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
            {"id": "total", "etiqueta": "Total levantado (sentadilla + banca + peso muerto)", "valor": 500, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "bw", "etiqueta": "Peso corporal", "valor": 80, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
var t = +v.total, x = +v.bw;
if (!(t > 0)) return "Pon tu total en kilos.";
if (!(x >= 30 && x <= 200)) return "Pon un peso corporal entre 30 y 200 kg.";
var k = v.sexo === "m" ? [594.31747775582, -27.23842536447, 0.82112226871, -0.00930733913, 4.731582e-5, -9.054e-8]
                       : [-216.0475144, 16.2606339, -0.002388645, -0.00113732, 7.01863e-6, -1.291e-8];
var d = k[0] + k[1]*x + k[2]*x*x + k[3]*Math.pow(x,3) + k[4]*Math.pow(x,4) + k[5]*Math.pow(x,5);
var c = 500 / d, w = t * c;
return [["Puntos Wilks", w, "num"], ["Coeficiente Wilks", c, "num"], ["Total por kilo de peso corporal", t / x, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El coeficiente Wilks lo creó Robert Wilks para comparar a levantadores de distinto peso corporal. Se multiplica el total por un coeficiente que depende del peso corporal (x, en kg) y del sexo:</p>
<code class="formula">coeficiente = 500 ÷ (a + b·x + c·x² + d·x³ + e·x⁴ + f·x⁵)<br>puntos Wilks = total × coeficiente</code>
<p>Para hombres: a = −216,0475144; b = 16,2606339; c = −0,002388645; d = −0,00113732; e = 7,01863·10⁻⁶; f = −1,291·10⁻⁸. Para mujeres: a = 594,31747775582; b = −27,23842536447; c = 0,82112226871; d = −0,00930733913; e = 4,731582·10⁻⁵; f = −9,054·10⁻⁸. Son los coeficientes originales, los que se usaron en las competiciones hasta 2020.</p>
<h2>Ejemplo</h2>
<p>Un hombre de 80 kg con un total de 500 kg tiene un coeficiente de 0,6827 y suma unos <strong>341 puntos Wilks</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Como orientación, en hombres unos 300 puntos es un nivel intermedio, más de 400 es un nivel avanzado y los campeones del mundo pasan de 500-600. La Federación Internacional de Powerlifting (IPF) dejó de usar el Wilks y ahora clasifica con sus propios puntos GL; otras federaciones usan los puntos DOTS. Los resultados no se pueden comparar entre fórmulas distintas.</p>
""",
        "faq": [
            ("¿Qué es un buen Wilks?", "En hombres, unos 300 puntos es un nivel intermedio y más de 400 un nivel avanzado. En mujeres las cifras son algo más bajas."),
            ("¿Qué diferencia hay entre Wilks y DOTS?", "Las dos corrigen el total según el peso corporal, pero con fórmulas distintas. DOTS se creó para corregir que el Wilks favorecía a algunas categorías de peso."),
            ("¿Se puede calcular el Wilks de un solo levantamiento?", "Sí, aplicando el mismo coeficiente a ese levantamiento, pero el Wilks se pensó para el total de los tres."),
        ],
        "relacionadas": ["puntos-dots-powerlifting", "una-repeticion-maxima", "porcentajes-1rm", "discos-barra-carga-peso"],
    },
    {
        "slug": "potencia-critica-ciclismo",
        "titulo": "Potencia crítica y W' en ciclismo",
        "titulo_seo": "Calculadora de potencia crítica (CP) y W' en ciclismo con dos pruebas",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu potencia crítica (CP) y tu capacidad de trabajo anaeróbico (W') en ciclismo a partir de dos pruebas a tope de distinta duración.",
        "palabras": ["potencia critica ciclismo", "calcular potencia critica", "cp ciclismo", "w prima ciclismo", "w prime", "critical power", "test potencia critica"],
        "intro": "Haz dos pruebas a tope de distinta duración (por ejemplo, 3 y 12 minutos) en días distintos o con buena recuperación, y pon la potencia media de cada una.",
        "campos": [
            {"id": "p1", "etiqueta": "Potencia media de la prueba corta", "valor": 350, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "t1", "etiqueta": "Duración de la prueba corta", "valor": 3, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "p2", "etiqueta": "Potencia media de la prueba larga", "valor": 280, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "t2", "etiqueta": "Duración de la prueba larga", "valor": 12, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var p1 = +v.p1, p2 = +v.p2, t1 = v.t1 * 60, t2 = v.t2 * 60;
if (!(p1 > 0 && p2 > 0 && t1 > 0 && t2 > 0)) return "Pon la potencia y la duración de las dos pruebas.";
if (t2 <= t1) return "La prueba larga tiene que durar más que la corta.";
if (p2 >= p1) return "En la prueba larga la potencia media tiene que ser menor que en la corta.";
var cp = (p2 * t2 - p1 * t1) / (t2 - t1), wp = (p1 - cp) * t1;
if (!(cp > 0)) return "Los datos no dan una potencia crítica válida: revisa las pruebas.";
return [["Potencia crítica, CP (W)", cp, "num"], ["W' (kJ)", wp / 1000, "num"],
        ["Tiempo que aguantarías a 1,2 × CP (min)", wp / (0.2 * cp) / 60, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El modelo de potencia crítica dice que el trabajo total que puedes hacer en una prueba a tope crece en línea recta con el tiempo. La pendiente de esa recta es la potencia crítica (CP), la potencia más alta que puedes mantener mucho tiempo sin agotarte rápido, y el punto de corte es W', una reserva de energía limitada que gastas cuando vas por encima de la CP. Con dos pruebas:</p>
<code class="formula">CP = (P₂·t₂ − P₁·t₁) ÷ (t₂ − t₁)<br>W' = (P₁ − CP) × t₁</code>
<p>con las potencias en vatios y los tiempos en segundos. Por encima de la CP, aguantas aproximadamente W' ÷ (P − CP) segundos.</p>
<h2>Ejemplo</h2>
<p>Con 350 W en 3 minutos y 280 W en 12 minutos: CP = (280 × 720 − 350 × 180) ÷ 540 = <strong>256,7 W</strong>, y W' = (350 − 256,7) × 180 = 16.800 J, es decir, <strong>16,8 kJ</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>La CP suele quedar algo por encima del FTP, porque el FTP es la potencia de una hora y la CP se acerca más a lo que aguantas unos 30-40 minutos. Las pruebas funcionan mejor si duran entre 2 y 20 minutos y se separan bastante: con pruebas muy parecidas el resultado es poco fiable. Un W' típico está entre 10 y 25 kJ.</p>
""",
        "faq": [
            ("¿Qué duraciones elijo para las pruebas?", "Lo habitual es una de 3 a 5 minutos y otra de 12 a 20 minutos, hechas a tope y con buena recuperación entre ellas."),
            ("¿Es lo mismo la potencia crítica que el FTP?", "No del todo. Están cerca, pero la potencia crítica suele ser unos vatios mayor que el FTP."),
            ("¿Para qué sirve el W'?", "Para saber cuánto margen tienes para ataques y cambios de ritmo por encima de la potencia crítica antes de agotarte."),
        ],
        "relacionadas": ["ftp-zonas-potencia", "vatios-por-kilo", "tss-ciclismo", "velocidad-critica-running"],
    },
    {
        "slug": "velocidad-critica-running",
        "titulo": "Velocidad crítica en running",
        "titulo_seo": "Calculadora de velocidad crítica y reserva anaeróbica (D') para correr",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu velocidad crítica de carrera y tu reserva anaeróbica (D') con dos tiempos a tope en distancias distintas, y el ritmo por kilómetro.",
        "palabras": ["velocidad critica running", "velocidad critica correr", "calcular velocidad critica", "critical speed", "d prima running", "ritmo umbral dos tiempos", "test velocidad critica"],
        "intro": "Pon dos marcas recientes a tope en distancias distintas, por ejemplo 1.200 m y 3.600 m, o 1.000 m y 5.000 m.",
        "campos": [
            {"id": "d1", "etiqueta": "Distancia corta", "valor": 1200, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "m1", "etiqueta": "Tiempo en la distancia corta: minutos", "valor": 4, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s1", "etiqueta": "Tiempo en la distancia corta: segundos", "valor": 30, "paso": "any", "min": 0, "unidad": "s"},
            {"id": "d2", "etiqueta": "Distancia larga", "valor": 3600, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "m2", "etiqueta": "Tiempo en la distancia larga: minutos", "valor": 15, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s2", "etiqueta": "Tiempo en la distancia larga: segundos", "valor": 0, "paso": "any", "min": 0, "unidad": "s"},
        ],
        "calculo": r"""
var d1 = +v.d1, d2 = +v.d2, t1 = v.m1 * 60 + +v.s1, t2 = v.m2 * 60 + +v.s2;
if (!(d1 > 0 && d2 > 0 && t1 > 0 && t2 > 0)) return "Pon las dos distancias y sus tiempos.";
if (d2 <= d1 || t2 <= t1) return "La distancia larga tiene que ser mayor y tardar más que la corta.";
var cs = (d2 - d1) / (t2 - t1), dp = d1 - cs * t1;
if (!(cs > 0) || dp < 0) return "Los tiempos no dan una velocidad crítica válida: revisa los datos.";
var ritmo = 1000 / cs, mm = Math.floor(ritmo / 60), ss = Math.round(ritmo - mm * 60);
if (ss === 60) { mm++; ss = 0; }
return [["Velocidad crítica (km/h)", cs * 3.6, "num"], ["Ritmo a velocidad crítica (min/km)", mm + ":" + (ss < 10 ? "0" : "") + ss, "texto"],
        ["Reserva anaeróbica, D' (m)", dp, "num"], ["Velocidad crítica (m/s)", cs, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Es el mismo modelo que la potencia crítica del ciclismo, pero con distancias: la distancia que recorres a tope crece en línea recta con el tiempo. La pendiente es la velocidad crítica (CS), el ritmo más rápido que puedes sostener mucho tiempo, y el punto de corte es D', los metros "extra" que puedes correr por encima de ese ritmo antes de agotarte.</p>
<code class="formula">CS = (d₂ − d₁) ÷ (t₂ − t₁)<br>D' = d₁ − CS × t₁</code>
<h2>Ejemplo</h2>
<p>Con 1.200 m en 4:30 (270 s) y 3.600 m en 15:00 (900 s): CS = 2.400 ÷ 630 = 3,81 m/s, es decir, <strong>13,7 km/h</strong> o un ritmo de <strong>4:23 min/km</strong>. D' = 1.200 − 3,81 × 270 = <strong>171 m</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>La velocidad crítica se parece al ritmo que aguantas unos 30-40 minutos y suele quedar algo por encima del umbral de lactato. Es útil para fijar ritmos de series: por debajo de la CS el esfuerzo se puede mantener mucho tiempo, y por encima gastas D'. Usa marcas de entre 2 y 20 minutos, hechas a tope y recientes; con distancias muy parecidas el resultado es poco fiable.</p>
""",
        "faq": [
            ("¿Qué distancias uso para calcular la velocidad crítica?", "Dos marcas a tope de entre 2 y 20 minutos, bastante distintas: por ejemplo 1.200 y 3.600 m, o 1.000 y 5.000 m."),
            ("¿Es lo mismo que el ritmo umbral?", "Se parecen mucho. La velocidad crítica suele ser un poco más rápida que el umbral de lactato."),
            ("¿Qué es un D' normal?", "En corredores suele estar entre 100 y 300 metros. Los velocistas y mediofondistas suelen tener más."),
        ],
        "relacionadas": ["vdot-daniels", "ritmo-series-entrenamiento", "vam-test-pista", "potencia-critica-ciclismo"],
    },
    {
        "slug": "test-astrand-bicicleta",
        "titulo": "Test de Åstrand-Rhyming en bicicleta",
        "titulo_seo": "Calculadora del test de Åstrand-Rhyming: VO2 máx en cicloergómetro según la potencia y el pulso",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Estima tu VO2 máx con el test de Åstrand-Rhyming en bicicleta estática a partir de la potencia, el pulso estable, el peso, el sexo y la edad.",
        "palabras": ["test astrand", "astrand rhyming", "test astrand bicicleta", "vo2 max cicloergometro", "test submaximo bicicleta", "calcular vo2max bicicleta", "nomograma astrand"],
        "intro": "Pedalea 6 minutos a una carga constante que te lleve el pulso a entre 125 y 170 pulsaciones por minuto, y pon el pulso medio de los minutos 5 y 6.",
        "campos": [
            {"id": "sexo", "etiqueta": "Sexo", "tipo": "opciones", "valor": "h", "opciones": [("h", "Hombre"), ("m", "Mujer")]},
            {"id": "w", "etiqueta": "Potencia de pedaleo", "valor": 150, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "fc", "etiqueta": "Pulso estable al final (minutos 5 y 6)", "valor": 140, "paso": 1, "min": 0, "unidad": "ppm"},
            {"id": "kg", "etiqueta": "Peso corporal", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "edad", "etiqueta": "Edad", "valor": 35, "paso": 1, "min": 15, "max": 69, "unidad": "años"},
        ],
        "calculo": r"""
var w = +v.w, fc = +v.fc, kg = +v.kg, e = +v.edad;
if (!(w > 0 && kg > 0)) return "Pon la potencia y tu peso.";
if (!(fc >= 120 && fc <= 175)) return "El test solo vale con un pulso estable de entre 125 y 170 ppm: ajusta la carga y repítelo.";
if (!(e >= 15 && e <= 69)) return "Las correcciones por edad del test van de 15 a 69 años.";
var kgm = w * 6.12;
var vo2 = v.sexo === "m" ? (0.00193 * kgm + 0.326) / (0.769 * fc - 56.1) * 100 : (0.00212 * kgm + 0.299) / (0.769 * fc - 48.5) * 100;
var ed = [15, 25, 35, 40, 45, 50, 55, 60, 65], fa = [1.10, 1.00, 0.87, 0.83, 0.78, 0.75, 0.71, 0.68, 0.65], f = 0.65;
if (e <= 15) f = 1.10; else for (var i = 0; i < ed.length - 1; i++) if (e <= ed[i + 1]) { f = fa[i] + (fa[i + 1] - fa[i]) * (e - ed[i]) / (ed[i + 1] - ed[i]); break; }
var l = vo2 * f;
return [["VO2 máx estimado (ml/kg/min)", l * 1000 / kg, "num"], ["VO2 máx absoluto (l/min)", l, "num"],
        ["Factor de corrección por la edad", f, "num"], ["VO2 máx sin corregir por la edad (l/min)", vo2, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El test de Åstrand-Rhyming (1954) es una prueba submáxima: no hace falta llegar al agotamiento. Se basa en que, a una carga dada, quien tiene más capacidad aeróbica sube menos el pulso. Se pedalea 6 minutos a una carga constante, a 50 rpm en el test original, y se usa el pulso estable del final. Esta calculadora usa las ecuaciones de Buono y colaboradores (1989) que reproducen el nomograma de Åstrand, con la carga en kgm/min (vatios × 6,12):</p>
<code class="formula">Hombres: VO2 máx (l/min) = (0,00212 × carga + 0,299) ÷ (0,769 × FC − 48,5) × 100<br>Mujeres: VO2 máx (l/min) = (0,00193 × carga + 0,326) ÷ (0,769 × FC − 56,1) × 100</code>
<p>Después se multiplica por el factor de corrección por edad de Åstrand: 1,10 a los 15 años, 1,00 a los 25, 0,87 a los 35, 0,83 a los 40, 0,78 a los 45, 0,75 a los 50, 0,71 a los 55, 0,68 a los 60 y 0,65 a los 65, interpolando entre ellos.</p>
<h2>Ejemplo</h2>
<p>Un hombre de 35 años y 75 kg que pedalea a 150 W (918 kgm/min) con un pulso de 140 ppm: (0,00212 × 918 + 0,299) ÷ (0,769 × 140 − 48,5) × 100 = 3,79 l/min. Por la edad, × 0,87 = 3,30 l/min, que con 75 kg son <strong>44 ml/kg/min</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: el error típico ronda el 10-15 %, sobre todo porque el pulso máximo varía mucho entre personas de la misma edad. No sirve si tomas medicamentos que cambian el pulso, como los betabloqueantes. Elige una carga que te lleve el pulso a entre 125 y 170 ppm; como orientación, 50-100 W para personas poco entrenadas y 100-200 W para personas activas.</p>
""",
        "faq": [
            ("¿Qué carga pongo en el test de Åstrand?", "Una que te suba el pulso a entre 125 y 170 ppm a los 5-6 minutos. Si no llegas a 125, repítelo otro día con más carga."),
            ("¿Es fiable el test de Åstrand?", "Da una buena orientación, pero puede errar un 10-15 % porque supone un pulso máximo según la edad."),
            ("¿Puedo hacerlo en una bici de spinning?", "Solo si mide la potencia en vatios de forma fiable, como un cicloergómetro o un rodillo inteligente."),
        ],
        "relacionadas": ["vo2max-cooper", "test-rockport", "zonas-frecuencia-cardiaca", "indice-harvard-step-test"],
    },
    {
        "slug": "tiempo-duatlon",
        "titulo": "Calculadora de tiempo de duatlón",
        "titulo_seo": "Calculadora de duatlón: tiempo total con las dos carreras, la bici y las transiciones",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu tiempo en un duatlón sprint o estándar según tus ritmos en la primera y la segunda carrera, tu velocidad en bici y las transiciones.",
        "palabras": ["calculadora duatlon", "tiempo duatlon", "duatlon sprint tiempo", "duatlon estandar distancias", "ritmo duatlon", "transiciones duatlon", "cuanto se tarda en un duatlon"],
        "intro": "Elige la distancia y pon tus ritmos previstos. La segunda carrera suele salir más lenta que la primera por el cansancio de la bici.",
        "campos": [
            {"id": "dist", "etiqueta": "Distancia", "tipo": "opciones", "valor": "sprint",
             "opciones": [("sprint", "Sprint (5 km / 20 km / 2,5 km)"), ("estandar", "Estándar (10 km / 40 km / 5 km)"), ("otra", "Otra: pongo las distancias")]},
            {"id": "d1", "etiqueta": "Distancia de la primera carrera", "valor": 5, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"dist": {"sprint": None, "estandar": None}}},
            {"id": "db", "etiqueta": "Distancia en bici", "valor": 20, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"dist": {"sprint": None, "estandar": None}}},
            {"id": "d2", "etiqueta": "Distancia de la segunda carrera", "valor": 2.5, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"dist": {"sprint": None, "estandar": None}}},
            {"id": "m1", "etiqueta": "Ritmo de la primera carrera: minutos por km", "valor": 4, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s1", "etiqueta": "Ritmo de la primera carrera: segundos", "valor": 45, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "vb", "etiqueta": "Velocidad media en bici", "valor": 32, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "m2", "etiqueta": "Ritmo de la segunda carrera: minutos por km", "valor": 5, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s2", "etiqueta": "Ritmo de la segunda carrera: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "t1", "etiqueta": "Transición 1 (carrera a bici)", "valor": 1, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "t2", "etiqueta": "Transición 2 (bici a carrera)", "valor": 1, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var D = { sprint: [5, 20, 2.5], estandar: [10, 40, 5] };
var d = v.dist === "otra" ? [+v.d1, +v.db, +v.d2] : D[v.dist];
if (!d) return "Elige la distancia.";
if (d[0] < 0 || d[1] < 0 || d[2] < 0) return "Las distancias no pueden ser negativas.";
var r1 = v.m1 * 60 + v.s1, r2 = v.m2 * 60 + v.s2;
if (d[0] > 0 && !(r1 > 0)) return "Pon tu ritmo de la primera carrera.";
if (d[2] > 0 && !(r2 > 0)) return "Pon tu ritmo de la segunda carrera.";
if (d[1] > 0 && !(v.vb > 0)) return "Pon tu velocidad en bici.";
if (v.t1 < 0 || v.t2 < 0) return "Las transiciones no pueden ser negativas.";
var c1 = d[0] * r1, sb = d[1] > 0 ? d[1] / v.vb * 3600 : 0, c2 = d[2] * r2, st = (+v.t1 + +v.t2) * 60, tot = c1 + sb + c2 + st;
if (!(tot > 0)) return "Pon las distancias y los ritmos.";
var hms = function (s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return h + ":" + (m < 10 ? "0" : "") + m + ":" + (x < 10 ? "0" : "") + x; };
return [["Tiempo total", hms(tot), "texto"], ["Primera carrera", hms(c1), "texto"], ["Bici", hms(sb), "texto"], ["Segunda carrera", hms(c2), "texto"],
  ["Transiciones", hms(st), "texto"], ["Peso de la bici en el tiempo total", sb / tot * 100, "pct"],
  ["Ritmo medio a pie (min/km)", d[0] + d[2] > 0 ? (function (s) { s = Math.round(s); return Math.floor(s / 60) + ":" + (s % 60 < 10 ? "0" : "") + s % 60; })((c1 + c2) / (d[0] + d[2])) : "—", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El duatlón tiene tres segmentos (carrera, bici y carrera) y dos transiciones, que cuentan dentro del tiempo final:</p>
<code class="formula">Total = 1.ª carrera + T1 + bici + T2 + 2.ª carrera<br>carrera = kilómetros × ritmo por km · bici = kilómetros ÷ velocidad media</code>
<p>Las distancias de las opciones son las del reglamento de World Triathlon para el duatlón: sprint, 5 km de carrera, 20 km de bici y 2,5 km de carrera; estándar, 10 km, 40 km y 5 km. Hay pruebas locales y de larga distancia con otros recorridos: elige «Otra» y pon los tuyos.</p>
<h2>Ejemplo</h2>
<p>Un duatlón sprint a 4:45 min/km en la primera carrera (23:45), a 32 km/h en bici (37:30), a 5:00 min/km en la segunda (12:30) y con un minuto en cada transición da un tiempo total de <strong>1:15:45</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El error más habitual es salir demasiado rápido en la primera carrera: lo pagas en la bici y, sobre todo, en la segunda carrera, con las piernas cargadas. Entrena transiciones y series de bici seguidas de carrera para acostumbrarte al cambio. Las transiciones rápidas son tiempo gratis: un minuto en cada una es un buen objetivo para empezar.</p>
""",
        "faq": [
            ("¿Cuáles son las distancias de un duatlón?", "El sprint es de 5 km corriendo, 20 km en bici y 2,5 km corriendo, y el estándar, de 10, 40 y 5 km. Hay pruebas con otras distancias, sobre todo locales o de larga distancia."),
            ("¿Cuánto más lenta es la segunda carrera?", "Depende del nivel, pero es normal ir entre 10 y 30 segundos por kilómetro más lento que en la primera."),
            ("¿Qué diferencia hay entre duatlón y triatlón?", "El duatlón cambia la natación por una primera carrera a pie. Es una buena forma de empezar en el multideporte si no nadas bien."),
        ],
        "relacionadas": ["tiempo-triatlon", "ritmo-carrera", "velocidad-a-ritmo", "calorias-ciclismo"],
    },
    {
        "slug": "tiempo-acuatlon",
        "titulo": "Calculadora de tiempo de acuatlón",
        "titulo_seo": "Calculadora de acuatlón: tiempo total con las dos carreras, la natación y las transiciones",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu tiempo en un acuatlón sprint, estándar o de larga distancia según tus ritmos de carrera y de natación y las transiciones.",
        "palabras": ["calculadora acuatlon", "tiempo acuatlon", "acuatlon distancias", "acuatlon sprint", "acuatlon estandar", "ritmo acuatlon", "cuanto se tarda en un acuatlon"],
        "intro": "Elige la distancia y pon tus ritmos previstos. La segunda carrera suele salir más lenta que la primera porque se corre después de nadar.",
        "campos": [
            {"id": "dist", "etiqueta": "Distancia", "tipo": "opciones", "valor": "estandar",
             "opciones": [("sprint", "Sprint (1,25 km / 500 m / 1,25 km)"), ("estandar", "Estándar (2,5 km / 1.000 m / 2,5 km)"), ("larga", "Larga (5 km / 2.000 m / 5 km)"),
                          ("fria", "Estándar en aguas frías (1.000 m nadando y 5 km corriendo)"), ("otra", "Otra: pongo las distancias")]},
            {"id": "d1", "etiqueta": "Distancia de la primera carrera", "valor": 2.5, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"dist": {"sprint": None, "estandar": None, "larga": None, "fria": None}}},
            {"id": "dn", "etiqueta": "Distancia nadando", "valor": 1000, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"dist": {"sprint": None, "estandar": None, "larga": None, "fria": None}}},
            {"id": "d2", "etiqueta": "Distancia de la segunda carrera", "valor": 2.5, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"dist": {"sprint": None, "estandar": None, "larga": None, "fria": None}}},
            {"id": "m1", "etiqueta": "Ritmo de la primera carrera: minutos por km", "valor": 4, "paso": 1, "min": 0, "unidad": "min",
             "segun": {"dist": {"fria": None}}},
            {"id": "s1", "etiqueta": "Ritmo de la primera carrera: segundos", "valor": 45, "paso": 1, "min": 0, "max": 59, "unidad": "s",
             "segun": {"dist": {"fria": None}}},
            {"id": "mn", "etiqueta": "Ritmo nadando: minutos por 100 m", "valor": 2, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "sn", "etiqueta": "Ritmo nadando: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "m2", "etiqueta": "Ritmo de la segunda carrera: minutos por km", "valor": 5, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s2", "etiqueta": "Ritmo de la segunda carrera: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "t1", "etiqueta": "Transición 1 (carrera a agua)", "valor": 1, "paso": "any", "min": 0, "unidad": "min",
             "segun": {"dist": {"fria": None}}},
            {"id": "t2", "etiqueta": "Transición 2 (agua a carrera)", "valor": 1.5, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var D = { sprint: [1.25, 500, 1.25], estandar: [2.5, 1000, 2.5], larga: [5, 2000, 5], fria: [0, 1000, 5] };
var d = v.dist === "otra" ? [+v.d1, +v.dn, +v.d2] : D[v.dist];
if (!d) return "Elige la distancia.";
if (d[0] < 0 || d[1] < 0 || d[2] < 0) return "Las distancias no pueden ser negativas.";
var r1 = v.m1 * 60 + +v.s1, rn = v.mn * 60 + +v.sn, r2 = v.m2 * 60 + +v.s2;
if (d[0] > 0 && !(r1 > 0)) return "Pon tu ritmo de la primera carrera.";
if (d[1] > 0 && !(rn > 0)) return "Pon tu ritmo nadando.";
if (d[2] > 0 && !(r2 > 0)) return "Pon tu ritmo de la segunda carrera.";
if (v.t1 < 0 || v.t2 < 0) return "Las transiciones no pueden ser negativas.";
var c1 = d[0] > 0 ? d[0] * r1 : 0, sn = d[1] / 100 * rn, c2 = d[2] > 0 ? d[2] * r2 : 0;
var st = (d[0] > 0 && d[1] > 0 ? +v.t1 * 60 : 0) + (d[1] > 0 && d[2] > 0 ? +v.t2 * 60 : 0), tot = c1 + sn + c2 + st;
if (!(tot > 0)) return "Pon las distancias y los ritmos.";
var hms = function (s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return h + ":" + (m < 10 ? "0" : "") + m + ":" + (x < 10 ? "0" : "") + x; };
var r = [["Tiempo total", hms(tot), "texto"]];
if (d[0] > 0) r.push(["Primera carrera", hms(c1), "texto"]);
r.push(["Natación", hms(sn), "texto"]);
if (d[2] > 0) r.push(["Segunda carrera", hms(c2), "texto"]);
r.push(["Transiciones", hms(st), "texto"], ["Peso de la natación en el tiempo total", sn / tot * 100, "pct"]);
if (d[0] + d[2] > 0) r.push(["Ritmo medio a pie (min/km)", (function (s) { s = Math.round(s); return Math.floor(s / 60) + ":" + (s % 60 < 10 ? "0" : "") + s % 60; })((c1 + c2) / (d[0] + d[2])), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">primera carrera = km × ritmo por km<br>natación = metros ÷ 100 × ritmo por 100 m<br>segunda carrera = km × ritmo por km<br>total = las tres partes + las transiciones</code>
<p>Las distancias son las del reglamento de competición de World Triathlon (anexo A): sprint, 1,25 km corriendo, 500 m nadando y 1,25 km corriendo; estándar, 2,5 km, 1.000 m y 2,5 km; y larga, 5 km, 2.000 m y 5 km. Cuando el agua está demasiado fría para nadar con poca ropa después de correr, se hace solo la natación y luego una carrera de doble distancia (1.000 m y 5 km en la estándar). Cada prueba puede cambiar las distancias: si la tuya es distinta, elige «Otra».</p>
<h2>Ejemplo</h2>
<p>En un acuatlón estándar a 4:45 el km la primera carrera, 2:00 los 100 m nadando y 5:00 el km la segunda, con 1 y 1,5 minutos de transiciones: 11:53 + 20:00 + 12:30 + 2:30 = <strong>46:53</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>En un acuatlón la natación pesa mucho más que en un triatlón, porque no hay bici: suele ser entre un tercio y la mitad del tiempo total. La primera transición es la más complicada: hay que entrar al agua con el pulso alto, y a menudo ponerse el gorro y las gafas sobre la marcha. Calcula tu ritmo de natación en aguas abiertas, que suele ser algo más lento que en piscina.</p>
""",
        "faq": [
            ("¿Qué distancias tiene un acuatlón?", "Según World Triathlon, el sprint es 1,25 km de carrera, 500 m de natación y 1,25 km de carrera; el estándar, 2,5 km, 1.000 m y 2,5 km; y el largo, 5 km, 2.000 m y 5 km."),
            ("¿Qué es un acuatlón en aguas frías?", "Cuando el agua está fría, se elimina la primera carrera: se nada primero y después se corre el doble, por ejemplo 1.000 m y 5 km en la distancia estándar."),
            ("¿Se nada con neopreno en un acuatlón?", "Depende de la temperatura del agua, que marca el reglamento de cada competición. Con neopreno se suele nadar más rápido, pero la transición es más lenta."),
        ],
        "relacionadas": ["tiempo-triatlon", "tiempo-duatlon", "ritmo-natacion", "tiempo-natacion-aguas-abiertas"],
    },
    {
        "slug": "tiempo-swimrun",
        "titulo": "Calculadora de tiempo de swimrun",
        "titulo_seo": "Calculadora de swimrun: tiempo total según los tramos de nado y de carrera",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu tiempo en un swimrun tramo a tramo según los kilómetros de carrera, los de nado, tus ritmos y lo que pierdes al entrar y salir del agua.",
        "palabras": ["calculadora swimrun", "tiempo swimrun", "swimrun ritmo", "cuanto se tarda en un swimrun", "swimrun distancias", "swimrun tramos", "ritmo nado swimrun"],
        "intro": "Escribe los tramos en orden: «c» para carrera y «n» para nado, seguidos de los kilómetros, separados por punto y coma. Pon tus ritmos con las zapatillas y el neopreno puestos, que en un swimrun no se cambian.",
        "campos": [
            {"id": "tr", "etiqueta": "Tramos: c km o n km; …", "tipo": "texto", "valor": "c 6; n 0.6; c 4; n 1; c 3.5; n 0.4; c 5", "ejemplo": "Por ejemplo: c 6; n 0.6; c 4; n 1"},
            {"id": "mc", "etiqueta": "Ritmo corriendo: minutos por km", "valor": 6, "paso": 1, "min": 0, "unidad": "min", "ayuda": "Con neopreno y por sendero se suele ir de 30 segundos a un minuto por km más lento que en asfalto."},
            {"id": "sc", "etiqueta": "Ritmo corriendo: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "mn", "etiqueta": "Ritmo nadando: minutos por 100 m", "valor": 2, "paso": 1, "min": 0, "unidad": "min", "ayuda": "Con zapatillas se suele nadar algo más lento, aunque las palas y el pull buoy compensan."},
            {"id": "sn", "etiqueta": "Ritmo nadando: segundos", "valor": 30, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "t", "etiqueta": "Tiempo en cada entrada o salida del agua", "valor": 30, "paso": "any", "min": 0, "unidad": "s"},
        ],
        "calculo": r"""
var filas = String(v.tr || "").split(";").map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
if (!filas.length) return "Escribe los tramos, por ejemplo: c 6; n 0.6; c 4.";
var T = [], i;
for (i = 0; i < filas.length; i++) {
  var m = filas[i].match(/^([cnCN])\s*([0-9]+(?:[.,][0-9]+)?)$/);
  if (!m) return "El tramo " + (i + 1) + " («" + filas[i] + "») tiene que ser «c» o «n» seguido de los kilómetros.";
  var km = parseFloat(m[2].replace(",", "."));
  if (!(km > 0)) return "El tramo " + (i + 1) + " tiene que tener más de 0 km.";
  T.push([m[1].toLowerCase(), km]);
}
var rc = v.mc * 60 + +v.sc, rn = v.mn * 60 + +v.sn, tt = +v.t || 0;
var kc = 0, kn = 0, cambios = 0;
for (i = 0; i < T.length; i++) { if (T[i][0] === "c") kc += T[i][1]; else kn += T[i][1]; if (i > 0 && T[i][0] !== T[i - 1][0]) cambios++; }
if (kc > 0 && !(rc > 0)) return "Pon tu ritmo corriendo.";
if (kn > 0 && !(rn > 0)) return "Pon tu ritmo nadando.";
if (tt < 0) return "El tiempo de cada cambio no puede ser negativo.";
var sc = kc * rc, sn = kn * 10 * rn, st = cambios * tt, tot = sc + sn + st;
var hms = function (s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return h + ":" + (m < 10 ? "0" : "") + m + ":" + (x < 10 ? "0" : "") + x; };
var r = [["Tiempo total", hms(tot), "texto"], ["Corriendo (" + String(Math.round(kc * 100) / 100).replace(".", ",") + " km)", hms(sc), "texto"],
  ["Nadando (" + String(Math.round(kn * 100) / 100).replace(".", ",") + " km)", hms(sn), "texto"], ["Entradas y salidas del agua (" + cambios + ")", hms(st), "texto"],
  ["Distancia total (km)", kc + kn, "num"], ["Peso del nado en el tiempo total", sn / tot * 100, "pct"]];
var acc = 0;
for (i = 0; i < T.length && T.length <= 30; i++) {
  acc += T[i][0] === "c" ? T[i][1] * rc : T[i][1] * 10 * rn;
  if (i > 0 && T[i][0] !== T[i - 1][0]) acc += tt;
  r.push(["Paso al acabar el tramo " + (i + 1) + " (" + (T[i][0] === "c" ? "carrera" : "nado") + ")", hms(acc), "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">tiempo corriendo = km de carrera × ritmo por km<br>tiempo nadando = km de nado × 10 × ritmo por 100 m<br>total = carrera + nado + cambios × tiempo de cada entrada o salida</code>
<p>En un swimrun se alterna nadar y correr muchas veces sin cambiarse: se corre con el neopreno y se nada con las zapatillas. No hay boxes, pero en cada entrada al agua (ponerse las gafas, colocar el pull buoy) y en cada salida (quitarse las gafas, subir por rocas) se pierden unos segundos, que es el tiempo de cada cambio.</p>
<h2>Ejemplo</h2>
<p>Siete tramos con 18,5 km corriendo y 2 km nadando, a 6:00 el km y 2:30 los 100 m, con 30 segundos en cada uno de los 6 cambios: 18,5 × 6:00 = 1:51:00 corriendo, 20 × 2:30 = 50:00 nadando y 3:00 en cambios. En total, <strong>2:44:00</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Cada swimrun tiene su recorrido: los hay cortos de 10-15 km y largos de más de 50 km, casi siempre con mucha más carrera que nado. Los tiempos reales dependen mucho del terreno (rocas, barro, desnivel), del agua (corrientes, olas, frío) y de la orientación. Muchas pruebas se corren por parejas que tienen que ir juntas: usa el ritmo del más lento. Revisa también los tiempos de corte de la organización con los pasos por cada tramo.</p>
""",
        "faq": [
            ("¿Qué es un swimrun?", "Una prueba de resistencia en la naturaleza en la que se alternan tramos de carrera y de natación, normalmente en aguas abiertas, sin cambiarse de ropa ni de calzado. Nació en Suecia en 2006 con la ÖtillÖ."),
            ("¿Cuánto más lento se nada con zapatillas?", "Depende del nadador y de las zapatillas: muchos pierden entre 5 y 15 segundos cada 100 m. El pull buoy y las palas, permitidos en la mayoría de pruebas, ayudan a compensarlo."),
            ("¿Qué proporción de nado y carrera tiene un swimrun?", "Varía con cada prueba, pero lo habitual es que se corra entre 6 y 10 veces más distancia de la que se nada."),
        ],
        "relacionadas": ["tiempo-acuatlon", "tiempo-triatlon", "tiempo-natacion-aguas-abiertas", "ritmo-natacion"],
    },
    {
        "slug": "tiempo-aquabike",
        "titulo": "Calculadora de tiempo de aquabike",
        "titulo_seo": "Calculadora de aquabike: tiempo total con la natación, la bici y la transición",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu tiempo en un aquabike (natación y bici) estándar, de media o de larga distancia según tu ritmo nadando, tu velocidad en bici y la transición.",
        "palabras": ["calculadora aquabike", "tiempo aquabike", "aquabike distancias", "aquabike que es", "aquabike estandar", "aquabike larga distancia", "nadar y bici competicion"],
        "intro": "Elige la distancia y pon tu ritmo nadando, tu velocidad media en bici y lo que tardas en la transición.",
        "campos": [
            {"id": "dist", "etiqueta": "Distancia", "tipo": "opciones", "valor": "estandar", "opciones": [["estandar", "Estándar (1.500 m / 40 km)"], ["media", "Media distancia (1.900 m / 90 km)"], ["larga", "Larga distancia (3.000 m / 120 km)"], ["otra", "Otra: pongo las distancias"]]},
            {"id": "dn", "etiqueta": "Distancia nadando", "valor": 1500, "paso": "any", "min": 0, "unidad": "m", "segun": {"dist": {"estandar": None, "media": None, "larga": None}}},
            {"id": "db", "etiqueta": "Distancia en bici", "valor": 40, "paso": "any", "min": 0, "unidad": "km", "segun": {"dist": {"estandar": None, "media": None, "larga": None}}},
            {"id": "mn", "etiqueta": "Ritmo nadando: minutos por 100 m", "valor": 2, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "sn", "etiqueta": "Ritmo nadando: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "vb", "etiqueta": "Velocidad media en bici", "valor": 30, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "t1", "etiqueta": "Transición (agua a bici)", "valor": 3, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var D = { estandar: [1500, 40], media: [1900, 90], larga: [3000, 120] };
var d = v.dist === "otra" ? [+v.dn, +v.db] : D[v.dist];
if (!d) return "Elige la distancia.";
if (!(d[0] >= 0 && d[1] >= 0) || d[0] + d[1] <= 0) return "Pon las distancias.";
var rn = v.mn * 60 + +v.sn, vb = +v.vb, t1 = +v.t1 || 0;
if (d[0] > 0 && !(rn > 0)) return "Pon tu ritmo nadando.";
if (d[1] > 0 && !(vb > 0)) return "Pon tu velocidad en bici.";
if (t1 < 0) return "La transición no puede ser negativa.";

var hms = function (s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return h + ":" + (m < 10 ? "0" : "") + m + ":" + (x < 10 ? "0" : "") + x; };

var sn = d[0] / 100 * rn, sb = d[1] > 0 ? d[1] / vb * 3600 : 0, st = d[0] > 0 && d[1] > 0 ? t1 * 60 : 0, tot = sn + sb + st;
return [["Tiempo total", hms(tot), "texto"], ["Natación", hms(sn), "texto"], ["Bici", hms(sb), "texto"], ["Transición", hms(st), "texto"],
  ["Peso de la natación en el tiempo total", sn / tot * 100, "pct"], ["Peso de la bici en el tiempo total", sb / tot * 100, "pct"],
  ["Velocidad media de toda la prueba (km/h)", (d[0] / 1000 + d[1]) / (tot / 3600), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">natación = metros ÷ 100 × ritmo por 100 m<br>bici = km ÷ velocidad media (km/h)<br>total = natación + transición + bici</code>
<p>El aquabike es un triatlón sin la carrera a pie: se nada, se pasa a la bici y la meta está al bajarse de ella. Según el reglamento de competición de World Triathlon (anexo A), la distancia estándar es de 1.500 m nadando y 40 km en bici; la media, de 1.900 a 3.000 m y de 80 a 90 km, y la larga, de 3.000 a 4.000 m y de 90 a 200 km. Aquí se toman 1.900 m y 90 km para la media y 3.000 m y 120 km para la larga; si tu prueba es distinta, elige «Otra».</p>
<h2>Ejemplo</h2>
<p>En un aquabike estándar a 2:00 los 100 m nadando, 30 km/h en bici y 3 minutos de transición: 30:00 + 3:00 + 1:20:00 = <strong>1:53:00</strong>. La bici es el 71 % del tiempo.</p>
<h2>Cómo interpretarlo</h2>
<p>Al no haber carrera a pie, se puede ir algo más fuerte en la bici que en un triatlón de la misma distancia, porque no hay que guardar piernas para correr. La velocidad en bici depende mucho del desnivel y del viento: usa la de entrenamientos parecidos al recorrido. Nada en aguas abiertas suele ser algo más lento que en piscina, salvo con neopreno.</p>
""",
        "faq": [
            ("¿Qué es un aquabike?", "Una prueba de natación seguida de ciclismo, como un triatlón sin la carrera a pie. World Triathlon la reconoce como modalidad propia y organiza campeonatos del mundo."),
            ("¿Qué distancias tiene un aquabike?", "Según World Triathlon, la estándar es de 1.500 m nadando y 40 km en bici; la media, de 1.900 a 3.000 m y de 80 a 90 km; y la larga, de 3.000 a 4.000 m y de 90 a 200 km."),
            ("¿Hay segunda transición en el aquabike?", "No. La meta está al final del tramo de bici, aunque en algunas pruebas hay que entrar en la zona de transición y dejar la bici antes de cruzarla."),
        ],
        "relacionadas": ["tiempo-triatlon", "tiempo-acuatlon", "ritmo-natacion", "tiempo-natacion-aguas-abiertas"],
    },
    {
        "slug": "tiempo-cuadriatlon",
        "titulo": "Calculadora de tiempo de cuadriatlón",
        "titulo_seo": "Calculadora de cuadriatlón: tiempo total con natación, kayak, bici, carrera y transiciones",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu tiempo en un cuadriatlón sprint, medio o largo con natación, kayak, bici y carrera según tus ritmos y las transiciones.",
        "palabras": ["calculadora cuadriatlon", "tiempo cuadriatlon", "cuadriatlon distancias", "cuadriatlon sprint", "quadrathlon", "cuadriatlon kayak", "que es un cuadriatlon"],
        "intro": "Elige la distancia y pon tus ritmos en cada tramo. Las tres transiciones se suman al final.",
        "campos": [
            {"id": "dist", "etiqueta": "Distancia", "tipo": "opciones", "valor": "sprint", "opciones": [["sprint", "Sprint (750 m / 4 km / 20 km / 5 km)"], ["media", "Media (1.500 m / 8 km / 40 km / 10 km)"], ["larga", "Larga (4.000 m / 20 km / 100 km / 21 km)"], ["otra", "Otra: pongo las distancias"]]},
            {"id": "dn", "etiqueta": "Distancia nadando", "valor": 750, "paso": "any", "min": 0, "unidad": "m", "segun": {"dist": {"sprint": None, "media": None, "larga": None}}},
            {"id": "dk", "etiqueta": "Distancia en kayak", "valor": 4, "paso": "any", "min": 0, "unidad": "km", "segun": {"dist": {"sprint": None, "media": None, "larga": None}}},
            {"id": "db", "etiqueta": "Distancia en bici", "valor": 20, "paso": "any", "min": 0, "unidad": "km", "segun": {"dist": {"sprint": None, "media": None, "larga": None}}},
            {"id": "dc", "etiqueta": "Distancia corriendo", "valor": 5, "paso": "any", "min": 0, "unidad": "km", "segun": {"dist": {"sprint": None, "media": None, "larga": None}}},
            {"id": "mn", "etiqueta": "Ritmo nadando: minutos por 100 m", "valor": 2, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "sn", "etiqueta": "Ritmo nadando: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "vk", "etiqueta": "Velocidad media en kayak", "valor": 8, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "vb", "etiqueta": "Velocidad media en bici", "valor": 30, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "mc", "etiqueta": "Ritmo corriendo: minutos por km", "valor": 5, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "sc", "etiqueta": "Ritmo corriendo: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "tt", "etiqueta": "Tiempo de cada transición", "valor": 2, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var D = { sprint: [750, 4, 20, 5], media: [1500, 8, 40, 10], larga: [4000, 20, 100, 21] };
var d = v.dist === "otra" ? [+v.dn, +v.dk, +v.db, +v.dc] : D[v.dist];
if (!d) return "Elige la distancia.";
if (d.some(function (x) { return !(x >= 0); }) || d[0] + d[1] + d[2] + d[3] <= 0) return "Pon las distancias.";
var rn = v.mn * 60 + +v.sn, vk = +v.vk, vb = +v.vb, rc = v.mc * 60 + +v.sc, tt = +v.tt || 0;
if (d[0] > 0 && !(rn > 0)) return "Pon tu ritmo nadando.";
if (d[1] > 0 && !(vk > 0)) return "Pon tu velocidad en kayak.";
if (d[2] > 0 && !(vb > 0)) return "Pon tu velocidad en bici.";
if (d[3] > 0 && !(rc > 0)) return "Pon tu ritmo corriendo.";
if (tt < 0) return "Las transiciones no pueden ser negativas.";

var hms = function (s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return h + ":" + (m < 10 ? "0" : "") + m + ":" + (x < 10 ? "0" : "") + x; };

var t = [d[0] / 100 * rn, d[1] > 0 ? d[1] / vk * 3600 : 0, d[2] > 0 ? d[2] / vb * 3600 : 0, d[3] * rc];
var tramos = d.filter(function (x) { return x > 0; }).length, st = Math.max(0, tramos - 1) * tt * 60, tot = t[0] + t[1] + t[2] + t[3] + st;
var r = [["Tiempo total", hms(tot), "texto"], ["Natación", hms(t[0]), "texto"], ["Kayak", hms(t[1]), "texto"], ["Bici", hms(t[2]), "texto"], ["Carrera", hms(t[3]), "texto"],
  ["Transiciones", hms(st), "texto"]];
var nom = ["la natación", "el kayak", "la bici", "la carrera"], mx = 0;
for (var i = 1; i < 4; i++) if (t[i] > t[mx]) mx = i;
r.push(["Tramo más largo", nom[mx].charAt(0).toUpperCase() + nom[mx].slice(1) + " (" + (t[mx] / tot * 100).toFixed(0) + " % del total)", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">natación = metros ÷ 100 × ritmo por 100 m<br>kayak = km ÷ velocidad en kayak<br>bici = km ÷ velocidad en bici<br>carrera = km × ritmo por km<br>total = los cuatro tramos + 3 transiciones</code>
<p>El cuadriatlón es un triatlón con un tramo de kayak (o piragua) después de la natación. Las distancias son las de la tabla de la Federación Mundial de Cuadriatlón (WQF): sprint, 750 m nadando, 4 km en kayak, 20 km en bici y 5 km corriendo; media, 1.500 m, 8 km, 40 km y 10 km; y larga, 4.000 m, 20 km, 100 km y 21 km. Cada prueba puede cambiar las distancias o el orden: si la tuya es distinta, elige «Otra».</p>
<h2>Ejemplo</h2>
<p>En un cuadriatlón sprint a 2:00 los 100 m nadando, 8 km/h en kayak, 30 km/h en bici, 5:00 el km corriendo y 2 minutos en cada transición: 15:00 + 30:00 + 40:00 + 25:00 + 6:00 = <strong>1:56:00</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El kayak suele ser el tramo que más diferencia marca entre participantes: un palista entrenado va a 10-12 km/h, mientras que alguien que rema poco se queda en 6-8 km/h. Además, cansa los brazos y la espalda justo después de nadar, así que conviene entrenar las dos cosas seguidas. En la primera transición hay que quitarse el neopreno (si se lleva), ponerse el chaleco y llevar el kayak al agua, y suele ser más lenta que las demás.</p>
""",
        "faq": [
            ("¿Qué es un cuadriatlón?", "Una prueba de cuatro disciplinas seguidas: natación, kayak, ciclismo y carrera a pie, normalmente en ese orden."),
            ("¿Qué distancias tiene un cuadriatlón sprint?", "Según la Federación Mundial de Cuadriatlón, 750 m nadando, 4 km en kayak, 20 km en bici y 5 km corriendo."),
            ("¿Qué velocidad se lleva en kayak en un cuadriatlón?", "Depende mucho del tipo de embarcación y de la técnica: entre 6 y 8 km/h si se rema poco y de 10 a 12 km/h para palistas entrenados."),
        ],
        "relacionadas": ["tiempo-triatlon", "tiempo-aquabike", "calorias-remo-kayak", "ritmo-natacion"],
    },
    {
        "slug": "tiempo-triatlon-cros",
        "titulo": "Calculadora de tiempo de triatlón cros",
        "titulo_seo": "Calculadora de triatlón cros: tiempo total con natación, BTT, trail y transiciones",
        "categoria": "deporte-y-entrenamiento",
        "descripcion": "Calcula tu tiempo en un triatlón cros con natación, bicicleta de montaña y carrera por montaña según tus ritmos, el desnivel y las transiciones.",
        "palabras": ["calculadora triatlon cros", "tiempo triatlon cros", "triatlon cross distancias", "xterra tiempo", "triatlon de montaña", "triatlon btt trail", "cuanto se tarda en un triatlon cros"],
        "intro": "Pon las distancias de tu prueba, tus ritmos en terreno llano y el desnivel positivo de la bici y de la carrera. Las dos transiciones se suman al final.",
        "campos": [
            {"id": "dn", "etiqueta": "Distancia nadando", "valor": 1500, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "db", "etiqueta": "Distancia en bici de montaña", "valor": 30, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "hb", "etiqueta": "Desnivel positivo en bici", "valor": 800, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "dc", "etiqueta": "Distancia corriendo", "valor": 10, "paso": "any", "min": 0, "unidad": "km"},
            {"id": "hc", "etiqueta": "Desnivel positivo corriendo", "valor": 300, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "mn", "etiqueta": "Ritmo nadando: minutos por 100 m", "valor": 2, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "sn", "etiqueta": "Ritmo nadando: segundos", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "vb", "etiqueta": "Velocidad en BTT por pistas llanas", "valor": 20, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "vs", "etiqueta": "Lo que subes en bici", "valor": 600, "paso": "any", "min": 0, "unidad": "m por hora", "ayuda": "Metros de desnivel que subes en una hora pedaleando. Un aficionado sube unos 500-800 m/h."},
            {"id": "mc", "etiqueta": "Ritmo corriendo en llano: minutos por km", "valor": 5, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "sc", "etiqueta": "Ritmo corriendo: segundos", "valor": 30, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "tt", "etiqueta": "Tiempo de cada transición", "valor": 2, "paso": "any", "min": 0, "unidad": "min"},
        ],
        "calculo": r"""
var dn = +v.dn, db = +v.db, hb = +v.hb || 0, dc = +v.dc, hc = +v.hc || 0, rn = v.mn * 60 + +v.sn, vb = +v.vb, vs = +v.vs, rc = v.mc * 60 + +v.sc, tt = +v.tt || 0;
if (!(dn >= 0 && db >= 0 && dc >= 0) || dn + db + dc <= 0) return "Pon las distancias.";
if (hb < 0 || hc < 0 || tt < 0) return "El desnivel y las transiciones no pueden ser negativos.";
if (dn > 0 && !(rn > 0)) return "Pon tu ritmo nadando.";
if (db > 0 && !(vb > 0)) return "Pon tu velocidad en bici.";
if (db > 0 && hb > 0 && !(vs > 0)) return "Pon cuántos metros subes en una hora en bici.";
if (dc > 0 && !(rc > 0)) return "Pon tu ritmo corriendo.";

var hms = function (s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return h + ":" + (m < 10 ? "0" : "") + m + ":" + (x < 10 ? "0" : "") + x; };

var tn = dn / 100 * rn;
var tb = db > 0 ? db / vb * 3600 + (hb > 0 ? hb / vs * 3600 * 0.5 : 0) : 0;
var tc = dc > 0 ? (dc + hc / 100) * rc : 0;
var tramos = [dn, db, dc].filter(function (x) { return x > 0; }).length, st = Math.max(0, tramos - 1) * tt * 60, tot = tn + tb + tc + st;
var r = [["Tiempo total", hms(tot), "texto"], ["Natación", hms(tn), "texto"], ["Bici de montaña", hms(tb), "texto"], ["Carrera por montaña", hms(tc), "texto"], ["Transiciones", hms(st), "texto"]];
if (db > 0) r.push(["Velocidad media en bici", db / tb * 3600, "num"]);
if (dc > 0) { var rm = tc / dc; r.push(["Ritmo medio corriendo (min/km)", Math.floor(rm / 60) + ":" + (Math.round(rm % 60) < 10 ? "0" : "") + Math.round(rm % 60), "texto"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El triatlón cros cambia la bici de carretera por la de montaña y la carrera por un recorrido de trail, así que el desnivel pesa mucho. La calculadora parte de tus ritmos en llano y añade un tiempo por cada metro de subida:</p>
<code class="formula">natación = metros ÷ 100 × ritmo por 100 m<br>bici = km ÷ velocidad en llano + desnivel ÷ metros que subes por hora × 0,5<br>carrera = (km + desnivel ÷ 100) × ritmo por km en llano<br>total = los tres tramos + 2 transiciones</code>
<p>En la bici, el tiempo de subida se cuenta a la mitad porque en las subidas también se avanza y en las bajadas se recupera parte. En la carrera se usa la regla de los «kilómetros esfuerzo» del trail: cada 100 m de desnivel positivo cuentan como un kilómetro más en llano.</p>
<h2>Ejemplo</h2>
<p>Con 1.500 m nadando a 2:00 los 100 m, 30 km de BTT a 20 km/h en llano con 800 m de desnivel subiendo 600 m por hora, 10 km corriendo a 5:30 el km con 300 m de desnivel y 2 minutos por transición: natación 30:00; bici 1:30:00 + 800 ÷ 600 × 0,5 h = 2:10:00; carrera (10 + 3) × 5:30 = 1:11:30. En total, <strong>3:55:30</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Las distancias cambian mucho de una prueba a otra. Las más largas, como las de tipo XTERRA, rondan los 1.500 m nadando, unos 30 km de BTT y unos 10 km corriendo; las cortas suelen quedarse en la mitad. Pon las de tu prueba y el desnivel que da la organización. La técnica en las bajadas, el barro o el calor pueden alejar mucho el tiempo real de la estimación: tómala como una referencia para repartir el esfuerzo y planificar la comida y la bebida.</p>
""",
        "faq": [
            ("¿Qué distancias tiene un triatlón cros?", "Depende de la prueba. Las largas, como las de tipo XTERRA, rondan los 1.500 m nadando, 30 km en bici de montaña y 10 km corriendo; las cortas, más o menos la mitad."),
            ("¿Cuánto se tarda en un triatlón cros?", "Un aficionado tarda entre 2 h 30 min y 4 horas en la distancia larga, según el desnivel y el terreno. Los mejores bajan de las 2 h 30 min."),
            ("¿Qué bici se usa en un triatlón cros?", "Una bicicleta de montaña. Muchas pruebas no permiten bicis de gravel ni de carretera porque el recorrido tiene tramos técnicos."),
        ],
        "relacionadas": ["tiempo-triatlon", "tiempo-duatlon", "tiempo-ruta-btt-desnivel", "km-esfuerzo-trail"],
    },
]

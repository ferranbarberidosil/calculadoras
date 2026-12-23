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
        "descripcion": "Calcula tus 7 zonas de entrenamiento en vatios a partir de tu FTP, con el modelo de Coggan, y tus vatios por kilo. También estima el FTP desde un test de 20 minutos.",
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
]

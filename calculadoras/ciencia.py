CALCULADORAS = [
    {
        "slug": "movimiento-rectilineo-uniforme",
        "titulo": "Calculadora de movimiento rectilíneo uniforme (MRU)",
        "titulo_seo": "Calculadora MRU: velocidad, distancia y tiempo",
        "categoria": "ciencia",
        "descripcion": "Calcula la velocidad, la distancia o el tiempo de un movimiento rectilíneo uniforme (MRU) con la fórmula v = d / t, en m/s y km/h.",
        "palabras": ["mru", "movimiento rectilineo uniforme", "velocidad distancia tiempo", "v = d/t", "fisica"],
        "intro": "Elige qué quieres calcular y pon los otros dos datos. Sirve para cualquier objeto que avanza en línea recta a velocidad constante.",
        "campos": [
            {"id": "que", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "velocidad",
             "opciones": [("velocidad", "La velocidad"), ("distancia", "La distancia"), ("tiempo", "El tiempo")]},
            {"id": "d", "etiqueta": "Distancia", "valor": 100, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"que": {"distancia": None}}},
            {"id": "t", "etiqueta": "Tiempo", "valor": 12.5, "paso": "any", "min": 0, "unidad": "s",
             "segun": {"que": {"tiempo": None}}},
            {"id": "vel", "etiqueta": "Velocidad", "valor": 8, "paso": "any", "unidad": "m/s",
             "segun": {"que": {"velocidad": None}}},
        ],
        "calculo": r"""
var d = v.d, t = v.t, vel = v.vel;
if (v.que === "velocidad") {
  if (!(t > 0)) return "El tiempo tiene que ser mayor que 0.";
  vel = d / t;
} else if (v.que === "distancia") {
  if (!(t >= 0)) return "El tiempo no puede ser negativo.";
  d = vel * t;
} else {
  if (vel === 0) return "Con velocidad 0 el objeto no se mueve: no llega nunca.";
  t = d / vel;
  if (t < 0) return "La distancia y la velocidad tienen que tener el mismo signo.";
}
return [["Velocidad (m/s)", vel, "num"], ["Velocidad (km/h)", vel * 3.6, "num"],
        ["Distancia (m)", d, "num"], ["Distancia (km)", d / 1000, "num"],
        ["Tiempo (s)", t, "num"], ["Tiempo (min)", t / 60, "num"]];
""",
        "explicacion": """
<h2>Qué es el movimiento rectilíneo uniforme</h2>
<p>Un cuerpo sigue un <strong>MRU</strong> cuando se mueve en línea recta y con velocidad constante: recorre la misma distancia en cada segundo y no tiene aceleración.</p>
<code class="formula">v = d / t &nbsp;&nbsp; d = v · t &nbsp;&nbsp; t = d / v</code>
<h2>Ejemplo</h2>
<p>Un corredor hace 100 m en 12,5 s. Su velocidad media es 100 / 12,5 = <strong>8 m/s</strong>, que son 8 · 3,6 = 28,8 km/h.</p>
<p>Para pasar de m/s a km/h se multiplica por 3,6 (1 km/h = 1000 m / 3600 s). Para el paso contrario se divide entre 3,6.</p>
""",
        "faq": [
            ("¿Cuál es la diferencia entre MRU y MRUA?", "En el MRU la velocidad no cambia. En el MRUA (movimiento rectilíneo uniformemente acelerado) la velocidad aumenta o disminuye a ritmo constante porque hay aceleración."),
            ("¿Por qué se multiplica por 3,6 para pasar a km/h?", "Porque 1 m/s son 3600 metros en una hora, es decir, 3,6 km/h."),
            ("¿Puede la velocidad ser negativa?", "Sí: el signo indica el sentido del movimiento. Una velocidad negativa significa que el cuerpo se mueve en sentido contrario al que se ha tomado como positivo."),
        ],
        "relacionadas": ["metros-por-segundo-a-km-h", "velocidad-a-ritmo", "caida-libre"],
    },
    {
        "slug": "mrua-aceleracion",
        "titulo": "Calculadora de MRUA: velocidad final, distancia y aceleración",
        "titulo_seo": "Calculadora MRUA: movimiento uniformemente acelerado",
        "categoria": "ciencia",
        "descripcion": "Resuelve un MRUA: calcula la velocidad final, la distancia recorrida, la aceleración o el tiempo con las ecuaciones del movimiento acelerado.",
        "palabras": ["mrua", "movimiento rectilineo uniformemente acelerado", "aceleracion", "velocidad final", "distancia de frenado"],
        "intro": "Elige qué datos conoces del movimiento y obtén el resto. Una aceleración negativa significa que el objeto frena.",
        "campos": [
            {"id": "modo", "etiqueta": "Datos que conozco", "tipo": "opciones", "valor": "v0at",
             "opciones": [("v0at", "Velocidad inicial, aceleración y tiempo"),
                          ("v0vft", "Velocidad inicial, velocidad final y tiempo"),
                          ("v0vfd", "Velocidad inicial, velocidad final y distancia")]},
            {"id": "v0", "etiqueta": "Velocidad inicial (v₀)", "valor": 0, "paso": "any", "unidad": "m/s"},
            {"id": "a", "etiqueta": "Aceleración (a)", "valor": 2, "paso": "any", "unidad": "m/s²",
             "segun": {"modo": {"v0vft": None, "v0vfd": None}}},
            {"id": "vf", "etiqueta": "Velocidad final (v)", "valor": 10, "paso": "any", "unidad": "m/s",
             "segun": {"modo": {"v0at": None}}},
            {"id": "t", "etiqueta": "Tiempo (t)", "valor": 5, "paso": "any", "min": 0, "unidad": "s",
             "segun": {"modo": {"v0vfd": None}}},
            {"id": "d", "etiqueta": "Distancia recorrida (d)", "valor": 25, "paso": "any", "unidad": "m",
             "segun": {"modo": {"v0at": None, "v0vft": None}}},
        ],
        "calculo": r"""
var v0 = v.v0, a, vf, t, d;
if (v.modo === "v0at") {
  a = v.a; t = v.t;
  if (t < 0) return "El tiempo no puede ser negativo.";
  vf = v0 + a * t; d = v0 * t + 0.5 * a * t * t;
} else if (v.modo === "v0vft") {
  vf = v.vf; t = v.t;
  if (!(t > 0)) return "El tiempo tiene que ser mayor que 0.";
  a = (vf - v0) / t; d = (v0 + vf) / 2 * t;
} else {
  vf = v.vf; d = v.d;
  if (d === 0) return "La distancia no puede ser 0.";
  if (v0 + vf === 0) return "Con esos datos el tiempo no se puede calcular (la velocidad media es 0).";
  a = (vf * vf - v0 * v0) / (2 * d); t = 2 * d / (v0 + vf);
  if (t < 0) return "Esos datos no son coherentes: el tiempo saldría negativo.";
}
return [["Velocidad final (m/s)", vf, "num"], ["Velocidad final (km/h)", vf * 3.6, "num"],
        ["Distancia recorrida (m)", d, "num"], ["Aceleración (m/s²)", a, "num"],
        ["Tiempo (s)", t, "num"], ["Velocidad media (m/s)", (v0 + vf) / 2, "num"]];
""",
        "explicacion": """
<h2>Ecuaciones del MRUA</h2>
<p>En el movimiento rectilíneo uniformemente acelerado la velocidad cambia lo mismo cada segundo. Se usan tres ecuaciones:</p>
<code class="formula">v = v₀ + a · t</code>
<code class="formula">d = v₀ · t + ½ · a · t²</code>
<code class="formula">v² = v₀² + 2 · a · d</code>
<h2>Ejemplo</h2>
<p>Un coche parte del reposo (v₀ = 0) y acelera a 2 m/s² durante 5 s. Su velocidad final es 0 + 2 · 5 = <strong>10 m/s</strong> (36 km/h) y recorre 0 + ½ · 2 · 25 = <strong>25 m</strong>.</p>
<p>Si la aceleración es negativa, el objeto frena. Para saber la distancia de frenado, pon la velocidad final a 0 en el modo «velocidad inicial, velocidad final y distancia» o usa el tiempo hasta pararse.</p>
""",
        "faq": [
            ("¿Qué significa una aceleración negativa?", "Que la velocidad disminuye, es decir, que el objeto frena (si se mueve en sentido positivo)."),
            ("¿La caída libre es un MRUA?", "Sí: es un MRUA con aceleración igual a la de la gravedad, unos 9,81 m/s² hacia abajo, si se desprecia el rozamiento del aire."),
            ("¿Qué es la velocidad media en un MRUA?", "Es la media entre la velocidad inicial y la final: (v₀ + v) / 2. Multiplicada por el tiempo da la distancia recorrida."),
        ],
        "relacionadas": ["movimiento-rectilineo-uniforme", "caida-libre", "metros-por-segundo-a-km-h"],
    },
    {
        "slug": "tiro-parabolico",
        "titulo": "Calculadora de tiro parabólico",
        "titulo_seo": "Calculadora de tiro parabólico: alcance, altura máxima y tiempo",
        "categoria": "ciencia",
        "descripcion": "Calcula el alcance, la altura máxima y el tiempo de vuelo de un tiro parabólico según la velocidad inicial, el ángulo y la altura de salida.",
        "palabras": ["tiro parabolico", "alcance", "altura maxima", "tiempo de vuelo", "proyectil", "tiro oblicuo"],
        "intro": "Pon la velocidad con la que sale el proyectil, el ángulo sobre la horizontal y la altura desde la que se lanza. No se tiene en cuenta el rozamiento del aire.",
        "campos": [
            {"id": "v0", "etiqueta": "Velocidad inicial", "valor": 20, "paso": "any", "min": 0, "unidad": "m/s"},
            {"id": "ang", "etiqueta": "Ángulo de lanzamiento", "valor": 45, "paso": "any", "min": 0, "max": 90, "unidad": "°"},
            {"id": "h0", "etiqueta": "Altura de lanzamiento", "valor": 0, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "g", "etiqueta": "Gravedad", "valor": 9.81, "paso": "any", "min": 0, "unidad": "m/s²",
             "ayuda": "En la Tierra, 9,81 m/s². En la Luna, 1,62 m/s²."},
        ],
        "calculo": r"""
if (!(v.v0 > 0)) return "La velocidad inicial tiene que ser mayor que 0.";
if (v.ang < 0 || v.ang > 90) return "El ángulo tiene que estar entre 0° y 90°.";
if (!(v.g > 0)) return "La gravedad tiene que ser mayor que 0.";
if (v.h0 < 0) return "La altura de lanzamiento no puede ser negativa.";
var r = v.ang * Math.PI / 180, vx = v.v0 * Math.cos(r), vy = v.v0 * Math.sin(r);
var t = (vy + Math.sqrt(vy * vy + 2 * v.g * v.h0)) / v.g;
if (!(t > 0)) return "Con esos datos el proyectil no llega a volar (ángulo 0° desde el suelo).";
var hmax = v.h0 + vy * vy / (2 * v.g);
var vfy = vy - v.g * t;
return [["Alcance horizontal (m)", vx * t, "num"], ["Altura máxima (m)", hmax, "num"],
        ["Tiempo de vuelo (s)", t, "num"], ["Tiempo hasta la altura máxima (s)", vy / v.g, "num"],
        ["Velocidad al caer (m/s)", Math.sqrt(vx * vx + vfy * vfy), "num"],
        ["Velocidad horizontal (m/s)", vx, "num"], ["Velocidad vertical inicial (m/s)", vy, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula un tiro parabólico</h2>
<p>El movimiento se divide en dos: en horizontal la velocidad es constante (MRU) y en vertical el proyectil frena y cae por la gravedad (MRUA).</p>
<code class="formula">vx = v₀ · cos θ &nbsp;&nbsp; vy = v₀ · sen θ</code>
<code class="formula">Altura máxima = h₀ + vy² / (2g)</code>
<code class="formula">Tiempo de vuelo = (vy + √(vy² + 2·g·h₀)) / g</code>
<code class="formula">Alcance = vx · tiempo de vuelo</code>
<h2>Ejemplo</h2>
<p>Un balón sale desde el suelo a 20 m/s con 45°. vy = vx = 14,14 m/s. Sube hasta 14,14² / 19,62 = <strong>10,19 m</strong>, vuela 2 · 14,14 / 9,81 = <strong>2,88 s</strong> y llega a 14,14 · 2,88 = <strong>40,8 m</strong>.</p>
<p>Desde el suelo, el alcance máximo se consigue con 45°. Ángulos complementarios (30° y 60°) dan el mismo alcance, pero con distinta altura.</p>
""",
        "faq": [
            ("¿Por qué 45° da el máximo alcance?", "Porque el alcance desde el suelo es v₀² · sen(2θ) / g, y sen(2θ) vale 1 (su máximo) cuando θ = 45°. Si se lanza desde una altura, el mejor ángulo es algo menor."),
            ("¿Tiene en cuenta el aire?", "No. Es el modelo ideal sin rozamiento. En la realidad el aire reduce el alcance y la altura, sobre todo a velocidades altas."),
            ("¿Qué pasa si lanzo en horizontal desde una altura?", "Pon un ángulo de 0° y la altura de lanzamiento. El tiempo de vuelo será √(2h/g) y el alcance, la velocidad por ese tiempo."),
        ],
        "relacionadas": ["mrua-aceleracion", "caida-libre", "seno-coseno-tangente"],
    },
    {
        "slug": "segunda-ley-newton",
        "titulo": "Calculadora de la segunda ley de Newton (F = m · a)",
        "titulo_seo": "Calculadora F = m·a: fuerza, masa y aceleración",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza, la masa o la aceleración con la segunda ley de Newton, F = m · a. Resultado en newtons y en kilopondios.",
        "palabras": ["segunda ley de newton", "f = m a", "fuerza masa aceleracion", "newtons", "dinamica"],
        "intro": "Elige qué quieres calcular y pon los otros dos datos en unidades del Sistema Internacional.",
        "campos": [
            {"id": "que", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "fuerza",
             "opciones": [("fuerza", "La fuerza"), ("masa", "La masa"), ("aceleracion", "La aceleración")]},
            {"id": "f", "etiqueta": "Fuerza (F)", "valor": 20, "paso": "any", "unidad": "N",
             "segun": {"que": {"fuerza": None}}},
            {"id": "m", "etiqueta": "Masa (m)", "valor": 10, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"que": {"masa": None}}},
            {"id": "a", "etiqueta": "Aceleración (a)", "valor": 2, "paso": "any", "unidad": "m/s²",
             "segun": {"que": {"aceleracion": None}}},
        ],
        "calculo": r"""
var f = v.f, m = v.m, a = v.a;
if (v.que === "fuerza") {
  if (m < 0) return "La masa no puede ser negativa.";
  f = m * a;
} else if (v.que === "masa") {
  if (a === 0) return "Con aceleración 0 no se puede despejar la masa.";
  m = f / a;
  if (m < 0) return "La fuerza y la aceleración tienen que tener el mismo signo.";
} else {
  if (!(m > 0)) return "La masa tiene que ser mayor que 0.";
  a = f / m;
}
return [["Fuerza (N)", f, "num"], ["Masa (kg)", m, "num"], ["Aceleración (m/s²)", a, "num"],
        ["Fuerza en kilopondios (kp)", f / 9.80665, "num"], ["Aceleración en g", a / 9.80665, "num"]];
""",
        "explicacion": """
<h2>La segunda ley de Newton</h2>
<p>La fuerza neta que actúa sobre un cuerpo es igual a su masa por la aceleración que adquiere:</p>
<code class="formula">F = m · a &nbsp;&nbsp; m = F / a &nbsp;&nbsp; a = F / m</code>
<p>La fuerza se mide en <strong>newtons (N)</strong>: 1 N es la fuerza que da a 1 kg una aceleración de 1 m/s².</p>
<h2>Ejemplo</h2>
<p>Para acelerar un carro de 10 kg a 2 m/s² hace falta una fuerza neta de 10 · 2 = <strong>20 N</strong>, unos 2,04 kp (el peso de 2,04 kg en la Tierra).</p>
<p>Recuerda que F es la fuerza <strong>neta</strong>: la suma de todas las fuerzas, restando el rozamiento y las que van en sentido contrario.</p>
""",
        "faq": [
            ("¿Qué es un kilopondio?", "Es la fuerza con la que la Tierra atrae una masa de 1 kg: 9,80665 N. También se llama kilogramo-fuerza (kgf)."),
            ("¿El peso es una fuerza?", "Sí. El peso es la masa por la gravedad: P = m · g. Una persona de 70 kg pesa unos 686,5 N en la Tierra."),
            ("¿Qué pasa si la fuerza neta es 0?", "Que no hay aceleración: el cuerpo sigue en reposo o se mueve a velocidad constante (primera ley de Newton)."),
        ],
        "relacionadas": ["newton-a-kilogramos", "mrua-aceleracion", "energia-cinetica-potencial"],
    },
    {
        "slug": "trabajo-y-potencia-fisica",
        "titulo": "Calculadora de trabajo y potencia (física)",
        "titulo_seo": "Calculadora de trabajo mecánico y potencia: julios y vatios",
        "categoria": "ciencia",
        "descripcion": "Calcula el trabajo que hace una fuerza (W = F · d · cos θ) y la potencia desarrollada en vatios y caballos de vapor.",
        "palabras": ["trabajo fisica", "potencia fisica", "julios", "vatios", "w = f d cos", "trabajo mecanico"],
        "intro": "Pon la fuerza, la distancia que recorre el objeto, el ángulo entre la fuerza y el desplazamiento y el tiempo que se tarda.",
        "campos": [
            {"id": "f", "etiqueta": "Fuerza", "valor": 100, "paso": "any", "unidad": "N"},
            {"id": "d", "etiqueta": "Distancia recorrida", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ang", "etiqueta": "Ángulo entre la fuerza y el movimiento", "valor": 0, "paso": "any", "min": 0, "max": 180, "unidad": "°",
             "ayuda": "0° si la fuerza empuja en la misma dirección en que se mueve el objeto."},
            {"id": "t", "etiqueta": "Tiempo empleado", "valor": 5, "paso": "any", "min": 0, "unidad": "s"},
        ],
        "calculo": r"""
if (v.d < 0) return "La distancia no puede ser negativa.";
if (!(v.t > 0)) return "El tiempo tiene que ser mayor que 0.";
var w = v.f * v.d * Math.cos(v.ang * Math.PI / 180);
if (Math.abs(w) < 1e-9 * Math.abs(v.f * v.d)) w = 0;
var p = w / v.t;
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
return [["Trabajo (J)", w, "num"], ["Potencia (W)", p, "num"], ["Potencia (CV)", p / 735.49875, "num"],
        ["Trabajo (kWh)", g(w / 3600000), "texto"], ["Trabajo (kcal)", w / 4184, "num"]];
""",
        "explicacion": """
<h2>Trabajo de una fuerza</h2>
<p>Una fuerza hace trabajo cuando mueve un objeto. Solo cuenta la parte de la fuerza que va en la dirección del movimiento:</p>
<code class="formula">W = F · d · cos θ</code>
<p>El trabajo se mide en <strong>julios (J)</strong>. Si la fuerza es perpendicular al movimiento (θ = 90°), el trabajo es 0. Si va en contra (θ = 180°), es negativo, como el del rozamiento.</p>
<h2>Potencia</h2>
<p>La potencia es el trabajo hecho por unidad de tiempo:</p>
<code class="formula">P = W / t</code>
<p>Se mide en <strong>vatios (W)</strong>: 1 W = 1 J/s. Un caballo de vapor (CV) son 735,5 W.</p>
<h2>Ejemplo</h2>
<p>Empujas una caja con 100 N a lo largo de 10 m, en la misma dirección, durante 5 s. Trabajo = 100 · 10 · cos 0° = <strong>1000 J</strong>. Potencia = 1000 / 5 = <strong>200 W</strong> (0,27 CV).</p>
""",
        "faq": [
            ("¿Por qué el trabajo puede ser 0 aunque haga fuerza?", "Si sostienes una maleta sin moverla, o la llevas en horizontal con la fuerza hacia arriba, la fuerza no tiene componente en la dirección del movimiento, así que en física el trabajo es 0."),
            ("¿Qué diferencia hay entre trabajo y energía?", "El trabajo es energía transferida por una fuerza. Por eso los dos se miden en julios."),
            ("¿Cuántos vatios son un CV?", "Un caballo de vapor métrico son 735,49875 W. El caballo inglés (hp) son 745,7 W."),
        ],
        "relacionadas": ["energia-cinetica-potencial", "kw-a-cv", "julios-a-calorias-kwh"],
    },
    {
        "slug": "presion-fuerza-area",
        "titulo": "Calculadora de presión (fuerza entre superficie)",
        "titulo_seo": "Calculadora de presión P = F / A en pascales, bar y atm",
        "categoria": "ciencia",
        "descripcion": "Calcula la presión que ejerce una fuerza sobre una superficie (P = F / A) en pascales, kPa, bar, atmósferas, psi y kg/cm².",
        "palabras": ["presion", "p = f / a", "fuerza superficie", "pascales", "calcular presion", "kg/cm2"],
        "intro": "Pon la fuerza (o el peso en kilos) y la superficie sobre la que se reparte. Cuanto más pequeña es la superficie, más presión.",
        "campos": [
            {"id": "f", "etiqueta": "Fuerza", "valor": 700, "paso": "any", "min": 0},
            {"id": "uf", "etiqueta": "Unidad de la fuerza", "tipo": "opciones", "valor": "n",
             "opciones": [("n", "Newtons (N)"), ("kg", "Kilos de peso (kgf)"), ("kn", "Kilonewtons (kN)")]},
            {"id": "a", "etiqueta": "Superficie", "valor": 350, "paso": "any", "min": 0},
            {"id": "ua", "etiqueta": "Unidad de la superficie", "tipo": "opciones", "valor": "cm2",
             "opciones": [("m2", "Metros cuadrados (m²)"), ("cm2", "Centímetros cuadrados (cm²)"), ("mm2", "Milímetros cuadrados (mm²)")]},
        ],
        "calculo": r"""
var fN = v.f * ({n: 1, kg: 9.80665, kn: 1000})[v.uf];
var a = v.a * ({m2: 1, cm2: 1e-4, mm2: 1e-6})[v.ua];
if (!(a > 0)) return "La superficie tiene que ser mayor que 0.";
if (fN < 0) return "La fuerza no puede ser negativa.";
var p = fN / a;
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
return [["Presión (Pa = N/m²)", p, "num"], ["Presión (kPa)", p / 1000, "num"], ["Presión (bar)", p / 1e5, "num"],
        ["Presión (atm)", p / 101325, "num"], ["Presión (psi)", p / 6894.757, "num"], ["Presión (kg/cm²)", p / 98066.5, "num"],
        ["Fuerza (N)", fN, "num"], ["Superficie (m²)", g(a), "texto"]];
""",
        "explicacion": """
<h2>Qué es la presión</h2>
<p>La presión mide cuánta fuerza se reparte en cada unidad de superficie:</p>
<code class="formula">P = F / A</code>
<p>En el Sistema Internacional se mide en <strong>pascales (Pa)</strong>: 1 Pa es 1 newton repartido en 1 m². Es una unidad muy pequeña, por eso se usan mucho los kPa, los bar (100 000 Pa) y las atmósferas (101 325 Pa).</p>
<h2>Ejemplo</h2>
<p>Una persona de unos 71 kg pesa 700 N. De pie sobre dos zapatos que suman 350 cm² (0,035 m²) ejerce 700 / 0,035 = <strong>20 000 Pa</strong> (0,2 bar). Si se pone unos tacones con 20 cm² de apoyo, la presión sube a 350 000 Pa: 17,5 veces más con el mismo peso.</p>
<p>Si pones la fuerza en «kilos de peso», se multiplica por 9,80665 para pasarla a newtons.</p>
""",
        "faq": [
            ("¿Por qué un cuchillo afilado corta mejor?", "Porque el filo tiene muy poca superficie: con la misma fuerza, la presión es mucho mayor."),
            ("¿Cuántos pascales es un bar?", "1 bar son 100 000 Pa, casi lo mismo que una atmósfera (101 325 Pa)."),
            ("¿Qué es la unidad kg/cm²?", "Es la presión de 1 kg de peso sobre 1 cm²: 98 066,5 Pa, casi 1 bar. Se usa todavía en manómetros y neumáticos."),
        ],
        "relacionadas": ["pascales-atmosferas", "bar-psi", "newton-a-kilogramos"],
    },
    {
        "slug": "presion-hidrostatica",
        "titulo": "Calculadora de presión hidrostática",
        "titulo_seo": "Calculadora de presión hidrostática a una profundidad",
        "categoria": "ciencia",
        "descripcion": "Calcula la presión a una profundidad en agua dulce, agua de mar u otro líquido (P = ρ · g · h), relativa y absoluta, en bar y atmósferas.",
        "palabras": ["presion hidrostatica", "presion profundidad", "presion buceo", "rho g h", "presion agua de mar"],
        "intro": "Elige el líquido y pon la profundidad. Obtienes la presión que hace el líquido y la presión total sumando la atmósfera.",
        "campos": [
            {"id": "liq", "etiqueta": "Líquido", "tipo": "opciones", "valor": "1000",
             "opciones": [("1000", "Agua dulce (1000 kg/m³)"), ("1025", "Agua de mar (1025 kg/m³)"),
                          ("920", "Aceite (920 kg/m³)"), ("13595", "Mercurio (13 595 kg/m³)"), ("otro", "Otro (escribo la densidad)")]},
            {"id": "rho", "etiqueta": "Densidad del líquido", "valor": 1000, "paso": "any", "min": 0, "unidad": "kg/m³",
             "segun": {"liq": {"1000": None, "1025": None, "920": None, "13595": None, "otro": "Densidad del líquido"}}},
            {"id": "h", "etiqueta": "Profundidad", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "patm", "etiqueta": "Presión atmosférica en la superficie", "valor": 1013.25, "paso": "any", "min": 0, "unidad": "hPa",
             "ayuda": "A nivel del mar, 1013,25 hPa. En montaña es menor."},
        ],
        "calculo": r"""
var rho = v.liq === "otro" ? v.rho : Number(v.liq);
if (!(rho > 0)) return "La densidad tiene que ser mayor que 0.";
if (v.h < 0) return "La profundidad no puede ser negativa.";
var p = rho * 9.80665 * v.h, pa = v.patm * 100, tot = p + pa;
return [["Presión del líquido (bar)", p / 1e5, "num"], ["Presión absoluta total (bar)", tot / 1e5, "num"],
        ["Presión del líquido (Pa)", p, "num"], ["Presión absoluta total (atm)", tot / 101325, "num"],
        ["Presión del líquido (kPa)", p / 1000, "num"],
        ["Metros de profundidad por cada bar", 1e5 / (rho * 9.80665), "num"]];
""",
        "explicacion": """
<h2>Fórmula de la presión hidrostática</h2>
<p>Un líquido en reposo empuja más cuanto más profundo estás, porque tienes encima más peso de líquido:</p>
<code class="formula">P = ρ · g · h</code>
<p>ρ es la densidad del líquido (kg/m³), g la gravedad (9,80665 m/s²) y h la profundidad (m). El resultado sale en pascales.</p>
<p>La <strong>presión absoluta</strong> suma además la presión del aire en la superficie: P<sub>abs</sub> = P<sub>atm</sub> + ρ · g · h.</p>
<h2>Ejemplo</h2>
<p>A 10 m en agua dulce: 1000 · 9,80665 · 10 = 98 066 Pa, unos <strong>0,98 bar</strong>. Sumando la atmósfera (1,013 bar), la presión total es <strong>1,99 bar</strong>: casi el doble que en la superficie. Por eso se dice que cada 10 m de agua añaden una atmósfera.</p>
""",
        "faq": [
            ("¿Importa la forma del recipiente?", "No. La presión hidrostática solo depende de la profundidad y de la densidad del líquido, no de la forma ni de la cantidad de líquido (paradoja hidrostática)."),
            ("¿Por qué en el mar hay algo más de presión que en un lago?", "Porque el agua salada es más densa (unos 1025 kg/m³ frente a 1000 kg/m³), así que a la misma profundidad pesa más."),
            ("¿Qué presión marca un manómetro?", "Normalmente la presión relativa (la del líquido, sin la atmósfera). La absoluta es la que importa, por ejemplo, en buceo para calcular el aire."),
        ],
        "relacionadas": ["presion-fuerza-area", "pascales-atmosferas", "densidad-masa-volumen"],
    },
    {
        "slug": "ley-gases-ideales",
        "titulo": "Calculadora de la ley de los gases ideales (PV = nRT)",
        "titulo_seo": "Calculadora PV = nRT: presión, volumen, moles y temperatura",
        "categoria": "ciencia",
        "descripcion": "Resuelve la ecuación de los gases ideales PV = nRT: calcula la presión, el volumen, los moles o la temperatura de un gas.",
        "palabras": ["gases ideales", "pv = nrt", "ecuacion de estado", "ley de los gases", "constante r", "quimica"],
        "intro": "Elige qué quieres calcular y pon los otros tres datos. La presión va en atmósferas, el volumen en litros y la temperatura en grados Celsius.",
        "campos": [
            {"id": "que", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "p",
             "opciones": [("p", "La presión (P)"), ("vol", "El volumen (V)"), ("n", "Los moles (n)"), ("t", "La temperatura (T)")]},
            {"id": "p", "etiqueta": "Presión", "valor": 1, "paso": "any", "min": 0, "unidad": "atm", "segun": {"que": {"p": None}}},
            {"id": "vol", "etiqueta": "Volumen", "valor": 22.4, "paso": "any", "min": 0, "unidad": "L", "segun": {"que": {"vol": None}}},
            {"id": "n", "etiqueta": "Cantidad de gas", "valor": 1, "paso": "any", "min": 0, "unidad": "mol", "segun": {"que": {"n": None}}},
            {"id": "t", "etiqueta": "Temperatura", "valor": 0, "paso": "any", "unidad": "°C", "segun": {"que": {"t": None}}},
        ],
        "calculo": r"""
var R = 0.082057366, p = v.p, V = v.vol, n = v.n, T = v.t + 273.15;
if (v.que !== "t" && !(T > 0)) return "La temperatura tiene que estar por encima del cero absoluto (−273,15 °C).";
if (v.que === "p") { if (!(V > 0)) return "El volumen tiene que ser mayor que 0."; p = n * R * T / V; }
else if (v.que === "vol") { if (!(p > 0)) return "La presión tiene que ser mayor que 0."; V = n * R * T / p; }
else if (v.que === "n") { n = p * V / (R * T); }
else { if (!(n > 0)) return "Los moles tienen que ser mayores que 0."; T = p * V / (n * R); }
if (p < 0 || V < 0 || n < 0) return "Los datos no pueden ser negativos.";
return [["Presión (atm)", p, "num"], ["Presión (kPa)", p * 101.325, "num"], ["Volumen (L)", V, "num"],
        ["Moles (mol)", n, "num"], ["Temperatura (K)", T, "num"], ["Temperatura (°C)", T - 273.15, "num"]];
""",
        "explicacion": """
<h2>La ecuación de los gases ideales</h2>
<p>Relaciona la presión, el volumen, la cantidad y la temperatura de un gas:</p>
<code class="formula">P · V = n · R · T</code>
<p>Con la presión en atmósferas y el volumen en litros, la constante vale <strong>R = 0,082057 atm·L/(mol·K)</strong>. En el Sistema Internacional es 8,314 J/(mol·K). La temperatura siempre va en kelvin: K = °C + 273,15.</p>
<h2>Ejemplo</h2>
<p>1 mol de gas a 0 °C (273,15 K) en 22,4 L ejerce P = 1 · 0,082057 · 273,15 / 22,4 = <strong>1,0006 atm</strong>. Es el famoso volumen molar de 22,4 L en condiciones normales.</p>
<p>Los gases reales se parecen mucho al ideal a presiones bajas y temperaturas altas. A presiones muy altas o cerca de licuarse, el resultado es solo aproximado.</p>
""",
        "faq": [
            ("¿Por qué la temperatura va en kelvin?", "Porque la ecuación necesita una escala que empiece en el cero absoluto. Con grados Celsius saldrían presiones negativas por debajo de 0 °C."),
            ("¿Cuánto vale R?", "0,082057 atm·L/(mol·K), o 8,314 J/(mol·K) en unidades del Sistema Internacional. Es el mismo valor en unidades distintas."),
            ("¿Qué son las condiciones normales?", "0 °C y 1 atm. En ellas 1 mol de gas ideal ocupa unos 22,4 L. La IUPAC usa ahora 0 °C y 1 bar, con 22,7 L por mol."),
        ],
        "relacionadas": ["gramos-a-moles", "kelvin-celsius", "pascales-atmosferas"],
    },
    {
        "slug": "masa-molar",
        "titulo": "Calculadora de masa molar",
        "titulo_seo": "Calculadora de masa molar y composición centesimal",
        "categoria": "ciencia",
        "descripcion": "Calcula la masa molar de una fórmula química (H2SO4, Ca(OH)2, CuSO4·5H2O…) y el porcentaje en masa de cada elemento.",
        "palabras": ["masa molar", "peso molecular", "composicion centesimal", "g/mol", "formula quimica", "porcentaje en masa"],
        "intro": "Escribe la fórmula respetando mayúsculas y minúsculas (Co es cobalto, CO es monóxido de carbono). Admite paréntesis y aguas de hidratación con punto.",
        "campos": [
            {"id": "formula", "etiqueta": "Fórmula química", "tipo": "texto", "valor": "H2SO4",
             "ejemplo": "Por ejemplo: H2O, C6H12O6, Ca(OH)2, Al2(SO4)3, CuSO4·5H2O"},
        ],
        "calculo": r"""
var P = {H:1.008,He:4.0026,Li:6.94,Be:9.0122,B:10.81,C:12.011,N:14.007,O:15.999,F:18.998,Ne:20.180,Na:22.990,Mg:24.305,Al:26.982,Si:28.085,P:30.974,S:32.06,Cl:35.45,Ar:39.95,K:39.098,Ca:40.078,Sc:44.956,Ti:47.867,V:50.942,Cr:51.996,Mn:54.938,Fe:55.845,Co:58.933,Ni:58.693,Cu:63.546,Zn:65.38,Ga:69.723,Ge:72.630,As:74.922,Se:78.971,Br:79.904,Kr:83.798,Rb:85.468,Sr:87.62,Y:88.906,Zr:91.224,Nb:92.906,Mo:95.95,Ru:101.07,Rh:102.91,Pd:106.42,Ag:107.87,Cd:112.41,In:114.82,Sn:118.71,Sb:121.76,Te:127.60,I:126.90,Xe:131.29,Cs:132.91,Ba:137.33,La:138.91,Ce:140.12,Pr:140.91,Nd:144.24,Sm:150.36,Eu:151.96,Gd:157.25,Tb:158.93,Dy:162.50,Ho:164.93,Er:167.26,Tm:168.93,Yb:173.05,Lu:174.97,Hf:178.49,Ta:180.95,W:183.84,Re:186.21,Os:190.23,Ir:192.22,Pt:195.08,Au:196.97,Hg:200.59,Tl:204.38,Pb:207.2,Bi:208.98,Th:232.04,Pa:231.04,U:238.03};
var txt = String(v.formula || "").replace(/\s/g, "");
if (!txt) return "Escribe una fórmula química.";
var cuenta = {}, orden = [];
var partes = txt.split(/[·*.•]/);
for (var k = 0; k < partes.length; k++) {
  var p = partes[k], i = 0, coef = 1, m = p.match(/^\d+/);
  if (!p) return "La fórmula no es válida: revisa los puntos de hidratación.";
  if (m) { coef = Number(m[0]); i = m[0].length; }
  var pila = [{}];
  while (i < p.length) {
    var ch = p[i];
    if (ch === "(" || ch === "[") { pila.push({}); i++; }
    else if (ch === ")" || ch === "]") {
      if (pila.length < 2) return "Hay un paréntesis de cierre sin abrir.";
      i++; var n = ""; while (i < p.length && /\d/.test(p[i])) n += p[i++];
      var sub = pila.pop(), mult = n ? Number(n) : 1, top = pila[pila.length - 1];
      for (var e in sub) top[e] = (top[e] || 0) + sub[e] * mult;
    } else if (/[A-Z]/.test(ch)) {
      var el = ch; i++; if (i < p.length && /[a-z]/.test(p[i])) el += p[i++];
      if (!(el in P)) return "No reconozco el elemento «" + el + "». Revisa las mayúsculas y minúsculas.";
      var n2 = ""; while (i < p.length && /\d/.test(p[i])) n2 += p[i++];
      var t2 = pila[pila.length - 1]; t2[el] = (t2[el] || 0) + (n2 ? Number(n2) : 1);
    } else return "La fórmula tiene un carácter que no entiendo: «" + ch + "».";
  }
  if (pila.length !== 1) return "Falta cerrar un paréntesis.";
  for (var e2 in pila[0]) { if (!(e2 in cuenta)) { cuenta[e2] = 0; orden.push(e2); } cuenta[e2] += pila[0][e2] * coef; }
}
var total = 0, atomos = 0;
orden.forEach(function (e) { total += cuenta[e] * P[e]; atomos += cuenta[e]; });
if (!(total > 0)) return "La fórmula no es válida.";
var fmt = function (y, d) { return y.toLocaleString("es-ES", { maximumFractionDigits: d }); };
var res = [["Masa molar (g/mol)", total, "num"], ["Átomos por molécula (o unidad fórmula)", atomos, "num"]];
orden.forEach(function (e) {
  res.push(["% de " + e + " (" + fmt(cuenta[e], 2) + " × " + fmt(P[e], 3) + ")", cuenta[e] * P[e] / total * 100, "pct"]);
});
return res;
""",
        "explicacion": """
<h2>Cómo se calcula la masa molar</h2>
<p>La masa molar de un compuesto es la suma de las masas atómicas de todos sus átomos, en gramos por mol (g/mol):</p>
<code class="formula">M = Σ (número de átomos × masa atómica)</code>
<p>Usamos las masas atómicas estándar abreviadas de la IUPAC.</p>
<h2>Ejemplo: ácido sulfúrico (H₂SO₄)</h2>
<p>2 · 1,008 + 32,06 + 4 · 15,999 = <strong>98,072 g/mol</strong>.</p>
<p>La <strong>composición centesimal</strong> es el porcentaje de la masa que aporta cada elemento: el oxígeno es 63,996 / 98,072 = 65,25 %, el azufre 32,69 % y el hidrógeno 2,06 %.</p>
<h2>Paréntesis e hidratos</h2>
<p>En Ca(OH)₂ el subíndice 2 multiplica todo el paréntesis. En CuSO₄·5H₂O se suman cinco moléculas de agua a la sal: escribe el punto (o un asterisco) entre las dos partes.</p>
""",
        "faq": [
            ("¿Masa molar y peso molecular son lo mismo?", "Tienen el mismo número. La masa molecular se expresa en unidades de masa atómica (u) para una molécula y la masa molar en g/mol para un mol de moléculas."),
            ("¿Por qué importan las mayúsculas?", "Porque cada elemento empieza por mayúscula: Co es cobalto, pero CO es un carbono y un oxígeno."),
            ("¿Para qué sirve la masa molar?", "Para pasar de gramos a moles y al revés, preparar disoluciones y hacer cálculos estequiométricos."),
        ],
        "relacionadas": ["gramos-a-moles", "molaridad-disolucion", "ley-gases-ideales"],
    },
    {
        "slug": "calor-especifico",
        "titulo": "Calculadora de calor específico (Q = m · c · ΔT)",
        "titulo_seo": "Calculadora de calor: energía para calentar agua u otra sustancia",
        "categoria": "ciencia",
        "descripcion": "Calcula el calor necesario para calentar o enfriar una sustancia (Q = m · c · ΔT) en julios, kcal y kWh, y cuánto tarda con una potencia dada.",
        "palabras": ["calor especifico", "q = m c t", "energia para calentar agua", "calorimetria", "cuanto tarda en hervir"],
        "intro": "Elige la sustancia, pon la masa y las temperaturas inicial y final. Si pones la potencia del aparato, verás cuánto tardaría en el mejor de los casos.",
        "campos": [
            {"id": "sus", "etiqueta": "Sustancia", "tipo": "opciones", "valor": "4186",
             "opciones": [("4186", "Agua líquida (4186 J/kg·°C)"), ("2090", "Hielo (2090 J/kg·°C)"), ("1970", "Aceite de oliva (1970 J/kg·°C)"),
                          ("1005", "Aire (1005 J/kg·°C)"), ("897", "Aluminio (897 J/kg·°C)"), ("840", "Vidrio (840 J/kg·°C)"),
                          ("449", "Hierro (449 J/kg·°C)"), ("385", "Cobre (385 J/kg·°C)"), ("otro", "Otra (escribo el calor específico)")]},
            {"id": "c", "etiqueta": "Calor específico", "valor": 4186, "paso": "any", "min": 0, "unidad": "J/kg·°C",
             "segun": {"sus": {"4186": None, "2090": None, "1970": None, "1005": None, "897": None, "840": None, "449": None, "385": None, "otro": "Calor específico"}}},
            {"id": "m", "etiqueta": "Masa", "valor": 1, "paso": "any", "min": 0, "unidad": "kg", "ayuda": "1 litro de agua pesa 1 kg."},
            {"id": "ti", "etiqueta": "Temperatura inicial", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "tf", "etiqueta": "Temperatura final", "valor": 100, "paso": "any", "unidad": "°C"},
            {"id": "pot", "etiqueta": "Potencia del aparato (opcional)", "valor": 2000, "paso": "any", "min": 0, "unidad": "W"},
        ],
        "calculo": r"""
var c = v.sus === "otro" ? v.c : Number(v.sus);
if (!(c > 0)) return "El calor específico tiene que ser mayor que 0.";
if (!(v.m > 0)) return "La masa tiene que ser mayor que 0.";
var dT = v.tf - v.ti, q = v.m * c * dT;
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
var res = [["Calor necesario (kJ)", q / 1000, "num"], ["Calor necesario (J)", q, "num"], ["Calor necesario (kcal)", q / 4184, "num"],
           ["Energía (kWh)", g(q / 3600000), "texto"], ["Diferencia de temperatura (°C)", dT, "num"]];
if (v.pot > 0) res.push(["Tiempo mínimo con esa potencia (min)", Math.abs(q) / v.pot / 60, "num"]);
if (q < 0) res.push(["Nota", "Es negativo: la sustancia pierde calor al enfriarse.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Fórmula del calor</h2>
<p>El calor que hay que dar a una sustancia para cambiar su temperatura, sin que cambie de estado, es:</p>
<code class="formula">Q = m · c · ΔT</code>
<p>m es la masa (kg), c el calor específico (J/kg·°C), que indica cuánta energía hace falta para subir 1 °C un kilo de esa sustancia, y ΔT la diferencia de temperatura (final − inicial).</p>
<h2>Ejemplo: calentar un litro de agua</h2>
<p>Subir 1 kg de agua de 20 °C a 100 °C: Q = 1 · 4186 · 80 = <strong>334 880 J</strong> (335 kJ, 80 kcal o 0,093 kWh). Con un hervidor de 2000 W tardaría como mínimo 334 880 / 2000 = 167 s, unos <strong>2,8 minutos</strong>. En la práctica tarda algo más porque parte del calor se pierde.</p>
<h2>Cambios de estado</h2>
<p>Esta fórmula no incluye el calor para fundir o evaporar. Para convertir 1 kg de agua a 100 °C en vapor hacen falta además unos 2 257 kJ (calor latente).</p>
""",
        "faq": [
            ("¿Por qué el agua tarda tanto en calentarse?", "Porque tiene un calor específico muy alto (4186 J/kg·°C): necesita mucha energía por cada grado. Por eso también tarda en enfriarse y suaviza el clima de la costa."),
            ("¿Qué es una caloría?", "La energía para subir 1 g de agua 1 °C: 4,184 J. La kilocaloría (kcal), la de los alimentos, son 1000 calorías."),
            ("¿El tiempo calculado es exacto?", "Es el mínimo teórico, si toda la potencia se convierte en calor dentro de la sustancia. Siempre hay pérdidas, así que en la realidad tarda más."),
        ],
        "relacionadas": ["julios-a-calorias-kwh", "trabajo-y-potencia-fisica", "kelvin-celsius"],
    },
    {
        "slug": "ley-de-snell",
        "titulo": "Calculadora de la ley de Snell (refracción de la luz)",
        "titulo_seo": "Calculadora de la ley de Snell: ángulo de refracción y ángulo límite",
        "categoria": "ciencia",
        "descripcion": "Calcula el ángulo de refracción de la luz al pasar de un medio a otro con la ley de Snell, el ángulo límite y si hay reflexión total.",
        "palabras": ["ley de snell", "refraccion", "angulo de refraccion", "indice de refraccion", "angulo limite", "reflexion total"],
        "intro": "Elige el medio de donde viene la luz y el medio al que entra, y pon el ángulo de incidencia medido desde la normal (la perpendicular a la superficie).",
        "campos": [
            {"id": "m1", "etiqueta": "Medio de origen", "tipo": "opciones", "valor": "1.0003",
             "opciones": [("1.0003", "Aire (n = 1,0003)"), ("1.333", "Agua (n = 1,333)"), ("1.36", "Alcohol etílico (n = 1,36)"), ("1.49", "Metacrilato (n = 1,49)"),
                          ("1.52", "Vidrio común (n = 1,52)"), ("2.42", "Diamante (n = 2,42)"), ("otro", "Otro (escribo el índice)")]},
            {"id": "n1", "etiqueta": "Índice de refracción del medio de origen", "valor": 1, "paso": "any", "min": 1,
             "segun": {"m1": {"1.0003": None, "1.333": None, "1.36": None, "1.49": None, "1.52": None, "2.42": None, "otro": "Índice de refracción del medio de origen"}}},
            {"id": "m2", "etiqueta": "Medio al que entra", "tipo": "opciones", "valor": "1.333",
             "opciones": [("1.0003", "Aire (n = 1,0003)"), ("1.333", "Agua (n = 1,333)"), ("1.36", "Alcohol etílico (n = 1,36)"), ("1.49", "Metacrilato (n = 1,49)"),
                          ("1.52", "Vidrio común (n = 1,52)"), ("2.42", "Diamante (n = 2,42)"), ("otro", "Otro (escribo el índice)")]},
            {"id": "n2", "etiqueta": "Índice de refracción del medio al que entra", "valor": 1.5, "paso": "any", "min": 1,
             "segun": {"m2": {"1.0003": None, "1.333": None, "1.36": None, "1.49": None, "1.52": None, "2.42": None, "otro": "Índice de refracción del medio al que entra"}}},
            {"id": "ang", "etiqueta": "Ángulo de incidencia", "valor": 30, "paso": "any", "min": 0, "max": 90, "unidad": "°"},
        ],
        "calculo": r"""
var n1 = v.m1 === "otro" ? v.n1 : Number(v.m1), n2 = v.m2 === "otro" ? v.n2 : Number(v.m2);
if (!(n1 > 0) || !(n2 > 0)) return "Los índices de refracción tienen que ser mayores que 0.";
if (v.ang < 0 || v.ang >= 90) return "El ángulo de incidencia tiene que estar entre 0° y 90° (sin llegar a 90°).";
var s = n1 * Math.sin(v.ang * Math.PI / 180) / n2;
var lim = n1 > n2 ? Math.asin(n2 / n1) * 180 / Math.PI : null;
var res = [];
if (s > 1) {
  res.push(["Ángulo de refracción", "No hay: reflexión total interna", "texto"]);
} else {
  var r = Math.asin(s) * 180 / Math.PI;
  res.push(["Ángulo de refracción (°)", r, "num"]);
  res.push(["La luz se desvía", r < v.ang ? "Hacia la normal (entra en un medio más denso ópticamente)" : (r > v.ang ? "Alejándose de la normal" : "No se desvía"), "texto"]);
}
res.push(["Ángulo límite (°)", lim === null ? "No hay (solo existe si el primer medio tiene mayor índice)" : lim.toLocaleString("es-ES", { maximumFractionDigits: 2 }), "texto"]);
res.push(["Velocidad de la luz en el medio de origen (km/s)", 299792.458 / n1, "num"]);
res.push(["Velocidad de la luz en el medio al que entra (km/s)", 299792.458 / n2, "num"]);
return res;
""",
        "explicacion": """
<h2>La ley de Snell</h2>
<p>Cuando la luz pasa de un medio a otro cambia de velocidad y se desvía. La ley de Snell relaciona los ángulos con los índices de refracción de los dos medios:</p>
<code class="formula">n₁ · sen θ₁ = n₂ · sen θ₂</code>
<p>Los ángulos se miden desde la <strong>normal</strong>, la línea perpendicular a la superficie. El índice de refracción es n = c / v: cuántas veces más despacio va la luz en ese medio que en el vacío.</p>
<h2>Ejemplo</h2>
<p>Un rayo pasa del aire (n = 1,0003) al agua (n = 1,333) con 30°: sen θ₂ = 1,0003 · 0,5 / 1,333 = 0,3752, así que θ₂ = <strong>22,04°</strong>. La luz se acerca a la normal.</p>
<h2>Ángulo límite y reflexión total</h2>
<p>Si la luz va de un medio con más índice a otro con menos (del agua al aire), hay un ángulo a partir del cual ya no sale: toda la luz se refleja. Ese ángulo límite es sen θ<sub>L</sub> = n₂ / n₁. Del agua al aire vale unos 48,6°. Así funciona la fibra óptica.</p>
""",
        "faq": [
            ("¿Por qué un lápiz parece roto dentro de un vaso de agua?", "Porque la luz que sale del agua se desvía al pasar al aire, y el ojo ve la parte sumergida en un sitio distinto del real."),
            ("¿Qué es el índice de refracción?", "La relación entre la velocidad de la luz en el vacío y en el medio. En el agua es 1,333: la luz va 1,333 veces más despacio que en el vacío."),
            ("¿El índice depende del color de la luz?", "Sí, un poco: por eso un prisma separa los colores. Los valores habituales se dan para la luz amarilla (589 nm)."),
        ],
        "relacionadas": ["frecuencia-longitud-onda", "seno-coseno-tangente", "grados-a-radianes"],
    },
    {
        "slug": "periodo-pendulo",
        "titulo": "Calculadora del periodo de un péndulo simple",
        "titulo_seo": "Calculadora del periodo de un péndulo: T = 2π√(L/g)",
        "categoria": "ciencia",
        "descripcion": "Calcula el periodo y la frecuencia de un péndulo simple según su longitud, o la longitud que necesita para un periodo dado.",
        "palabras": ["periodo pendulo", "pendulo simple", "t = 2 pi raiz l g", "longitud pendulo", "frecuencia pendulo"],
        "intro": "Pon la longitud del hilo (desde el punto de sujeción hasta el centro de la masa) o el periodo que quieres conseguir.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "periodo",
             "opciones": [("periodo", "El periodo a partir de la longitud"), ("longitud", "La longitud para un periodo")]},
            {"id": "l", "etiqueta": "Longitud del péndulo", "valor": 1, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"modo": {"longitud": None}}},
            {"id": "t", "etiqueta": "Periodo deseado (ida y vuelta)", "valor": 2, "paso": "any", "min": 0, "unidad": "s",
             "segun": {"modo": {"periodo": None}}},
            {"id": "amp", "etiqueta": "Amplitud (ángulo máximo)", "valor": 10, "paso": "any", "min": 0, "max": 90, "unidad": "°",
             "ayuda": "Con ángulos pequeños el periodo casi no depende de la amplitud."},
            {"id": "g", "etiqueta": "Gravedad", "valor": 9.81, "paso": "any", "min": 0, "unidad": "m/s²"},
        ],
        "calculo": r"""
if (!(v.g > 0)) return "La gravedad tiene que ser mayor que 0.";
if (v.amp < 0 || v.amp > 90) return "La amplitud tiene que estar entre 0° y 90°.";
var th = v.amp * Math.PI / 180, corr = 1 + th * th / 16 + 11 * Math.pow(th, 4) / 3072;
var L, T0;
if (v.modo === "periodo") {
  L = v.l; if (!(L > 0)) return "La longitud tiene que ser mayor que 0.";
  T0 = 2 * Math.PI * Math.sqrt(L / v.g);
} else {
  if (!(v.t > 0)) return "El periodo tiene que ser mayor que 0.";
  T0 = v.t / corr; L = v.g * Math.pow(T0 / (2 * Math.PI), 2);
}
var T = T0 * corr;
return [["Periodo con la amplitud indicada (s)", T, "num"], ["Periodo para oscilaciones pequeñas (s)", T0, "num"],
        ["Longitud (m)", L, "num"], ["Frecuencia (Hz)", 1 / T, "num"], ["Oscilaciones por minuto", 60 / T, "num"]];
""",
        "explicacion": """
<h2>Fórmula del péndulo simple</h2>
<p>Para oscilaciones pequeñas (menos de unos 15°), el periodo de un péndulo solo depende de su longitud y de la gravedad:</p>
<code class="formula">T = 2π · √(L / g)</code>
<p>No depende de la masa que cuelga. Con amplitudes mayores el periodo crece un poco; lo corregimos con la aproximación T ≈ T₀ · (1 + θ²/16 + 11θ⁴/3072), con θ en radianes.</p>
<h2>Ejemplo</h2>
<p>Un péndulo de 1 m en la Tierra: T = 2π · √(1 / 9,81) = <strong>2,006 s</strong>. Con 10° de amplitud sube a 2,010 s. Un «péndulo que bate segundos» (1 s por cada lado, 2 s de periodo) mide unos 99,4 cm.</p>
<p>Para despejar la longitud: L = g · (T / 2π)².</p>
""",
        "faq": [
            ("¿Influye la masa en el periodo?", "No. Un péndulo de plomo y uno de madera con la misma longitud oscilan igual (si el aire no los frena)."),
            ("¿Qué es el periodo?", "El tiempo de una oscilación completa: ir y volver al punto de partida. La frecuencia es su inversa: oscilaciones por segundo."),
            ("¿Por qué los relojes de péndulo se ajustan con la longitud?", "Porque el periodo depende de la longitud: alargando el péndulo el reloj va más lento y acortándolo va más rápido."),
        ],
        "relacionadas": ["raiz-cuadrada", "caida-libre", "frecuencia-longitud-onda"],
    },
    {
        "slug": "ley-de-hooke",
        "titulo": "Calculadora de la ley de Hooke (muelles)",
        "titulo_seo": "Calculadora de la ley de Hooke: fuerza, constante y alargamiento",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza de un muelle, su constante elástica o cuánto se estira con la ley de Hooke (F = k · x), y la energía elástica.",
        "palabras": ["ley de hooke", "f = k x", "constante elastica", "muelle", "resorte", "alargamiento", "energia elastica"],
        "intro": "Elige qué quieres calcular. El alargamiento es lo que se estira o se comprime el muelle respecto a su longitud en reposo.",
        "campos": [
            {"id": "que", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "fuerza",
             "opciones": [("fuerza", "La fuerza"), ("k", "La constante elástica (k)"), ("x", "El alargamiento")]},
            {"id": "f", "etiqueta": "Fuerza aplicada", "valor": 10, "paso": "any", "min": 0, "unidad": "N", "segun": {"que": {"fuerza": None}}},
            {"id": "k", "etiqueta": "Constante elástica (k)", "valor": 200, "paso": "any", "min": 0, "unidad": "N/m", "segun": {"que": {"k": None}}},
            {"id": "x", "etiqueta": "Alargamiento", "valor": 5, "paso": "any", "min": 0, "unidad": "cm", "segun": {"que": {"x": None}}},
        ],
        "calculo": r"""
var f = v.f, k = v.k, x = v.x / 100;
if (v.que === "fuerza") { if (k < 0 || x < 0) return "Los datos no pueden ser negativos."; f = k * x; }
else if (v.que === "k") { if (!(x > 0)) return "El alargamiento tiene que ser mayor que 0."; k = f / x; }
else { if (!(k > 0)) return "La constante tiene que ser mayor que 0."; x = f / k; }
if (f < 0 || k < 0 || x < 0) return "Los datos no pueden ser negativos.";
return [["Fuerza (N)", f, "num"], ["Constante elástica (N/m)", k, "num"], ["Alargamiento (cm)", x * 100, "num"],
        ["Energía elástica almacenada (J)", 0.5 * k * x * x, "num"], ["Masa que colgada daría esa fuerza (kg)", f / 9.80665, "num"]];
""",
        "explicacion": """
<h2>La ley de Hooke</h2>
<p>Un muelle se estira en proporción a la fuerza que tira de él, mientras no se pase de su límite elástico:</p>
<code class="formula">F = k · x</code>
<p>k es la <strong>constante elástica</strong> (N/m): cuanto mayor, más duro es el muelle. x es el alargamiento en metros. La energía que guarda el muelle estirado es E = ½ · k · x².</p>
<h2>Ejemplo</h2>
<p>Un muelle de 200 N/m estirado 5 cm (0,05 m) hace una fuerza de 200 · 0,05 = <strong>10 N</strong>, lo mismo que pesa una masa de 1,02 kg. Guarda ½ · 200 · 0,05² = 0,25 J.</p>
<h2>Cómo medir k en casa</h2>
<p>Cuelga una masa conocida del muelle y mide cuánto se estira. Si 0,5 kg (4,9 N) lo estiran 2,5 cm, k = 4,9 / 0,025 = 196 N/m.</p>
""",
        "faq": [
            ("¿Siempre se cumple la ley de Hooke?", "Solo en la zona elástica. Si estiras demasiado, el muelle se deforma para siempre y deja de ser proporcional."),
            ("¿Vale también para comprimir?", "Sí. Al comprimir un muelle, x es lo que se acorta y la fuerza empuja hacia fuera con el mismo valor k · x."),
            ("¿Cómo se combinan dos muelles?", "En paralelo las constantes se suman (k₁ + k₂). En serie se suman sus inversas: 1/k = 1/k₁ + 1/k₂."),
        ],
        "relacionadas": ["segunda-ley-newton", "newton-a-kilogramos", "energia-cinetica-potencial"],
    },
    {
        "slug": "desintegracion-radiactiva",
        "titulo": "Calculadora de desintegración radiactiva y vida media",
        "titulo_seo": "Calculadora de desintegración radiactiva y datación por carbono 14",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto queda de un isótopo radiactivo tras un tiempo según su semivida, o la antigüedad de una muestra (datación por carbono 14).",
        "palabras": ["desintegracion radiactiva", "vida media", "semivida", "periodo de semidesintegracion", "carbono 14", "datacion"],
        "intro": "Elige el isótopo (o escribe su semivida) y qué quieres saber: cuánto queda tras un tiempo o cuánto tiempo ha pasado según lo que queda.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "queda",
             "opciones": [("queda", "Cuánto queda tras un tiempo"), ("edad", "Cuánto tiempo ha pasado (datación)")]},
            {"id": "iso", "etiqueta": "Isótopo", "tipo": "opciones", "valor": "5730",
             "opciones": [("5730", "Carbono 14 (5730 años)"), ("12.32", "Tritio, hidrógeno 3 (12,32 años)"), ("28.79", "Estroncio 90 (28,79 años)"),
                          ("30.08", "Cesio 137 (30,08 años)"), ("0.021972", "Yodo 131 (8,02 días)"), ("1600", "Radio 226 (1600 años)"),
                          ("24110", "Plutonio 239 (24 110 años)"), ("4.468e9", "Uranio 238 (4468 millones de años)"), ("otro", "Otro (escribo la semivida)")]},
            {"id": "semi", "etiqueta": "Semivida", "valor": 10, "paso": "any", "min": 0,
             "segun": {"iso": {"5730": None, "12.32": None, "28.79": None, "30.08": None, "0.021972": None, "1600": None, "24110": None, "4.468e9": None, "otro": "Semivida (en la unidad de tiempo elegida)"}}},
            {"id": "ut", "etiqueta": "Unidad de tiempo", "tipo": "opciones", "valor": "a",
             "opciones": [("a", "Años"), ("d", "Días"), ("h", "Horas"), ("min", "Minutos"), ("s", "Segundos")]},
            {"id": "n0", "etiqueta": "Cantidad inicial", "valor": 100, "paso": "any", "min": 0, "ayuda": "En gramos, átomos o lo que quieras: el resultado sale en la misma unidad.",
             "segun": {"modo": {"edad": None}}},
            {"id": "t", "etiqueta": "Tiempo transcurrido", "valor": 11460, "paso": "any", "min": 0, "segun": {"modo": {"edad": None}}},
            {"id": "pr", "etiqueta": "Porcentaje que queda", "valor": 25, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "segun": {"modo": {"queda": None}}},
        ],
        "calculo": r"""
var anio = {a: 1, d: 1 / 365.25, h: 1 / 8766, min: 1 / 525960, s: 1 / 31557600}[v.ut];
var nombre = {a: "años", d: "días", h: "horas", min: "minutos", s: "segundos"}[v.ut];
var semi = v.iso === "otro" ? v.semi : Number(v.iso) / anio;
if (!(semi > 0)) return "La semivida tiene que ser mayor que 0.";
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
var lam = Math.LN2 / semi, res = [];
if (v.modo === "queda") {
  if (v.t < 0 || v.n0 < 0) return "Los datos no pueden ser negativos.";
  var f = Math.pow(0.5, v.t / semi);
  res = [["Cantidad que queda", v.n0 * f, "num"], ["Porcentaje que queda", f * 100, "pct"],
         ["Cantidad desintegrada", v.n0 * (1 - f), "num"], ["Semividas transcurridas", v.t / semi, "num"]];
} else {
  if (!(v.pr > 0) || v.pr > 100) return "El porcentaje que queda tiene que estar entre 0 y 100 (sin ser 0).";
  var t = semi * Math.log(100 / v.pr) / Math.LN2;
  res = [["Tiempo transcurrido (" + nombre + ")", g(t), "texto"], ["Semividas transcurridas", t / semi, "num"]];
}
res.push(["Semivida (" + nombre + ")", g(semi), "texto"]);
res.push(["Constante de desintegración λ (1/" + nombre.replace(/s$/, "").replace(/e$/, "") + ")", g(lam), "texto"]);
res.push(["Vida media τ (" + nombre + ")", g(1 / lam), "texto"]);
return res;
""",
        "explicacion": """
<h2>Ley de la desintegración radiactiva</h2>
<p>Un isótopo radiactivo pierde la mitad de sus átomos cada cierto tiempo, llamado <strong>semivida</strong> o periodo de semidesintegración (T½):</p>
<code class="formula">N = N₀ · (½)^(t / T½)</code>
<p>La constante de desintegración es λ = ln 2 / T½ y la <strong>vida media</strong> (el tiempo medio que vive un átomo) es τ = 1 / λ = T½ / ln 2, un 44 % mayor que la semivida.</p>
<h2>Ejemplo: carbono 14</h2>
<p>El carbono 14 tiene una semivida de 5730 años. De 100 g, tras 11 460 años (dos semividas) quedan 100 · ¼ = <strong>25 g</strong>.</p>
<h2>Datación</h2>
<p>Al revés, si una muestra conserva el 25 % del carbono 14 que tenía un ser vivo, han pasado t = T½ · log₂(100 / 25) = 2 · 5730 = <strong>11 460 años</strong>. El método sirve hasta unos 50 000 años.</p>
""",
        "faq": [
            ("¿Semivida y vida media son lo mismo?", "No, aunque a menudo se confunden. La semivida es el tiempo en que queda la mitad; la vida media es 1/λ, unas 1,44 veces la semivida."),
            ("¿Llega a desaparecer del todo?", "En teoría nunca llega a cero, pero tras 10 semividas queda menos del 0,1 %, y en la práctica se considera inapreciable."),
            ("¿Por qué el carbono 14 no sirve para fechar dinosaurios?", "Porque tras unos 50 000 años queda tan poco que no se puede medir. Para rocas antiguas se usan isótopos de semivida larga, como el uranio o el potasio 40."),
        ],
        "relacionadas": ["ecuacion-exponencial", "logaritmos", "notacion-cientifica"],
    },
    {
        "slug": "fuerza-gravitatoria",
        "titulo": "Calculadora de fuerza gravitatoria (ley de gravitación universal)",
        "titulo_seo": "Calculadora de la ley de gravitación universal de Newton",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza de atracción gravitatoria entre dos masas con la ley de Newton, F = G · m₁ · m₂ / r², y la gravedad en la superficie.",
        "palabras": ["fuerza gravitatoria", "gravitacion universal", "ley de newton gravedad", "constante g", "atraccion entre masas"],
        "intro": "Elige un ejemplo o escribe las dos masas y la distancia entre sus centros. Puedes usar notación científica: 5.972e24 es 5,972 × 10²⁴.",
        "campos": [
            {"id": "caso", "etiqueta": "Ejemplo", "tipo": "opciones", "valor": "propio",
             "opciones": [("propio", "Escribo mis datos"), ("tl", "Tierra y Luna"), ("ts", "Tierra y Sol"), ("pt", "Persona de 70 kg en la superficie de la Tierra")]},
            {"id": "m1", "etiqueta": "Masa 1", "valor": 70, "paso": "any", "min": 0, "unidad": "kg", "segun": {"caso": {"tl": None, "ts": None, "pt": None}}},
            {"id": "m2", "etiqueta": "Masa 2", "valor": 60, "paso": "any", "min": 0, "unidad": "kg", "segun": {"caso": {"tl": None, "ts": None, "pt": None}}},
            {"id": "r", "etiqueta": "Distancia entre los centros", "valor": 1, "paso": "any", "min": 0, "segun": {"caso": {"tl": None, "ts": None, "pt": None}}},
            {"id": "ur", "etiqueta": "Unidad de la distancia", "tipo": "opciones", "valor": "m",
             "opciones": [("m", "Metros"), ("km", "Kilómetros")], "segun": {"caso": {"tl": None, "ts": None, "pt": None}}},
        ],
        "calculo": r"""
var G = 6.6743e-11, m1 = v.m1, m2 = v.m2, r = v.r * (v.ur === "km" ? 1000 : 1);
if (v.caso === "tl") { m1 = 5.972e24; m2 = 7.342e22; r = 3.844e8; }
else if (v.caso === "ts") { m1 = 5.972e24; m2 = 1.989e30; r = 1.496e11; }
else if (v.caso === "pt") { m1 = 5.972e24; m2 = 70; r = 6.371e6; }
if (!(r > 0)) return "La distancia tiene que ser mayor que 0.";
if (m1 < 0 || m2 < 0) return "Las masas no pueden ser negativas.";
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
var F = G * m1 * m2 / (r * r);
return [["Fuerza de atracción (N)", g(F), "texto"], ["Equivale al peso de (kg)", g(F / 9.80665), "texto"],
        ["Aceleración que sufre la masa 1 (m/s²)", m1 > 0 ? g(F / m1) : "—", "texto"],
        ["Aceleración que sufre la masa 2 (m/s²)", m2 > 0 ? g(F / m2) : "—", "texto"],
        ["Masa 1 (kg)", g(m1), "texto"], ["Masa 2 (kg)", g(m2), "texto"], ["Distancia (m)", g(r), "texto"]];
""",
        "explicacion": """
<h2>Ley de gravitación universal</h2>
<p>Dos masas cualesquiera se atraen con una fuerza proporcional al producto de sus masas e inversamente proporcional al cuadrado de la distancia entre sus centros:</p>
<code class="formula">F = G · m₁ · m₂ / r²</code>
<p>G es la constante de gravitación universal: <strong>6,6743 × 10⁻¹¹ N·m²/kg²</strong> (valor CODATA 2018).</p>
<h2>Ejemplos</h2>
<p>Dos personas de 70 y 60 kg a 1 m se atraen con 6,6743 × 10⁻¹¹ · 70 · 60 = <strong>2,8 × 10⁻⁷ N</strong>: imperceptible. En cambio, la Tierra atrae a una persona de 70 kg con unos 687 N, que es su peso, y la aceleración que le da es la gravedad, unos 9,82 m/s².</p>
<p>Si duplicas la distancia, la fuerza se divide entre cuatro.</p>
""",
        "faq": [
            ("¿Por qué no notamos la atracción entre objetos?", "Porque G es diminuta. Solo masas enormes, como planetas y estrellas, producen fuerzas apreciables."),
            ("¿La Tierra también es atraída por mí?", "Sí, con la misma fuerza (tercera ley de Newton). Pero como la masa de la Tierra es enorme, su aceleración es despreciable."),
            ("¿Qué distancia hay que poner?", "La distancia entre los centros de las dos masas. Para un objeto en la superficie de la Tierra, el radio terrestre (unos 6371 km)."),
        ],
        "relacionadas": ["segunda-ley-newton", "notacion-cientifica", "caida-libre"],
    },
    {
        "slug": "potencia-electrica-energia",
        "titulo": "Calculadora de potencia y energía eléctrica (julios y kWh)",
        "titulo_seo": "Potencia y energía eléctrica: P = V · I y E = P · t",
        "categoria": "ciencia",
        "descripcion": "Calcula la potencia de un aparato (P = V · I) y la energía que consume en julios y en kWh según el tiempo que funciona, con su coste.",
        "palabras": ["potencia electrica", "energia electrica", "julios a kwh", "p = v i", "e = p t", "vatios hora"],
        "intro": "Pon la potencia del aparato, o la tensión y la corriente, y cuánto tiempo funciona. Verás la energía en julios, vatios hora y kWh.",
        "campos": [
            {"id": "modo", "etiqueta": "Conozco", "tipo": "opciones", "valor": "p",
             "opciones": [("p", "La potencia en vatios"), ("vi", "La tensión y la corriente")]},
            {"id": "p", "etiqueta": "Potencia", "valor": 2000, "paso": "any", "min": 0, "unidad": "W", "segun": {"modo": {"vi": None}}},
            {"id": "volt", "etiqueta": "Tensión", "valor": 230, "paso": "any", "min": 0, "unidad": "V", "segun": {"modo": {"p": None}}},
            {"id": "amp", "etiqueta": "Corriente", "valor": 5, "paso": "any", "min": 0, "unidad": "A", "segun": {"modo": {"p": None}}},
            {"id": "t", "etiqueta": "Tiempo de funcionamiento", "valor": 30, "paso": "any", "min": 0},
            {"id": "ut", "etiqueta": "Unidad del tiempo", "tipo": "opciones", "valor": "min",
             "opciones": [("s", "Segundos"), ("min", "Minutos"), ("h", "Horas")]},
            {"id": "precio", "etiqueta": "Precio de la luz (opcional)", "valor": 0.15, "paso": "any", "min": 0, "unidad": "€/kWh",
             "ayuda": "Ponlo a 0 si solo quieres la energía."},
        ],
        "calculo": r"""
var P = v.modo === "vi" ? v.volt * v.amp : v.p;
if (P < 0 || v.t < 0) return "La potencia y el tiempo no pueden ser negativos.";
var seg = v.t * (v.ut === "h" ? 3600 : v.ut === "min" ? 60 : 1);
var J = P * seg, kWh = J / 3.6e6;
var res = [["Energía consumida (kWh)", kWh.toLocaleString("es-ES", { maximumFractionDigits: 4 }), "texto"],
           ["Energía (julios)", J, "int"], ["Energía (kilojulios)", J / 1000, "num"],
           ["Energía (vatios hora)", J / 3600, "num"], ["Potencia (W)", P, "num"],
           ["Energía (kilocalorías)", J / 4184, "num"]];
if (v.modo === "vi" && v.volt > 0) res.push(["Resistencia equivalente (Ω)", v.volt / (v.amp || NaN), "num"]);
if (v.precio > 0) res.push(["Coste de la energía", kWh * v.precio, "eur"]);
return res;
""",
        "explicacion": """
<h2>Potencia eléctrica</h2>
<p>La potencia es la energía que consume un aparato por segundo. Se mide en vatios (W) y se obtiene multiplicando la tensión por la corriente:</p>
<code class="formula">P = V · I</code>
<h2>Energía consumida</h2>
<p>La energía es la potencia por el tiempo. En el Sistema Internacional se mide en julios (1 J = 1 W durante 1 s); en las facturas de la luz se usa el kilovatio hora:</p>
<code class="formula">E (J) = P (W) · t (s) &nbsp;&nbsp; 1 kWh = 3 600 000 J</code>
<h2>Ejemplo</h2>
<p>Un secador de 2000 W encendido 30 minutos (1800 s) consume 2000 · 1800 = 3 600 000 J, es decir, <strong>1 kWh</strong>. A 0,15 €/kWh cuesta 0,15 €.</p>
<p>Con tensión y corriente: un aparato a 230 V que toma 5 A tiene 230 · 5 = 1150 W de potencia.</p>
""",
        "faq": [
            ("¿Cuántos julios tiene un kWh?", "3 600 000 julios (3,6 MJ): 1000 vatios durante 3600 segundos."),
            ("¿Qué diferencia hay entre potencia y energía?", "La potencia es el ritmo al que se consume la energía (W); la energía es el total consumido en un tiempo (J o kWh). Un aparato potente apenas gasta si funciona poco rato."),
            ("¿La fórmula P = V · I vale para cualquier aparato?", "Vale en corriente continua y en aparatos resistivos (estufas, hervidores). En motores o fuentes de alimentación en alterna hay que multiplicar además por el factor de potencia, que suele estar entre 0,8 y 1."),
        ],
        "relacionadas": ["consumo-electrico", "julios-a-calorias-kwh", "ley-de-ohm", "vatios-a-amperios"],
    },
    {
        "slug": "empuje-arquimedes",
        "titulo": "Calculadora del principio de Arquímedes: empuje y flotación",
        "titulo_seo": "Principio de Arquímedes: calcula el empuje y si un objeto flota",
        "categoria": "ciencia",
        "descripcion": "Calcula el empuje de un líquido sobre un objeto (E = ρ · V · g), su peso aparente, si flota o se hunde y qué parte queda sumergida.",
        "palabras": ["principio de arquimedes", "empuje", "flotacion", "peso aparente", "e = d v g", "flota o se hunde", "fuerza de empuje"],
        "intro": "Elige el líquido y pon el volumen y la masa del objeto. Verás la fuerza de empuje, su peso dentro del líquido y si flota.",
        "campos": [
            {"id": "liq", "etiqueta": "Líquido", "tipo": "opciones", "valor": "1000",
             "opciones": [("1000", "Agua dulce (1000 kg/m³)"), ("1025", "Agua de mar (1025 kg/m³)"), ("920", "Aceite de oliva (920 kg/m³)"),
                          ("789", "Alcohol etílico (789 kg/m³)"), ("13534", "Mercurio (13 534 kg/m³)"), ("otro", "Otro líquido")]},
            {"id": "rho", "etiqueta": "Densidad del líquido", "valor": 1000, "paso": "any", "min": 0, "unidad": "kg/m³",
             "segun": {"liq": {"1000": None, "1025": None, "920": None, "789": None, "13534": None}}},
            {"id": "vol", "etiqueta": "Volumen del objeto", "valor": 2, "paso": "any", "min": 0, "unidad": "litros",
             "ayuda": "1 litro = 1 dm³ = 0,001 m³."},
            {"id": "m", "etiqueta": "Masa del objeto", "valor": 1.5, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
var rho = v.liq === "otro" ? v.rho : Number(v.liq);
if (!(rho > 0)) return "La densidad del líquido tiene que ser mayor que 0.";
if (!(v.vol > 0)) return "El volumen del objeto tiene que ser mayor que 0.";
if (v.m < 0) return "La masa no puede ser negativa.";
var g = 9.80665, V = v.vol / 1000;
var E = rho * V * g, P = v.m * g, dObj = v.m / V;
var flota = dObj < rho;
var res = [["Empuje con el objeto entero sumergido (N)", E, "num"], ["Peso del objeto (N)", P, "num"],
           ["Densidad del objeto (kg/m³)", dObj, "num"],
           ["¿Qué hace?", flota ? "Flota" : (dObj === rho ? "Queda en equilibrio entre dos aguas" : "Se hunde"), "texto"]];
if (flota) {
  res.push(["Parte sumergida al flotar", dObj / rho * 100, "pct"]);
  res.push(["Fuerza para hundirlo del todo (N)", E - P, "num"]);
} else {
  res.push(["Peso aparente dentro del líquido (N)", P - E, "num"]);
  res.push(["Peso aparente (kg)", (P - E) / g, "num"]);
}
return res;
""",
        "explicacion": """
<h2>El principio de Arquímedes</h2>
<p>Todo cuerpo sumergido en un líquido recibe un empuje hacia arriba igual al peso del líquido que desaloja:</p>
<code class="formula">E = ρ<sub>líquido</sub> · V<sub>sumergido</sub> · g</code>
<p>ρ es la densidad del líquido en kg/m³, V el volumen sumergido en m³ y g la gravedad (9,81 m/s²). El empuje sale en newtons.</p>
<h2>¿Flota o se hunde?</h2>
<p>Basta con comparar densidades. Si el objeto es menos denso que el líquido, flota, y la parte que queda bajo el agua es el cociente de las dos densidades. Si es más denso, se hunde, y dentro del líquido «pesa» menos: su peso aparente es el peso menos el empuje.</p>
<h2>Ejemplo</h2>
<p>Un objeto de 2 litros (0,002 m³) y 1,5 kg en agua dulce recibe, entero sumergido, un empuje de 1000 · 0,002 · 9,81 = <strong>19,6 N</strong>. Su peso es 1,5 · 9,81 = 14,7 N, menor que el empuje, así que flota. Su densidad es 750 kg/m³, de modo que queda sumergido el 750 / 1000 = <strong>75 %</strong>.</p>
""",
        "faq": [
            ("¿Por qué un barco de acero flota?", "Porque es hueco: su densidad media (acero más el aire de dentro) es menor que la del agua. Desaloja mucha agua con poca masa."),
            ("¿Se flota más en el mar que en una piscina?", "Sí. El agua de mar es algo más densa (unos 1025 kg/m³), así que con el mismo volumen sumergido el empuje es mayor. En el mar Muerto, con más de 1200 kg/m³, se flota sin esfuerzo."),
            ("¿Qué es el peso aparente?", "Lo que marcaría una balanza si pesaras el objeto dentro del líquido: su peso real menos el empuje. Por eso cuesta menos levantar una piedra bajo el agua."),
        ],
        "relacionadas": ["presion-hidrostatica", "densidad-masa-volumen", "segunda-ley-newton"],
    },
    {
        "slug": "efecto-doppler",
        "titulo": "Calculadora del efecto Doppler (sonido)",
        "titulo_seo": "Efecto Doppler: frecuencia que oyes de una fuente en movimiento",
        "categoria": "ciencia",
        "descripcion": "Calcula la frecuencia que percibe un observador cuando la fuente de sonido o él mismo se mueven, con el efecto Doppler: sirenas, trenes o coches.",
        "palabras": ["efecto doppler", "frecuencia percibida", "doppler sonido", "sirena ambulancia", "formula doppler", "fuente en movimiento"],
        "intro": "Pon la frecuencia que emite la fuente, cómo se mueven la fuente y el observador y a qué velocidad. Verás el tono que se oye.",
        "campos": [
            {"id": "f", "etiqueta": "Frecuencia que emite la fuente", "valor": 700, "paso": "any", "min": 0, "unidad": "Hz"},
            {"id": "dirf", "etiqueta": "La fuente (lo que suena)", "tipo": "opciones", "valor": "acerca",
             "opciones": [("acerca", "Se acerca al observador"), ("aleja", "Se aleja del observador"), ("quieta", "Está quieta")]},
            {"id": "vf", "etiqueta": "Velocidad de la fuente", "valor": 90, "paso": "any", "min": 0, "unidad": "km/h",
             "segun": {"dirf": {"quieta": None}}},
            {"id": "diro", "etiqueta": "El observador (quien oye)", "tipo": "opciones", "valor": "quieto",
             "opciones": [("quieto", "Está quieto"), ("acerca", "Se acerca a la fuente"), ("aleja", "Se aleja de la fuente")]},
            {"id": "vo", "etiqueta": "Velocidad del observador", "valor": 0, "paso": "any", "min": 0, "unidad": "km/h",
             "segun": {"diro": {"quieto": None}}},
            {"id": "c", "etiqueta": "Velocidad del sonido", "valor": 343, "paso": "any", "min": 1, "unidad": "m/s",
             "ayuda": "343 m/s en aire a 20 °C; unos 1480 m/s en agua."},
        ],
        "calculo": r"""
if (!(v.f > 0)) return "La frecuencia tiene que ser mayor que 0.";
var c = v.c;
var vs = v.dirf === "quieta" ? 0 : v.vf / 3.6, vo = v.diro === "quieto" ? 0 : v.vo / 3.6;
if (vs < 0 || vo < 0) return "Las velocidades no pueden ser negativas: indica el sentido con las opciones.";
var ss = v.dirf === "acerca" ? 1 : -1, so = v.diro === "acerca" ? 1 : -1;
var den = c - ss * vs, num = c + so * vo;
if (den <= 0) return "La fuente va a la velocidad del sonido o más rápido: se forma una onda de choque (estampido sónico) y la fórmula no sirve.";
if (num <= 0) return "El observador se aleja más rápido que el sonido: no le llega.";
var fp = v.f * num / den;
var semitonos = 12 * Math.log(fp / v.f) / Math.LN2;
return [["Frecuencia percibida (Hz)", fp, "num"], ["Cambio de frecuencia (Hz)", fp - v.f, "num"],
        ["Cambio relativo", (fp / v.f - 1) * 100, "pct"],
        ["Cambio de tono (semitonos)", semitonos, "num"],
        ["Se oye", fp > v.f ? "Más agudo que el sonido real" : fp < v.f ? "Más grave que el sonido real" : "Igual que el sonido real", "texto"],
        ["Velocidad de la fuente (m/s)", vs, "num"]];
""",
        "explicacion": """
<h2>Qué es el efecto Doppler</h2>
<p>Cuando una fuente de sonido se acerca, las ondas llegan más juntas y se oye un tono más agudo; cuando se aleja, llegan más separadas y suena más grave. Es lo que pasa con la sirena de una ambulancia al cruzarse contigo.</p>
<h2>Fórmula</h2>
<code class="formula">f' = f · (c ± v<sub>o</sub>) / (c ∓ v<sub>f</sub>)</code>
<p>c es la velocidad del sonido, v<sub>o</sub> la del observador y v<sub>f</sub> la de la fuente. Se usa el signo de arriba cuando se acercan (el observador suma en el numerador y la fuente resta en el denominador) y el de abajo cuando se alejan. Las velocidades son las del movimiento en la línea que une fuente y observador.</p>
<h2>Ejemplo</h2>
<p>Una sirena de 700 Hz se acerca a 90 km/h (25 m/s) a una persona quieta: f' = 700 · 343 / (343 − 25) = <strong>755 Hz</strong>. Cuando ya se aleja a la misma velocidad: 700 · 343 / 368 = <strong>652 Hz</strong>. El salto que se oye al pasar es de unos 100 Hz, algo más de dos semitonos.</p>
""",
        "faq": [
            ("¿Por qué cambia el tono de golpe al pasar la ambulancia?", "Porque pasa de acercarse a alejarse. Mientras se acerca, el tono es más agudo y casi constante; justo al cruzarse cae al tono más grave."),
            ("¿Vale para la luz?", "La idea es la misma (corrimiento al rojo y al azul), pero la luz necesita la fórmula relativista. Esta calculadora es para el sonido y otras ondas que viajan por un medio."),
            ("¿Qué velocidad del sonido pongo?", "343 m/s en aire a 20 °C. Cambia con la temperatura: unos 331 m/s a 0 °C y 349 m/s a 30 °C."),
        ],
        "relacionadas": ["velocidad-sonido-temperatura", "movimiento-rectilineo-uniforme", "ley-de-snell"],
    },
    {
        "slug": "dilatacion-termica",
        "titulo": "Calculadora de dilatación térmica (lineal y volumétrica)",
        "titulo_seo": "Dilatación térmica: cuánto se alarga una barra o crece un líquido",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto se dilata una barra, una tubería o un líquido al calentarse (ΔL = α · L · ΔT), con coeficientes del acero, aluminio, agua y más.",
        "palabras": ["dilatacion termica", "dilatacion lineal", "dilatacion volumetrica", "coeficiente de dilatacion", "cuanto se dilata el acero", "junta de dilatacion"],
        "intro": "Elige si es una longitud (barra, carril, tubería) o un volumen (líquido), el material y las temperaturas.",
        "campos": [
            {"id": "tipo", "etiqueta": "¿Qué se dilata?", "tipo": "opciones", "valor": "lin",
             "opciones": [("lin", "Una longitud (dilatación lineal)"), ("vol", "Un volumen (dilatación volumétrica)")]},
            {"id": "mat", "etiqueta": "Material", "tipo": "opciones", "valor": "acero",
             "opciones": [("acero", "Acero (sólido)"), ("aluminio", "Aluminio (sólido)"), ("cobre", "Cobre (sólido)"),
                          ("hormigon", "Hormigón (sólido)"), ("vidrio", "Vidrio común (sólido)"), ("pvc", "PVC (sólido)"),
                          ("agua", "Agua (líquido)"), ("etanol", "Alcohol etílico (líquido)"), ("gasolina", "Gasolina (líquido)"),
                          ("mercurio", "Mercurio (líquido)"), ("otro", "Otro: pongo el coeficiente")]},
            {"id": "coef", "etiqueta": "Coeficiente de dilatación", "valor": 12, "paso": "any", "unidad": "× 10⁻⁶ /°C",
             "ayuda": "Lineal (α) si es una longitud; volumétrico (β) si es un volumen.",
             "segun": {"mat": {"acero": None, "aluminio": None, "cobre": None, "hormigon": None, "vidrio": None, "pvc": None,
                               "agua": None, "etanol": None, "gasolina": None, "mercurio": None}}},
            {"id": "x0", "etiqueta": "Longitud inicial", "valor": 10, "paso": "any", "min": 0, "unidad": "m o L",
             "segun": {"tipo": {"lin": "Longitud inicial (m)", "vol": "Volumen inicial (litros)"}}},
            {"id": "ti", "etiqueta": "Temperatura inicial", "valor": 0, "paso": "any", "unidad": "°C"},
            {"id": "tf", "etiqueta": "Temperatura final", "valor": 40, "paso": "any", "unidad": "°C"},
        ],
        "calculo": r"""
var S = { acero: 12, aluminio: 23, cobre: 17, hormigon: 12, vidrio: 9, pvc: 70 };
var L = { agua: 210, etanol: 1090, gasolina: 950, mercurio: 182 };
if (!(v.x0 > 0)) return "La medida inicial tiene que ser mayor que 0.";
var c;
if (v.mat === "otro") c = v.coef * 1e-6;
else if (S[v.mat] !== undefined) c = (v.tipo === "vol" ? 3 : 1) * S[v.mat] * 1e-6;
else {
  if (v.tipo === "lin") return "Un líquido no tiene forma propia: para el agua, el alcohol, la gasolina o el mercurio elige «Un volumen».";
  c = L[v.mat] * 1e-6;
}
var dT = v.tf - v.ti, d = c * v.x0 * dT;
var res = [];
if (v.tipo === "lin") {
  res.push(["Cambio de longitud (mm)", d * 1000, "num"]);
  res.push(["Longitud final (m)", (v.x0 + d).toLocaleString("es-ES", { maximumFractionDigits: 6 }), "texto"]);
} else {
  res.push(["Cambio de volumen (ml)", d * 1000, "num"]);
  res.push(["Volumen final (litros)", (v.x0 + d).toLocaleString("es-ES", { maximumFractionDigits: 6 }), "texto"]);
}
res.push(["Cambio relativo", c * dT * 100, "pct"]);
res.push(["Diferencia de temperatura (°C)", dT, "num"]);
res.push(["Coeficiente usado (× 10⁻⁶ /°C)", c * 1e6, "num"]);
if (dT < 0) res.push(["Nota", "Es negativo: al enfriarse, el material se contrae.", "texto"]);
if (v.mat === "agua" && Math.min(v.ti, v.tf) < 10) res.push(["Aviso", "El agua se comporta de forma anómala entre 0 y 4 °C (se contrae al calentarse): el resultado es solo orientativo.", "texto"]);
return res;
""",
        "explicacion": """
<h2>Dilatación lineal</h2>
<p>Casi todos los materiales se alargan al calentarse. Para una barra, un carril o una tubería, el alargamiento es proporcional a su longitud y a la subida de temperatura:</p>
<code class="formula">ΔL = α · L₀ · ΔT</code>
<p>α es el coeficiente de dilatación lineal del material. Valores aproximados a temperatura ambiente, en millonésimas por grado: acero y hormigón 12, cobre 17, aluminio 23, vidrio común 9 y PVC unos 70.</p>
<h2>Dilatación volumétrica</h2>
<code class="formula">ΔV = β · V₀ · ΔT</code>
<p>Para un sólido, β es aproximadamente 3α. Los líquidos se dilatan mucho más: agua unos 210 × 10⁻⁶ /°C (a 20 °C; varía mucho con la temperatura), gasolina unos 950, alcohol etílico unos 1090 y mercurio 182.</p>
<h2>Ejemplo</h2>
<p>Un carril de acero de 10 m que pasa de 0 °C a 40 °C se alarga 12 × 10⁻⁶ · 10 · 40 = 0,0048 m, es decir, <strong>4,8 mm</strong>. Por eso se dejan juntas de dilatación en vías, puentes y suelos.</p>
""",
        "faq": [
            ("¿Por qué se dejan juntas de dilatación?", "Para que el material pueda alargarse en verano sin levantarse ni romperse. Un puente de acero de 100 m puede variar unos 5 cm entre invierno y verano."),
            ("¿Por qué no hay que llenar del todo un depósito de gasolina al sol?", "La gasolina se dilata casi un 0,1 % por grado: 50 litros que se calientan 20 °C ocupan casi un litro más."),
            ("¿Son exactos los coeficientes?", "Son valores típicos. Cada aleación, tipo de vidrio o plástico tiene el suyo, y en los líquidos cambia con la temperatura. Si conoces el de tu material, elige «Otro»."),
        ],
        "relacionadas": ["calor-especifico", "celsius-fahrenheit", "ley-gases-ideales"],
    },
    {
        "slug": "choque-conservacion-momento",
        "titulo": "Calculadora de choques: conservación del momento lineal",
        "titulo_seo": "Choque elástico e inelástico: velocidades después del choque",
        "categoria": "ciencia",
        "descripcion": "Calcula las velocidades de dos cuerpos después de un choque elástico, inelástico o con coeficiente de restitución, y la energía que se pierde.",
        "palabras": ["choque elastico", "choque inelastico", "conservacion del momento lineal", "cantidad de movimiento", "coeficiente de restitucion", "colision fisica"],
        "intro": "Pon las masas y las velocidades antes del choque (negativas si van hacia la izquierda) y el tipo de choque.",
        "campos": [
            {"id": "m1", "etiqueta": "Masa del cuerpo 1", "valor": 2, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "v1", "etiqueta": "Velocidad del cuerpo 1 antes", "valor": 3, "paso": "any", "unidad": "m/s",
             "ayuda": "Positiva hacia la derecha, negativa hacia la izquierda."},
            {"id": "m2", "etiqueta": "Masa del cuerpo 2", "valor": 1, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "v2", "etiqueta": "Velocidad del cuerpo 2 antes", "valor": 0, "paso": "any", "unidad": "m/s"},
            {"id": "tipo", "etiqueta": "Tipo de choque", "tipo": "opciones", "valor": "elastico",
             "opciones": [("elastico", "Elástico (rebotan sin perder energía)"), ("inelastico", "Perfectamente inelástico (quedan unidos)"),
                          ("e", "Con coeficiente de restitución")]},
            {"id": "e", "etiqueta": "Coeficiente de restitución", "valor": 0.5, "paso": "any", "min": 0, "max": 1,
             "ayuda": "Entre 0 (quedan unidos) y 1 (elástico).", "segun": {"tipo": {"elastico": None, "inelastico": None}}},
        ],
        "calculo": r"""
var m1 = v.m1, m2 = v.m2;
if (!(m1 > 0) || !(m2 > 0)) return "Las dos masas tienen que ser mayores que 0.";
var e = v.tipo === "elastico" ? 1 : v.tipo === "inelastico" ? 0 : v.e;
if (!(e >= 0 && e <= 1)) return "El coeficiente de restitución tiene que estar entre 0 y 1.";
if (v.v1 <= v.v2) return "Con esas velocidades no chocan: el cuerpo 1 tiene que ir más rápido hacia la derecha que el cuerpo 2 para alcanzarlo.";
var M = m1 + m2, p = m1 * v.v1 + m2 * v.v2;
var u1 = (p + m2 * e * (v.v2 - v.v1)) / M, u2 = (p + m1 * e * (v.v1 - v.v2)) / M;
var Ki = 0.5 * m1 * v.v1 * v.v1 + 0.5 * m2 * v.v2 * v.v2, Kf = 0.5 * m1 * u1 * u1 + 0.5 * m2 * u2 * u2;
var r = function (x) { return Math.abs(x) < 1e-12 ? 0 : x; };
var res = [["Velocidad del cuerpo 1 después (m/s)", r(u1), "num"], ["Velocidad del cuerpo 2 después (m/s)", r(u2), "num"],
           ["Momento lineal total (kg·m/s)", p, "num"],
           ["Energía cinética antes (J)", Ki, "num"], ["Energía cinética después (J)", Kf, "num"],
           ["Energía perdida en el choque (J)", r(Ki - Kf), "num"]];
if (Ki > 0) res.push(["Energía perdida (%)", r((Ki - Kf) / Ki * 100), "pct"]);
return res;
""",
        "explicacion": """
<h2>Conservación del momento lineal</h2>
<p>En un choque sin fuerzas externas, la cantidad de movimiento total (masa por velocidad) es la misma antes y después:</p>
<code class="formula">m₁ · v₁ + m₂ · v₂ = m₁ · v₁' + m₂ · v₂'</code>
<p>Para saber cómo se reparte hace falta una segunda condición, el <strong>coeficiente de restitución</strong> e, que compara la velocidad con la que se separan con la que se acercaban: e = (v₂' − v₁') / (v₁ − v₂).</p>
<ul>
<li><strong>Elástico</strong> (e = 1): se conserva también la energía cinética, como en las bolas de billar.</li>
<li><strong>Perfectamente inelástico</strong> (e = 0): quedan unidos y se mueven juntos a (m₁v₁ + m₂v₂) / (m₁ + m₂).</li>
<li>Entre 0 y 1: un choque real, en el que parte de la energía se va en calor, ruido y deformación.</li>
</ul>
<h2>Ejemplo</h2>
<p>Un cuerpo de 2 kg a 3 m/s choca de forma elástica con otro de 1 kg parado. Después, el primero sigue a <strong>1 m/s</strong> y el segundo sale a <strong>4 m/s</strong>. El momento antes y después es 6 kg·m/s y la energía, 9 J en los dos casos.</p>
""",
        "faq": [
            ("¿Se conserva siempre la energía en un choque?", "La energía total sí, pero la cinética solo en los choques elásticos. En los demás, una parte se convierte en calor, sonido o deformación."),
            ("¿Qué pasa si chocan dos bolas iguales y una está parada?", "En un choque elástico frontal intercambian sus velocidades: la que venía se para y la otra sale con su velocidad."),
            ("¿Cómo indico la dirección?", "Con el signo: positivo hacia un lado y negativo hacia el otro. Un resultado negativo significa que ese cuerpo rebota hacia atrás."),
        ],
        "relacionadas": ["segunda-ley-newton", "energia-cinetica-potencial", "movimiento-rectilineo-uniforme"],
    },
    {
        "slug": "ley-coulomb",
        "titulo": "Calculadora de la ley de Coulomb: fuerza entre cargas",
        "titulo_seo": "Ley de Coulomb: fuerza eléctrica entre dos cargas",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza eléctrica entre dos cargas puntuales con la ley de Coulomb (F = k · q₁ · q₂ / r²), si se atraen o se repelen y el campo eléctrico.",
        "palabras": ["ley de coulomb", "fuerza electrica", "fuerza entre cargas", "constante de coulomb", "campo electrico", "electrostatica"],
        "intro": "Pon las dos cargas con su signo, la distancia entre ellas y el medio. Verás la fuerza en newtons y si se atraen o se repelen.",
        "campos": [
            {"id": "q1", "etiqueta": "Carga 1", "valor": 2, "paso": "any"},
            {"id": "q2", "etiqueta": "Carga 2", "valor": -3, "paso": "any"},
            {"id": "uq", "etiqueta": "Unidad de las cargas", "tipo": "opciones", "valor": "uc",
             "opciones": [("c", "Culombios (C)"), ("mc", "Miliculombios (mC)"), ("uc", "Microculombios (µC)"), ("nc", "Nanoculombios (nC)")]},
            {"id": "r", "etiqueta": "Distancia entre las cargas", "valor": 10, "paso": "any", "min": 0},
            {"id": "ur", "etiqueta": "Unidad de la distancia", "tipo": "opciones", "valor": "cm",
             "opciones": [("m", "Metros"), ("cm", "Centímetros"), ("mm", "Milímetros")]},
            {"id": "medio", "etiqueta": "Medio", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Vacío o aire (εr ≈ 1)"), ("80", "Agua (εr ≈ 80)"), ("4", "Vidrio (εr ≈ 4)")]},
        ],
        "calculo": r"""
var fq = { c: 1, mc: 1e-3, uc: 1e-6, nc: 1e-9 }[v.uq], fr = { m: 1, cm: 0.01, mm: 0.001 }[v.ur];
var q1 = v.q1 * fq, q2 = v.q2 * fq, r = v.r * fr, er = Number(v.medio);
if (!(r > 0)) return "La distancia tiene que ser mayor que 0.";
if (q1 === 0 || q2 === 0) return "Si una de las cargas es 0 no hay fuerza eléctrica.";
var k = 8.9875517862e9 / er;
var F = k * q1 * q2 / (r * r);
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
return [["Fuerza eléctrica (N)", g(Math.abs(F)), "texto"],
        ["Tipo de fuerza", F < 0 ? "Atractiva (cargas de signo contrario)" : "Repulsiva (cargas del mismo signo)", "texto"],
        ["Equivale al peso de (kg)", g(Math.abs(F) / 9.80665), "texto"],
        ["Campo eléctrico de la carga 1 en la carga 2 (N/C)", g(k * Math.abs(q1) / (r * r)), "texto"],
        ["Energía potencial eléctrica (J)", g(k * q1 * q2 / r), "texto"]];
""",
        "explicacion": """
<h2>La ley de Coulomb</h2>
<p>Dos cargas eléctricas puntuales se atraen si tienen signo contrario y se repelen si tienen el mismo signo. La fuerza es proporcional al producto de las cargas e inversamente proporcional al cuadrado de la distancia:</p>
<code class="formula">F = k · q₁ · q₂ / r²</code>
<p>En el vacío, k = 1 / (4πε₀) ≈ <strong>8,99 × 10⁹ N·m²/C²</strong>. En otro medio se divide entre su permitividad relativa εr: en el agua (εr ≈ 80) la fuerza es unas 80 veces menor.</p>
<p>La calculadora también da el campo eléctrico que crea la carga 1 donde está la 2 (E = k · |q₁| / r²) y la energía potencial del par (U = k · q₁ · q₂ / r).</p>
<h2>Ejemplo</h2>
<p>Una carga de 2 µC y otra de −3 µC a 10 cm (0,1 m) en el aire: F = 8,99 × 10⁹ · 2 × 10⁻⁶ · 3 × 10⁻⁶ / 0,01 = <strong>5,39 N</strong>, atractiva. Es como el peso de unos 550 gramos.</p>
""",
        "faq": [
            ("¿Qué es un culombio?", "La unidad de carga eléctrica. Es una carga enorme: en electrostática se trabaja con microculombios (µC) o nanoculombios (nC). Un electrón tiene −1,602 × 10⁻¹⁹ C."),
            ("¿Qué pasa si duplico la distancia?", "La fuerza se divide entre cuatro, porque depende del cuadrado de la distancia."),
            ("¿Se parece a la ley de la gravitación?", "Sí, tienen la misma forma. La diferencia es que la gravedad solo atrae y es muchísimo más débil: entre dos protones, la fuerza eléctrica es unas 10³⁶ veces mayor."),
        ],
        "relacionadas": ["fuerza-gravitatoria", "ley-de-ohm", "notacion-cientifica"],
    },
{
        "slug": "fuerza-centripeta",
        "titulo": "Calculadora de fuerza y aceleración centrípeta",
        "titulo_seo": "Fuerza centrípeta: F = m · v² / r, aceleración y velocidad angular",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza y la aceleración centrípeta de un objeto que gira, a partir de la masa, el radio y la velocidad, el periodo o las revoluciones por minuto.",
        "palabras": ["fuerza centripeta", "aceleracion centripeta", "f = m v2 / r", "movimiento circular uniforme", "fuerza en una curva", "velocidad angular"],
        "intro": "Pon la masa, el radio del giro y cómo de rápido gira: con la velocidad, con el tiempo de una vuelta o con las revoluciones por minuto.",
        "campos": [
            {"id": "m", "etiqueta": "Masa", "valor": 1000, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "r", "etiqueta": "Radio del giro", "valor": 50, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "dato", "etiqueta": "¿Qué dato de la rapidez tienes?", "tipo": "opciones", "valor": "kmh",
             "opciones": [("ms", "Velocidad en m/s"), ("kmh", "Velocidad en km/h"), ("T", "Tiempo de una vuelta (s)"), ("rpm", "Revoluciones por minuto")]},
            {"id": "x", "etiqueta": "Velocidad", "valor": 72, "paso": "any", "min": 0,
             "segun": {"dato": {"T": "Tiempo de una vuelta", "rpm": "Revoluciones por minuto"}}},
        ],
        "calculo": r"""
if (!(v.m > 0) || !(v.r > 0)) return "La masa y el radio tienen que ser mayores que 0.";
if (!(v.x > 0)) return "Pon un valor mayor que 0.";
var w;
if (v.dato === "ms") w = v.x / v.r; else if (v.dato === "kmh") w = v.x / 3.6 / v.r;
else if (v.dato === "T") w = 2 * Math.PI / v.x; else w = v.x * 2 * Math.PI / 60;
var vel = w * v.r, ac = w * w * v.r, F = v.m * ac;
return [["Fuerza centrípeta (N)", F, "num"], ["Aceleración centrípeta (m/s²)", ac, "num"],
        ["Aceleración en g", ac / 9.80665, "num"], ["Velocidad lineal (m/s)", vel, "num"], ["Velocidad lineal (km/h)", vel * 3.6, "num"],
        ["Velocidad angular (rad/s)", w, "num"], ["Tiempo de una vuelta (s)", 2 * Math.PI / w, "num"], ["Revoluciones por minuto", w * 60 / (2 * Math.PI), "num"]];
""",
        "explicacion": """
<h2>Qué es la fuerza centrípeta</h2>
<p>Un objeto que gira en círculo cambia de dirección sin parar, aunque vaya siempre a la misma velocidad. Para eso necesita una fuerza que tire de él hacia el centro: la <strong>fuerza centrípeta</strong>. En un coche que toma una curva la ponen los neumáticos; en un satélite, la gravedad; en una honda, la cuerda.</p>
<code class="formula">a = v² / r = ω² · r      F = m · v² / r</code>
<p>Si solo sabes cuánto tarda en dar una vuelta (T) o las revoluciones por minuto, primero se calcula la velocidad angular: ω = 2π / T o ω = rpm · 2π / 60. La velocidad lineal es v = ω · r.</p>
<h2>Ejemplo</h2>
<p>Un coche de 1000 kg toma una curva de 50 m de radio a 72 km/h (20 m/s). La aceleración centrípeta es 20² / 50 = <strong>8 m/s²</strong>, unos 0,82 g, y los neumáticos tienen que hacer una fuerza de <strong>8000 N</strong> hacia el centro de la curva. En asfalto mojado puede que no lo consigan.</p>
<h2>Cómo leer el resultado</h2>
<p>La fuerza crece con el cuadrado de la velocidad: a doble velocidad, cuatro veces más fuerza. Por eso reducir un poco la velocidad en una curva da mucho margen de agarre.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre fuerza centrípeta y centrífuga?", "La centrípeta es la fuerza real que tira hacia el centro. La centrífuga es la sensación de ser empujado hacia fuera que notas dentro del objeto que gira: es tu propia inercia, que tiende a seguir en línea recta."),
            ("¿Qué pasa si falta fuerza centrípeta?", "El objeto deja de girar y sale por la tangente, en línea recta. Es lo que le pasa a un coche que se sale en una curva cuando las ruedas pierden agarre."),
            ("¿Cuántas g aguanta una persona?", "Sentada, unos 4-5 g de forma continua sin traje especial; los pilotos de caza aguantan hasta 9 g con traje anti-g y entrenamiento. Una curva normal en coche no pasa de 0,5-0,8 g."),
        ],
        "relacionadas": ["segunda-ley-newton", "velocidad-angular-rpm", "tiro-parabolico", "periodo-pendulo"],
    },
    {
        "slug": "plano-inclinado-rozamiento",
        "titulo": "Calculadora de plano inclinado con rozamiento",
        "titulo_seo": "Plano inclinado con rozamiento: fuerzas, aceleración y velocidad",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza normal, el rozamiento, la aceleración y la velocidad final de un cuerpo en un plano inclinado, con o sin una fuerza que tire hacia arriba.",
        "palabras": ["plano inclinado", "plano inclinado con rozamiento", "fuerza de rozamiento", "coeficiente de rozamiento", "aceleracion plano inclinado", "fuerza normal"],
        "intro": "Pon la masa, el ángulo de la rampa y los coeficientes de rozamiento. Si alguien tira del cuerpo hacia arriba, paralelo a la rampa, pon esa fuerza.",
        "campos": [
            {"id": "m", "etiqueta": "Masa", "valor": 10, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ang", "etiqueta": "Ángulo de la rampa", "valor": 30, "paso": "any", "min": 0, "max": 90, "unidad": "°"},
            {"id": "us", "etiqueta": "Coeficiente de rozamiento estático", "valor": 0.5, "paso": "any", "min": 0,
             "ayuda": "El que hay que vencer para que empiece a moverse. Madera sobre madera: 0,3-0,5."},
            {"id": "uk", "etiqueta": "Coeficiente de rozamiento dinámico", "valor": 0.4, "paso": "any", "min": 0,
             "ayuda": "El que frena cuando ya se mueve. Suele ser algo menor que el estático."},
            {"id": "F", "etiqueta": "Fuerza que tira hacia arriba de la rampa", "valor": 0, "paso": "any", "min": 0, "unidad": "N"},
            {"id": "L", "etiqueta": "Longitud de la rampa", "valor": 5, "paso": "any", "min": 0, "unidad": "m",
             "ayuda": "Para calcular el tiempo y la velocidad al final, partiendo del reposo."},
        ],
        "calculo": r"""
if (!(v.m > 0)) return "La masa tiene que ser mayor que 0.";
if (!(v.ang >= 0 && v.ang < 90)) return "El ángulo tiene que estar entre 0 y 89,9°.";
if (!(v.us >= 0) || !(v.uk >= 0) || !(v.F >= 0)) return "Los coeficientes y la fuerza no pueden ser negativos.";
var g = 9.81, t = v.ang * Math.PI / 180, P = v.m * g;
var Px = P * Math.sin(t), N = P * Math.cos(t), neta = Px - v.F;
var r = [["Peso (N)", P, "num"], ["Componente del peso a lo largo de la rampa (N)", Px, "num"], ["Fuerza normal (N)", N, "num"]];
if (Math.abs(neta) <= v.us * N) {
  r.unshift(["Resultado", "No se mueve: el rozamiento estático lo sujeta", "texto"]);
  r.push(["Rozamiento que hace falta para sujetarlo (N)", Math.abs(neta), "num"], ["Rozamiento estático máximo (N)", v.us * N, "num"],
         ["Fuerza mínima para subirlo (N)", Px + v.us * N, "num"], ["Ángulo a partir del cual desliza solo (°)", Math.atan(v.us) * 180 / Math.PI, "num"]);
  return r;
}
var fr = v.uk * N, a = (Math.abs(neta) - fr) / v.m;
if (a < 0) a = 0;
r.unshift(["Resultado", neta > 0 ? "Baja por la rampa" : "Sube por la rampa", "texto"]);
r.push(["Fuerza de rozamiento dinámico (N)", fr, "num"], ["Aceleración (m/s²)", a, "num"]);
if (v.L > 0 && a > 0) { var tt = Math.sqrt(2 * v.L / a); r.push(["Tiempo en recorrer la rampa (s)", tt, "num"], ["Velocidad al final (m/s)", a * tt, "num"]); }
return r;
""",
        "explicacion": """
<h2>Fuerzas en un plano inclinado</h2>
<p>El peso de un cuerpo sobre una rampa de ángulo θ se descompone en dos partes:</p>
<code class="formula">a lo largo de la rampa: m · g · sen θ      contra la rampa: N = m · g · cos θ</code>
<p>La rampa empuja con la fuerza normal N, y el rozamiento se opone al movimiento con una fuerza de hasta μ · N. Mientras la fuerza que tiende a moverlo no supere el rozamiento estático máximo (μₑ · N), el cuerpo se queda quieto. Cuando se mueve, el rozamiento pasa a ser el dinámico (μd · N):</p>
<code class="formula">a = (m · g · sen θ − F − μd · m · g · cos θ) / m</code>
<p>(si baja; si una fuerza F lo sube, se cambia el sentido y el rozamiento sigue oponiéndose al movimiento). Sin fuerza externa, el cuerpo empieza a deslizar solo cuando tan θ supera μₑ. Partiendo del reposo, el tiempo en recorrer la rampa es t = √(2L / a) y la velocidad al final, v = a · t. Se usa g = 9,81 m/s².</p>
<h2>Ejemplo</h2>
<p>Una caja de 10 kg en una rampa de 30° con μₑ = 0,5 y μd = 0,4. La componente del peso es 49,05 N y la normal, 84,96 N. El rozamiento estático puede sujetar hasta 42,48 N, menos de 49,05, así que <strong>desliza</strong>. Con el dinámico (33,98 N) queda una fuerza neta de 15,07 N: a = <strong>1,51 m/s²</strong>. En 5 m tarda 2,58 s y llega a 3,88 m/s.</p>
""",
        "faq": [
            ("¿Qué valores tiene el coeficiente de rozamiento?", "Orientativos: caucho sobre asfalto seco 0,7-0,9; madera sobre madera 0,25-0,5; acero sobre acero 0,6 en seco y 0,1 lubricado; hielo 0,02-0,1. El dinámico suele ser algo menor que el estático."),
            ("¿Por qué no depende la aceleración de la masa?", "Sin fuerza externa, tanto la componente del peso como el rozamiento son proporcionales a la masa, así que se simplifica: a = g · (sen θ − μd · cos θ). Una caja ligera y una pesada del mismo material bajan igual."),
            ("¿Cómo mido el coeficiente de rozamiento estático?", "Pon el objeto sobre una tabla y ve inclinándola despacio. En el momento en que empieza a deslizar, el coeficiente es la tangente de ese ángulo."),
        ],
        "relacionadas": ["segunda-ley-newton", "mrua-aceleracion", "trabajo-y-potencia-fisica", "energia-cinetica-potencial"],
    },
    {
        "slug": "lentes-distancia-focal",
        "titulo": "Calculadora de lentes delgadas: imagen y aumento",
        "titulo_seo": "Ecuación de las lentes delgadas: distancia imagen y aumento",
        "categoria": "ciencia",
        "descripcion": "Calcula dónde se forma la imagen de una lente convergente o divergente, su aumento, su tamaño y si es real o virtual, con la ecuación de las lentes delgadas.",
        "palabras": ["lentes delgadas", "ecuacion de las lentes", "distancia focal", "aumento lateral", "lente convergente", "lente divergente", "dioptrias"],
        "intro": "Pon la distancia focal de la lente (negativa si es divergente), la distancia a la que está el objeto y su altura.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de lente", "tipo": "opciones", "valor": "conv",
             "opciones": [("conv", "Convergente (lupa, lente de una cámara)"), ("div", "Divergente (gafas para miopía)")]},
            {"id": "f", "etiqueta": "Distancia focal (sin signo)", "valor": 10, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "do", "etiqueta": "Distancia del objeto a la lente", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h", "etiqueta": "Altura del objeto", "valor": 4, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
if (!(v.f > 0)) return "La distancia focal tiene que ser mayor que 0.";
if (!(v.do > 0)) return "La distancia del objeto tiene que ser mayor que 0.";
var f = v.tipo === "div" ? -v.f : v.f;
var pot = 100 / f;
if (Math.abs(v.do - f) < 1e-12) return [["Imagen", "No se forma: con el objeto en el foco, los rayos salen paralelos (imagen en el infinito)", "texto"], ["Potencia de la lente (dioptrías)", pot, "num"]];
var di = 1 / (1 / f - 1 / v.do), m = -di / v.do;
return [["Distancia de la imagen a la lente (cm)", di, "num"], ["Aumento", m, "num"], ["Altura de la imagen (cm)", Math.abs(m * v.h), "num"],
        ["Tipo de imagen", (di > 0 ? "Real (al otro lado de la lente, se puede proyectar)" : "Virtual (del mismo lado que el objeto)") + ", " + (m < 0 ? "invertida" : "derecha") + ", " + (Math.abs(m) > 1 ? "mayor" : Math.abs(m) < 1 ? "menor" : "del mismo tamaño"), "texto"],
        ["Potencia de la lente (dioptrías)", pot, "num"]];
""",
        "explicacion": """
<h2>La ecuación de las lentes delgadas</h2>
<p>Relaciona la distancia focal f con la distancia del objeto a la lente (dₒ) y la de la imagen (dᵢ):</p>
<code class="formula">1/f = 1/dₒ + 1/dᵢ      aumento = −dᵢ / dₒ</code>
<p>Se usa el convenio «real es positivo»: f es positiva en las lentes convergentes y negativa en las divergentes; dᵢ positiva significa imagen real (al otro lado de la lente) y negativa, imagen virtual. Un aumento negativo indica imagen invertida. Si en clase usas el convenio de normas DIN (1/s' − 1/s = 1/f', con la distancia del objeto negativa), los valores absolutos salen iguales; solo cambian los signos.</p>
<p>La potencia de una lente, en dioptrías, es la inversa de la distancia focal en metros: P = 1 / f.</p>
<h2>Casos de una lente convergente</h2>
<ul>
<li>Objeto más lejos que 2f: imagen real, invertida y menor (cámara de fotos).</li>
<li>Entre f y 2f: real, invertida y mayor (proyector).</li>
<li>Más cerca que f: virtual, derecha y mayor (lupa).</li>
</ul>
<p>Una lente divergente siempre da una imagen virtual, derecha y menor.</p>
<h2>Ejemplo</h2>
<p>Lente convergente de f = 10 cm y objeto a 30 cm: 1/dᵢ = 1/10 − 1/30 = 2/30, así que dᵢ = <strong>15 cm</strong>. El aumento es −15/30 = <strong>−0,5</strong>: imagen real, invertida y de la mitad de tamaño (2 cm para un objeto de 4 cm). La lente tiene 10 dioptrías.</p>
""",
        "faq": [
            ("¿Qué significan las dioptrías de unas gafas?", "Son la potencia de la lente: 1 / f en metros. Unas gafas de −2 dioptrías tienen lentes divergentes de 50 cm de distancia focal, para corregir la miopía. Las positivas son convergentes y corrigen la hipermetropía y la vista cansada."),
            ("¿Por qué una lupa aumenta?", "Porque el objeto está más cerca que la distancia focal: la lente forma una imagen virtual, derecha y mayor, que el ojo ve como si estuviera detrás del objeto."),
            ("¿Sirve para espejos?", "La ecuación de los espejos esféricos tiene la misma forma (1/f = 1/dₒ + 1/dᵢ, con f = R/2), aunque en un espejo la imagen real se forma delante, del mismo lado que el objeto."),
        ],
        "relacionadas": ["ley-de-snell", "energia-foton", "notacion-cientifica"],
    },
    {
        "slug": "energia-foton",
        "titulo": "Calculadora de la energía de un fotón",
        "titulo_seo": "Energía de un fotón: E = h · f = h · c / λ, en julios y eV",
        "categoria": "ciencia",
        "descripcion": "Calcula la energía de un fotón en julios y electronvoltios a partir de su longitud de onda o su frecuencia, y su zona del espectro (visible, UV, rayos X…).",
        "palabras": ["energia de un foton", "e = h f", "constante de planck", "longitud de onda a energia", "electronvoltios foton", "espectro electromagnetico"],
        "intro": "Elige qué dato tienes: la longitud de onda, la frecuencia o la energía en electronvoltios. Verás los otros dos y la zona del espectro.",
        "campos": [
            {"id": "dato", "etiqueta": "Dato que tienes", "tipo": "opciones", "valor": "nm",
             "opciones": [("nm", "Longitud de onda en nanómetros (nm)"), ("m", "Longitud de onda en metros"), ("thz", "Frecuencia en terahercios (THz)"),
                          ("hz", "Frecuencia en hercios (Hz)"), ("ev", "Energía en electronvoltios (eV)")]},
            {"id": "x", "etiqueta": "Longitud de onda", "valor": 500, "paso": "any", "min": 0,
             "segun": {"dato": {"thz": "Frecuencia", "hz": "Frecuencia", "ev": "Energía"}}},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "Pon un valor mayor que 0.";
var h = 6.62607015e-34, c = 299792458, e = 1.602176634e-19, NA = 6.02214076e23;
var f;
if (v.dato === "nm") f = c / (v.x * 1e-9); else if (v.dato === "m") f = c / v.x;
else if (v.dato === "thz") f = v.x * 1e12; else if (v.dato === "hz") f = v.x; else f = v.x * e / h;
var E = h * f, l = c / f;
var g = function (y) { var a = Math.abs(y); if (a >= 1e-3 && a < 1e6) return y.toLocaleString("es-ES", { maximumSignificantDigits: 5 }); var s = y.toExponential(4).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
var zona = l < 1e-11 ? "Rayos gamma" : l < 1e-8 ? "Rayos X" : l < 380e-9 ? "Ultravioleta" : l <= 750e-9 ? "Luz visible" : l < 1e-3 ? "Infrarrojo" : l < 1 ? "Microondas" : "Ondas de radio";
if (zona === "Luz visible") { var n = l * 1e9; zona += " (" + (n < 450 ? "violeta" : n < 485 ? "azul" : n < 500 ? "cian" : n < 565 ? "verde" : n < 590 ? "amarillo" : n < 625 ? "naranja" : "rojo") + ")"; }
return [["Energía del fotón (J)", g(E), "texto"], ["Energía del fotón (eV)", g(E / e), "texto"],
        ["Longitud de onda", l >= 1e-3 ? g(l) + " m" : g(l * 1e9) + " nm", "texto"], ["Frecuencia (Hz)", g(f), "texto"],
        ["Zona del espectro", zona, "texto"], ["Energía de un mol de fotones (kJ/mol)", g(E * NA / 1000), "texto"]];
""",
        "explicacion": """
<h2>La energía de un fotón</h2>
<p>La luz y el resto de la radiación electromagnética viajan en paquetes de energía llamados fotones. La energía de cada uno depende solo de su frecuencia (relación de Planck-Einstein):</p>
<code class="formula">E = h · f = h · c / λ</code>
<p>donde h = 6,62607015 × 10⁻³⁴ J·s es la constante de Planck, c = 299 792 458 m/s la velocidad de la luz y λ la longitud de onda. Para pasar de julios a electronvoltios se divide entre 1,602176634 × 10⁻¹⁹. Son los valores exactos del Sistema Internacional desde 2019.</p>
<p>Un atajo útil: E (eV) ≈ 1240 / λ (nm).</p>
<h2>Ejemplo</h2>
<p>Luz verde de 500 nm: E = 6,626 × 10⁻³⁴ · 2,998 × 10⁸ / 5 × 10⁻⁷ = <strong>3,97 × 10⁻¹⁹ J</strong>, que son <strong>2,48 eV</strong>. Su frecuencia es 6,0 × 10¹⁴ Hz y un mol de esos fotones lleva 239 kJ.</p>
<h2>Cómo leer el resultado</h2>
<p>A menor longitud de onda, más energía por fotón. Los fotones ultravioleta (más de unos 3,3 eV) ya pueden romper enlaces químicos y dañar la piel; los de rayos X y gamma, de miles o millones de eV, son radiación ionizante. Los de radio y microondas tienen muy poca energía cada uno.</p>
""",
        "faq": [
            ("¿Qué es un electronvoltio?", "La energía que gana un electrón al atravesar una diferencia de potencial de 1 voltio: 1,602 × 10⁻¹⁹ julios. Es una unidad cómoda para la energía de los fotones y las partículas."),
            ("¿Por qué la luz azul tiene más energía que la roja?", "Porque su longitud de onda es más corta (unos 470 nm frente a unos 680 nm) y la energía es inversamente proporcional a la longitud de onda: un fotón azul lleva casi 1,5 veces la energía de uno rojo."),
            ("¿Qué zona del espectro es dañina?", "La radiación a partir del ultravioleta, porque cada fotón tiene energía suficiente para alterar moléculas como el ADN. La luz visible, el infrarrojo y las ondas de radio no son ionizantes."),
        ],
        "relacionadas": ["efecto-doppler", "ley-de-snell", "notacion-cientifica", "lentes-distancia-focal"],
    },
    {
        "slug": "velocidad-orbital-escape",
        "titulo": "Calculadora de velocidad orbital y de escape",
        "titulo_seo": "Velocidad orbital y velocidad de escape de la Tierra y otros planetas",
        "categoria": "ciencia",
        "descripcion": "Calcula la velocidad orbital, la velocidad de escape, el periodo de una órbita y la gravedad a una altura sobre la Tierra, la Luna, Marte u otros planetas.",
        "palabras": ["velocidad de escape", "velocidad orbital", "velocidad de escape de la tierra", "periodo orbital", "orbita circular", "gravedad a una altura"],
        "intro": "Elige el planeta y la altura de la órbita sobre su superficie. Con altura 0 verás la velocidad de escape desde el suelo.",
        "campos": [
            {"id": "astro", "etiqueta": "Planeta o astro", "tipo": "opciones", "valor": "tierra",
             "opciones": [("tierra", "Tierra"), ("luna", "Luna"), ("marte", "Marte"), ("venus", "Venus"), ("mercurio", "Mercurio"),
                          ("jupiter", "Júpiter"), ("saturno", "Saturno"), ("sol", "Sol"), ("otro", "Otro")]},
            {"id": "mt", "etiqueta": "Masa", "valor": 1, "paso": "any", "min": 0, "unidad": "masas terrestres",
             "segun": {"astro": {"tierra": None, "luna": None, "marte": None, "venus": None, "mercurio": None, "jupiter": None, "saturno": None, "sol": None}}},
            {"id": "rad", "etiqueta": "Radio", "valor": 6371, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"astro": {"tierra": None, "luna": None, "marte": None, "venus": None, "mercurio": None, "jupiter": None, "saturno": None, "sol": None}}},
            {"id": "alt", "etiqueta": "Altura de la órbita sobre la superficie", "valor": 400, "paso": "any", "min": 0, "unidad": "km",
             "ayuda": "Estación Espacial Internacional: unos 400 km. Órbita geoestacionaria: 35 786 km."},
        ],
        "calculo": r"""
var d = { tierra: [3.986004418e14, 6371], luna: [4.9048695e12, 1737.4], marte: [4.282837e13, 3389.5], venus: [3.24859e14, 6051.8],
          mercurio: [2.2032e13, 2439.7], jupiter: [1.26686534e17, 69911], saturno: [3.7931187e16, 58232], sol: [1.32712440018e20, 695700] }[v.astro];
var GM, R;
if (v.astro === "otro") { if (!(v.mt > 0) || !(v.rad > 0)) return "Pon la masa y el radio del astro."; GM = v.mt * 3.986004418e14; R = v.rad; }
else { GM = d[0]; R = d[1]; }
if (!(v.alt >= 0)) return "La altura no puede ser negativa.";
var r = (R + v.alt) * 1000, vo = Math.sqrt(GM / r), ve = Math.sqrt(2 * GM / r), T = 2 * Math.PI * r / vo;
var f = function (s) { s = Math.round(s); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return h >= 48 ? (s / 86400).toLocaleString("es-ES", { maximumFractionDigits: 2 }) + " días" : h + " h " + m + " min"; };
return [["Velocidad orbital (km/s)", vo / 1000, "num"], ["Velocidad orbital (km/h)", vo * 3.6, "int"],
        ["Velocidad de escape (km/s)", ve / 1000, "num"], ["Periodo de la órbita", f(T), "texto"],
        ["Vueltas al día", 86400 / T, "num"], ["Gravedad a esa altura (m/s²)", GM / (r * r), "num"],
        ["Distancia al centro del astro (km)", r / 1000, "int"]];
""",
        "explicacion": """
<h2>Velocidad orbital</h2>
<p>Un satélite en órbita circular está cayendo continuamente, pero va tan rápido de lado que nunca llega al suelo. La gravedad hace de fuerza centrípeta, y de ahí sale la velocidad que necesita a una distancia r del centro del planeta:</p>
<code class="formula">v orbital = √(G · M / r)      periodo = 2π · r / v</code>
<h2>Velocidad de escape</h2>
<p>Es la velocidad mínima para alejarse para siempre sin más impulso (sin contar el rozamiento del aire). Es √2 veces la orbital a la misma distancia:</p>
<code class="formula">v escape = √(2 · G · M / r)</code>
<p>La calculadora usa el parámetro gravitacional G · M de cada astro (para la Tierra, 3,986 × 10¹⁴ m³/s²) y su radio medio. La distancia r es el radio más la altura.</p>
<h2>Ejemplo</h2>
<p>La Estación Espacial Internacional orbita a unos 400 km, a 6771 km del centro de la Tierra: v = √(3,986 × 10¹⁴ / 6,771 × 10⁶) = <strong>7,67 km/s</strong> (unos 27 600 km/h) y da una vuelta cada <strong>92 minutos</strong>. Desde la superficie, la velocidad de escape de la Tierra es de <strong>11,2 km/s</strong>.</p>
<h2>Cómo leer el resultado</h2>
<p>Cuanto más alta la órbita, más lenta y más larga. A 35 786 km el periodo coincide con un día: es la órbita geoestacionaria, donde el satélite parece quieto en el cielo. Los cálculos son para órbitas circulares e ignoran el aire y la rotación del planeta.</p>
""",
        "faq": [
            ("¿Cuál es la velocidad de escape de la Tierra?", "Unos 11,2 km/s (40 300 km/h) desde la superficie. La de la Luna es de 2,4 km/s y la de Marte, de 5,0 km/s."),
            ("¿Por qué los cohetes no salen a la velocidad de escape?", "Porque no tienen que hacerlo de golpe: un cohete va acelerando durante el ascenso. Además, para quedarse en órbita basta con la velocidad orbital, unos 7,8 km/s en órbita baja."),
            ("¿La velocidad de escape depende de la masa del objeto?", "No. Una pelota y una nave necesitan la misma velocidad de escape; lo que cambia es la energía necesaria para alcanzarla, que sí es proporcional a la masa."),
        ],
        "relacionadas": ["fuerza-gravitatoria", "fuerza-centripeta", "tiro-parabolico", "notacion-cientifica"],
    },
    {
        "slug": "momento-de-fuerza",
        "titulo": "Calculadora del momento de una fuerza (par de apriete)",
        "titulo_seo": "Momento de una fuerza y par de apriete: M = F · d · sen θ",
        "categoria": "ciencia",
        "descripcion": "Calcula el momento o par de una fuerza (en N·m y kgf·m) según la fuerza, la longitud de la palanca y el ángulo, o la fuerza que hace falta para un par dado.",
        "palabras": ["momento de una fuerza", "par de apriete", "torque", "newton metro", "llave dinamometrica", "momento de torsion", "fuerza palanca"],
        "intro": "Elige si quieres calcular el momento o la fuerza necesaria. El ángulo es el que forma la fuerza con la palanca (90° si empujas perpendicular, que es lo que más rinde).",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "m",
             "opciones": [("m", "El momento (par) de una fuerza"), ("f", "La fuerza necesaria para un par")]},
            {"id": "f", "etiqueta": "Fuerza", "valor": 200, "min": 0, "paso": "any",
             "segun": {"modo": {"f": None}}},
            {"id": "uf", "etiqueta": "Unidad de la fuerza", "tipo": "opciones", "valor": "n",
             "opciones": [("n", "Newtons (N)"), ("kgf", "Kilos de fuerza (kgf)")], "segun": {"modo": {"f": None}}},
            {"id": "m", "etiqueta": "Par que quieres conseguir", "valor": 110, "min": 0, "paso": "any", "unidad": "N·m",
             "segun": {"modo": {"m": None}}},
            {"id": "d", "etiqueta": "Longitud de la palanca (del eje al punto donde empujas)", "valor": 40, "min": 0, "paso": "any", "unidad": "cm"},
            {"id": "ang", "etiqueta": "Ángulo entre la fuerza y la palanca", "valor": 90, "min": 0, "max": 180, "paso": "any", "unidad": "°"},
        ],
        "calculo": r"""
var d = v.d / 100, s = Math.sin(v.ang * Math.PI / 180);
if (!(d > 0)) return "La longitud de la palanca tiene que ser mayor que 0.";
if (!(v.ang >= 0 && v.ang <= 180)) return "El ángulo tiene que estar entre 0 y 180 grados.";
if (Math.abs(s) < 1e-9) return "Con 0° o 180° la fuerza empuja en la misma dirección que la palanca y no hace girar nada: el momento es 0.";
var g = 9.80665;
if (v.modo === "f") {
  if (!(v.m > 0)) return "Pon el par que quieres conseguir, en N·m.";
  var F = v.m / (d * s);
  return [["Fuerza necesaria (N)", F, "num"], ["Fuerza necesaria (kgf)", F / g, "num"], ["Fuerza necesaria empujando a 90° (N)", v.m / d, "num"],
          ["Brazo efectivo (cm)", d * s * 100, "num"]];
}
if (!(v.f > 0)) return "Pon una fuerza mayor que 0.";
var Fn = v.uf === "kgf" ? v.f * g : v.f, M = Fn * d * s;
return [["Momento o par (N·m)", M, "num"], ["Momento (kgf·m)", M / g, "num"], ["Momento (lbf·ft)", M / 1.3558179483, "num"],
        ["Brazo efectivo (cm)", d * s * 100, "num"], ["Rendimiento frente a empujar a 90°", s * 100, "pct"]];
""",
        "explicacion": """
<h2>La fórmula</h2>
<p>El momento de una fuerza (también llamado par o torque) mide cuánto hace girar una fuerza alrededor de un eje. Depende de la fuerza, de lo lejos del eje que se aplique y del ángulo:</p>
<code class="formula">M = F · d · sen θ</code>
<p>F es la fuerza en newtons, d la distancia del eje al punto donde se empuja en metros, y θ el ángulo entre la fuerza y la palanca. El resultado sale en newtons por metro (N·m). La parte d · sen θ es el <strong>brazo efectivo</strong>: la distancia perpendicular entre el eje y la línea de la fuerza.</p>
<h2>Cómo se usa</h2>
<ul>
<li>Empujar perpendicular a la palanca (90°, sen θ = 1) da el máximo momento. A 45° solo se aprovecha el 71 %.</li>
<li>Duplicar la longitud de la palanca duplica el momento: por eso una llave larga afloja mejor una tuerca.</li>
<li>Para saber qué fuerza hace falta, se despeja: F = M ÷ (d · sen θ).</li>
</ul>
<p>Ejemplo: 200 N (unos 20 kg de fuerza) en una llave de 40 cm a 90° dan 200 × 0,40 = 80 N·m. Para apretar los tornillos de una rueda a 110 N·m con esa llave harían falta 275 N.</p>
<p>Para pasar de N·m a kgf·m se divide entre 9,80665, y a libras-pie (lbf·ft), entre 1,3558.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre momento, par y torque?", "En la práctica, ninguna: los tres nombres se usan para lo mismo. «Par» es más habitual en motores y tornillos, y «torque» es el término inglés."),
            ("¿Un N·m es lo mismo que un julio?", "Tienen las mismas unidades básicas, pero no es lo mismo: el julio mide energía o trabajo y el N·m de un momento mide la tendencia a girar. Por eso el par se escribe siempre en N·m."),
            ("¿Cuánto se aprietan los tornillos de las ruedas de un coche?", "Lo dice el manual de cada coche; en turismos suele estar entre 80 y 140 N·m. Usa siempre una llave dinamométrica y el valor del fabricante."),
        ],
        "relacionadas": ["segunda-ley-newton", "trabajo-y-potencia-fisica", "fuerza-centripeta", "velocidad-angular-rpm"],
    },
    {
        "slug": "calor-latente",
        "titulo": "Calor latente: energía para fundir hielo o hervir agua",
        "titulo_seo": "Calor latente del agua: energía para fundir, calentar y evaporar",
        "categoria": "ciencia",
        "descripcion": "Calcula la energía para llevar agua o hielo de una temperatura a otra, con el calor latente de fusión y de vaporización, y cuánto tarda con una potencia dada.",
        "palabras": ["calor latente", "calor latente de fusion", "calor latente de vaporizacion", "curva de calentamiento del agua", "energia para hervir agua", "fundir hielo energia", "cambio de estado"],
        "intro": "Pon la masa de agua y las temperaturas de inicio y de fin. Por debajo de 0 °C es hielo y por encima de 100 °C es vapor (a presión normal). Si pones la potencia, verás cuánto tarda.",
        "campos": [
            {"id": "m", "etiqueta": "Masa de agua o hielo", "valor": 1, "min": 0, "paso": "any", "unidad": "kg"},
            {"id": "t0", "etiqueta": "Temperatura inicial", "valor": -10, "min": -100, "max": 300, "paso": "any", "unidad": "°C"},
            {"id": "t1", "etiqueta": "Temperatura final", "valor": 100, "min": -100, "max": 300, "paso": "any", "unidad": "°C"},
            {"id": "fin", "etiqueta": "A 100 °C, ¿quieres evaporarla?", "tipo": "opciones", "valor": "no",
             "opciones": [("no", "No, solo llevarla a hervir"), ("si", "Sí, evaporarla toda")],
             "ayuda": "Solo cuenta si la temperatura final es 100 °C."},
            {"id": "p", "etiqueta": "Potencia del aparato (0 si no la sabes)", "valor": 2000, "min": 0, "paso": "any", "unidad": "W"},
        ],
        "calculo": r"""
var m = v.m, a = v.t0, b = v.t1;
if (!(m > 0)) return "La masa tiene que ser mayor que 0.";
if (!(a >= -100 && a <= 300 && b >= -100 && b <= 300)) return "Las temperaturas tienen que estar entre -100 y 300 °C.";
if (b < a) return "La temperatura final tiene que ser mayor que la inicial (la calculadora calcula la energía para calentar).";
var ci = 2.09, cw = 4.18, cv = 2.01, Lf = 334, Lv = 2257;
var tramo = function (lo, hi) { return Math.max(0, Math.min(b, hi) - Math.max(a, lo)); };
var qh = m * ci * tramo(-100, 0), qw = m * cw * tramo(0, 100), qv = m * cv * tramo(100, 300);
var fus = a <= 0 && b > 0 ? m * Lf : 0;
var vap = (a <= 100 && b > 100) || (b === 100 && v.fin === "si") ? m * Lv : 0;
if (a === 0 && b === 0) return "Si empieza y acaba a 0 °C no cambia de temperatura. Para fundir el hielo, pon una temperatura final un poco mayor (por ejemplo, 0,1 °C).";
var Q = qh + fus + qw + vap + qv;
var r = [["Energía total (kJ)", Q, "num"], ["En kWh", Q / 3600, "num"], ["En kilocalorías", Q / 4.184, "num"]];
if (qh) r.push(["Calentar el hielo (kJ)", qh, "num"]);
if (fus) r.push(["Fundir el hielo, calor latente (kJ)", fus, "num"]);
if (qw) r.push(["Calentar el agua líquida (kJ)", qw, "num"]);
if (vap) r.push(["Evaporar el agua, calor latente (kJ)", vap, "num"]);
if (qv) r.push(["Calentar el vapor (kJ)", qv, "num"]);
if (v.p > 0) r.push(["Tiempo con esa potencia, sin pérdidas (min)", Q * 1000 / v.p / 60, "num"]);
return r;
""",
        "explicacion": """
<h2>Calor sensible y calor latente</h2>
<p>Al calentar una sustancia, la energía hace dos cosas distintas:</p>
<ul>
<li><strong>Subir la temperatura</strong> (calor sensible): Q = m · c · ΔT, con el calor específico c de cada estado.</li>
<li><strong>Cambiar de estado</strong> sin cambiar de temperatura (calor latente): Q = m · L. Mientras el hielo se funde se queda a 0 °C, y mientras el agua hierve se queda a 100 °C.</li>
</ul>
<p>La calculadora suma todos los tramos entre la temperatura inicial y la final con los valores habituales del agua a presión atmosférica normal:</p>
<code class="formula">c hielo = 2,09 kJ/(kg·K) · c agua = 4,18 · c vapor = 2,01 · L fusión = 334 kJ/kg · L vaporización = 2257 kJ/kg</code>
<h2>Un ejemplo</h2>
<p>Llevar 1 kg de hielo de −10 °C a agua hirviendo: calentar el hielo 1 × 2,09 × 10 = 20,9 kJ; fundirlo 334 kJ; calentar el agua de 0 a 100 °C 418 kJ. En total, 772,9 kJ (0,21 kWh). Evaporarla después costaría 2257 kJ más: casi tres veces todo lo anterior.</p>
<h2>El tiempo</h2>
<p>Si pones la potencia del aparato, el tiempo es energía ÷ potencia. Es un mínimo: un hervidor real pierde parte del calor, y una vitrocerámica o un fogón de gas pierden bastante más.</p>
""",
        "faq": [
            ("¿Por qué el hielo tarda tanto en fundirse?", "Porque fundir 1 kg de hielo necesita 334 kJ, lo mismo que calentar ese kilo de agua unos 80 grados. Por eso el hielo enfría tanto una bebida."),
            ("¿Por qué el vapor quema más que el agua hirviendo?", "Porque al condensarse sobre la piel suelta los 2257 kJ/kg de su calor latente, además del calor de enfriarse."),
            ("¿Vale para otras alturas?", "En altura el agua hierve a menos de 100 °C (a unos 2000 m, a unos 93 °C). La calculadora usa los valores a nivel del mar; la energía total cambia poco."),
        ],
        "relacionadas": ["calor-especifico", "julios-a-calorias-kwh", "potencia-electrica-energia", "dilatacion-termica"],
    },
    {
        "slug": "reactivo-limitante",
        "titulo": "Reactivo limitante y rendimiento de una reacción",
        "titulo_seo": "Calculadora de reactivo limitante, reactivo en exceso y producto teórico",
        "categoria": "ciencia",
        "descripcion": "Indica la reacción aA + bB → cC, las masas molares y los gramos de cada reactivo: calcula el reactivo limitante, el producto teórico y lo que sobra.",
        "palabras": ["reactivo limitante", "reactivo en exceso", "estequiometria", "rendimiento teorico", "rendimiento de una reaccion", "calculos estequiometricos"],
        "intro": "Escribe la reacción ajustada en la forma aA + bB → cC: los coeficientes, las masas molares (g/mol) y los gramos de cada reactivo. Por defecto: 2 H₂ + O₂ → 2 H₂O.",
        "campos": [
            {"id": "a", "etiqueta": "Coeficiente del reactivo A", "valor": 2, "min": 0, "paso": "any"},
            {"id": "ma", "etiqueta": "Masa molar de A", "valor": 2.016, "min": 0, "paso": "any", "unidad": "g/mol"},
            {"id": "ga", "etiqueta": "Gramos de A", "valor": 4, "min": 0, "paso": "any", "unidad": "g"},
            {"id": "b", "etiqueta": "Coeficiente del reactivo B", "valor": 1, "min": 0, "paso": "any"},
            {"id": "mb", "etiqueta": "Masa molar de B", "valor": 32, "min": 0, "paso": "any", "unidad": "g/mol"},
            {"id": "gb", "etiqueta": "Gramos de B", "valor": 40, "min": 0, "paso": "any", "unidad": "g"},
            {"id": "c", "etiqueta": "Coeficiente del producto C", "valor": 2, "min": 0, "paso": "any"},
            {"id": "mc", "etiqueta": "Masa molar de C", "valor": 18.015, "min": 0, "paso": "any", "unidad": "g/mol"},
            {"id": "real", "etiqueta": "Gramos de C obtenidos de verdad (0 si no lo sabes)", "valor": 0, "min": 0, "paso": "any", "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.a > 0 && v.b > 0 && v.c > 0)) return "Los coeficientes de la reacción tienen que ser mayores que 0.";
if (!(v.ma > 0 && v.mb > 0 && v.mc > 0)) return "Las masas molares tienen que ser mayores que 0.";
if (!(v.ga > 0 && v.gb > 0)) return "Pon los gramos de los dos reactivos.";
var na = v.ga / v.ma, nb = v.gb / v.mb, xa = na / v.a, xb = nb / v.b;
var lim = xa <= xb ? "A" : "B", x = Math.min(xa, xb);
var prod = x * v.c * v.mc;
var r = [["Reactivo limitante", xa === xb ? "Ninguno: están en proporción exacta" : "El reactivo " + lim, "texto"],
         ["Moles de A", na, "num"], ["Moles de B", nb, "num"],
         ["Producto C teórico (g)", prod, "num"], ["Producto C teórico (mol)", x * v.c, "num"]];
if (xa !== xb) {
  var ex = lim === "A" ? "B" : "A", sobra = lim === "A" ? (nb - x * v.b) * v.mb : (na - x * v.a) * v.ma;
  r.push(["Sobra del reactivo " + ex + " (g)", sobra, "num"]);
}
if (v.real > 0) r.push(["Rendimiento de la reacción", v.real / prod * 100, "pct"]);
return r;
""",
        "explicacion": """
<h2>Qué es el reactivo limitante</h2>
<p>En una reacción, los reactivos se gastan en la proporción que marcan los coeficientes de la ecuación ajustada. El <strong>reactivo limitante</strong> es el que se acaba primero: decide cuánto producto se forma. El otro queda en exceso.</p>
<h2>Cómo se calcula</h2>
<ol>
<li>Se pasan los gramos a moles: n = gramos ÷ masa molar.</li>
<li>Se divide cada número de moles entre su coeficiente. El reactivo con el cociente más pequeño es el limitante.</li>
<li>Ese cociente (el «avance» de la reacción) multiplicado por el coeficiente del producto da los moles de producto, y por su masa molar, los gramos.</li>
</ol>
<code class="formula">limitante = el menor de nA ÷ a y nB ÷ b · producto = mínimo × c × masa molar de C</code>
<h2>Ejemplo: formar agua</h2>
<p>2 H₂ + O₂ → 2 H₂O con 4 g de hidrógeno y 40 g de oxígeno: 4 ÷ 2,016 = 1,984 mol de H₂ (÷ 2 = 0,992) y 40 ÷ 32 = 1,25 mol de O₂ (÷ 1 = 1,25). El limitante es el hidrógeno. Se forman 0,992 × 2 = 1,984 mol de agua, es decir, 35,75 g, y sobran (1,25 − 0,992) × 32 = 8,25 g de oxígeno.</p>
<p>Si pones los gramos que has obtenido en el laboratorio, verás el <strong>rendimiento</strong>: obtenido ÷ teórico × 100.</p>
""",
        "faq": [
            ("¿Tengo que ajustar antes la reacción?", "Sí. Los coeficientes tienen que ser los de la ecuación ajustada; si no, el resultado no vale."),
            ("¿El reactivo limitante es el que tiene menos gramos?", "No necesariamente. Hay que comparar moles divididos entre su coeficiente: en el ejemplo del agua, el hidrógeno es limitante con 4 g frente a 40 g de oxígeno, pero podría no serlo con otras cantidades."),
            ("¿Por qué el rendimiento real es menor del 100 %?", "Por reacciones secundarias, reacciones que no se completan y pérdidas al filtrar o trasvasar. Un rendimiento mayor del 100 % suele indicar que el producto sigue húmedo o impuro."),
        ],
        "relacionadas": ["masa-molar", "molaridad-disolucion", "ley-gases-ideales", "dilucion-concentracion"],
    },
    {
        "slug": "carga-condensador-rc",
        "titulo": "Carga y descarga de un condensador (circuito RC)",
        "titulo_seo": "Circuito RC: constante de tiempo, carga y descarga de un condensador",
        "categoria": "ciencia",
        "descripcion": "Calcula la constante de tiempo τ = R·C, la tensión y la corriente de un condensador al cargarse o descargarse en un momento dado y la energía que guarda.",
        "palabras": ["circuito rc", "constante de tiempo", "carga de un condensador", "descarga condensador", "tau rc", "condensador tension tiempo"],
        "intro": "Pon la resistencia, la capacidad del condensador, la tensión y el tiempo. En carga, la tensión es la de la fuente; en descarga, la que tenía el condensador al empezar.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué pasa?", "tipo": "opciones", "valor": "carga",
             "opciones": [("carga", "Se carga desde 0 V"), ("desc", "Se descarga a través de la resistencia")]},
            {"id": "r", "etiqueta": "Resistencia", "valor": 10, "min": 0, "paso": "any"},
            {"id": "ur", "etiqueta": "Unidad de la resistencia", "tipo": "opciones", "valor": "k",
             "opciones": [("1", "Ohmios (Ω)"), ("k", "Kiloohmios (kΩ)"), ("M", "Megaohmios (MΩ)")]},
            {"id": "c", "etiqueta": "Capacidad", "valor": 100, "min": 0, "paso": "any"},
            {"id": "uc", "etiqueta": "Unidad de la capacidad", "tipo": "opciones", "valor": "u",
             "opciones": [("F", "Faradios (F)"), ("m", "Milifaradios (mF)"), ("u", "Microfaradios (µF)"), ("n", "Nanofaradios (nF)"), ("p", "Picofaradios (pF)")]},
            {"id": "v0", "etiqueta": "Tensión", "valor": 12, "min": 0, "paso": "any", "unidad": "V",
             "segun": {"modo": {"carga": "Tensión de la fuente", "desc": "Tensión inicial del condensador"}}},
            {"id": "t", "etiqueta": "Tiempo transcurrido", "valor": 1, "min": 0, "paso": "any", "unidad": "s"},
        ],
        "calculo": r"""
var R = v.r * { "1": 1, k: 1e3, M: 1e6 }[v.ur], C = v.c * { F: 1, m: 1e-3, u: 1e-6, n: 1e-9, p: 1e-12 }[v.uc];
if (!(R > 0 && C > 0)) return "La resistencia y la capacidad tienen que ser mayores que 0.";
if (!(v.v0 > 0)) return "Pon una tensión mayor que 0.";
if (!(v.t >= 0)) return "El tiempo no puede ser negativo.";
var tau = R * C, e = Math.exp(-v.t / tau);
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
var vc = v.modo === "carga" ? v.v0 * (1 - e) : v.v0 * e, i = v.v0 / R * e;
return [["Tensión en el condensador (V)", g(vc), "texto"], ["Constante de tiempo τ = R·C (s)", g(tau), "texto"],
        [v.modo === "carga" ? "Carga completada" : "Carga que le queda", (v.modo === "carga" ? 1 - e : e) * 100, "pct"],
        ["Corriente en ese momento (mA)", g(i * 1000), "texto"], ["Tiempo transcurrido en τ", g(v.t / tau), "texto"],
        ["Energía guardada en ese momento (J)", g(0.5 * C * vc * vc), "texto"],
        [v.modo === "carga" ? "Tiempo hasta el 99 % de carga (s)" : "Tiempo hasta bajar al 1 % (s)", g(tau * Math.log(100)), "texto"]];
""",
        "explicacion": """
<h2>La constante de tiempo</h2>
<p>Cuando un condensador se carga o se descarga a través de una resistencia, la tensión no cambia de golpe sino de forma exponencial. La rapidez la marca la <strong>constante de tiempo</strong>:</p>
<code class="formula">τ = R · C</code>
<p>Con R en ohmios y C en faradios, τ sale en segundos. 10 kΩ y 100 µF dan τ = 10 000 × 0,0001 = 1 s.</p>
<h2>Las fórmulas</h2>
<ul>
<li><strong>Carga</strong> desde 0 V con una fuente V₀: V(t) = V₀ · (1 − e<sup>−t/τ</sup>).</li>
<li><strong>Descarga</strong> desde V₀: V(t) = V₀ · e<sup>−t/τ</sup>.</li>
<li>En los dos casos la corriente es I(t) = (V₀ / R) · e<sup>−t/τ</sup>: máxima al principio y cada vez menor.</li>
<li>La energía guardada es E = ½ · C · V².</li>
</ul>
<h2>Cómo leer el resultado</h2>
<p>Tras 1 τ el condensador está cargado al 63,2 %; tras 2 τ, al 86,5 %; tras 3 τ, al 95 %, y tras 5 τ, al 99,3 %. Por eso en electrónica se suele dar por cargado tras 5 τ. Para llegar exactamente al 99 % hacen falta τ · ln 100 ≈ 4,6 τ.</p>
""",
        "faq": [
            ("¿Llega alguna vez al 100 %?", "En teoría, nunca: la curva se acerca cada vez más sin llegar. En la práctica, tras 5 τ la diferencia es menor del 1 % y se considera cargado."),
            ("¿Para qué sirve un circuito RC?", "Para temporizadores, filtros de señal (pasa bajos y pasa altos), eliminar rebotes de pulsadores o suavizar la tensión de una fuente."),
            ("¿Es peligroso descargar un condensador grande?", "Sí. Los condensadores de fuentes de alimentación y microondas pueden guardar tensiones peligrosas mucho tiempo después de desenchufar. Descárgalos siempre con una resistencia adecuada, nunca en cortocircuito."),
        ],
        "relacionadas": ["ley-de-ohm", "resistencias-serie-paralelo", "potencia-electrica-energia", "desintegracion-radiactiva"],
    },
    {
        "slug": "ley-enfriamiento-newton",
        "titulo": "Ley de enfriamiento de Newton: cuánto tarda en enfriarse",
        "titulo_seo": "Ley de enfriamiento de Newton: calculadora de tiempo y temperatura",
        "categoria": "ciencia",
        "descripcion": "Con dos medidas de temperatura calcula la constante de enfriamiento, cuánto tarda algo en llegar a una temperatura y la que tendrá en un momento dado.",
        "palabras": ["ley de enfriamiento de newton", "cuanto tarda en enfriarse", "constante de enfriamiento", "enfriamiento exponencial", "temperatura cafe enfriar"],
        "intro": "Pon la temperatura del ambiente, la que tenía el objeto al principio y la que tenía al cabo de un rato. Con eso se calcula su ritmo de enfriamiento.",
        "campos": [
            {"id": "ta", "etiqueta": "Temperatura del ambiente", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "t0", "etiqueta": "Temperatura inicial del objeto", "valor": 90, "paso": "any", "unidad": "°C"},
            {"id": "t1", "etiqueta": "Temperatura medida después", "valor": 75, "paso": "any", "unidad": "°C"},
            {"id": "min1", "etiqueta": "Minutos entre las dos medidas", "valor": 5, "min": 0, "paso": "any", "unidad": "min"},
            {"id": "obj", "etiqueta": "Temperatura que quieres alcanzar", "valor": 60, "paso": "any", "unidad": "°C"},
            {"id": "tq", "etiqueta": "Ver la temperatura a los", "valor": 30, "min": 0, "paso": "any", "unidad": "min"},
        ],
        "calculo": r"""
var d0 = v.t0 - v.ta, d1 = v.t1 - v.ta, dob = v.obj - v.ta;
if (!(v.min1 > 0)) return "Los minutos entre las dos medidas tienen que ser más de 0.";
if (d0 === 0) return "Si el objeto ya está a la temperatura del ambiente, no se enfría ni se calienta.";
if (!(d1 / d0 > 0 && d1 / d0 < 1)) return "La segunda medida tiene que estar entre la temperatura inicial y la del ambiente.";
var k = -Math.log(d1 / d0) / v.min1;
var r = [];
if (dob / d0 > 0 && dob / d0 < 1) r.push(["Tiempo hasta " + String(v.obj).replace(".", ",") + " °C desde el principio (min)", Math.log(d0 / dob) / k, "num"],
                                          ["Desde la segunda medida (min)", Math.log(d1 / dob) / k, "num"]);
else r.push(["Tiempo hasta la temperatura que quieres", dob === 0 ? "Nunca llega exactamente a la del ambiente: solo se acerca" : "Esa temperatura no está entre la inicial y la del ambiente", "texto"]);
r.push(["Temperatura a los " + String(v.tq).replace(".", ",") + " min (°C)", v.ta + d0 * Math.exp(-k * v.tq), "num"],
       ["Constante de enfriamiento k (por minuto)", k.toFixed(4).replace(".", ","), "texto"], ["Tiempo en reducir a la mitad la diferencia con el ambiente (min)", Math.LN2 / k, "num"]);
return r;
""",
        "explicacion": """
<h2>La ley</h2>
<p>Un objeto caliente pierde calor más deprisa cuanto mayor es la diferencia con el ambiente. Por eso la temperatura no baja en línea recta, sino de forma exponencial:</p>
<code class="formula">T(t) = T<sub>ambiente</sub> + (T<sub>0</sub> − T<sub>ambiente</sub>) · e<sup>−k·t</sup></code>
<p>La constante k depende del objeto (tamaño, material, recipiente) y del entorno (aire quieto, viento, nevera). Se calcula con dos medidas:</p>
<code class="formula">k = −ln[(T<sub>1</sub> − T<sub>a</sub>) ÷ (T<sub>0</sub> − T<sub>a</sub>)] ÷ t<sub>1</sub></code>
<p>Y el tiempo para llegar a una temperatura objetivo se despeja: t = ln[(T<sub>0</sub> − T<sub>a</sub>) ÷ (T<sub>obj</sub> − T<sub>a</sub>)] ÷ k.</p>
<h2>Ejemplo: un café</h2>
<p>Un café a 90 °C en una habitación a 20 °C está a 75 °C a los 5 minutos. k = −ln(55/70) ÷ 5 = 0,0482 por minuto. Para bajar a 60 °C tarda ln(70/40) ÷ 0,0482 = 11,6 minutos desde que se sirvió.</p>
<p>La misma fórmula vale para calentarse: una bebida fría en una habitación templada sube de temperatura siguiendo la misma curva.</p>
<h2>Limitaciones</h2>
<p>Es un modelo aproximado: funciona bien con diferencias de temperatura moderadas y un ambiente estable. Si hay evaporación fuerte (una sopa sin tapa), cambios de estado o el ambiente cambia, el resultado real se aparta.</p>
""",
        "faq": [
            ("¿Llega algún día a la temperatura ambiente?", "Según la fórmula se acerca cada vez más sin llegar nunca del todo. En la práctica, cuando la diferencia es de unas décimas de grado ya no se aprecia."),
            ("¿Sirve para enfriar comida antes de meterla en la nevera?", "Sirve para estimar el tiempo, pero por seguridad alimentaria se recomienda enfriar las comidas cocinadas cuanto antes y meterlas en la nevera en poco tiempo, repartidas en recipientes pequeños."),
            ("¿Se usa en medicina forense?", "Sí, una versión de esta ley se usa para estimar la hora de la muerte a partir de la temperatura del cuerpo, aunque con correcciones porque el enfriamiento real no es exactamente exponencial."),
        ],
        "relacionadas": ["calor-especifico", "calor-latente", "desintegracion-radiactiva", "dilatacion-termica"],
    },
    {
        "slug": "divisor-de-tension",
        "titulo": "Divisor de tensión con dos resistencias",
        "titulo_seo": "Calculadora de divisor de tensión: tensión de salida y resistencias",
        "categoria": "ciencia",
        "descripcion": "Calcula la tensión de salida de un divisor de tensión con dos resistencias, con o sin carga, la corriente y qué R2 necesitas para una tensión dada.",
        "palabras": ["divisor de tension", "divisor de voltaje", "calculadora divisor tension", "vout = vin r2 r1+r2", "resistencias divisor", "bajar tension resistencias", "divisor resistivo"],
        "intro": "Pon la tensión de entrada y las dos resistencias. R1 va entre la entrada y la salida, y R2 entre la salida y masa. Si conectas algo a la salida, pon su resistencia como carga.",
        "campos": [
            {"id": "vin", "etiqueta": "Tensión de entrada", "valor": 12, "min": 0, "paso": "any", "unidad": "V"},
            {"id": "u", "etiqueta": "Unidad de las resistencias", "tipo": "opciones", "valor": "k",
             "opciones": [("o", "Ohmios (Ω)"), ("k", "Kiloohmios (kΩ)"), ("m", "Megaohmios (MΩ)")]},
            {"id": "r1", "etiqueta": "Resistencia R1 (arriba)", "valor": 10, "min": 0, "paso": "any"},
            {"id": "r2", "etiqueta": "Resistencia R2 (abajo, a masa)", "valor": 4.7, "min": 0, "paso": "any"},
            {"id": "rl", "etiqueta": "Resistencia de la carga (0 si no hay)", "valor": 0, "min": 0, "paso": "any"},
            {"id": "vo", "etiqueta": "Tensión de salida que quieres (para calcular R2)", "valor": 5, "min": 0, "paso": "any", "unidad": "V"},
        ],
        "calculo": r"""
var f = { o: 1, k: 1e3, m: 1e6 }[v.u] || 1, vin = Number(v.vin), r1 = Number(v.r1) * f, r2 = Number(v.r2) * f, rl = Number(v.rl) * f, vo = Number(v.vo);
if (!(vin > 0)) return "Escribe la tensión de entrada, mayor que 0.";
if (!(r1 >= 0 && r2 > 0) || r1 + r2 <= 0) return "Escribe R1 y R2; R2 tiene que ser mayor que 0.";
var r2e = rl > 0 ? r2 * rl / (r2 + rl) : r2;
var out = vin * r2e / (r1 + r2e), i = vin / (r1 + r2e);
var om = function (x) { return x >= 1e6 ? (x / 1e6).toFixed(3).replace(".", ",") + " MΩ" : x >= 1e3 ? (x / 1e3).toFixed(3).replace(".", ",") + " kΩ" : x.toFixed(2).replace(".", ",") + " Ω"; };
var r = [["Tensión de salida (V)", out, "num"]];
if (rl > 0) r.push(["Sin carga sería (V)", vin * r2 / (r1 + r2), "num"]);
r.push(["Relación de división", (out / vin * 100).toFixed(2).replace(".", ",") + " % de la entrada", "texto"],
  ["Corriente por R1 (mA)", i * 1000, "num"], ["Potencia en R1 (mW)", i * i * r1 * 1000, "num"],
  ["Potencia en R2 (mW)", out * out / r2 * 1000, "num"]);
if (rl > 0) r.push(["Corriente por la carga (mA)", out / rl * 1000, "num"]);
if (vo > 0 && vo < vin && r1 > 0) r.push(["R2 necesaria para " + String(vo).replace(".", ",") + " V sin carga, con esta R1", om(r1 * vo / (vin - vo)), "texto"]);
else if (vo >= vin) r.push(["R2 necesaria", "Un divisor solo puede dar menos tensión que la de entrada", "texto"]);
return r;
""",
        "explicacion": """
<h2>La fórmula</h2>
<p>Un divisor de tensión son dos resistencias en serie. La tensión de entrada se reparte entre ellas en proporción a su valor, y la salida se toma en el punto medio:</p>
<code class="formula">V<sub>salida</sub> = V<sub>entrada</sub> × R2 ÷ (R1 + R2)</code>
<p>Ejemplo: 12 V con R1 = 10 kΩ y R2 = 4,7 kΩ dan 12 × 4,7 ÷ 14,7 = 3,84 V. Por el divisor pasan 12 ÷ 14 700 = 0,82 mA.</p>
<h2>Con una carga</h2>
<p>Lo que conectes a la salida queda en paralelo con R2 y baja la tensión. Se calcula con la resistencia equivalente R2 ∥ R<sub>L</sub> = R2 × R<sub>L</sub> ÷ (R2 + R<sub>L</sub>). Para que la carga apenas influya, su resistencia debe ser al menos 10 veces mayor que R2.</p>
<h2>Calcular R2</h2>
<p>Si sabes la tensión que quieres y ya tienes R1, despeja: R2 = R1 × V<sub>salida</sub> ÷ (V<sub>entrada</sub> − V<sub>salida</sub>). Luego elige el valor comercial más cercano (serie E12 o E24).</p>
<h2>Cuándo usarlo</h2>
<p>Sirve para adaptar señales, por ejemplo leer con un Arduino (5 V o 3,3 V) una tensión mayor, o para dar una tensión de referencia. No sirve como fuente de alimentación: con consumos variables la tensión cambia y se pierde energía en calor. Para eso se usa un regulador.</p>
""",
        "faq": [
            ("¿Qué valores de resistencia elijo?", "Para señales, entre 1 kΩ y 100 kΩ: valores bajos gastan más corriente y valores muy altos hacen que la salida sea sensible a la carga y al ruido."),
            ("¿Puedo alimentar un aparato con un divisor de tensión?", "No es buena idea: en cuanto el aparato consume corriente, la tensión baja. Usa un regulador de tensión o un convertidor reductor."),
            ("¿Cómo bajo 5 V a 3,3 V para un sensor?", "Una opción típica es R1 = 1 kΩ y R2 = 2 kΩ: 5 × 2 ÷ 3 = 3,33 V. Sirve para señales lentas; para buses rápidos mejor un adaptador de nivel."),
        ],
        "relacionadas": ["ley-de-ohm", "resistencias-serie-paralelo", "codigo-colores-resistencias", "carga-condensador-rc"],
    },
    {
        "slug": "efecto-fotoelectrico",
        "titulo": "Efecto fotoeléctrico: energía de los electrones y frecuencia umbral",
        "titulo_seo": "Calculadora del efecto fotoeléctrico: energía cinética, umbral y potencial de frenado",
        "categoria": "ciencia",
        "descripcion": "Calcula la energía cinética de los electrones arrancados, la frecuencia y longitud de onda umbral y el potencial de frenado según la luz y el metal.",
        "palabras": ["efecto fotoelectrico", "frecuencia umbral", "trabajo de extraccion", "energia cinetica electrones", "potencial de frenado", "ecuacion de einstein fotoelectrico", "longitud de onda umbral"],
        "intro": "Elige si conoces la longitud de onda o la frecuencia de la luz, y el metal. Si tu ejercicio da otro trabajo de extracción, elige «Otro» y escríbelo.",
        "campos": [
            {"id": "modo", "etiqueta": "Dato de la luz", "tipo": "opciones", "valor": "l",
             "opciones": [("l", "Longitud de onda (nm)"), ("f", "Frecuencia (Hz)")]},
            {"id": "x", "etiqueta": "Longitud de onda (nm)", "valor": 400, "min": 0, "paso": "any",
             "segun": {"modo": {"f": "Frecuencia en Hz (por ejemplo 7.5e14)"}}},
            {"id": "met", "etiqueta": "Metal", "tipo": "opciones", "valor": "2.36",
             "opciones": [("2.14", "Cesio (2,14 eV)"), ("2.29", "Potasio (2,29 eV)"), ("2.36", "Sodio (2,36 eV)"), ("2.87", "Calcio (2,87 eV)"),
                          ("4.28", "Aluminio (4,28 eV)"), ("4.26", "Plata (4,26 eV)"), ("4.33", "Cinc (4,33 eV)"), ("4.5", "Hierro (4,5 eV)"),
                          ("4.65", "Cobre (4,65 eV)"), ("5.1", "Oro (5,1 eV)"), ("5.65", "Platino (5,65 eV)"), ("otro", "Otro (escribe el trabajo de extracción)")]},
            {"id": "w", "etiqueta": "Trabajo de extracción", "valor": 2.0, "min": 0, "paso": "any", "unidad": "eV",
             "segun": {"met": {"2.14": None, "2.29": None, "2.36": None, "2.87": None, "4.28": None, "4.26": None, "4.33": None, "4.5": None, "4.65": None, "5.1": None, "5.65": None}}},
        ],
        "calculo": r"""
var h = 6.62607015e-34, e = 1.602176634e-19, c = 299792458, me = 9.1093837e-31;
var x = Number(v.x);
if (!(x > 0)) return "Escribe un valor de la luz mayor que 0.";
var W = v.met === "otro" ? Number(v.w) : Number(v.met);
if (!(W > 0)) return "Escribe el trabajo de extracción en eV, mayor que 0.";
var f = v.modo === "f" ? x : c / (x * 1e-9), lam = c / f * 1e9;
var Ef = h * f / e, Ek = Ef - W, f0 = W * e / h, l0 = h * c / (W * e) * 1e9;
var cien = function (n) { var s = n.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
var r = [["Energía de cada fotón (eV)", Ef, "num"]];
if (Ek > 0) r.push(["Energía cinética máxima de los electrones (eV)", Ek, "num"], ["En julios", cien(Ek * e) + " J", "texto"],
  ["Potencial de frenado (V)", Ek, "num"], ["Velocidad máxima de los electrones", cien(Math.sqrt(2 * Ek * e / me)) + " m/s", "texto"]);
else r.push(["Resultado", "No se arrancan electrones: la luz no llega a la frecuencia umbral, por mucha intensidad que tenga", "texto"]);
r.push(["Frecuencia umbral", cien(f0) + " Hz", "texto"], ["Longitud de onda umbral (nm)", l0, "num"],
  [v.modo === "f" ? "Longitud de onda de la luz (nm)" : "Frecuencia de la luz", v.modo === "f" ? lam.toFixed(1).replace(".", ",") : cien(f) + " Hz", "texto"]);
return r;
""",
        "explicacion": """
<h2>La ecuación de Einstein</h2>
<p>Cuando la luz incide sobre un metal, cada fotón puede arrancar un electrón. El fotón lleva una energía E = h · f; una parte se gasta en sacar al electrón del metal (el <strong>trabajo de extracción</strong> W) y el resto se lo lleva el electrón como energía cinética:</p>
<code class="formula">E<sub>c, máx</sub> = h · f − W</code>
<p>Con h = 6,626 × 10<sup>−34</sup> J·s y 1 eV = 1,602 × 10<sup>−19</sup> J. Si la longitud de onda está en nanómetros, la energía del fotón en eV es aproximadamente 1239,84 ÷ λ.</p>
<h2>Umbral y potencial de frenado</h2>
<ul>
<li><strong>Frecuencia umbral</strong>: f<sub>0</sub> = W ÷ h. Por debajo no sale ningún electrón, aunque la luz sea muy intensa.</li>
<li><strong>Longitud de onda umbral</strong>: λ<sub>0</sub> = h · c ÷ W. Luz de longitud de onda mayor no arranca electrones.</li>
<li><strong>Potencial de frenado</strong>: la tensión que detiene a los electrones más rápidos, V<sub>0</sub> = E<sub>c</sub> ÷ e. En voltios coincide con la energía cinética en eV.</li>
</ul>
<h2>Ejemplo</h2>
<p>Luz violeta de 400 nm sobre sodio (W ≈ 2,36 eV): cada fotón tiene 1239,84 ÷ 400 = 3,10 eV, así que los electrones salen con hasta 3,10 − 2,36 = 0,74 eV y se frenan con 0,74 V. La longitud de onda umbral del sodio es 1239,84 ÷ 2,36 ≈ 525 nm (luz verde).</p>
<p>Los trabajos de extracción son valores de referencia: cambian algo según la cara del cristal y el estado de la superficie. Si tu libro da otro valor, usa «Otro».</p>
""",
        "faq": [
            ("¿Por qué no sirve más intensidad de luz?", "Porque cada electrón absorbe un solo fotón. Más intensidad significa más fotones, y por tanto más electrones si ya se supera el umbral, pero no más energía por electrón."),
            ("¿Cómo paso de julios a electronvoltios?", "Divide entre 1,602 × 10⁻¹⁹. Un electronvoltio es la energía que gana un electrón al atravesar una diferencia de potencial de 1 voltio."),
            ("¿Dónde se usa el efecto fotoeléctrico?", "En las células fotoeléctricas de puertas automáticas, en los fotomultiplicadores y, con un fenómeno parecido dentro de un semiconductor, en las placas solares y los sensores de las cámaras."),
        ],
        "relacionadas": ["energia-foton", "ley-de-snell", "potencia-electrica-energia", "efecto-doppler"],
    },
    {
        "slug": "energia-cinetica-rotacion",
        "titulo": "Energía de rotación y momento de inercia",
        "titulo_seo": "Energía cinética de rotación y momento de inercia: calculadora",
        "categoria": "ciencia",
        "descripcion": "Calcula el momento de inercia de un disco, aro, esfera o varilla, su energía cinética de rotación y su momento angular según la velocidad de giro.",
        "palabras": ["energia cinetica de rotacion", "momento de inercia", "momento de inercia disco", "momento de inercia esfera", "momento de inercia varilla", "momento angular", "energia rotacional"],
        "intro": "Elige la forma del cuerpo, su masa, su tamaño y la velocidad a la que gira. Si rueda sin deslizar, también verás la energía total con la de avance.",
        "campos": [
            {"id": "fig", "etiqueta": "Forma", "tipo": "opciones", "valor": "disco",
             "opciones": [("disco", "Disco o cilindro macizo (eje central)"), ("aro", "Aro o tubo de pared fina"), ("esfera", "Esfera maciza"),
                          ("hueca", "Esfera hueca de pared fina"), ("varc", "Varilla por el centro"), ("vare", "Varilla por un extremo")]},
            {"id": "m", "etiqueta": "Masa", "valor": 2, "min": 0, "paso": "any", "unidad": "kg"},
            {"id": "r", "etiqueta": "Radio", "valor": 0.3, "min": 0, "paso": "any", "unidad": "m",
             "segun": {"fig": {"varc": "Longitud de la varilla", "vare": "Longitud de la varilla"}}},
            {"id": "w", "etiqueta": "Velocidad de giro", "valor": 300, "min": 0, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad de la velocidad de giro", "tipo": "opciones", "valor": "rpm",
             "opciones": [("rpm", "Revoluciones por minuto (rpm)"), ("rad", "Radianes por segundo (rad/s)")]},
        ],
        "calculo": r"""
var m = Number(v.m), R = Number(v.r), w = Number(v.w);
if (!(m > 0 && R > 0)) return "Escribe la masa y el tamaño, mayores que 0.";
if (!(w >= 0)) return "Escribe la velocidad de giro.";
var k = { disco: 1 / 2, aro: 1, esfera: 2 / 5, hueca: 2 / 3, varc: 1 / 12, vare: 1 / 3 }[v.fig];
var I = k * m * R * R, om = v.u === "rpm" ? w * 2 * Math.PI / 60 : w, Er = 0.5 * I * om * om;
var r = [["Momento de inercia (kg·m²)", I, "num"], ["Energía cinética de rotación (J)", Er, "num"],
  ["Velocidad angular (rad/s)", om, "num"], ["Momento angular (kg·m²/s)", I * om, "num"]];
if (v.fig !== "varc" && v.fig !== "vare") {
  var vl = om * R, Et = 0.5 * m * vl * vl;
  r.push(["Si rueda sin deslizar: velocidad de avance (m/s)", vl, "num"], ["Energía de avance (J)", Et, "num"],
    ["Energía total rodando (J)", Er + Et, "num"], ["Parte de la energía que es de giro", (Er / (Er + Et) * 100).toFixed(1).replace(".", ",") + " %", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Las fórmulas</h2>
<p>Un cuerpo que gira tiene energía aunque no se desplace. Es el equivalente a ½ m v², cambiando la masa por el <strong>momento de inercia</strong> I y la velocidad por la velocidad angular ω (en rad/s):</p>
<code class="formula">E<sub>rot</sub> = ½ · I · ω² · L = I · ω</code>
<p>Para pasar de rpm a rad/s se multiplica por 2π ÷ 60.</p>
<h2>Momentos de inercia</h2>
<ul>
<li>Disco o cilindro macizo: I = ½ m R²</li>
<li>Aro o tubo fino: I = m R²</li>
<li>Esfera maciza: I = ⅖ m R²; esfera hueca: I = ⅔ m R²</li>
<li>Varilla de longitud L por el centro: I = 1/12 m L²; por un extremo: I = ⅓ m L²</li>
</ul>
<p>Cuanto más lejos del eje está la masa, mayor es I: por eso un aro cuesta más de hacer girar que un disco de la misma masa.</p>
<h2>Ejemplo</h2>
<p>Un disco de 2 kg y 30 cm de radio a 300 rpm: I = ½ × 2 × 0,3² = 0,09 kg·m², ω = 300 × 2π ÷ 60 = 31,4 rad/s y E = ½ × 0,09 × 31,4² = 44,4 J.</p>
<p>Si un cuerpo redondo rueda sin deslizar, avanza a v = ω · R y su energía total es la de giro más la de avance (½ m v²). En un disco rodando, un tercio de la energía es de giro.</p>
""",
        "faq": [
            ("¿Por qué una esfera maciza baja una rampa antes que un aro?", "Porque tiene menos momento de inercia: gasta menos energía en girar y le queda más para avanzar."),
            ("¿Qué es el teorema de Steiner?", "Sirve para calcular el momento de inercia respecto a un eje paralelo al que pasa por el centro: I = I(centro) + m · d². Así sale el de la varilla por un extremo: 1/12 m L² + m (L/2)² = ⅓ m L²."),
            ("¿Para qué sirve un volante de inercia?", "Para guardar energía en forma de giro y soltarla poco a poco: se usa en motores, en bicicletas estáticas y en algunos sistemas de almacenamiento de energía."),
        ],
        "relacionadas": ["momento-de-fuerza", "fuerza-centripeta", "trabajo-y-potencia-fisica", "choque-conservacion-momento"],
    },
    {
        "slug": "ondas-estacionarias-cuerda",
        "titulo": "Frecuencias de una cuerda vibrante (ondas estacionarias)",
        "titulo_seo": "Ondas estacionarias en una cuerda: frecuencia, armónicos y tensión",
        "categoria": "ciencia",
        "descripcion": "Calcula la velocidad de la onda, la frecuencia fundamental y los armónicos de una cuerda según su longitud, tensión y densidad, y la tensión para una nota.",
        "palabras": ["ondas estacionarias cuerda", "frecuencia fundamental cuerda", "armonicos cuerda", "velocidad onda cuerda tension", "cuerda vibrante", "tension cuerda guitarra", "formula de mersenne"],
        "intro": "Pon la longitud de la cuerda entre los dos puntos fijos, la tensión y su masa por metro. Si quieres afinarla a una nota, escribe su frecuencia.",
        "campos": [
            {"id": "L", "etiqueta": "Longitud que vibra", "valor": 0.65, "min": 0, "paso": "any", "unidad": "m"},
            {"id": "T", "etiqueta": "Tensión", "valor": 70, "min": 0, "paso": "any", "unidad": "N"},
            {"id": "mu", "etiqueta": "Masa por metro de cuerda (densidad lineal)", "valor": 1, "min": 0, "paso": "any", "unidad": "g/m"},
            {"id": "fo", "etiqueta": "Frecuencia que quieres (0 si no)", "valor": 196, "min": 0, "paso": "any", "unidad": "Hz"},
        ],
        "calculo": r"""
var L = Number(v.L), T = Number(v.T), mu = Number(v.mu) / 1000, fo = Number(v.fo);
if (!(L > 0 && T > 0 && mu > 0)) return "Escribe la longitud, la tensión y la masa por metro, mayores que 0.";
var vel = Math.sqrt(T / mu), f1 = vel / (2 * L);
var arm = [];
for (var n = 2; n <= 5; n++) arm.push(n + "º: " + (n * f1).toFixed(1).replace(".", ",") + " Hz");
var r = [["Frecuencia fundamental (Hz)", f1, "num"], ["Velocidad de la onda (m/s)", vel, "num"],
  ["Longitud de onda del fundamental (m)", 2 * L, "num"], ["Armónicos siguientes", arm.join(" · "), "texto"]];
if (fo > 0) {
  var Tn = mu * Math.pow(2 * L * fo, 2);
  r.push(["Tensión para " + String(fo).replace(".", ",") + " Hz (N)", Tn, "num"], ["Equivale a (kg)", Tn / 9.80665, "num"],
    ["Longitud para " + String(fo).replace(".", ",") + " Hz con esta tensión (m)", vel / (2 * fo), "num"]);
}
return r;
""",
        "explicacion": """
<h2>Las fórmulas</h2>
<p>En una cuerda tensa, la onda viaja a una velocidad que depende de la tensión T y de la masa por unidad de longitud μ:</p>
<code class="formula">v = √(T ÷ μ)</code>
<p>Si la cuerda está fija por los dos extremos, solo vibran las ondas que caben un número entero de medias longitudes de onda (ondas estacionarias). Sus frecuencias son:</p>
<code class="formula">f<sub>n</sub> = n · v ÷ (2 · L)</code>
<p>El primer modo (n = 1) es la frecuencia fundamental, la nota que oímos; los demás son los armónicos, múltiplos exactos de ella, que dan el timbre.</p>
<h2>Ejemplo</h2>
<p>Una cuerda de 65 cm con 70 N de tensión y 1 g/m: v = √(70 ÷ 0,001) = 264,6 m/s y f<sub>1</sub> = 264,6 ÷ 1,3 = 203,5 Hz. Para afinarla en un sol (196 Hz) hace falta T = μ · (2 L f)² = 0,001 × (2 × 0,65 × 196)² = 64,9 N.</p>
<h2>Cómo leer el resultado</h2>
<ul>
<li>Doblar la tensión sube la frecuencia √2 veces (unos 6 semitonos).</li>
<li>Pisar la cuerda en la mitad (acortar L a la mitad) dobla la frecuencia: una octava.</li>
<li>Las cuerdas graves son más gruesas (más μ) para sonar bajo sin quedar flojas.</li>
</ul>
""",
        "faq": [
            ("¿Dónde encuentro la masa por metro de una cuerda?", "Algunos fabricantes de cuerdas la publican en sus tablas de tensión, a veces en libras por pulgada. También puedes pesar un trozo de longitud conocida con una báscula de precisión."),
            ("¿Qué son los nodos y los vientres?", "Los nodos son los puntos que no se mueven (los extremos y, en los armónicos, puntos intermedios) y los vientres, los que más vibran. El armónico n tiene n vientres."),
            ("¿Sirve para tubos de órgano o flautas?", "No exactamente: en los tubos vibra el aire y las fórmulas cambian según estén abiertos o cerrados por un extremo."),
        ],
        "relacionadas": ["efecto-doppler", "periodo-pendulo", "ley-de-hooke", "energia-foton"],
    },
    {
        "slug": "transformador-espiras",
        "titulo": "Calculadora de transformador: tensión y corriente según las espiras",
        "titulo_seo": "Relación de transformación: tensión y corriente según las espiras",
        "categoria": "ciencia",
        "descripcion": "Calcula la tensión y la corriente del secundario de un transformador ideal a partir de la tensión del primario y del número de espiras de cada bobinado.",
        "palabras": ["transformador espiras", "relacion de transformacion", "tension secundario transformador", "formula transformador", "calcular espiras transformador", "corriente primario secundario"],
        "intro": "Pon la tensión del primario, las espiras de cada bobinado y la corriente que pide la carga conectada al secundario. Se supone un transformador ideal, sin pérdidas.",
        "campos": [
            {"id": "v1", "etiqueta": "Tensión del primario", "valor": 230, "paso": "any", "min": 0, "unidad": "V"},
            {"id": "n1", "etiqueta": "Espiras del primario", "valor": 1000, "paso": "any", "min": 0},
            {"id": "n2", "etiqueta": "Espiras del secundario", "valor": 52, "paso": "any", "min": 0},
            {"id": "i2", "etiqueta": "Corriente en el secundario (carga)", "valor": 2, "paso": "any", "min": 0, "unidad": "A"},
        ],
        "calculo": r"""
if (!(v.v1 > 0) || !(v.n1 > 0) || !(v.n2 > 0)) return "Pon la tensión del primario y las espiras de los dos bobinados.";
var a = v.n1 / v.n2, v2 = v.v1 / a, i2 = v.i2 > 0 ? v.i2 : 0;
return [["Tensión del secundario (V)", v2, "num"], ["Relación de transformación (N1/N2)", a, "num"],
        ["Corriente en el primario (A)", i2 / a, "num"], ["Potencia transferida (W)", v2 * i2, "num"],
        ["Tipo", a > 1 ? "Reductor (baja la tensión)" : (a < 1 ? "Elevador (sube la tensión)" : "Aislador 1:1"), "texto"]];
""",
        "explicacion": """
<h2>La relación de transformación</h2>
<p>En un transformador ideal, la tensión de cada bobinado es proporcional a su número de espiras, y la potencia que entra es la misma que sale. Por eso la corriente cambia al revés que la tensión:</p>
<code class="formula">V2 = V1 · N2 / N1 &nbsp;&nbsp; I1 = I2 · N2 / N1 &nbsp;&nbsp; V1 · I1 = V2 · I2</code>
<h2>Ejemplo</h2>
<p>Con 230 V en un primario de 1.000 espiras y un secundario de 52: V2 = 230 · 52 / 1.000 = <strong>11,96 V</strong>. Si la carga pide 2 A, por el primario circulan 2 · 52 / 1.000 = 0,104 A, y la potencia es de unos 23,9 W en los dos lados.</p>
<h2>Transformadores reales</h2>
<p>Un transformador real tiene pérdidas en el cobre y en el hierro (rinde entre un 85 % y un 99 %), y su tensión de salida en vacío es algo mayor que con carga. Además, la tensión es alterna: un transformador no funciona con corriente continua.</p>
""",
        "faq": [
            ("¿Cuántas espiras necesito para pasar de 230 V a 12 V?", "La relación es 230 / 12 = 19,2. Por ejemplo, 960 espiras en el primario y 50 en el secundario. En la práctica se añade un 5-10 % de espiras al secundario para compensar las pérdidas con carga."),
            ("¿Por qué no funciona con corriente continua?", "Porque el transformador necesita un campo magnético que cambie para inducir tensión en el secundario. Con continua solo calentaría el bobinado primario."),
            ("¿Qué grosor de hilo uso?", "Depende de la corriente: el bobinado con más amperios necesita hilo más grueso. En un reductor, el secundario lleva menos espiras pero de hilo más grueso."),
        ],
        "relacionadas": ["potencia-electrica-energia", "divisor-de-tension", "seccion-cable-electrico"],
    },
    {
        "slug": "nivel-sonoro-distancia",
        "titulo": "Calculadora de ruido según la distancia: cuántos decibelios baja",
        "titulo_seo": "Atenuación del ruido con la distancia: decibelios a X metros",
        "categoria": "ciencia",
        "descripcion": "Calcula cuántos decibelios baja el ruido al alejarte de la fuente: una máquina (fuente puntual) o una carretera con mucho tráfico (fuente lineal).",
        "palabras": ["ruido distancia decibelios", "atenuacion sonido distancia", "cuanto baja el ruido", "decibelios a 10 metros", "ley inversa cuadrado sonido", "6 db al doblar distancia"],
        "intro": "Pon el nivel de ruido medido a una distancia y la distancia a la que quieres saberlo. Elige si la fuente es un punto (una máquina, un altavoz) o una línea (una carretera, una vía de tren).",
        "campos": [
            {"id": "l1", "etiqueta": "Nivel de ruido medido", "valor": 90, "paso": "any", "unidad": "dB"},
            {"id": "r1", "etiqueta": "Distancia a la que se midió", "valor": 1, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "r2", "etiqueta": "Distancia a la que quieres saberlo", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "f", "etiqueta": "Tipo de fuente", "tipo": "opciones", "valor": "20",
             "opciones": [("20", "Puntual: máquina, altavoz, obra"), ("10", "Lineal: carretera o vía con tráfico continuo")]},
        ],
        "calculo": r"""
if (isNaN(v.l1)) return "Pon el nivel de ruido medido.";
if (!(v.r1 > 0) || !(v.r2 > 0)) return "Pon las dos distancias en metros.";
var k = Number(v.f), at = k * Math.log10(v.r2 / v.r1), l2 = v.l1 - at;
return [["Nivel de ruido a esa distancia (dB)", l2, "num"], ["Atenuación (dB)", at, "num"],
        ["Bajada al doblar la distancia (dB)", k * Math.log10(2), "num"],
        ["Intensidad sonora respecto a la medida", Math.pow(10, -at / 10) * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al aire libre, el sonido se reparte en una superficie cada vez mayor. Desde una fuente puntual se extiende en esferas y la intensidad baja con el cuadrado de la distancia; desde una fuente lineal se extiende en cilindros y baja con la distancia:</p>
<code class="formula">puntual: L2 = L1 − 20 · log<sub>10</sub>(r2 / r1)<br>lineal: L2 = L1 − 10 · log<sub>10</sub>(r2 / r1)</code>
<p>Por eso, cada vez que doblas la distancia, el ruido de una máquina baja unos 6 dB y el de una carretera, unos 3 dB.</p>
<h2>Ejemplo</h2>
<p>Una máquina que da 90 dB a 1 metro, a 10 metros: 90 − 20 · log<sub>10</sub>(10) = <strong>70 dB</strong>. Si fuera una carretera con 90 dB a 1 m, a 10 m quedarían 80 dB.</p>
<h2>Limitaciones</h2>
<p>Es la atenuación geométrica en campo libre. En la realidad el ruido baja algo más por la absorción del aire y del suelo, y mucho más tras un muro o un edificio; en cambio, dentro de una sala las paredes reflejan el sonido y baja menos.</p>
""",
        "faq": [
            ("¿Por qué 10 dB menos parece la mitad de ruido?", "Porque el oído percibe el ruido de forma logarítmica: 10 dB menos es una décima parte de intensidad, pero lo notamos aproximadamente como la mitad de volumen."),
            ("¿Cuánto tengo que alejarme para bajar 20 dB?", "De una fuente puntual, 10 veces más lejos; de una carretera, 100 veces más lejos."),
            ("¿Sirve en interiores?", "Solo cerca de la fuente. Más lejos domina el sonido reflejado en paredes y techo, y el nivel apenas baja con la distancia."),
        ],
        "relacionadas": ["decibelios-sumar", "efecto-doppler", "ondas-estacionarias-cuerda"],
    },
    {
        "slug": "presion-atmosferica-altitud",
        "titulo": "Calculadora de presión atmosférica según la altitud",
        "titulo_seo": "Presión atmosférica y densidad del aire según la altitud (atmósfera estándar)",
        "categoria": "ciencia",
        "descripcion": "Calcula la presión atmosférica, la temperatura y la densidad del aire a una altitud con el modelo de la atmósfera estándar internacional (ISA).",
        "palabras": ["presion atmosferica altitud", "presion segun altura", "densidad del aire altitud", "atmosfera estandar", "presion a 2000 metros", "hpa altitud", "oxigeno en altura"],
        "intro": "Pon la altitud en metros sobre el nivel del mar. Si conoces la presión de hoy a nivel del mar (la que dan los partes del tiempo), cámbiala; si no, deja 1013,25 hPa, la de la atmósfera estándar.",
        "campos": [
            {"id": "h", "etiqueta": "Altitud", "valor": 1000, "paso": "any", "min": 0, "max": 20000, "unidad": "m"},
            {"id": "p0", "etiqueta": "Presión a nivel del mar", "valor": 1013.25, "paso": "any", "min": 0, "unidad": "hPa"},
        ],
        "calculo": r"""
if (isNaN(v.h) || v.h < 0) return "Pon la altitud en metros (0 o más).";
if (v.h > 20000) return "El modelo solo llega a 20.000 metros.";
if (!(v.p0 > 0)) return "Pon la presión a nivel del mar en hPa.";
var T, P;
if (v.h <= 11000) { T = 288.15 - 0.0065 * v.h; P = 101325 * Math.pow(T / 288.15, 5.25588); }
else { T = 216.65; P = 22632.06 * Math.exp(-0.000157688 * (v.h - 11000)); }
P = P * v.p0 / 1013.25;
var rho = P / (287.053 * T), r = P / (v.p0 * 100);
return [["Presión atmosférica (hPa)", P / 100, "num"], ["Presión (atm)", P / 101325, "num"],
        ["Temperatura estándar (°C)", T - 273.15, "num"], ["Densidad del aire (kg/m³)", rho, "num"],
        ["Oxígeno por respiración respecto al nivel del mar", r * 100, "pct"]];
""",
        "explicacion": """
<h2>La atmósfera estándar</h2>
<p>La atmósfera estándar internacional (ISA) es un modelo de referencia que usan la aviación y la meteorología: a nivel del mar hay 1013,25 hPa y 15 °C, y la temperatura baja 6,5 °C por cada 1.000 m hasta los 11.000 m. Con eso, la presión sale de la fórmula barométrica:</p>
<code class="formula">T = 288,15 − 0,0065 · h &nbsp;&nbsp; P = 1013,25 · (T / 288,15)<sup>5,256</sup> hPa<br>densidad = P / (287,05 · T)</code>
<p>Entre 11.000 y 20.000 m la temperatura se queda en −56,5 °C y la presión baja de forma exponencial.</p>
<h2>Ejemplo</h2>
<p>A 1.000 m: T = 288,15 − 6,5 = 281,65 K (8,5 °C) y P = 1013,25 · (281,65 / 288,15)<sup>5,256</sup> ≈ <strong>898,8 hPa</strong>. La densidad del aire es de unos 1,112 kg/m³, un 9 % menos que a nivel del mar.</p>
<h2>Cómo interpretarlo</h2>
<p>El porcentaje de oxígeno del aire es siempre el mismo (un 21 %), pero al bajar la presión cada respiración lleva menos moléculas: a 3.000 m entra alrededor de un 30 % menos de oxígeno. El tiempo real cambia la presión unos pocos hPa de un día a otro; por eso puedes poner la presión a nivel del mar del día.</p>
""",
        "faq": [
            ("¿Cuánto baja la presión por cada 100 metros?", "Cerca del nivel del mar, unos 12 hPa por cada 100 m. Más arriba baja algo menos, porque el aire es menos denso."),
            ("¿Por qué el barómetro de mi casa marca otra cosa?", "Los partes del tiempo dan la presión reducida al nivel del mar. Si vives en altura, la presión real (la que mide un barómetro sin ajustar) es más baja, y es la que da esta calculadora."),
            ("¿Sirve para saber mi altitud con la presión?", "Sí, a la inversa: los altímetros barométricos usan este mismo modelo. Prueba altitudes hasta que la presión coincida con la que mides, sabiendo que el tiempo puede desviar la altitud unas decenas de metros."),
        ],
        "relacionadas": ["presion-hidrostatica", "ley-gases-ideales", "presion-fuerza-area"],
    },
    {
        "slug": "campo-magnetico-solenoide",
        "titulo": "Calculadora del campo magnético de un solenoide o bobina",
        "titulo_seo": "Campo magnético de un solenoide: B = μ·N·I/L e inductancia",
        "categoria": "ciencia",
        "descripcion": "Calcula el campo magnético dentro de un solenoide o bobina según las espiras, la corriente, la longitud y el núcleo, y su inductancia aproximada.",
        "palabras": ["campo magnetico solenoide", "campo magnetico bobina", "formula solenoide", "b = mu n i / l", "inductancia bobina", "electroiman calcular", "teslas bobina"],
        "intro": "Pon el número de espiras, la corriente que pasa por el hilo y la longitud de la bobina. Si tiene núcleo de hierro o ferrita, pon su permeabilidad relativa; con aire es 1. El diámetro solo hace falta para la inductancia.",
        "campos": [
            {"id": "n", "etiqueta": "Número de espiras", "valor": 500, "paso": "any", "min": 0},
            {"id": "i", "etiqueta": "Corriente", "valor": 2, "paso": "any", "min": 0, "unidad": "A"},
            {"id": "l", "etiqueta": "Longitud de la bobina", "valor": 25, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "d", "etiqueta": "Diámetro de la bobina", "valor": 2, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "mr", "etiqueta": "Permeabilidad relativa del núcleo", "valor": 1, "paso": "any", "min": 1,
             "ayuda": "Aire o plástico: 1. Ferrita: de 100 a 2.000. Hierro dulce: hasta unos 5.000 (baja mucho cerca de la saturación)."},
        ],
        "calculo": r"""
if (!(v.n > 0) || !(v.l > 0)) return "Pon el número de espiras y la longitud de la bobina.";
if (isNaN(v.i)) return "Pon la corriente en amperios.";
var mu0 = 1.25663706212e-6, mr = v.mr >= 1 ? v.mr : 1, L = v.l / 100;
var nm = v.n / L, H = nm * v.i, B = mu0 * mr * H;
var res = [["Campo magnético (mT)", B * 1000, "num"], ["Campo magnético (T)", B, "num"], ["Campo magnético (gauss)", B * 10000, "num"],
           ["Intensidad de campo H (A/m)", H, "num"], ["Espiras por metro", nm, "num"]];
if (v.d > 0) { var A = Math.PI * Math.pow(v.d / 200, 2); res.push(["Inductancia aproximada (mH)", mu0 * mr * v.n * v.n * A / L * 1000, "num"]); }
return res;
""",
        "explicacion": """
<h2>La fórmula</h2>
<p>Dentro de un solenoide largo, el campo magnético es casi uniforme y vale:</p>
<code class="formula">B = μ<sub>0</sub> · μ<sub>r</sub> · N · I / L</code>
<p>donde μ<sub>0</sub> = 4π·10<sup>−7</sup> T·m/A es la permeabilidad del vacío, μ<sub>r</sub> la del núcleo, N las espiras, I la corriente y L la longitud. La inductancia de la bobina se aproxima con L<sub>ind</sub> = μ<sub>0</sub> · μ<sub>r</sub> · N² · A / L, siendo A el área de la sección.</p>
<h2>Ejemplo</h2>
<p>500 espiras en 25 cm con 2 A: n = 2.000 espiras/m y B = 4π·10<sup>−7</sup> · 2.000 · 2 ≈ <strong>5,03 mT</strong> (50 gauss), unas 100 veces el campo magnético de la Tierra. Con 2 cm de diámetro, la inductancia es de unos 0,39 mH.</p>
<h2>Limitaciones</h2>
<p>La fórmula es exacta para un solenoide mucho más largo que ancho; en bobinas cortas el campo en el centro es menor y en los extremos baja a la mitad. Con núcleo de hierro, el material se satura (por encima de 1,5-2 T) y el campo deja de crecer con la corriente.</p>
""",
        "faq": [
            ("¿Cómo hago un electroimán más fuerte?", "Más espiras, más corriente o un núcleo de hierro. El núcleo multiplica el campo cientos o miles de veces hasta que se satura."),
            ("¿Qué es un tesla?", "La unidad del campo magnético. Un imán de nevera tiene unos 5 mT y una resonancia magnética, de 1,5 a 3 T. 1 T son 10.000 gauss."),
            ("¿Importa el grosor del hilo?", "No para el campo, que depende de los amperios-vuelta. Pero un hilo fino tiene más resistencia y se calienta: limita la corriente que puedes pasar."),
        ],
        "relacionadas": ["ley-coulomb", "transformador-espiras", "potencia-electrica-energia", "carga-condensador-rc"],
    },
    {
        "slug": "rendimiento-carnot",
        "titulo": "Calculadora del rendimiento de Carnot",
        "titulo_seo": "Rendimiento de Carnot: eficiencia máxima de una máquina térmica, frigorífico y bomba de calor",
        "categoria": "ciencia",
        "descripcion": "Calcula el rendimiento máximo de una máquina térmica entre dos temperaturas (ciclo de Carnot) y el COP ideal de un frigorífico o una bomba de calor.",
        "palabras": ["rendimiento de carnot", "eficiencia carnot calculadora", "ciclo de carnot", "rendimiento maquina termica", "cop carnot bomba de calor", "eficiencia maxima motor termico"],
        "intro": "Pon la temperatura del foco caliente y la del foco frío en grados Celsius. Si quieres saber el trabajo máximo, pon también el calor que absorbe la máquina del foco caliente.",
        "campos": [
            {"id": "tc", "etiqueta": "Temperatura del foco caliente", "valor": 500, "paso": "any", "unidad": "°C"},
            {"id": "tf", "etiqueta": "Temperatura del foco frío", "valor": 25, "paso": "any", "unidad": "°C"},
            {"id": "q", "etiqueta": "Calor absorbido del foco caliente (opcional)", "valor": 1000, "paso": "any", "min": 0, "unidad": "kJ"},
        ],
        "calculo": r"""
var th = v.tc + 273.15, tc = v.tf + 273.15;
if (isNaN(th) || isNaN(tc)) return "Pon las dos temperaturas.";
if (tc <= 0 || th <= 0) return "Las temperaturas no pueden estar por debajo del cero absoluto (−273,15 °C).";
if (th <= tc) return "El foco caliente tiene que estar a más temperatura que el frío.";
var e = 1 - tc / th;
var out = [["Rendimiento máximo (Carnot)", e * 100, "pct"], ["Foco caliente", th, "num"], ["Foco frío", tc, "num"]];
out[1][0] = "Foco caliente (K)"; out[2][0] = "Foco frío (K)";
if (v.q > 0) out.push(["Trabajo máximo (kJ)", e * v.q, "num"], ["Calor cedido al foco frío como mínimo (kJ)", v.q - e * v.q, "num"]);
out.push(["COP ideal de un frigorífico entre esos focos", tc / (th - tc), "num"], ["COP ideal de una bomba de calor entre esos focos", th / (th - tc), "num"]);
return out;
""",
        "explicacion": """
<h2>La fórmula</h2>
<p>Ninguna máquina que trabaje entre dos temperaturas puede convertir en trabajo más calor que una máquina ideal de Carnot. Su rendimiento solo depende de las temperaturas absolutas (en kelvin) de los dos focos:</p>
<code class="formula">η = 1 − T<sub>frío</sub> / T<sub>caliente</sub> &nbsp;·&nbsp; W<sub>máx</sub> = η · Q<sub>caliente</sub><br>COP frigorífico = T<sub>frío</sub> / (T<sub>caliente</sub> − T<sub>frío</sub>) &nbsp;·&nbsp; COP bomba de calor = T<sub>caliente</sub> / (T<sub>caliente</sub> − T<sub>frío</sub>)</code>
<p>Para pasar de grados Celsius a kelvin se suma 273,15.</p>
<h2>Ejemplo</h2>
<p>Entre 500 °C (773,15 K) y 25 °C (298,15 K): η = 1 − 298,15 / 773,15 = <strong>61,44 %</strong>. De 1.000 kJ de calor, como mucho se sacan 614,4 kJ de trabajo y al menos 385,6 kJ van al foco frío.</p>
<h2>Cómo interpretarlo</h2>
<p>Es un límite teórico: los motores reales se quedan bastante por debajo (un motor de coche ronda el 25-35 %, una central de ciclo combinado el 55-60 %). Para subir el rendimiento hay que aumentar la diferencia de temperatura. En frigoríficos y bombas de calor pasa lo contrario: cuanto más cerca están las dos temperaturas, más alto es el COP.</p>
""",
        "faq": [
            ("¿Por qué hay que usar kelvin?", "Porque la fórmula usa cocientes de temperaturas, y solo tienen sentido en una escala que empieza en el cero absoluto. Con grados Celsius saldría un resultado sin sentido."),
            ("¿Puede una máquina tener un rendimiento del 100 %?", "No. Haría falta un foco frío en el cero absoluto, que es inalcanzable. Es una consecuencia del segundo principio de la termodinámica."),
            ("¿Por qué una bomba de calor rinde menos cuando hace más frío fuera?", "Porque aumenta la diferencia entre la temperatura de fuera y la de la casa, y el COP ideal T<sub>caliente</sub> / (T<sub>caliente</sub> − T<sub>frío</sub>) baja."),
        ],
        "relacionadas": ["calor-especifico", "ley-gases-ideales", "trabajo-y-potencia-fisica", "ley-enfriamiento-newton"],
    },
    {
        "slug": "dilatacion-tiempo-relatividad",
        "titulo": "Calculadora de dilatación del tiempo (relatividad especial)",
        "titulo_seo": "Dilatación del tiempo y factor de Lorentz: cuánto pasa el tiempo a gran velocidad",
        "categoria": "ciencia",
        "descripcion": "Calcula el factor de Lorentz, la dilatación del tiempo y la contracción de la longitud de un objeto que se mueve a una fracción de la velocidad de la luz.",
        "palabras": ["dilatacion del tiempo calculadora", "factor de lorentz", "relatividad especial calculadora", "paradoja de los gemelos", "contraccion de la longitud", "tiempo a la velocidad de la luz"],
        "intro": "Pon la velocidad de la nave o la partícula, en porcentaje de la velocidad de la luz o en km/s, y el tiempo que mide un reloj que va con ella (su tiempo propio).",
        "campos": [
            {"id": "ud", "etiqueta": "¿Cómo das la velocidad?", "tipo": "opciones", "valor": "pc",
             "opciones": [("pc", "En % de la velocidad de la luz"), ("kms", "En km/s")]},
            {"id": "vel", "etiqueta": "Velocidad", "valor": 80, "paso": "any", "min": 0,
             "segun": {"ud": {"pc": "Velocidad (% de c)", "kms": "Velocidad (km/s)"}}},
            {"id": "t", "etiqueta": "Tiempo que pasa para el viajero", "valor": 10, "paso": "any", "min": 0, "unidad": "años"},
            {"id": "l", "etiqueta": "Longitud del objeto en reposo (opcional)", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var c = 299792.458, b = v.ud === "kms" ? v.vel / c : v.vel / 100;
if (!(b >= 0)) return "Pon la velocidad.";
if (b >= 1) return "La velocidad tiene que ser menor que la de la luz (299.792,458 km/s).";
var g = 1 / Math.sqrt(1 - b * b);
var out = [["Factor de Lorentz (γ)", g, "num"]];
if (v.t > 0) out.push(["Tiempo que pasa para quien se queda (años)", v.t * g, "num"], ["Diferencia entre los dos relojes (años)", v.t * (g - 1), "num"]);
out.push(["Velocidad", b * c, "num"]); out[out.length - 1][0] = "Velocidad (km/s)";
if (v.l > 0) out.push(["Longitud medida desde fuera (m)", v.l / g, "num"]);
out.push(["Energía cinética en múltiplos de la energía en reposo (mc²)", g - 1, "num"]);
return out;
""",
        "explicacion": """
<h2>La fórmula</h2>
<p>Según la relatividad especial de Einstein, un reloj que se mueve respecto a ti va más despacio. La relación la da el factor de Lorentz, que depende de la velocidad <em>v</em> comparada con la de la luz <em>c</em> = 299.792,458 km/s:</p>
<code class="formula">γ = 1 / √(1 − v²/c²)<br>tiempo para el observador = γ · tiempo propio &nbsp;·&nbsp; longitud medida = longitud en reposo / γ</code>
<h2>Ejemplo</h2>
<p>Una nave viaja al 80 % de la velocidad de la luz: γ = 1 / √(1 − 0,64) = <strong>1,667</strong>. Si para sus tripulantes pasan 10 años, en la Tierra pasan 16,67 años: al volver son 6,67 años más jóvenes que sus gemelos (la «paradoja de los gemelos»). Una nave de 100 m se ve desde fuera de 60 m.</p>
<h2>Cómo interpretarlo</h2>
<p>A velocidades cotidianas el efecto es minúsculo: a 1.000 km/h, γ − 1 es del orden de 10<sup>−13</sup>. Aun así es real y se mide: los satélites GPS corrigen sus relojes por la relatividad especial y la general, y los muones de los rayos cósmicos llegan al suelo porque su tiempo pasa más despacio.</p>
""",
        "faq": [
            ("¿Qué es el tiempo propio?", "El que mide un reloj que viaja con el objeto. Es siempre el más corto: cualquier otro observador que vea moverse ese reloj medirá más tiempo entre los mismos dos sucesos."),
            ("¿Se puede llegar a la velocidad de la luz?", "No para un objeto con masa: γ crece sin límite al acercarse a c, y con él la energía necesaria para seguir acelerando."),
            ("¿Esto incluye la gravedad?", "No. La gravedad también dilata el tiempo (relatividad general), pero esta calculadora solo tiene en cuenta el efecto de la velocidad."),
        ],
        "relacionadas": ["energia-foton", "velocidad-orbital-escape", "movimiento-rectilineo-uniforme", "frecuencia-longitud-onda"],
    },
    {
        "slug": "tercera-ley-kepler",
        "titulo": "Calculadora de la tercera ley de Kepler",
        "titulo_seo": "Tercera ley de Kepler: periodo orbital según el semieje mayor, y al revés",
        "categoria": "ciencia",
        "descripcion": "Calcula el periodo de una órbita según su semieje mayor, o el semieje según el periodo, alrededor del Sol, la Tierra, la Luna, Júpiter u otra masa.",
        "palabras": ["tercera ley de kepler", "periodo orbital calculadora", "kepler calculadora", "semieje mayor orbita", "orbita geoestacionaria altura", "t2 a3"],
        "intro": "Elige el cuerpo central y qué quieres calcular. La distancia es el semieje mayor de la órbita, medido desde el centro del cuerpo central (para una órbita circular, el radio de la órbita).",
        "campos": [
            {"id": "cuerpo", "etiqueta": "Cuerpo central", "tipo": "opciones", "valor": "sol",
             "opciones": [("sol", "Sol"), ("tierra", "Tierra"), ("luna", "Luna"), ("marte", "Marte"), ("jupiter", "Júpiter"), ("otro", "Otra masa")]},
            {"id": "masa", "etiqueta": "Masa del cuerpo central", "valor": 1e24, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"cuerpo": {"sol": None, "tierra": None, "luna": None, "marte": None, "jupiter": None, "otro": "Masa del cuerpo central"}}},
            {"id": "modo", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "t",
             "opciones": [("t", "El periodo, sabiendo la distancia"), ("a", "La distancia, sabiendo el periodo")]},
            {"id": "ud", "etiqueta": "Unidad de distancia", "tipo": "opciones", "valor": "ua",
             "opciones": [("ua", "Unidades astronómicas (UA)"), ("km", "Kilómetros")]},
            {"id": "a", "etiqueta": "Semieje mayor", "valor": 1, "paso": "any", "min": 0,
             "segun": {"modo": {"t": "Semieje mayor (en la unidad elegida)", "a": None}}},
            {"id": "t", "etiqueta": "Periodo", "valor": 365.25, "paso": "any", "min": 0, "unidad": "días",
             "segun": {"modo": {"t": None, "a": "Periodo (días)"}}},
        ],
        "calculo": r"""
var GM = {sol: 1.32712440018e20, tierra: 3.986004418e14, luna: 4.9028e12, marte: 4.282837e13, jupiter: 1.26686534e17};
var mu = v.cuerpo === "otro" ? 6.6743e-11 * v.masa : GM[v.cuerpo];
if (!(mu > 0)) return "Pon la masa del cuerpo central.";
var UA = 1.495978707e11, f = v.ud === "ua" ? UA : 1000, a, T;
if (v.modo === "a") {
  if (!(v.t > 0)) return "Pon el periodo en días.";
  T = v.t * 86400; a = Math.cbrt(mu * T * T / (4 * Math.PI * Math.PI));
} else {
  if (!(v.a > 0)) return "Pon el semieje mayor.";
  a = v.a * f; T = 2 * Math.PI * Math.sqrt(a * a * a / mu);
}
var out = [];
if (v.modo === "a") { out.push(["Semieje mayor (km)", a / 1000, "num"]); if (a / UA >= 0.01) out.push(["Semieje mayor (UA)", a / UA, "num"]); }
else out.push(["Periodo (días)", T / 86400, "num"], ["Periodo (años)", T / 31557600, "num"], ["Periodo (horas)", T / 3600, "num"]);
out.push(["Velocidad orbital media, si es circular (km/s)", Math.sqrt(mu / a) / 1000, "num"]);
var R = {tierra: 6378.137, luna: 1737.4, marte: 3396.2, jupiter: 71492}[v.cuerpo];
if (R) out.push(["Altura sobre la superficie (ecuador), si es circular (km)", a / 1000 - R, "num"]);
return out;
""",
        "explicacion": """
<h2>La ley</h2>
<p>Kepler descubrió que el cuadrado del periodo de un planeta es proporcional al cubo del semieje mayor de su órbita. Newton le dio la forma exacta con la ley de la gravitación:</p>
<code class="formula">T² = 4π² · a³ / (G · M) &nbsp;→&nbsp; T = 2π · √(a³ / GM) &nbsp;·&nbsp; a = ∛(GM · T² / 4π²)</code>
<p>Se usan los parámetros gravitatorios GM de la IAU y la NASA: Sol 1,32712·10<sup>20</sup>, Tierra 3,98600·10<sup>14</sup>, Luna 4,9028·10<sup>12</sup>, Marte 4,2828·10<sup>13</sup> y Júpiter 1,26687·10<sup>17</sup> m³/s². Para otra masa se usa G = 6,6743·10<sup>−11</sup> N·m²/kg². Se supone que lo que orbita tiene una masa despreciable frente al cuerpo central.</p>
<h2>Ejemplos</h2>
<p>A 1 UA del Sol, el periodo es de <strong>365,25 días</strong>: el año terrestre. Marte, a 1,524 UA, tarda 1,88 años. Alrededor de la Tierra, un periodo de 0,99727 días (un día sidéreo) da un semieje de unos 42.164 km: la órbita geoestacionaria, a 35.786 km sobre el ecuador.</p>
<h2>Cómo interpretarlo</h2>
<p>El periodo no depende de la forma de la órbita, solo de su semieje mayor: una órbita muy elíptica y una circular con el mismo semieje tardan lo mismo. La velocidad y la altura que se muestran solo valen para órbitas circulares.</p>
""",
        "faq": [
            ("¿Qué es el semieje mayor?", "La mitad del eje más largo de la elipse de la órbita, que es la media entre la distancia más cercana y la más lejana al cuerpo central. En una órbita circular es el radio."),
            ("¿Por qué la altura no coincide con la distancia?", "Porque la ley usa la distancia al centro del planeta. Para tener la altura sobre la superficie hay que restar su radio."),
            ("¿Sirve para satélites de otros planetas?", "Sí: elige el planeta o pon su masa en «Otra masa». Por ejemplo, la Luna de la Tierra a 384.400 km tarda unos 27,4 días (la masa de la Luna, no despreciable, lo acorta un poco: el valor real es 27,3)."),
        ],
        "relacionadas": ["velocidad-orbital-escape", "fuerza-gravitatoria", "fuerza-centripeta", "periodo-pendulo"],
    },
    {
        "slug": "resistencia-cable-resistividad",
        "titulo": "Calculadora de la resistencia de un cable según su resistividad",
        "titulo_seo": "Resistencia de un hilo o cable: R = ρ·L/S según el material, la sección y la temperatura",
        "categoria": "ciencia",
        "descripcion": "Calcula la resistencia eléctrica de un hilo o cable de cobre, aluminio u otro metal según su longitud, su sección y la temperatura, y la caída de tensión.",
        "palabras": ["resistencia de un cable", "resistividad calculadora", "r = rho l / s", "resistencia hilo cobre", "resistencia electrica conductor", "resistividad del cobre", "resistencia y temperatura"],
        "intro": "Elige el material, pon la longitud del hilo y su sección en milímetros cuadrados (o su diámetro), y la temperatura. Si pones la corriente, también verás la caída de tensión y la potencia que se pierde en calor.",
        "campos": [
            {"id": "mat", "etiqueta": "Material", "tipo": "opciones", "valor": "cu",
             "opciones": [("cu", "Cobre"), ("al", "Aluminio"), ("ag", "Plata"), ("au", "Oro"), ("fe", "Hierro"), ("w", "Wolframio"), ("ni", "Nicrom (resistencias de calefacción)"), ("cn", "Constantán")]},
            {"id": "l", "etiqueta": "Longitud del hilo", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "sm", "etiqueta": "¿Cómo das el grosor?", "tipo": "opciones", "valor": "s",
             "opciones": [("s", "Sección en mm²"), ("d", "Diámetro en mm")]},
            {"id": "s", "etiqueta": "Sección", "valor": 1.5, "paso": "any", "min": 0,
             "segun": {"sm": {"s": "Sección (mm²)", "d": "Diámetro (mm)"}}},
            {"id": "temp", "etiqueta": "Temperatura del hilo", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "i", "etiqueta": "Corriente (opcional)", "valor": 10, "paso": "any", "min": 0, "unidad": "A"},
        ],
        "calculo": r"""
var M = {cu: [1.68e-8, 0.00393], al: [2.65e-8, 0.00403], ag: [1.59e-8, 0.0038], au: [2.44e-8, 0.0034], fe: [9.71e-8, 0.00651], w: [5.6e-8, 0.0045], ni: [1.10e-6, 0.0004], cn: [4.9e-7, 0.00001]}[v.mat];
if (!(v.l > 0)) return "Pon la longitud del hilo.";
if (!(v.s > 0)) return "Pon la sección o el diámetro.";
var S = v.sm === "d" ? Math.PI * v.s * v.s / 4 : v.s;
var t = isNaN(v.temp) ? 20 : v.temp, rho = M[0] * (1 + M[1] * (t - 20));
if (!(rho > 0)) return "La temperatura es demasiado baja para esta aproximación.";
var R = rho * v.l / (S * 1e-6);
var out = [["Resistencia", R, "num"], ["Resistividad a esa temperatura (nΩ·m)", rho * 1e9, "num"], ["Sección (mm²)", S, "num"], ["Resistencia por kilómetro (Ω/km)", R / v.l * 1000, "num"]];
out[0][0] = "Resistencia (Ω)";
if (v.i > 0) out.push(["Caída de tensión en el hilo (V)", R * v.i, "num"], ["Potencia perdida en calor (W)", R * v.i * v.i, "num"]);
return out;
""",
        "explicacion": """
<h2>La fórmula</h2>
<p>La resistencia de un conductor crece con su longitud y baja con su sección. La constante que depende del material es la resistividad ρ:</p>
<code class="formula">R = ρ · L / S &nbsp;·&nbsp; ρ(T) = ρ<sub>20</sub> · (1 + α · (T − 20 °C))</code>
<p>Se usan valores de referencia a 20 °C (ρ en Ω·m y coeficiente α en 1/°C): cobre 1,68·10<sup>−8</sup> y 0,00393; aluminio 2,65·10<sup>−8</sup> y 0,00403; plata 1,59·10<sup>−8</sup>; oro 2,44·10<sup>−8</sup>; hierro 9,71·10<sup>−8</sup>; wolframio 5,6·10<sup>−8</sup>; nicrom 1,10·10<sup>−6</sup> y constantán 4,9·10<sup>−7</sup>. Con corriente, la caída de tensión es V = R · I y el calor P = R · I².</p>
<h2>Ejemplo</h2>
<p>Un hilo de cobre de 100 m y 1,5 mm² a 20 °C: R = 1,68·10<sup>−8</sup> · 100 / 1,5·10<sup>−6</sup> = <strong>1,12 Ω</strong>. Con 10 A caen 11,2 V y se pierden 112 W en calor. En una instalación, la corriente va y vuelve: un circuito a 50 m tiene 100 m de hilo.</p>
<h2>Cómo interpretarlo</h2>
<p>Los metales conducen peor cuando se calientan: un cable de cobre a 70 °C tiene un 20 % más de resistencia que a 20 °C. Esta calculadora sirve para entender y estimar; para dimensionar una instalación eléctrica en una vivienda hay que seguir el Reglamento Electrotécnico de Baja Tensión y sus tablas.</p>
""",
        "faq": [
            ("¿Por qué los cables de aluminio son más gruesos?", "Porque el aluminio tiene un 60 % más de resistividad que el cobre: para la misma resistencia necesita más sección. A cambio pesa y cuesta mucho menos."),
            ("¿Cómo paso del diámetro a la sección?", "S = π · d² / 4. Un hilo de 1,38 mm de diámetro tiene 1,5 mm² de sección. Elige «Diámetro en mm» y la calculadora lo hace por ti."),
            ("¿Para qué sirve el constantán?", "Su resistividad casi no cambia con la temperatura, por eso se usa en resistencias de precisión y galgas extensométricas. El nicrom, en cambio, se usa para calentar: aguanta temperaturas muy altas."),
        ],
        "relacionadas": ["ley-de-ohm", "resistencias-serie-paralelo", "potencia-electrica-energia", "divisor-de-tension"],
    },
    {
        "slug": "electrolisis-faraday",
        "titulo": "Calculadora de electrólisis: leyes de Faraday",
        "titulo_seo": "Leyes de Faraday: masa depositada en una electrólisis o un baño galvánico",
        "categoria": "ciencia",
        "descripcion": "Calcula la masa de metal depositada en una electrólisis o un baño galvánico según la corriente y el tiempo (leyes de Faraday), y el espesor de la capa.",
        "palabras": ["leyes de faraday electrolisis", "masa depositada electrolisis", "calculadora electrolisis", "galvanoplastia calculo", "cobreado espesor", "constante de faraday", "electrodeposicion"],
        "intro": "Elige el metal que se deposita, pon la corriente y el tiempo. Si pones la superficie de la pieza, verás también el espesor de la capa. La eficiencia es la parte de la corriente que realmente deposita metal.",
        "campos": [
            {"id": "met", "etiqueta": "Metal que se deposita", "tipo": "opciones", "valor": "cu",
             "opciones": [("cu", "Cobre (Cu²⁺)"), ("ag", "Plata (Ag⁺)"), ("ni", "Níquel (Ni²⁺)"), ("zn", "Cinc (Zn²⁺)"), ("au", "Oro (Au³⁺)"), ("cr", "Cromo (Cr³⁺)"), ("sn", "Estaño (Sn²⁺)")]},
            {"id": "i", "etiqueta": "Corriente", "valor": 2, "paso": "any", "min": 0, "unidad": "A"},
            {"id": "t", "etiqueta": "Tiempo", "valor": 60, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "ef", "etiqueta": "Eficiencia de la corriente", "valor": 100, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "area", "etiqueta": "Superficie de la pieza (opcional)", "valor": 100, "paso": "any", "min": 0, "unidad": "cm²"},
        ],
        "calculo": r"""
var D = {cu: [63.546, 2, 8.96], ag: [107.868, 1, 10.49], ni: [58.693, 2, 8.908], zn: [65.38, 2, 7.14], au: [196.967, 3, 19.3], cr: [51.996, 3, 7.19], sn: [118.71, 2, 7.27]}[v.met];
if (!(v.i > 0) || !(v.t > 0)) return "Pon la corriente y el tiempo.";
var ef = v.ef > 0 ? v.ef / 100 : 1, F = 96485.33212;
var Q = v.i * v.t * 60, ne = Q * ef / F, mol = ne / D[1], m = mol * D[0];
var out = [["Masa depositada (g)", m, "num"], ["Carga que circula (C)", Q, "num"], ["Electrones útiles (mmol)", ne * 1000, "num"], ["Metal depositado (mmol)", mol * 1000, "num"],
           ["Equivalente electroquímico (g por amperio-hora)", D[0] / D[1] / F * 3600, "num"]];
if (v.area > 0) out.push(["Espesor de la capa (µm)", m / (D[2] * v.area) * 1e4, "num"]);
return out;
""",
        "explicacion": """
<h2>Las leyes de Faraday</h2>
<p>La cantidad de sustancia que se deposita en un electrodo es proporcional a la carga eléctrica que pasa. Cada ion necesita tantos electrones como su carga (z):</p>
<code class="formula">Q = I · t &nbsp;·&nbsp; m = (Q · eficiencia / F) · (M / z)<br>espesor = m / (densidad · superficie)</code>
<p>F = 96.485,33 C/mol es la constante de Faraday (la carga de un mol de electrones), M la masa molar del metal y z la carga del ion. Densidades usadas (g/cm³): cobre 8,96, plata 10,49, níquel 8,91, cinc 7,14, oro 19,3, cromo 7,19 y estaño 7,27.</p>
<h2>Ejemplo</h2>
<p>Un baño de sulfato de cobre con 2 A durante 1 hora: Q = 7.200 C, que son 74,6 mmol de electrones y 37,3 mmol de cobre. Se depositan <strong>2,37 g de cobre</strong>. Repartidos en una pieza de 100 cm², la capa mide unas 26,5 µm.</p>
<h2>Cómo interpretarlo</h2>
<p>En la práctica parte de la corriente se va en otras reacciones (sobre todo en desprender hidrógeno), así que la masa real es menor: el cromado duro, por ejemplo, tiene eficiencias del 10-25 %. El espesor es una media: la capa crece más en bordes y esquinas que en los huecos.</p>
""",
        "faq": [
            ("¿Qué es la eficiencia de la corriente?", "La parte de la carga que realmente deposita el metal. En baños de cobre ácido o de níquel suele ser del 95-100 %; en cromo, mucho menos."),
            ("¿Cuánto tarda en hacerse una capa de cierto grosor?", "Prueba con distintos tiempos hasta llegar al espesor que buscas; el espesor es proporcional al tiempo y a la corriente."),
            ("¿Por qué se deposita menos oro que plata con la misma corriente?", "Porque cada ion de oro (Au³⁺) necesita tres electrones y el de plata (Ag⁺) solo uno. Aunque el átomo de oro pesa casi el doble, por cada amperio-hora se depositan unos 2,45 g de oro y 4,02 g de plata."),
        ],
        "relacionadas": ["masa-molar", "molaridad-disolucion", "potencia-electrica-energia", "ley-de-ohm"],
    },
    {
        "slug": "presion-osmotica",
        "titulo": "Calculadora de presión osmótica (ecuación de van 't Hoff)",
        "titulo_seo": "Presión osmótica: calculadora con la ecuación de van 't Hoff π = i·M·R·T",
        "categoria": "ciencia",
        "descripcion": "Calcula la presión osmótica de una disolución con la ecuación de van 't Hoff (π = i·M·R·T) o la masa molar de un soluto a partir de la presión medida.",
        "palabras": ["presion osmotica", "ecuacion de van t hoff", "calcular presion osmotica", "factor de van t hoff", "osmosis", "propiedades coligativas", "masa molar presion osmotica"],
        "intro": "Elige qué quieres calcular. Para la presión osmótica pon la concentración, el factor de van 't Hoff y la temperatura. Si has medido la presión, la calculadora te da la masa molar del soluto.",
        "campos": [
            {"id": "que", "etiqueta": "¿Qué quieres calcular?", "tipo": "opciones", "valor": "pi",
             "opciones": [("pi", "La presión osmótica"), ("mm", "La masa molar del soluto")]},
            {"id": "m", "etiqueta": "Concentración (molaridad)", "valor": 0.1, "paso": "any", "min": 0, "unidad": "mol/L",
             "segun": {"que": {"mm": None}}},
            {"id": "i", "etiqueta": "Factor de van 't Hoff (i)", "valor": 1, "paso": "any", "min": 0,
             "segun": {"que": {"mm": None}}},
            {"id": "masa", "etiqueta": "Masa de soluto disuelta", "valor": 2, "paso": "any", "min": 0, "unidad": "g",
             "segun": {"que": {"pi": None}}},
            {"id": "vol", "etiqueta": "Volumen de la disolución", "valor": 0.1, "paso": "any", "min": 0, "unidad": "L",
             "segun": {"que": {"pi": None}}},
            {"id": "pmed", "etiqueta": "Presión osmótica medida", "valor": 5.2, "paso": "any", "min": 0, "unidad": "mmHg",
             "segun": {"que": {"pi": None}}},
            {"id": "t", "etiqueta": "Temperatura", "valor": 25, "paso": "any", "unidad": "°C"},
        ],
        "calculo": r"""
var R = 0.082057366, T = v.t + 273.15;
if (!(T > 0)) return "La temperatura no puede ser inferior a −273,15 °C.";
if (v.que === "mm") {
  if (!(v.masa > 0) || !(v.vol > 0) || !(v.pmed > 0)) return "Pon la masa, el volumen y la presión medida.";
  var piAtm = v.pmed / 760, n = piAtm * v.vol / (R * T);
  return [["Masa molar del soluto (g/mol)", v.masa / n, "num"], ["Moles de soluto (µmol)", n * 1e6, "num"], ["Molaridad (mmol/L)", n / v.vol * 1000, "num"], ["Presión en atmósferas", piAtm.toPrecision(4).replace(".", ",") + " atm", "texto"]];
}
if (!(v.m > 0) || !(v.i > 0)) return "Pon la concentración y el factor de van 't Hoff.";
var pi = v.i * v.m * R * T;
return [["Presión osmótica (atm)", pi, "num"], ["En bar", pi * 1.01325, "num"], ["En kPa", pi * 101.325, "num"], ["En mmHg", pi * 760, "num"], ["Osmolaridad (mOsm/L)", v.i * v.m * 1000, "num"], ["Temperatura absoluta (K)", T, "num"]];
""",
        "explicacion": """
<h2>La ecuación de van 't Hoff</h2>
<p>La presión osmótica es la presión que hay que aplicar a una disolución para que el agua pura no pase hacia ella a través de una membrana semipermeable. Para disoluciones diluidas se calcula como un gas ideal:</p>
<code class="formula">π = i · M · R · T</code>
<p>M es la molaridad (mol/L), T la temperatura en kelvin, R = 0,082057 L·atm/(mol·K) la constante de los gases e i el factor de van 't Hoff: el número de partículas que da cada unidad de soluto al disolverse. Vale 1 para la glucosa o la urea, unos 2 para el NaCl y unos 3 para el CaCl₂.</p>
<p>Al revés, si se mide la presión osmótica de una disolución con una masa conocida de soluto, la masa molar es M<sub>molar</sub> = m · R · T / (π · V). Es un método clásico para medir la masa molar de proteínas y polímeros, porque da presiones fáciles de medir aunque haya muy pocos moles.</p>
<h2>Ejemplo</h2>
<p>Una disolución 0,1 M de glucosa a 25 °C: π = 1 · 0,1 · 0,082057 · 298,15 = <strong>2,45 atm</strong>, unos 248 kPa. Es la presión que tendría que vencer una ósmosis inversa para separar el agua de esa disolución.</p>
<h2>Cómo interpretarlo</h2>
<p>La fórmula es exacta solo para disoluciones diluidas e ideales. En sales concentradas el factor i real es algo menor que el teórico, porque los iones se atraen entre sí. El agua de mar, por ejemplo, tiene una presión osmótica de unas 27 atm, que es el mínimo que necesitan las desaladoras.</p>
""",
        "faq": [
            ("¿Qué valor pongo como factor de van 't Hoff?", "El número de iones o partículas que da el soluto al disolverse: 1 para azúcares y urea, 2 para NaCl o KCl, 3 para CaCl₂ o Na₂SO₄. En disoluciones reales suele ser algo menor; para el NaCl del suero fisiológico se usa a menudo 1,86."),
            ("¿Qué diferencia hay entre osmolaridad y presión osmótica?", "La osmolaridad es la concentración total de partículas (i · M). La presión osmótica es la presión que esas partículas generan, y depende también de la temperatura."),
            ("¿Por qué se usa la presión osmótica para medir masas molares?", "Porque incluso unos pocos miligramos de una proteína dan una presión de varios milímetros de mercurio, mucho más fácil de medir que el descenso del punto de congelación."),
        ],
        "relacionadas": ["molaridad-disolucion", "ley-gases-ideales", "masa-molar"],
    },
    {
        "slug": "periodo-semidesintegracion-carbono14",
        "titulo": "Calculadora de datación por carbono 14",
        "titulo_seo": "Datación por carbono 14: calcula la edad de una muestra",
        "categoria": "ciencia",
        "descripcion": "Calcula la edad de un resto orgánico por el carbono 14 que le queda, en porcentaje o por su actividad, con la semivida de 5.730 años o la de Libby.",
        "palabras": ["carbono 14", "datacion por carbono 14", "calcular edad carbono 14", "semivida carbono 14", "periodo de semidesintegracion", "radiocarbono", "5730 años"],
        "intro": "Pon el porcentaje de carbono 14 que conserva la muestra respecto a un ser vivo actual, o la actividad medida por gramo de carbono. La calculadora te da los años transcurridos desde que el organismo murió.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué dato tienes?", "tipo": "opciones", "valor": "pct",
             "opciones": [("pct", "Porcentaje de carbono 14 que queda"), ("act", "Actividad medida de la muestra")]},
            {"id": "pct", "etiqueta": "Carbono 14 que queda", "valor": 25, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "segun": {"modo": {"act": None}}},
            {"id": "act", "etiqueta": "Actividad de la muestra", "valor": 6.8, "paso": "any", "min": 0, "unidad": "desintegraciones/min por g de C",
             "segun": {"modo": {"pct": None}}},
            {"id": "ref", "etiqueta": "Actividad de un ser vivo actual", "valor": 13.56, "paso": "any", "min": 0, "unidad": "desintegraciones/min por g de C",
             "segun": {"modo": {"pct": None}}},
            {"id": "sv", "etiqueta": "Semivida del carbono 14", "tipo": "opciones", "valor": "5730",
             "opciones": [("5730", "5.730 años (valor físico actual)"), ("5568", "5.568 años (Libby, edad convencional)")]},
        ],
        "calculo": r"""
var f = v.modo === "act" ? (v.ref > 0 ? v.act / v.ref : NaN) : v.pct / 100;
if (!(f > 0)) return "Pon un valor mayor que cero.";
if (f > 1) return "La muestra no puede tener más carbono 14 que un ser vivo actual.";
var T = Number(v.sv), edad = -T / Math.LN2 * Math.log(f);
var out = [["Edad de la muestra (años)", edad, "int"], ["Semividas transcurridas", edad / T, "num"], ["Carbono 14 que queda (%)", f * 100, "num"], ["Constante de desintegración (por cada 1.000 años)", Math.LN2 / T * 1000, "num"]];
if (edad > 50000) out.push(["Aviso", "Más de 50.000 años: queda tan poco carbono 14 que la datación ya no es fiable.", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo funciona la datación por radiocarbono</h2>
<p>Mientras un ser vivo respira o se alimenta, mantiene la misma proporción de carbono 14 que la atmósfera. Al morir deja de incorporarlo y el que tiene se desintegra poco a poco: cada 5.730 años queda la mitad. Midiendo cuánto queda se sabe cuánto tiempo ha pasado:</p>
<code class="formula">t = −(T½ / ln 2) · ln(N / N₀)</code>
<p>N/N₀ es la fracción de carbono 14 que queda (o la actividad de la muestra dividida entre la de un ser vivo actual) y T½ la semivida. La actividad de referencia del carbono moderno es de unas 13,56 desintegraciones por minuto y gramo de carbono (0,226 Bq/g); algunos libros usan 15,3.</p>
<h2>Ejemplo</h2>
<p>Un hueso conserva el 25 % del carbono 14 de un animal vivo. Han pasado dos semividas: t = −(5.730 / 0,6931) · ln 0,25 = <strong>11.460 años</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Los laboratorios publican la «edad convencional de radiocarbono» con la semivida antigua de Libby (5.568 años), contada hacia atrás desde 1950, y luego la calibran con curvas que corrigen los cambios de carbono 14 en la atmósfera a lo largo del tiempo. Esta calculadora da la edad sin calibrar: sirve para ejercicios y estimaciones, no sustituye a una calibración. Por encima de unos 50.000 años queda menos del 0,2 % y la técnica deja de ser útil.</p>
""",
        "faq": [
            ("¿Por qué hay dos semividas?", "Willard Libby usó 5.568 años cuando inventó el método. Luego se midió mejor y se fijó en 5.730 años, pero los laboratorios mantienen la de Libby para que las edades convencionales sean comparables entre sí. La diferencia es de un 3 %."),
            ("¿Se puede datar una roca o un fósil de dinosaurio con carbono 14?", "No. El carbono 14 solo sirve para restos orgánicos de menos de unos 50.000 años. Para rocas y fósiles muy antiguos se usan otros isótopos, como el potasio-argón o el uranio-plomo."),
            ("¿Qué es la calibración?", "La cantidad de carbono 14 en el aire no ha sido siempre igual. Las curvas de calibración, hechas con anillos de árboles y otros registros, convierten la edad de radiocarbono en años de calendario reales."),
        ],
        "relacionadas": ["desintegracion-radiactiva", "logaritmos", "energia-foton"],
    },
    {
        "slug": "ley-de-stokes-sedimentacion",
        "titulo": "Calculadora de la ley de Stokes: velocidad de sedimentación",
        "titulo_seo": "Ley de Stokes: velocidad de caída de una partícula en un fluido",
        "categoria": "ciencia",
        "descripcion": "Calcula la velocidad terminal de una partícula que cae en agua, aire u otro fluido con la ley de Stokes, el tiempo que tarda en bajar y su número de Reynolds.",
        "palabras": ["ley de stokes", "velocidad de sedimentacion", "velocidad terminal particula", "sedimentacion particulas agua", "viscosidad", "stokes calculadora", "decantacion"],
        "intro": "Pon el diámetro y la densidad de la partícula y elige el fluido. Si pones una altura, verás cuánto tarda en llegar al fondo. Sirve para granos de arena, gotas, polvo o lodos en un decantador.",
        "campos": [
            {"id": "d", "etiqueta": "Diámetro de la partícula", "valor": 50, "paso": "any", "min": 0, "unidad": "µm"},
            {"id": "rp", "etiqueta": "Densidad de la partícula", "valor": 2650, "paso": "any", "min": 0, "unidad": "kg/m³"},
            {"id": "fl", "etiqueta": "Fluido", "tipo": "opciones", "valor": "agua20",
             "opciones": [("agua20", "Agua a 20 °C"), ("agua10", "Agua a 10 °C"), ("agua40", "Agua a 40 °C"), ("aire", "Aire a 20 °C"), ("glic", "Glicerina a 20 °C"), ("otro", "Otro fluido")]},
            {"id": "rf", "etiqueta": "Densidad del fluido", "valor": 900, "paso": "any", "min": 0, "unidad": "kg/m³",
             "segun": {"fl": {"agua20": None, "agua10": None, "agua40": None, "aire": None, "glic": None}}},
            {"id": "mu", "etiqueta": "Viscosidad del fluido", "valor": 50, "paso": "any", "min": 0, "unidad": "mPa·s",
             "segun": {"fl": {"agua20": None, "agua10": None, "agua40": None, "aire": None, "glic": None}}},
            {"id": "h", "etiqueta": "Altura de caída (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var F = {agua20: [998.2, 1.002], agua10: [999.7, 1.307], agua40: [992.2, 0.653], aire: [1.204, 0.0181], glic: [1261, 1412], otro: [v.rf, v.mu]}[v.fl];
var rf = F[0], mu = F[1] / 1000, r = v.d / 2 * 1e-6, g = 9.80665;
if (!(r > 0) || !(mu > 0)) return "Pon el diámetro y la viscosidad.";
var vt = 2 / 9 * (v.rp - rf) * g * r * r / mu, va = Math.abs(vt);
var Re = rf * va * 2 * r / mu;
var out = [[vt >= 0 ? "Velocidad de caída (mm/s)" : "Velocidad de subida (mm/s)", va * 1000, "num"], ["Velocidad (m/h)", va * 3600, "num"], ["Número de Reynolds", Re < 0.01 ? Re.toExponential(2).replace(".", ",") : Re.toFixed(3).replace(".", ","), "texto"]];
if (v.h > 0 && va > 0) { var ts = v.h / va; out.push(["Tiempo para recorrer la altura", ts < 120 ? ts.toFixed(1).replace(".", ",") + " s" : ts < 7200 ? (ts / 60).toFixed(1).replace(".", ",") + " min" : (ts / 3600).toFixed(1).replace(".", ",") + " h", "texto"]); }
out.push(["Validez", Re < 1 ? "Correcta: flujo laminar (Re < 1)." : "Re ≥ 1: la ley de Stokes sobrestima la velocidad; el resultado real será menor.", "texto"]);
return out;
""",
        "explicacion": """
<h2>La ley de Stokes</h2>
<p>Una partícula pequeña que cae en un fluido acelera hasta que el rozamiento viscoso iguala a su peso menos el empuje. A partir de ahí cae a velocidad constante, la velocidad terminal:</p>
<code class="formula">v = 2/9 · (ρ<sub>p</sub> − ρ<sub>f</sub>) · g · r² / μ</code>
<p>ρ<sub>p</sub> y ρ<sub>f</sub> son las densidades de la partícula y del fluido, r el radio, g = 9,81 m/s² y μ la viscosidad dinámica. Si la partícula es menos densa que el fluido, sube en vez de bajar (como una gota de aceite en agua). Valores usados: agua a 20 °C 998 kg/m³ y 1,002 mPa·s; a 10 °C 1,307 mPa·s; a 40 °C 0,653 mPa·s; aire 1,204 kg/m³ y 0,0181 mPa·s; glicerina 1.261 kg/m³ y 1.412 mPa·s.</p>
<h2>Ejemplo</h2>
<p>Un grano de arena fina de cuarzo de 50 µm (2.650 kg/m³) en agua a 20 °C: v = 2/9 · 1.652 · 9,81 · (25·10<sup>−6</sup>)² / 0,001002 ≈ <strong>2,25 mm/s</strong>. Tarda unos 7,4 minutos en bajar un metro. Su número de Reynolds es 0,11, así que la fórmula es válida.</p>
<h2>Cómo interpretarlo</h2>
<p>La velocidad depende del cuadrado del tamaño: una partícula 10 veces más pequeña cae 100 veces más despacio. Por eso las arcillas tardan días en decantar y la arena segundos. La ley solo vale con flujo laminar (Reynolds menor que 1): para granos grandes o gotas de lluvia la velocidad real es menor que la calculada. El agua fría es más viscosa, así que en invierno los decantadores funcionan peor.</p>
""",
        "faq": [
            ("¿Qué es el número de Reynolds?", "Compara las fuerzas de inercia con las viscosas. Por debajo de 1 el fluido rodea la partícula de forma ordenada y la ley de Stokes es exacta; por encima aparecen remolinos y la fórmula se queda corta."),
            ("¿Qué viscosidad tienen otros fluidos?", "Aproximadamente, a 20 °C: aceite de oliva unos 80 mPa·s, leche unos 2 mPa·s, sangre 3-4 mPa·s, miel varios miles. Elige «Otro fluido» y ponla junto a su densidad."),
            ("¿Por qué el polvo fino flota en el aire tanto tiempo?", "Porque una partícula de 10 µm cae a unos 3 mm/s en aire, y cualquier corriente la vuelve a levantar. Las de 1 µm caen cien veces más despacio."),
        ],
        "relacionadas": ["empuje-arquimedes", "segunda-ley-newton", "densidad-masa-volumen"],
    },
    {
        "slug": "efecto-joule-calor",
        "titulo": "Calculadora del efecto Joule: calor que desprende una resistencia",
        "titulo_seo": "Efecto Joule: calor y potencia que disipa una resistencia (Q = I²·R·t)",
        "categoria": "ciencia",
        "descripcion": "Calcula el calor que desprende una resistencia por efecto Joule (Q = I²·R·t) en julios, calorías y Wh, y cuántos grados calentaría una cantidad de agua.",
        "palabras": ["efecto joule", "ley de joule", "calor resistencia", "q = i2 r t", "calor disipado resistencia", "julios a calorias", "energia calorifica electrica"],
        "intro": "Elige qué dos datos eléctricos conoces y pon el tiempo. Si añades una cantidad de agua, verás cuántos grados subiría su temperatura si todo el calor se quedara en ella.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué datos tienes?", "tipo": "opciones", "valor": "vr",
             "opciones": [("ir", "Corriente y resistencia"), ("vr", "Tensión y resistencia"), ("vi", "Tensión y corriente")]},
            {"id": "volt", "etiqueta": "Tensión", "valor": 230, "paso": "any", "min": 0, "unidad": "V",
             "segun": {"modo": {"ir": None}}},
            {"id": "amp", "etiqueta": "Corriente", "valor": 5, "paso": "any", "min": 0, "unidad": "A",
             "segun": {"modo": {"vr": None}}},
            {"id": "res", "etiqueta": "Resistencia", "valor": 26.5, "paso": "any", "min": 0, "unidad": "Ω",
             "segun": {"modo": {"vi": None}}},
            {"id": "t", "etiqueta": "Tiempo", "valor": 3, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "agua", "etiqueta": "Agua que se calienta (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "litros"},
        ],
        "calculo": r"""
var P;
if (v.modo === "ir") P = v.amp * v.amp * v.res;
else if (v.modo === "vr") { if (!(v.res > 0)) return "Pon una resistencia mayor que cero."; P = v.volt * v.volt / v.res; }
else P = v.volt * v.amp;
if (!(P > 0) || !(v.t > 0)) return "Pon valores mayores que cero.";
var Q = P * v.t * 60;
var out = [["Calor desprendido (kJ)", Q / 1000, "num"], ["Potencia disipada (W)", P, "num"], ["Calor en kilocalorías", Q / 4184, "num"], ["Energía en Wh", Q / 3600, "num"]];
if (v.modo === "vr") out.push(["Corriente (A)", v.volt / v.res, "num"]);
if (v.modo === "ir") out.push(["Tensión (V)", v.amp * v.res, "num"]);
if (v.modo === "vi" && v.amp > 0) out.push(["Resistencia (Ω)", v.volt / v.amp, "num"]);
if (v.agua > 0) out.push(["Subida de temperatura del agua (°C)", Q / (v.agua * 4186), "num"]);
return out;
""",
        "explicacion": """
<h2>La ley de Joule</h2>
<p>Cuando la corriente atraviesa un conductor, los electrones chocan con los átomos y la energía eléctrica se convierte en calor. La potencia que se disipa y el calor total son:</p>
<code class="formula">P = I² · R = V² / R = V · I &nbsp;·&nbsp; Q = P · t</code>
<p>Con P en vatios y t en segundos, Q sale en julios. 1 kcal son 4.184 J y 1 Wh son 3.600 J. Para el agua se usa un calor específico de 4.186 J/(kg·°C) y 1 kg por litro: ΔT = Q / (m · 4.186).</p>
<h2>Ejemplo</h2>
<p>Un hervidor de 26,5 Ω enchufado a 230 V disipa P = 230² / 26,5 ≈ 1.996 W. En 3 minutos desprende Q = 1.996 · 180 ≈ <strong>359 kJ</strong> (unas 86 kcal, 0,1 kWh). Si todo fuera a un litro de agua, la calentaría unos 85,8 °C.</p>
<h2>Cómo interpretarlo</h2>
<p>En estufas, hervidores, tostadoras y secadores el efecto Joule es lo que se busca. En cables y motores es una pérdida: por eso se transporta la electricidad a alta tensión, para que la corriente y las pérdidas I²·R sean pequeñas. En la práctica parte del calor se escapa al ambiente, así que el agua se calentará algo menos que lo calculado.</p>
""",
        "faq": [
            ("¿Por qué el calor depende del cuadrado de la corriente?", "Porque al doblar la corriente pasan el doble de electrones y cada uno pierde el doble de energía al atravesar la misma resistencia. Por eso un cable sobrecargado se calienta tanto."),
            ("¿Cómo sé la resistencia de un aparato?", "Con la potencia y la tensión de su etiqueta: R = V² / P. Un aparato de 2.000 W a 230 V tiene unos 26,5 Ω en funcionamiento."),
            ("¿Cuánto cuesta el calor de una resistencia?", "Multiplica la energía en kWh (Wh / 1.000) por el precio de tu tarifa. Una resistencia de 2.000 W durante una hora gasta 2 kWh."),
        ],
        "relacionadas": ["ley-de-ohm", "potencia-electrica-energia", "calor-especifico", "resistencia-cable-resistividad"],
    },
    {
        "slug": "ley-de-hess-entalpia",
        "titulo": "Calculadora de la ley de Hess: entalpía de reacción",
        "titulo_seo": "Entalpía de reacción con entalpías de formación (ley de Hess)",
        "categoria": "ciencia",
        "descripcion": "Calcula la entalpía de una reacción a partir de las entalpías de formación de reactivos y productos (ley de Hess) y si es exotérmica o endotérmica.",
        "palabras": ["ley de hess", "entalpia de reaccion", "entalpia de formacion", "calcular entalpia", "reaccion exotermica endotermica", "variacion de entalpia", "termoquimica"],
        "intro": "Pon el coeficiente estequiométrico y la entalpía estándar de formación de cada sustancia (los elementos puros como O₂ o H₂ valen 0). Deja a 0 los huecos que no uses. Viene con la combustión del metano: CH₄ + 2 O₂ → CO₂ + 2 H₂O(l).",
        "campos": [
            {"id": "a1", "etiqueta": "Reactivo 1: coeficiente", "valor": 1, "paso": "any", "min": 0},
            {"id": "h1", "etiqueta": "Reactivo 1: entalpía de formación", "valor": -74.8, "paso": "any", "unidad": "kJ/mol"},
            {"id": "a2", "etiqueta": "Reactivo 2: coeficiente", "valor": 2, "paso": "any", "min": 0},
            {"id": "h2", "etiqueta": "Reactivo 2: entalpía de formación", "valor": 0, "paso": "any", "unidad": "kJ/mol"},
            {"id": "a3", "etiqueta": "Reactivo 3: coeficiente", "valor": 0, "paso": "any", "min": 0},
            {"id": "h3", "etiqueta": "Reactivo 3: entalpía de formación", "valor": 0, "paso": "any", "unidad": "kJ/mol"},
            {"id": "b1", "etiqueta": "Producto 1: coeficiente", "valor": 1, "paso": "any", "min": 0},
            {"id": "k1", "etiqueta": "Producto 1: entalpía de formación", "valor": -393.5, "paso": "any", "unidad": "kJ/mol"},
            {"id": "b2", "etiqueta": "Producto 2: coeficiente", "valor": 2, "paso": "any", "min": 0},
            {"id": "k2", "etiqueta": "Producto 2: entalpía de formación", "valor": -285.8, "paso": "any", "unidad": "kJ/mol"},
            {"id": "b3", "etiqueta": "Producto 3: coeficiente", "valor": 0, "paso": "any", "min": 0},
            {"id": "k3", "etiqueta": "Producto 3: entalpía de formación", "valor": 0, "paso": "any", "unidad": "kJ/mol"},
            {"id": "n", "etiqueta": "Moles de reacción que ocurren (opcional)", "valor": 1, "paso": "any", "min": 0, "unidad": "mol"},
        ],
        "calculo": r"""
var R = v.a1 * v.h1 + v.a2 * v.h2 + v.a3 * v.h3, P = v.b1 * v.k1 + v.b2 * v.k2 + v.b3 * v.k3;
if (!(v.a1 + v.a2 + v.a3 > 0) || !(v.b1 + v.b2 + v.b3 > 0)) return "Pon al menos un reactivo y un producto con coeficiente mayor que cero.";
var dH = P - R;
var out = [["Entalpía de reacción ΔH° (kJ)", dH, "num"], ["Tipo de reacción", dH < 0 ? "Exotérmica: desprende calor" : dH > 0 ? "Endotérmica: absorbe calor" : "Sin intercambio neto de calor", "texto"],
           ["Suma de productos (kJ)", P, "num"], ["Suma de reactivos (kJ)", R, "num"]];
if (v.n > 0 && v.n !== 1) out.push(["Calor para " + String(v.n).replace(".", ",") + " mol de reacción (kJ)", dH * v.n, "num"]);
return out;
""",
        "explicacion": """
<h2>La ley de Hess</h2>
<p>La entalpía es una función de estado: el calor de una reacción no depende del camino, solo de dónde empieza y dónde acaba. Por eso se puede calcular «deshaciendo» los reactivos en sus elementos y «formando» los productos:</p>
<code class="formula">ΔH°<sub>reacción</sub> = Σ n · ΔH°<sub>f</sub>(productos) − Σ m · ΔH°<sub>f</sub>(reactivos)</code>
<p>n y m son los coeficientes de la ecuación ajustada y ΔH°<sub>f</sub> las entalpías estándar de formación (25 °C y 1 bar), que vienen en las tablas termodinámicas. Por definición, la de un elemento en su forma más estable (O₂, H₂, N₂, C grafito) es cero.</p>
<h2>Ejemplo</h2>
<p>Combustión del metano: CH₄ + 2 O₂ → CO₂ + 2 H₂O(l). Con ΔH°<sub>f</sub> de −74,8 (CH₄), 0 (O₂), −393,5 (CO₂) y −285,8 kJ/mol (H₂O líquida): ΔH° = (−393,5 + 2 · −285,8) − (−74,8) = <strong>−890,3 kJ</strong> por mol de metano. Es negativa: la reacción desprende calor.</p>
<h2>Cómo interpretarlo</h2>
<p>Un ΔH negativo significa que la reacción es exotérmica y uno positivo que es endotérmica. El resultado está en kJ por «mol de reacción», es decir, tal como está escrita la ecuación: si quemas 2 mol de metano, el calor es el doble. Fíjate en el estado de cada sustancia: el agua líquida (−285,8) y el vapor (−241,8) tienen entalpías distintas.</p>
""",
        "faq": [
            ("¿Dónde encuentro las entalpías de formación?", "En las tablas de los libros de química o en bases de datos como la del NIST. Algunas habituales en kJ/mol: CO₂ −393,5; H₂O líquida −285,8; H₂O gas −241,8; CO −110,5; NH₃ −45,9; CH₄ −74,8; C₂H₅OH líquido −277,7."),
            ("¿Qué pasa si una reacción tiene más de tres reactivos o productos?", "Puedes sumar varias sustancias en un mismo hueco: pon coeficiente 1 y como entalpía la suma ya multiplicada de esas sustancias."),
            ("¿Que una reacción sea exotérmica significa que ocurre sola?", "No necesariamente. Que ocurra espontáneamente depende de la energía libre de Gibbs, que tiene en cuenta también la entropía. Y aunque sea espontánea puede necesitar una chispa para empezar."),
        ],
        "relacionadas": ["reactivo-limitante", "masa-molar", "calor-especifico"],
    },
    {
        "slug": "ley-de-poiseuille-caudal",
        "titulo": "Calculadora de la ley de Poiseuille: caudal por un tubo",
        "titulo_seo": "Ley de Poiseuille: caudal de un fluido viscoso por un tubo",
        "categoria": "ciencia",
        "descripcion": "Calcula el caudal de agua, sangre, aceite o aire por un tubo según su radio, su longitud, la diferencia de presión y la viscosidad (ley de Poiseuille).",
        "palabras": ["ley de poiseuille", "ecuacion de hagen poiseuille", "caudal tubo viscosidad", "flujo laminar", "caudal segun radio", "resistencia hidraulica", "viscosidad caudal"],
        "intro": "Elige el fluido, pon el radio interior y la longitud del tubo y la diferencia de presión entre sus extremos. La fórmula vale para flujo laminar: la calculadora te avisa si el número de Reynolds dice que el flujo será turbulento.",
        "campos": [
            {"id": "fl", "etiqueta": "Fluido", "tipo": "opciones", "valor": "agua20",
             "opciones": [("agua20", "Agua a 20 °C"), ("agua37", "Agua a 37 °C"), ("sangre", "Sangre (aprox.)"), ("oliva", "Aceite de oliva a 20 °C"), ("glicerina", "Glicerina a 20 °C"), ("aire", "Aire a 20 °C"), ("otro", "Otro fluido")]},
            {"id": "mu", "etiqueta": "Viscosidad dinámica", "valor": 1, "paso": "any", "min": 0, "unidad": "mPa·s",
             "segun": {"fl": {"agua20": None, "agua37": None, "sangre": None, "oliva": None, "glicerina": None, "aire": None, "otro": "Viscosidad dinámica"}}},
            {"id": "rho", "etiqueta": "Densidad", "valor": 1000, "paso": "any", "min": 0, "unidad": "kg/m³",
             "segun": {"fl": {"agua20": None, "agua37": None, "sangre": None, "oliva": None, "glicerina": None, "aire": None, "otro": "Densidad"}}},
            {"id": "r", "etiqueta": "Radio interior del tubo", "valor": 1, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "L", "etiqueta": "Longitud del tubo", "valor": 1, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "dp", "etiqueta": "Diferencia de presión entre los extremos", "valor": 5, "paso": "any", "min": 0, "unidad": "kPa"},
        ],
        "calculo": r"""
var tabla = {agua20: [1.002, 998], agua37: [0.692, 993], sangre: [3.5, 1060], oliva: [84, 915], glicerina: [1412, 1261], aire: [0.0181, 1.204]};
var mu, rho;
if (v.fl === "otro") { mu = v.mu; rho = v.rho; } else { mu = tabla[v.fl][0]; rho = tabla[v.fl][1]; }
if (!(mu > 0) || !(rho > 0)) return "Pon la viscosidad y la densidad del fluido.";
if (!(v.r > 0) || !(v.L > 0) || !(v.dp > 0)) return "Pon el radio, la longitud y la diferencia de presión mayores que cero.";
var m = mu / 1000, r = v.r / 1000, dp = v.dp * 1000;
var Q = Math.PI * Math.pow(r, 4) * dp / (8 * m * v.L);
var vel = Q / (Math.PI * r * r);
var Re = rho * vel * 2 * r / m;
var Rh = 8 * m * v.L / (Math.PI * Math.pow(r, 4));
return [["Caudal (mL/s)", Q * 1e6, "num"], ["Caudal (L/min)", Q * 60000, "num"], ["Velocidad media (m/s)", vel, "num"],
        ["Número de Reynolds", Re, "num"],
        ["Tipo de flujo", Re < 2000 ? "Laminar: la ley de Poiseuille es válida" : Re < 4000 ? "Transición: el caudal real será algo menor" : "Turbulento: la ley de Poiseuille no sirve, el caudal real será bastante menor", "texto"],
        ["Resistencia hidráulica (Pa·s/m³)", Rh, "num"]];
""",
        "explicacion": """
<h2>La ley de Hagen-Poiseuille</h2>
<p>Cuando un fluido viscoso avanza despacio por un tubo recto y circular, las capas se deslizan unas sobre otras (flujo laminar) y el caudal es:</p>
<code class="formula">Q = π · r⁴ · ΔP / (8 · μ · L)</code>
<p>r es el radio interior, ΔP la diferencia de presión entre los extremos, μ la viscosidad dinámica y L la longitud. La velocidad media es Q / (π r²) y el número de Reynolds Re = ρ · v · D / μ, con D el diámetro. Por debajo de unos 2.000 el flujo es laminar y la fórmula es buena; por encima aparece la turbulencia.</p>
<h2>Ejemplo</h2>
<p>Agua a 20 °C (μ = 1,002 mPa·s) por un tubo de 1 mm de radio y 1 m de largo con 5 kPa de diferencia: Q = π · (0,001)⁴ · 5.000 / (8 · 0,001002 · 1) ≈ 1,96·10⁻⁶ m³/s, es decir, <strong>1,96 mL/s</strong> (0,118 L/min). La velocidad media es 0,62 m/s y Re ≈ 1.240: flujo laminar.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo más llamativo es la cuarta potencia del radio: un tubo con el doble de radio deja pasar 16 veces más caudal con la misma presión. Por eso un pequeño estrechamiento de una arteria reduce tanto el flujo de sangre. Las viscosidades de la lista son valores típicos; la de la sangre varía con el hematocrito y, al no ser un fluido newtoniano, el resultado es solo orientativo.</p>
""",
        "faq": [
            ("¿Por qué el caudal depende del radio a la cuarta?", "Porque al ensanchar el tubo hay más sección por donde pasar y, además, el fluido del centro queda más lejos de las paredes que lo frenan, así que va más deprisa. Las dos cosas se multiplican."),
            ("¿Sirve para calcular el caudal de una tubería de casa?", "Solo si el flujo es laminar, y en las tuberías domésticas casi nunca lo es: el agua va rápida y el Reynolds pasa de 4.000. En ese caso hay que usar Darcy-Weisbach con un factor de fricción."),
            ("¿Qué es la viscosidad dinámica?", "La resistencia del fluido a deslizarse. Se mide en pascales por segundo (Pa·s); 1 mPa·s es la del agua a unos 20 °C. La miel ronda los 2.000-10.000 mPa·s."),
        ],
        "relacionadas": ["ley-de-stokes-sedimentacion", "presion-hidrostatica", "presion-fuerza-area"],
    },
    {
        "slug": "ley-de-boyle-mariotte",
        "titulo": "Calculadora de la ley de Boyle-Mariotte",
        "titulo_seo": "Ley de Boyle-Mariotte: presión y volumen de un gas a temperatura constante",
        "categoria": "ciencia",
        "descripcion": "Calcula la presión o el volumen final de un gas al comprimirlo o expandirlo a temperatura constante con la ley de Boyle-Mariotte (P₁·V₁ = P₂·V₂).",
        "palabras": ["ley de boyle", "ley de boyle mariotte", "p1 v1 p2 v2", "proceso isotermico", "presion y volumen gas", "calcular presion final", "calcular volumen final"],
        "intro": "Pon la presión y el volumen iniciales del gas y elige qué quieres calcular. Puedes usar cualquier unidad (atm, bar, kPa, litros, mL…): el resultado sale en la misma unidad que hayas puesto. La temperatura y la cantidad de gas no cambian.",
        "campos": [
            {"id": "busca", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "p2",
             "opciones": [("p2", "La presión final"), ("v2", "El volumen final")]},
            {"id": "p1", "etiqueta": "Presión inicial", "valor": 1, "paso": "any", "min": 0},
            {"id": "v1", "etiqueta": "Volumen inicial", "valor": 10, "paso": "any", "min": 0},
            {"id": "x2", "etiqueta": "Volumen final", "valor": 4, "paso": "any", "min": 0,
             "segun": {"busca": {"p2": "Volumen final", "v2": "Presión final"}}},
        ],
        "calculo": r"""
if (!(v.p1 > 0) || !(v.v1 > 0) || !(v.x2 > 0)) return "Pon valores mayores que cero.";
var k = v.p1 * v.v1;
if (v.busca === "p2") {
  var p2 = k / v.x2;
  return [["Presión final", p2, "num"], ["La presión se multiplica por", p2 / v.p1, "num"], ["Cambio de volumen", (v.x2 / v.v1 - 1) * 100, "pct"], ["Producto P·V (constante)", k, "num"]];
}
var v2 = k / v.x2;
return [["Volumen final", v2, "num"], ["El volumen se multiplica por", v2 / v.v1, "num"], ["Cambio de presión", (v.x2 / v.p1 - 1) * 100, "pct"], ["Producto P·V (constante)", k, "num"]];
""",
        "explicacion": """
<h2>La ley de Boyle-Mariotte</h2>
<p>Si un gas se comprime o se expande sin cambiar su temperatura ni su cantidad, la presión y el volumen son inversamente proporcionales: lo que crece uno, lo encoge el otro.</p>
<code class="formula">P₁ · V₁ = P₂ · V₂ &nbsp;→&nbsp; P₂ = P₁ · V₁ / V₂ &nbsp;·&nbsp; V₂ = P₁ · V₁ / P₂</code>
<p>Las presiones tienen que ser absolutas (no la que marca un manómetro, que es relativa a la atmósfera) y deben ir las dos en la misma unidad, igual que los volúmenes.</p>
<h2>Ejemplo</h2>
<p>Una jeringa con 10 L de aire a 1 atm se comprime hasta 4 L: P₂ = 1 · 10 / 4 = <strong>2,5 atm</strong>. El volumen ha bajado un 60 % y la presión se ha multiplicado por 2,5.</p>
<h2>Cómo interpretarlo</h2>
<p>La ley es exacta para un gas ideal y muy buena para el aire y otros gases a presiones moderadas. Si la compresión es rápida, el gas se calienta y la presión sube más de lo calculado; la ley de Boyle supone que da tiempo a que el gas recupere la temperatura del entorno.</p>
""",
        "faq": [
            ("¿Qué unidades tengo que usar?", "Las que quieras, siempre que las dos presiones vayan en la misma unidad y los dos volúmenes también. La fórmula es una proporción, así que las unidades se conservan."),
            ("¿Puedo usar la presión de un manómetro de neumáticos?", "No directamente: el manómetro marca la presión por encima de la atmosférica. Súmale 1,013 bar (o 1 atm) para tener la presión absoluta y réstalo al final."),
            ("¿Qué pasa si también cambia la temperatura?", "Entonces hay que usar la ley combinada de los gases, P₁V₁/T₁ = P₂V₂/T₂, con las temperaturas en kelvin, o la ley de los gases ideales."),
        ],
        "relacionadas": ["ley-gases-ideales", "presion-atmosferica-altitud", "presion-fuerza-area"],
    },
    {
        "slug": "ley-de-charles-gay-lussac",
        "titulo": "Calculadora de la ley de Charles y la ley de Gay-Lussac",
        "titulo_seo": "Ley de Charles y ley de Gay-Lussac: volumen o presión de un gas al cambiar la temperatura",
        "categoria": "ciencia",
        "descripcion": "Calcula el volumen final de un gas a presión constante (ley de Charles) o la presión final a volumen constante (ley de Gay-Lussac) al cambiar la temperatura.",
        "palabras": ["ley de charles", "ley de gay lussac", "v1/t1 = v2/t2", "p1/t1 = p2/t2", "volumen gas temperatura", "presion gas temperatura", "proceso isobarico isocorico"],
        "intro": "Elige la ley: Charles si el gas puede dilatarse a presión constante (un globo) o Gay-Lussac si está en un recipiente rígido (una bombona). Pon las temperaturas en grados Celsius; la calculadora las pasa a kelvin.",
        "campos": [
            {"id": "ley", "etiqueta": "Qué cambia con la temperatura", "tipo": "opciones", "valor": "charles",
             "opciones": [("charles", "El volumen, a presión constante (ley de Charles)"), ("gay", "La presión, a volumen constante (ley de Gay-Lussac)")]},
            {"id": "x1", "etiqueta": "Volumen inicial", "valor": 2, "paso": "any", "min": 0,
             "segun": {"ley": {"charles": "Volumen inicial", "gay": "Presión inicial (absoluta)"}}},
            {"id": "t1", "etiqueta": "Temperatura inicial", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "t2", "etiqueta": "Temperatura final", "valor": 80, "paso": "any", "unidad": "°C"},
        ],
        "calculo": r"""
var T1 = v.t1 + 273.15, T2 = v.t2 + 273.15;
if (!(T1 > 0) || !(T2 > 0)) return "Las temperaturas no pueden estar por debajo del cero absoluto (−273,15 °C).";
if (!(v.x1 > 0)) return "Pon un valor inicial mayor que cero.";
var x2 = v.x1 * T2 / T1, nom = v.ley === "charles" ? "Volumen" : "Presión";
return [[nom + " final", x2, "num"], ["Cambio", (x2 / v.x1 - 1) * 100, "pct"], ["Temperatura inicial (K)", T1, "num"], ["Temperatura final (K)", T2, "num"],
        [nom + " entre temperatura (constante)", v.x1 / T1, "num"]];
""",
        "explicacion": """
<h2>Las leyes de Charles y Gay-Lussac</h2>
<p>Con la cantidad de gas fija, el volumen (si la presión no cambia) y la presión (si el volumen no cambia) son proporcionales a la temperatura absoluta:</p>
<code class="formula">Charles: V₁ / T₁ = V₂ / T₂ &nbsp;·&nbsp; Gay-Lussac: P₁ / T₁ = P₂ / T₂ &nbsp;·&nbsp; T (K) = T (°C) + 273,15</code>
<p>Es imprescindible usar kelvin: con grados Celsius saldrían resultados absurdos, como un volumen negativo por debajo de 0 °C. La presión tiene que ser absoluta. El resultado sale en la misma unidad que el dato inicial.</p>
<h2>Ejemplo</h2>
<p>Un globo con 2 L de aire a 20 °C (293,15 K) se calienta a 80 °C (353,15 K): V₂ = 2 × 353,15 / 293,15 = <strong>2,41 L</strong>, un 20,5 % más. Si el mismo aire estuviera en un recipiente rígido a 1 bar, la presión subiría a 1,205 bar.</p>
<h2>Cómo interpretarlo</h2>
<p>Pasar de 20 °C a 80 °C parece cuadruplicar la temperatura, pero en kelvin solo sube un 20 %, y eso es lo que crecen el volumen o la presión. Por eso los aerosoles avisan de no exponerlos al calor: en un recipiente cerrado la presión sube con la temperatura. Si cambian a la vez presión, volumen y temperatura, usa la ley combinada o la de los gases ideales.</p>
""",
        "faq": [
            ("¿Por qué hay que usar kelvin?", "Porque las leyes de los gases parten del cero absoluto (−273,15 °C), donde el volumen o la presión de un gas ideal serían cero. Solo la escala kelvin empieza ahí."),
            ("¿Cuánto sube la presión de las ruedas con el calor?", "La presión absoluta sube con la temperatura en kelvin: de 15 °C a 45 °C, un 10 %. Un neumático a 2,2 bar de manómetro (3,2 absolutos) pasaría a unos 2,5 bar."),
            ("¿Qué diferencia hay entre las leyes de Charles, Gay-Lussac y Boyle?", "Charles relaciona volumen y temperatura a presión constante; Gay-Lussac, presión y temperatura a volumen constante; Boyle, presión y volumen a temperatura constante. Las tres juntas forman la ley combinada de los gases."),
        ],
        "relacionadas": ["ley-de-boyle-mariotte", "ley-gases-ideales", "dilatacion-termica"],
    },
    {
        "slug": "humedad-relativa-absoluta",
        "titulo": "Calculadora de humedad absoluta, punto de rocío y agua del aire",
        "titulo_seo": "Humedad relativa a absoluta: gramos de agua por m³ y punto de rocío",
        "categoria": "ciencia",
        "descripcion": "Convierte la humedad relativa en humedad absoluta (g/m³) según la temperatura, y calcula el punto de rocío y los litros de agua del aire de una habitación.",
        "palabras": ["humedad absoluta", "humedad relativa a absoluta", "gramos de agua por metro cubico", "punto de rocio calculadora", "agua en el aire habitacion", "presion de vapor", "formula magnus"],
        "intro": "Pon la temperatura y la humedad relativa del aire. Si quieres saber cuánta agua hay en una habitación, pon también su volumen.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "hr", "etiqueta": "Humedad relativa", "valor": 50, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "vol", "etiqueta": "Volumen de la habitación (opcional)", "valor": 30, "paso": "any", "min": 0, "unidad": "m³"},
        ],
        "calculo": r"""
if (!(v.hr > 0) || v.hr > 100) return "La humedad relativa tiene que estar entre 0 % y 100 %.";
if (!(v.t > -45) || v.t > 60) return "Pon una temperatura entre −45 y 60 °C, el rango en el que la fórmula es fiable.";
var es = 6.112 * Math.exp(17.62 * v.t / (243.12 + v.t)), e = es * v.hr / 100;
var ah = 216.7 * e / (273.15 + v.t), ahs = 216.7 * es / (273.15 + v.t);
var g = Math.log(v.hr / 100) + 17.62 * v.t / (243.12 + v.t), td = 243.12 * g / (17.62 - g);
var w = 622 * e / (1013.25 - e);
var out = [["Humedad absoluta (g/m³)", ah, "num"], ["Punto de rocío (°C)", td, "num"],
           ["Máximo de agua a esa temperatura, saturación (g/m³)", ahs, "num"], ["Presión de vapor (hPa)", e, "num"],
           ["Razón de mezcla (g de agua por kg de aire seco)", w, "num"]];
if (v.vol > 0) out.push(["Agua en el aire de la habitación (g)", ah * v.vol, "int"]);
return out;
""",
        "explicacion": """
<h2>Humedad relativa y absoluta</h2>
<p>La <strong>humedad relativa</strong> dice qué porcentaje del vapor máximo posible lleva el aire a esa temperatura. La <strong>humedad absoluta</strong> son los gramos de agua que hay de verdad en cada metro cúbico. Como el aire caliente admite mucho más vapor, la misma humedad relativa significa mucha más agua en verano que en invierno.</p>
<p>La presión de vapor de saturación se calcula con la fórmula de Magnus (coeficientes de Sonntag, recomendados por la Organización Meteorológica Mundial):</p>
<code class="formula">e<sub>s</sub> (hPa) = 6,112 × e<sup>17,62·T / (243,12 + T)</sup><br>Humedad absoluta (g/m³) = 216,7 × (HR/100 × e<sub>s</sub>) / (273,15 + T)</code>
<p>El punto de rocío es la temperatura a la que ese aire se saturaría y empezaría a condensar.</p>
<h2>Ejemplo</h2>
<p>A 20 °C, e<sub>s</sub> = 23,3 hPa. Con un 50 % de humedad relativa, e = 11,7 hPa y la humedad absoluta es 216,7 × 11,7 / 293,15 = <strong>8,6 g/m³</strong>. El punto de rocío es de unos 9,3 °C: una ventana más fría que eso se empaña. Una habitación de 30 m³ tiene unos 259 g de agua en el aire.</p>
<h2>Para qué sirve</h2>
<p>Ayuda a entender las condensaciones y el moho: si alguna pared o ventana está por debajo del punto de rocío, se moja. También explica por qué ventilar en invierno seca la casa: el aire frío de fuera, al calentarse, tiene una humedad relativa muy baja.</p>
""",
        "faq": [
            ("¿Qué humedad relativa es buena en casa?", "Entre el 40 % y el 60 % es lo más cómodo y reduce ácaros y moho. Por debajo del 30 % se resecan ojos y garganta."),
            ("¿Por qué se empañan los cristales?", "Porque su superficie está por debajo del punto de rocío del aire de la habitación, y el vapor condensa en ella."),
            ("¿Qué precisión tiene la fórmula de Magnus?", "Con estos coeficientes el error es menor del 0,1 % entre −45 y 60 °C sobre agua líquida, suficiente para cualquier uso práctico."),
        ],
        "relacionadas": ["presion-atmosferica-altitud", "ley-gases-ideales", "calor-latente", "ley-de-charles-gay-lussac"],
    },
    {
        "slug": "fem-inducida-faraday",
        "titulo": "Calculadora de fuerza electromotriz inducida (ley de Faraday)",
        "titulo_seo": "Ley de Faraday: fem inducida en una bobina, flujo magnético y corriente",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza electromotriz inducida en una bobina con la ley de Faraday según las espiras, el cambio del campo magnético, el área y el tiempo.",
        "palabras": ["ley de faraday", "fem inducida", "fuerza electromotriz inducida calculadora", "flujo magnetico", "induccion electromagnetica", "ley de lenz", "corriente inducida bobina"],
        "intro": "Pon el número de espiras, el área de cada una, el campo magnético al principio y al final, el ángulo con la normal y el tiempo del cambio. Con la resistencia, verás también la corriente.",
        "campos": [
            {"id": "n", "etiqueta": "Número de espiras", "valor": 100, "paso": 1, "min": 1},
            {"id": "a", "etiqueta": "Área de cada espira", "valor": 20, "paso": "any", "min": 0, "unidad": "cm²"},
            {"id": "b1", "etiqueta": "Campo magnético inicial", "valor": 0, "paso": "any", "unidad": "T"},
            {"id": "b2", "etiqueta": "Campo magnético final", "valor": 0.5, "paso": "any", "unidad": "T"},
            {"id": "ang", "etiqueta": "Ángulo entre el campo y la normal a la espira", "valor": 0, "paso": "any", "min": 0, "max": 90, "unidad": "°"},
            {"id": "dt", "etiqueta": "Tiempo del cambio", "valor": 0.1, "paso": "any", "min": 0, "unidad": "s"},
            {"id": "r", "etiqueta": "Resistencia del circuito (0 si no la sabes)", "valor": 10, "paso": "any", "min": 0, "unidad": "Ω"},
        ],
        "calculo": r"""
if (!(v.n >= 1) || !(v.a > 0)) return "Pon el número de espiras y el área de cada una.";
if (!(v.dt > 0)) return "Pon el tiempo que tarda en cambiar el campo.";
if (!(v.ang >= 0) || v.ang > 90) return "El ángulo tiene que estar entre 0 y 90 grados.";
var A = v.a / 10000, c = Math.cos(v.ang * Math.PI / 180);
var f1 = v.b1 * A * c, f2 = v.b2 * A * c, df = f2 - f1, fem = -v.n * df / v.dt;
var out = [["Fem inducida media (V)", fem, "num"], ["Valor absoluto de la fem (V)", Math.abs(fem), "num"],
           ["Variación del flujo por espira (Wb)", df, "num"], ["Flujo inicial (Wb)", f1, "num"], ["Flujo final (Wb)", f2, "num"]];
if (v.r > 0) { out.push(["Corriente inducida media (A)", Math.abs(fem) / v.r, "num"]); out.push(["Carga que circula (C)", v.n * Math.abs(df) / v.r, "num"]); }
out.push(["Sentido (ley de Lenz)", df === 0 ? "No hay cambio de flujo: no se induce corriente." : "La corriente inducida crea un campo que se opone a " + (Math.abs(f2) > Math.abs(f1) ? "que aumente" : "que disminuya") + " el flujo.", "texto"]);
return out;
""",
        "explicacion": """
<h2>La ley de Faraday</h2>
<p>Cuando cambia el flujo magnético que atraviesa una bobina, aparece en ella una fuerza electromotriz (fem). El flujo es el campo por el área y por el coseno del ángulo entre el campo y la normal a la espira:</p>
<code class="formula">Φ = B · A · cos θ<br>ε = −N · ΔΦ / Δt</code>
<p>El signo menos es la <strong>ley de Lenz</strong>: la corriente inducida va en el sentido que se opone al cambio que la produce. Si el circuito tiene una resistencia R, la corriente media es I = |ε| / R y la carga total que circula es Q = N · |ΔΦ| / R, que no depende de lo rápido que cambie el flujo.</p>
<h2>Ejemplo</h2>
<p>Una bobina de 100 espiras de 20 cm² (0,002 m²), perpendicular al campo, que pasa de 0 a 0,5 T en 0,1 s: ΔΦ = 0,5 × 0,002 = 0,001 Wb por espira. La fem es 100 × 0,001 / 0,1 = <strong>1 V</strong> (con signo negativo). Con 10 Ω circulan 0,1 A de media y una carga de 0,01 C.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado es la fem media durante el cambio. Si el campo varía de forma lineal, coincide con la instantánea; si no, la fem instantánea será mayor en unos momentos y menor en otros.</p>
""",
        "faq": [
            ("¿Qué es un weber?", "Es la unidad de flujo magnético en el Sistema Internacional: 1 Wb = 1 T · m²."),
            ("¿Por qué el ángulo se mide con la normal?", "Porque el flujo es máximo cuando el campo atraviesa la espira de frente, es decir, cuando va en la dirección perpendicular a su superficie (la normal): θ = 0°."),
            ("¿Cómo funciona un generador con esto?", "Al girar la bobina dentro de un imán, el ángulo cambia sin parar y con él el flujo, por lo que se induce una fem alterna. Así funcionan los alternadores y las dinamos."),
        ],
        "relacionadas": ["campo-magnetico-solenoide", "transformador-espiras", "ley-coulomb", "carga-condensador-rc"],
    },
{
        "slug": "oscilador-masa-muelle",
        "titulo": "Calculadora de oscilador masa-muelle (periodo y frecuencia)",
        "titulo_seo": "Oscilador masa-muelle: periodo, frecuencia, velocidad máxima y energía",
        "categoria": "ciencia",
        "descripcion": "Calcula el periodo, la frecuencia, la velocidad y la aceleración máximas y la energía de una masa que oscila colgada de un muelle (movimiento armónico simple).",
        "palabras": ["oscilador armonico", "periodo masa muelle", "frecuencia muelle", "movimiento armonico simple", "mas calculadora", "constante elastica periodo", "velocidad maxima mas"],
        "intro": "Pon la masa, la constante elástica del muelle y la amplitud de la oscilación (cuánto se separa la masa de su posición de equilibrio).",
        "campos": [
            {"id": "m", "etiqueta": "Masa", "valor": 0.5, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "k", "etiqueta": "Constante elástica del muelle", "valor": 50, "paso": "any", "min": 0, "unidad": "N/m"},
            {"id": "a", "etiqueta": "Amplitud", "valor": 5, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
if (!(v.m > 0)) return "Pon una masa mayor que cero.";
if (!(v.k > 0)) return "Pon la constante elástica del muelle (mayor que cero).";
if (!(v.a >= 0)) return "La amplitud no puede ser negativa.";
var w = Math.sqrt(v.k / v.m), T = 2 * Math.PI / w, A = v.a / 100;
return [["Periodo (s)", T, "num"], ["Frecuencia (Hz)", 1 / T, "num"], ["Frecuencia angular (rad/s)", w, "num"],
        ["Velocidad máxima (m/s)", A * w, "num"], ["Aceleración máxima (m/s²)", A * w * w, "num"],
        ["Energía de la oscilación (J)", 0.5 * v.k * A * A, "num"],
        ["Alargamiento en reposo si cuelga en vertical (cm)", v.m * 9.81 / v.k * 100, "num"]];
""",
        "explicacion": """
<h2>El movimiento armónico simple</h2>
<p>Una masa unida a un muelle ideal, sin rozamiento, oscila con un movimiento armónico simple. La fuerza del muelle es proporcional a la distancia al equilibrio (ley de Hooke, F = −k·x), y de ahí salen estas fórmulas:</p>
<code class="formula">ω = √(k / m) &nbsp;&nbsp; T = 2π · √(m / k) &nbsp;&nbsp; f = 1 / T<br>v<sub>máx</sub> = A · ω &nbsp;&nbsp; a<sub>máx</sub> = A · ω² &nbsp;&nbsp; E = ½ · k · A²</code>
<p>El periodo no depende de la amplitud: una oscilación grande y una pequeña tardan lo mismo. Tampoco depende de la gravedad; si el muelle cuelga en vertical, la gravedad solo cambia el punto de equilibrio, que baja m·g/k.</p>
<h2>Ejemplo</h2>
<p>Una masa de 0,5 kg en un muelle de 50 N/m: ω = √(50 / 0,5) = 10 rad/s, así que el periodo es 2π / 10 = <strong>0,63 s</strong> y la frecuencia 1,59 Hz. Con 5 cm de amplitud, la velocidad máxima es 0,05 × 10 = 0,5 m/s, la aceleración máxima 5 m/s² y la energía ½ × 50 × 0,05² = 0,0625 J. Colgada, el muelle se estira 0,5 × 9,81 / 50 = 9,8 cm antes de empezar a oscilar.</p>
<h2>Cómo interpretarlo</h2>
<p>La velocidad es máxima al pasar por el equilibrio y nula en los extremos; la aceleración, al revés. En un muelle real hay rozamiento y la amplitud se va reduciendo, pero el periodo apenas cambia. Si el muelle tiene una masa apreciable, se suele sumar un tercio de ella a la masa que cuelga.</p>
""",
        "faq": [
            ("¿Cómo mido la constante elástica de un muelle?", "Cuelga un peso conocido y mide cuánto se estira: k = m·g / alargamiento. Por ejemplo, 1 kg que estira el muelle 20 cm da k = 9,81 / 0,2 = 49 N/m."),
            ("¿Por qué el periodo no depende de la amplitud?", "Porque al separarlo más, la fuerza del muelle también es mayor en la misma proporción, y la masa recorre más camino a más velocidad: los dos efectos se compensan."),
            ("¿Qué pasa si pongo el doble de masa?", "El periodo se multiplica por √2, es decir, oscila un 41 % más despacio."),
        ],
        "relacionadas": ["ley-de-hooke", "periodo-pendulo", "ondas-estacionarias-cuerda", "segunda-ley-newton"],
    },
    {
        "slug": "circuito-lc-resonancia",
        "titulo": "Calculadora de frecuencia de resonancia de un circuito LC o RLC",
        "titulo_seo": "Frecuencia de resonancia LC y RLC: fórmula, factor de calidad y ancho de banda",
        "categoria": "ciencia",
        "descripcion": "Calcula la frecuencia de resonancia de un circuito LC a partir de la bobina y el condensador y, con la resistencia, el factor de calidad Q y el ancho de banda.",
        "palabras": ["frecuencia de resonancia", "circuito lc", "circuito rlc", "resonancia lc calculadora", "factor de calidad", "ancho de banda rlc", "frecuencia resonancia bobina condensador"],
        "intro": "Pon la inductancia de la bobina y la capacidad del condensador con sus unidades. Si añades la resistencia del circuito en serie, verás también el factor de calidad y el ancho de banda.",
        "campos": [
            {"id": "l", "etiqueta": "Inductancia de la bobina", "valor": 10, "paso": "any", "min": 0},
            {"id": "ul", "etiqueta": "Unidad de la inductancia", "tipo": "opciones", "valor": "mH",
             "opciones": [("H", "henrios (H)"), ("mH", "milihenrios (mH)"), ("uH", "microhenrios (µH)")]},
            {"id": "c", "etiqueta": "Capacidad del condensador", "valor": 100, "paso": "any", "min": 0},
            {"id": "uc", "etiqueta": "Unidad de la capacidad", "tipo": "opciones", "valor": "nF",
             "opciones": [("uF", "microfaradios (µF)"), ("nF", "nanofaradios (nF)"), ("pF", "picofaradios (pF)")]},
            {"id": "r", "etiqueta": "Resistencia en serie (0 si no la sabes)", "valor": 10, "paso": "any", "min": 0, "unidad": "Ω"},
        ],
        "calculo": r"""
var fl = {H: 1, mH: 1e-3, uH: 1e-6}[v.ul], fc = {uF: 1e-6, nF: 1e-9, pF: 1e-12}[v.uc];
if (!(v.l > 0) || !(v.c > 0)) return "Pon la inductancia y la capacidad (mayores que cero).";
var L = v.l * fl, C = v.c * fc, f0 = 1 / (2 * Math.PI * Math.sqrt(L * C)), w0 = 2 * Math.PI * f0;
var txt = f0 >= 1e6 ? (f0 / 1e6).toFixed(3).replace(".", ",") + " MHz" : f0 >= 1e3 ? (f0 / 1e3).toFixed(3).replace(".", ",") + " kHz" : f0.toFixed(2).replace(".", ",") + " Hz";
var out = [["Frecuencia de resonancia", txt, "texto"], ["Frecuencia de resonancia (Hz)", f0, "num"],
           ["Frecuencia angular (rad/s)", w0, "num"], ["Reactancia de la bobina y del condensador en resonancia (Ω)", w0 * L, "num"],
           ["Periodo de la oscilación (µs)", 1e6 / f0, "num"]];
if (v.r > 0) {
  var q = Math.sqrt(L / C) / v.r;
  out.push(["Factor de calidad Q (circuito en serie)", q, "num"]);
  out.push(["Ancho de banda a −3 dB (Hz)", f0 / q, "num"]);
}
return out;
""",
        "explicacion": """
<h2>La fórmula de la resonancia</h2>
<p>En un circuito con una bobina (L) y un condensador (C), la energía pasa de uno a otro una y otra vez. Esto ocurre a la frecuencia en la que la reactancia de la bobina (ωL) es igual a la del condensador (1/ωC):</p>
<code class="formula">f<sub>0</sub> = 1 / (2π · √(L · C))<br>Q = (1 / R) · √(L / C) &nbsp;&nbsp; Ancho de banda = f<sub>0</sub> / Q = R / (2π · L)</code>
<p>En un RLC en serie, a esa frecuencia la impedancia es mínima (solo queda R) y la corriente es máxima. El factor de calidad Q indica lo «afilada» que es la resonancia: cuanto más alto, más estrecho es el rango de frecuencias que deja pasar.</p>
<h2>Ejemplo</h2>
<p>Una bobina de 10 mH y un condensador de 100 nF: L·C = 0,01 × 1·10⁻⁷ = 1·10⁻⁹, su raíz es 3,16·10⁻⁵ y f<sub>0</sub> = 1 / (2π × 3,16·10⁻⁵) = <strong>5.033 Hz</strong>. Con 10 Ω en serie, √(L/C) = 316 Ω, Q = 31,6 y el ancho de banda es de unos 159 Hz.</p>
<h2>Para qué sirve</h2>
<p>Así se sintonizan las radios, se diseñan filtros y osciladores y se calculan las bobinas de los cargadores inalámbricos. En un RLC en paralelo la frecuencia de resonancia ideal es la misma, pero el factor Q se calcula de otra forma (Q = R·√(C/L)).</p>
""",
        "faq": [
            ("¿Qué pasa si duplico el condensador?", "La frecuencia de resonancia se divide por √2: baja aproximadamente un 29 %. Lo mismo ocurre si duplicas la bobina."),
            ("¿La resistencia cambia la frecuencia de resonancia?", "En un RLC en serie, no: la frecuencia en la que la corriente es máxima sigue siendo 1/(2π√LC). La resistencia solo ensancha el pico y reduce el factor Q."),
            ("¿Qué es el ancho de banda a −3 dB?", "Es el rango de frecuencias alrededor de la resonancia en el que la potencia es al menos la mitad de la máxima."),
        ],
        "relacionadas": ["carga-condensador-rc", "transformador-espiras", "campo-magnetico-solenoide", "fem-inducida-faraday"],
    },
    {
        "slug": "densidad-mezcla-liquidos",
        "titulo": "Calculadora de densidad de una mezcla de dos líquidos",
        "titulo_seo": "Densidad de una mezcla de líquidos: fórmula y cuánto añadir para una densidad",
        "categoria": "ciencia",
        "descripcion": "Calcula la densidad final de una mezcla de dos líquidos según sus volúmenes y densidades, y cuánto del segundo añadir para llegar a una densidad concreta.",
        "palabras": ["densidad de una mezcla", "densidad mezcla liquidos", "calcular densidad mezcla", "media ponderada densidad", "densidad final mezcla", "mezclar liquidos densidad"],
        "intro": "Pon el volumen y la densidad de cada líquido. Si quieres llegar a una densidad concreta, ponla también y verás cuánto del segundo líquido hace falta.",
        "campos": [
            {"id": "v1", "etiqueta": "Volumen del primer líquido", "valor": 3, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "d1", "etiqueta": "Densidad del primer líquido", "valor": 1, "paso": "any", "min": 0, "unidad": "kg/L (g/cm³)"},
            {"id": "v2", "etiqueta": "Volumen del segundo líquido", "valor": 1, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "d2", "etiqueta": "Densidad del segundo líquido", "valor": 1.26, "paso": "any", "min": 0, "unidad": "kg/L (g/cm³)"},
            {"id": "dt", "etiqueta": "Densidad que quieres conseguir (opcional)", "valor": 1.1, "paso": "any", "min": 0, "unidad": "kg/L (g/cm³)"},
        ],
        "calculo": r"""
if (!(v.v1 > 0) || !(v.d1 > 0)) return "Pon el volumen y la densidad del primer líquido.";
if (!(v.v2 >= 0) || !(v.d2 > 0)) return "Pon la densidad del segundo líquido (y su volumen, aunque sea 0).";
var m1 = v.v1 * v.d1, m2 = v.v2 * v.d2, vt = v.v1 + v.v2, d = (m1 + m2) / vt;
var out = [["Densidad de la mezcla (kg/L)", d, "num"], ["Densidad de la mezcla (kg/m³)", d * 1000, "num"],
           ["Masa total (kg)", m1 + m2, "num"], ["Volumen total (L)", vt, "num"],
           ["Porcentaje en masa del segundo líquido (%)", m2 / (m1 + m2) * 100, "num"],
           ["Porcentaje en volumen del segundo líquido (%)", v.v2 / vt * 100, "num"]];
if (v.dt > 0) {
  var lo = Math.min(v.d1, v.d2), hi = Math.max(v.d1, v.d2);
  if (v.d1 === v.d2) out.push(["Para la densidad objetivo", "Los dos líquidos tienen la misma densidad: la mezcla no cambia.", "texto"]);
  else if (v.dt < lo || v.dt > hi || v.dt === v.d2) out.push(["Para la densidad objetivo", "No se puede: tiene que estar entre las densidades de los dos líquidos (y distinta de la del segundo).", "texto"]);
  else {
    var x = v.v1 * (v.dt - v.d1) / (v.d2 - v.dt);
    out.push(["Segundo líquido necesario con " + String(v.v1).replace(".", ",") + " L del primero (L)", x, "num"]);
  }
}
return out;
""",
        "explicacion": """
<h2>La fórmula</h2>
<p>La densidad de una mezcla es su masa total dividida entre su volumen total. Si los volúmenes se suman sin contraerse (mezcla ideal), queda una media ponderada por volumen:</p>
<code class="formula">ρ = (ρ<sub>1</sub>·V<sub>1</sub> + ρ<sub>2</sub>·V<sub>2</sub>) / (V<sub>1</sub> + V<sub>2</sub>)</code>
<p>Para llegar a una densidad objetivo ρ<sub>t</sub> partiendo de un volumen V<sub>1</sub> del primer líquido, hace falta este volumen del segundo:</p>
<code class="formula">V<sub>2</sub> = V<sub>1</sub> · (ρ<sub>t</sub> − ρ<sub>1</sub>) / (ρ<sub>2</sub> − ρ<sub>t</sub>)</code>
<h2>Ejemplo</h2>
<p>3 L de agua (1,00 kg/L) con 1 L de glicerina (1,26 kg/L): la masa total es 3 + 1,26 = 4,26 kg en 4 L, así que la densidad es <strong>1,065 kg/L</strong>. Para llegar a 1,10 kg/L con esos 3 L de agua harían falta 3 × 0,10 / 0,16 = 1,875 L de glicerina.</p>
<h2>Cuándo no es exacto</h2>
<p>Algunos líquidos se contraen al mezclarse: un litro de agua y uno de alcohol dan algo menos de dos litros. En esos casos la densidad real es un poco mayor que la calculada, y para un resultado exacto hay que usar tablas de la mezcla concreta o medirla con un densímetro.</p>
""",
        "faq": [
            ("¿Puedo usar kg/m³ en lugar de kg/L?", "Sí, siempre que uses la misma unidad en todas las densidades. El resultado en kg/L multiplicado por 1.000 da kg/m³."),
            ("¿Por qué la mezcla de agua y alcohol no cuadra?", "Porque sus moléculas se acomodan entre sí y el volumen final es menor que la suma. Esta calculadora supone que los volúmenes se suman sin cambios."),
            ("¿Y si mezclo por peso en lugar de por volumen?", "Entonces la densidad de la mezcla es la masa total dividida por la suma de los volúmenes de cada parte (masa/densidad de cada una)."),
        ],
        "relacionadas": ["empuje-arquimedes", "presion-hidrostatica", "masa-molar", "presion-osmotica"],
    },
    {
        "slug": "caudal-arroyo-flotador",
        "titulo": "Calculadora de caudal de un arroyo con el método del flotador",
        "titulo_seo": "Medir el caudal de un arroyo o una acequia con un flotador: litros por segundo",
        "categoria": "ciencia",
        "descripcion": "Calcula el caudal de un arroyo, un canal o una acequia midiendo el ancho, la profundidad y lo que tarda un flotador en recorrer un tramo.",
        "palabras": ["caudal arroyo", "medir caudal flotador", "metodo del flotador", "caudal acequia litros por segundo", "como medir el caudal de un rio", "caudal canal velocidad seccion"],
        "intro": "Elige un tramo recto, mide su ancho y su profundidad media, suelta un flotador (una naranja, un palo) y cronometra lo que tarda en recorrer una distancia conocida.",
        "campos": [
            {"id": "an", "etiqueta": "Ancho del cauce", "valor": 2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "pr", "etiqueta": "Profundidad media", "valor": 0.3, "paso": "any", "min": 0, "unidad": "m",
             "ayuda": "Mide la profundidad en varios puntos del ancho (por ejemplo, cada medio metro) y haz la media."},
            {"id": "d", "etiqueta": "Distancia que recorre el flotador", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "t", "etiqueta": "Tiempo que tarda", "valor": 20, "paso": "any", "min": 0, "unidad": "s",
             "ayuda": "Repite tres veces y pon la media."},
            {"id": "k", "etiqueta": "Tipo de cauce", "tipo": "opciones", "valor": "0.85",
             "opciones": [("0.9", "Canal liso de hormigón (0,9)"), ("0.85", "Arroyo o acequia de tierra normal (0,85)"),
                          ("0.7", "Cauce poco profundo con piedras o hierba (0,7)")]},
        ],
        "calculo": r"""
if (!(v.an > 0) || !(v.pr > 0)) return "Pon el ancho y la profundidad media.";
if (!(v.d > 0) || !(v.t > 0)) return "Pon la distancia y el tiempo del flotador.";
var vs = v.d / v.t, k = Number(v.k), vm = vs * k, A = v.an * v.pr, q = A * vm;
return [["Caudal (litros por segundo)", q * 1000, "num"], ["Caudal (m³/s)", q, "num"],
        ["Caudal (m³ por hora)", q * 3600, "num"], ["Velocidad en la superficie (m/s)", vs, "num"],
        ["Velocidad media corregida (m/s)", vm, "num"], ["Sección mojada (m²)", A, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El caudal es la sección del agua por su velocidad media. El flotador mide la velocidad de la superficie, que es la más rápida: el agua del fondo y de las orillas va más despacio por el rozamiento. Por eso se multiplica por un <strong>coeficiente de corrección</strong>, que en los manuales de hidrometría de campo suele estar entre 0,8 y 0,9 (más bajo cuanto más rugoso y menos profundo es el cauce).</p>
<code class="formula">Velocidad en superficie = distancia / tiempo<br>Caudal (m³/s) = ancho × profundidad media × velocidad × coeficiente</code>
<h2>Ejemplo</h2>
<p>Un arroyo de 2 m de ancho y 30 cm de profundidad media, en el que el flotador recorre 10 m en 20 s: la velocidad en superficie es 0,5 m/s y la sección, 0,6 m². Con un coeficiente de 0,85, el caudal es 0,6 × 0,5 × 0,85 = 0,255 m³/s, es decir, <strong>unos 255 litros por segundo</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Es un método aproximado: con cuidado da un error de un 10–20 %. Mejora la medida si eliges un tramo recto y uniforme de al menos 10 m, sueltas el flotador un poco antes del inicio para que coja velocidad, lo lanzas por el centro de la corriente y repites varias veces. En días de viento el flotador se desvía: usa uno que vaya casi sumergido, como una naranja o una botella con algo de agua.</p>
""",
        "faq": [
            ("¿Qué flotador uso?", "Uno que vaya medio hundido para que el viento no lo empuje: una naranja, una botella pequeña con agua o un trozo de madera. Las hojas y los corchos flotan demasiado."),
            ("¿Por qué se multiplica por 0,85?", "Porque el flotador mide la velocidad de la superficie, que es mayor que la velocidad media de toda la sección. El coeficiente corrige esa diferencia."),
            ("¿Cuántos litros por segundo lleva una acequia?", "Una acequia pequeña de riego lleva de unos pocos litros a unas decenas de litros por segundo; un arroyo, de decenas a cientos. Con esta calculadora puedes medir el tuyo."),
        ],
        "relacionadas": ["litros-por-minuto-caudal", "ley-de-poiseuille-caudal", "caudal-bomba-riego-altura", "deposito-agua-lluvia"],
    },
    {
        "slug": "fusion-hielo-agua-mezcla",
        "titulo": "Calculadora de mezcla de hielo y agua: temperatura final",
        "titulo_seo": "Temperatura final al mezclar hielo y agua y cuánto hielo se derrite",
        "categoria": "ciencia",
        "descripcion": "Calcula la temperatura final al echar hielo en agua y cuánto hielo se derrite o cuánta agua se congela, con el calor específico y el calor latente de fusión.",
        "palabras": ["mezcla hielo agua temperatura final", "cuanto hielo se derrite", "calor latente de fusion ejercicio", "equilibrio termico hielo agua", "cuanto hielo para enfriar agua", "calorimetria hielo"],
        "intro": "Pon la masa y la temperatura del hielo y del agua. La calculadora resuelve el equilibrio térmico suponiendo que no se pierde calor hacia fuera.",
        "campos": [
            {"id": "mi", "etiqueta": "Masa de hielo", "valor": 200, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "ti", "etiqueta": "Temperatura del hielo", "valor": -10, "paso": "any", "max": 0, "unidad": "°C",
             "ayuda": "El hielo de un congelador doméstico está a unos −18 °C."},
            {"id": "mw", "etiqueta": "Masa de agua", "valor": 1000, "paso": "any", "min": 0, "unidad": "g",
             "ayuda": "Un litro de agua son unos 1000 g."},
            {"id": "tw", "etiqueta": "Temperatura del agua", "valor": 25, "paso": "any", "min": 0, "unidad": "°C"},
        ],
        "calculo": r"""
if (!(v.mi >= 0) || !(v.mw >= 0) || v.mi + v.mw <= 0) return "Pon la masa del hielo y la del agua.";
if (!(v.ti <= 0)) return "El hielo tiene que estar a 0 °C o menos.";
if (!(v.tw >= 0)) return "El agua líquida tiene que estar a 0 °C o más.";
var ci = 2.09, cw = 4.186, L = 334, mi = v.mi / 1000, mw = v.mw / 1000;
var qw = mw * cw * v.tw, qi = mi * ci * (-v.ti), qf = mi * L;
var tf, fund = 0, cong = 0, est;
if (qw >= qi + qf) { tf = (qw - qi - qf) / ((mi + mw) * cw); fund = mi; est = "Todo agua líquida"; }
else if (qw >= qi) { tf = 0; fund = (qw - qi) / L; est = "Agua y hielo a 0 °C"; }
else if (qi <= qw + mw * L) { tf = 0; cong = (qi - qw) / L; est = "Agua y hielo a 0 °C"; }
else { tf = (mi * ci * v.ti + mw * cw * v.tw + mw * L) / (ci * (mi + mw)); cong = mw; est = "Todo hielo"; }
return [["Temperatura final (°C)", tf, "num"], ["Estado final", est, "texto"],
        ["Hielo que se derrite (g)", fund * 1000, "num"], ["Agua que se congela (g)", cong * 1000, "num"],
        ["Hielo que queda al final (g)", (mi - fund + cong) * 1000, "num"], ["Calor que cede el agua al llegar a 0 °C (kJ)", qw, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El calor que pierde el agua caliente lo gana el hielo. El hielo primero se calienta hasta 0 °C, luego se funde a 0 °C sin cambiar de temperatura y, si sobra calor, el agua que sale se sigue calentando. Se usan estos valores:</p>
<ul>
<li>Calor específico del agua: 4,186 kJ/(kg·°C). Del hielo: 2,09 kJ/(kg·°C).</li>
<li>Calor latente de fusión del hielo: 334 kJ/kg.</li>
</ul>
<code class="formula">Calor para fundir todo = m_hielo × 2,09 × (0 − T_hielo) + m_hielo × 334<br>Calor que da el agua hasta 0 °C = m_agua × 4,186 × T_agua</code>
<p>Si el agua da más calor del que hace falta para fundir todo, el sobrante calienta la mezcla. Si da menos, queda una mezcla de agua y hielo a 0 °C. Y si el hielo está muy frío y hay poca agua, el agua se congela.</p>
<h2>Ejemplo</h2>
<p>200 g de hielo a −10 °C en 1 litro de agua a 25 °C: el agua puede dar 1 × 4,186 × 25 = 104,7 kJ. Calentar el hielo hasta 0 °C cuesta 0,2 × 2,09 × 10 = 4,2 kJ y fundirlo, 0,2 × 334 = 66,8 kJ. Sobran 33,7 kJ para calentar 1,2 kg de agua: 33,7 / (1,2 × 4,186) = <strong>6,7 °C</strong>, con todo el hielo derretido.</p>
<h2>Cómo interpretarlo</h2>
<p>El resultado supone un recipiente aislado: en la realidad el vaso y el aire también aportan calor, así que la temperatura final real será algo más alta y el hielo durará menos. Fíjate en lo mucho que enfría fundir el hielo: los 334 kJ/kg equivalen a calentar ese mismo hielo, ya derretido, de 0 a 80 °C.</p>
""",
        "faq": [
            ("¿Cuánto hielo hace falta para enfriar un litro de agua?", "Para bajar un litro de 25 °C a 5 °C con hielo de −18 °C hacen falta unos 200 g, contando que el agua del hielo derretido también hay que llevarla a 5 °C. Pruébalo cambiando la masa de hielo."),
            ("¿Por qué el agua con hielo se queda a 0 °C?", "Porque mientras quede hielo, todo el calor que entra se gasta en fundirlo y no en subir la temperatura. Solo cuando se derrite todo empieza a calentarse."),
            ("¿Qué es el calor latente de fusión?", "La energía que hace falta para pasar de sólido a líquido sin cambiar de temperatura. En el agua son 334 kJ por kilo, mucho más que lo que cuesta calentarla un grado."),
        ],
        "relacionadas": ["calor-latente", "calor-especifico", "ley-enfriamiento-newton", "dilatacion-termica"],
    },
    {
        "slug": "relacion-transmision-engranajes",
        "titulo": "Calculadora de relación de transmisión de engranajes y poleas",
        "titulo_seo": "Relación de transmisión: velocidad y par de salida de engranajes y poleas",
        "categoria": "ciencia",
        "descripcion": "Calcula la relación de transmisión de dos engranajes o dos poleas, las revoluciones de salida, el par de salida y la potencia, con el rendimiento.",
        "palabras": ["relacion de transmision", "calculadora engranajes", "relacion de poleas", "rpm de salida engranaje", "par de salida reductora", "reduccion engranajes", "transmision por correa"],
        "intro": "Elige si son engranajes o poleas con correa, pon los dientes (o diámetros) de la rueda motriz y de la conducida, las revoluciones y el par de entrada.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de transmisión", "tipo": "opciones", "valor": "eng",
             "opciones": [("eng", "Engranajes (ruedas dentadas)"), ("pol", "Poleas con correa")]},
            {"id": "z1", "etiqueta": "Rueda motriz", "valor": 12, "paso": "any", "min": 0,
             "segun": {"tipo": {"eng": "Dientes del piñón motor (rueda motriz)", "pol": "Diámetro de la polea motriz"}}},
            {"id": "z2", "etiqueta": "Rueda conducida", "valor": 36, "paso": "any", "min": 0,
             "segun": {"tipo": {"eng": "Dientes de la rueda conducida", "pol": "Diámetro de la polea conducida"}},
             "ayuda": "En poleas, los dos diámetros en la misma unidad (mm o cm)."},
            {"id": "rpm", "etiqueta": "Revoluciones de entrada", "valor": 1500, "paso": "any", "min": 0, "unidad": "rpm"},
            {"id": "par", "etiqueta": "Par de entrada", "valor": 10, "paso": "any", "min": 0, "unidad": "N·m"},
            {"id": "ren", "etiqueta": "Rendimiento de la transmisión", "valor": 95, "paso": "any", "min": 1, "max": 100, "unidad": "%",
             "ayuda": "Engranajes rectos bien lubricados: 95–98 %; correa trapezoidal: 93–96 %."},
        ],
        "calculo": r"""
if (!(v.z1 > 0) || !(v.z2 > 0)) return "Pon los dientes o diámetros de las dos ruedas.";
if (!(v.rpm >= 0) || !(v.par >= 0)) return "Las revoluciones y el par no pueden ser negativos.";
if (!(v.ren > 0) || v.ren > 100) return "El rendimiento tiene que estar entre 1 % y 100 %.";
var i = v.z2 / v.z1, n2 = v.rpm / i, eta = v.ren / 100, m2 = v.par * i * eta;
var p1 = v.par * v.rpm * 2 * Math.PI / 60, p2 = p1 * eta;
var tipo = i > 1 ? "Reductora (baja las revoluciones y sube el par)" : (i < 1 ? "Multiplicadora (sube las revoluciones y baja el par)" : "Directa (1 : 1)");
return [["Relación de transmisión (i)", i, "num"], ["Revoluciones de salida (rpm)", n2, "num"],
        ["Par de salida (N·m)", m2, "num"], ["Potencia de entrada (W)", p1, "num"], ["Potencia de salida (W)", p2, "num"],
        ["Tipo", tipo, "texto"], ["Sentido de giro de la salida", v.tipo === "eng" ? "Contrario al de la entrada" : "El mismo que la entrada (correa abierta)", "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En dos engranajes que encajan, los dientes pasan al mismo ritmo, así que la rueda con más dientes gira más despacio. En dos poleas unidas por una correa ocurre lo mismo con los diámetros.</p>
<code class="formula">i = dientes conducida / dientes motriz (o diámetro conducida / diámetro motriz)<br>rpm salida = rpm entrada / i · Par salida = par entrada × i × rendimiento<br>Potencia (W) = par (N·m) × rpm × 2π / 60</code>
<p>La potencia no se crea: lo que se gana en par se pierde en velocidad, y el rendimiento descuenta lo que se pierde en rozamiento.</p>
<h2>Ejemplo</h2>
<p>Un piñón de 12 dientes en un motor de 1500 rpm y 10 N·m mueve una rueda de 36 dientes: i = 36 / 12 = 3. La salida gira a 1500 / 3 = <strong>500 rpm</strong> con un par de 10 × 3 × 0,95 = <strong>28,5 N·m</strong>. La potencia de entrada es 10 × 1500 × 2π / 60 = 1571 W, y salen 1492 W.</p>
<h2>Cómo interpretarlo</h2>
<p>Una relación mayor que 1 es una reductora: es lo que se usa para mover cargas pesadas con motores rápidos. Si hay varias etapas, multiplica las relaciones de cada una y los rendimientos. En engranajes, cada par de ruedas invierte el sentido de giro; con una rueda intermedia (loca) entre las dos, el sentido se mantiene y la relación no cambia.</p>
""",
        "faq": [
            ("¿Cómo se calcula la relación de transmisión?", "Dividiendo los dientes de la rueda conducida entre los de la motriz. Con 12 y 36 dientes, la relación es 3 : 1: la salida gira 3 veces más despacio con unas 3 veces más par."),
            ("¿Una rueda intermedia cambia la relación?", "No: la rueda loca solo cambia el sentido de giro. La relación final depende solo de la primera y la última rueda."),
            ("¿Y en una bicicleta?", "Es al revés: el plato es la rueda motriz y el piñón la conducida, así que con un plato de 44 y un piñón de 11 la rueda gira 4 veces por cada pedalada. Para eso tienes la calculadora de desarrollo de bicicleta."),
        ],
        "relacionadas": ["momento-de-fuerza", "trabajo-y-potencia-fisica", "energia-cinetica-rotacion", "desarrollo-bicicleta"],
    },
    {
        "slug": "energia-potencial-elastica-muelle",
        "titulo": "Calculadora de energía potencial elástica de un muelle",
        "titulo_seo": "Energía potencial elástica: E = ½ k x² de un muelle o una goma",
        "categoria": "ciencia",
        "descripcion": "Calcula la energía potencial elástica de un muelle o una goma estirada con E = ½ k x², la fuerza y la velocidad con la que lanzaría un objeto.",
        "palabras": ["energia potencial elastica", "formula energia elastica", "1/2 k x2", "energia de un muelle", "energia resorte calculadora", "energia goma estirada"],
        "intro": "Pon la constante del muelle (o la fuerza que hace falta para estirarlo) y cuánto lo estiras o comprimes. Si añades una masa, verás a qué velocidad la lanzaría.",
        "campos": [
            {"id": "modo", "etiqueta": "¿Qué sabes del muelle?", "tipo": "opciones", "valor": "k",
             "opciones": [("k", "Su constante elástica (k)"), ("f", "La fuerza que hace estirado")]},
            {"id": "k", "etiqueta": "Constante elástica", "valor": 200, "paso": "any", "min": 0, "unidad": "N/m",
             "segun": {"modo": {"f": None}}},
            {"id": "f", "etiqueta": "Fuerza que hace al estirarlo esa distancia", "valor": 20, "paso": "any", "min": 0, "unidad": "N",
             "ayuda": "Un peso de 1 kg colgado hace unos 9,8 N.", "segun": {"modo": {"k": None}}},
            {"id": "x", "etiqueta": "Estiramiento o compresión", "valor": 10, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "m", "etiqueta": "Masa que lanzaría (opcional)", "valor": 50, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
var x = v.x / 100;
if (!(x > 0)) return "Pon cuánto se estira o se comprime el muelle.";
var k;
if (v.modo === "k") { if (!(v.k > 0)) return "Pon la constante elástica."; k = v.k; }
else { if (!(v.f > 0)) return "Pon la fuerza."; k = v.f / x; }
var E = 0.5 * k * x * x;
var out = [["Energía potencial elástica (J)", E, "num"], ["Fuerza del muelle a esa distancia (N)", k * x, "num"], ["Constante elástica (N/m)", k, "num"]];
if (v.m > 0) { var m = v.m / 1000; out.push(["Velocidad de lanzamiento, sin pérdidas (m/s)", Math.sqrt(2 * E / m), "num"],
  ["Altura a la que subiría la masa (m)", E / (m * 9.81), "num"]); }
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un muelle cumple la ley de Hooke: la fuerza crece en proporción a lo que lo estiras, F = k · x. La energía que guarda es el área bajo esa recta, que crece con el cuadrado del estiramiento:</p>
<code class="formula">E = ½ · k · x² &nbsp;&nbsp; (con k en N/m y x en metros, E en julios)<br>Si conoces la fuerza: k = F / x, y E = ½ · F · x</code>
<p>Si el muelle lanza una masa sin pérdidas, toda esa energía se convierte en energía cinética: v = √(2E / m). Lanzada hacia arriba, subiría hasta h = E / (m · g).</p>
<h2>Ejemplo</h2>
<p>Un muelle de 200 N/m comprimido 10 cm guarda ½ × 200 × 0,1² = <strong>1 J</strong> y empuja con 20 N. Si lanza una bola de 50 g, la sacaría a √(2 × 1 / 0,05) = 6,3 m/s, y hacia arriba subiría unos 2 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Duplicar el estiramiento multiplica la energía por cuatro. La fórmula solo vale mientras el muelle se comporte de forma elástica: si lo estiras demasiado, se deforma y ya no vuelve a su forma. Las gomas elásticas no siguen bien la ley de Hooke, así que con ellas el resultado es aproximado, y en la práctica siempre se pierde algo de energía en rozamiento y vibraciones.</p>
""",
        "faq": [
            ("¿Cuál es la fórmula de la energía potencial elástica?", "E = ½ · k · x², donde k es la constante del muelle en N/m y x lo que se estira o comprime en metros."),
            ("¿Cómo saco la constante de un muelle?", "Cuelga un peso conocido y mide cuánto se estira: k = fuerza / estiramiento. Con 1 kg (9,8 N) y 5 cm, k = 9,8 / 0,05 = 196 N/m."),
            ("¿Es lo mismo estirar que comprimir?", "Sí: en un muelle ideal, estirar o comprimir la misma distancia guarda la misma energía."),
        ],
        "relacionadas": ["ley-de-hooke", "oscilador-masa-muelle", "trabajo-y-potencia-fisica", "tiro-parabolico"],
    },
    {
        "slug": "velocidad-terminal-caida",
        "titulo": "Calculadora de velocidad terminal en caída libre",
        "titulo_seo": "Velocidad terminal de un objeto o un paracaidista según su masa y su forma",
        "categoria": "ciencia",
        "descripcion": "Calcula la velocidad terminal de un objeto que cae en el aire según su masa, su forma y su área, con la altitud, y cuánto tarda en alcanzarla.",
        "palabras": ["velocidad terminal", "velocidad limite caida", "velocidad terminal paracaidista", "formula velocidad terminal", "caida libre con rozamiento", "coeficiente de arrastre"],
        "intro": "Pon la masa del objeto, su área de frente a la caída y su forma. La calculadora da la velocidad máxima que alcanza cayendo en el aire.",
        "campos": [
            {"id": "m", "etiqueta": "Masa", "valor": 80, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "cd", "etiqueta": "Forma (coeficiente de arrastre)", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Persona boca abajo con brazos abiertos (Cd ≈ 1,0)"), ("0.7", "Persona en picado, de cabeza (Cd ≈ 0,7)"),
                          ("0.47", "Esfera o pelota (Cd ≈ 0,47)"), ("1.05", "Cubo o caja (Cd ≈ 1,05)"), ("0.82", "Cilindro cayendo de punta (Cd ≈ 0,82)"),
                          ("1.3", "Paracaídas redondo abierto (Cd ≈ 1,3)")]},
            {"id": "a", "etiqueta": "Área de frente a la caída", "valor": 0.45, "paso": "any", "min": 0, "unidad": "m²",
             "ayuda": "Paracaidista boca abajo: ~0,45 m²; de cabeza: ~0,15 m²; pelota de 22 cm: 0,038 m²; paracaídas redondo de 7 m: ~38 m²."},
            {"id": "alt", "etiqueta": "Altitud", "valor": 0, "paso": "any", "min": 0, "max": 40000, "unidad": "m",
             "ayuda": "Más arriba el aire es menos denso y se cae más rápido."},
        ],
        "calculo": r"""
if (!(v.m > 0)) return "Pon la masa.";
if (!(v.a > 0)) return "Pon el área de frente a la caída.";
if (!(v.alt >= 0)) return "La altitud no puede ser negativa.";
var g = 9.81, rho = 1.225 * Math.exp(-v.alt / 8500), cd = Number(v.cd);
var vt = Math.sqrt(2 * v.m * g / (rho * cd * v.a)), t95 = 1.832 * vt / g, d95 = vt * vt / g * Math.log(Math.cosh(1.832));
return [["Velocidad terminal (m/s)", vt, "num"], ["Velocidad terminal (km/h)", vt * 3.6, "num"],
        ["Tiempo hasta el 95 % de esa velocidad (s)", t95, "num"], ["Metros de caída hasta el 95 %", d95, "int"],
        ["Densidad del aire usada (kg/m³)", rho, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al caer, el aire frena el objeto con una fuerza que crece con el cuadrado de la velocidad. Cuando esa fuerza iguala al peso, deja de acelerar: ha llegado a la <strong>velocidad terminal</strong>.</p>
<code class="formula">vt = √( 2 · m · g / (ρ · Cd · A) )</code>
<p>m es la masa, g = 9,81 m/s², ρ la densidad del aire (1,225 kg/m³ a nivel del mar, y menos con la altura: se usa ρ = 1,225 · e^(−altitud/8500)), Cd el coeficiente de arrastre de la forma y A el área de frente. Con esa resistencia, la velocidad llega al 95 % de la terminal en un tiempo de 1,83 · vt / g.</p>
<h2>Ejemplo</h2>
<p>Un paracaidista de 80 kg boca abajo (Cd ≈ 1, área 0,45 m²) a nivel del mar: vt = √(2 × 80 × 9,81 / (1,225 × 1 × 0,45)) = 53,4 m/s, es decir, <strong>unos 192 km/h</strong>. Llega al 95 % de esa velocidad en unos 10 segundos, tras caer unos 340 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Los coeficientes de arrastre son valores típicos: dependen de los detalles de la forma y de la postura, así que el resultado es una buena aproximación, no un valor exacto. Los objetos pesados y compactos tienen velocidades terminales altas; los ligeros y con mucha superficie, como una hoja o un paracaídas, muy bajas. Por eso, en el aire, una bola de acero cae más rápido que una pluma, aunque en el vacío caerían igual.</p>
""",
        "faq": [
            ("¿A qué velocidad cae un paracaidista?", "Boca abajo con los brazos abiertos, a unos 190–200 km/h. De cabeza, en picado, puede superar los 250–300 km/h."),
            ("¿Por qué caen más rápido los objetos pesados en el aire?", "Porque su peso es mayor en relación con la resistencia del aire que reciben. Hace falta más velocidad para que el aire los frene lo suficiente."),
            ("¿Qué es el coeficiente de arrastre?", "Un número que mide lo aerodinámica que es una forma: una esfera tiene unos 0,47 y un cubo, algo más de 1. Cuanto más bajo, menos frena el aire."),
        ],
        "relacionadas": ["ley-de-stokes-sedimentacion", "mrua-aceleracion", "segunda-ley-newton", "presion-atmosferica-altitud"],
    },
    {
        "slug": "numero-reynolds-flujo",
        "titulo": "Calculadora del número de Reynolds en una tubería",
        "titulo_seo": "Número de Reynolds: flujo laminar o turbulento en una tubería",
        "categoria": "ciencia",
        "descripcion": "Calcula el número de Reynolds de un fluido en una tubería según el diámetro, el caudal o la velocidad y la viscosidad, y si el flujo es laminar o turbulento.",
        "palabras": ["numero de reynolds", "calcular reynolds tuberia", "flujo laminar o turbulento", "reynolds agua tuberia", "formula numero de reynolds", "viscosidad cinematica reynolds"],
        "intro": "Elige el fluido, pon el diámetro interior de la tubería y el caudal o la velocidad. La calculadora te dice el número de Reynolds y el tipo de flujo.",
        "campos": [
            {"id": "flu", "etiqueta": "Fluido", "tipo": "opciones", "valor": "1.004e-6",
             "opciones": [("1.306e-6", "Agua a 10 °C"), ("1.004e-6", "Agua a 20 °C"), ("0.474e-6", "Agua a 60 °C"),
                          ("1.516e-5", "Aire a 20 °C"), ("5e-6", "Gasóleo a 20 °C (aprox.)"), ("9.2e-5", "Aceite de oliva a 20 °C (aprox.)"),
                          ("per", "Otro: pongo la viscosidad")]},
            {"id": "nu", "etiqueta": "Viscosidad cinemática", "valor": 1, "paso": "any", "min": 0, "unidad": "cSt (mm²/s)",
             "ayuda": "El agua a 20 °C tiene 1 cSt.", "segun": {"flu": {"1.306e-6": None, "1.004e-6": None, "0.474e-6": None, "1.516e-5": None, "5e-6": None, "9.2e-5": None, "per": "Viscosidad cinemática"}}},
            {"id": "d", "etiqueta": "Diámetro interior de la tubería", "valor": 20, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "modo", "etiqueta": "Conozco", "tipo": "opciones", "valor": "q",
             "opciones": [("q", "El caudal"), ("vel", "La velocidad del fluido")]},
            {"id": "q", "etiqueta": "Caudal", "valor": 10, "paso": "any", "min": 0, "unidad": "L/min",
             "segun": {"modo": {"vel": None}}},
            {"id": "vel", "etiqueta": "Velocidad media del fluido", "valor": 0.5, "paso": "any", "min": 0, "unidad": "m/s",
             "segun": {"modo": {"q": None}}},
        ],
        "calculo": r"""
var D = v.d / 1000;
if (!(D > 0)) return "Pon el diámetro interior de la tubería.";
var nu = v.flu === "per" ? v.nu * 1e-6 : Number(v.flu);
if (!(nu > 0)) return "Pon la viscosidad cinemática.";
var A = Math.PI * D * D / 4, vel, q;
if (v.modo === "q") { if (!(v.q > 0)) return "Pon el caudal."; q = v.q / 60000; vel = q / A; }
else { if (!(v.vel > 0)) return "Pon la velocidad."; vel = v.vel; q = vel * A; }
var re = vel * D / nu;
var reg = re < 2300 ? "Laminar (Re < 2300)" : (re <= 4000 ? "De transición (2300–4000)" : "Turbulento (Re > 4000)");
return [["Número de Reynolds", re, "int"], ["Tipo de flujo", reg, "texto"], ["Velocidad media (m/s)", vel, "num"],
        ["Caudal (L/min)", q * 60000, "num"], ["Viscosidad cinemática (cSt)", nu * 1e6, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El número de Reynolds compara las fuerzas que empujan el fluido (su inercia) con las que lo frenan (su viscosidad). No tiene unidades:</p>
<code class="formula">Re = velocidad × diámetro / viscosidad cinemática &nbsp;&nbsp; (todo en m/s, m y m²/s)<br>Velocidad = caudal / (π · D² / 4)</code>
<p>En tuberías se usan estos límites habituales: por debajo de 2300 el flujo es <strong>laminar</strong> (el fluido avanza en capas ordenadas); entre 2300 y 4000 es de transición; y por encima de 4000 es <strong>turbulento</strong> (con remolinos que mezclan el fluido). Las viscosidades del agua y del aire son valores de tablas a esa temperatura; las del gasóleo y del aceite son aproximadas, porque varían con el producto.</p>
<h2>Ejemplo</h2>
<p>Agua a 20 °C (1,004 mm²/s) que pasa a 10 L/min por una tubería de 20 mm: la sección es 3,14 cm² y la velocidad, 0,53 m/s. Re = 0,53 × 0,02 / 0,000001004 = <strong>unos 10 570</strong>: flujo turbulento.</p>
<h2>Cómo interpretarlo</h2>
<p>El agua en las tuberías de una casa casi siempre va en régimen turbulento. Los flujos laminares aparecen con fluidos muy viscosos (aceites, miel), con tuberías muy finas o con velocidades muy bajas. El régimen importa porque cambia las pérdidas de carga: en flujo laminar se calculan con la ley de Poiseuille, y en turbulento hay que usar el factor de fricción de la tubería.</p>
""",
        "faq": [
            ("¿Qué número de Reynolds es laminar?", "En tuberías, por debajo de unos 2300. Por encima de 4000 el flujo se considera turbulento, y entre los dos es de transición."),
            ("¿El número de Reynolds tiene unidades?", "No: es adimensional. Por eso hay que poner todas las magnitudes en unidades coherentes, por ejemplo metros, segundos y m²/s."),
            ("¿Qué diferencia hay entre viscosidad dinámica y cinemática?", "La cinemática es la dinámica dividida entre la densidad. Si tienes la dinámica en Pa·s, divídela entre la densidad en kg/m³ para obtener m²/s (y multiplica por un millón para pasar a cSt)."),
        ],
        "relacionadas": ["ley-de-poiseuille-caudal", "caudal-arroyo-flotador", "presion-hidrostatica", "densidad-mezcla-liquidos"],
    },
    {
        "slug": "momento-inercia-figuras",
        "titulo": "Calculadora del momento de inercia de un disco, cilindro, esfera o barra",
        "titulo_seo": "Momento de inercia de figuras: disco, cilindro, esfera, barra y placa, con Steiner",
        "categoria": "ciencia",
        "descripcion": "Calcula el momento de inercia de un disco, un cilindro macizo o hueco, una esfera, una barra o una placa, con el teorema de Steiner y la energía al girar.",
        "palabras": ["momento de inercia", "momento de inercia cilindro", "momento de inercia esfera", "momento de inercia barra", "teorema de steiner", "momento de inercia disco"],
        "intro": "Elige la figura y el eje, pon la masa y las medidas en metros. Si el eje está desplazado, pon la distancia para aplicar el teorema de Steiner.",
        "campos": [
            {"id": "fig", "etiqueta": "Figura y eje", "tipo": "opciones", "valor": "dis",
             "opciones": [("dis", "Disco o cilindro macizo (eje central)"), ("anf", "Aro o cilindro hueco de pared fina (eje central)"),
                          ("ang", "Cilindro hueco de pared gruesa (eje central)"), ("esf", "Esfera maciza (eje por el centro)"),
                          ("esh", "Esfera hueca de pared fina (eje por el centro)"), ("bac", "Barra delgada (eje perpendicular por el centro)"),
                          ("bae", "Barra delgada (eje perpendicular por un extremo)"), ("pla", "Placa rectangular (eje perpendicular por el centro)")]},
            {"id": "m", "etiqueta": "Masa", "valor": 2, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "r", "etiqueta": "Radio", "valor": 0.1, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"fig": {"dis": "Radio", "anf": "Radio", "ang": "Radio exterior", "esf": "Radio", "esh": "Radio",
                               "bac": "Longitud de la barra", "bae": "Longitud de la barra", "pla": "Largo de la placa"}}},
            {"id": "r2", "etiqueta": "Radio interior", "valor": 0.05, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"fig": {"dis": None, "anf": None, "ang": "Radio interior", "esf": None, "esh": None,
                               "bac": None, "bae": None, "pla": "Ancho de la placa"}}},
            {"id": "d", "etiqueta": "Distancia del eje al centro de masas (Steiner)", "valor": 0, "paso": "any", "min": 0, "unidad": "m",
             "ayuda": "Déjalo en 0 si el eje pasa por el centro, como indica la figura.",
             "segun": {"fig": {"dis": "Distancia del eje al centro de masas (Steiner)", "anf": "Distancia del eje al centro de masas (Steiner)",
                               "ang": "Distancia del eje al centro de masas (Steiner)", "esf": "Distancia del eje al centro de masas (Steiner)",
                               "esh": "Distancia del eje al centro de masas (Steiner)", "bac": "Distancia del eje al centro de masas (Steiner)",
                               "bae": None, "pla": "Distancia del eje al centro de masas (Steiner)"}}},
            {"id": "rpm", "etiqueta": "Velocidad de giro (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "rpm"},
        ],
        "calculo": r"""
if (!(v.m > 0)) return "Pon la masa.";
if (!(v.r > 0)) return "Pon la medida principal de la figura.";
var M = v.m, R = v.r, I, f;
if (v.fig === "dis") { I = M * R * R / 2; f = "½·M·R²"; }
else if (v.fig === "anf") { I = M * R * R; f = "M·R²"; }
else if (v.fig === "ang") { if (!(v.r2 >= 0) || v.r2 >= R) return "El radio interior tiene que ser menor que el exterior."; I = M * (R * R + v.r2 * v.r2) / 2; f = "½·M·(R₁² + R₂²)"; }
else if (v.fig === "esf") { I = 2 / 5 * M * R * R; f = "⅖·M·R²"; }
else if (v.fig === "esh") { I = 2 / 3 * M * R * R; f = "⅔·M·R²"; }
else if (v.fig === "bac") { I = M * R * R / 12; f = "M·L²/12"; }
else if (v.fig === "bae") { I = M * R * R / 3; f = "M·L²/3"; }
else { if (!(v.r2 > 0)) return "Pon el ancho de la placa."; I = M * (R * R + v.r2 * v.r2) / 12; f = "M·(a² + b²)/12"; }
var d = v.fig === "bae" ? 0 : v.d;
if (!(d >= 0)) return "La distancia no puede ser negativa.";
var It = I + M * d * d;
function sg(x) { var s = Number(x.toPrecision(4)); return (Math.abs(s) >= 1e-3 && Math.abs(s) < 1e6 ? String(s) : s.toExponential(3)).replace(".", ","); }
var r = [["Momento de inercia (kg·m²)", sg(It), "texto"], ["Fórmula usada", f + (d > 0 ? " + M·d²" : ""), "texto"]];
if (d > 0) r.push(["Momento de inercia respecto al centro (kg·m²)", sg(I), "texto"]);
r.push(["Radio de giro (m)", sg(Math.sqrt(It / M)), "texto"]);
if (v.rpm > 0) { var w = v.rpm * 2 * Math.PI / 60; r.push(["Velocidad angular (rad/s)", w, "num"]); r.push(["Energía cinética de rotación (J)", It * w * w / 2, "num"]); r.push(["Momento angular (kg·m²/s)", sg(It * w), "texto"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El momento de inercia mide cuánto cuesta hacer girar un objeto: depende de su masa y, sobre todo, de lo lejos que está esa masa del eje. Para las figuras habituales hay fórmulas conocidas:</p>
<ul>
<li>Disco o cilindro macizo: I = ½·M·R². Aro o cilindro hueco fino: I = M·R². Cilindro hueco grueso: I = ½·M·(R₁² + R₂²).</li>
<li>Esfera maciza: I = ⅖·M·R². Esfera hueca fina: I = ⅔·M·R².</li>
<li>Barra delgada por el centro: I = M·L²/12; por un extremo: I = M·L²/3. Placa rectangular por el centro: I = M·(a² + b²)/12.</li>
</ul>
<p>Si el eje es paralelo al que pasa por el centro de masas pero está a una distancia d, se usa el <strong>teorema de Steiner</strong>: I = I<sub>centro</sub> + M·d². Con la velocidad de giro se obtiene la energía de rotación, E = ½·I·ω².</p>
<h2>Ejemplo</h2>
<p>Un disco macizo de 2 kg y 10 cm de radio tiene I = ½ × 2 × 0,1² = <strong>0,01 kg·m²</strong>. Si gira a 3000 rpm (314,2 rad/s), guarda ½ × 0,01 × 314,2² ≈ 493 J de energía.</p>
<h2>Cómo interpretarlo</h2>
<p>A igual masa y radio, un aro tiene el doble de momento de inercia que un disco, porque toda su masa está en el borde: por eso, en una rampa, un cilindro macizo baja antes que uno hueco. El radio de giro es la distancia a la que tendría que estar toda la masa concentrada para dar el mismo momento de inercia.</p>
""",
        "faq": [
            ("¿Cuál es el momento de inercia de un cilindro?", "Si es macizo y gira sobre su eje, I = ½·M·R². Si es hueco de pared fina, I = M·R²."),
            ("¿Para qué sirve el teorema de Steiner?", "Para calcular el momento de inercia respecto a un eje paralelo al que pasa por el centro de masas: se suma la masa por la distancia entre los ejes al cuadrado."),
            ("¿En qué unidades se mide el momento de inercia?", "En el Sistema Internacional, en kilogramos por metro cuadrado (kg·m²)."),
        ],
        "relacionadas": ["energia-cinetica-rotacion", "momento-de-fuerza", "fuerza-centripeta", "segunda-ley-newton"],
    },
    {
        "slug": "poder-resolucion-telescopio",
        "titulo": "Calculadora de telescopio: resolución, aumentos y magnitud límite",
        "titulo_seo": "Poder de resolución de un telescopio, aumento máximo útil y magnitud límite",
        "categoria": "ciencia",
        "descripcion": "Calcula la resolución (Dawes y Rayleigh), los aumentos con tu ocular, el aumento máximo útil, la luz que recoge y la magnitud límite de tu telescopio.",
        "palabras": ["poder de resolucion telescopio", "aumento maximo telescopio", "magnitud limite telescopio", "aumentos telescopio ocular", "limite de dawes", "calculadora telescopio"],
        "intro": "Pon la apertura (el diámetro del espejo o la lente), la distancia focal del telescopio y la del ocular que vas a usar.",
        "campos": [
            {"id": "D", "etiqueta": "Apertura (diámetro del objetivo)", "valor": 114, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "F", "etiqueta": "Distancia focal del telescopio", "valor": 900, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "f", "etiqueta": "Distancia focal del ocular", "valor": 10, "paso": "any", "min": 0, "unidad": "mm",
             "ayuda": "Viene grabada en el ocular: 25 mm, 10 mm, 6 mm…"},
            {"id": "bar", "etiqueta": "Lente de Barlow", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "Sin Barlow"), ("2", "Barlow ×2"), ("3", "Barlow ×3"), ("5", "Barlow ×5")]},
        ],
        "calculo": r"""
if (!(v.D > 0) || !(v.F > 0) || !(v.f > 0)) return "Pon la apertura, la focal del telescopio y la del ocular.";
var au = v.F * Number(v.bar) / v.f;
var max = 2 * v.D;
var r = [["Aumentos con este ocular", au, "num"],
         ["Resolución, límite de Dawes (segundos de arco)", 116 / v.D, "num"],
         ["Resolución, criterio de Rayleigh a 550 nm (segundos de arco)", 1.22 * 550e-9 / (v.D / 1000) * 206265, "num"],
         ["Aumento máximo útil (2 × apertura en mm)", max, "num"],
         ["Aumento mínimo útil (pupila de 7 mm)", v.D / 7, "num"],
         ["Magnitud límite aproximada", 2.7 + 5 * Math.log10(v.D), "num"],
         ["Luz que recoge frente al ojo (veces)", Math.pow(v.D / 7, 2), "num"],
         ["Relación focal (f/…)", v.F / v.D, "num"],
         ["Pupila de salida (mm)", v.D / au, "num"]];
if (au > max) r.push(["Aviso", "Pasas del aumento máximo útil: la imagen será más grande, pero borrosa y oscura.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los aumentos dependen de la focal del telescopio y la del ocular; todo lo demás depende sobre todo de la <strong>apertura</strong>, el diámetro del espejo o la lente principal:</p>
<code class="formula">Aumentos = focal del telescopio × Barlow / focal del ocular<br>Límite de Dawes (″) = 116 / D (mm)<br>Rayleigh (″) = 1,22 × λ / D × 206 265<br>Magnitud límite ≈ 2,7 + 5 × log₁₀ D (mm)</code>
<p>El límite de Dawes es una regla práctica para separar estrellas dobles parecidas; el criterio de Rayleigh sale de la difracción de la luz, aquí con luz verde-amarilla de 550 nm. El aumento máximo útil se suele estimar en el doble de la apertura en milímetros, y la luz que recoge, comparando su superficie con la de una pupila de 7 mm.</p>
<h2>Ejemplo</h2>
<p>Un reflector de 114 mm y 900 mm de focal con un ocular de 10 mm da 900 / 10 = <strong>90 aumentos</strong>. Su resolución es de unos 116 / 114 = 1,02 segundos de arco, su aumento máximo útil ronda los 228× y puede mostrar estrellas de magnitud 13 aproximadamente. Recoge unas 265 veces más luz que el ojo.</p>
<h2>Cómo interpretarlo</h2>
<p>Estos valores son el máximo teórico: la turbulencia del aire suele limitar la resolución a 1–2 segundos de arco, y la contaminación lumínica reduce mucho la magnitud límite. Para la Luna y los planetas sirven los aumentos altos; para galaxias y nebulosas, mejor aumentos bajos, con una pupila de salida de 4 a 7 mm. La magnitud límite es orientativa y cambia con la vista y la experiencia del observador.</p>
""",
        "faq": [
            ("¿Cuántos aumentos puede dar mi telescopio?", "Como mucho, unas dos veces su apertura en milímetros: un telescopio de 114 mm, unos 228 aumentos. En la práctica, la atmósfera rara vez deja pasar de 200–250."),
            ("¿Cómo se calculan los aumentos de un telescopio?", "Dividiendo la focal del telescopio entre la del ocular: con 900 mm y un ocular de 25 mm, 36 aumentos."),
            ("¿Qué es el límite de Dawes?", "La separación mínima, en segundos de arco, a la que se distinguen dos estrellas parecidas: 116 dividido entre la apertura en milímetros."),
        ],
        "relacionadas": ["lentes-distancia-focal", "tercera-ley-kepler", "energia-foton", "ley-de-snell"],
    },
    {
        "slug": "peso-en-otros-planetas",
        "titulo": "Calculadora de tu peso en la Luna, Marte y los demás planetas",
        "titulo_seo": "Cuánto pesarías en la Luna, Marte, Júpiter y los demás planetas",
        "categoria": "ciencia",
        "descripcion": "Pon tu peso en la Tierra y descubre cuánto pesarías en la Luna, Marte, Júpiter, Saturno y los demás planetas, con la gravedad de cada uno según la NASA.",
        "palabras": ["peso en otros planetas", "cuanto pesaria en la luna", "peso en marte", "peso en jupiter", "gravedad de los planetas", "calculadora peso planetas"],
        "intro": "Pon lo que marca tu báscula en la Tierra.",
        "campos": [
            {"id": "p", "etiqueta": "Tu peso en la Tierra", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.p > 0)) return "Pon tu peso en la Tierra.";
var P = [["Mercurio", 0.378], ["Venus", 0.907], ["la Luna", 0.166], ["Marte", 0.377], ["Júpiter", 2.36],
         ["Saturno", 0.916], ["Urano", 0.889], ["Neptuno", 1.12], ["Plutón", 0.071]];
var r = P.map(function (x) { return ["En " + x[0] + " (kg en la báscula)", v.p * x[1], "num"]; });
r.push(["Tu masa (igual en todas partes, kg)", v.p, "num"]);
r.push(["Tu peso en la Tierra en newtons (N)", v.p * 9.80665, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Tu masa es la misma en cualquier lugar; lo que cambia es la fuerza con la que te atrae cada astro, es decir, su gravedad en la superficie. Una báscula mide esa fuerza, así que marcaría otra cifra:</p>
<code class="formula">Peso en el planeta = peso en la Tierra × gravedad del planeta / gravedad de la Tierra</code>
<p>Las gravedades relativas son las de la hoja de datos planetarios de la NASA (NSSDCA): Mercurio 0,378; Venus 0,907; Luna 0,166; Marte 0,377; Júpiter 2,36; Saturno 0,916; Urano 0,889; Neptuno 1,12 y Plutón 0,071 veces la de la Tierra. En los planetas gigantes, que no tienen superficie sólida, es la gravedad en el nivel de presión de 1 bar de su atmósfera.</p>
<h2>Ejemplo</h2>
<p>Una persona que pesa 70 kg en la Tierra marcaría 70 × 0,166 = <strong>11,6 kg en la Luna</strong>, 26,4 kg en Marte y 165,2 kg en Júpiter.</p>
<h2>Cómo interpretarlo</h2>
<p>En la vida diaria decimos «peso» a lo que en física es la masa, y la báscula está calibrada para la Tierra; por eso los resultados se dan en «kilos de báscula». En física, el peso es una fuerza y se mide en newtons: en la Tierra, la masa por 9,81. En la Luna podrías saltar unas seis veces más alto, y en Júpiter te costaría mucho levantarte de la silla.</p>
""",
        "faq": [
            ("¿Cuánto pesaría en la Luna?", "Más o menos la sexta parte: alguien de 70 kg marcaría unos 11,6 kg."),
            ("¿Cuánto pesaría en Marte?", "Algo más de un tercio de lo que pesas en la Tierra: con 70 kg, unos 26,4 kg."),
            ("¿Por qué pesaría casi lo mismo en Saturno, que es enorme?", "Porque Saturno tiene mucha masa pero también un radio muy grande y una densidad baja, y la gravedad en su superficie depende de las dos cosas: queda en 0,916 veces la terrestre."),
        ],
        "relacionadas": ["fuerza-gravitatoria", "velocidad-orbital-escape", "tercera-ley-kepler", "segunda-ley-newton"],
    },
    {
        "slug": "gravedad-latitud-altitud",
        "titulo": "Calculadora de la gravedad según la latitud y la altitud",
        "titulo_seo": "Gravedad en un lugar de la Tierra según la latitud y la altura sobre el mar",
        "categoria": "ciencia",
        "descripcion": "Calcula la gravedad en cualquier punto de la Tierra según la latitud y la altitud, con la fórmula internacional WGS 84 y la corrección de aire libre.",
        "palabras": ["gravedad segun latitud", "valor de g en mi ciudad", "gravedad altitud", "formula internacional de la gravedad", "gravedad en el ecuador y en los polos", "g madrid 9,8"],
        "intro": "Pon la latitud del lugar (positiva o negativa, da igual el hemisferio) y su altitud sobre el nivel del mar. Para Madrid, por ejemplo, unos 40,4° y 650 m.",
        "campos": [
            {"id": "lat", "etiqueta": "Latitud", "valor": 40.4, "paso": "any", "min": -90, "max": 90, "unidad": "°"},
            {"id": "h", "etiqueta": "Altitud sobre el nivel del mar", "valor": 650, "paso": "any", "unidad": "m"},
            {"id": "m", "etiqueta": "Masa de un objeto o persona (opcional, para ver su peso)", "valor": 70, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.lat >= -90 && v.lat <= 90)) return "La latitud tiene que estar entre −90° y 90°.";
if (!(v.h > -11000 && v.h < 100000)) return "Pon una altitud razonable, en metros.";
var s2 = Math.pow(Math.sin(v.lat * Math.PI / 180), 2);
var g0 = 9.7803253359 * (1 + 0.00193185265241 * s2) / Math.sqrt(1 - 0.00669437999013 * s2);
var g = g0 - 3.086e-6 * v.h;
function f5(x) { return x.toFixed(5).replace(".", ","); }
var r = [["Gravedad en ese lugar (m/s²)", f5(g), "texto"], ["Gravedad al nivel del mar en esa latitud (m/s²)", f5(g0), "texto"],
         ["Diferencia con la gravedad estándar de 9,80665 m/s²", (g / 9.80665 - 1) * 100, "pct"]];
if (v.m > 0) { r.push(["Peso del objeto (newtons)", v.m * g, "num"]);
  r.push(["Lo que marcaría una báscula de muelle calibrada con la gravedad estándar (kg)", (v.m * g / 9.80665).toFixed(3).replace(".", ","), "texto"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La gravedad no es igual en toda la Tierra: es menor en el ecuador, porque allí el planeta gira más rápido y estamos más lejos del centro, y mayor en los polos. Se usa la <strong>fórmula de Somigliana</strong> con los parámetros del elipsoide WGS 84, la que usan el GPS y la geodesia:</p>
<code class="formula">g₀ = 9,7803253359 × (1 + 0,00193185265241 × sen²φ) / √(1 − 0,00669437999013 × sen²φ)<br>g = g₀ − 0,000003086 × altitud (m)</code>
<p>La segunda línea es la <strong>corrección de aire libre</strong>: la gravedad baja unos 0,3086 mGal por cada metro que se sube (3,086 × 10⁻⁶ m/s²). No tiene en cuenta la masa de las montañas ni las variaciones del subsuelo, que cambian el resultado en la cuarta o quinta cifra decimal.</p>
<h2>Ejemplo</h2>
<p>En Madrid (40,4° de latitud y 650 m de altitud), la gravedad al nivel del mar sería 9,80205 m/s², y con la altura queda en <strong>unos 9,8000 m/s²</strong>, un 0,07 % menos que la estándar de 9,80665. En el ecuador al nivel del mar es 9,78033 m/s² y en los polos, 9,83218 m/s².</p>
<h2>Cómo interpretarlo</h2>
<p>La diferencia entre el ecuador y los polos es de un 0,5 %: una persona de 70 kg pesa unos 3,6 newtons más en el polo, como si tuviera 370 gramos más. Una báscula de muelle o electrónica mide la fuerza, así que marcaría algo distinto según el lugar si no se calibra allí; una balanza de platillos, que compara masas, marca lo mismo en todas partes.</p>
""",
        "faq": [
            ("¿Cuánto vale la gravedad en España?", "Entre unos 9,795 y 9,804 m/s² según la latitud y la altitud. En la costa de Cádiz es algo menor que en la del Cantábrico, y en la montaña, menor que en la costa."),
            ("¿Por qué la gravedad es menor en el ecuador?", "Por dos razones: la Tierra está achatada, así que en el ecuador estás más lejos del centro, y el giro del planeta produce allí la mayor fuerza centrífuga, que resta a la atracción."),
            ("¿Qué es la gravedad estándar?", "Es el valor convencional de 9,80665 m/s² que se usa para definir unidades como el kilogramo-fuerza. Corresponde aproximadamente a la gravedad a 45° de latitud al nivel del mar."),
        ],
        "relacionadas": ["fuerza-gravitatoria", "peso-en-otros-planetas", "caida-libre", "presion-atmosferica-altitud"],
    },
    {
        "slug": "radiacion-stefan-boltzmann",
        "titulo": "Calculadora de radiación térmica con la ley de Stefan-Boltzmann",
        "titulo_seo": "Ley de Stefan-Boltzmann: potencia que radia un cuerpo según su temperatura",
        "categoria": "ciencia",
        "descripcion": "Calcula la potencia que radia un cuerpo según su temperatura, superficie y emisividad con la ley de Stefan-Boltzmann, y el calor neto que pierde.",
        "palabras": ["ley de stefan boltzmann", "potencia radiada cuerpo negro", "radiacion termica calculadora", "emisividad", "calor por radiacion", "p = e sigma a t4"],
        "intro": "Pon la temperatura de la superficie del cuerpo, su área, su emisividad (1 para un cuerpo negro) y la temperatura del entorno.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura de la superficie", "valor": 34, "paso": "any"},
            {"id": "u", "etiqueta": "Unidad de las temperaturas", "tipo": "opciones", "valor": "C",
             "opciones": [("C", "Grados Celsius (°C)"), ("K", "Kelvin (K)")]},
            {"id": "a", "etiqueta": "Superficie que radia", "valor": 1.8, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "e", "etiqueta": "Emisividad (0 a 1)", "valor": 0.98, "paso": "any", "min": 0, "max": 1,
             "ayuda": "Cuerpo negro: 1. Piel humana: 0,98. Pintura mate o ladrillo: 0,9. Acero oxidado: 0,8. Aluminio pulido: 0,05."},
            {"id": "ta", "etiqueta": "Temperatura del entorno (paredes, cielo…)", "valor": 20, "paso": "any"},
        ],
        "calculo": r"""
var k = v.u === "K" ? 0 : 273.15, T = v.t + k, Ta = v.ta + k;
if (!(T > 0) || !(Ta >= 0)) return "Las temperaturas tienen que estar por encima del cero absoluto.";
if (!(v.a > 0)) return "Pon la superficie.";
if (!(v.e > 0 && v.e <= 1)) return "La emisividad tiene que estar entre 0 y 1.";
var s = 5.670374419e-8;
var M = v.e * s * Math.pow(T, 4), P = M * v.a, Pn = v.e * s * v.a * (Math.pow(T, 4) - Math.pow(Ta, 4));
return [["Potencia radiada (W)", P, "num"], ["Calor neto que pierde por radiación (W)", Pn, "num"],
        ["Potencia radiada por m² (W/m²)", M, "num"], ["Energía neta en una hora (kJ)", Pn * 3.6, "num"],
        ["Longitud de onda de máxima emisión (µm)", 2897.771955 / T, "num"], ["Temperatura de la superficie (K)", T, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Todo cuerpo por encima del cero absoluto emite radiación térmica. La <strong>ley de Stefan-Boltzmann</strong> dice que la potencia crece con la cuarta potencia de la temperatura absoluta:</p>
<code class="formula">P = ε · σ · A · T⁴<br>P neta = ε · σ · A · (T⁴ − T entorno⁴)</code>
<p>σ = 5,670374419 × 10⁻⁸ W/(m²·K⁴) es la constante de Stefan-Boltzmann (valor del CODATA), ε la emisividad, A la superficie y T la temperatura en kelvin. La potencia neta es lo que el cuerpo pierde de verdad, porque a la vez absorbe la radiación de lo que le rodea. También se da la longitud de onda en la que más emite, con la ley de Wien.</p>
<h2>Ejemplo</h2>
<p>Una persona desnuda con la piel a 34 °C (307,15 K), 1,8 m² de piel y emisividad 0,98 en una habitación a 20 °C radia 890 W, pero recibe casi lo mismo de las paredes: la pérdida neta es de <strong>unos 150 W</strong>, más que todo su metabolismo en reposo. Por eso una habitación con paredes frías da sensación de frío aunque el aire esté templado.</p>
<h2>Cómo interpretarlo</h2>
<p>Como depende de T⁴, doblar la temperatura absoluta multiplica la radiación por 16. A temperatura ambiente la radiación es infrarroja e invisible (unos 10 µm); a partir de unos 800 K (525 °C) un objeto empieza a verse rojo. La fórmula de la potencia neta supone que el entorno rodea al cuerpo y es mucho mayor que él.</p>
""",
        "faq": [
            ("¿Qué es un cuerpo negro?", "Un cuerpo ideal que absorbe toda la radiación que le llega y emite la máxima posible a su temperatura. Tiene emisividad 1; los cuerpos reales emiten una fracción, su emisividad."),
            ("¿Por qué hay que usar kelvin?", "Porque la ley depende de la temperatura absoluta, contada desde el cero absoluto. Con grados Celsius la cuarta potencia daría resultados sin sentido."),
            ("¿Cuánta energía radia el Sol?", "Su superficie, a unos 5.772 K, radia unos 63 millones de vatios por metro cuadrado; en total, unos 3,8 × 10²⁶ W."),
        ],
        "relacionadas": ["ley-de-wien-temperatura", "ley-enfriamiento-newton", "calor-especifico", "energia-foton"],
    },
    {
        "slug": "ley-de-wien-temperatura",
        "titulo": "Calculadora de la ley de Wien: temperatura y color de máxima emisión",
        "titulo_seo": "Ley de desplazamiento de Wien: temperatura de una estrella según su longitud de onda",
        "categoria": "ciencia",
        "descripcion": "Calcula con la ley de Wien la temperatura de una estrella o un cuerpo caliente según su longitud de onda de máxima emisión, o al revés.",
        "palabras": ["ley de wien", "ley de desplazamiento de wien", "temperatura estrella longitud de onda", "lambda max temperatura", "constante de wien", "color de una estrella temperatura"],
        "intro": "Elige qué conoces: la longitud de onda en la que el cuerpo emite más (el pico de su espectro) o su temperatura.",
        "campos": [
            {"id": "modo", "etiqueta": "Qué conoces", "tipo": "opciones", "valor": "l",
             "opciones": [("l", "La longitud de onda de máxima emisión"), ("t", "La temperatura")]},
            {"id": "lam", "etiqueta": "Longitud de onda de máxima emisión", "valor": 502, "paso": "any", "min": 0, "unidad": "nm",
             "segun": {"modo": {"t": None}}},
            {"id": "t", "etiqueta": "Temperatura", "valor": 5772, "paso": "any", "min": 0, "unidad": "K",
             "segun": {"modo": {"l": None}}},
        ],
        "calculo": r"""
var b = 2897771.955, T, L;
if (v.modo === "t") { if (!(v.t > 0)) return "Pon una temperatura en kelvin mayor que cero."; T = v.t; L = b / T; }
else { if (!(v.lam > 0)) return "Pon la longitud de onda en nanómetros."; L = v.lam; T = b / L; }
var zona = L < 10 ? "Rayos X" : L < 380 ? "Ultravioleta" : L < 450 ? "Visible: violeta" : L < 495 ? "Visible: azul" :
  L < 570 ? "Visible: verde" : L < 590 ? "Visible: amarillo" : L < 620 ? "Visible: naranja" : L < 750 ? "Visible: rojo" :
  L < 3000 ? "Infrarrojo cercano" : L < 1e6 ? "Infrarrojo medio o lejano" : "Microondas";
return [["Temperatura (K)", T, "num"], ["Temperatura (°C)", T - 273.15, "num"], ["Longitud de onda de máxima emisión (nm)", L, "num"],
        ["Longitud de onda de máxima emisión (µm)", L / 1000, "num"], ["Zona del espectro del pico", zona, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La <strong>ley de desplazamiento de Wien</strong> dice que cuanto más caliente está un cuerpo negro, más corta es la longitud de onda en la que emite con más intensidad:</p>
<code class="formula">λ máx = b / T<br>T = b / λ máx</code>
<p>b = 2,897771955 × 10⁻³ m·K es la constante de Wien (valor del CODATA), que con la longitud de onda en nanómetros es 2.897.771,955 nm·K, y T es la temperatura en kelvin.</p>
<h2>Ejemplo</h2>
<p>El espectro del Sol tiene su máximo hacia los 502 nm, en el verde azulado: 2.897.772 / 502 = <strong>unos 5.772 K</strong>, la temperatura efectiva de su superficie. El cuerpo humano, a unos 310 K, emite sobre todo hacia los 9.350 nm (9,35 µm), en el infrarrojo: por eso las cámaras térmicas trabajan en esa zona.</p>
<h2>Cómo interpretarlo</h2>
<p>Las estrellas más frías, de unos 3.000 K, tienen el pico en el infrarrojo cercano y se ven rojizas; las más calientes, de más de 10.000 K, lo tienen en el ultravioleta y se ven azuladas. Aunque el pico del Sol caiga en el verde, emite en todos los colores a la vez y lo vemos blanco. Los cuerpos reales no son negros perfectos, así que el resultado es una aproximación de su temperatura.</p>
""",
        "faq": [
            ("¿Por qué el Sol no se ve verde si su pico está en el verde?", "Porque emite con mucha intensidad en todo el espectro visible, y la mezcla de todos los colores la vemos blanca. Su máximo en el verde es poco marcado."),
            ("¿Qué temperatura tiene una estrella azul?", "Más de 10.000 K. Rigel, por ejemplo, ronda los 12.000 K, con el pico de emisión en el ultravioleta, hacia los 240 nm."),
            ("¿Sirve para saber la temperatura de un metal al rojo?", "Da una idea: un metal al rojo oscuro está a unos 800 K, pero su pico está en el infrarrojo (unos 3.600 nm); lo que vemos es solo la cola de su espectro en el rojo."),
        ],
        "relacionadas": ["radiacion-stefan-boltzmann", "energia-foton", "frecuencia-longitud-onda", "efecto-fotoelectrico"],
    },
    {
        "slug": "ley-lambert-beer-absorbancia",
        "titulo": "Calculadora de la ley de Lambert-Beer: absorbancia y concentración",
        "titulo_seo": "Ley de Lambert-Beer: concentración a partir de la absorbancia (A = ε·l·c)",
        "categoria": "ciencia",
        "descripcion": "Calcula la concentración de una disolución a partir de la absorbancia o la transmitancia con la ley de Lambert-Beer, o la absorbancia de una concentración.",
        "palabras": ["ley de lambert beer", "absorbancia concentracion", "a = e l c", "coeficiente de extincion molar", "transmitancia absorbancia", "espectrofotometria calculadora"],
        "intro": "Elige qué has medido o qué quieres saber, y pon el coeficiente de absortividad molar de la sustancia a esa longitud de onda y el paso óptico de la cubeta (normalmente 1 cm).",
        "campos": [
            {"id": "modo", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "c",
             "opciones": [("c", "La concentración a partir de la absorbancia"), ("tr", "La concentración a partir de la transmitancia (%)"),
                          ("a", "La absorbancia a partir de la concentración")]},
            {"id": "ab", "etiqueta": "Absorbancia medida", "valor": 0.5, "paso": "any", "min": 0,
             "segun": {"modo": {"tr": None, "a": None}}},
            {"id": "tp", "etiqueta": "Transmitancia medida", "valor": 31.6, "paso": "any", "min": 0, "max": 100, "unidad": "%",
             "segun": {"modo": {"c": None, "a": None}}},
            {"id": "cc", "etiqueta": "Concentración", "valor": 80, "paso": "any", "min": 0, "unidad": "µmol/l",
             "segun": {"modo": {"c": None, "tr": None}}},
            {"id": "eps", "etiqueta": "Absortividad molar (ε)", "valor": 6220, "paso": "any", "min": 0, "unidad": "l/(mol·cm)",
             "ayuda": "Depende de la sustancia y de la longitud de onda. Por ejemplo, el NADH a 340 nm tiene 6.220 l/(mol·cm)."},
            {"id": "l", "etiqueta": "Paso óptico de la cubeta", "valor": 1, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
if (!(v.eps > 0)) return "Pon la absortividad molar.";
if (!(v.l > 0)) return "Pon el paso óptico de la cubeta.";
var A, c;
if (v.modo === "a") { if (!(v.cc >= 0)) return "Pon la concentración."; c = v.cc / 1e6; A = v.eps * v.l * c; }
else {
  if (v.modo === "tr") { if (!(v.tp > 0 && v.tp <= 100)) return "La transmitancia tiene que estar entre 0 y 100 %."; A = -Math.log10(v.tp / 100); }
  else { if (!(v.ab >= 0)) return "Pon la absorbancia."; A = v.ab; }
  c = A / (v.eps * v.l);
}
var r = [];
if (v.modo === "a") r.push(["Absorbancia", A, "num"]);
r.push(["Concentración (µmol/l)", c * 1e6, "num"], ["Concentración (mmol/l)", c * 1e3, "num"],
       ["Concentración (mol/l)", c.toExponential(3).replace(".", ","), "texto"]);
if (v.modo !== "a") r.push(["Absorbancia", A, "num"]);
r.push(["Transmitancia (%)", Math.pow(10, -A) * 100, "num"], ["Luz absorbida (%)", (1 - Math.pow(10, -A)) * 100, "num"]);
if (A > 2) r.push(["Aviso", "Absorbancia muy alta: diluye la muestra para que quede entre 0,1 y 1", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La <strong>ley de Lambert-Beer</strong> relaciona la luz que absorbe una disolución con su concentración. La absorbancia es proporcional a la concentración, al camino que recorre la luz y a lo bien que absorbe la sustancia a esa longitud de onda:</p>
<code class="formula">A = ε · l · c<br>c = A / (ε · l)<br>A = −log₁₀ (T), con la transmitancia T entre 0 y 1</code>
<p>ε es la absortividad molar (coeficiente de extinción molar) en l/(mol·cm), l el paso óptico en cm y c la concentración en mol/l.</p>
<h2>Ejemplo</h2>
<p>Una muestra de NADH medida a 340 nm en una cubeta de 1 cm da una absorbancia de 0,5. Con ε = 6.220 l/(mol·cm): c = 0,5 / 6.220 = 8,04 × 10⁻⁵ mol/l, es decir, <strong>80,4 µmol/l</strong>. Esa absorbancia significa que pasa el 31,6 % de la luz.</p>
<h2>Cómo interpretarlo</h2>
<p>La ley se cumple bien con disoluciones diluidas y absorbancias entre 0,1 y 1. Por encima de 1,5 o 2 llega tan poca luz al detector que la medida pierde precisión: diluye la muestra y multiplica luego el resultado por la dilución. Si no conoces ε, prepara una recta de calibrado con patrones de concentración conocida.</p>
""",
        "faq": [
            ("¿Qué es la absorbancia?", "Una medida, sin unidades, de cuánta luz absorbe una muestra. Una absorbancia de 1 deja pasar el 10 % de la luz, y una de 2, el 1 %."),
            ("¿Cómo paso de transmitancia a absorbancia?", "A = −log₁₀ (T), con T en tanto por uno. Una transmitancia del 50 % equivale a una absorbancia de 0,301."),
            ("¿Cuándo deja de cumplirse la ley de Lambert-Beer?", "Con concentraciones altas, en las que las moléculas interactúan entre sí, con muestras turbias que dispersan la luz y con luz poco monocromática."),
        ],
        "relacionadas": ["dilucion-concentracion", "molaridad-disolucion", "ph-concentracion", "masa-molar"],
    },
    {
        "slug": "molalidad-fraccion-molar",
        "titulo": "Calculadora de molalidad, fracción molar y porcentaje en masa",
        "titulo_seo": "Calcular la molalidad, la fracción molar y el % en masa de una disolución",
        "categoria": "ciencia",
        "descripcion": "Calcula la molalidad, la fracción molar del soluto y del disolvente y el porcentaje en masa de una disolución a partir de las masas y las masas molares.",
        "palabras": ["calcular molalidad", "fraccion molar", "porcentaje en masa disolucion", "molalidad formula", "molalidad y fraccion molar ejercicios", "concentracion molal"],
        "intro": "Pon la masa del soluto y su masa molar, y la masa del disolvente. Si el disolvente es agua, deja la masa molar en 18,015 g/mol.",
        "campos": [
            {"id": "ms", "etiqueta": "Masa del soluto", "valor": 58.44, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "Ms", "etiqueta": "Masa molar del soluto", "valor": 58.44, "paso": "any", "min": 0, "unidad": "g/mol"},
            {"id": "md", "etiqueta": "Masa del disolvente", "valor": 1000, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "Md", "etiqueta": "Masa molar del disolvente", "valor": 18.015, "paso": "any", "min": 0, "unidad": "g/mol"},
        ],
        "calculo": r"""
if (!(v.ms > 0)) return "Pon la masa del soluto.";
if (!(v.Ms > 0) || !(v.Md > 0)) return "Pon las masas molares.";
if (!(v.md > 0)) return "Pon la masa del disolvente.";
var ns = v.ms / v.Ms, nd = v.md / v.Md;
return [["Molalidad (mol/kg)", ns / (v.md / 1000), "num"], ["Moles de soluto", ns, "num"], ["Moles de disolvente", nd, "num"],
        ["Fracción molar del soluto", ns / (ns + nd), "num"], ["Fracción molar del disolvente", nd / (ns + nd), "num"],
        ["Porcentaje en masa del soluto (%)", v.ms / (v.ms + v.md) * 100, "num"], ["Masa total de la disolución (g)", v.ms + v.md, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero se pasan las masas a moles dividiendo entre la masa molar. La <strong>molalidad</strong> son los moles de soluto por cada kilo de disolvente (no de disolución); la <strong>fracción molar</strong> de cada componente son sus moles entre los moles totales, y el <strong>porcentaje en masa</strong> es la masa del soluto entre la masa total:</p>
<code class="formula">n = masa / masa molar<br>m (mol/kg) = n soluto / kg de disolvente<br>x soluto = n soluto / (n soluto + n disolvente)<br>% en masa = m soluto / (m soluto + m disolvente) × 100</code>
<h2>Ejemplo</h2>
<p>Disolvemos 58,44 g de sal común (NaCl, 58,44 g/mol, es decir, 1 mol) en 1.000 g de agua (55,51 mol). La molalidad es <strong>1 mol/kg</strong>; la fracción molar de la sal, 1 / 56,51 = 0,0177, y la del agua, 0,9823. El porcentaje en masa es 58,44 / 1.058,44 = 5,52 %.</p>
<h2>Cómo interpretarlo</h2>
<p>La molalidad no cambia con la temperatura, porque solo depende de masas, a diferencia de la molaridad, que usa el volumen de la disolución. Por eso es la que se usa en las propiedades coligativas, como el descenso del punto de congelación. Las dos fracciones molares siempre suman 1.</p>
""",
        "faq": [
            ("¿Qué diferencia hay entre molalidad y molaridad?", "La molalidad son moles de soluto por kilo de disolvente; la molaridad, moles por litro de disolución. En disoluciones acuosas diluidas casi coinciden."),
            ("¿Cuál es la masa molar del agua?", "18,015 g/mol: dos hidrógenos de 1,008 g/mol y un oxígeno de 15,999 g/mol."),
            ("¿La fracción molar tiene unidades?", "No. Es un cociente de moles entre moles, así que es un número entre 0 y 1. Multiplicada por 100 da el porcentaje en moles."),
        ],
        "relacionadas": ["molaridad-disolucion", "masa-molar", "dilucion-concentracion", "ppm-a-mg-l"],
    },
    {
        "slug": "descenso-crioscopico-ebulloscopico",
        "titulo": "Calculadora de descenso crioscópico y ascenso ebulloscópico",
        "titulo_seo": "Cuánto baja el punto de congelación y sube el de ebullición al disolver algo",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto baja el punto de congelación y cuánto sube el de ebullición de un disolvente al disolver un soluto, con el factor de van 't Hoff.",
        "palabras": ["descenso crioscopico", "ascenso ebulloscopico", "punto de congelacion agua con sal", "propiedades coligativas calculadora", "constante crioscopica agua", "factor van t hoff"],
        "intro": "Elige el disolvente y cómo se disocia el soluto, y pon la masa del soluto, su masa molar y la masa de disolvente.",
        "campos": [
            {"id": "dis", "etiqueta": "Disolvente", "tipo": "opciones", "valor": "agua",
             "opciones": [("agua", "Agua"), ("benc", "Benceno"), ("acet", "Ácido acético"), ("cicl", "Ciclohexano")]},
            {"id": "i", "etiqueta": "Cómo se disocia el soluto (factor de van 't Hoff)", "tipo": "opciones", "valor": "2",
             "opciones": [("1", "No se disocia: azúcar, urea, glicerina, etilenglicol (i = 1)"), ("2", "En 2 iones: NaCl, KCl (i = 2)"),
                          ("3", "En 3 iones: CaCl₂, MgCl₂ (i = 3)"), ("4", "En 4 iones: FeCl₃ (i = 4)")]},
            {"id": "ms", "etiqueta": "Masa del soluto", "valor": 58.44, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "M", "etiqueta": "Masa molar del soluto", "valor": 58.44, "paso": "any", "min": 0, "unidad": "g/mol"},
            {"id": "md", "etiqueta": "Masa del disolvente", "valor": 1000, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.ms > 0)) return "Pon la masa del soluto.";
if (!(v.M > 0)) return "Pon la masa molar del soluto.";
if (!(v.md > 0)) return "Pon la masa del disolvente.";
var d = {"agua": [1.86, 0.512, 0, 100], "benc": [5.12, 2.53, 5.5, 80.1], "acet": [3.90, 3.07, 16.6, 117.9], "cicl": [20.0, 2.79, 6.5, 80.7]}[v.dis];
var i = Number(v.i), m = v.ms / v.M / (v.md / 1000);
var dc = i * d[0] * m, de = i * d[1] * m;
return [["Descenso del punto de congelación (°C)", dc, "num"], ["Nuevo punto de congelación (°C)", d[2] - dc, "num"],
        ["Ascenso del punto de ebullición (°C)", de, "num"], ["Nuevo punto de ebullición a 1 atm (°C)", d[3] + de, "num"],
        ["Molalidad (mol/kg)", m, "num"], ["Molalidad de partículas (osmol/kg)", i * m, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al disolver algo en un líquido, el punto de congelación baja y el de ebullición sube. El cambio solo depende de cuántas partículas hay disueltas, no de qué son (son propiedades coligativas):</p>
<code class="formula">ΔTc = i × Kc × m<br>ΔTe = i × Ke × m<br>m = (masa soluto / masa molar) / kg de disolvente</code>
<p>Kc y Ke son las constantes crioscópica y ebulloscópica del disolvente: para el agua, 1,86 y 0,512 °C·kg/mol; para el benceno, 5,12 y 2,53; para el ácido acético, 3,90 y 3,07, y para el ciclohexano, 20,0 y 2,79. El factor <em>i</em> de van 't Hoff es el número de partículas en que se rompe cada unidad del soluto.</p>
<h2>Ejemplo</h2>
<p>58,44 g de sal (1 mol de NaCl, i = 2) en 1 kg de agua: ΔTc = 2 × 1,86 × 1 = <strong>3,72 °C</strong>, así que el agua congela a −3,72 °C; ΔTe = 2 × 0,512 × 1 = 1,02 °C, y hierve a 101,02 °C.</p>
<h2>Cómo interpretarlo</h2>
<p>Las fórmulas son exactas para disoluciones diluidas; en disoluciones concentradas los iones se atraen entre sí y el efecto real es algo menor que el calculado con el <em>i</em> ideal. Por eso la sal en las carreteras funciona bien a unos −5 o −10 °C, pero no por debajo de unos −20 °C. La sal que se echa al agua de la pasta apenas sube unas centésimas de grado el punto de ebullición.</p>
""",
        "faq": [
            ("¿Por qué se echa sal en las carreteras cuando hiela?", "Porque la sal disuelta en el agua baja su punto de congelación: con suficiente sal, el agua sigue líquida a varios grados bajo cero."),
            ("¿Echar sal al agua hace que hierva antes?", "No: la hace hervir a una temperatura algo más alta. Con la sal habitual de cocinar el cambio es de centésimas de grado, imperceptible."),
            ("¿Qué es el factor de van 't Hoff?", "El número de partículas en que se separa cada unidad del soluto al disolverse. El azúcar no se separa (i = 1); la sal común se separa en un ion sodio y un ion cloruro (i = 2)."),
        ],
        "relacionadas": ["molalidad-fraccion-molar", "presion-osmotica", "molaridad-disolucion", "masa-molar"],
    },
    {
        "slug": "ecuacion-bernoulli",
        "titulo": "Calculadora de la ecuación de Bernoulli en una tubería",
        "titulo_seo": "Ecuación de Bernoulli: presión y velocidad de un fluido al cambiar el diámetro o la altura",
        "categoria": "ciencia",
        "descripcion": "Calcula la velocidad y la presión de un fluido en otro punto de una tubería cuando cambia el diámetro o la altura, con la ecuación de Bernoulli.",
        "palabras": ["ecuacion de bernoulli", "calculadora bernoulli", "presion y velocidad en una tuberia", "principio de bernoulli ejercicios", "efecto venturi calculo", "ecuacion de continuidad"],
        "intro": "Pon la presión, la velocidad, el diámetro y la altura en el punto 1, y el diámetro y la altura en el punto 2. Se supone un fluido sin rozamiento y que no se comprime.",
        "campos": [
            {"id": "P1", "etiqueta": "Presión en el punto 1", "valor": 200, "paso": "any", "unidad": "kPa"},
            {"id": "v1", "etiqueta": "Velocidad en el punto 1", "valor": 2, "paso": "any", "min": 0, "unidad": "m/s"},
            {"id": "D1", "etiqueta": "Diámetro interior en el punto 1", "valor": 100, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "h1", "etiqueta": "Altura del punto 1", "valor": 0, "paso": "any", "unidad": "m"},
            {"id": "D2", "etiqueta": "Diámetro interior en el punto 2", "valor": 50, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "h2", "etiqueta": "Altura del punto 2", "valor": 0, "paso": "any", "unidad": "m"},
            {"id": "rho", "etiqueta": "Fluido", "tipo": "opciones", "valor": "1000",
             "opciones": [("1000", "Agua (1.000 kg/m³)"), ("1025", "Agua de mar (1.025 kg/m³)"), ("870", "Aceite (870 kg/m³)"), ("1.2", "Aire a 20 °C (1,2 kg/m³)")]},
        ],
        "calculo": r"""
if (!(v.D1 > 0) || !(v.D2 > 0)) return "Pon los dos diámetros.";
var r = Number(v.rho), g = 9.81;
var v2 = v.v1 * Math.pow(v.D1 / v.D2, 2);
var P2 = v.P1 * 1000 + 0.5 * r * (v.v1 * v.v1 - v2 * v2) + r * g * (v.h1 - v.h2);
var Q = v.v1 * Math.PI * Math.pow(v.D1 / 1000, 2) / 4;
var out = [["Velocidad en el punto 2 (m/s)", v2, "num"], ["Presión en el punto 2 (kPa)", P2 / 1000, "num"],
           ["Cambio de presión (kPa)", P2 / 1000 - v.P1, "num"], ["Caudal (litros por segundo)", Q * 1000, "num"],
           ["Caudal (m³/h)", Q * 3600, "num"]];
if (P2 / 1000 < -101.325) out.push(["Aviso", "La presión saldría por debajo del vacío absoluto: en la realidad el flujo no puede ser así (habría cavitación).", "texto"]);
return out;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Primero, la <strong>ecuación de continuidad</strong>: el mismo caudal pasa por los dos puntos, así que si el tubo se estrecha el fluido va más rápido. Después, la <strong>ecuación de Bernoulli</strong>: la suma de presión, energía cinética y energía de altura por unidad de volumen es la misma en los dos puntos:</p>
<code class="formula">v₂ = v₁ × (D₁ / D₂)²<br>P₁ + ½ ρ v₁² + ρ g h₁ = P₂ + ½ ρ v₂² + ρ g h₂</code>
<p>Las presiones son manométricas o absolutas, como las pongas: el cambio es el mismo. Se usa g = 9,81 m/s².</p>
<h2>Ejemplo</h2>
<p>Agua a 200 kPa y 2 m/s en un tubo de 100 mm que se estrecha a 50 mm a la misma altura. La velocidad se multiplica por (100/50)² = 4 y pasa a 8 m/s. La presión baja ½ × 1.000 × (8² − 2²) = 30.000 Pa: queda en <strong>170 kPa</strong>. El caudal es de 15,7 litros por segundo.</p>
<h2>Cómo interpretarlo</h2>
<p>Donde el fluido acelera, la presión baja: es el efecto Venturi, que se usa en carburadores, aspiradores de agua y medidores de caudal. La ecuación ideal no tiene en cuenta el rozamiento con las paredes; en tuberías largas reales hay además una pérdida de carga que baja algo más la presión del punto 2.</p>
""",
        "faq": [
            ("¿Qué dice el principio de Bernoulli?", "Que en un fluido en movimiento sin rozamiento, donde la velocidad aumenta la presión disminuye, y al revés, porque la energía total se conserva."),
            ("¿Por qué baja la presión cuando la tubería se estrecha?", "Porque el fluido tiene que ir más rápido para que pase el mismo caudal, y esa energía de movimiento sale de la presión."),
            ("¿Sirve para calcular la presión del agua en un piso alto?", "Sirve para estimar lo que se pierde por altura: unos 9,8 kPa (0,1 bar) por cada metro que sube el agua, sin contar el rozamiento en las tuberías."),
        ],
        "relacionadas": ["presion-hidrostatica", "ley-de-poiseuille-caudal", "numero-reynolds-flujo", "litros-por-minuto-caudal"],
    },
    {
        "slug": "ley-de-graham-difusion",
        "titulo": "Calculadora de la ley de Graham: velocidad de difusión y efusión de gases",
        "titulo_seo": "Ley de Graham: cuánto más rápido se difunde un gas que otro según su masa molar",
        "categoria": "ciencia",
        "descripcion": "Compara la velocidad de difusión o efusión de dos gases con la ley de Graham a partir de sus masas molares, y calcula el tiempo que tarda el segundo gas.",
        "palabras": ["ley de graham", "ley de graham ejercicios", "velocidad de efusion", "difusion de gases", "graham hidrogeno oxigeno", "calculadora ley de graham"],
        "intro": "Pon la masa molar de los dos gases (H₂ 2,016; He 4,003; CH₄ 16,04; NH₃ 17,03; N₂ 28,01; aire 28,97; O₂ 32,00; CO₂ 44,01; Cl₂ 70,90 g/mol). El tiempo del gas 1 es opcional.",
        "campos": [
            {"id": "m1", "etiqueta": "Masa molar del gas 1", "valor": 2.016, "paso": "any", "min": 0, "unidad": "g/mol"},
            {"id": "m2", "etiqueta": "Masa molar del gas 2", "valor": 32, "paso": "any", "min": 0, "unidad": "g/mol"},
            {"id": "t1", "etiqueta": "Tiempo de efusión del gas 1 (opcional)", "valor": 10, "paso": "any", "min": 0, "unidad": "s"},
        ],
        "calculo": r"""
if (!(v.m1 > 0) || !(v.m2 > 0)) return "Pon las masas molares de los dos gases.";
var k = Math.sqrt(v.m2 / v.m1);
var r = [["Velocidad del gas 1 / velocidad del gas 2", k, "num"], ["Velocidad del gas 2 / velocidad del gas 1", 1 / k, "num"],
         ["Gas más rápido", k > 1 ? "El gas 1, " + k.toFixed(2).replace(".", ",") + " veces más rápido" : k < 1 ? "El gas 2, " + (1 / k).toFixed(2).replace(".", ",") + " veces más rápido" : "Los dos igual", "texto"]];
if (v.t1 > 0) r.push(["Tiempo de efusión del gas 2 (s)", v.t1 * k, "num"]);
return r;
""",
        "explicacion": """
<h2>La ley de Graham</h2>
<p>Thomas Graham observó en el siglo XIX que, a la misma temperatura y presión, la velocidad con la que un gas se difunde o sale por un orificio pequeño (efusión) es inversamente proporcional a la raíz cuadrada de su masa molar. Los gases ligeros se mueven más rápido:</p>
<code class="formula">v₁ / v₂ = √(M₂ / M₁)<br>t₂ / t₁ = √(M₂ / M₁)</code>
<p>Como el tiempo es inverso a la velocidad, si el mismo volumen de gas 1 tarda t₁ en salir, el gas 2 tarda t₁ × √(M₂/M₁).</p>
<h2>Ejemplo</h2>
<p>Hidrógeno (2,016 g/mol) frente a oxígeno (32,00 g/mol): √(32 / 2,016) = <strong>3,98</strong>. El hidrógeno sale casi 4 veces más rápido: si tarda 10 s, el mismo volumen de oxígeno tarda 39,8 s.</p>
<h2>Cómo interpretarlo</h2>
<p>La ley es exacta para la efusión por un orificio muy pequeño y aproximada para la difusión en el aire, donde también influyen los choques con otras moléculas. Por eso un globo de helio se desinfla antes que uno de aire, y por eso se usó la efusión para separar los isótopos del uranio en forma de UF₆.</p>
""",
        "faq": [
            ("¿Qué dice la ley de Graham?", "Que la velocidad de difusión o efusión de un gas es inversamente proporcional a la raíz cuadrada de su masa molar: un gas cuatro veces más pesado va la mitad de rápido."),
            ("¿Cuánto más rápido se difunde el hidrógeno que el oxígeno?", "Unas 3,98 veces, porque √(32 / 2,016) ≈ 3,98."),
            ("¿Por qué el helio escapa antes de un globo?", "Porque su masa molar (4 g/mol) es mucho menor que la del aire (29 g/mol): sale unas 2,7 veces más rápido por los poros del globo."),
        ],
        "relacionadas": ["ley-gases-ideales", "masa-molar", "ley-de-boyle-mariotte", "velocidad-sonido-temperatura"],
    },
    {
        "slug": "presion-vapor-agua-temperatura",
        "titulo": "Calculadora de presión de vapor del agua y punto de ebullición según la altitud",
        "titulo_seo": "Presión de vapor del agua a cualquier temperatura y a qué temperatura hierve según la altitud",
        "categoria": "ciencia",
        "descripcion": "Calcula la presión de vapor del agua a una temperatura con la ecuación de Antoine, y a qué temperatura hierve el agua a tu altitud con la atmósfera estándar.",
        "palabras": ["presion de vapor del agua", "presion de vapor agua 25 grados", "ecuacion de antoine agua", "a que temperatura hierve el agua segun la altitud", "presion de saturacion del agua", "tabla presion de vapor"],
        "intro": "Pon la temperatura del agua para saber su presión de vapor, y la altitud del lugar para saber a qué temperatura hierve allí.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura del agua", "valor": 25, "paso": "any", "min": 1, "max": 370, "unidad": "°C"},
            {"id": "alt", "etiqueta": "Altitud del lugar", "valor": 0, "paso": "any", "min": -400, "max": 9000, "unidad": "m"},
        ],
        "calculo": r"""
if (!(v.t >= 1 && v.t <= 370)) return "Pon una temperatura entre 1 y 370 °C.";
if (!(v.alt >= -400 && v.alt <= 9000)) return "Pon una altitud entre −400 y 9.000 m.";
function antoine(T) { var c = T <= 100 ? [8.07131, 1730.63, 233.426] : [8.14019, 1810.94, 244.485];
  return Math.pow(10, c[0] - c[1] / (c[2] + T)); }
function inv(P) { var c = P <= 761 ? [8.07131, 1730.63, 233.426] : [8.14019, 1810.94, 244.485];
  return c[1] / (c[0] - Math.log10(P)) - c[2]; }
var mm = antoine(v.t), kpa = mm * 0.133322;
var patm = 101.325 * Math.pow(1 - 2.25577e-5 * v.alt, 5.25588);
var teb = inv(patm / 0.133322);
return [["Presión de vapor (kPa)", kpa, "num"], ["Presión de vapor (hPa o mbar)", kpa * 10, "num"],
        ["Presión de vapor (mmHg)", mm, "num"], ["Presión atmosférica a esa altitud (kPa)", patm, "num"],
        ["Temperatura de ebullición a esa altitud (°C)", teb, "num"],
        ["¿Hierve a esa temperatura y altitud?", kpa >= patm ? "Sí: su presión de vapor iguala o supera la atmosférica" : "No", "texto"]];
""",
        "explicacion": """
<h2>La presión de vapor</h2>
<p>La presión de vapor es la presión que ejerce el vapor de agua en equilibrio con el agua líquida. Crece muy deprisa con la temperatura, y cuando iguala a la presión del aire, el agua hierve. Se calcula con la ecuación de Antoine, con los coeficientes habituales para el agua (presión en mmHg y temperatura en °C):</p>
<code class="formula">log₁₀ P = A − B / (C + T)<br>De 1 a 100 °C: A = 8,07131, B = 1.730,63, C = 233,426<br>De 100 a 374 °C: A = 8,14019, B = 1.810,94, C = 244,485</code>
<p>La presión atmosférica según la altitud sale de la atmósfera estándar internacional: P = 101,325 × (1 − 2,25577·10⁻⁵ × h)^5,25588 kPa. La temperatura de ebullición es la que hace que la presión de vapor iguale a esa presión.</p>
<h2>Ejemplo</h2>
<p>A 25 °C: log₁₀ P = 8,07131 − 1.730,63 / 258,426 = 1,3746, así que P = 23,7 mmHg = <strong>3,16 kPa</strong>. A 2.000 m de altitud la presión es de unos 79,5 kPa, y el agua hierve a unos 93,4 °C.</p>
<h2>Cómo interpretarlo</h2>
<p>La presión de vapor a la temperatura del aire es la cantidad máxima de vapor que admite: con ella se calcula la humedad relativa y el punto de rocío. Los resultados de la ecuación de Antoine se desvían menos de un 1 % de las tablas de vapor en casi todo el rango.</p>
""",
        "faq": [
            ("¿Cuál es la presión de vapor del agua a 20 °C?", "Unos 2,34 kPa (17,5 mmHg). A 25 °C, unos 3,16 kPa, y a 100 °C, 101,3 kPa, la presión atmosférica normal."),
            ("¿A qué temperatura hierve el agua a 1.000 m de altitud?", "A unos 96,7 °C, porque la presión atmosférica baja a unos 89,9 kPa."),
            ("¿Qué es la ecuación de Antoine?", "Una fórmula empírica que relaciona la presión de vapor de un líquido con su temperatura mediante tres coeficientes propios de cada sustancia."),
        ],
        "relacionadas": ["coccion-altitud", "presion-atmosferica-altitud", "punto-de-rocio", "ley-gases-ideales"],
    },
{
        "slug": "ley-de-henry-solubilidad",
        "titulo": "Calculadora de la ley de Henry: solubilidad de un gas en agua",
        "titulo_seo": "Ley de Henry: cuánto gas se disuelve en agua según la presión",
        "categoria": "ciencia",
        "descripcion": "Calcula la concentración de oxígeno, CO₂, nitrógeno u otro gas disuelto en agua según su presión parcial con la ley de Henry, en mol/L y mg/L.",
        "palabras": ["ley de henry", "ley de henry ejercicios", "solubilidad de gases presion", "constante de henry", "oxigeno disuelto en agua", "co2 disuelto refresco"],
        "intro": "Elige el gas y pon su presión parcial: la presión total por la fracción de ese gas. El oxígeno del aire a nivel del mar está a 0,21 atm.",
        "campos": [
            {"id": "gas", "etiqueta": "Gas", "tipo": "opciones", "valor": "o2", "opciones": [("o2", "Oxígeno (O₂)"), ("n2", "Nitrógeno (N₂)"), ("co2", "Dióxido de carbono (CO₂)"), ("h2", "Hidrógeno (H₂)"), ("he", "Helio (He)"), ("ar", "Argón (Ar)"), ("ch4", "Metano (CH₄)"), ("otro", "Otro (pongo la constante)")]},
            {"id": "p", "etiqueta": "Presión parcial del gas", "valor": 0.21, "paso": "any", "min": 0, "unidad": "atm"},
            {"id": "vol", "etiqueta": "Volumen de agua", "valor": 1, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "kh", "etiqueta": "Constante de Henry", "valor": 0.0013, "paso": "any", "min": 0, "unidad": "mol/(L·atm)", "segun": {"gas": {"o2": None, "n2": None, "co2": None, "h2": None, "he": None, "ar": None, "ch4": None, "otro": "Constante de Henry"}}},
            {"id": "mm", "etiqueta": "Masa molar del gas", "valor": 32, "paso": "any", "min": 0, "unidad": "g/mol", "segun": {"gas": {"o2": None, "n2": None, "co2": None, "h2": None, "he": None, "ar": None, "ch4": None, "otro": "Masa molar del gas"}}},
        ],
        "calculo": r"""
var t = {o2: [1.3e-3, 32.00], n2: [6.1e-4, 28.01], co2: [3.4e-2, 44.01], h2: [7.8e-4, 2.016], he: [3.7e-4, 4.003], ar: [1.4e-3, 39.95], ch4: [1.4e-3, 16.04]};
var kh, mm;
if (v.gas === "otro") { kh = v.kh; mm = v.mm; } else { kh = t[v.gas][0]; mm = t[v.gas][1]; }
if (!(kh > 0) || !(mm > 0)) return "Pon la constante de Henry y la masa molar.";
if (!(v.p >= 0)) return "Pon la presión parcial del gas.";
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
var c = kh * v.p, mgL = c * mm * 1000;
return [["Concentración (mol/L)", g(c), "texto"], ["Concentración (mg/L)", mgL, "num"],
        ["Gas disuelto en ese volumen (g)", mgL * v.vol / 1000, "num"], ["Constante de Henry usada (mol/(L·atm))", g(kh), "texto"]];
""",
        "explicacion": """
<h2>La ley de Henry</h2>
<p>A temperatura constante, la cantidad de un gas que se disuelve en un líquido es proporcional a la presión parcial de ese gas sobre el líquido:</p>
<code class="formula">C = k<sub>H</sub> × P</code>
<p>C es la concentración en mol/L, P la presión parcial en atmósferas y k<sub>H</sub> la constante de Henry del gas en agua. Se usan los valores habituales a 25 °C (mol/(L·atm)): O₂ 1,3·10⁻³; N₂ 6,1·10⁻⁴; CO₂ 3,4·10⁻²; H₂ 7,8·10⁻⁴; He 3,7·10⁻⁴; Ar 1,4·10⁻³ y CH₄ 1,4·10⁻³. Para pasar a mg/L se multiplica por la masa molar.</p>
<h2>Ejemplo</h2>
<p>Agua en contacto con el aire a nivel del mar: el oxígeno está a 0,21 atm, así que C = 1,3·10⁻³ × 0,21 = 2,73·10⁻⁴ mol/L, unos <strong>8,7 mg/L</strong>. Un refresco embotellado con CO₂ a 4 atm tiene 0,136 mol/L, casi 6 g de CO₂ por litro.</p>
<h2>Cómo interpretarlo</h2>
<p>Al abrir una botella, la presión de CO₂ baja de golpe y el gas sobrante sale en burbujas. La constante depende mucho de la temperatura: los gases se disuelven peor en agua caliente, por eso un refresco caliente pierde antes el gas y los ríos cálidos tienen menos oxígeno. Para otras temperaturas o líquidos, elige «Otro» y pon la constante. Ojo con las unidades: hay tablas que dan la constante al revés (atm·L/mol o atm por fracción molar).</p>
""",
        "faq": [
            ("¿Qué dice la ley de Henry?", "Que la cantidad de gas disuelto en un líquido es proporcional a la presión parcial de ese gas encima del líquido, a temperatura constante."),
            ("¿Cuánto oxígeno disuelto tiene el agua?", "Unos 8–9 mg/L a 25 °C y nivel del mar, en equilibrio con el aire. En agua fría hay más: unos 14 mg/L a 0 °C."),
            ("¿Por qué el buceo tiene que ver con la ley de Henry?", "Al bajar, la presión aumenta y se disuelve más nitrógeno en la sangre. Si se sube rápido, ese gas forma burbujas: es la enfermedad descompresiva."),
        ],
        "relacionadas": ["ley-gases-ideales", "presion-hidrostatica", "presion-atmosferica-altitud", "masa-molar"],
    },
    {
        "slug": "equivalencia-masa-energia",
        "titulo": "Calculadora de E = mc²: energía equivalente a una masa",
        "titulo_seo": "E = mc²: cuánta energía equivale a una masa, en julios, kWh y toneladas de TNT",
        "categoria": "ciencia",
        "descripcion": "Calcula la energía equivalente a una masa con la fórmula de Einstein E = mc², en julios, kWh y toneladas de TNT, o la masa que equivale a una energía.",
        "palabras": ["e=mc2", "e mc2 calculadora", "equivalencia masa energia", "energia de un gramo de materia", "formula de einstein", "masa a energia"],
        "intro": "Pon una masa y su unidad. Si quieres el cálculo al revés, elige «Energía» y pon los julios o los kWh.",
        "campos": [
            {"id": "modo", "etiqueta": "Dato que tengo", "tipo": "opciones", "valor": "m", "opciones": [("m", "Masa"), ("e", "Energía")]},
            {"id": "x", "etiqueta": "Masa", "valor": 1, "paso": "any", "min": 0, "segun": {"modo": {"m": "Masa", "e": "Energía"}}},
            {"id": "um", "etiqueta": "Unidad de masa", "tipo": "opciones", "valor": "1e-3", "opciones": [("1", "kg"), ("1e-3", "g"), ("1e-6", "mg"), ("1e-9", "µg"), ("1.66053906660e-27", "u (unidad de masa atómica)")], "segun": {"modo": {"m": "Unidad de masa", "e": None}}},
            {"id": "ue", "etiqueta": "Unidad de energía", "tipo": "opciones", "valor": "3600000", "opciones": [("1", "J"), ("3600000", "kWh"), ("4184000000", "toneladas de TNT"), ("1.602176634e-13", "MeV")], "segun": {"modo": {"m": None, "e": "Unidad de energía"}}},
        ],
        "calculo": r"""
if (!(v.x > 0)) return "Pon una cantidad mayor que 0.";
var c = 299792458, m, E;
if (v.modo === "m") { m = v.x * Number(v.um); E = m * c * c; } else { E = v.x * Number(v.ue); m = E / (c * c); }
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
return [["Energía (J)", g(E), "texto"], ["Energía (kWh)", g(E / 3.6e6), "texto"], ["Equivale a toneladas de TNT", g(E / 4.184e9), "texto"],
        ["Energía (MeV)", g(E / 1.602176634e-13), "texto"], ["Masa (kg)", g(m), "texto"],
        ["Años de electricidad de un hogar (3.500 kWh/año)", g(E / 3.6e6 / 3500), "texto"]];
""",
        "explicacion": """
<h2>La fórmula de Einstein</h2>
<p>La relatividad especial dice que la masa y la energía son equivalentes: una masa en reposo tiene una energía igual a la masa por la velocidad de la luz al cuadrado.</p>
<code class="formula">E = m × c²&nbsp;&nbsp;&nbsp;c = 299.792.458 m/s</code>
<p>Con la masa en kilogramos, la energía sale en julios. Para pasarla a otras unidades: 1 kWh = 3,6·10⁶ J; 1 tonelada de TNT = 4,184·10⁹ J; 1 MeV = 1,602·10⁻¹³ J.</p>
<h2>Ejemplo</h2>
<p>Un gramo de materia: E = 0,001 × 299.792.458² = <strong>8,99·10¹³ J</strong>, unos 25 millones de kWh o 21,5 kilotones de TNT, la energía de una bomba atómica como la de Nagasaki. Al revés, la masa de un protón (1,007 u) equivale a unos 938 MeV.</p>
<h2>Cómo interpretarlo</h2>
<p>Es la energía si toda la masa se convirtiera en energía, cosa que solo ocurre al aniquilarse materia con antimateria. En una central nuclear, la fisión del uranio convierte en energía solo un 0,1 % de la masa del combustible, y en el Sol la fusión del hidrógeno convierte un 0,7 %. En una reacción química la pérdida de masa es tan pequeña que no se puede pesar.</p>
""",
        "faq": [
            ("¿Cuánta energía tiene un gramo de materia?", "8,99·10¹³ julios, unos 25 millones de kWh: lo que gastan unos 7.000 hogares en un año."),
            ("¿Qué significa E = mc²?", "Que la masa es una forma de energía: una masa m equivale a una energía m por la velocidad de la luz al cuadrado, un número enorme."),
            ("¿Se convierte toda la masa en energía en una bomba nuclear?", "No: en la fisión solo se transforma alrededor del 0,1 % de la masa del material que reacciona."),
        ],
        "relacionadas": ["energia-foton", "desintegracion-radiactiva", "potencia-electrica-energia", "efecto-fotoelectrico"],
    },
{
        "slug": "campo-electrico-carga-puntual",
        "titulo": "Calculadora de campo eléctrico y potencial de una carga puntual",
        "titulo_seo": "Campo eléctrico y potencial eléctrico de una carga puntual a una distancia",
        "categoria": "ciencia",
        "descripcion": "Calcula la intensidad del campo eléctrico (N/C) y el potencial (V) que crea una carga puntual a una distancia, en el vacío o en otro medio.",
        "palabras": ["campo electrico carga puntual", "intensidad de campo electrico", "potencial electrico formula", "calcular campo electrico", "campo electrico n/c", "potencial electrico carga puntual ejercicios"],
        "intro": "Pon la carga en microculombios (con signo menos si es negativa) y la distancia al punto. En el aire, deja la permitividad relativa en 1.",
        "campos": [
            {"id": "q", "etiqueta": "Carga", "valor": 2, "paso": "any", "unidad": "µC"},
            {"id": "r", "etiqueta": "Distancia al punto", "valor": 0.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "er", "etiqueta": "Permitividad relativa del medio", "valor": 1, "paso": "any", "min": 1},
        ],
        "calculo": r"""
if (!(v.r > 0)) return "Pon una distancia mayor que 0.";
if (!(v.er >= 1)) return "La permitividad relativa tiene que ser 1 o más (1 en el vacío o el aire, unos 80 en el agua).";
if (v.q === 0) return "Pon una carga distinta de 0.";
var k = 8.9875517923e9, q = v.q * 1e-6;
var E = k * Math.abs(q) / (v.er * v.r * v.r), V = k * q / (v.er * v.r);
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
return [["Intensidad del campo eléctrico (N/C)", g(E), "texto"], ["Potencial eléctrico (V)", g(V), "texto"],
        ["Sentido del campo", q > 0 ? "Hacia fuera de la carga (se aleja)" : "Hacia la carga (apunta a ella)", "texto"],
        ["Fuerza sobre un electrón en ese punto (N)", g(E * 1.602176634e-19), "texto"],
        ["Energía potencial de 1 µC en ese punto (J)", g(V * 1e-6), "texto"]];
""",
        "explicacion": """
<h2>Las fórmulas</h2>
<p>Una carga puntual q crea a su alrededor un campo eléctrico que disminuye con el cuadrado de la distancia, y un potencial que disminuye con la distancia:</p>
<code class="formula">E = k × |q| / (ε<sub>r</sub> × r²)<br>V = k × q / (ε<sub>r</sub> × r)<br>k = 8,98755·10⁹ N·m²/C²</code>
<p>ε<sub>r</sub> es la permitividad relativa del medio: 1 en el vacío (el aire, 1,0006, casi igual), unos 80 en el agua y entre 2 y 10 en plásticos y vidrios. El campo es un vector: si la carga es positiva apunta hacia fuera, y si es negativa, hacia la carga. El potencial es un número con signo.</p>
<h2>Ejemplo</h2>
<p>Una carga de 2 µC a 0,5 m en el aire: E = 8,98755·10⁹ × 2·10⁻⁶ / 0,25 = <strong>71.900 N/C</strong>, y V = 8,98755·10⁹ × 2·10⁻⁶ / 0,5 = 35.950 V.</p>
<h2>Cómo interpretarlo</h2>
<p>El campo es la fuerza que notaría una carga de 1 culombio puesta en ese punto: multiplicado por otra carga da la fuerza de Coulomb. El potencial es la energía por culombio: multiplicado por una carga da su energía potencial. Si hay varias cargas, los campos se suman como vectores y los potenciales como números.</p>
""",
        "faq": [
            ("¿Cuál es la fórmula del campo eléctrico de una carga puntual?", "E = k·q / r², con k = 8,99·10⁹ N·m²/C², la carga en culombios y la distancia en metros. Sale en N/C (o V/m, que es lo mismo)."),
            ("¿Qué diferencia hay entre campo y potencial eléctrico?", "El campo es un vector que indica la fuerza por unidad de carga; el potencial es un escalar que indica la energía por unidad de carga. El campo baja con 1/r² y el potencial con 1/r."),
            ("¿Por qué el campo es menor en el agua?", "Porque las moléculas del agua se orientan y apantallan la carga: su permitividad relativa es de unos 80, así que el campo es unas 80 veces menor que en el vacío."),
        ],
        "relacionadas": ["ley-coulomb", "carga-condensador-rc", "fuerza-gravitatoria", "campo-magnetico-solenoide"],
    },
    {
        "slug": "ley-de-dalton-presiones-parciales",
        "titulo": "Calculadora de la ley de Dalton: presiones parciales de una mezcla de gases",
        "titulo_seo": "Ley de Dalton: presión parcial de cada gas de una mezcla y fracción molar",
        "categoria": "ciencia",
        "descripcion": "Calcula la fracción molar y la presión parcial de cada gas de una mezcla de hasta cuatro gases con la ley de Dalton, a partir de la presión total.",
        "palabras": ["ley de dalton", "presiones parciales", "ley de dalton ejercicios", "presion parcial de un gas", "fraccion molar presion parcial", "presion parcial oxigeno"],
        "intro": "Pon la presión total en la unidad que quieras (atm, bar, kPa, mmHg): las presiones parciales salen en la misma. Las cantidades pueden ser moles, gramos convertidos a moles o porcentajes en volumen.",
        "campos": [
            {"id": "pt", "etiqueta": "Presión total de la mezcla", "valor": 1, "paso": "any", "min": 0},
            {"id": "n1", "etiqueta": "Moles o % del gas 1", "valor": 78, "paso": "any", "min": 0},
            {"id": "n2", "etiqueta": "Moles o % del gas 2", "valor": 21, "paso": "any", "min": 0},
            {"id": "n3", "etiqueta": "Moles o % del gas 3", "valor": 1, "paso": "any", "min": 0},
            {"id": "n4", "etiqueta": "Moles o % del gas 4 (opcional)", "valor": 0, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.pt > 0)) return "Pon la presión total.";
var n = [v.n1, v.n2, v.n3, v.n4];
if (n.some(function (x) { return x < 0; })) return "Las cantidades no pueden ser negativas.";
var tot = n.reduce(function (a, b) { return a + b; }, 0);
if (!(tot > 0)) return "Pon la cantidad de al menos un gas.";
var r = [];
n.forEach(function (x, i) { if (x > 0) { r.push(["Presión parcial del gas " + (i + 1), x / tot * v.pt, "num"]); } });
n.forEach(function (x, i) { if (x > 0) { r.push(["Fracción molar del gas " + (i + 1), x / tot * 100, "pct"]); } });
r.push(["Cantidad total (moles o %)", tot, "num"]);
return r;
""",
        "explicacion": """
<h2>La ley de Dalton</h2>
<p>En una mezcla de gases que no reaccionan entre sí, cada gas ejerce la presión que tendría si ocupara él solo todo el recipiente (su presión parcial), y la presión total es la suma de todas:</p>
<code class="formula">P<sub>total</sub> = P₁ + P₂ + P₃ + …<br>P<sub>i</sub> = x<sub>i</sub> × P<sub>total</sub>&nbsp;&nbsp;&nbsp;x<sub>i</sub> = n<sub>i</sub> / n<sub>total</sub></code>
<p>x<sub>i</sub> es la fracción molar: los moles de ese gas entre los moles totales. En gases ideales, el porcentaje en volumen es igual a la fracción molar, por eso puedes poner porcentajes.</p>
<h2>Ejemplo</h2>
<p>El aire seco tiene un 78 % de nitrógeno, un 21 % de oxígeno y un 1 % de argón. A 1 atm, la presión parcial del oxígeno es 0,21 × 1 = <strong>0,21 atm</strong>; la del nitrógeno, 0,78 atm, y la del argón, 0,01 atm.</p>
<h2>Cómo interpretarlo</h2>
<p>La presión parcial es la que cuenta para respirar, para la solubilidad de un gas (ley de Henry) y para las reacciones. En buceo, al bajar a 10 m la presión total se duplica a 2 bar y el oxígeno del aire pasa a 0,42 bar; por encima de 1,4–1,6 bar de oxígeno hay riesgo de toxicidad. Si recoges un gas sobre agua, resta la presión de vapor del agua a la presión total.</p>
""",
        "faq": [
            ("¿Qué dice la ley de Dalton?", "Que la presión total de una mezcla de gases es la suma de las presiones parciales de cada gas, y que cada presión parcial es la fracción molar del gas por la presión total."),
            ("¿Cuál es la presión parcial del oxígeno en el aire?", "Unas 0,21 atm (21,2 kPa) a nivel del mar. A 3.000 m de altitud baja a unas 0,14 atm, aunque el porcentaje sigue siendo el 21 %."),
            ("¿Puedo poner gramos en vez de moles?", "No directamente: divide los gramos de cada gas entre su masa molar para tener moles. Si pones gramos, los gases ligeros saldrían con menos presión de la real."),
        ],
        "relacionadas": ["ley-gases-ideales", "ley-de-henry-solubilidad", "molalidad-fraccion-molar", "presion-atmosferica-altitud"],
    },
    {
        "slug": "movimiento-armonico-simple",
        "titulo": "Calculadora de movimiento armónico simple (MAS)",
        "titulo_seo": "Movimiento armónico simple: posición, velocidad y aceleración en un instante",
        "categoria": "ciencia",
        "descripcion": "Calcula la posición, la velocidad y la aceleración de un movimiento armónico simple en cualquier instante según la amplitud, el periodo y la fase.",
        "palabras": ["movimiento armonico simple calculadora", "mas posicion velocidad aceleracion", "ecuacion mas x(t)", "velocidad maxima mas", "frecuencia angular", "fase inicial mas"],
        "intro": "Pon la amplitud, el periodo o la frecuencia, la fase inicial y el instante en el que quieres conocer el movimiento. Se usa la ecuación x(t) = A · cos(ω·t + φ).",
        "campos": [
            {"id": "a", "etiqueta": "Amplitud", "valor": 0.1, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "modo", "etiqueta": "Dato que conoces", "tipo": "opciones", "valor": "T", "opciones": [("T", "El periodo (s)"), ("f", "La frecuencia (Hz)"), ("w", "La frecuencia angular (rad/s)")]},
            {"id": "d", "etiqueta": "Periodo (s)", "valor": 2, "paso": "any", "min": 0, "segun": {"modo": {"T": "Periodo (s)", "f": "Frecuencia (Hz)", "w": "Frecuencia angular (rad/s)"}}},
            {"id": "fi", "etiqueta": "Fase inicial", "valor": 0, "paso": "any", "unidad": "grados"},
            {"id": "t", "etiqueta": "Instante", "valor": 0.25, "paso": "any", "unidad": "s"},
        ],
        "calculo": r"""
if (!(v.a > 0)) return "Pon una amplitud mayor que 0.";
if (!(v.d > 0)) return "Pon un periodo, una frecuencia o una frecuencia angular mayor que 0.";
var w = v.modo === "T" ? 2 * Math.PI / v.d : (v.modo === "f" ? 2 * Math.PI * v.d : v.d);
var fase = w * v.t + (v.fi || 0) * Math.PI / 180;
var x = v.a * Math.cos(fase), vel = -v.a * w * Math.sin(fase), ac = -w * w * x;
function lim(z) { return Math.abs(z) < 1e-12 ? 0 : z; }
return [["Posición x (m)", lim(x), "num"],
        ["Velocidad (m/s)", lim(vel), "num"],
        ["Aceleración (m/s²)", lim(ac), "num"],
        ["Velocidad máxima (m/s)", v.a * w, "num"],
        ["Aceleración máxima (m/s²)", v.a * w * w, "num"],
        ["Frecuencia angular ω (rad/s)", w, "num"],
        ["Periodo (s)", 2 * Math.PI / w, "num"],
        ["Frecuencia (Hz)", w / (2 * Math.PI), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un movimiento armónico simple el cuerpo oscila alrededor de su posición de equilibrio y la aceleración es siempre proporcional a la distancia y de sentido contrario. Sus ecuaciones son:</p>
<code class="formula">x(t) = A · cos(ω·t + φ)<br>v(t) = −A · ω · sen(ω·t + φ)<br>a(t) = −ω² · x(t)<br>ω = 2π / T = 2π · f</code>
<p>A es la amplitud, ω la frecuencia angular, T el periodo, f la frecuencia y φ la fase inicial (en la calculadora, en grados). La velocidad máxima, A·ω, se alcanza al pasar por el centro; la aceleración máxima, A·ω², en los extremos.</p>
<h2>Ejemplo</h2>
<p>Con A = 0,1 m, T = 2 s (ω = π rad/s) y φ = 0, en t = 0,25 s la fase es π/4: x = 0,1 · cos 45° = <strong>0,0707 m</strong>, v = −0,1 · π · sen 45° = −0,222 m/s y a = −π² · 0,0707 = −0,698 m/s².</p>
<h2>Cómo interpretarlo</h2>
<p>El signo indica el sentido: una velocidad negativa significa que el cuerpo se mueve hacia valores de x más pequeños. Algunos libros escriben la ecuación con seno, x = A · sen(ω·t + φ); es el mismo movimiento con la fase desplazada 90°, así que si tu problema usa seno, resta 90° a su fase inicial antes de ponerla aquí.</p>
""",
        "faq": [
            ("¿Dónde es máxima la velocidad en un MAS?", "En la posición de equilibrio (x = 0). En los extremos la velocidad es cero y la aceleración es máxima."),
            ("¿Qué es la fase inicial?", "El ángulo que indica dónde está el cuerpo en t = 0. Con coseno y φ = 0 empieza en el extremo positivo (x = A)."),
            ("¿Cómo paso de frecuencia a frecuencia angular?", "Multiplica por 2π: una frecuencia de 1 Hz equivale a 6,28 rad/s."),
        ],
        "relacionadas": ["oscilador-masa-muelle", "periodo-pendulo", "ondas-estacionarias-cuerda", "energia-potencial-elastica-muelle"],
    },
    {
        "slug": "poleas-polipasto-fuerza",
        "titulo": "Calculadora de poleas y polipastos: fuerza para levantar un peso",
        "titulo_seo": "Fuerza necesaria para levantar un peso con poleas o un polipasto",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza que hay que hacer para levantar un peso con una polea, una polea móvil o un polipasto, con el rozamiento, y cuánta cuerda hay que tirar.",
        "palabras": ["calculo poleas fuerza", "polipasto ventaja mecanica", "fuerza polea movil", "cuanta fuerza con un polipasto", "sistema de poleas ejercicios", "ventaja mecanica poleas"],
        "intro": "Pon el peso que quieres levantar y cuántos tramos de cuerda sostienen la polea de la carga (en un polipasto, suelen coincidir con el número de poleas). El rendimiento de cada polea tiene en cuenta el rozamiento.",
        "campos": [
            {"id": "m", "etiqueta": "Peso de la carga", "valor": 100, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "n", "etiqueta": "Tramos de cuerda que sostienen la carga", "valor": 4, "paso": 1, "min": 1, "max": 12,
             "ayuda": "1 con una polea fija, 2 con una polea móvil, 4 con un polipasto de 4 poleas."},
            {"id": "ef", "etiqueta": "Rendimiento de cada polea", "valor": 95, "paso": "any", "min": 1, "max": 100, "unidad": "%",
             "ayuda": "95 % con rodamientos, 90 % con casquillos, 100 % para el caso ideal de los ejercicios."},
            {"id": "h", "etiqueta": "Altura que quieres subir la carga", "valor": 2, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
if (!(v.m > 0)) return "Pon el peso de la carga.";
if (!(v.n >= 1 && v.n <= 12)) return "Pon entre 1 y 12 tramos de cuerda.";
if (!(v.ef > 0 && v.ef <= 100)) return "El rendimiento de cada polea tiene que estar entre 1 y 100 %.";
var n = Math.round(v.n), w = v.m * 9.81, ideal = w / n, eta = Math.pow(v.ef / 100, n), real = ideal / eta;
var r = [["Fuerza ideal, sin rozamiento (N)", ideal, "num"], ["Fuerza real con rozamiento (N)", real, "num"],
         ["Fuerza real en kilos (kgf)", real / 9.81, "num"], ["Ventaja mecánica real", w / real, "num"], ["Rendimiento total", eta * 100, "pct"]];
if (v.h > 0) { r.push(["Cuerda que hay que tirar (m)", v.h * n, "num"]); r.push(["Trabajo que haces (J)", real * v.h * n, "int"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En un sistema de poleas, el peso se reparte entre los tramos de cuerda que sostienen la polea de la carga. Con <strong>n tramos</strong>, cada uno aguanta una enésima parte del peso, así que la fuerza ideal es el peso dividido entre n. A cambio, hay que tirar n veces más cuerda de lo que sube la carga: el trabajo es el mismo.</p>
<code class="formula">F ideal = m × g ÷ n<br>F real = F ideal ÷ rendimiento<sup>n</sup><br>cuerda = altura × n</code>
<p>Cada polea pierde algo por rozamiento. Se toma una polea por cada tramo, como en un polipasto normal, y el rendimiento total es el de cada polea elevado al número de poleas.</p>
<h2>Ejemplo</h2>
<p>Para subir 100 kg (981 N) con un polipasto de 4 tramos, la fuerza ideal es 981 ÷ 4 = 245 N (25 kgf). Con poleas del 95 %, el rendimiento total es 0,95⁴ = 0,81, y la fuerza real sube a <strong>301 N, unos 31 kgf</strong>. Para subirlo 2 m hay que tirar 8 m de cuerda.</p>
<h2>Cómo interpretarlo</h2>
<p>Una polea fija sola (1 tramo) no reduce la fuerza: solo cambia la dirección del tirón. Con muchas poleas el rozamiento acumulado se come parte de la ventaja, por eso los polipastos de cuerda rara vez pasan de 6 u 8 tramos. Comprueba siempre la carga máxima de la cuerda, las poleas y el punto de anclaje.</p>
""",
        "faq": [
            ("¿Cuánta fuerza se ahorra con una polea móvil?", "La mitad, en el caso ideal: una polea móvil reparte el peso entre 2 tramos de cuerda. Con rozamiento, algo menos."),
            ("¿Qué es la ventaja mecánica de un polipasto?", "Las veces que multiplica tu fuerza. En el caso ideal es igual al número de tramos de cuerda que sostienen la carga."),
            ("¿Por qué hay que tirar más cuerda con un polipasto?", "Porque el trabajo (fuerza por distancia) se conserva: si haces 4 veces menos fuerza, tienes que tirar 4 veces más cuerda."),
        ],
        "relacionadas": ["plano-inclinado-rozamiento", "momento-de-fuerza", "trabajo-y-potencia-fisica", "relacion-transmision-engranajes"],
    },
    {
        "slug": "calor-combustion-combustibles",
        "titulo": "Calculadora del calor de combustión de un combustible",
        "titulo_seo": "Energía que libera quemar un combustible: poder calorífico y masa",
        "categoria": "ciencia",
        "descripcion": "Calcula la energía que libera quemar butano, propano, gasolina, gasóleo, leña, pellets o hidrógeno según la masa y su poder calorífico, en MJ, kWh y kcal.",
        "palabras": ["calor de combustion", "energia combustion combustible", "poder calorifico inferior", "cuanta energia da un kilo de butano", "q = m pci", "kwh por kilo de combustible"],
        "intro": "Elige el combustible y pon cuántos kilos se queman. Si conoces su poder calorífico, ponlo para usarlo en lugar del valor de referencia. El rendimiento es lo que aprovecha la caldera, la estufa o el motor.",
        "campos": [
            {"id": "c", "etiqueta": "Combustible", "tipo": "opciones", "valor": "45.6",
             "opciones": [("45.6", "Butano (45,6 MJ/kg)"), ("46.4", "Propano (46,4 MJ/kg)"), ("47.1", "Gas natural (47,1 MJ/kg)"),
                          ("43.4", "Gasolina (43,4 MJ/kg)"), ("42.8", "Gasóleo (42,8 MJ/kg)"), ("26.8", "Etanol (26,8 MJ/kg)"),
                          ("120", "Hidrógeno (120 MJ/kg)"), ("29", "Carbón de hulla (29 MJ/kg)"), ("29.5", "Carbón vegetal (29,5 MJ/kg)"),
                          ("17.5", "Pellets de madera (17,5 MJ/kg)"), ("15", "Leña seca, 20 % de humedad (15 MJ/kg)")]},
            {"id": "pci", "etiqueta": "Poder calorífico propio (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "MJ/kg"},
            {"id": "m", "etiqueta": "Masa de combustible", "valor": 12.5, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "ren", "etiqueta": "Rendimiento del aparato", "valor": 100, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.m > 0)) return "Pon cuántos kilos de combustible se queman.";
if (!(v.ren > 0) || v.ren > 100) return "El rendimiento tiene que estar entre 1 y 100 %.";
var pci = v.pci > 0 ? v.pci : Number(v.c), mj = pci * v.m, util = mj * v.ren / 100;
return [["Energía liberada (MJ)", mj, "num"], ["Energía liberada (kWh)", mj / 3.6, "num"], ["Energía liberada (kcal)", mj * 238.846, "int"],
        ["Energía aprovechada (kWh)", util / 3.6, "num"], ["Poder calorífico usado (MJ/kg)", pci, "num"],
        ["Agua que calentaría de 15 a 60 °C (litros)", util * 1e6 / (4186 * 45), "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El calor de combustión es la energía que se libera al quemar por completo un combustible. Se calcula multiplicando la masa por su <strong>poder calorífico inferior (PCI)</strong>, que es la energía útil cuando el vapor de agua de los humos sale sin condensar, como en casi todas las estufas, motores y calderas normales.</p>
<code class="formula">Q (MJ) = masa (kg) × PCI (MJ/kg)<br>1 kWh = 3,6 MJ · 1 MJ = 238,85 kcal</code>
<p>Los valores de referencia son medias habituales de las tablas técnicas: varían un poco según la composición de cada combustible y, en la leña, sobre todo según la humedad. La energía aprovechada aplica el rendimiento del aparato, y el último resultado dice cuántos litros de agua podrías calentar de 15 a 60 °C con ella (4.186 J por kilo y grado).</p>
<h2>Ejemplo</h2>
<p>Una bombona de butano de 12,5 kg: 12,5 × 45,6 = <strong>570 MJ</strong>, que son unos 158 kWh. Si se aprovechara todo, bastarían para calentar unos 3.000 litros de agua de 15 a 60 °C; con un calentador que rinda el 85 %, unos 2.570 litros.</p>
<h2>Cómo interpretarlo</h2>
<p>El poder calorífico superior (PCS) es entre un 5 y un 10 % mayor porque incluye el calor de condensar el vapor de agua de los humos; solo lo aprovechan las calderas de condensación. Para comparar combustibles por precio, divide lo que cuesta cada kilo entre los kWh que da.</p>
""",
        "faq": [
            ("¿Cuánta energía tiene una bombona de butano?", "Una bombona normal de 12,5 kg tiene unos 570 MJ, es decir, unos 158 kWh de calor."),
            ("¿Qué diferencia hay entre poder calorífico inferior y superior?", "El superior cuenta también el calor que se recupera al condensar el vapor de agua de los humos. El inferior no lo cuenta, y es el que se usa para estufas, motores y calderas normales."),
            ("¿Qué combustible da más energía por kilo?", "El hidrógeno, con unos 120 MJ/kg, casi el triple que el gas natural, el butano o la gasolina. Pero por litro ocupa mucho más, porque es muy ligero."),
        ],
        "relacionadas": ["lena-poder-calorifico", "ley-de-hess-entalpia", "calor-especifico", "julios-a-calorias-kwh"],
    },
    {
        "slug": "potencia-salto-agua-hidraulica",
        "titulo": "Calculadora de potencia de un salto de agua o una microturbina",
        "titulo_seo": "Potencia hidráulica de un salto de agua según el caudal y la altura",
        "categoria": "ciencia",
        "descripcion": "Calcula la potencia y la energía que da un salto de agua, un molino o una microturbina según el caudal, la altura del salto y el rendimiento.",
        "palabras": ["potencia salto de agua", "potencia hidraulica caudal altura", "microturbina potencia", "p = rho g q h", "cuantos kw da un salto de agua", "minicentral hidroelectrica potencia"],
        "intro": "Pon el caudal de agua, la altura del salto (desde donde se toma el agua hasta la turbina) y el rendimiento del conjunto. Una microturbina con su generador aprovecha del 50 al 80 % de la energía del agua.",
        "campos": [
            {"id": "q", "etiqueta": "Caudal de agua", "valor": 20, "paso": "any", "min": 0, "unidad": "litros por segundo"},
            {"id": "h", "etiqueta": "Altura del salto", "valor": 15, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ren", "etiqueta": "Rendimiento de la turbina y el generador", "valor": 65, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "hd", "etiqueta": "Horas de funcionamiento al día", "valor": 24, "paso": "any", "min": 0, "max": 24, "unidad": "h"},
        ],
        "calculo": r"""
if (!(v.q > 0)) return "Pon el caudal de agua.";
if (!(v.h > 0)) return "Pon la altura del salto.";
if (!(v.ren > 0) || v.ren > 100) return "El rendimiento tiene que estar entre 1 y 100 %.";
if (!(v.hd >= 0) || v.hd > 24) return "Las horas al día tienen que estar entre 0 y 24.";
var bruta = 1000 * 9.81 * (v.q / 1000) * v.h, util = bruta * v.ren / 100, dia = util * v.hd / 1000;
return [["Potencia eléctrica útil (W)", util, "int"], ["Potencia útil (kW)", util / 1000, "num"], ["Potencia bruta del agua (kW)", bruta / 1000, "num"],
        ["Energía al día (kWh)", dia, "num"], ["Energía al año (kWh)", dia * 365, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El agua que cae pierde energía potencial. Cada segundo pasa una masa de agua igual al caudal (1 litro pesa 1 kg), y la potencia es esa energía por segundo:</p>
<code class="formula">P (W) = ρ × g × Q × H × η<br>ρ = 1.000 kg/m³ · g = 9,81 m/s² · Q en m³/s · H en metros</code>
<p>η es el rendimiento de todo el conjunto: pérdidas en la tubería, la turbina y el generador. Las grandes centrales llegan al 90 %; una microturbina doméstica suele quedarse entre el 50 y el 75 %. La altura que cuenta es el <strong>salto neto</strong>: si la tubería es larga o estrecha, pierde parte de la altura por rozamiento.</p>
<h2>Ejemplo</h2>
<p>20 litros por segundo con un salto de 15 m: 1.000 × 9,81 × 0,02 × 15 = 2.943 W de potencia bruta. Con un rendimiento del 65 %, quedan <strong>1.913 W</strong>, unos 45,9 kWh al día si funciona las 24 horas.</p>
<h2>Cómo interpretarlo</h2>
<p>Lo importante es el caudal en la época seca, no el de invierno: ese es el que tendrás todo el año. Aprovechar el agua de un río o arroyo para producir energía necesita una concesión de la confederación hidrográfica.</p>
""",
        "faq": [
            ("¿Cuánta potencia da un salto de agua de 10 metros?", "Por cada litro por segundo, unos 98 W brutos; con un rendimiento del 65 %, unos 64 W. Con 50 l/s serían unos 3,2 kW."),
            ("¿Qué es más importante, el caudal o la altura?", "Los dos cuentan igual en la fórmula: duplicar la altura o duplicar el caudal duplica la potencia. Pero con más altura la turbina y la tubería son más pequeñas y baratas."),
            ("¿Cómo se mide el caudal de un arroyo?", "Con un cubo y un cronómetro si es pequeño, o midiendo la sección y la velocidad del agua con un flotador si es más grande."),
        ],
        "relacionadas": ["caudal-arroyo-flotador", "trabajo-y-potencia-fisica", "ecuacion-bernoulli", "presion-hidrostatica"],
    },
    {
        "slug": "calor-conduccion-pared-fourier",
        "titulo": "Calculadora de calor por conducción en una pared (ley de Fourier)",
        "titulo_seo": "Calor que pasa por una pared o un cristal por conducción: ley de Fourier",
        "categoria": "ciencia",
        "descripcion": "Calcula el calor que atraviesa una pared, un cristal o un aislante por conducción según el material, el grosor, la superficie y la diferencia de temperatura.",
        "palabras": ["ley de fourier conduccion", "calor por conduccion pared", "flujo de calor q = k a dt / e", "perdidas de calor por una pared", "conductividad termica calculo", "transmitancia termica u"],
        "intro": "Elige el material o pon su conductividad, el grosor de la capa, la superficie y las temperaturas a cada lado. El cálculo es para una sola capa de material, sin contar el aire pegado a las superficies.",
        "campos": [
            {"id": "mat", "etiqueta": "Material", "tipo": "opciones", "valor": "0.85",
             "opciones": [("0.85", "Ladrillo macizo (0,85 W/m·K)"), ("0.49", "Ladrillo hueco (0,49 W/m·K)"), ("1.65", "Hormigón armado (1,65 W/m·K)"),
                          ("2.8", "Piedra granito (2,8 W/m·K)"), ("1", "Vidrio (1 W/m·K)"), ("0.13", "Madera de pino (0,13 W/m·K)"),
                          ("0.4", "Yeso (0,4 W/m·K)"), ("0.035", "Lana mineral o poliestireno (0,035 W/m·K)"), ("50", "Acero (50 W/m·K)"),
                          ("230", "Aluminio (230 W/m·K)")]},
            {"id": "k", "etiqueta": "Conductividad propia (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "W/m·K"},
            {"id": "e", "etiqueta": "Grosor", "valor": 12, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "a", "etiqueta": "Superficie", "valor": 10, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "ti", "etiqueta": "Temperatura en un lado (dentro)", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "te", "etiqueta": "Temperatura en el otro lado (fuera)", "valor": 5, "paso": "any", "unidad": "°C"},
            {"id": "t", "etiqueta": "Horas", "valor": 24, "paso": "any", "min": 0, "unidad": "h"},
        ],
        "calculo": r"""
var k = v.k > 0 ? v.k : Number(v.mat);
if (!(v.e > 0)) return "Pon el grosor del material.";
if (!(v.a > 0)) return "Pon la superficie.";
var dt = Math.abs(v.ti - v.te), u = k / (v.e / 100), w = u * v.a * dt;
return [["Calor que pasa (W)", w, "int"], ["Calor por metro cuadrado (W/m²)", u * dt, "num"], ["Transmitancia de la capa, U (W/m²·K)", u, "num"],
        ["Resistencia térmica, R (m²·K/W)", 1 / u, "num"], ["Energía en ese tiempo (kWh)", w * (v.t > 0 ? v.t : 0) / 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La ley de Fourier dice que el calor que atraviesa una capa de material es proporcional a su conductividad, a la superficie y a la diferencia de temperatura, e inversamente proporcional al grosor:</p>
<code class="formula">Q (W) = k × A × (T₁ − T₂) ÷ e<br>U = k ÷ e · R = e ÷ k</code>
<p>k es la conductividad térmica del material (W/m·K), A la superficie en m² y e el grosor en metros. La transmitancia U dice cuántos vatios pasan por cada m² y cada grado de diferencia; la resistencia R es su inversa. Los valores de conductividad son de referencia para materiales secos; cada producto concreto tiene el suyo en su ficha técnica.</p>
<h2>Ejemplo</h2>
<p>10 m² de ladrillo macizo de 12 cm con 20 °C dentro y 5 °C fuera: U = 0,85 ÷ 0,12 = 7,08 W/m²·K, y Q = 7,08 × 10 × 15 = <strong>1.063 W</strong>. En 24 horas son unos 25,5 kWh.</p>
<h2>Cómo interpretarlo</h2>
<p>Una pared real pierde algo menos, porque las capas de aire en contacto con cada cara también aíslan (en la normativa se suman unos 0,17 m²·K/W en un muro exterior) y porque suele tener varias capas. Si tienes varias capas, suma sus resistencias R y luego haz U = 1 ÷ R total. Fíjate en lo que aísla una capa de lana mineral: 5 cm equivalen a más de un metro de ladrillo macizo.</p>
""",
        "faq": [
            ("¿Qué es la conductividad térmica?", "Lo bien que un material deja pasar el calor: los vatios que atraviesan un metro cuadrado de un metro de grosor con un grado de diferencia. Cuanto más baja, mejor aísla."),
            ("¿Cuánto calor pierde una ventana?", "Un vidrio simple de 4 mm deja pasar mucho, pero el aire pegado a sus caras lo frena: en la práctica tiene una U de unos 5,7 W/m²·K. Un doble acristalamiento con cámara baja a 2,5–3 y uno bajo emisivo, a menos de 1,5."),
            ("¿Cómo se calculan varias capas?", "Calcula la resistencia R = grosor ÷ conductividad de cada capa, súmalas y haz U = 1 ÷ R total. El calor que pasa es U × superficie × diferencia de temperatura."),
        ],
        "relacionadas": ["ley-enfriamiento-newton", "radiacion-stefan-boltzmann", "dilatacion-termica", "calor-especifico"],
    },
    {
        "slug": "fuerza-viento-superficie-toldo",
        "titulo": "Calculadora de la fuerza del viento sobre un toldo, una valla o un cartel",
        "titulo_seo": "Fuerza que hace el viento sobre un toldo, una lona o un cartel según la velocidad",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza que hace el viento sobre un toldo, una lona, una valla o un cartel según la velocidad del viento, la superficie y la forma.",
        "palabras": ["fuerza del viento sobre una superficie", "presion del viento formula", "fuerza viento toldo", "carga de viento lona", "cuanto empuja el viento", "fuerza viento cartel valla"],
        "intro": "Pon la velocidad del viento (la de las rachas, que es la que tira), la superficie que le da de frente y qué tipo de superficie es. El resultado es la fuerza que tendrán que aguantar los anclajes.",
        "campos": [
            {"id": "vel", "etiqueta": "Velocidad del viento", "valor": 50, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la velocidad", "tipo": "opciones", "valor": "kmh",
             "opciones": [("kmh", "km/h"), ("ms", "m/s"), ("kn", "Nudos")]},
            {"id": "a", "etiqueta": "Superficie que da al viento", "valor": 10, "paso": "any", "min": 0, "unidad": "m²"},
            {"id": "cf", "etiqueta": "Tipo de superficie", "tipo": "opciones", "valor": "1.2",
             "opciones": [("1.2", "Lona, cartel o placa plana de frente al viento (Cf 1,2)"), ("0.8", "Toldo inclinado o lona con el viento algo de lado (Cf 0,8)"),
                          ("0.6", "Malla de ocultación o cortavientos con huecos (Cf 0,6)")]},
        ],
        "calculo": r"""
if (!(v.vel > 0)) return "Pon la velocidad del viento.";
if (!(v.a > 0)) return "Pon la superficie en metros cuadrados.";
var ms = v.u === "kmh" ? v.vel / 3.6 : (v.u === "kn" ? v.vel * 0.514444 : v.vel);
var q = 0.5 * 1.225 * ms * ms, cf = Number(v.cf), F = q * cf * v.a;
return [["Fuerza total del viento (N)", F, "int"], ["Equivale a colgar un peso de (kg)", F / 9.81, "int"],
        ["Fuerza por metro cuadrado (kg/m²)", q * cf / 9.81, "num"], ["Presión dinámica del viento (Pa)", q, "num"],
        ["Velocidad (m/s)", ms, "num"], ["Velocidad (km/h)", ms * 3.6, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El viento que choca contra una superficie la empuja con una fuerza que crece con el <strong>cuadrado de la velocidad</strong>. Primero se calcula la presión dinámica del aire y luego se multiplica por la superficie y por un coeficiente de forma:</p>
<code class="formula">q = ½ × ρ × v²  (ρ = 1,225 kg/m³, aire a nivel del mar y 15 °C)<br>F = q × Cf × superficie</code>
<p>El coeficiente de fuerza <strong>Cf</strong> depende de la forma: una placa plana de frente al viento tiene un valor de alrededor de 1,2; si la superficie está inclinada o el viento le llega de lado, empuja menos, y una malla con huecos deja pasar parte del aire. Para pasar la fuerza a kilos (kilopondios) se divide entre 9,81.</p>
<h2>Ejemplo</h2>
<p>Una racha de 50 km/h son 13,9 m/s. La presión dinámica es ½ × 1,225 × 13,9² = 118 Pa. Sobre una lona plana de 10 m²: 118 × 1,2 × 10 = <strong>1.418 N</strong>, como colgar unos 145 kg de los anclajes. A 100 km/h la fuerza es cuatro veces mayor: unos 580 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación física, no un cálculo de estructura: la fuerza real depende de la altura, de los edificios de alrededor y de las rachas, que pueden doblar la velocidad media. Para instalaciones fijas, el Código Técnico de la Edificación (documento DB SE-AE) fija cómo calcular la acción del viento; consulta a un técnico si la estructura puede caer sobre personas.</p>
""",
        "faq": [
            ("¿Cuánta fuerza hace el viento sobre un toldo?", "Sobre un toldo de 3 × 2,5 m de frente al viento, una racha de 40 km/h empuja con unos 68 kg y una de 60 km/h, con unos 155 kg."),
            ("¿Con cuánto viento hay que recoger el toldo?", "Los fabricantes suelen indicar la clase de resistencia al viento del toldo; muchos toldos de brazos solo aguantan vientos moderados, de unos 30–40 km/h. Ante la duda, recógelo cuando sopla racheado."),
            ("¿Por qué una racha el doble de fuerte hace tanto daño?", "Porque la fuerza va con el cuadrado de la velocidad: el doble de velocidad empuja cuatro veces más."),
        ],
        "relacionadas": ["presion-fuerza-area", "ecuacion-bernoulli", "momento-de-fuerza", "segunda-ley-newton"],
    },
    {
        "slug": "carga-nieve-tejado-peso",
        "titulo": "Calculadora del peso de la nieve sobre un tejado",
        "titulo_seo": "Cuánto pesa la nieve sobre un tejado según el espesor y el tipo de nieve",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto pesa la nieve acumulada sobre un tejado, una pérgola o un invernadero según el espesor y si es nieve en polvo, asentada, húmeda o hielo.",
        "palabras": ["peso de la nieve en un tejado", "cuanto pesa la nieve", "carga de nieve kg/m2", "densidad de la nieve", "peso nieve humeda", "nieve sobre pergola peso"],
        "intro": "Pon el espesor de la nieve, de qué tipo es y, si quieres el peso total, la superficie del tejado. La nieve húmeda puede pesar cuatro veces más que la recién caída con el mismo espesor.",
        "campos": [
            {"id": "e", "etiqueta": "Espesor de la nieve", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "d", "etiqueta": "Tipo de nieve", "tipo": "opciones", "valor": "400",
             "opciones": [("100", "Nieve en polvo recién caída (unos 100 kg/m³)"), ("250", "Nieve asentada de unos días (unos 250 kg/m³)"),
                          ("400", "Nieve húmeda o pesada (unos 400 kg/m³)"), ("550", "Nieve muy húmeda o empapada de lluvia (unos 550 kg/m³)"), ("900", "Hielo (unos 900 kg/m³)")]},
            {"id": "a", "etiqueta": "Superficie del tejado (opcional)", "valor": 80, "paso": "any", "min": 0, "unidad": "m²"},
        ],
        "calculo": r"""
if (!(v.e > 0)) return "Pon el espesor de la nieve en centímetros.";
var kgm2 = v.e / 100 * Number(v.d);
var r = [["Peso por metro cuadrado (kg/m²)", kgm2, "num"], ["Carga (kN/m²)", kgm2 * 9.81 / 1000, "num"]];
if (v.a > 0) { r.push(["Peso total sobre el tejado (kg)", kgm2 * v.a, "int"]); r.push(["Equivale a personas de 75 kg", kgm2 * v.a / 75, "int"]); }
r.push(["Agua que da al derretirse (litros/m²)", kgm2, "num"]);
if (kgm2 >= 100) r.push(["Aviso", "Es mucha carga para pérgolas, invernaderos, naves ligeras y tejados en mal estado", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El peso de la nieve es su volumen por su densidad. Por cada metro cuadrado de tejado, el volumen es el espesor en metros:</p>
<code class="formula">kg/m² = espesor (m) × densidad de la nieve (kg/m³)<br>kN/m² = kg/m² × 9,81 ÷ 1.000</code>
<p>La densidad cambia mucho: la nieve en polvo recién caída tiene mucho aire (unos 50–150 kg/m³), al asentarse se compacta (200–300 kg/m³), la nieve húmeda llega a 400–500 kg/m³ y el hielo a unos 900. Como la nieve que se derrite es agua, los kilos por metro cuadrado coinciden con los litros por metro cuadrado de agua.</p>
<h2>Ejemplo</h2>
<p>30 cm de nieve húmeda pesan 0,30 × 400 = <strong>120 kg/m²</strong> (1,18 kN/m²). Sobre un tejado de 80 m² son 9.600 kg, el peso de unas 128 personas.</p>
<h2>Cómo interpretarlo</h2>
<p>La carga de nieve que tiene que aguantar un edificio la fija el Código Técnico de la Edificación (documento DB SE-AE) según la zona y la altitud; esta calculadora te dice lo que pesa la nieve que tienes, no lo que aguanta tu tejado. Si llueve sobre la nieve, el peso sube mucho sin que cambie el espesor. No subas al tejado a quitar nieve: hazlo desde el suelo con un rastrillo de mango largo o llama a profesionales.</p>
""",
        "faq": [
            ("¿Cuánto pesa un metro cúbico de nieve?", "Entre 100 kg si es nieve en polvo recién caída y 400–500 kg si es nieve húmeda. Un metro cúbico de hielo pesa unos 900 kg."),
            ("¿Cuánto pesan 10 cm de nieve en un tejado?", "De 10 a 40 kg por metro cuadrado, según lo húmeda que esté."),
            ("¿Cuántos litros de agua son 10 cm de nieve?", "Con nieve recién caída, unos 10 litros por metro cuadrado: la regla habitual es que 1 cm de nieve da 1 litro de agua por metro cuadrado."),
        ],
        "relacionadas": ["presion-fuerza-area", "densidad-mezcla-liquidos", "fusion-hielo-agua-mezcla", "calor-latente"],
    },
    {
        "slug": "energia-impacto-caida-objeto",
        "titulo": "Calculadora de la energía y la fuerza de impacto de un objeto que cae",
        "titulo_seo": "Fuerza de impacto de un objeto que cae desde una altura: energía y velocidad",
        "categoria": "ciencia",
        "descripcion": "Calcula la velocidad, la energía y la fuerza media de impacto de un objeto que cae desde una altura según su masa y lo que se frena al chocar.",
        "palabras": ["fuerza de impacto caida", "energia de un objeto que cae", "con que fuerza cae un objeto", "velocidad caida libre altura", "fuerza impacto formula", "kilos de impacto caida"],
        "intro": "Pon la masa del objeto, la altura desde la que cae y cuánto se hunde o se deforma al chocar. Cuanto más corta es la frenada, mayor es la fuerza del golpe. No se tiene en cuenta el rozamiento del aire.",
        "campos": [
            {"id": "m", "etiqueta": "Masa del objeto", "valor": 1, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "h", "etiqueta": "Altura de la caída", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "d", "etiqueta": "Distancia de frenado al chocar", "valor": 1, "paso": "any", "min": 0, "unidad": "cm",
             "ayuda": "Lo que se hunde o se deforma: 0,5–1 cm en suelo duro, 3–5 cm en tierra o césped, 20–30 cm en un colchón."},
        ],
        "calculo": r"""
if (!(v.m > 0)) return "Pon la masa del objeto.";
if (!(v.h > 0)) return "Pon la altura de la caída.";
if (!(v.d > 0)) return "Pon la distancia de frenado en centímetros.";
var g = 9.81, E = v.m * g * v.h, vel = Math.sqrt(2 * g * v.h), d = v.d / 100, F = E / d;
return [["Fuerza media del impacto (N)", F, "int"], ["Equivale a un peso de (kg)", F / g, "int"], ["Veces su propio peso", F / (v.m * g), "num"],
        ["Energía del impacto (J)", E, "num"], ["Velocidad al llegar al suelo (km/h)", vel * 3.6, "num"], ["Velocidad (m/s)", vel, "num"],
        ["Tiempo de caída (s)", Math.sqrt(2 * v.h / g), "num"], ["Duración del choque (ms)", 2 * d / vel * 1000, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al caer, el objeto convierte su energía potencial en energía cinética. Al chocar, esa energía se gasta en la distancia que tarda en pararse, y de ahí sale la fuerza media del golpe:</p>
<code class="formula">E = m × g × h<br>v = √(2 × g × h)<br>F media = E ÷ distancia de frenado</code>
<p>Se toma g = 9,81 m/s² y se supone que el objeto se frena de forma uniforme. La duración del choque es 2 × distancia ÷ velocidad. No se tiene en cuenta el aire, que en caídas de pocos metros apenas influye pero sí en objetos ligeros o en caídas muy largas.</p>
<h2>Ejemplo</h2>
<p>Un objeto de 1 kg que cae desde 10 m llega a 14 m/s (50 km/h) con una energía de 1 × 9,81 × 10 = 98,1 J. Si choca con un suelo duro y se frena en 1 cm, la fuerza media es 98,1 ÷ 0,01 = <strong>9.810 N</strong>, como si pesara unos 1.000 kg durante un instante de 1,4 milésimas de segundo.</p>
<h2>Cómo interpretarlo</h2>
<p>La fuerza depende muchísimo de la distancia de frenado: el mismo objeto sobre un colchón que se hunde 25 cm golpea con 40 kg en lugar de 1.000. Por eso los cascos, las colchonetas y las zonas de deformación de los coches protegen: alargan la frenada. Es una fuerza media; el pico real puede ser el doble.</p>
""",
        "faq": [
            ("¿Con qué fuerza cae un objeto desde 10 metros?", "Llega a unos 50 km/h. La fuerza del golpe depende de lo que se frene: un kilo que choca contra un suelo duro y se para en 1 cm golpea con el equivalente a unos 1.000 kg."),
            ("¿Por qué la fuerza de impacto no se puede calcular solo con la masa y la altura?", "Porque la energía sí sale de la masa y la altura, pero la fuerza depende de en cuánta distancia o tiempo se frena el objeto."),
            ("¿Cuánto pesa una caída?", "Lo que se suele llamar \"kilos de impacto\" es la fuerza media dividida entre 9,81. Es un valor que dura solo unas milésimas de segundo."),
        ],
        "relacionadas": ["mrua-aceleracion", "trabajo-y-potencia-fisica", "velocidad-terminal-caida", "choque-conservacion-momento"],
    },
    {
        "slug": "presion-neumatico-temperatura",
        "titulo": "Calculadora de presión de los neumáticos con la temperatura",
        "titulo_seo": "Cómo cambia la presión de las ruedas del coche con el frío y el calor",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto sube o baja la presión de los neumáticos al cambiar la temperatura, con la ley de Gay-Lussac, en bar y en psi.",
        "palabras": ["presion neumaticos frio", "presion ruedas temperatura", "cuanto baja la presion de las ruedas con el frio", "presion neumaticos en caliente", "ley gay lussac neumatico", "presion ruedas invierno"],
        "intro": "Pon la presión que marca el manómetro, la temperatura del neumático cuando la mediste y la temperatura nueva (por ejemplo, la de una mañana fría o la del neumático caliente después de conducir).",
        "campos": [
            {"id": "p", "etiqueta": "Presión medida (la que marca el manómetro)", "valor": 2.3, "paso": "any", "min": 0, "unidad": "bar"},
            {"id": "t1", "etiqueta": "Temperatura del neumático al medir", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "t2", "etiqueta": "Temperatura nueva", "valor": 0, "paso": "any", "unidad": "°C"},
        ],
        "calculo": r"""
if (!(v.p > 0)) return "Pon la presión medida.";
var a1 = v.t1 + 273.15, a2 = v.t2 + 273.15;
if (!(a1 > 0) || !(a2 > 0)) return "Las temperaturas no pueden estar por debajo del cero absoluto.";
var pa = 1.01325, p2 = (v.p + pa) * a2 / a1 - pa, d = p2 - v.p;
if (p2 <= 0) return "Con ese cambio de temperatura el neumático se quedaría sin presión.";
return [["Presión nueva (bar)", p2, "num"], ["Cambio de presión (bar)", d, "num"], ["Presión nueva (psi)", p2 * 14.5038, "num"],
        ["Cambio en porcentaje", d / v.p * 100, "pct"], ["Cambio por cada 10 °C (bar)", (v.p + pa) / a1 * 10, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El aire de la rueda ocupa casi el mismo volumen haga frío o calor, así que su presión absoluta es proporcional a su temperatura absoluta (ley de Gay-Lussac). Como el manómetro marca la presión por encima de la atmosférica, primero se le suma la presión atmosférica (1,013 bar) y al final se le resta.</p>
<code class="formula">P₂ = (P₁ + 1,013) × (T₂ + 273,15) ÷ (T₁ + 273,15) − 1,013</code>
<h2>Ejemplo</h2>
<p>Una rueda a 2,3 bar medida a 20 °C, en una mañana a 0 °C: (2,3 + 1,013) × 273,15 ÷ 293,15 − 1,013 = <strong>2,07 bar</strong>. Ha bajado unos 0,23 bar, alrededor de un 10 %, sin perder nada de aire.</p>
<h2>Cómo interpretarlo</h2>
<p>Como regla rápida, la presión cambia unos 0,1 bar por cada 10 °C. Por eso en invierno conviene revisar las ruedas más a menudo, y nunca hay que quitar aire de un neumático caliente después de conducir: la presión que recomienda el fabricante del coche es siempre en frío, con el neumático a la temperatura del ambiente. El cálculo supone que el volumen no cambia; en la realidad la goma se estira un poco y la subida en caliente es algo menor.</p>
""",
        "faq": [
            ("¿Cuánto baja la presión de las ruedas con el frío?", "Unos 0,1 bar (1,5 psi) por cada 10 °C que baja la temperatura. De 20 °C a 0 °C, una rueda a 2,3 bar pasa a unos 2,07 bar."),
            ("¿Se mide la presión de los neumáticos en frío o en caliente?", "En frío, antes de conducir o tras recorrer menos de 3 km. En caliente la presión sube y parece que sobra aire."),
            ("¿Hay que poner más presión en invierno?", "Hay que poner la del fabricante, pero medida en frío con la temperatura de la calle. Si inflas en un garaje caliente y luego sales al frío, la presión bajará."),
        ],
        "relacionadas": ["ley-gases-ideales", "presion-atmosferica-altitud", "tamano-neumatico", "presion-neumaticos-bicicleta"],
    },
    {
        "slug": "lastre-plomos-buceo",
        "titulo": "Calculadora de lastre para bucear",
        "titulo_seo": "Cuántos kilos de plomo llevar para bucear según el peso y el neopreno",
        "categoria": "ciencia",
        "descripcion": "Estima los kilos de plomo para bucear según tu peso, el grosor del neopreno, la botella y si buceas en el mar o en agua dulce.",
        "palabras": ["cuanto lastre necesito para bucear", "kilos de plomo buceo", "calcular lastre buceo", "lastre neopreno 5mm", "lastre agua dulce agua salada", "cinturon de plomos buceo"],
        "intro": "Pon tu peso, el traje que llevas, la botella y el tipo de agua. Es un punto de partida: el lastre justo hay que comprobarlo en el agua con una prueba de flotabilidad.",
        "campos": [
            {"id": "pe", "etiqueta": "Tu peso", "valor": 75, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "tr", "etiqueta": "Traje", "tipo": "opciones", "valor": "0.08",
             "opciones": [("0.02", "Bañador o licra"), ("0.05", "Neopreno de 3 mm"), ("0.08", "Neopreno de 5 mm"), ("0.1", "Neopreno de 7 mm"), ("0.12", "Semiseco de 7 mm con capucha o chaleco")]},
            {"id": "ag", "etiqueta": "Agua", "tipo": "opciones", "valor": "salada", "opciones": [("salada", "Salada (mar)"), ("dulce", "Dulce (lago, pantano o piscina)")]},
            {"id": "bo", "etiqueta": "Botella", "tipo": "opciones", "valor": "0", "opciones": [("0", "Acero"), ("2", "Aluminio")]},
        ],
        "calculo": r"""
if (!(v.pe > 0)) return "Pon tu peso.";
var l = v.pe * Number(v.tr) + Number(v.bo);
if (v.ag === "dulce") l -= 0.025 * (v.pe + 10);
if (l < 0) l = 0;
var r = Math.round(l * 2) / 2;
return [["Lastre recomendado (kg)", r, "num"], ["Lastre calculado sin redondear (kg)", l, "num"],
        ["En agua salada llevarías (kg)", Math.round((v.pe * Number(v.tr) + Number(v.bo)) * 2) / 2, "num"],
        ["Porcentaje de tu peso", l / v.pe * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El neopreno tiene burbujas de gas que flotan, y cuanto más grueso, más flota. Por eso el lastre se estima como un porcentaje del peso del buceador según el traje, una regla habitual en los cursos de buceo:</p>
<ul>
<li>Bañador o licra: un 2 % del peso.</li>
<li>Neopreno de 3 mm: un 5 %.</li>
<li>Neopreno de 5 mm: un 8 %.</li>
<li>Neopreno de 7 mm: un 10 %.</li>
<li>Semiseco de 7 mm con capucha o chaleco: un 12 %.</li>
</ul>
<p>Una botella de aluminio flota más que una de acero cuando se va vaciando, así que se suman unos 2 kg. En agua dulce se flota menos porque es un 2,5 % menos densa que la del mar (1.000 frente a unos 1.025 kg/m³, por el principio de Arquímedes): se restan 0,025 kg por cada litro de volumen del buceador con su equipo, que se estima como su peso más 10.</p>
<code class="formula">lastre (mar) = peso × porcentaje del traje + 2 kg si la botella es de aluminio<br>lastre (agua dulce) = lastre (mar) − 0,025 × (peso + 10)</code>
<h2>Ejemplo</h2>
<p>Un buceador de 75 kg con neopreno de 5 mm y botella de acero en el mar: 75 × 0,08 = <strong>6 kg</strong>. En un pantano, 6 − 0,025 × 85 = 3,9 kg, unos 4 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una primera estimación. La grasa corporal, el chaleco, la botella y la experiencia cambian mucho el lastre justo. Compruébalo en superficie: con el chaleco vacío, la botella casi vacía y aguantando el aire normal, tienes que quedarte con el agua a la altura de los ojos y hundirte al soltar el aire. Ir sobrelastrado hace que gastes más aire y que te cueste controlar la flotabilidad.</p>
""",
        "faq": [
            ("¿Cuánto plomo necesito con un neopreno de 5 mm?", "Como punto de partida, un 8 % de tu peso en el mar: unos 6 kg si pesas 75 kg. Ajústalo con una prueba de flotabilidad."),
            ("¿Se necesita más lastre en el mar o en agua dulce?", "En el mar, porque el agua salada es más densa y empuja más. En agua dulce se suelen quitar de 2 a 3 kg."),
            ("¿Cómo sé si llevo el lastre justo?", "En superficie, con el chaleco vacío y aire normal en los pulmones, el agua te tiene que llegar a los ojos y al soltar el aire tienes que empezar a hundirte."),
        ],
        "relacionadas": ["empuje-arquimedes", "presion-hidrostatica", "densidad-masa-volumen", "calorias-natacion"],
    },
    {
        "slug": "secado-ropa-tendedero-tiempo",
        "titulo": "Calculadora de tiempo de secado de la ropa tendida",
        "titulo_seo": "Cuánto tarda en secarse la ropa en el tendedero según el tiempo que hace",
        "categoria": "ciencia",
        "descripcion": "Estima cuántas horas tarda en secarse la ropa tendida según la temperatura, la humedad, el viento, el sol, el tejido y el centrifugado.",
        "palabras": ["cuanto tarda en secarse la ropa", "tiempo secado ropa tendida", "secar ropa con humedad", "secar ropa en invierno", "ropa tendida dentro de casa", "cuanto tarda en secar una toalla"],
        "intro": "Pon la temperatura y la humedad del aire (las da cualquier app del tiempo), dónde tiendes, el viento, el tipo de ropa y las revoluciones del centrifugado de la lavadora.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 20, "paso": "any", "min": -10, "max": 45, "unidad": "°C"},
            {"id": "hr", "etiqueta": "Humedad relativa", "valor": 60, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "lu", "etiqueta": "Dónde se tiende", "tipo": "opciones", "valor": "1", "opciones": [("1", "Fuera, a la sombra"), ("0.7", "Fuera, al sol"), ("1.3", "Dentro de casa")]},
            {"id": "vi", "etiqueta": "Viento", "tipo": "opciones", "valor": "0.7", "opciones": [("1", "En calma"), ("0.7", "Brisa suave"), ("0.5", "Viento moderado")], "segun": {"lu": {"1": "Viento", "0.7": "Viento", "1.3": None}}},
            {"id": "te", "etiqueta": "Tipo de ropa", "tipo": "opciones", "valor": "1", "opciones": [("0.5", "Fina o sintética (camisas, deporte, lencería)"), ("1", "Algodón normal (camisetas, sábanas)"), ("1.8", "Gruesa (toallas, vaqueros, sudaderas)")]},
            {"id": "ce", "etiqueta": "Centrifugado", "tipo": "opciones", "valor": "1", "opciones": [("1.8", "Escurrida a mano"), ("1.2", "800 rpm"), ("1", "1.000 rpm"), ("0.88", "1.200 rpm"), ("0.78", "1.400 rpm o más")]},
        ],
        "calculo": r"""
if (!(v.t >= -10 && v.t <= 45)) return "Pon una temperatura entre -10 y 45 °C.";
if (!(v.hr >= 0 && v.hr <= 100)) return "Pon una humedad entre 0 y 100 %.";
var es = 0.6108 * Math.exp(17.27 * v.t / (v.t + 237.3)), d = es * (1 - v.hr / 100);
if (d < 0.05) return "Con tanta humedad el aire está casi saturado y la ropa apenas se seca: tiéndela en otro sitio o usa la secadora.";
var vi = v.lu === "1.3" ? 1 : Number(v.vi);
var h = 4 * Number(v.te) * Number(v.ce) * Number(v.lu) * vi * 0.935 / d;
var hh = Math.floor(h), mm = Math.round((h - hh) * 60); if (mm === 60) { hh++; mm = 0; }
var r = [["Tiempo de secado estimado (horas)", h, "num"], ["En horas y minutos", hh + " h " + mm + " min", "texto"], ["Déficit de presión de vapor (kPa)", d, "num"]];
if (v.t <= 0) r.push(["Aviso", "Bajo cero el agua de la ropa puede congelarse; aun así se seca poco a poco", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La ropa se seca porque el agua se evapora, y la evaporación depende sobre todo de cuánta agua más puede admitir el aire: el <strong>déficit de presión de vapor</strong>. Es la presión de vapor de saturación a esa temperatura (fórmula de Tetens) por la parte de aire que no está saturada.</p>
<code class="formula">presión de saturación (kPa) = 0,6108 × e^(17,27 × T ÷ (T + 237,3))<br>déficit = presión de saturación × (1 − humedad ÷ 100)<br>horas = 4 × tejido × centrifugado × lugar × viento × 0,935 ÷ déficit</code>
<p>Se toma como referencia una colada de algodón centrifugada a 1.000 rpm, a la sombra, sin viento, a 20 °C y con un 60 % de humedad (déficit de 0,935 kPa): unas 4 horas. Los demás factores lo alargan o lo acortan: la ropa fina tarda la mitad y la gruesa casi el doble; el sol directo calienta la tela y la seca un 30 % antes; la brisa renueva el aire húmedo que rodea la ropa, y dentro de casa, con el aire quieto, se tarda más.</p>
<h2>Ejemplo</h2>
<p>Camisetas de algodón a 1.000 rpm, tendidas fuera a la sombra con brisa suave, a 20 °C y 60 % de humedad: 4 × 1 × 1 × 1 × 0,7 × 0,935 ÷ 0,935 = <strong>2,8 horas</strong>, unas 2 horas y 48 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una estimación: cada prenda y cada tendedero son distintos. Pero muestra bien lo que más importa: un día de invierno a 10 °C y 80 % de humedad, el aire admite unas cuatro veces menos agua que uno templado, y la ropa puede tardar más de un día en secarse. Tender con espacio entre las prendas, darles la vuelta y centrifugar a más revoluciones acorta mucho el secado. Si tiendes dentro de casa, ventila o usa un deshumidificador para que la humedad no se quede en las paredes.</p>
""",
        "faq": [
            ("¿Cuánto tarda en secarse la ropa tendida?", "En un día templado y con algo de brisa, de 2 a 4 horas la ropa normal de algodón. En invierno, con frío y humedad, puede tardar más de un día."),
            ("¿Por qué la ropa no se seca cuando hay humedad?", "Porque el aire ya lleva casi toda el agua que puede admitir. Con humedades por encima del 90 % la evaporación es muy lenta aunque no llueva."),
            ("¿Se seca la ropa con frío?", "Sí, pero despacio: el aire frío admite muy poca agua. Con sol, viento y humedad baja se puede secar incluso a pocos grados."),
        ],
        "relacionadas": ["humedad-relativa-absoluta", "presion-vapor-agua-temperatura", "consumo-electrodomesticos", "secado-lena-tiempo"],
    },
    {
        "slug": "altura-base-nubes",
        "titulo": "Calculadora de la altura de la base de las nubes",
        "titulo_seo": "Altura de la base de las nubes con la temperatura y el punto de rocío",
        "categoria": "ciencia",
        "descripcion": "Calcula a qué altura se forman las nubes de convección (cúmulos) a partir de la temperatura y el punto de rocío o la humedad relativa en el suelo.",
        "palabras": ["altura base nubes", "a que altura estan las nubes", "calcular altura nubes punto de rocio", "formula de espy", "techo de nubes calculo", "nivel de condensacion por ascenso"],
        "intro": "Pon la temperatura del aire en el suelo y el punto de rocío. Si no sabes el punto de rocío, elige la humedad relativa y se calcula. Si quieres la altura sobre el nivel del mar, pon también la altitud del lugar.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura del aire en el suelo", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "m", "etiqueta": "Dato de humedad", "tipo": "opciones", "valor": "td", "opciones": [("td", "Sé el punto de rocío"), ("hr", "Sé la humedad relativa")]},
            {"id": "td", "etiqueta": "Punto de rocío", "valor": 12, "paso": "any", "unidad": "°C", "segun": {"m": {"td": "Punto de rocío", "hr": None}}},
            {"id": "hr", "etiqueta": "Humedad relativa", "valor": 60, "paso": "any", "min": 1, "max": 100, "unidad": "%", "segun": {"m": {"td": None, "hr": "Humedad relativa"}}},
            {"id": "alt", "etiqueta": "Altitud del lugar sobre el nivel del mar (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var td = v.td;
if (v.m === "hr") {
  if (!(v.hr > 0 && v.hr <= 100)) return "Pon una humedad relativa entre 1 y 100 %.";
  var g = Math.log(v.hr / 100) + 17.62 * v.t / (243.12 + v.t);
  td = 243.12 * g / (17.62 - g);
}
if (!isFinite(td)) return "Pon el punto de rocío.";
if (td > v.t) return "El punto de rocío no puede ser mayor que la temperatura.";
var h = 125 * (v.t - td);
var r = [["Altura de la base de las nubes sobre el suelo (m)", h, "int"], ["En pies (ft)", h * 3.28084, "int"],
         ["Diferencia entre temperatura y punto de rocío (°C)", v.t - td, "num"], ["Temperatura en la base de la nube (°C)", v.t - 9.8 * h / 1000, "num"]];
if (v.m === "hr") r.push(["Punto de rocío calculado (°C)", td, "num"]);
if (v.alt > 0) r.push(["Altura sobre el nivel del mar (m)", h + v.alt, "int"]);
if (h < 100) r.push(["Aviso", "Con tan poca diferencia lo normal es niebla o nubes muy bajas", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cuando el sol calienta el suelo, el aire sube y se enfría unos 9,8 °C por cada kilómetro, mientras que su punto de rocío baja solo unos 1,8 °C por kilómetro. Las dos temperaturas se acercan unos 8 °C por kilómetro, y donde se igualan el vapor se condensa y empieza la nube. De ahí sale la fórmula de Espy:</p>
<code class="formula">altura de la base (m) ≈ 125 × (temperatura − punto de rocío)</code>
<p>Si pones la humedad relativa, el punto de rocío se calcula con la fórmula de Magnus (a = 17,62 y b = 243,12 °C). La temperatura en la base es la del suelo menos 9,8 °C por kilómetro de subida.</p>
<h2>Ejemplo</h2>
<p>Con 20 °C y un punto de rocío de 12 °C: 125 × (20 − 12) = <strong>1.000 m</strong> sobre el suelo, unos 3.280 pies. En la base de la nube el aire está a unos 10,2 °C.</p>
<h2>Cómo interpretarlo</h2>
<p>La fórmula sirve para las nubes que se forman por el aire que sube desde el suelo, como los cúmulos de las tardes de primavera y verano, y funciona mejor con el aire bien mezclado de las horas centrales del día. No vale para las nubes de un frente ni para las capas altas que llegan con otro aire. Los pilotos de vuelo libre y de avioneta la usan para estimar el techo de las térmicas; para volar, consulta siempre los partes oficiales de meteorología aeronáutica.</p>
""",
        "faq": [
            ("¿Cómo se calcula la altura de las nubes?", "Se resta el punto de rocío a la temperatura y se multiplica por 125: con 25 °C y un punto de rocío de 13 °C, la base de los cúmulos está a unos 1.500 m."),
            ("¿Por qué se multiplica por 125?", "Porque al subir, el aire se enfría unos 9,8 °C por kilómetro y el punto de rocío baja unos 1,8 °C: se acercan 8 °C por kilómetro, es decir, 1 °C cada 125 m."),
            ("¿A qué altura están las nubes normalmente?", "Los cúmulos de buen tiempo suelen tener la base entre 500 y 2.000 m sobre el suelo; las nubes altas, como los cirros, están por encima de 6.000 m."),
        ],
        "relacionadas": ["punto-de-rocio", "humedad-relativa-absoluta", "presion-atmosferica-altitud"],
    },
    {
        "slug": "distancia-horizonte-altura",
        "titulo": "Calculadora de distancia al horizonte",
        "titulo_seo": "Hasta dónde se ve el horizonte según la altura a la que estás",
        "categoria": "ciencia",
        "descripcion": "Calcula a cuántos kilómetros está el horizonte según la altura de tus ojos y desde qué distancia se ve la cima de una montaña, un faro o un barco.",
        "palabras": ["distancia al horizonte", "hasta donde se ve el horizonte", "a que distancia esta el horizonte en el mar", "cuantos km se ven desde una montaña", "curvatura de la tierra distancia", "horizonte visible altura"],
        "intro": "Pon la altura de tus ojos sobre el mar o sobre el terreno llano (tu estatura en la playa, o la de la montaña o el edificio donde estás). Si quieres saber desde dónde se ve algo alto, pon también su altura.",
        "campos": [
            {"id": "h", "etiqueta": "Altura de tus ojos", "valor": 1.7, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ho", "etiqueta": "Altura del objeto que quieres ver (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "m",
             "ayuda": "Por ejemplo, un faro de 50 m o una montaña de 1.000 m sobre el mar."},
            {"id": "rf", "etiqueta": "Refracción del aire", "tipo": "opciones", "valor": "1.1667",
             "opciones": [("1.1667", "Con la refracción normal del aire (lo que se ve de verdad)"), ("1", "Sin refracción (solo la geometría)")]},
        ],
        "calculo": r"""
if (!(v.h >= 0)) return "Pon la altura de tus ojos.";
var ho = v.ho > 0 ? v.ho : 0;
if (!(v.h > 0) && !(ho > 0)) return "Pon la altura de tus ojos o la del objeto.";
var R = 6371000 * Number(v.rf);
function d(x) { return Math.sqrt(2 * R * x + x * x) / 1000; }
var dh = d(v.h);
var r = [["Distancia al horizonte (km)", dh, "num"], ["Distancia al horizonte (millas náuticas)", dh / 1.852, "num"]];
if (ho > 0) {
  r.push(["Distancia máxima a la que se ve la cima del objeto (km)", dh + d(ho), "num"]);
  r.push(["Distancia del objeto a su propio horizonte (km)", d(ho), "num"]);
}
r.push(["Bajada del horizonte bajo la horizontal (grados)", Math.acos(R / (R + v.h)) * 180 / Math.PI, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Como la Tierra es redonda, desde una altura <em>h</em> la línea de vista toca la superficie en un punto: el horizonte. Por el teorema de Pitágoras, con el radio de la Tierra <em>R</em> (6.371 km):</p>
<code class="formula">distancia = √(2 × R × h + h²) ≈ 3,57 × √h (km, con h en metros)</code>
<p>El aire desvía un poco la luz hacia abajo (refracción), y eso deja ver algo más lejos. Lo habitual es contarlo como si la Tierra tuviera un radio 7/6 mayor, y la fórmula queda en unos <strong>3,86 × √h</strong>. Para saber desde dónde se ve la cima de algo alto, se suman los dos horizontes: el tuyo y el del objeto.</p>
<h2>Ejemplo</h2>
<p>De pie en la orilla, con los ojos a 1,7 m: √(2 × 6.371.000 × 7/6 × 1,7) ≈ 5.030 m, así que <strong>el horizonte está a unos 5 km</strong> (4,65 km sin contar la refracción). La luz de un faro de 50 m de altura se ve desde unos 27,3 + 5 = 32,3 km.</p>
<h2>Cómo interpretarlo</h2>
<p>El horizonte se aleja con la raíz de la altura: para verlo el doble de lejos hay que subir cuatro veces más. Desde una montaña de 1.000 m sobre el mar está a unos 120 km. Es la distancia en un día claro y sobre mar o llano; la bruma, el calor o las montañas de en medio la acortan, y en días de inversión térmica la refracción puede dejar ver costas mucho más lejanas de lo normal.</p>
""",
        "faq": [
            ("¿A qué distancia está el horizonte en la playa?", "Para una persona de pie en la orilla, a unos 4,5 a 5 km."),
            ("¿Hasta dónde se ve desde una montaña de 1.000 metros?", "El horizonte del mar está a unos 113 km sin refracción y unos 122 km con la refracción normal del aire."),
            ("¿Por qué los barcos desaparecen por abajo?", "Porque la curvatura de la Tierra tapa primero el casco y luego la vela o el puente: se ven hundirse en el horizonte al alejarse."),
        ],
        "relacionadas": ["presion-atmosferica-altitud", "distancia-rayo-trueno", "ley-de-snell", "pitagoras"],
    },
    {
        "slug": "tiempo-vaciado-deposito",
        "titulo": "Calculadora del tiempo de vaciado de un depósito",
        "titulo_seo": "Cuánto tarda en vaciarse un depósito o una piscina por un agujero (Torricelli)",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto tarda en vaciarse un depósito, un bidón o una piscina por un agujero o un grifo del fondo con la ley de Torricelli, y el caudal de salida.",
        "palabras": ["tiempo de vaciado de un deposito", "ley de torricelli", "cuanto tarda en vaciarse un deposito", "velocidad de salida torricelli", "vaciado de tanque formula", "cuanto tarda en vaciarse una piscina"],
        "intro": "Elige la forma del depósito y pon sus medidas, la altura del agua, el diámetro del agujero o del grifo y hasta qué altura quieres vaciarlo (0 para vaciarlo entero). La salida tiene que estar en el fondo y el depósito, abierto por arriba.",
        "campos": [
            {"id": "f", "etiqueta": "Forma del depósito", "tipo": "opciones", "valor": "c", "opciones": [("c", "Cilíndrico vertical (redondo)"), ("r", "Rectangular o piscina de paredes rectas")]},
            {"id": "a", "etiqueta": "Diámetro del depósito", "valor": 1, "paso": "any", "min": 0, "unidad": "m",
             "segun": {"f": {"c": "Diámetro del depósito", "r": "Largo"}}},
            {"id": "b", "etiqueta": "Ancho", "valor": 1, "paso": "any", "min": 0, "unidad": "m", "segun": {"f": {"c": None, "r": "Ancho"}}},
            {"id": "h1", "etiqueta": "Altura del agua al empezar", "valor": 1, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "h2", "etiqueta": "Altura del agua al terminar", "valor": 0, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "d", "etiqueta": "Diámetro del agujero o de la salida", "valor": 20, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "cd", "etiqueta": "Tipo de salida", "tipo": "opciones", "valor": "0.61",
             "opciones": [("0.61", "Agujero en una pared fina"), ("0.82", "Tubo corto o grifo de paso total"), ("0.95", "Salida redondeada o abocinada")]},
        ],
        "calculo": r"""
var A = v.f === "c" ? Math.PI * v.a * v.a / 4 : v.a * v.b;
if (!(A > 0)) return "Pon las medidas del depósito.";
if (!(v.h1 > 0)) return "Pon la altura del agua al empezar.";
var h2 = v.h2 > 0 ? v.h2 : 0;
if (h2 >= v.h1) return "La altura final tiene que ser menor que la del principio.";
if (!(v.d > 0)) return "Pon el diámetro del agujero.";
var g = 9.81, cd = Number(v.cd), s = Math.PI * Math.pow(v.d / 1000, 2) / 4;
if (s >= A) return "El agujero no puede ser mayor que el depósito.";
var t = A / (cd * s) * Math.sqrt(2 / g) * (Math.sqrt(v.h1) - Math.sqrt(h2));
var hh = Math.floor(t / 3600), mm = Math.round((t - hh * 3600) / 60);
if (mm === 60) { hh++; mm = 0; }
return [["Tiempo de vaciado (minutos)", t / 60, "num"], ["Tiempo de vaciado", (hh > 0 ? hh + " h " : "") + mm + " min", "texto"],
        ["Litros que salen", A * (v.h1 - h2) * 1000, "int"], ["Caudal al empezar (l/s)", cd * s * Math.sqrt(2 * g * v.h1) * 1000, "num"],
        ["Velocidad del chorro al empezar (m/s)", Math.sqrt(2 * g * v.h1), "num"], ["Caudal medio (l/min)", A * (v.h1 - h2) * 1000 / (t / 60), "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La <strong>ley de Torricelli</strong> dice que el agua sale por un agujero del fondo a la misma velocidad que tendría cayendo libremente desde la altura de la superficie: v = √(2 × g × h). Como al vaciarse la altura baja, el chorro va perdiendo fuerza y el tiempo se obtiene integrando:</p>
<code class="formula">caudal = Cd × área del agujero × √(2 × g × h)<br>tiempo = área del depósito ÷ (Cd × área del agujero) × √(2 ÷ g) × (√h inicial − √h final)</code>
<p>El coeficiente de descarga <em>Cd</em> tiene en cuenta que el chorro se estrecha al salir y que hay rozamiento: unos 0,61 para un agujero en una chapa fina, unos 0,82 para un tubo corto y hasta 0,95 para una salida redondeada. Se toma g = 9,81 m/s².</p>
<h2>Ejemplo</h2>
<p>Un depósito redondo de 1 m de diámetro con 1 m de agua (785 litros) y un agujero de 20 mm en el fondo: 0,785 ÷ (0,61 × 0,000314) × 0,4515 × 1 ≈ 1.850 s, <strong>unos 31 minutos</strong>. Al empezar salen 0,85 litros por segundo, y al final casi nada.</p>
<h2>Cómo interpretarlo</h2>
<p>La segunda mitad de la altura tarda más que la primera, porque el agua sale con menos presión: bajar de 1 m a 0,5 m lleva el 29 % del tiempo y el último medio metro, el 71 %. Con un agujero del doble de diámetro tarda cuatro veces menos. Si la salida tiene una manguera o una tubería larga, el rozamiento la frena y tardará más; si el depósito está cerrado arriba sin respiradero, puede no vaciarse.</p>
""",
        "faq": [
            ("¿Qué dice la ley de Torricelli?", "Que la velocidad de salida del agua por un agujero es √(2 × g × h), la misma que la de un cuerpo que cae desde la altura h."),
            ("¿Por qué el depósito se vacía cada vez más despacio?", "Porque el caudal depende de la raíz de la altura del agua: cuanto menos agua queda, menos presión empuja el chorro."),
            ("¿Cuánto tarda en vaciarse una piscina?", "Por el desagüe del fondo, horas: una piscina de 8 × 4 m con 1,5 m de agua y una salida de 50 mm en pared fina tarda unas 4 horas, y bastante más si el agua tiene que recorrer una tubería larga."),
        ],
        "relacionadas": ["ecuacion-bernoulli", "presion-hidrostatica", "ley-de-poiseuille-caudal", "caida-libre"],
    },
    {
        "slug": "frecuencia-notas-musicales",
        "titulo": "Calculadora de la frecuencia de las notas musicales",
        "titulo_seo": "Frecuencia en hercios de cada nota musical (La 440 Hz) y su longitud de onda",
        "categoria": "ciencia",
        "descripcion": "Calcula la frecuencia en Hz de cualquier nota musical y octava con la afinación temperada (La4 = 440 Hz u otra), su número MIDI y su longitud de onda.",
        "palabras": ["frecuencia de las notas musicales", "frecuencia do central", "la 440 hz", "hercios de cada nota", "tabla frecuencias notas piano", "afinacion 432 hz"],
        "intro": "Elige la nota y la octava (el Do central del piano es el Do4) y la frecuencia de referencia del La4, que normalmente es 440 Hz.",
        "campos": [
            {"id": "n", "etiqueta": "Nota", "tipo": "opciones", "valor": "0",
             "opciones": [("0", "Do (C)"), ("1", "Do# / Re♭ (C#)"), ("2", "Re (D)"), ("3", "Re# / Mi♭ (D#)"), ("4", "Mi (E)"), ("5", "Fa (F)"), ("6", "Fa# / Sol♭ (F#)"), ("7", "Sol (G)"), ("8", "Sol# / La♭ (G#)"), ("9", "La (A)"), ("10", "La# / Si♭ (A#)"), ("11", "Si (B)")]},
            {"id": "o", "etiqueta": "Octava", "valor": 4, "paso": 1, "min": 0, "max": 9, "ayuda": "El piano va del La0 al Do8; el Do central es el Do4."},
            {"id": "ref", "etiqueta": "Frecuencia del La4", "valor": 440, "paso": "any", "min": 0, "unidad": "Hz"},
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 20, "paso": "any", "unidad": "°C", "ayuda": "Para la longitud de onda del sonido."},
        ],
        "calculo": r"""
var s = Number(v.n), o = Math.round(v.o);
if (!(s >= 0 && s <= 11)) return "Elige la nota.";
if (!(o >= 0 && o <= 9)) return "Pon una octava entre 0 y 9.";
if (!(v.ref > 0)) return "Pon la frecuencia del La4.";
if (!(v.t > -273.15)) return "Pon la temperatura del aire.";
var m = 12 * (o + 1) + s, f = v.ref * Math.pow(2, (m - 69) / 12), c = 331.3 * Math.sqrt(1 + v.t / 273.15);
var nom = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"][s];
return [["Frecuencia (Hz)", f, "num"], ["Nota", nom + o, "texto"], ["Número MIDI", m, "int"], ["Semitonos desde el La4", m - 69, "int"],
        ["Longitud de onda en el aire (m)", c / f, "num"], ["Periodo (milisegundos)", 1000 / f, "num"],
        ["Misma nota una octava más alta (Hz)", f * 2, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En la afinación temperada, la que usan el piano y casi toda la música occidental, la octava se divide en 12 semitonos iguales: cada semitono multiplica la frecuencia por la raíz duodécima de 2 (≈ 1,0595), y cada octava la dobla. Todo se mide desde el La4, que por la norma internacional ISO 16 se afina a 440 Hz.</p>
<code class="formula">número MIDI = 12 × (octava + 1) + semitono de la nota (Do = 0 … Si = 11)<br>frecuencia = La4 × 2<sup>(MIDI − 69) ÷ 12</sup><br>longitud de onda = velocidad del sonido ÷ frecuencia</code>
<p>La velocidad del sonido en el aire se calcula con la temperatura: 331,3 × √(1 + T ÷ 273,15) m/s, unos 343 m/s a 20 °C.</p>
<h2>Ejemplo</h2>
<p>El Do central (Do4) está 9 semitonos por debajo del La4: 440 × 2<sup>−9/12</sup> = <strong>261,63 Hz</strong>. Su número MIDI es 60 y su onda mide en el aire 343,2 ÷ 261,63 ≈ 1,31 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Algunas orquestas afinan el La a 442 o 443 Hz para que suene más brillante, y hay quien prefiere 432 Hz; cambia el La de referencia y verás cómo se mueven todas las notas. La afinación temperada es un acuerdo: las quintas y las terceras quedan ligeramente distintas de las proporciones exactas (3/2, 5/4), pero permite tocar igual en todas las tonalidades.</p>
""",
        "faq": [
            ("¿Qué frecuencia tiene el Do central?", "El Do4 tiene 261,63 Hz con el La a 440 Hz."),
            ("¿Por qué el La se afina a 440 Hz?", "Es el acuerdo internacional para que los instrumentos suenen juntos; lo recoge la norma ISO 16."),
            ("¿Cuántos hercios hay entre una octava y la siguiente?", "Cada octava dobla la frecuencia: el La4 tiene 440 Hz y el La5, 880 Hz."),
        ],
        "relacionadas": ["frecuencia-longitud-onda", "velocidad-sonido-temperatura", "ondas-estacionarias-cuerda", "nivel-sonoro-distancia"],
    },
    {
        "slug": "tiempo-luz-llegar-planetas",
        "titulo": "Cuánto tarda la luz en llegar a la Luna, al Sol y a los planetas",
        "titulo_seo": "Cuánto tarda la luz o una señal de radio en llegar a la Luna, al Sol o a Marte",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto tarda la luz o una señal de radio desde la Tierra hasta la Luna, el Sol o cada planeta, a la distancia mínima, media y máxima.",
        "palabras": ["cuanto tarda la luz del sol en llegar a la tierra", "cuanto tarda la luz en llegar a la luna", "tiempo señal marte tierra", "minutos luz marte", "cuanto tarda la luz en llegar a jupiter", "retraso comunicacion marte"],
        "intro": "Elige el destino. Como la Tierra y los planetas giran alrededor del Sol, la distancia cambia mucho: verás el tiempo cuando están más cerca, a la distancia media y cuando están más lejos. También puedes poner una distancia propia.",
        "campos": [
            {"id": "d", "etiqueta": "Destino", "tipo": "opciones", "valor": "ma",
             "opciones": [("lu", "Luna"), ("so", "Sol"), ("me", "Mercurio"), ("ve", "Venus"), ("ma", "Marte"), ("ju", "Júpiter"), ("sa", "Saturno"), ("ur", "Urano"), ("ne", "Neptuno"), ("propio", "Otra distancia")]},
            {"id": "km", "etiqueta": "Distancia", "valor": 1000000, "paso": "any", "min": 0, "unidad": "km",
             "segun": {"d": {"lu": None, "so": None, "me": None, "ve": None, "ma": None, "ju": None, "sa": None, "ur": None, "ne": None, "propio": "Distancia"}}},
        ],
        "calculo": r"""
var c = 299792.458, ua = 149597870.7;
function t(s) {
  if (s < 60) return (Math.round(s * 100) / 100).toString().replace(".", ",") + " segundos";
  var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), x = Math.round(s % 60);
  if (x === 60) { x = 0; m++; } if (m === 60) { m = 0; h++; }
  return (h ? h + " h " : "") + m + " min " + x + " s";
}
if (v.d === "propio") {
  if (!(v.km > 0)) return "Pon la distancia en kilómetros.";
  var s = v.km / c;
  return [["Tiempo de la luz", t(s), "texto"], ["Segundos", s, "num"], ["Ida y vuelta de una señal", t(2 * s), "texto"], ["Distancia en unidades astronómicas", v.km / ua, "num"]];
}
if (v.d === "lu") {
  var d = [363300, 384400, 405500];
} else if (v.d === "so") {
  var d = [0.98329 * ua, ua, 1.01671 * ua];
} else {
  var a = {me: 0.387, ve: 0.723, ma: 1.524, ju: 5.203, sa: 9.537, ur: 19.19, ne: 30.07}[v.d];
  if (!a) return "Elige un destino.";
  var d = [Math.abs(a - 1) * ua, Math.sqrt(a * a + 1) * ua, (a + 1) * ua];
}
return [["Tiempo a la distancia media", t(d[1] / c), "texto"], ["Cuando está más cerca", t(d[0] / c), "texto"], ["Cuando está más lejos", t(d[2] / c), "texto"],
        ["Ida y vuelta a la distancia media", t(2 * d[1] / c), "texto"], ["Distancia media (millones de km)", d[1] / 1e6, "num"],
        ["Distancia mínima (millones de km)", d[0] / 1e6, "num"], ["Distancia máxima (millones de km)", d[2] / 1e6, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La luz y las ondas de radio viajan en el vacío a 299.792,458 km por segundo, un valor exacto por definición del metro. El tiempo es la distancia dividida por esa velocidad.</p>
<code class="formula">tiempo (s) = distancia (km) ÷ 299.792,458</code>
<p>Las distancias salen de los datos de la NASA: la Luna está a 384.400 km de media (de 363.300 a 405.500 km); el Sol, a 1 unidad astronómica (149.597.870,7 km), un 1,7 % más cerca en enero y más lejos en julio. Para los planetas se usa el radio medio de su órbita en unidades astronómicas (Mercurio 0,387; Venus 0,723; Marte 1,524; Júpiter 5,203; Saturno 9,537; Urano 19,19; Neptuno 30,07) y se toman las órbitas como círculos: la distancia mínima es cuando el planeta está del mismo lado del Sol que la Tierra, la máxima cuando está al otro lado, y la «media» la de cuando forman un ángulo recto con el Sol.</p>
<h2>Ejemplo</h2>
<p>La luz del Sol recorre 149.597.870,7 km en 149.597.870,7 ÷ 299.792,458 = 499 segundos: <strong>8 minutos y 19 segundos</strong>. A la Luna tarda 1,28 segundos, y a Marte, con las órbitas circulares, entre unos 4 minutos y 21 minutos (al otro lado del Sol); en las oposiciones más favorables, cuando Marte se acerca a 55 millones de km, baja a unos 3 minutos.</p>
<h2>Cómo interpretarlo</h2>
<p>Por eso no se puede manejar un rover de Marte en directo: una orden y su respuesta tardan de 6 a 42 minutos en ir y volver. Cuando ves el Sol, lo ves como era hace 8 minutos; Júpiter, como era hace más de media hora. Las órbitas reales son elípticas y algo inclinadas, así que las distancias mínima y máxima de cada año pueden variar unos pocos por ciento.</p>
""",
        "faq": [
            ("¿Cuánto tarda la luz del Sol en llegar a la Tierra?", "Unos 8 minutos y 19 segundos de media: entre 8 min 11 s en enero y 8 min 27 s en julio."),
            ("¿Cuánto tarda una señal en llegar a Marte?", "Entre unos 3 y 22 minutos según dónde estén la Tierra y Marte en sus órbitas."),
            ("¿Cuánto tarda la luz en llegar a la Luna?", "Unos 1,3 segundos; una señal de ida y vuelta, unos 2,6 segundos."),
        ],
        "relacionadas": ["anos-luz-a-km", "peso-en-otros-planetas", "edad-en-otros-planetas", "velocidad-media"],
    },
    {
        "slug": "magnitud-terremoto-energia",
        "titulo": "Calculadora de energía de un terremoto según su magnitud",
        "titulo_seo": "Energía de un terremoto según la magnitud: julios, toneladas de TNT y comparación",
        "categoria": "ciencia",
        "descripcion": "Calcula la energía que libera un terremoto según su magnitud, en julios y en toneladas de TNT, y cuántas veces más fuerte es que otro de otra magnitud.",
        "palabras": ["energia de un terremoto", "magnitud terremoto energia", "terremoto toneladas de tnt", "cuantas veces mas fuerte es un terremoto de magnitud 7", "escala richter energia", "diferencia entre magnitud 6 y 7"],
        "intro": "Pon la magnitud del terremoto (la que dan los institutos geológicos, como el IGN o el USGS) y, si quieres compararlo, la de otro terremoto.",
        "campos": [
            {"id": "m", "etiqueta": "Magnitud del terremoto", "valor": 6, "paso": "any", "min": -2, "max": 10},
            {"id": "m2", "etiqueta": "Magnitud del terremoto con el que comparar (opcional)", "valor": 5, "paso": "any", "min": -2, "max": 10},
        ],
        "calculo": r"""
if (!(v.m >= -2 && v.m <= 10)) return "Pon una magnitud entre -2 y 10.";
var E = Math.pow(10, 1.5 * v.m + 4.8), tnt = E / 4.184e9;
function nivel(m) { return m < 3 ? "Microterremoto: casi nunca se nota" : m < 4 ? "Menor: se nota, rara vez hace daños" : m < 5 ? "Ligero: se nota en casa, daños muy raros" : m < 6 ? "Moderado: puede dañar edificios débiles" : m < 7 ? "Fuerte: daños en zonas pobladas" : m < 8 ? "Mayor: daños graves en zonas amplias" : "Gran terremoto: destrucción en cientos de kilómetros"; }
var r = [["Energía liberada (julios)", E.toExponential(2).replace(".", ",").replace("e+", " × 10^"), "texto"],
         ["Equivale a toneladas de TNT", tnt, "num"], ["Equivale a kWh", E / 3.6e6, "int"], ["Tipo de terremoto", nivel(v.m), "texto"]];
if (v.m2 !== undefined && v.m2 !== "" && v.m2 >= -2 && v.m2 <= 10 && v.m2 !== v.m) {
  var d = v.m - v.m2;
  r.push(["Veces más energía que el otro", Math.pow(10, 1.5 * d), "num"]);
  r.push(["Veces más amplitud de las ondas en el sismógrafo", Math.pow(10, d), "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La magnitud mide el tamaño de un terremoto en una escala logarítmica. La relación de Gutenberg y Richter, la que usa el Servicio Geológico de Estados Unidos (USGS), da la energía que se libera en forma de ondas sísmicas:</p>
<code class="formula">log<sub>10</sub> E (julios) = 1,5 × M + 4,8<br>veces más energía = 10<sup>1,5 × (M₁ − M₂)</sup> &nbsp;&nbsp; veces más amplitud = 10<sup>M₁ − M₂</sup></code>
<p>Para comparar con explosiones se usa la equivalencia de 1 tonelada de TNT = 4.184 millones de julios. Hoy los institutos geológicos dan casi siempre la magnitud momento (Mw), que es la que mejor se ajusta a esta fórmula; la antigua escala de Richter solo valía para terremotos cercanos y moderados.</p>
<h2>Ejemplo</h2>
<p>Un terremoto de magnitud 6: 10<sup>1,5 × 6 + 4,8</sup> = 10<sup>13,8</sup> ≈ 6,3 × 10<sup>13</sup> julios, unas <strong>15.000 toneladas de TNT</strong>. Comparado con uno de magnitud 5, libera 10<sup>1,5</sup> ≈ 31,6 veces más energía y mueve la aguja del sismógrafo 10 veces más.</p>
<h2>Cómo interpretarlo</h2>
<p>Cada punto de magnitud son unas 32 veces más energía, y dos puntos, unas 1.000 veces. Los daños no dependen solo de la magnitud: también de la profundidad, la distancia, el tipo de suelo y cómo están construidos los edificios. Lo que se siente en cada lugar se mide con otra escala, la de intensidad (EMS-98 en Europa), que va en números romanos.</p>
""",
        "faq": [
            ("¿Cuántas veces más fuerte es un terremoto de magnitud 7 que uno de 6?", "Libera unas 32 veces más energía, y sus ondas tienen 10 veces más amplitud en el sismógrafo."),
            ("¿Cuánta energía libera un terremoto de magnitud 8?", "Unos 6,3 × 10¹⁶ julios, que equivalen a unos 15 millones de toneladas de TNT."),
            ("¿Qué diferencia hay entre magnitud e intensidad?", "La magnitud mide la energía del terremoto en su origen y es una sola cifra; la intensidad mide lo que se siente y los daños en cada lugar, y cambia según la distancia."),
        ],
        "relacionadas": ["equivalencia-masa-energia", "energia-impacto-caida-objeto", "julios-a-calorias-kwh", "decibelios-sumar"],
    },
    {
        "slug": "temperatura-ebullicion-agua-altitud",
        "titulo": "A qué temperatura hierve el agua según la altitud",
        "titulo_seo": "Temperatura de ebullición del agua según la altitud o la presión",
        "categoria": "ciencia",
        "descripcion": "Calcula a qué temperatura hierve el agua según la altitud a la que estás o la presión del aire, y cuánto más tarda en cocerse la comida en la montaña.",
        "palabras": ["temperatura de ebullicion del agua segun la altitud", "a que temperatura hierve el agua en la montaña", "punto de ebullicion altitud", "a cuantos grados hierve el agua a 2000 metros", "hervir agua en altura", "ebullicion agua presion"],
        "intro": "Pon la altitud en metros sobre el nivel del mar, o elige poner directamente la presión del aire si la conoces (por ejemplo, la de una olla a presión).",
        "campos": [
            {"id": "modo", "etiqueta": "Calcular con", "tipo": "opciones", "valor": "alt",
             "opciones": [("alt", "La altitud"), ("pre", "La presión")]},
            {"id": "h", "etiqueta": "Altitud", "valor": 2000, "paso": "any", "min": -500, "max": 9000, "unidad": "m",
             "segun": {"modo": {"alt": "Altitud", "pre": None}}},
            {"id": "p", "etiqueta": "Presión", "valor": 1013.25, "paso": "any", "min": 0, "unidad": "hPa",
             "segun": {"modo": {"alt": None, "pre": "Presión"}}},
        ],
        "calculo": r"""
var P;
if (v.modo === "pre") {
  if (!(v.p > 0)) return "Pon la presión en hectopascales.";
  P = v.p * 100;
} else {
  if (!(v.h >= -500 && v.h <= 9000)) return "Pon una altitud entre -500 y 9.000 m.";
  P = 101325 * Math.pow(1 - 2.25577e-5 * v.h, 5.25588);
}
var mm = P / 133.322;
var T = 1730.63 / (8.07131 - Math.log10(mm)) - 233.426;
if (T < 1 || T > 200) return "Con esa presión el resultado sale del rango de la fórmula (de 1 a 200 °C).";
return [["El agua hierve a (°C)", T, "num"], ["Diferencia con el nivel del mar (°C)", T - 100, "num"],
        ["Presión del aire (hPa)", P / 100, "num"], ["Presión (atm)", P / 101325, "num"],
        ["Para cocer legumbres o pasta", T < 98 ? "Tardan más: alarga la cocción o usa la olla a presión" : (T > 101 ? "Se cuecen más deprisa que a nivel del mar" : "Casi igual que a nivel del mar"), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El agua hierve cuando la presión de su vapor iguala a la del aire que la rodea. Al subir, hay menos aire encima y la presión baja, así que el agua hierve antes. Primero se calcula la presión con la atmósfera estándar internacional y después la temperatura con la ecuación de Antoine para el agua, válida de 1 a 100 °C y una buena aproximación hasta unos 200 °C:</p>
<code class="formula">P (Pa) = 101.325 × (1 − 0,0000225577 × h)<sup>5,25588</sup><br>T (°C) = 1.730,63 ÷ (8,07131 − log<sub>10</sub> P en mmHg) − 233,426</code>
<h2>Ejemplo</h2>
<p>A 2.000 m la presión estándar es de unos 795 hPa (596 mmHg): 1.730,63 ÷ (8,07131 − 2,7755) − 233,426 = <strong>93,4 °C</strong>, más de 6 grados menos que en la playa.</p>
<h2>Cómo interpretarlo</h2>
<p>Como regla rápida, el agua hierve más o menos 1 °C menos por cada 300 metros de altitud. Hervir a menos temperatura hace que la pasta, el arroz o las legumbres tarden más en cocerse, y por eso en la montaña se usa la olla a presión, que sube la presión y hace hervir el agua a unos 115 o 120 °C. La presión real cambia con el tiempo que hace: con borrasca, el agua hierve algo antes.</p>
""",
        "faq": [
            ("¿A qué temperatura hierve el agua a 2.000 metros?", "A unos 93,4 °C con la presión estándar."),
            ("¿Por qué el agua hierve antes en la montaña?", "Porque la presión del aire es menor, y el agua necesita menos temperatura para que su vapor iguale esa presión."),
            ("¿A qué temperatura hierve el agua en la olla a presión?", "Con 1 bar de sobrepresión (unos 2.026 hPa en total), a unos 120 °C."),
        ],
        "relacionadas": ["presion-atmosferica-altitud", "presion-vapor-agua-temperatura", "olla-express-tiempos", "descenso-crioscopico-ebulloscopico"],
    },
    {
        "slug": "densidad-aire-temperatura-humedad",
        "titulo": "Calculadora de densidad del aire según la temperatura y la humedad",
        "titulo_seo": "Densidad del aire seco y húmedo según la temperatura, la presión y la humedad",
        "categoria": "ciencia",
        "descripcion": "Calcula la densidad del aire en kg/m³ según la temperatura, la presión y la humedad relativa, y cuánto cambia respecto al aire estándar a 15 °C.",
        "palabras": ["densidad del aire", "densidad del aire segun la temperatura", "densidad aire humedo", "densidad del aire kg/m3", "calcular densidad del aire", "el aire humedo pesa menos"],
        "intro": "Pon la temperatura del aire, la presión (la de los partes del tiempo es la reducida al nivel del mar; en altura usa la presión real del lugar) y la humedad relativa.",
        "campos": [
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 25, "paso": "any", "min": -80, "max": 60, "unidad": "°C"},
            {"id": "p", "etiqueta": "Presión del aire", "valor": 1013.25, "paso": "any", "min": 0, "unidad": "hPa"},
            {"id": "hr", "etiqueta": "Humedad relativa", "valor": 60, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
        ],
        "calculo": r"""
if (!(v.t >= -80 && v.t <= 60)) return "Pon una temperatura entre -80 y 60 °C.";
if (!(v.p > 0)) return "Pon la presión en hectopascales.";
if (!(v.hr >= 0 && v.hr <= 100)) return "Pon la humedad relativa, entre 0 y 100 %.";
var T = v.t + 273.15, P = v.p * 100;
var es = 610.78 * Math.pow(10, 7.5 * v.t / (v.t + 237.3));
var pv = Math.min(P, es * v.hr / 100), pd = P - pv;
var rho = pd / (287.058 * T) + pv / (461.495 * T), seco = P / (287.058 * T);
return [["Densidad del aire (kg/m³)", rho, "num"], ["Densidad si el aire fuera seco (kg/m³)", seco, "num"],
        ["Diferencia con el aire estándar de 1,225 kg/m³", (rho / 1.225 - 1) * 100, "pct"],
        ["Presión del vapor de agua (hPa)", pv / 100, "num"], ["Masa de 1 m³ de aire (gramos)", rho * 1000, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El aire húmedo es una mezcla de aire seco y vapor de agua, y cada uno se trata como un gas ideal. La presión del vapor sale de la humedad relativa y de la presión de saturación, que se calcula con la fórmula de Magnus-Tetens:</p>
<code class="formula">e<sub>s</sub> (Pa) = 610,78 × 10<sup>7,5·t ÷ (t + 237,3)</sup> &nbsp;&nbsp; p<sub>v</sub> = e<sub>s</sub> × HR ÷ 100<br>ρ = (P − p<sub>v</sub>) ÷ (287,058 × T) + p<sub>v</sub> ÷ (461,495 × T)</code>
<p>T es la temperatura en kelvin (°C + 273,15), P la presión en pascales, 287,058 J/(kg·K) la constante del aire seco y 461,495 J/(kg·K) la del vapor de agua.</p>
<h2>Ejemplo</h2>
<p>A 25 °C, 1.013,25 hPa y 60 % de humedad: e<sub>s</sub> = 31,7 hPa y p<sub>v</sub> = 19,0 hPa. ρ = 99.425 ÷ (287,058 × 298,15) + 1.902 ÷ (461,495 × 298,15) = 1,1617 + 0,0138 = <strong>1,175 kg/m³</strong>, un 4 % menos que el aire estándar (15 °C, seco, 1,225 kg/m³).</p>
<h2>Cómo interpretarlo</h2>
<p>El aire caliente pesa menos que el frío, y aunque parezca raro, el húmedo pesa menos que el seco, porque una molécula de agua (18 g/mol) es más ligera que la media del aire (29 g/mol). Por eso los aviones necesitan más pista los días de calor, los motores rinden algo menos y una pelota llega algo más lejos en verano y en altura.</p>
""",
        "faq": [
            ("¿Cuál es la densidad del aire?", "A 15 °C, aire seco y nivel del mar (1.013,25 hPa), 1,225 kg/m³: un metro cúbico de aire pesa algo más de 1,2 kilos."),
            ("¿El aire húmedo pesa más o menos que el seco?", "Menos, porque el vapor de agua es más ligero que el nitrógeno y el oxígeno a los que sustituye."),
            ("¿Cómo cambia la densidad del aire con la temperatura?", "Baja más o menos un 0,35 % por cada grado que sube, a la misma presión."),
        ],
        "relacionadas": ["presion-atmosferica-altitud", "ley-gases-ideales", "humedad-relativa-absoluta", "densidad-masa-volumen"],
    },
    {
        "slug": "titulacion-acido-base",
        "titulo": "Calculadora de valoración o titulación ácido-base",
        "titulo_seo": "Calculadora de titulación ácido-base: concentración de la muestra con el volumen gastado",
        "categoria": "ciencia",
        "descripcion": "Calcula la concentración de un ácido o una base con una valoración: molaridad del valorante, volumen gastado en la bureta y volumen de la muestra.",
        "palabras": ["calculadora titulacion acido base", "valoracion acido base calcular concentracion", "punto de equivalencia volumen", "titulacion naoh hcl", "calcular molaridad titulacion", "valoracion h2so4 naoh"],
        "intro": "Pon la concentración de la disolución de la bureta (el valorante), los mililitros que has gastado hasta el punto de equivalencia, los mililitros de muestra y cuántos moles de valorante reaccionan con cada mol de la muestra.",
        "campos": [
            {"id": "cv", "etiqueta": "Concentración del valorante", "valor": 0.1, "paso": "any", "min": 0, "unidad": "mol/L"},
            {"id": "vv", "etiqueta": "Volumen gastado en la bureta", "valor": 12.5, "paso": "any", "min": 0, "unidad": "ml"},
            {"id": "vm", "etiqueta": "Volumen de la muestra", "valor": 25, "paso": "any", "min": 0, "unidad": "ml"},
            {"id": "n", "etiqueta": "Reacción", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "1 a 1: HCl, HNO₃ o CH₃COOH con NaOH; NaOH con HCl"), ("2", "2 a 1: H₂SO₄ con NaOH; Ca(OH)₂ o Na₂CO₃ con HCl"), ("3", "3 a 1: H₃PO₄ con NaOH hasta el tercer protón"), ("0.5", "1 a 2: NaOH con H₂SO₄")]},
            {"id": "mm", "etiqueta": "Masa molar de la muestra (opcional, para g/L)", "valor": 36.46, "paso": "any", "min": 0, "unidad": "g/mol"},
        ],
        "calculo": r"""
if (!(v.cv > 0)) return "Pon la concentración del valorante.";
if (!(v.vv > 0)) return "Pon el volumen gastado en la bureta.";
if (!(v.vm > 0)) return "Pon el volumen de la muestra.";
var n = Number(v.n);
var molV = v.cv * v.vv / 1000, molM = molV / n, c = molM / (v.vm / 1000);
var r = [["Concentración de la muestra (mol/L)", c, "num"], ["Moles de valorante gastados", molV, "num"],
         ["Moles de la muestra", molM, "num"], ["Milimoles de la muestra", molM * 1000, "num"]];
if (v.mm > 0) { r.push(["Concentración en masa (g/L)", c * v.mm, "num"]); r.push(["Gramos en la muestra", molM * v.mm, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En el punto de equivalencia, los moles de valorante que has añadido con la bureta son justo los que hacen falta para reaccionar con toda la muestra, según la reacción ajustada. Por ejemplo, H₂SO₄ + 2 NaOH → Na₂SO₄ + 2 H₂O: hacen falta 2 moles de NaOH por cada mol de ácido sulfúrico.</p>
<code class="formula">moles de valorante = C<sub>valorante</sub> × V<sub>gastado</sub><br>moles de muestra = moles de valorante ÷ moles de valorante por mol de muestra<br>C<sub>muestra</sub> = moles de muestra ÷ V<sub>muestra</sub></code>
<p>Los volúmenes se pasan de mililitros a litros dividiendo entre 1.000. La concentración en gramos por litro es la molaridad por la masa molar (36,46 g/mol el HCl, 98,08 el H₂SO₄, 40,00 el NaOH, 60,05 el ácido acético).</p>
<h2>Ejemplo</h2>
<p>25 ml de HCl se valoran con NaOH 0,1 M y se gastan 12,5 ml: 0,1 × 0,0125 = 0,00125 mol de NaOH, que son 0,00125 mol de HCl en 0,025 L: <strong>0,05 mol/L</strong>, 1,82 g/L. Si la muestra fuera H₂SO₄, sería la mitad: 0,025 mol/L.</p>
<h2>Cómo interpretarlo</h2>
<p>La precisión depende de leer bien la bureta y de elegir el indicador adecuado: fenolftaleína para ácido débil con base fuerte, naranja de metilo para base débil con ácido fuerte; con ácido y base fuertes valen los dos. Repite la valoración al menos dos veces y usa la media de los volúmenes que coincidan en ±0,1 ml.</p>
""",
        "faq": [
            ("¿Cómo se calcula la concentración en una valoración?", "Multiplica la molaridad del valorante por los litros gastados, divide por los moles de valorante que reaccionan con cada mol de muestra y después por los litros de muestra."),
            ("¿Qué es el punto de equivalencia?", "El momento en que se ha añadido la cantidad justa de valorante para reaccionar con toda la muestra. El indicador cambia de color cerca de ese punto (el punto final)."),
            ("¿Por qué el ácido sulfúrico gasta el doble de NaOH?", "Porque tiene dos protones ácidos: cada mol de H₂SO₄ reacciona con 2 moles de NaOH."),
        ],
        "relacionadas": ["molaridad-disolucion", "ph-concentracion", "reactivo-limitante", "masa-molar"],
    },
    {
        "slug": "distancia-eco-sonido",
        "titulo": "Calculadora de distancia por el eco",
        "titulo_seo": "Distancia por el eco: a cuántos metros está una pared, un acantilado o el fondo",
        "categoria": "ciencia",
        "descripcion": "Calcula a qué distancia está una pared, una montaña o el fondo del mar a partir de los segundos que tarda en volver el eco, en el aire o en el agua.",
        "palabras": ["distancia por el eco", "calcular distancia con el eco", "eco tiempo distancia formula", "a que distancia esta la montaña eco", "sonar profundidad tiempo", "velocidad del sonido eco"],
        "intro": "Pon los segundos que pasan desde que haces el ruido hasta que oyes el eco, el medio por el que viaja el sonido y, si es aire, la temperatura.",
        "campos": [
            {"id": "s", "etiqueta": "Segundos hasta oír el eco", "valor": 2, "paso": "any", "min": 0, "unidad": "s"},
            {"id": "m", "etiqueta": "Medio", "tipo": "opciones", "valor": "aire",
             "opciones": [("aire", "Aire"), ("dulce", "Agua dulce (unos 1.482 m/s)"), ("mar", "Agua de mar (unos 1.500 m/s)")]},
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 20, "paso": "any", "min": -50, "max": 60, "unidad": "°C",
             "segun": {"m": {"aire": "Temperatura del aire", "dulce": None, "mar": None}}},
        ],
        "calculo": r"""
if (!(v.s > 0)) return "Pon los segundos que tarda el eco.";
var c;
if (v.m === "aire") {
  if (!(v.t >= -50 && v.t <= 60)) return "Pon una temperatura entre -50 y 60 °C.";
  c = 331.3 * Math.sqrt(1 + v.t / 273.15);
} else c = v.m === "dulce" ? 1482 : 1500;
var d = c * v.s / 2;
var r = [["Distancia hasta el obstáculo (m)", d, "num"], ["Distancia (km)", d / 1000, "num"], ["Velocidad del sonido (m/s)", c, "num"],
         ["Recorrido total del sonido, ida y vuelta (m)", c * v.s, "num"]];
if (v.m === "aire") r.push(["Distancia mínima para oír un eco separado (m)", c * 0.1 / 2, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El sonido va hasta el obstáculo, rebota y vuelve, así que recorre dos veces la distancia. Por eso se multiplica la velocidad del sonido por el tiempo y se divide entre dos. En el aire, la velocidad depende de la temperatura; en el agua es más de cuatro veces mayor.</p>
<code class="formula">distancia = velocidad del sonido × tiempo ÷ 2<br>velocidad en el aire = 331,3 × √(1 + T ÷ 273,15) m/s</code>
<p>Para el agua se usan valores medios: unos 1.482 m/s en agua dulce a 20 °C y unos 1.500 m/s en el mar, que cambian algo con la temperatura, la salinidad y la profundidad. Es el mismo principio que usan las sondas de los barcos y los sensores de aparcamiento.</p>
<h2>Ejemplo</h2>
<p>Gritas frente a un acantilado y el eco vuelve a los 2 segundos, con 20 °C: la velocidad del sonido es de 343,2 m/s, así que 343,2 × 2 ÷ 2 = <strong>343 metros</strong>. Una sonda que recibe el eco del fondo del mar a los 0,1 segundos marca 1.500 × 0,1 ÷ 2 = 75 m de profundidad.</p>
<h2>Cómo interpretarlo</h2>
<p>El oído solo separa el eco del sonido original si llega al menos una décima de segundo después: con menos de unos 17 metros hasta la pared, oyes reverberación, no eco. Medir el tiempo con un cronómetro a mano tiene un error de un par de décimas, así que la distancia es aproximada; repite varias veces y haz la media.</p>
""",
        "faq": [
            ("¿Cómo se calcula la distancia con el eco?", "Multiplica la velocidad del sonido (unos 343 m/s en el aire a 20 °C) por los segundos que tarda el eco y divide entre dos."),
            ("¿A qué distancia hay que estar para oír eco?", "A unos 17 metros o más de la pared, para que el eco llegue al menos una décima de segundo después."),
            ("¿Cómo mide un sonar la profundidad?", "Envía un pulso de sonido y mide cuánto tarda en volver del fondo: con 1.500 m/s en el mar, cada segundo de ida y vuelta son 750 metros."),
        ],
        "relacionadas": ["velocidad-sonido-temperatura", "distancia-rayo-trueno", "nivel-sonoro-distancia", "efecto-doppler"],
    },
    {
        "slug": "intensidad-sonido-distancia",
        "titulo": "Calculadora de decibelios según la distancia",
        "titulo_seo": "Cuántos decibelios llegan a otra distancia de la fuente de ruido",
        "categoria": "ciencia",
        "descripcion": "Calcula cuántos decibelios llegan a otra distancia de una fuente de ruido y a qué distancia baja el ruido hasta el nivel que quieras.",
        "palabras": ["decibelios distancia", "atenuacion sonido distancia", "ley inversa del cuadrado sonido", "cuantos db bajan al doble de distancia", "nivel sonoro a distancia", "ruido a x metros"],
        "intro": "Pon el nivel de ruido medido a una distancia conocida de la fuente y la distancia a la que quieres saber cuánto llega. Si pones también un nivel objetivo, se calcula a qué distancia se alcanza.",
        "campos": [
            {"id": "l1", "etiqueta": "Nivel de ruido medido", "valor": 90, "paso": "any", "unidad": "dB"},
            {"id": "r1", "etiqueta": "Distancia a la que se midió", "valor": 1, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "r2", "etiqueta": "Distancia a la que quieres saber el ruido", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "lo", "etiqueta": "Nivel objetivo (opcional)", "valor": 55, "paso": "any", "unidad": "dB"},
        ],
        "calculo": r"""
if (!(v.r1 > 0) || !(v.r2 > 0)) return "Pon las dos distancias (mayores que cero).";
if (!(isFinite(v.l1))) return "Pon el nivel de ruido medido.";
var dl = 20 * Math.log10(v.r2 / v.r1), l2 = v.l1 - dl;
var r = [["Nivel a esa distancia (dB)", l2, "num"], ["Diferencia (dB)", -dl, "num"], ["La intensidad se divide entre", Math.pow(v.r2 / v.r1, 2), "num"]];
if (isFinite(v.lo)) {
  var ro = v.r1 * Math.pow(10, (v.l1 - v.lo) / 20);
  r.push(["Distancia a la que baja a " + String(v.lo).replace(".", ",") + " dB (m)", ro, "num"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una fuente de sonido pequeña al aire libre reparte su energía en una esfera cada vez mayor. La intensidad baja con el cuadrado de la distancia (ley de la inversa del cuadrado), y en decibelios eso es:</p>
<code class="formula">L₂ = L₁ − 20 × log₁₀(r₂ ÷ r₁)</code>
<p>Cada vez que doblas la distancia, el nivel baja unos 6 dB; cada vez que la multiplicas por 10, baja 20 dB. Despejando, la distancia a la que se llega a un nivel objetivo es r = r₁ × 10^((L₁ − L objetivo) ÷ 20).</p>
<h2>Ejemplo</h2>
<p>Una máquina que da 90 dB a 1 metro llega a 10 metros con 90 − 20 × log₁₀(10) = <strong>70 dB</strong>. Para bajar a 55 dB hay que alejarse 1 × 10^(35 ÷ 20) = unos 56 metros.</p>
<h2>Cómo interpretarlo</h2>
<p>Es el caso ideal de una fuente puntual en campo libre, sin paredes ni obstáculos. Dentro de una habitación los rebotes hacen que el ruido baje menos con la distancia; una carretera con mucho tráfico se comporta como una fuente en línea y baja unos 3 dB al doblar la distancia; y a cientos de metros el aire, el suelo, el viento y las barreras lo atenúan algo más. Úsalo como estimación, no como medición oficial de ruido.</p>
""",
        "faq": [
            ("¿Cuántos decibelios baja el ruido al doble de distancia?", "Unos 6 dB para una fuente puntual al aire libre. Si te alejas 10 veces más, baja 20 dB."),
            ("¿Por qué el ruido baja menos dentro de casa?", "Porque las paredes, el suelo y el techo reflejan el sonido, y los rebotes se suman al sonido directo. Lejos de la fuente, el nivel casi deja de bajar."),
            ("¿Sirve para el ruido de una carretera?", "Solo de forma aproximada: una carretera con mucho tráfico actúa como una línea de fuentes y el ruido baja unos 3 dB al doblar la distancia, no 6."),
        ],
        "relacionadas": ["decibelios-sumar", "velocidad-sonido-temperatura", "distancia-eco-sonido", "frecuencia-longitud-onda"],
    },
    {
        "slug": "longitud-onda-de-broglie",
        "titulo": "Calculadora de la longitud de onda de De Broglie",
        "titulo_seo": "Longitud de onda de De Broglie de un electrón, protón o neutrón",
        "categoria": "ciencia",
        "descripcion": "Calcula la longitud de onda de De Broglie de un electrón, un protón, un neutrón o una partícula alfa a partir de su velocidad o de la tensión que lo acelera.",
        "palabras": ["longitud de onda de de broglie", "de broglie electron", "lambda = h/p", "longitud de onda electron acelerado", "dualidad onda particula calculadora", "longitud de onda neutron"],
        "intro": "Elige la partícula y cómo conoces su movimiento: por su velocidad o por la tensión eléctrica (voltios) con la que se acelera desde el reposo. Se tiene en cuenta la relatividad, así que sirve también para electrones muy rápidos.",
        "campos": [
            {"id": "pa", "etiqueta": "Partícula", "tipo": "opciones", "valor": "e",
             "opciones": [("e", "Electrón"), ("p", "Protón"), ("n", "Neutrón"), ("a", "Partícula alfa"), ("o", "Otra (pon la masa)")]},
            {"id": "m", "etiqueta": "Masa de la partícula", "valor": 1, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"pa": {"e": None, "p": None, "n": None, "a": None}}},
            {"id": "modo", "etiqueta": "Dato que conoces", "tipo": "opciones", "valor": "vol",
             "opciones": [("vol", "Tensión de aceleración (voltios)"), ("vel", "Velocidad")]},
            {"id": "volt", "etiqueta": "Tensión de aceleración", "valor": 100, "paso": "any", "min": 0, "unidad": "V",
             "segun": {"modo": {"vel": None}}},
            {"id": "vel", "etiqueta": "Velocidad", "valor": 1000, "paso": "any", "min": 0, "unidad": "m/s",
             "segun": {"modo": {"vol": None}}},
        ],
        "calculo": r"""
var h = 6.62607015e-34, e = 1.602176634e-19, c = 299792458;
var d = {e: [9.1093837015e-31, 1], p: [1.67262192369e-27, 1], n: [1.67492749804e-27, 0], a: [6.6446573357e-27, 2]}[v.pa];
var m, q;
if (v.pa === "o") { if (!(v.m > 0)) return "Pon la masa de la partícula en kg."; m = v.m; q = 1; } else if (d) { m = d[0]; q = d[1]; } else return "Elige la partícula.";
var p, ek;
if (v.modo === "vel") {
  if (!(v.vel > 0)) return "Pon la velocidad de la partícula.";
  if (v.vel >= c) return "La velocidad tiene que ser menor que la de la luz (299.792.458 m/s).";
  var gm = 1 / Math.sqrt(1 - Math.pow(v.vel / c, 2));
  p = gm * m * v.vel; ek = (gm - 1) * m * c * c;
} else {
  if (q === 0) return "El neutrón no tiene carga: no se puede acelerar con una tensión. Elige «Velocidad».";
  if (v.pa === "o") return "Para otra partícula, usa la velocidad.";
  if (!(v.volt > 0)) return "Pon la tensión de aceleración en voltios.";
  ek = q * e * v.volt; p = Math.sqrt(2 * m * ek * (1 + ek / (2 * m * c * c)));
}
var lam = h / p;
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var s = y.toExponential(3).split("e"); return s[0].replace(".", ",") + " × 10^" + Number(s[1]); };
var vel = p / Math.sqrt(m * m + p * p / (c * c));
return [["Longitud de onda (nm)", g(lam * 1e9), "texto"], ["Longitud de onda (m)", g(lam), "texto"], ["Longitud de onda (pm)", g(lam * 1e12), "texto"],
        ["Cantidad de movimiento (kg·m/s)", g(p), "texto"], ["Energía cinética (eV)", g(ek / e), "texto"], ["Velocidad (m/s)", g(vel), "texto"], ["Velocidad respecto a la luz", vel / c * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Louis de Broglie propuso en 1924 que toda partícula en movimiento se comporta también como una onda, con una longitud de onda que depende de su cantidad de movimiento p:</p>
<code class="formula">λ = h ÷ p</code>
<p>h es la constante de Planck (6,62607015 × 10⁻³⁴ J·s). Si conoces la velocidad, p = γ·m·v, donde γ = 1 ÷ √(1 − v²/c²) es el factor relativista (casi 1 a velocidades pequeñas). Si la partícula se acelera desde el reposo con una tensión V, gana una energía cinética E = q·V y su cantidad de movimiento es p = √(2·m·E·(1 + E ÷ (2·m·c²))). Las masas son los valores recomendados por CODATA 2018.</p>
<h2>Ejemplo</h2>
<p>Un electrón acelerado con 100 V gana 100 eV de energía. Su cantidad de movimiento es √(2 × 9,109 × 10⁻³¹ × 1,602 × 10⁻¹⁷) ≈ 5,40 × 10⁻²⁴ kg·m/s, y su longitud de onda es 6,626 × 10⁻³⁴ ÷ 5,40 × 10⁻²⁴ ≈ <strong>0,1226 nm</strong>, parecida a la distancia entre átomos de un cristal.</p>
<h2>Cómo interpretarlo</h2>
<p>La longitud de onda de los electrones de unas decenas o cientos de voltios es del tamaño de los átomos, por eso se difractan en los cristales (experimento de Davisson y Germer) y por eso los microscopios electrónicos ven mucho más detalle que los ópticos. Para objetos cotidianos la longitud de onda es tan diminuta que su comportamiento ondulatorio no se nota.</p>
""",
        "faq": [
            ("¿Qué es la longitud de onda de De Broglie?", "La longitud de onda asociada a una partícula en movimiento: λ = h ÷ p. Es la base de la dualidad onda-partícula de la mecánica cuántica."),
            ("¿Cuál es la longitud de onda de un electrón acelerado con 100 V?", "Unos 0,123 nm. Una fórmula rápida para electrones no relativistas es λ ≈ 1,226 ÷ √V nanómetros."),
            ("¿Por qué no notamos que una pelota es una onda?", "Porque su cantidad de movimiento es enorme comparada con h: una pelota de 0,1 kg a 10 m/s tiene una longitud de onda de unos 6,6 × 10⁻³⁴ m, imposible de detectar."),
        ],
        "relacionadas": ["energia-foton", "frecuencia-longitud-onda", "energia-cinetica-potencial", "dilatacion-tiempo-relatividad"],
    },
    {
        "slug": "fuerza-lorentz-carga",
        "titulo": "Calculadora de la fuerza de Lorentz sobre una carga",
        "titulo_seo": "Fuerza magnética sobre una carga en movimiento y radio de giro",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza magnética (de Lorentz) sobre un electrón, un protón u otra carga en un campo magnético, el radio de su órbita y su periodo de giro.",
        "palabras": ["fuerza de lorentz", "fuerza magnetica sobre una carga", "f = q v b sen", "radio de giro carga campo magnetico", "frecuencia ciclotron", "movimiento carga campo magnetico"],
        "intro": "Elige la partícula (o pon su carga y su masa), su velocidad, la intensidad del campo magnético y el ángulo entre la velocidad y el campo. Se calcula la fuerza, el radio de la circunferencia que describe y lo que tarda en dar una vuelta.",
        "campos": [
            {"id": "pa", "etiqueta": "Partícula", "tipo": "opciones", "valor": "p",
             "opciones": [("p", "Protón"), ("e", "Electrón"), ("a", "Partícula alfa"), ("o", "Otra (pon la carga y la masa)")]},
            {"id": "q", "etiqueta": "Carga", "valor": 1e-6, "paso": "any", "unidad": "C",
             "segun": {"pa": {"p": None, "e": None, "a": None}}},
            {"id": "m", "etiqueta": "Masa", "valor": 0.001, "paso": "any", "min": 0, "unidad": "kg",
             "segun": {"pa": {"p": None, "e": None, "a": None}}},
            {"id": "v", "etiqueta": "Velocidad", "valor": 1000000, "paso": "any", "min": 0, "unidad": "m/s"},
            {"id": "b", "etiqueta": "Campo magnético", "valor": 0.5, "paso": "any", "min": 0, "unidad": "T"},
            {"id": "ang", "etiqueta": "Ángulo entre la velocidad y el campo", "valor": 90, "paso": "any", "min": 0, "max": 180, "unidad": "°"},
        ],
        "calculo": r"""
var e = 1.602176634e-19;
var d = {p: [e, 1.67262192369e-27], e: [-e, 9.1093837015e-31], a: [2 * e, 6.6446573357e-27]}[v.pa];
var q, m;
if (v.pa === "o") { q = Number(v.q); m = Number(v.m); if (!q) return "Pon la carga de la partícula en culombios."; if (!(m > 0)) return "Pon la masa de la partícula en kg."; }
else if (d) { q = d[0]; m = d[1]; } else return "Elige la partícula.";
if (!(v.v > 0)) return "Pon la velocidad de la partícula.";
if (!(v.b > 0)) return "Pon la intensidad del campo magnético en teslas.";
if (!(v.ang >= 0 && v.ang <= 180)) return "El ángulo tiene que estar entre 0 y 180 grados.";
var s = Math.sin(v.ang * Math.PI / 180); if (Math.abs(s) < 1e-12) s = 0;
var aq = Math.abs(q), f = aq * v.v * v.b * s;
var g = function (y) { if (y === 0) return "0"; var a = Math.abs(y); if (a >= 1e-3 && a < 1e9) return y.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); var t = y.toExponential(3).split("e"); return t[0].replace(".", ",") + " × 10^" + Number(t[1]); };
var T = 2 * Math.PI * m / (aq * v.b);
var r = [["Fuerza magnética (N)", g(f), "texto"]];
if (s === 0) { r.push(["Movimiento", "La velocidad es paralela al campo: no hay fuerza y la partícula sigue recta", "texto"]); return r; }
var rad = m * v.v * s / (aq * v.b);
r.push(["Radio de giro (m)", g(rad), "texto"], ["Radio de giro (cm)", g(rad * 100), "texto"], ["Periodo de una vuelta (s)", g(T), "texto"], ["Frecuencia de giro (Hz)", g(1 / T), "texto"], ["Aceleración (m/s²)", g(f / m), "texto"]);
if (s < 0.9999) r.push(["Paso de la hélice (m)", g(v.v * Math.cos(v.ang * Math.PI / 180) * T), "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un campo magnético empuja a una carga en movimiento con una fuerza perpendicular a su velocidad y al campo (la parte magnética de la fuerza de Lorentz):</p>
<code class="formula">F = |q| × v × B × sen θ</code>
<p>Como la fuerza siempre es perpendicular a la velocidad, no cambia la rapidez de la partícula, solo su dirección: la hace girar en una circunferencia de radio r = m·v·sen θ ÷ (|q|·B). El tiempo de una vuelta, T = 2π·m ÷ (|q|·B), no depende de la velocidad (es la frecuencia de ciclotrón). Si la velocidad no es perpendicular al campo, la partícula avanza además a lo largo del campo y describe una hélice. Las cargas y masas son los valores de CODATA 2018; no se tiene en cuenta la relatividad, así que vale para velocidades bastante menores que la de la luz.</p>
<h2>Ejemplo</h2>
<p>Un protón a 1.000.000 m/s, perpendicular a un campo de 0,5 T: F = 1,602 × 10⁻¹⁹ × 10⁶ × 0,5 = <strong>8,01 × 10⁻¹⁴ N</strong>. Su radio de giro es 1,673 × 10⁻²⁷ × 10⁶ ÷ (1,602 × 10⁻¹⁹ × 0,5) ≈ 0,0209 m, unos 2,1 cm, y da una vuelta cada 1,31 × 10⁻⁷ s.</p>
<h2>Cómo interpretarlo</h2>
<p>El sentido de la fuerza se obtiene con la regla de la mano derecha para cargas positivas y es el contrario para cargas negativas, como el electrón. Este principio es el de los ciclotrones, los espectrómetros de masas y las auroras polares, donde las partículas del viento solar giran en espiral alrededor de las líneas del campo magnético de la Tierra.</p>
""",
        "faq": [
            ("¿Cuál es la fórmula de la fuerza magnética sobre una carga?", "F = q·v·B·sen θ, donde θ es el ángulo entre la velocidad y el campo. Es máxima cuando son perpendiculares y nula cuando son paralelos."),
            ("¿Por qué el campo magnético no cambia la velocidad de la carga?", "Porque la fuerza es siempre perpendicular al movimiento: no hace trabajo, solo cambia la dirección. Por eso la carga gira en círculos."),
            ("¿Qué es la frecuencia de ciclotrón?", "Las vueltas por segundo que da una carga en un campo magnético: f = |q|·B ÷ (2π·m). No depende de la velocidad, mientras no sea cercana a la de la luz."),
        ],
        "relacionadas": ["campo-magnetico-solenoide", "fuerza-centripeta", "ley-coulomb", "campo-electrico-carga-puntual"],
    },
    {
        "slug": "rendimiento-reaccion-quimica",
        "titulo": "Calculadora de rendimiento de una reacción química",
        "titulo_seo": "Rendimiento teórico y porcentaje de rendimiento de una reacción química",
        "categoria": "ciencia",
        "descripcion": "Calcula la masa teórica de producto de una reacción química por estequiometría y el porcentaje de rendimiento a partir de la masa obtenida de verdad.",
        "palabras": ["rendimiento de una reaccion", "porcentaje de rendimiento quimica", "rendimiento teorico calculo", "como calcular el rendimiento de una reaccion", "rendimiento real y teorico", "estequiometria rendimiento"],
        "intro": "Pon la masa del reactivo limitante (el que se acaba primero) y su masa molar, los coeficientes de la ecuación ajustada para ese reactivo y para el producto, la masa molar del producto y los gramos de producto que has obtenido de verdad.",
        "campos": [
            {"id": "mr", "etiqueta": "Masa del reactivo limitante", "valor": 10, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "Mr", "etiqueta": "Masa molar del reactivo", "valor": 100.09, "paso": "any", "min": 0, "unidad": "g/mol"},
            {"id": "a", "etiqueta": "Coeficiente del reactivo en la ecuación ajustada", "valor": 1, "paso": "any", "min": 0},
            {"id": "b", "etiqueta": "Coeficiente del producto en la ecuación ajustada", "valor": 1, "paso": "any", "min": 0},
            {"id": "Mp", "etiqueta": "Masa molar del producto", "valor": 56.08, "paso": "any", "min": 0, "unidad": "g/mol"},
            {"id": "real", "etiqueta": "Masa de producto obtenida (rendimiento real)", "valor": 5, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.mr > 0) || !(v.Mr > 0)) return "Pon la masa y la masa molar del reactivo limitante.";
if (!(v.a > 0) || !(v.b > 0)) return "Pon los coeficientes de la ecuación ajustada.";
if (!(v.Mp > 0)) return "Pon la masa molar del producto.";
var nr = v.mr / v.Mr, np = nr * v.b / v.a, teo = np * v.Mp;
var r = [["Rendimiento teórico (g de producto)", teo, "num"], ["Moles de reactivo", nr, "num"], ["Moles de producto teóricos", np, "num"]];
if (v.real > 0) { r.unshift(["Porcentaje de rendimiento", v.real / teo * 100, "pct"]); r.push(["Producto que falta respecto al teórico (g)", teo - v.real, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El <strong>rendimiento teórico</strong> es la masa de producto que se obtendría si todo el reactivo limitante reaccionara sin pérdidas. Se calcula con la estequiometría de la ecuación ajustada:</p>
<code class="formula">moles de reactivo = masa ÷ masa molar<br>moles de producto = moles de reactivo × coeficiente del producto ÷ coeficiente del reactivo<br>rendimiento teórico = moles de producto × masa molar del producto<br>% de rendimiento = masa obtenida ÷ rendimiento teórico × 100</code>
<h2>Ejemplo</h2>
<p>Al calentar 10 g de carbonato de calcio (CaCO₃, 100,09 g/mol) se descompone en óxido de calcio (CaO, 56,08 g/mol) y CO₂: CaCO₃ → CaO + CO₂, con coeficientes 1 y 1. Los moles de CaCO₃ son 10 ÷ 100,09 = 0,0999 mol, así que el rendimiento teórico es 0,0999 × 56,08 = <strong>5,60 g de CaO</strong>. Si se obtienen 5,0 g, el rendimiento es 5,0 ÷ 5,60 = <strong>89,2 %</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>El rendimiento real casi siempre es menor que el teórico: reacciones que no llegan al final, reacciones secundarias, pérdidas al filtrar o al pasar de un recipiente a otro. Un rendimiento por encima del 100 % suele indicar que el producto está húmedo o impuro. Si no sabes qué reactivo es el limitante, calcúlalo primero con la calculadora de reactivo limitante.</p>
""",
        "faq": [
            ("¿Cómo se calcula el porcentaje de rendimiento?", "Dividiendo la masa de producto que has obtenido entre el rendimiento teórico y multiplicando por 100."),
            ("¿Qué es el rendimiento teórico?", "La cantidad máxima de producto que se puede obtener con el reactivo limitante según la ecuación ajustada, si reaccionara todo sin pérdidas."),
            ("¿Por qué el rendimiento puede salir más del 100 %?", "Porque el producto pesado tiene agua o impurezas, o porque se ha usado mal el reactivo limitante en el cálculo. En una reacción real no puede obtenerse más producto del teórico."),
        ],
        "relacionadas": ["reactivo-limitante", "gramos-a-moles", "masa-molar", "molaridad-disolucion"],
    },
    {
        "slug": "pureza-reactivo-riqueza",
        "titulo": "Calculadora de reactivo según la riqueza o pureza",
        "titulo_seo": "Cuánto reactivo comercial pesar o medir según su riqueza (pureza) y densidad",
        "categoria": "ciencia",
        "descripcion": "Calcula los gramos o mililitros de reactivo comercial que necesitas según su riqueza o pureza (% en masa) y su densidad, para tener una masa de sustancia pura.",
        "palabras": ["riqueza de un reactivo", "pureza reactivo calculo", "gramos de reactivo impuro", "hcl 37 por ciento cuantos ml", "riqueza y densidad quimica", "masa de reactivo comercial"],
        "intro": "Pon la masa de sustancia pura que necesitas (o los moles y la masa molar), la riqueza que indica la etiqueta del bote en % en masa y, si es un líquido, su densidad. Te dice cuánto producto comercial pesar o medir.",
        "campos": [
            {"id": "modo", "etiqueta": "Lo que necesito", "tipo": "opciones", "valor": "masa",
             "opciones": [("masa", "Una masa de sustancia pura"), ("moles", "Un número de moles")]},
            {"id": "m", "etiqueta": "Masa de sustancia pura", "valor": 10, "paso": "any", "min": 0, "unidad": "g",
             "segun": {"modo": {"moles": None}}},
            {"id": "n", "etiqueta": "Moles de sustancia pura", "valor": 0.5, "paso": "any", "min": 0, "unidad": "mol",
             "segun": {"modo": {"masa": None}}},
            {"id": "M", "etiqueta": "Masa molar de la sustancia", "valor": 36.46, "paso": "any", "min": 0, "unidad": "g/mol",
             "segun": {"modo": {"masa": None}}},
            {"id": "w", "etiqueta": "Riqueza o pureza (% en masa)", "valor": 37, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "d", "etiqueta": "Densidad del producto (si es líquido; si no, déjalo en 0)", "valor": 1.19, "paso": "any", "min": 0, "unidad": "g/mL"},
        ],
        "calculo": r"""
var m = v.m;
if (v.modo == "moles") { if (!(v.n > 0) || !(v.M > 0)) return "Pon los moles y la masa molar."; m = v.n * v.M; }
if (!(m > 0)) return "Pon la masa de sustancia pura que necesitas.";
if (!(v.w > 0) || v.w > 100) return "Pon la riqueza entre 0 y 100 %.";
var mc = m / (v.w / 100);
var r = [["Masa de producto comercial (g)", mc, "num"]];
if (v.d > 0) r.unshift(["Volumen de producto comercial (mL)", mc / v.d, "num"]);
r.push(["Sustancia pura (g)", m, "num"], ["Impurezas o agua que acompañan (g)", mc - m, "num"]);
if (v.d > 0 && v.modo == "moles") r.push(["Molaridad del producto comercial (mol/L)", v.w / 100 * v.d * 1000 / v.M, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los reactivos comerciales no son puros: el ácido clorhídrico concentrado es una disolución con un 37 % en masa de HCl, y muchos sólidos traen un 95 o un 99 % de pureza. La riqueza indica cuántos gramos de sustancia pura hay en cada 100 g de producto:</p>
<code class="formula">masa de producto = masa pura ÷ (riqueza ÷ 100)<br>volumen de producto = masa de producto ÷ densidad</code>
<p>Si partes de moles, la masa pura es moles × masa molar. Con la densidad también se obtiene la molaridad del producto concentrado: riqueza × densidad × 1.000 ÷ masa molar.</p>
<h2>Ejemplo</h2>
<p>Para tener 10 g de HCl puro con un ácido del 37 % y densidad 1,19 g/mL hacen falta 10 ÷ 0,37 = <strong>27,03 g</strong> de ácido comercial, que son 27,03 ÷ 1,19 = <strong>22,71 mL</strong>. Ese ácido tiene una molaridad de 0,37 × 1,19 × 1.000 ÷ 36,46 ≈ 12,1 mol/L.</p>
<h2>Cómo interpretarlo</h2>
<p>Usa siempre la riqueza y la densidad de la etiqueta de tu bote, porque cambian de un fabricante a otro. Si después vas a diluir el reactivo, añade siempre el ácido sobre el agua, nunca al revés, y trabaja con guantes, gafas y en la vitrina.</p>
""",
        "faq": [
            ("¿Qué significa que un reactivo tiene una riqueza del 37 %?", "Que en cada 100 g del producto hay 37 g de la sustancia y el resto es agua u otras sustancias. Es un porcentaje en masa."),
            ("¿Cuántos mL de HCl del 37 % necesito para 1 mol?", "1 mol son 36,46 g de HCl puro, que con un 37 % de riqueza son 98,5 g de ácido comercial; con densidad 1,19 g/mL, unos 82,8 mL."),
            ("¿Riqueza y pureza son lo mismo?", "En la práctica sí: las dos indican el porcentaje en masa de la sustancia que te interesa dentro del producto."),
        ],
        "relacionadas": ["molaridad-disolucion", "dilucion-concentracion", "reactivo-limitante", "rendimiento-reaccion-quimica"],
    },
    {
        "slug": "velocidad-olas-periodo",
        "titulo": "Calculadora de la longitud y la velocidad de las olas según el periodo",
        "titulo_seo": "Longitud de onda y velocidad de las olas según el periodo y la profundidad",
        "categoria": "ciencia",
        "descripcion": "Calcula la longitud de onda, la velocidad y la velocidad de grupo de las olas del mar a partir de su periodo y la profundidad del agua.",
        "palabras": ["velocidad de las olas", "longitud de onda olas periodo", "periodo de las olas surf", "velocidad ola profundidad", "relacion de dispersion olas", "a que velocidad viajan las olas"],
        "intro": "Pon el periodo de las olas, los segundos que pasan entre dos crestas (lo dan las previsiones de surf y las boyas de Puertos del Estado), y la profundidad del agua donde quieres saberlo. Para mar abierto, pon una profundidad grande, por ejemplo 1.000 m.",
        "campos": [
            {"id": "T", "etiqueta": "Periodo de las olas", "valor": 10, "paso": "any", "min": 0, "unidad": "s"},
            {"id": "h", "etiqueta": "Profundidad del agua", "valor": 1000, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
if (!(v.T > 0)) return "Pon el periodo de las olas en segundos.";
if (!(v.h > 0)) return "Pon la profundidad del agua en metros.";
var g = 9.81, w = 2 * Math.PI / v.T, lo = 0, hi = 1;
while (g * hi * Math.tanh(hi * v.h) < w * w) hi *= 2;
for (var i = 0; i < 200; i++) { var k = (lo + hi) / 2; if (g * k * Math.tanh(k * v.h) < w * w) lo = k; else hi = k; }
var k = (lo + hi) / 2, L = 2 * Math.PI / k, c = L / v.T, kh = k * v.h;
var n = kh > 20 ? 0.5 : 0.5 * (1 + 2 * kh / Math.sinh(2 * kh));
var tipo = v.h / L >= 0.5 ? "Aguas profundas (el fondo no afecta)" : (v.h / L <= 0.05 ? "Aguas someras (el fondo manda)" : "Aguas intermedias");
return [["Longitud de onda (m)", L, "num"], ["Velocidad de la ola (m/s)", c, "num"], ["Velocidad de la ola (km/h)", c * 3.6, "num"], ["Velocidad de grupo, a la que viaja la energía (km/h)", c * n * 3.6, "num"], ["Longitud en mar abierto (m)", g * v.T * v.T / (2 * Math.PI), "num"], ["Tipo de agua", tipo, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La teoría lineal de ondas relaciona el periodo T, la longitud de onda L y la profundidad h con la relación de dispersión, que la calculadora resuelve numéricamente:</p>
<code class="formula">ω² = g · k · tanh(k · h), con ω = 2π ÷ T y k = 2π ÷ L<br>velocidad c = L ÷ T</code>
<p>En aguas profundas (profundidad mayor que media longitud de onda), la fórmula se simplifica a L = g · T² ÷ 2π ≈ 1,56 · T², y en aguas someras a c = √(g · h). La energía de un tren de olas viaja a la velocidad de grupo, que en mar abierto es la mitad de la velocidad de cada ola.</p>
<h2>Ejemplo</h2>
<p>Un mar de fondo de 10 segundos en mar abierto tiene una longitud de onda de 9,81 × 100 ÷ 2π = <strong>156,1 m</strong> y cada ola avanza a 15,6 m/s (56,2 km/h). El grupo de olas, y por tanto el aviso de que llega el swell, viaja a unos 28 km/h.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto mayor es el periodo, más largas y rápidas son las olas y más energía traen desde lejos: un swell de 14 s rompe con mucha más fuerza que un mar de viento de 6 s de la misma altura. Al llegar a la costa las olas frenan, se acortan y crecen hasta romper. Es un modelo ideal: no tiene en cuenta corrientes, viento ni olas muy altas.</p>
""",
        "faq": [
            ("¿Qué es el periodo de las olas?", "Los segundos que pasan entre el paso de dos crestas seguidas por un mismo punto. Un periodo largo indica mar de fondo que viene de lejos."),
            ("¿A qué velocidad viajan las olas?", "En mar abierto, a unos 1,56 m/s por cada segundo de periodo: una ola de 10 s avanza a unos 56 km/h. Cerca de la costa, más despacio."),
            ("¿Por qué las olas frenan al llegar a la playa?", "Porque cuando la profundidad es menor que media longitud de onda el fondo frena el movimiento del agua; en aguas muy someras la velocidad solo depende de la profundidad, √(g·h)."),
        ],
        "relacionadas": ["frecuencia-longitud-onda", "ondas-estacionarias-cuerda", "efecto-doppler", "movimiento-armonico-simple"],
    },
    {
        "slug": "velocidad-maxima-curva-peralte",
        "titulo": "Calculadora de velocidad máxima en una curva con peralte",
        "titulo_seo": "Velocidad máxima en una curva según el radio, el peralte y el rozamiento",
        "categoria": "ciencia",
        "descripcion": "Calcula la velocidad máxima a la que se puede tomar una curva sin derrapar según su radio, el peralte y el coeficiente de rozamiento entre ruedas y suelo.",
        "palabras": ["velocidad maxima curva peralte", "curva peraltada fisica", "velocidad maxima en una curva", "peralte y rozamiento formula", "velocidad curva sin rozamiento", "fuerza centripeta curva coche"],
        "intro": "Pon el radio de la curva, su peralte (la inclinación hacia el interior, en % o en grados) y el coeficiente de rozamiento: unos 0,7 en asfalto seco, 0,4 mojado y 0,1 con hielo. Es un ejercicio de física: en carretera manda siempre la señal de velocidad.",
        "campos": [
            {"id": "r", "etiqueta": "Radio de la curva", "valor": 100, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "u", "etiqueta": "Unidad del peralte", "tipo": "opciones", "valor": "pct",
             "opciones": [("pct", "Porcentaje (%)"), ("deg", "Grados (°)")]},
            {"id": "p", "etiqueta": "Peralte", "valor": 6, "paso": "any", "min": 0,
             "segun": {"u": {"pct": "Peralte (%)", "deg": "Peralte (°)"}}},
            {"id": "mu", "etiqueta": "Coeficiente de rozamiento", "valor": 0.7, "paso": "any", "min": 0},
        ],
        "calculo": r"""
if (!(v.r > 0)) return "Pon el radio de la curva en metros.";
if (!(v.p >= 0)) return "Pon el peralte (0 si la curva es plana).";
if (!(v.mu >= 0)) return "Pon el coeficiente de rozamiento.";
var t = v.u == "deg" ? Math.tan(v.p * Math.PI / 180) : v.p / 100;
if (v.u == "deg" && v.p >= 90) return "El peralte en grados tiene que ser menor de 90.";
var g = 9.81, d = 1 - v.mu * t, v0 = Math.sqrt(v.r * g * t);
var r = [];
if (d <= 0) r.push(["Velocidad máxima", "Sin límite teórico: con este peralte y rozamiento no derrapa hacia fuera", "texto"]);
else { var vm = Math.sqrt(v.r * g * (t + v.mu) / d); r.push(["Velocidad máxima (km/h)", vm * 3.6, "num"], ["Velocidad máxima (m/s)", vm, "num"]); }
r.push(["Velocidad ideal sin necesidad de rozamiento (km/h)", v0 * 3.6, "num"], ["Ángulo del peralte (°)", Math.atan(t) * 180 / Math.PI, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para girar, el coche necesita una fuerza centrípeta m·v²/r hacia el centro de la curva. La ponen la inclinación del peralte (una parte de la fuerza normal) y el rozamiento de los neumáticos. Igualando fuerzas a la velocidad límite, con θ el ángulo del peralte y μ el coeficiente de rozamiento:</p>
<code class="formula">v máx = √( r · g · (tan θ + μ) ÷ (1 − μ · tan θ) )<br>v ideal sin rozamiento = √( r · g · tan θ )</code>
<p>Un peralte del 6 % significa que la calzada sube 6 cm por cada metro en horizontal: tan θ = 0,06, unos 3,4°.</p>
<h2>Ejemplo</h2>
<p>Curva de 100 m de radio, peralte del 6 % y asfalto seco (μ = 0,7): v máx = √(100 × 9,81 × 0,76 ÷ 0,958) = 27,9 m/s, <strong>unos 100 km/h</strong>. Con el asfalto mojado (μ = 0,4) baja a unos 77 km/h, y con hielo (μ = 0,1) a unos 45 km/h.</p>
<h2>Cómo interpretarlo</h2>
<p>Es el límite físico ideal: el agarre real depende de los neumáticos, la carga, los baches y la frenada, y el margen de seguridad debe ser amplio. Por eso las curvas se señalizan con velocidades muy inferiores. La «velocidad ideal» es aquella a la que el peralte basta por sí solo para girar, como en los velódromos y los circuitos ovalados.</p>
""",
        "faq": [
            ("¿Qué es el peralte de una curva?", "La inclinación de la calzada hacia el interior de la curva. Ayuda a girar porque parte del peso empuja el vehículo hacia el centro."),
            ("¿Por qué la lluvia reduce tanto la velocidad máxima en una curva?", "Porque el coeficiente de rozamiento baja de unos 0,7 a unos 0,4 y la velocidad máxima depende de su raíz cuadrada: se pierde casi una cuarta parte."),
            ("¿Influye la masa del coche?", "En el modelo ideal no: la masa aparece en todas las fuerzas y se simplifica. En la realidad, un vehículo cargado frena y agarra algo peor."),
        ],
        "relacionadas": ["fuerza-centripeta", "plano-inclinado-rozamiento", "distancia-de-frenado", "segunda-ley-newton"],
    },
    {
        "slug": "profundidad-maxima-nitrox",
        "titulo": "Calculadora de profundidad máxima con nitrox (MOD)",
        "titulo_seo": "Profundidad máxima operativa (MOD) del nitrox, mejor mezcla y profundidad equivalente",
        "categoria": "ciencia",
        "descripcion": "Calcula la profundidad máxima operativa (MOD) de una mezcla nitrox, la mejor mezcla para una profundidad y la profundidad equivalente de aire (EAD).",
        "palabras": ["profundidad maxima nitrox", "mod nitrox calculo", "nitrox 32 profundidad maxima", "mejor mezcla nitrox", "presion parcial oxigeno buceo", "profundidad equivalente aire ead"],
        "intro": "Pon el porcentaje de oxígeno de la mezcla (21 % el aire, 32 % el EAN32) y la presión parcial de oxígeno máxima que quieres respetar: 1,4 bar es el límite de trabajo habitual y 1,6 bar el de contingencia. Para la mejor mezcla y la EAD, pon también la profundidad prevista. Bucear con nitrox exige formación específica.",
        "campos": [
            {"id": "o", "etiqueta": "Oxígeno en la mezcla", "valor": 32, "paso": "any", "min": 0, "max": 100, "unidad": "%"},
            {"id": "pp", "etiqueta": "Presión parcial de oxígeno máxima", "valor": 1.4, "paso": "any", "min": 0, "unidad": "bar"},
            {"id": "d", "etiqueta": "Profundidad prevista de la inmersión", "valor": 25, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
if (!(v.o > 0) || v.o > 100) return "Pon el oxígeno de la mezcla entre 1 y 100 %.";
if (!(v.pp > 0)) return "Pon la presión parcial de oxígeno máxima, por ejemplo 1,4 bar.";
var f = v.o / 100, mod = 10 * (v.pp / f - 1);
var r = [["Profundidad máxima operativa (m)", mod > 0 ? mod : 0, "num"], ["Profundidad máxima con 1,6 bar de contingencia (m)", Math.max(0, 10 * (1.6 / f - 1)), "num"]];
if (v.d > 0) {
  var P = v.d / 10 + 1;
  r.push(["Mejor mezcla para esa profundidad (% de O₂)", Math.min(100, v.pp / P * 100), "pct"], ["Presión parcial de O₂ a esa profundidad (bar)", f * P, "num"]);
  if (f < 1) r.push(["Profundidad equivalente de aire, EAD (m)", Math.max(0, (v.d + 10) * (1 - f) / 0.79 - 10), "num"]);
  if (v.d > mod) r.push(["Aviso", "La profundidad prevista supera la máxima de la mezcla", "texto"]);
}
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Al bajar, la presión aumenta 1 bar por cada 10 m de agua de mar, y la presión parcial del oxígeno que respiras crece con ella. Por encima de cierto valor el oxígeno puede ser tóxico para el sistema nervioso, así que cada mezcla tiene una profundidad máxima:</p>
<code class="formula">MOD = 10 × (pO₂ máxima ÷ fracción de O₂ − 1)<br>mejor mezcla = pO₂ máxima ÷ (profundidad ÷ 10 + 1)<br>EAD = (profundidad + 10) × (1 − fracción de O₂) ÷ 0,79 − 10</code>
<p>La EAD es la profundidad a la que el aire tendría el mismo nitrógeno que tu mezcla. Se usa con las tablas de aire para calcular la descompresión y es la ventaja del nitrox: menos nitrógeno, más tiempo sin paradas.</p>
<h2>Ejemplo</h2>
<p>Con EAN32 y 1,4 bar: MOD = 10 × (1,4 ÷ 0,32 − 1) = <strong>33,75 m</strong> (40 m con 1,6 bar). A 25 m la mejor mezcla sería 1,4 ÷ 3,5 = 40 % de oxígeno, y con EAN32 la profundidad equivalente de aire es (25 + 10) × 0,68 ÷ 0,79 − 10 = 20,1 m.</p>
<h2>Cómo interpretarlo</h2>
<p>Usa la fórmula de 10 m por bar, la de agua salada; en agua dulce la profundidad real sería algo mayor, pero es más prudente no aprovecharla. Analiza siempre tu botella antes de bucear, márcala con su MOD y respeta los límites de tu certificación y de tu ordenador. Esta calculadora sirve para estudiar y planificar, no sustituye la formación.</p>
""",
        "faq": [
            ("¿Cuál es la profundidad máxima con nitrox 32?", "Con una presión parcial de oxígeno de 1,4 bar, 33,75 m (en la práctica se redondea a 33 m). Con 1,6 bar de contingencia, 40 m."),
            ("¿Y con aire normal?", "El aire tiene un 21 % de oxígeno: con 1,4 bar su límite por oxígeno está en 56,7 m, muy por debajo de lo que limita la narcosis del nitrógeno."),
            ("¿Por qué 1,4 bar de presión parcial?", "Es el límite de trabajo que recomiendan la mayoría de agencias de buceo recreativo; 1,6 bar se reserva para la parte de la inmersión con poco esfuerzo, como una parada."),
        ],
        "relacionadas": ["lastre-plomos-buceo", "presion-hidrostatica", "ley-de-dalton-presiones-parciales", "ley-de-henry-solubilidad"],
    },
    {
        "slug": "potencia-aerogenerador-viento",
        "titulo": "Calculadora de potencia de un aerogenerador según el viento",
        "titulo_seo": "Potencia y energía al año de un aerogenerador según el viento y el diámetro del rotor",
        "categoria": "ciencia",
        "descripcion": "Calcula la potencia de un aerogenerador o un molino de viento según la velocidad del viento y el diámetro del rotor, y los kWh al año con el viento medio.",
        "palabras": ["potencia aerogenerador", "potencia del viento formula", "cuanta energia produce un aerogenerador", "aerogenerador domestico kwh al año", "limite de betz", "potencia eolica diametro rotor"],
        "intro": "Pon el diámetro del rotor (el doble de lo que mide una pala), la velocidad del viento y el coeficiente de potencia, la parte de la energía del viento que el aparato aprovecha: entre 0,25 y 0,45 en los aerogeneradores reales. Para la energía anual, pon la velocidad media del viento del sitio y, si la conoces, la potencia nominal del aparato.",
        "campos": [
            {"id": "D", "etiqueta": "Diámetro del rotor", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "vel", "etiqueta": "Velocidad del viento", "valor": 10, "paso": "any", "min": 0, "unidad": "m/s"},
            {"id": "cp", "etiqueta": "Coeficiente de potencia (Cp)", "valor": 0.35, "paso": "any", "min": 0, "max": 0.593},
            {"id": "vm", "etiqueta": "Velocidad media anual del viento en el sitio", "valor": 5, "paso": "any", "min": 0, "unidad": "m/s"},
            {"id": "pn", "etiqueta": "Potencia nominal del aerogenerador (opcional)", "valor": 1500, "paso": "any", "min": 0, "unidad": "W"},
        ],
        "calculo": r"""
if (!(v.D > 0)) return "Pon el diámetro del rotor en metros.";
if (!(v.cp > 0) || v.cp > 0.593) return "El coeficiente de potencia tiene que estar entre 0 y 0,593 (el límite de Betz).";
var rho = 1.225, A = Math.PI * v.D * v.D / 4;
var P = function (u) { var p = 0.5 * rho * A * u * u * u * v.cp; return v.pn > 0 ? Math.min(p, v.pn) : p; };
var r = [];
if (v.vel > 0) r.push(["Potencia con ese viento (W)", P(v.vel), "num"], ["Potencia total del viento que atraviesa el rotor (W)", 0.5 * rho * A * Math.pow(v.vel, 3), "num"]);
if (v.vm > 0) {
  var e = 0, du = 0.05;
  for (var u = 3; u <= 25; u += du) e += P(u) * Math.PI * u / (2 * v.vm * v.vm) * Math.exp(-Math.PI * u * u / (4 * v.vm * v.vm)) * du;
  r.push(["Energía estimada al año (kWh)", e * 8760 / 1000, "num"], ["Potencia media (W)", e, "num"]);
  if (v.pn > 0) r.push(["Factor de capacidad", e / v.pn * 100, "pct"]);
}
r.push(["Área barrida por el rotor (m²)", A, "num"]);
if (r.length == 1) return "Pon la velocidad del viento o la velocidad media anual.";
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La potencia del viento que atraviesa el rotor crece con el área barrida y con el cubo de la velocidad. El aerogenerador solo aprovecha una parte, el coeficiente de potencia Cp, que nunca puede pasar del límite de Betz (16/27 ≈ 0,593):</p>
<code class="formula">P = ½ × ρ × A × v³ × Cp, con A = π × D² ÷ 4 y ρ = 1,225 kg/m³ (aire al nivel del mar a 15 °C)</code>
<p>Para la energía anual, el viento no sopla siempre igual: la calculadora reparte las velocidades con una distribución de Rayleigh a partir de la media, cuenta solo entre 3 y 25 m/s (arranque y parada habituales) y limita la potencia a la nominal si la has puesto.</p>
<h2>Ejemplo</h2>
<p>Un rotor de 3 m de diámetro barre 7,07 m². Con viento de 10 m/s y Cp = 0,35: P = 0,5 × 1,225 × 7,07 × 1.000 × 0,35 = <strong>1.516 W</strong>, que con el tope de 1.500 W de potencia nominal se quedan en 1.500 W. En un sitio con 5 m/s de media produciría unos 2.800 kWh al año.</p>
<h2>Cómo interpretarlo</h2>
<p>Como la potencia va con el cubo de la velocidad, el sitio lo es todo: con el doble de viento hay ocho veces más energía. Los datos de viento medio de un lugar se pueden consultar en el Atlas Eólico del IDAE. Entre tejados y árboles el viento es flojo y turbulento, y un aerogenerador pequeño suele producir mucho menos de lo esperado; también influyen la altura de la torre y las pérdidas del inversor.</p>
""",
        "faq": [
            ("¿Cuánta energía produce un aerogenerador doméstico?", "Depende sobre todo del viento: uno de 3 m de diámetro puede dar unos 2.800 kWh al año con 5 m/s de media, pero menos de la mitad con 3,5 m/s."),
            ("¿Qué es el límite de Betz?", "La máxima fracción de la energía del viento que puede aprovechar un rotor ideal: 16/27, un 59,3 %. Los aerogeneradores reales se quedan entre el 25 y el 45 %."),
            ("¿Por qué importa tanto la velocidad del viento?", "Porque la potencia depende del cubo de la velocidad: con viento de 6 m/s hay 1,7 veces más potencia que con 5 m/s."),
        ],
        "relacionadas": ["fuerza-viento-superficie-toldo", "potencia-salto-agua-hidraulica", "densidad-aire-temperatura-humedad", "potencia-electrica-energia"],
    },
    {
        "slug": "aceleracion-0-100-coche",
        "titulo": "Aceleración de un coche de 0 a 100 km/h",
        "titulo_seo": "Aceleración media, fuerza g y distancia de un coche según su tiempo de 0 a 100 km/h",
        "categoria": "ciencia",
        "descripcion": "Calcula la aceleración media en m/s² y en g de un coche según lo que tarda de 0 a 100 km/h, la distancia que recorre y la potencia media necesaria.",
        "palabras": ["aceleracion 0 a 100", "0-100 km/h aceleracion m/s2", "fuerza g coche", "cuantos g acelera un coche", "aceleracion media coche", "distancia 0 a 100"],
        "intro": "Pon cuántos segundos tarda el coche en llegar a la velocidad final (normalmente 100 km/h). Si pones también la masa, te damos la fuerza y la potencia media que hacen falta.",
        "campos": [
            {"id": "t", "etiqueta": "Tiempo de aceleración", "valor": 7, "paso": "any", "min": 0, "unidad": "s"},
            {"id": "vf", "etiqueta": "Velocidad final", "valor": 100, "paso": "any", "min": 0, "unidad": "km/h", "ayuda": "Para el 0-60 mph de los coches americanos, pon 96,56 km/h."},
            {"id": "m", "etiqueta": "Masa del coche con el conductor (opcional)", "valor": 1500, "paso": "any", "min": 0, "unidad": "kg"},
        ],
        "calculo": r"""
if (!(v.t > 0)) return "Pon el tiempo que tarda en acelerar.";
if (!(v.vf > 0)) return "Pon la velocidad final.";
var vms = v.vf / 3.6, a = vms / v.t;
var r = [["Aceleración media (m/s²)", a, "num"], ["Aceleración media en g", a / 9.80665, "num"], ["Distancia recorrida (m)", vms * v.t / 2, "num"], ["Velocidad final (m/s)", vms, "num"]];
if (v.m > 0) { var pw = 0.5 * v.m * vms * vms / v.t; r.push(["Fuerza media de empuje (N)", v.m * a, "num"]); r.push(["Potencia media en las ruedas (kW)", pw / 1000, "num"]); r.push(["Potencia media en las ruedas (CV)", pw / 735.49875, "num"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Se supone que el coche acelera de forma uniforme, como en un movimiento rectilíneo uniformemente acelerado. Primero se pasa la velocidad a metros por segundo (dividiendo entre 3,6):</p>
<code class="formula">a = v ÷ t · en g = a ÷ 9,80665 · distancia = v × t ÷ 2<br>fuerza = m × a · potencia media = ½ m v² ÷ t</code>
<h2>Ejemplo</h2>
<p>Un coche que hace el 0-100 en 7 s llega a 27,78 m/s, así que acelera de media 27,78 ÷ 7 = <strong>3,97 m/s²</strong>, unos 0,40 g. Recorre 27,78 × 7 ÷ 2 ≈ 97 m. Con 1.500 kg, la fuerza media es de unos 5.950 N y la potencia media que llega a las ruedas, unos 83 kW (112 CV).</p>
<h2>Cómo interpretarlo</h2>
<p>Es una media: en la realidad el coche acelera más al principio y menos al final, porque crecen el rozamiento del aire y las marchas largas. La potencia calculada es la mínima que tiene que llegar a las ruedas como media; el motor anunciado tiene que ser bastante mayor, porque hay pérdidas en la transmisión, el aire y los neumáticos, y porque no da toda su potencia a cualquier régimen. Un coche de calle normal acelera entre 0,25 y 0,4 g; un deportivo muy rápido pasa de 1 g.</p>
""",
        "faq": [
            ("¿Cuántos g acelera un coche que hace el 0-100 en 3 segundos?", "Unos 0,94 g: 27,78 m/s ÷ 3 s = 9,26 m/s², casi la aceleración de la gravedad."),
            ("¿Qué distancia recorre un coche de 0 a 100 km/h?", "Con aceleración uniforme, la velocidad media es la mitad de la final: en 10 s recorre unos 139 m y en 5 s unos 69 m."),
            ("¿Por qué la potencia calculada es menor que la del motor?", "Porque es la media que llega a las ruedas solo para ganar velocidad. Se pierde energía en la caja de cambios, en los neumáticos y contra el aire, y el motor no da su potencia máxima durante todo el arranque."),
        ],
        "relacionadas": ["mrua-aceleracion", "segunda-ley-newton", "energia-cinetica-potencial", "par-motor-nm-kgm"],
    },
{
        "slug": "impulso-cantidad-movimiento",
        "titulo": "Calculadora de impulso mecánico y cantidad de movimiento",
        "titulo_seo": "Impulso mecánico: I = F · Δt = m · Δv, con la fuerza media de un choque",
        "categoria": "ciencia",
        "descripcion": "Calcula el impulso mecánico, el cambio de la cantidad de movimiento y la fuerza media de un golpe o un frenazo a partir de la masa, las velocidades y el tiempo.",
        "palabras": ["impulso mecanico", "calculadora impulso", "teorema del impulso", "cantidad de movimiento", "fuerza media choque", "impulso fuerza por tiempo"],
        "intro": "Pon la masa del objeto, su velocidad antes y después (con signo: negativa si cambia de sentido) y cuánto dura el contacto. Verás el impulso y la fuerza media que actúa.",
        "campos": [
            {"id": "m", "etiqueta": "Masa", "valor": 0.45, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "v1", "etiqueta": "Velocidad inicial", "valor": 0, "paso": "any", "unidad": "m/s"},
            {"id": "v2", "etiqueta": "Velocidad final", "valor": 25, "paso": "any", "unidad": "m/s"},
            {"id": "t", "etiqueta": "Duración del contacto", "valor": 8, "paso": "any", "min": 0, "unidad": "ms"},
        ],
        "calculo": r"""
var m = +v.m, v1 = +v.v1, v2 = +v.v2, t = +v.t / 1000;
if (!(m > 0)) return "Pon la masa del objeto en kilos.";
if (!isFinite(v1) || !isFinite(v2)) return "Pon las dos velocidades en m/s.";
var I = m * (v2 - v1);
var res = [["Impulso (N·s)", I, "num"], ["Cantidad de movimiento inicial (kg·m/s)", m * v1, "num"], ["Cantidad de movimiento final (kg·m/s)", m * v2, "num"]];
if (t > 0) { res.push(["Fuerza media (N)", I / t, "num"]); res.push(["Fuerza media en kilos-fuerza", I / t / 9.80665, "num"]); res.push(["Aceleración media (m/s²)", (v2 - v1) / t, "num"]); }
return res;
""",
        "explicacion": """
<h2>Qué es el impulso</h2>
<p>El impulso es el efecto de una fuerza que actúa durante un tiempo. El teorema del impulso dice que es igual al cambio de la cantidad de movimiento (masa por velocidad) del objeto:</p>
<code class="formula">I = F · Δt = m · v<sub>final</sub> − m · v<sub>inicial</sub><br>fuerza media = I ÷ Δt</code>
<p>Las velocidades llevan signo: si una pelota rebota, la velocidad final es negativa y el cambio de velocidad es la suma de las dos.</p>
<h2>Ejemplo</h2>
<p>Un balón de fútbol de 0,45 kg, parado, sale a 25 m/s tras un contacto con el pie de 8 milésimas de segundo. El impulso es 0,45 × 25 = <strong>11,25 N·s</strong>, y la fuerza media, 11,25 ÷ 0,008 ≈ 1.406 N, como el peso de unos 143 kg.</p>
<h2>Cómo interpretarlo</h2>
<p>Para un mismo cambio de velocidad, cuanto más dura el contacto, menor es la fuerza. Por eso los airbags, los cascos, las colchonetas o doblar las rodillas al caer protegen: alargan el tiempo del frenazo y reducen la fuerza media. La fuerza máxima de un golpe real es mayor que la media.</p>
""",
        "faq": [
            ("¿En qué unidades se mide el impulso?", "En newtons por segundo (N·s), que es lo mismo que kg·m/s, la unidad de la cantidad de movimiento."),
            ("¿Qué pasa si el objeto rebota?", "Pon la velocidad final con signo negativo. Por ejemplo, una pelota que llega a 10 m/s y sale a −8 m/s cambia su velocidad en 18 m/s."),
            ("¿Por qué la fuerza media es tan grande?", "Porque los golpes duran muy poco, milésimas de segundo. Dividir el impulso entre un tiempo tan corto da fuerzas de cientos o miles de newtons."),
        ],
        "relacionadas": ["choque-conservacion-momento", "segunda-ley-newton", "energia-impacto-caida-objeto", "mrua-aceleracion"],
    },
    {
        "slug": "espejos-esfericos-imagen",
        "titulo": "Calculadora de espejos cóncavos y convexos",
        "titulo_seo": "Espejos esféricos: posición, tamaño y tipo de la imagen en un espejo cóncavo o convexo",
        "categoria": "ciencia",
        "descripcion": "Calcula dónde se forma la imagen en un espejo cóncavo o convexo, su tamaño y si es real o virtual, derecha o invertida, con la ecuación de los espejos.",
        "palabras": ["espejos esfericos", "espejo concavo imagen", "espejo convexo calculadora", "ecuacion de los espejos", "aumento espejo", "distancia focal espejo radio"],
        "intro": "Pon el tipo de espejo, su radio de curvatura (o el doble de la distancia focal), la distancia del objeto al espejo y su altura. Las distancias se miden desde el espejo.",
        "campos": [
            {"id": "t", "etiqueta": "Tipo de espejo", "tipo": "opciones", "valor": "cc", "opciones": [("cc", "Cóncavo (como el interior de una cuchara)"), ("cx", "Convexo (como un retrovisor o un espejo de garaje)")]},
            {"id": "r", "etiqueta": "Radio de curvatura", "valor": 40, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "d", "etiqueta": "Distancia del objeto al espejo", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h", "etiqueta": "Altura del objeto", "valor": 5, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
var R = +v.r, d = +v.d, h = +v.h;
if (!(R > 0)) return "Pon el radio de curvatura del espejo.";
if (!(d > 0)) return "Pon la distancia del objeto al espejo.";
var f = v.t === "cc" ? R / 2 : -R / 2;
if (Math.abs(d - f) < 1e-9) return [["Imagen", "El objeto está en el foco: los rayos salen paralelos y no se forma imagen.", "texto"], ["Distancia focal (cm)", f, "num"]];
var di = 1 / (1 / f - 1 / d), A = -di / d;
var tipo = (di > 0 ? "Real (delante del espejo, se puede proyectar)" : "Virtual (detrás del espejo)") + ", " + (A > 0 ? "derecha" : "invertida") + " y " + (Math.abs(A) > 1 ? "más grande" : (Math.abs(A) < 1 ? "más pequeña" : "del mismo tamaño"));
var res = [["Distancia de la imagen al espejo (cm)", Math.abs(di), "num"], ["Tipo de imagen", tipo, "texto"], ["Aumento", A, "num"], ["Distancia focal (cm)", f, "num"]];
if (h > 0) res.push(["Altura de la imagen (cm)", Math.abs(A * h), "num"]);
return res;
""",
        "explicacion": """
<h2>La ecuación de los espejos</h2>
<p>En un espejo esférico, la distancia focal es la mitad del radio de curvatura. La posición de la imagen y su aumento salen de:</p>
<code class="formula">f = R ÷ 2 (positiva en el cóncavo, negativa en el convexo)<br>1/f = 1/d<sub>objeto</sub> + 1/d<sub>imagen</sub><br>aumento = −d<sub>imagen</sub> ÷ d<sub>objeto</sub> · altura de la imagen = aumento × altura del objeto</code>
<p>Se usa el criterio de signos habitual: una distancia de imagen positiva es una imagen real, delante del espejo; una negativa, una imagen virtual, detrás. Un aumento negativo significa imagen invertida.</p>
<h2>Ejemplo</h2>
<p>Un espejo cóncavo de 40 cm de radio tiene el foco a 20 cm. Un objeto de 5 cm a 30 cm del espejo da una imagen a 1 ÷ (1/20 − 1/30) = <strong>60 cm</strong>, real, invertida y del doble de tamaño (aumento −2): 10 cm de alto.</p>
<h2>Cómo interpretarlo</h2>
<p>En un espejo cóncavo, si el objeto está más lejos que el foco la imagen es real e invertida; si está más cerca, virtual, derecha y aumentada, como en un espejo de maquillaje. Un espejo convexo siempre da imágenes virtuales, derechas y más pequeñas, y por eso amplía el campo de visión en retrovisores y cruces.</p>
""",
        "faq": [
            ("¿Qué relación hay entre el radio y la distancia focal?", "En un espejo esférico, la distancia focal es la mitad del radio de curvatura: f = R ÷ 2."),
            ("¿Por qué los retrovisores dicen que los objetos están más cerca de lo que parecen?", "Porque son convexos: la imagen es más pequeña que el objeto, y el cerebro la interpreta como más lejana."),
            ("¿Qué pasa si el objeto está en el foco de un espejo cóncavo?", "Los rayos reflejados salen paralelos y no se forma imagen. Así funcionan los faros y las linternas, con la bombilla en el foco."),
        ],
        "relacionadas": ["lentes-distancia-focal", "ley-de-snell", "poder-resolucion-telescopio"],
    },
    {
        "slug": "angulo-limite-reflexion-total",
        "titulo": "Calculadora del ángulo límite y la reflexión total interna",
        "titulo_seo": "Ángulo límite o crítico de la reflexión total interna entre dos medios",
        "categoria": "ciencia",
        "descripcion": "Calcula el ángulo límite de la reflexión total interna entre dos medios con sus índices de refracción, y si un rayo dado se refleja o sale.",
        "palabras": ["angulo limite", "angulo critico reflexion total", "reflexion total interna", "angulo limite agua aire", "fibra optica angulo critico", "indice de refraccion angulo limite"],
        "intro": "Elige los dos medios o escribe sus índices de refracción. El rayo va del medio 1 (más denso) al medio 2. Si quieres, pon el ángulo con el que llega el rayo, medido desde la normal.",
        "campos": [
            {"id": "n1", "etiqueta": "Índice de refracción del medio donde está el rayo", "valor": 1.333, "paso": "any", "min": 1},
            {"id": "n2", "etiqueta": "Índice de refracción del medio al que sale", "valor": 1.0003, "paso": "any", "min": 1},
            {"id": "a", "etiqueta": "Ángulo de incidencia (opcional)", "valor": 55, "paso": "any", "min": 0, "max": 90, "unidad": "°"},
        ],
        "calculo": r"""
var n1 = +v.n1, n2 = +v.n2, a = +v.a;
if (!(n1 >= 1 && n2 >= 1)) return "Los índices de refracción tienen que ser 1 o más.";
if (!(n1 > n2)) return "No hay reflexión total: solo ocurre cuando la luz va de un medio con más índice a uno con menos (por ejemplo, del agua al aire).";
var L = Math.asin(n2 / n1) * 180 / Math.PI;
var res = [["Ángulo límite (°)", L, "num"]];
if (a >= 0 && a <= 90) {
  if (a > L) res.push(["Con ese ángulo", "Reflexión total: el rayo no sale y se refleja entero.", "texto"]);
  else { var r = Math.asin(n1 / n2 * Math.sin(a * Math.PI / 180)) * 180 / Math.PI; res.push(["Con ese ángulo", "El rayo sale al otro medio (y una parte se refleja).", "texto"]); res.push(["Ángulo de refracción (°)", r, "num"]); }
}
res.push(["Cono de luz que puede salir (ángulo total, °)", 2 * L, "num"]);
return res;
""",
        "explicacion": """
<h2>Qué es el ángulo límite</h2>
<p>Cuando la luz pasa de un medio con más índice de refracción a otro con menos, se desvía alejándose de la normal. Si el ángulo de llegada supera un valor, el ángulo límite, la luz ya no puede salir y se refleja entera. Sale de la ley de Snell con un ángulo de refracción de 90°:</p>
<code class="formula">sen L = n<sub>2</sub> ÷ n<sub>1</sub> (con n<sub>1</sub> &gt; n<sub>2</sub>)</code>
<p>Índices de algunos medios: aire, 1,0003; agua, 1,333; hielo, 1,31; vidrio común, unos 1,5; núcleo de una fibra óptica, unos 1,46-1,48; diamante, 2,42.</p>
<h2>Ejemplo</h2>
<p>Del agua al aire, sen L = 1,0003 ÷ 1,333 = 0,7504, así que el ángulo límite es de unos <strong>48,6°</strong>. Un rayo que llega a 55° se refleja entero: por eso, buceando, la superficie del agua se ve como un espejo fuera de un cono de unos 97°, la «ventana de Snell».</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto mayor es la diferencia entre los índices, menor es el ángulo límite y más fácil es la reflexión total. Así funcionan la fibra óptica, que guía la luz rebotando dentro del núcleo, los prismas de los prismáticos y el brillo del diamante, con un ángulo límite de solo unos 24°.</p>
""",
        "faq": [
            ("¿Por qué no hay reflexión total del aire al agua?", "Porque al entrar en un medio con más índice la luz se acerca a la normal y siempre puede pasar. La reflexión total solo ocurre al salir hacia un medio con menos índice."),
            ("¿Cuál es el ángulo límite del vidrio?", "Del vidrio común (n ≈ 1,5) al aire, unos 41,8°."),
            ("¿Qué es la ventana de Snell?", "El círculo por el que, desde debajo del agua, se ve el exterior. Fuera de él, la superficie refleja el fondo como un espejo."),
        ],
        "relacionadas": ["ley-de-snell", "lentes-distancia-focal", "balance-perdidas-fibra-optica"],
    },
    {
        "slug": "campo-magnetico-hilo-recto",
        "titulo": "Campo magnético de un cable recto con corriente",
        "titulo_seo": "Campo magnético de un hilo recto: B = μ₀ · I ÷ (2π · r)",
        "categoria": "ciencia",
        "descripcion": "Calcula el campo magnético que crea un cable recto y largo por el que pasa corriente a una distancia dada, en teslas, microteslas y gauss.",
        "palabras": ["campo magnetico hilo recto", "campo magnetico cable", "ley de biot savart hilo", "ley de ampere cable", "microteslas cable electrico", "campo magnetico corriente distancia"],
        "intro": "Pon la intensidad de la corriente y la distancia al cable. La fórmula vale para un cable recto y largo comparado con la distancia; en un cable de casa con fase y neutro juntos, los campos se anulan casi del todo.",
        "campos": [
            {"id": "i", "etiqueta": "Intensidad de corriente", "valor": 10, "paso": "any", "min": 0, "unidad": "A"},
            {"id": "r", "etiqueta": "Distancia al cable", "valor": 5, "paso": "any", "min": 0, "unidad": "cm"},
        ],
        "calculo": r"""
var I = +v.i, r = +v.r / 100;
if (!(I > 0)) return "Pon la intensidad de la corriente en amperios.";
if (!(r > 0)) return "Pon la distancia al cable.";
var mu0 = 1.25663706212e-6, B = mu0 * I / (2 * Math.PI * r);
return [["Campo magnético (µT)", B * 1e6, "num"], ["Campo magnético (T)", B, "num"], ["Campo magnético (gauss)", B * 1e4, "num"], ["Frente al campo magnético terrestre (unos 45 µT)", B * 1e6 / 45 * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un cable recto y largo por el que pasa una corriente crea un campo magnético en círculos a su alrededor. Su intensidad, por la ley de Ampère, disminuye con la distancia:</p>
<code class="formula">B = μ<sub>0</sub> · I ÷ (2π · r)<br>μ<sub>0</sub> ≈ 4π · 10⁻⁷ T·m/A (permeabilidad del vacío)</code>
<p>El sentido del campo sigue la regla de la mano derecha: con el pulgar en el sentido de la corriente, los dedos indican hacia dónde gira el campo. 1 tesla son 10.000 gauss y un millón de microteslas.</p>
<h2>Ejemplo</h2>
<p>Un cable con 10 A crea a 5 cm un campo de 4π·10⁻⁷ × 10 ÷ (2π × 0,05) = 4·10⁻⁵ T, es decir, <strong>40 µT</strong>, parecido al campo magnético de la Tierra en España (unos 45 µT).</p>
<h2>Cómo interpretarlo</h2>
<p>Al duplicar la distancia, el campo se reduce a la mitad. En los cables de casa la ida y la vuelta de la corriente van juntas y sus campos casi se anulan, así que el campo real es mucho menor que el de un solo hilo. Con corriente alterna, el campo cambia de sentido 50 veces por segundo.</p>
""",
        "faq": [
            ("¿Qué es una microtesla?", "La millonésima parte de un tesla. El campo de la Tierra mide entre 25 y 65 µT según el lugar, y un imán de nevera, unos 5.000 µT."),
            ("¿Vale para una línea de alta tensión?", "Como aproximación, sí, sumando los campos de cada conductor. Las líneas trifásicas tienen varias fases cuyos campos se compensan en parte."),
            ("¿Qué pasa con dos cables con corrientes opuestas?", "Sus campos se restan. Lejos de los dos, el campo total es mucho menor que el de uno solo."),
        ],
        "relacionadas": ["campo-magnetico-solenoide", "fuerza-lorentz-carga", "fem-inducida-faraday", "ley-de-ohm"],
    },
{
        "slug": "condensadores-serie-paralelo",
        "titulo": "Condensadores en serie y en paralelo: capacidad equivalente",
        "titulo_seo": "Capacidad equivalente de condensadores en serie y en paralelo",
        "categoria": "ciencia",
        "descripcion": "Calcula la capacidad equivalente de varios condensadores conectados en serie o en paralelo, y la carga y la energía que almacenan con una tensión dada.",
        "palabras": ["condensadores en serie", "condensadores en paralelo", "capacidad equivalente", "asociacion de condensadores", "calculadora condensadores", "microfaradios serie paralelo"],
        "intro": "Escribe las capacidades separadas por punto y coma, todas en la misma unidad, y elige cómo están conectadas. Si pones la tensión, verás también la carga y la energía del conjunto.",
        "campos": [
            {"id": "c", "etiqueta": "Capacidades de los condensadores", "tipo": "texto", "valor": "10; 22; 47", "ejemplo": "Por ejemplo: 10; 22; 47"},
            {"id": "u", "etiqueta": "Unidad", "tipo": "opciones", "valor": "uF", "opciones": [("pF", "picofaradios (pF)"), ("nF", "nanofaradios (nF)"), ("uF", "microfaradios (µF)"), ("mF", "milifaradios (mF)"), ("F", "faradios (F)")]},
            {"id": "t", "etiqueta": "Conexión", "tipo": "opciones", "valor": "s", "opciones": [("s", "En serie"), ("p", "En paralelo")]},
            {"id": "v", "etiqueta": "Tensión aplicada al conjunto (opcional)", "valor": 12, "paso": "any", "min": 0, "unidad": "V"},
        ],
        "calculo": r"""
var partes = String(v.c || "").split(/[;\s]+/).map(function (x) { return x.replace(/,$/, "").replace(",", "."); }).filter(function (x) { return x !== ""; });
if (partes.length < 1) return "Escribe al menos una capacidad.";
var cs = partes.map(Number);
for (var i = 0; i < cs.length; i++) if (!(cs[i] > 0)) return "Cada capacidad tiene que ser un número mayor que cero, separado por punto y coma.";
var k = {pF: 1e-12, nF: 1e-9, uF: 1e-6, mF: 1e-3, F: 1}[v.u], eq;
if (v.t === "s") { var inv = 0; cs.forEach(function (x) { inv += 1 / x; }); eq = 1 / inv; }
else { eq = 0; cs.forEach(function (x) { eq += x; }); }
var nombre = {pF: "pF", nF: "nF", uF: "µF", mF: "mF", F: "F"}[v.u];
var res = [["Capacidad equivalente (" + nombre + ")", eq, "num"], ["Número de condensadores", cs.length, "int"]];
var U = +v.v;
if (U > 0) { var C = eq * k, Q = C * U; res.push(["Carga almacenada (µC)", Q * 1e6, "num"]); res.push(["Energía almacenada (mJ)", 0.5 * C * U * U * 1000, "num"]);
  if (v.t === "s") res.push(["Tensión en cada condensador (V)", cs.map(function (x) { return (Q / (x * k)).toFixed(2).replace(".", ","); }).join("; "), "texto"]); }
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los condensadores se asocian al revés que las resistencias. En paralelo, las capacidades se suman; en serie, se suman sus inversas:</p>
<code class="formula">paralelo: C = C<sub>1</sub> + C<sub>2</sub> + C<sub>3</sub> + …<br>serie: 1/C = 1/C<sub>1</sub> + 1/C<sub>2</sub> + 1/C<sub>3</sub> + …<br>carga Q = C · V · energía E = ½ · C · V²</code>
<h2>Ejemplo</h2>
<p>Tres condensadores de 10, 22 y 47 µF en serie dan 1 ÷ (1/10 + 1/22 + 1/47) = <strong>6,0 µF</strong>, menos que el más pequeño. En paralelo darían 79 µF. A 12 V, el conjunto en serie guarda unos 72 µC y 0,43 mJ.</p>
<h2>Cómo interpretarlo</h2>
<p>En serie, todos los condensadores tienen la misma carga y la tensión se reparte al revés que su capacidad: el más pequeño soporta más voltios, así que comprueba que ninguno supera su tensión máxima. En paralelo, todos tienen la misma tensión y el conjunto aguanta como mucho la tensión del condensador más débil.</p>
""",
        "faq": [
            ("¿Por qué en serie la capacidad baja?", "Porque es como separar más las placas: la carga de cada placa tiene que atravesar todos los condensadores y el conjunto guarda menos carga por voltio."),
            ("¿Para qué se ponen condensadores en serie?", "Sobre todo para aguantar más tensión de la que soporta uno solo, a cambio de perder capacidad."),
            ("¿Se pueden mezclar unidades?", "No en el mismo cálculo: pasa todas las capacidades a la misma unidad. 1 µF = 1.000 nF = 1.000.000 pF."),
        ],
        "relacionadas": ["energia-almacenada-condensador", "carga-condensador-rc", "resistencias-serie-paralelo", "circuito-lc-resonancia"],
    },
    {
        "slug": "energia-almacenada-condensador",
        "titulo": "Energía y carga almacenadas en un condensador",
        "titulo_seo": "Energía de un condensador: E = ½ · C · V² y carga Q = C · V",
        "categoria": "ciencia",
        "descripcion": "Calcula la carga y la energía que guarda un condensador a partir de su capacidad y la tensión, en julios, milijulios y vatios hora.",
        "palabras": ["energia condensador", "energia almacenada condensador", "carga condensador formula", "julios condensador", "supercondensador energia", "1/2 c v2"],
        "intro": "Pon la capacidad del condensador y la tensión a la que está cargado. Sirve también para supercondensadores, con capacidades de varios faradios.",
        "campos": [
            {"id": "c", "etiqueta": "Capacidad", "valor": 470, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la capacidad", "tipo": "opciones", "valor": "uF", "opciones": [("nF", "nanofaradios (nF)"), ("uF", "microfaradios (µF)"), ("mF", "milifaradios (mF)"), ("F", "faradios (F)")]},
            {"id": "v", "etiqueta": "Tensión", "valor": 25, "paso": "any", "min": 0, "unidad": "V"},
        ],
        "calculo": r"""
var k = {nF: 1e-9, uF: 1e-6, mF: 1e-3, F: 1}[v.u], C = +v.c * k, U = +v.v;
if (!(C > 0)) return "Pon la capacidad del condensador.";
if (!(U > 0)) return "Pon la tensión en voltios.";
var Q = C * U, E = 0.5 * C * U * U;
return [["Energía (J)", E, "num"], ["Energía (mJ)", E * 1000, "num"], ["Energía (Wh)", E / 3600, "num"], ["Carga (C)", Q, "num"], ["Carga (mAh)", Q / 3.6, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un condensador cargado a una tensión V guarda una carga proporcional a su capacidad, y la energía crece con el cuadrado de la tensión:</p>
<code class="formula">Q = C · V<br>E = ½ · C · V² = ½ · Q · V</code>
<p>1 julio es 1 vatio durante 1 segundo; 1 Wh son 3.600 J. 1 mAh son 3,6 culombios.</p>
<h2>Ejemplo</h2>
<p>Un condensador de 470 µF cargado a 25 V guarda 470·10⁻⁶ × 25 = 0,01175 C y una energía de ½ × 470·10⁻⁶ × 25² ≈ <strong>0,147 J</strong>. Un supercondensador de 100 F a 2,7 V guarda 364,5 J, unos 0,1 Wh.</p>
<h2>Cómo interpretarlo</h2>
<p>Al duplicar la tensión, la energía se multiplica por cuatro: por eso los condensadores de alta tensión, como los de los flashes o las fuentes de alimentación, pueden dar descargas peligrosas aunque estén desenchufados. Comparados con una batería, los condensadores guardan poca energía, pero la pueden soltar en muy poco tiempo.</p>
""",
        "faq": [
            ("¿Por qué la energía es la mitad de Q · V?", "Porque la tensión del condensador crece desde 0 hasta V mientras se carga: la carga entra, de media, a la mitad de la tensión final."),
            ("¿Cuánta energía guarda un supercondensador?", "Mucho más que uno normal, pero menos que una batería: un supercondensador de 3.000 F a 2,7 V guarda unos 3 Wh."),
            ("¿Es peligroso un condensador cargado?", "Los de alta tensión, sí, incluso tiempo después de desconectar el aparato. Hay que descargarlos con una resistencia adecuada antes de tocarlos."),
        ],
        "relacionadas": ["condensadores-serie-paralelo", "carga-condensador-rc", "potencia-electrica-energia", "julios-a-calorias-kwh"],
    },
    {
        "slug": "centro-masas-particulas",
        "titulo": "Calculadora del centro de masas de varias masas",
        "titulo_seo": "Centro de masas de varias masas puntuales en el plano (x, y)",
        "categoria": "ciencia",
        "descripcion": "Calcula el centro de masas o centro de gravedad de varias masas puntuales en el plano a partir de la masa y las coordenadas x e y de cada una.",
        "palabras": ["centro de masas", "calculadora centro de masas", "centro de gravedad masas", "centro de masas formula", "centro de masas coordenadas", "centro de masas sistema de particulas"],
        "intro": "Escribe cada masa con sus coordenadas como «masa, x, y» y separa las masas con punto y coma. Usa la misma unidad para todas las masas y para todas las distancias.",
        "campos": [
            {"id": "p", "etiqueta": "Masas y coordenadas (masa, x, y)", "tipo": "texto", "valor": "2, 0, 0; 3, 4, 0; 5, 2, 3", "ejemplo": "Por ejemplo: 2, 0, 0; 3, 4, 0; 5, 2, 3"},
        ],
        "calculo": r"""
var grupos = String(v.p || "").split(";").map(function (x) { return x.trim(); }).filter(function (x) { return x !== ""; });
if (grupos.length < 1) return "Escribe al menos una masa con sus coordenadas.";
var M = 0, sx = 0, sy = 0;
for (var i = 0; i < grupos.length; i++) {
  var n = grupos[i].split(",").map(function (x) { return Number(x.trim()); });
  if (n.length === 2) n.push(0);
  if (n.length !== 3 || n.some(function (x) { return !isFinite(x); })) return "Escribe cada masa como «masa, x, y», con los decimales con punto (por ejemplo 2.5, 1, 0).";
  if (!(n[0] > 0)) return "Las masas tienen que ser mayores que cero.";
  M += n[0]; sx += n[0] * n[1]; sy += n[0] * n[2];
}
return [["Coordenada x del centro de masas", sx / M, "num"], ["Coordenada y del centro de masas", sy / M, "num"], ["Masa total", M, "num"], ["Número de masas", grupos.length, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El centro de masas es la media de las posiciones ponderada por la masa: las masas grandes tiran más del resultado hacia ellas.</p>
<code class="formula">x<sub>cm</sub> = Σ(m<sub>i</sub> · x<sub>i</sub>) ÷ Σm<sub>i</sub><br>y<sub>cm</sub> = Σ(m<sub>i</sub> · y<sub>i</sub>) ÷ Σm<sub>i</sub></code>
<p>Los decimales de las coordenadas se escriben con punto, porque la coma separa la masa de cada coordenada.</p>
<h2>Ejemplo</h2>
<p>Con 2 kg en (0, 0), 3 kg en (4, 0) y 5 kg en (2, 3), la masa total es 10 kg y el centro de masas está en x = (0 + 12 + 10) ÷ 10 = <strong>2,2</strong> e y = (0 + 0 + 15) ÷ 10 = <strong>1,5</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Si el objeto se apoya en un solo punto justo debajo del centro de masas, queda en equilibrio. En un campo de gravedad uniforme, como cerca del suelo, el centro de masas coincide con el centro de gravedad. Para una sola recta, pon y = 0 en todas las masas.</p>
""",
        "faq": [
            ("¿Es lo mismo centro de masas que centro de gravedad?", "Casi siempre: coinciden cuando la gravedad es igual en todo el objeto, que es lo normal en objetos de tamaño cotidiano."),
            ("¿Puede quedar fuera del objeto?", "Sí. En un anillo o una herradura, el centro de masas está en el hueco, donde no hay material."),
            ("¿Y en tres dimensiones?", "Se calcula igual con una tercera coordenada z: z = Σ(m · z) ÷ Σm."),
        ],
        "relacionadas": ["momento-de-fuerza", "momento-inercia-figuras", "baricentro-triangulo"],
    },
    {
        "slug": "velocidad-agua-tuberia-caudal",
        "titulo": "Velocidad del agua en una tubería según el caudal",
        "titulo_seo": "Velocidad del agua en una tubería según el caudal y el diámetro (ecuación de continuidad)",
        "categoria": "ciencia",
        "descripcion": "Calcula la velocidad del agua en una tubería a partir del caudal y el diámetro interior, o el diámetro necesario para no pasar de una velocidad.",
        "palabras": ["velocidad agua tuberia", "velocidad del agua segun caudal", "ecuacion de continuidad", "caudal diametro velocidad", "diametro tuberia caudal", "velocidad fluido tubo"],
        "intro": "Pon el caudal y el diámetro interior de la tubería (no el exterior, que es el que suele dar la medida comercial). También verás el diámetro mínimo para una velocidad máxima.",
        "campos": [
            {"id": "q", "etiqueta": "Caudal", "valor": 30, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad del caudal", "tipo": "opciones", "valor": "lmin", "opciones": [("lmin", "litros por minuto"), ("ls", "litros por segundo"), ("m3h", "m³ por hora")]},
            {"id": "d", "etiqueta": "Diámetro interior", "valor": 20, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "vm", "etiqueta": "Velocidad máxima deseada", "valor": 2, "paso": "any", "min": 0, "unidad": "m/s"},
        ],
        "calculo": r"""
var Q = +v.q * {lmin: 1 / 60000, ls: 1 / 1000, m3h: 1 / 3600}[v.u], d = +v.d / 1000, vm = +v.vm;
if (!(Q > 0)) return "Pon el caudal.";
if (!(d > 0)) return "Pon el diámetro interior de la tubería en milímetros.";
var A = Math.PI * d * d / 4, vel = Q / A;
var res = [["Velocidad del agua (m/s)", vel, "num"], ["Sección interior (cm²)", A * 1e4, "num"], ["Caudal (L/s)", Q * 1000, "num"]];
if (vm > 0) res.push(["Diámetro interior mínimo para " + String(vm).replace(".", ",") + " m/s (mm)", Math.sqrt(4 * Q / (Math.PI * vm)) * 1000, "num"]);
return res;
""",
        "explicacion": """
<h2>La ecuación de continuidad</h2>
<p>En una tubería llena, el agua que entra por un extremo tiene que salir por el otro. El caudal es la sección por la velocidad, así que:</p>
<code class="formula">v = Q ÷ A, con A = π · d² ÷ 4<br>diámetro mínimo = √(4 · Q ÷ (π · v<sub>máx</sub>))</code>
<p>El caudal va en m³/s y el diámetro en metros: 1 L/s son 0,001 m³/s y 1 m³/h son 1/3.600 m³/s.</p>
<h2>Ejemplo</h2>
<p>30 litros por minuto (0,5 L/s) por una tubería de 20 mm de diámetro interior, con una sección de 3,14 cm², van a 0,0005 ÷ 0,000314 = <strong>1,59 m/s</strong>. Para no pasar de 1 m/s haría falta un diámetro interior de unos 25 mm.</p>
<h2>Cómo interpretarlo</h2>
<p>En instalaciones de agua de una vivienda se suelen buscar velocidades de entre 0,5 y 2 m/s: con más velocidad aumentan las pérdidas de presión, el ruido y los golpes de ariete; con muy poca, se acumulan sedimentos. Al estrechar la tubería a la mitad de diámetro, la velocidad se multiplica por cuatro.</p>
""",
        "faq": [
            ("¿Qué diámetro uso, el interior o el exterior?", "El interior. Las tuberías de plástico se venden por el diámetro exterior y la pared puede ocupar varios milímetros: un tubo de 25 mm puede tener unos 20 mm por dentro."),
            ("¿A qué velocidad debe ir el agua en una tubería?", "En fontanería doméstica, normalmente entre 0,5 y 2 m/s. En riego y en tuberías largas se suele buscar menos de 1,5 m/s para limitar las pérdidas."),
            ("¿Vale para otros líquidos o para aire?", "Sí, para cualquier fluido que llene la tubería y no se comprima mucho. En gases a alta velocidad hay que tener en cuenta la compresión."),
        ],
        "relacionadas": ["ley-de-poiseuille-caudal", "ecuacion-bernoulli", "diametro-tuberia-riego", "numero-reynolds-flujo"],
    },
    {
        "slug": "aumento-lupa-microscopio",
        "titulo": "Aumentos de una lupa, un microscopio o un telescopio",
        "titulo_seo": "Cuántos aumentos tiene una lupa, un microscopio o un telescopio",
        "categoria": "ciencia",
        "descripcion": "Calcula los aumentos de una lupa según su distancia focal o dioptrías, de un microscopio con el objetivo y el ocular, o de un telescopio con sus focales.",
        "palabras": ["aumentos lupa", "aumento microscopio", "aumentos telescopio", "dioptrias lupa aumentos", "calcular aumentos ocular", "aumento total microscopio"],
        "intro": "Elige el instrumento. Para una lupa, pon su distancia focal; para un microscopio, los aumentos del objetivo y del ocular (vienen grabados, como 40x y 10x); para un telescopio, la focal del tubo y la del ocular.",
        "campos": [
            {"id": "t", "etiqueta": "Instrumento", "tipo": "opciones", "valor": "lupa", "opciones": [("lupa", "Lupa"), ("mic", "Microscopio"), ("tel", "Telescopio")]},
            {"id": "a", "etiqueta": "Distancia focal de la lupa (mm)", "valor": 50, "paso": "any", "min": 0, "segun": {"t": {"lupa": "Distancia focal de la lupa (mm)", "mic": "Aumentos del objetivo", "tel": "Distancia focal del telescopio (mm)"}}},
            {"id": "b", "etiqueta": "Aumentos del ocular", "valor": 10, "paso": "any", "min": 0, "segun": {"t": {"lupa": None, "mic": "Aumentos del ocular", "tel": "Distancia focal del ocular (mm)"}}},
            {"id": "ap", "etiqueta": "Apertura (diámetro) del telescopio (mm)", "valor": 114, "paso": "any", "min": 0, "segun": {"t": {"lupa": None, "mic": None, "tel": "Apertura (diámetro) del telescopio (mm)"}}},
        ],
        "calculo": r"""
var a = +v.a, b = +v.b, ap = +v.ap;
if (!(a > 0)) return v.t === "lupa" ? "Pon la distancia focal de la lupa." : (v.t === "mic" ? "Pon los aumentos del objetivo." : "Pon la distancia focal del telescopio.");
if (v.t === "lupa") return [["Aumentos (ojo relajado)", 250 / a, "num"], ["Aumentos máximos (imagen a 25 cm)", 250 / a + 1, "num"], ["Dioptrías de la lente", 1000 / a, "num"]];
if (!(b > 0)) return v.t === "mic" ? "Pon los aumentos del ocular." : "Pon la distancia focal del ocular.";
if (v.t === "mic") return [["Aumento total", a * b, "num"], ["Tamaño aparente de 1 µm", a * b / 1000, "num"]];
var A = a / b, res = [["Aumentos", A, "num"]];
if (ap > 0) { res.push(["Aumento máximo útil (unas 2 veces la apertura en mm)", 2 * ap, "num"]); res.push(["Pupila de salida (mm)", ap / A, "num"]); res.push(["Relación focal f/", a / ap, "num"]);
  if (A > 2 * ap) res.push(["Aviso", "Pasas del aumento máximo útil: la imagen será más grande pero borrosa y oscura.", "texto"]); }
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Una lupa se compara con lo que se ve a simple vista a 25 cm, la distancia mínima de visión cómoda. En el microscopio se multiplican los aumentos de sus dos lentes, y en el telescopio se dividen las distancias focales:</p>
<code class="formula">lupa: aumentos = 250 ÷ f (mm), o 250 ÷ f + 1 con la imagen a 25 cm · dioptrías = 1.000 ÷ f (mm)<br>microscopio: aumento total = objetivo × ocular<br>telescopio: aumentos = focal del telescopio ÷ focal del ocular</code>
<h2>Ejemplo</h2>
<p>Una lupa de 50 mm de focal (20 dioptrías) da 250 ÷ 50 = <strong>5 aumentos</strong>, y hasta 6 si acercas el ojo y miras la imagen a 25 cm. Un microscopio con objetivo de 40x y ocular de 10x da 400 aumentos. Un telescopio de 900 mm de focal con un ocular de 10 mm da 90 aumentos.</p>
<h2>Cómo interpretarlo</h2>
<p>Más aumentos no siempre es mejor. En un telescopio, el aumento máximo útil es de unas 2 veces la apertura en milímetros, y depende también de la turbulencia del aire. En un microscopio óptico, por encima de unos 1.000 a 1.500 aumentos no se ven más detalles: la luz no da más resolución.</p>
""",
        "faq": [
            ("¿Cuántos aumentos tiene una lupa de 10 dioptrías?", "Unos 2,5 aumentos: su focal es de 100 mm y 250 ÷ 100 = 2,5."),
            ("¿Cómo sé los aumentos de mi microscopio?", "Multiplica el número grabado en el objetivo que estés usando (4x, 10x, 40x, 100x) por el del ocular (normalmente 10x)."),
            ("¿Por qué el telescopio con más aumentos se ve peor?", "Porque la apertura limita los detalles que llega a captar. Si pasas del aumento útil, la imagen se agranda, pero se oscurece y se ve borrosa."),
        ],
        "relacionadas": ["lentes-distancia-focal", "poder-resolucion-telescopio", "espejos-esfericos-imagen"],
    },
{
        "slug": "radio-schwarzschild-agujero-negro",
        "titulo": "Radio de Schwarzschild de un agujero negro",
        "titulo_seo": "Radio de Schwarzschild: tamaño del horizonte de sucesos de un agujero negro",
        "categoria": "ciencia",
        "descripcion": "Calcula el radio de Schwarzschild de cualquier masa: el tamaño que tendría su horizonte de sucesos si se comprimiera hasta ser un agujero negro.",
        "palabras": ["radio de schwarzschild", "horizonte de sucesos", "tamaño agujero negro", "radio agujero negro masa", "si la tierra fuera un agujero negro", "agujero negro sol tamaño"],
        "intro": "Pon la masa y elige la unidad: kilos, masas de la Tierra o masas del Sol. Verás el radio que tendría su horizonte de sucesos y su densidad media.",
        "campos": [
            {"id": "m", "etiqueta": "Masa", "valor": 1, "paso": "any", "min": 0},
            {"id": "u", "etiqueta": "Unidad de la masa", "tipo": "opciones", "valor": "sol", "opciones": [("sol", "masas del Sol"), ("tierra", "masas de la Tierra"), ("kg", "kilogramos")]},
        ],
        "calculo": r"""
var M = +v.m * {sol: 1.98847e30, tierra: 5.9722e24, kg: 1}[v.u];
if (!(M > 0)) return "Pon una masa mayor que cero.";
var G = 6.6743e-11, c = 299792458, r = 2 * G * M / (c * c);
var f = function (x) { if (x >= 0.01 && x < 1e7) return x.toLocaleString("es-ES", {maximumSignificantDigits: 4}); var e = Math.floor(Math.log10(x)), b = x / Math.pow(10, e); return b.toLocaleString("es-ES", {maximumSignificantDigits: 4}) + " × 10^" + e; };
var dens = M / (4 / 3 * Math.PI * r * r * r);
return [["Radio de Schwarzschild (metros)", f(r), "texto"], ["Radio de Schwarzschild (km)", f(r / 1000), "texto"],
        ["Diámetro del horizonte (metros)", f(2 * r), "texto"], ["Densidad media dentro del horizonte (kg/m³)", f(dens), "texto"],
        ["Masa (kg)", f(M), "texto"]];
""",
        "explicacion": """
<h2>La fórmula</h2>
<p>El radio de Schwarzschild es la distancia al centro en la que la velocidad de escape iguala la velocidad de la luz. Depende solo de la masa:</p>
<code class="formula">r<sub>s</sub> = 2 · G · M ÷ c²</code>
<p>con G = 6,6743 × 10⁻¹¹ N·m²/kg² (constante de la gravitación) y c = 299.792.458 m/s. La masa del Sol es de 1,988 × 10³⁰ kg y la de la Tierra de 5,972 × 10²⁴ kg.</p>
<h2>Ejemplo</h2>
<p>Para el Sol: 2 × 6,6743 × 10⁻¹¹ × 1,988 × 10³⁰ ÷ (299.792.458)² = <strong>unos 2.950 metros</strong>, menos de 3 km. Si la Tierra se comprimiera hasta ser un agujero negro, su horizonte tendría un radio de unos 8,9 milímetros: el tamaño de una canica.</p>
<h2>Cómo interpretarlo</h2>
<p>El radio crece en proporción a la masa: un agujero negro diez veces más masivo es diez veces más grande. Por eso la densidad media dentro del horizonte baja muchísimo en los agujeros negros gigantes: la del centro de nuestra galaxia, Sagitario A*, con unos 4 millones de masas solares, tiene un radio de unos 12 millones de km. El Sol y la Tierra no se convertirán en agujeros negros: no tienen masa suficiente para colapsar así.</p>
""",
        "faq": [
            ("¿Qué es el horizonte de sucesos?", "La frontera de un agujero negro a partir de la cual nada, ni siquiera la luz, puede escapar. En un agujero negro sin giro ni carga está justo en el radio de Schwarzschild."),
            ("¿Cuánto mediría el Sol como agujero negro?", "Unos 2,95 km de radio, casi 6 km de diámetro, frente a los 696.000 km de radio que tiene ahora."),
            ("¿Vale para agujeros negros que giran?", "Es una aproximación. En un agujero negro que gira (de Kerr), el horizonte es algo más pequeño, hasta la mitad en el caso de giro máximo."),
        ],
        "relacionadas": ["velocidad-orbital-escape", "fuerza-gravitatoria", "dilatacion-tiempo-relatividad", "anos-luz-a-km"],
    },
    {
        "slug": "magnitud-aparente-absoluta-estrella",
        "titulo": "Magnitud aparente, absoluta y distancia de una estrella",
        "titulo_seo": "Magnitud absoluta, magnitud aparente y distancia de una estrella (módulo de distancia)",
        "categoria": "ciencia",
        "descripcion": "Calcula la magnitud absoluta de una estrella con su brillo aparente y su distancia, o la distancia a partir de las dos magnitudes, con el módulo de distancia.",
        "palabras": ["magnitud absoluta", "magnitud aparente", "modulo de distancia", "distancia estrella magnitud", "calcular magnitud absoluta", "brillo estrella parsecs"],
        "intro": "Elige qué quieres calcular y pon los otros dos datos. La distancia puede ir en parsecs o en años luz. Recuerda que en astronomía, cuanto más baja es la magnitud, más brilla la estrella.",
        "campos": [
            {"id": "q", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "M", "opciones": [("M", "Magnitud absoluta"), ("m", "Magnitud aparente"), ("d", "Distancia")]},
            {"id": "m", "etiqueta": "Magnitud aparente (m)", "valor": -1.46, "paso": "any", "segun": {"q": {"M": "Magnitud aparente (m)", "m": None, "d": "Magnitud aparente (m)"}}},
            {"id": "M", "etiqueta": "Magnitud absoluta (M)", "valor": 1.43, "paso": "any", "segun": {"q": {"M": None, "m": "Magnitud absoluta (M)", "d": "Magnitud absoluta (M)"}}},
            {"id": "d", "etiqueta": "Distancia", "valor": 2.64, "paso": "any", "min": 0, "segun": {"q": {"M": "Distancia", "m": "Distancia", "d": None}}},
            {"id": "u", "etiqueta": "Unidad de la distancia", "tipo": "opciones", "valor": "pc", "opciones": [("pc", "parsecs"), ("al", "años luz")]},
        ],
        "calculo": r"""
var k = v.u === "al" ? 3.26156 : 1, m = +v.m, M = +v.M, dpc = +v.d / k;
if (v.q === "d") {
  if (!isFinite(m) || !isFinite(M)) return "Pon las dos magnitudes.";
  dpc = Math.pow(10, (m - M + 5) / 5);
} else {
  if (!(dpc > 0)) return "Pon una distancia mayor que cero.";
  if (v.q === "M") { if (!isFinite(m)) return "Pon la magnitud aparente."; M = m - 5 * Math.log10(dpc) + 5; }
  else { if (!isFinite(M)) return "Pon la magnitud absoluta."; m = M + 5 * Math.log10(dpc) - 5; }
}
var res = [];
if (v.q === "M") res.push(["Magnitud absoluta (M)", M, "num"]);
if (v.q === "m") res.push(["Magnitud aparente (m)", m, "num"]);
if (v.q === "d") { res.push(["Distancia (parsecs)", dpc, "num"]); res.push(["Distancia (años luz)", dpc * 3.26156, "num"]); }
res.push(["Módulo de distancia (m − M)", m - M, "num"]);
res.push(["Luminosidad visual comparada con el Sol (veces)", Math.pow(10, (4.83 - M) / 2.5), "num"]);
res.push(["Se ve a simple vista", m <= 6 ? "Sí, con cielo oscuro (magnitud 6 o menos)" : "No, hacen falta prismáticos o telescopio", "texto"]);
return res;
""",
        "explicacion": """
<h2>El módulo de distancia</h2>
<p>La magnitud aparente (m) es lo que brilla una estrella vista desde la Tierra. La absoluta (M) es lo que brillaría a 10 parsecs (32,6 años luz). Las dos se relacionan con la distancia d en parsecs:</p>
<code class="formula">m − M = 5 · log₁₀(d) − 5<br>d = 10<sup>(m − M + 5) ÷ 5</sup></code>
<p>Cada 5 magnitudes de diferencia son un factor 100 de brillo. La luminosidad respecto al Sol se compara con su magnitud absoluta visual, 4,83: L ÷ L<sub>Sol</sub> = 10<sup>(4,83 − M) ÷ 2,5</sup>.</p>
<h2>Ejemplo</h2>
<p>Sirio tiene magnitud aparente −1,46 y está a 2,64 parsecs: M = −1,46 − 5 · log₁₀(2,64) + 5 = <strong>1,43</strong>. Es unas 23 veces más luminosa que el Sol en luz visible.</p>
<h2>Cómo interpretarlo</h2>
<p>La escala va al revés: cuanto más negativa es la magnitud, más brilla. El ojo humano llega a magnitud 6 con cielo oscuro. El cálculo no tiene en cuenta el polvo interestelar, que apaga la luz de las estrellas lejanas y las hace parecer más lejos de lo que están.</p>
""",
        "faq": [
            ("¿Qué magnitud absoluta tiene el Sol?", "Unos 4,83 en luz visible. Su magnitud aparente, vista desde la Tierra, es de −26,7."),
            ("¿Qué es un parsec?", "La distancia a la que una estrella se mueve un segundo de arco en el cielo cuando la Tierra recorre su órbita. Equivale a 3,26 años luz, unos 30,9 billones de km."),
            ("¿Por qué una magnitud menor es más brillante?", "Es una escala heredada de la Antigüedad: las estrellas más brillantes eran de primera magnitud y las más débiles, de sexta. Hoy se ha hecho exacta con logaritmos."),
        ],
        "relacionadas": ["anos-luz-a-km", "ley-de-wien-temperatura", "radiacion-stefan-boltzmann", "tiempo-luz-llegar-planetas"],
    },
    {
        "slug": "masa-aire-habitacion",
        "titulo": "Cuánto pesa el aire de una habitación",
        "titulo_seo": "Cuánto pesa el aire de una habitación: kilos de aire según el volumen y la temperatura",
        "categoria": "ciencia",
        "descripcion": "Calcula cuántos kilos de aire hay en una habitación, un salón o una casa según sus medidas, la temperatura y la altitud a la que está.",
        "palabras": ["cuanto pesa el aire de una habitacion", "masa del aire", "peso del aire", "kilos de aire en una casa", "densidad del aire", "cuanto pesa un metro cubico de aire"],
        "intro": "Pon el largo, el ancho y el alto de la habitación, la temperatura del aire y la altitud de tu ciudad sobre el nivel del mar.",
        "campos": [
            {"id": "l", "etiqueta": "Largo", "valor": 4, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "a", "etiqueta": "Ancho", "valor": 3, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "h", "etiqueta": "Alto", "valor": 2.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "t", "etiqueta": "Temperatura del aire", "valor": 20, "paso": "any", "unidad": "°C"},
            {"id": "z", "etiqueta": "Altitud sobre el nivel del mar", "valor": 0, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var V = v.l * v.a * v.h, T = +v.t + 273.15, z = +v.z || 0;
if (!(V > 0)) return "Pon el largo, el ancho y el alto de la habitación.";
if (!(T > 0)) return "La temperatura tiene que estar por encima del cero absoluto (−273,15 °C).";
if (z >= 11000) return "Pon una altitud por debajo de 11.000 m.";
var P = 101325 * Math.pow(1 - 2.25577e-5 * z, 5.25588), rho = P / (287.05 * T), m = rho * V;
return [["Masa del aire (kg)", m, "num"], ["Volumen (m³)", V, "num"], ["Densidad del aire (kg/m³)", rho, "num"],
        ["Presión estimada a esa altitud (hPa)", P / 100, "num"], ["Equivale a botellas de agua de 1,5 L", m / 1.5, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La masa del aire es su densidad por el volumen. La densidad se saca de la ecuación de los gases ideales con la constante del aire seco, 287,05 J/(kg·K), y la presión de la atmósfera estándar a la altitud que pongas:</p>
<code class="formula">V = largo × ancho × alto<br>P = 101.325 × (1 − 2,25577 × 10⁻⁵ × altitud)<sup>5,25588</sup> Pa<br>ρ = P ÷ (287,05 × T) &nbsp; (T en kelvin)<br>masa = ρ × V</code>
<h2>Ejemplo</h2>
<p>Una habitación de 4 × 3 × 2,5 m tiene 30 m³. A 20 °C y al nivel del mar, el aire tiene una densidad de 101.325 ÷ (287,05 × 293,15) = 1,204 kg/m³, así que pesa <strong>unos 36 kg</strong>: como un niño de diez años.</p>
<h2>Cómo interpretarlo</h2>
<p>El aire caliente pesa menos que el frío: a 30 °C la misma habitación tendría alrededor de 1 kg menos de aire. En ciudades altas, como Madrid a 650 m, hay un 7 % menos de aire que en la costa. La humedad apenas cambia el resultado (el vapor de agua es más ligero que el aire seco); si la quieres tener en cuenta, usa la calculadora de densidad del aire húmedo.</p>
""",
        "faq": [
            ("¿Cuánto pesa un metro cúbico de aire?", "Alrededor de 1,2 kg al nivel del mar y a 20 °C. A 0 °C son unos 1,29 kg."),
            ("¿Por qué no notamos el peso del aire?", "Porque la presión empuja igual en todas direcciones y nuestro cuerpo tiene la misma presión por dentro. Además, el aire de la habitación no está encima de nosotros, sino alrededor."),
            ("¿Cuánto aire hay en un piso entero?", "Un piso de 90 m² con 2,5 m de techo tiene unos 225 m³ de aire: unos 270 kg."),
        ],
        "relacionadas": ["densidad-aire-temperatura-humedad", "ley-gases-ideales", "presion-atmosferica-altitud"],
    },
    {
        "slug": "refraccion-profundidad-aparente",
        "titulo": "Profundidad aparente de una piscina vista desde fuera",
        "titulo_seo": "Profundidad aparente: por qué la piscina parece menos honda de lo que es",
        "categoria": "ciencia",
        "descripcion": "Calcula a qué profundidad parece estar el fondo de una piscina, un estanque o un río visto desde fuera, por la refracción de la luz.",
        "palabras": ["profundidad aparente", "piscina parece menos profunda", "refraccion agua profundidad", "profundidad real y aparente", "indice de refraccion agua", "fondo piscina refraccion"],
        "intro": "Pon la profundidad real, el líquido y el ángulo desde el que miras, medido desde la vertical: 0° es mirar justo desde arriba.",
        "campos": [
            {"id": "d", "etiqueta": "Profundidad real", "valor": 2, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "liq", "etiqueta": "Líquido", "tipo": "opciones", "valor": "agua", "opciones": [("agua", "Agua dulce (n = 1,333)"), ("mar", "Agua de mar (n = 1,339)"), ("aceite", "Aceite de oliva (n = 1,47)"), ("otro", "Otro: pongo el índice de refracción")]},
            {"id": "n", "etiqueta": "Índice de refracción del líquido", "valor": 1.333, "paso": "any", "min": 1, "segun": {"liq": {"agua": None, "mar": None, "aceite": None, "otro": "Índice de refracción del líquido"}}},
            {"id": "ang", "etiqueta": "Ángulo de mirada desde la vertical", "valor": 0, "paso": "any", "min": 0, "max": 89, "unidad": "°"},
        ],
        "calculo": r"""
var n = v.liq === "otro" ? +v.n : {agua: 1.333, mar: 1.339, aceite: 1.47}[v.liq], d = +v.d, a = +v.ang || 0;
if (!(d > 0)) return "Pon la profundidad real.";
if (!(n >= 1)) return "El índice de refracción tiene que ser 1 o más.";
if (!(a >= 0 && a < 90)) return "El ángulo tiene que estar entre 0° y 89°.";
var ap;
if (a < 1e-6) ap = d / n;
else { var ta = a * Math.PI / 180, tw = Math.asin(Math.sin(ta) / n); ap = d * Math.tan(tw) / Math.tan(ta); }
return [["Profundidad aparente (m)", ap, "num"], ["Parece menos honda en (m)", d - ap, "num"], ["Parece un porcentaje de la real", ap / d * 100, "pct"],
        ["Profundidad aparente mirando desde arriba (m)", d / n, "num"]];
""",
        "explicacion": """
<h2>Por qué el fondo parece más cerca</h2>
<p>La luz que sale del fondo se desvía al pasar del agua al aire (refracción, ley de Snell). El ojo prolonga los rayos en línea recta y ve el fondo más arriba de donde está. Mirando desde arriba, la profundidad aparente es la real dividida por el índice de refracción. Mirando en ángulo, el efecto es mayor:</p>
<code class="formula">desde arriba: d<sub>aparente</sub> = d ÷ n<br>en ángulo: sen θ<sub>aire</sub> = n · sen θ<sub>agua</sub> &nbsp;→&nbsp; d<sub>aparente</sub> = d · tan θ<sub>agua</sub> ÷ tan θ<sub>aire</sub></code>
<h2>Ejemplo</h2>
<p>Una piscina de 2 m mirada desde arriba parece tener 2 ÷ 1,333 = <strong>1,50 m</strong>. Mirando con 45° de inclinación, el rayo va por el agua con 32° y el fondo parece estar a 1,25 m.</p>
<h2>Cómo interpretarlo</h2>
<p>El agua siempre engaña a favor de parecer menos profunda: una cuarta parte menos como mínimo. Por eso no hay que tirarse de cabeza fiándose de la vista, y los niños pueden creer que hacen pie donde no lo hacen. Por lo mismo, un palo metido en el agua parece doblado y los peces están más hondos de lo que parece.</p>
""",
        "faq": [
            ("¿Cuánto menos profunda parece una piscina?", "Mirando desde arriba, parece tener tres cuartas partes de su profundidad real. Mirando de lado, todavía menos."),
            ("¿Y desde dentro del agua?", "Pasa lo contrario: un objeto que está fuera del agua parece más lejos de lo que está, porque la luz se desvía en sentido opuesto."),
            ("¿Qué índice de refracción tiene el agua?", "Unos 1,333 para la luz visible a temperatura ambiente. El agua de mar, por la sal, llega a unos 1,34."),
        ],
        "relacionadas": ["ley-de-snell", "angulo-limite-reflexion-total", "lentes-distancia-focal"],
    },
    {
        "slug": "ley-de-malus-polarizacion",
        "titulo": "Ley de Malus: luz que pasa por un polarizador",
        "titulo_seo": "Ley de Malus: intensidad de la luz tras un polarizador según el ángulo",
        "categoria": "ciencia",
        "descripcion": "Calcula qué parte de la luz atraviesa un polarizador según el ángulo con la polarización de la luz, con la ley de Malus, para luz natural o ya polarizada.",
        "palabras": ["ley de malus", "polarizador intensidad", "luz polarizada angulo", "dos polarizadores", "intensidad luz polarizada", "cos cuadrado polarizacion"],
        "intro": "Pon la intensidad de la luz que llega y el ángulo entre la polarización de la luz (o el primer polarizador) y el polarizador por el que pasa.",
        "campos": [
            {"id": "i0", "etiqueta": "Intensidad de la luz que llega", "valor": 100, "paso": "any", "min": 0, "unidad": "W/m² o %"},
            {"id": "tipo", "etiqueta": "Luz que llega", "tipo": "opciones", "valor": "nat", "opciones": [("nat", "Luz natural (pasa por dos polarizadores)"), ("pol", "Luz ya polarizada (pasa por un polarizador)")]},
            {"id": "ang", "etiqueta": "Ángulo entre los dos ejes", "valor": 60, "paso": "any", "unidad": "°"},
        ],
        "calculo": r"""
var I0 = +v.i0, t = v.ang * Math.PI / 180;
if (!(I0 > 0)) return "Pon la intensidad de la luz que llega.";
if (!isFinite(t)) return "Pon el ángulo en grados.";
var I1 = v.tipo === "nat" ? I0 / 2 : I0, c2 = Math.pow(Math.cos(t), 2), I = I1 * c2;
var res = [["Intensidad que sale", I, "num"], ["Porcentaje de la luz inicial", I / I0 * 100, "pct"], ["cos² del ángulo", c2, "num"]];
if (v.tipo === "nat") res.push(["Intensidad tras el primer polarizador", I1, "num"]);
return res;
""",
        "explicacion": """
<h2>La ley de Malus</h2>
<p>Un polarizador ideal deja pasar solo la parte de la luz que vibra en la dirección de su eje. Si la luz ya está polarizada y forma un ángulo θ con el eje, sale:</p>
<code class="formula">I = I<sub>0</sub> · cos² θ</code>
<p>La luz natural (la del Sol o de una bombilla) vibra en todas las direcciones: el primer polarizador deja pasar la mitad, y el segundo aplica la ley de Malus sobre esa mitad.</p>
<h2>Ejemplo</h2>
<p>Luz natural de 100 W/m² que pasa por dos polarizadores girados 60°: tras el primero quedan 50 W/m², y tras el segundo 50 × cos² 60° = 50 × 0,25 = <strong>12,5 W/m²</strong>, el 12,5 % de la luz inicial.</p>
<h2>Cómo interpretarlo</h2>
<p>Con los ejes paralelos (0°) pasa todo lo que dejó el primer polarizador; con los ejes cruzados (90°), nada. A 45° pasa la mitad. Los polarizadores reales absorben algo más de luz, así que el resultado es un máximo. Es lo que hacen las gafas de sol polarizadas con los reflejos del agua y del asfalto, que llegan polarizados en horizontal.</p>
""",
        "faq": [
            ("¿Por qué con dos polarizadores cruzados no pasa luz?", "Porque el segundo solo deja pasar la luz que vibra a 90° de la que sale del primero, y cos² 90° = 0."),
            ("¿Qué pasa si pongo un tercer polarizador en medio?", "Vuelve a pasar luz. Con uno a 45° entre dos cruzados, pasa una octava parte de la luz natural: ½ × cos² 45° × cos² 45°."),
            ("¿Para qué sirven las gafas polarizadas?", "Cortan la luz reflejada en superficies como el agua, la nieve o el asfalto, que está polarizada sobre todo en horizontal, y quitan los deslumbramientos."),
        ],
        "relacionadas": ["ley-de-snell", "energia-foton", "angulo-limite-reflexion-total"],
    },
{
        "slug": "ley-de-hubble-distancia",
        "titulo": "Ley de Hubble: distancia y velocidad de una galaxia",
        "titulo_seo": "Ley de Hubble-Lemaître: velocidad de alejamiento, distancia y corrimiento al rojo de una galaxia",
        "categoria": "ciencia",
        "descripcion": "Calcula a qué velocidad se aleja una galaxia según su distancia, o la distancia a partir de la velocidad o del corrimiento al rojo, con la ley de Hubble.",
        "palabras": ["ley de hubble", "constante de hubble", "velocidad de recesion galaxia", "distancia galaxia corrimiento al rojo", "hubble lemaitre", "redshift distancia", "edad del universo hubble"],
        "intro": "Elige qué dato tienes: la distancia, la velocidad de alejamiento o el corrimiento al rojo (z). Puedes cambiar la constante de Hubble: los valores medidos hoy están entre 67 y 73 km/s por megaparsec.",
        "campos": [
            {"id": "q", "etiqueta": "Qué dato tengo", "tipo": "opciones", "valor": "d", "opciones": [("d", "La distancia"), ("v", "La velocidad de alejamiento"), ("z", "El corrimiento al rojo (z)")]},
            {"id": "x", "etiqueta": "Distancia", "valor": 100, "paso": "any", "min": 0, "segun": {"q": {"d": "Distancia", "v": "Velocidad de alejamiento (km/s)", "z": "Corrimiento al rojo (z)"}}},
            {"id": "ud", "etiqueta": "Unidad de la distancia", "tipo": "opciones", "valor": "mpc", "opciones": [("mpc", "megaparsecs (Mpc)"), ("mal", "millones de años luz")]},
            {"id": "h", "etiqueta": "Constante de Hubble (H₀)", "valor": 70, "paso": "any", "min": 0, "unidad": "km/s/Mpc"},
        ],
        "calculo": r"""
var H = +v.h, x = +v.x, c = 299792.458, k = 3.26156, d, vel;
if (!(H > 0)) return "Pon la constante de Hubble (por ejemplo, 70).";
if (!(x > 0)) return "Pon un valor mayor que cero.";
if (v.q === "d") { d = v.ud === "mal" ? x / k : x; vel = H * d; }
else if (v.q === "v") { vel = x; d = vel / H; }
else { if (x > 0.1) return "Con z mayor que 0,1 la ley de Hubble simple ya no sirve: hace falta un modelo cosmológico completo."; vel = c * x; d = vel / H; }
var res = [["Velocidad de alejamiento (km/s)", vel, "num"], ["Distancia (megaparsecs)", d, "num"], ["Distancia (millones de años luz)", d * k, "num"],
           ["Corrimiento al rojo aproximado (z)", vel / c, "num"], ["Tiempo de Hubble 1/H₀ (miles de millones de años)", 977.79 / H, "num"]];
if (vel / c > 0.1) res.push(["Aviso", "A esta distancia la ley lineal pierde precisión: tómalo como una aproximación.", "texto"]);
return res;
""",
        "explicacion": """
<h2>La ley de Hubble-Lemaître</h2>
<p>El universo se expande, y por eso las galaxias lejanas se alejan de nosotros más deprisa cuanto más lejos están. Para galaxias no demasiado lejanas:</p>
<code class="formula">v = H₀ · d &nbsp;·&nbsp; z ≈ v ÷ c<br>1/H₀ (miles de millones de años) ≈ 977,8 ÷ H₀</code>
<p>con H₀ en km/s por megaparsec (1 Mpc = 3,26 millones de años luz) y c = 299.792 km/s. La misión Planck midió H₀ = 67,4 km/s/Mpc con el fondo cósmico de microondas, y las medidas con supernovas y cefeidas dan unos 73: la diferencia, llamada «tensión de Hubble», sigue abierta.</p>
<h2>Ejemplo</h2>
<p>Una galaxia a 100 Mpc (326 millones de años luz), con H₀ = 70, se aleja a 70 × 100 = <strong>7.000 km/s</strong>, con un corrimiento al rojo de z ≈ 0,023. El tiempo de Hubble sale de unos 14.000 millones de años.</p>
<h2>Cómo interpretarlo</h2>
<p>El tiempo de Hubble da una idea de la edad del universo (la estimada es de unos 13.800 millones de años). La relación lineal funciona bien hasta z ≈ 0,1. Las galaxias muy cercanas, como Andrómeda, se mueven por la gravedad de su entorno y no siguen la ley: Andrómeda, de hecho, se acerca.</p>
""",
        "faq": [
            ("¿Cuánto vale la constante de Hubble?", "Entre 67 y 73 km/s por megaparsec, según el método. Las medidas del fondo cósmico dan unos 67,4 y las de supernovas, unos 73."),
            ("¿Las galaxias van más rápido que la luz?", "Las muy lejanas se alejan más rápido que la luz, y no rompe la relatividad: es el espacio el que se estira, no las galaxias las que viajan por él."),
            ("¿Qué es el corrimiento al rojo?", "El estiramiento de la luz de una galaxia que se aleja: sus líneas espectrales aparecen a longitudes de onda más largas. z = 0,1 significa que se han estirado un 10 %."),
        ],
        "relacionadas": ["efecto-doppler", "anos-luz-a-km", "magnitud-aparente-absoluta-estrella", "tiempo-luz-llegar-planetas"],
    },
    {
        "slug": "fuerza-arrastre-aerodinamico",
        "titulo": "Resistencia del aire y potencia según la velocidad",
        "titulo_seo": "Fuerza de arrastre aerodinámico: resistencia del aire y potencia de un coche, una bici o una moto",
        "categoria": "ciencia",
        "descripcion": "Calcula la resistencia del aire que frena a un coche, un ciclista o una moto según la velocidad, el Cx y el área frontal, y la potencia que se lleva.",
        "palabras": ["resistencia del aire", "fuerza de arrastre", "coeficiente aerodinamico cx", "potencia resistencia aerodinamica", "drag formula", "resistencia aire coche velocidad"],
        "intro": "Elige un vehículo para tener valores de referencia o pon tu coeficiente aerodinámico (Cx o Cd) y tu área frontal. El viento en contra se suma a la velocidad.",
        "campos": [
            {"id": "tipo", "etiqueta": "Vehículo", "tipo": "opciones", "valor": "coche", "opciones": [("coche", "Turismo (Cd 0,30 · 2,2 m²)"), ("suv", "SUV o furgoneta (Cd 0,38 · 2,8 m²)"), ("bici", "Ciclista en carretera (CdA 0,32 m²)"), ("moto", "Moto con piloto (Cd 0,6 · 0,8 m²)"), ("otro", "Otro: pongo yo los datos")]},
            {"id": "cd", "etiqueta": "Coeficiente aerodinámico (Cd o Cx)", "valor": 0.30, "paso": "any", "min": 0, "segun": {"tipo": {"coche": None, "suv": None, "bici": None, "moto": None, "otro": "Coeficiente aerodinámico (Cd o Cx)"}}},
            {"id": "a", "etiqueta": "Área frontal", "valor": 2.2, "paso": "any", "min": 0, "unidad": "m²", "segun": {"tipo": {"coche": None, "suv": None, "bici": None, "moto": None, "otro": "Área frontal"}}},
            {"id": "vel", "etiqueta": "Velocidad", "valor": 120, "paso": "any", "min": 0, "unidad": "km/h"},
            {"id": "vi", "etiqueta": "Viento en contra (negativo si es a favor)", "valor": 0, "paso": "any", "unidad": "km/h"},
            {"id": "rho", "etiqueta": "Densidad del aire", "valor": 1.225, "paso": "any", "min": 0, "unidad": "kg/m³"},
        ],
        "calculo": r"""
var pre = {coche: [0.30, 2.2], suv: [0.38, 2.8], bici: [1, 0.32], moto: [0.6, 0.8]}[v.tipo];
var cd = pre ? pre[0] : +v.cd, A = pre ? pre[1] : +v.a, rho = +v.rho, vs = v.vel / 3.6, va = vs + (+v.vi || 0) / 3.6;
if (!(cd > 0 && A > 0)) return "Pon el coeficiente aerodinámico y el área frontal.";
if (!(rho > 0)) return "Pon la densidad del aire (1,225 kg/m³ al nivel del mar y a 15 °C).";
if (!(vs >= 0)) return "Pon la velocidad.";
var F = 0.5 * rho * va * va * cd * A * (va < 0 ? -1 : 1), P = F * vs;
return [["Fuerza de arrastre (N)", F, "num"], ["Equivale a un peso de (kg)", F / 9.80665, "num"], ["Potencia para vencerla (kW)", P / 1000, "num"], ["Potencia para vencerla (vatios)", P, "int"],
        ["Potencia para vencerla (CV)", P / 735.5, "num"], ["CdA, coeficiente por área (m²)", cd * A, "num"],
        ["Energía por cada 100 km (kWh)", vs > 0 ? F * 100000 / 3.6e6 : 0, "num"]];
""",
        "explicacion": """
<h2>La ecuación del arrastre</h2>
<p>La resistencia del aire crece con el cuadrado de la velocidad respecto al aire, y la potencia necesaria para vencerla, con el cubo:</p>
<code class="formula">F = ½ · ρ · v<sub>aire</sub>² · C<sub>d</sub> · A<br>P = F · v<sub>suelo</sub></code>
<p>ρ es la densidad del aire (1,225 kg/m³ al nivel del mar y a 15 °C), C<sub>d</sub> el coeficiente aerodinámico (el Cx de las fichas técnicas), A el área frontal y v la velocidad en m/s. Los valores de referencia de cada vehículo son típicos; los de tu modelo pueden variar.</p>
<h2>Ejemplo</h2>
<p>Un turismo con Cd = 0,30 y 2,2 m² a 120 km/h (33,3 m/s): F = 0,5 × 1,225 × 33,3² × 0,30 × 2,2 = <strong>449 N</strong>, que piden unos 15 kW (20 CV) solo para apartar el aire. A 100 km/h serían 312 N y 8,7 kW.</p>
<h2>Cómo interpretarlo</h2>
<p>Pasar de 100 a 120 km/h aumenta la resistencia un 44 % y la potencia un 73 %: por eso el consumo sube tanto en autovía. A esa fuerza hay que sumar la rodadura de los neumáticos, las pendientes y las pérdidas del motor. Para un ciclista, el aire es casi toda la resistencia por encima de 25 km/h: agacharse o ir a rueda puede ahorrar entre un 20 % y un 40 % del esfuerzo.</p>
""",
        "faq": [
            ("¿Qué es el Cx de un coche?", "El coeficiente aerodinámico: indica lo bien que corta el aire su forma, sin contar el tamaño. Los turismos modernos tienen entre 0,25 y 0,35."),
            ("¿Por qué gasta tanto más el coche a 130 que a 100?", "Porque la potencia que se lleva el aire crece con el cubo de la velocidad: a 130 km/h hace falta 2,2 veces más potencia que a 100 solo para el aire."),
            ("¿Cuánto influye el viento?", "Mucho: con 20 km/h de viento en contra a 100 km/h, el aire te frena como si fueras a 120. Con viento a favor pasa al revés."),
        ],
        "relacionadas": ["velocidad-terminal-caida", "trabajo-y-potencia-fisica", "segunda-ley-newton", "densidad-aire-temperatura-humedad"],
    },
{
        "slug": "ley-de-la-palanca",
        "titulo": "Ley de la palanca: fuerza necesaria y peso que levantas",
        "titulo_seo": "Ley de la palanca: calcula la fuerza, el peso o los brazos de una palanca",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza necesaria para levantar un peso con una palanca, o el peso que puedes mover, según la distancia de cada uno al punto de apoyo.",
        "palabras": ["ley de la palanca", "calcular palanca", "fuerza palanca brazo", "ventaja mecanica palanca", "palanca primer segundo tercer grado", "potencia resistencia palanca"],
        "intro": "Pon las distancias desde el punto de apoyo (el fulcro) hasta donde está el peso y hasta donde empujas. Elige si quieres saber la fuerza necesaria o el peso que puedes mover.",
        "campos": [
            {"id": "q", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "f", "opciones": [("f", "La fuerza que tengo que hacer"), ("r", "El peso que puedo levantar")]},
            {"id": "x", "etiqueta": "Peso que quieres levantar", "valor": 100, "paso": "any", "min": 0, "unidad": "kg", "segun": {"q": {"f": "Peso que quieres levantar", "r": "Fuerza que puedes hacer (en kilos)"}}},
            {"id": "br", "etiqueta": "Distancia del peso al punto de apoyo", "valor": 0.5, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "bp", "etiqueta": "Distancia de donde empujas al punto de apoyo", "valor": 2, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var x = +v.x, br = +v.br, bp = +v.bp, g = 9.80665;
if (!(x > 0)) return v.q === "f" ? "Pon el peso que quieres levantar." : "Pon la fuerza que puedes hacer.";
if (!(br > 0 && bp > 0)) return "Pon las dos distancias al punto de apoyo.";
var vm = bp / br, res;
if (v.q === "f") res = [["Fuerza necesaria (kg)", x / vm, "num"], ["Fuerza necesaria (newtons)", x / vm * g, "num"]];
else res = [["Peso que puedes levantar (kg)", x * vm, "num"], ["Peso que puedes levantar (newtons)", x * vm * g, "num"]];
res.push(["Ventaja mecánica", vm, "num"]);
res.push(["Cuánto recorre tu mano por cada cm que sube el peso (cm)", vm, "num"]);
res.push(["Resultado", vm > 1 ? "La palanca te ayuda: haces menos fuerza que el peso" : (vm < 1 ? "La palanca no te ahorra fuerza: ganas recorrido y velocidad" : "Haces la misma fuerza que el peso"), "texto"]);
return res;
""",
        "explicacion": """
<h2>La ley de la palanca</h2>
<p>Una palanca está en equilibrio cuando la fuerza por su distancia al punto de apoyo es igual en los dos lados. Es lo que ya enunció Arquímedes:</p>
<code class="formula">potencia × brazo de potencia = resistencia × brazo de resistencia<br>ventaja mecánica = brazo de potencia ÷ brazo de resistencia</code>
<p>La fórmula sirve para los tres tipos de palanca: de primer grado, con el apoyo en medio (un balancín, unas tijeras); de segundo grado, con el peso en medio (una carretilla, un cascanueces), y de tercer grado, con la fuerza en medio (unas pinzas, el antebrazo). Las distancias se miden siempre desde el punto de apoyo.</p>
<h2>Ejemplo</h2>
<p>Para levantar una piedra de 100 kg que está a 0,5 m del apoyo empujando a 2 m, la ventaja mecánica es 2 ÷ 0,5 = 4 y basta con hacer <strong>25 kg de fuerza</strong>, unos 245 newtons. A cambio, tu mano baja 4 cm por cada centímetro que sube la piedra.</p>
<h2>Cómo interpretarlo</h2>
<p>El cálculo supone una barra rígida, sin peso y sin rozamiento en el apoyo; con una barra pesada, su propio peso también cuenta. Las palancas de tercer grado tienen siempre ventaja menor que 1: hacen más fuerza de la que mueven, pero ganan velocidad y precisión.</p>
""",
        "faq": [
            ("¿Cómo hago menos fuerza con una palanca?", "Acercando el punto de apoyo al peso o empujando más lejos del apoyo. Cuanto más largo sea tu brazo frente al del peso, menos fuerza haces."),
            ("¿Qué tipo de palanca es una carretilla?", "De segundo grado: la rueda es el punto de apoyo, la carga va en medio y tú empujas desde el extremo. Por eso siempre ahorra fuerza."),
            ("¿Se ahorra trabajo con una palanca?", "No. Se ahorra fuerza, pero hay que mover la mano una distancia mayor: la fuerza por el recorrido es la misma en los dos lados."),
        ],
        "relacionadas": ["momento-de-fuerza", "poleas-polipasto-fuerza", "plano-inclinado-rozamiento", "newton-a-kilogramos"],
    },
    {
        "slug": "ascenso-capilar-tension-superficial",
        "titulo": "Ascenso capilar: cuánto sube un líquido por un tubo fino (ley de Jurin)",
        "titulo_seo": "Ley de Jurin: calcula la altura capilar de un líquido en un tubo fino",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto sube (o baja) el agua, el alcohol o el mercurio por un tubo capilar según su diámetro, con la ley de Jurin y la tensión superficial.",
        "palabras": ["ley de jurin", "ascenso capilar", "capilaridad formula", "altura capilar tubo", "tension superficial agua", "capilaridad agua suelo"],
        "intro": "Elige el líquido y pon el diámetro interior del tubo. Si tu líquido no está en la lista, elige «Otro» y pon su tensión superficial, su densidad y el ángulo de contacto.",
        "campos": [
            {"id": "liq", "etiqueta": "Líquido", "tipo": "opciones", "valor": "agua", "opciones": [("agua", "Agua a 20 °C en vidrio limpio"), ("etanol", "Alcohol etílico a 20 °C"), ("glicerina", "Glicerina a 20 °C"), ("mercurio", "Mercurio en vidrio (baja)"), ("otro", "Otro: pongo yo los datos")]},
            {"id": "d", "etiqueta": "Diámetro interior del tubo", "valor": 1, "paso": "any", "min": 0, "unidad": "mm"},
            {"id": "gam", "etiqueta": "Tensión superficial", "valor": 0.0728, "paso": "any", "min": 0, "unidad": "N/m", "segun": {"liq": {"agua": None, "etanol": None, "glicerina": None, "mercurio": None, "otro": "Tensión superficial"}}},
            {"id": "rho", "etiqueta": "Densidad del líquido", "valor": 998, "paso": "any", "min": 0, "unidad": "kg/m³", "segun": {"liq": {"agua": None, "etanol": None, "glicerina": None, "mercurio": None, "otro": "Densidad del líquido"}}},
            {"id": "ang", "etiqueta": "Ángulo de contacto", "valor": 0, "paso": "any", "min": 0, "max": 180, "unidad": "°", "segun": {"liq": {"agua": None, "etanol": None, "glicerina": None, "mercurio": None, "otro": "Ángulo de contacto"}}},
        ],
        "calculo": r"""
var pre = {agua: [0.0728, 998, 0], etanol: [0.0223, 789, 0], glicerina: [0.0634, 1261, 0], mercurio: [0.485, 13534, 140]}[v.liq];
var gam = pre ? pre[0] : +v.gam, rho = pre ? pre[1] : +v.rho, ang = pre ? pre[2] : +v.ang, d = +v.d, g = 9.80665;
if (!(d > 0)) return "Pon el diámetro interior del tubo.";
if (!(gam > 0 && rho > 0)) return "Pon la tensión superficial y la densidad del líquido.";
if (!(ang >= 0 && ang <= 180)) return "El ángulo de contacto va de 0 a 180 grados.";
var r = d / 2000, h = 2 * gam * Math.cos(ang * Math.PI / 180) / (rho * g * r);
return [["Altura capilar (mm)", h * 1000, "num"], ["Altura capilar (cm)", h * 100, "num"],
        ["Qué pasa", h > 0 ? "El líquido sube por el tubo por encima del nivel de fuera" : (h < 0 ? "El líquido baja: queda por debajo del nivel de fuera" : "El líquido se queda al mismo nivel"), "texto"],
        ["Presión capilar (Pa)", Math.abs(rho * g * h), "num"]];
""",
        "explicacion": """
<h2>La ley de Jurin</h2>
<p>En un tubo muy fino, la tensión superficial tira del borde del líquido hacia arriba (o hacia abajo) hasta que el peso de la columna la compensa. La altura que alcanza es:</p>
<code class="formula">h = 2 · γ · cos θ ÷ (ρ · g · r)</code>
<p>γ es la tensión superficial (N/m), θ el ángulo de contacto entre el líquido y la pared, ρ la densidad, g la gravedad (9,81 m/s²) y r el radio interior del tubo. Los valores de los líquidos de la lista son aproximados a 20 °C. Si el ángulo es menor de 90° el líquido «moja» la pared y sube; si es mayor, como el mercurio en el vidrio, baja.</p>
<h2>Ejemplo</h2>
<p>Agua en un tubo de vidrio de 1 mm de diámetro (r = 0,5 mm): h = 2 × 0,0728 ÷ (998 × 9,81 × 0,0005) = <strong>29,7 mm</strong>. En un tubo de 0,1 mm subiría diez veces más, casi 30 cm.</p>
<h2>Cómo interpretarlo</h2>
<p>La altura es inversamente proporcional al radio: cuanto más fino el tubo, más sube. Por eso el agua asciende más en la tierra arcillosa, de poros muy finos, que en la arena, y por eso sube la humedad por los muros. La fórmula vale para tubos estrechos; en tubos de varios centímetros el efecto es despreciable. El agua sucia o con jabón tiene menos tensión superficial y sube menos.</p>
""",
        "faq": [
            ("¿Qué es la capilaridad?", "La capacidad de un líquido de subir o bajar por un tubo o un poro muy estrecho por la atracción entre el líquido y la pared, sin bomba y contra la gravedad."),
            ("¿Por qué el mercurio baja en un tubo de vidrio?", "Porque no moja el vidrio: su ángulo de contacto es de unos 140°, el coseno es negativo y la superficie queda curvada hacia abajo."),
            ("¿Cuánto sube el agua en la tierra?", "Depende del tamaño de los poros: en arena gruesa unos pocos centímetros, en limos y arcillas puede pasar del metro, aunque tarda mucho en llegar."),
        ],
        "relacionadas": ["presion-hidrostatica", "empuje-arquimedes", "viscosidad-cp-cst"],
    },
    {
        "slug": "ventaja-mecanica-tornillo-cuna",
        "titulo": "Fuerza que se gana con un tornillo, un gato de rosca o una cuña",
        "titulo_seo": "Ventaja mecánica del tornillo y la cuña: fuerza necesaria para levantar o partir",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza que hay que hacer en un gato de rosca, un tornillo o una cuña según el paso de rosca, el brazo de la manivela y el rendimiento.",
        "palabras": ["ventaja mecanica tornillo", "gato de rosca fuerza", "fuerza cuña", "paso de rosca fuerza", "maquinas simples tornillo", "ventaja mecanica cuña formula"],
        "intro": "Elige la máquina y pon el peso o la resistencia que quieres vencer. En el tornillo, pon el paso de la rosca y la longitud de la palanca con la que lo giras; en la cuña, su longitud y su grosor.",
        "campos": [
            {"id": "tipo", "etiqueta": "Máquina", "tipo": "opciones", "valor": "tornillo", "opciones": [("tornillo", "Tornillo o gato de rosca"), ("cuna", "Cuña (hacha, cincel, calzo)")]},
            {"id": "w", "etiqueta": "Peso que quieres levantar", "valor": 1000, "paso": "any", "min": 0, "unidad": "kg", "segun": {"tipo": {"tornillo": "Peso que quieres levantar", "cuna": "Resistencia que hay que separar (en kilos)"}}},
            {"id": "p", "etiqueta": "Paso de la rosca (lo que avanza en una vuelta)", "valor": 5, "paso": "any", "min": 0, "unidad": "mm", "segun": {"tipo": {"cuna": None}}},
            {"id": "b", "etiqueta": "Longitud de la palanca o manivela", "valor": 30, "paso": "any", "min": 0, "unidad": "cm", "segun": {"tipo": {"cuna": None}}},
            {"id": "l", "etiqueta": "Longitud de la cuña", "valor": 20, "paso": "any", "min": 0, "unidad": "cm", "segun": {"tipo": {"tornillo": None}}},
            {"id": "t", "etiqueta": "Grosor de la cuña en la parte ancha", "valor": 4, "paso": "any", "min": 0, "unidad": "cm", "segun": {"tipo": {"tornillo": None}}},
            {"id": "ef", "etiqueta": "Rendimiento (por el rozamiento)", "valor": 30, "paso": "any", "min": 1, "max": 100, "unidad": "%", "ayuda": "Un gato de rosca sin engrasar ronda el 20-40 %. Pon 100 para el caso ideal sin rozamiento."},
        ],
        "calculo": r"""
var w = +v.w, ef = +v.ef / 100, g = 9.80665, vm, rec;
if (!(w > 0)) return "Pon el peso o la resistencia.";
if (!(ef > 0 && ef <= 1)) return "El rendimiento va de 1 a 100 %.";
if (v.tipo === "tornillo") {
  var p = +v.p, b = +v.b;
  if (!(p > 0 && b > 0)) return "Pon el paso de la rosca y la longitud de la palanca.";
  vm = 2 * Math.PI * b * 10 / p;
  rec = ["Vueltas para subir 1 cm", 10 / p, "num"];
} else {
  var l = +v.l, t = +v.t;
  if (!(l > 0 && t > 0)) return "Pon la longitud y el grosor de la cuña.";
  vm = l / t;
  rec = ["Cuánto hay que meter la cuña para abrir 1 cm (cm)", vm, "num"];
}
var vr = vm * ef;
return [["Fuerza que tienes que hacer (kg)", w / vr, "num"], ["Fuerza que tienes que hacer (newtons)", w / vr * g, "num"],
        ["Ventaja mecánica ideal", vm, "num"], ["Ventaja mecánica real", vr, "num"], rec];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El tornillo y la cuña son planos inclinados disfrazados. En un tornillo, en cada vuelta tu mano recorre una circunferencia completa mientras la carga solo avanza el paso de la rosca. En una cuña, se empuja a lo largo de toda su longitud para separar solo su grosor:</p>
<code class="formula">tornillo: ventaja ideal = 2π · brazo ÷ paso<br>cuña: ventaja ideal = longitud ÷ grosor<br>fuerza = peso ÷ (ventaja ideal × rendimiento)</code>
<p>El rendimiento recoge lo que se pierde por rozamiento. En los tornillos es alto: un gato de rosca normal aprovecha entre un 20 % y un 40 % de la fuerza, y precisamente por ese rozamiento no baja solo cuando lo sueltas.</p>
<h2>Ejemplo</h2>
<p>Un gato de rosca con paso de 5 mm y manivela de 30 cm tiene una ventaja ideal de 2π × 300 ÷ 5 = 377. Con un rendimiento del 30 %, queda en 113: para levantar 1.000 kg basta con hacer <strong>8,8 kg de fuerza</strong>, aunque hay que dar 2 vueltas por cada centímetro.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto más fina la rosca o más larga la palanca, menos fuerza y más vueltas. En una cuña, cuanto más larga y afilada, menos fuerza hay que hacer, pero hay que meterla más. El cálculo de la cuña es una aproximación: en la práctica, el rozamiento con la madera o la piedra cambia mucho.</p>
""",
        "faq": [
            ("¿Qué es el paso de una rosca?", "La distancia que avanza el tornillo en una vuelta completa, que coincide con la distancia entre dos filetes de la rosca. En los tornillos métricos va en milímetros: M10 tiene un paso normal de 1,5 mm."),
            ("¿Por qué un gato de rosca no baja solo?", "Porque su rendimiento es menor del 50 %: el rozamiento es tan grande que el peso no consigue girar la rosca. Se dice que es irreversible o autoblocante."),
            ("¿Por qué corta mejor un hacha afilada?", "Porque es una cuña más larga respecto a su grosor: la ventaja mecánica es mayor y con el mismo golpe separa la madera con más fuerza."),
        ],
        "relacionadas": ["plano-inclinado-rozamiento", "ley-de-la-palanca", "poleas-polipasto-fuerza", "momento-de-fuerza"],
    },
    {
        "slug": "rueda-y-eje-torno-manivela",
        "titulo": "Torno y manivela: fuerza para subir un peso",
        "titulo_seo": "Calculadora de torno y manivela (rueda y eje): fuerza necesaria y vueltas",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza para subir un cubo de un pozo o una carga con un torno de manivela según el radio del tambor y la longitud de la manivela.",
        "palabras": ["torno manivela fuerza", "rueda y eje", "torno pozo fuerza", "maquinas simples torno", "ventaja mecanica torno", "cabrestante manual fuerza"],
        "intro": "Pon el peso que quieres subir, el radio del tambor donde se enrolla la cuerda y la longitud de la manivela. También te dice cuántas vueltas hay que dar.",
        "campos": [
            {"id": "w", "etiqueta": "Peso que quieres subir", "valor": 50, "paso": "any", "min": 0, "unidad": "kg"},
            {"id": "r", "etiqueta": "Radio del tambor (eje donde se enrolla la cuerda)", "valor": 5, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "m", "etiqueta": "Longitud de la manivela", "valor": 30, "paso": "any", "min": 0, "unidad": "cm"},
            {"id": "h", "etiqueta": "Altura que hay que subir", "valor": 10, "paso": "any", "min": 0, "unidad": "m"},
            {"id": "ef", "etiqueta": "Rendimiento (por el rozamiento)", "valor": 90, "paso": "any", "min": 1, "max": 100, "unidad": "%", "ayuda": "Un torno con buenos rodamientos, 90-95 %. Pon 100 para el caso ideal."},
        ],
        "calculo": r"""
var w = +v.w, r = +v.r, m = +v.m, h = +v.h || 0, ef = +v.ef / 100, g = 9.80665;
if (!(w > 0)) return "Pon el peso que quieres subir.";
if (!(r > 0 && m > 0)) return "Pon el radio del tambor y la longitud de la manivela.";
if (!(ef > 0 && ef <= 1)) return "El rendimiento va de 1 a 100 %.";
var vm = m / r, F = w / (vm * ef), vueltas = h / (2 * Math.PI * r / 100);
return [["Fuerza en la manivela (kg)", F, "num"], ["Fuerza en la manivela (newtons)", F * g, "num"], ["Ventaja mecánica", vm, "num"],
        ["Vueltas para subir la altura", vueltas, "num"], ["Recorrido de tu mano (m)", vueltas * 2 * Math.PI * m / 100, "num"],
        ["Trabajo que haces (julios)", w * g * h / ef, "int"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El torno es una palanca que da vueltas: el punto de apoyo es el eje, la carga cuelga a la distancia del radio del tambor y tú empujas a la distancia de la manivela. En equilibrio:</p>
<code class="formula">fuerza × manivela = peso × radio del tambor<br>fuerza = peso × radio ÷ (manivela × rendimiento)<br>vueltas = altura ÷ (2π × radio)</code>
<h2>Ejemplo</h2>
<p>Para subir un cubo de 50 kg con un tambor de 5 cm de radio y una manivela de 30 cm, la ventaja mecánica es 30 ÷ 5 = 6. Con un rendimiento del 90 %, la fuerza es 50 ÷ (6 × 0,9) = <strong>9,3 kg</strong>. Para subirlo 10 m hay que dar 10 ÷ (2π × 0,05) = 31,8 vueltas.</p>
<h2>Cómo interpretarlo</h2>
<p>Un tambor más fino o una manivela más larga reducen la fuerza, pero piden más vueltas: el trabajo total no cambia. Al enrollarse la cuerda, el radio del tambor crece con cada capa y la fuerza sube un poco; si usas mucha cuerda, pon el radio con la cuerda ya enrollada. Un adulto puede mantener con comodidad unos 10 a 15 kg de fuerza en una manivela.</p>
""",
        "faq": [
            ("¿Qué es la rueda y eje?", "Una máquina simple formada por una rueda o manivela unida a un eje más fino. Al girar la parte grande se multiplica la fuerza en la pequeña: un torno, un volante o un destornillador funcionan así."),
            ("¿Cuántas vueltas hay que dar para sacar el cubo de un pozo?", "La profundidad dividida entre la circunferencia del tambor. Con un tambor de 10 cm de diámetro, unos 3,2 vueltas por cada metro."),
            ("¿Se puede bajar la fuerza más allá?", "Sí, añadiendo engranajes o una polea móvil, que multiplican la ventaja. A cambio hay que dar todavía más vueltas."),
        ],
        "relacionadas": ["ley-de-la-palanca", "poleas-polipasto-fuerza", "momento-de-fuerza", "ventaja-mecanica-tornillo-cuna"],
    },
{
        "slug": "ph-disolucion-tampon-henderson",
        "titulo": "pH de una disolución tampón (Henderson-Hasselbalch)",
        "titulo_seo": "Calculadora de pH de un tampón con la ecuación de Henderson-Hasselbalch",
        "categoria": "ciencia",
        "descripcion": "Calcula el pH de una disolución tampón a partir del pKa y de las concentraciones del ácido y de su base conjugada. Acético, fosfato, amonio y más.",
        "palabras": ["henderson hasselbalch", "ph tampon", "disolucion reguladora ph", "buffer ph calculadora", "tampon acetico ph", "tampon fosfato ph", "pka ph"],
        "intro": "Elige el par ácido-base (o escribe tu pKa) y pon la concentración del ácido y la de su base conjugada (la sal). Si mezclas volúmenes distintos, pon los moles de cada uno: el cociente es el mismo.",
        "campos": [
            {"id": "par", "etiqueta": "Par ácido-base", "tipo": "opciones", "valor": "acetico", "opciones": [
                ("acetico", "Ácido acético / acetato (pKa 4,76)"),
                ("carbonico", "Ácido carbónico / bicarbonato (pKa 6,35)"),
                ("fosfato", "Dihidrogenofosfato / hidrogenofosfato (pKa 7,21)"),
                ("tris", "Tris (pKa 8,07)"),
                ("amonio", "Amonio / amoníaco (pKa 9,25)"),
                ("otro", "Otro (escribo el pKa)")]},
            {"id": "pka", "etiqueta": "pKa del ácido", "valor": 4.76, "paso": "any",
             "segun": {"par": {"acetico": None, "carbonico": None, "fosfato": None, "tris": None, "amonio": None}}},
            {"id": "ha", "etiqueta": "Concentración del ácido (HA)", "valor": 0.1, "paso": "any", "min": 0, "unidad": "mol/L"},
            {"id": "a", "etiqueta": "Concentración de la base conjugada (A⁻, la sal)", "valor": 0.2, "paso": "any", "min": 0, "unidad": "mol/L"},
        ],
        "calculo": r"""
var tabla = {acetico: 4.76, carbonico: 6.35, fosfato: 7.21, tris: 8.07, amonio: 9.25};
var pka = v.par === "otro" ? +v.pka : tabla[v.par];
var ha = +v.ha, a = +v.a;
if (!isFinite(pka)) return "Escribe el pKa del ácido.";
if (!(ha > 0 && a > 0)) return "Las dos concentraciones tienen que ser mayores que cero.";
var r = a / ha, ph = pka + Math.log10(r);
var aviso = (r > 10 || r < 0.1) ? "Fuera del rango útil (la proporción pasa de 10 a 1): el tampón amortigua poco" : "Dentro del rango útil del tampón (pKa ± 1)";
return [["pH del tampón", ph, "num"], ["Proporción base / ácido", r, "num"], ["% de la forma básica", 100 * a / (a + ha), "pct"],
        ["Rango útil del tampón", (pka - 1).toLocaleString("es-ES", {maximumFractionDigits: 2}) + " a " + (pka + 1).toLocaleString("es-ES", {maximumFractionDigits: 2}), "texto"],
        ["Valoración", aviso, "texto"]];
""",
        "explicacion": """
<h2>La ecuación de Henderson-Hasselbalch</h2>
<p>Un tampón (o disolución reguladora) es una mezcla de un ácido débil y su base conjugada que resiste los cambios de pH al añadir un poco de ácido o de base. Su pH se calcula con:</p>
<code class="formula">pH = pKa + log₁₀ ([A⁻] ÷ [HA])</code>
<p>[A⁻] es la concentración de la base conjugada (por ejemplo, el acetato de sodio) y [HA] la del ácido (el ácido acético). Los pKa de la lista son los valores habituales a 25 °C.</p>
<h2>Ejemplo</h2>
<p>Un tampón de ácido acético 0,1 M y acetato de sodio 0,2 M: pH = 4,76 + log₁₀ (0,2 ÷ 0,1) = 4,76 + 0,301 = <strong>5,06</strong>. Con las dos concentraciones iguales, el pH es exactamente el pKa: 4,76.</p>
<h2>Cómo interpretarlo</h2>
<p>Un tampón funciona bien cuando la proporción entre base y ácido está entre 1:10 y 10:1, es decir, a un pH entre pKa − 1 y pKa + 1. Cuanto más concentrado, más ácido o base puede absorber sin cambiar de pH (más capacidad). La ecuación es una aproximación: falla con disoluciones muy diluidas (menos de unos 0,001 M) o con ácidos no tan débiles, y el pKa cambia algo con la temperatura y la fuerza iónica.</p>
""",
        "faq": [
            ("¿Qué pasa si las concentraciones de ácido y base son iguales?", "El logaritmo de 1 es cero, así que el pH es igual al pKa. Es el punto en el que el tampón tiene más capacidad para amortiguar en las dos direcciones."),
            ("¿Puedo poner moles en lugar de concentraciones?", "Sí. Como el ácido y la base están en el mismo volumen final, el cociente de concentraciones es el mismo que el de moles."),
            ("¿Qué tampón elijo para un pH concreto?", "Uno con el pKa lo más cerca posible de ese pH. Para pH 7,4, por ejemplo, va bien el fosfato (pKa 7,21); para pH 5, el acetato."),
            ("¿Cómo funciona el tampón de la sangre?", "Con el par ácido carbónico y bicarbonato (pKa 6,1 en las condiciones del plasma). La proporción de unos 20 a 1 entre bicarbonato y ácido carbónico mantiene el pH en torno a 7,4."),
        ],
        "relacionadas": ["ph-concentracion", "molaridad-disolucion", "dilucion-concentracion"],
    },
    {
        "slug": "concentracion-co2-habitacion-ventilacion",
        "titulo": "CO2 en una habitación según las personas y la ventilación",
        "titulo_seo": "Calculadora de CO2 en una habitación: cómo sube según personas y ventilación",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto sube el CO2 en una habitación, un aula o una oficina según las personas, el volumen y las renovaciones de aire, y cuánta ventilación hace falta.",
        "palabras": ["co2 habitacion", "ppm co2 dormitorio", "ventilacion co2 aula", "renovaciones de aire co2", "calidad del aire co2", "cuanto co2 respiramos", "co2 1000 ppm"],
        "intro": "Pon el volumen de la habitación (largo × ancho × alto), cuántas personas hay, qué hacen y cuántas veces por hora se renueva el aire. Te dice el CO2 al cabo del tiempo y la ventilación necesaria para no pasar del límite que elijas.",
        "campos": [
            {"id": "vol", "etiqueta": "Volumen de la habitación", "valor": 50, "paso": "any", "min": 0, "unidad": "m³", "ayuda": "Una habitación de 4 × 5 m con 2,5 m de alto tiene 50 m³."},
            {"id": "n", "etiqueta": "Personas", "valor": 4, "paso": 1, "min": 0},
            {"id": "act", "etiqueta": "Qué hacen", "tipo": "opciones", "valor": "19", "opciones": [("13", "Dormir (unos 13 L de CO2 por hora)"), ("19", "Estar sentados: oficina, clase (unos 19 L/h)"), ("30", "De pie o actividad ligera (unos 30 L/h)"), ("60", "Ejercicio moderado (unos 60 L/h)")]},
            {"id": "ach", "etiqueta": "Renovaciones de aire por hora", "valor": 1, "paso": "any", "min": 0, "ayuda": "Ventanas cerradas: 0,2-0,5. Una ventana algo abierta: 1-3. Ventilación mecánica de oficina: 2-6."},
            {"id": "t", "etiqueta": "Tiempo", "valor": 120, "paso": "any", "min": 0, "unidad": "min"},
            {"id": "c0", "etiqueta": "CO2 al empezar", "valor": 420, "paso": "any", "min": 0, "unidad": "ppm"},
            {"id": "ce", "etiqueta": "CO2 del aire de fuera", "valor": 420, "paso": "any", "min": 0, "unidad": "ppm"},
            {"id": "lim", "etiqueta": "Límite que no quieres pasar", "valor": 1000, "paso": "any", "min": 0, "unidad": "ppm"},
        ],
        "calculo": r"""
var V = +v.vol, n = +v.n, g = n * (+v.act) / 1000, ach = +v.ach, t = (+v.t) / 60, c0 = +v.c0, ce = +v.ce, lim = +v.lim;
if (!(V > 0)) return "Pon el volumen de la habitación.";
if (ach < 0 || t < 0) return "Las renovaciones y el tiempo no pueden ser negativos.";
var Q = ach * V, c, css, tlim;
if (Q > 0) {
  css = ce + g / Q * 1e6;
  c = css + (c0 - css) * Math.exp(-ach * t);
  tlim = (css > lim && c0 < lim) ? -Math.log((lim - css) / (c0 - css)) / ach : null;
} else {
  css = null;
  c = c0 + g * t / V * 1e6;
  tlim = (g > 0 && c0 < lim) ? (lim - c0) * V / (g * 1e6) : null;
}
var res = [["CO2 al cabo del tiempo (ppm)", c, "int"]];
res.push(["CO2 al que tiende si sigue igual (ppm)", css === null ? "Sigue subiendo sin parar: no entra aire" : Math.round(css).toLocaleString("es-ES") + " ppm", "texto"]);
res.push(["Tiempo hasta llegar al límite", tlim === null ? (c0 >= lim ? "Ya empieza por encima del límite" : "No llega al límite") : Math.round(tlim * 60).toLocaleString("es-ES") + " min", "texto"]);
if (lim > ce && g > 0) {
  var qn = g * 1e6 / (lim - ce);
  res.push(["Ventilación para no pasar del límite (m³/h)", qn, "int"]);
  res.push(["Equivale a renovaciones por hora", qn / V, "num"]);
  res.push(["Por persona (litros por segundo)", n > 0 ? qn / n / 3.6 : 0, "num"]);
}
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada persona exhala CO2 a un ritmo que depende de su actividad, y el aire que entra de fuera (con unos 420 ppm) lo va diluyendo. Con el aire bien mezclado, el balance da:</p>
<code class="formula">C equilibrio = C exterior + G ÷ Q × 10⁶<br>C(t) = C equilibrio + (C inicial − C equilibrio) × e<sup>−n·t</sup></code>
<p>G es el CO2 que se genera (m³/h), Q el caudal de aire que entra (m³/h, igual a las renovaciones por hora por el volumen) y n las renovaciones por hora. Los ritmos de CO2 por persona son valores aproximados para un adulto, a partir de los datos de Persily y de Jonge (2017).</p>
<h2>Ejemplo</h2>
<p>En una sala de 50 m³ con 4 personas sentadas (4 × 19 = 76 L/h = 0,076 m³/h) y 1 renovación por hora, el equilibrio está en 420 + 0,076 ÷ 50 × 10⁶ = 1.940 ppm. Al cabo de 2 horas, empezando en 420 ppm: 1.940 + (420 − 1.940) × e⁻² = <strong>1.734 ppm</strong>. Para no pasar de 1.000 ppm harían falta 0,076 × 10⁶ ÷ 580 = 131 m³/h, unas 2,6 renovaciones por hora.</p>
<h2>Cómo interpretarlo</h2>
<p>El CO2 de una habitación se usa como indicador de si el aire se renueva lo suficiente. Una referencia muy usada es mantenerse por debajo de 800 a 1.000 ppm; por encima de 1.500 a 2.000 ppm el aire está claramente cargado y es más fácil notar sueño o dolor de cabeza. El cálculo supone que el aire está bien mezclado: cerca de las personas el CO2 puede ser algo más alto. Las renovaciones reales de una habitación son difíciles de saber; un medidor de CO2 te ayuda a estimarlas.</p>
""",
        "faq": [
            ("¿Cuánto CO2 exhala una persona?", "Un adulto sentado, unos 18 o 20 litros por hora. Durmiendo, algo menos, y haciendo ejercicio, varias veces más."),
            ("¿Por qué sube tanto el CO2 en un dormitorio por la noche?", "Porque es una habitación pequeña, con la puerta y la ventana cerradas y apenas 0,2 a 0,5 renovaciones por hora. Dos personas pueden llevarlo a más de 2.000 ppm al final de la noche."),
            ("¿Cuánto hay que abrir la ventana?", "Depende del viento y de la diferencia de temperatura. Lo más práctico es usar un medidor de CO2 y abrir hasta que se mantenga por debajo del límite que quieras."),
        ],
        "relacionadas": ["ppm-a-mg-l", "ley-gases-ideales", "invernadero-ventilacion-renovaciones"],
    },
    {
        "slug": "temperatura-equilibrio-planeta-albedo",
        "titulo": "Temperatura de equilibrio de un planeta",
        "titulo_seo": "Calculadora de temperatura de equilibrio de un planeta según la distancia y el albedo",
        "categoria": "ciencia",
        "descripcion": "Calcula la temperatura de equilibrio de un planeta o un exoplaneta según la luminosidad de su estrella, la distancia y el albedo. La Tierra da unos −18 °C.",
        "palabras": ["temperatura de equilibrio planeta", "albedo temperatura", "temperatura exoplaneta", "temperatura efectiva planeta", "efecto invernadero tierra -18", "zona habitable temperatura"],
        "intro": "Pon la luminosidad de la estrella (el Sol vale 1), la distancia del planeta en unidades astronómicas y su albedo (la fracción de luz que refleja). Es la temperatura que tendría sin efecto invernadero.",
        "campos": [
            {"id": "l", "etiqueta": "Luminosidad de la estrella", "valor": 1, "paso": "any", "min": 0, "unidad": "veces la del Sol"},
            {"id": "d", "etiqueta": "Distancia a la estrella", "valor": 1, "paso": "any", "min": 0, "unidad": "UA", "ayuda": "1 UA es la distancia de la Tierra al Sol (149,6 millones de km). Marte está a 1,52 UA."},
            {"id": "a", "etiqueta": "Albedo", "valor": 0.3, "paso": "any", "min": 0, "max": 1, "ayuda": "Tierra 0,30; Luna 0,11; Marte 0,25; Venus 0,76."},
            {"id": "rep", "etiqueta": "Reparto del calor", "tipo": "opciones", "valor": "4", "opciones": [("4", "El planeta gira y reparte el calor (caso habitual)"), ("2", "Cara diurna de un planeta con rotación sincrónica")]},
        ],
        "calculo": r"""
var L = +v.l, d = +v.d, A = +v.a, f = +v.rep, sigma = 5.670374419e-8, S0 = 1361;
if (!(L > 0 && d > 0)) return "Pon la luminosidad de la estrella y la distancia.";
if (!(A >= 0 && A < 1)) return "El albedo va de 0 a 1 (sin llegar a 1).";
var S = S0 * L / (d * d), T = Math.pow(S * (1 - A) / (f * sigma), 0.25);
return [["Temperatura de equilibrio (K)", T, "num"], ["En grados Celsius", T - 273.15, "num"],
        ["Luz que recibe (W/m²)", S, "num"], ["Veces la que recibe la Tierra", S / S0, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un planeta en equilibrio emite como cuerpo negro tanta energía como absorbe de su estrella. La luz que le llega por metro cuadrado baja con el cuadrado de la distancia, y el albedo es la parte que refleja sin absorber:</p>
<code class="formula">S = 1.361 W/m² × L ÷ d²<br>T = [S × (1 − A) ÷ (4 σ)]<sup>1/4</sup></code>
<p>L es la luminosidad en veces la del Sol, d la distancia en UA y σ = 5,67 × 10⁻⁸ W/(m²·K⁴) la constante de Stefan-Boltzmann. El 4 aparece porque el planeta recibe la luz en un disco y la emite por toda su esfera; si solo cuenta la cara iluminada de un planeta que siempre da la misma cara a su estrella, se usa un 2.</p>
<h2>Ejemplo: la Tierra</h2>
<p>Con L = 1, d = 1 UA y albedo 0,30: T = [1.361 × 0,70 ÷ (4 × 5,67 × 10⁻⁸)]<sup>1/4</sup> = <strong>254,6 K</strong>, unos −18,6 °C. La temperatura media real es de unos 15 °C: los 33 grados de diferencia son el efecto invernadero de la atmósfera.</p>
<h2>Cómo interpretarlo</h2>
<p>Es una temperatura teórica: no incluye la atmósfera ni el calor interno. En Venus da unos −42 °C, pero su superficie está a unos 460 °C por su enorme efecto invernadero. Para un exoplaneta es una buena primera estimación de si podría tener agua líquida.</p>
""",
        "faq": [
            ("¿Por qué la Tierra da −18 °C?", "Porque es la temperatura que tendría sin atmósfera que retenga el calor. El efecto invernadero natural la sube a unos 15 °C de media."),
            ("¿Qué es el albedo?", "La fracción de la luz que un cuerpo refleja. La nieve fresca refleja casi el 90 %, el océano menos del 10 % y la Tierra en conjunto un 30 %."),
            ("¿Cómo sé la luminosidad de otra estrella?", "En los catálogos de exoplanetas suele venir en luminosidades solares. Una enana roja típica tiene entre 0,001 y 0,05 veces la luminosidad del Sol."),
        ],
        "relacionadas": ["radiacion-stefan-boltzmann", "ley-de-wien-temperatura", "tercera-ley-kepler", "tiempo-luz-llegar-planetas"],
    },
    {
        "slug": "temperatura-ebullicion-olla-presion",
        "titulo": "Temperatura de ebullición en una olla a presión",
        "titulo_seo": "¿A qué temperatura hierve el agua en una olla a presión? Calculadora",
        "categoria": "ciencia",
        "descripcion": "Calcula a qué temperatura hierve el agua dentro de una olla a presión según la presión de trabajo y la altitud. Con 1 bar, unos 120 °C.",
        "palabras": ["temperatura olla a presion", "a que temperatura hierve el agua en olla express", "olla presion 1 bar temperatura", "olla express grados", "punto ebullicion presion", "olla a presion 15 psi"],
        "intro": "Pon la presión de trabajo de la olla (la que indica el fabricante, por encima de la atmosférica) y la altitud a la que cocinas.",
        "campos": [
            {"id": "p", "etiqueta": "Presión de trabajo de la olla", "valor": 1, "paso": "any", "min": 0, "ayuda": "Las ollas rápidas suelen trabajar a 0,5-0,6 bar (posición baja) y 0,9-1 bar (posición alta)."},
            {"id": "u", "etiqueta": "Unidad de la presión", "tipo": "opciones", "valor": "bar", "opciones": [("bar", "bar"), ("kpa", "kPa"), ("psi", "psi")]},
            {"id": "h", "etiqueta": "Altitud", "valor": 0, "paso": "any", "min": 0, "unidad": "m"},
        ],
        "calculo": r"""
var f = {bar: 100000, kpa: 1000, psi: 6894.757}[v.u], pm = +v.p * f, h = +v.h;
if (!(pm >= 0)) return "Pon la presión de trabajo de la olla.";
if (h < 0 || h > 8000) return "Pon una altitud entre 0 y 8.000 m.";
var patm = 101325 * Math.pow(1 - 2.25577e-5 * h, 5.25588);
function teb(pa) { var mm = pa / 133.322, l = Math.log10(mm);
  return mm > 761 ? 1810.94 / (8.14019 - l) - 244.485 : 1730.63 / (8.07131 - l) - 233.426; }
var pabs = patm + pm, t = teb(pabs), t0 = teb(patm);
if (t > 200) return "Esa presión es demasiado alta para una olla de cocina.";
return [["Temperatura de ebullición en la olla (°C)", t, "num"], ["Sin olla a presión, a esa altitud (°C)", t0, "num"],
        ["Diferencia (°C)", t - t0, "num"], ["Presión absoluta dentro (bar)", pabs / 1e5, "num"], ["Presión atmosférica (bar)", patm / 1e5, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El agua hierve cuando su presión de vapor iguala a la presión que tiene encima. La olla cerrada suma su presión de trabajo a la atmosférica, y el agua tiene que calentarse más para hervir. La temperatura sale de la ecuación de Antoine para el agua (presión en mmHg):</p>
<code class="formula">presión absoluta = presión atmosférica + presión de la olla<br>T = B ÷ (A − log₁₀ P) − C</code>
<p>Por encima de 100 °C se usan los coeficientes A = 8,14019, B = 1.810,94 y C = 244,485; por debajo, A = 8,07131, B = 1.730,63 y C = 233,426. La presión atmosférica según la altitud es la de la atmósfera estándar.</p>
<h2>Ejemplo</h2>
<p>A nivel del mar con la olla a 1 bar, dentro hay 1,013 + 1 = 2,013 bar (1.510 mmHg). log₁₀ 1.510 = 3,179, así que T = 1.810,94 ÷ (8,14019 − 3,179) − 244,485 = <strong>120,5 °C</strong>. A 0,5 bar sale unos 111,6 °C.</p>
<h2>Cómo interpretarlo</h2>
<p>Con 20 grados más, los alimentos se cuecen mucho antes: legumbres y carnes duras pueden tardar un tercio o menos que en una olla normal. En la montaña la olla a presión es aún más útil, porque fuera de ella el agua hierve por debajo de 100 °C. El resultado es teórico: algunas ollas no llegan del todo a la presión nominal y la temperatura real puede ser un par de grados menor.</p>
""",
        "faq": [
            ("¿A qué temperatura llega una olla a presión?", "A unos 110-112 °C en la posición baja (0,5-0,6 bar) y a unos 119-121 °C en la alta (0,9-1 bar), a nivel del mar."),
            ("¿La presión de la olla es absoluta o relativa?", "Relativa: la que marca el fabricante es la que hay por encima de la atmosférica. Por eso dentro hay unos 2 bar absolutos cuando la olla indica 1 bar."),
            ("¿Cuánto es 15 psi?", "Unos 1,03 bar, la presión alta habitual de las ollas de Estados Unidos. Da unos 121 °C a nivel del mar, igual que un autoclave de esterilización."),
        ],
        "relacionadas": ["temperatura-ebullicion-agua-altitud", "presion-vapor-agua-temperatura", "presion-atmosferica-altitud", "olla-express-tiempos"],
    },
    {
        "slug": "ecuacion-nernst-potencial",
        "titulo": "Calculadora de la ecuación de Nernst",
        "titulo_seo": "Calculadora de la ecuación de Nernst: potencial de un electrodo o de una pila según las concentraciones",
        "categoria": "ciencia",
        "descripcion": "Calcula con la ecuación de Nernst el potencial de un electrodo o de una pila fuera de las condiciones estándar, según las concentraciones y la temperatura.",
        "palabras": ["ecuacion de nernst", "calculadora nernst", "potencial de electrodo", "potencial de una pila", "fem pila concentraciones", "nernst 0.0592", "electroquimica potencial"],
        "intro": "Elige si calculas un electrodo (semirreacción de reducción) o una pila completa. Pon el potencial estándar, los electrones que se intercambian y las concentraciones (en mol/L) o el cociente de reacción.",
        "campos": [
            {"id": "m", "etiqueta": "Qué calculas", "tipo": "opciones", "valor": "elec", "opciones": [("elec", "Un electrodo (semirreacción de reducción)"), ("pila", "Una pila completa")]},
            {"id": "e0", "etiqueta": "Potencial estándar de reducción E°", "valor": 0.34, "unidad": "V", "paso": "any",
             "segun": {"m": {"pila": "Potencial estándar de la pila E°"}}},
            {"id": "n", "etiqueta": "Electrones intercambiados (n)", "valor": 2, "min": 1, "paso": 1},
            {"id": "ox", "etiqueta": "Concentración de la forma oxidada (por ejemplo Cu²⁺)", "valor": 0.01, "unidad": "mol/L", "paso": "any", "min": 0,
             "segun": {"m": {"pila": "Cociente de reacción Q (productos ÷ reactivos)"}}},
            {"id": "red", "etiqueta": "Concentración de la forma reducida (1 si es un metal o un sólido)", "valor": 1, "unidad": "mol/L", "paso": "any", "min": 0,
             "segun": {"m": {"pila": None}}},
            {"id": "t", "etiqueta": "Temperatura", "valor": 25, "unidad": "°C", "paso": "any"},
        ],
        "calculo": r"""
var R = 8.314462618, F = 96485.33212, T = +v.t + 273.15, n = Math.round(+v.n), e0 = +v.e0;
if (!(T > 0)) return "La temperatura tiene que estar por encima del cero absoluto.";
if (!(n >= 1)) return "Pon cuántos electrones se intercambian.";
if (!isFinite(e0)) return "Pon el potencial estándar.";
var f = R * T / (n * F), E, r;
if (v.m === "pila") {
  var q = +v.ox;
  if (!(q > 0)) return "El cociente de reacción tiene que ser mayor que 0.";
  E = e0 - f * Math.log(q);
  var dg = -n * F * E / 1000;
  r = [["Potencial de la pila E", E, "num"], ["¿Es espontánea?", E > 0 ? "Sí: la pila da corriente (E > 0)" : E < 0 ? "No: funciona al revés (E < 0)" : "Está en equilibrio (E = 0)", "texto"],
    ["Energía libre ΔG = −nFE (kJ/mol)", dg, "num"], ["Constante de equilibrio K", Math.exp(e0 / f).toExponential(3).replace(".", ",").replace("e+", " × 10^").replace("e-", " × 10^-"), "texto"]];
} else {
  var ox = +v.ox, red = +v.red;
  if (!(ox > 0 && red > 0)) return "Las concentraciones tienen que ser mayores que 0.";
  E = e0 + f * Math.log(ox / red);
  r = [["Potencial del electrodo E", E, "num"], ["Diferencia con el potencial estándar", E - e0, "num"]];
}
r.push(["Factor RT/nF (V)", f, "num"], ["Pendiente por década, 2,303·RT/nF (V)", f * Math.LN10, "num"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Los potenciales de las tablas son estándar: concentraciones de 1 mol/L, gases a 1 bar y 25 °C. La ecuación de Nernst corrige el potencial cuando las concentraciones son otras:</p>
<code class="formula">electrodo: E = E° + (RT ÷ nF) · ln([oxidada] ÷ [reducida])<br>pila: E = E° − (RT ÷ nF) · ln Q<br>a 25 °C: RT ÷ F = 0,025693 V, y 2,303 RT ÷ F = 0,05916 V<br>ΔG = −n·F·E · K = e^(nFE° ÷ RT)</code>
<p>R = 8,314 J/(mol·K), F = 96.485 C/mol y T es la temperatura en kelvin. Los sólidos y los metales puros cuentan como concentración 1.</p>
<h2>Ejemplo</h2>
<p>Un electrodo de cobre (Cu²⁺ + 2e⁻ → Cu, E° = 0,34 V) en una disolución 0,01 M de Cu²⁺ a 25 °C: E = 0,34 + 0,012847 × ln 0,01 = 0,34 − 0,0592 = <strong>0,281 V</strong>. En una pila Daniell (E° = 1,10 V) con Q = [Zn²⁺] ÷ [Cu²⁺] = 10, el potencial baja a 1,10 − 0,0296 = <strong>1,070 V</strong>.</p>
<h2>Cómo interpretarlo</h2>
<p>Cada vez que el cociente se multiplica por 10, el potencial cambia 0,0592 ÷ n voltios a 25 °C. Si E de la pila es positivo, la reacción ocurre sola tal como está escrita; cuando la pila se agota, Q llega a K y E baja a cero. Con disoluciones muy concentradas, la ecuación con concentraciones es solo aproximada, porque lo correcto sería usar actividades.</p>
""",
        "faq": [
            ("¿Qué es el cociente de reacción Q?", "El producto de las concentraciones de los productos dividido entre el de los reactivos, cada una elevada a su coeficiente. En la pila Daniell, Q = [Zn²⁺] ÷ [Cu²⁺]."),
            ("¿Por qué se usa 0,0592?", "Es 2,303 × RT ÷ F a 25 °C. Sirve para escribir la ecuación con logaritmos decimales: E = E° − (0,0592 ÷ n) · log Q."),
            ("¿Cómo sé cuántos electrones hay?", "Mira la semirreacción ajustada: en Cu²⁺ + 2e⁻ → Cu son 2. En una pila, n es el número de electrones de la reacción global ajustada."),
        ],
        "relacionadas": ["electrolisis-faraday", "ph-concentracion", "molaridad-disolucion", "constante-equilibrio-quimico-kc"],
    },
    {
        "slug": "constante-equilibrio-quimico-kc",
        "titulo": "Constante de equilibrio Kc y cociente de reacción Q",
        "titulo_seo": "Calculadora de la constante de equilibrio Kc y del cociente Q: hacia dónde se desplaza la reacción",
        "categoria": "ciencia",
        "descripcion": "Calcula la constante de equilibrio Kc de una reacción aA + bB ⇌ cC + dD con las concentraciones, o compara Q con Kc para saber hacia dónde se desplaza.",
        "palabras": ["constante de equilibrio", "calcular kc", "cociente de reaccion q", "kc quimica", "equilibrio quimico calculadora", "hacia donde se desplaza el equilibrio", "q vs k"],
        "intro": "Escribe la reacción como aA + bB ⇌ cC + dD con sus coeficientes. Si una sustancia no está, pon 0 en su coeficiente. Los sólidos y líquidos puros no cuentan: ponles coeficiente 0.",
        "campos": [
            {"id": "m", "etiqueta": "Qué quieres saber", "tipo": "opciones", "valor": "kc", "opciones": [("kc", "Kc a partir de las concentraciones en el equilibrio"), ("q", "Hacia dónde se desplaza: Q frente a Kc")]},
            {"id": "a", "etiqueta": "Coeficiente del reactivo A (a)", "valor": 1, "min": 0, "paso": "any"},
            {"id": "ca", "etiqueta": "Concentración de A", "valor": 0.5, "unidad": "mol/L", "min": 0, "paso": "any"},
            {"id": "b", "etiqueta": "Coeficiente del reactivo B (b)", "valor": 3, "min": 0, "paso": "any"},
            {"id": "cb", "etiqueta": "Concentración de B", "valor": 1.5, "unidad": "mol/L", "min": 0, "paso": "any"},
            {"id": "c", "etiqueta": "Coeficiente del producto C (c)", "valor": 2, "min": 0, "paso": "any"},
            {"id": "cc", "etiqueta": "Concentración de C", "valor": 0.2, "unidad": "mol/L", "min": 0, "paso": "any"},
            {"id": "d", "etiqueta": "Coeficiente del producto D (d)", "valor": 0, "min": 0, "paso": "any"},
            {"id": "cd", "etiqueta": "Concentración de D", "valor": 1, "unidad": "mol/L", "min": 0, "paso": "any"},
            {"id": "k", "etiqueta": "Kc conocida de la reacción", "valor": 0.05, "min": 0, "paso": "any",
             "segun": {"m": {"kc": None}}},
        ],
        "calculo": r"""
var sp = [[+v.a, +v.ca, "A"], [+v.b, +v.cb, "B"], [+v.c, +v.cc, "C"], [+v.d, +v.cd, "D"]], num = 1, den = 1, i;
for (i = 0; i < 4; i++) {
  if (!(sp[i][0] >= 0)) return "Los coeficientes no pueden ser negativos.";
  if (sp[i][0] > 0 && !(sp[i][1] > 0)) return "La concentración de " + sp[i][2] + " tiene que ser mayor que 0 (o pon su coeficiente a 0).";
}
if (!(sp[0][0] + sp[1][0] > 0 && sp[2][0] + sp[3][0] > 0)) return "Hace falta al menos un reactivo y un producto con coeficiente mayor que 0.";
for (i = 0; i < 2; i++) if (sp[i][0] > 0) den *= Math.pow(sp[i][1], sp[i][0]);
for (i = 2; i < 4; i++) if (sp[i][0] > 0) num *= Math.pow(sp[i][1], sp[i][0]);
var q = num / den, dn = sp[2][0] + sp[3][0] - sp[0][0] - sp[1][0];
var f = function (x) { return (x >= 1e6 || x < 1e-3) ? x.toExponential(3).replace(".", ",").replace("e+", " × 10^").replace("e-", " × 10^-") : x.toLocaleString("es-ES", { maximumSignificantDigits: 4 }); };
if (v.m === "kc") {
  return [["Kc", f(q), "texto"], ["Producto de los productos", f(num), "texto"], ["Producto de los reactivos", f(den), "texto"],
    ["Hacia dónde está el equilibrio", q > 1000 ? "Muy desplazado hacia los productos" : q < 0.001 ? "Muy desplazado hacia los reactivos" : q >= 1 ? "Favorece algo más a los productos" : "Favorece algo más a los reactivos", "texto"],
    ["Cambio de moles de gas Δn (si todos son gases)", dn, "num"]];
}
var k = +v.k;
if (!(k > 0)) return "Pon la Kc de la reacción.";
var rel = Math.abs(q - k) / k < 1e-9 ? "Q = Kc: ya está en equilibrio" : q < k ? "Q < Kc: avanza hacia la derecha (se forman más productos)" : "Q > Kc: avanza hacia la izquierda (se forman más reactivos)";
return [["Cociente de reacción Q", f(q), "texto"], ["Kc", f(k), "texto"], ["Hacia dónde se desplaza", rel, "texto"], ["Q ÷ Kc", q / k, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para una reacción reversible aA + bB ⇌ cC + dD, la ley de acción de masas dice que en el equilibrio se cumple:</p>
<code class="formula">Kc = [C]^c · [D]^d ÷ ([A]^a · [B]^b)<br>Q se calcula igual, pero con las concentraciones de ese momento<br>Q &lt; Kc → avanza hacia los productos · Q &gt; Kc → avanza hacia los reactivos</code>
<p>Las concentraciones van en mol/L. Los sólidos y los líquidos puros (como el agua cuando es el disolvente) no aparecen en la expresión.</p>
<h2>Ejemplo</h2>
<p>En la síntesis del amoniaco, N₂ + 3H₂ ⇌ 2NH₃, con [N₂] = 0,5, [H₂] = 1,5 y [NH₃] = 0,2 mol/L en el equilibrio: Kc = 0,2² ÷ (0,5 × 1,5³) = 0,04 ÷ 1,6875 = <strong>0,0237</strong>. Si la Kc a esa temperatura fuera 0,05, esas mismas concentraciones darían Q = 0,0237 &lt; Kc: la reacción seguiría formando amoniaco.</p>
<h2>Cómo interpretarlo</h2>
<p>Una Kc muy grande indica que en el equilibrio casi todo son productos; una muy pequeña, que casi no reaccionan. Kc solo cambia con la temperatura: si añades reactivo o quitas producto, cambia Q y el sistema se mueve hasta volver a Q = Kc (principio de Le Châtelier). Si todas las sustancias son gases, Kp = Kc·(RT)^Δn.</p>
""",
        "faq": [
            ("¿Kc tiene unidades?", "Formalmente es adimensional, porque se usan concentraciones divididas entre la de referencia (1 mol/L). Algunos libros le ponen unidades de (mol/L)^Δn."),
            ("¿Qué pasa si una sustancia es sólida?", "No entra en Kc ni en Q. En esta calculadora, pon su coeficiente a 0."),
            ("¿La Kc depende de cómo escriba la reacción?", "Sí. Si inviertes la reacción, la nueva Kc es 1 ÷ Kc; si multiplicas los coeficientes por 2, la Kc se eleva al cuadrado."),
        ],
        "relacionadas": ["ecuacion-nernst-potencial", "rendimiento-reaccion-quimica", "molaridad-disolucion"],
    },
    {
        "slug": "normalidad-disolucion-equivalentes",
        "titulo": "Calculadora de la normalidad de una disolución",
        "titulo_seo": "Calculadora de normalidad (N): equivalentes, peso equivalente y molaridad de una disolución",
        "categoria": "ciencia",
        "descripcion": "Calcula la normalidad de una disolución a partir de la masa de soluto, la masa molar, los equivalentes por mol y el volumen. Da también la molaridad.",
        "palabras": ["normalidad", "calcular normalidad", "normalidad quimica", "peso equivalente", "equivalentes gramo", "normalidad y molaridad", "disolucion 1n"],
        "intro": "Pon la masa de soluto, su masa molar, cuántos equivalentes tiene cada mol (H⁺ que cede un ácido, OH⁻ de una base, carga de los iones de una sal o electrones en una redox) y el volumen final de la disolución.",
        "campos": [
            {"id": "g", "etiqueta": "Masa de soluto", "valor": 4.9, "unidad": "g", "min": 0, "paso": "any"},
            {"id": "mm", "etiqueta": "Masa molar del soluto", "valor": 98.08, "unidad": "g/mol", "min": 0, "paso": "any"},
            {"id": "eq", "etiqueta": "Equivalentes por mol", "valor": 2, "min": 0, "paso": "any"},
            {"id": "vol", "etiqueta": "Volumen de la disolución", "valor": 500, "unidad": "mL", "min": 0, "paso": "any"},
        ],
        "calculo": r"""
var g = +v.g, mm = +v.mm, eq = +v.eq, L = +v.vol / 1000;
if (!(g > 0)) return "Pon la masa de soluto.";
if (!(mm > 0)) return "Pon la masa molar.";
if (!(eq > 0)) return "Pon los equivalentes por mol (por ejemplo, 2 para el H₂SO₄).";
if (!(L > 0)) return "Pon el volumen de la disolución.";
var mol = g / mm, pe = mm / eq, neq = g / pe;
return [["Normalidad", neq / L, "num"], ["Molaridad", mol / L, "num"], ["Equivalentes de soluto", neq, "num"],
  ["Peso equivalente (g/eq)", pe, "num"], ["Moles de soluto", mol, "num"], ["Gramos por litro", g / L, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La normalidad cuenta los equivalentes de soluto por litro de disolución. Un equivalente es la cantidad que cede o acepta un mol de H⁺, de OH⁻, de carga o de electrones, según la reacción:</p>
<code class="formula">peso equivalente = masa molar ÷ equivalentes por mol<br>equivalentes = masa ÷ peso equivalente<br>N = equivalentes ÷ litros de disolución = M × equivalentes por mol</code>
<h2>Ejemplo</h2>
<p>Disuelves 4,9 g de ácido sulfúrico (H₂SO₄, 98,08 g/mol, cede 2 H⁺) hasta 500 mL. Son 0,04996 mol, así que la molaridad es 0,0999 M. El peso equivalente es 49,04 g/eq, hay 0,0999 equivalentes y la normalidad sale <strong>0,1998 N</strong>, el doble que la molaridad.</p>
<h2>Cómo interpretarlo</h2>
<p>La normalidad se usa sobre todo en valoraciones, porque en el punto de equivalencia se cumple N₁·V₁ = N₂·V₂ sin preocuparse de los coeficientes. El inconveniente es que depende de la reacción: el permanganato potásico, por ejemplo, tiene 5 equivalentes por mol en medio ácido y 3 en medio neutro. Por eso la IUPAC recomienda usar la molaridad e indicar la reacción.</p>
""",
        "faq": [
            ("¿Cuántos equivalentes tiene cada sustancia?", "En ácidos, los H⁺ que pueden ceder (HCl 1, H₂SO₄ 2, H₃PO₄ hasta 3); en bases, los OH⁻ (NaOH 1, Ca(OH)₂ 2); en sales, la carga total de un tipo de ion (Na₂SO₄, 2); en redox, los electrones que gana o pierde cada mol."),
            ("¿Qué diferencia hay entre normalidad y molaridad?", "La molaridad cuenta moles por litro y la normalidad, equivalentes por litro. Para el HCl o el NaOH coinciden; para el H₂SO₄, la normalidad es el doble."),
            ("¿El volumen es el del agua que añado?", "No: es el volumen final de la disolución, con el soluto ya disuelto. Se enrasa en un matraz aforado."),
        ],
        "relacionadas": ["molaridad-disolucion", "titulacion-acido-base", "masa-molar", "molalidad-fraccion-molar"],
    },
    {
        "slug": "energia-libre-gibbs-espontaneidad",
        "titulo": "Calculadora de la energía libre de Gibbs (ΔG = ΔH − TΔS)",
        "titulo_seo": "Calculadora de la energía libre de Gibbs: ΔG, espontaneidad y temperatura de cambio",
        "categoria": "ciencia",
        "descripcion": "Calcula la energía libre de Gibbs ΔG = ΔH − TΔS, si la reacción es espontánea, a qué temperatura cambia y la constante de equilibrio K.",
        "palabras": ["energia libre de gibbs", "delta g", "dg = dh - tds", "espontaneidad reaccion", "calcular gibbs", "temperatura espontanea", "gibbs constante de equilibrio", "entalpia entropia"],
        "intro": "Pon la variación de entalpía (ΔH) en kJ/mol, la de entropía (ΔS) en J/(mol·K) y la temperatura. Verás ΔG, si la reacción es espontánea y a partir de qué temperatura deja de serlo o empieza a serlo.",
        "campos": [
            {"id": "h", "etiqueta": "Variación de entalpía ΔH", "valor": 178, "paso": "any", "unidad": "kJ/mol"},
            {"id": "s", "etiqueta": "Variación de entropía ΔS", "valor": 160.6, "paso": "any", "unidad": "J/(mol·K)"},
            {"id": "u", "etiqueta": "Unidad de la temperatura", "tipo": "opciones", "valor": "c", "opciones": [("c", "Grados Celsius (°C)"), ("k", "Kelvin (K)")]},
            {"id": "t", "etiqueta": "Temperatura", "valor": 25, "paso": "any", "unidad": "°C o K"},
        ],
        "calculo": r"""
var H = +v.h, S = +v.s, T = v.u === "c" ? +v.t + 273.15 : +v.t, R = 8.314462618;
if (!isFinite(H) || !isFinite(S)) return "Pon ΔH y ΔS.";
if (!(T > 0)) return "La temperatura absoluta tiene que ser mayor que 0 K.";
var G = H - T * S / 1000;
var esp = G < 0 ? "Sí, es espontánea a esa temperatura (ΔG < 0)" : G > 0 ? "No es espontánea a esa temperatura (ΔG > 0); la inversa sí lo es" : "Está en equilibrio (ΔG = 0)";
var tipo;
if (H < 0 && S > 0) tipo = "Espontánea a cualquier temperatura (ΔH < 0 y ΔS > 0)";
else if (H > 0 && S < 0) tipo = "No espontánea a ninguna temperatura (ΔH > 0 y ΔS < 0)";
else if (H < 0 && S < 0) tipo = "Espontánea solo por debajo de la temperatura de cambio";
else if (H > 0 && S > 0) tipo = "Espontánea solo por encima de la temperatura de cambio";
else tipo = "Depende solo del término que no es cero";
var r = [["ΔG", G, "num"], ["¿Es espontánea?", esp, "texto"], ["Comportamiento con la temperatura", tipo, "texto"], ["Término TΔS (kJ/mol)", T * S / 1000, "num"], ["Temperatura usada (K)", T, "num"]];
if (H !== 0 && S !== 0 && H * S > 0) { var Tc = H * 1000 / S; r.push(["Temperatura de cambio (K)", Tc, "num"], ["Temperatura de cambio (°C)", Tc - 273.15, "num"]); }
var lnK = -G * 1000 / (R * T);
var lg = lnK / Math.LN10;
if (lg > -3 && lg < 6) r.push(["Constante de equilibrio K", Math.exp(lnK), "num"]);
else { var ex = Math.floor(lg), man = Math.pow(10, lg - ex); if (man >= 9.995) { man = 1; ex++; } r.push(["Constante de equilibrio K", man.toFixed(2).replace(".", ",") + " × 10^" + ex, "texto"]); }
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La energía libre de Gibbs combina la entalpía y la entropía de una reacción para decir si ocurre por sí sola a presión y temperatura constantes:</p>
<code class="formula">ΔG = ΔH − T · ΔS<br>T en kelvin (K = °C + 273,15); ΔS se pasa de J a kJ dividiendo entre 1.000<br>temperatura de cambio (ΔG = 0): T = ΔH ÷ ΔS<br>constante de equilibrio: K = e^(−ΔG ÷ (R · T)), con R = 8,314 J/(mol·K)</code>
<p>Con ΔH y ΔS estándar, el resultado es ΔG° y la constante es la de equilibrio estándar. Se supone que ΔH y ΔS casi no cambian con la temperatura, lo que es una buena aproximación en rangos moderados.</p>
<h2>Ejemplo</h2>
<p>La descomposición de la caliza (CaCO₃ → CaO + CO₂) tiene ΔH ≈ +178 kJ/mol y ΔS ≈ +160,6 J/(mol·K). A 25 °C (298,15 K), ΔG = 178 − 298,15 × 0,1606 = <strong>+130,1 kJ/mol</strong>: no es espontánea y K sale 1,60 × 10^-23. La temperatura de cambio es 178.000 ÷ 160,6 = <strong>1.108 K</strong>, unos 835 °C, por eso los hornos de cal trabajan por encima de esa temperatura.</p>
<h2>Cómo interpretarlo</h2>
<p>ΔG negativo indica que la reacción es espontánea (favorable termodinámicamente), aunque puede ser muy lenta: la termodinámica no dice nada de la velocidad. ΔG positivo indica que la reacción inversa es la espontánea. Cuanto más negativo es ΔG, mayor es K y más desplazado está el equilibrio hacia los productos.</p>
""",
        "faq": [
            ("¿Espontánea quiere decir rápida?", "No. El diamante se convierte en grafito de forma espontánea, pero tan despacio que no se nota. La velocidad depende de la energía de activación, no de ΔG."),
            ("¿Por qué hay que pasar la entropía a kJ?", "Porque la entropía se suele dar en J/(mol·K) y la entalpía en kJ/mol. Si no se divide ΔS entre 1.000, el término TΔS sale mil veces más grande."),
            ("¿Qué pasa si ΔH y ΔS tienen el mismo signo?", "Que la espontaneidad depende de la temperatura. Si los dos son positivos, la reacción es espontánea por encima de T = ΔH ÷ ΔS; si los dos son negativos, por debajo."),
        ],
        "relacionadas": ["ley-de-hess-entalpia", "constante-equilibrio-quimico-kc", "ecuacion-nernst-potencial", "ley-gases-ideales"],
    },
    {
        "slug": "vida-media-reaccion-primer-orden",
        "titulo": "Calculadora de cinética de primer orden y vida media",
        "titulo_seo": "Calculadora de reacciones de primer orden: concentración que queda, constante k y vida media",
        "categoria": "ciencia",
        "descripcion": "Calcula cuánto reactivo queda en una reacción de primer orden, la constante de velocidad k y la vida media t½, o k a partir de dos medidas.",
        "palabras": ["reaccion de primer orden", "vida media reaccion", "cinetica primer orden", "constante de velocidad", "ln a = ln a0 - kt", "t1/2 = ln2/k", "calcular vida media", "cinetica quimica"],
        "intro": "Elige qué sabes: la constante k, la vida media o dos medidas de la concentración. Usa la misma unidad de tiempo en todos los campos (segundos, minutos, horas…); los resultados salen en esa misma unidad.",
        "campos": [
            {"id": "m", "etiqueta": "Qué conoces", "tipo": "opciones", "valor": "k",
             "opciones": [("k", "La constante de velocidad k"), ("vm", "La vida media t½"), ("medir", "Dos medidas: concentración inicial y la que queda")]},
            {"id": "a0", "etiqueta": "Concentración o cantidad inicial [A]₀", "valor": 0.5, "paso": "any", "min": 0, "unidad": "mol/L, g, %…"},
            {"id": "a", "etiqueta": "Concentración o cantidad que queda [A]", "valor": 0.1, "paso": "any", "min": 0, "unidad": "misma unidad",
             "segun": {"m": {"k": None, "vm": None}}},
            {"id": "kv", "etiqueta": "Constante de velocidad k", "valor": 0.0231, "paso": "any", "min": 0, "unidad": "1/unidad de tiempo",
             "segun": {"m": {"vm": "Vida media t½", "medir": None}}},
            {"id": "t", "etiqueta": "Tiempo transcurrido", "valor": 60, "paso": "any", "min": 0, "unidad": "s, min, h…"},
        ],
        "calculo": r"""
function g(x) { if (x === 0) return "0"; var a = Math.abs(x); var s = (a >= 0.001 && a < 1e6) ? String(+x.toPrecision(4)) : x.toExponential(3).replace(/e\+?/, " × 10^"); return s.replace(".", ","); }
var a0 = +v.a0, t = +v.t, k, a;
if (!(a0 > 0)) return "Pon la concentración inicial.";
if (!(t >= 0)) return "Pon el tiempo transcurrido.";
if (v.m === "medir") {
  a = +v.a;
  if (!(a > 0)) return "Pon la concentración que queda.";
  if (a >= a0) return "La concentración que queda tiene que ser menor que la inicial.";
  if (!(t > 0)) return "El tiempo tiene que ser mayor que 0.";
  k = Math.log(a0 / a) / t;
} else {
  var x = +v.kv;
  if (!(x > 0)) return v.m === "k" ? "Pon la constante k." : "Pon la vida media.";
  k = v.m === "k" ? x : Math.LN2 / x;
  a = a0 * Math.exp(-k * t);
}
var vm = Math.LN2 / k;
return [["Concentración o cantidad que queda", g(a), "texto"], ["Porcentaje que queda", a / a0 * 100, "pct"], ["Porcentaje que ha reaccionado", (1 - a / a0) * 100, "pct"],
  ["Constante de velocidad k", g(k), "texto"], ["Vida media t½", g(vm), "texto"], ["Vidas medias transcurridas", t / vm, "num"],
  ["Tiempo para que quede el 10 %", g(Math.log(10) / k), "texto"], ["Tiempo para que quede el 1 %", g(Math.log(100) / k), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>En una reacción de primer orden, la velocidad es proporcional a la concentración del reactivo, así que en cada intervalo de tiempo reacciona siempre la misma fracción:</p>
<code class="formula">[A] = [A]₀ · e^(−k · t)<br>ln([A]₀ ÷ [A]) = k · t → k = ln([A]₀ ÷ [A]) ÷ t<br>vida media: t½ = ln 2 ÷ k ≈ 0,693 ÷ k</code>
<p>La vida media no depende de la concentración inicial: cada t½, queda la mitad de lo que había. Es la misma ley que sigue la desintegración radiactiva y la eliminación de muchos fármacos.</p>
<h2>Ejemplo</h2>
<p>La descomposición del N₂O₅ a cierta temperatura tiene k = 0,0231 por minuto. Su vida media es 0,693 ÷ 0,0231 = <strong>30 minutos</strong>. Si partes de 0,5 mol/L, tras 60 minutos (dos vidas medias) quedan 0,5 × e^(−0,0231 × 60) = <strong>0,125 mol/L</strong>, un 25 %.</p>
<h2>Cómo interpretarlo</h2>
<p>Para saber si una reacción es de primer orden, representa ln[A] frente al tiempo: si sale una recta, lo es, y su pendiente es −k. Con dos medidas puedes estimar k, pero es mejor usar varias. Las unidades de k son la inversa del tiempo (s⁻¹, min⁻¹…), y el tiempo que pongas tiene que ir en esa misma unidad.</p>
""",
        "faq": [
            ("¿Por qué la vida media no depende de la concentración?", "Porque en primer orden reacciona siempre la misma fracción por unidad de tiempo. Pasar de 1 a 0,5 cuesta lo mismo que pasar de 0,1 a 0,05."),
            ("¿Y si la reacción es de segundo orden?", "Entonces la vida media sí depende de la concentración (t½ = 1 ÷ (k · [A]₀)) y esta calculadora no sirve. Comprueba el orden con datos experimentales."),
            ("¿Puedo usar masas o porcentajes en lugar de concentraciones?", "Sí, siempre que la cantidad inicial y la final estén en la misma unidad: la fórmula solo usa su cociente."),
        ],
        "relacionadas": ["desintegracion-radiactiva", "ley-arrhenius-energia-activacion", "constante-equilibrio-quimico-kc", "molaridad-disolucion"],
    },
    {
        "slug": "ley-arrhenius-energia-activacion",
        "titulo": "Calculadora de la ecuación de Arrhenius",
        "titulo_seo": "Calculadora de la ecuación de Arrhenius: energía de activación y constante de velocidad a otra temperatura",
        "categoria": "ciencia",
        "descripcion": "Calcula la energía de activación a partir de dos constantes de velocidad, o la constante a otra temperatura con la ecuación de Arrhenius.",
        "palabras": ["ecuacion de arrhenius", "energia de activacion", "calcular energia de activacion", "arrhenius dos temperaturas", "constante de velocidad temperatura", "factor preexponencial", "ln k2/k1"],
        "intro": "Elige qué quieres calcular. Pon las temperaturas en grados Celsius y las constantes de velocidad en la misma unidad. La energía de activación va en kJ/mol.",
        "campos": [
            {"id": "m", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "ea",
             "opciones": [("ea", "La energía de activación (conozco k a dos temperaturas)"), ("k2", "La constante k a otra temperatura (conozco la energía de activación)")]},
            {"id": "t1", "etiqueta": "Temperatura 1", "valor": 25, "paso": "any", "unidad": "°C"},
            {"id": "k1", "etiqueta": "Constante de velocidad a la temperatura 1", "valor": 0.0012, "paso": "any", "min": 0},
            {"id": "t2", "etiqueta": "Temperatura 2", "valor": 45, "paso": "any", "unidad": "°C"},
            {"id": "k2", "etiqueta": "Constante de velocidad a la temperatura 2", "valor": 0.0048, "paso": "any", "min": 0,
             "segun": {"m": {"k2": None}}},
            {"id": "ea", "etiqueta": "Energía de activación", "valor": 50, "paso": "any", "min": 0, "unidad": "kJ/mol",
             "segun": {"m": {"ea": None}}},
        ],
        "calculo": r"""
function g(x) { if (x === 0) return "0"; var a = Math.abs(x); var s = (a >= 0.001 && a < 1e6) ? String(+x.toPrecision(4)) : x.toExponential(3).replace(/e\+?/, " × 10^"); return s.replace(".", ","); }
var R = 8.314462618, T1 = +v.t1 + 273.15, T2 = +v.t2 + 273.15, k1 = +v.k1, k2, Ea;
if (!(T1 > 0 && T2 > 0)) return "Las temperaturas tienen que estar por encima del cero absoluto (−273,15 °C).";
if (T1 === T2) return "Las dos temperaturas tienen que ser distintas.";
if (!(k1 > 0)) return "Pon la constante de velocidad a la temperatura 1.";
if (v.m === "ea") {
  k2 = +v.k2;
  if (!(k2 > 0)) return "Pon la constante de velocidad a la temperatura 2.";
  Ea = R * Math.log(k2 / k1) / (1 / T1 - 1 / T2);
} else {
  Ea = +v.ea * 1000;
  if (!(Ea >= 0)) return "Pon la energía de activación.";
  k2 = k1 * Math.exp(-Ea / R * (1 / T2 - 1 / T1));
}
var A = k1 * Math.exp(Ea / (R * T1)), q = k2 / k1, q10 = Math.pow(q, 10 / (T2 - T1));
var r = [];
if (v.m === "ea") r.push(["Energía de activación (kJ/mol)", Ea / 1000, "num"]); else r.push(["Constante de velocidad a la temperatura 2", g(k2), "texto"]);
r.push(["Cuántas veces cambia la velocidad (k2 ÷ k1)", q, "num"], ["Factor por cada 10 °C (Q10)", q10, "num"], ["Factor preexponencial A", g(A), "texto"]);
if (v.m === "ea") r.push(["Constante de velocidad a la temperatura 2", g(k2), "texto"]); else r.push(["Energía de activación (kJ/mol)", Ea / 1000, "num"]);
if (Ea < 0) r.push(["Aviso", "La energía de activación sale negativa: la velocidad baja al subir la temperatura, algo poco habitual", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La ecuación de Arrhenius relaciona la constante de velocidad de una reacción con la temperatura:</p>
<code class="formula">k = A · e^(−Ea ÷ (R · T))<br>con dos temperaturas: ln(k2 ÷ k1) = (Ea ÷ R) · (1 ÷ T1 − 1 ÷ T2)<br>Ea = R · ln(k2 ÷ k1) ÷ (1 ÷ T1 − 1 ÷ T2)<br>R = 8,314 J/(mol·K); T en kelvin (°C + 273,15)</code>
<p>A es el factor preexponencial (frecuencia de choques con la orientación adecuada) y tiene las mismas unidades que k.</p>
<h2>Ejemplo</h2>
<p>Una reacción tiene k = 0,0012 s⁻¹ a 25 °C y k = 0,0048 s⁻¹ a 45 °C: va 4 veces más rápida. Su energía de activación es 8,314 × ln 4 ÷ (1/298,15 − 1/318,15) = <strong>54,7 kJ/mol</strong>, y la velocidad se multiplica por 2 por cada 10 °C.</p>
<h2>Cómo interpretarlo</h2>
<p>Cuanto mayor es la energía de activación, más sensible es la reacción a la temperatura. La regla práctica de que «la velocidad se duplica cada 10 °C» corresponde a energías de activación de unos 50 kJ/mol cerca de la temperatura ambiente. Un catalizador reduce Ea y acelera la reacción sin cambiar el equilibrio. Para un valor más fiable, mide k a varias temperaturas y ajusta una recta de ln k frente a 1/T: su pendiente es −Ea/R.</p>
""",
        "faq": [
            ("¿En qué unidades pongo las constantes?", "En las que quieras, siempre que las dos estén en la misma unidad. La energía de activación solo depende de su cociente."),
            ("¿Por qué la temperatura tiene que ir en kelvin?", "Porque la ecuación usa 1/T y en Celsius el cero no es el cero absoluto. La calculadora pasa los grados Celsius a kelvin sumando 273,15."),
            ("¿Sirve para cualquier reacción?", "Funciona bien para la mayoría de reacciones en un rango moderado de temperaturas. En reacciones enzimáticas, por encima de cierta temperatura la enzima se desnaturaliza y la velocidad cae."),
        ],
        "relacionadas": ["vida-media-reaccion-primer-orden", "energia-libre-gibbs-espontaneidad", "ley-de-hess-entalpia", "ley-gases-ideales"],
    },
    {
        "slug": "clausius-clapeyron-presion-vapor",
        "titulo": "Calculadora de la ecuación de Clausius-Clapeyron",
        "titulo_seo": "Ecuación de Clausius-Clapeyron: presión de vapor a otra temperatura o entalpía de vaporización",
        "categoria": "ciencia",
        "descripcion": "Calcula con la ecuación de Clausius-Clapeyron la presión de vapor de un líquido a otra temperatura, o su entalpía de vaporización a partir de dos medidas.",
        "palabras": ["clausius clapeyron", "ecuacion de clausius clapeyron", "calcular presion de vapor", "entalpia de vaporizacion", "presion de vapor temperatura", "clausius clapeyron calculadora", "calor de vaporizacion"],
        "intro": "Elige qué quieres calcular. Pon una presión de vapor conocida con su temperatura (por ejemplo, el punto de ebullición a 1 atm) y la otra temperatura, o dos medidas de presión y temperatura.",
        "campos": [
            {"id": "m", "etiqueta": "Qué quieres calcular", "tipo": "opciones", "valor": "p2",
             "opciones": [("p2", "La presión de vapor a otra temperatura"), ("h", "La entalpía de vaporización con dos medidas")]},
            {"id": "p1", "etiqueta": "Presión de vapor conocida", "valor": 101.325, "paso": "any", "min": 0, "unidad": "kPa"},
            {"id": "t1", "etiqueta": "Temperatura de esa presión", "valor": 100, "paso": "any", "unidad": "°C"},
            {"id": "t2", "etiqueta": "Otra temperatura", "valor": 80, "paso": "any", "unidad": "°C"},
            {"id": "h", "etiqueta": "Entalpía de vaporización", "valor": 40.66, "paso": "any", "min": 0, "unidad": "kJ/mol",
             "segun": {"m": {"h": None}}, "ayuda": "Agua: 40,66 kJ/mol en su punto de ebullición. Etanol: unos 38,6. Acetona: unos 29,1."},
            {"id": "p2", "etiqueta": "Presión de vapor a la otra temperatura", "valor": 47.4, "paso": "any", "min": 0, "unidad": "kPa",
             "segun": {"m": {"p2": None}}},
        ],
        "calculo": r"""
var R = 8.314462618, T1 = +v.t1 + 273.15, T2 = +v.t2 + 273.15, p1 = +v.p1;
if (!(T1 > 0 && T2 > 0)) return "Las temperaturas tienen que estar por encima del cero absoluto (−273,15 °C).";
if (!(p1 > 0)) return "Pon la presión de vapor conocida.";
if (T1 === T2) return "Las dos temperaturas tienen que ser distintas.";
if (v.m === "h") {
  var p2 = +v.p2;
  if (!(p2 > 0)) return "Pon la presión de vapor a la otra temperatura.";
  var H = -R * Math.log(p2 / p1) / (1 / T2 - 1 / T1) / 1000;
  var Tb = 1 / (1 / T1 - R * Math.log(101.325 / p1) / (H * 1000)) - 273.15;
  return [["Entalpía de vaporización (kJ/mol)", H, "num"], ["Punto de ebullición estimado a 1 atm (°C)", Tb, "num"],
    ["Cociente de presiones P₂ ÷ P₁", p2 / p1, "num"]];
}
var h = +v.h * 1000;
if (!(h > 0)) return "Pon la entalpía de vaporización.";
var P2 = p1 * Math.exp(-h / R * (1 / T2 - 1 / T1));
return [["Presión de vapor a " + (+v.t2) + " °C (kPa)", P2, "num"], ["En milímetros de mercurio (mmHg)", P2 * 760 / 101.325, "num"],
  ["En atmósferas", P2 / 101.325, "num"], ["Cociente de presiones P₂ ÷ P₁", P2 / p1, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La ecuación de Clausius-Clapeyron relaciona la presión de vapor de un líquido con la temperatura, suponiendo que la entalpía de vaporización es constante y que el vapor se comporta como un gas ideal:</p>
<code class="formula">ln(P₂ ÷ P₁) = −ΔHvap ÷ R × (1 ÷ T₂ − 1 ÷ T₁)</code>
<p>Las temperaturas van en kelvin (°C + 273,15), R = 8,314 J/(mol·K) y ΔHvap en J/mol. Despejando se obtiene P₂ o, si conoces dos presiones, ΔHvap = −R × ln(P₂ ÷ P₁) ÷ (1 ÷ T₂ − 1 ÷ T₁).</p>
<h2>Ejemplo</h2>
<p>El agua hierve a 100 °C con 101,325 kPa y su ΔHvap es 40,66 kJ/mol. A 80 °C: ln(P₂ ÷ 101,325) = −40.660 ÷ 8,314 × (1 ÷ 353,15 − 1 ÷ 373,15) = −0,742, así que P₂ = <strong>48,2 kPa</strong>. El valor medido es 47,4 kPa: la ecuación acierta con un error de un 2 %.</p>
<h2>Cómo interpretarlo</h2>
<p>La presión de vapor crece casi exponencialmente con la temperatura. Un líquido hierve cuando su presión de vapor iguala la presión exterior: por eso en la montaña el agua hierve antes. La aproximación es buena en intervalos de unas decenas de grados; lejos de las temperaturas de partida la ΔHvap cambia y conviene usar la ecuación de Antoine con datos tabulados.</p>
""",
        "faq": [
            ("¿Por qué las temperaturas van en kelvin?", "Porque la ecuación usa 1 ÷ T y solo tiene sentido con la temperatura absoluta. La calculadora convierte los °C a kelvin por ti."),
            ("¿Qué entalpía de vaporización uso?", "La de tu líquido cerca de las temperaturas que comparas. Para el agua, 40,66 kJ/mol a 100 °C; a 25 °C es algo mayor, unos 44 kJ/mol."),
            ("¿Sirve para la sublimación?", "Sí, con la entalpía de sublimación en lugar de la de vaporización y la presión de vapor del sólido."),
        ],
        "relacionadas": ["presion-vapor-agua-temperatura", "temperatura-ebullicion-agua-altitud", "ley-gases-ideales", "ley-arrhenius-energia-activacion"],
    },
    {
        "slug": "ley-raoult-presion-vapor-disolucion",
        "titulo": "Calculadora de la ley de Raoult",
        "titulo_seo": "Ley de Raoult: presión de vapor de una disolución según la fracción molar",
        "categoria": "ciencia",
        "descripcion": "Calcula con la ley de Raoult la presión de vapor de una disolución con un soluto no volátil, o de una mezcla de dos líquidos y la composición del vapor.",
        "palabras": ["ley de raoult", "presion de vapor disolucion", "raoult calculadora", "descenso presion de vapor", "fraccion molar presion de vapor", "mezcla benceno tolueno", "presion parcial raoult"],
        "intro": "Elige el tipo de disolución. Pon la presión de vapor del líquido puro a la temperatura de trabajo y las cantidades en moles o la fracción molar.",
        "campos": [
            {"id": "m", "etiqueta": "Tipo de disolución", "tipo": "opciones", "valor": "nv",
             "opciones": [("nv", "Disolvente con un soluto no volátil (sal, azúcar…)"), ("dos", "Mezcla de dos líquidos volátiles")]},
            {"id": "pa", "etiqueta": "Presión de vapor del disolvente puro", "valor": 3.169, "paso": "any", "min": 0, "unidad": "kPa",
             "segun": {"m": {"dos": "Presión de vapor del líquido A puro"}}, "ayuda": "Agua: 3,169 kPa a 25 °C y 101,3 kPa a 100 °C."},
            {"id": "na", "etiqueta": "Moles de disolvente", "valor": 55.51, "paso": "any", "min": 0, "unidad": "mol",
             "segun": {"m": {"dos": None}}, "ayuda": "1 kg de agua son 55,51 mol."},
            {"id": "ns", "etiqueta": "Moles de partículas de soluto", "valor": 1, "paso": "any", "min": 0, "unidad": "mol",
             "segun": {"m": {"dos": None}}, "ayuda": "Una sal que se disocia cuenta por cada ion: 1 mol de NaCl son unos 2 mol de partículas."},
            {"id": "pb", "etiqueta": "Presión de vapor del líquido B puro", "valor": 3.79, "paso": "any", "min": 0, "unidad": "kPa",
             "segun": {"m": {"nv": None}}},
            {"id": "xa", "etiqueta": "Fracción molar del líquido A en el líquido", "valor": 0.5, "paso": "any", "min": 0, "max": 1,
             "segun": {"m": {"nv": None}}},
        ],
        "calculo": r"""
var pa = +v.pa;
if (!(pa > 0)) return "Pon la presión de vapor del líquido puro.";
if (v.m === "dos") {
  var pb = +v.pb, xa = +v.xa;
  if (!(pb > 0)) return "Pon la presión de vapor del líquido B puro.";
  if (!(xa >= 0 && xa <= 1)) return "La fracción molar tiene que estar entre 0 y 1.";
  var ppa = xa * pa, ppb = (1 - xa) * pb, P = ppa + ppb;
  return [["Presión de vapor de la mezcla (kPa)", P, "num"], ["Presión parcial de A (kPa)", ppa, "num"], ["Presión parcial de B (kPa)", ppb, "num"],
    ["Fracción molar de A en el vapor", ppa / P, "num"], ["Fracción molar de B en el vapor", ppb / P, "num"]];
}
var na = +v.na, ns = +v.ns;
if (!(na > 0)) return "Pon los moles de disolvente.";
if (!(ns >= 0)) return "Los moles de soluto no pueden ser negativos.";
var x = na / (na + ns), P1 = x * pa;
return [["Presión de vapor de la disolución (kPa)", P1, "num"], ["Fracción molar del disolvente", x, "num"],
  ["Descenso de la presión de vapor (kPa)", pa - P1, "num"], ["Descenso relativo", (pa - P1) / pa * 100, "pct"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La ley de Raoult dice que, en una disolución ideal, la presión parcial de cada componente es su fracción molar en el líquido por la presión de vapor que tendría puro:</p>
<code class="formula">Pᵢ = xᵢ × Pᵢ°<br>con soluto no volátil: P = x(disolvente) × P°(disolvente), con x = moles de disolvente ÷ (moles de disolvente + moles de soluto)<br>con dos líquidos volátiles: P = x_A × P_A° + x_B × P_B° · fracción de A en el vapor: y_A = x_A × P_A° ÷ P</code>
<h2>Ejemplo</h2>
<p>Un mol de glucosa en 1 kg de agua (55,51 mol) a 25 °C: x(agua) = 55,51 ÷ 56,51 = 0,9823, y la presión de vapor baja de 3,169 a <strong>3,113 kPa</strong>. En una mezcla al 50 % de benceno (12,7 kPa a 25 °C) y tolueno (3,79 kPa), la presión total es 0,5 × 12,7 + 0,5 × 3,79 = 8,25 kPa, y el vapor tiene un 77 % de benceno.</p>
<h2>Cómo interpretarlo</h2>
<p>Un soluto no volátil siempre baja la presión de vapor, y de ahí salen el aumento del punto de ebullición y el descenso del de congelación. En una mezcla de dos líquidos, el vapor es más rico en el más volátil: es la base de la destilación. La ley funciona bien con disoluciones diluidas o con líquidos parecidos, como benceno y tolueno; mezclas como agua y etanol se desvían y forman azeótropos.</p>
""",
        "faq": [
            ("¿Qué es una disolución ideal?", "Aquella en la que las fuerzas entre moléculas distintas son iguales a las que hay entre moléculas iguales. Se acercan a ella las disoluciones muy diluidas y las mezclas de líquidos parecidos."),
            ("¿Cómo cuento una sal en la ley de Raoult?", "Por las partículas que forma al disolverse: 1 mol de NaCl da unos 2 mol de iones y 1 mol de CaCl₂, unos 3."),
            ("¿Qué diferencia hay con la ley de Henry?", "Raoult se aplica al disolvente o a componentes abundantes; Henry, a gases o solutos muy diluidos, con una constante propia en lugar de la presión de vapor puro."),
        ],
        "relacionadas": ["molalidad-fraccion-molar", "descenso-crioscopico-ebulloscopico", "presion-osmotica", "ley-de-henry-solubilidad"],
    },
    {
        "slug": "ecuacion-van-der-waals-gas-real",
        "titulo": "Calculadora de la ecuación de Van der Waals",
        "titulo_seo": "Ecuación de Van der Waals: presión de un gas real frente al gas ideal",
        "categoria": "ciencia",
        "descripcion": "Calcula la presión de un gas real con la ecuación de Van der Waals y compárala con la del gas ideal, con las constantes a y b de los gases más comunes.",
        "palabras": ["ecuacion de van der waals", "van der waals calculadora", "gas real presion", "constantes a y b van der waals", "gas real vs gas ideal", "factor de compresibilidad", "van der waals co2"],
        "intro": "Elige el gas (o pon tus propias constantes a y b), y la cantidad en moles, el volumen del recipiente y la temperatura.",
        "campos": [
            {"id": "g", "etiqueta": "Gas", "tipo": "opciones", "valor": "co2",
             "opciones": [("co2", "Dióxido de carbono (CO₂)"), ("n2", "Nitrógeno (N₂)"), ("o2", "Oxígeno (O₂)"), ("h2", "Hidrógeno (H₂)"), ("he", "Helio (He)"), ("ar", "Argón (Ar)"), ("ch4", "Metano (CH₄)"), ("nh3", "Amoniaco (NH₃)"), ("h2o", "Vapor de agua (H₂O)"), ("propio", "Otro: pongo a y b")]},
            {"id": "a", "etiqueta": "Constante a", "valor": 3.64, "paso": "any", "min": 0, "unidad": "L²·bar/mol²", "segun": {"g": {"co2": None, "n2": None, "o2": None, "h2": None, "he": None, "ar": None, "ch4": None, "nh3": None, "h2o": None}}},
            {"id": "b", "etiqueta": "Constante b", "valor": 0.04267, "paso": "any", "min": 0, "unidad": "L/mol", "segun": {"g": {"co2": None, "n2": None, "o2": None, "h2": None, "he": None, "ar": None, "ch4": None, "nh3": None, "h2o": None}}},
            {"id": "n", "etiqueta": "Cantidad de gas", "valor": 1, "paso": "any", "min": 0, "unidad": "mol"},
            {"id": "vol", "etiqueta": "Volumen del recipiente", "valor": 1, "paso": "any", "min": 0, "unidad": "L"},
            {"id": "t", "etiqueta": "Temperatura", "valor": 25, "paso": "any", "unidad": "°C"},
        ],
        "calculo": r"""
var G = { co2: [3.640, 0.04267], n2: [1.370, 0.0387], o2: [1.382, 0.03186], h2: [0.2476, 0.02661], he: [0.0346, 0.0238], ar: [1.355, 0.03201], ch4: [2.283, 0.04278], nh3: [4.225, 0.0371], h2o: [5.536, 0.03049] };
var c = v.g === "propio" ? [+v.a, +v.b] : G[v.g];
if (!c) return "Elige el gas.";
var a = c[0], b = c[1], n = +v.n, V = +v.vol, T = +v.t + 273.15, R = 0.0831446;
if (!(a >= 0 && b >= 0)) return "Las constantes a y b no pueden ser negativas.";
if (!(n > 0)) return "Pon la cantidad de gas en moles.";
if (!(V > 0)) return "Pon el volumen del recipiente.";
if (!(T > 0)) return "La temperatura tiene que estar por encima del cero absoluto (−273,15 °C).";
if (!(V > n * b)) return "El volumen es demasiado pequeño: tiene que ser mayor que n × b = " + (n * b).toFixed(4) + " L, el volumen que ocupan las propias moléculas.";
var pi = n * R * T / V, pr = n * R * T / (V - n * b) - a * n * n / (V * V), z = pr * V / (n * R * T);
return [["Presión del gas real (Van der Waals)", pr, "num"], ["Presión si fuera un gas ideal (bar)", pi, "num"], ["Diferencia con el gas ideal", (pr / pi - 1) * 100, "pct"],
  ["Presión real en atmósferas", pr / 1.01325, "num"], ["Presión real en kilopascales", pr * 100, "num"], ["Factor de compresibilidad Z", z, "num"],
  ["Corrección por el volumen de las moléculas (bar)", n * R * T / (V - n * b) - pi, "num"], ["Corrección por la atracción entre moléculas (bar)", -a * n * n / (V * V), "num"],
  ["Volumen molar (L/mol)", V / n, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Johannes van der Waals (1873) corrigió la ecuación de los gases ideales con dos constantes propias de cada gas:</p>
<code class="formula">(P + a·n² ÷ V²) × (V − n·b) = n·R·T<br>P = n·R·T ÷ (V − n·b) − a·n² ÷ V²</code>
<p>La constante <strong>b</strong> es el volumen que ocupan las propias moléculas por mol: el espacio libre es menor que el del recipiente y eso sube la presión. La constante <strong>a</strong> mide la atracción entre moléculas, que las frena al chocar con las paredes y baja la presión. R = 0,0831446 L·bar/(mol·K) y la temperatura va en kelvin. Las constantes son las del <em>CRC Handbook of Chemistry and Physics</em>, en L²·bar/mol² y L/mol.</p>
<p>El factor de compresibilidad Z = P·V ÷ (n·R·T) vale 1 en un gas ideal. Por debajo de 1 dominan las atracciones, y por encima, el volumen de las moléculas.</p>
<h2>Ejemplo</h2>
<p>Un mol de CO₂ en un litro a 25 °C: el gas ideal daría 0,0831446 × 298,15 ÷ 1 = 24,79 bar. Con Van der Waals, 24,79 ÷ (1 − 0,04267) − 3,640 = 25,89 − 3,64 = <strong>22,25 bar</strong>, un 10 % menos. Z = 0,90.</p>
<h2>Cómo interpretarlo</h2>
<p>A presiones bajas y temperaturas altas los gases reales se parecen mucho al ideal y la diferencia es pequeña. Se separan cuando el gas está comprimido o frío, cerca de condensarse. La ecuación de Van der Waals es una aproximación: para cálculos de ingeniería a altas presiones se usan ecuaciones más precisas, como las de Peng-Robinson o Redlich-Kwong.</p>
""",
        "faq": [
            ("¿Qué significan a y b en la ecuación de Van der Waals?", "a mide la atracción entre moléculas y b el volumen que ocupan. Los gases que se licúan con facilidad, como el amoniaco o el vapor de agua, tienen una a grande."),
            ("¿Cuándo se parece un gas real a un gas ideal?", "A baja presión y alta temperatura, cuando las moléculas están muy separadas y se mueven deprisa. El helio y el hidrógeno se parecen al ideal casi siempre."),
            ("¿Por qué sale un aviso de volumen demasiado pequeño?", "Porque la ecuación no tiene sentido si el volumen es menor que n × b: sería meter las moléculas en menos espacio del que ocupan."),
        ],
        "relacionadas": ["ley-gases-ideales", "clausius-clapeyron-presion-vapor", "ley-raoult-presion-vapor-disolucion", "masa-molar"],
    },
    {
        "slug": "temperatura-final-mezcla-calorimetria",
        "titulo": "Calculadora de temperatura final de una mezcla (equilibrio térmico)",
        "titulo_seo": "Temperatura final al mezclar dos líquidos o un sólido y un líquido: equilibrio térmico",
        "categoria": "ciencia",
        "descripcion": "Calcula la temperatura de equilibrio al mezclar dos cuerpos a distinta temperatura (dos líquidos o un metal en agua) con su masa y su calor específico.",
        "palabras": ["temperatura final mezcla", "temperatura de equilibrio", "equilibrio termico ejercicios", "calorimetria temperatura final", "mezclar agua caliente y fria temperatura", "temperatura final metal en agua", "q m c delta t"],
        "intro": "Pon la masa, el material y la temperatura de cada uno de los dos cuerpos. La calculadora supone que no se pierde calor hacia fuera y que ninguno cambia de estado (no hierve ni se congela).",
        "campos": [
            {"id": "m1", "etiqueta": "Masa del primer cuerpo", "valor": 200, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "a1", "etiqueta": "Material del primer cuerpo (calor específico en J/g·°C)", "tipo": "opciones", "valor": "hierro", "opciones": [("agua", "Agua (4,186)"), ("leche", "Leche (3,93)"), ("aceite", "Aceite de oliva (1,97)"), ("etanol", "Alcohol etílico (2,44)"), ("aluminio", "Aluminio (0,897)"), ("hierro", "Hierro (0,449)"), ("acero", "Acero inoxidable (0,50)"), ("cobre", "Cobre (0,385)"), ("plomo", "Plomo (0,129)"), ("vidrio", "Vidrio (0,84)"), ("granito", "Granito o piedra (0,79)"), ("propio", "Otro: pongo su calor específico")]},
            {"id": "c1", "etiqueta": "Calor específico del primer cuerpo", "valor": 1, "paso": "any", "min": 0, "unidad": "J/(g·°C)", "segun": {"a1": {"agua": None, "leche": None, "aceite": None, "etanol": None, "aluminio": None, "hierro": None, "acero": None, "cobre": None, "plomo": None, "vidrio": None, "granito": None}}},
            {"id": "t1", "etiqueta": "Temperatura del primer cuerpo", "valor": 150, "paso": "any", "unidad": "°C"},
            {"id": "m2", "etiqueta": "Masa del segundo cuerpo", "valor": 500, "paso": "any", "min": 0, "unidad": "g", "ayuda": "Medio litro de agua son unos 500 g."},
            {"id": "a2", "etiqueta": "Material del segundo cuerpo (calor específico en J/g·°C)", "tipo": "opciones", "valor": "agua", "opciones": [("agua", "Agua (4,186)"), ("leche", "Leche (3,93)"), ("aceite", "Aceite de oliva (1,97)"), ("etanol", "Alcohol etílico (2,44)"), ("aluminio", "Aluminio (0,897)"), ("hierro", "Hierro (0,449)"), ("acero", "Acero inoxidable (0,50)"), ("cobre", "Cobre (0,385)"), ("plomo", "Plomo (0,129)"), ("vidrio", "Vidrio (0,84)"), ("granito", "Granito o piedra (0,79)"), ("propio", "Otro: pongo su calor específico")]},
            {"id": "c2", "etiqueta": "Calor específico del segundo cuerpo", "valor": 1, "paso": "any", "min": 0, "unidad": "J/(g·°C)", "segun": {"a2": {"agua": None, "leche": None, "aceite": None, "etanol": None, "aluminio": None, "hierro": None, "acero": None, "cobre": None, "plomo": None, "vidrio": None, "granito": None}}},
            {"id": "t2", "etiqueta": "Temperatura del segundo cuerpo", "valor": 20, "paso": "any", "unidad": "°C"},
        ],
        "calculo": r"""
var CE = { agua: 4.186, leche: 3.93, aceite: 1.97, etanol: 2.44, aluminio: 0.897, hierro: 0.449, acero: 0.50, cobre: 0.385, plomo: 0.129, vidrio: 0.84, granito: 0.79 };
var c1 = v.a1 === "propio" ? +v.c1 : CE[v.a1], c2 = v.a2 === "propio" ? +v.c2 : CE[v.a2];
var m1 = +v.m1, m2 = +v.m2, t1 = +v.t1, t2 = +v.t2;
if (!(m1 > 0) || !(m2 > 0)) return "Pon la masa de los dos cuerpos.";
if (!(c1 > 0) || !(c2 > 0)) return "El calor específico tiene que ser mayor que cero.";
if (t1 < -273.15 || t2 < -273.15) return "Ninguna temperatura puede estar por debajo del cero absoluto (−273,15 °C).";
var C1 = m1 * c1, C2 = m2 * c2, tf = (C1 * t1 + C2 * t2) / (C1 + C2), q = C1 * Math.abs(t1 - tf);
var r = [["Temperatura final (°C)", tf, "num"], ["Calor que pasa del cuerpo caliente al frío (kJ)", q / 1000, "num"],
  ["Cambio de temperatura del primer cuerpo (°C)", tf - t1, "num"], ["Cambio de temperatura del segundo cuerpo (°C)", tf - t2, "num"],
  ["Capacidad calorífica del primer cuerpo (J/°C)", C1, "num"], ["Capacidad calorífica del segundo cuerpo (J/°C)", C2, "num"]];
var liq = { agua: 1, leche: 1 }, av = [];
[[v.a1, t1], [v.a2, t2]].forEach(function (x) { if (liq[x[0]] && (x[1] < 0 || x[1] > 100)) av.push("hay agua o leche por debajo de 0 °C o por encima de 100 °C"); });
if ((liq[v.a1] || liq[v.a2]) && (tf < 0 || tf > 100)) av.push("la temperatura final de la mezcla con agua está fuera de 0-100 °C");
if (av.length) r.push(["Aviso", "El resultado no vale tal cual: " + av[0] + ", así que habría cambio de estado (hielo o vapor). Para hielo usa la calculadora de mezcla de hielo y agua.", "texto"]);
return r;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cuando dos cuerpos a distinta temperatura se tocan, el caliente cede calor al frío hasta que los dos quedan a la misma temperatura. Si no se pierde calor hacia fuera, lo que pierde uno lo gana el otro:</p>
<code class="formula">m₁ · c₁ · (T₁ − T) = m₂ · c₂ · (T − T₂)<br>T final = (m₁ · c₁ · T₁ + m₂ · c₂ · T₂) ÷ (m₁ · c₁ + m₂ · c₂)</code>
<p>m es la masa, c el calor específico (la energía que hace falta para subir un grado un gramo de ese material) y m · c, la capacidad calorífica. Los calores específicos de la lista son valores habituales a temperatura ambiente, en J/(g·°C).</p>
<h2>Ejemplo</h2>
<p>Una pieza de hierro de 200 g a 150 °C en medio litro de agua a 20 °C: (200 × 0,449 × 150 + 500 × 4,186 × 20) ÷ (200 × 0,449 + 500 × 4,186) = 55.330 ÷ 2.182,8 = <strong>25,3 °C</strong>. El hierro baja casi 125 grados y el agua solo sube 5,3, porque su capacidad calorífica es unas 23 veces mayor. Pasan unos 11,2 kJ de calor.</p>
<h2>Cómo interpretarlo</h2>
<p>La temperatura final siempre queda entre las dos iniciales, más cerca de la del cuerpo con más capacidad calorífica. Por eso el agua, con un calor específico muy alto, cambia poco de temperatura. En la realidad el recipiente y el aire también se llevan algo de calor, así que el resultado es un poco distinto. La fórmula no vale si algún cuerpo cambia de estado: el hielo que se funde o el agua que hierve absorben mucho calor sin cambiar de temperatura.</p>
""",
        "faq": [
            ("¿Qué temperatura sale al mezclar agua caliente y fría?", "Con agua en los dos lados el calor específico se anula y queda una media ponderada por la masa: 1 litro a 80 °C y 1 litro a 20 °C dan 50 °C; 1 litro a 80 °C y 3 litros a 20 °C, 35 °C."),
            ("¿Qué es el calor específico?", "La energía necesaria para subir un grado un gramo de un material. El agua necesita 4,186 J, el hierro 0,449 J y el cobre 0,385 J: con la misma energía, el cobre se calienta unas once veces más que el agua."),
            ("¿Sirve para calcular la temperatura de la leche del biberón o del café?", "Sí, para mezclar líquidos sirve bien. Ten en cuenta que la taza y el aire enfrían algo más la mezcla."),
        ],
        "relacionadas": ["calor-especifico", "fusion-hielo-agua-mezcla", "calor-latente", "ley-enfriamiento-newton"],
    },
    {
        "slug": "entalpia-reaccion-energias-enlace",
        "titulo": "Calculadora de la entalpía de reacción con energías de enlace",
        "titulo_seo": "Entalpía de reacción con energías de enlace: enlaces rotos menos enlaces formados",
        "categoria": "ciencia",
        "descripcion": "Calcula la entalpía aproximada de una reacción con las energías de enlace medias: suma de los enlaces que se rompen menos los que se forman.",
        "palabras": ["entalpia de reaccion energias de enlace", "energia de enlace", "calcular entalpia con enlaces", "enlaces rotos menos formados", "tabla energias de enlace", "variacion de entalpia enlaces", "reaccion exotermica endotermica enlaces"],
        "intro": "Escribe los enlaces que se rompen en los reactivos y los que se forman en los productos, cada uno con cuántas veces aparece. Usa - para simple, = para doble y # para triple (por ejemplo, C-H 4; O=O 2). Si quieres usar tu propio valor, añade la energía en kJ/mol después del número (C-H 4 412).",
        "campos": [
            {"id": "rot", "etiqueta": "Enlaces que se rompen (reactivos)", "tipo": "texto", "valor": "C-H 4; O=O 2", "ejemplo": "Por ejemplo: C-H 4; O=O 2"},
            {"id": "for", "etiqueta": "Enlaces que se forman (productos)", "tipo": "texto", "valor": "C=O 2; O-H 4", "ejemplo": "Por ejemplo: C=O 2; O-H 4"},
        ],
        "calculo": r"""
var E = {"H-H": 436, "C-H": 413, "C-C": 348, "C=C": 614, "C#C": 839, "N-H": 391, "O-H": 463, "O=O": 495, "N#N": 941, "C=O": 799, "C-O": 358, "C#O": 1072,
  "H-Cl": 431, "Cl-Cl": 242, "C-Cl": 328, "H-F": 567, "F-F": 155, "C-F": 485, "H-Br": 366, "Br-Br": 193, "H-I": 299, "I-I": 151,
  "N-N": 163, "N=N": 418, "O-O": 146, "C-N": 293, "C=N": 615, "C#N": 891, "N=O": 607, "S-H": 339};
function norm(b) { b = b.replace(/≡/g, "#").replace(/–|—/g, "-"); var m = b.match(/^([A-Z][a-z]?)([-=#])([A-Z][a-z]?)$/); if (!m) return null;
  var k1 = m[1] + m[2] + m[3], k2 = m[3] + m[2] + m[1]; return E[k1] !== undefined ? k1 : E[k2] !== undefined ? k2 : k1; }
function suma(txt, nombre) {
  var partes = String(txt || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(function (s) { return s !== ""; });
  if (!partes.length) return "Escribe los enlaces que " + nombre + ".";
  var tot = 0, n = 0;
  for (var i = 0; i < partes.length; i++) {
    var t = partes[i].split(/\s+/), k = norm(t[0]);
    if (!k) return "No entiendo el enlace «" + t[0] + "». Escríbelo como C-H, O=O o N#N.";
    var c = t.length > 1 ? parseFloat(t[1].replace(",", ".")) : 1;
    if (!(c > 0)) return "El número de enlaces de «" + t[0] + "» tiene que ser mayor que cero.";
    var e = t.length > 2 ? parseFloat(t[2].replace(",", ".")) : E[k];
    if (e === undefined) return "No tengo la energía media del enlace " + k + ". Añádela después del número, en kJ/mol.";
    if (!(e > 0)) return "La energía del enlace " + k + " tiene que ser mayor que cero.";
    tot += c * e; n += c;
  }
  return [tot, n];
}
var a = suma(v.rot, "se rompen"); if (typeof a === "string") return a;
var b = suma(v["for"], "se forman"); if (typeof b === "string") return b;
var dh = a[0] - b[0];
return [["Entalpía de reacción aproximada (kJ/mol)", dh, "num"], ["Tipo de reacción", dh < 0 ? "Exotérmica: desprende calor" : dh > 0 ? "Endotérmica: absorbe calor" : "Ni desprende ni absorbe calor", "texto"],
  ["Energía para romper los enlaces (kJ/mol)", a[0], "num"], ["Energía que se libera al formar los enlaces (kJ/mol)", b[0], "num"],
  ["Enlaces rotos", a[1], "num"], ["Enlaces formados", b[1], "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Romper un enlace cuesta energía y formarlo la libera. Con las energías de enlace medias se puede estimar la entalpía de una reacción en fase gaseosa:</p>
<code class="formula">ΔH ≈ Σ energías de los enlaces que se rompen − Σ energías de los enlaces que se forman</code>
<p>Se usan las energías medias de enlace en kJ/mol que recogen los libros de química general: C–H 413, C–C 348, C=C 614, C≡C 839, O–H 463, O=O 495, C=O 799, C–O 358, H–H 436, N≡N 941, N–H 391, H–Cl 431, Cl–Cl 242, entre otras. Si el enunciado da otros valores, añádelos después del número de enlaces.</p>
<h2>Ejemplo</h2>
<p>En la combustión del metano, CH<sub>4</sub> + 2 O<sub>2</sub> → CO<sub>2</sub> + 2 H<sub>2</sub>O, se rompen 4 enlaces C–H y 2 O=O: 4 × 413 + 2 × 495 = 2.642 kJ. Se forman 2 enlaces C=O y 4 O–H: 2 × 799 + 4 × 463 = 3.450 kJ. La entalpía es 2.642 − 3.450 = <strong>−808 kJ/mol</strong>: exotérmica. El valor real con agua en vapor es de unos −802 kJ/mol.</p>
<h2>Cómo interpretarlo</h2>
<p>Si sale negativo, los enlaces de los productos son más fuertes que los de los reactivos y la reacción desprende calor. El resultado es una aproximación: la energía real de un enlace cambia según la molécula, y el método solo vale para sustancias en estado gaseoso. Para un valor exacto se usan las entalpías de formación con la ley de Hess.</p>
""",
        "faq": [
            ("¿Por qué se restan los enlaces formados?", "Porque formar un enlace libera energía. La entalpía es lo que cuesta romper los enlaces de los reactivos menos lo que se recupera al formar los de los productos."),
            ("¿Por qué no coincide con la entalpía de los libros?", "Porque las energías de enlace son medias de muchas moléculas. El resultado suele desviarse unos pocos kJ/mol, o más si hay líquidos o sólidos."),
            ("¿Qué energía tiene el doble enlace C=O?", "De media, unos 799 kJ/mol, el valor que se usa para el CO2. En aldehídos y cetonas es algo menor, unos 745 kJ/mol."),
        ],
        "relacionadas": ["ley-de-hess-entalpia", "energia-libre-gibbs-espontaneidad", "ecuacion-nernst-potencial", "fem-pila-potenciales-estandar"],
    },
    {
        "slug": "fem-pila-potenciales-estandar",
        "titulo": "Calculadora de la fem de una pila con potenciales estándar",
        "titulo_seo": "FEM de una pila: potencial estándar con el cátodo y el ánodo, energía de Gibbs y constante de equilibrio",
        "categoria": "ciencia",
        "descripcion": "Calcula la fuerza electromotriz estándar de una pila con los potenciales de reducción del cátodo y del ánodo, si es espontánea, ΔG° y la constante K.",
        "palabras": ["fem de una pila", "potencial estandar de una pila", "calcular fem pila", "potenciales de reduccion", "e pila catodo menos anodo", "pila daniell fem", "fuerza electromotriz pila"],
        "intro": "Elige el electrodo donde se produce la reducción (cátodo) y donde se produce la oxidación (ánodo). Los potenciales son los estándar de reducción a 25 °C.",
        "campos": [
            {"id": "c", "etiqueta": "Cátodo (se reduce)", "tipo": "opciones", "valor": "Cu", "opciones": [["Li", "Li⁺/Li (−3,04 V)"], ["K", "K⁺/K (−2,93 V)"], ["Ca", "Ca²⁺/Ca (−2,87 V)"], ["Na", "Na⁺/Na (−2,71 V)"], ["Mg", "Mg²⁺/Mg (−2,37 V)"], ["Al", "Al³⁺/Al (−1,66 V)"], ["Zn", "Zn²⁺/Zn (−0,76 V)"], ["Cr", "Cr³⁺/Cr (−0,74 V)"], ["Fe", "Fe²⁺/Fe (−0,44 V)"], ["Cd", "Cd²⁺/Cd (−0,40 V)"], ["Co", "Co²⁺/Co (−0,28 V)"], ["Ni", "Ni²⁺/Ni (−0,25 V)"], ["Sn", "Sn²⁺/Sn (−0,14 V)"], ["Pb", "Pb²⁺/Pb (−0,13 V)"], ["H", "2H⁺/H₂ (0,00 V, electrodo de hidrógeno)"], ["Cu", "Cu²⁺/Cu (+0,34 V)"], ["I", "I₂/I⁻ (+0,54 V)"], ["Fe3", "Fe³⁺/Fe²⁺ (+0,77 V)"], ["Ag", "Ag⁺/Ag (+0,80 V)"], ["Br", "Br₂/Br⁻ (+1,07 V)"], ["O", "O₂/H₂O en medio ácido (+1,23 V)"], ["Cl", "Cl₂/Cl⁻ (+1,36 V)"], ["Au", "Au³⁺/Au (+1,50 V)"], ["Mn", "MnO₄⁻/Mn²⁺ en medio ácido (+1,51 V)"], ["F", "F₂/F⁻ (+2,87 V)"]]},
            {"id": "a", "etiqueta": "Ánodo (se oxida)", "tipo": "opciones", "valor": "Zn", "opciones": [["Li", "Li⁺/Li (−3,04 V)"], ["K", "K⁺/K (−2,93 V)"], ["Ca", "Ca²⁺/Ca (−2,87 V)"], ["Na", "Na⁺/Na (−2,71 V)"], ["Mg", "Mg²⁺/Mg (−2,37 V)"], ["Al", "Al³⁺/Al (−1,66 V)"], ["Zn", "Zn²⁺/Zn (−0,76 V)"], ["Cr", "Cr³⁺/Cr (−0,74 V)"], ["Fe", "Fe²⁺/Fe (−0,44 V)"], ["Cd", "Cd²⁺/Cd (−0,40 V)"], ["Co", "Co²⁺/Co (−0,28 V)"], ["Ni", "Ni²⁺/Ni (−0,25 V)"], ["Sn", "Sn²⁺/Sn (−0,14 V)"], ["Pb", "Pb²⁺/Pb (−0,13 V)"], ["H", "2H⁺/H₂ (0,00 V, electrodo de hidrógeno)"], ["Cu", "Cu²⁺/Cu (+0,34 V)"], ["I", "I₂/I⁻ (+0,54 V)"], ["Fe3", "Fe³⁺/Fe²⁺ (+0,77 V)"], ["Ag", "Ag⁺/Ag (+0,80 V)"], ["Br", "Br₂/Br⁻ (+1,07 V)"], ["O", "O₂/H₂O en medio ácido (+1,23 V)"], ["Cl", "Cl₂/Cl⁻ (+1,36 V)"], ["Au", "Au³⁺/Au (+1,50 V)"], ["Mn", "MnO₄⁻/Mn²⁺ en medio ácido (+1,51 V)"], ["F", "F₂/F⁻ (+2,87 V)"]]},
        ],
        "calculo": r"""
var P = {Li: [-3.04, 1], K: [-2.93, 1], Ca: [-2.87, 2], Na: [-2.71, 1], Mg: [-2.37, 2], Al: [-1.66, 3], Zn: [-0.76, 2], Cr: [-0.74, 3], Fe: [-0.44, 2], Cd: [-0.40, 2],
  Co: [-0.28, 2], Ni: [-0.25, 2], Sn: [-0.14, 2], Pb: [-0.13, 2], H: [0, 2], Cu: [0.34, 2], I: [0.54, 2], Fe3: [0.77, 1], Ag: [0.80, 1], Br: [1.07, 2],
  O: [1.23, 4], Cl: [1.36, 2], Au: [1.50, 3], Mn: [1.51, 5], F: [2.87, 2]};
var c = P[v.c], a = P[v.a];
if (!c || !a) return "Elige el cátodo y el ánodo.";
if (v.c === v.a) return "El cátodo y el ánodo tienen que ser distintos.";
function mcd(x, y) { return y ? mcd(y, x % y) : x; }
var e = c[0] - a[0], n = c[1] * a[1] / mcd(c[1], a[1]), F = 96485, R = 8.314, T = 298.15;
var dg = -n * F * e / 1000, lk = n * F * e / (R * T) / Math.LN10;
var k = Math.abs(lk) < 4 ? Math.pow(10, lk).toPrecision(3).replace(".", ",") : (Math.pow(10, lk - Math.floor(lk))).toFixed(2).replace(".", ",") + " × 10^" + Math.floor(lk);
return [["FEM estándar de la pila (V)", e, "num"], ["¿Es espontánea?", e > 0 ? "Sí: funciona como pila tal como está montada" : e < 0 ? "No: funcionaría al revés (intercambia cátodo y ánodo)" : "Está en equilibrio", "texto"],
  ["Potencial del cátodo (V)", c[0], "num"], ["Potencial del ánodo (V)", a[0], "num"], ["Electrones intercambiados (n)", n, "int"],
  ["Energía de Gibbs estándar ΔG° (kJ/mol)", dg, "num"], ["Constante de equilibrio K a 25 °C", k, "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<code class="formula">E°pila = E°cátodo − E°ánodo<br>ΔG° = −n × F × E°pila<br>K = e<sup>n × F × E° ÷ (R × T)</sup></code>
<p>Los dos potenciales son de reducción, tal como aparecen en las tablas: en el cátodo se produce la reducción y en el ánodo la oxidación. F = 96.485 C/mol es la constante de Faraday, R = 8,314 J/(mol·K) y T = 298,15 K. n es el número de electrones de la reacción ajustada: el mínimo común múltiplo de los de las dos semirreacciones. Los potenciales estándar a 25 °C son los que dan las tablas de referencia (CRC Handbook of Chemistry and Physics), redondeados a dos decimales.</p>
<h2>Ejemplo</h2>
<p>En la pila Daniell, el cobre se reduce (Cu²⁺/Cu, +0,34 V) y el cinc se oxida (Zn²⁺/Zn, −0,76 V): E° = 0,34 − (−0,76) = <strong>1,10 V</strong>. Con n = 2, ΔG° = −2 × 96.485 × 1,10 = −212,3 kJ/mol, y la constante de equilibrio es enorme, unos 1,5 × 10<sup>37</sup>: la reacción va prácticamente completa.</p>
<h2>Cómo interpretarlo</h2>
<p>Si la fem sale positiva, la pila funciona espontáneamente; si sale negativa, la reacción va al revés y habría que intercambiar los electrodos (o aplicar corriente, como en una electrólisis). Los valores son en condiciones estándar: disoluciones 1 M, gases a 1 bar y 25 °C. Con otras concentraciones, el potencial real se calcula con la ecuación de Nernst.</p>
""",
        "faq": [
            ("¿Cómo sé cuál es el cátodo?", "En una pila que funciona, el cátodo es el electrodo con el potencial de reducción más alto y el ánodo, el más bajo. Así la fem sale positiva."),
            ("¿Hay que multiplicar el potencial si ajusto la reacción?", "No. El potencial es una propiedad intensiva: no cambia aunque multipliques la semirreacción para igualar los electrones. Lo que sí cambia con n es ΔG°."),
            ("¿Qué pasa si las concentraciones no son 1 M?", "Entonces la fem cambia y se calcula con la ecuación de Nernst, que corrige el potencial estándar según el cociente de reacción."),
        ],
        "relacionadas": ["ecuacion-nernst-potencial", "energia-libre-gibbs-espontaneidad", "constante-equilibrio-quimico-kc", "entalpia-reaccion-energias-enlace"],
    },
]

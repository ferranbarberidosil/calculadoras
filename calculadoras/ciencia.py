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
]

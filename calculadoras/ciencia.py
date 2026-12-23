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
return [["Trabajo (J)", w, "num"], ["Potencia (W)", p, "num"], ["Potencia (CV)", p / 735.49875, "num"],
        ["Trabajo (kWh)", w / 3600000, "num"], ["Trabajo (kcal)", w / 4184, "num"]];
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
]

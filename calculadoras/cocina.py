CALCULADORAS = [
    {
        "slug": "escalar-receta",
        "titulo": "Calculadora para adaptar una receta a más o menos raciones",
        "titulo_seo": "Adaptar las cantidades de una receta a otro número de raciones",
        "categoria": "cocina-y-recetas",
        "descripcion": "Escribe los ingredientes de tu receta y las raciones que quieres: te da las cantidades nuevas de cada uno, multiplicadas o divididas.",
        "palabras": ["escalar receta", "adaptar receta raciones", "multiplicar receta", "receta para mas personas", "convertir cantidades receta", "dividir receta"],
        "intro": "Escribe los ingredientes separados por punto y coma, cada uno empezando por su cantidad (200 g de harina; 3 huevos; 1/2 l de leche). Los que no llevan número, como «sal al gusto», se dejan tal cual.",
        "campos": [
            {"id": "ori", "etiqueta": "Raciones de la receta original", "valor": 4, "paso": "any", "min": 0},
            {"id": "nue", "etiqueta": "Raciones que quieres hacer", "valor": 6, "paso": "any", "min": 0},
            {"id": "ing", "etiqueta": "Ingredientes (separados por ;)", "tipo": "texto",
             "valor": "400 g de harina; 3 huevos; 250 ml de leche; 1/2 sobre de levadura; 1,5 cucharadas de azúcar; sal al gusto",
             "ejemplo": "200 g de harina; 3 huevos; 1/2 l de leche"},
        ],
        "calculo": r"""
if (!(v.ori > 0) || !(v.nue > 0)) return "Pon un número de raciones mayor que cero en las dos casillas.";
var k = v.nue / v.ori;
var fmt = function (x) {
  var r = Math.round(x * 100) / 100;
  return r.toLocaleString("es-ES", { maximumFractionDigits: 2 });
};
var res = [["Multiplica cada cantidad por", k, "num"]];
var partes = String(v.ing).split(/[;\n]/);
for (var i = 0; i < partes.length; i++) {
  var t = partes[i].trim();
  if (!t) continue;
  var m = t.match(/^(\d+\s+\d+\/\d+|\d+\/\d+|\d+(?:[.,]\d+)?)\s*(.*)$/);
  if (!m) { res.push([t, t, "texto"]); continue; }
  var num = m[1], q;
  if (num.indexOf("/") >= 0) {
    var tr = num.split(/\s+/), ent = 0, fr = tr[tr.length - 1].split("/");
    if (tr.length === 2) ent = Number(tr[0]);
    q = ent + Number(fr[0]) / Number(fr[1]);
  } else q = Number(num.replace(",", "."));
  if (!isFinite(q)) { res.push([t, t, "texto"]); continue; }
  res.push([t, fmt(q * k) + (m[2] ? " " + m[2] : ""), "texto"]);
}
if (res.length === 1) return "Escribe al menos un ingrediente con su cantidad, por ejemplo: 200 g de harina.";
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Todas las cantidades se multiplican por el mismo factor, que es la proporción entre las raciones que quieres y las de la receta:</p>
<code class="formula">factor = raciones nuevas / raciones originales &nbsp;&nbsp; cantidad nueva = cantidad original × factor</code>
<h2>Ejemplo</h2>
<p>Una receta para 4 personas con 400 g de harina y 3 huevos, adaptada a 6 personas: el factor es 6 / 4 = 1,5. Necesitas 400 × 1,5 = <strong>600 g de harina</strong> y 3 × 1,5 = <strong>4,5 huevos</strong> (pon 4 grandes o 5 pequeños).</p>
<h2>Lo que no se escala igual</h2>
<ul>
<li><strong>Sal y especias:</strong> al multiplicar mucho una receta, empieza con algo menos y rectifica al final.</li>
<li><strong>Tiempos de cocción:</strong> no se multiplican. Una olla más llena tarda algo más en hervir, y un bizcocho más alto necesita más tiempo y a veces menos temperatura.</li>
<li><strong>Huevos:</strong> redondea al entero más cercano o bate uno y usa la parte que toque (un huevo mediano pesa unos 50 g sin cáscara).</li>
</ul>
""",
        "faq": [
            ("¿Puedo escribir fracciones?", "Sí: 1/2, 3/4 o 1 1/2 se entienden como 0,5, 0,75 y 1,5. También puedes usar decimales con coma o con punto."),
            ("¿Y si quiero hacer la mitad?", "Pon como raciones nuevas la mitad de las originales; por ejemplo, 2 si la receta es para 4. El factor será 0,5."),
            ("¿Tengo que cambiar el molde o la cazuela?", "Si haces mucha más o mucha menos cantidad, sí. Para tartas y bizcochos, usa la calculadora de cambiar el molde de una receta."),
        ],
        "relacionadas": ["cambiar-molde-receta", "cantidad-comida-fiesta", "gramos-tazas-cocina", "regla-de-tres"],
    },
    {
        "slug": "cambiar-molde-receta",
        "titulo": "Calculadora para adaptar una receta a un molde de otro tamaño",
        "titulo_seo": "Cambiar el molde de una receta: redondo, cuadrado o rectangular",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula por cuánto multiplicar los ingredientes de una tarta o bizcocho al pasar a un molde redondo, cuadrado o rectangular de otro tamaño.",
        "palabras": ["cambiar molde receta", "adaptar receta molde", "molde 20 cm a 24 cm", "convertir molde redondo cuadrado", "tamaño molde tarta", "cantidades molde"],
        "intro": "Elige la forma y las medidas del molde de la receta y las del molde que vas a usar. Se compara la superficie de los dos, así la tarta sale con la misma altura.",
        "campos": [
            {"id": "f1", "etiqueta": "Forma del molde de la receta", "tipo": "opciones", "valor": "redondo",
             "opciones": [("redondo", "Redondo"), ("cuadrado", "Cuadrado"), ("rect", "Rectangular")]},
            {"id": "a1", "etiqueta": "Diámetro", "valor": 20, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"f1": {"redondo": "Diámetro del molde de la receta", "cuadrado": "Lado del molde de la receta", "rect": "Largo del molde de la receta"}}},
            {"id": "b1", "etiqueta": "Ancho", "valor": 20, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"f1": {"redondo": None, "cuadrado": None, "rect": "Ancho del molde de la receta"}}},
            {"id": "f2", "etiqueta": "Forma de tu molde", "tipo": "opciones", "valor": "redondo",
             "opciones": [("redondo", "Redondo"), ("cuadrado", "Cuadrado"), ("rect", "Rectangular")]},
            {"id": "a2", "etiqueta": "Diámetro", "valor": 24, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"f2": {"redondo": "Diámetro de tu molde", "cuadrado": "Lado de tu molde", "rect": "Largo de tu molde"}}},
            {"id": "b2", "etiqueta": "Ancho", "valor": 20, "paso": "any", "min": 0, "unidad": "cm",
             "segun": {"f2": {"redondo": None, "cuadrado": None, "rect": "Ancho de tu molde"}}},
        ],
        "calculo": r"""
var area = function (f, a, b) { return f === "redondo" ? Math.PI * a * a / 4 : (f === "cuadrado" ? a * a : a * b); };
var s1 = area(v.f1, v.a1, v.b1), s2 = area(v.f2, v.a2, v.b2);
if (!(s1 > 0) || !(s2 > 0)) return "Pon medidas mayores que cero en los dos moldes.";
var k = s2 / s1;
return [["Multiplica los ingredientes por", k, "num"],
        ["Superficie del molde de la receta (cm²)", s1, "int"],
        ["Superficie de tu molde (cm²)", s2, "int"],
        ["Diferencia de cantidad", (k - 1) * 100, "pct"],
        ["Ejemplo: 200 g de harina pasan a (g)", 200 * k, "int"],
        ["Ejemplo: 3 huevos pasan a", 3 * k, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Para que la tarta tenga la misma altura, la cantidad de masa tiene que crecer igual que la superficie del molde:</p>
<code class="formula">redondo: π · diámetro² / 4 &nbsp;&nbsp; cuadrado: lado² &nbsp;&nbsp; rectangular: largo · ancho<br>factor = superficie de tu molde / superficie del molde de la receta</code>
<h2>Ejemplo</h2>
<p>Una receta para un molde redondo de 20 cm (314 cm²) en uno de 24 cm (452 cm²): 452 / 314 = <strong>1,44</strong>. Necesitas un 44 % más de cada ingrediente: 200 g de harina pasan a 288 g y 3 huevos, a 4,3.</p>
<p>Fíjate en que 4 cm más de diámetro no es un 20 % más de masa, sino un 44 %: la superficie crece con el cuadrado del diámetro.</p>
<h2>El tiempo de horno</h2>
<p>Si la altura de la masa es la misma, el tiempo cambia poco. Si el molde es más pequeño y la masa queda más alta, baja unos 10 °C la temperatura y alarga el tiempo; comprueba con un palillo.</p>
""",
        "faq": [
            ("¿Cuánto más grande es un molde de 26 cm que uno de 22 cm?", "Un 40 % más: (26 / 22)² = 1,40. Multiplica todos los ingredientes por 1,4."),
            ("¿Qué molde cuadrado equivale a uno redondo de 20 cm?", "Uno de unos 18 cm de lado: tiene casi la misma superficie (324 cm² frente a 314 cm²)."),
            ("¿Mido el molde por dentro o por fuera?", "Por dentro, en la base o en el borde superior si las paredes son rectas. Si se abren mucho hacia arriba, usa la media de las dos medidas."),
        ],
        "relacionadas": ["escalar-receta", "raciones-tarta", "area-figuras"],
    },
    {
        "slug": "levadura-fresca-seca",
        "titulo": "Conversor de levadura fresca, seca y de panadero instantánea",
        "titulo_seo": "Convertir levadura fresca a seca e instantánea (gramos)",
        "categoria": "cocina-y-recetas",
        "descripcion": "Convierte gramos de levadura fresca a levadura seca activa o instantánea, y al revés, para pan, pizza y bollería.",
        "palabras": ["levadura fresca a seca", "convertir levadura", "equivalencia levadura fresca seca", "levadura instantanea gramos", "25 g levadura fresca en seca", "levadura de panadero"],
        "intro": "Elige el tipo de levadura que pide la receta y cuántos gramos lleva. Verás la cantidad equivalente de los otros tipos.",
        "campos": [
            {"id": "tipo", "etiqueta": "Levadura que pide la receta", "tipo": "opciones", "valor": "fresca",
             "opciones": [("fresca", "Fresca (en pastilla)"), ("seca", "Seca activa (granulada, se hidrata antes)"), ("inst", "Seca instantánea (de sobre, se mezcla con la harina)")]},
            {"id": "g", "etiqueta": "Cantidad de levadura", "valor": 25, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.g > 0)) return "Pon una cantidad de levadura mayor que cero.";
var fac = { fresca: 1, seca: 0.4, inst: 1 / 3 };
var fresca = v.g / fac[v.tipo];
return [["Levadura fresca (g)", fresca, "num"],
        ["Levadura seca activa (g)", fresca * 0.4, "num"],
        ["Levadura seca instantánea (g)", fresca / 3, "num"],
        ["Sobres de levadura instantánea de 5,5 g", fresca / 3 / 5.5, "num"],
        ["Pastillas de levadura fresca de 25 g", fresca / 25, "num"]];
""",
        "explicacion": """
<h2>Equivalencias que usamos</h2>
<p>La levadura fresca tiene alrededor de un 70 % de agua, así que la seca es más concentrada. La proporción más habitual en panadería es:</p>
<code class="formula">1 g de levadura fresca = 0,4 g de seca activa = 1/3 g de seca instantánea</code>
<h2>Ejemplo</h2>
<p>Una receta con una pastilla de 25 g de levadura fresca: necesitas 25 × 0,4 = <strong>10 g de seca activa</strong> o 25 / 3 = <strong>8,3 g de instantánea</strong> (un sobre y medio de 5,5 g).</p>
<h2>Cómo usar cada una</h2>
<ul>
<li><strong>Fresca:</strong> se desmenuza en el agua o directamente en la harina. Dura unas dos semanas en la nevera.</li>
<li><strong>Seca activa:</strong> se hidrata 5-10 minutos en agua tibia (no más de 35-40 °C) antes de usarla.</li>
<li><strong>Instantánea:</strong> se mezcla directamente con la harina, sin hidratar.</li>
</ul>
<p>Son valores orientativos: cada marca puede variar algo. Si el fabricante da su propia equivalencia en el envase, usa esa.</p>
""",
        "faq": [
            ("¿La levadura química (tipo Royal) es lo mismo?", "No. La levadura química es un gasificante (bicarbonato y un ácido) que actúa en el horno; la de panadero es un hongo vivo que fermenta la masa. No se pueden sustituir una por otra."),
            ("¿Cuánta levadura fresca lleva un kilo de harina?", "Para un pan con fermentación normal, entre 10 y 20 g por kilo (un 1-2 %). Con fermentaciones largas en frío se usa mucho menos, de 2 a 5 g."),
            ("¿Se puede congelar la levadura fresca?", "Sí, en porciones bien envueltas. Pierde algo de fuerza, así que conviene usar un poco más al descongelarla."),
        ],
        "relacionadas": ["hidratacion-masa-pan", "masa-madre-proporciones", "gramos-tazas-cocina"],
    },
    {
        "slug": "hidratacion-masa-pan",
        "titulo": "Calculadora de hidratación de la masa y porcentajes de panadero",
        "titulo_seo": "Hidratación del pan y porcentajes de panadero (con masa madre)",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula el porcentaje de hidratación real de tu masa de pan o pizza y los porcentajes de panadero de la sal, la levadura y la masa madre.",
        "palabras": ["hidratacion masa pan", "porcentaje panadero", "calcular hidratacion", "hidratacion masa madre", "porcentajes de panaderia", "hidratacion pizza"],
        "intro": "Pon los gramos de cada ingrediente de tu receta. Si usas masa madre, indica su hidratación: su harina y su agua también cuentan.",
        "campos": [
            {"id": "h", "etiqueta": "Harina", "valor": 500, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "a", "etiqueta": "Agua (y otros líquidos)", "valor": 325, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "s", "etiqueta": "Sal", "valor": 10, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "l", "etiqueta": "Levadura", "valor": 0, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "mm", "etiqueta": "Masa madre", "valor": 100, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "hmm", "etiqueta": "Hidratación de la masa madre", "valor": 100, "paso": "any", "min": 0, "unidad": "%",
             "ayuda": "100 % si la alimentas con el mismo peso de harina que de agua."},
        ],
        "calculo": r"""
if (v.h < 0 || v.a < 0 || v.s < 0 || v.l < 0 || v.mm < 0 || v.hmm < 0) return "Las cantidades no pueden ser negativas.";
var hmm = v.mm / (1 + v.hmm / 100), amm = v.mm - hmm;
var H = v.h + hmm, A = v.a + amm;
if (!(H > 0)) return "Pon la cantidad de harina.";
return [["Hidratación real de la masa", A / H * 100, "pct"],
        ["Harina total (g)", H, "int"],
        ["Agua total (g)", A, "int"],
        ["Sal sobre la harina", v.s / H * 100, "pct"],
        ["Levadura sobre la harina", v.l / H * 100, "pct"],
        ["Masa madre sobre la harina de la receta", v.h > 0 ? v.mm / v.h * 100 : 0, "pct"],
        ["Harina fermentada previamente (de la masa madre)", hmm / H * 100, "pct"],
        ["Peso total de la masa (g)", v.h + v.a + v.s + v.l + v.mm, "int"]];
""",
        "explicacion": """
<h2>Qué son los porcentajes de panadero</h2>
<p>En panadería, cada ingrediente se expresa como porcentaje del peso de la harina, que vale el 100 %. La <strong>hidratación</strong> es el porcentaje de agua:</p>
<code class="formula">hidratación = agua total / harina total × 100</code>
<p>La masa madre lleva harina y agua. Con una hidratación del 100 %, la mitad de su peso es harina y la otra mitad agua, y las dos se suman a las de la receta.</p>
<h2>Ejemplo</h2>
<p>500 g de harina, 325 g de agua y 100 g de masa madre al 100 %: la masa madre aporta 50 g de harina y 50 g de agua. Hidratación real: 375 / 550 = <strong>68,2 %</strong>. La sal (10 g) es el 1,8 % de la harina total.</p>
<h2>Valores habituales</h2>
<ul>
<li>Pan de molde o bollería: 55-62 % de hidratación.</li>
<li>Pan rústico o barra: 65-72 %.</li>
<li>Chapata o pan de masa madre muy abierto: 75-85 %.</li>
<li>Pizza napolitana: 58-65 %. Sal: del 1,8 al 2,2 %.</li>
</ul>
<p>La harina integral absorbe más agua que la blanca: con la misma hidratación, la masa se nota más firme.</p>
""",
        "faq": [
            ("¿El aceite o la leche cuentan como agua?", "La leche lleva un 87 % de agua, así que suele contarse casi entera. El aceite no hidrata la harina igual, pero ablanda la masa: muchos panaderos lo cuentan aparte."),
            ("¿Cuánta sal lleva el pan?", "Lo habitual es entre el 1,8 y el 2 % del peso de la harina: de 18 a 20 g por kilo."),
            ("¿Cómo subo la hidratación sin que la masa se pegue?", "Añade el agua en varias veces, haz pliegues en lugar de amasar sobre la mesa y deja reposar la harina con el agua (autólisis) antes de añadir la sal y la levadura."),
        ],
        "relacionadas": ["masa-madre-proporciones", "levadura-fresca-seca", "porcentaje-de-un-total"],
    },
    {
        "slug": "masa-madre-proporciones",
        "titulo": "Calculadora para alimentar la masa madre (refresco 1:1:1, 1:2:2…)",
        "titulo_seo": "Proporciones para alimentar la masa madre: masa madre, harina y agua",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos gramos de masa madre, harina y agua usar en el refresco para obtener la cantidad que necesitas, con la proporción y la hidratación que elijas.",
        "palabras": ["alimentar masa madre", "refresco masa madre", "proporcion 1:1:1", "masa madre 1:2:2", "cuanta harina masa madre", "levain"],
        "intro": "Pon cuánta masa madre activa necesitas para tu receta y elige la proporción del refresco. Se añade un pequeño margen porque siempre se queda algo en el bote.",
        "campos": [
            {"id": "obj", "etiqueta": "Masa madre que necesitas", "valor": 150, "paso": "any", "min": 0, "unidad": "g"},
            {"id": "pr", "etiqueta": "Proporción masa madre : harina", "tipo": "opciones", "valor": "1",
             "opciones": [("1", "1:1 (rápida, 4-6 horas)"), ("2", "1:2 (6-8 horas)"), ("3", "1:3"), ("5", "1:5 (lenta, 10-12 horas)"), ("10", "1:10 (de noche, 12 horas o más)")]},
            {"id": "hid", "etiqueta": "Hidratación del refresco", "valor": 100, "paso": "any", "min": 0, "unidad": "%",
             "ayuda": "100 % = mismo peso de agua que de harina."},
            {"id": "mar", "etiqueta": "Margen para lo que queda en el bote", "valor": 10, "paso": "any", "min": 0, "unidad": "g"},
        ],
        "calculo": r"""
if (!(v.obj > 0) || v.hid < 0 || v.mar < 0) return "Pon una cantidad de masa madre mayor que cero.";
var p = Number(v.pr), h = v.hid / 100, total = v.obj + v.mar;
var partes = 1 + p + p * h, mm = total / partes;
return [["Masa madre que tienes que usar (g)", mm, "num"],
        ["Harina (g)", mm * p, "num"],
        ["Agua (g)", mm * p * h, "num"],
        ["Total que obtendrás (g)", total, "num"],
        ["Proporción masa madre : harina : agua", "1 : " + p + " : " + (Math.round(p * h * 100) / 100).toLocaleString("es-ES"), "texto"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un refresco 1:2:2 significa una parte de masa madre, dos de harina y dos de agua. Si quieres un total concreto, divides entre la suma de las partes:</p>
<code class="formula">masa madre = total / (1 + p + p · hidratación) &nbsp;&nbsp; harina = masa madre · p &nbsp;&nbsp; agua = harina · hidratación</code>
<h2>Ejemplo</h2>
<p>Necesitas 150 g de masa madre y dejas 10 g de margen: total 160 g. Con 1:1:1 son 160 / 3 = <strong>53 g</strong> de masa madre, 53 g de harina y 53 g de agua. Con 1:5:5, son 160 / 11 = 14,5 g de masa madre, 73 g de harina y 73 g de agua.</p>
<h2>Qué proporción elegir</h2>
<p>Cuanta más harina nueva le das, más tarda en llegar a su punto (cuando dobla su volumen y se ve llena de burbujas), y más suave y menos ácido es el sabor. La proporción 1:1:1 sirve para tenerla lista en pocas horas a temperatura ambiente; 1:5:5 o 1:10:10 son útiles para dejarla de noche o cuando hace calor. Los tiempos son orientativos a unos 24 °C.</p>
""",
        "faq": [
            ("¿Cuándo está lista la masa madre?", "En su punto máximo: cuando ha doblado o triplicado su volumen, tiene la superficie abombada y llena de burbujas y huele ácida pero agradable. Si ya ha bajado, sigue sirviendo, pero con algo menos de fuerza."),
            ("¿Qué harina uso para alimentarla?", "La misma que uses para el pan o una mezcla con algo de centeno o integral, que fermenta más rápido. El agua, mejor sin cloro: si es del grifo, déjala reposar un rato en un vaso."),
            ("¿Qué hago con lo que me sobra?", "Puedes guardarlo en la nevera para el próximo refresco o usar el descarte en crepes, galletas o tortitas."),
        ],
        "relacionadas": ["hidratacion-masa-pan", "levadura-fresca-seca", "regla-de-tres"],
    },
]

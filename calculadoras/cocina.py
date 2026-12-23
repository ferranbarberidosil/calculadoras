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
    {
        "slug": "calorias-receta",
        "titulo": "Calculadora de calorías de una receta por ración",
        "titulo_seo": "Calorías de una receta casera por ración y por 100 gramos",
        "categoria": "cocina-y-recetas",
        "descripcion": "Suma las calorías de los ingredientes de una receta y calcula cuántas tiene cada ración y cada 100 gramos del plato terminado.",
        "palabras": ["calorias receta", "calcular calorias de una receta", "calorias por racion", "kcal receta casera", "calorias plato casero", "calorias por 100 gramos receta"],
        "intro": "Escribe cada ingrediente como «gramos x kcal por 100 g» (las kcal por 100 g vienen en la etiqueta o en una tabla de alimentos), separados por punto y coma. Pon cuántas raciones salen y, si quieres, lo que pesa el plato ya cocinado.",
        "campos": [
            {"id": "ing", "etiqueta": "Ingredientes (gramos x kcal por 100 g)", "tipo": "texto", "valor": "300 x 350; 400 x 20; 30 x 884; 150 x 165",
             "ejemplo": "Por ejemplo: 300 x 350; 30 x 884 (300 g de arroz a 350 kcal/100 g; 30 g de aceite a 884 kcal/100 g)"},
            {"id": "rac", "etiqueta": "Raciones que salen", "valor": 4, "paso": 1, "min": 1},
            {"id": "peso", "etiqueta": "Peso del plato cocinado (opcional)", "valor": 0, "paso": "any", "min": 0, "unidad": "g",
             "ayuda": "Pésalo al terminar. El agua que se evapora o se absorbe cambia el peso, pero no las calorías."},
        ],
        "calculo": r"""
var partes = String(v.ing || "").split(/[;\n]+/).map(function (s) { return s.trim(); }).filter(Boolean);
if (!partes.length) return "Escribe al menos un ingrediente, por ejemplo: 300 x 350.";
if (!(v.rac > 0)) return "Pon cuántas raciones salen.";
var num = function (s) { return Number(s.replace(",", ".")); };
var kcal = 0, g = 0;
for (var i = 0; i < partes.length; i++) {
  var m = partes[i].replace(/\s+/g, " ").match(/^([\d.,]+)\s*(?:g\s*)?(?:x|a|\*|por)\s*([\d.,]+)/i);
  if (!m) return "No entiendo el ingrediente '" + partes[i] + "'. Escríbelo como 'gramos x kcal por 100 g', por ejemplo: 300 x 350.";
  var gr = num(m[1]), k = num(m[2]);
  if (!(gr > 0) || !(k >= 0)) return "Revisa el ingrediente '" + partes[i] + "'.";
  g += gr; kcal += gr * k / 100;
}
var pf = v.peso > 0 ? v.peso : g;
return [["Calorías por ración (kcal)", kcal / v.rac, "num"],
        ["Calorías de toda la receta (kcal)", kcal, "num"],
        ["Calorías por 100 g del plato (kcal)", kcal / pf * 100, "num"],
        ["Peso de cada ración (g)", pf / v.rac, "num"],
        ["Peso de los ingredientes en crudo (g)", g, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Cada ingrediente aporta sus gramos multiplicados por sus calorías por 100 g, divididos entre 100. Se suman todos y se reparten entre las raciones:</p>
<code class="formula">kcal de la receta = Σ (gramos · kcal por 100 g / 100) &nbsp;&nbsp; kcal por ración = kcal de la receta / raciones</code>
<h2>Ejemplo</h2>
<p>Un arroz con 300 g de arroz (350 kcal/100 g), 400 g de verduras (20 kcal/100 g), 30 g de aceite de oliva (884 kcal/100 g) y 150 g de pechuga de pollo (165 kcal/100 g): 1050 + 80 + 265,2 + 247,5 = <strong>1642,7 kcal</strong>. En 4 raciones, unas <strong>411 kcal</strong> cada una.</p>
<h2>Las calorías por 100 g del plato</h2>
<p>Al cocinar, el arroz o la pasta absorben agua y la carne pierde jugo: el plato pesa distinto que los ingredientes en crudo, pero las calorías son las mismas. Por eso, si pesas el plato terminado, la calculadora te da las calorías por 100 g reales, útiles para servir raciones con la báscula. Usa siempre las calorías del alimento en crudo si lo pesas en crudo.</p>
<p>Los valores de cada alimento cambian según la marca y la variedad: los de la etiqueta son los más fiables. Es una estimación, no un análisis de laboratorio.</p>
""",
        "faq": [
            ("¿Dónde miro las calorías de cada ingrediente?", "En la etiqueta nutricional del envase (valor energético por 100 g). Para alimentos sin etiqueta, como la fruta o la carne de la carnicería, usa una tabla de composición de alimentos, como la Base de Datos Española de Composición de Alimentos (BEDCA)."),
            ("¿Cuenta el aceite que queda en la sartén?", "Si fríes, parte del aceite se queda en la sartén. Para afinar, pesa el aceite antes y después y pon solo lo que se ha consumido."),
            ("¿Las especias y el agua cuentan?", "El agua, el caldo casero desgrasado y las especias en poca cantidad apenas aportan calorías, así que puedes no ponerlos."),
        ],
        "relacionadas": ["calorias-diarias", "escalar-receta", "calorias-a-kilojulios"],
    },
    {
        "slug": "salmuera-sal",
        "titulo": "Calculadora de salmuera: cuánta sal y agua",
        "titulo_seo": "Cuánta sal por litro de agua para una salmuera al 3, 5 u 8 %",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuántos gramos de sal necesitas para una salmuera según los litros de agua y la concentración: para carnes, pescado, encurtidos o aceitunas.",
        "palabras": ["salmuera", "cuanta sal por litro de agua", "salmuera al 5 por ciento", "salmuera aceitunas", "salmuera para pollo", "salmuera encurtidos"],
        "intro": "Pon los litros de agua y la concentración que pide tu receta. Si tu receta da la concentración sobre el peso total (agua más sal), elígelo en la forma de medirla.",
        "campos": [
            {"id": "agua", "etiqueta": "Agua", "valor": 1, "paso": "any", "min": 0, "unidad": "l"},
            {"id": "c", "etiqueta": "Concentración de sal", "valor": 5, "paso": "any", "min": 0, "max": 26, "unidad": "%",
             "ayuda": "Orientación: 2-3 % fermentados de verdura, 5-6 % carnes y aves, 8-10 % aceitunas."},
            {"id": "base", "etiqueta": "Forma de medir la concentración", "tipo": "opciones", "valor": "agua",
             "opciones": [("agua", "Gramos de sal por cada 100 g de agua"), ("total", "Gramos de sal por cada 100 g de salmuera (agua + sal)")]},
        ],
        "calculo": r"""
if (!(v.agua > 0) || !(v.c > 0)) return "Pon los litros de agua y la concentración.";
if (v.c >= 100) return "La concentración tiene que ser menor que 100 %.";
var ga = v.agua * 1000;
var sal = v.base === "agua" ? ga * v.c / 100 : ga * v.c / (100 - v.c);
var ct = sal / (ga + sal) * 100;
var res = [["Sal que tienes que echar (g)", sal, "num"],
           ["Cucharadas soperas rasas de sal fina (unos 17 g)", sal / 17, "num"],
           ["Peso total de la salmuera (g)", ga + sal, "num"],
           ["Concentración sobre el peso total", ct, "pct"],
           ["Gramos de sal por litro de agua", sal / v.agua, "num"]];
if (ct > 26.4) return "Con más de un 26 % de sal sobre el total el agua ya no la disuelve: baja la concentración.";
return res;
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>Un litro de agua pesa 1000 g. En cocina, «salmuera al 5 %» suele significar 5 g de sal por cada 100 g de agua, es decir, 50 g por litro. Algunas recetas, sobre todo de fermentados y conservas, la miden sobre el peso total de la salmuera:</p>
<code class="formula">sobre el agua: sal = agua (g) · % / 100 &nbsp;&nbsp; sobre el total: sal = agua (g) · % / (100 − %)</code>
<h2>Ejemplo</h2>
<p>Para un litro al 5 % sobre el agua necesitas <strong>50 g de sal</strong> (unas 3 cucharadas soperas rasas). Si la receta mide el 5 % sobre el total, son 1000 · 5 / 95 = <strong>52,6 g</strong>. La diferencia crece con concentraciones altas: al 10 %, 100 g frente a 111 g.</p>
<h2>Qué concentración usar</h2>
<p>Son valores orientativos habituales: para carnes y aves que quieres jugosas, 5-6 % durante unas horas según el tamaño; para verduras fermentadas, 2-3 %; para endulzar y conservar aceitunas, 8-10 %. Sigue siempre la concentración y el tiempo de tu receta, sobre todo en conservas, donde la sal es parte de la seguridad del alimento.</p>
<p>Las cucharadas son aproximadas: la sal gruesa o en escamas pesa menos por cucharada que la fina. Lo más preciso es pesarla.</p>
""",
        "faq": [
            ("¿Cuánta sal lleva un litro de agua para salmuera?", "Depende del uso: 50 g para una salmuera al 5 % (carnes), 80 a 100 g para aceitunas y 20 a 30 g para fermentar verduras."),
            ("¿Qué sal uso para la salmuera?", "Sal sin yodo ni antiaglomerantes, como la sal marina o la sal gorda, sobre todo en fermentados: el yodo y los aditivos pueden enturbiar el líquido."),
            ("¿Cuánta sal admite el agua como máximo?", "A temperatura ambiente, unos 360 g por litro de agua: es una salmuera saturada, con cerca de un 26 % de sal sobre el total. Más sal ya no se disuelve."),
        ],
        "relacionadas": ["escalar-receta", "mililitros-a-cucharadas", "porcentaje"],
    },
    {
        "slug": "azucar-almibar",
        "titulo": "Calculadora de almíbar: azúcar y agua",
        "titulo_seo": "Proporción de azúcar y agua para un almíbar ligero, medio o espeso",
        "categoria": "cocina-y-recetas",
        "descripcion": "Calcula cuánto azúcar y cuánta agua necesitas para un almíbar ligero, medio o espeso, o con los grados Brix que pide tu receta.",
        "palabras": ["almibar proporcion", "como hacer almibar", "almibar ligero", "almibar espeso", "jarabe simple cocteles", "azucar y agua almibar"],
        "intro": "Elige el tipo de almíbar y si partes del agua que tienes o de la cantidad de almíbar que quieres obtener. Las proporciones son en peso: 1 ml de agua pesa 1 g.",
        "campos": [
            {"id": "tipo", "etiqueta": "Tipo de almíbar", "tipo": "opciones", "valor": "1",
             "opciones": [("0.5", "Ligero (1 de azúcar por 2 de agua)"), ("1", "Medio o jarabe simple (1 : 1)"), ("2", "Espeso (2 de azúcar por 1 de agua)"), ("brix", "Con unos grados Brix concretos")]},
            {"id": "bx", "etiqueta": "Grados Brix", "valor": 30, "paso": "any", "min": 1, "max": 75, "unidad": "°Bx",
             "segun": {"tipo": {"0.5": None, "1": None, "2": None, "brix": "Grados Brix (% de azúcar en peso)"}}},
            {"id": "modo", "etiqueta": "Parto de", "tipo": "opciones", "valor": "agua",
             "opciones": [("agua", "El agua que tengo"), ("total", "El almíbar que quiero obtener")]},
            {"id": "cant", "etiqueta": "Cantidad de agua", "valor": 500, "paso": "any", "min": 0, "unidad": "g o ml",
             "segun": {"modo": {"agua": "Cantidad de agua", "total": "Almíbar que quiero obtener"}}},
        ],
        "calculo": r"""
var r = v.tipo === "brix" ? v.bx / (100 - v.bx) : Number(v.tipo);
if (!(v.cant > 0)) return "Pon una cantidad mayor que cero.";
if (!(r > 0) || !isFinite(r)) return "Pon unos grados Brix entre 1 y 75.";
var agua = v.modo === "agua" ? v.cant : v.cant / (1 + r);
var az = agua * r;
return [["Azúcar (g)", az, "num"],
        ["Agua (g o ml)", agua, "num"],
        ["Almíbar que obtienes (g, sin contar la evaporación)", az + agua, "num"],
        ["Grados Brix (% de azúcar en peso)", az / (az + agua) * 100, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>El almíbar se prepara en peso: una proporción 1 : 1 son tantos gramos de azúcar como de agua. Los grados Brix son el porcentaje de azúcar sobre el peso total:</p>
<code class="formula">azúcar = agua · proporción &nbsp;&nbsp; °Bx = azúcar / (azúcar + agua) · 100 &nbsp;&nbsp; proporción = °Bx / (100 − °Bx)</code>
<h2>Ejemplo</h2>
<p>Con 500 ml de agua, un almíbar medio lleva <strong>500 g de azúcar</strong> y da 1000 g de almíbar a 50 °Bx. Si lo quieres ligero, 250 g de azúcar (33 °Bx); espeso, 1000 g (67 °Bx).</p>
<h2>Para qué sirve cada uno</h2>
<p>El almíbar ligero se usa para emborrachar bizcochos y conservar fruta; el medio, o jarabe simple, para cócteles, limonadas y macedonias; el espeso, para glaseados y frutas confitadas o para endulzar con poco volumen. Calienta el agua con el azúcar removiendo hasta que se disuelva por completo; si lo dejas hervir mucho, se evapora agua y el almíbar queda más concentrado de lo calculado.</p>
""",
        "faq": [
            ("¿Cuánto azúcar lleva un litro de almíbar?", "Un litro de almíbar medio (1 : 1) pesa unos 1230 g, porque es más denso que el agua, y lleva unos 615 g de azúcar. Si mides en peso, la cuenta es más sencilla: 1000 g de almíbar medio llevan 500 g de azúcar."),
            ("¿Cuánto dura el almíbar en la nevera?", "En un bote limpio y cerrado, el jarabe simple aguanta unas semanas; el espeso, más, porque tiene más azúcar. Tíralo si se enturbia o le salen mohos."),
            ("¿Puedo usar otro azúcar?", "Sí: con azúcar moreno o panela sale un almíbar más oscuro y con sabor a caramelo, en las mismas proporciones."),
        ],
        "relacionadas": ["grados-brix-densidad", "escalar-receta", "gramos-tazas-cocina"],
    },
    {
        "slug": "mantequilla-aceite",
        "titulo": "Calculadora para sustituir mantequilla por aceite",
        "titulo_seo": "Cuánto aceite equivale a la mantequilla de una receta (y al revés)",
        "categoria": "cocina-y-recetas",
        "descripcion": "Convierte la mantequilla de una receta en aceite, o el aceite en mantequilla, en gramos, mililitros y cucharadas, según la grasa que tiene cada uno.",
        "palabras": ["sustituir mantequilla por aceite", "cuanto aceite equivale a mantequilla", "100 g mantequilla en aceite", "cambiar aceite por mantequilla", "bizcocho con aceite en vez de mantequilla", "equivalencia mantequilla aceite"],
        "intro": "Elige qué quieres cambiar y pon la cantidad de la receta. Funciona bien en bizcochos, magdalenas y masas en las que la mantequilla va derretida.",
        "campos": [
            {"id": "dir", "etiqueta": "Qué quieres cambiar", "tipo": "opciones", "valor": "ma",
             "opciones": [("ma", "Mantequilla por aceite"), ("am", "Aceite por mantequilla")]},
            {"id": "q", "etiqueta": "Mantequilla de la receta", "valor": 100, "paso": "any", "min": 0, "unidad": "g",
             "segun": {"dir": {"ma": "Mantequilla de la receta (g)", "am": "Aceite de la receta (g)"}}},
            {"id": "gm", "etiqueta": "Grasa de la mantequilla", "valor": 82, "paso": "any", "min": 50, "max": 100, "unidad": "%",
             "ayuda": "Viene en la etiqueta: la mantequilla tiene como mínimo un 80 % de grasa."},
        ],
        "calculo": r"""
if (!(v.q > 0)) return "Pon una cantidad mayor que cero.";
if (!(v.gm > 0 && v.gm <= 100)) return "Pon la grasa de la mantequilla en %.";
var f = v.gm / 100, dens = 0.915;
if (v.dir === "ma") {
  var ac = v.q * f;
  return [["Aceite que tienes que usar (g)", ac, "num"],
          ["Aceite en mililitros", ac / dens, "num"],
          ["Cucharadas soperas de aceite (15 ml)", ac / dens / 15, "num"],
          ["Leche o agua que puedes añadir para compensar (g)", v.q - ac, "num"]];
}
var ma = v.q / f;
return [["Mantequilla que tienes que usar (g)", ma, "num"],
        ["Aceite de la receta en mililitros", v.q / dens, "num"],
        ["Agua que aporta de más la mantequilla (g)", ma - v.q, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La mantequilla no es grasa pura: según el Reglamento (UE) 1308/2013, tiene entre un 80 % y un 90 % de grasa láctea, y el resto es sobre todo agua. El aceite es casi un 100 % grasa. Para poner la misma grasa:</p>
<code class="formula">aceite (g) = mantequilla (g) · % de grasa / 100 &nbsp;&nbsp; mantequilla (g) = aceite (g) / (% de grasa / 100)</code>
<p>El aceite pesa unos 0,915 g por mililitro, así que un mililitro de aceite son algo menos de un gramo.</p>
<h2>Ejemplo</h2>
<p>Una receta lleva 100 g de mantequilla con un 82 % de grasa: usa <strong>82 g de aceite</strong>, unos 90 ml o 6 cucharadas. Si quieres reponer también el agua de la mantequilla, añade 18 g de leche.</p>
<h2>Cuándo funciona y cuándo no</h2>
<p>El cambio funciona bien en bizcochos, magdalenas, brownies y masas donde la mantequilla va derretida: quedan más húmedos y algo menos esponjosos. No funciona en recetas que necesitan la mantequilla sólida, como el hojaldre, la masa quebrada, las galletas de mantequilla o las cremas que se montan con azúcar. Usa un aceite suave (girasol u oliva suave) si no quieres que se note el sabor.</p>
""",
        "faq": [
            ("¿Cuánto aceite son 100 g de mantequilla?", "Unos 80-82 g de aceite, que son unos 90 ml. Es la regla habitual de usar el 80 % del peso de la mantequilla."),
            ("¿Y 250 g de mantequilla?", "Unos 205 g de aceite (unos 225 ml) con una mantequilla del 82 % de grasa."),
            ("¿Puedo usar aceite de oliva virgen extra?", "Sí, pero tiene un sabor marcado que se nota en la repostería. Para un sabor neutro, mejor aceite de girasol o de oliva suave."),
        ],
        "relacionadas": ["gramos-tazas-cocina", "mililitros-a-cucharadas", "escalar-receta"],
    },
    {
        "slug": "microondas-potencia",
        "titulo": "Calculadora de tiempo de microondas según la potencia",
        "titulo_seo": "Cuánto tiempo calentar en el microondas si tiene otra potencia",
        "categoria": "cocina-y-recetas",
        "descripcion": "Ajusta el tiempo de un plato preparado o una receta al microondas de tu casa cuando tiene otra potencia en vatios (700, 800, 900 o 1000 W).",
        "palabras": ["tiempo microondas potencia", "microondas 800w a 1000w", "convertir tiempo microondas", "potencia microondas", "calentar en microondas 700w", "tiempo microondas plato preparado"],
        "intro": "Pon el tiempo que indica el envase o la receta, la potencia para la que está pensado y la de tu microondas (viene en una etiqueta, en el manual o en el selector de potencia).",
        "campos": [
            {"id": "m", "etiqueta": "Minutos que indica la receta", "valor": 4, "paso": 1, "min": 0, "unidad": "min"},
            {"id": "s", "etiqueta": "Segundos que indica la receta", "valor": 0, "paso": 1, "min": 0, "max": 59, "unidad": "s"},
            {"id": "p1", "etiqueta": "Potencia de la receta", "valor": 800, "paso": "any", "min": 0, "unidad": "W"},
            {"id": "p2", "etiqueta": "Potencia de tu microondas", "valor": 1000, "paso": "any", "min": 0, "unidad": "W"},
        ],
        "calculo": r"""
var t = (v.m || 0) * 60 + (v.s || 0);
if (!(t > 0)) return "Pon el tiempo de la receta.";
if (!(v.p1 > 0) || !(v.p2 > 0)) return "Pon las dos potencias en vatios.";
var t2 = t * v.p1 / v.p2, r = Math.round(t2);
return [["Tiempo en tu microondas", Math.floor(r / 60) + " min " + (r % 60) + " s", "texto"],
        ["Tiempo en segundos", t2, "num"],
        ["Diferencia con la receta (s)", t2 - t, "num"]];
""",
        "explicacion": """
<h2>Cómo se calcula</h2>
<p>La energía que recibe la comida es la potencia por el tiempo. Para dar la misma energía con otra potencia, el tiempo cambia en proporción inversa:</p>
<code class="formula">tiempo nuevo = tiempo de la receta · potencia de la receta / potencia de tu microondas</code>
<h2>Ejemplo</h2>
<p>Un plato preparado indica 4 minutos a 800 W. En un microondas de 1000 W: 240 · 800 / 1000 = 192 s, es decir, <strong>3 min 12 s</strong>. En uno de 700 W, 274 s: 4 min 34 s.</p>
<h2>Ten en cuenta</h2>
<p>La regla es una buena aproximación, pero no exacta: la forma del recipiente, la cantidad y la temperatura inicial también cuentan. Empieza con el tiempo calculado, remueve o da la vuelta a la mitad y añade tiempo en tramos cortos si hace falta. Si eliges una potencia más baja en el selector de tu microondas, pon esa potencia como la de tu microondas. Asegúrate de que la comida queda bien caliente por dentro, sobre todo las carnes y los restos.</p>
""",
        "faq": [
            ("¿Cómo sé la potencia de mi microondas?", "Suele venir en una etiqueta en la parte de atrás o dentro de la puerta, en el manual o como la potencia más alta del selector. Fíjate en la potencia de microondas, no en la del grill ni en el consumo eléctrico, que es mayor."),
            ("¿Por qué los platos preparados indican varias potencias?", "Porque hay microondas de 600 a 1200 W y los tiempos cambian bastante. Si la tuya está en la lista, usa ese tiempo; si no, calcúlalo desde la más cercana."),
            ("¿Se puede calentar a menos potencia más tiempo?", "Sí, y suele calentar más uniforme: es lo que se hace para descongelar o para platos que se resecan."),
        ],
        "relacionadas": ["temperatura-horno-gas", "escalar-receta", "consumo-electrodomesticos"],
    },
]
